// =====================================================================================
//  GRChaser.h  -  Halfsong hunts you through the endless run (1 Jan 2027)
// =====================================================================================
//
//  WHAT THIS IS
//  A dragon is behind you for the whole run. He has his own steady speed. Swing faster than him and he drops back; miss your
//  hooks or hang about and he gains on you. You HEAR him first: his half song gets louder behind you, and from 25 m your
//  controllers beat like a heart.
//  When he catches you he comes alongside and attacks. You get one chance: cut or shoot the part that is coming at you, in
//  time. Do it and he falls back. Miss it and the run is over.
//
//  TWELVE ATTACKS (made in Art/Creatures/Halfsong/attacks.py)
//  They are drawn like cards from a shuffled pack: all twelve come once before any comes twice, and never the same one twice
//  running. Each has a wind-up first. A red light on him shows WHICH part is coming; it turns white when it's time to hit it.
//
//  RULES FOR VR COMFORT
//  He never touches, pushes, grabs or turns you, and no part of him comes nearer to your head than about 1.8 m.
//
//  HOW TO READ THIS FILE
//  - "UPROPERTY(EditAnywhere)" = a number you can change in the editor without code.
//  - Distances are centimetres (100 = 1 m), times are seconds.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRChaser.generated.h"

class AGrappleRig;
class UAnimSequence;
class UAudioComponent;
class UPointLightComponent;
class USkeletalMeshComponent;
class USoundBase;
class UStaticMeshComponent;

// What he is doing right now.
enum class EGRChase : uint8 { Waiting, Hunting, Closing, Attacking, FallingBack, Won };

UCLASS()
class GRAPPLERUNNER_API AGRChaser : public AActor
{
	GENERATED_BODY()

public:
	AGRChaser();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, Category = "Chase") float StartsAfter = 30000.f;     // he turns up after 300 m: learn to swing first
	UPROPERTY(EditAnywhere, Category = "Chase") float FirstGap = 7000.f;         // how far behind he starts (70 m)
	UPROPERTY(EditAnywhere, Category = "Chase") float BiggestGap = 11000.f;      // you can't get further ahead of him than this
	UPROPERTY(EditAnywhere, Category = "Chase") float GapAfterFight = 9000.f;    // where he falls back to when you beat an attack
	UPROPERTY(EditAnywhere, Category = "Chase") float HisSpeed = 1750.f;         // cm/s at the start ...
	UPROPERTY(EditAnywhere, Category = "Chase") float HisTopSpeed = 2350.f;      // ... and by 3 km
	UPROPERTY(EditAnywhere, Category = "Chase") float BodyScale = 0.6f;          // 1 = his real size, 46 m from nose to bell. 0.6 = 28 m
	UPROPERTY(EditAnywhere, Category = "Chase") float ClosingSeconds = 2.5f;     // how long he takes to come alongside
	UPROPERTY(EditAnywhere, Category = "Chase") float OpenBefore = 0.50f;        // you can hit him from this long before the strike lands ...
	UPROPERTY(EditAnywhere, Category = "Chase") float OpenAfter = 0.12f;         // ... until this long after it
	UPROPERTY(EditAnywhere, Category = "Chase") float LampRed = 9.f;            // how bright the warning light is ...
	UPROPERTY(EditAnywhere, Category = "Chase") float LampWhite = 4.5f;         // ... and the "now!" light. Brighter than this and a white dragon burns out
	UPROPERTY(EditAnywhere, Category = "Chase") float FillLight = 4.f;
	UPROPERTY(EditAnywhere, Category = "Chase") float KeepAway = 180.f;         // no joint of his may come nearer to your eyes than this (1.8 m)
	UPROPERTY(EditAnywhere, Category = "Chase") float GasForWinning = 30.f;

	// The blades (every frame while they swing) and the Sunlance's orbs ask this. True = it hit the part that was coming at you.
	static bool TryHit(UWorld* World, const FVector& From, const FVector& To, float Extra = 0.f);
	// Where to aim right now. False when there is nothing to aim at.
	static bool GetTarget(UWorld* World, FVector& Out);
	// Is he beside you? Then no birds are sent, and nothing else should bother you.
	static bool IsBusy(UWorld* World);

	// For tests
	void TestAttack(int32 Which);                 // come now, with this attack
	EGRChase GetState() const { return State; }
	FString GetAttackName() const;
	float UntilHit() const;                       // seconds until the strike lands (99 = no attack)
	float GetGap() const { return Gap; }
	bool IsAsked() const { return Forced >= 0; }  // a test's attack is still waiting for room
	static int32 CountAttacks();
	bool bTestSafe = false;                       // for long tests: count every attack as beaten, so the run goes on
	int32 Beaten = 0, Caught = 0;
	float NearestEver = 1e9f;                     // the nearest any part of him has come to your eyes (cm)

protected:
	virtual void BeginPlay() override;

private:
	UPROPERTY() TObjectPtr<USkeletalMeshComponent> Body;
	UPROPERTY() TObjectPtr<UPointLightComponent> Lamp;          // shows which part is coming
	UPROPERTY() TObjectPtr<UPointLightComponent> Fill;          // so a white dragon doesn't turn black in a cave
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Blast;         // the roar you can see
	UPROPERTY() TObjectPtr<UAudioComponent> Song;
	UPROPERTY() TObjectPtr<UAnimSequence> Swim;
	UPROPERTY() TArray<TObjectPtr<UAnimSequence>> Moves;        // the twelve, in the same order as the list in the .cpp
	UPROPERTY() TObjectPtr<USoundBase> RoarSound;
	UPROPERTY() TObjectPtr<USoundBase> StrikeSound;
	TWeakObjectPtr<AGrappleRig> Rig;

	EGRChase State = EGRChase::Waiting;
	TArray<int32> Pack;                           // the shuffled cards still to come
	int32 Move = 0, LastMove = -1, Forced = -1;
	float Gap = 0.f, Clock = 0.f, Patience = 0.f, Beat = 0.f;
	double StartX = 0.0, LastCame = 0.0;
	bool bStarted = false, bGrowled = false;
	FVector Travel = FVector::XAxisVector;        // the smoothed way you are flying
	FVector Stand = FVector::ZeroVector;          // where you are, seen from him, during this attack
	FVector From = FVector::ZeroVector;           // where he was (seen from you) when he started to move
	FVector Shove = FVector::ZeroVector;          // how far he has been moved aside to keep away from your face
	FVector Seen = FVector::ZeroVector;           // where he is now, seen from you

	void Go(EGRChase To);
	int32 Draw(bool bAnyway);                     // picks the next attack that has room, or -1
	float Blocked(int32 Which) const;             // 0 = open air all round him, 1 = solid rock
	FVector Place(int32 Which) const;             // where he has to be for this attack, seen from you
	FVector Part() const;                         // where the striking part is now
	bool IsOpen() const;
	float Reach() const;
	void Beat_();
	void Lose();
	void Put(float DeltaSeconds);                 // moves the model to where he should be
};
