// =====================================================================================
//  GRChaser.cpp  -  Halfsong hunts you through the endless run. See GRChaser.h for the idea.
// =====================================================================================
#include "GRChaser.h"

#include "Animation/AnimSequence.h"
#include "Camera/CameraComponent.h"
#include "Camera/PlayerCameraManager.h"
#include "Components/AudioComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/StaticMesh.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "GRRushers.h"
#include "GrappleRig.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInterface.h"
#include "Misc/Paths.h"
#include "Sound/SoundBase.h"
#include "TimerManager.h"
#include "UObject/ConstructorHelpers.h"

namespace
{
	const TCHAR* HalfsongFolder = TEXT("/Game/GrappleRunner/Halfsong/");
	constexpr float SwimLoop = 5.f;      // his swimming repeats every 5 seconds

	// One line for each attack. These numbers are printed by attacks.py (attacks.json), so don't change them by hand.
	struct FGRMove
	{
		const TCHAR* Name;      // the animation is A_Halfsong_<Name>
		const TCHAR* Bone;      // the part that strikes (Blender calls it hand.L, but Unreal turns the dot into a _)
		float Hit;              // when it lands, in seconds from the start
		float Length;           // how long the whole movement is
		FVector You;            // where you are, in HIS space (cm, before he is scaled). His beak end is -Y, his right is +X
		float AtHit;            // how far that part is from your head when it lands (cm, before scaling)
	};
	const FGRMove HalfsongMoves[] = {
		{ TEXT("SideBite"), TEXT("head"), 1.167f, 2.167f, FVector(1363, -193, 328), 403.f },
		{ TEXT("RisingBite"), TEXT("head"), 1.292f, 2.292f, FVector(-84, -96, 1759), 395.f },
		{ TEXT("DropBite"), TEXT("head"), 1.250f, 2.250f, FVector(340, -806, 33), 424.f },
		{ TEXT("ClawRake"), TEXT("hand_L"), 1.125f, 2.083f, FVector(-555, 61, 145), 338.f },
		{ TEXT("ClawSlam"), TEXT("hand_R"), 1.333f, 2.458f, FVector(214, -230, 33), 380.f },
		{ TEXT("HornScythe"), TEXT("head"), 1.208f, 2.208f, FVector(-1223, -383, 419), 384.f },
		{ TEXT("TailWhip"), TEXT("bell"), 1.333f, 2.417f, FVector(1852, 3613, 373), 442.f },
		{ TEXT("BellHammer"), TEXT("bell"), 1.542f, 2.750f, FVector(-492, 892, 1366), 308.f },
		{ TEXT("WingSlash"), TEXT("wingThumb2_R"), 1.208f, 2.208f, FVector(1000, 178, -360), 447.f },
		{ TEXT("RoarBlast"), TEXT("head"), 1.458f, 2.667f, FVector(-412, -1410, 481), 650.f },
		{ TEXT("CoilTrap"), TEXT("bell"), 1.667f, 2.833f, FVector(-160, 1152, 831), 471.f },
		{ TEXT("CorkDrill"), TEXT("head"), 1.417f, 2.500f, FVector(-361, -1362, 410), 371.f },
	};
	constexpr int32 HalfsongMoveCount = UE_ARRAY_COUNT(HalfsongMoves);

	// Unreal turns Blender's +Y into -Y, so his nose points along -Y. This turn makes "forward" his nose.
	const FQuat NoseForward(FVector::ZAxisVector, FMath::DegreesToRadians(90.0));

	AGRChaser* FindHalfsong(UWorld* World)
	{
		TActorIterator<AGRChaser> It(World);
		return It ? *It : nullptr;
	}
}

// ======================================================================= setting up
AGRChaser::AGRChaser()
{
	PrimaryActorTick.bCanEverTick = true;
	PrimaryActorTick.TickGroup = TG_PostPhysics;                    // after you have moved this frame, so he never trembles beside you
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	Body = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("Body"));
	Body->SetupAttachment(RootComponent);
	Body->SetCollisionEnabled(ECollisionEnabled::NoCollision);      // he can never knock you about
	Body->SetBoundsScale(2.f);                                      // so he isn't thought to be out of sight while he bends a long way
	Body->VisibilityBasedAnimTickOption = EVisibilityBasedAnimTickOption::AlwaysTickPoseAndRefreshBones;      // we need to know where his claws are even if you look away

	auto MakeLamp = [this](const TCHAR* Name)
	{
		UPointLightComponent* L = CreateDefaultSubobject<UPointLightComponent>(Name);
		L->SetupAttachment(RootComponent);
		L->SetIntensityUnits(ELightUnits::Candelas);
		L->SetCastShadows(false);                                   // shadows from moving lamps are expensive in VR
		L->SetIntensity(0.f);
		return L;
	};
	Lamp = MakeLamp(TEXT("Lamp"));
	Lamp->SetAttenuationRadius(420.f);
	Fill = MakeLamp(TEXT("Fill"));
	Fill->SetAttenuationRadius(1500.f);
	Fill->SetLightColor(FLinearColor(0.75f, 0.85f, 1.f));

	Blast = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Blast"));
	Blast->SetupAttachment(RootComponent);
	static ConstructorHelpers::FObjectFinder<UStaticMesh> Ball(TEXT("/Engine/BasicShapes/Sphere.Sphere"));
	Blast->SetStaticMesh(Ball.Object);
	Blast->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	Blast->SetCastShadow(false);
	Blast->SetVisibility(false);

	Song = CreateDefaultSubobject<UAudioComponent>(TEXT("Song"));
	Song->SetupAttachment(RootComponent);
	Song->bAutoActivate = false;
	Song->bAllowSpatialization = true;                              // you can hear WHERE he is
}

void AGRChaser::BeginPlay()
{
	Super::BeginPlay();
	auto Load = [](const FString& Name) { return FString(HalfsongFolder) + Name + TEXT(".") + FPaths::GetBaseFilename(Name); };
	const uint32 Hush = LOAD_NoWarn | LOAD_Quiet;
	Body->SetSkeletalMeshAsset(LoadObject<USkeletalMesh>(nullptr, *Load(TEXT("SK_Halfsong")), nullptr, Hush));
	Swim = LoadObject<UAnimSequence>(nullptr, *Load(TEXT("Animations/A_Halfsong_Swim")), nullptr, Hush);
	int32 In = 0;
	for (const FGRMove& M : HalfsongMoves)
	{
		UAnimSequence* A = LoadObject<UAnimSequence>(nullptr, *Load(FString(TEXT("Animations/A_Halfsong_")) + M.Name), nullptr, Hush);
		Moves.Add(A);
		In += A ? 1 : 0;
		if (Body->GetBoneIndex(FName(M.Bone)) == INDEX_NONE) UE_LOG(LogTemp, Warning, TEXT("CHASER: he has no joint called %s"), M.Bone);
	}
	RoarSound = LoadObject<USoundBase>(nullptr, *Load(TEXT("Sounds/S_Halfsong_Roar")), nullptr, Hush);
	StrikeSound = LoadObject<USoundBase>(nullptr, *Load(TEXT("Sounds/S_Halfsong_Strike")), nullptr, Hush);
	Song->SetSound(LoadObject<USoundBase>(nullptr, *Load(TEXT("Sounds/S_Halfsong_HalfSong")), nullptr, Hush));
	Blast->SetMaterial(0, LoadObject<UMaterialInterface>(nullptr, TEXT("/Game/GrappleRunner/Weapons/Sunlance/M_SunHalo.M_SunHalo"), nullptr, Hush));
	// Models and movements are sometimes saved in different units (the birds were the size of crumbs because of that). So measure him.
	if (Body->GetSkeletalMeshAsset() && Swim)
	{
		Body->PlayAnimation(Swim, true);
		Body->RefreshBoneTransforms();
		const double Long = FVector::Dist(Body->GetBoneLocation(TEXT("head"), EBoneSpaces::ComponentSpace), Body->GetBoneLocation(TEXT("bell"), EBoneSpaces::ComponentSpace));
		const double Off = Long > 0.001 ? FMath::Pow(10.0, FMath::RoundToDouble(FMath::LogX(10.0, 4700.0 / Long))) : 1.0;      // 1 when all is well, otherwise 10, 100 ...
		UE_LOG(LogTemp, Display, TEXT("CHASER: %.0f cm from head to bell (should be about 4700), so corrected %.2f times"), Long, Off);
		Body->SetWorldScale3D(FVector(BodyScale * Off));
	}
	UE_LOG(LogTemp, Display, TEXT("CHASER: model %s, swim %s, %d of %d attacks"), Body->GetSkeletalMeshAsset() ? TEXT("ok") : TEXT("MISSING"), Swim ? TEXT("ok") : TEXT("MISSING"), In, HalfsongMoveCount);
	if (!Body->GetSkeletalMeshAsset() || !Swim || In == 0) { Destroy(); return; }      // not imported yet: no dragon, and nothing breaks
	Go(EGRChase::Waiting);
}

// ======================================================================= small answers
int32 AGRChaser::CountAttacks() { return HalfsongMoveCount; }
FString AGRChaser::GetAttackName() const { return HalfsongMoves[Move].Name; }
float AGRChaser::UntilHit() const { return State == EGRChase::Attacking ? HalfsongMoves[Move].Hit - Clock : 99.f; }
FVector AGRChaser::Part() const { return Body->GetBoneLocation(FName(HalfsongMoves[Move].Bone)); }
bool AGRChaser::IsOpen() const { return State == EGRChase::Attacking && UntilHit() < OpenBefore && UntilHit() > -OpenAfter; }
// A blade tip has to come this near to the part that strikes. Your arm and blade reach about 1.5 m, so this asks for a real
// swing towards him, without asking you to lean.
float AGRChaser::Reach() const { return FMath::Max(165.f, HalfsongMoves[Move].AtHit * BodyScale - 55.f); }

bool AGRChaser::GetTarget(UWorld* World, FVector& Out)
{
	const AGRChaser* C = FindHalfsong(World);
	if (!C || C->State != EGRChase::Attacking || C->UntilHit() < -C->OpenAfter) return false;
	Out = C->Part();
	return true;
}

bool AGRChaser::IsBusy(UWorld* World)
{
	const AGRChaser* C = FindHalfsong(World);
	return C && (C->State == EGRChase::Closing || C->State == EGRChase::Attacking || C->State == EGRChase::Won || (C->State == EGRChase::Hunting && C->Gap < 1500.f));
}

bool AGRChaser::TryHit(UWorld* World, const FVector& A, const FVector& B, float Extra)
{
	AGRChaser* C = FindHalfsong(World);
	if (!C || !C->IsOpen()) return false;
	const FVector P = C->Part();
	if (FVector::DistSquared(FMath::ClosestPointOnSegment(P, A, B), P) > FMath::Square(C->Reach() + Extra)) return false;
	C->Beat_();
	return true;
}

// ======================================================================= which attack?
FVector AGRChaser::Place(int32 Which) const
{
	// "You" is where you are seen from him. Turn that round: where he is seen from you (X along the way you fly).
	return -(NoseForward.RotateVector(HalfsongMoves[Which].You * BodyScale));
}

float AGRChaser::Blocked(int32 Which) const
{
	// Would he be inside a rock? Look along his body, and along the way you'll both fly while he attacks.
	const AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FQuat Way = Travel.Rotation().Quaternion();
	const FVector Shoulders = Place(Which) + NoseForward.RotateVector(FVector(0.0, 512.0, 350.0) * BodyScale);
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRChaserRoom), false, this);
	if (const APlayerController* P = R->GetPlayerController()) Q.AddIgnoredActor(P->GetPawn());
	Q.AddIgnoredActor(R);
	int32 Bad = 0, All = 0;
	for (const double Along : { 1100.0, 0.0, -1700.0, -3300.0 })                    // nose, shoulders, hips, tail
	{
		const FVector P = Shoulders + FVector(Along * BodyScale, 0.0, 0.0);
		FHitResult Hit;
		++All;
		if (GetWorld()->SweepSingleByChannel(Hit, Eyes + Way.RotateVector(P), Eyes + Way.RotateVector(P + FVector(R->GetVelocity().Size() * 1.6, 0.0, 0.0)), FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(170.f), Q)) ++Bad;
	}
	return static_cast<float>(Bad) / All;
}

int32 AGRChaser::Draw(bool bAnyway)
{
	if (Forced >= 0) { const int32 F = Forced; if (!bAnyway && Blocked(F) > 0.3f) return -1; Forced = -1; return F; }
	if (Pack.Num() == 0)                                                            // the pack is empty: shuffle all twelve again
	{
		for (int32 i = 0; i < HalfsongMoveCount; ++i) if (Moves[i]) Pack.Add(i);
		for (int32 i = Pack.Num() - 1; i > 0; --i) Pack.Swap(i, FMath::RandRange(0, i));
		if (Pack.Num() > 1 && Pack[0] == LastMove) Pack.Swap(0, Pack.Num() - 1);      // not the same one twice running
	}
	int32 Best = -1;
	float BestBad = bAnyway ? 2.f : 0.3f;                                            // normally only attacks with room to move
	for (int32 i = 0; i < Pack.Num(); ++i)
	{
		const float B = Blocked(Pack[i]);
		if (B < BestBad) { BestBad = B; Best = i; if (B <= 0.f) break; }
	}
	if (Best < 0) return -1;
	const int32 Card = Pack[Best];
	Pack.RemoveAt(Best);
	return Card;
}

void AGRChaser::TestAttack(int32 Which)
{
	Forced = FMath::Clamp(Which, 0, HalfsongMoveCount - 1);
	if (State == EGRChase::Waiting) { Seen = FVector(-5000.0, 0.0, 600.0); Go(EGRChase::Hunting); }
	Gap = 0.f;
}

// ======================================================================= changing what he does
void AGRChaser::Go(EGRChase To)
{
	State = To;
	Clock = 0.f;
	From = Seen;
	switch (To)
	{
	case EGRChase::Waiting:
		Body->SetVisibility(false);
		Song->Stop();
		Lamp->SetIntensity(0.f);
		Fill->SetIntensity(0.f);
		Pack.Reset();
		break;
	case EGRChase::Hunting:
		Patience = 0.f;
		Body->SetVisibility(true);
		if (!Body->IsPlaying() || LastMove < 0) Body->PlayAnimation(Swim, true);
		if (!Song->IsPlaying()) Song->Play();
		Lamp->SetIntensity(0.f);
		break;
	case EGRChase::Closing:
		UE_LOG(LogTemp, Display, TEXT("CHASER: closing with %s at %.0f m, %.0f s after the last time"), HalfsongMoves[Move].Name, (Rig->GetEyes()->GetComponentLocation().X - StartX) / 100.0, GetWorld()->GetTimeSeconds() - LastCame);
		LastCame = GetWorld()->GetTimeSeconds();
		// Every attack begins exactly like the first moment of his swimming, so start the swim where it will come round to that
		// moment just as he arrives. Then one movement flows into the other.
		Body->PlayAnimation(Swim, true);
		Body->SetPosition(FMath::Fmod(SwimLoop * 2.f - ClosingSeconds, SwimLoop), false);
		if (RoarSound) UGameplayStatics::SpawnSoundAttached(RoarSound, Body, TEXT("head"));
		break;
	case EGRChase::Attacking:
		Body->PlayAnimation(Moves[Move], false);
		bGrowled = false;
		break;
	case EGRChase::FallingBack:
	case EGRChase::Won:
		Lamp->SetIntensity(0.f);
		break;
	}
}

void AGRChaser::Beat_()
{
	++Beaten;
	if (AGrappleRig* R = Rig.Get())
	{
		R->AddGas(GasForWinning);
		R->Buzz(0, 1.f);
		R->Buzz(1, 1.f);
	}
	if (RoarSound) UGameplayStatics::SpawnSoundAttached(RoarSound, Body, TEXT("head"), FVector::ZeroVector, EAttachLocation::KeepRelativeOffset, false, 0.8f, 1.25f);      // a higher cry: that hurt
	UE_LOG(LogTemp, Display, TEXT("CHASER: you beat %s, %.2f s before it landed"), HalfsongMoves[Move].Name, UntilHit());
	const float Was = Clock;
	Go(EGRChase::FallingBack);
	Clock = Was;      // the movement he was in plays on to its end, so keep its clock
}

void AGRChaser::Lose()
{
	++Caught;
	UE_LOG(LogTemp, Display, TEXT("CHASER: %s got you"), HalfsongMoves[Move].Name);
	Go(EGRChase::Won);
	AGrappleRig* R = Rig.Get();
	if (!R) return;
	R->Buzz(0, 1.f);
	R->Buzz(1, 1.f);
	// Fade to black, go back to the start, fade in. In VR a sudden jump without the fade is horrible.
	if (APlayerController* P = R->GetPlayerController(); P && P->PlayerCameraManager) P->PlayerCameraManager->StartCameraFade(0.f, 1.f, 0.35f, FLinearColor::Black, false, true);
	FTimerHandle T;
	GetWorldTimerManager().SetTimer(T, [this]()
	{
		AGrappleRig* Rg = Rig.Get();
		if (!Rg) return;
		Rg->EndRun();
		if (APlayerController* P = Rg->GetPlayerController(); P && P->PlayerCameraManager) P->PlayerCameraManager->StartCameraFade(1.f, 0.f, 0.6f, FLinearColor::Black, false, false);
		Go(EGRChase::Waiting);
	}, 0.45f, false);
}

// ======================================================================= every frame
void AGRChaser::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!Rig.IsValid())
	{
		TActorIterator<AGrappleRig> It(GetWorld());
		if (!It) return;
		Rig = *It;
	}
	AGrappleRig* R = Rig.Get();
	if (!R->GetEyes()) return;
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	if (!bStarted) { bStarted = true; StartX = Eyes.X; }
	const double Far = Eyes.X - StartX;
	if (Far < 500.0 && State != EGRChase::Waiting && State != EGRChase::Won) Go(EGRChase::Waiting);      // you fell, and are back at the start

	// Which way are you going? Smoothed a lot, so one swing doesn't throw a 28 m dragon about.
	const FVector Going = R->GetVelocity();
	FVector Want = Going.Size() > 300.0 ? Going.GetSafeNormal() : Travel;
	Want.Z = FMath::Clamp(Want.Z, -0.25, 0.25);
	Travel = FMath::VInterpTo(Travel, Want.GetSafeNormal(), DeltaSeconds, State == EGRChase::Attacking ? 0.7f : 1.2f).GetSafeNormal();

	Clock += DeltaSeconds;
	switch (State)
	{
	case EGRChase::Waiting:
		if (Far > StartsAfter)
		{
			Gap = FirstGap;
			Seen = FVector(-Gap, 0.0, 600.0);
			Go(EGRChase::Hunting);
			if (RoarSound) UGameplayStatics::SpawnSoundAttached(RoarSound, Body, TEXT("head"));      // a far-off roar: something is behind you
		}
		return;

	case EGRChase::Hunting:
	{
		// The chase itself: his speed against yours. Only how fast you get ALONG the route counts.
		const float His = FMath::Lerp(HisSpeed, HisTopSpeed, FMath::Clamp(static_cast<float>(Far / 300000.0), 0.f, 1.f));
		Gap = FMath::Clamp(Gap + (static_cast<float>(FMath::Max(0.0, Going.X)) - His) * DeltaSeconds, 0.f, BiggestGap);
		if (Forced >= 0) Gap = 0.f;                    // a test has asked for an attack
		Patience = Gap < 200.f ? Patience + DeltaSeconds : 0.f;
		if (Gap < 200.f && !R->IsGrounded())
		{
			// He has you. Wait for a moment without birds and with room for him; after 10 seconds he comes anyway.
			bool bBirds = false;
			for (TActorIterator<AGRRushWaves> It(GetWorld()); It; ++It) bBirds = bBirds || It->GetNearest() < 50.f;
			const int32 Next = bBirds && Patience < 9.f ? -1 : Draw(Patience > 10.f);
			if (Next >= 0)
			{
				Move = LastMove = Next;
				Stand = Place(Move);
				Go(EGRChase::Closing);
			}
		}
		else if (Gap < 200.f && Patience > 14.f) { Move = LastMove = 0; Stand = Place(0); Go(EGRChase::Closing); }      // standing still is no way out
		break;
	}
	case EGRChase::Closing:
		if (Clock >= ClosingSeconds) { Go(EGRChase::Attacking); }
		break;

	case EGRChase::Attacking:
		if (!bGrowled && UntilHit() < 0.75f) { bGrowled = true; if (StrikeSound) UGameplayStatics::SpawnSoundAttached(StrikeSound, Body, TEXT("head")); }
		if (UntilHit() < -OpenAfter) { if (bTestSafe) Beat_(); else Lose(); }
		break;

	case EGRChase::FallingBack:
		if (Clock >= HalfsongMoves[Move].Length + 1.6f) { Gap = GapAfterFight; Seen = FVector(-Gap, 0.0, 600.0); Body->PlayAnimation(Swim, true); Go(EGRChase::Hunting); }
		break;

	case EGRChase::Won:
		break;
	}
	Put(DeltaSeconds);

	// How near has any part of him come? (Written down by the test, to keep the comfort rule honest.)
	if (State == EGRChase::Closing || State == EGRChase::Attacking || State == EGRChase::FallingBack)
	{
		for (int32 i = 0; i < Body->GetNumBones(); i += 2)
		{
			const FName N = Body->GetBoneName(i);
			const FString S = N.ToString();
			if (S.StartsWith(TEXT("mane")) || S.StartsWith(TEXT("whisker")) || S.StartsWith(TEXT("Origin"))) continue;      // hair may drift nearer
			NearestEver = FMath::Min(NearestEver, static_cast<float>(FVector::Dist(Body->GetBoneLocation(N), Eyes)));
		}
	}
	// His heartbeat in your hands: from 25 m, faster and stronger the nearer he is.
	if (State == EGRChase::Hunting && Gap < 2500.f)
	{
		const float Near = 1.f - Gap / 2500.f;
		Beat -= DeltaSeconds;
		if (Beat <= 0.f) { Beat = FMath::Lerp(1.1f, 0.45f, Near); R->Buzz(0, 0.12f + 0.25f * Near); R->Buzz(1, 0.12f + 0.25f * Near); }
	}
	// The song: hardly there at 110 m, all round you when he arrives.
	Song->SetWorldLocation(Body->GetBoneLocation(TEXT("head")));
	Song->SetVolumeMultiplier(FMath::Lerp(0.9f, 0.12f, FMath::Clamp(Gap / BiggestGap, 0.f, 1.f)));
	if (!Song->IsPlaying() && State == EGRChase::Hunting) Song->Play();
}

void AGRChaser::Put(float DeltaSeconds)
{
	const AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FQuat Way = Travel.Rotation().Quaternion();
	// "Seen" = where his middle point is, seen from you: X along the way you fly, Y right, Z up.
	switch (State)
	{
	case EGRChase::Hunting:
		// behind you and a little above, drifting from side to side like something looking for a way in
		Seen = FMath::VInterpTo(Seen, FVector(-Gap - 2200.0 * BodyScale, FMath::Sin(Clock * 0.5f) * 500.0, 500.0 + FMath::Sin(Clock * 0.33f) * 250.0), DeltaSeconds, 1.5f);
		break;
	case EGRChase::Closing:
	{
		// He swings OUT to the side first and comes in beside you, never straight through you.
		const float T = FMath::SmoothStep(0.f, 1.f, FMath::Clamp(Clock / ClosingSeconds, 0.f, 1.f));
		const double Side = FMath::Abs(Stand.Y) > 50.0 ? FMath::Sign(Stand.Y) : 1.0;
		const double Out = FMath::Sin(T * PI) * 1300.0 * BodyScale;
		Seen = FMath::Lerp(From, Stand, T) + FVector(0.0, Side * Out, Stand.Z < -400.0 ? -Out * 0.4 : 0.0);
		break;
	}
	case EGRChase::Attacking:
	case EGRChase::Won:
		Seen = Stand;
		break;
	case EGRChase::FallingBack:
	{
		// Beaten: he finishes his movement while you leave him behind. Outwards first, so his tail doesn't cross you.
		const float T = FMath::Clamp((Clock - HalfsongMoves[Move].Hit + OpenBefore) / 3.f, 0.f, 1.f);
		const double Side = FMath::Abs(Stand.Y) > 50.0 ? FMath::Sign(Stand.Y) : 1.0;
		Seen = Stand + FVector(-9000.0 * T * T, Side * 1100.0 * FMath::SmoothStep(0.f, 1.f, FMath::Min(1.f, T * 2.5f)), Stand.Z > 0.0 ? 500.0 * T : -500.0 * T);
		if (Clock > HalfsongMoves[Move].Length && Body->IsPlaying() == false) { Body->PlayAnimation(Swim, true); Body->SetPosition(FMath::Fmod(HalfsongMoves[Move].Length, SwimLoop), false); }
		break;
	}
	default: return;
	}
	Body->SetWorldLocationAndRotation(Eyes + Way.RotateVector(Seen) + Shove, Way * NoseForward);
	// THE COMFORT RULE, made certain: if any joint is nearer to your eyes than KeepAway, move ALL of him aside by what is missing.
	// (Hair and whiskers may drift closer.) The shove fades away again slowly, so he never jumps back.
	Shove *= FMath::Exp(-1.2f * DeltaSeconds);
	if (State != EGRChase::Hunting)
	{
		for (int32 Try = 0; Try < 4; ++Try)
		{
			double Near = 1e9;
			FVector Who = FVector::ZeroVector;
			for (int32 i = 0; i < Body->GetNumBones(); ++i)
			{
				const FString S = Body->GetBoneName(i).ToString();
				if (S.StartsWith(TEXT("mane")) || S.StartsWith(TEXT("whisker")) || S.StartsWith(TEXT("Origin"))) continue;
				const FVector B = Body->GetBoneLocation(Body->GetBoneName(i));
				if (const double D = FVector::Dist(B, Eyes); D < Near) { Near = D; Who = B; }
			}
			if (Near >= KeepAway) break;
			const FVector Aside = (Who - Eyes).GetSafeNormal(0.01, FVector::UpVector) * (KeepAway - Near + 1.0);
			Shove += Aside;
			Body->AddWorldOffset(Aside);
		}
	}

	// The lights. Red on the part that is coming while he winds up; white when it's time to hit it.
	const FVector P = Part();
	if (State == EGRChase::Attacking)
	{
		const float Up = FMath::Clamp(Clock / 0.5f, 0.f, 1.f);
		Lamp->SetWorldLocation(P + (Eyes - P).GetSafeNormal() * 110.0);              // between you and him, so it lights the side you see
		Lamp->SetLightColor(IsOpen() ? FLinearColor(1.f, 0.95f, 0.9f) : FLinearColor(1.f, 0.05f, 0.02f));
		Lamp->SetIntensity(Up * (IsOpen() ? LampWhite : LampRed));
	}
	Fill->SetWorldLocation(Body->GetBoneLocation(TEXT("neck08")) + (Eyes - Body->GetBoneLocation(TEXT("neck08"))).GetSafeNormal() * 350.0);
	Fill->SetIntensity(State == EGRChase::Hunting ? 0.f : FillLight);

	// The roar you can see: a shell of light that grows out of his mouth. It stops short of your eyes, so it is never a flash.
	const bool bRoar = State == EGRChase::Attacking && FCString::Strcmp(HalfsongMoves[Move].Name, TEXT("RoarBlast")) == 0 && FMath::Abs(UntilHit()) < 0.35f;
	Blast->SetVisibility(bRoar);
	if (bRoar)
	{
		const float T = (0.35f - UntilHit()) / 0.7f;
		Blast->SetWorldLocation(P);
		Blast->SetWorldScale3D(FVector(FMath::Lerp(0.3f, 4.4f, T)));                 // the ball is 1 m wide, so at most 2.2 m from his mouth
	}
}
