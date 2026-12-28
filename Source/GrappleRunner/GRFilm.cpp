// GRFilm.cpp - see GRFilm.h for what this is and how to use it.
#include "GRFilm.h"
#include "Camera/CameraActor.h"
#include "Camera/CameraComponent.h"
#include "Engine/World.h"
#include "EngineUtils.h"
#include "GameFramework/PlayerController.h"
#include "HAL/IConsoleManager.h"
#include "Misc/App.h"
#include "Misc/FileHelper.h"
#include "Misc/Paths.h"
#include "UnrealClient.h"
#include "Engine/GameViewportClient.h"
#include "ImageUtils.h"
#include "Async/Async.h"

AGRFilm::AGRFilm()
{
	PrimaryActorTick.bCanEverTick = true;
	PrimaryActorTick.TickGroup = TG_PostUpdateWork;   // after everything has moved
}

void AGRFilm::Begin(const FString& InName, float Seconds, int32 InFps, float WarmUp)
{
	Name = InName;
	Fps = FMath::Clamp(InFps, 10, 60);
	Frames = FMath::RoundToInt(Seconds * Fps);
	Warm = FMath::RoundToInt(WarmUp * Fps);           // let the light and the plants settle first
	// Collect the camera points in the order of their tags.
	for (int32 i = 0; i < 100; ++i)
	{
		const FName Tag(*FString::Printf(TEXT("GRFilm_%s_%02d"), *Name, i));
		bool bFound = false;
		for (TActorIterator<AActor> It(GetWorld()); It; ++It)
		{
			if (It->ActorHasTag(Tag)) { Points.Add(It->GetActorTransform()); bFound = true; break; }
		}
		if (!bFound) break;
	}
	if (Points.Num() >= 2)
	{
		Cam = GetWorld()->SpawnActor<ACameraActor>(Points[0].GetLocation(), Points[0].Rotator());
		Cam->GetCameraComponent()->SetFieldOfView(82.f);
		Cam->GetCameraComponent()->SetConstraintAspectRatio(false);
		if (APlayerController* PC = GetWorld()->GetFirstPlayerController()) PC->SetViewTargetWithBlend(Cam, 0.f);
	}
	// Every frame counts as exactly 1/30 s, however long it takes to draw.
	FApp::SetUseFixedTimeStep(true);
	FApp::SetFixedDeltaTime(1.0 / Fps);
	GAreScreenMessagesEnabled = false;
	bRolling = true;
	UE_LOG(LogTemp, Log, TEXT("GRFilm: filming %s, %d frames, %d camera points"), *Name, Frames, Points.Num());
}

void AGRFilm::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!bRolling) return;
	if (Cam)
	{
		// Slow start, slow end, smooth curve through the points.
		const float T = FMath::SmoothStep(0.f, 1.f, FMath::Clamp(static_cast<float>(Frame) / FMath::Max(1, Frames - 1), 0.f, 1.f)) * 0.55f
			+ FMath::Clamp(static_cast<float>(Frame) / FMath::Max(1, Frames - 1), 0.f, 1.f) * 0.45f;
		const float At = T * (Points.Num() - 1);
		const int32 i = FMath::Min(FMath::FloorToInt(At), Points.Num() - 2);
		const float A = At - i;
		auto P = [this](int32 k) { return Points[FMath::Clamp(k, 0, Points.Num() - 1)].GetLocation(); };
		const FVector T0 = (P(i + 1) - P(i - 1)) * 0.5, T1 = (P(i + 2) - P(i)) * 0.5;
		const FVector Loc = FMath::CubicInterp(P(i), T0, P(i + 1), T1, A);
		const FQuat Rot = FQuat::Slerp(Points[i].GetRotation(), Points[i + 1].GetRotation(), FMath::SmoothStep(0.f, 1.f, A));
		// A gentle step up and down, like walking, so it feels like a person and not a drone.
		const float Step = FMath::Sin(Frame / static_cast<float>(Fps) * 2.f * PI * 1.7f) * 2.2f;
		Cam->SetActorLocationAndRotation(Loc + FVector(0.0, 0.0, Step), Rot);
	}
	if (Warm > 0) { --Warm; return; }
	if (Frame >= Frames) { Stop(); return; }
	// Read the picture straight out of the GAME's window. (The usual screenshot command sometimes
	// photographed the editor's own window instead.) Then cut it to 16:9, shrink it to 1920 x 1080, save it.
	UGameViewportClient* VC = GetWorld()->GetGameViewport();
	TArray<FColor> Px;
	if (!VC || !VC->Viewport || !VC->Viewport->ReadPixels(Px)) return;
	const FIntPoint Size = VC->Viewport->GetSizeXY();
	const FString File = FPaths::ProjectSavedDir() / TEXT("Film") / Name / FString::Printf(TEXT("f%05d.jpg"), Frame);
	Async(EAsyncExecution::ThreadPool, [Px = MoveTemp(Px), Size, File]()
	{
		const int32 W = Size.X, H = FMath::Min(Size.Y, Size.X * 9 / 16), Top = (Size.Y - H) / 2;
		TArray<FColor> Cut(Px.GetData() + Top * W, W * H), Small;
		for (FColor& C : Cut) C.A = 255;
		FImageUtils::ImageResize(W, H, Cut, 1920, 1080, Small, false);
		FImageView View(Small.GetData(), 1920, 1080, EGammaSpace::sRGB);
		FImageUtils::SaveImageByExtension(*File, View, 96);
	});
	++Frame;
}

void AGRFilm::Stop()
{
	if (!bRolling) return;
	bRolling = false;
	FApp::SetUseFixedTimeStep(false);                 // back to normal speed
	GAreScreenMessagesEnabled = true;
	FFileHelper::SaveStringToFile(FString::Printf(TEXT("%d frames at %d a second"), Frame, Fps), *(FPaths::ProjectSavedDir() / TEXT("Film") / Name / TEXT("DONE.txt")));
	UE_LOG(LogTemp, Log, TEXT("GRFilm: finished %s"), *Name);
}

void AGRFilm::EndPlay(const EEndPlayReason::Type Reason) { Stop(); Super::EndPlay(Reason); }

// gr.Film <name> <seconds> [frames a second] [seconds to wait first]
static FAutoConsoleCommandWithWorldAndArgs GRFilmCmd(TEXT("gr.Film"), TEXT("gr.Film Name Seconds [Fps] [WarmUp]"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& A, UWorld* World)
	{
		if (!World || !World->IsGameWorld() || A.Num() < 2) return;
		if (AGRFilm* F = World->SpawnActor<AGRFilm>()) F->Begin(A[0], FCString::Atof(*A[1]), A.Num() > 2 ? FCString::Atoi(*A[2]) : 30, A.Num() > 3 ? FCString::Atof(*A[3]) : 2.f);
	}));
