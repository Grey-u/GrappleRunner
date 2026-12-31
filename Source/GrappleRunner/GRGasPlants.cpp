// =====================================================================================
//  GRGasPlants.cpp  -  how the gas plants swell, sigh, drain and fill your tank
// =====================================================================================
//  STATUS: written 31 Dec 2026. NOT compiled and NOT run yet.
//
//  THE PIECES
//    Mesh / Material   small helpers that load what import_gas_plants.py made
//    AGRGasCloud       ten soft pictures in a loose bunch; fades as you breathe it in
//    AGRSighcap        Full climbs 0 -> 1, the model morphs from wrinkled to tight, then it sighs
//    AGRHangwell       a store of gas; the model morphs from tight to dry as it empties
//
//  A MORPH TARGET is a second shape stored in the model. Setting it to 0.5 puts every point
//  halfway between the two shapes, so one number swells the whole plant.
// =====================================================================================
#include "GRGasPlants.h"
#include "GRGasPod.h"      // shares the "sliced this run" counter with the old canisters
#include "GRLootOrb.h"
#include "GrappleRig.h"

#include "Components/MaterialBillboardComponent.h"
#include "Components/SkeletalMeshComponent.h"
#include "Components/SphereComponent.h"
#include "Engine/SkeletalMesh.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Materials/MaterialInterface.h"

namespace
{
	const TCHAR* SighcapMesh = TEXT("/Game/GrappleRunner/GasPlants/Sighcap/SK_Sighcap.SK_Sighcap");
	const TCHAR* HangwellMesh = TEXT("/Game/GrappleRunner/GasPlants/Hangwell/SK_Hangwell.SK_Hangwell");
	const TCHAR* CloudLook = TEXT("/Game/GrappleRunner/GasPlants/M_GasCloud.M_GasCloud");

	AGrappleRig* GasRig(UWorld* World)
	{
		TActorIterator<AGrappleRig> It(World);
		return It ? *It : nullptr;
	}

	FVector ChestOf(const AGrappleRig* R)
	{
		return R->GetBodyPosition() + FVector(0.f, 0.f, 85.f);   // the same chest point the canisters use
	}
}

bool GRGasPlants::AreReady()
{
	static bool bReady = false;
	if (!bReady)   // keeps asking until they exist, so importing while the editor is open works
	{
		bReady = LoadObject<USkeletalMesh>(nullptr, SighcapMesh, nullptr, LOAD_NoWarn | LOAD_Quiet)
			&& LoadObject<USkeletalMesh>(nullptr, HangwellMesh, nullptr, LOAD_NoWarn | LOAD_Quiet)
			&& LoadObject<UMaterialInterface>(nullptr, CloudLook, nullptr, LOAD_NoWarn | LOAD_Quiet);
	}
	return bReady;
}

// ======================================================================= the cloud
AGRGasCloud::AGRGasCloud()
{
	PrimaryActorTick.bCanEverTick = true;
	Puffs = CreateDefaultSubobject<UMaterialBillboardComponent>(TEXT("Puffs"));
	RootComponent = Puffs;
	Puffs->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // you, your hooks and the camera pass straight through
	Puffs->SetCastShadow(false);
}

void AGRGasCloud::BeginPlay()
{
	Super::BeginPlay();
	Left = Holds;
	if (Start.IsZero() && End.IsZero())
	{
		Start = End = GetActorLocation();   // placed by hand or by the spawner with no plant: it just hangs there
	}
	UMaterialInterface* Base = LoadObject<UMaterialInterface>(nullptr, CloudLook);
	if (!Base)
	{
		return;
	}
	Look = UMaterialInstanceDynamic::Create(Base, this);
	Look->SetScalarParameterValue(TEXT("Fade"), 0.f);
	// Three sizes on the same spot: a wide thin haze, the body, and a thicker heart.
	Puffs->AddElement(Look, nullptr, false, 330.f, 250.f, nullptr);
	Puffs->AddElement(Look, nullptr, false, 230.f, 190.f, nullptr);
	Puffs->AddElement(Look, nullptr, false, 140.f, 120.f, nullptr);
}

void AGRGasCloud::Sigh(const FVector& From, const FVector& To)
{
	Start = From;
	End = To;
	SetActorLocation(From);
}

void AGRGasCloud::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	Age += DeltaSeconds;

	// Out of the lips fast, then slower and slower (ease out), then a lazy drift.
	const bool bTravels = !Start.Equals(End, 1.f);
	const float T = bTravels ? FMath::Clamp(Age / FMath::Max(0.1f, TravelSeconds), 0.f, 1.f) : 1.f;
	const float Eased = 1.f - FMath::Square(1.f - T);
	const FVector Drift(FMath::Sin(Age * 0.5f) * 40.f, FMath::Cos(Age * 0.37f) * 40.f, FMath::Sin(Age * 0.7f) * 25.f);
	SetActorLocation(FMath::Lerp(Start, End, Eased) + Drift * T);
	SetActorScale3D(FVector(FMath::Lerp(bTravels ? 0.15f : 1.f, 1.f, Eased)));   // small at the lips, full size on the route

	// Breathe it in while you're inside. It never pushes or slows you.
	if (!Rig.IsValid())
	{
		Rig = GasRig(GetWorld());
	}
	if (AGrappleRig* R = Rig.Get())
	{
		if (Left > 0.f && FVector::Dist(ChestOf(R), GetActorLocation()) < Reach)
		{
			const float Sip = FMath::Min(Left, GasPerSecond * DeltaSeconds);
			R->AddGas(Sip);
			Left -= Sip;
			if (!bCounted)
			{
				bCounted = true;
				++AGRGasPod::SlicedThisRun;   // the partner's chatter and the score screen count it like a canister
			}
		}
	}

	// How solid it looks: fades in, thins with age, and thins as you use it up.
	const float In = FMath::Clamp(Age / 0.4f, 0.f, 1.f);
	const float Old = LifeSeconds > 0.f ? FMath::Clamp((LifeSeconds - Age) / 2.5f, 0.f, 1.f) : 1.f;
	const float Used = Holds > 0.f ? Left / Holds : 0.f;
	if (Look)
	{
		Look->SetScalarParameterValue(TEXT("Fade"), In * Old * Used);
	}
	if (Left <= 0.f || (LifeSeconds > 0.f && Age > LifeSeconds))
	{
		Destroy();
	}
}

// ======================================================================= the Sighcap
AGRSighcap::AGRSighcap()
{
	PrimaryActorTick.bCanEverTick = true;
	Plant = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("Plant"));
	RootComponent = Plant;
	Plant->SetCollisionEnabled(ECollisionEnabled::NoCollision);
}

void AGRSighcap::BeginPlay()
{
	Super::BeginPlay();
	if (USkeletalMesh* M = LoadObject<USkeletalMesh>(nullptr, SighcapMesh))
	{
		Plant->SetSkeletalMeshAsset(M);
		Skin = Plant->CreateDynamicMaterialInstance(0);   // slot 0 = the breathing skin, slot 1 = the toes
	}
	Full = FMath::FRand();   // neighbours don't breathe in step
	if (CloudGoesTo.IsZero())
	{
		CloudGoesTo = GetActorLocation() + FVector(0.f, 0.f, 350.f);
	}
}

FVector AGRSighcap::Lips() const
{
	return GetActorLocation() + GetActorUpVector() * 66.f * GetActorScale3D().Z;   // the model is 74 cm wide and its lips sit 66 cm up
}

void AGRSighcap::LetGo(float Amount)
{
	Clouds.RemoveAll([](const TWeakObjectPtr<AGRGasCloud>& C) { return !C.IsValid(); });
	if (AGRGasCloud* C = GetWorld()->SpawnActor<AGRGasCloud>(Lips(), FRotator::ZeroRotator))
	{
		C->Holds = Amount;
		C->Refresh();
		C->Sigh(Lips(), CloudGoesTo);
		Clouds.Add(C);
	}
}

void AGRSighcap::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (bSighing)
	{
		Full = FMath::Max(0.f, Full - DeltaSeconds / FMath::Max(0.1f, SighSeconds));
		bSighing = Full > 0.f;
	}
	else
	{
		Full = FMath::Min(1.f, Full + DeltaSeconds / FMath::Max(0.1f, SwellSeconds));
		if (Full >= 1.f)
		{
			bSighing = true;
			LetGo(20.f);
		}
	}
	Plant->SetMorphTarget(TEXT("Slack"), 1.f - Full);
	Plant->SetMorphTarget(TEXT("Open"), bSighing ? FMath::Clamp(Full * 1.5f, 0.f, 1.f) : 0.f);
	if (Skin)
	{
		Skin->SetScalarParameterValue(TEXT("Full"), Full);   // blends the two paint jobs and the glow
	}
}

bool AGRSighcap::SliceAny(UWorld* World, const FVector& Base, const FVector& Tip, AGrappleRig* Slicer)
{
	if (!World || !Slicer)
	{
		return false;
	}
	for (TActorIterator<AGRSighcap> It(World); It; ++It)
	{
		AGRSighcap* S = *It;
		const FVector Middle = S->GetActorLocation() + S->GetActorUpVector() * 32.f * S->GetActorScale3D().Z;
		if (S->Full < 0.25f || FVector::Dist(FMath::ClosestPointOnSegment(Middle, Base, Tip), Middle) > S->CutRadius * S->GetActorScale3D().Z)
		{
			continue;   // too empty to be worth a cut, or the blade missed
		}
		Slicer->AddGas(S->CutGas * S->Full);
		++AGRGasPod::SlicedThisRun;
		for (int32 i = 0; i < S->SeedsWhenCut; ++i)
		{
			if (AGRLootOrb* Seed = World->SpawnActor<AGRLootOrb>(S->Lips(), FRotator::ZeroRotator))
			{
				FVector Out = FMath::VRand();
				Out.Z = FMath::Abs(Out.Z) * 0.8f + 0.2f;
				Seed->Launch(Out.GetSafeNormal() * FMath::FRandRange(500.f, 900.f));
			}
		}
		// What you didn't catch still puffs out, thin, right where you cut it.
		const FVector Keep = S->CloudGoesTo;
		S->CloudGoesTo = S->Lips() + FVector(0.f, 0.f, 80.f);
		S->LetGo(8.f);
		S->CloudGoesTo = Keep;
		S->Full = 0.f;
		S->bSighing = false;
		return true;
	}
	return false;
}

void AGRSighcap::EndPlay(const EEndPlayReason::Type Reason)
{
	for (TWeakObjectPtr<AGRGasCloud>& C : Clouds)   // the island is being cleared: its clouds go with it
	{
		if (C.IsValid())
		{
			C->Destroy();
		}
	}
	Super::EndPlay(Reason);
}

// ======================================================================= the Hangwell
AGRHangwell::AGRHangwell()
{
	PrimaryActorTick.bCanEverTick = true;
	Ring = CreateDefaultSubobject<USphereComponent>(TEXT("Ring"));
	RootComponent = Ring;
	Ring->InitSphereRadius(45.f);
	// Hooks look for things with the Visibility channel. Nothing else should bump into the plant.
	Ring->SetCollisionEnabled(ECollisionEnabled::QueryOnly);
	Ring->SetCollisionResponseToAllChannels(ECR_Ignore);
	Ring->SetCollisionResponseToChannel(ECC_Visibility, ECR_Block);
	Tags.Add(FName(TEXT("GrappleAnchor")));

	Plant = CreateDefaultSubobject<USkeletalMeshComponent>(TEXT("Plant"));
	Plant->SetupAttachment(Ring);
	Plant->SetRelativeLocation(FVector(0.f, 0.f, -150.f));   // the model's own middle is at the bottom of the bladder
	Plant->SetCollisionEnabled(ECollisionEnabled::NoCollision);
}

void AGRHangwell::BeginPlay()
{
	Super::BeginPlay();
	Left = Holds;
	if (USkeletalMesh* M = LoadObject<USkeletalMesh>(nullptr, HangwellMesh))
	{
		Plant->SetSkeletalMeshAsset(M);
		Skin = Plant->CreateDynamicMaterialInstance(0);
	}
}

void AGRHangwell::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!Rig.IsValid())
	{
		Rig = GasRig(GetWorld());
	}
	bool bDraining = false;
	if (AGrappleRig* R = Rig.Get())
	{
		const bool bHooked = R->IsHookedNear(Ring->GetComponentLocation(), HookReach);
		const bool bBeside = FVector::Dist(ChestOf(R), Plant->GetComponentLocation() + FVector(0.f, 0.f, 60.f)) < Reach;
		const float Room = R->GetGasMax() - R->GetGas();
		if ((bHooked || bBeside) && Left > 0.f && Room > 0.f)
		{
			const float Sip = FMath::Min3(Left, Room, GasPerSecond * DeltaSeconds);
			R->AddGas(Sip);
			Left -= Sip;
			bDraining = true;
			if (!bCounted)
			{
				bCounted = true;
				++AGRGasPod::SlicedThisRun;
			}
		}
	}
	if (!bDraining && RefillSeconds > 0.f)
	{
		Left = FMath::Min(Holds, Left + Holds / RefillSeconds * DeltaSeconds);
	}
	// Show it: tight and lit when full, sagging and grey when dry.
	const float Fill = Holds > 0.f ? Left / Holds : 0.f;
	Plant->SetMorphTarget(TEXT("Dry"), 1.f - Fill);
	if (Skin)
	{
		Skin->SetScalarParameterValue(TEXT("Full"), Fill);
	}
}
