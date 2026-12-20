// =====================================================================================
//  GREndlessSpawner.cpp  -  what the endless spawner DOES (see the .h for the overview)
// =====================================================================================
#include "GREndlessSpawner.h"
#include "GRCompanion.h"   // the AI partner (Endless + AI partner mode)
#include "GRGasPod.h"      // gas canisters to slice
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
#include "GRVine.h"
#include "GrappleRig.h"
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
	// Three gas orbs straight ahead of where you start, so you see what they are at once.
	for (int32 i = 0; i < 3; ++i)
	{
		const FVector At = StartTop + FVector(900.f + i * 1100.f, Rng.FRandRange(-300.f, 300.f), 250.f + i * 100.f);
		GetWorld()->SpawnActor<AGRGasPod>(At, FRotator::ZeroRotator);
	}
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
}

void AGREndlessSpawner::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!bActive || !Rig.IsValid())
	{
		return;
	}
	const FVector P = Rig->GetBodyPosition();
	if (FurthestX == 0.f)
	{
		StartX = P.X;          // the run starts wherever the player first stands
		FurthestX = P.X;
	}
	// Fell into the mist and respawned at the start? That run is over: keep the best, start again.
	if (P.X < FurthestX - 20000.f)
	{
		Best = FMath::Max(Best, Distance);
		ClearChunks();
		LastTop = StartTop;
		FurthestX = P.X;
		Distance = 0.f;
		LastMilestone = 0;
		AGRLootOrb::CollectedThisRun = 0;
		AGRGasPod::SlicedThisRun = 0;
		CaveCentres.Reset();
	}
	FurthestX = FMath::Max(FurthestX, static_cast<float>(P.X));
	Distance = FMath::Max(0.f, (FurthestX - StartX) / 100.f);

	// Build ahead (a few chunks a frame at most, to avoid a hitch), remove far behind.
	for (int32 Built = 0; LastTop.X < P.X + BuildAhead && Built < 2; ++Built)
	{
		BuildChunk();
	}
	for (int32 i = Chunks.Num() - 1; i >= 0; --i)
	{
		if (Chunks[i].X < P.X - RemoveBehind)
		{
			for (TWeakObjectPtr<AActor>& A : Chunks[i].Actors)
			{
				if (A.IsValid())
				{
					A->Destroy();
				}
			}
			Chunks.RemoveAt(i);
		}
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

	if (GEngine)
	{
		GEngine->AddOnScreenDebugMessage(4205, 0.f, FColor(255, 214, 160),   // 4205: its own line (4202 is the weapon status)
			FString::Printf(TEXT("ENDLESS   %d m      best %d m      orbs %d"), FMath::RoundToInt(Distance), FMath::RoundToInt(FMath::Max(Best, Distance)), AGRLootOrb::CollectedThisRun));
	}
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

void AGREndlessSpawner::BuildChunk()
{
	FChunk C;
	// Is this gap a cave? Decided first: a cave gap is made longer so the cave fits between
	// the islands without cutting into them.
	++ChunkCount;
	const bool bCave = CaveEvery > 0 && ChunkCount % CaveEvery == 0 && CaveMeshes.Num() > 0;
	// ---- where the next island goes
	const float X = LastTop.X + Rng.FRandRange(IslandGap.X, IslandGap.Y) + (bCave ? CaveGapExtra : 0.f);
	const float Y = FMath::Clamp(static_cast<float>(LastTop.Y) + Rng.FRandRange(-1500.f, 1500.f), static_cast<float>(StartTop.Y) - SideDrift, static_cast<float>(StartTop.Y) + SideDrift);
	const float Z = FMath::Max(static_cast<float>(LastTop.Z) + Rng.FRandRange(Rise.X, Rise.Y), static_cast<float>(StartTop.Z) - 1500.f);
	C.X = X;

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
	if (!Island)
	{
		return;
	}
	// size it, then lift or lower it so its top is at Z
	FVector O, E;
	Island->GetActorBounds(false, O, E);
	const float S = Rng.FRandRange(IslandWidth.X, IslandWidth.Y) / FMath::Max(1.f, 2.f * static_cast<float>(FMath::Max(E.X, E.Y)));
	Island->SetActorScale3D(Island->GetActorScale3D() * S);
	Island->GetActorBounds(false, O, E);
	Island->AddActorWorldOffset(FVector(0.f, 0.f, Z - static_cast<float>(O.Z + E.Z)));
	Island->Tags.Add(FName(TEXT("LandingIsland")));
	Solidify(Island);   // its stalactites, roots and overgrowth sheets become solid pieces
	C.Actors.Add(Island);
	if (AGRStylizedNature* Nature = AGRStylizedNature::Get())
	{
		Nature->DressRock(Island, 15000);   // a dense meadow on top, moss down the sides
	}
	const FVector Top(X, Y, Z);

	// ---- grapple rocks along the gap, 11-21 m above the line between the islands
	//      (every CaveEvery-th gap is a floating cave instead of open rocks)
	const float Span = static_cast<float>(Top.X - LastTop.X);
	const float CaveFrom = 0.15f, CaveTo = 0.85f;   // the cave fills the middle of the gap
	for (float T = Rng.FRandRange(AnchorSpacing.X, AnchorSpacing.Y); T < Span - 600.f; T += Rng.FRandRange(AnchorSpacing.X, AnchorSpacing.Y))
	{
		if (bCave && T > Span * CaveFrom - 300.f && T < Span * CaveTo + 300.f)
		{
			continue;   // the cave's ceiling gives the hooks here
		}
		const FVector Line = FMath::Lerp(LastTop, Top, T / Span);
		const FVector At = Line + FVector(0.f, Rng.FRandRange(-500.f, 500.f), Rng.FRandRange(AnchorHeight.X, AnchorHeight.Y));
		AddAnchorRock(Pick(RockMeshes), At, Rng.FRandRange(AnchorSize.X, AnchorSize.Y), C);
		if (Rng.FRand() < SideRockChance)   // an extra rock off to one side: a choice of line
		{
			const float SideWays = (Rng.FRand() < 0.5f ? -1.f : 1.f) * Rng.FRandRange(900.f, 1400.f);
			AddAnchorRock(Pick(RockMeshes), At + FVector(Rng.FRandRange(-200.f, 200.f), SideWays, Rng.FRandRange(-300.f, 300.f)),
				Rng.FRandRange(AnchorSize.X, AnchorSize.Y) * 0.85f, C);
		}
		if (Rng.FRand() < HighRockChance)   // a higher rock above the line: more to swing on, and a high road
		{
			AddAnchorRock(Pick(RockMeshes), At + FVector(Rng.FRandRange(-300.f, 300.f), Rng.FRandRange(-700.f, 700.f), Rng.FRandRange(700.f, 1100.f)),
				Rng.FRandRange(AnchorSize.X, AnchorSize.Y) * 0.8f, C);
		}
	}
	if (bCave)
	{
		BuildCave(FMath::Lerp(LastTop, Top, CaveFrom), FMath::Lerp(LastTop, Top, CaveTo), C);
	}

	// ---- loot: a trail of orbs along a good swing line now and then (fly through to collect)
	if (Rng.FRand() < OrbTrailChance)
	{
		const float T0 = Rng.FRandRange(0.2f, 0.5f);
		const FVector Side(0.f, Rng.FRandRange(-300.f, 300.f), 0.f);
		for (int32 i = 0; i < 6; ++i)
		{
			const float T = T0 + i * 0.05f;
			const FVector At = FMath::Lerp(LastTop, Top, T) + Side + FVector(0.f, 0.f, 600.f + 350.f * FMath::Sin(i / 5.f * PI));   // a gentle arc
			if (AGRLootOrb* Orb = GetWorld()->SpawnActor<AGRLootOrb>(At, FRotator::ZeroRotator))
			{
				C.Actors.Add(Orb);
			}
		}
	}

	// ---- glowing gas canisters to slice, at swinging height along the gap (a cave gets one inside)
	const int32 PodCount = Rng.RandRange(PodsPerGap.X, PodsPerGap.Y);
	for (int32 i = 0; i < PodCount; ++i)
	{
		const float T = (i + Rng.FRandRange(0.25f, 0.75f)) / FMath::Max(1, PodCount);
		const FVector At = FMath::Lerp(LastTop, Top, T) + FVector(0.f, Rng.FRandRange(-450.f, 450.f), Rng.FRandRange(PodHeight.X, PodHeight.Y));
		if (AGRGasPod* Pod = GetWorld()->SpawnActor<AGRGasPod>(At, FRotator::ZeroRotator))
		{
			C.Actors.Add(Pod);
		}
	}

	// ---- the island's top: trees, ferns, one overgrown ruin, and a vine between two trees
	TArray<FVector> TreeSpots;
	auto RandomTop = [&](FVector& Out)
	{
		for (int32 Try = 0; Try < 12; ++Try)
		{
			if (GroundOn(Island, X + Rng.FRandRange(-0.6f, 0.6f) * static_cast<float>(E.X), Y + Rng.FRandRange(-0.6f, 0.6f) * static_cast<float>(E.Y), Out))
			{
				return true;
			}
		}
		return false;
	};
	FVector Spot;
	for (int32 i = 0; i < TreesPerIsland; ++i)
	{
		UStaticMesh* TreeMesh = Pick(TreeMeshes);
		AActor* Tree = RandomTop(Spot) ? SpawnMesh(TreeMesh, Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(800.f, 1400.f), true, C) : nullptr;
		if (AStaticMeshActor* TreeActor = Cast<AStaticMeshActor>(Tree))
		{
			AGRStylizedNature::ApplyGenshinLook(TreeActor->GetStaticMeshComponent(), TreeMesh);   // glowing Genshin leaves
		}
		if (Tree)
		{
			TreeSpots.Add(Spot);
		}
	}
	for (int32 i = 0; i < FernsPerIsland; ++i)
	{
		if (RandomTop(Spot))
		{
			SpawnMesh(Pick(FernMeshes), Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(110.f, 200.f), false, C);
		}
	}
	if (RandomTop(Spot))
	{
		if (AActor* Ruin = SpawnMesh(Pick(RuinMeshes), Spot, FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Rng.FRandRange(450.f, 700.f), true, C))
		{
			FVector RO, RE;
			Ruin->GetActorBounds(false, RO, RE);
			if (AActor* Hang = SpawnMesh(Pick(RootMeshes), FVector(RO.X, RO.Y, RO.Z), FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f),
				-1.6f * static_cast<float>(FMath::Max(RE.X, RE.Y)), false, C))
			{
				// lift it so the knot of the roots sits on top of the ruin and the roots drape down it
				FVector HO, HE;
				Hang->GetActorBounds(false, HO, HE);
				Hang->AddActorWorldOffset(FVector(0.f, 0.f, static_cast<float>((RO.Z + RE.Z) - (HO.Z + HE.Z)) + 20.f));
			}
		}
	}
	if (TreeSpots.Num() >= 2)
	{
		const FVector A = TreeSpots[0] + FVector(0.f, 0.f, 900.f);
		const FVector B = TreeSpots[1] + FVector(0.f, 0.f, 850.f);
		// "Deferred" spawn: set the vine's end BEFORE it's built, so it's built just once.
		AGRVine* Vine = GetWorld()->SpawnActorDeferred<AGRVine>(AGRVine::StaticClass(), FTransform(A));
		if (Vine)
		{
			Vine->EndPoint = B - A;
			Vine->Sag = static_cast<float>((B - A).Size()) * 0.18f;
			Vine->FinishSpawning(FTransform(A));
			C.Actors.Add(Vine);
			if (Rig.IsValid())
			{
				Rig->AddVine(Vine);
			}
		}
	}

	LastTop = Top;
	Chunks.Add(MoveTemp(C));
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

void AGREndlessSpawner::BuildCave(const FVector& From, const FVector& To, FChunk& Into)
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
	CaveCentres.Add(Mid);
	UStaticMesh* Mesh = Pick(CaveMeshes);
	if (!Mesh)
	{
		return;
	}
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
			if (AGRGasPod* Pod = GetWorld()->SpawnActor<AGRGasPod>(P, FRotator::ZeroRotator))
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
	if (AGRGasPod* Pod = GetWorld()->SpawnActor<AGRGasPod>(Mid + FVector(0.f, 0.f, -200.f), FRotator::ZeroRotator))
	{
		Into.Actors.Add(Pod);
	}
}

void AGREndlessSpawner::ClearChunks()
{
	for (FChunk& C : Chunks)
	{
		for (TWeakObjectPtr<AActor>& A : C.Actors)
		{
			if (A.IsValid())
			{
				A->Destroy();
			}
		}
	}
	Chunks.Reset();
}
