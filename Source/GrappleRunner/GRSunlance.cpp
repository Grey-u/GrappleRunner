// =====================================================================================
//  GRSunlance.cpp  -  the Sunlance and its orbs of light. See GRSunlance.h for the idea.
// =====================================================================================
#include "GRSunlance.h"

#include "Camera/CameraComponent.h"
#include "Components/DirectionalLightComponent.h"
#include "Components/PointLightComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Engine/DirectionalLight.h"
#include "Engine/StaticMesh.h"
#include "Engine/StaticMeshSocket.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GRGasPod.h"
#include "GRChaser.h"
#include "GRRushers.h"
#include "GRVine.h"
#include "GrappleRig.h"
#include "Kismet/GameplayStatics.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "UObject/ConstructorHelpers.h"

int32 AGRSunOrb::Hits = 0;

namespace
{
	const TCHAR* Folder = TEXT("/Game/GrappleRunner/Weapons/Sunlance/");
	UMaterialInterface* Surface(const TCHAR* Name) { return LoadObject<UMaterialInterface>(nullptr, *FString::Printf(TEXT("%s%s.%s"), Folder, Name, Name)); }
	void JustForLooks(UPrimitiveComponent* C) { C->SetCollisionEnabled(ECollisionEnabled::NoCollision); C->SetCastShadow(false); }
}

// ======================================================================= one orb
AGRSunOrb::AGRSunOrb()
{
	PrimaryActorTick.bCanEverTick = true;
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	static ConstructorHelpers::FObjectFinder<UStaticMesh> Sphere(TEXT("/Engine/BasicShapes/Sphere.Sphere"));      // 100 cm wide
	auto Ball = [&](const TCHAR* Name)
	{
		UStaticMeshComponent* C = CreateDefaultSubobject<UStaticMeshComponent>(Name);
		C->SetupAttachment(RootComponent);
		C->SetStaticMesh(Sphere.Object);
		JustForLooks(C);
		return C;
	};
	Core = Ball(TEXT("Core"));
	Halo = Ball(TEXT("Halo"));
	Trail = Ball(TEXT("Trail"));
	Light = CreateDefaultSubobject<UPointLightComponent>(TEXT("Light"));
	Light->SetupAttachment(RootComponent);
	Light->SetIntensityUnits(ELightUnits::Candelas);
	// Kept gentle on purpose: the first version lit up the whole picture, and a white flash right in front of your eyes is horrible in VR.
	Light->SetCastShadows(false);      // a shadow for every orb would cost far too much in VR
}

void AGRSunOrb::Launch(AGrappleRig* InRig, const FVector& Direction, float InPower)
{
	Rig = InRig;
	Power = FMath::Clamp(InPower, 0.f, 1.f);
	// It keeps your own speed too. Without that, flying at 30 m/s you'd catch up with your own shots.
	Speed = Direction.GetSafeNormal() * FMath::Lerp(8500.0, 6500.0, static_cast<double>(Power)) + (InRig ? InRig->GetVelocity() : FVector::ZeroVector);
	SetActorRotation(Speed.Rotation());
	const float Wide = FMath::Lerp(0.09f, 0.34f, Power);                     // the core: 9 cm for an orb, 34 cm for the biggest blast
	Core->SetWorldScale3D(FVector(Wide));
	Halo->SetWorldScale3D(FVector(Wide * 3.6f));
	Trail->SetWorldScale3D(FVector(Wide * 16.f, Wide * 1.5f, Wide * 1.5f));
	Trail->SetRelativeLocation(FVector(-Wide * 620.f, 0.f, 0.f));
	Core->SetMaterial(0, Surface(TEXT("M_SunCore")));
	Halo->SetMaterial(0, Surface(TEXT("M_SunHalo")));
	Trail->SetMaterial(0, Surface(TEXT("M_SunHalo")));
	Light->SetLightColor(FLinearColor(0.15f, 0.45f, 1.f));
	Light->SetIntensity(FMath::Lerp(4.f, 9.f, Power));
	Light->SetAttenuationRadius(FMath::Lerp(450.f, 1100.f, Power));
}

void AGRSunOrb::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	Life += DeltaSeconds;
	if (BurstTime >= 0.f)      // it has hit something: the flash swells and fades, the sparks fly and shrink
	{
		BurstTime += DeltaSeconds;
		const float T = BurstTime / FMath::Lerp(0.30f, 0.50f, Power);
		if (T >= 1.f) { Destroy(); return; }
		const float Left = FMath::Max(0.02f, 1.f - T);
		Halo->SetWorldScale3D(FVector(FMath::Lerp(1.1f, 5.5f, Power) * FMath::Sqrt(T + 0.05f) * FMath::Max(0.05f, Left)));
		Light->SetIntensity(FMath::Lerp(12.f, 28.f, Power) * Left * Left);
		for (int32 i = 0; i < Sparks.Num(); ++i)
		{
			SparkSpeed[i] += FVector(0.0, 0.0, -700.0) * DeltaSeconds;
			Sparks[i]->AddWorldOffset(SparkSpeed[i] * DeltaSeconds);
			Sparks[i]->SetWorldScale3D(FVector(0.05f * Left, 0.018f * Left, 0.018f * Left));
			Sparks[i]->SetWorldRotation(SparkSpeed[i].Rotation());
		}
		return;
	}
	if (Life > 3.f) { Destroy(); return; }

	// It leans a little towards a bird that is nearly in its way. Enough to forgive a near miss, never enough to aim for you.
	const FVector Me = GetActorLocation(), Way = Speed.GetSafeNormal();
	const AGRRusher* Best = nullptr;
	double BestCos = FMath::Cos(FMath::DegreesToRadians(11.0));
	for (TActorIterator<AGRRusher> It(GetWorld()); It; ++It)
	{
		const FVector To = It->GetActorLocation() - Me;
		if (To.SizeSquared() > FMath::Square(6000.0)) continue;
		if (const double Cos = FVector::DotProduct(To.GetSafeNormal(), Way); Cos > BestCos) { BestCos = Cos; Best = *It; }
	}
	FVector Lean = Best ? Best->GetActorLocation() : FVector::ZeroVector;
	bool bLean = Best != nullptr;
	if (FVector Dragon; AGRChaser::GetTarget(GetWorld(), Dragon) && FVector::DotProduct((Dragon - Me).GetSafeNormal(), Way) > FMath::Cos(FMath::DegreesToRadians(20.0))) { Lean = Dragon; bLean = true; }      // the same help when you aim at Halfsong
	if (bLean)
	{
		Speed = FMath::VInterpNormalRotationTo(Way, (Lean - Me).GetSafeNormal(), DeltaSeconds, 160.f) * Speed.Size();
		SetActorRotation(Speed.Rotation());
	}
	const FVector Next = Me + Speed * DeltaSeconds;
	const float Reach = FMath::Lerp(14.f, 45.f, Power);

	// 1. Birds and gas pods: did it pass through one on the way?
	bool bStop = false;
	for (TActorIterator<AGRRusher> It(GetWorld()); It; ++It)
	{
		if (It->TrySlice(Me, Next, Me, Next)) { bStop = true; break; }
	}
	if (!bStop && AGRChaser::TryHit(GetWorld(), Me, Next)) bStop = true;      // Halfsong: the part that is coming at you
	for (TActorIterator<AGRGasPod> It(GetWorld()); It && !bStop; ++It)
	{
		if (It->TrySlice(Me, Next, Rig.Get())) bStop = true;
	}
	if (bStop) { ++Hits; Burst(Next, -Way); return; }

	// 2. Vines on the way snap, and it flies on.
	if (AGrappleRig* R = Rig.Get())
	{
		for (const TWeakObjectPtr<AGRVine>& Weak : R->GetVines())
		{
			AGRVine* Vine = Weak.Get();
			if (!Vine || Vine->IsSnapped() || FMath::PointDistToSegmentSquared(Vine->BoundsCentre(), Me, Next) > FMath::Square(Vine->BoundsRadius() + Reach)) continue;
			Vine->TrySnap(Me, Next, Reach, Way * 5000.0);
		}
	}

	// 3. Anything solid: rock, or an enemy. Enemies hear about it through Unreal's damage system.
	FHitResult Hit;
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRSunOrb), false, this);
	if (AGrappleRig* R = Rig.Get())
	{
		Q.AddIgnoredActor(R);
		if (const APlayerController* P = R->GetPlayerController()) Q.AddIgnoredActor(P->GetPawn());
	}
	if (GetWorld()->SweepSingleByChannel(Hit, Me, Next, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(Reach * 0.5f), Q))
	{
		if (AActor* Target = Hit.GetActor())
		{
			UGameplayStatics::ApplyPointDamage(Target, FMath::Lerp(25.f, 180.f, Power), Way, Hit, nullptr, this, UDamageType::StaticClass());
		}
		++Hits;
		Burst(Hit.Location, Hit.ImpactNormal);
		return;
	}
	SetActorLocation(Next);
}

void AGRSunOrb::Burst(const FVector& Where, const FVector& Away)
{
	BurstTime = 0.f;
	SetActorLocation(Where + Away * 12.0);
	Core->SetVisibility(false);
	Trail->SetVisibility(false);
	Light->SetAttenuationRadius(FMath::Lerp(700.f, 2000.f, Power));
	// A big blast takes the birds around it too.
	if (Power > 0.3f)
	{
		const double Wide = FMath::Lerp(150.0, 450.0, static_cast<double>(Power));
		TArray<AGRRusher*> Near;
		for (TActorIterator<AGRRusher> It(GetWorld()); It; ++It) if (FVector::Dist(It->GetActorLocation(), Where) < Wide) Near.Add(*It);
		for (AGRRusher* B : Near) { const FVector P = B->GetActorLocation(); B->TrySlice(P, P, P, P); }
	}
	UMaterialInterface* Bright = Surface(TEXT("M_SunCore"));
	const int32 Count = FMath::RoundToInt(FMath::Lerp(8.f, 20.f, Power));
	for (int32 i = 0; i < Count; ++i)
	{
		UStaticMeshComponent* S = NewObject<UStaticMeshComponent>(this);
		S->SetStaticMesh(Core->GetStaticMesh());
		S->SetMaterial(0, Bright);
		JustForLooks(S);
		S->SetUsingAbsoluteLocation(true);
		S->SetUsingAbsoluteRotation(true);
		S->SetUsingAbsoluteScale(true);
		S->RegisterComponent();
		S->AttachToComponent(RootComponent, FAttachmentTransformRules::KeepWorldTransform);
		S->SetWorldLocation(Where + Away * 6.0);
		S->SetWorldScale3D(FVector(0.05f, 0.018f, 0.018f));
		Sparks.Add(S);
		SparkSpeed.Add((FMath::VRand() + Away).GetSafeNormal() * FMath::FRandRange(250.0, 900.0) * (1.0 + Power));
	}
}

// ======================================================================= the weapon's moving parts
AGRSunlance::AGRSunlance()
{
	RootComponent = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	HeartLight = CreateDefaultSubobject<UPointLightComponent>(TEXT("HeartLight"));
	HeartLight->SetupAttachment(RootComponent);
	HeartLight->SetIntensityUnits(ELightUnits::Candelas);
	HeartLight->SetIntensity(0.f);
	HeartLight->SetAttenuationRadius(140.f);      // just enough to touch your hands and the vines round it
	HeartLight->SetCastShadows(false);
}

UStaticMeshComponent* AGRSunlance::Piece(const TCHAR* Name)
{
	UStaticMeshComponent* C = NewObject<UStaticMeshComponent>(this);
	C->SetStaticMesh(LoadObject<UStaticMesh>(nullptr, *FString::Printf(TEXT("%s%s.%s"), Folder, Name, Name)));
	JustForLooks(C);
	C->RegisterComponent();
	for (int32 i = 0; i < C->GetNumMaterials(); ++i) if (UMaterialInterface* M = C->GetMaterial(i)) { UMaterialInstanceDynamic* D = UMaterialInstanceDynamic::Create(M, this); C->SetMaterial(i, D); Glows.Add(D); }
	return C;
}

bool AGRSunlance::SunReaches(const FVector& Place) const
{
	TActorIterator<ADirectionalLight> Sky(GetWorld());
	if (!Sky) return true;
	const FVector ToSun = -Sky->GetActorForwardVector();
	if (ToSun.Z < 0.02) return false;      // night
	FHitResult Hit;
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRSun), false, this);
	return !GetWorld()->LineTraceSingleByChannel(Hit, Place + ToSun * 120.0, Place + ToSun * 30000.0, ECC_Visibility, Q);
}

void AGRSunlance::Update(AGrappleRig* Rig, UStaticMeshComponent* Gun, bool bFireHeld, float Dt)
{
	if (!Rig) return;
	// ---- 1. Filling up. It goes on filling while it's put away, a bit like a phone on a windowsill. ----
	const double Flying = Rig->GetVelocity().Size();
	SunCheck -= Dt;
	if (SunCheck <= 0.f) { SunCheck = 0.3f; Sun = SunReaches(Rig->GetEyes() ? Rig->GetEyes()->GetComponentLocation() : Rig->GetActorLocation()) ? 1.f : 0.f; }
	const float Wind = FMath::Clamp(static_cast<float>(Flying / 3000.0), 0.f, 1.5f);
	if (Hold <= GatherAfter) Charge = FMath::Min(1.f, Charge + (FillTrickle + FillSun * Sun + FillWind * Wind) * Dt);
	Wait = FMath::Max(0.f, Wait - Dt);
	Kick = FMath::FInterpTo(Kick, 0.f, Dt, 9.f);

	const bool bOut = Gun && Gun->IsVisible() && !Gun->bHiddenInGame;
	// ---- 2. Put the parts on, the first time it's in your hands ----
	if (bOut && Dressed.Get() != Gun)
	{
		Dressed = Gun;
		Glows.Reset();
		for (int32 i = 0; i < 2; ++i) { if (Jaws[i]) Jaws[i]->DestroyComponent(); Jaws[i] = Piece(TEXT("SM_Sunlance_Jaw")); Jaws[i]->AttachToComponent(Gun, FAttachmentTransformRules::KeepRelativeTransform); }
		if (!Ball)
		{
			Ball = NewObject<UStaticMeshComponent>(this);
			Ball->SetStaticMesh(LoadObject<UStaticMesh>(nullptr, TEXT("/Engine/BasicShapes/Sphere.Sphere")));
			JustForLooks(Ball);
			Ball->RegisterComponent();
			Ball->SetMaterial(0, Surface(TEXT("M_SunHalo")));
		}
		Ball->AttachToComponent(Gun, FAttachmentTransformRules::KeepRelativeTransform, TEXT("Muzzle"));
		HeartLight->AttachToComponent(Gun, FAttachmentTransformRules::SnapToTargetNotIncludingScale, TEXT("Heart"));
		HeartLight->SetLightColor(LightColour);
		for (int32 i = 0; i < Gun->GetNumMaterials(); ++i) if (UMaterialInterface* M = Gun->GetMaterial(i)) { UMaterialInstanceDynamic* D = UMaterialInstanceDynamic::Create(M, this); Gun->SetMaterial(i, D); Glows.Add(D); }
		Open = 0.f;
	}
	for (UStaticMeshComponent* C : { Jaws[0].Get(), Jaws[1].Get(), Ball.Get() }) if (C) C->SetVisibility(bOut);
	HeartLight->SetVisibility(bOut);
	if (!bOut)
	{
		// The blades use the same slot in your hand as this weapon's body, so its glowing surfaces have to come off again.
		if (UStaticMeshComponent* Old = Dressed.Get()) { Old->EmptyOverrideMaterials(); Dressed = nullptr; }
		Hold = 0.f; bWasHeld = false; Open = 0.f;
		return;
	}

	// ---- 3. The fire button ----
	if (PretendHold > 0.f) { PretendHold -= Dt; bFireHeld = true; }
	const float OneOrb = 1.f / OrbsWhenFull;
	if (bFireHeld && !bWasHeld && Wait <= 0.f && Charge >= OneOrb)
	{
		Shoot(Rig, Gun, 0.f);      // the moment you press: an orb, so it never feels slow
		Charge -= OneOrb;
		Wait = 1.f / OrbsPerSecond;
	}
	Hold = bFireHeld ? Hold + Dt : Hold;
	const float Most = FMath::Clamp(Charge / (BlastCost * OneOrb), 0.f, 1.f);      // you can't gather more than you have
	const float Gathered = FMath::Min(Most, FMath::Clamp((Hold - GatherAfter) / GatherSeconds, 0.f, 1.f));
	if (!bFireHeld)
	{
		if (bWasHeld && Gathered > 0.15f) { Shoot(Rig, Gun, Gathered); Charge = FMath::Max(0.f, Charge - Gathered * BlastCost * OneOrb); }
		Hold = 0.f;
	}
	bWasHeld = bFireHeld;

	// ---- 4. What you see ----
	const float Now = GetWorld()->GetTimeSeconds();
	const float Gather = bFireHeld ? Gathered : 0.f;
	// The jaws: nearly shut at rest, wide open when a big blast is ready, and a shot kicks them open for a moment.
	Open = FMath::FInterpTo(Open, FMath::Max(0.10f + 0.90f * Gather, Kick), Dt, bFireHeld ? 7.f : 14.f);
	const UStaticMeshSocket* Hinge = Gun->GetStaticMesh() ? Gun->GetStaticMesh()->FindSocket(TEXT("Jaw")) : nullptr;
	const FVector HingeAt = Hinge ? Hinge->RelativeLocation : FVector(42.0, 0.0, 9.83);
	for (int32 i = 0; i < 2; ++i)
	{
		const double Way = i == 0 ? 1.0 : -1.0;                                     // the lower jaw is the upper one, upside down
		const double Shake = FMath::Sin(Now * 70.f + i * 2.1f) * 0.05 * Gather;     // straining to hold it in
		const FVector Place = HingeAt + FVector(1.0 * Open, 0.0, Way * (1.3 * Open + Shake));
		Jaws[i]->SetRelativeTransform(FTransform(FRotator(Way * 7.0 * Open, 0.0, 0.0).Quaternion(), Place, FVector(1.0, 1.0, Way)));
	}
	const float Bright = 0.12f + 0.88f * Charge + 1.5f * Gather + 1.2f * Kick;
	for (UMaterialInstanceDynamic* M : Glows) if (M) M->SetScalarParameterValue(TEXT("Charge"), Bright);
	HeartLight->SetIntensity(0.5f * Bright);
	const float Size = FMath::Max(0.0015f, 0.05f * Charge + 0.30f * Gather + 0.22f * Kick) * (1.f + 0.06f * FMath::Sin(Now * 40.f) * Gather);
	Ball->SetWorldScale3D(FVector(Size));
	if (Gather > 0.f) Rig->Buzz(1, 0.10f + 0.35f * Gather);                              // you feel it filling
}

void AGRSunlance::Shoot(AGrappleRig* Rig, UStaticMeshComponent* Gun, float Power)
{
	const FVector From = Gun->DoesSocketExist(TEXT("Muzzle")) ? Gun->GetSocketLocation(TEXT("Muzzle")) : Gun->GetComponentLocation();
	// What are you looking at? Send the orb there, so it lands where you aim although it starts beside you.
	FVector Target = From + Aim * 10000.0;
	if (!Rig->IsUsingVR() && Rig->GetEyes())
	{
		const FVector Eyes = Rig->GetEyes()->GetComponentLocation();
		FHitResult Hit;
		FCollisionQueryParams Q(SCENE_QUERY_STAT(GRSunAim), false, this);
		Q.AddIgnoredActor(Rig);
		if (const APlayerController* P = Rig->GetPlayerController()) Q.AddIgnoredActor(P->GetPawn());
		Target = GetWorld()->LineTraceSingleByChannel(Hit, Eyes, Eyes + Aim * 15000.0, ECC_Visibility, Q) && Hit.Distance > 250.f ? Hit.ImpactPoint : Eyes + Aim * 10000.0;
	}
	if (AGRSunOrb* Orb = GetWorld()->SpawnActor<AGRSunOrb>(From, (Target - From).Rotation())) Orb->Launch(Rig, Target - From, Power);
	Kick = FMath::Lerp(0.45f, 1.f, Power);
	Rig->Buzz(1, FMath::Lerp(0.45f, 1.f, Power));
	if (!Rig->IsUsingVR()) Rig->AddLookKick(FMath::Lerp(0.15f, 1.1f, Power), 0.f);
}
