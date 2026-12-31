// GRHookPoints.cpp  -  see GRHookPoints.h. Written 31 Dec 2026, NOT compiled and NOT run yet.
#include "GRHookPoints.h"
#include "GrappleRig.h"

#include "Components/StaticMeshComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "Kismet/GameplayStatics.h"

AGRHookPoint::AGRHookPoint()
{
	PrimaryActorTick.bCanEverTick = true;
	Fixed = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Fixed"));
	RootComponent = Fixed;
	Moving = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Moving"));
	Moving->SetupAttachment(Fixed);
	Moving->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // it swings through you, never into you
	Tags.Add(FName(TEXT("GrappleAnchor")));                        // aim assist helps you hit it
}

void AGRHookPoint::BeginPlay()
{
	Super::BeginPlay();
	Rest = Moving->GetRelativeRotation();
	TActorIterator<AGrappleRig> It(GetWorld());
	if (It)
	{
		Rig = *It;
		Rig->AddAnchor(this);
	}
}

void AGRHookPoint::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	const bool bOn = Rig.IsValid() && Rig->IsHookedNear(GetActorLocation(), Reach);
	if (bOn && !bWasOn)
	{
		Since = 0.f;                                                // a hook just landed
		if (LandSound)
		{
			UGameplayStatics::PlaySoundAtLocation(this, LandSound, GetActorLocation());
		}
	}
	bWasOn = bOn;
	if (Since < 12.f)                                               // still moving? (after 12 s nobody could see it)
	{
		Since += DeltaSeconds;
		const float Angle = SwingDegrees * FMath::Exp(-SettleRate * Since) * FMath::Sin(SwingSpeed * Since);
		Moving->SetRelativeRotation(Rest + FRotator(Angle, 0.f, 0.f));
	}
}
