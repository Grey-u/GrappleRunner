// =====================================================================================
//  GRStylizedNature.cpp  -  what the stylized nature DOES (see the .h for the overview)
// =====================================================================================
#include "GRStylizedNature.h"

#include "Camera/PlayerCameraManager.h"
#include "Components/HierarchicalInstancedStaticMeshComponent.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "GRCutter.h"      // told about new plants, so the blades can cut them
#include "HAL/PlatformTime.h"
#include "Materials/MaterialInterface.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerStart.h"
#include "Engine/Brush.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/Paths.h"

TWeakObjectPtr<AGRStylizedNature> AGRStylizedNature::Instance;

namespace
{
	// What each kind of plant is, in EKind order: a REAL (photoscanned) plant first, our own
	// mesh as the fallback, and how tall it should end up (cm; negative = keep its size).
	// 20 Dec 2026 (Grey, design bible): scenery is realistic, so the cartoon StyleHex grass,
	// flowers, bushes and stones are out. Kite Demo field grass (recoloured green by
	// MI_GR_FieldGrass_Lush), Kite wildflowers, Project Nature ferns and solid Kite rocks in.
	// Mostly short grass with some knee-high and tall clumps (Grey: "some tall and some not").
	struct FKindSource { const TCHAR* Pack; const TCHAR* Ours; float Height; };
	#define GR_KITE(N) TEXT("/Game/KiteDemo/Environments/") TEXT(N)
	const FKindSource KindSources[] = {
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_Grass"), 32.f },
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_GrassTall"), 95.f },   // tall tufts
		{ GR_KITE("Foliage/Flowers/FieldScabious/SM_FieldScabious_01"), TEXT("SM_GR_Flowers_Pink"), 50.f },
		{ GR_KITE("Foliage/Flowers/Yarrow/SM_Yarrow"), TEXT("SM_GR_Flowers_White"), 50.f },
		{ GR_KITE("Foliage/Flowers/Buttercup/SM_Buttercup_Patch_01"), TEXT("SM_GR_Flowers_Yellow"), 32.f },
		{ GR_KITE("Foliage/Flowers/Heather/SM_Heather_Mesh_Clumps2"), TEXT("SM_GR_Flowers_Blue"), 38.f },
		{ TEXT("/Game/PN_Fern/Meshes/fern_06_06"), TEXT("SM_GR_Bush"), 110.f },
		{ GR_KITE("Rocks/River_Rock_01/SM_River_Rock_01"), TEXT("SM_GR_Rock_A"), 35.f },
		{ GR_KITE("Rocks/Medium_Boulder_001/Medium_Boulder_001"), TEXT("SM_GR_Rock_B"), 60.f },
		{ nullptr, TEXT("SM_GR_Moss_A"), -1.f },
		{ nullptr, TEXT("SM_GR_Moss_B"), -1.f },
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_Grass"), 24.f },
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_Grass"), 55.f },      // knee-high
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_Grass"), 20.f },
		{ GR_KITE("Foliage/Grass/FieldGrass/SM_FieldGrass_01"), TEXT("SM_GR_Grass"), 40.f },
	};
	#undef GR_KITE
	#undef GR_SH

	// Plant words: a mesh or actor with one of these in its name is a plant (tree, fern, bush,
	// vine...), never ground. The grass trace looks straight through plants.
	bool HasPlantWord(const FString& S)
	{
		static const TCHAR* Words[] = { TEXT("Tree"), TEXT("Fern"), TEXT("Plant"), TEXT("Foliage"), TEXT("Beech"), TEXT("Bush"),
			TEXT("Grass"), TEXT("Vine"), TEXT("Root"), TEXT("Leaf"), TEXT("Leaves"), TEXT("Ivy"), TEXT("Flower"), TEXT("Banana"),
			TEXT("Pandanus"), TEXT("Palm"), TEXT("Fol_"), TEXT("PN_"), TEXT("Moss") };
		for (const TCHAR* W : Words)
		{
			if (S.Contains(W))
			{
				return true;
			}
		}
		return false;
	}

	// A whole actor that is a plant (by its class or its name in the Outliner). NOT by what's
	// on it: a Brushify island carries ferns and bushes but is still ground (that mistake
	// made the start island get no grass, 14 Nov).
	bool IsPlant(const AActor* A)
	{
		if (HasPlantWord(A->GetClass()->GetName()))
		{
			return true;
		}
#if WITH_EDITOR
		if (HasPlantWord(A->GetActorLabel(false)))   // the name shown in the editor's Outliner
		{
			return true;
		}
#endif
		return false;
	}

	// One piece (a fern on an island, a tree) is a plant if its mesh's name says so.
	bool IsPlantPiece(const UPrimitiveComponent* C)
	{
		const UStaticMeshComponent* SM = Cast<UStaticMeshComponent>(C);
		return SM && SM->GetStaticMesh() && HasPlantWord(SM->GetStaticMesh()->GetPathName());
	}

	// Is this piece something grass can't grow on, so the trace should look through it?
	// Plants, invisible things (blocking volumes, trigger boxes), anything that moves, and the
	// sky dome / fog / mist / clouds / water. Returns the reason, or nullptr if it's ground.
	const TCHAR* NotGround(const UPrimitiveComponent* C)
	{
		if (!C)
		{
			return TEXT("nothing");
		}
		if (IsPlantPiece(C))
		{
			return TEXT("plant");
		}
		if (!C->IsVisible() || C->bHiddenInGame)
		{
			return TEXT("invisible");
		}
		// NOTE: "movable" is NOT a reason. Brushify's islands and the endless rocks are set as
		// movable in Unreal, and skipping movable things is exactly why no grass ever grew (the
		// trace went straight through every island). Only the game's own moving bits are skipped.
		const AActor* A = C->GetOwner();
		if (!A || A->IsA<ABrush>() || A->IsA<APawn>())
		{
			return TEXT("volume or player");
		}
		const FString Cls = A->GetClass()->GetName();
		if (Cls.Contains(TEXT("GasPod")) || Cls.Contains(TEXT("LootOrb")) || Cls.Contains(TEXT("Companion")) || Cls.Contains(TEXT("GrappleRig")))
		{
			return TEXT("game object");
		}
		const FString Name = A->GetClass()->GetName() + TEXT(" ") + A->GetName()
			+ (Cast<UStaticMeshComponent>(C) && Cast<UStaticMeshComponent>(C)->GetStaticMesh() ? Cast<UStaticMeshComponent>(C)->GetStaticMesh()->GetName() : FString());
		for (const TCHAR* W : { TEXT("Sky"), TEXT("Fog"), TEXT("Mist"), TEXT("Cloud"), TEXT("Water"), TEXT("Waterfall"), TEXT("Planet") })
		{
			if (Name.Contains(W))
			{
				return TEXT("sky/fog/water");
			}
		}
		return nullptr;
	}

	// What the trace looked through, and why (written to the log after baking).
	TMap<FString, int32> GSkipped;

	// Trace down to the GROUND: anything that isn't ground (see NotGround) is looked through,
	// layer after layer, until real ground is hit.
	bool GroundTrace(UWorld* World, const FVector& From, const FVector& To, FCollisionQueryParams& Params, FHitResult& Hit)
	{
		for (int32 Layer = 0; Layer < 12; ++Layer)
		{
			if (!World->LineTraceSingleByChannel(Hit, From, To, ECC_Visibility, Params))
			{
				return false;
			}
			const TCHAR* Why = NotGround(Hit.GetComponent());
			if (!Why)
			{
				return true;
			}
			if (GSkipped.Num() < 200)
			{
				GSkipped.FindOrAdd(FString(Why) + TEXT(": ") + (Hit.GetActor() ? Hit.GetActor()->GetName() : FString(TEXT("?"))))++;
			}
			Params.AddIgnoredComponent(Hit.GetComponent());   // look through it from now on
		}
		return false;
	}

	UStaticMesh* LoadPackMesh(const TCHAR* Path)
	{
		if (!Path)
		{
			return nullptr;
		}
		const FString P(Path);
		const FString Name = FPaths::GetBaseFilename(P);
		return LoadObject<UStaticMesh>(nullptr, *(P + TEXT(".") + Name));
	}
	const TCHAR* CloudNames[] = { TEXT("SM_GR_Cloud_A"), TEXT("SM_GR_Cloud_B"), TEXT("SM_GR_Cloud_C") };
	const TCHAR* ButterflyNames[] = { TEXT("SM_GR_Butterfly_Pink"), TEXT("SM_GR_Butterfly_Blue"), TEXT("SM_GR_Butterfly_Yellow") };

	UStaticMesh* LoadNatureMesh(const TCHAR* Name)
	{
		const FString Path = FString::Printf(TEXT("/Game/GrappleRunner/Nature/%s.%s"), Name, Name);
		return LoadObject<UStaticMesh>(nullptr, *Path);   // null if import_stylized.py hasn't been run yet
	}
}

AGRStylizedNature::AGRStylizedNature()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	RootComponent->SetMobility(EComponentMobility::Static);   // so baked (static) grass can hang off it
}

AGRStylizedNature* AGRStylizedNature::Get()
{
	return Instance.Get();
}

// Where the player's eyes are (the camera position; it doesn't decide anything about gameplay).
FVector AGRStylizedNature::Viewer() const
{
	if (const APlayerCameraManager* Cam = UGameplayStatics::GetPlayerCameraManager(this, 0))
	{
		return Cam->GetCameraLocation();
	}
	return GetActorLocation();
}

// One instanced component: draws many copies of one mesh cheaply.
//   bHierarchical = the "HISM" kind, which can skip whole groups of far-away copies (best for
//   thousands of grass clumps that never move). Birds, clouds and butterflies move every
//   frame, so they use the plain kind.
UInstancedStaticMeshComponent* AGRStylizedNature::MakeInstancer(UStaticMesh* Mesh, USceneComponent* AttachTo, bool bHierarchical, bool bShadows, float CullStart, float CullEnd, bool bForSaving)
{
	if (!Mesh || !AttachTo)
	{
		return nullptr;
	}
	AActor* Holder = AttachTo->GetOwner();
	const EObjectFlags Flags = bForSaving ? RF_Transactional : RF_NoFlags;   // saved with the level when baked in the editor
	UInstancedStaticMeshComponent* C = bHierarchical
		? NewObject<UHierarchicalInstancedStaticMeshComponent>(Holder, NAME_None, Flags)
		: NewObject<UInstancedStaticMeshComponent>(Holder, NAME_None, Flags);
	if (bForSaving)
	{
		C->CreationMethod = EComponentCreationMethod::Instance;
	}
	C->SetStaticMesh(Mesh);
	ApplyGenshinLook(C, Mesh);
	C->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // you swing through grass and clouds
	C->SetCastShadow(bShadows);
	C->SetMobility(bForSaving ? EComponentMobility::Static : EComponentMobility::Movable);
	C->SetUsingAbsoluteLocation(true);                        // instances are given in world space
	C->SetUsingAbsoluteRotation(true);
	C->SetUsingAbsoluteScale(true);
	if (CullEnd > 0.f)
	{
		C->SetCullDistances(static_cast<int32>(CullStart), static_cast<int32>(CullEnd));
	}
	C->RegisterComponent();
	C->AttachToComponent(AttachTo, FAttachmentTransformRules::KeepWorldTransform);
	Holder->AddInstanceComponent(C);
	return C;
}

void AGRStylizedNature::ApplyGenshinLook(UMeshComponent* C, UStaticMesh* Mesh)
{
	if (!C || !Mesh)
	{
		return;
	}
	static TSoftObjectPtr<UMaterialInterface> GrassMat(FSoftObjectPath(TEXT("/Game/GrappleRunner/Nature/M_GR_GenshinGrass.M_GR_GenshinGrass")));
	static TSoftObjectPtr<UMaterialInterface> LeafMat(FSoftObjectPath(TEXT("/Game/GrappleRunner/Nature/M_GR_GenshinLeaves.M_GR_GenshinLeaves")));
	static TSoftObjectPtr<UMaterialInterface> FieldGrassMat(FSoftObjectPath(TEXT("/Game/GrappleRunner/Look/MI_GR_FieldGrass_Lush.MI_GR_FieldGrass_Lush")));
	const FString Name = Mesh->GetName();
	if (Name.Contains(TEXT("FieldGrass")))
	{
		// Kite Demo grass, recoloured a living green (made by Scripts/realism_pass2.py)
		if (UMaterialInterface* M = FieldGrassMat.LoadSynchronous())
		{
			for (int32 Slot = 0; Slot < Mesh->GetStaticMaterials().Num(); ++Slot)
			{
				C->SetMaterial(Slot, M);
			}
		}
	}
	else if (Name.Contains(TEXT("Grass_Clump")))
	{
		if (UMaterialInterface* M = GrassMat.LoadSynchronous())
		{
			for (int32 Slot = 0; Slot < Mesh->GetStaticMaterials().Num(); ++Slot)
			{
				C->SetMaterial(Slot, M);
			}
		}
	}
	else if (Name.StartsWith(TEXT("SM_Tree_")))
	{
		// StyleHex trees: the leaf slot is the one whose material name says "Leaves".
		if (UMaterialInterface* M = LeafMat.LoadSynchronous())
		{
			const TArray<FStaticMaterial>& Mats = Mesh->GetStaticMaterials();
			for (int32 Slot = 0; Slot < Mats.Num(); ++Slot)
			{
				if (Mats[Slot].MaterialInterface && Mats[Slot].MaterialInterface->GetName().Contains(TEXT("Leaves")))
				{
					C->SetMaterial(Slot, M);
				}
			}
		}
	}
}

UStaticMesh* AGRStylizedNature::MeshFor(EKind Kind) const
{
	const int32 i = static_cast<int32>(Kind);
	return Meshes.IsValidIndex(i) ? Meshes[i].Get() : nullptr;
}

// What grows here? Smooth "noise" (a pattern of gentle random hills) is used instead of plain
// dice, so flowers come in meadows of one colour and tall grass in patches, like real fields.
AGRStylizedNature::EKind AGRStylizedNature::PickKind(const FVector& At)
{
	const float Meadow = FMath::PerlinNoise2D(FVector2D(At.X, At.Y) * 0.0009f);          // -1..1, changes every ~10 m
	const float Colour = FMath::PerlinNoise2D(FVector2D(At.Y, At.X) * 0.0006f + 17.3f);
	const float Tall = FMath::PerlinNoise2D(FVector2D(At.X, At.Y) * 0.0013f + 41.f);
	const float Roll = Rng.FRand();
	if (Roll < StoneChance)
	{
		return Rng.FRand() < 0.5f ? EKind::StoneA : EKind::StoneB;
	}
	if (Roll < StoneChance + BushChance)
	{
		return EKind::Bush;
	}
	if (Meadow > 0.1f && Rng.FRand() < FlowerChance * 2.5f)
	{
		return Colour < -0.25f ? EKind::FlowerBlue : Colour < 0.f ? EKind::FlowerWhite : Colour < 0.25f ? EKind::FlowerPink : EKind::FlowerYellow;
	}
	if (Rng.FRand() < FlowerChance * 0.25f)                                                  // the odd stray flower anywhere
	{
		return static_cast<EKind>(static_cast<int32>(EKind::FlowerPink) + Rng.RandRange(0, 3));
	}
	if (Tall > 0.2f && Rng.FRand() < TallGrassChance * 3.f)
	{
		return EKind::Tall;
	}
	const int32 G = Rng.RandRange(0, 4);   // one of the five grass clumps
	return G == 0 ? EKind::Grass : static_cast<EKind>(static_cast<int32>(EKind::Grass2) + G - 1);
}

// Random turn and size; tilted halfway towards the slope so clumps hug the ground.
FTransform AGRStylizedNature::ClumpTransform(const FVector& At, const FVector& Normal, EKind Kind)
{
	const FVector Up = (FVector::UpVector + Normal).GetSafeNormal();
	const FQuat Tilt = FQuat::FindBetweenNormals(FVector::UpVector, Up);
	const FQuat Spin(FVector::UpVector, Rng.FRandRange(0.f, 2.f * PI));
	const int32 k = static_cast<int32>(Kind);
	const float S = (KindScale.IsValidIndex(k) ? KindScale[k] : 1.f) * Rng.FRandRange(0.75f, 1.3f);   // right height, give or take
	// Grass is spread WIDE but kept low (foot height), so the clumps join into a carpet with no
	// dirt showing between them (15 Nov, seen in the editor: thin tufts with bare ground).
	const bool bGrass = Kind == EKind::Grass || Kind == EKind::Tall || Kind == EKind::Grass2 || Kind == EKind::Grass3
		|| Kind == EKind::Grass4 || Kind == EKind::Grass5;
	const float Wide = bGrass ? GrassWidth : 1.f;
	return FTransform(Tilt * Spin, At - Normal * 3.f, FVector(S * Wide, S * Wide, S));   // sink 3 cm so no roots float
}

// Moss lies fully along the surface (tops, slopes and sides), unlike grass which grows up.
FTransform AGRStylizedNature::MossTransform(const FVector& At, const FVector& Normal)
{
	const FQuat Lie = FQuat::FindBetweenNormals(FVector::UpVector, Normal);
	const FQuat Spin(FVector::UpVector, Rng.FRandRange(0.f, 2.f * PI));
	const float S = Rng.FRandRange(1.0f, 2.2f);
	return FTransform(Lie * Spin, At - Normal * 2.f, FVector(S));
}

// Load the meshes for each kind (StyleHex first, ours as fallback) and how much to scale each.
bool AGRStylizedNature::LoadMeshes()
{
	Meshes.Reset();
	KindScale.Reset();
	for (const FKindSource& K : KindSources)
	{
		UStaticMesh* M = LoadPackMesh(K.Pack);
		if (!M)
		{
			M = LoadNatureMesh(K.Ours);   // the pack isn't there: use our own
		}
		Meshes.Add(M);
		float Scale = 1.f;
		if (M && K.Height > 0.f)
		{
			const float NativeHeight = FMath::Max(1.f, static_cast<float>(M->GetBounds().BoxExtent.Z) * 2.f);
			Scale = K.Height / NativeHeight;
		}
		KindScale.Add(Scale);
	}
	TreeMeshes.Reset();
	// Real trees (European Beech, photoscanned), not the cartoon StyleHex ones (20 Dec 2026).
	for (const TCHAR* T : { TEXT("SM_EuropeanBeech_Forest_01"), TEXT("SM_EuropeanBeech_Forest_02"), TEXT("SM_EuropeanBeech_Forest_04"), TEXT("SM_EuropeanBeech_Sapling_01") })
	{
		const FString Path = FString::Printf(TEXT("/Game/EuropeanBeech/Geometry/SimpleWind/%s.%s"), T, T);
		if (UStaticMesh* M = LoadObject<UStaticMesh>(nullptr, *Path))
		{
			TreeMeshes.Add(M);
		}
	}
	return Meshes.Num() > 0 && Meshes[0] != nullptr;
}

// Make one instanced component per kind of plant, then plant the whole level.
//   bForSaving = called in the editor (PlantGrassNow): the components are made so they're
//   saved with the level, and don't move (cheaper).
void AGRStylizedNature::PlantLevelGrass(bool bForSaving)
{
	for (UInstancedStaticMeshComponent* Old : LevelGrass)
	{
		if (Old)
		{
			RemoveInstanceComponent(Old);
			Old->DestroyComponent();
		}
	}
	LevelGrass.Reset();
	for (UInstancedStaticMeshComponent* Old : LevelTrees)
	{
		if (Old)
		{
			RemoveInstanceComponent(Old);
			Old->DestroyComponent();
		}
	}
	LevelTrees.Reset();
	for (UStaticMesh* T : TreeMeshes)
	{
		LevelTrees.Add(MakeInstancer(T, RootComponent, true, true, 25000.f, 35000.f, bForSaving));   // trees: shadows on, seen from far
	}
	Spots.Reset();
	Planted = 0;
	Rng.Initialize(1234);   // same grass every time on the same level
	for (int32 k = 0; k < static_cast<int32>(EKind::Count); ++k)
	{
		const bool bSmall = k <= static_cast<int32>(EKind::FlowerBlue) || k >= static_cast<int32>(EKind::MossA);   // grass, flowers, moss
		UInstancedStaticMeshComponent* C = MakeInstancer(Meshes[k], RootComponent, true, !bSmall,
			bSmall ? GrassCullStart : GrassCullStart * 3.f, bSmall ? GrassCullEnd : GrassCullEnd * 3.f, bForSaving);
		LevelGrass.Add(C);
	}
	ScatterOnLevel();
}

void AGRStylizedNature::PlantGrassNow()
{
	if (!LoadMeshes())
	{
		UE_LOG(LogTemp, Warning, TEXT("Stylized nature: meshes not found. Run Scripts/import_stylized.py first."));
		return;
	}
	Modify();
	PlantLevelGrass(true);
	bBaked = true;
	UE_LOG(LogTemp, Log, TEXT("Stylized nature: baked %d clumps into the level"), Planted);
}

void AGRStylizedNature::BeginPlay()
{
	Super::BeginPlay();
	Instance = this;
	Rng.Initialize(1234);   // same grass every time on the same level

	if (!LoadMeshes())
	{
		UE_LOG(LogTemp, Warning, TEXT("Stylized nature: meshes not found. Run Scripts/import_stylized.py in the editor once."));
		SetActorTickEnabled(false);
		return;
	}

	// ---- 1. the level's grass ----
	if (bBaked)
	{
		// Planted in the editor already (PlantGrassNow, run by bake_grass.py): it's saved in the
		// level, so just note where it is, for the butterflies.
		for (UInstancedStaticMeshComponent* Set : LevelGrass)
		{
			for (int32 i = 0; Set && i < Set->GetInstanceCount() && Spots.Num() < 40000; i += 3)
			{
				FTransform T;
				Set->GetInstanceTransform(i, T, true);
				Spots.Add(T.GetLocation());
			}
		}
		UE_LOG(LogTemp, Log, TEXT("Stylized nature: using the grass baked into the level"));
	}
	else
	{
		PlantLevelGrass(false);
	}

	const FVector Eye = Viewer();
	FlockFollow = Eye;

	// ---- 2. clouds ----
	for (const TCHAR* Name : CloudNames)
	{
		UInstancedStaticMeshComponent* Set = MakeInstancer(LoadNatureMesh(Name), RootComponent, false, false, 0.f, 0.f);
		if (Set)
		{
			Set->ComponentTags.Add(TEXT("NoCut"));
		}
		CloudSets.Add(Set);
	}
	for (int32 i = 0; i < CloudCount; ++i)
	{
		FCloud C;
		C.Set = i % CloudSets.Num();
		if (!CloudSets[C.Set])
		{
			continue;
		}
		C.Index = CloudSets[C.Set]->AddInstance(FTransform::Identity, true);
		Clouds.Add(C);
		PlaceCloud(Clouds.Num() - 1, Eye, false);
	}

	// ---- 3. birds: each flock circles a point out in the sky ----
	BirdSet = MakeInstancer(LoadNatureMesh(TEXT("SM_GR_Bird")), RootComponent, false, false, 0.f, 0.f);
	if (BirdSet)
	{
		BirdSet->ComponentTags.Add(TEXT("NoCut"));   // the blades never slice birds (the 20 Dec log shows they were)
		for (int32 f = 0; f < Flocks; ++f)
		{
			FFlock F;
			const float A = Rng.FRandRange(0.f, 2.f * PI);
			F.Offset = FVector(FMath::Cos(A), FMath::Sin(A), 0.f) * Rng.FRandRange(4000.f, 12000.f) + FVector(0.f, 0.f, Rng.FRandRange(-1500.f, 4000.f));
			F.Radius = Rng.FRandRange(2500.f, 6000.f);
			F.Angle = Rng.FRandRange(0.f, 2.f * PI);
			F.Speed = (Rng.FRand() < 0.5f ? -1.f : 1.f) * Rng.FRandRange(900.f, 1400.f) / F.Radius;   // ~10-14 m/s along the circle
			FlockList.Add(F);
			for (int32 b = 0; b < BirdsPerFlock; ++b)
			{
				// a loose V: the leader in front, the others behind and to the sides
				const float Side = (b % 2 == 0 ? 1.f : -1.f) * ((b + 1) / 2) * 260.f;
				BirdLocal.Add(FVector(-FMath::Abs(Side) * 0.9f + Rng.FRandRange(-60.f, 60.f), Side, Rng.FRandRange(-80.f, 80.f)));
				BirdSet->AddInstance(FTransform::Identity, true);
			}
		}
	}

	// ---- 4. butterflies ----
	for (const TCHAR* Name : ButterflyNames)
	{
		UInstancedStaticMeshComponent* Set = MakeInstancer(LoadNatureMesh(Name), RootComponent, false, false, 0.f, 0.f);
		if (Set)
		{
			Set->ComponentTags.Add(TEXT("NoCut"));
		}
		ButterflySets.Add(Set);
	}
	for (int32 i = 0; i < Butterflies; ++i)
	{
		FButterfly B;
		B.Set = i % ButterflySets.Num();
		if (!ButterflySets[B.Set])
		{
			continue;
		}
		B.Index = ButterflySets[B.Set]->AddInstance(FTransform(FQuat::Identity, Eye, FVector(0.001f)), true);   // hidden until it has a home
		B.Phase = Rng.FRandRange(0.f, 2.f * PI);
		B.Pos = Eye;
		ButterflyList.Add(B);
	}
	UE_LOG(LogTemp, Log, TEXT("Stylized nature: %d grass clumps, %d clouds, %d birds, %d butterflies"),
		Planted, Clouds.Num(), BirdLocal.Num(), ButterflyList.Num());
}

void AGRStylizedNature::EndPlay(const EEndPlayReason::Type Reason)
{
	if (Instance.Get() == this)
	{
		Instance.Reset();
	}
	Super::EndPlay(Reason);
}

// Look down on every solid, non-moving, VISIBLE thing in the level and plant grass on its flat
// tops. Nearest first (from where you start), and each mesh gets a fair share, so one huge
// floor far below can't use up all the planting before your islands get any.
void AGRStylizedNature::ScatterOnLevel()
{
	TArray<TArray<FTransform>> ByKind;   // collected first, then added in one go per kind (much faster)
	ByKind.SetNum(static_cast<int32>(EKind::Count));

	// Where to start: the player start (editor) or you (playing).
	FVector From = GetActorLocation();
	if (const APawn* Me = UGameplayStatics::GetPlayerPawn(this, 0))
	{
		From = Me->GetActorLocation();
	}
	else
	{
		for (TActorIterator<APlayerStart> It(GetWorld()); It; ++It)
		{
			From = It->GetActorLocation();
			break;
		}
	}

	// Every visible, solid, still actor you could stand on: islands (also the ones built from
	// instanced pieces, which the first version skipped), rocks, ruins, ledges.
	struct FTarget { AActor* Actor; FBox Box; double Dist; };
	TArray<FTarget> Targets;
	FCollisionQueryParams Params(TEXT("GRGrass"), true);   // true = trace the real shape, not a rough box
	Params.AddIgnoredActor(this);
	for (TActorIterator<AActor> It(GetWorld()); It; ++It)
	{
		AActor* A = *It;
		if (A == this || A->IsHidden() || A->IsA<APawn>() || !A->GetRootComponent())
		{
			continue;
		}
		if (IsPlant(A))
		{
			Params.AddIgnoredActor(A);   // see through trees and plants down to the ground
			continue;
		}
		if (A->ActorHasTag(FName(TEXT("NoGrass"))))
		{
			continue;   // (movable is fine: the islands themselves are movable)
		}
		bool bSolid = false;
		TArray<UPrimitiveComponent*> Prims;
		A->GetComponents(Prims);
		for (const UPrimitiveComponent* P : Prims)
		{
			if (P && P->IsVisible() && P->IsCollisionEnabled() && P->GetCollisionResponseToChannel(ECC_Visibility) == ECR_Block)
			{
				bSolid = true;
				break;
			}
		}
		if (!bSolid)
		{
			continue;
		}
		FVector O, E;
		A->GetActorBounds(true, O, E);
		if (E.X < 75.f || E.Y < 75.f || E.X > 60000.f || E.Y > 60000.f)
		{
			continue;   // too small to stand on, or a giant floor / sky dome
		}
		Targets.Add({ A, FBox(O - E, O + E), FVector::Dist(O, From) });
	}
	Targets.Sort([](const FTarget& L, const FTarget& R) { return L.Dist < R.Dist; });
	TSet<const AActor*> Ground;            // every actor that counts as ground
	for (const FTarget& T : Targets)
	{
		Ground.Add(T.Actor);
	}
	TSet<FIntPoint> Done;                  // one clump per 40 cm square, even where islands overlap
	int32 NoGround = 0, TooSteep = 0, Overhang = 0;   // for the log: why traces didn't plant
	TSet<FIntPoint> TreeCells;             // one tree per TreeGap square
	TArray<TArray<FTransform>> TreesBy;
	TreesBy.SetNum(LevelTrees.Num());
	int32 Trees = 0;
	GSkipped.Reset();

	int32 Traces = 0;
	const int32 MaxTraces = 2500000;      // baked in the editor, so it can take its time
	const int32 MaxPerActor = 60000;      // traces any one actor may use (huge ones get wider spacing)
	for (const FTarget& T : Targets)
	{
		if (Planted >= MaxClumps || Traces >= MaxTraces)
		{
			break;
		}
		const FBox& Box = T.Box;
		const FVector Size = Box.GetSize();
		const float Gap = FMath::Max(GrassSpacing, FMath::Sqrt(static_cast<float>(Size.X * Size.Y) / MaxPerActor));
		for (float X = Box.Min.X; X < Box.Max.X && Traces < MaxTraces; X += Gap)
		{
			for (float Y = Box.Min.Y; Y < Box.Max.Y && Traces < MaxTraces; Y += Gap)
			{
				const FVector Top = FVector(X + Rng.FRandRange(-0.45f, 0.45f) * Gap, Y + Rng.FRandRange(-0.45f, 0.45f) * Gap, Box.Max.Z + 50.f);
				FHitResult Hit;
				++Traces;
				// The first thing hit from above must be part of THIS actor, and flat enough.
				// Grass grows on the first real ground below (whatever actor it belongs to).
				if (!GroundTrace(GetWorld(), Top, FVector(Top.X, Top.Y, Box.Min.Z - 50.f), Params, Hit))
				{
					++NoGround;
					continue;
				}
				if (Hit.ImpactNormal.Z < MinFlatness)
				{
					++TooSteep;
					continue;
				}
				// No overhang: a wide grass clump needs ground under its EDGES too, not just its
				// middle, or it sticks out into the air off narrow ledges (Grey's screenshot,
				// 15 Nov). Check four points round it; any drop of more than 40 cm = skip.
				{
					const float Reach = 45.f * GrassWidth;
					bool bSolidAround = true;
					const FVector Around[4] = { FVector(Reach, 0, 0), FVector(-Reach, 0, 0), FVector(0, Reach, 0), FVector(0, -Reach, 0) };
					for (const FVector& O : Around)
					{
						FHitResult Edge;
						const FVector EdgeTop = Hit.ImpactPoint + O + FVector(0.f, 0.f, 60.f);
						if (!GroundTrace(GetWorld(), EdgeTop, EdgeTop - FVector(0.f, 0.f, 100.f), Params, Edge))
						{
							bSolidAround = false;
							break;
						}
					}
					if (!bSolidAround)
					{
						++Overhang;
						continue;
					}
				}
				const FIntPoint Cell(FMath::FloorToInt(Hit.ImpactPoint.X / GrassSpacing), FMath::FloorToInt(Hit.ImpactPoint.Y / GrassSpacing));
				if (Done.Contains(Cell))
				{
					continue;
				}
				Done.Add(Cell);
				if (FMath::PerlinNoise2D(FVector2D(Hit.ImpactPoint.X, Hit.ImpactPoint.Y) * 0.0021f) < -0.55f)
				{
					continue;   // the odd bare patch, so it looks natural, not carpeted
				}
				const EKind K = PickKind(Hit.ImpactPoint);
				if (LevelGrass[static_cast<int32>(K)])
				{
					ByKind[static_cast<int32>(K)].Add(ClumpTransform(Hit.ImpactPoint, Hit.ImpactNormal, K));
					Spots.Add(Hit.ImpactPoint);
					++Planted;
				}
				// Now and then a tree (StyleHex birch / broadleaf), never two close together, on fairly flat ground.
				if (LevelTrees.Num() > 0 && Hit.ImpactNormal.Z > 0.85f && Rng.FRand() < TreeChance)
				{
					const FIntPoint TC(FMath::FloorToInt(Hit.ImpactPoint.X / TreeGap), FMath::FloorToInt(Hit.ImpactPoint.Y / TreeGap));
					bool bFree = true;
					for (int32 dx = -1; dx <= 1 && bFree; ++dx)
					{
						for (int32 dy = -1; dy <= 1 && bFree; ++dy)
						{
							bFree = !TreeCells.Contains(TC + FIntPoint(dx, dy));
						}
					}
					const int32 Ti = Rng.RandRange(0, LevelTrees.Num() - 1);
					if (bFree && LevelTrees[Ti] && TreeMeshes.IsValidIndex(Ti))
					{
						TreeCells.Add(TC);
						const float H = FMath::Max(1.f, static_cast<float>(TreeMeshes[Ti]->GetBounds().BoxExtent.Z) * 2.f);
						const float TS = Rng.FRandRange(TreeHeight.X, TreeHeight.Y) / H;
						TreesBy[Ti].Add(FTransform(FRotator(0.f, Rng.FRandRange(0.f, 360.f), 0.f), Hit.ImpactPoint - FVector(0.f, 0.f, 10.f), FVector(TS)));
						++Trees;
					}
				}
				if (Rng.FRand() < MossUnderGrass)
				{
					const int32 M = static_cast<int32>(Rng.FRand() < 0.5f ? EKind::MossA : EKind::MossB);
					ByKind[M].Add(MossTransform(Hit.ImpactPoint, Hit.ImpactNormal));
				}
			}
		}
	}
	for (int32 k = 0; k < ByKind.Num(); ++k)
	{
		if (LevelGrass[k] && ByKind[k].Num() > 0)
		{
			LevelGrass[k]->AddInstances(ByKind[k], false, true);   // (transforms, don't need the numbers back, world space)
		}
	}
	for (int32 t = 0; t < TreesBy.Num(); ++t)
	{
		if (LevelTrees[t] && TreesBy[t].Num() > 0)
		{
			LevelTrees[t]->AddInstances(TreesBy[t], false, true);
		}
	}
	UE_LOG(LogTemp, Log, TEXT("Stylized nature: %d actors looked at, %d traces, %d clumps, %d trees (no ground below: %d, too steep: %d, would overhang: %d)"),
		Targets.Num(), Traces, Planted, Trees, NoGround, TooSteep, Overhang);
	GSkipped.ValueSort([](int32 L, int32 R) { return L > R; });
	int32 Shown = 0;
	for (const TPair<FString, int32>& P : GSkipped)
	{
		if (++Shown > 12)
		{
			break;
		}
		UE_LOG(LogTemp, Log, TEXT("Stylized nature:   looked through %s  x%d"), *P.Key, P.Value);
	}
}

// =====================================================================================
//  PLANTING ON ROCKS AND ISLANDS THAT APPEAR WHILE YOU PLAY
//
//  The old way did everything the moment a rock appeared: up to 24,000 spots, five "what's
//  below here?" checks each, in ONE frame. That froze the game for up to half a second every
//  time an island was built (seen in the 20 Dec log), which in a headset is sickening.
//
//  The new way (23 Dec) is a to-do list:
//    DressRock      just writes the rock on the list. Costs nothing.
//    WorkOnDressing runs every frame and works on the first rock for DressMsPerFrame
//                   milliseconds, then stops until the next frame.
//  Each rock is done in two passes:
//    1. MAP    one check per spot, straight down: how high is the ground here, which way does
//              it face? This makes a small height map.
//    2. PLANT  read the map. A clump needs ground under its edges too; the map already knows
//              the ground on all four sides, so no more checks are needed (5x less work).
//  Rocks are built 300 m ahead of you and grass is only drawn within 65 m, so it's always
//  finished long before you can see it.
// =====================================================================================
void AGRStylizedNature::DressRock(AActor* Rock, int32 MaxOnIt)
{
	if (!Rock || !Rock->GetRootComponent() || !Meshes.IsValidIndex(0) || !Meshes[0])
	{
		return;
	}
	FVector Origin, Extent;
	Rock->GetActorBounds(true, Origin, Extent);
	if (Extent.X < 1.f || Extent.Y < 1.f || Extent.ContainsNaN())
	{
		return;   // nothing solid to plant on
	}
	FDressJob Job;
	Job.Rock = Rock;
	Job.Box = FBox(Origin - Extent, Origin + Extent);
	Job.MaxOnIt = MaxOnIt;
	// Spot spacing: the usual gap, or wider on something huge so it never needs too many spots.
	Job.Gap = FMath::Max(GrassSpacing * 0.85f, FMath::Sqrt(static_cast<float>(4.f * Extent.X * Extent.Y) / (MaxOnIt * 1.6f)));
	Job.Across = FMath::Max(1, FMath::CeilToInt(static_cast<float>(2.f * Extent.X) / Job.Gap));
	Job.Deep = FMath::Max(1, FMath::CeilToInt(static_cast<float>(2.f * Extent.Y) / Job.Gap));
	Job.Params = FCollisionQueryParams(TEXT("GRGrassRock"), true);   // true = the real shape, not a rough box
	DressJobs.Add(MoveTemp(Job));
}

void AGRStylizedNature::WorkOnDressing()
{
	// In the first second of Play (still loading anyway) take bigger bites, so the start is green.
	const double Budget = (Clock < 1.f ? FMath::Max(DressMsPerFrame, 10.f) : DressMsPerFrame) / 1000.0;
	const double Started = FPlatformTime::Seconds();
	while (DressJobs.Num() > 0 && FPlatformTime::Seconds() - Started < Budget)
	{
		FDressJob& Job = DressJobs[0];
		if (!Job.Rock.IsValid())
		{
			DressJobs.RemoveAt(0);   // the run cleared this rock away before its turn came
			continue;
		}
		// 32 spots at a time, then look at the clock again.
		bool bDone = false;
		for (int32 i = 0; i < 32 && !bDone; ++i)
		{
			bDone = Job.bMapped ? PlantOneSpot(Job) : MapOneSpot(Job);
		}
		if (bDone)
		{
			FinishDressing(Job);
			DressJobs.RemoveAt(0);
		}
	}
}

// Pass 1: look straight down on one spot and write down the ground there. Any part of the
// actor counts as ground (Brushify's islands are built from instanced pieces).
bool AGRStylizedNature::MapOneSpot(FDressJob& Job)
{
	const int32 Total = Job.Across * Job.Deep;
	if (Job.Map.Num() == 0)
	{
		Job.Map.SetNum(Total);
	}
	FGroundSpot& Spot = Job.Map[Job.Next];
	// A little random shift, so the grass isn't planted in visible rows.
	const float X = static_cast<float>(Job.Box.Min.X) + (Job.Next % Job.Across + 0.5f + Rng.FRandRange(-0.4f, 0.4f)) * Job.Gap;
	const float Y = static_cast<float>(Job.Box.Min.Y) + (Job.Next / Job.Across + 0.5f + Rng.FRandRange(-0.4f, 0.4f)) * Job.Gap;
	FHitResult Hit;
	if (GroundTrace(GetWorld(), FVector(X, Y, Job.Box.Max.Z + 50.f), FVector(X, Y, Job.Box.Min.Z - 50.f), Job.Params, Hit)
		&& Hit.GetActor() == Job.Rock.Get())
	{
		Spot.At = Hit.ImpactPoint;
		Spot.Normal = Hit.ImpactNormal;
		Spot.bGround = true;
	}
	if (++Job.Next >= Total)
	{
		Job.bMapped = true;   // the map is complete: start planting from the first spot
		Job.Next = 0;
	}
	return false;
}

// Pass 2: plant one spot, if it's flat enough and there's ground on all four sides of it.
// Returns true when the whole rock is done.
bool AGRStylizedNature::PlantOneSpot(FDressJob& Job)
{
	const int32 Total = Job.Across * Job.Deep;
	const int32 Here = Job.Next++;
	const FGroundSpot& Spot = Job.Map[Here];
	if (Spot.bGround && Spot.Normal.Z >= MinFlatness)
	{
		EKind K = PickKind(Spot.At);
		if (Job.MaxOnIt < 1000 && (K == EKind::StoneA || K == EKind::StoneB || K == EKind::Bush))
		{
			K = EKind::Grass;   // keep the swing rocks clean of extra lumps
		}
		FTransform Xf = ClumpTransform(Spot.At, Spot.Normal, K);
		// No overhang: a wide clump whose edge has no ground under it sticks out into the air
		// (Grey's screenshot, 15 Nov). Fixed 28 Dec: it used to look 45 cm out, but the real field
		// grass is metres wide, so whole lawns hung off the rocks. Now it measures THIS clump, and
		// near an edge it plants a narrower one, or none. Ground may be 60 cm higher or 40 lower.
		const UStaticMesh* Mesh = MeshFor(K);
		const float Radius = (Mesh ? static_cast<float>(FMath::Max(Mesh->GetBounds().BoxExtent.X, Mesh->GetBounds().BoxExtent.Y)) : 45.f) * static_cast<float>(Xf.GetScale3D().X);
		const int32 Cx = Here % Job.Across, Cy = Here / Job.Across;
		auto GroundAllRound = [&Job, &Spot, Cx, Cy](float Reach)
		{
			for (int32 a = 0; a < 8; ++a)                       // eight directions, half way out and all the way out
			{
				for (float Part : { 0.5f, 1.f })
				{
					const float Turn = a * PI / 4.f;
					const int32 X = Cx + FMath::RoundToInt(FMath::Cos(Turn) * Reach * Part / Job.Gap), Y = Cy + FMath::RoundToInt(FMath::Sin(Turn) * Reach * Part / Job.Gap);
					if (X < 0 || Y < 0 || X >= Job.Across || Y >= Job.Deep) return false;
					const FGroundSpot& Edge = Job.Map[Y * Job.Across + X];
					const double Rise = Edge.bGround ? Edge.At.Z - Spot.At.Z : -1000.0;
					if (Rise < -40.0 - Reach * Part * 0.35 || Rise > 60.0 + Reach * Part * 0.35) return false;
				}
			}
			return true;
		};
		bool bSolidAround = false;
		for (float Narrow : { 1.f, 0.6f, 0.35f })
		{
			if (!GroundAllRound(FMath::Max(Radius * Narrow, Job.Gap))) continue;
			const FVector Sc = Xf.GetScale3D();
			Xf.SetScale3D(FVector(Sc.X * Narrow, Sc.Y * Narrow, Sc.Z * FMath::Lerp(0.6f, 1.f, Narrow)));
			bSolidAround = true;
			break;
		}
		if (bSolidAround)
		{
			Job.Waiting.FindOrAdd(static_cast<int32>(K)).Add(Xf);
			Spots.Add(Spot.At);
			++Job.Count;
			if (Rng.FRand() < MossUnderGrass)
			{
				const EKind M = Rng.FRand() < 0.5f ? EKind::MossA : EKind::MossB;
				Job.Waiting.FindOrAdd(static_cast<int32>(M)).Add(MossTransform(Spot.At, Spot.Normal));
			}
		}
	}
	return Job.Next >= Total || Job.Count >= Job.MaxOnIt;
}

// Everything for this rock is decided: hand each kind of plant to Unreal in ONE go (much
// cheaper than one at a time), fixed to the rock so it disappears when the rock does.
void AGRStylizedNature::FinishDressing(FDressJob& Job)
{
	AActor* Rock = Job.Rock.Get();
	for (TPair<int32, TArray<FTransform>>& Kind : Job.Waiting)
	{
		// Islands (hundreds of clumps) use the kind of set that can skip whole far-away groups.
		// Small rocks (a few dozen) use the plain kind: less overhead.
		const bool bBig = Kind.Value.Num() > 400;
		if (UInstancedStaticMeshComponent* Set = MakeInstancer(MeshFor(static_cast<EKind>(Kind.Key)), Rock->GetRootComponent(), bBig, false, GrassCullStart, GrassCullEnd))
		{
			Set->AddInstances(Kind.Value, false, true);   // (transforms, don't need the numbers back, world space)
		}
	}
	if (Spots.Num() > 90000)
	{
		Spots.RemoveAt(0, 30000);   // forget the oldest spots (long behind you) so the list stays small
	}
	// Tell the blades' cutter about the new plants, so you can slice them too.
	for (TActorIterator<AGRCutter> It(GetWorld()); It; ++It)
	{
		It->NoteActor(Rock);
		break;
	}
}

// Put cloud i somewhere around Near: anywhere in the ring, or (bFar) out at the edge, so a
// cloud you've left behind reappears in the distance rather than popping up beside you.
void AGRStylizedNature::PlaceCloud(int32 i, const FVector& Near, bool bFar)
{
	FCloud& C = Clouds[i];
	const float A = Rng.FRandRange(0.f, 2.f * PI);
	const float D = bFar ? Rng.FRandRange(CloudFar * 0.75f, CloudFar * 0.95f) : Rng.FRandRange(CloudNear, CloudFar * 0.9f);
	// Clouds sit below you: a sea of clouds under the islands (never in your way).
	const float Z = Rng.FRandRange(CloudHeight.X, CloudHeight.Y);
	C.Pos = Near + FVector(FMath::Cos(A) * D, FMath::Sin(A) * D, Z);
	C.Scale = Rng.FRandRange(CloudScale.X, CloudScale.Y);
	C.Yaw = Rng.FRandRange(0.f, 360.f);
}

void AGRStylizedNature::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	Clock += DeltaSeconds;
	WorkOnDressing();   // plant a little more grass on rocks that have just appeared
	const FVector Eye = Viewer();

	// ---- clouds drift; far-behind ones move to the distance ----
	TArray<TArray<FTransform>> CloudXf;
	CloudXf.SetNum(CloudSets.Num());
	for (int32 i = 0; i < Clouds.Num(); ++i)
	{
		FCloud& C = Clouds[i];
		C.Pos += Wind * DeltaSeconds;
		if (FVector::Dist2D(C.Pos, Eye) > CloudFar)
		{
			PlaceCloud(i, Eye, true);
		}
		TArray<FTransform>& T = CloudXf[C.Set];
		if (T.Num() <= C.Index)
		{
			T.SetNum(C.Index + 1);
		}
		T[C.Index] = FTransform(FRotator(0.f, C.Yaw, 0.f), C.Pos, FVector(C.Scale));
	}
	for (int32 s = 0; s < CloudSets.Num(); ++s)
	{
		if (CloudSets[s] && CloudXf[s].Num() > 0)
		{
			CloudSets[s]->BatchUpdateInstancesTransforms(0, CloudXf[s], true, true, true);
		}
	}

	// ---- birds circle their flock's point, which slowly follows you ----
	if (BirdSet && FlockList.Num() > 0)
	{
		FlockFollow = FMath::VInterpTo(FlockFollow, Eye, DeltaSeconds, 0.25f);
		TArray<FTransform> BirdXf;
		BirdXf.Reserve(BirdLocal.Num());
		for (int32 f = 0; f < FlockList.Num(); ++f)
		{
			FFlock& F = FlockList[f];
			F.Angle += F.Speed * DeltaSeconds;
			const FVector Centre = FlockFollow + F.Offset;
			const FVector Round(FMath::Cos(F.Angle), FMath::Sin(F.Angle), 0.f);
			const FVector Ahead = FVector(-Round.Y, Round.X, 0.f) * FMath::Sign(F.Speed);   // direction of travel
			const FRotator Facing(-6.f * FMath::Sin(Clock * 0.7f + f), Ahead.Rotation().Yaw + BirdYawOffset, -18.f * FMath::Sign(F.Speed));   // bank into the turn
			const FVector Lead = Centre + Round * F.Radius + FVector(0.f, 0.f, 300.f * FMath::Sin(Clock * 0.3f + f * 1.7f));
			for (int32 b = 0; b < BirdsPerFlock; ++b)
			{
				const int32 i = f * BirdsPerFlock + b;
				if (!BirdLocal.IsValidIndex(i))
				{
					break;
				}
				const FVector Bob(0.f, 0.f, 40.f * FMath::Sin(Clock * 1.3f + i));
				BirdXf.Add(FTransform(Facing, Lead + Facing.RotateVector(BirdLocal[i] * BirdScale) + Bob, FVector(BirdScale)));
			}
		}
		BirdSet->BatchUpdateInstancesTransforms(0, BirdXf, true, true, true);
	}

	// ---- butterflies flutter around a grass spot near you ----
	if (ButterflyList.Num() > 0)
	{
		TArray<TArray<FTransform>> Xf;
		Xf.SetNum(ButterflySets.Num());
		for (FButterfly& B : ButterflyList)
		{
			// Find a new home now and then, or when you've moved away. Try a few random grass
			// spots (half from the newest, which are the ones the endless run just made).
			if (Clock > B.NextMove || FVector::Dist(B.Home, Eye) > ButterflyRange * 1.3f)
			{
				float Best = ButterflyRange;
				bool bFound = false;
				for (int32 t = 0; t < 24 && Spots.Num() > 0; ++t)
				{
					const int32 Newest = FMath::Max(0, Spots.Num() - 3000);
					const int32 Pick = t % 2 == 0 ? Rng.RandRange(Newest, Spots.Num() - 1) : Rng.RandRange(0, Spots.Num() - 1);
					const float D = FVector::Dist(Spots[Pick], Eye);
					if (D < Best && D > 250.f)
					{
						Best = D;
						B.Home = Spots[Pick];
						bFound = true;
					}
				}
				if (bFound)
				{
					if (B.bHidden)
					{
						B.Pos = B.Home + FVector(0.f, 0.f, 80.f);
					}
					B.bHidden = false;
					B.NextMove = Clock + Rng.FRandRange(6.f, 14.f);
				}
				else if (FVector::Dist(B.Home, Eye) > ButterflyRange * 1.3f)
				{
					B.bHidden = true;   // nowhere green nearby (mid-air): tuck it away
					B.NextMove = Clock + 0.5f;
				}
			}
			// Wobbly loops a little above the grass.
			const float T = Clock * 0.9f + B.Phase;
			const FVector Target = B.Home + FVector(FMath::Sin(T * 1.3f) * 140.f, FMath::Cos(T * 0.9f) * 140.f, 70.f + 45.f * FMath::Sin(T * 2.1f));
			const FVector Old = B.Pos;
			B.Pos = FMath::VInterpTo(B.Pos, Target, DeltaSeconds, 1.6f);
			const FVector Move = B.Pos - Old;
			const float Yaw = Move.SizeSquared2D() > 0.01f ? Move.Rotation().Yaw : 0.f;
			const float S = B.bHidden ? 0.001f : ButterflyScale;
			TArray<FTransform>& T2 = Xf[B.Set];
			if (T2.Num() <= B.Index)
			{
				T2.SetNum(B.Index + 1);
			}
			T2[B.Index] = FTransform(FRotator(0.f, Yaw, 0.f), B.Pos, FVector(S));
		}
		for (int32 s = 0; s < ButterflySets.Num(); ++s)
		{
			if (ButterflySets[s] && Xf[s].Num() > 0)
			{
				ButterflySets[s]->BatchUpdateInstancesTransforms(0, Xf[s], true, true, true);
			}
		}
	}
}
