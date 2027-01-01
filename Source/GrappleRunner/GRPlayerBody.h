// =====================================================================================
//  GRPlayerBody.h  -  YOUR body: one person from the shoulders down to the boots (1 Jan 2027)
// =====================================================================================
//  WHAT THIS IS
//  Before this, the game drew two separate things: a pair of gloved arms from a rifle pack, and the legs of another
//  character that you only saw when you looked straight down. Now it is ONE character (Kwang, from Epic's free Paragon
//  pack) whose own arms hold the blades and whose legs swing with the rope.
//
//  HOW IT WORKS, every frame
//   1. Take the legs from Epic's animation (standing, running, in the air).
//   2. Straighten the back, so the shoulders face where you look.
//   3. In the air: let the legs hang away from the pull. Rope in front = legs trail behind you, rope behind = they kick
//      out in front. They have weight: they arrive late and overshoot a little.
//   4. Put the neck just under and behind your eyes.
//   5. Close each hand with the exact finger pose Epic's animators made for him holding a sword, then bend shoulder and
//      elbow so that hand lands on the blade's handle.
//
//  TO USE ANOTHER CHARACTER: set BodyMeshAsset on the GrappleRig. The bones need Epic's usual names (upperarm_r, hand_r,
//  index_01_r ...). The finger pose below was measured on Kwang, so check the grip after a swap.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "Components/PoseableMeshComponent.h"
#include "GRPlayerBody.generated.h"

class USkeletalMeshComponent;
class UStaticMeshComponent;

// One handle to hold: where its middle is, X = towards the blade's tip, Z = away from the sharp edge.
struct FGRGrip
{
	bool bHold = false;
	FTransform Handle;
	// Or, for the guns: copy this hand, joint by joint. (The gun's own hands still play their reload, unseen, and yours follow.)
	TWeakObjectPtr<const USkinnedMeshComponent> Copy;
	bool IsBusy() const { return bHold || Copy.IsValid(); }
};

UCLASS()
class GRAPPLERUNNER_API UGRPlayerBody : public UPoseableMeshComponent
{
	GENERATED_BODY()

public:
	// What the body needs to know this frame.
	struct FNow
	{
		FVector Eyes = FVector::ZeroVector;      // where your eyes are
		float Yaw = 0.f;                         // which way you look, left / right only
		float Pitch = 0.f;                       // and up (+) / down (-)
		float FeetZ = 0.f;                       // the height of your feet
		bool bGrounded = false;
		FVector Speed = FVector::ZeroVector;     // cm/s
		FVector Pull = FVector::ZeroVector;      // direction to the hook you hang from (zero = no rope)
		FGRGrip Grip[2];                         // 0 = left hand, 1 = right hand
		bool bShowArms = true;                   // false while a gun's own animated arms are out
	};
	void Pose(USkeletalMeshComponent* Animated, const FNow& Now, float Dt);

	// ---- Numbers to play with ----
	FVector NeckFromEyes = FVector(-5.f, 0.f, -20.f);   // the base of the neck, seen from the eyes: forward, right, up (cm)
	float HeadForward = 17.f;                           // looking down tips your head forward over your chest by up to this much (cm)
	float ElbowOut = 0.9f;                              // 0 = elbows straight down, 1 = well out to the sides
	float GripTurn = -15.f;                             // turns the fist round the handle (degrees)
	float GripPlay = 60.f;                              // how far the fist may roll on the handle to spare the wrist (degrees)
	float GripLean = -25.f;                             // the handle runs diagonally across the palm, as in a real grip
	float LegSpring = 7.f;                              // how quickly the legs follow (higher = stiffer)
	float LegDamping = 0.45f;                           // 1 = no overshoot, lower = floppier
	TArray<FName> HideBones = { TEXT("head"), TEXT("weapon_backMount_r"), TEXT("weapon_l"), TEXT("weapon_r") };

private:
	void Arm(bool bRight, const FGRGrip& Grip, TArray<FTransform>& Local, TArray<FTransform>& CS, float Dt);
	float Roll[2] = { 0.f, 0.f };                       // how far each fist has rolled on its handle now
	void CopyFingers(bool bRight, const USkinnedMeshComponent& From, TArray<FTransform>& Local, TArray<FTransform>& CS) const;
	float Leg = 0.f, LegSpeed = 0.f;                    // how far the legs have swung (degrees, + = out in front)
	float Side = 0.f, SideSpeed = 0.f;                  // the same, sideways
	float Lean = 0.f;                                   // how far the whole body leans forward
	float Stand = 1.f;                                  // 1 = feet on the floor, 0 = hanging in the air (blends)
};
