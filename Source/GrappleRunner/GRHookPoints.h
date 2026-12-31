// =====================================================================================
//  GRHookPoints.h  -  hook points that earlier runners left behind: the mooring ring and the bell
// =====================================================================================
//  STATUS: written 31 Dec 2026. NOT compiled and NOT run yet. No light Unreal models of them exist yet either.
//
//  One class does both. It is a hook point with a part that swings: when your hook lands, the ring
//  knocks about, or the bell swings and rings. The swing is the same sum as in the Blender files:
//  a wave (sine) multiplied by something that shrinks (exp), which is how every hanging thing settles.
//
//  Blueprint child of this = pick the Fixed mesh, the Moving mesh, where it hangs from, and a sound.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRHookPoints.generated.h"

class AGrappleRig;
class USoundBase;
class UStaticMeshComponent;

UCLASS()
class GRAPPLERUNNER_API AGRHookPoint : public AActor
{
	GENERATED_BODY()

public:
	AGRHookPoint();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Hook point") TObjectPtr<UStaticMeshComponent> Fixed;    // the plate, or the beam. The hook hits this
	UPROPERTY(VisibleAnywhere, BlueprintReadOnly, Category = "Hook point") TObjectPtr<UStaticMeshComponent> Moving;   // the ring, or the bell. Its own zero point must be where it hangs from
	UPROPERTY(EditAnywhere, Category = "Hook point") float Reach = 160.f;          // a hook this close to it counts as "on it", cm
	UPROPERTY(EditAnywhere, Category = "Hook point") float SwingDegrees = 15.f;    // the first, biggest swing
	UPROPERTY(EditAnywhere, Category = "Hook point") float SwingSpeed = 5.2f;      // bigger = quicker back and forth (a small ring is quicker than a heavy bell)
	UPROPERTY(EditAnywhere, Category = "Hook point") float SettleRate = 0.55f;     // bigger = goes quiet sooner
	UPROPERTY(EditAnywhere, Category = "Hook point") TObjectPtr<USoundBase> LandSound;   // clank or bell note, played once as the hook lands

private:
	TWeakObjectPtr<AGrappleRig> Rig;
	bool bWasOn = false;
	float Since = 1000.f;        // seconds since the last hook landed (a big number = long settled)
	FRotator Rest = FRotator::ZeroRotator;
	virtual void BeginPlay() override;
};
