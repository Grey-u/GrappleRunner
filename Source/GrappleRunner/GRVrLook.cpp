// =====================================================================================
//  GRVrLook.cpp  -  cheaper graphics for the headset (31 Dec 2026). See GRVrLook.h for what and why.
// =====================================================================================
//  Each line in the list below is one of Unreal's own graphics settings and the value VR gets. They were chosen
//  by switching things off one at a time and measuring (Scripts/perf_test.py and Scripts/perf_vr_steps.py).
//  To change the look in VR, change a number here and rebuild.
// =====================================================================================
#include "GRVrLook.h"

#include "Engine/Engine.h"
#include "Engine/World.h"
#include "EngineUtils.h"               // TActorIterator: go through every actor of one type
#include "GrappleRig.h"
#include "HAL/IConsoleManager.h"       // Unreal's settings, by name
#include "TimerManager.h"              // "do this in 20 seconds"

namespace GRVrLook
{
	struct FChange { const TCHAR* Name; const TCHAR* Value; };
	static const FChange Changes[] =
	{
		{ TEXT("r.DynamicGlobalIlluminationMethod"), TEXT("0") },   // Lumen: light bouncing between surfaces. The biggest cost
		{ TEXT("r.ReflectionMethod"),                TEXT("0") },   // Lumen's reflections
		{ TEXT("r.Shadow.Virtual.Enable"),           TEXT("0") },   // very fine shadows -> ordinary ones
		{ TEXT("r.Shadow.CSM.MaxCascades"),          TEXT("3") },   // ordinary shadows: 3 rings of detail around you
		{ TEXT("r.Shadow.MaxCSMResolution"),         TEXT("2048") },
		{ TEXT("r.VolumetricFog"),                   TEXT("0") },   // light beams in the fog (the fog itself stays)
		{ TEXT("r.AntiAliasingMethod"),              TEXT("2") },   // smoothing jagged edges: the simpler kind
		{ TEXT("r.SSR.Quality"),                     TEXT("0") },
		{ TEXT("r.DepthOfFieldQuality"),             TEXT("0") },   // blurry backgrounds: wrong in VR anyway, your eyes do that
		{ TEXT("r.MotionBlurQuality"),               TEXT("0") },   // smeared movement: makes people feel sick in VR
		{ TEXT("r.BloomQuality"),                    TEXT("2") },   // glow round bright things: simpler
		{ TEXT("r.LensFlareQuality"),                TEXT("0") },
		{ TEXT("r.SceneColorFringeQuality"),         TEXT("0") },
		{ TEXT("r.AmbientOcclusionLevels"),          TEXT("1") },   // soft dark corners: cheapest kind
		{ TEXT("r.DistanceFieldAO"),                 TEXT("0") },   // soft shading under things. It rebuilt a 3D map of the world every frame: 4 to 5 ms!
		{ TEXT("r.DistanceFieldShadowing"),          TEXT("0") },
		{ TEXT("r.Shadow.DistanceScale"),            TEXT("0.6") }, // shadows stop a bit nearer
		{ TEXT("r.Nanite.MaxPixelsPerEdge"),         TEXT("2") },   // rocks: slightly bigger triangles in the distance
		{ TEXT("foliage.LODDistanceScale"),          TEXT("0.7") }, // plants swap to their simpler shapes a bit sooner
		{ TEXT("r.VolumetricCloud.ViewRaySampleMaxCount"), TEXT("256") },   // clouds: fewer steps through each one (128 is faster but speckles at the edges)
		{ TEXT("r.SkylightIntensityMultiplier"),     TEXT("0.45") }, // free: without Lumen the shadows get too bright and flat, so dim the light that fills them
		{ TEXT("r.ScreenPercentage"),                TEXT("75") },  // draw at 75 percent size, then enlarge. If VR is blurry raise this first; if it's slow lower it
	};
	static TArray<FString> Before;     // what each setting was, so we can put it back
	static bool bNow = false;

	bool IsOn() { return bNow; }

	void Set(bool bOn)
	{
		if (bOn == bNow) return;
		IConsoleManager& Settings = IConsoleManager::Get();
		if (bOn) Before.Reset();
		int32 k = 0;
		for (const FChange& C : Changes)
		{
			IConsoleVariable* V = Settings.FindConsoleVariable(C.Name);
			if (bOn) Before.Add(V ? V->GetString() : FString());
			if (V) V->Set(bOn ? C.Value : *Before[k], ECVF_SetByConsole);
			else UE_LOG(LogTemp, Warning, TEXT("GRVrLook: this Unreal has no setting called %s"), C.Name);
			++k;
		}
		bNow = bOn;
		UE_LOG(LogTemp, Display, TEXT("GRVrLook: %s"), bOn ? TEXT("cheap look for VR is ON") : TEXT("full look is back"));
	}
}

static FAutoConsoleCommand GRVrLookCmd(TEXT("gr.VrLook"), TEXT("gr.VrLook 1: the cheaper look used in the headset. 0: the full look"),
	FConsoleCommandWithArgsDelegate::CreateLambda([](const TArray<FString>& A) { GRVrLook::Set(A.Num() == 0 || FCString::Atoi(*A[0]) != 0); }));

// gr.VrTest [1 or 0]: speed test. Cheap look on (1) or off (0), the autopilot flies, and Unreal's recorder runs from 20 seconds
// in for 1500 frames, noting how long the graphics card spends on each step. Then the game closes itself.
// Used by Scripts/VR_Speed_Test.bat, which also makes the game draw for two eyes without a headset.
static FAutoConsoleCommandWithWorldAndArgs GRVrTestCmd(TEXT("gr.VrTest"), TEXT("gr.VrTest 1: two-eyed speed test with the cheap look, then quit"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& A, UWorld* World)
	{
		if (!World || !World->IsGameWorld()) return;
		GRVrLook::Set(A.Num() == 0 || FCString::Atoi(*A[0]) != 0);
		FTimerHandle Go, Rec, Bye;
		World->GetTimerManager().SetTimer(Go, FTimerDelegate::CreateLambda([World]()
		{
			if (GEngine) GEngine->Exec(World, TEXT("r.GPUCsvStatsEnabled 1"));
			for (TActorIterator<AGrappleRig> It(World); It; ++It) It->SetAutoPilot(true);
		}), 5.f, false);
		World->GetTimerManager().SetTimer(Rec, FTimerDelegate::CreateLambda([World]() { if (GEngine) GEngine->Exec(World, TEXT("csvprofile frames=1500")); }), 20.f, false);
		World->GetTimerManager().SetTimer(Bye, FTimerDelegate::CreateLambda([World]() { if (GEngine) GEngine->Exec(World, TEXT("quit")); }), 70.f, false);
	}));
