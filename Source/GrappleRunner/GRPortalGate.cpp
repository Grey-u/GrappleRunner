// =====================================================================================
//  GRPortalGate.cpp  -  the portal takes you somewhere. See GRPortalGate.h for the idea.
// =====================================================================================
#include "GRPortalGate.h"

#include "Camera/PlayerCameraManager.h"        // where the player's head is, and the fade
#include "Components/StaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "Engine/StaticMeshActor.h"
#include "Engine/World.h"
#include "EngineUtils.h"                       // TActorIterator: go through every actor of one type
#include "GrappleRig.h"                        // the grapple gear
#include "Kismet/GameplayStatics.h"            // OpenLevel
#include "Materials/MaterialInterface.h"

// Find the glowing disc. We look for its material, so the portal can be moved or resized in the editor
// and this still works.
void UGRPortalGate::OnWorldBeginPlay(UWorld& World)
{
	Super::OnWorldBeginPlay(World);
	for (TActorIterator<AStaticMeshActor> It(&World); It && !bFound; ++It)
	{
		const UStaticMeshComponent* Disc = It->GetStaticMeshComponent();
		const UMaterialInterface* Paint = Disc ? Disc->GetMaterial(0) : nullptr;
		if (!Paint || !Paint->GetName().Contains(TEXT("PortalLight"))) continue;
		bFound = true;
		Middle = Disc->Bounds.Origin;
		Facing = Disc->GetUpVector();                                        // a flat plane's "up" is the way it faces
		Radius = static_cast<float>(Disc->Bounds.BoxExtent.GetMax());
		UE_LOG(LogTemp, Display, TEXT("PORTAL found at (%.0f, %.0f, %.0f) m, %.0f m across, leads to %s"), Middle.X / 100, Middle.Y / 100, Middle.Z / 100, Radius / 50, *NextLevel.ToString());
	}
	// You have to be able to fly THROUGH it. The disc was solid, so you slid off it like a window (1 Jan). The same goes for
	// any other upright sheet of light or mist near it: flat as paper, more than 2 m wide, and not lying down like a floor.
	for (TActorIterator<AStaticMeshActor> It(&World); It && bFound; ++It)
	{
		UStaticMeshComponent* Sheet = It->GetStaticMeshComponent();
		if (!Sheet || !Sheet->GetStaticMesh() || FVector::Dist(Sheet->Bounds.Origin, Middle) > Radius * 2.0) continue;
		const FVector Half = Sheet->GetStaticMesh()->GetBounds().BoxExtent * Sheet->GetComponentScale().GetAbs();
		if (Half.GetMin() < 1.0 && Half.GetMax() > 100.0 && FMath::Abs(Sheet->GetUpVector().Z) < 0.7) Sheet->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	}
	// The load-in area was built without the grapple gear in it, so you could only stand there. If this level has a
	// portal but no gear, add it: the same hooks, harness and blades as in the run.
	if (bFound && !TActorIterator<AGrappleRig>(&World))
	{
		if (AGrappleRig* Rig = World.SpawnActorDeferred<AGrappleRig>(AGrappleRig::StaticClass(), FTransform::Identity))
		{
			Rig->bKeepLevelLook = true;      // just the gear: this level already looks the way it should
			Rig->FinishSpawning(FTransform::Identity);
		}
		UE_LOG(LogTemp, Display, TEXT("PORTAL level had no grapple gear: added it"));
	}
}

void UGRPortalGate::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!bFound) return;
	UWorld* World = GetWorld();
	APlayerCameraManager* Head = World ? UGameplayStatics::GetPlayerCameraManager(World, 0) : nullptr;
	if (!Head) return;

	if (bLeaving)                                                            // already through: wait for the fade, then go
	{
		LeaveIn -= DeltaSeconds;
		if (LeaveIn <= 0.f)
		{
			bFound = false;                                                  // once is enough
			UGameplayStatics::OpenLevel(World, NextLevel, true, NextOptions);
		}
		return;
	}

	const FVector Now = Head->GetCameraLocation();
	if (bHaveLast && FVector::DistSquared(Now, Last) < FMath::Square(1500.0))    // (a jump of more than 15 m is a respawn, not a step)
	{
		// Which side of the disc was your head on, and which side is it on now? If that changed, you crossed
		// its plane. Then: was the crossing point inside the circle, or did you walk round the outside?
		const double Before = FVector::DotProduct(Last - Middle, Facing), After = FVector::DotProduct(Now - Middle, Facing);
		if (Before * After < 0.0)
		{
			const FVector Cross = FMath::Lerp(Last, Now, Before / (Before - After));
			if (FVector::Dist(Cross, Middle) < Radius)
			{
				UE_LOG(LogTemp, Display, TEXT("PORTAL entered"));
				bLeaving = true;
				LeaveIn = 0.8f;
				Head->StartCameraFade(0.f, 1.f, 0.7f, FLinearColor(0.75f, 0.95f, 1.f), false, true);   // to pale blue, and hold it. Gentle in VR: nothing moves
			}
		}
	}
	Last = Now;
	bHaveLast = true;
}
