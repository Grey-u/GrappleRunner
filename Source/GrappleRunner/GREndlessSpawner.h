// =====================================================================================
//  GREndlessSpawner.h  -  Endless Runner mode: islands keep coming, forever
// =====================================================================================
//
//  WHAT THIS IS
//  An actor placed once in the level. In Endless mode it builds new "chunks" of world ahead
//  of the player as they swing along +X, and removes chunks far behind them, so the
//  run never ends and memory stays flat however far you go.
//
//  ONE CHUNK =
//    - a floating island, 18-40 m wide, 45-70 m after the last one, a little higher or lower
//    - grapple rocks hanging 11-21 m above the line between the islands, 4.5-9.5 m apart and
//      5-8.5 m wide (closer and bigger since 14 Nov), sometimes an extra one off to the side
//    - usually a glowing gas canister to slice (your fuel), and every 3rd gap a floating
//      cave: a tube of cliff rock you swing through, hooking its ceiling
//    - trees, ferns and an overgrown ruin on the island's top, and a vine (that snaps)
//
//  SCORE
//    Distance = metres past the start. Score = those metres x your FLOW multiplier: every 4
//    hooks in a row without standing on the ground raises it by one (x1 up to x5). Standing
//    still on the ground for a moment drops it back to x1. Your best run is saved.
//    Distance, flow and score show on the little gauge at your wrist / hip (GRGasGauge).
//
//  WHY IT BUILDS IN SMALL STEPS (23 Dec)
//    A chunk is about 100 separate things (rocks, trees, canisters). Making them all in one
//    frame caused a hitch every 60 m. Now each thing is a "step" on a to-do list, and only
//    BuildMsPerFrame milliseconds of steps are done per frame, grapple rocks first. Chunks
//    are started 300 m ahead, so they're finished long before you arrive.
//
//  WHEN IT RUNS
//  Only when the menu picked Endless (the level was opened with "?mode=endless"), or when
//  you press Play in the editor without the menu (handy for testing). Team modes leave the
//  fixed level as it is. Fall into the mist and the run resets: chunks are cleared and the
//  next run starts again from the start.
//
//  HOW TO READ THIS FILE
//  - "UPROPERTY(EditAnywhere)" = can be changed in the Details panel without code.
//  - Distances are centimetres (100 = 1 metre).
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GREndlessSpawner.generated.h"

class AGrappleRig;
class UStaticMesh;

UCLASS()
class GRAPPLERUNNER_API AGREndlessSpawner : public AActor
{
	GENERATED_BODY()

public:
	AGREndlessSpawner();
	virtual void Tick(float DeltaSeconds) override;

	// ---- When ----
	UPROPERTY(EditAnywhere, Category = "Endless") bool bRunInEditorPlay = true;   // also run when Play is pressed in the editor (no menu)
	UPROPERTY(EditAnywhere, Category = "Endless") bool bPartnerInEditorPlay = true;   // Play in the editor (no menu): bring the AI partner, for testing

	// ---- How far ahead / behind ----
	UPROPERTY(EditAnywhere, Category = "Endless") float BuildAhead = 30000.f;    // keep 300 m of world built in front of you
	UPROPERTY(EditAnywhere, Category = "Endless") float RemoveBehind = 15000.f;  // remove chunks 150 m behind you

	UPROPERTY(EditAnywhere, Category = "Endless") float BuildMsPerFrame = 1.5f;  // time per frame spent building (a 90 Hz headset has 11 ms for everything)
	// Fall this far below the island tops around you and the run is over (follows the route as it climbs).
	UPROPERTY(EditAnywhere, Category = "Endless") float FallDepth = 7000.f;
	UPROPERTY(EditAnywhere, Category = "Endless") int32 HooksPerFlow = 4;        // hooks in a row for each +1 on the multiplier
	UPROPERTY(EditAnywhere, Category = "Endless") int32 MaxFlow = 5;             // highest multiplier

	// ---- Shape of the route (same numbers as the hand-built route) ----
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D IslandGap = FVector2D(4500.f, 7000.f);      // cm between islands
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D IslandWidth = FVector2D(1800.f, 4000.f);
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D Rise = FVector2D(-600.f, 900.f);            // height change per island
	UPROPERTY(EditAnywhere, Category = "Endless") float SideDrift = 2500.f;                              // sideways wander
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D AnchorHeight = FVector2D(1100.f, 2100.f);
	// 14 Nov (Naomi): more rocks, closer together, big enough to aim at easily.
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D AnchorSpacing = FVector2D(320.f, 650.f);   // 3-6.5 m apart (Grey: more to swing on)
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D AnchorSize = FVector2D(500.f, 850.f);      // rock width in cm (was 2.5-4.5 m)
	UPROPERTY(EditAnywhere, Category = "Endless") float SideRockChance = 0.85f;  // chance of an extra rock off to one side, for choice
	UPROPERTY(EditAnywhere, Category = "Endless") float HighRockChance = 0.4f;   // chance of a higher rock above the line
	// AN OPEN LANE (31 Dec 2026). The rocks are 5 to 8.5 m wide but stood only 3 to 6.5 m apart, right
	// on your flight line: a wall. Now they take turns: one left, one right, one high overhead, and
	// the middle stays open. Untick for the old layout.
	UPROPERTY(EditAnywhere, Category = "Endless") bool bOpenLane = true;
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D LaneSpacing = FVector2D(650.f, 1000.f);   // cm from one rock to the next along the route
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D LaneHalfWidth = FVector2D(420.f, 800.f);  // open air between the middle of the route and a rock's near side
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D LaneSideHeight = FVector2D(1500.f, 2200.f);
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D LaneHighHeight = FVector2D(2500.f, 3000.f);
	// Gas canisters: the fuel you slice to keep going.
	UPROPERTY(EditAnywhere, Category = "Endless") float OrbTrailChance = 0.5f;   // chance of a trail of loot orbs in a gap
	UPROPERTY(EditAnywhere, Category = "Endless") FIntPoint PodsPerGap = FIntPoint(2, 3);   // glowing canisters in each gap (Grey: more of them)
	// ENEMIES. Off until Grey is happy with the swing. Needs the models from import_plants_enemies.py.
	UPROPERTY(EditAnywhere, Category = "Endless|Enemies") bool bEnemies = false;
	UPROPERTY(EditAnywhere, Category = "Endless|Enemies") float SnapjawFrom = 800.f;    // metres into the run before the first one
	UPROPERTY(EditAnywhere, Category = "Endless|Enemies") float ShardsFrom = 1500.f;
	UPROPERTY(EditAnywhere, Category = "Endless|Enemies") int32 SnapjawEvery = 4;       // about one every 4 gaps
	UPROPERTY(EditAnywhere, Category = "Endless|Enemies") int32 ShardsEvery = 5;
	// Gas from plants instead of glowing orbs (GRGasPlants). Does nothing until import_gas_plants.py has been run.
	UPROPERTY(EditAnywhere, Category = "Endless") bool bGasPlants = true;
	UPROPERTY(EditAnywhere, Category = "Endless") int32 HangwellEvery = 2;   // a place to stop and fill up, one every 2 gaps
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D PodHeight = FVector2D(150.f, 550.f);    // above the island-to-island line: right on your swing path
	// Floating caves and tunnels: every few gaps, a tube of rock to swing through.
	UPROPERTY(EditAnywhere, Category = "Endless") int32 CaveEvery = 3;          // one every 3 gaps
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> CaveMeshes;
	// (Unused since caves v2: caves are now sized to fill their gap, see CaveScale.)
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") float CaveInnerRadius = 600.f;
	// Caves (20 Dec 2026): a cave gap is made this much longer (cm) so the whole cave fits.
	UPROPERTY(EditAnywhere, Category = "Endless") float CaveGapExtra = 9000.f;
	// How much a cave may be scaled (min, max) to fill its gap. Bigger = roomier inside.
	UPROPERTY(EditAnywhere, Category = "Endless") FVector2D CaveScale = FVector2D(1.8f, 3.2f);
	// Chance a cave's entrance has a waterfall curtain to fly through.
	UPROPERTY(EditAnywhere, Category = "Endless") float CurtainChance = 0.5f;
	// Brightness of the soft fill light inside each cave (so it reads in VR).
	UPROPERTY(EditAnywhere, Category = "Endless") float CaveFillLight = 2500.f;
	// Water and waterfalls (Brushify's): cave lakes, skylight falls, entrance curtains.
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TSoftObjectPtr<class UMaterialInterface> WaterMaterial =
		TSoftObjectPtr<class UMaterialInterface>(FSoftObjectPath(TEXT("/Game/Brushify/Materials/Water/Ocean/MI_Forest_Inst.MI_Forest_Inst")));
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TSoftObjectPtr<class UNiagaraSystem> WaterfallFX =
		TSoftObjectPtr<class UNiagaraSystem>(FSoftObjectPath(TEXT("/Game/Brushify/Maps/FloatingIslands/PFX/NS_WaterFall_Large.NS_WaterFall_Large")));
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TSoftObjectPtr<class UNiagaraSystem> WaterfallCurtainFX =
		TSoftObjectPtr<class UNiagaraSystem>(FSoftObjectPath(TEXT("/Game/Brushify/Maps/FloatingIslands/PFX/NS_WaterFall_Huge.NS_WaterFall_Huge")));
	// Real scanned stone wrapped onto the island bodies (made by Scripts/import_solid_rocks.py).
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TSoftObjectPtr<class UMaterialInterface> IslandRockMaterial =
		TSoftObjectPtr<class UMaterialInterface>(FSoftObjectPath(TEXT("/Game/GrappleRunner/SolidRocks/MI_GR_SolidRock_Island.MI_GR_SolidRock_Island")));
	UPROPERTY(EditAnywhere, Category = "Endless") int32 TreesPerIsland = 8;   // Grey: more trees
	UPROPERTY(EditAnywhere, Category = "Endless") int32 FernsPerIsland = 10;

	// ---- What it's built from (all from the packs already in the project) ----
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftClassPtr<AActor>> IslandTypes;
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> RockMeshes;
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> TreeMeshes;
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> FernMeshes;
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> RuinMeshes;
	UPROPERTY(EditAnywhere, Category = "Endless|Assets") TArray<TSoftObjectPtr<UStaticMesh>> RootMeshes;

	bool IsRunning() const { return bActive; }           // is this an endless run at all?
	float GetDistance() const { return Distance; }       // metres, this run
	float GetBest() const { return Best; }               // metres, best ever (saved)
	float GetScore() const { return Score; }             // this run
	float GetBestScore() const { return BestScore; }     // best ever (saved)
	int32 GetFlow() const;                               // the multiplier right now, 1..MaxFlow
	int32 GetRunNumber() const { return RunNumber; }     // goes up by one each time a run ends
	// Middles of the caves built so far (the AI partner calls them out as you approach).
	const TArray<FVector>& GetCaveCentres() const { return CaveCentres; }

protected:
	virtual void BeginPlay() override;

private:
	struct FChunk
	{
		float X = 0.f;
		float TopZ = 0.f;          // height of its island's top
		bool bGone = false;        // cleared away: any steps still waiting for it are skipped
		TArray<TWeakObjectPtr<AActor>> Actors;
	};
	TArray<TSharedPtr<FChunk>> Chunks;
	// The to-do list: small building steps, done a few per frame.
	struct FStep { TSharedPtr<FChunk> Chunk; TFunction<void()> Do; };
	TArray<FStep> Steps;
	int32 NextStep = 0;
	void WorkOnSteps(double Milliseconds);
	UPROPERTY() TArray<TObjectPtr<UObject>> KeepLoaded;   // everything a chunk needs, loaded once and kept (reloading caused hitches)
	void LoadEverything();
	TArray<TWeakObjectPtr<AActor>> StartPods;             // the three canisters at the start, put back for every run
	void PlaceStartPods();
	AActor* PlaceGas(const FVector& At);        // a cloud on the swing path, from a Sighcap if there's rock near enough below; or an old canister
	AActor* PlaceHangwell(const FVector& Near); // hung under the nearest rock overhead, if there is one
	void EndRun(const FVector& At);
	int32 SeenFalls = 0;      // the rig's fall count when we last looked: a change means the run is over
	int32 RunNumber = 0;
	bool bStarted = false;
	float Score = 0.f;
	float BestScore = 0.f;
	TWeakObjectPtr<AGrappleRig> Rig;
	bool bActive = false;
	bool bPartnerWanted = false;   // "?partner=1": spawn the AI partner
	int32 LastMilestone = 0;        // the last distance milestone celebrated (m)
	FVector StartTop = FVector::ZeroVector;     // top of the last hand-built island: the endless route starts after it
	FVector LastTop = FVector::ZeroVector;      // top of the last island built
	float StartX = 0.f;
	float Distance = 0.f;
	float Best = 0.f;
	float FurthestX = 0.f;
	FRandomStream Rng;
	int32 ChunkCount = 0;
	TArray<FVector> CaveCentres;
	void BuildCave(UStaticMesh* Mesh, const FVector& From, const FVector& To, FChunk& Into);
	// Swap every "paper" piece in an actor (open-shell or flat meshes: Brushify stalactites,
	// roots, overgrowth sheets, spiky cliffs, Megascans scans) for a SOLID Blender piece that
	// fits the same place, and hide the flat mist cards. Done while playing, so Blueprint
	// islands can't put the old pieces back. Grey, 20 Dec 2026: nothing paper, ever.
	void Solidify(AActor* Actor);
	void AddAnchorRock(UStaticMesh* Mesh, const FVector& At, float Width, FChunk& Into);

	void BuildChunk();
	void ClearChunks();
	AActor* SpawnMesh(UStaticMesh* Mesh, const FVector& At, const FRotator& Turn, float Scale, bool bSolid, FChunk& Into);
	bool GroundOn(AActor* Island, float X, float Y, FVector& OutPoint) const;
	UStaticMesh* Pick(const TArray<TSoftObjectPtr<UStaticMesh>>& List);   // one of the list, at random
};
