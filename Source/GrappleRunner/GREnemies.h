// =====================================================================================
//  GREnemies.h  -  the first two enemies of the endless run: the Snapjaw and the Shards
// =====================================================================================
//
//  STATUS: written 31 Dec 2026. NOT compiled and NOT run yet. SWITCHED OFF by default
//  (tick bEnemies on the endless spawner to meet them).
//
//  THE RULE FOR EVERY ENEMY (game doc): it attacks your SWING, never a health bar.
//
//    AGRSnapjaw    looks like a hook rock. Hook it, and it bites: that hand's hook is stuck in its
//                  mouth for a few seconds. Your other hand still works, so you never just fall.
//                  Get free sooner: slash your own rope, or slash the pale cords behind its jaw.
//                  How to spot it: no moss, no gold glint, a crooked seam, one eye slit.
//
//    AGRShards     a flock of stone birds. They find a tight rope and saw at it for a few seconds.
//                  You hear the rattle first. Slash through the flock, or let go and hook elsewhere.
//
//  WHAT THEY MAY DO TO THE PLAYER is only: see where the hooks are, drop a hook, and jam one hand
//  for a moment. They never push, turn or slow you, which would make people sick in a headset.
//
//  HOW TO READ THIS FILE
//  - "UPROPERTY(EditAnywhere)" = can be changed in the Details panel without code.
//  - Distances are centimetres (100 = 1 metre).
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GREnemies.generated.h"

class AGrappleRig;
class UAnimSequence;
class USkeletalMeshComponent;
class USphereComponent;

UCLASS()
class GRAPPLERUNNER_API AGRSnapjaw : public AActor
{
	GENERATED_BODY()

public:
	AGRSnapjaw();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, Category = "Snapjaw") float WarnSeconds = 0.45f;   // it stirs before it bites: let go in time and you're safe
	UPROPERTY(EditAnywhere, Category = "Snapjaw") float HoldSeconds = 3.f;     // how long it keeps your hook if you do nothing
	UPROPERTY(EditAnywhere, Category = "Snapjaw") float SleepSeconds = 12.f;   // before it can bite again
	UPROPERTY(EditAnywhere, Category = "Snapjaw") float BiteReach = 170.f;     // a hook this close to its middle is in its mouth
	UPROPERTY(EditAnywhere, Category = "Snapjaw") float RopeCutReach = 45.f;   // how near the rope the blade must pass
	UPROPERTY(EditAnywhere, Category = "Snapjaw") float HingeCutReach = 90.f;  // how near the cords the blade must pass
	UPROPERTY(EditAnywhere, Category = "Snapjaw") int32 SeedsWhenBeaten = 5;   // driftseeds as a reward for cutting its hinge

	// The arsenal asks this for every swing of a blade (Base to Tip). True if it freed a hook or beat a Snapjaw.
	static bool SliceAny(UWorld* World, const FVector& Base, const FVector& Tip, AGrappleRig* Slicer);

private:
	enum class EState : uint8 { Waiting, Stirring, Holding, Sleeping, Beaten };
	UPROPERTY(VisibleAnywhere) TObjectPtr<USphereComponent> Shell;          // what your hook hits
	UPROPERTY(VisibleAnywhere) TObjectPtr<USkeletalMeshComponent> Body;
	UPROPERTY() TObjectPtr<UAnimSequence> Trap;                             // the one 6-second animation; the code jumps to the part it needs
	TWeakObjectPtr<AGrappleRig> Rig;
	EState State = EState::Waiting;
	float Clock = 0.f;        // seconds in this state
	int32 Hand = -1;          // whose hook it has: 0 left, 1 right

	virtual void BeginPlay() override;
	void Go(EState Next);
	void Free();
	FVector Hinge() const;
	void ShowFrame(float Frame) const;
};

UCLASS()
class GRAPPLERUNNER_API AGRShards : public AActor
{
	GENERATED_BODY()

public:
	AGRShards();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, Category = "Shards") int32 Count = 14;             // birds in the flock
	UPROPERTY(EditAnywhere, Category = "Shards") float Sight = 4500.f;         // notices ropes this close
	UPROPERTY(EditAnywhere, Category = "Shards") float FlySpeed = 2600.f;      // cm per second: faster than a slow swing, slower than a good one
	UPROPERTY(EditAnywhere, Category = "Shards") float SawSeconds = 2.2f;      // time on the rope before it parts
	UPROPERTY(EditAnywhere, Category = "Shards") float RestSeconds = 7.f;      // after cutting a rope, or being scattered
	UPROPERTY(EditAnywhere, Category = "Shards") float SlashReach = 170.f;     // how near the middle of the flock the blade must pass
	UPROPERTY(EditAnywhere, Category = "Shards") float NoticeSeconds = 0.8f;   // a rope must be tight this long before they come, so quick hooks are safe

	static bool SliceAny(UWorld* World, const FVector& Base, const FVector& Tip);
	float Sawing() const { return Saw / FMath::Max(0.1f, SawSeconds); }        // 0..1, for a rope sound or a fraying look later

private:
	enum class EState : uint8 { Roaming, Chasing, Sawing, Scattered };
	UPROPERTY() TArray<TObjectPtr<USkeletalMeshComponent>> Birds;
	TArray<FVector> Offsets;                                                   // each bird's own place in the flock
	TWeakObjectPtr<AGrappleRig> Rig;
	EState State = EState::Roaming;
	FVector Home = FVector::ZeroVector, Middle = FVector::ZeroVector, Way = FVector::ZeroVector;
	float Clock = 0.f, Life = 0.f, Saw = 0.f, Notice = 0.f, Spread = 1.f;
	int32 Hand = -1;

	virtual void BeginPlay() override;
	void Go(EState Next);
	bool RopePoint(FVector& Out);
};

// Have the enemy models been imported? (Scripts/import_plants_enemies.py)
namespace GREnemies
{
	GRAPPLERUNNER_API bool AreReady();
}
