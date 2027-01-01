// =====================================================================================
//  GRSunlance.h  -  the Sunlance: the one ranged weapon, made for this game (1 Jan 2027)
// =====================================================================================
//  WHAT THIS IS
//  Aeloria lives off sun and wind, so its weapon does too. There are no bullets and there is nothing to reload:
//   * SUN: in open daylight the solar cells on its back fill it quickly. Under a roof they can't.
//   * WIND: the faster you fly, the faster it fills as well.
//   * TAP the fire button: one blue orb. HOLD it: the jaws open and light gathers between them. LET GO: a big blast.
//  So swinging fast through a cave keeps you armed, and standing still in the dark doesn't.
//
//  TWO THINGS LIVE HERE
//   AGRSunlance  everything on the weapon that moves or glows: the two front jaws, the light in the cut, the ball of light at the front.
//               GRArsenal holds the weapon itself (where it sits, which hand), and tells this one when you press fire.
//   AGRSunOrb   one ball of light in flight. It bends a little towards birds, bursts on whatever it touches, and is gone.
//
//  The model comes from Art/Weapons/Sunlance/lance.py, and Scripts/import_sunlance.py brings it into Unreal.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRSunlance.generated.h"

class AGrappleRig;
class UMaterialInstanceDynamic;
class UPointLightComponent;
class UStaticMeshComponent;

UCLASS()
class GRAPPLERUNNER_API AGRSunOrb : public AActor
{
	GENERATED_BODY()

public:
	AGRSunOrb();
	virtual void Tick(float DeltaSeconds) override;
	// Send it on its way. Power: 0 = a small orb, 1 = the biggest blast.
	void Launch(AGrappleRig* InRig, const FVector& Direction, float InPower);

	static int32 Hits;                     // how many things orbs have hit (for the test)

private:
	void Burst(const FVector& Where, const FVector& Away);
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Core;      // the bright middle
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Halo;      // the soft glow round it
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Trail;     // the streak behind it
	UPROPERTY() TObjectPtr<UPointLightComponent> Light;     // lights up the rock it flies past
	UPROPERTY() TArray<TObjectPtr<UStaticMeshComponent>> Sparks;
	TArray<FVector> SparkSpeed;
	TWeakObjectPtr<AGrappleRig> Rig;
	FVector Speed = FVector::ZeroVector;
	float Power = 0.f, Life = 0.f, BurstTime = -1.f;
};

UCLASS()
class GRAPPLERUNNER_API AGRSunlance : public AActor
{
	GENERATED_BODY()

public:
	AGRSunlance();

	// Called by the weapons every frame. Gun = the body of the weapon in your hands (null = put away).
	void Update(AGrappleRig* Rig, UStaticMeshComponent* Gun, bool bFireHeld, float Dt);
	// Where a shot goes: from Start, towards Direction. The weapons work this out, because they know where you aim.
	void SetAim(const FVector& Direction) { Aim = Direction; }
	float GetCharge() const { return Charge; }               // 0 = empty, 1 = full
	float GetKick() const { return Kick; }                   // 1 just after a shot, then quickly back to 0
	void TestFire(float HoldSeconds) { PretendHold = HoldSeconds; }      // for tests: press fire for this long

	// ---- Numbers to play with ----
	UPROPERTY(EditAnywhere, Category = "Sunlance") float OrbsWhenFull = 20.f;       // how many small orbs a full charge gives
	UPROPERTY(EditAnywhere, Category = "Sunlance") float OrbsPerSecond = 6.f;       // the fastest you can tap
	UPROPERTY(EditAnywhere, Category = "Sunlance") float GatherAfter = 0.22f;       // hold longer than this and light starts to gather
	UPROPERTY(EditAnywhere, Category = "Sunlance") float GatherSeconds = 1.1f;      // time to gather the biggest blast
	UPROPERTY(EditAnywhere, Category = "Sunlance") float BlastCost = 7.f;           // the biggest blast costs as much as this many orbs
	UPROPERTY(EditAnywhere, Category = "Sunlance") float FillTrickle = 0.03f;       // share of a full charge per second: always
	UPROPERTY(EditAnywhere, Category = "Sunlance") float FillSun = 0.14f;           // extra, when the sun can reach you
	UPROPERTY(EditAnywhere, Category = "Sunlance") float FillWind = 0.10f;          // extra, flying at 30 m/s
	UPROPERTY(EditAnywhere, Category = "Sunlance") FLinearColor LightColour = FLinearColor(0.05f, 0.32f, 1.f);

private:
	void Shoot(AGrappleRig* Rig, UStaticMeshComponent* Gun, float Power);
	bool SunReaches(const FVector& Place) const;
	UStaticMeshComponent* Piece(const TCHAR* Name);
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Jaws[2];            // upper and lower: they open while it gathers a blast
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Ball;               // light gathering between the jaws
	UPROPERTY() TObjectPtr<UPointLightComponent> HeartLight;
	UPROPERTY() TArray<TObjectPtr<UMaterialInstanceDynamic>> Glows;  // everything that brightens with the charge
	TWeakObjectPtr<UStaticMeshComponent> Dressed;                    // the weapon body these parts are fixed to now
	FVector Aim = FVector::XAxisVector;
	float Charge = 1.f, Hold = 0.f, Wait = 0.f, Kick = 0.f, Open = 0.f, Sun = 1.f, SunCheck = 0.f, PretendHold = 0.f;
	bool bWasHeld = false, bSpent = false;
};
