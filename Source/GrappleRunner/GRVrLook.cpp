// =====================================================================================
//  GRVrLook.cpp  -  cheaper graphics for the headset (31 Dec 2026). See GRVrLook.h for what and why.
// =====================================================================================
//  Each line in the list below is one of Unreal's own graphics settings and the value VR gets. They were chosen
//  by switching things off one at a time and measuring (Scripts/perf_test.py and Scripts/perf_vr_steps.py).
//  To change the look in VR, change a number here and rebuild.
// =====================================================================================
#include "GRVrLook.h"
#include "UnrealClient.h"   // taking pictures

#include "Engine/Engine.h"
#include "Engine/World.h"
#include "EngineUtils.h"               // TActorIterator: go through every actor of one type
#include "GrappleRig.h"
#include "HAL/IConsoleManager.h"       // Unreal's settings, by name
#include "Camera/PlayerCameraManager.h"
#include "Containers/Ticker.h"         // "do this in 20 seconds"
#include "Engine/GameViewportClient.h"
#include "GRPortalGate.h"
#include "HAL/PlatformMemory.h"
#include "Kismet/GameplayStatics.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "UObject/UObjectIterator.h"   // go through everything that is loaded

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

// =====================================================================================
//  SELF-TESTS: the game plays itself, writes down how it went, and closes. Used by Scripts/Night_Run.bat.
//    gr.VrTest 1        cheap look (0 = full look), 1500 frames measured. The autopilot flies, or stands still in the load-in area
//    gr.Soak 20         plays for 20 minutes and logs speed, memory and distance every 30 seconds
//    gr.PortalTest      stands you in front of the portal and walks you through it
// =====================================================================================
namespace GRSelfTest
{
	// Do something after a number of seconds. Unlike a normal timer this keeps going when a new level opens.
	static void After(float Seconds, TFunction<void()> What)
	{
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([What](float) { What(); return false; }), Seconds);
	}
	static UWorld* Level() { return GEngine && GEngine->GameViewport ? GEngine->GameViewport->GetWorld() : nullptr; }
	static void Say(const TCHAR* Command) { if (UWorld* W = Level()) GEngine->Exec(W, Command); }
	static bool bClumsy = false;      // who plays the long test: the autopilot, or the clumsy pretend player (aims badly, lets go at random)
	static void Fly() { if (UWorld* W = Level()) for (TActorIterator<AGrappleRig> It(W); It; ++It) { if (bClumsy) It->SetTestPlayer(); else It->SetAutoPilot(true); } }

	// Write down everything from Content that is loaded right now (for the standalone game's list, GRCookList.h).
	static void NoteLoaded()
	{
		TSet<FString> Names;
		for (TObjectIterator<UObject> It; It; ++It)
		{
			if (It->IsAsset() && It->GetPathName().StartsWith(TEXT("/Game/")) && !It->GetPathName().Contains(TEXT("/Maps/"))) Names.Add(It->GetPathName());
		}
		FString Old;
		const FString File = FPaths::ProjectSavedDir() / TEXT("Tests/loaded.txt");
		FFileHelper::LoadFileToString(Old, *File);
		TArray<FString> Lines;
		Old.ParseIntoArrayLines(Lines);
		Names.Append(Lines);
		FFileHelper::SaveStringToFile(FString::Join(Names.Array(), TEXT("\n")), *File);
		UE_LOG(LogTemp, Display, TEXT("SELFTEST %d loaded things noted"), Names.Num());
	}
	static void Finish() { UE_LOG(LogTemp, Display, TEXT("SELFTEST finished")); Say(TEXT("quit")); }

	static double SoakEnd = 0.0;
	static int32 SoakFrames = 0;
	static float SoakTime = 0.f, SoakWorst = 0.f;
}

static FAutoConsoleCommand GRVrTestCmd(TEXT("gr.VrTest"), TEXT("gr.VrTest 1: two-eyed speed test with the cheap look, then quit"),
	FConsoleCommandWithArgsDelegate::CreateLambda([](const TArray<FString>& A)
	{
		using namespace GRSelfTest;
		GRVrLook::Set(A.Num() == 0 || FCString::Atoi(*A[0]) != 0);
		After(5.f, []() { Say(TEXT("r.GPUCsvStatsEnabled 1")); if (Level() && !Level()->GetMapName().Contains(TEXT("Hub"))) Fly(); });
		After(20.f, []() { Say(TEXT("csvprofile frames=1500")); });
		After(50.f, []() { FScreenshotRequest::RequestScreenshot(false); });       // a picture after the measuring is done, so somebody can check how it looks
		After(68.f, []() { NoteLoaded(); });
		After(72.f, []() { Finish(); });
	}));

static FAutoConsoleCommand GRSoakCmd(TEXT("gr.Soak"), TEXT("gr.Soak 20: play by itself for 20 minutes, writing down how it goes, then quit. gr.Soak 20 2: the same with the clumsy pretend player"),
	FConsoleCommandWithArgsDelegate::CreateLambda([](const TArray<FString>& A)
	{
		using namespace GRSelfTest;
		SoakEnd = FPlatformTime::Seconds() + 60.0 * (A.Num() ? FCString::Atof(*A[0]) : 20.0);
		bClumsy = A.Num() > 1 && A[1] == TEXT("2");
		After(6.f, []() { Fly(); });
		// Every frame: add up the time. Every 30 seconds: write a line, and wake the autopilot if the level restarted.
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([](float Dt)
		{
			++SoakFrames; SoakTime += Dt; SoakWorst = FMath::Max(SoakWorst, Dt);
			if (SoakTime >= 30.f)
			{
				float X = 0.f; int32 Falls = 0, Actors = 0, Rescues = 0;
				if (UWorld* W = Level())
				{
					Actors = W->GetActorCount();
					for (TActorIterator<AGrappleRig> It(W); It; ++It) { Falls = It->GetFalls(); Rescues = It->GetRescues(); }
					if (const APlayerCameraManager* Head = UGameplayStatics::GetPlayerCameraManager(W, 0)) X = static_cast<float>(Head->GetCameraLocation().X / 100.0);
				}
				UE_LOG(LogTemp, Display, TEXT("SOAK %.1f ms a frame, worst %.0f ms, memory %.0f MB, actors %d, distance %.0f m, falls %d, rescues %d"), 1000.f * SoakTime / SoakFrames, 1000.f * SoakWorst,
					FPlatformMemory::GetStats().UsedPhysical / 1048576.0, Actors, X, Falls, Rescues);
				SoakFrames = 0; SoakTime = 0.f; SoakWorst = 0.f;
				if (FPlatformTime::Seconds() > SoakEnd) { Finish(); return false; }
			}
			return true;
		}));
	}));

static FAutoConsoleCommand GRPortalTestCmd(TEXT("gr.PortalTest"), TEXT("gr.PortalTest: walks you through the portal"),
	FConsoleCommandDelegate::CreateLambda([]()
	{
		using namespace GRSelfTest;
		After(6.f, []() { FScreenshotRequest::RequestScreenshot(false); });        // pictures: the load-in area, and the run on the other side
		After(22.f, []() { FScreenshotRequest::RequestScreenshot(false); });
		After(8.f, []()
		{
			UWorld* W = Level();
			UGRPortalGate* Gate = W ? W->GetSubsystem<UGRPortalGate>() : nullptr;
			if (!Gate || !Gate->HasGate()) { UE_LOG(LogTemp, Display, TEXT("PORTAL TEST: no portal in this level")); return; }
			const FVector Side = Gate->GetFacing() * (Gate->GetFacing().X > 0 ? -1.0 : 1.0);      // the side the arrival points are on
			int32 Rigs = 0;
			for (TActorIterator<AGrappleRig> It(W); It; ++It, ++Rigs) It->PutBodyAt(Gate->GetMiddle() + Side * 700.0, -Side * 900.0);
			UE_LOG(LogTemp, Display, TEXT("PORTAL TEST: thrown at the portal, %d rig(s)"), Rigs);
		});
		After(14.f, []() { UE_LOG(LogTemp, Display, TEXT("PORTAL TEST: now in %s"), Level() ? *Level()->GetMapName() : TEXT("nothing")); });
		After(30.f, []() { NoteLoaded(); });
		After(34.f, []() { Finish(); });
	}));
