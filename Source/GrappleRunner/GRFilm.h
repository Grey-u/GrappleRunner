// =====================================================================================
//  GRFilm.h  -  a film camera for the REAL running game
// =====================================================================================
//  WHAT THIS IS
//    Press Play, open the console (`) and type:   gr.Film Hub 20
//    It films 20 seconds, one picture per frame, into Saved/Film/Hub/. The game runs in slow
//    motion while it films, so nothing is skipped, and the pictures join into a smooth video.
//  WHERE THE CAMERA GOES
//    If the level has camera points tagged GRFilm_Hub_00, GRFilm_Hub_01 ... the camera flies
//    smoothly through them. If there are none, it films what the player sees.
//  gr.Auto 1   lets an autopilot swing for you (see AGrappleRig::AutoPilot).
// =====================================================================================
#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "GRFilm.generated.h"

UCLASS(NotPlaceable)
class GRAPPLERUNNER_API AGRFilm : public AActor
{
	GENERATED_BODY()
public:
	AGRFilm();
	void Begin(const FString& InName, float Seconds, int32 InFps, float WarmUp);
	virtual void Tick(float DeltaSeconds) override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;
private:
	void Stop();
	UPROPERTY() TObjectPtr<class ACameraActor> Cam;
	TArray<FTransform> Points;      // where the camera flies through
	FString Name;
	int32 Frame = 0, Frames = 0, Fps = 30, Warm = 0;
	bool bRolling = false;
};
