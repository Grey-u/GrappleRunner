// =====================================================================================
//  GREnemies.cpp  -  how the Snapjaw bites and how the Shards saw
// =====================================================================================
//  STATUS: written 31 Dec 2026. NOT compiled and NOT run yet.
//
//  Each enemy is a STATE MACHINE: it is always in exactly one state (waiting, biting, resting...),
//  Clock counts the seconds in that state, and Go() moves it to the next one. To follow what an
//  enemy does, read its Tick from top to bottom: one block for each state.
// =====================================================================================
#include "GREnemies.h"
#include "GRLootOrb.h"
#include "GrappleRig.h"

#include "Animation/AnimSequence.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/SphereComponent.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/World.h"
#include "EngineUtils.h"

namespace
{
	const TCHAR* SnapjawMesh = TEXT("/Game/GrappleRunner/Enemies/Snapjaw/SK_Snapjaw.SK_Snapjaw");
	const TCHAR* SnapjawAnim = TEXT("/Game/GrappleRunner/Enemies/Snapjaw/SK_Snapjaw_Anim.SK_Snapjaw_Anim");
	const TCHAR* ShardMesh = TEXT("/Game/GrappleRunner/Enemies/Shards/SK_Shard.SK_Shard");
	const TCHAR* ShardAnim = TEXT("/Game/GrappleRunner/Enemies/Shards/SK_Shard_Anim.SK_Shard_Anim");

	AGrappleRig* EnemyFindRig(UWorld* World)
	{
		TActorIterator<AGrappleRig> It(World);
		return It ? *It : nullptr;
	}

	// The shortest distance between two line pieces: the blade and the rope, for example.
	float GapBetween(const FVector& A1, const FVector& A2, const FVector& B1, const FVector& B2)
	{
		FVector P, Q;
		FMath::SegmentDistToSegmentSafe(A1, A2, B1, B2, P, Q);
		return static_cast<float>(FVector::Dist(P, Q));
	}
}

bool GREnemies::AreReady()
{
	static bool bReady = false;
	if (!bReady)
	{
		bReady = LoadObject<USkeletalMesh>(nullptr, SnapjawMesh, nullptr, LOAD_NoWarn | LOAD_Quiet)
			&& LoadObject<USkeletalMesh>(nullptr, ShardMesh, nullptr, LOAD_NoWarn | LOAD_Quiet);
	}
	return bReady;
}

// ======================================================================= the Snapjaw
AGRSnapjaw::AGRSnapjaw()
{
	PrimaryActorTick.bCanEverTick = true;
	Shell = CreateDefaultSubobject<USphereComponent>(TEXT("Shell"));
	RootComponent = Shell;
	Shell->InitSphereRadius(75.f);
	Shell->SetCollisionEnabled(ECollisionEnabled::QueryOnly);
	Shell->SetCollisionResponseToAllChannels(ECR_Ignore);
	Shell->SetCollisionResponseToChannel(ECC_Visibility, ECR_Block);   // hooks look for things with this channel
	Tags.Add(FName(TEXT("GrappleAnchor")));                            // aim assist treats it like any other hook rock: that's the trap

	Body = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("Body"));
	Body->SetupAttachment(Shell);
	Body->SetRelativeLocation(FVector(0.f, 0.f, -45.f));
	Body->SetCollisionEnabled(ECollisionEnabled::NoCollision);
}

void AGRSnapjaw::BeginPlay()
{
	Super::BeginPlay();
	if (USkeletalMesh* M = LoadObject<USkeletalMesh>(nullptr, SnapjawMesh))
	{
		Body->SetSkeletalMeshAsset(M);
	}
	Trap = LoadObject<UAnimSequence>(nullptr, SnapjawAnim, nullptr, LOAD_NoWarn | LOAD_Quiet);
	if (Trap)
	{
		Body->PlayAnimation(Trap, false);
		Body->SetPlayRate(0.f);            // the code moves the needle itself (ShowFrame)
	}
	ShowFrame(1.f);
}

// The animation, in frames (30 a second): 1-40 looks like rock, 41-60 a crack opens, 61-78 gapes,
// 120-123 snaps shut, 124-150 shakes the hook, 180 still again.
void AGRSnapjaw::ShowFrame(float Frame) const
{
	if (Trap)
	{
		Body->SetPosition(FMath::Clamp(Frame, 1.f, 180.f) / 30.f, false);
	}
}

void AGRSnapjaw::Go(EState Next)
{
	State = Next;
	Clock = 0.f;
}

FVector AGRSnapjaw::Hinge() const
{
	return GetActorLocation() - GetActorRightVector() * 75.f * GetActorScale3D().X;   // the cords are at its back (the model faces along +Y)
}

void AGRSnapjaw::Free()
{
	if (AGrappleRig* R = Rig.Get())
	{
		if (Hand >= 0)
		{
			R->UnjamHook(Hand);
		}
	}
	Hand = -1;
}

void AGRSnapjaw::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	Clock += DeltaSeconds;
	if (!Rig.IsValid())
	{
		Rig = EnemyFindRig(GetWorld());
	}
	AGrappleRig* R = Rig.Get();
	if (!R)
	{
		return;
	}
	switch (State)
	{
	case EState::Waiting:      // a rock, as far as anyone can tell
		for (int32 i = 0; i < 2; ++i)
		{
			FVector P;
			if (R->GetHookPoint(i, P) && FVector::Dist(P, GetActorLocation()) < BiteReach * GetActorScale3D().X)
			{
				Hand = i;
				Go(EState::Stirring);
				break;
			}
		}
		break;

	case EState::Stirring:     // the warning: a crack opens under your hook
	{
		ShowFrame(FMath::Lerp(41.f, 76.f, FMath::Clamp(Clock / FMath::Max(0.05f, WarnSeconds), 0.f, 1.f)));
		FVector P;
		if (!R->GetHookPoint(Hand, P))
		{
			Hand = -1;             // you let go in time
			Go(EState::Sleeping);
		}
		else if (Clock >= WarnSeconds)
		{
			R->DropHook(Hand);                    // the rope goes slack: you fly on with the speed you had
			R->JamHook(Hand, HoldSeconds);        // and this hand can't fire until it's free
			Go(EState::Holding);
		}
		break;
	}

	case EState::Holding:      // shaking your hook like a dog with a toy
		ShowFrame(120.f + FMath::Min(Clock * 30.f, 30.f));
		if (Clock >= HoldSeconds)
		{
			Free();
			Go(EState::Sleeping);
		}
		break;

	case EState::Sleeping:     // shut again, and in no hurry
		ShowFrame(FMath::Min(150.f + Clock * 30.f, 180.f));
		if (Clock >= SleepSeconds)
		{
			Go(EState::Waiting);
		}
		break;

	case EState::Beaten:       // jaw hanging open, harmless
		ShowFrame(78.f);
		break;
	}
}

bool AGRSnapjaw::SliceAny(UWorld* World, const FVector& Base, const FVector& Tip, AGrappleRig* Slicer)
{
	if (!World || !Slicer)
	{
		return false;
	}
	for (TActorIterator<AGRSnapjaw> It(World); It; ++It)
	{
		AGRSnapjaw* J = *It;
		if (J->State == EState::Beaten)
		{
			continue;
		}
		const FVector H = J->Hinge();
		if (FVector::Dist(FMath::ClosestPointOnSegment(H, Base, Tip), H) < J->HingeCutReach * J->GetActorScale3D().X)
		{
			J->Free();                          // cords cut: it's beaten for good
			J->Go(EState::Beaten);
			J->Tags.Remove(FName(TEXT("GrappleAnchor")));
			for (int32 i = 0; i < J->SeedsWhenBeaten; ++i)
			{
				if (AGRLootOrb* Seed = World->SpawnActor<AGRLootOrb>(H, FRotator::ZeroRotator))
				{
					FVector Out = FMath::VRand();
					Out.Z = FMath::Abs(Out.Z);
					Seed->Launch(Out.GetSafeNormal() * FMath::FRandRange(500.f, 900.f));
				}
			}
			return true;
		}
		if (J->State == EState::Holding && J->Hand >= 0 && GapBetween(Base, Tip, Slicer->GetRopeStart(J->Hand), J->GetActorLocation()) < J->RopeCutReach)
		{
			J->Free();                          // you cut your own rope: the hand works again at once
			J->Go(EState::Sleeping);
			return true;
		}
	}
	return false;
}

// ======================================================================= the Shards
AGRShards::AGRShards()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Middle"));
}

void AGRShards::BeginPlay()
{
	Super::BeginPlay();
	Home = Middle = GetActorLocation();
	USkeletalMesh* M = LoadObject<USkeletalMesh>(nullptr, ShardMesh);
	UAnimSequence* Flap = LoadObject<UAnimSequence>(nullptr, ShardAnim, nullptr, LOAD_NoWarn | LOAD_Quiet);
	for (int32 i = 0; i < Count; ++i)
	{
		USkeletalMeshComponent* B = NewObject<USkeletalMeshComponent>(this);
		B->SetupAttachment(RootComponent);
		B->RegisterComponent();
		B->SetSkeletalMeshAsset(M);
		B->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		B->SetCastShadow(i % 3 == 0);                 // a third of the shadows is enough to read as a flock, and cheaper
		B->bEnableUpdateRateOptimizations = true;     // far away, their wings update less often
		if (Flap)
		{
			B->PlayAnimation(Flap, true);
			B->SetPlayRate(FMath::FRandRange(0.85f, 1.25f));
			B->SetPosition(FMath::FRandRange(0.f, 0.4f), false);   // so they don't all flap together
		}
		Birds.Add(B);
		Offsets.Add(FMath::VRand() * FMath::FRandRange(40.f, 150.f));
	}
}

void AGRShards::Go(EState Next)
{
	State = Next;
	Clock = 0.f;
	Saw = 0.f;
}

// The spot they saw at: the middle of your rope. False if that hand has no hook out.
bool AGRShards::RopePoint(FVector& Out)
{
	AGrappleRig* R = Rig.Get();
	FVector P;
	if (!R || Hand < 0 || !R->GetHookPoint(Hand, P))
	{
		return false;
	}
	Out = FMath::Lerp(R->GetRopeStart(Hand), P, 0.55);
	return true;
}

void AGRShards::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	Clock += DeltaSeconds;
	Life += DeltaSeconds;
	if (!Rig.IsValid())
	{
		Rig = EnemyFindRig(GetWorld());
	}
	AGrappleRig* R = Rig.Get();
	FVector Goal = Home + FVector(FMath::Cos(Life * 0.35f) * 900.f, FMath::Sin(Life * 0.35f) * 900.f, FMath::Sin(Life * 0.8f) * 150.f);   // a lazy circle
	float WantSpread = 1.6f, Speed = FlySpeed * 0.35f;

	switch (State)
	{
	case EState::Roaming:
	{
		// Is there a rope out, near enough, for long enough?
		int32 Seen = -1;
		for (int32 i = 0; R && i < 2; ++i)
		{
			FVector P;
			if (R->GetHookPoint(i, P) && FVector::Dist(P, Middle) < Sight)
			{
				Seen = i;
			}
		}
		Notice = Seen >= 0 ? Notice + DeltaSeconds : 0.f;
		if (Notice >= NoticeSeconds)
		{
			Hand = Seen;
			Notice = 0.f;
			Go(EState::Chasing);
		}
		break;
	}

	case EState::Chasing:
		if (!RopePoint(Goal) || Clock > 5.f)
		{
			Go(EState::Roaming);       // the rope is gone, or you're too quick for them
			break;
		}
		Speed = FlySpeed;
		WantSpread = 1.f;
		if (FVector::Dist(Goal, Middle) < 120.f)
		{
			Go(EState::Sawing);
		}
		break;

	case EState::Sawing:
		if (!RopePoint(Goal))
		{
			Go(EState::Roaming);       // you let go: nothing left to saw
			break;
		}
		Speed = FlySpeed * 1.6f;       // stay with the rope as it swings
		WantSpread = 0.45f;            // packed tight round it
		Saw += DeltaSeconds;
		if (Saw >= SawSeconds)
		{
			R->DropHook(Hand);         // the rope parts. You keep your speed and your other hand
			Go(EState::Scattered);
		}
		break;

	case EState::Scattered:
		WantSpread = 5.f;              // bits of stone in every direction, then they drift back together
		if (Clock >= RestSeconds)
		{
			Go(EState::Roaming);
		}
		break;
	}

	// Move the flock's middle, then give each bird its own restless place round it.
	const FVector Step = (Goal - Middle).GetClampedToMaxSize(Speed * DeltaSeconds);
	Middle += Step;
	SetActorLocation(Middle);
	if (Step.SizeSquared() > 1.f)
	{
		Way = FMath::VInterpTo(Way, Step.GetSafeNormal(), DeltaSeconds, 5.f);
	}
	Spread = FMath::FInterpTo(Spread, WantSpread, DeltaSeconds, State == EState::Scattered ? 6.f : 2.5f);
	for (int32 i = 0; i < Birds.Num(); ++i)
	{
		const float T = Life * (State == EState::Sawing ? 5.f : 2.f) + i * 1.7f;
		const FVector Wobble(FMath::Sin(T) * 35.f, FMath::Cos(T * 1.3f) * 35.f, FMath::Sin(T * 0.8f + i) * 25.f);
		const FVector Place = Offsets[i].RotateAngleAxis(Life * (State == EState::Sawing ? 220.f : 45.f), FVector::UpVector) * Spread + Wobble;
		const FVector Old = Birds[i]->GetRelativeLocation();
		Birds[i]->SetRelativeLocation(Place);
		const FVector Heading = (Way * 200.f + (Place - Old) * 6.f).GetSafeNormal();
		if (!Heading.IsNearlyZero())
		{
			Birds[i]->SetWorldRotation(Heading.Rotation() + FRotator(0.f, -90.f, 0.f));   // the model's beak points along +Y, Unreal's forward is +X
		}
	}
}

bool AGRShards::SliceAny(UWorld* World, const FVector& Base, const FVector& Tip)
{
	if (!World)
	{
		return false;
	}
	for (TActorIterator<AGRShards> It(World); It; ++It)
	{
		AGRShards* F = *It;
		if (F->State != EState::Scattered && FVector::Dist(FMath::ClosestPointOnSegment(F->Middle, Base, Tip), F->Middle) < F->SlashReach)
		{
			F->Go(EState::Scattered);
			return true;
		}
	}
	return false;
}
