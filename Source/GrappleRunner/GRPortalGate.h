// =====================================================================================
//  GRPortalGate.h  -  walk through the great portal and it takes you into the run (1 Jan 2027)
// =====================================================================================
//  WHAT THIS IS
//  A "world subsystem": one of these is made by Unreal for every level, by itself. Nobody has to place it.
//  When a level starts it looks for the portal's glowing disc (anything using the material M_GR_PortalLight).
//  No disc in this level? Then it does nothing. If there is one, it watches your head, and the moment you pass
//  through the disc the screen fades to pale blue and the next level opens.
//
//  For now the portal leads to the endless run. When floor 1 of the tower exists, change NextLevel below.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "Subsystems/WorldSubsystem.h"
#include "GRPortalGate.generated.h"

UCLASS()
class GRAPPLERUNNER_API UGRPortalGate : public UTickableWorldSubsystem
{
	GENERATED_BODY()

public:
	virtual void OnWorldBeginPlay(UWorld& World) override;      // the level has started: look for the disc
	virtual void Tick(float DeltaSeconds) override;             // every frame: has the player gone through it?
	virtual TStatId GetStatId() const override { RETURN_QUICK_DECLARE_CYCLE_STAT(UGRPortalGate, STATGROUP_Tickables); }
	virtual bool DoesSupportWorldType(const EWorldType::Type Type) const override { return Type == EWorldType::Game || Type == EWorldType::PIE; }

	FName NextLevel = TEXT("L_EndlessRun");                     // where the portal goes
	FString NextOptions = TEXT("mode=endless?partner=0");       // the same settings the menu's Endless Runner uses

	bool HasGate() const { return bFound; }
	FVector GetMiddle() const { return Middle; }
	FVector GetFacing() const { return Facing; }

private:
	bool bFound = false, bHaveLast = false, bLeaving = false;
	FVector Middle = FVector::ZeroVector;     // the centre of the disc
	FVector Facing = FVector::ForwardVector;  // which way the disc faces
	float Radius = 0.f;                       // how big it is, cm
	FVector Last = FVector::ZeroVector;       // where your head was last frame
	float LeaveIn = 0.f;                      // seconds until the next level opens (time for the fade)
};
