// =====================================================================================
//  GRRushers.h  -  small enemies that fly straight at you, in waves, on a beat (Grey's idea, 1 Jan 2027)
// =====================================================================================
//  STATUS: written 1 Jan 2027. NOT compiled and NOT run yet.
//
//  WHAT THIS IS
//  Stone birds (the Shard model) break away from a flock ahead and come at you one after another, left, right, high or as a
//  pair, like the blocks in a rhythm game. One slash breaks each of them. They are meant to be easy: the fun is in the rhythm.
//
//  FAIR WHILE YOU SWING
//  You never fly in a straight line, so they don't aim at a spot in the world. Each one keeps its own lane beside your body
//  and only its DISTANCE shrinks. Wherever the rope takes you, it arrives within reach of that hand, exactly on the beat.
//
//  IF YOU MISS ONE
//  It clips your gas tank on the way past: you lose a little gas and your streak. It never pushes, turns or slows you,
//  because being moved by the game makes people sick in a headset.
//
//    AGRRusher     one bird
//    AGRRushWaves  decides when a wave comes and which lanes it uses. One of these per level.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRRushers.generated.h"

class AGrappleRig;
class UPointLightComponent;
class USkeletalMeshComponent;

UCLASS()
class GRAPPLERUNNER_API AGRRusher : public AActor
{
	GENERATED_BODY()

public:
	AGRRusher();
	virtual void Tick(float DeltaSeconds) override;
	void Begin(AGrappleRig* InRig, class AGRRushWaves* InWaves, const FVector& InLane, float SecondsAway);

	// Did this blade go through it between the last frame and this one? Then it breaks.
	float GetAway() const { return Away; }
	bool TrySlice(const FVector& OldBase, const FVector& OldTip, const FVector& Base, const FVector& Tip);

	UPROPERTY(EditAnywhere, Category = "Rusher") float ApproachSpeed = 2400.f;  // how fast the gap between you closes (cm/s)
	UPROPERTY(EditAnywhere, Category = "Rusher") float HitSize = 55.f;          // generous on purpose: nearly hitting counts
	UPROPERTY(EditAnywhere, Category = "Rusher") float Size = 2.2f;             // scale of the model
	UPROPERTY(EditAnywhere, Category = "Rusher") float DiveAngle = 42.f;        // beak down this far (degrees), so you see the flat of the wings
	UPROPERTY(EditAnywhere, Category = "Rusher") float LeanAngle = 18.f;        // and tipped this far towards the side it passes on
	UPROPERTY(EditAnywhere, Category = "Rusher") float LampBright = 12.f;       // the little lamp that makes it stand out from the rock
	UPROPERTY(EditAnywhere, Category = "Rusher") float LampReach = 260.f;       // how far that lamp shines (cm): just the bird, not the cave

private:
	UPROPERTY() TObjectPtr<USkeletalMeshComponent> Bird;
	UPROPERTY() TObjectPtr<UPointLightComponent> Lamp;
	TWeakObjectPtr<AGrappleRig> Rig;
	TWeakObjectPtr<AGRRushWaves> Waves;
	FVector Lane = FVector::ZeroVector;    // where it will pass you: X ahead, Y right, Z up, from your eyes
	float Away = 0.f;                      // seconds until it reaches you
	float Life = 0.f;
};

UCLASS()
class GRAPPLERUNNER_API AGRRushWaves : public AActor
{
	GENERATED_BODY()

public:
	AGRRushWaves();
	virtual void Tick(float DeltaSeconds) override;

	// Called by the blades every frame while they are really swinging. Returns how many birds broke.
	static int32 SliceAll(UWorld* World, const FVector& OldBase, const FVector& OldTip, const FVector& Base, const FVector& Tip);
	void Broke(const FVector& Where);      // a bird was cut
	void Missed();                         // a bird got past

	UPROPERTY(EditAnywhere, Category = "Waves") float FirstWaveAt = 15000.f;    // nothing for the first 150 m: learn to swing first
	UPROPERTY(EditAnywhere, Category = "Waves") float RestSeconds = 14.f;       // quiet time between two waves
	UPROPERTY(EditAnywhere, Category = "Waves") float Beat = 0.75f;             // seconds between two birds at the start ...
	UPROPERTY(EditAnywhere, Category = "Waves") float FastestBeat = 0.42f;      // ... and as fast as it will ever get
	UPROPERTY(EditAnywhere, Category = "Waves") float LeadSeconds = 2.4f;       // you see each bird coming for this long
	UPROPERTY(EditAnywhere, Category = "Waves") float GasLostPerMiss = 5.f;
	UPROPERTY(EditAnywhere, Category = "Waves") float GasWonPerWave = 25.f;     // for a wave with no misses

	int32 Streak = 0, BestStreak = 0, BrokenThisRun = 0, MissedThisRun = 0;
	void StartNow() { bHurry = true; }                                          // for tests: don't wait for 150 m, and hardly rest
	float GetNearest() const;                                                   // seconds until the nearest bird reaches you (99 = none)
	FVector GetTravel() const { return Travel; }                                // the smoothed way you are flying: the birds come from there

private:
	TWeakObjectPtr<AGrappleRig> Rig;
	FVector Travel = FVector::XAxisVector;
	TArray<int32> Notes;                   // the lanes still to come in this wave
	float NextNote = 0.f, Quiet = 0.f;
	double StartX = 0.0;
	bool bStarted = false, bHurry = false;
	int32 InWave = 0, LostInWave = 0, Flying = 0, WaveNumber = 0;
	void PlanWave(float Metres);
	void Send(int32 Which);
	void OneLess();
};
