// =====================================================================================
//  GRDragonAnim.h  -  how Halfsong's body bends (1 Jan 2027)
// =====================================================================================
//
//  WHAT THIS IS
//  The movements made in Blender (swimming, galloping, the twelve attacks) are all made on a straight line. A 46 metre dragon
//  that turns while staying straight looks like a toy on a stick. This file adds three things on top of them, every frame:
//    1. BLENDING    one movement melts into the next, so he never jumps
//    2. THE TRAIL   his back and tail follow the path his shoulders really flew, like a train on rails. So he curves round rocks
//    3. THE LOOK    his long neck turns until his head faces you
//
//  HOW TO READ THIS FILE
//  Unreal works out animations on another processor core while the game goes on. So there are two halves:
//    UGRDragonAnim   the half the game talks to ("play this", "look there")
//    FGRDragonProxy  the half that does the sums. It gets a COPY of the numbers first, so the two can never fight over them.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "Animation/AnimInstance.h"
#include "Animation/AnimInstanceProxy.h"
#include "GRDragonAnim.generated.h"

class UAnimSequence;

// Everything the sums need, in one box.
struct FGRDragonPose
{
	UAnimSequence* Now = nullptr;  float NowTime = 0.f;       // the movement he is in
	UAnimSequence* Old = nullptr;  float OldTime = 0.f;       // the one he is coming out of
	float Blend = 1.f;                                        // 0 = all old, 1 = all new
	TArray<FVector> Trail;                                    // which way his body points, every 70 cm back from his shoulders (in his own space)
	float TrailAmount = 0.f;
	FVector Look = FVector(0.0, -1.0, 0.0);                    // which way his head should point (in his own space)
	float LookAmount = 0.f;
};

USTRUCT()
struct FGRDragonProxy : public FAnimInstanceProxy
{
	GENERATED_BODY()
	FGRDragonProxy() {}
	FGRDragonProxy(UAnimInstance* Instance) : FAnimInstanceProxy(Instance) {}
	virtual void PreUpdate(UAnimInstance* Instance, float DeltaSeconds) override;
	virtual bool Evaluate(FPoseContext& Output) override;
	FGRDragonPose Pose;
	TArray<float> Along;      // for each joint: metres along him. Neck +, back -, everything else = Nothing
};

UCLASS(Transient)
class GRAPPLERUNNER_API UGRDragonAnim : public UAnimInstance
{
	GENERATED_BODY()
public:
	// Start a movement, melting out of the last one over BlendSeconds.
	void Play(UAnimSequence* What, bool bLoop, float Speed = 1.f, float BlendSeconds = 0.35f, float StartAt = 0.f);
	void SetSpeed(float Speed) { Rate = Speed; }
	void SetTime(float Seconds) { Pose.NowTime = Seconds; }
	void Advance(float DeltaSeconds);                          // the dragon calls this once a frame
	bool IsIn(const UAnimSequence* What) const { return Pose.Now == What; }
	FGRDragonPose Pose;
protected:
	virtual FAnimInstanceProxy* CreateAnimInstanceProxy() override { return new FGRDragonProxy(this); }
private:
	UPROPERTY() TObjectPtr<UAnimSequence> KeepNow;             // so Unreal doesn't throw them away while they play
	UPROPERTY() TObjectPtr<UAnimSequence> KeepOld;
	float Rate = 1.f, OldRate = 1.f, BlendTime = 0.3f;
	bool bLooping = true, bOldLooping = true;
};
