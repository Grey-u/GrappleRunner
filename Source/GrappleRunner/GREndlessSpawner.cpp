// =====================================================================================
//  GREndlessSpawner.cpp  -  what the endless spawner DOES (see the .h for the overview)
// =====================================================================================
#include "GREndlessSpawner.h"
#include "GRCompanion.h"   // the AI partner (Endless + AI partner mode)
#include "GRGasPod.h"      // gas canisters to slice
#include "GRGasPlants.h"   // the plants that replace them
#include "GREnemies.h"     // the Snapjaw and the Shards
#include "GRStylizedNature.h"   // anime grass and flowers on the new rocks and islands
#include "GRLootOrb.h"          // loot orbs along the swing paths
#include "NiagaraFunctionLibrary.h"
#include "NiagaraSystem.h"
#include "Engine/PointLight.h"
#include "Components/PointLightComponent.h"
#include "NiagaraComponent.h"
#include "Engine/StaticMeshSocket.h"

#include "Components/StaticMeshComponent.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Engine/Engine.h"
#include "Engine/StaticMesh.h"
#include "Engine/StaticMeshActor.h"
#include "Materials/MaterialInterface.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/GameModeBase.h"
#include "GRSettings.h"         // your saved best run
#include "GRVine.h"
#include "GrappleRig.h"
#include "HAL/PlatformTime.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/Paths.h"

namespace
{
	// ---- PAPER -> SOLID swap table (see Solidify) ----
	// Old piece (mesh name)  ->  up to three solid pieces to pick from, and whether it HANGS
	// (keeps its top where the old top was) or STANDS (keeps its bottom on the ground).
	struct FSolidSwap { const TCHAR* Old; const TCHAR* New[3]; bool bHang; };
	const FSolidSwap SolidSwaps[] = {
		{ TEXT("S_Stalagtite_01"), { TEXT("SM_GR_HangRock_A"), TEXT("SM_GR_HangRock_B"), TEXT("SM_GR_HangRock_C") }, true },
		{ TEXT("S_Stalagtite_02"), { TEXT("SM_GR_HangRock_B"), TEXT("SM_GR_HangRock_C"), nullptr }, true },
		{ TEXT("S_Roots_01"), { TEXT("SM_GR_Roots_A"), TEXT("SM_GR_Roots_B"), nullptr }, true },
		{ TEXT("S_Roots_02"), { TEXT("SM_GR_Roots_B"), TEXT("SM_GR_Roots_A"), nullptr }, true },
		{ TEXT("S_Roots_03"), { TEXT("SM_GR_Roots_A"), nullptr, nullptr }, true },
		{ TEXT("S_Overgrowth_01"), { TEXT("SM_GR_Roots_B"), TEXT("SM_GR_Roots_A"), nullptr }, true },
		{ TEXT("S_Overgrowth_02"), { TEXT("SM_GR_Roots_A"), TEXT("SM_GR_Roots_B"), nullptr }, true },
		{ TEXT("wgxjfhr_tier_1"), { TEXT("SM_GR_Roots_A"), TEXT("SM_GR_Roots_B"), nullptr }, true },
		{ TEXT("S_Cliff_Spiky_01"), { TEXT("SM_GR_Crag_A"), TEXT("SM_GR_Crag_B"), nullptr }, false },
		{ TEXT("S_Cliff_Spiky_02"), { TEXT("SM_GR_Crag_B"), TEXT("SM_GR_Crag_A"), nullptr }, false },
		{ TEXT("S_Rock_03"), { TEXT("SM_GR_Crag_A"), nullptr, nullptr }, false },
		{ TEXT("S_Rock_06"), { TEXT("SM_GR_Crag_B"), nullptr, nullptr }, false },
		{ TEXT("plFhY_tier_1"), { TEXT("SM_GR_Crag_A"), nullptr, nullptr }, false },
		{ TEXT("rivav_tier_1"), { TEXT("SM_GR_Crag_B"), nullptr, nullptr }, false },
		{ TEXT("venrdcgga_tier_1"), { TEXT("SM_GR_Crag_A"), nullptr, nullptr }, false },
	};

	UStaticMesh* LoadSolid(const TCHAR* Name)
	{
		return Name ? LoadObject<UStaticMesh>(nullptr, *FString::Printf(TEXT("/Game/GrappleRunner/SolidRocks/%s.%s"), Name, Name)) : nullptr;
	}

	// Where the solid piece goes for one old piece: the same middle (seen from above), one
	// even scale (no stretching: as tall as the old piece, and at least 70% as wide), a random
	// turn, and its top (hanging) or bottom (standing) exactly where the old one's was.
	FTransform FitSolid(const FTransform& Old, const UStaticMesh* OldMesh, const UStaticMesh* NewMesh, bool bHang, FRandomStream& Rng)
	{
		const FBox OB = OldMesh->GetBoundingBox();
		FBox W(ForceInit);
		for (int32 c = 0; c < 8; ++c)
		{
			W += Old.TransformPosition(FVector((c & 1) ? OB.Max.X : OB.Min.X, (c & 2) ? OB.Max.Y : OB.Min.Y, (c & 4) ? OB.Max.Z : OB.Min.Z));
		}
		const FBox NB = NewMesh->GetBoundingBox();
		const FVector NS = NB.GetSize();
		const FVector WS = W.GetSize();
		const double K = FMath::Max(WS.Z / FMath::Max(1.0, NS.Z), 0.7 * FMath::Max(WS.X, WS.Y) / FMath::Max(1.0, FMath::Max(NS.X, NS.Y)));
		const FQuat Turn = FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f).Quaternion();
		const FVector Mid = Turn.RotateVector(NB.GetCenter() * K);     // the new piece's middle, from its pivot
		const FVector C = W.GetCenter();
		const double Half = NS.Z * K * 0.5;
		const double MidZ = bHang ? W.Max.Z - Half : W.Min.Z + Half;
		return FTransform(Turn, FVector(C.X - Mid.X, C.Y - Mid.Y, MidZ - Mid.Z), FVector(K));
	}
}

AGREndlessSpawner::AGREndlessSpawner()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));

	// The asset packs already in the project. (Paths can be changed in the Details panel.)
	for (int32 i = 1; i <= 4; ++i)
	{
		IslandTypes.Add(TSoftClassPtr<AActor>(FSoftObjectPath(FString::Printf(
			TEXT("/Game/Brushify/Meshes/FloatingIslands/FloatingIsland_0%d/BP_FloatingIsland_0%d.BP_FloatingIsland_0%d_C"), i, i, i))));
	}
	// Trees and ferns: REAL photoscanned plants (20 Dec 2026, design bible: realistic scenery).
	// European Beech trees and Project Nature ferns, not the cartoon StyleHex / painterly ones.
	for (const TCHAR* T : { TEXT("SM_EuropeanBeech_Forest_01"), TEXT("SM_EuropeanBeech_Forest_02"), TEXT("SM_EuropeanBeech_Forest_04"), TEXT("SM_EuropeanBeech_Sapling_01") })
	{
		TreeMeshes.Add(TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(FString::Printf(TEXT("/Game/EuropeanBeech/Geometry/SimpleWind/%s.%s"), T, T))));
	}
	for (const TCHAR* F : { TEXT("fern_06_06"), TEXT("fern_02_03"), TEXT("fern_06_04"), TEXT("fern_01_03") })
	{
		FernMeshes.Add(TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(FString::Printf(TEXT("/Game/PN_Fern/Meshes/%s.%s"), F, F))));
	}
	// Hanging roots: our own SOLID root clusters (Art/Caves/make_solid_rocks.py). The Brushify
	// roots were spiky cartoon shapes and the scanned roots are open shells (paper).
	for (const TCHAR* R : { TEXT("SM_GR_Roots_A"), TEXT("SM_GR_Roots_B") })
	{
		RootMeshes.Add(TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(FString::Printf(TEXT("/Game/GrappleRunner/SolidRocks/%s.%s"), R, R))));
	}
	const TCHAR* Ruins[] = { TEXT("SM_Plains_Column_Large_Broken_01"), TEXT("SM_Plains_Column_Large_Broken_02"),
		TEXT("SM_Plains_CastleWall_Ruin_02"), TEXT("SM_Plains_CastleArch_Ruin_01") };
	for (const TCHAR* R : Ruins)
	{
		RuinMeshes.Add(TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(FString::Printf(
			TEXT("/Game/InfinityBladeGrassLands/Environments/Plains/Env_Plains_Ruins/StaticMesh/%s.%s"), R, R))));
	}
	// Caves: five different SOLID caves made in Blender (Art/Caves/make_caves_v2.py): an S-bend,
	// a fork with two ways out, a cavern with skylights and a lake, a short rock tunnel, a
	// rising twist. Each carries markers (sockets) for its waterfalls, lake and vines.
	for (const TCHAR* Path : { TEXT("SM_GR_Cave_SBend"), TEXT("SM_GR_Cave_Fork"), TEXT("SM_GR_Cave_Cavern"), TEXT("SM_GR_Cave_Arch"), TEXT("SM_GR_Cave_Twist") })
	{
		CaveMeshes.Add(TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(FString::Printf(TEXT("/Game/GrappleRunner/SolidRocks/%s.%s"), Path, Path))));
	}
	// RockMeshes is filled in BeginPlay from the grapple rocks already in the level, so the new
	// ones look the same.
}

void AGREndlessSpawner::BeginPlay()
{
	Super::BeginPlay();
	Rng.Initialize(FDateTime::Now().GetMillisecond() + 7919 * FDateTime::Now().GetSecond());

	// No paper in any level (Grey, 20 Dec 2026): swap every open-shell / flat piece for a
	// solid one, in whatever level this spawner is in, before anything else happens.
	// GHOST SHEETS (31 Dec 2026): old mist and cloud layers are huge flat sheets. If one is ever left
	// solid, you'd bounce off thin air. So anything over 20 m wide and paper thin can't be touched.
	for (TActorIterator<AStaticMeshActor> Sheet(GetWorld()); Sheet; ++Sheet)
	{
		UStaticMeshComponent* Flat = Sheet->GetStaticMeshComponent();
		const UStaticMesh* Shape = Flat ? Flat->GetStaticMesh() : nullptr;
		if (!Shape || Sheet->ActorHasTag(FName(TEXT("GRLake")))) continue;
		const FVector Half = Shape->GetBounds().BoxExtent * Flat->GetComponentScale().GetAbs();
		if (Half.GetMin() < 1.0 && Half.GetMax() > 1000.0) Flat->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	}

	for (TActorIterator<AActor> It(GetWorld()); It; ++It)
	{
		if (*It != this)
		{
			Solidify(*It);
		}
	}

	// Which mode did the menu pick? ("?mode=endless" travels with the level.)
	const AGameModeBase* GM = GetWorld()->GetAuthGameMode();
	const FString Mode = GM ? UGameplayStatics::ParseOption(GM->OptionsString, TEXT("mode")) : FString();
	// Pressing Play in the editor (no menu, so no mode): run only in the endless level itself.
	// The floating islands are the multiplayer map now, so they stay as built.
	const bool bEndlessMap = GetWorld()->GetMapName().Contains(TEXT("Endless"));
	bActive = Mode.Equals(TEXT("endless"), ESearchCase::IgnoreCase) || (Mode.IsEmpty() && bRunInEditorPlay && bEndlessMap);
	UE_LOG(LogTemp, Log, TEXT("Endless spawner: map %s, mode '%s', active %d"), *GetWorld()->GetMapName(), *Mode, bActive ? 1 : 0);
	if (!bActive)
	{
		SetActorTickEnabled(false);   // a team mode: leave the hand-built level alone
		return;
	}

	// Endless rules: no free refill on the ground (only canisters refill), and with the
	// "AI partner" option a second soldier flies with you.
	AGRGasPod::SlicedThisRun = 0;
	AGRLootOrb::CollectedThisRun = 0;
	const FString Partner = GM ? UGameplayStatics::ParseOption(GM->OptionsString, TEXT("partner")) : FString();
	bPartnerWanted = Partner == TEXT("1") || (Mode.IsEmpty() && bPartnerInEditorPlay);

	for (TActorIterator<AGrappleRig> It(GetWorld()); It; ++It)
	{
		Rig = *It;
		break;
	}

	// The endless route starts after the last island of the hand-built route: the landing
	// island furthest along +X that's near the route's centre line (side islands don't count).
	TArray<AActor*> Islands;
	UGameplayStatics::GetAllActorsWithTag(GetWorld(), FName(TEXT("LandingIsland")), Islands);
	float BestX = -1e9f;
	for (AActor* A : Islands)
	{
		FVector O, E;
		A->GetActorBounds(false, O, E);
		if (FMath::Abs(O.Y) < 4000.f && O.X > BestX)
		{
			BestX = O.X;
			StartTop = FVector(O.X, O.Y, O.Z + E.Z);
		}
	}
	LastTop = StartTop;
	if (Rig.IsValid())
	{
		Rig->UseEndlessRules();
	}
	PlaceStartPods();
	Best = GRSettings::GetFloat(TEXT("BestDistance"), 0.f);     // your saved records
	BestScore = GRSettings::GetFloat(TEXT("BestScore"), 0.f);
	if (bPartnerWanted)
	{
		GetWorld()->SpawnActor<AGRCompanion>();
	}

	// Never build caves from the open-backed Megascans scans (they look like paper from behind),
	// even if an older copy of this spawner saved in a level still lists them.
	CaveMeshes.RemoveAll([](const TSoftObjectPtr<UStaticMesh>& M) { return M.ToSoftObjectPath().ToString().Contains(TEXT("/Fab/Megascans/")); });

	// Use the same rock as the existing grapple rocks.
	if (RockMeshes.Num() == 0)
	{
		TArray<AActor*> Rocks;
		UGameplayStatics::GetAllActorsWithTag(GetWorld(), FName(TEXT("GrappleAnchor")), Rocks);
		for (AActor* A : Rocks)
		{
			if (UStaticMeshComponent* C = A->FindComponentByClass<UStaticMeshComponent>())
			{
				if (C->GetStaticMesh())
				{
					RockMeshes.Add(C->GetStaticMesh());
					break;
				}
			}
		}
	}
	LoadEverything();
	SeenFalls = Rig.IsValid() ? Rig->GetFalls() : 0;
}

// Three gas canisters straight ahead of where you start, so you see what they are at once.
void AGREndlessSpawner::PlaceStartPods()
{
	for (TWeakObjectPtr<AActor>& Old : StartPods)
	{
		if (Old.IsValid())
		{
			Old->Destroy();
		}
	}
	StartPods.Reset();
	for (int32 i = 0; i < 3; ++i)
	{
		const FVector At = StartTop + FVector(900.f + i * 1100.f, Rng.FRandRange(-300.f, 300.f), 250.f + i * 100.f);
		StartPods.Add(PlaceGas(At));
	}
}

// GAS ON THE SWING PATH. At = where a runner should be able to pick it up.
//   1. The plant models aren't in the project yet (or bGasPlants is off): an old canister.
//   2. There's rock or ground within 12 m below: a Sighcap grows on it and sighs its clouds up to At.
//   3. Nothing below but sky: a cloud that has drifted here and stays until it's used.
AActor* AGREndlessSpawner::PlaceGas(const FVector& At)
{
	if (!bGasPlants || !GRGasPlants::AreReady())
	{
		return GetWorld()->SpawnActor<AGRGasPod>(At, FRotator::ZeroRotator);
	}
	FHitResult Hit;
	const FCollisionQueryParams Q(TEXT("GRGasPlant"), true, this);
	if (GetWorld()->LineTraceSingleByChannel(Hit, At, At - FVector(0.f, 0.f, 1200.f), ECC_Visibility, Q) && Hit.ImpactNormal.Z > 0.6f)
	{
		const FRotator Stand = FRotationMatrix::MakeFromZX(Hit.ImpactNormal, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f).Vector()).Rotator();   // upright on the slope, turned any way
		if (AGRSighcap* S = GetWorld()->SpawnActor<AGRSighcap>(Hit.ImpactPoint, Stand))
		{
			S->SetActorScale3D(FVector(Rng.FRandRange(1.3f, 2.1f)));   // 1 to 1.5 m wide: easy to spot at speed
			S->CloudGoesTo = At;
			return S;
		}
	}
	AGRGasCloud* Cloud = GetWorld()->SpawnActor<AGRGasCloud>(At, FRotator::ZeroRotator);
	if (Cloud)
	{
		Cloud->LifeSeconds = 0.f;   // no plant to make another, so this one waits for you
		Cloud->Holds = 40.f;        // and it's worth as much as a canister was
		Cloud->Refresh();
	}
	return Cloud;
}

// A Hangwell under the nearest rock overhead. None within 25 m = no Hangwell in this gap.
AActor* AGREndlessSpawner::PlaceHangwell(const FVector& Near)
{
	if (!bGasPlants || !GRGasPlants::AreReady())
	{
		return nullptr;
	}
	FHitResult Hit;
	const FCollisionQueryParams Q(TEXT("GRHangwell"), true, this);
	for (int32 Try = 0; Try < 8; ++Try)
	{
		const FVector From = Near + FVector(Rng.FRandRange(-900.f, 900.f), Rng.FRandRange(-900.f, 900.f), 0.f);
		if (GetWorld()->LineTraceSingleByChannel(Hit, From, From + FVector(0.f, 0.f, 2500.f), ECC_Visibility, Q) && Hit.ImpactNormal.Z < -0.3f)
		{
			AGRHangwell* W = GetWorld()->SpawnActor<AGRHangwell>(Hit.ImpactPoint - FVector(0.f, 0.f, 60.f), FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f));
			if (W && Rig.IsValid())
			{
				Rig->AddAnchor(W);   // aim assist can find it, like any grapple rock
			}
			return W;
		}
	}
	return nullptr;
}

// Load every model and effect a run uses, once, and hold on to it. Unreal throws away anything
// nobody is holding, so between chunks things were being unloaded and loaded again: a hitch.
void AGREndlessSpawner::LoadEverything()
{
	auto Keep = [this](UObject* O) { if (O) { KeepLoaded.AddUnique(O); } };
	for (const TSoftClassPtr<AActor>& T : IslandTypes) { Keep(T.LoadSynchronous()); }
	for (const TArray<TSoftObjectPtr<UStaticMesh>>* List : { &RockMeshes, &TreeMeshes, &FernMeshes, &RuinMeshes, &RootMeshes, &CaveMeshes })
	{
		for (const TSoftObjectPtr<UStaticMesh>& M : *List) { Keep(M.LoadSynchronous()); }
	}
	for (const FSolidSwap& S : SolidSwaps)
	{
		for (const TCHAR* N : S.New) { Keep(LoadSolid(N)); }
	}
	Keep(WaterMaterial.LoadSynchronous());
	Keep(WaterfallFX.LoadSynchronous());
	Keep(WaterfallCurtainFX.LoadSynchronous());
	Keep(IslandRockMaterial.LoadSynchronous());
	for (const TCHAR* Fx : { TEXT("/Game/Free_Spells/VFX_Niagara/NS_Free_Spells_Explosion.NS_Free_Spells_Explosion"),
		TEXT("/Game/Free_Spells/VFX_Niagara/NS_Free_Spells_LevelUp.NS_Free_Spells_LevelUp") })
	{
		Keep(LoadObject<UNiagaraSystem>(nullptr, Fx));
	}
}

int32 AGREndlessSpawner::GetFlow() const
{
	const int32 Chain = Rig.IsValid() ? Rig->GetHookChain() : 0;
	return FMath::Clamp(1 + Chain / FMath::Max(1, HooksPerFlow), 1, FMath::Max(1, MaxFlow));
}

// The run is over (you fell and are back at the start): save the records and start fresh.
void AGREndlessSpawner::EndRun(const FVector& At)
{
	UE_LOG(LogTemp, Log, TEXT("Endless: run over. %.0f m, score %.0f (best %.0f m, score %.0f)"), Distance, Score, Best, BestScore);
	if (Distance > Best)
	{
		Best = Distance;
		GRSettings::SetFloat(TEXT("BestDistance"), Best);
	}
	if (Score > BestScore)
	{
		BestScore = Score;
		GRSettings::SetFloat(TEXT("BestScore"), BestScore);
	}
	ClearChunks();
	LastTop = StartTop;
	ChunkCount = 0;
	FurthestX = StartX = static_cast<float>(At.X);
	Distance = Score = 0.f;
	LastMilestone = 0;
	AGRLootOrb::CollectedThisRun = 0;
	AGRGasPod::SlicedThisRun = 0;
	CaveCentres.Reset();
	PlaceStartPods();
	++RunNumber;
	bStarted = false;   // build the first stretch again straight away
}

// Do building steps until the time is up (always at least one, so it can never get stuck).
void AGREndlessSpawner::WorkOnSteps(double Milliseconds)
{
	const double Started = FPlatformTime::Seconds();
	while (NextStep < Steps.Num())
	{
		FStep Step = MoveTemp(Steps[NextStep++]);
		if (Step.Chunk.IsValid() && !Step.Chunk->bGone)
		{
			Step.Do();
		}
		if ((FPlatformTime::Seconds() - Started) * 1000.0 >= Milliseconds)
		{
			break;
		}
	}
	if (NextStep >= Steps.Num())
	{
		Steps.Reset();
		NextStep = 0;
	}
}

void AGREndlessSpawner::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!bActive || !Rig.IsValid())
	{
		return;
	}
	const FVector P = Rig->GetBodyPosition();

	// Did you fall into the mist (or press R)? The rig counts every respawn. (It used to be
	// guessed from "you jumped back more than 200 m", so a fall before 200 m never ended the
	// run: your distance stayed and the old chunks were still there.)
	if (Rig->GetFalls() != SeenFalls)
	{
		SeenFalls = Rig->GetFalls();
		if (bStarted)
		{
			EndRun(P);
		}
	}
	if (!bStarted)
	{
		bStarted = true;
		StartX = static_cast<float>(P.X);      // the run starts wherever you first stand
		FurthestX = StartX;
		// Nothing exists yet, so build the first 120 m right now (you're standing still, a short
		// pause here doesn't matter). The rest follows in small steps like always.
		for (int32 i = 0; i < 20 && LastTop.X < P.X + FMath::Min(BuildAhead, 12000.f); ++i)
		{
			BuildChunk();
		}
		WorkOnSteps(1.0e6);
	}

	// Distance and score: only NEW ground counts, times your flow.
	FurthestX = FMath::Max(FurthestX, static_cast<float>(P.X));
	const float Now = FMath::Max(0.f, (FurthestX - StartX) / 100.f);
	Score += FMath::Max(0.f, Now - Distance) * GetFlow();
	Distance = Now;

	// Build ahead. Start a new chunk only when the last one is finished, unless you're so fast
	// that the end of the world is getting close (100 m): then hurry.
	const bool bHurry = LastTop.X < P.X + 10000.f;
	if (LastTop.X < P.X + BuildAhead && (Steps.Num() == 0 || bHurry))
	{
		BuildChunk();
	}
	WorkOnSteps(bHurry ? BuildMsPerFrame * 4.0 : BuildMsPerFrame);

	// Remove what's far behind, and work out how low you can fall here.
	float LowestTop = TNumericLimits<float>::Max();
	if (P.X < StartTop.X + 12000.f)
	{
		LowestTop = static_cast<float>(StartTop.Z);
	}
	for (int32 i = Chunks.Num() - 1; i >= 0; --i)
	{
		FChunk& C = *Chunks[i];
		if (C.X < P.X - RemoveBehind)
		{
			C.bGone = true;
			for (TWeakObjectPtr<AActor>& A : C.Actors)
			{
				if (A.IsValid())
				{
					A->Destroy();
				}
			}
			Chunks.RemoveAt(i);
			continue;
		}
		if (FMath::Abs(C.X - P.X) < 12000.f)
		{
			LowestTop = FMath::Min(LowestTop, C.TopZ);
		}
	}
	if (LowestTop < TNumericLimits<float>::Max())
	{
		Rig->SetKillHeight(LowestTop - FallDepth);
	}

	// Milestones (100, 250, 500 m, then every 500 m): a level-up burst of light around you.
	const int32 Mark = Distance >= 500.f ? FMath::FloorToInt(Distance / 500.f) * 500 : (Distance >= 250.f ? 250 : (Distance >= 100.f ? 100 : 0));
	if (Mark > LastMilestone)
	{
		LastMilestone = Mark;
		if (UNiagaraSystem* Fx = LoadObject<UNiagaraSystem>(nullptr, TEXT("/Game/Free_Spells/VFX_Niagara/NS_Free_Spells_LevelUp.NS_Free_Spells_LevelUp")))
		{
			UNiagaraFunctionLibrary::SpawnSystemAtLocation(GetWorld(), Fx, P, FRotator::ZeroRotator);
		}
	}
	// (Distance, flow and score are drawn on the gauge at your wrist / hip: no text stuck to
	// the screen, which is uncomfortable in VR. See GRGasGauge.)
}

UStaticMesh* AGREndlessSpawner::Pick(const TArray<TSoftObjectPtr<UStaticMesh>>& List)
{
	return List.Num() ? List[Rng.RandRange(0, List.Num() - 1)].LoadSynchronous() : nullptr;
}

// Places a mesh, sized by its height in cm (Size > 0) or by its width (Size < 0), with its
// bottom on At. Solid = blocks the player and catches hooks.
AActor* AGREndlessSpawner::SpawnMesh(UStaticMesh* Mesh, const FVector& At, const FRotator& Turn, float Size, bool bSolid, FChunk& Into)
{
	if (!Mesh)
	{
		return nullptr;
	}
	AStaticMeshActor* A = GetWorld()->SpawnActor<AStaticMeshActor>(At, Turn);
	if (!A)
	{
		return nullptr;
	}
	UStaticMeshComponent* C = A->GetStaticMeshComponent();
	C->SetMobility(EComponentMobility::Movable);           // made while playing, so it can't be "static"
	C->SetStaticMesh(Mesh);
	const FBoxSphereBounds B = Mesh->GetBounds();
	const float Native = Size > 0.f ? static_cast<float>(B.BoxExtent.Z) * 2.f : static_cast<float>(FMath::Max(B.BoxExtent.X, B.BoxExtent.Y)) * 2.f;
	const float Scale = FMath::Clamp(FMath::Abs(Size) / FMath::Max(1.f, Native), 0.05f, 20.f);
	A->SetActorScale3D(FVector(Scale));
	A->AddActorWorldOffset(FVector(0.f, 0.f, -static_cast<float>(B.Origin.Z - B.BoxExtent.Z) * Scale - 8.f));   // bottom on the ground
	if (bSolid)
	{
		C->SetCollisionProfileName(TEXT("BlockAll"));
	}
	else
	{
		C->SetCollisionEnabled(ECollisionEnabled::NoCollision);
		C->SetCastShadow(false);
	}
	Into.Actors.Add(A);
	return A;
}

// A point on the island's top under (X, Y), if there is one there.
bool AGREndlessSpawner::GroundOn(AActor* Island, float X, float Y, FVector& OutPoint) const
{
	FVector O, E;
	Island->GetActorBounds(false, O, E);
	FHitResult Hit;
	const bool bHit = GetWorld()->LineTraceSingleByChannel(Hit, FVector(X, Y, O.Z + E.Z + 3000.f), FVector(X, Y, O.Z - E.Z - 100.f), ECC_Visibility);
	if (!bHit || Hit.GetActor() != Island || Hit.ImpactNormal.Z < 0.75f)
	{
		return false;
	}
	OutPoint = Hit.ImpactPoint;
	return true;
}

// Plans one chunk. The island itself is made now (everything else depends on how big it turns
// out); every rock, tree, canister and vine becomes a "step" that WorkOnSteps does a little later.
void AGREndlessSpawner::BuildChunk()
{
	TSharedPtr<FChunk> Chunk = MakeShared<FChunk>();
	FChunk& C = *Chunk;
	auto Later = [this, Chunk](TFunction<void()> Do) { Steps.Add({ Chunk, MoveTemp(Do) }); };

	// Is this gap a cave? Decided first: a cave gap is made longer so the cave fits between
	// the islands without cutting into them.
	// (Fixed 23 Dec: this only checked that the LIST of caves had names in it. The cave models
	// weren't imported, so every third gap got 90 m longer with no rocks and no cave: impossible
	// to cross. Now the model must really load, or it's an ordinary gap.)
	++ChunkCount;
	UStaticMesh* CaveMesh = (CaveEvery > 0 && ChunkCount % CaveEvery == 0) ? Pick(CaveMeshes) : nullptr;
	const bool bCave = CaveMesh != nullptr;
	// ---- where the next island goes
	const FVector Before = LastTop;
	const float X = Before.X + Rng.FRandRange(IslandGap.X, IslandGap.Y) + (bCave ? CaveGapExtra : 0.f);
	const float Y = FMath::Clamp(static_cast<float>(Before.Y) + Rng.FRandRange(-1500.f, 1500.f), static_cast<float>(StartTop.Y) - SideDrift, static_cast<float>(StartTop.Y) + SideDrift);
	const float Z = FMath::Max(static_cast<float>(Before.Z) + Rng.FRandRange(Rise.X, Rise.Y), static_cast<float>(StartTop.Z) - 1500.f);
	const FVector Top(X, Y, Z);
	C.X = X;
	C.TopZ = Z;
	// Move on now, whatever happens below: if an island ever failed to load, this used to try
	// the same spot again twice a frame for ever.
	LastTop = Top;
	Chunks.Add(Chunk);

	AActor* Island = nullptr;
	if (IslandTypes.Num())
	{
		if (UClass* Cls = IslandTypes[Rng.RandRange(0, IslandTypes.Num() - 1)].LoadSynchronous())
		{
			FActorSpawnParameters SP;
			SP.SpawnCollisionHandlingOverride = ESpawnActorCollisionHandlingMethod::AlwaysSpawn;
			Island = GetWorld()->SpawnActor<AActor>(Cls, FVector(X, Y, Z), FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), SP);
		}
	}
	FVector E(1500.f, 1500.f, 1500.f);   // half its size
	if (Island)
	{
		// size it, then lift or lower it so its top is at Z
		FVector O;
		Island->GetActorBounds(false, O, E);
		const float S = Rng.FRandRange(IslandWidth.X, IslandWidth.Y) / FMath::Max(1.f, 2.f * static_cast<float>(FMath::Max(E.X, E.Y)));
		Island->SetActorScale3D(Island->GetActorScale3D() * S);
		Island->GetActorBounds(false, O, E);
		Island->AddActorWorldOffset(FVector(0.f, 0.f, Z - static_cast<float>(O.Z + E.Z)));
		Island->Tags.Add(FName(TEXT("LandingIsland")));
		Solidify(Island);   // its stalactites, roots and overgrowth sheets become solid pieces
		C.Actors.Add(Island);
	}

	// ---- STEP 1: grapple rocks along the gap, 11-21 m above the line between the islands.
	//      They come first because without them you can't cross.
	const float Span = static_cast<float>(Top.X - Before.X);
	const float CaveFrom = 0.15f, CaveTo = 0.85f;   // the cave fills the middle of the gap
	auto Rock = [this, Chunk, Later](const FVector& At, float Width)
	{
		Later([this, Chunk, At, Width] { AddAnchorRock(Pick(RockMeshes), At, Width, *Chunk); });
	};
	float LaneSide = Rng.FRand() < 0.5f ? -1.f : 1.f;
	int32 LaneTurn = 0;
	for (float T = Rng.FRandRange(500.f, 900.f); bOpenLane && T < Span - 500.f; T += Rng.FRandRange(LaneSpacing.X, LaneSpacing.Y))
	{
		if (bCave && T > Span * CaveFrom - 300.f && T < Span * CaveTo + 300.f)
		{
			continue;   // the cave's ceiling gives the hooks here
		}
		const FVector Line = FMath::Lerp(Before, Top, T / Span);
		const float Width = Rng.FRandRange(AnchorSize.X, AnchorSize.Y);
		if (LaneTurn++ % 3 == 2)
		{
			Rock(Line + FVector(0.f, Rng.FRandRange(-350.f, 350.f), Rng.FRandRange(LaneHighHeight.X, LaneHighHeight.Y)), Width);   // high overhead: a long, slow swing
		}
		else
		{
			Rock(Line + FVector(0.f, LaneSide * (Width * 0.5f + Rng.FRandRange(LaneHalfWidth.X, LaneHalfWidth.Y)), Rng.FRandRange(LaneSideHeight.X, LaneSideHeight.Y)), Width);
			LaneSide = -LaneSide;   // left, right, left, right
		}
		if (Rng.FRand() < SideRockChance * 0.6f)   // another one further out: a choice of line, and something to look at
		{
			Rock(Line + FVector(Rng.FRandRange(-200.f, 200.f), -LaneSide * Rng.FRandRange(1500.f, 2100.f), Rng.FRandRange(1300.f, 2400.f)), Rng.FRandRange(AnchorSize.X, AnchorSize.Y) * 0.85f);
		}
	}
	for (float T = Rng.FRandRange(AnchorSpacing.X, AnchorSpacing.Y); !bOpenLane && T < Span - 600.f; T += Rng.FRandRange(AnchorSpacing.X, AnchorSpacing.Y))
	{
		if (bCave && T > Span * CaveFrom - 300.f && T < Span * CaveTo + 300.f)
		{
			continue;   // the cave's ceiling gives the hooks here
		}
		const FVector Line = FMath::Lerp(Before, Top, T / Span);
		const FVector At = Line + FVector(0.f, Rng.FRandRange(-500.f, 500.f), Rng.FRandRange(AnchorHeight.X, AnchorHeight.Y));
		Rock(At, Rng.FRandRange(AnchorSize.X, AnchorSize.Y));
		if (Rng.FRand() < SideRockChance)   // an extra rock off to one side: a choice of line
		{
			const float SideWays = (Rng.FRand() < 0.5f ? -1.f : 1.f) * Rng.FRandRange(900.f, 1400.f);
			Rock(At + FVector(Rng.FRandRange(-200.f, 200.f), SideWays, Rng.FRandRange(-300.f, 300.f)), Rng.FRandRange(AnchorSize.X, AnchorSize.Y) * 0.85f);
		}
		if (Rng.FRand() < HighRockChance)   // a higher rock above the line: more to swing on, and a high road
		{
			Rock(At + FVector(Rng.FRandRange(-300.f, 300.f), Rng.FRandRange(-700.f, 700.f), Rng.FRandRange(700.f, 1100.f)), Rng.FRandRange(AnchorSize.X, AnchorSize.Y) * 0.8f);
		}
	}
	if (bCave)
	{
		const FVector In = FMath::Lerp(Before, Top, CaveFrom), Out = FMath::Lerp(Before, Top, CaveTo);
		Later([this, Chunk, CaveMesh, In, Out] { BuildCave(CaveMesh, In, Out, *Chunk); });
	}

	// ---- STEP 2: loot. A trail of orbs along a good swing line now and then (fly through to collect)
	if (Rng.FRand() < OrbTrailChance)
	{
		const float T0 = Rng.FRandRange(0.2f, 0.5f);
		const FVector Side(0.f, Rng.FRandRange(-300.f, 300.f), 0.f);
		for (int32 i = 0; i < 6; ++i)
		{
			const FVector At = FMath::Lerp(Before, Top, T0 + i * 0.05f) + Side + FVector(0.f, 0.f, 600.f + 350.f * FMath::Sin(i / 5.f * PI));   // a gentle arc
			Later([this, Chunk, At] { Chunk->Actors.Add(GetWorld()->SpawnActor<AGRLootOrb>(At, FRotator::ZeroRotator)); });
		}
	}
	// ...and glowing gas canisters to slice, at swinging height along the gap (a cave gets one inside)
	const int32 PodCount = Rng.RandRange(PodsPerGap.X, PodsPerGap.Y);
	for (int32 i = 0; i < PodCount; ++i)
	{
		const float T = (i + Rng.FRandRange(0.25f, 0.75f)) / FMath::Max(1, PodCount);
		const FVector At = FMath::Lerp(Before, Top, T) + FVector(0.f, Rng.FRandRange(-450.f, 450.f), Rng.FRandRange(PodHeight.X, PodHeight.Y));
		Later([this, Chunk, At] { if (AActor* Gas = PlaceGas(At)) { Chunk->Actors.Add(Gas); } });
	}
	// ENEMIES, one kind to a gap at most, and never before you've had time to warm up
	if (bEnemies && GREnemies::AreReady())
	{
		const float Metres = static_cast<float>(Before.X - StartTop.X) / 100.f;
		if (Metres > SnapjawFrom && SnapjawEvery > 0 && Rng.RandRange(1, SnapjawEvery) == 1)
		{
			// at hook height, a little to one side of the good line: tempting, but never the only choice
			const FVector At = FMath::Lerp(Before, Top, Rng.FRandRange(0.35f, 0.7f)) + FVector(0.f, (Rng.FRand() < 0.5f ? -1.f : 1.f) * Rng.FRandRange(350.f, 700.f), Rng.FRandRange(1500.f, 2200.f));
			Later([this, Chunk, At]
			{
				if (AGRSnapjaw* J = GetWorld()->SpawnActor<AGRSnapjaw>(At, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f)))
				{
					J->SetActorScale3D(FVector(1.6f));   // about 3 m long, the size of a small hook rock
					Chunk->Actors.Add(J);
					if (Rig.IsValid())
					{
						Rig->AddAnchor(J);
					}
				}
			});
		}
		else if (Metres > ShardsFrom && ShardsEvery > 0 && Rng.RandRange(1, ShardsEvery) == 1)
		{
			const FVector At = FMath::Lerp(Before, Top, 0.5f) + FVector(0.f, Rng.FRandRange(-1500.f, 1500.f), 2600.f);
			Later([this, Chunk, At] { if (AGRShards* F = GetWorld()->SpawnActor<AGRShards>(At, FRotator::ZeroRotator)) { Chunk->Actors.Add(F); } });
		}
	}
	// a Hangwell now and then: the safe stop when the line has gone wrong
	if (HangwellEvery > 0 && Rng.RandRange(1, HangwellEvery) == 1)
	{
		const FVector Near = FMath::Lerp(Before, Top, Rng.FRandRange(0.35f, 0.65f)) + FVector(0.f, 0.f, 600.f);
		Later([this, Chunk, Near] { if (AActor* Well = PlaceHangwell(Near)) { Chunk->Actors.Add(Well); } });
	}
	if (!Island)
	{
		return;   // no island model: at least the rocks are there to swing on
	}

	// ---- STEP 3: the island's top: trees, ferns, one overgrown ruin, and a vine between two trees
	TWeakObjectPtr<AActor> Ground = Island;
	// Finds a random spot on the island's top (up to 12 tries). False if there wasn't one.
	auto RandomTop = [this, Ground, X, Y, E](FVector& Out)
	{
		for (int32 Try = 0; Ground.IsValid() && Try < 12; ++Try)
		{
			if (GroundOn(Ground.Get(), X + Rng.FRandRange(-0.6f, 0.6f) * static_cast<float>(E.X), Y + Rng.FRandRange(-0.6f, 0.6f) * static_cast<float>(E.Y), Out))
			{
				return true;
			}
		}
		return false;
	};
	TSharedRef<TArray<FVector>> TreeSpots = MakeShared<TArray<FVector>>();   // shared by the steps below
	for (int32 i = 0; i < TreesPerIsland; ++i)
	{
		Later([this, Chunk, RandomTop, TreeSpots]
		{
			FVector Spot;
			UStaticMesh* TreeMesh = Pick(TreeMeshes);
			if (!RandomTop(Spot))
			{
				return;
			}
			if (AStaticMeshActor* Tree = Cast<AStaticMeshActor>(SpawnMesh(TreeMesh, Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(800.f, 1400.f), true, *Chunk)))
			{
				AGRStylizedNature::ApplyGenshinLook(Tree->GetStaticMeshComponent(), TreeMesh);   // (only changes the old StyleHex trees)
				TreeSpots->Add(Spot);
			}
		});
	}
	for (int32 i = 0; i < FernsPerIsland; ++i)
	{
		Later([this, Chunk, RandomTop]
		{
			FVector Spot;
			if (RandomTop(Spot))
			{
				SpawnMesh(Pick(FernMeshes), Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(110.f, 200.f), false, *Chunk);
			}
		});
	}
	Later([this, Chunk, RandomTop]
	{
		FVector Spot;
		AActor* Ruin = RandomTop(Spot) ? SpawnMesh(Pick(RuinMeshes), Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(450.f, 700.f), true, *Chunk) : nullptr;
		if (!Ruin)
		{
			return;
		}
		FVector RO, RE;
		Ruin->GetActorBounds(false, RO, RE);
		if (AActor* Hang = SpawnMesh(Pick(RootMeshes), FVector(RO.X, RO.Y, RO.Z), FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f),
			-1.6f * static_cast<float>(FMath::Max(RE.X, RE.Y)), false, *Chunk))
		{
			// lift it so the knot of the roots sits on top of the ruin and the roots drape down it
			FVector HO, HE;
			Hang->GetActorBounds(false, HO, HE);
			Hang->AddActorWorldOffset(FVector(0.f, 0.f, static_cast<float>((RO.Z + RE.Z) - (HO.Z + HE.Z)) + 20.f));
		}
	});
	Later([this, Chunk, TreeSpots]
	{
		if (TreeSpots->Num() < 2)
		{
			return;
		}
		const FVector A = (*TreeSpots)[0] + FVector(0.f, 0.f, 900.f);
		const FVector B = (*TreeSpots)[1] + FVector(0.f, 0.f, 850.f);
		// "Deferred" spawn: set the vine's end BEFORE it's built, so it's built just once.
		if (AGRVine* Vine = GetWorld()->SpawnActorDeferred<AGRVine>(AGRVine::StaticClass(), FTransform(A)))
		{
			Vine->EndPoint = B - A;
			Vine->Sag = static_cast<float>((B - A).Size()) * 0.18f;
			Vine->FinishSpawning(FTransform(A));
			Chunk->Actors.Add(Vine);
			if (Rig.IsValid())
			{
				Rig->AddVine(Vine);
			}
		}
	});
	// ---- STEP 4: a dense meadow on top (AGRStylizedNature has its own to-do list for this)
	Later([Ground]
	{
		if (AGRStylizedNature* Nature = AGRStylizedNature::Get())
		{
			Nature->DressRock(Ground.Get(), 15000);
		}
	});
}

// One floating grapple rock: sized by width, its middle on At, tagged so hooks and the aim
// assist find it.
void AGREndlessSpawner::AddAnchorRock(UStaticMesh* Mesh, const FVector& At, float Width, FChunk& Into)
{
	AActor* Rock = SpawnMesh(Mesh, At, FRotator(Rng.FRandRange(0.f, 360.f), Rng.FRandRange(0.f, 360.f), 0.f), -Width, true, Into);
	if (!Rock)
	{
		return;
	}
	FVector RO, RE;                                         // rocks float: put the rock's middle on the point
	Rock->GetActorBounds(false, RO, RE);
	Rock->AddActorWorldOffset(At - RO);
	Rock->Tags.Add(FName(TEXT("GrappleAnchor")));
	if (Rig.IsValid())
	{
		Rig->AddAnchor(Rock);
	}
	if (AGRStylizedNature* Nature = AGRStylizedNature::Get())
	{
		Nature->DressRock(Rock);   // a dense carpet of grass and flowers on top, moss on the sides
	}
}

// SOLIDIFY: swap every paper piece in an actor for a solid one (see the table at the top
// of this file), give island bodies real stone, and hide flat mist cards. Runs in the
// running game, so Blueprint islands can't put the old pieces back.
void AGREndlessSpawner::Solidify(AActor* Actor)
{
	if (!Actor)
	{
		return;
	}
	UMaterialInterface* IslandLook = IslandRockMaterial.LoadSynchronous();
	TArray<UStaticMeshComponent*> Parts;
	Actor->GetComponents<UStaticMeshComponent>(Parts);
	for (UStaticMeshComponent* P : Parts)
	{
		UStaticMesh* Mesh = P ? P->GetStaticMesh() : nullptr;
		if (!Mesh)
		{
			continue;
		}
		const FString Name = Mesh->GetName();
		// Mist cards: huge flat planes (paper). The volumetric haze does their job now.
		// (Our cave lakes are planes too, but water, tagged GRLake: those stay.)
		if (!Actor->ActorHasTag(FName(TEXT("GRLake"))) && Mesh->GetPathName().StartsWith(TEXT("/Engine/BasicShapes/Plane")) && P->GetComponentScale().GetMax() > 20.0)
		{
			P->SetVisibility(false);
			P->SetCollisionEnabled(ECollisionEnabled::NoCollision);
			continue;
		}
		// Island bodies: real scanned stone wrapped on (cones underneath included).
		if (IslandLook && Name.StartsWith(TEXT("S_FloatingMountain")))
		{
			for (int32 Slot = 0; Slot < P->GetNumMaterials(); ++Slot)
			{
				P->SetMaterial(Slot, IslandLook);
			}
			continue;
		}
		const FSolidSwap* Rule = nullptr;
		for (const FSolidSwap& S : SolidSwaps)
		{
			if (Name == S.Old)
			{
				Rule = &S;
				break;
			}
		}
		if (!Rule)
		{
			continue;
		}
		TArray<UStaticMesh*> Choices;
		for (const TCHAR* N : Rule->New)
		{
			if (UStaticMesh* M = LoadSolid(N))
			{
				Choices.Add(M);
			}
		}
		if (Choices.Num() == 0)
		{
			continue;   // the solid pieces aren't imported yet (run Scripts/import_solid_rocks.py)
		}
		UStaticMesh* New = Choices[Rng.RandRange(0, Choices.Num() - 1)];
		P->SetMobility(EComponentMobility::Movable);   // a mesh can only be changed while playing if it may move
		if (UInstancedStaticMeshComponent* Set = Cast<UInstancedStaticMeshComponent>(P))
		{
			// a grouped set (many copies in one component): refit every copy
			TArray<FTransform> Fits;
			for (int32 k = 0; k < Set->GetInstanceCount(); ++k)
			{
				FTransform W;
				if (Set->GetInstanceTransform(k, W, true))
				{
					Fits.Add(FitSolid(W, Mesh, New, Rule->bHang, Rng));
				}
			}
			Set->SetStaticMesh(New);
			Set->EmptyOverrideMaterials();               // drop the old paint so the real stone shows
			if (Fits.Num())
			{
				Set->BatchUpdateInstancesTransforms(0, Fits, true, true, true);
			}
		}
		else
		{
			const FTransform Fit = FitSolid(P->GetComponentTransform(), Mesh, New, Rule->bHang, Rng);
			P->SetStaticMesh(New);
			P->EmptyOverrideMaterials();
			P->SetWorldTransform(Fit);
		}
		P->SetCollisionEnabled(ECollisionEnabled::QueryAndPhysics);
	}
}

void AGREndlessSpawner::BuildCave(UStaticMesh* Mesh, const FVector& From, const FVector& To, FChunk& Into)
{
	// ONE whole cave per cave gap, picked from five different shapes, sized to fill the gap,
	// then DRESSED from its markers (sockets, made in Blender):
	//   Water_n  -> a lake surface      Fall_n -> a waterfall pouring down from a skylight
	//   Vine_n   -> vines draped across the ceiling and hanging down (you can swing on them)
	//   Mouth_n  -> sometimes a waterfall curtain over the entrance to fly through
	//   Exit_n   -> each way out; side ways out (the fork) get gas canisters as a reward
	// The cave is also planted (moss, ferns, grass on its ledges) and the whole cave is a
	// grapple anchor (hook the ceiling, swing through).
	const FVector Dir = (To - From).GetSafeNormal2D();
	const float Length = static_cast<float>(FVector::Dist2D(From, To));
	const FVector Mid = (From + To) * 0.5f + FVector(0.f, 0.f, 900.f);
	if (!Mesh)
	{
		return;
	}
	CaveCentres.Add(Mid);
	const FBox B = Mesh->GetBoundingBox();
	const float Scale = FMath::Clamp(Length / FMath::Max(100.f, static_cast<float>(B.GetSize().X)), static_cast<float>(CaveScale.X), static_cast<float>(CaveScale.Y));
	const bool bMirror = Rng.FRand() < 0.5f;                 // a mirrored copy: the fork turns the other way
	const FRotator Turn(0.f, Dir.Rotation().Yaw, 0.f);       // never rolled: lakes stay level, falls fall down
	const FVector Size(Scale, bMirror ? -Scale : Scale, Scale);
	const FVector At = Mid - Turn.RotateVector(FVector(B.GetCenter().X, 0.0, 0.0) * Scale);
	AStaticMeshActor* A = GetWorld()->SpawnActor<AStaticMeshActor>(At, Turn);
	if (!A)
	{
		return;
	}
	UStaticMeshComponent* C = A->GetStaticMeshComponent();
	C->SetMobility(EComponentMobility::Movable);
	C->SetStaticMesh(Mesh);
	C->SetCollisionProfileName(TEXT("BlockAll"));
	A->SetActorScale3D(Size);
	A->Tags.Add(FName(TEXT("GrappleAnchor")));
	A->Tags.Add(FName(TEXT("GRCave")));
	if (Rig.IsValid())
	{
		Rig->AddAnchor(A);
	}
	Into.Actors.Add(A);
	const FTransform T = A->GetActorTransform();

	// KEEP THE WAY THROUGH OPEN (1 Jan). The tunnels bend, so a way out can point straight at a hook rock. Roll a 4 m wide
	// ball along every way through, from before the mouth to past the exit, and take away any loose rock it meets.
	TArray<TArray<FVector>> Ways;
	AGrappleRig::CavePaths(A, Ways);
	int32 Cleared = 0;
	for (const TArray<FVector>& Way : Ways)
	{
		for (int32 k = 0; k + 1 < Way.Num(); ++k)
		{
			FCollisionQueryParams Skip(SCENE_QUERY_STAT(GRCaveWay), false, A);
			TArray<FHitResult> Found;
			GetWorld()->SweepMultiByObjectType(Found, Way[k], Way[k + 1], FQuat::Identity, FCollisionObjectQueryParams(FCollisionObjectQueryParams::AllObjects), FCollisionShape::MakeSphere(200.f), Skip);
			for (const FHitResult& H : Found)
			{
				// Only rocks this level made itself while running: never the island, another cave, or anything placed by hand.
				AStaticMeshActor* Loose = Cast<AStaticMeshActor>(H.GetActor());
				if (!Loose || Loose->IsNetStartupActor() || !Loose->ActorHasTag(FName(TEXT("GrappleAnchor"))) || Loose->ActorHasTag(FName(TEXT("GRCave"))) || Loose->IsActorBeingDestroyed()) continue;
				Loose->Destroy();
				++Cleared;
			}
		}
	}
	UE_LOG(LogTemp, Display, TEXT("CAVE %s at %.0f m, size %.2f: %d rock(s) moved out of the way"), *Mesh->GetName(), Mid.X / 100, Scale, Cleared);

	// gather the markers by kind
	TMap<FString, TArray<FVector>> Marks;
	for (const UStaticMeshSocket* S : Mesh->Sockets)
	{
		if (!S)
		{
			continue;
		}
		FString Kind, Rest;
		if (!S->SocketName.ToString().Split(TEXT("_"), &Kind, &Rest))
		{
			Kind = S->SocketName.ToString();
		}
		Marks.FindOrAdd(Kind).Add(T.TransformPosition(S->RelativeLocation));
	}

	// lakes
	UStaticMesh* Plane = LoadObject<UStaticMesh>(nullptr, TEXT("/Engine/BasicShapes/Plane.Plane"));
	UMaterialInterface* WaterLook = WaterMaterial.LoadSynchronous();
	for (const FVector& W : Marks.FindRef(TEXT("Water")))
	{
		AStaticMeshActor* Lake = GetWorld()->SpawnActor<AStaticMeshActor>(W, FRotator::ZeroRotator);
		if (Lake && Plane)
		{
			Lake->GetStaticMeshComponent()->SetMobility(EComponentMobility::Movable);
			Lake->GetStaticMeshComponent()->SetStaticMesh(Plane);
			if (WaterLook)
			{
				Lake->GetStaticMeshComponent()->SetMaterial(0, WaterLook);
			}
			Lake->GetStaticMeshComponent()->SetCollisionEnabled(ECollisionEnabled::NoCollision);
			Lake->SetActorScale3D(FVector(18.f * Scale, 18.f * Scale, 1.f));   // the plane is 1 m: the lake is ~18 m x scale across
			Lake->Tags.Add(FName(TEXT("GRLake")));
			Into.Actors.Add(Lake);
		}
	}
	// waterfalls from skylights (they fall onto the lake / cave floor)
	UNiagaraSystem* FallFX = WaterfallFX.LoadSynchronous();
	UNiagaraSystem* CurtainFX = WaterfallCurtainFX.LoadSynchronous();
	for (const FVector& F : Marks.FindRef(TEXT("Fall")))
	{
		if (FallFX)
		{
			UNiagaraFunctionLibrary::SpawnSystemAttached(FallFX, C, NAME_None, F, FRotator::ZeroRotator,
				FVector(Scale * 0.5f), EAttachLocation::KeepWorldPosition, true, ENCPoolMethod::None);
		}
	}
	// sometimes a waterfall curtain over the entrance: you fly through the water into the cave
	if (CurtainFX && Rng.FRand() < CurtainChance)
	{
		for (const FVector& M : Marks.FindRef(TEXT("Mouth")))
		{
			const FVector Over = M + FVector(0.f, 0.f, 650.f * Scale) - Dir * (150.f * Scale);
			UNiagaraFunctionLibrary::SpawnSystemAttached(CurtainFX, C, NAME_None, Over, FRotator::ZeroRotator,
				FVector(Scale * 0.6f), EAttachLocation::KeepWorldPosition, true, ENCPoolMethod::None);
		}
	}
	// vines: draped from one ceiling marker to the next, plus some hanging straight down
	const TArray<FVector> Vines = Marks.FindRef(TEXT("Vine"));
	for (int32 k = 0; k < Vines.Num(); ++k)
	{
		if (k + 1 < Vines.Num())
		{
			if (AGRVine* V = GetWorld()->SpawnActorDeferred<AGRVine>(AGRVine::StaticClass(), FTransform(Vines[k])))
			{
				V->EndPoint = Vines[k + 1] - Vines[k];
				V->Sag = Rng.FRandRange(250.f, 500.f) * Scale * 0.5f;
				V->Segments = 8;
				V->FinishSpawning(FTransform(Vines[k]));
				Into.Actors.Add(V);
				if (Rig.IsValid())
				{
					Rig->AddVine(V);   // it can snap when you fly through it, like the other vines
				}
			}
		}
		if (Rng.FRand() < 0.7f)
		{
			if (AGRVine* V = GetWorld()->SpawnActorDeferred<AGRVine>(AGRVine::StaticClass(), FTransform(Vines[k])))
			{
				V->EndPoint = FVector(Rng.FRandRange(-100.f, 100.f), Rng.FRandRange(-100.f, 100.f), -Rng.FRandRange(500.f, 1100.f) * Scale * 0.5f);
				V->Sag = 30.f;
				V->Segments = 6;
				V->FinishSpawning(FTransform(Vines[k]));
				Into.Actors.Add(V);
				if (Rig.IsValid())
				{
					Rig->AddVine(V);   // it can snap when you fly through it, like the other vines
				}
			}
		}
	}
	// side ways out (the fork's second branch): gas canisters down it as a reward for the risk
	const TArray<FVector> Exits = Marks.FindRef(TEXT("Exit"));
	for (int32 k = 1; k < Exits.Num(); ++k)
	{
		for (int32 n = 1; n <= 3; ++n)
		{
			const FVector P = FMath::Lerp(Mid, Exits[k], n / 4.f);
			if (AActor* Pod = PlaceGas(P))
			{
				Into.Actors.Add(Pod);
			}
		}
	}
	// a soft light in the middle so the inside reads in VR (the sun through the skylights does the drama)
	if (APointLight* L = GetWorld()->SpawnActor<APointLight>(Mid, FRotator::ZeroRotator))
	{
		L->PointLightComponent->SetMobility(EComponentMobility::Movable);
		L->PointLightComponent->SetIntensity(CaveFillLight);
		L->PointLightComponent->SetAttenuationRadius(1500.f * Scale);
		L->PointLightComponent->SetLightColor(FLinearColor(0.75f, 0.85f, 1.0f));   // cool cave light
		L->PointLightComponent->SetCastShadows(false);
		Into.Actors.Add(L);
	}
	// moss, ferns and grass on its ledges and floor
	if (AGRStylizedNature* Nature = AGRStylizedNature::Get())
	{
		Nature->DressRock(A, 6000);
	}
	// a canister deep inside, as a reward for going through
	if (AActor* Pod = PlaceGas(Mid + FVector(0.f, 0.f, -200.f)))
	{
		Into.Actors.Add(Pod);
	}
}

void AGREndlessSpawner::ClearChunks()
{
	Steps.Reset();      // nothing half-planned carries over into the next run
	NextStep = 0;
	for (const TSharedPtr<FChunk>& C : Chunks)
	{
		C->bGone = true;
		for (TWeakObjectPtr<AActor>& A : C->Actors)
		{
			if (A.IsValid())
			{
				A->Destroy();
			}
		}
	}
	Chunks.Reset();
}
