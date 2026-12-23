// =====================================================================================
//  GRStylizedNature.h  -  the anime-style world: meadows of grass and flowers, a sea of
//                         clouds below the islands, flocks of birds, butterflies
// =====================================================================================
//
//  WHAT THIS IS
//  The Genshin-inspired look for the world itself (M_GenshinToon, from genshin_look.py,
//  does the characters).
//  When a level starts it:
//    1. GRASS AND MOSS: looks at every solid thing in the level from above (a downward "line trace"
//       every ~1.1 m) and wherever it finds a fairly flat top (an island, a rock, a ledge),
//       it plants a clump: mostly short grass, with patches of tall grass, flower meadows
//       (pink, white, yellow, blue), little bushes and mossy stones. The rocks the endless
//       mode spawns get dressed the same way (DressRock, called by the spawner).
//    2. CLOUDS: big puffy white clouds with soft lilac undersides float below and around
//       you, drifting with the wind. Ones you leave behind reappear somewhere ahead.
//    3. BIRDS: a few flocks circle in the distance, flapping (the flapping is done by the
//       material, see make_stylized_meshes.py: the wing tips are marked to move).
//    4. BUTTERFLIES: flutter over the grass near you.
//
//  Grass, flowers, bushes and stones come from the StyleHex "Stylized Forest" pack Grey added
//  (14 Nov), sized by height so they're knee-high whatever their native size. If the pack is
//  missing, our own meshes are used instead (Scripts/make_stylized_meshes.py, brought in by
//  Scripts/import_stylized.py). Clouds, birds, butterflies and moss are always our own.
//
//  HOW IT STAYS FAST (VR needs 90 frames a second)
//  Every kind of mesh is ONE "instanced" component: the graphics card draws thousands of
//  grass clumps in one go. Grass further than GrassCullEnd away isn't drawn at all, and
//  grass casts no shadows. Lower GrassSpacing = denser grass = more work.
//
//  HOW TO READ THIS FILE
//  - "UPROPERTY(EditAnywhere)" = change it in the Details panel without code.
//  - Distances are centimetres (100 = 1 m), speeds centimetres per second.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "CollisionQueryParams.h"
#include "GameFramework/Actor.h"
#include "GRStylizedNature.generated.h"

class UHierarchicalInstancedStaticMeshComponent;
class UInstancedStaticMeshComponent;
class UPrimitiveComponent;
class UStaticMesh;
class UMeshComponent;

UCLASS()
class GRAPPLERUNNER_API AGRStylizedNature : public AActor
{
	GENERATED_BODY()

public:
	AGRStylizedNature();
	virtual void Tick(float DeltaSeconds) override;

	// The one in the level (so the endless spawner can find it quickly). Null if none.
	static AGRStylizedNature* Get();

	// Plant grass and flowers on top of one rock or island (used for things spawned while
	// playing). The grass is attached to it, so it disappears when it does. The rock goes on a
	// to-do list and is planted a little every frame (see WorkOnDressing), so nothing freezes.
	// MaxOnIt = most clumps on this one actor (rocks ~220, islands more).
	void DressRock(AActor* Rock, int32 MaxOnIt = 1500);

	// EDITOR: plant the grass into the level now, so it's saved with it and visible in the
	// editor too (Scripts/bake_grass.py calls this). Run it again after changing the level.
	UFUNCTION(CallInEditor, BlueprintCallable, Category = "Nature") void PlantGrassNow();

	// Give a mesh our Genshin look: grass blades get M_GR_GenshinGrass, StyleHex tree leaves
	// get M_GR_GenshinLeaves (both made by Scripts/genshin_grass.py). Used for everything we
	// plant and for the trees the endless spawner places.
	static void ApplyGenshinLook(UMeshComponent* C, UStaticMesh* Mesh);

	// Trees baked onto the islands with the grass (StyleHex birch and broadleaf).
	UPROPERTY(EditAnywhere, Category = "Nature|Trees") float TreeChance = 0.015f;   // chance a grass spot also gets a tree...
	UPROPERTY(EditAnywhere, Category = "Nature|Trees") float TreeGap = 900.f;       // ...if no other tree is this close (cm)
	UPROPERTY(EditAnywhere, Category = "Nature|Trees") FVector2D TreeHeight = FVector2D(700.f, 1300.f);
	UPROPERTY(VisibleAnywhere, Category = "Nature") bool bBaked = false;   // true = grass already planted in the level

	// ---- grass ----
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float GrassSpacing = 30.f;       // gap between clumps (smaller = denser). Grey: very dense
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float GrassWidth = 2.2f;         // grass clumps spread this much wider than tall: a carpet
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float MinFlatness = 0.8f;        // 1 = only perfectly flat ground, 0 = walls too
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float FlowerChance = 0.14f;      // in flower meadows: chance a clump is flowers
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float TallGrassChance = 0.3f; 
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float BushChance = 0.025f;
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float StoneChance = 0.02f;
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") int32 MaxClumps = 700000;        // safety cap on the whole level
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float GrassCullStart = 4500.f;   // grass starts fading out here...
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float GrassCullEnd = 6500.f;     // ...and is gone here
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float MossUnderGrass = 0.f;      // chance of a moss cushion under each clump
	// Milliseconds per frame spent planting rocks that have just appeared. A 90 Hz headset has
	// 11 ms for EVERYTHING, so keep this small. Higher = grass is ready sooner.
	UPROPERTY(EditAnywhere, Category = "Nature|Grass") float DressMsPerFrame = 1.2f;

	// ---- clouds ----
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") int32 CloudCount = 60;
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") float CloudNear = 15000.f;      // closest a new cloud appears (horizontally)
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") float CloudFar = 40000.f;       // clouds further than this are moved ahead
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") FVector2D CloudHeight = FVector2D(-16000.f, -5000.f);   // always well below you (one blocked the view, 14 Nov)   // relative to you
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") FVector2D CloudScale = FVector2D(1.5f, 4.f);
	UPROPERTY(EditAnywhere, Category = "Nature|Clouds") FVector Wind = FVector(60.f, 25.f, 0.f);

	// ---- birds ----
	UPROPERTY(EditAnywhere, Category = "Nature|Birds") int32 Flocks = 4;
	UPROPERTY(EditAnywhere, Category = "Nature|Birds") int32 BirdsPerFlock = 6;
	UPROPERTY(EditAnywhere, Category = "Nature|Birds") float BirdScale = 1.3f;
	UPROPERTY(EditAnywhere, Category = "Nature|Birds") float BirdYawOffset = 0.f;        // if birds fly sideways, try 90 or -90

	// ---- butterflies ----
	UPROPERTY(EditAnywhere, Category = "Nature|Butterflies") int32 Butterflies = 30;
	UPROPERTY(EditAnywhere, Category = "Nature|Butterflies") float ButterflyRange = 3000.f;   // how far from you they live
	UPROPERTY(EditAnywhere, Category = "Nature|Butterflies") float ButterflyScale = 1.6f;

protected:
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;

private:
	// What one grass "spot" becomes.
	enum class EKind : uint8 { Grass, Tall, FlowerPink, FlowerWhite, FlowerYellow, FlowerBlue, Bush, StoneA, StoneB, MossA, MossB, Grass2, Grass3, Grass4, Grass5, Count };

	UStaticMesh* MeshFor(EKind Kind) const;
	EKind PickKind(const FVector& At);
	FTransform ClumpTransform(const FVector& At, const FVector& Normal, EKind Kind);
	FTransform MossTransform(const FVector& At, const FVector& Normal);   // lies flat on any slope
	UInstancedStaticMeshComponent* MakeInstancer(UStaticMesh* Mesh, USceneComponent* AttachTo, bool bHierarchical, bool bShadows, float CullStart, float CullEnd, bool bForSaving = false);
	bool LoadMeshes();
	void PlantLevelGrass(bool bForSaving);
	void ScatterOnLevel();
	FVector Viewer() const;
	void PlaceCloud(int32 i, const FVector& Near, bool bFar);

	// ---- the planting to-do list (see "PLANTING ON ROCKS" in the .cpp) ----
	struct FGroundSpot { FVector At = FVector::ZeroVector; FVector Normal = FVector::UpVector; bool bGround = false; };
	struct FDressJob
	{
		TWeakObjectPtr<AActor> Rock;             // what to plant on
		FBox Box = FBox(ForceInit);              // the space it takes up
		float Gap = 30.f;                        // cm between spots
		int32 MaxOnIt = 1500;                    // most clumps
		int32 Across = 0, Deep = 0;              // the map is Across x Deep spots
		int32 Next = 0;                          // the next spot to do
		int32 Count = 0;                         // clumps so far
		bool bMapped = false;                    // pass 1 finished?
		FCollisionQueryParams Params;
		TArray<FGroundSpot> Map;                 // the height map
		TMap<int32, TArray<FTransform>> Waiting; // plants decided but not yet placed, by EKind
	};
	TArray<FDressJob> DressJobs;
	void WorkOnDressing();
	bool MapOneSpot(FDressJob& Job);
	bool PlantOneSpot(FDressJob& Job);
	void FinishDressing(FDressJob& Job);

	UPROPERTY(Transient) TArray<TObjectPtr<UStaticMesh>> Meshes;                          // by EKind
	TArray<float> KindScale;                                                             // by EKind: size so it's the right height
	UPROPERTY() TArray<TObjectPtr<UInstancedStaticMeshComponent>> LevelGrass;              // by EKind (saved when baked)
	UPROPERTY() TArray<TObjectPtr<UInstancedStaticMeshComponent>> LevelTrees;              // one per tree mesh (saved when baked)
	UPROPERTY(Transient) TArray<TObjectPtr<UStaticMesh>> TreeMeshes;
	TArray<FVector> Spots;                                            // where grass was planted (butterflies visit)
	int32 Planted = 0;
	FRandomStream Rng;

	UPROPERTY(Transient) TArray<TObjectPtr<UInstancedStaticMeshComponent>> CloudSets;      // one per cloud shape
	struct FCloud { int32 Set = 0; int32 Index = 0; FVector Pos = FVector::ZeroVector; float Scale = 1.f; float Yaw = 0.f; };
	TArray<FCloud> Clouds;

	UPROPERTY(Transient) TObjectPtr<UInstancedStaticMeshComponent> BirdSet;
	struct FFlock { FVector Offset = FVector::ZeroVector; float Radius = 5000.f; float Angle = 0.f; float Speed = 0.1f; };
	TArray<FFlock> FlockList;
	TArray<FVector> BirdLocal;                                        // each bird's place in its flock
	FVector FlockFollow = FVector::ZeroVector;                        // a slowly-following copy of your position

	UPROPERTY(Transient) TArray<TObjectPtr<UInstancedStaticMeshComponent>> ButterflySets;  // one per colour
	struct FButterfly { int32 Set = 0; int32 Index = 0; FVector Home = FVector::ZeroVector; FVector Pos = FVector::ZeroVector; float Phase = 0.f; float NextMove = 0.f; bool bHidden = true; };
	TArray<FButterfly> ButterflyList;
	float Clock = 0.f;

	static TWeakObjectPtr<AGRStylizedNature> Instance;
};
