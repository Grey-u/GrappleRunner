// =====================================================================================
//  GRRushers.cpp  -  the birds that fly at you. See GRRushers.h for the idea.
// =====================================================================================
#include "GRRushers.h"

#include "Animation/AnimSequence.h"
#include "Camera/CameraComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GRChaser.h"
#include "GRLootOrb.h"
#include "GrappleRig.h"

namespace
{
	const TCHAR* BirdMesh = TEXT("/Game/GrappleRunner/Enemies/Shards/SK_Shard.SK_Shard");

	// Where a bird can pass you, from your eyes: X ahead, Y right, Z up (cm). All within reach of a blade.
	const FVector Lanes[] = {
		FVector(95.0, -60.0, -25.0),      // 0: left
		FVector(95.0, 60.0, -25.0),       // 1: right
		FVector(95.0, -45.0, 25.0),       // 2: high left
		FVector(95.0, 45.0, 25.0),        // 3: high right
		FVector(100.0, 0.0, -10.0) };     // 4: straight at you (either blade)
	constexpr double Wingspan = 150.0;    // how wide a bird should be in the game (cm)
	constexpr int32 Both = 5;             // left and right together: the cross-cut

	// Short tunes. Each number is a lane, one per beat, -1 is a rest. Later ones are harder.
	const TArray<TArray<int32>> Tunes = {
		{ 0, 1, 0, 1 },
		{ 1, 1, 0, 0, 4 },
		{ 0, 1, 2, 3, Both },
		{ 4, 0, 4, 1, -1, Both },
		{ 2, 1, 3, 0, 2, 1, Both },
		{ 0, 1, 0, 1, Both, -1, 3, 2, Both } };
}

// ======================================================================= one bird
AGRRusher::AGRRusher()
{
	PrimaryActorTick.bCanEverTick = true;
	Bird = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("Bird"));
	RootComponent = Bird;
	Bird->SetCollisionEnabled(ECollisionEnabled::NoCollision);      // it can never knock you about
	// A small lamp that flies just in front of it. Brown flint on brown rock is nearly invisible, and a cave is darker still.
	Lamp = CreateDefaultSubobject<UPointLightComponent>(TEXT("Lamp"));
	Lamp->SetupAttachment(Bird);
	Lamp->SetUsingAbsoluteScale(true);      // the bird is scaled up a lot: the lamp must not be
	Lamp->SetCastShadows(false);            // shadows from a moving lamp are expensive
	Lamp->SetIntensityUnits(ELightUnits::Candelas);
	Lamp->SetLightColor(FLinearColor(1.f, 0.86f, 0.62f));
}

void AGRRusher::Begin(AGrappleRig* InRig, AGRRushWaves* InWaves, const FVector& InLane, float SecondsAway)
{
	Rig = InRig;
	Waves = InWaves;
	Lane = InLane;
	Away = SecondsAway;
	Bird->SetSkeletalMeshAsset(LoadObject<USkeletalMesh>(nullptr, BirdMesh));
	Bird->SetWorldScale3D(FVector::OneVector);
	if (UAnimSequence* Flap = LoadObject<UAnimSequence>(nullptr, TEXT("/Game/GrappleRunner/Enemies/Shards/SK_Shard_Anim.SK_Shard_Anim"), nullptr, LOAD_NoWarn | LOAD_Quiet))
	{
		Bird->PlayAnimation(Flap, true);
		Bird->SetPlayRate(1.5f);
	}
	// HOW BIG IS IT? The first version flew at you the size of a crumb, because the model and its animation were saved in different
	// units. So don't trust the file: measure how far apart its bones really are, then scale it to the size we want.
	Bird->RefreshBoneTransforms();
	FBox Bones(ForceInit);
	for (int32 i = 0; i < Bird->GetNumBones(); ++i) Bones += Bird->GetBoneLocation(Bird->GetBoneName(i), EBoneSpaces::ComponentSpace);
	const double Wide = Bones.IsValid ? Bones.GetSize().GetMax() : 0.0;
	const double Fit = Wide > 0.001 ? Wingspan / (Wide * 1.25) : Size;      // the feathers reach a bit further than the last bone
	Bird->SetWorldScale3D(FVector(Fit));
	static bool bSaid = false;
	if (!bSaid) { bSaid = true; UE_LOG(LogTemp, Display, TEXT("BIRD SIZE: %d bones, %.3f cm between the furthest, file says %s, so scaled %.1f times"), Bird->GetNumBones(), Wide, Bird->GetSkeletalMeshAsset() ? *Bird->GetSkeletalMeshAsset()->GetBounds().BoxExtent.ToString() : TEXT("nothing"), Fit); }
	Lamp->SetIntensity(LampBright);
	Lamp->SetAttenuationRadius(LampReach);
	Tick(0.f);      // stand in the right place before it is first drawn
}

void AGRRusher::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	AGrappleRig* R = Rig.Get();
	if (!R || !R->GetEyes() || !Waves.IsValid())
	{
		Destroy();
		return;
	}
	Away -= DeltaSeconds;
	Life += DeltaSeconds;
	const FVector Eyes = R->GetEyes()->GetComponentLocation();
	const FVector Ahead = Waves->GetTravel();
	const FQuat Course = Ahead.Rotation().Quaternion();
	// It starts nearer the middle and drifts out into its lane, so you can read early which hand it is for.
	const float Settled = FMath::SmoothStep(0.f, 1.f, FMath::Clamp(Life / 0.9f, 0.f, 1.f));
	const FVector Beside(Lane.X, Lane.Y * Settled, Lane.Z * Settled + FMath::Sin(Life * 5.f) * 6.f);
	const FVector Place = Eyes + Course.RotateVector(Beside) + Ahead * (Away * ApproachSpeed);
	SetActorLocation(Place);
	// WHICH WAY UP? The wings are flat stone blades. Flying level at you, you would only see their thin edge, and they looked like sticks.
	// So it comes in a shallow dive, beak down and its back towards you, leaning to the side it will pass on: now you see the whole wing.
	// The turns are read from right to left: lean, then dive, then turn the beak to Unreal's forward (+X), then face you.
	// The beak points along -Y: it was +Y in Blender, and Unreal flips that direction on import. (Until 1 Jan they flew at you tail first!)
	const FQuat FaceYou = (-Ahead).Rotation().Quaternion() * FQuat(FVector::ZAxisVector, FMath::DegreesToRadians(90.0));
	const FQuat Dive(FVector::XAxisVector, FMath::DegreesToRadians(DiveAngle));
	const FQuat Lean(FVector::YAxisVector, FMath::DegreesToRadians(LeanAngle * FMath::Sign(Lane.Y) * Settled));
	SetActorRotation(FaceYou * Dive * Lean);
	Lamp->SetWorldLocation(Place - Ahead * 110.0 + FVector(0.0, 0.0, 60.0));      // between you and the bird, so it lights the side you see

	if (Away * ApproachSpeed < -Lane.X - 60.f)                              // behind your head: it got past
	{
		Waves->Missed();
		Destroy();
	}
}

bool AGRRusher::TrySlice(const FVector& OldBase, const FVector& OldTip, const FVector& Base, const FVector& Tip)
{
	// A blade tip moves up to 30 cm in one frame, so a single check could jump right over a bird. Look at five moments in between.
	const FVector Me = GetActorLocation();
	for (int32 k = 0; k <= 4; ++k)
	{
		const double T = k / 4.0;
		const FVector A = FMath::Lerp(OldBase, Base, T), B = FMath::Lerp(OldTip, Tip, T);
		if (FVector::DistSquared(FMath::ClosestPointOnSegment(Me, A, B), Me) < FMath::Square(HitSize))
		{
			if (Waves.IsValid()) Waves->Broke(Me);
			Destroy();
			return true;
		}
	}
	return false;
}

// ======================================================================= the waves
AGRRushWaves::AGRRushWaves()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Waves"));
}

void AGRRushWaves::PlanWave(float Metres)
{
	// The further you get, the harder the tunes it may pick. The first wave is always the easiest one.
	const int32 Hardest = FMath::Clamp(static_cast<int32>(Metres / 400.f), 0, Tunes.Num() - 1);
	Notes = Tunes[WaveNumber == 0 ? 0 : FMath::RandRange(FMath::Max(0, Hardest - 2), Hardest)];
	++WaveNumber;
	InWave = LostInWave = 0;
	NextNote = 0.f;
}

void AGRRushWaves::Send(int32 Which)
{
	for (const int32 L : Which == Both ? TArray<int32>{ 0, 1 } : TArray<int32>{ Which })
	{
		AGRRusher* B = GetWorld()->SpawnActor<AGRRusher>(Rig->GetEyes()->GetComponentLocation() + Travel * 5000.0, FRotator::ZeroRotator);
		if (!B) continue;
		++Flying;
		++InWave;
		B->Begin(Rig.Get(), this, Lanes[L], LeadSeconds);
	}
}

void AGRRushWaves::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!Rig.IsValid())
	{
		TActorIterator<AGrappleRig> It(GetWorld());
		if (!It) return;
		Rig = *It;
	}
	if (!Rig->GetEyes()) return;
	const FVector Eyes = Rig->GetEyes()->GetComponentLocation();
	if (!bStarted) { bStarted = true; StartX = Eyes.X; }
	if (Eyes.X < StartX + 500.0) { WaveNumber = 0; Streak = 0; BrokenThisRun = 0; Quiet = 0.f; Notes.Reset(); }      // back at the start: a new run

	// Which way are you going? Smoothed well, so a sharp turn on the rope doesn't fling the birds sideways.
	const FVector Going = Rig->GetVelocity();
	FVector Want = Going.Size() > 300.0 ? Going.GetSafeNormal() : Travel;
	Want.Z = FMath::Clamp(Want.Z, -0.35, 0.35);
	Travel = FMath::VInterpTo(Travel, Want.GetSafeNormal(), DeltaSeconds, 1.5f).GetSafeNormal();

	if (Notes.Num() == 0)
	{
		if (Flying > 0) return;
		Quiet += DeltaSeconds;
		const bool bFar = bHurry || Eyes.X - StartX > FirstWaveAt, bSwinging = !Rig->IsGrounded() && Going.Size() > 600.0;
		if (bFar && bSwinging && !AGRChaser::IsBusy(GetWorld()) && Quiet > (bHurry ? 1.5f : RestSeconds))
		{
			// Only with open air ahead. In a cave, or behind a rock, you wouldn't see them coming.
			FHitResult Hit;
			FCollisionQueryParams Q(SCENE_QUERY_STAT(GRRushView), false, this);
			if (!GetWorld()->SweepSingleByChannel(Hit, Eyes + Travel * 200.0, Eyes + Travel * 4500.0, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(80.f), Q))
			{
				PlanWave(static_cast<float>((Eyes.X - StartX) / 100.0));
			}
			Quiet = FMath::Max(0.f, RestSeconds - 1.f);      // blocked: look again in a second
		}
		return;
	}
	NextNote -= DeltaSeconds;
	if (NextNote <= 0.f)
	{
		const int32 Note = Notes[0];
		Notes.RemoveAt(0);
		if (Note >= 0) Send(Note);
		const float Faster = FMath::Clamp(static_cast<float>((Eyes.X - StartX) / 200000.0), 0.f, 1.f);      // at 2 km it's as fast as it gets
		NextNote += FMath::Lerp(Beat, FastestBeat, Faster);
		if (Notes.Num() == 0) Quiet = 0.f;
	}
}

float AGRRushWaves::GetNearest() const
{
	float Best = 99.f;
	for (TActorIterator<AGRRusher> It(GetWorld()); It; ++It) Best = FMath::Min(Best, It->GetAway());
	return Best;
}

void AGRRushWaves::OneLess()
{
	Flying = FMath::Max(0, Flying - 1);
	if (Flying == 0 && Notes.Num() == 0 && InWave > 0)
	{
		if (LostInWave == 0 && Rig.IsValid()) Rig->AddGas(GasWonPerWave);      // a perfect wave fills you up
		InWave = 0;
	}
}

void AGRRushWaves::Broke(const FVector& Where)
{
	++Streak;
	++BrokenThisRun;
	BestStreak = FMath::Max(BestStreak, Streak);
	if (Rig.IsValid()) { Rig->Buzz(0, 0.5f); Rig->Buzz(1, 0.5f); }
	if (Streak % 5 == 0)                                                       // every fifth in a row drops something
	{
		if (AGRLootOrb* Drop = GetWorld()->SpawnActor<AGRLootOrb>(Where, FRotator::ZeroRotator)) Drop->Launch(FVector(0.0, 0.0, 500.0) + Travel * 800.0);
	}
	OneLess();
}

void AGRRushWaves::Missed()
{
	Streak = 0;
	++LostInWave;
	++MissedThisRun;
	if (Rig.IsValid()) Rig->AddGas(-GasLostPerMiss);
	OneLess();
}

int32 AGRRushWaves::SliceAll(UWorld* World, const FVector& OldBase, const FVector& OldTip, const FVector& Base, const FVector& Tip)
{
	int32 Count = 0;
	for (TActorIterator<AGRRusher> It(World); It; ++It)
	{
		if (It->TrySlice(OldBase, OldTip, Base, Tip)) ++Count;
	}
	return Count;
}
