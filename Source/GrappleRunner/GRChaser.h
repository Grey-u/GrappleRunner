// =====================================================================================
//  GRChaser.h  -  Halfsong hunts you through the endless run (1 Jan 2027)
// =====================================================================================
//
//  WHAT THIS IS
//  A 46 metre dragon is after you for the whole run.
//
//  THE HUNT (the same idea as the monsters in Temple Run)
//  - He is there from the start. Swing cleanly and he drops back.
//  - Every STUMBLE (you hit a rock, land and stand about, or lose your speed) brings him to your shoulder.
//  - Stumble again while he is there and he ATTACKS. Seven seconds of clean swinging shakes him off.
//  - Now and then he attacks anyway, sooner the further you get.
//  When he attacks he comes alongside and you get one chance: cut or shoot the part that is coming at you, in time. Do it and he
//  falls back. Miss it and the run is over.
//
//  HIS BRAIN
//  He is not tied to you. He has his own place and speed in the world, and decides for himself:
//    FLY    steers towards the spot he wants (behind you, beside you, above you), bending round rocks
//    LEAP   has picked a rock, and jumps to it
//    RUN    gallops along that rock, floor or wall, until it ends or he has had enough. Then he kicks off again
//
//  WHAT MAKES HIM FEEL REAL
//  Hot breath that rolls past your head, footfalls you hear and feel exactly when his feet land, dust and falling stones, heavy
//  wingbeats, his shadow. All his sounds come from where he IS, so in VR you can tell without looking round.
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
class UGRDragonAnim;
class UMaterialInstanceDynamic;
class USoundAttenuation;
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

	// the hunt
	UPROPERTY(EditAnywhere, Category = "Chase") float CloseGap = 380.f;          // his nose is this far behind you after a stumble (3.8 m)
	UPROPERTY(EditAnywhere, Category = "Chase") float SlowGap = 900.f;           // when you crawl along ...
	UPROPERTY(EditAnywhere, Category = "Chase") float FastGap = 4200.f;          // ... and when you fly
	UPROPERTY(EditAnywhere, Category = "Chase") float CalmSeconds = 7.f;         // this much clean swinging shakes him off your shoulder
	UPROPERTY(EditAnywhere, Category = "Chase") float FirstPounce = 60000.f;     // an attack you didn't earn: the first after 600 m ...
	UPROPERTY(EditAnywhere, Category = "Chase") float PounceEvery = 60000.f;     // ... then every 600 m, getting closer to every 350 m
	UPROPERTY(EditAnywhere, Category = "Chase") float RestAfterFight = 9.f;      // seconds of peace when you have beaten him off
	UPROPERTY(EditAnywhere, Category = "Chase") float BodyScale = 1.f;           // 1 = his real size, 46 m from nose to bell
	// how he moves
	UPROPERTY(EditAnywhere, Category = "Mind") float TopSpeed = 4200.f;          // cm/s
	UPROPERTY(EditAnywhere, Category = "Mind") float Strength = 4200.f;          // how hard he can turn and speed up (cm/s per second). Lower = heavier
	UPROPERTY(EditAnywhere, Category = "Mind") float RunSeconds = 2.6f;          // how long he likes to stay on one rock
	UPROPERTY(EditAnywhere, Category = "Mind") float RockLove = 0.85f;           // 0 = only flies, 1 = goes for every rock he can reach
	UPROPERTY(EditAnywhere, Category = "Chase") float ClosingSeconds = 2.2f;     // how long he takes to come alongside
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
	float GetGap() const { return Gap; }          // how far his nose is from you (cm)
	void Stumble(const TCHAR* Why);                // you made a mistake
	static bool bNoteSounds;                       // for the film: write down every sound, when and where, so they can be added afterwards
	FVector Chest() const { return P; }            // for the film's camera
	static bool bAsleep;                           // for tests that are not about him: he stays away
	FString Report() const;                        // what he has been doing, in one line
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

	UPROPERTY() TObjectPtr<UAnimSequence> Gallop;
	UPROPERTY() TObjectPtr<USoundAttenuation> Near;              // how his sounds fade with distance, and that they come from a place
	UPROPERTY() TObjectPtr<USoundBase> BreathOut;
	UPROPERTY() TObjectPtr<USoundBase> BreathIn;
	UPROPERTY() TObjectPtr<USoundBase> StompSound;
	UPROPERTY() TObjectPtr<USoundBase> LandSound;
	UPROPERTY() TObjectPtr<USoundBase> WingSound;
	UPROPERTY() TObjectPtr<USoundBase> RubbleSound;
	UPROPERTY() TObjectPtr<USoundBase> SnapSound;
	UPROPERTY() TArray<TObjectPtr<UStaticMeshComponent>> Puffs;  // breath and dust
	UPROPERTY() TArray<TObjectPtr<UMaterialInstanceDynamic>> PuffSkins;
	UPROPERTY() TArray<TObjectPtr<UStaticMeshComponent>> Stones;

	EGRChase State = EGRChase::Waiting;
	TArray<int32> Pack;                           // the shuffled cards still to come
	int32 Move = 0, LastMove = -1, Forced = -1;
	float Gap = 9999.f, Clock = 0.f, Patience = 0.f, Beat = 0.f;
	double StartX = 0.0, LastCame = 0.0;
	bool bStarted = false, bGrowled = false;
	FVector Travel = FVector::XAxisVector;        // the smoothed way you are flying
	FVector Stand = FVector::ZeroVector;          // where he has to be for this attack, seen from you
	FVector From = FVector::ZeroVector;           // where he was (seen from you) when he started to come alongside
	FQuat FromTurn = FQuat::Identity;
	FVector Shove = FVector::ZeroVector;          // how far he has been moved aside to keep away from your face
	TArray<FName> Hard;                           // his joints without hair and whiskers: the ones that must keep away from you

	// ---- the hunt
	bool bClose = false, bPounce = false;
	float CloseFor = 0.f, Calm = 0.f, SinceStumble = 99.f, Landed = 0.f, Slow = 0.f, Rest = 0.f, YourSpeed = 0.f;
	double NextPounce = 0.0;
	FVector LastGoing = FVector::ZeroVector;
	int32 Stumbles = 0;

	// ---- his brain
	enum class EMind : uint8 { Fly, Leap, Run };
	enum class ESpot : uint8 { Behind, Left, Right, Above };
	EMind Mind = EMind::Fly;
	ESpot Spot = ESpot::Behind;
	FVector P = FVector::ZeroVector;              // his shoulders, in the world
	FVector V = FVector::ZeroVector;              // his speed
	FVector Nose = FVector::XAxisVector;          // the way he points
	FVector Top = FVector::ZAxisVector;           // his own "up": on a wall this points away from the wall
	FVector Aim = FVector::ZeroVector, AimTop = FVector::ZAxisVector, AimV = FVector::ZeroVector;      // the rock he is leaping to
	FVector LeapP = FVector::ZeroVector, LeapV = FVector::ZeroVector, LeapTop = FVector::ZAxisVector;
	float MindFor = 0.f, LeapTime = 1.f, SpotFor = 0.f, SpotTime = 4.f, LookAgain = 0.f, Hidden = 0.f, InRock = 0.f;
	double SpotSide = 0.0, SpotHigh = 0.0;
	TArray<FVector> Path;                         // where his shoulders have been, newest first, a point every 35 cm
	float TrailOn = 1.f, LookOn = 1.f;
	float TimeIn[3] = { 0.f, 0.f, 0.f };
	int32 Landings = 0, Footfalls = 0, InRockFrames = 0, Frames = 0, SeenFrames = 0;

	// ---- breath, feet, stones
	float Breath = 0.f, Wing = 0.f, LastFoot[4] = { 999.f, 999.f, 999.f, 999.f }, FootWas[4] = { 999.f, 999.f, 999.f, 999.f }, FootWait[4] = { 0.f, 0.f, 0.f, 0.f };
	bool bBreathingOut = false;
	float PuffWait = 0.f;
	struct FGRPuff { FVector At, Go, With = FVector::ZeroVector; float Age = 99.f, Life = 1.f, Small = 50.f, Big = 150.f, Thick = 0.3f, Spin = 0.f; };
	struct FGRStone { FVector At, Go, Turn; float Age = 99.f; };
	TArray<FGRPuff> Puff;
	TArray<FGRStone> Stone;
	int32 NextPuff = 0, NextStone = 0;

	UGRDragonAnim* Anim() const;
	void Hunt(float DeltaSeconds, double Far);    // the Temple Run part
	void Think(float DeltaSeconds);               // the brain: where to go now
	void Fly(float DeltaSeconds, const FVector& Goal);
	void Run(float DeltaSeconds, const FVector& Goal);
	bool PickRock(const FVector& Goal);           // look for a rock worth jumping to
	void KickOff(const FVector& Extra);
	FVector GoalNow() const;
	void ShowBody(float DeltaSeconds);            // his pose, his trail and his head
	void Feel(float DeltaSeconds);                // breath, wingbeats, footfalls
	void Thump(const FVector& Where, const FVector& Up, float Big);
	void AddPuff(const FVector& At, const FVector& Go, float Life, float Small, float Big, float Thick, const FLinearColor& Colour, const FVector& With = FVector::ZeroVector);
	void AddStones(const FVector& At, const FVector& Up, int32 HowMany, float Push);
	void Drift(float DeltaSeconds);               // moves the puffs and stones
	void KeepOff();                               // the comfort rule
	void Play(USoundBase* What, const FVector& Where, float Loud = 1.f, float Pitch = 1.f) const;
	bool Clear(const FVector& A, const FVector& B, float Wide) const;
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
