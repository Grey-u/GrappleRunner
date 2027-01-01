// =====================================================================================
//  GRChaser.cpp  -  Halfsong hunts you through the endless run. See GRChaser.h for the idea.
// =====================================================================================
//  HOW TO READ THIS FILE, from top to bottom:
//    setting up -> small answers -> which attack -> changing what he does -> THE HUNT (how near he wants to be)
//    -> HIS BRAIN (fly, leap, run) -> his body -> breath, feet and stones -> every frame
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
#include "GRDragonAnim.h"
#include "GRRushers.h"
#include "GrappleRig.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Materials/MaterialInterface.h"
#include "Misc/Paths.h"
#include "Sound/SoundAttenuation.h"
#include "Sound/SoundBase.h"
#include "TimerManager.h"
#include "UObject/ConstructorHelpers.h"

bool AGRChaser::bAsleep = false;
bool AGRChaser::bNoteSounds = false;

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

	// His shoulders, in his own space (cm): 5 m behind his middle point and 3.5 m above the ground he stands on. His brain steers THIS point.
	const FVector HisShoulders(0.0, 512.0, 350.0);
	constexpr float NoseAhead = 1260.f;      // from his shoulders to his nose
	constexpr float PathStep = 35.f;         // his trail is written down every 35 cm
	constexpr int32 PuffCount = 44, StoneCount = 30;

	// A direction to point and an "up" make one turn.
	FQuat Facing(const FVector& Nose, const FVector& Top) { return FRotationMatrix::MakeFromXZ(Nose, Top).ToQuat() * NoseForward; }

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
	Body->SetBoundsScale(2.5f);                                     // so he isn't thought to be out of sight while he bends a long way
	Body->VisibilityBasedAnimTickOption = EVisibilityBasedAnimTickOption::AlwaysTickPoseAndRefreshBones;      // we need to know where his claws are even if you look away
	Body->SetAnimationMode(EAnimationMode::AnimationBlueprint);
	Body->SetAnimInstanceClass(UGRDragonAnim::StaticClass());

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
	Lamp->SetAttenuationRadius(600.f);
	Fill = MakeLamp(TEXT("Fill"));
	Fill->SetAttenuationRadius(2200.f);
	Fill->SetLightColor(FLinearColor(0.75f, 0.85f, 1.f));

	static ConstructorHelpers::FObjectFinder<UStaticMesh> Ball(TEXT("/Engine/BasicShapes/Sphere.Sphere"));
	static ConstructorHelpers::FObjectFinder<UStaticMesh> Sheet(TEXT("/Engine/BasicShapes/Plane.Plane"));
	auto MakeShape = [this](const FString& Name, UStaticMesh* M)
	{
		UStaticMeshComponent* S = CreateDefaultSubobject<UStaticMeshComponent>(*Name);
		S->SetupAttachment(RootComponent);
		S->SetUsingAbsoluteLocation(true);
		S->SetUsingAbsoluteRotation(true);
		S->SetUsingAbsoluteScale(true);
		if (M) S->SetStaticMesh(M);
		S->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		S->SetCastShadow(false);
		S->SetVisibility(false);
		return S;
	};
	Blast = MakeShape(TEXT("Blast"), Ball.Object);
	for (int32 i = 0; i < PuffCount; ++i) Puffs.Add(MakeShape(FString::Printf(TEXT("Puff%d"), i), Sheet.Object));
	for (int32 i = 0; i < StoneCount; ++i) Stones.Add(MakeShape(FString::Printf(TEXT("Stone%d"), i), nullptr));
	Puff.SetNum(PuffCount);
	Stone.SetNum(StoneCount);

	Song = CreateDefaultSubobject<UAudioComponent>(TEXT("Song"));
	Song->SetupAttachment(RootComponent);
	Song->bAutoActivate = false;
}

void AGRChaser::BeginPlay()
{
	Super::BeginPlay();
	auto Load = [](const FString& Name) { return FString(HalfsongFolder) + Name + TEXT(".") + FPaths::GetBaseFilename(Name); };
	const uint32 Hush = LOAD_NoWarn | LOAD_Quiet;
	Body->SetSkeletalMeshAsset(LoadObject<USkeletalMesh>(nullptr, *Load(TEXT("SK_Halfsong")), nullptr, Hush));
	auto Movement = [&](const TCHAR* Name) { return LoadObject<UAnimSequence>(nullptr, *Load(FString(TEXT("Animations/A_Halfsong_")) + Name), nullptr, Hush); };
	Swim = Movement(TEXT("Swim"));
	Gallop = Movement(TEXT("Gallop"));
	int32 In = 0;
	for (const FGRMove& M : HalfsongMoves)
	{
		UAnimSequence* A = Movement(M.Name);
		Moves.Add(A);
		In += A ? 1 : 0;
		if (Body->GetBoneIndex(FName(M.Bone)) == INDEX_NONE) UE_LOG(LogTemp, Warning, TEXT("CHASER: he has no joint called %s"), M.Bone);
	}
	// SOUND. Every sound comes from a place: turn your head and it stays where he is. Loud within 8 m, gone at 140 m, and duller the further away.
	Near = NewObject<USoundAttenuation>(this);
	Near->Attenuation.bAttenuate = true;
	Near->Attenuation.bSpatialize = true;
	Near->Attenuation.DistanceAlgorithm = EAttenuationDistanceModel::NaturalSound;
	Near->Attenuation.AttenuationShapeExtents = FVector(800.0);
	Near->Attenuation.FalloffDistance = 13000.f;
	Near->Attenuation.bAttenuateWithLPF = true;
	Near->Attenuation.LPFRadiusMin = 2000.f;
	Near->Attenuation.LPFRadiusMax = 12000.f;
	auto Sound = [&](const TCHAR* Name) { return LoadObject<USoundBase>(nullptr, *Load(FString(TEXT("Sounds/S_Halfsong_")) + Name), nullptr, Hush); };
	RoarSound = Sound(TEXT("Roar"));       StrikeSound = Sound(TEXT("Strike"));
	BreathOut = Sound(TEXT("BreathOut"));  BreathIn = Sound(TEXT("BreathIn"));
	StompSound = Sound(TEXT("Stomp"));     LandSound = Sound(TEXT("Land"));
	WingSound = Sound(TEXT("Wingbeat"));   RubbleSound = Sound(TEXT("Rubble"));  SnapSound = Sound(TEXT("Snap"));
	Song->SetSound(Sound(TEXT("HalfSong")));
	Song->AttenuationSettings = Near;
	Blast->SetMaterial(0, LoadObject<UMaterialInterface>(nullptr, TEXT("/Game/GrappleRunner/Weapons/Sunlance/M_SunHalo.M_SunHalo"), nullptr, Hush));
	// BREATH AND DUST share one soft cloud picture (made by the creature chat). Each puff gets its own copy of the material, so it can fade by itself.
	UMaterialInterface* Cloud = LoadObject<UMaterialInterface>(nullptr, *Load(TEXT("M_Halfsong_Puff")), nullptr, Hush);
	for (UStaticMeshComponent* S : Puffs) PuffSkins.Add(Cloud ? S->CreateDynamicMaterialInstance(0, Cloud) : nullptr);
	UStaticMesh* Crag = LoadObject<UStaticMesh>(nullptr, TEXT("/Game/GrappleRunner/SolidRocks/SM_GR_Crag_A.SM_GR_Crag_A"), nullptr, Hush);
	for (UStaticMeshComponent* S : Stones) if (Crag) S->SetStaticMesh(Crag);

	// Models and movements are sometimes saved in different units (the birds were the size of crumbs because of that). So measure him.
	double Long = 0.0;
	if (Body->GetSkeletalMeshAsset() && Swim && Anim())
	{
		Anim()->Play(Swim, true);
		Body->TickAnimation(0.f, false);
		Body->RefreshBoneTransforms();
		Long = FVector::Dist(Body->GetBoneLocation(TEXT("head"), EBoneSpaces::ComponentSpace), Body->GetBoneLocation(TEXT("bell"), EBoneSpaces::ComponentSpace));
		for (int32 i = 0; i < Body->GetNumBones(); ++i)
		{
			const FString S = Body->GetBoneName(i).ToString();
			if (!S.StartsWith(TEXT("mane")) && !S.StartsWith(TEXT("whisker")) && !S.StartsWith(TEXT("Origin")) && !S.StartsWith(TEXT("song"))) Hard.Add(Body->GetBoneName(i));
		}
	}
	Body->SetWorldScale3D(FVector(BodyScale));
	UE_LOG(LogTemp, Display, TEXT("CHASER: model %s, swim %s, gallop %s, %d of %d attacks, puff %s, sounds %d of 9, %.0f cm from head to bell (should be about 4700)"),
		Body->GetSkeletalMeshAsset() ? TEXT("ok") : TEXT("MISSING"), Swim ? TEXT("ok") : TEXT("MISSING"), Gallop ? TEXT("ok") : TEXT("MISSING"), In, HalfsongMoveCount, Cloud ? TEXT("ok") : TEXT("MISSING"),
		(RoarSound ? 1 : 0) + (StrikeSound ? 1 : 0) + (BreathOut ? 1 : 0) + (BreathIn ? 1 : 0) + (StompSound ? 1 : 0) + (LandSound ? 1 : 0) + (WingSound ? 1 : 0) + (RubbleSound ? 1 : 0) + (SnapSound ? 1 : 0), Long);
	if (!Body->GetSkeletalMeshAsset() || !Swim || !Gallop || !Anim() || In == 0) { Destroy(); return; }      // not imported yet: no dragon, and nothing breaks
	Go(EGRChase::Waiting);
}

// ======================================================================= small answers
UGRDragonAnim* AGRChaser::Anim() const { return Cast<UGRDragonAnim>(Body->GetAnimInstance()); }

bool AGRChaser::Clear(const FVector& A, const FVector& B, float Wide) const
{
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRChaserClear), false, this);
	if (const AGrappleRig* R = Rig.Get())
	{
		Q.AddIgnoredActor(R);
		if (const APlayerController* C = R->GetPlayerController()) Q.AddIgnoredActor(C->GetPawn());
	}
	FHitResult H;
	return !GetWorld()->SweepSingleByChannel(H, A, B, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(Wide), Q);
}

void AGRChaser::Play(USoundBase* What, const FVector& Where, float Loud, float Pitch) const
{
	if (What && bNoteSounds)
	{
		const APlayerCameraManager* Ear = UGameplayStatics::GetPlayerCameraManager(this, 0);      // where it is, heard from the camera: ahead, right, up
		const FVector At = Ear ? Ear->GetCameraRotation().UnrotateVector(Where - Ear->GetCameraLocation()) : FVector::ZeroVector;
		UE_LOG(LogTemp, Display, TEXT("SND|%s|%.3f|%.0f|%.0f|%.0f|%.2f|%.2f"), *What->GetName(), GetWorld()->GetTimeSeconds(), At.X, At.Y, At.Z, Loud, Pitch);
	}
	if (What) UGameplayStatics::PlaySoundAtLocation(this, What, Where, FRotator::ZeroRotator, Loud, Pitch * FMath::FRandRange(0.94f, 1.06f), 0.f, Near);
}

FString AGRChaser::Report() const
{
	const float All = FMath::Max(0.01f, TimeIn[0] + TimeIn[1] + TimeIn[2]);
	return FString::Printf(TEXT("nose %.0f m away, %s, %d stumbles | flying %.0f%%, leaping %.0f%%, running on rock %.0f%% | %d landings, %d footfalls | in front of your eyes %.0f%% of the time, neck in rock %.1f%% | beaten %d, caught %d, nearest %.0f cm"),
		Gap / 100.f, bClose ? TEXT("CLOSE") : TEXT("following"), Stumbles, 100.f * TimeIn[0] / All, 100.f * TimeIn[1] / All, 100.f * TimeIn[2] / All, Landings, Footfalls, 100.f * SeenFrames / FMath::Max(1, Frames), 100.f * InRockFrames / FMath::Max(1, Frames), Beaten, Caught, NearestEver);
}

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
	return C && (C->State == EGRChase::Closing || C->State == EGRChase::Attacking || C->State == EGRChase::Won || C->bPounce);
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
	const FVector Shoulders = Place(Which) + NoseForward.RotateVector(HisShoulders * BodyScale);
	int32 Bad = 0, All = 0;
	for (const double Along : { 1100.0, 0.0, -1700.0, -3000.0 })                    // nose, shoulders, hips, tail
	{
		const FVector Q = Shoulders + FVector(Along * BodyScale, 0.0, 0.0);
		++All;
		if (!Clear(Eyes + Way.RotateVector(Q), Eyes + Way.RotateVector(Q + FVector(R->GetVelocity().Size() * 1.6, 0.0, 0.0)), 200.f)) ++Bad;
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
	bPounce = true;
	Patience = 0.f;
}

// ======================================================================= changing what he does
void AGRChaser::Go(EGRChase To)
{
	State = To;
	Clock = 0.f;
	switch (To)
	{
	case EGRChase::Waiting:
		Body->SetVisibility(false);
		Song->Stop();
		Lamp->SetIntensity(0.f);
		Fill->SetIntensity(0.f);
		Pack.Reset();
		bClose = bPounce = false;
		Gap = 9999.f;
		for (FGRPuff& X : Puff) X.Age = 99.f;
		for (FGRStone& X : Stone) X.Age = 99.f;
		break;
	case EGRChase::Hunting:
		Patience = 0.f;
		Body->SetVisibility(true);
		if (!Song->IsPlaying()) Song->Play();
		Lamp->SetIntensity(0.f);
		break;
	case EGRChase::Closing:
	{
		UE_LOG(LogTemp, Display, TEXT("CHASER: closing with %s at %.0f m, %.0f s after the last time"), HalfsongMoves[Move].Name, (Rig->GetEyes()->GetComponentLocation().X - StartX) / 100.0, GetWorld()->GetTimeSeconds() - LastCame);
		LastCame = GetWorld()->GetTimeSeconds();
		const FQuat Way = Travel.Rotation().Quaternion();
		From = Way.UnrotateVector(Body->GetComponentLocation() - Rig->GetEyes()->GetComponentLocation());
		FromTurn = Body->GetComponentQuat();
		Shove = FVector::ZeroVector;
		// Every attack begins exactly like the first moment of his swimming, so start the swim where it will come round to that moment just as he arrives.
		Anim()->Play(Swim, true, 1.f, 0.4f, FMath::Fmod(SwimLoop * 2.f - ClosingSeconds, SwimLoop));
		Play(RoarSound, Body->GetBoneLocation(TEXT("head")));
		break;
	}
	case EGRChase::Attacking:
		Anim()->Play(Moves[Move], false, 1.f, 0.15f);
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
		// He reels away from you: outwards, and much slower than you. From here his brain takes over again.
		const FVector Away = (P - R->GetEyes()->GetComponentLocation()).GetSafeNormal(0.01, FVector::UpVector);
		V = R->GetVelocity() * 0.45 + Away * 1100.0;
	}
	Play(RoarSound, Body->GetBoneLocation(TEXT("head")), 0.9f, 1.25f);      // a higher cry: that hurt
	UE_LOG(LogTemp, Display, TEXT("CHASER: you beat %s, %.2f s before it landed"), HalfsongMoves[Move].Name, UntilHit());
	Mind = EMind::Fly;
	MindFor = 0.f;
	Spot = ESpot::Behind;
	SpotFor = 0.f;
	bClose = bPounce = false;
	Rest = RestAfterFight;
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
	Play(SnapSound, Body->GetBoneLocation(TEXT("head")));
	R->Buzz(0, 1.f);
	R->Buzz(1, 1.f);
	// Fade to black, go back to the start, fade in. In VR a sudden jump without the fade is horrible.
	if (APlayerController* C = R->GetPlayerController(); C && C->PlayerCameraManager) C->PlayerCameraManager->StartCameraFade(0.f, 1.f, 0.35f, FLinearColor::Black, false, true);
	FTimerHandle T;
	GetWorldTimerManager().SetTimer(T, [this]()
	{
		AGrappleRig* Rg = Rig.Get();
		if (!Rg) return;
		Rg->EndRun();
		if (APlayerController* C = Rg->GetPlayerController(); C && C->PlayerCameraManager) C->PlayerCameraManager->StartCameraFade(1.f, 0.f, 0.6f, FLinearColor::Black, false, false);
		Go(EGRChase::Waiting);
	}, 0.45f, false);
}

// ======================================================================= THE HUNT: how near does he want to be?
void AGRChaser::Stumble(const TCHAR* Why)
{
	if (State != EGRChase::Hunting || SinceStumble < 1.5f) return;      // one mistake counts once
	++Stumbles;
	SinceStumble = 0.f;
	Calm = 0.f;
	const bool bAgain = bClose && CloseFor > 1.5f && Rest <= 0.f;
	UE_LOG(LogTemp, Display, TEXT("CHASER: stumble (%s), he is %.0f m away: %s"), Why, Gap / 100.f, bAgain ? TEXT("he attacks") : TEXT("he closes in"));
	if (bAgain) { bPounce = true; return; }
	if (!bClose) { bClose = true; CloseFor = 0.f; }
	Spot = ESpot::Behind;
	SpotFor = 0.f;
	Play(SnapSound, Body->GetBoneLocation(TEXT("head")));
}

void AGRChaser::Hunt(float DeltaSeconds, double Far)
{
	AGrappleRig* R = Rig.Get();
	const FVector Going = R->GetVelocity();
	SinceStumble += DeltaSeconds;
	Rest -= DeltaSeconds;
	YourSpeed = FMath::FInterpTo(YourSpeed, static_cast<float>(Going.X), DeltaSeconds, 0.7f);

	// Did you stumble? 1: you lost a lot of speed in one frame, so you hit something.
	if (DeltaSeconds < 0.06f && LastGoing.Size() > 1100.0 && LastGoing.Size() - Going.Size() > 650.0) Stumble(TEXT("you hit a rock"));
	LastGoing = Going;
	// 2: you landed and stand about.
	Landed = R->IsGrounded() ? Landed + DeltaSeconds : 0.f;
	if (Landed > 1.f) { Stumble(TEXT("you stand about")); Landed = -1.5f; }
	// 3: you hang there with hardly any speed along the route.
	Slow = YourSpeed < 650.f ? Slow + DeltaSeconds : 0.f;
	if (Slow > 2.5f) { Stumble(TEXT("you are too slow")); Slow = 0.f; }

	// Clean swinging shakes him off your shoulder.
	CloseFor += DeltaSeconds;
	Calm = (YourSpeed > 950.f && Landed <= 0.f) ? Calm + DeltaSeconds : 0.f;
	if (bClose && !bPounce && Calm > CalmSeconds) { bClose = false; UE_LOG(LogTemp, Display, TEXT("CHASER: you shook him off")); }

	// Now and then he attacks without a stumble.
	if (Far > NextPounce && Rest <= 0.f) bPounce = true;
	if (!bPounce) { Patience = 0.f; return; }
	bClose = true;
	Patience += DeltaSeconds;
	const bool bHere = Gap < 3000.f || Forced >= 0;
	bool bBirds = false;
	for (TActorIterator<AGRRushWaves> It(GetWorld()); It; ++It) bBirds = bBirds || It->GetNearest() < 50.f;
	if (!bHere || (bBirds && Patience < 9.f) || (R->IsGrounded() && Patience < 5.f)) return;
	const int32 Next = Draw(Patience > 9.f);      // waits for room; after 9 seconds he comes anyway
	if (Next < 0) return;
	bPounce = false;
	Move = LastMove = Next;
	Stand = Place(Move);
	NextPounce = Far + FMath::Lerp(static_cast<double>(PounceEvery), 35000.0, FMath::Clamp(Far / 300000.0, 0.0, 1.0)) * FMath::FRandRange(0.8f, 1.2f);
	Go(EGRChase::Closing);
}

// ======================================================================= HIS BRAIN
FVector AGRChaser::GoalNow() const
{
	// The spot he wants his SHOULDERS to be, in the world. His nose is 12.6 m ahead of them.
	const AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FQuat Way = FRotationMatrix::MakeFromXZ(Travel, FVector::UpVector).ToQuat();
	const double Want = bClose ? CloseGap : FMath::GetMappedRangeValueClamped(FVector2D(700.0, 2300.0), FVector2D(SlowGap, FastGap), static_cast<double>(YourSpeed));
	switch (Spot)
	{
	case ESpot::Left:
	case ESpot::Right:      // beside you and a little ahead, far enough to be seen whole
		return Eyes + Way.RotateVector(FVector(500.0 + SpotHigh, (Spot == ESpot::Left ? -1.0 : 1.0) * (1900.0 + FMath::Abs(SpotSide)), SpotHigh));
	case ESpot::Above:      // over your head: his shadow falls on you
		return Eyes + Way.RotateVector(FVector(700.0, SpotSide * 0.5, 1700.0));
	default:
		return Eyes + Way.RotateVector(FVector(-Want - NoseAhead * BodyScale, SpotSide * (bClose ? 0.5 : 1.0), (bClose ? 260.0 : 500.0) + SpotHigh));
	}
}

void AGRChaser::Think(float DeltaSeconds)
{
	AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();

	// Change his mind about the spot every few seconds. Close by he stays behind you, but weaves from shoulder to shoulder.
	SpotFor += DeltaSeconds;
	if (SpotFor > SpotTime)
	{
		SpotFor = 0.f;
		const float Dice = FMath::FRand();
		Spot = bClose || State != EGRChase::Hunting || Rest > 3.f ? ESpot::Behind : Dice < 0.38f ? ESpot::Behind : Dice < 0.63f ? ESpot::Left : Dice < 0.88f ? ESpot::Right : ESpot::Above;
		SpotTime = bClose ? FMath::FRandRange(1.4f, 2.6f) : Spot == ESpot::Above ? 3.f : FMath::FRandRange(3.5f, 6.5f);
		SpotSide = FMath::FRandRange(-1.f, 1.f) * 800.0;
		SpotHigh = FMath::FRandRange(-250.f, 350.f);
	}
	FVector Goal = GoalNow();
	MindFor += DeltaSeconds;
	TimeIn[static_cast<int32>(Mind)] += DeltaSeconds;

	switch (Mind)
	{
	case EMind::Fly:
		Fly(DeltaSeconds, Goal);
		LookAgain -= DeltaSeconds;
		if (State == EGRChase::Hunting && MindFor > 0.5f && LookAgain <= 0.f)
		{
			LookAgain = 0.25f;
			if (FMath::FRand() < RockLove) PickRock(Goal);
		}
		break;

	case EMind::Leap:
	{
		// A leap is one smooth curve from where he is to the rock, decided once. (A "Hermite curve": it knows the start and end, and the speed at both.)
		const float T = FMath::Min(1.f, MindFor / LeapTime);
		const FVector Before = P;
		P = FMath::CubicInterp(LeapP, LeapV * LeapTime, Aim, AimV * LeapTime, static_cast<double>(T));
		if (DeltaSeconds > 0.0001f) V = (P - Before) / DeltaSeconds;
		Top = FMath::Lerp(LeapTop, AimTop, static_cast<double>(FMath::SmoothStep(0.25f, 0.95f, T))).GetSafeNormal(0.01, AimTop);
		if (T >= 1.f)
		{
			// LANDED. Eleven tonnes of dragon on one rock.
			V = AimV;
			Top = AimTop;
			Mind = EMind::Run;
			MindFor = 0.f;
			++Landings;
			Thump(P - Top * HisShoulders.Z * BodyScale, Top, 1.f);
			Anim()->Play(Gallop, true, 0.6f, 0.22f);
		}
		break;
	}
	case EMind::Run:
		Run(DeltaSeconds, Goal);
		break;
	}

	// Lost? If he is far off and you aren't looking, he picks up your trail again well behind you.
	const double Off = FVector::Dist(P, Eyes);
	Hidden = Off > 14000.0 || (InRock > 1.5f && Off > 4000.0) ? Hidden + DeltaSeconds : 0.f;
	if (Hidden > 1.f && FVector::DotProduct(P - Eyes, R->GetEyes()->GetForwardVector()) < 0.0)
	{
		P = Eyes - Travel * 7000.0 + FVector(0.0, 0.0, 1500.0);
		V = R->GetVelocity();
		Nose = Travel;
		Top = FVector::UpVector;
		Path.Reset();
		Mind = EMind::Fly;
		MindFor = Hidden = InRock = 0.f;
		Anim()->Play(Swim, true, 1.f, 0.05f);
	}
}

void AGRChaser::Fly(float DeltaSeconds, const FVector& Goal)
{
	const AGrappleRig* R = Rig.Get();
	// Your own speed, plus enough to close the distance to the spot he wants.
	FVector Want = R->GetVelocity() * 0.85 + (Goal - P) * (bClose ? 1.5 : 0.95);
	Want = Want.GetClampedToMaxSize(FMath::Max(static_cast<double>(TopSpeed), R->GetVelocity().Size() + 1500.0));
	// He never stops dead or flies backwards: a body this long has to keep moving.
	if (FVector::DotProduct(Want, Travel) < 500.0) Want += Travel * (500.0 - FVector::DotProduct(Want, Travel));

	// ROCK AHEAD? Feel along the way he wants to go. If it's blocked, try ways round it and take the one that bends his course least.
	const FVector Way = Want.GetSafeNormal(0.01, Nose);
	const double Ahead = FMath::Max(1500.0, V.Size() * 0.9) + NoseAhead * BodyScale * 0.5;
	if (!Clear(P, P + Way * Ahead, 260.f * BodyScale))
	{
		const FVector Right = FVector::CrossProduct(FVector::UpVector, Way).GetSafeNormal(0.01, FVector::RightVector), Up = FVector::CrossProduct(Way, Right);
		FVector Best = (Way + Up * 1.5).GetSafeNormal();
		double BestCost = 1e9;
		for (const double Bend : { 0.35, 0.8, 1.6 })
		{
			for (int32 k = 0; k < 8; ++k)
			{
				const double A = k * UE_TWO_PI / 8.0;
				const FVector Try = (Way + (Right * FMath::Cos(A) + Up * FMath::Sin(A)) * Bend).GetSafeNormal();
				const double Cost = Bend - 0.6 * FVector::DotProduct(Try, V.GetSafeNormal()) - 0.15 * Try.Z;      // near the old course, and rather up than down
				if (Cost < BestCost && Clear(P, P + Try * Ahead, 260.f * BodyScale)) { BestCost = Cost; Best = Try; }
			}
			if (BestCost < 1e8) break;
		}
		Want = Best * Want.Size();
	}
	// He is heavy: his speed can only change so fast. This is what makes him swing wide and never turn on the spot.
	const FVector Push = (Want - V).GetClampedToMaxSize(Strength * DeltaSeconds);
	V += Push;
	P += V * DeltaSeconds;

	// Lean into the bend like an aeroplane.
	const FVector Pull = DeltaSeconds > 0.0001f ? Push / DeltaSeconds : FVector::ZeroVector;
	const FVector Side = Pull - V.GetSafeNormal() * FVector::DotProduct(Pull, V.GetSafeNormal());
	Top = FMath::VInterpTo(Top, (FVector::UpVector + FVector(Side.X, Side.Y, 0.0) / 3800.0).GetSafeNormal(), DeltaSeconds, 2.5f).GetSafeNormal(0.01, FVector::UpVector);
}

bool AGRChaser::PickRock(const FVector& Goal)
{
	// Feel about for rock a leap away: some feelers go down, some to the sides, all of them forwards. Take the rock nearest to where he wants to be.
	const AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FQuat Way = FRotationMatrix::MakeFromXZ(Travel, FVector::UpVector).ToQuat();
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRChaserRock), false, this);
	Q.AddIgnoredActor(R);
	if (const APlayerController* C = R->GetPlayerController()) Q.AddIgnoredActor(C->GetPawn());
	const double High = HisShoulders.Z * BodyScale;
	double Best = 1e9;
	float BestTime = 1.f;
	for (int32 k = 0; k < 16; ++k)
	{
		const FVector Start = P + V * FMath::FRandRange(0.35f, 1.1f) + Way.RotateVector(FVector(0.0, 0.0, 500.0));
		const double A = FMath::FRandRange(-2.3f, 2.3f);                            // 0 = straight down, +-1.57 = sideways
		const FVector Feel = Way.RotateVector(FVector(FMath::FRandRange(0.f, 0.9f), FMath::Sin(A), -FMath::Cos(A))).GetSafeNormal();
		FHitResult H;
		if (!GetWorld()->LineTraceSingleByChannel(H, Start, Start + Feel * 3800.0, ECC_Visibility, Q) || H.bStartPenetrating) continue;
		const FVector Up = H.ImpactNormal;
		if (Up.Z < -0.35) continue;                                                   // not hanging upside down under a rock
		const FVector At = H.ImpactPoint + Up * High;
		const FVector Go = At - P;
		const double Dist = Go.Size();
		if (Dist < 900.0 || Dist > 5200.0 || FVector::DotProduct(Go, V) < 0.25 * Dist * V.Size()) continue;      // too near, too far, or he'd have to turn round
		if (FVector::Dist(At, Eyes) < 1500.0) continue;                               // never onto your head
		const float Time = FMath::Clamp(static_cast<float>(Dist / FMath::Max(1900.0, V.Size() * 1.05)), 0.45f, 1.7f);
		const double Cost = FVector::Dist(At, Goal + R->GetVelocity() * Time) + (Up.Z < 0.4 ? 500.0 : 0.0);
		if (Cost > 4200.0 || Cost >= Best) continue;
		if (!Clear(P, At + Up * 60.0, 180.f * BodyScale)) continue;                   // is the way there free?
		const FVector Along = FVector::VectorPlaneProject(R->GetVelocity().GetSafeNormal(0.01, Travel) + Travel, Up).GetSafeNormal(0.01, Travel);
		Best = Cost;
		BestTime = Time;
		Aim = At;
		AimTop = Up;
		AimV = Along * FMath::Clamp(R->GetVelocity().Size(), 1100.0, 3000.0);
	}
	if (Best > 1e8) return false;
	LeapP = P;
	LeapV = V;
	LeapTop = Top;
	LeapTime = BestTime;
	Mind = EMind::Leap;
	MindFor = 0.f;
	Play(WingSound, P, 1.f, 0.9f);
	return true;
}

void AGRChaser::Run(float DeltaSeconds, const FVector& Goal)
{
	const AGrappleRig* R = Rig.Get();
	// Along the rock, towards his spot, at about your speed. Behind? Faster. Ahead? Slower.
	const FVector To = Goal + R->GetVelocity() * 0.5 - P;
	const FVector Along = FVector::VectorPlaneProject(To.GetSafeNormal(0.01, Travel) + Travel * 1.2, Top).GetSafeNormal(0.01, Nose);
	const double Fast = FMath::Clamp(R->GetVelocity().Size() + FVector::DotProduct(To, Travel) * 0.8, 1000.0, static_cast<double>(TopSpeed) * 0.9);
	V += (Along * Fast - V).GetClampedToMaxSize(Strength * 1.3 * DeltaSeconds);
	V = FVector::VectorPlaneProject(V, Top);
	const FVector Next = P + V * DeltaSeconds;
	const double High = HisShoulders.Z * BodyScale;

	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRChaserFeet), false, this);
	Q.AddIgnoredActor(R);
	if (const APlayerController* C = R->GetPlayerController()) Q.AddIgnoredActor(C->GetPawn());
	FHitResult H;
	const bool bRock = GetWorld()->LineTraceSingleByChannel(H, Next + Top * 150.0, Next - Top * (High + 420.0), ECC_Visibility, Q) && !H.bStartPenetrating;
	const bool bWall = !Clear(P, P + V.GetSafeNormal() * (700.0 * BodyScale), 150.f * BodyScale);      // something in front of his chest
	if (!bRock || bWall || FVector::DotProduct(H.ImpactNormal, Top) < 0.3 || MindFor > RunSeconds || State != EGRChase::Hunting)
	{
		KickOff(bWall ? Top * 900.0 : FVector::ZeroVector);      // the rock ends, or he has had enough of it
		return;
	}
	Top = FMath::VInterpTo(Top, H.ImpactNormal, DeltaSeconds, 7.f).GetSafeNormal(0.01, Top);
	P = FMath::VInterpTo(Next, H.ImpactPoint + Top * High, DeltaSeconds, 12.f);
	Anim()->SetSpeed(FMath::Clamp(static_cast<float>(V.Size()) / 2700.f, 0.45f, 1.05f));
}

void AGRChaser::KickOff(const FVector& Extra)
{
	Thump(P - Top * HisShoulders.Z * BodyScale, Top, 0.7f);
	V += Top * 900.0 + Extra + Travel * 250.0;
	Mind = EMind::Fly;
	MindFor = 0.f;
	LookAgain = 0.1f;
	Anim()->Play(Swim, true, 1.f, 0.35f, FMath::FRandRange(0.f, 4.f));
	Play(WingSound, P);
	Wing = 0.9f;
}

// ======================================================================= HIS BODY
void AGRChaser::Put(float DeltaSeconds)
{
	const AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	if (State == EGRChase::Hunting || State == EGRChase::FallingBack)
	{
		// His brain decides. He points the way he moves, but he can't spin on the spot.
		const FVector Way = V.GetSafeNormal(0.01, Nose);
		Nose = FMath::VInterpTo(Nose, Way, DeltaSeconds, 5.f).GetSafeNormal(0.01, Way);
		const FQuat Turn = Facing(Nose, Top);
		Body->SetWorldLocationAndRotation(P - Turn.RotateVector(HisShoulders * BodyScale) + Shove, Turn);
		return;
	}
	// Coming alongside and attacking: now he flies WITH you, so the fight is steady and fair.
	const FQuat Way = Travel.Rotation().Quaternion();
	FVector Here = Stand;
	FQuat Turn = Way * NoseForward;
	if (State == EGRChase::Closing)
	{
		// He swings OUT to the side first and comes in beside you, never straight through you.
		const float T = FMath::SmoothStep(0.f, 1.f, FMath::Clamp(Clock / ClosingSeconds, 0.f, 1.f));
		const double Side = FMath::Abs(Stand.Y) > 50.0 ? FMath::Sign(Stand.Y) : 1.0;
		const double Out = FMath::Sin(T * PI) * 1100.0 * BodyScale;
		Here = FMath::Lerp(From, Stand, static_cast<double>(T)) + FVector(0.0, Side * Out, Stand.Z < -400.0 ? -Out * 0.4 : 0.0);
		Turn = FQuat::Slerp(FromTurn, Turn, FMath::SmoothStep(0.f, 0.8f, T));
	}
	Body->SetWorldLocationAndRotation(Eyes + Way.RotateVector(Here) + Shove, Turn);
	// Tell his brain where he is now, so it can take over smoothly afterwards.
	const FVector Before = P;
	P = Body->GetComponentLocation() + Turn.RotateVector(HisShoulders * BodyScale);
	if (DeltaSeconds > 0.0001f) V = (P - Before) / DeltaSeconds;
	Nose = Turn.RotateVector(FVector(0.0, -1.0, 0.0));
	Top = Turn.RotateVector(FVector::UpVector);
}

void AGRChaser::KeepOff()
{
	// THE COMFORT RULE, made certain: if any joint is nearer to your eyes than KeepAway, move ALL of him aside by what is missing.
	// (Hair and whiskers may drift closer.) The shove fades away again slowly, so he never jumps back.
	const FVector Eyes = Rig->GetEyes()->GetComponentLocation();
	Shove *= FMath::Exp(-1.2f * GetWorld()->GetDeltaSeconds());
	if (FVector::Dist(P, Eyes) > 6000.0) return;
	for (int32 Try = 0; Try < 4; ++Try)
	{
		double Closest = 1e9;
		FVector Who = FVector::ZeroVector;
		for (const FName& N : Hard)
		{
			const FVector B = Body->GetBoneLocation(N);
			if (const double D = FVector::Dist(B, Eyes); D < Closest) { Closest = D; Who = B; }
		}
		if (Closest >= KeepAway || Try == 3) { NearestEver = FMath::Min(NearestEver, static_cast<float>(Closest)); break; }
		const FVector Aside = (Who - Eyes).GetSafeNormal(0.01, FVector::UpVector) * (KeepAway - Closest + 1.0);
		Shove += Aside;
		Body->AddWorldOffset(Aside);
	}
}

void AGRChaser::ShowBody(float DeltaSeconds)
{
	const FVector Eyes = Rig->GetEyes()->GetComponentLocation();
	// Write down his trail: a point every 35 cm, the newest first.
	if (Path.Num() == 0) for (int32 i = 0; i < 120; ++i) Path.Add(P - Nose * PathStep * BodyScale * i);
	while (FVector::Dist(P, Path[0]) > PathStep * BodyScale)
	{
		const FVector Step = (P - Path[0]).GetSafeNormal() * PathStep * BodyScale;
		Path.Insert(Path[0] + Step, 0);
		if (Path.Num() > 130) Path.Pop();
	}
	// In an attack his body does exactly what the attack says, so the trail and the look fade out. The neck stays straight for the roar blast too.
	const bool bFree = State == EGRChase::Hunting || State == EGRChase::FallingBack || (State == EGRChase::Closing && Clock < ClosingSeconds * 0.45f);
	TrailOn = FMath::FInterpConstantTo(TrailOn, bFree ? 1.f : 0.f, DeltaSeconds, bFree ? 0.9f : 1.1f);
	LookOn = FMath::FInterpConstantTo(LookOn, State == EGRChase::Hunting && Gap < 7000.f ? 0.8f : 0.f, DeltaSeconds, 1.3f);

	UGRDragonAnim* A = Anim();
	const FQuat Mine = Body->GetComponentQuat();
	A->Pose.Trail.SetNum(56);
	for (int32 i = 0; i < 56; ++i)      // one direction for every 70 cm of him = two steps of the trail
	{
		const int32 K = FMath::Min(i * 2, Path.Num() - 5);
		const FVector Way = (Path[FMath::Max(0, K - 2)] - Path[K + 3]).GetSafeNormal(0.001, Nose);      // over 1.7 m, so small jitters don't show
		A->Pose.Trail[i] = Mine.UnrotateVector(Way);
	}
	A->Pose.TrailAmount = FMath::SmoothStep(0.f, 1.f, TrailOn);
	// Look at you, but never further round than a neck can turn (about 100 degrees).
	FVector See = Mine.UnrotateVector((Eyes - Body->GetBoneLocation(TEXT("neck12"))).GetSafeNormal());
	const FVector Ahead(0.0, -1.0, 0.0);
	if (See.Y > 0.17) See = FVector(See.X, 0.17, See.Z).GetSafeNormal(0.01, Ahead);
	A->Pose.Look = FMath::VInterpTo(A->Pose.Look, See, DeltaSeconds, 3.5f).GetSafeNormal(0.01, Ahead);
	A->Pose.LookAmount = LookOn;
	A->Advance(DeltaSeconds);

	// For the report: is his neck or chest inside a rock?
	if (State == EGRChase::Hunting)
	{
		++Frames;
		for (const TCHAR* N : { TEXT("head"), TEXT("back10"), TEXT("back30") })      // could you see any of him without turning round?
		{
			const FVector To = Body->GetBoneLocation(N) - Eyes;
			if (To.Size() < 9000.0 && FVector::DotProduct(To.GetSafeNormal(), Travel) > 0.64) { ++SeenFrames; break; }
		}
		const bool bIn = !Clear(P, P + FVector(0.0, 0.0, 1.0), 60.f) || !Clear(Body->GetBoneLocation(TEXT("neck12")), Body->GetBoneLocation(TEXT("neck12")) + FVector(0.0, 0.0, 1.0), 40.f);
		InRockFrames += bIn ? 1 : 0;
		InRock = bIn ? InRock + DeltaSeconds : 0.f;
	}
}

// ======================================================================= BREATH, FEET AND STONES
void AGRChaser::AddPuff(const FVector& At, const FVector& Go, float Life, float Small, float Big, float Thick, const FLinearColor& Colour, const FVector& With)
{
	FGRPuff& X = Puff[NextPuff];
	X.At = At; X.Go = Go; X.With = With; X.Age = 0.f; X.Life = Life; X.Small = Small; X.Big = Big; X.Thick = Thick; X.Spin = FMath::FRandRange(0.f, 360.f);
	if (PuffSkins[NextPuff]) PuffSkins[NextPuff]->SetVectorParameterValue(TEXT("Tint"), Colour);
	NextPuff = (NextPuff + 1) % PuffCount;
}

void AGRChaser::AddStones(const FVector& At, const FVector& Up, int32 HowMany, float Push)
{
	for (int32 i = 0; i < HowMany; ++i)
	{
		FGRStone& X = Stone[NextStone];
		UStaticMeshComponent* S = Stones[NextStone];
		const double Size = FMath::FRandRange(14.f, 55.f) / FMath::Max(1.0, S->GetStaticMesh() ? S->GetStaticMesh()->GetBounds().SphereRadius : 50.0);
		S->SetWorldScale3D(FVector(Size, Size * FMath::FRandRange(0.6f, 1.1f), Size * FMath::FRandRange(0.6f, 1.f)));
		X.At = At + FMath::VRand() * 140.0;
		X.Go = (Up + FMath::VRand() * 0.9).GetSafeNormal() * FMath::FRandRange(0.3f, 1.f) * Push;
		X.Turn = FMath::VRand() * FMath::FRandRange(90.f, 420.f);
		X.Age = 0.f;
		NextStone = (NextStone + 1) % StoneCount;
	}
}

void AGRChaser::Thump(const FVector& Where, const FVector& Up, float Big)
{
	AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const double Off = FVector::Dist(Where, Eyes);
	Play(Big > 0.85f ? LandSound : StompSound, Where, 0.55f + 0.45f * Big, Big > 0.85f ? 1.f : 1.1f - 0.2f * Big);
	if (Big > 0.85f) Play(RubbleSound, Where, 0.7f);
	// You feel it in your hands, less and less up to 45 m away.
	const float Felt = FMath::Square(1.f - FMath::Clamp(static_cast<float>(Off) / 4500.f, 0.f, 1.f)) * (0.35f + 0.6f * Big);
	if (Felt > 0.05f) { R->Buzz(0, Felt); R->Buzz(1, Felt); }
	if (Off > 11000.0) return;
	const FVector Flat = FVector::CrossProduct(Up, FMath::VRand()).GetSafeNormal(0.01, FVector::RightVector);
	const int32 Dust = Big > 0.6f ? 7 : 2;
	for (int32 i = 0; i < Dust; ++i)      // a ring of dust, pushed outwards along the rock
	{
		const FVector Out = Flat.RotateAngleAxis(i * 360.0 / Dust, Up);
		AddPuff(Where + Out * 90.0 + Up * 50.0, Out * 520.0 * Big + Up * 130.0, 1.1f + 0.7f * Big, 130.f + 130.f * Big, 300.f + 420.f * Big, 0.55f, FLinearColor(0.42f, 0.35f, 0.27f));
	}
	if (Big > 0.6f) AddStones(Where + Up * 30.0, Up, Big > 0.85f ? 9 : 5, 900.f);
	// A heavy landing near you shakes stones loose from any roof over your head. They fall in FRONT of you, never on you.
	if (Big > 0.85f && Off < 4000.0)
	{
		FHitResult H;
		FCollisionQueryParams Q(SCENE_QUERY_STAT(GRChaserRoof), false, this);
		Q.AddIgnoredActor(R);
		const FVector Ahead = Eyes + R->GetVelocity() * 0.7 + Travel * 900.0;
		if (GetWorld()->LineTraceSingleByChannel(H, Ahead, Ahead + FVector(0.0, 0.0, 2600.0), ECC_Visibility, Q))
		{
			AddStones(H.ImpactPoint - FVector(0.0, 0.0, 60.0), FVector(0.0, 0.0, -1.0), 7, 150.f);
			AddPuff(H.ImpactPoint - FVector(0.0, 0.0, 80.0), FVector(0.0, 0.0, -160.0), 1.8f, 150.f, 420.f, 0.4f, FLinearColor(0.42f, 0.35f, 0.27f));
		}
	}
}

void AGRChaser::Feel(float DeltaSeconds)
{
	AGrappleRig* R = Rig.Get();
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FVector Mouth = Body->GetBoneLocation(TEXT("head")) + (Body->GetBoneLocation(TEXT("head")) - Body->GetBoneLocation(TEXT("neck22"))).GetSafeNormal() * 90.0 * BodyScale;

	// BREATH. In for 1.2 s, out for 1.8 s. When he is right behind you, it is hot mist rolling past both sides of your head.
	Breath -= DeltaSeconds * (bClose ? 1.15f : 0.85f);
	if (Breath <= 0.f)
	{
		bBreathingOut = !bBreathingOut;
		Breath = bBreathingOut ? 1.8f : 1.2f;
		if (Gap < 6000.f) Play(bBreathingOut ? BreathOut : BreathIn, Mouth, bBreathingOut ? 1.f : 0.6f, 0.95f);
		if (bBreathingOut && Gap < 1300.f) { const float S = 0.28f * (1.f - Gap / 1300.f) + 0.08f; R->Buzz(0, S); R->Buzz(1, S); }
	}
	PuffWait -= DeltaSeconds;
	if (bBreathingOut && Breath > 0.7f && PuffWait <= 0.f && Gap < 5000.f)
	{
		PuffWait = 0.09f;
		const FVector Out = (Body->GetBoneLocation(TEXT("head")) - Body->GetBoneLocation(TEXT("neck22"))).GetSafeNormal();
		// The mist travels along WITH you and rolls forwards past your head. (Mist that stopped in the air was gone at once: you fly 16 m a second.)
		AddPuff(Mouth, Out * 1150.0 + FMath::VRand() * 190.0, 1.7f, 45.f, 260.f, 0.5f, FLinearColor(0.92f, 0.94f, 0.97f), R->GetVelocity() * 0.96);
	}

	// WINGBEATS, only in the air.
	Wing -= DeltaSeconds;
	if (Mind != EMind::Run && Wing <= 0.f) { Wing = 1.05f; if (Gap < 9000.f) Play(WingSound, Body->GetBoneLocation(TEXT("neck01")), 0.8f); }

	// FOOTFALLS. Not a timer: the sound comes when his foot really stops going down and starts going up again.
	static const FName Feet[4] = { TEXT("hand_L"), TEXT("hand_R"), TEXT("foot_L"), TEXT("foot_R") };
	for (int32 i = 0; i < 4; ++i)
	{
		FootWait[i] -= DeltaSeconds;
		const FVector At = Body->GetBoneLocation(Feet[i]);
		const float High = static_cast<float>(FVector::DotProduct(At - (P - Top * HisShoulders.Z * BodyScale), Top));
		if (Mind == EMind::Run && State == EGRChase::Hunting && FootWait[i] <= 0.f && FootWas[i] < LastFoot[i] && High > FootWas[i] && FootWas[i] < 230.f * BodyScale)
		{
			FootWait[i] = 0.3f;
			++Footfalls;
			Thump(At - Top * 60.0, Top, i < 2 ? 0.5f : 0.4f);
		}
		LastFoot[i] = FootWas[i];
		FootWas[i] = High;
	}

	// HIS SONG comes from his head, and grows as he nears.
	Song->SetWorldLocation(Mouth);
	Song->SetVolumeMultiplier(bClose ? 0.35f : 0.7f);      // close by you hear the breath instead
	if (!Song->IsPlaying() && State == EGRChase::Hunting) Song->Play();
}

void AGRChaser::Drift(float DeltaSeconds)
{
	const FVector Eyes = Rig->GetEyes()->GetComponentLocation();
	for (int32 i = 0; i < PuffCount; ++i)
	{
		FGRPuff& X = Puff[i];
		UStaticMeshComponent* S = Puffs[i];
		const bool bOn = X.Age < X.Life;
		if (S->IsVisible() != bOn) S->SetVisibility(bOn);
		if (!bOn) continue;
		X.Age += DeltaSeconds;
		X.Go *= FMath::Exp(-1.6f * DeltaSeconds);                            // the air slows it down
		X.At += (X.Go + X.With) * DeltaSeconds;
		// It parts round your head: a puff that comes within 1.1 m is pushed to the side, so your eyes stay clear.
		if (const FVector D = X.At - Eyes; D.Size() < 110.0) X.At = Eyes + D.GetSafeNormal(0.01, FVector::RightVector) * 110.0;
		const float T = FMath::Clamp(X.Age / X.Life, 0.f, 1.f);
		const float Size = FMath::Lerp(X.Small, X.Big, FMath::Sqrt(T)) / 50.f;      // the sheet is 1 m wide
		const FVector Face = (Eyes - X.At).GetSafeNormal(0.01, FVector::UpVector);
		S->SetWorldLocationAndRotation(X.At, FQuat(Face, FMath::DegreesToRadians(X.Spin + 25.f * X.Age)) * FRotationMatrix::MakeFromZ(Face).ToQuat());
		S->SetWorldScale3D(FVector(Size, Size, 1.f));
		if (PuffSkins[i]) PuffSkins[i]->SetScalarParameterValue(TEXT("Fade"), X.Thick * FMath::SmoothStep(0.f, 0.12f, T) * (1.f - T) * FMath::SmoothStep(90.f, 320.f, static_cast<float>(FVector::Dist(X.At, Eyes))));
	}
	for (int32 i = 0; i < StoneCount; ++i)
	{
		FGRStone& X = Stone[i];
		UStaticMeshComponent* S = Stones[i];
		const bool bOn = X.Age < 3.f && S->GetStaticMesh();
		if (S->IsVisible() != bOn) S->SetVisibility(bOn);
		if (!bOn) continue;
		X.Age += DeltaSeconds;
		X.Go.Z -= 980.0 * DeltaSeconds;
		X.At += X.Go * DeltaSeconds;
		S->SetWorldLocationAndRotation(X.At, FRotator(X.Turn.X * X.Age, X.Turn.Y * X.Age, X.Turn.Z * X.Age));
	}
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
	if ((Far < 300.0 || bAsleep) && State != EGRChase::Waiting && State != EGRChase::Won) Go(EGRChase::Waiting);      // you fell, and are back at the start

	// Which way are you going? Smoothed a lot, so one swing doesn't throw a 46 m dragon about.
	const FVector Going = R->GetVelocity();
	FVector Want = Going.Size() > 300.0 ? Going.GetSafeNormal() : Travel;
	Want.Z = FMath::Clamp(Want.Z, -0.25, 0.25);
	Travel = FMath::VInterpTo(Travel, Want.GetSafeNormal(), DeltaSeconds, State == EGRChase::Attacking ? 0.7f : 1.2f).GetSafeNormal();

	Clock += DeltaSeconds;
	switch (State)
	{
	case EGRChase::Waiting:
		if (Far > 600.0 && !bAsleep)
		{
			// THE START, like Temple Run: your first step off the island, and he bursts out behind you.
			bClose = true;
			CloseFor = Calm = SinceStumble = Slow = Landed = 0.f;
			Rest = 6.f;
			YourSpeed = 1500.f;
			NextPounce = FirstPounce;
			P = Eyes - Travel * (4200.0 + NoseAhead) + FVector(0.0, 0.0, 1400.0);
			V = Going + Travel * 1700.0;
			Nose = Travel;
			Top = FVector::UpVector;
			Path.Reset();
			Shove = FVector::ZeroVector;
			Mind = EMind::Fly;
			Spot = ESpot::Behind;
			MindFor = SpotFor = Hidden = InRock = 0.f;
			TrailOn = 1.f;
			Anim()->Play(Swim, true, 1.f, 0.05f);
			Go(EGRChase::Hunting);
			Play(RoarSound, P);
		}
		Drift(DeltaSeconds);
		return;

	case EGRChase::Hunting:
		Think(DeltaSeconds);
		Hunt(DeltaSeconds, Far);      // may start an attack
		break;

	case EGRChase::Closing:
		if (Clock >= ClosingSeconds) Go(EGRChase::Attacking);
		break;

	case EGRChase::Attacking:
		if (!bGrowled && UntilHit() < 0.75f) { bGrowled = true; Play(StrikeSound, Part()); }
		if (UntilHit() < -OpenAfter) { if (bTestSafe) Beat_(); else Lose(); }
		break;

	case EGRChase::FallingBack:
		Think(DeltaSeconds);
		if (Clock >= HalfsongMoves[Move].Length) { Anim()->Play(Swim, true, 1.f, 0.4f, FMath::Fmod(HalfsongMoves[Move].Length, SwimLoop)); Go(EGRChase::Hunting); }
		break;

	case EGRChase::Won:
		break;
	}
	Put(DeltaSeconds);
	KeepOff();
	ShowBody(DeltaSeconds);
	Gap = static_cast<float>(FVector::Dist(Body->GetBoneLocation(TEXT("head")), Eyes));
	Feel(DeltaSeconds);
	Drift(DeltaSeconds);

	// His heartbeat... yours, really. From 20 m, faster and stronger the nearer he is.
	if (State == EGRChase::Hunting && Gap < 2000.f)
	{
		const float Close = 1.f - Gap / 2000.f;
		Beat -= DeltaSeconds;
		if (Beat <= 0.f) { Beat = FMath::Lerp(1.1f, 0.5f, Close); R->Buzz(0, 0.08f + 0.16f * Close); R->Buzz(1, 0.08f + 0.16f * Close); }
	}

	// THE LIGHTS. Red on the part that is coming while he winds up; white when it's time to hit it.
	const FVector Coming = Part();
	if (State == EGRChase::Attacking)
	{
		const float Up = FMath::Clamp(Clock / 0.5f, 0.f, 1.f);
		Lamp->SetWorldLocation(Coming + (Eyes - Coming).GetSafeNormal() * 150.0);      // between you and him, so it lights the side you see
		Lamp->SetLightColor(IsOpen() ? FLinearColor(1.f, 0.95f, 0.9f) : FLinearColor(1.f, 0.05f, 0.02f));
		Lamp->SetIntensity(Up * (IsOpen() ? LampWhite : LampRed) * 1.8f);
	}
	const FVector Chest = Body->GetBoneLocation(TEXT("neck08"));
	Fill->SetWorldLocation(Chest + (Eyes - Chest).GetSafeNormal() * 500.0);
	Fill->SetIntensity(Gap < 4000.f ? FillLight : 0.f);

	// The roar you can see: a shell of light that grows out of his mouth. It stops short of your eyes, so it is never a flash.
	const bool bRoar = State == EGRChase::Attacking && FCString::Strcmp(HalfsongMoves[Move].Name, TEXT("RoarBlast")) == 0 && FMath::Abs(UntilHit()) < 0.35f;
	if (Blast->IsVisible() != bRoar) Blast->SetVisibility(bRoar);
	if (bRoar)
	{
		Blast->SetWorldLocation(Coming);
		Blast->SetWorldScale3D(FVector(FMath::Lerp(0.3f, 6.5f, (0.35f - UntilHit()) / 0.7f)));      // the ball is 1 m wide, so at most 3.3 m from his mouth
	}
}
