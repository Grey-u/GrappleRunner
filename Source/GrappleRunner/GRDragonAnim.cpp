// =====================================================================================
//  GRDragonAnim.cpp  -  how Halfsong's body bends. See GRDragonAnim.h for the idea.
// =====================================================================================
#include "GRDragonAnim.h"

#include "Animation/AnimNodeBase.h"
#include "Animation/AnimSequence.h"
#include "Animation/AnimationPoseData.h"
#include "AnimationRuntime.h"

namespace
{
	constexpr float NotOnTheLine = 1e6f;
	const FVector DragonForward(0.0, -1.0, 0.0);      // his nose points along -Y in his own space
}

// ======================================================================= the half the game talks to
void UGRDragonAnim::Play(UAnimSequence* What, bool bLoop, float Speed, float BlendSeconds, float StartAt)
{
	if (!What) return;
	KeepOld = KeepNow;  Pose.Old = Pose.Now;  Pose.OldTime = Pose.NowTime;  OldRate = Rate;  bOldLooping = bLooping;
	KeepNow = What;     Pose.Now = What;      Pose.NowTime = StartAt;       Rate = Speed;    bLooping = bLoop;
	BlendTime = FMath::Max(0.01f, BlendSeconds);
	Pose.Blend = Pose.Old ? 0.f : 1.f;
}

void UGRDragonAnim::Advance(float DeltaSeconds)
{
	auto Step = [DeltaSeconds](const UAnimSequence* S, float& T, float Speed, bool bLoop)
	{
		if (!S) return;
		const float Long = FMath::Max(0.01f, static_cast<float>(S->GetPlayLength()));
		T += DeltaSeconds * Speed;
		T = bLoop ? FMath::Fmod(T, Long) : FMath::Min(T, Long);
	};
	Step(Pose.Now, Pose.NowTime, Rate, bLooping);
	Step(Pose.Old, Pose.OldTime, OldRate, bOldLooping);
	Pose.Blend = FMath::Min(1.f, Pose.Blend + DeltaSeconds / BlendTime);
}

// ======================================================================= the half that does the sums
void FGRDragonProxy::PreUpdate(UAnimInstance* Instance, float DeltaSeconds)
{
	FAnimInstanceProxy::PreUpdate(Instance, DeltaSeconds);
	Pose = CastChecked<UGRDragonAnim>(Instance)->Pose;      // the copy
}

bool FGRDragonProxy::Evaluate(FPoseContext& Output)
{
	// 1. BLENDING. Read the movement he is in, and the old one if it hasn't faded out yet.
	auto Read = [](UAnimSequence* S, float Time, FPoseContext& Into)
	{
		if (!S || Into.Pose.GetBoneContainer().GetSkeletonAsset() == nullptr) { Into.ResetToRefPose(); return; }
		FAnimationPoseData Data(Into);
		S->GetAnimationPose(Data, FAnimExtractContext(static_cast<double>(Time), false));
	};
	const float W = FMath::SmoothStep(0.f, 1.f, Pose.Blend);
	if (Pose.Old && W < 0.999f)
	{
		FPoseContext A(Output), B(Output);
		Read(Pose.Now, Pose.NowTime, A);
		Read(Pose.Old, Pose.OldTime, B);
		const FAnimationPoseData DataA(A), DataB(B);
		FAnimationPoseData Result(Output);
		FAnimationRuntime::BlendTwoPosesTogether(DataA, DataB, W, Result);
	}
	else Read(Pose.Now, Pose.NowTime, Output);

	if (Pose.TrailAmount < 0.001f && Pose.LookAmount < 0.001f) return true;

	// Which joints are on his long line, and how far along? neck01..neck22 are 55 cm apart, back01..back53 are 70 cm apart. Worked out once.
	const FBoneContainer& Bones = Output.Pose.GetBoneContainer();
	const int32 Count = Output.Pose.GetNumBones();
	if (Along.Num() != Count)
	{
		Along.Init(NotOnTheLine, Count);
		for (const FCompactPoseBoneIndex I : Output.Pose.ForEachBoneIndex())
		{
			const FString Name = Bones.GetReferenceSkeleton().GetBoneName(Bones.MakeMeshPoseIndex(I).GetInt()).ToString();
			if (Name.StartsWith(TEXT("neck"))) Along[I.GetInt()] = 0.55f * FCString::Atoi(*Name.Mid(4));
			else if (Name.StartsWith(TEXT("back"))) Along[I.GetInt()] = -0.70f * FCString::Atoi(*Name.Mid(4));
			else if (Name == TEXT("head")) Along[I.GetInt()] = 12.6f;
			else if (Name == TEXT("bell")) Along[I.GetInt()] = -37.8f;
		}
	}

	// 2 and 3. THE TRAIL AND THE LOOK. Each joint on the line gets an extra turn. Everything hanging on it (legs, wings, mane) goes along.
	const FQuat LookTurn = FQuat::FindBetweenNormals(DragonForward, Pose.Look.GetSafeNormal(0.001, DragonForward));
	auto Extra = [&](float S) -> FQuat
	{
		if (S >= 0.f) return FQuat::Slerp(FQuat::Identity, LookTurn, Pose.LookAmount * FMath::SmoothStep(0.f, 12.6f, S));
		if (Pose.Trail.Num() < 2) return FQuat::Identity;
		const float At = FMath::Clamp(-S / 0.7f, 0.f, static_cast<float>(Pose.Trail.Num()) - 1.001f);
		const int32 K = FMath::FloorToInt32(At);
		const FVector Way = FMath::Lerp(Pose.Trail[K], Pose.Trail[K + 1], static_cast<double>(At - K)).GetSafeNormal(0.001, DragonForward);
		return FQuat::Slerp(FQuat::Identity, FQuat::FindBetweenNormals(DragonForward, Way), Pose.TrailAmount);
	};
	TArray<FQuat, TInlineAllocator<300>> Base, Turn;      // each joint's direction before, and its extra turn
	Base.SetNum(Count);
	Turn.SetNum(Count);
	for (const FCompactPoseBoneIndex I : Output.Pose.ForEachBoneIndex())      // parents always come before their children
	{
		const int32 K = I.GetInt();
		const FCompactPoseBoneIndex Parent = Bones.GetParentBoneIndex(I);
		FTransform& Mine = Output.Pose[I];
		const FQuat ParentBase = Parent.IsValid() ? Base[Parent.GetInt()] : FQuat::Identity;
		const FQuat ParentTurn = Parent.IsValid() ? Turn[Parent.GetInt()] : FQuat::Identity;
		Base[K] = (ParentBase * Mine.GetRotation()).GetNormalized();
		Turn[K] = Along[K] < NotOnTheLine ? Extra(Along[K]) : ParentTurn;
		if (Along[K] < NotOnTheLine) Mine.SetRotation(((ParentTurn * ParentBase).Inverse() * (Turn[K] * Base[K])).GetNormalized());
	}
	return true;
}
