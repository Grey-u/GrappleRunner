// =====================================================================================
//  GRPlayerBody.cpp  -  YOUR body. See GRPlayerBody.h for what it does, step by step.
// =====================================================================================
//  Two kinds of position are used for every bone:
//    Local = relative to the bone it hangs from (a hand relative to its forearm)
//    CS    = "component space": relative to the whole character. He faces +Y, his left is +X, up is +Z.
// =====================================================================================
#include "GRPlayerBody.h"

#include "Components/SkeletalMeshComponent.h"
#include "Engine/SkeletalMesh.h"
#include "ReferenceSkeleton.h"

namespace
{
	// How Kwang's RIGHT fingers close round his sword, measured from Epic's own "Idle" animation (Scripts/body_facts.py).
	// The left hand is an exact mirror image, and in this skeleton that means the very same numbers.
	struct FFinger { const TCHAR* Bone; FQuat Turn; };
	static const FFinger SwordHand[] = {
		{ TEXT("index_01"), FQuat(0.0141, -0.0442, -0.5199, 0.853) },
		{ TEXT("index_02"), FQuat(-0.0037, 0.0059, -0.5294, 0.8484) },
		{ TEXT("index_03"), FQuat(0.0034, -0.0061, -0.4552, 0.8904) },
		{ TEXT("middle_01"), FQuat(0.0886, -0.0033, -0.6437, 0.7601) },
		{ TEXT("middle_02"), FQuat(0.0039, 0.0057, -0.4743, 0.8803) },
		{ TEXT("middle_03"), FQuat(-0.0113, -0.0175, -0.4881, 0.8725) },
		{ TEXT("ring_01"), FQuat(0.1281, -0.0249, -0.6024, 0.7874) },
		{ TEXT("ring_02"), FQuat(0.0, 0.0, -0.4077, 0.9131) },
		{ TEXT("ring_03"), FQuat(0.0, 0.0, -0.361, 0.9326) },
		{ TEXT("pinky_01"), FQuat(0.1565, -0.0795, -0.5487, 0.8174) },
		{ TEXT("pinky_02"), FQuat(-0.0035, -0.0016, -0.4175, 0.9087) },
		{ TEXT("pinky_03"), FQuat(0.0039, -0.009, -0.5034, 0.864) },
		{ TEXT("thumb_01"), FQuat(-0.6937, 0.5528, 0.1411, 0.4396) },
		{ TEXT("thumb_02"), FQuat(0.1662, -0.0579, -0.3755, 0.9099) },
		{ TEXT("thumb_03"), FQuat(-0.0151, 0.0089, -0.301, 0.9535) },
	};
	// Where his sword sits in the right hand in that same pose (the "weapon_r" bone, relative to the hand).
	static const FQuat SwordTurn(-0.5498, -0.4968, 0.4051, 0.5356);

	// Work out every CS position from the Local ones.
	void Fill(const FReferenceSkeleton& Ref, const TArray<FTransform>& Local, TArray<FTransform>& CS)
	{
		CS.SetNum(Local.Num());
		for (int32 i = 0; i < Local.Num(); ++i)
		{
			const int32 P = Ref.GetParentIndex(i);
			CS[i] = P == INDEX_NONE ? Local[i] : Local[i] * CS[P];
		}
	}
	// Give bone I this turn in CS, and take everything that hangs from it along.
	void Turn(const FReferenceSkeleton& Ref, TArray<FTransform>& Local, TArray<FTransform>& CS, int32 I, const FQuat& New)
	{
		if (I == INDEX_NONE) return;
		const int32 P = Ref.GetParentIndex(I);
		Local[I].SetRotation(((P == INDEX_NONE ? FQuat::Identity : CS[P].GetRotation()).Inverse() * New).GetNormalized());
		Fill(Ref, Local, CS);
	}
	// Turn bone I so that what is now at point From ends up in the direction of point To.
	void Aim(const FReferenceSkeleton& Ref, TArray<FTransform>& Local, TArray<FTransform>& CS, int32 I, const FVector& From, const FVector& To)
	{
		const FVector P = CS[I].GetLocation(), A = (From - P).GetSafeNormal(), B = (To - P).GetSafeNormal();
		if (!A.IsNearlyZero() && !B.IsNearlyZero()) Turn(Ref, Local, CS, I, FQuat::FindBetweenNormals(A, B) * CS[I].GetRotation());
	}
	// The middle of the circle through three points (the three joints of a bent finger: the handle runs through it).
	FVector Middle(const FVector& A, const FVector& B, const FVector& C)
	{
		const FVector AC = A - C, BC = B - C, N = FVector::CrossProduct(AC, BC);
		const double Den = 2.0 * N.SizeSquared();
		return Den < 1e-6 ? (A + B + C) / 3.0 : C + FVector::CrossProduct(BC * AC.SizeSquared() - AC * BC.SizeSquared(), N) / Den;
	}
	// A weight on a spring: moves Value towards Goal, arriving late and swinging past a little.
	void Spring(float& Value, float& Speed, float Goal, float Stiff, float Damping, float Dt)
	{
		for (float Left = FMath::Min(Dt, 0.1f); Left > 0.f; Left -= 1.f / 120.f)      // small steps, so it behaves the same at any frame rate
		{
			const float S = FMath::Min(Left, 1.f / 120.f);
			Speed += ((Goal - Value) * Stiff * Stiff - 2.f * Damping * Stiff * Speed) * S;
			Value += Speed * S;
		}
	}
	FQuat About(const FVector& Axis, float Degrees) { return FQuat(Axis, FMath::DegreesToRadians(Degrees)); }
}

void UGRPlayerBody::Pose(USkeletalMeshComponent* Animated, const FNow& Now, float Dt)
{
	const USkinnedAsset* Mesh = GetSkinnedAsset();
	if (!Mesh || !Animated) return;
	const FReferenceSkeleton& Ref = Mesh->GetRefSkeleton();
	auto Bone = [&Ref](const TCHAR* Name) { return Ref.FindBoneIndex(FName(Name)); };
	const int32 Hips = Bone(TEXT("pelvis")), Spine = Bone(TEXT("spine_01")), Neck = Bone(TEXT("neck_01"));
	if (Hips == INDEX_NONE || Spine == INDEX_NONE || Neck == INDEX_NONE) return;

	// ---- 1. legs from the animation, everything from the waist up from the rest pose ----
	const TArray<FTransform>& Rest = Ref.GetRefBonePose();
	TArray<FTransform> Local = Rest, CS, RestCS;
	Fill(Ref, Rest, RestCS);
	const TArray<FTransform> Moving = Animated->GetBoneSpaceTransforms();
	TArray<bool> Upper; Upper.Init(false, Local.Num());
	for (int32 i = 0; i < Local.Num(); ++i)
	{
		const int32 P = Ref.GetParentIndex(i);
		Upper[i] = i == Spine || (P != INDEX_NONE && Upper[P]);
		if (!Upper[i] && Moving.IsValidIndex(i)) { Local[i] = Moving[i]; Local[i].SetScale3D(Rest[i].GetScale3D()); }
	}
	Fill(Ref, Local, CS);

	// ---- 3 (first half). where the pull and the wind want the legs ----
	Stand = FMath::FInterpTo(Stand, Now.bGrounded ? 1.f : 0.f, Dt, Now.bGrounded ? 10.f : 5.f);
	const FRotator Flat(0.f, Now.Yaw, 0.f);
	const FVector Going = Flat.UnrotateVector(Now.Speed), Rope = Flat.UnrotateVector(Now.Pull);       // X = ahead, Y = right, Z = up
	// Hanging from a rope you feel pulled straight away from the hook, so that's where your legs point. Gravity and the wind add their share.
	FVector Down = FVector(0.28, 0.0, -1.0) - Rope * 0.6 - FVector(Going.X, Going.Y, Going.Z * 0.5) / 9000.0;      // (the 0.28: you sit in the harness, knees a little forward)
	if (Down.Z > -0.25) Down.Z = -0.25;
	const float Air = 1.f - Stand;
	const float WantLeg = FMath::Clamp(static_cast<float>(FMath::RadiansToDegrees(FMath::Atan2(Down.X, -Down.Z))), -32.f, 60.f) * Air;
	const float WantSide = FMath::Clamp(static_cast<float>(FMath::RadiansToDegrees(FMath::Atan2(Down.Y, -Down.Z))), -25.f, 25.f) * Air;
	Spring(Leg, LegSpeed, WantLeg, LegSpring, LegDamping, Dt);
	Spring(Side, SideSpeed, WantSide, LegSpring, LegDamping, Dt);
	Lean = FMath::FInterpTo(Lean, Air * FMath::Clamp(-Leg * 0.35f, -12.f, 20.f), Dt, 4.f);

	// ---- 2. the back: straight, shoulders square to your view, leaning with the swing ----
	const FVector X = FVector::XAxisVector, Y = FVector::YAxisVector;
	Turn(Ref, Local, CS, Hips, About(X, -Lean + Leg * 0.35f) * CS[Hips].GetRotation());              // the hips take a third of the swing
	Turn(Ref, Local, CS, Spine, About(X, -Lean) * RestCS[Spine].GetRotation());

	// ---- 3 (second half). the legs ----
	for (int32 i = 0; i < 2; ++i)
	{
		const int32 Thigh = Bone(i ? TEXT("thigh_r") : TEXT("thigh_l")), Calf = Bone(i ? TEXT("calf_r") : TEXT("calf_l")), Foot = Bone(i ? TEXT("foot_r") : TEXT("foot_l"));
		if (Thigh == INDEX_NONE || Calf == INDEX_NONE) continue;
		const float Uneven = i ? 1.12f : 0.88f;                                                     // two legs never do exactly the same
		// (Turning about X by a plus number swings something hanging down out to the front. About Y: a plus number swings it to his right.)
		Turn(Ref, Local, CS, Thigh, About(X, Leg * 0.65f * Uneven) * About(Y, Side) * CS[Thigh].GetRotation());
		// Trailing behind: the knees fold. Kicking out in front: they straighten, as the animation has them bent already.
		const float Knee = Leg < 0.f ? Leg * 0.4f * Uneven : FMath::Min(Leg * 0.5f, 25.f);
		Turn(Ref, Local, CS, Calf, About(X, Knee) * CS[Calf].GetRotation());
		if (Foot != INDEX_NONE) Turn(Ref, Local, CS, Foot, About(X, -18.f * Air) * CS[Foot].GetRotation());      // toes point down in the air
	}

	// ---- 4. the neck goes under your eyes ----
	const FQuat Facing = FRotator(0.f, Now.Yaw - 90.f, 0.f).Quaternion();                            // he faces +Y, so turn him by -90
	const float Size = static_cast<float>(GetComponentScale().X);
	// Looking down isn't only turning your eyes: your whole head tips forward. So the chest sits further back beneath you, and you see your legs past it.
	const float Nod = FMath::Sin(FMath::DegreesToRadians(FMath::Clamp(-Now.Pitch, 0.f, 90.f)));
	const FVector NeckAt = Now.Eyes + Flat.RotateVector(NeckFromEyes - FVector(HeadForward * Nod, 0.0, 0.0));
	FVector At = NeckAt - Facing.RotateVector(CS[Neck].GetLocation() * Size);
	At.Z = FMath::Lerp(At.Z, static_cast<double>(Now.FeetZ), static_cast<double>(Stand));            // standing: feet on the floor come first
	SetWorldLocationAndRotation(At, Facing);

	// ---- 5. the hands ----
	for (int32 i = 0; i < 2; ++i)
	{
		if (Now.Grip[i].IsBusy()) Arm(i == 1, Now.Grip[i], Local, CS, Dt);
	}

	// ---- 6. what you must not see: the inside of your own head, his sword, and his arms while a gun's arms are out ----
	auto Shrink = [&](int32 I) { if (I != INDEX_NONE) Local[I].SetScale3D(FVector(0.001)); };
	for (const FName& Name : HideBones) Shrink(Ref.FindBoneIndex(Name));
	for (int32 i = 0; i < 2; ++i)
	{
		if (!Now.bShowArms || !Now.Grip[i].IsBusy()) Shrink(Bone(i ? TEXT("upperarm_r") : TEXT("upperarm_l")));
	}

	BoneSpaceTransforms = Local;
	MarkRefreshTransformDirty();
}

void UGRPlayerBody::Arm(bool bRight, const FGRGrip& Grip, TArray<FTransform>& Local, TArray<FTransform>& CS, float Dt)
{
	const FReferenceSkeleton& Ref = GetSkinnedAsset()->GetRefSkeleton();
	auto Bone = [&](const TCHAR* Name) { return Ref.FindBoneIndex(FName(*FString::Printf(TEXT("%s_%s"), Name, bRight ? TEXT("r") : TEXT("l")))); };
	const int32 U = Bone(TEXT("upperarm")), L = Bone(TEXT("lowerarm")), H = Bone(TEXT("hand")), Collar = Bone(TEXT("clavicle"));
	if (U == INDEX_NONE || L == INDEX_NONE || H == INDEX_NONE || Collar == INDEX_NONE) return;

	// Close the hand, the way Epic's animators did.
	const USkinnedMeshComponent* Copy = Grip.bHold ? nullptr : Grip.Copy.Get();
	for (const FFinger& F : SwordHand)
	{
		const int32 I = Bone(F.Bone);
		if (I != INDEX_NONE) Local[I].SetRotation(F.Turn.GetNormalized());
	}
	Fill(Ref, Local, CS);

	// Where does the handle run through that fist? Its middle: the centre of the circles the four fingers make.
	// Its direction: the way his own sword points in that pose.
	FVector Hole = FVector::ZeroVector, Knuckles = FVector::ZeroVector;
	for (const TCHAR* F : { TEXT("index"), TEXT("middle"), TEXT("ring"), TEXT("pinky") })
	{
		const int32 A = Bone(*FString::Printf(TEXT("%s_01"), F)), B = Bone(*FString::Printf(TEXT("%s_02"), F)), C = Bone(*FString::Printf(TEXT("%s_03"), F));
		if (A == INDEX_NONE || B == INDEX_NONE || C == INDEX_NONE) return;
		Hole += Middle(CS[A].GetLocation(), CS[B].GetLocation(), CS[C].GetLocation()) / 4.0;
		Knuckles += CS[B].GetLocation() / 4.0;
	}
	const FVector Blade = (CS[H].GetRotation() * SwordTurn.GetNormalized()).RotateVector(FVector(0.0, bRight ? -1.0 : 1.0, 0.0));
	FVector Edge = Knuckles - Hole;
	Edge = (Edge - Blade * FVector::DotProduct(Edge, Blade)).GetSafeNormal();
	const FTransform Fist(FRotationMatrix::MakeFromXZ(Blade, -Edge).ToQuat(), Hole);
	const FTransform FistInHand = Fist.GetRelativeTransform(CS[H]);

	// So where must the hand be for that to lie exactly on the handle?
	const FTransform Me = GetComponentTransform();
	FTransform Handle = Grip.Handle.GetRelativeTransform(Me);
	Handle.SetScale3D(FVector::OneVector);
	const FQuat Blank = Handle.GetRotation();
	const float Upper = static_cast<float>(FVector::Dist(CS[U].GetLocation(), CS[L].GetLocation())), Lower = static_cast<float>(FVector::Dist(CS[L].GetLocation(), CS[H].GetLocation()));
	const FVector ForeInHand = CS[H].GetRotation().UnrotateVector((CS[H].GetLocation() - CS[L].GetLocation()).GetSafeNormal());      // the way the forearm points when the wrist is straight
	auto HandFor = [&](float Turned)
	{
		FTransform G = Handle;
		G.SetRotation(Blank * About(FVector::XAxisVector, bRight ? Turned : -Turned) * About(FVector::YAxisVector, GripLean));
		return FistInHand.Inverse() * G;
	};
	auto ElbowFor = [&](const FVector& Shoulder, const FVector& Hand, float Limit, FVector& OutHand)
	{
		const FVector Way = (Hand - Shoulder).GetSafeNormal();
		const float Far = FMath::Clamp(static_cast<float>(FVector::Dist(Hand, Shoulder)), FMath::Abs(Upper - Lower) + 1.f, Limit);
		FVector Out(bRight ? -ElbowOut : ElbowOut, 0.0, -1.0);
		Out = (Out - Way * FVector::DotProduct(Out, Way)).GetSafeNormal();
		const float Cos = FMath::Clamp((Upper * Upper + Far * Far - Lower * Lower) / (2.f * Upper * Far), -1.f, 1.f);
		OutHand = Shoulder + Way * Far;
		return Shoulder + Way * (Upper * Cos) + Out * (Upper * FMath::Sqrt(1.f - Cos * Cos));
	};
	// A fist can roll a little on a round handle. Try a few ways and take the one that bends the wrist least.
	float BestTurn = GripTurn, Least = 1e9f;
	for (float Try = GripTurn - GripPlay; Try <= GripTurn + GripPlay + 0.1f; Try += 10.f)
	{
		const FTransform T = HandFor(Try);
		FVector Reached;
		const FVector E = ElbowFor(CS[U].GetLocation(), T.GetLocation(), (Upper + Lower) * 0.97f, Reached);
		const float Bend = static_cast<float>(FMath::RadiansToDegrees(FMath::Acos(FMath::Clamp(FVector::DotProduct((Reached - E).GetSafeNormal(), T.GetRotation().RotateVector(ForeInHand)), -1.0, 1.0))));
		const float Cost = Bend + FMath::Abs(Try - GripTurn) * 0.15f;                              // (staying put is worth a little too)
		if (Cost < Least) { Least = Cost; BestTurn = Try; }
	}
	float& Rolled = Roll[bRight ? 1 : 0];
	Rolled = FMath::FInterpTo(Rolled, BestTurn - GripTurn, Dt, 18.f);
	FTransform Target = HandFor(GripTurn + Rolled);

	// Copying a gun's hand instead? Then the wrist goes where that wrist is, and the palm faces the way that palm faces. Two
	// different characters never have their bones turned quite alike, so we compare the hands by their knuckles, not their numbers.
	if (Copy)
	{
		auto Their = [&](const TCHAR* Name) { return Me.InverseTransformPosition(Copy->GetSocketLocation(FName(*FString::Printf(TEXT("%s_%s"), Name, bRight ? TEXT("r") : TEXT("l"))))); };
		auto Palm = [](const FVector& Wrist, const FVector& Index, const FVector& Middle2, const FVector& Pinky) { return FRotationMatrix::MakeFromXY(Middle2 - Wrist, Pinky - Index).ToQuat(); };
		const FVector Wrist = Their(TEXT("hand"));
		const FQuat Theirs = Palm(Wrist, Their(TEXT("index_01")), Their(TEXT("middle_01")), Their(TEXT("pinky_01")));
		const FQuat Mine = Palm(CS[H].GetLocation(), CS[Bone(TEXT("index_01"))].GetLocation(), CS[Bone(TEXT("middle_01"))].GetLocation(), CS[Bone(TEXT("pinky_01"))].GetLocation());
		Target = FTransform(Theirs * Mine.Inverse() * CS[H].GetRotation(), Wrist);
	}

	// Too far away? Push the shoulder forward, like a real person reaching (at most 12 cm).
	const float Straight = (Upper + Lower) * 0.97f;
	{
		const FVector Need = Target.GetLocation() - CS[U].GetLocation();
		const float Short = static_cast<float>(Need.Size()) - Straight;
		if (Short > 0.f)
		{
			const FQuat Parent = CS[Ref.GetParentIndex(Collar)].GetRotation();
			Local[Collar].AddToTranslation(Parent.UnrotateVector(Need.GetSafeNormal() * FMath::Min(Short, 12.f)));
			Fill(Ref, Local, CS);
		}
	}

	// Shoulder, elbow, wrist: a triangle with two known sides. The elbow points down and out.
	FVector Reached;
	const FVector Elbow = ElbowFor(CS[U].GetLocation(), Target.GetLocation(), Straight, Reached);
	Aim(Ref, Local, CS, U, CS[L].GetLocation(), Elbow);
	Aim(Ref, Local, CS, L, CS[H].GetLocation(), Reached);

	// Turning your hand over also turns your forearm. The forearm takes most of it, so the sleeve doesn't wring at the wrist.
	const FVector Fore = (CS[H].GetLocation() - CS[L].GetLocation()).GetSafeNormal();
	auto TwistLeft = [&]()       // how far the hand still has to roll about the forearm (degrees)
	{
		FQuat Swing, Spin;
		(Target.GetRotation() * CS[H].GetRotation().Inverse()).ToSwingTwist(Fore, Swing, Spin);
		float Deg = static_cast<float>(FMath::RadiansToDegrees(Spin.GetAngle())) * (FVector::DotProduct(Spin.GetRotationAxis(), Fore) < 0.0 ? -1.f : 1.f);
		return FMath::UnwindDegrees(Deg);
	};
	const float Wring = TwistLeft();
	Turn(Ref, Local, CS, L, About(Fore, Wring * 0.5f) * CS[L].GetRotation());
	const int32 Helper = Bone(TEXT("lowerarm_twist_01"));                       // a bone half way down the forearm, there for exactly this
	if (Helper != INDEX_NONE) Turn(Ref, Local, CS, Helper, About(Fore, Wring * 0.3f) * CS[Helper].GetRotation());
	Turn(Ref, Local, CS, H, Target.GetRotation());
	if (Copy) CopyFingers(bRight, *Copy, Local, CS);
}

// Each of our finger joints points the same way as theirs.
void UGRPlayerBody::CopyFingers(bool bRight, const USkinnedMeshComponent& From, TArray<FTransform>& Local, TArray<FTransform>& CS) const
{
	const FReferenceSkeleton& Ref = GetSkinnedAsset()->GetRefSkeleton();
	const FTransform Me = GetComponentTransform();
	for (const TCHAR* F : { TEXT("thumb"), TEXT("index"), TEXT("middle"), TEXT("ring"), TEXT("pinky") })
	{
		FName N[3];
		int32 I[3];
		bool bAll = true;
		for (int32 k = 0; k < 3; ++k)
		{
			N[k] = FName(*FString::Printf(TEXT("%s_0%d_%s"), F, k + 1, bRight ? TEXT("r") : TEXT("l")));
			I[k] = Ref.FindBoneIndex(N[k]);
			bAll &= I[k] != INDEX_NONE && From.GetBoneIndex(N[k]) != INDEX_NONE;
		}
		if (!bAll) continue;
		for (int32 k = 0; k < 2; ++k)
		{
			const FVector Way = Me.InverseTransformVectorNoScale(From.GetSocketLocation(N[k + 1]) - From.GetSocketLocation(N[k]));
			Aim(Ref, Local, CS, I[k], CS[I[k + 1]].GetLocation(), CS[I[k]].GetLocation() + Way);
		}
		// The fingertip has no next joint to point at, so it bends as much as the joint before it just did.
		Local[I[2]].SetRotation(FQuat::Slerp(FQuat::Identity, Local[I[1]].GetRotation(), 0.8f));
	}
	Fill(Ref, Local, CS);
}
