// =====================================================================================
//  GRCookList.h  -  a list of things the standalone game must include (1 Jan 2027)
// =====================================================================================
//  WHY: when Unreal makes a standalone game it only packs what the levels point at. Our code loads many models and
//  sounds by NAME while playing, and Unreal can't see that, so they would be missing. This is just a list that points
//  at them, so they get packed. Scripts/make_cook_list.py fills it in from what the game really loaded during a test.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "Engine/DataAsset.h"
#include "GRCookList.generated.h"

UCLASS(BlueprintType)
class GRAPPLERUNNER_API UGRCookList : public UDataAsset
{
	GENERATED_BODY()
public:
	UPROPERTY(EditAnywhere, BlueprintReadWrite, Category = "Standalone game") TArray<TObjectPtr<UObject>> Things;
};
