// =====================================================================================
//  GRGasPlants.h  -  the plants that fill your tank (they replace the glowing gas orbs)
// =====================================================================================
//
//  STATUS: written 31 Dec 2026. NOT compiled and NOT run yet.
//
//  WHAT THIS IS
//  Grey: the glowing orbs looked out of place, so gas now comes from things that live here.
//    AGRGasCloud   an orange cloud. FLY THROUGH IT: no stopping, about a fifth of a tank.
//    AGRSighcap    a puffball crossed with a tree frog. It swells for 8 seconds, then sighs
//                  out a cloud onto your swing path. Cut it for one thick burst instead.
//    AGRHangwell   a pitcher plant crossed with a fish's bladder. HOOK IT (or stand by it) and
//                  it empties into your tank in about a second and a half, then hangs grey.
//
//  IT IS SAFE TO LEAVE IN
//  The models and materials are brought in by Scripts/import_gas_plants.py. Until that has been
//  run, AreReady() says no and the spawner keeps using the old canisters (GRGasPod).
//  To go back afterwards: untick bGasPlants on the endless spawner.
//
//  HOW TO READ THIS FILE
//  - "UPROPERTY(EditAnywhere)" = can be changed in the Details panel without code.
//  - Distances are centimetres (100 = 1 metre). The tank holds 100.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRGasPlants.generated.h"

class AGrappleRig;
class UMaterialBillboardComponent;
class UMaterialInstanceDynamic;
class USkeletalMeshComponent;
class USphereComponent;

// ---- The cloud you fly through ----------------------------------------------------------
UCLASS()
class GRAPPLERUNNER_API AGRGasCloud : public AActor
{
	GENERATED_BODY()

public:
	AGRGasCloud();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, Category = "Gas Cloud") float Holds = 20.f;          // gas in the whole cloud
	UPROPERTY(EditAnywhere, Category = "Gas Cloud") float GasPerSecond = 80.f;   // how fast you breathe it in: 20 takes a quarter of a second
	UPROPERTY(EditAnywhere, Category = "Gas Cloud") float Reach = 280.f;         // this close to its middle counts as inside
	UPROPERTY(EditAnywhere, Category = "Gas Cloud") float LifeSeconds = 10.f;    // thins out after this long; 0 = stays until used
	UPROPERTY(EditAnywhere, Category = "Gas Cloud") float TravelSeconds = 1.6f;  // from the plant's lips to its place on the route

	// Sends the cloud from the lips to where runners will pass.
	void Sigh(const FVector& From, const FVector& To);
	void Refresh() { Left = Holds; }   // call after changing Holds

private:
	UPROPERTY(VisibleAnywhere) TObjectPtr<UMaterialBillboardComponent> Puffs;   // soft pictures of gas that always face you
	UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> Look;
	TWeakObjectPtr<AGrappleRig> Rig;
	FVector Start = FVector::ZeroVector, End = FVector::ZeroVector;
	float Age = 0.f;
	float Left = 20.f;        // gas not breathed in yet
	bool bCounted = false;    // each cloud counts once towards the run's total

	virtual void BeginPlay() override;
};

// ---- The plant that sighs ---------------------------------------------------------------
UCLASS()
class GRAPPLERUNNER_API AGRSighcap : public AActor
{
	GENERATED_BODY()

public:
	AGRSighcap();
	virtual void Tick(float DeltaSeconds) override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;

	UPROPERTY(EditAnywhere, Category = "Sighcap") float SwellSeconds = 8.f;   // empty to tight
	UPROPERTY(EditAnywhere, Category = "Sighcap") float SighSeconds = 1.6f;   // tight to empty, lips open
	UPROPERTY(EditAnywhere, Category = "Sighcap") float CutGas = 40.f;        // gas for cutting a full one (a half-full one gives half)
	UPROPERTY(EditAnywhere, Category = "Sighcap") float CutRadius = 85.f;     // how close the blade must pass
	UPROPERTY(EditAnywhere, Category = "Sighcap") int32 SeedsWhenCut = 3;     // driftseeds that fly out

	FVector CloudGoesTo = FVector::ZeroVector;   // set by the spawner: a point on the swing path

	// The arsenal asks this for every swing: did the blade (Base to Tip) cut any Sighcap?
	static bool SliceAny(UWorld* World, const FVector& Base, const FVector& Tip, AGrappleRig* Slicer);

private:
	UPROPERTY(VisibleAnywhere) TObjectPtr<USkeletalMeshComponent> Plant;
	UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> Skin;
	TArray<TWeakObjectPtr<AGRGasCloud>> Clouds;
	float Full = 0.f;         // 0 = empty and wrinkled, 1 = tight
	bool bSighing = false;

	virtual void BeginPlay() override;
	void LetGo(float Amount);
	FVector Lips() const;
};

// ---- The plant you stop at ----------------------------------------------------------------
UCLASS()
class GRAPPLERUNNER_API AGRHangwell : public AActor
{
	GENERATED_BODY()

public:
	AGRHangwell();
	virtual void Tick(float DeltaSeconds) override;

	UPROPERTY(EditAnywhere, Category = "Hangwell") float Holds = 160.f;          // enough for one or two runners
	UPROPERTY(EditAnywhere, Category = "Hangwell") float GasPerSecond = 66.f;    // a whole tank in a second and a half
	UPROPERTY(EditAnywhere, Category = "Hangwell") float Reach = 260.f;          // standing or hanging this close also works
	UPROPERTY(EditAnywhere, Category = "Hangwell") float HookReach = 160.f;      // a hook within this distance of its ring counts as "hooked on"
	UPROPERTY(EditAnywhere, Category = "Hangwell") float RefillSeconds = 45.f;   // empty to full again; 0 = never

private:
	UPROPERTY(VisibleAnywhere) TObjectPtr<USphereComponent> Ring;   // the part a hook can bite
	UPROPERTY(VisibleAnywhere) TObjectPtr<USkeletalMeshComponent> Plant;
	UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> Skin;
	TWeakObjectPtr<AGrappleRig> Rig;
	float Left = 160.f;
	bool bCounted = false;

	virtual void BeginPlay() override;
};

// Have the models been imported? (Looked up once, then remembered.)
namespace GRGasPlants
{
	GRAPPLERUNNER_API bool AreReady();
}
