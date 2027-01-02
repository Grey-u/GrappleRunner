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
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "GameFramework/PlayerController.h"
#include "GRArsenal.h"
#include "GRRushers.h"
#include "GRChaser.h"
#include "Engine/StaticMesh.h"
#include "Components/InstancedStaticMeshComponent.h"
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

	// Lists everything squashed to nothing. Unreal can't work with such an object and writes an error about it in every single frame.
	static void NameSquashed()
	{
		TMap<FString, int32> Found;
		auto Flat = [](const FVector& S) { return S.GetAbsMin() < 0.0005; };
		for (TObjectIterator<UStaticMeshComponent> It; It; ++It)
		{
			if (!It->IsRegistered() || It->GetWorld() != Level()) continue;
			const FString Name = FString::Printf(TEXT("%s / %s / %s%s"), *GetNameSafe(It->GetOwner() ? It->GetOwner()->GetClass() : nullptr), *It->GetName(), *GetNameSafe(It->GetStaticMesh()), It->bHiddenInGame ? TEXT(" (hidden)") : TEXT(""));
			if (Flat(It->GetComponentScale())) ++Found.FindOrAdd(Name + TEXT(" scale ") + It->GetComponentScale().ToString());
			if (const UInstancedStaticMeshComponent* Many = Cast<UInstancedStaticMeshComponent>(*It))
			{
				for (int32 k = 0; k < Many->GetInstanceCount(); ++k)
				{
					FTransform T;
					if (Many->GetInstanceTransform(k, T, true) && Flat(T.GetScale3D())) ++Found.FindOrAdd(Name + TEXT(" copies"));
				}
			}
			if (It->GetStaticMesh() && It->GetStaticMesh()->GetBounds().BoxExtent.GetMax() < 0.001) ++Found.FindOrAdd(Name + TEXT(" empty model"));
		}
		for (const auto& F : Found) UE_LOG(LogTemp, Display, TEXT("SQUASHED %d x %s"), F.Value, *F.Key);
		UE_LOG(LogTemp, Display, TEXT("SQUASHED list done, %d kinds"), Found.Num());
	}

	static bool GOutside = false;                       // is the outside camera on (gr.BodyShots)
	static FVector GOutsideAt = FVector::ZeroVector;    // where it floats, seen from you: ahead, right, up (cm)
	static TWeakObjectPtr<ACameraActor> GOutsideCam;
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
		if (A.Num() > 1 && A[1] == TEXT("2"))      // "gr.VrTest 1 2": with the dragon beside you nearly all the time, the heaviest moment in the game
		{
			FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([T = 0.f](float Dt) mutable
			{
				T += Dt;
				if (UWorld* W = Level(); W && T > 9.f) for (TActorIterator<AGRChaser> It(W); It; ++It)
				{
					It->bTestSafe = true;
					if (!It->IsAsked() && (It->GetState() == EGRChase::Waiting || It->GetState() == EGRChase::Hunting)) It->TestAttack(FMath::RandRange(0, AGRChaser::CountAttacks() - 1));
				}
				return true;
			}));
		}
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
			if (UWorld* W = Level()) for (TActorIterator<AGRChaser> It(W); It; ++It) It->bTestSafe = true;      // the autopilot can't fight, so the dragon always loses here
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
				if (UWorld* W = Level()) for (TActorIterator<AGRChaser> It(W); It; ++It) UE_LOG(LogTemp, Display, TEXT("SOAK dragon %.0f m behind, beaten %d, nearest ever %.0f cm"), It->GetGap() / 100.f, It->Beaten, It->NearestEver);
				UE_LOG(LogTemp, Display, TEXT("SOAK swing (%s): %d hooks, whirled %d, held against cave rock %d, hung under a ledge %d"), AGrappleRig::bOldFeel ? TEXT("OLD") : TEXT("weight"),
					AGrappleRig::Swings, AGrappleRig::Whirls, AGrappleRig::CaveHangs, AGrappleRig::LedgeHangs);
				SoakFrames = 0; SoakTime = 0.f; SoakWorst = 0.f;
				if (FPlatformTime::Seconds() > SoakEnd) { Finish(); return false; }
			}
			return true;
		}));
	}));

// Photographs the player's body: standing, looking down, slashing, flying, and from outside. Pictures go to Saved/Screenshots.
static FAutoConsoleCommand GRBodyShotsCmd(TEXT("gr.BodyShots"), TEXT("gr.BodyShots: photographs the player's body, then quits"),
	FConsoleCommandDelegate::CreateLambda([]()
	{
		using namespace GRSelfTest;
		AGRChaser::bAsleep = true;      // no dragon in these pictures
		auto Look = [](float Pitch) { return [Pitch]() { if (UWorld* W = Level()) for (TActorIterator<AGrappleRig> It(W); It; ++It) { It->SetLook(0.f, Pitch); It->LookExtra = Pitch; } }; };
		// Saving a picture makes one very slow frame, so the next head turn and the next photo can land in the same frame, before the arms have followed.
		// That gave photos of blades without hands. So each photo waits two more frames.
		auto Photo = []() { FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([N = 0](float) mutable { if (++N < 3) return true; FScreenshotRequest::RequestScreenshot(false); return false; })); };
		auto Slash = [](bool bBoth) { return [bBoth]() { if (UWorld* W = Level()) for (TActorIterator<AGRArsenal> It(W); It; ++It) It->TestSlash(bBoth); }; };
		auto Outside = [](bool bOn, const FVector& Where) { return [bOn, Where]() { GOutside = bOn; GOutsideAt = Where; }; };
		float T = 7.f;
		for (const float Pitch : { -25.f, -50.f, -80.f }) { After(T, Look(Pitch)); After(T + 1.f, Photo); T += 1.5f; }      // pictures 1 to 3: standing
		After(T, Look(0.f));
		After(T + 0.5f, Slash(false)); After(T + 0.56f, Photo); After(T + 0.64f, Photo); After(T + 0.72f, Photo);                                                          // 4 to 6: one blade
		After(T + 1.5f, Slash(true)); After(T + 1.66f, Photo); After(T + 1.8f, Photo); After(T + 1.9f, Photo);                                                           // 7 to 9: both blades
		T += 2.5f;
		for (const int32 Gun : { 1, 0 })
		{
			After(T, [Gun]() { if (UWorld* W = Level()) for (TActorIterator<AGRArsenal> It(W); It; ++It) It->TestWeapon(Gun); });
			if (Gun)
			{
				auto Press = [](float Seconds) { return [Seconds]() { if (UWorld* W = Level()) for (TActorIterator<AGRArsenal> It(W); It; ++It) It->TestShoot(Seconds); }; };
				After(T + 1.0f, Look(-14.f)); After(T + 1.5f, Photo);                    // in your hands
				After(T + 2.0f, Press(0.05f)); After(T + 2.03f, Photo);                  // an orb leaving
				After(T + 2.6f, Press(1.1f)); After(T + 3.5f, Photo);                    // gathering
				After(T + 3.72f, Photo);                                                 // the blast
				After(T + 4.0f, Outside(true, FVector(135.0, -95.0, -10.0))); After(T + 4.3f, Photo);      // from outside: do both hands hold it?
				After(T + 4.4f, Outside(true, FVector(90.0, 120.0, 5.0))); After(T + 4.7f, Photo); After(T + 4.8f, Outside(false, FVector::ZeroVector));
			}                                                                            // 10 and 11: the rifles
			T += Gun ? 5.2f : 4.f;
		}
		// From outside: a camera beside you that moves along with you, every frame.
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([](float)
		{
			UWorld* W = Level();
			APlayerController* PC = W ? W->GetFirstPlayerController() : nullptr;
			if (!PC || !PC->GetPawn()) return true;
			if (!GOutside) { if (PC->GetViewTarget() != PC->GetPawn()) PC->SetViewTarget(PC->GetPawn()); return true; }
			if (!GOutsideCam.IsValid())
			{
				GOutsideCam = W->SpawnActor<ACameraActor>();
				GOutsideCam->GetCameraComponent()->SetFieldOfView(60.f);
				GOutsideCam->GetCameraComponent()->bConstrainAspectRatio = false;
			}
			for (TActorIterator<AGrappleRig> It(W); It; ++It)
			{
				const UCameraComponent* Eyes = It->GetEyes();
				if (!Eyes) continue;
				const FVector Chest = Eyes->GetComponentLocation() - FVector(0.0, 0.0, 65.0);
				const FVector From = Chest + FRotator(0.f, Eyes->GetComponentRotation().Yaw, 0.f).RotateVector(GOutsideAt);
				GOutsideCam->SetActorLocationAndRotation(From, (Chest - From).Rotation());
			}
			PC->SetViewTarget(GOutsideCam.Get());
			return true;
		}));
		After(T, Outside(true, FVector(270.f, 110.f, 20.f))); After(T + 0.8f, Photo);                                   // 6: the front
		After(T + 1.f, Outside(true, FVector(0.f, 320.f, 0.f))); After(T + 1.8f, Photo);                                // 7: the side
		After(T + 2.f, Outside(false, FVector::ZeroVector));
		T += 2.5f;
		After(T, []() { Fly(); });
		for (int32 k = 0; k < 8; ++k) { After(T + 2.f + k * 0.7f, Look(k % 2 ? -45.f : -8.f)); After(T + 2.35f + k * 0.7f, Photo); }   // 8 to 15: flying, level and looking down
		T += 8.f;
		After(T, Look(0.f));
		After(T + 0.1f, Outside(true, FVector(0.f, 420.f, 30.f)));
		for (int32 k = 0; k < 5; ++k) After(T + 0.6f + k * 0.5f, Photo);                                                // 16 to 20: flying, from the side
		After(T + 3.2f, Outside(true, FVector(330.f, 120.f, -60.f)));
		After(T + 3.8f, Photo); After(T + 4.4f, Photo);                                                                 // 21 and 22: flying, from the front
		After(T + 4.7f, []() { NameSquashed(); });
		After(T + 4.8f, []() { NoteLoaded(); });                                                                       // so the standalone game packs the rifles too
		After(T + 5.2f, []() { Finish(); });
	}));

// The birds: fly for 75 seconds, slash whenever one is about to arrive, take pictures, and write down how many broke and how many got past.
static float GSlashWait = 0.f, GBirdClock = 0.f, GBirdPhoto = 0.f;
static FAutoConsoleCommand GRBirdTestCmd(TEXT("gr.BirdTest"), TEXT("gr.BirdTest: fights the birds by itself for 75 seconds with the blades, then quits. gr.BirdTest 1: with the Sunlance"),
	FConsoleCommandWithArgsDelegate::CreateLambda([](const TArray<FString>& Args)
	{
		const bool bSun = Args.Num() > 0 && FCString::Atoi(*Args[0]) == 1;
		AGRChaser::bAsleep = true;      // this test is about the birds, not the dragon
		using namespace GRSelfTest;
		After(6.f, []() { Fly(); });
		if (bSun) After(5.f, []() { if (UWorld* W = Level()) for (TActorIterator<AGRArsenal> A(W); A; ++A) A->TestWeapon(1); });
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([bSun](float Dt)
		{
			GBirdClock += Dt; GSlashWait -= Dt; GBirdPhoto -= Dt;
			UWorld* W = Level();
			if (!W) return true;
			for (TActorIterator<AGRRushWaves> It(W); It; ++It)
			{
				It->StartNow();
				const float Near = It->GetNearest();
				if (Near < 0.9f && Near > 0.3f && GBirdPhoto <= 0.f) { FScreenshotRequest::RequestScreenshot(false); GBirdPhoto = 5.f; }
				if (bSun && Near < 1.4f && GSlashWait <= 0.f)
				{
					for (TActorIterator<AGRArsenal> A(W); A; ++A) A->TestShoot(0.03f);
					GSlashWait = 0.35f;
				}
				if (!bSun && Near < 0.1f && GSlashWait <= 0.f)
				{
					for (TActorIterator<AGRArsenal> A(W); A; ++A) A->TestSlash(true);
					GSlashWait = 0.3f;
				}
				if (GBirdClock > 75.f) { UE_LOG(LogTemp, Display, TEXT("BIRD TEST: %d broken, %d got past, best streak %d"), It->BrokenThisRun, It->MissedThisRun, It->BestStreak); NoteLoaded(); Finish(); return false; }
			}
			if (GBirdClock > 90.f) { UE_LOG(LogTemp, Display, TEXT("BIRD TEST: no birds in this level")); Finish(); return false; }
			return true;
		}));
	}));

// The dragon: every attack twice. The first time it takes two pictures (the wind-up and the strike) and doesn't defend; the second time it
// really slashes at the part that is coming, so we know each attack can be beaten with the blades. Last, it does nothing at all: he must win.
static int32 GChaseStep = 0, GChasePics = 0;
static float GChaseClock = 0.f;
static FAutoConsoleCommand GRChaseTestCmd(TEXT("gr.ChaseTest"), TEXT("gr.ChaseTest: goes through all of Halfsong's attacks, then quits"),
	FConsoleCommandDelegate::CreateLambda([]()
	{
		using namespace GRSelfTest;
		After(6.f, []() { Fly(); });
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([](float Dt)
		{
			GChaseClock += Dt;
			UWorld* W = Level();
			if (!W || GChaseClock < 12.f) return true;
			TActorIterator<AGRChaser> It(W);
			if (!It) { UE_LOG(LogTemp, Display, TEXT("CHASE TEST: no dragon in this level")); Finish(); return false; }
			AGRChaser* C = *It;
			const int32 N = AGRChaser::CountAttacks();
			static EGRChase Was = EGRChase::Waiting;
			static int32 BeatenBefore = 0, Mine = 0;
			const EGRChase Now = C->GetState();
			if (Was == EGRChase::Attacking && Now != EGRChase::Attacking)
			{
				if (GChaseStep > N && GChaseStep <= 2 * N) { Mine += C->Beaten > BeatenBefore ? 1 : 0; UE_LOG(LogTemp, Display, TEXT("CHASE TEST: slashing at %s: %s"), *C->GetAttackName(), C->Beaten > BeatenBefore ? TEXT("beaten") : TEXT("NOT beaten")); }
				BeatenBefore = C->Beaten;
			}
			if (!C->IsAsked() && ((Now == EGRChase::Hunting && Was != EGRChase::Attacking && !AGRChaser::IsBusy(W)) || Now == EGRChase::Waiting))      // free: ask for the next one
			{
				if (GChaseStep > 2 * N || GChaseClock > 480.f)
				{
					UE_LOG(LogTemp, Display, TEXT("CHASE TEST: %d of %d beaten with the blades, caught %d times, nearest he ever came %.0f cm"), Mine, N, C->Caught, C->NearestEver);
					NoteLoaded(); Finish(); return false;
				}
				C->bTestSafe = GChaseStep < N;
				C->TestAttack(GChaseStep % N);
				++GChaseStep;
				GChasePics = 0;
			}
			for (TActorIterator<AGrappleRig> R(W); R; ++R)
			{
				FVector P;
				R->bLookAt = AGRChaser::GetTarget(W, P);
				if (R->bLookAt) R->LookAt = P;
			}
			const float Left = C->UntilHit();
			if (GChaseStep <= N)
			{
				if (Left < 0.62f && GChasePics == 0) { GChasePics = 1; FScreenshotRequest::RequestScreenshot(false); }
				if (Left < 0.08f && GChasePics == 1) { GChasePics = 2; FScreenshotRequest::RequestScreenshot(false); }
			}
			else if (GChaseStep <= 2 * N && Left < 0.25f && GChasePics == 0)
			{
				GChasePics = 1;
				for (TActorIterator<AGRArsenal> A(W); A; ++A) A->TestSlash(true);
			}
			Was = C->GetState();
			return true;
		}));
	}));

// The hunt: fly by itself for 80 seconds while Halfsong hunts. Two stumbles are faked, so we see him close in and then attack.
// The camera changes place every few seconds: your own eyes, in front of you looking back, and from the side.
// Started with "-dumpmovie -benchmark -fps=30" every frame is saved as a picture, and the sounds are written down, so it becomes a film.
static float GStalk = 0.f;
static int32 GStalkStep = 0;
static TWeakObjectPtr<ACameraActor> GStalkCam;
static FVector GStalkAt = FVector::ZeroVector, GStalkSee = FVector::ZeroVector;
static int32 GStalkView = -1;
static FAutoConsoleCommand GRStalkTestCmd(TEXT("gr.StalkTest"), TEXT("gr.StalkTest: films Halfsong hunting you for 80 seconds and writes down what he does"),
	FConsoleCommandDelegate::CreateLambda([]()
	{
		using namespace GRSelfTest;
		AGRChaser::bNoteSounds = true;
		FTSTicker::GetCoreTicker().AddTicker(FTickerDelegate::CreateLambda([](float Dt)
		{
			UWorld* W = Level();
			APlayerController* PC = W ? W->GetFirstPlayerController() : nullptr;
			if (!PC || !PC->GetPawn()) return true;
			const float Before = GStalk;
			GStalk += W->GetDeltaSeconds();
			auto At = [Before](float T) { return Before < T && GStalk >= T; };
			if (At(5.f)) { Fly(); UE_LOG(LogTemp, Display, TEXT("STALK begins at %.3f"), W->GetTimeSeconds()); }
			TActorIterator<AGRChaser> C(W);
			TActorIterator<AGrappleRig> Me(W);
			if (!C || !Me) return true;
			C->bTestSafe = true;
			if (At(28.f)) C->Stumble(TEXT("test"));
			if (At(33.f)) C->Stumble(TEXT("test, again"));
			if (At(62.f)) C->Stumble(TEXT("test"));
			for (int32 k = 1; k <= 8; ++k) if (At(k * 10.f)) UE_LOG(LogTemp, Display, TEXT("STALK %d s: %s"), k * 10, *C->Report());
			if (At(84.f)) { NoteLoaded(); Finish(); return false; }
			// which camera? 0 = your eyes, 1 = ahead of you looking back, 2 = from the left, 3 = from the right
			static const float Cuts[] = { 0.f, 8.f, 16.f, 24.f, 31.f, 40.f, 47.f, 55.f, 61.f, 69.f, 76.f };
			static const int32 Views[] = { 0, 1, 2, 1, 0, 3, 1, 2, 1, 3, 1 };
			int32 View = 0;
			for (int32 k = 0; k < UE_ARRAY_COUNT(Cuts); ++k) if (GStalk >= Cuts[k]) View = Views[k];
			const bool bCut = View != GStalkView;
			GStalkView = View;
			FVector Aim;
			Me->bLookAt = View == 0 && AGRChaser::GetTarget(W, Aim);      // in a fight your eyes follow the part that is coming
			if (Me->bLookAt) Me->LookAt = Aim;
			if (View == 0) { if (PC->GetViewTarget() != PC->GetPawn()) PC->SetViewTarget(PC->GetPawn()); return true; }
			if (!GStalkCam.IsValid())
			{
				GStalkCam = W->SpawnActor<ACameraActor>();
				GStalkCam->GetCameraComponent()->SetFieldOfView(78.f);
				GStalkCam->GetCameraComponent()->bConstrainAspectRatio = false;
			}
			const FVector You = Me->GetEyes()->GetComponentLocation(), Him = C->Chest();
			const FVector Spot = View == 1 ? FVector(1150.0, 520.0, 330.0) : FVector(-600.0, View == 2 ? -3000.0 : 3000.0, 700.0);
			const FVector To = You + Spot;
			const FVector See = FVector::Dist(You, Him) < 9000.0 ? FMath::Lerp(You, Him, View == 1 ? 0.35 : 0.5) : You;
			const float Soft = bCut ? 1.f : 1.f - FMath::Exp(-5.f * W->GetDeltaSeconds());
			GStalkAt = FMath::Lerp(GStalkAt, To, static_cast<double>(bCut ? 1.f : 1.f - FMath::Exp(-9.f * W->GetDeltaSeconds())));
			GStalkSee = FMath::Lerp(GStalkSee, See, static_cast<double>(Soft));
			FVector From = GStalkAt;
			FHitResult H;
			FCollisionQueryParams Q;
			Q.AddIgnoredActor(*Me);
			Q.AddIgnoredActor(PC->GetPawn());
			if (W->SweepSingleByChannel(H, You, From, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(40.f), Q)) From = H.Location;      // rock in between? come nearer
			GStalkCam->SetActorLocationAndRotation(From, (GStalkSee - From).Rotation());
			PC->SetViewTarget(GStalkCam.Get());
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
