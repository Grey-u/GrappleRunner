// =====================================================================================
//  GrappleRig.cpp  -  HOW the grapple system works, step by step
// =====================================================================================
//
//  Read GrappleRig.h first: it lists every setting and ability. This file is the
//  "kitchen" that does the actual work.
//
//  READING TIPS FOR NON-CODERS
//  ---------------------------
//  * Lines starting with // are COMMENTS: notes for humans, the computer ignores them.
//  * A FUNCTION is a named recipe, e.g. "void AGrappleRig::FireHook(...) { ... }".
//    Everything between its { curly brackets } are the steps, run top to bottom.
//  * "if (something) { ... }" = only do the steps inside if "something" is true.
//  * "for (...) { ... }" = repeat the steps inside, once per item.
//  * "return" = stop this recipe now (and maybe hand back an answer).
//  * Index 0 means LEFT hand, index 1 means RIGHT hand, everywhere in this file.
//  * FVector = an arrow / point in 3D space with X (forward), Y (right), Z (up).
//
//  THE BIG IDEA: HOW A ROPE SWING IS SIMULATED
//  ------------------------------------------
//  Every tiny slice of time (1/120th of a second) we:
//    1. Pull the player down with gravity and slow them a little with air drag.
//    2. Move them by their speed.
//    3. If they are now further from a hook than the rope length, put them back ON
//       the rope's circle and cancel the part of their speed that was stretching the rope.
//       Step 3 is all a rope is: "you can't go further than L from the anchor".
//       Doing that over and over automatically produces a realistic pendulum swing.
//       COMFORT VERSION (bSoftRope, on by default since 9 Nov): before step 2, a rope
//       that is stretched past its length pulls back like a stiff spring, so the jolt
//       of it snapping tight is spread over ~1/8 s instead of one frame. Step 3 then
//       only acts as a safety limit (MaxRopeStretch). See test T-09 in Docs/TESTS.md.
//    4. Check they didn't go through a rock (if they did, stop them at its surface).
//  This is the same model as the 2D physics test bench (Tools/physics-bench.html).
// =====================================================================================

#include "GrappleRig.h"
#include "GRPlayerBody.h"      // the body you see
#include "GRChaser.h"          // the dragon behind you
#include "GRRushers.h"         // the birds that fly at you in the endless run
#include "GRVine.h"                               // hanging vines that snap
#include "GRDayNight.h"                           // the match clock: dawn to night
#include "GREndlessSpawner.h"                     // Endless Runner: islands keep coming
#include "GRArsenal.h"                             // the weapons: switch, aim, fire, slash
#include "GRPlanets.h"                             // planets in the sky
#include "GRHandFeel.h"                            // haptic gloves: feel what your fingers touch
#include "GRAmbientLife.h"                         // drifting pollen by day, glowing spores at night
#include "GRStylizedNature.h"                      // anime grass, clouds, birds and butterflies
#include "GRCutter.h"                              // the blades slice plants, props and trees
#include "GRMenu.h"                                // the floating menu (Tab / M)

// The real definitions of everything we use (the .h only promised they exist):
#include "Camera/CameraComponent.h"            // the player's eyes
#include "Components/AudioComponent.h"         // plays a sound (the wind)
#include "Components/SkeletalMeshComponent.h"
#include "GRGasGauge.h"                     // the gas gauge you see while swinging
#include "GRVrLook.h"                       // cheaper graphics while a headset is on
#include "GRSettings.h"                     // saved player settings (mouse sensitivity, gas difficulty)  // a character body with bones and animation
#include "Animation/AnimSequence.h"
#include "Engine/SkeletalMesh.h"
#include "Sound/SoundBase.h"
#include "Components/StaticMeshComponent.h"    // visible 3D shapes
#include "DrawDebugHelpers.h"                  // quick on-screen dots for aiming
#include "Engine/Engine.h"                     // GEngine: global engine access (on-screen text, VR check)
#include "Engine/StaticMesh.h"
#include "Engine/World.h"                      // the level: lets us ray-trace and sweep
#include "EngineUtils.h"                       // TActorIterator: "go through every actor of this type"
#include "GameFramework/Pawn.h"
#include "GameFramework/PlayerController.h"
#include "GameFramework/PlayerStart.h"         // the spawn point marker
#include "HAL/FileManager.h"                   // make folders on disk (for the test recordings)
#include "HAL/IConsoleManager.h"               // add our own console command (gr.Test)
#include "IXRTrackingSystem.h"                 // asks "is a VR headset active?"
#include "Kismet/GameplayStatics.h"            // handy helpers like "find all actors with this tag"
#include "Materials/MaterialInstanceDynamic.h"
#include "Materials/MaterialInterface.h"
#include "Misc/DateTime.h"                     // today's date and time (to name each recording)
#include "Misc/FileHelper.h"                   // save text to a file
#include "Misc/Paths.h"                        // where the project's Saved folder is
#include "TimerManager.h"                      // "do this after 0.08 seconds" (stopping vibration)
#include "UObject/ConstructorHelpers.h"        // load engine shapes when the object is built

// =====================================================================================
//  CONSTRUCTOR: runs once when the GrappleRig object is created (even in the editor).
//  Job: build the 4 shapes we draw: a rope (cylinder) and a hook head (sphere) per hand.
// =====================================================================================
AGrappleRig::AGrappleRig()
{
	// Ask Unreal to call our Tick() every frame.
	PrimaryActorTick.bCanEverTick = true;

	// Every actor needs a "root": an invisible point everything else hangs off.
	USceneComponent* Root = CreateDefaultSubobject<USceneComponent>(TEXT("Root"));
	RootComponent = Root;

	// Load Unreal's built-in cylinder and sphere shapes (they ship with the engine).
	static ConstructorHelpers::FObjectFinder<UStaticMesh> CylinderMesh(TEXT("/Engine/BasicShapes/Cylinder.Cylinder"));
	static ConstructorHelpers::FObjectFinder<UStaticMesh> SphereMesh(TEXT("/Engine/BasicShapes/Sphere.Sphere"));

	// A small helper recipe (a "lambda") that makes one shape with the same settings each time.
	auto MakeMesh = [this, Root](const TCHAR* Name, UStaticMesh* Mesh) -> UStaticMeshComponent*
	{
		UStaticMeshComponent* C = CreateDefaultSubobject<UStaticMeshComponent>(Name);
		C->SetupAttachment(Root);
		if (Mesh)
		{
			C->SetStaticMesh(Mesh);
		}
		C->SetCollisionEnabled(ECollisionEnabled::NoCollision); // ropes must never block the player
		C->SetCastShadow(false);                                // ropes don't need shadows
		// "Absolute" = we give this shape world positions directly, ignoring where the rig sits.
		C->SetUsingAbsoluteLocation(true);
		C->SetUsingAbsoluteRotation(true);
		C->SetUsingAbsoluteScale(true);
		C->SetHiddenInGame(true);                               // invisible until a hook is fired
		return C;
	};
	CylinderAsset = CylinderMesh.Object;   // kept so BeginPlay can build the rope's links from it
	RopeL = MakeMesh(TEXT("RopeLeft"), CylinderMesh.Object);
	RopeR = MakeMesh(TEXT("RopeRight"), CylinderMesh.Object);
	HeadL = MakeMesh(TEXT("HookLeft"), SphereMesh.Object);
	HeadR = MakeMesh(TEXT("HookRight"), SphereMesh.Object);
	// (The weapons used to be set up here; they now live in GRArsenal.)
}

// =====================================================================================
//  AddKeys: turn a list of button NAMES into real button objects, skipping any name
//  this computer doesn't know (e.g. Quest button names when only Vive support is loaded).
// =====================================================================================
void AGrappleRig::AddKeys(TArray<FKey>& Out, std::initializer_list<const TCHAR*> Names)
{
	for (const TCHAR* N : Names)          // for each name in the list...
	{
		FKey K{FName(N)};                 // ...turn the text into a button
		if (K.IsValid())                  // ...keep it only if Unreal recognises it
		{
			Out.Add(K);
		}
	}
}

// =====================================================================================
//  BeginPlay: runs once when you press Play.
//  Job: learn the controller buttons, find the grapple rocks, work out the death height.
// =====================================================================================
void AGrappleRig::BeginPlay()
{
	Super::BeginPlay();   // let Unreal do its own start-up first

	// ---- 1. Controller buttons ----
	// "Click" = the button is pressed. "Axis" = how far the trigger is squeezed (0 to 1).
	// We list the Vive (Naomi's target headset) first, then Quest, Index, Windows MR and Pico,
	// so the game works on any OpenXR headset.
	AddKeys(TriggerKeys[0], {TEXT("Vive_Left_Trigger_Click"), TEXT("OculusTouch_Left_Trigger_Click"), TEXT("ValveIndex_Left_Trigger_Click"), TEXT("MixedReality_Left_Trigger_Click"), TEXT("PicoTouch_Left_Trigger_Click")});
	AddKeys(TriggerKeys[1], {TEXT("Vive_Right_Trigger_Click"), TEXT("OculusTouch_Right_Trigger_Click"), TEXT("ValveIndex_Right_Trigger_Click"), TEXT("MixedReality_Right_Trigger_Click"), TEXT("PicoTouch_Right_Trigger_Click")});
	AddKeys(TriggerAxes[0], {TEXT("Vive_Left_Trigger_Axis"), TEXT("OculusTouch_Left_Trigger_Axis"), TEXT("ValveIndex_Left_Trigger_Axis"), TEXT("MixedReality_Left_Trigger_Axis")});
	AddKeys(TriggerAxes[1], {TEXT("Vive_Right_Trigger_Axis"), TEXT("OculusTouch_Right_Trigger_Axis"), TEXT("ValveIndex_Right_Trigger_Axis"), TEXT("MixedReality_Right_Trigger_Axis")});
	AddKeys(GripKeys[0], {TEXT("Vive_Left_Grip_Click"), TEXT("OculusTouch_Left_Grip_Click"), TEXT("MixedReality_Left_Grip_Click")});
	AddKeys(GripKeys[1], {TEXT("Vive_Right_Grip_Click"), TEXT("OculusTouch_Right_Grip_Click"), TEXT("MixedReality_Right_Grip_Click")});
	AddKeys(GripAxes[0], {TEXT("OculusTouch_Left_Grip_Axis"), TEXT("ValveIndex_Left_Grip_Axis")});
	AddKeys(GripAxes[1], {TEXT("OculusTouch_Right_Grip_Axis"), TEXT("ValveIndex_Right_Grip_Axis")});
	AddKeys(SwapKeys, {TEXT("OculusTouch_Right_B_Click"), TEXT("ValveIndex_Right_B_Click"), TEXT("Vive_Right_Menu_Click")});      // blades <-> Sunlance
	AddKeys(BoostKeys, {TEXT("Vive_Left_Trackpad_Click"), TEXT("Vive_Right_Trackpad_Click"), TEXT("OculusTouch_Left_X_Click"), TEXT("OculusTouch_Right_A_Click"), TEXT("ValveIndex_Left_A_Click"), TEXT("ValveIndex_Right_A_Click")});

	// ---- 2. Grapple rocks ----
	// The level builder script tagged every anchor rock with the word "GrappleAnchor".
	// We collect them all so aim assist can snap to the nearest one.
	TArray<AActor*> Found;
	UGameplayStatics::GetAllActorsWithTag(GetWorld(), FName(TEXT("GrappleAnchor")), Found);
	for (AActor* A : Found)
	{
		AddAnchor(A);
	}
	// Every vine, so we can snap the ones the player flies through.
	for (TActorIterator<AGRVine> It(GetWorld()); It; ++It)
	{
		Vines.Add(*It);
	}

	// The day/night clock and the endless spawner. If the level doesn't have them, make them
	// now (each decides for itself what to do from the mode the menu picked).
	if (!bKeepLevelLook && !TActorIterator<AGRDayNight>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRDayNight>();
	}
	if (!bKeepLevelLook && !TActorIterator<AGREndlessSpawner>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGREndlessSpawner>();
	}
	// The weapons (switching, aiming, firing, knives): they live in their own class, GRArsenal.
	if (!TActorIterator<AGRArsenal>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRArsenal>();
	}
	// Planets in the sky (they follow the day/night clock).
	if (!bKeepLevelLook && !TActorIterator<AGRPlanets>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRPlanets>();
	}
	// Haptic gloves (LucidGloves / OpenGloves): fingers feel what they touch. Sleeps on desktop.
	if (!TActorIterator<AGRHandFeel>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRHandFeel>();
	}
	// The cutter: lets the blades slice plants, props and (with several hacks) trees.
	if (!bKeepLevelLook && !TActorIterator<AGRCutter>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRCutter>();
	}
	// The gas gauge, floating low in front of you (on your wrist in VR).
	if (!TActorIterator<AGRGasGauge>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRGasGauge>();
	}
	// The floating menu (Tab / M, or the left controller's menu button in VR).
	if (!TActorIterator<AGRMenu>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRMenu>();
	}
	// The anime-style world: grass and flower meadows, a sea of clouds, birds, butterflies.
	if (!bKeepLevelLook && !TActorIterator<AGRStylizedNature>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRStylizedNature>();
	}
	// The birds that fly at you, in waves. Only once their model is in the project (Scripts/import_plants_enemies.py).
	if (!bKeepLevelLook && !TActorIterator<AGRRushWaves>(GetWorld()) && LoadObject<USkeletalMesh>(nullptr, TEXT("/Game/GrappleRunner/Enemies/Shards/SK_Shard.SK_Shard"), nullptr, LOAD_NoWarn | LOAD_Quiet))
	{
		GetWorld()->SpawnActor<AGRRushWaves>();
	}
	// Halfsong, who hunts you through the endless run. Only where islands keep coming, and only once his attacks are in the project.
	if (!bKeepLevelLook && TActorIterator<AGREndlessSpawner>(GetWorld()) && !TActorIterator<AGRChaser>(GetWorld()) && LoadObject<UAnimSequence>(nullptr, TEXT("/Game/GrappleRunner/Halfsong/Animations/A_Halfsong_SideBite.A_Halfsong_SideBite"), nullptr, LOAD_NoWarn | LOAD_Quiet))
	{
		GetWorld()->SpawnActor<AGRChaser>();
	}
	// The living air: pollen and dust by day, glowing spores at night.
	if (!bKeepLevelLook && !TActorIterator<AGRAmbientLife>(GetWorld()))
	{
		GetWorld()->SpawnActor<AGRAmbientLife>();
	}

	// ---- 3. Death height ----
	// Find the bottom of the lowest landing island, then go 40 m further down.
	// Fall below that = you've dropped into the mist, so respawn.
	TArray<AActor*> Islands;
	UGameplayStatics::GetAllActorsWithTag(GetWorld(), FName(TEXT("LandingIsland")), Islands);
	float LowestZ = TNumericLimits<float>::Max();   // start with "infinitely high"
	for (AActor* A : Islands)
	{
		FVector Origin, Extent;                      // Origin = centre of the island, Extent = half its size
		A->GetActorBounds(true, Origin, Extent);
		LowestZ = FMath::Min(LowestZ, static_cast<float>(Origin.Z - Extent.Z)); // keep the lowest bottom found
	}
	KillZ = Islands.Num() > 0 ? LowestZ - KillDepthBelowIslands : -20000.f;   // fallback if no islands are tagged

	// ---- 4. Respawn point = the level's PlayerStart marker ----
	if (AActor* Start = UGameplayStatics::GetActorOfClass(GetWorld(), APlayerStart::StaticClass()))
	{
		RespawnPoint = Start->GetActorLocation();
	}

	// ---- 5. Build the flexible ropes: a chain of short cylinder "links" per hand ----
	// (The single straight cylinders RopeL / RopeR are kept only as a fallback and stay hidden.)
	RopeLinks = FMath::Clamp(RopeLinks, 2, 64);
	for (int32 k = 0; k < 2 * RopeLinks; ++k)
	{
		UStaticMeshComponent* Link = NewObject<UStaticMeshComponent>(this);
		Link->SetStaticMesh(CylinderAsset);
		Link->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // ropes never block anything
		Link->SetCastShadow(false);
		Link->SetUsingAbsoluteLocation(true);
		Link->SetUsingAbsoluteRotation(true);
		Link->SetUsingAbsoluteScale(true);
		Link->SetupAttachment(RootComponent);
		Link->RegisterComponent();                                    // make it part of the world
		Link->SetHiddenInGame(true);
		RopeLinkMeshes.Add(Link);
	}

	// ---- 6. Colour the ropes orange ----
	// Test T-03 found the engine's default shape material has no "Color" setting, so the
	// ropes came out grey. Scripts/make_rope_material.py makes M_Rope, which does have one.
	UMaterialInterface* Base = LoadObject<UMaterialInterface>(nullptr, TEXT("/Game/GrappleRunner/Materials/M_Rope.M_Rope"));
	if (!Base && RopeL)
	{
		Base = RopeL->GetMaterial(0);   // fallback: the grey default
	}
	if (Base)
	{
		RopeMaterial = UMaterialInstanceDynamic::Create(Base, this);
		RopeMaterial->SetVectorParameterValue(TEXT("Color"), RopeColor);
		for (UStaticMeshComponent* C : {RopeL.Get(), RopeR.Get(), HeadL.Get(), HeadR.Get()})
		{
			C->SetMaterial(0, RopeMaterial);
		}
		for (UStaticMeshComponent* C : RopeLinkMeshes)
		{
			C->SetMaterial(0, RopeMaterial);
		}
	}
	// ---- 7. Visible body and hip harness ----
	SetUpBody();
	SetUpPerson();

	// ---- 8. Wind sound (made by Tools/make_wind_sound.py, imported by Scripts/import_sfx.py) ----
	if (USoundBase* Wind = LoadObject<USoundBase>(nullptr, TEXT("/Game/GrappleRunner/SFX/SFX_Wind.SFX_Wind")))
	{
		WindAudio = NewObject<UAudioComponent>(this);
		WindAudio->SetSound(Wind);
		WindAudio->bAllowSpatialization = false;   // heard "in your ears", not from a point in the world
		WindAudio->SetupAttachment(RootComponent);
		WindAudio->RegisterComponent();
		WindAudio->SetVolumeMultiplier(0.001f);    // silent until you move
		WindAudio->Play();
	}

	Gas = GasMax;   // start with a full tank
	if (bOldFeel) UseOldFeel();                          // only when comparing with the old swing (gr.Weight 0)
	MouseSensitivity = GRSettings::MouseSensitivity();   // the player's saved setting

	// Write a note in the Output Log so we can check the rig found everything.
	UE_LOG(LogTemp, Log, TEXT("GrappleRig: %d anchors, kill Z %.0f"), Anchors.Num(), KillZ);
}

// =====================================================================================
//  EnsurePlayer: make sure we know who the player is. Returns false if there's no player yet.
//  Runs every frame, but only does real work the first time (or if the player changes).
// =====================================================================================
bool AGrappleRig::EnsurePlayer()
{
	UWorld* World = GetWorld();
	APlayerController* NewPC = World ? World->GetFirstPlayerController() : nullptr;
	APawn* NewPawn = NewPC ? NewPC->GetPawn() : nullptr;
	if (!NewPawn)
	{
		return false;   // the player hasn't spawned yet: try again next frame
	}

	// Is a VR headset actively tracking the player's head right now?
	bVR = GEngine && GEngine->XRSystem.IsValid() && GEngine->XRSystem->IsHeadTrackingAllowed();
	if (bVR) GRVrLook::Set(true);   // headset on: swap to graphics it can keep up with

	if (NewPawn != Pawn.Get())   // a new player body: look it over
	{
		PC = NewPC;
		Pawn = NewPawn;
		Camera = NewPawn->FindComponentByClass<UCameraComponent>();
		Hands[0] = nullptr;
		Hands[1] = nullptr;

		// Find the VR hand controllers. The Unreal VR template names them like
		// "MotionControllerLeftAim" and "MotionControllerLeftGrip". The "Aim" one points
		// where the controller points, so we prefer it.
		TArray<USceneComponent*> Comps;
		NewPawn->GetComponents<USceneComponent>(Comps);
		for (int32 Side = 0; Side < 2; ++Side)
		{
			const TCHAR* SideName = Side == 0 ? TEXT("Left") : TEXT("Right");
			for (USceneComponent* C : Comps)
			{
				const FString N = C->GetName();
				if (N.Contains(TEXT("MotionController")) && N.Contains(SideName))
				{
					if (!Hands[Side].IsValid() || N.Contains(TEXT("Aim")))
					{
						Hands[Side] = C;
					}
				}
			}
		}
		// Start the physics from wherever the player currently stands.
		BodyPos = BodyPosBefore = ShownPos = NewPawn->GetActorLocation();
		LastSetLocation = BodyPos;
		if (RespawnPoint.IsZero())
		{
			RespawnPoint = BodyPos;
		}
		Velocity = FVector::ZeroVector;
		DesktopYaw = NewPawn->GetActorRotation().Yaw;
		bDesktopSetupDone = false;
	}

	// No headset? Set up a normal first-person camera at eye height, and hide the mouse
	// cursor so the mouse can be used to look around.
	if (!bVR && !bDesktopSetupDone)
	{
		if (Camera.IsValid())
		{
			Camera->SetRelativeLocation(FVector(0.f, 0.f, DesktopEyeHeight));
		}
		PC->SetInputMode(FInputModeGameOnly());
		PC->bShowMouseCursor = false;
		bDesktopSetupDone = true;
	}
	return true;
}

// Is ANY button in this list held down?
bool AGrappleRig::AnyDown(const TArray<FKey>& Keys) const
{
	for (const FKey& K : Keys)
	{
		if (PC->IsInputKeyDown(K))
		{
			return true;
		}
	}
	return false;
}

// Is ANY trigger in this list squeezed further than Threshold (0 = not at all, 1 = fully)?
bool AGrappleRig::AnyAxis(const TArray<FKey>& Keys, float Threshold) const
{
	for (const FKey& K : Keys)
	{
		if (PC->GetInputAnalogKeyState(K) > Threshold)
		{
			return true;
		}
	}
	return false;
}

// =====================================================================================
//  ReadInput: read every button / mouse movement for this frame and react.
// =====================================================================================
void AGrappleRig::ReadInput(float DeltaSeconds)
{
	APlayerController* P = PC.Get();
	bool bHookDown[2];   // is each hand's "fire hook" button held this frame?

	if (bVR)
	{
		// ---- VR controllers ----
		for (int32 i = 0; i < 2; ++i)
		{
			bTriggerNow[i] = AnyDown(TriggerKeys[i]) || AnyAxis(TriggerAxes[i], 0.6f); // trigger more than 60% squeezed
			bHookDown[i] = bTriggerNow[i] && !bHandBusy[i];      // a hand holding the Sunlance fires light instead of its hook
			const bool bGrip = AnyDown(GripKeys[i]) || AnyAxis(GripAxes[i], 0.6f);
			bGripNow[i] = bGrip;
			// Auto-pull (AoT style): the hook reels you in by itself; squeeze grip to STOP
			// pulling and swing freely. With auto-pull off, it's the other way round.
			bReel[i] = bAutoPull ? !bGrip : bGrip;
		}
		bBoost = AnyDown(BoostKeys);
		bSwapNow = AnyDown(SwapKeys);
		MoveInput = FVector::ZeroVector;   // in VR you move with the grapple (and the template's teleport)
	}
	else if (bAutoPilot)
	{
		// nobody at the keyboard: see below
		if (bTestPlayer) TestPlayer(DeltaSeconds, bHookDown);
		else AutoPilot(DeltaSeconds, bHookDown);
		if (bLookAt && Pawn.IsValid() && Camera.IsValid())      // a test wants to see something: turn the head to it, but leave the flying alone
		{
			const FRotator To = (LookAt - Camera->GetComponentLocation()).Rotation();
			Pawn->SetActorRotation(FRotator(0.f, To.Yaw, 0.f));
			Camera->SetRelativeRotation(FRotator(FMath::Clamp(To.Pitch, -80.0, 80.0), 0.0, 0.0));
		}
	}
	else
	{
		// ---- Mouse and keyboard (testing without a headset) ----
		// Q / E always fire the hooks. The mouse buttons do too, but only with empty hands:
		// with a weapon out they fire and aim it instead (see GRArsenal.cpp).
		const bool bMouseFree = bMouseHooks && !AGRMenu::IsOpen(this);   // the menu has the mouse while it's open
		bHookDown[0] = P->IsInputKeyDown(EKeys::Q) || (bMouseFree && P->IsInputKeyDown(EKeys::LeftMouseButton));
		bHookDown[1] = P->IsInputKeyDown(EKeys::E) || (bMouseFree && P->IsInputKeyDown(EKeys::RightMouseButton));
		const bool bShift = P->IsInputKeyDown(EKeys::LeftShift);
		// Auto-pull on: hooks reel you in by themselves, Shift = stop pulling and swing.
		// Auto-pull off: Shift = reel in.
		bReel[0] = bReel[1] = bAutoPull ? !bShift : bShift;

		// Mouse look: how far did the mouse move since last frame?
		float Dx = 0.f, Dy = 0.f;
		P->GetInputMouseDelta(Dx, Dy);
		DesktopYaw += Dx * MouseSensitivity * LookScale;                                          // left / right
		DesktopPitch = FMath::Clamp(DesktopPitch + Dy * MouseSensitivity * LookScale, -85.f, 85.f); // up / down, but never flip over
		Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));      // turn the whole body left/right
		if (Camera.IsValid())
		{
			Camera->SetRelativeRotation(FRotator(DesktopPitch, 0.f, 0.f)); // tilt only the head up/down
		}

		// WASD walking, relative to where you are facing.
		const FRotator YawRot(0.f, DesktopYaw, 0.f);
		const FVector Fwd = YawRot.Vector();                               // arrow pointing forward
		const FVector Right = FRotationMatrix(YawRot).GetUnitAxis(EAxis::Y); // arrow pointing right
		FVector Move = FVector::ZeroVector;
		if (P->IsInputKeyDown(EKeys::W)) Move += Fwd;
		if (P->IsInputKeyDown(EKeys::S)) Move -= Fwd;
		if (P->IsInputKeyDown(EKeys::D)) Move += Right;
		if (P->IsInputKeyDown(EKeys::A)) Move -= Right;
		MoveInput = Move.GetClampedToMaxSize(1.f);   // diagonal walking isn't faster than straight

		// Space: jump if on the ground (only on the moment it's pressed), boost if in the air (while held).
		const bool bSpace = P->IsInputKeyDown(EKeys::SpaceBar);
		if (bSpace && !bJumpWasDown && bGrounded)
		{
			Velocity.Z = JumpSpeed;
			bGrounded = false;
		}
		bBoost = bSpace && !bGrounded;
		bJumpWasDown = bSpace;

		// R: respawn (only once per press).
		const bool bR = P->IsInputKeyDown(EKeys::R);
		if (bR && !bRespawnWasDown)
		{
			Respawn();
		}
		bRespawnWasDown = bR;
	}

	// Hooks: compare this frame with last frame to spot the moment of PRESS or RELEASE.
	//   pressed now + not pressed before  = just pressed  -> fire
	//   not pressed now + pressed before  = just released -> let go
	for (int32 i = 0; i < 2; ++i)
	{
		if (bHookDown[i] && !Hooks[i].bWasDown)
		{
			FireHook(i);
		}
		else if (!bHookDown[i] && Hooks[i].bWasDown)
		{
			LetGo(i);
		}
		Hooks[i].bWasDown = bHookDown[i];
	}
}

// =====================================================================================
//  HandPosition: where should the drawn rope START for this hand?
//  VR: the real controller. Desktop: a point just below and beside the camera, like a hip launcher.
// =====================================================================================
FVector AGrappleRig::HandPosition(int32 Index) const
{
	if (bVR && Hands[Index].IsValid())
	{
		return Hands[Index]->GetComponentLocation();
	}
	if (Camera.IsValid())
	{
		const FRotator R = Camera->GetComponentRotation();
		const FVector Right = FRotationMatrix(R).GetUnitAxis(EAxis::Y);
		// 30 cm forward, 28 cm to the side (left hand = minus), 45 cm down
		return Camera->GetComponentLocation() + R.Vector() * 30.f + Right * (Index == 0 ? -28.f : 28.f) - FVector(0.f, 0.f, 45.f);
	}
	return BodyCenter();
}

// =====================================================================================
//  GetAim: where does this hand's hook shoot FROM, and in which DIRECTION?
// =====================================================================================
void AGrappleRig::GetAim(int32 Index, FVector& OutStart, FVector& OutDir) const
{
	if (bVR && Hands[Index].IsValid())
	{
		// VR: straight out of the controller, the way it's pointing.
		OutStart = Hands[Index]->GetComponentLocation();
		OutDir = Hands[Index]->GetForwardVector();
		return;
	}
	// Desktop: from the camera, where you're looking, with the left/right hooks angled
	// slightly outward so they don't land on exactly the same spot.
	const FVector CamLoc = Camera.IsValid() ? Camera->GetComponentLocation() : BodyPos + FVector(0.f, 0.f, DesktopEyeHeight);
	const FRotator CamRot = Camera.IsValid() ? Camera->GetComponentRotation() : FRotator(DesktopPitch, DesktopYaw, 0.f);
	if (bAutoPilot && !AutoAim.IsZero())
	{
		OutStart = CamLoc;                              // the autopilot points its hook straight at the rock it chose
		OutDir = (AutoAim - CamLoc).GetSafeNormal();
		return;
	}
	const FVector Fwd = CamRot.Vector();
	const FVector Right = FRotationMatrix(CamRot).GetUnitAxis(EAxis::Y);
	OutStart = CamLoc + Fwd * 20.f;
	OutDir = (Fwd + Right * (Index == 0 ? -DesktopHookSpread : DesktopHookSpread)).GetSafeNormal();
}

// =====================================================================================
//  FindTarget: if this hook fired now, where would it stick? Returns false if nowhere.
// =====================================================================================
bool AGrappleRig::FindTarget(int32 Index, FVector& OutPoint, AActor** OutActor) const
{
	UWorld* World = GetWorld();
	FVector Start, Dir;
	GetAim(Index, Start, Dir);

	// Settings for the "ray trace" (an invisible laser): ignore the rig itself and the player's body.
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GrappleAim), true);
	Q.AddIgnoredActor(this);
	Q.AddIgnoredActor(Pawn.Get());

	// Attempt 1: fire an invisible laser straight ahead, up to MaxFireRange. Did it hit anything solid?
	FHitResult Hit;
	if (World->LineTraceSingleByChannel(Hit, Start, Start + Dir * MaxFireRange, ECC_Visibility, Q))
	{
		OutPoint = Hit.ImpactPoint;   // yes: the hook sticks exactly there
		if (OutActor) *OutActor = Hit.GetActor();
		return true;
	}

	// Attempt 2 (aim assist): missed everything? Look for the grapple rock closest to where
	// you're pointing, within a small cone (AimAssistDegrees), and snap to it.
	// "Cos" of an angle: 1 = pointing exactly at it, smaller = further off. Bigger is better.
	float BestCos = FMath::Cos(FMath::DegreesToRadians(AimAssistDegrees));
	bool bFound = false;
	for (const FAnchor& W : Anchors)
	{
		if (!W.Actor.IsValid())
		{
			continue;   // this rock was deleted: skip it
		}
		const FVector Origin = W.Centre;           // the rock's middle (worked out once, when it was added)
		const FVector To = Origin - Start;         // arrow from the hand to the rock
		const float Dist = To.Size();
		if (Dist < 100.f || Dist > MaxFireRange)
		{
			continue;   // too close or out of range
		}
		// Dot product = "how much do these two directions agree?" (1 = same way)
		const float C = FVector::DotProduct(To / Dist, Dir);
		if (C > BestCos)   // closer to where we're aiming than anything so far
		{
			// Aim at the rock's centre and use the first surface the laser hits, so the hook sits ON the rock.
			// (Fixed 23 Dec: if the laser hit nothing, the hook used to stick to the "centre" anyway.
			// A cave's centre is thin air, so you could end up hanging from nothing.)
			FHitResult H2;
			if (!World->LineTraceSingleByChannel(H2, Start, Origin, ECC_Visibility, Q))
			{
				continue;
			}
			OutPoint = H2.ImpactPoint;
			if (OutActor) *OutActor = H2.GetActor();
			BestCos = C;
			bFound = true;
		}
	}
	return bFound;
}

// =====================================================================================
//  FireHook: shoot hook 0 (left) or 1 (right).
// =====================================================================================
void AGrappleRig::FireHook(int32 Index)
{
	if (GetWorld()->GetTimeSeconds() < JammedUntil[Index])
	{
		Pulse(Index, 0.25f);   // a Snapjaw still has this hook in its teeth
		return;
	}
	FVector Point;
	AActor* Bitten = nullptr;   // what did the hook stick in?
	if (!FindTarget(Index, Point, &Bitten))
	{
		Pulse(Index, 0.15f);   // nothing in range: tiny buzz so you feel the miss
		return;
	}
	// Each hook costs a little gas. With an empty tank the launcher can't fire.
	const float HookCost = GasPerHook * GRSettings::GasDrainScale();
	if (Gas < HookCost)
	{
		Pulse(Index, 0.1f);   // a weak click: no gas
		return;
	}
	Gas -= HookCost;
	++HookChain;             // one more hook without touching down: the flow multiplier climbs

	FGrappleHook& H = Hooks[Index];
	H.bAttached = true;
	H.Anchor = Point;
	// The rope starts exactly as long as the distance to the anchor (no sudden yank),
	// but never shorter than the minimum.
	H.Length = FMath::Max(MinRopeLength, static_cast<float>(FVector::Dist(BodyCenter(), Point)) * RopeTakeUp);   // a bit shorter: pulls tight at once

	// VAULT CHECK: is the hook point well below you? Then find the top of what it bit, by
	// looking straight down onto it from 15 m above. If there's a flat-enough top, the rope
	// will carry you up and over onto it (see Simulate) instead of you hanging underneath.
	H.bVault = false;
	H.Stalled = H.PassedFor = H.SlackFor = 0.f;
	H.Tries = 0;
	H.bCounted = false;
	++Swings;
	if (Point.Z < BodyCenter().Z - VaultBelow)
	{
		FHitResult TopHit;
		FCollisionQueryParams Q(TEXT("GRVault"), true, this);
		if (Pawn.IsValid())
		{
			Q.AddIgnoredActor(Pawn.Get());
		}
		if (GetWorld()->LineTraceSingleByChannel(TopHit, Point + FVector(0.f, 0.f, 1500.f), Point - FVector(0.f, 0.f, 60.f), ECC_Visibility, Q)
			&& TopHit.ImpactNormal.Z > 0.6f && TopHit.ImpactPoint.Z > Point.Z - 20.f)
		{
			H.VaultTarget = TopHit.ImpactPoint + FVector(0.f, 0.f, BodyHalfHeight + 40.f);   // body centre, just above the top
			// Only if nothing is in the way. (2 Jan: it used to go for it even with rock in between, and left you hanging under the edge.)
			H.bVault = bOldFeel || ClearFor(BodyCenter(), H.VaultTarget, 40.f) > 0.9f;
		}
	}
	Pulse(Index, 0.7f);   // strong buzz: the hook has bitten
	if (IsArc() && !H.bVault)
	{
		H.Length = FMath::Max(MinRopeLength, static_cast<float>(FVector::Dist(BodyCenter(), Point)));   // no yank: the arc does the pulling
		ChooseArc(Index, Bitten);
		H.From = static_cast<float>(FVector::Dist(H.Pass, BodyCenter()));
		if (bGrounded)
		{
			Velocity.Z = FMath::Max(Velocity.Z, 420.0);   // standing on an island: hop, so your feet don't drag along the ground
			bGrounded = false;
		}
	}
	LeadHook = Index;
	if (bTestPlayer) UE_LOG(LogTemp, Display, TEXT("SWING hook %d on %s at %.1f m, me (%.0f, %.0f, %.0f), hook (%.0f, %.0f, %.0f)%s%s"), Index, Bitten ? *Bitten->GetName() : TEXT("?"), H.Length / 100.f,
		BodyCenter().X / 100, BodyCenter().Y / 100, BodyCenter().Z / 100, Point.X / 100, Point.Y / 100, Point.Z / 100, H.bVault ? TEXT(" VAULT") : TEXT(""), H.Line.Num() ? TEXT(" CAVE") : TEXT(""));
}

// =====================================================================================
//  THE ARC SWING (31 Dec 2026): carries you PAST the rock you hooked, not into it.
// =====================================================================================
// How much of the way from one point to another is open air, for something this wide?
// 1 = all of it, 0.3 = blocked after a third.
float AGrappleRig::ClearFor(const FVector& From, const FVector& To, float Radius) const
{
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRArcClear), false, this);
	if (Pawn.IsValid()) Q.AddIgnoredActor(Pawn.Get());
	const FVector Way = To - From;
	const float Long = static_cast<float>(Way.Size());
	if (Long < 1.f) return 1.f;
	auto Ball = [&](const FVector& A, const FVector& B, float Size, FHitResult& Out)
	{
		return GetWorld()->SweepSingleByChannel(Out, A, B, FQuat::Identity, ECC_Pawn, FCollisionShape::MakeSphere(Size), Q);
	};
	FHitResult H;
	if (!Ball(From, To, Radius, H)) return 1.f;
	if (!H.bStartPenetrating) return H.Distance / Long;
	// You're right up against something, so the big ball doesn't fit. Squeeze a small one (thinner than you)
	// out along the first 3 m, then carry on with the big one. (31 Dec: this used to just start looking 3 m
	// further on. That spot could be INSIDE the rock, where Unreal finds nothing solid, so it said "all clear"
	// and the rope pinned you to the wall.)
	const float Squeeze = FMath::Min(300.f, Long);
	const FVector Free = From + Way * (Squeeze / Long);
	if (Ball(From, Free, 25.f, H)) return H.bStartPenetrating ? 0.f : H.Distance / Long;
	if (Squeeze >= Long || !Ball(Free, To, Radius, H)) return 1.f;
	return (Squeeze + (H.bStartPenetrating ? 0.f : H.Distance)) / Long;
}

// Is this a cave? Then where do you fly in, and where is the main way out?
bool AGrappleRig::CaveDoors(const AActor* Cave, FVector& OutIn, FVector& OutOut)
{
	if (!Cave || !Cave->ActorHasTag(FName(TEXT("GRCave")))) return false;
	const UStaticMeshComponent* Rock = Cave->FindComponentByClass<UStaticMeshComponent>();
	bool bIn = false, bOut = false;
	for (const FName& Mark : Rock ? Rock->GetAllSocketNames() : TArray<FName>())
	{
		const FString Name = Mark.ToString();
		if (!bIn && Name.StartsWith(TEXT("Mouth"))) { OutIn = Rock->GetSocketLocation(Mark); bIn = true; }
		else if (!bOut && Name.StartsWith(TEXT("Exit"))) { OutOut = Rock->GetSocketLocation(Mark); bOut = true; }
	}
	return bIn && bOut;
}

// The middle of each cave's tunnel, measured from the Blender models (metres, before the cave is
// scaled up to fill its gap). The fork has two rows, one for each way out.
struct FCaveRow { const TCHAR* Mesh; TArray<FVector3f> Points; };
static const TArray<FCaveRow>& CaveRows()
{
	static const TArray<FCaveRow> Rows = {
		{ TEXT("Cave_SBend"), {{-26.8f,-3.1f,-0.1f}, {-23.4f,-0.9f,0.5f}, {-19.7f,0.8f,0.8f}, {-15.8f,1.7f,1.3f}, {-11.7f,1.9f,1.7f}, {-7.7f,1.2f,1.9f}, {-3.8f,-0.1f,1.9f}, {0.2f,-0.8f,1.7f}, {4.2f,-0.1f,1.8f}, {7.9f,1.6f,1.8f}, {11.8f,2.6f,1.6f}, {15.9f,2.0f,1.5f}, {19.7f,0.6f,1.3f}, {23.3f,-1.2f,0.9f}, {26.8f,-3.2f,0.0f}} },
		{ TEXT("Cave_Fork"), {{-29.8f,0.0f,0.2f}, {-25.8f,0.0f,0.7f}, {-21.7f,0.0f,0.9f}, {-17.7f,0.0f,1.0f}, {-13.6f,0.0f,1.0f}, {-9.6f,0.1f,1.2f}, {-5.7f,0.9f,1.6f}, {-2.2f,3.0f,1.9f}, {0.8f,5.7f,2.0f}, {3.9f,8.4f,2.0f}, {7.3f,10.5f,2.0f}, {10.9f,12.3f,2.1f}, {14.4f,14.5f,2.4f}, {17.9f,16.4f,2.8f}, {21.6f,18.0f,3.2f}, {25.3f,19.6f,3.3f}, {28.8f,21.6f,2.9f}} },
		{ TEXT("Cave_Fork"), {{-29.8f,0.0f,0.2f}, {-25.8f,0.0f,0.7f}, {-21.7f,0.0f,0.9f}, {-17.7f,0.0f,1.0f}, {-13.6f,-0.0f,1.0f}, {-9.6f,-0.1f,1.2f}, {-5.6f,-0.8f,1.4f}, {-2.0f,-2.5f,1.4f}, {1.4f,-4.7f,1.3f}, {4.6f,-7.2f,1.1f}, {7.9f,-9.6f,1.0f}, {11.3f,-11.7f,0.8f}, {14.8f,-13.7f,0.5f}, {18.4f,-15.6f,0.3f}, {21.9f,-17.6f,-0.1f}, {25.3f,-19.8f,-0.5f}, {28.8f,-21.7f,-1.1f}} },
		{ TEXT("Cave_Cavern"), {{-34.8f,0.2f,0.5f}, {-30.9f,0.5f,1.6f}, {-26.8f,0.5f,2.0f}, {-22.6f,0.5f,1.9f}, {-18.5f,0.5f,1.6f}, {-14.4f,0.5f,1.5f}, {-10.3f,0.3f,1.3f}, {-6.2f,0.1f,1.1f}, {-2.1f,0.0f,1.0f}, {2.0f,0.0f,1.0f}, {6.1f,0.0f,1.0f}, {10.2f,0.0f,1.0f}, {14.3f,0.0f,1.0f}, {18.5f,0.0f,1.1f}, {22.6f,0.0f,1.3f}, {26.7f,0.0f,1.5f}, {30.8f,0.0f,1.4f}, {34.8f,0.0f,0.6f}} },
		{ TEXT("Cave_Arch"), {{-15.8f,0.0f,0.2f}, {-11.3f,0.0f,0.7f}, {-6.8f,0.0f,1.0f}, {-2.3f,0.0f,1.0f}, {2.3f,0.0f,1.0f}, {6.8f,0.0f,1.0f}, {11.3f,0.0f,1.0f}, {15.8f,0.0f,0.4f}} },
		{ TEXT("Cave_Twist"), {{-32.3f,2.1f,-3.5f}, {-28.5f,0.6f,-2.5f}, {-24.6f,-0.8f,-1.7f}, {-20.6f,-1.9f,-0.9f}, {-16.4f,-2.4f,-0.1f}, {-12.4f,-2.0f,0.9f}, {-8.5f,-0.6f,1.8f}, {-4.6f,0.7f,2.7f}, {-0.5f,0.4f,3.4f}, {3.6f,-0.6f,4.1f}, {7.7f,-0.9f,4.9f}, {11.9f,-0.5f,5.5f}, {16.0f,0.4f,5.9f}, {20.1f,0.7f,6.5f}, {24.2f,0.1f,7.1f}, {28.3f,-0.9f,7.4f}, {32.3f,-2.4f,7.2f}} },
	};
	return Rows;
}

// How far along a row of points is the nearest spot to P? Also says how far away from the row P is.
float AGrappleRig::AlongLine(const TArray<FVector>& Line, const FVector& P, float& OutAway)
{
	float Best = 0.f, Walked = 0.f;
	OutAway = 1e9f;
	for (int32 k = 0; k + 1 < Line.Num(); ++k)
	{
		const FVector Near = FMath::ClosestPointOnSegment(P, Line[k], Line[k + 1]);
		const float Away = static_cast<float>(FVector::Dist(P, Near));
		if (Away < OutAway) { OutAway = Away; Best = Walked + static_cast<float>(FVector::Dist(Line[k], Near)); }
		Walked += static_cast<float>(FVector::Dist(Line[k], Line[k + 1]));
	}
	return Best;
}

// The point this many centimetres along the row. Past the end = the last point.
FVector AGrappleRig::PointOn(const TArray<FVector>& Line, float Along)
{
	for (int32 k = 0; k + 1 < Line.Num(); ++k)
	{
		const float Step = static_cast<float>(FVector::Dist(Line[k], Line[k + 1]));
		if (Along <= Step) return FMath::Lerp(Line[k], Line[k + 1], FMath::Max(0.f, Along) / FMath::Max(Step, 1.f));
		Along -= Step;
	}
	return Line.Num() ? Line.Last() : FVector::ZeroVector;
}

// Puts the rows into the world: same place, turn, size and mirroring as the cave itself. One row per way out.
void AGrappleRig::CavePaths(const AActor* Cave, TArray<TArray<FVector>>& Out)
{
	Out.Reset();
	if (!Cave || !Cave->ActorHasTag(FName(TEXT("GRCave")))) return;
	const UStaticMeshComponent* Rock = Cave->FindComponentByClass<UStaticMeshComponent>();
	if (!Rock || !Rock->GetStaticMesh()) return;
	const FString Name = Rock->GetStaticMesh()->GetName();
	for (const FCaveRow& Row : CaveRows())
	{
		if (!Name.EndsWith(Row.Mesh)) continue;
		TArray<FVector> World;
		for (const FVector3f& P : Row.Points)
		{
			// Unreal's left-right axis runs the opposite way to Blender's, hence the minus.
			World.Add(Rock->GetComponentTransform().TransformPosition(FVector(P.X, -P.Y, P.Z) * 100.0));
		}
		// Carry on 9 m (times the cave's size) past both openings, so you line up before the way in and let go clear of the way out.
		const double More = 900.0 * Cave->GetActorScale3D().X;
		World.Insert(World[0] + (World[0] - World[1]).GetSafeNormal() * More, 0);
		World.Add(World.Last() + (World.Last() - World[World.Num() - 2]).GetSafeNormal() * More);
		Out.Add(MoveTemp(World));
	}
}

// Which way through? If there are two ways out, you get the one you are in, or the one you are looking towards.
bool AGrappleRig::CaveLine(const AActor* Cave, const FVector& C, TArray<FVector>& Out) const
{
	Out.Reset();
	TArray<TArray<FVector>> Ways;
	CavePaths(Cave, Ways);
	const FVector Eyes = Camera.IsValid() ? Camera->GetForwardVector() : Velocity.GetSafeNormal();
	float Best = 1e9f;
	for (const TArray<FVector>& World : Ways)
	{
		float Away = 0.f;
		const float At = AlongLine(World, C, Away);
		const float Score = Away - 400.f * static_cast<float>(FVector::DotProduct(Eyes, (PointOn(World, At + 3000.f) - C).GetSafeNormal()));
		if (Score < Best) { Best = Score; Out = World; }
	}
	return Out.Num() > 1;
}

// Which cave are you inside? (Close enough to the middle of its tunnel to be between its walls.)
const AActor* AGrappleRig::CaveAround(const FVector& C) const
{
	TArray<FVector> Row;
	for (const FAnchor& A : Anchors)
	{
		if (!A.Actor.IsValid() || FVector::DistSquared(A.Centre, C) > FMath::Square(A.Radius) || !CaveLine(A.Actor.Get(), C, Row)) continue;
		float Away = 0.f;
		AlongLine(Row, C, Away);
		if (Away < 750.f * static_cast<float>(A.Actor->GetActorScale3D().X)) return A.Actor.Get();
	}
	return nullptr;
}

// Where to fly next on the way through a cave. Never a point with rock in between:
//  1. the furthest bit of tunnel you could fly straight to;
//  2. if you can't see any of it (you're round the side of the cave), a stepping stone: an open spot
//     you CAN reach, from which the tunnel is in sight. Says false if there is neither.
bool AGrappleRig::AimThroughCave(FGrappleHook& H, const FVector& C) const
{
	float Away = 0.f;
	const float At = AlongLine(H.Line, C, Away), Long = AlongLine(H.Line, H.Line.Last(), Away);
	// Nearly out (the last quarter)? Then only ever forwards. (1 Jan: a rock hung just outside an exit, so the nearest open
	// spot was BEHIND you. The rope took you back in, then out again, for 18 minutes.)
	const bool bNearlyOut = At > 0.75f * Long;
	for (float S = FMath::Min(At + 1800.f, Long); S >= FMath::Max(bNearlyOut ? At + 150.f : At - 2500.f, 0.f); S -= 250.f)
	{
		const FVector P = PointOn(H.Line, S);
		if (ClearFor(C, P, 110.f) > 0.97f) { H.Pass = P; H.bDetour = false; return true; }
	}
	if (H.bDetour && FVector::DistSquared(H.Pass, C) > FMath::Square(300.0)) return true;   // still on the way to the last stepping stone
	// Already beside the cave rather than in front of it? Then carry on past it, towards its far end, instead of going back.
	const bool bBeside = At > 0.3f * Long;
	const FVector End = H.Line.Last();
	float Best = 1e9f;
	const double ToEnd = FVector::Dist(C, End);
	for (const float Far : { 500.f, 1000.f, 2000.f, 3200.f })
	{
		if (Far < 600.f && !bNearlyOut) continue;                              // the short step is only for squeezing round something at the way out
		for (int32 Turn = 0; Turn < 12; ++Turn)
		{
			for (const float Up : { -50.f, -20.f, 10.f, 40.f, 75.f })
			{
				const FVector Stone = C + FRotator(Up, Turn * 30.f, 0.f).Vector() * Far;
				if (bNearlyOut && FVector::Dist(Stone, End) > ToEnd + 200.0) continue;                            // not back into the tunnel
				if (ClearFor(C, Stone, 110.f) < 0.97f) continue;
				const float TooLow = 3.f * FMath::Max(0.f, static_cast<float>(H.Line[0].Z - 2500.0 - Stone.Z));   // sinking away underneath is no good
				float Cost = (bBeside ? 0.f : 30000.f) + Far * 0.35f + static_cast<float>(FVector::Dist(Stone, End)) + TooLow;
				if (Cost - 2500.f < Best && ClearFor(Stone, End, 110.f) > 0.97f) Cost -= 2500.f;                  // even better if the far end is in sight from there
				if (Cost < Best) { Best = Cost; H.Pass = Stone; H.bDetour = true; }
				if (bBeside) continue;
				for (int32 k = 0; k < 8; ++k)
				{
					const float S = FMath::Clamp(At + 1500.f - k * 700.f, 0.f, Long);
					const FVector P = PointOn(H.Line, S);
					const float Round = Far + static_cast<float>(FVector::Dist(Stone, P)) - S * 0.6f + TooLow;       // short way round, and well along the tunnel
					if (Round >= Best || ClearFor(Stone, P, 110.f) < 0.97f) continue;
					Best = Round; H.Pass = Stone; H.bDetour = true;
					break;
				}
			}
		}
	}
	return Best < 1e8f;
}

// Tries 28 ways past the hook (four depths underneath, each straight on or to either side), checks
// each for rock on the way in and on the way out, and keeps the best.
void AGrappleRig::ChooseArc(int32 Index, const AActor* Bitten)
{
	FGrappleHook& H = Hooks[Index];
	const FVector C = BodyCenter();
	FVector Fwd = H.Anchor - C;
	const float Far = static_cast<float>(Fwd.Size());
	Fwd.Z = 0.0;
	if (Fwd.SizeSquared() < 100.0) Fwd = FVector(Velocity.X, Velocity.Y, 0.0);                       // hooked straight above: carry on the way we're going
	if (Fwd.SizeSquared() < 100.0 && Camera.IsValid()) Fwd = Camera->GetForwardVector() * FVector(1.0, 1.0, 0.0);
	Fwd = Fwd.GetSafeNormal();
	const FVector Side(-Fwd.Y, Fwd.X, 0.0);
	const float Going = static_cast<float>(FVector::DotProduct(Velocity + MoveInput * 600.f, Side));  // which side are you already drifting to (or steering to with A / D)?
	const float BestDrop = FMath::Clamp(0.3f * Far, 450.f, 1000.f);
	H.bPassed = false;
	H.bOver = H.Anchor.Z < C.Z - 100.0;                                                              // a hook below you: go over the top of it
	float Best = -1e9f;
	// CAVES, first choice: fly along the middle of the tunnel (see the "through a cave" part of Simulate).
	H.Line.Reset();
	H.Stalled = 0.f;
	const AActor* Cave = Bitten && Bitten->ActorHasTag(FName(TEXT("GRCave"))) ? Bitten : CaveAround(C);
	TArray<FVector> Row;
	if (CaveLine(Cave, C, Row))
	{
		float Away = 0.f;
		const float At = AlongLine(Row, C, Away), Left = AlongLine(Row, Row.Last(), Away) - At;
		H.Line = Row;
		H.bDetour = false;
		H.LookAgain = 0.f;
		if (Left > 600.f && AimThroughCave(H, C)) return;                // more tunnel to go, and a clear way to it
		H.Line.Reset();                                                  // no: swing past it like any other rock
	}
	// CAVES: hook any part of one from outside and the rope carries you in through its mouth. (Before,
	// you ended up pinned to the outside of it.) The mouth and exits are markers made in Blender.
	FVector In, WayOut;
	if (CaveDoors(Bitten, In, WayOut))
	{
		const FVector Through = (WayOut - In).GetSafeNormal();
		if (FVector::DotProduct(In - C, Through) > 200.0)
		{
			H.Pass = In + Through * 300.0;
			if (ClearFor(C, H.Pass, 90.f) > 0.9f) return;
			H.Pass = In - Through * 500.0;                       // can't see the way in from here: get in front of it first
			if (ClearFor(C, H.Pass, 90.f) > 0.9f) return;
		}
	}
	for (const float Drop : { 450.f, 700.f, 1000.f, 1350.f })
	{
		for (const float Aside : { 0.f, 300.f, -300.f, 600.f, -600.f, 900.f, -900.f })
		{
			const FVector P = H.Anchor + FVector(0.0, 0.0, H.bOver ? Drop * 0.7 : -Drop) + Side * Aside + Fwd * 120.0;
			const FVector Out = P + Fwd * 1500.0 + FVector(0.0, 0.0, 350.0);
			const float Score = ClearFor(C, P, 110.f) * 6.f + ClearFor(P, Out, 110.f) * 4.f
				- FMath::Abs(Aside) / 700.f - FMath::Abs(Drop - BestDrop) / 900.f + (Aside * Going > 0.f ? 0.4f : 0.f);
			if (Score > Best) { Best = Score; H.Pass = P; }
		}
	}
}

// How hard the rope is holding you, in newtons: the force that bends you round the hook (mass x speed squared / rope length)
// plus the part of your weight that hangs on it. Light at the top, heaviest at the bottom. The controllers rumble with it.
float AGrappleRig::SwingLoad(const FGrappleHook& H, const FVector& C) const
{
	const FVector D = H.Anchor - C;
	const double Long = FMath::Max(300.0, D.Size());
	const FVector N = D / Long;
	const double Out = FVector::DotProduct(Velocity, N);
	const double Round = FMath::Max(0.0, Velocity.SizeSquared() - Out * Out) / Long;
	return static_cast<float>(PlayerMass * (Round + FMath::Max(0.0, N.Z) * Gravity) / 100.0);
}

bool AGrappleRig::bOldFeel = false;
int32 AGrappleRig::Whirls = 0;
int32 AGrappleRig::CaveHangs = 0;
int32 AGrappleRig::LedgeHangs = 0;
int32 AGrappleRig::Swings = 0;
void AGrappleRig::UseOldFeel()
{
	ArcTopSpeed = 2300.f; ArcPull = 1700.f; ArcSteer = 2.6f; ArcLift = 0.55f; FlingBoost = 1.06f; FlingUp = 260.f; DodgeStrength = 7.f;
	MaxArcAccel = 4200.f; Gravity = 980.f; AirDragPerSecond = 0.06f; MaxSpeed = 4500.f; CaveSpeed = 1700.f;
}

// Let go of a rope. If it has carried you through the bottom of the arc, you keep your speed and a bit more.
void AGrappleRig::LetGo(int32 Index)
{
	if (Hooks[Index].bAttached && IsArc() && Hooks[Index].bPassed && Velocity.Z > -200.0)
	{
		Velocity *= FlingBoost;
		Velocity.Z += FlingUp;
		Pulse(Index, 0.35f);
	}
	ReleaseHook(Index);
}

// Let go of a hook: from now on that rope no longer holds you.
void AGrappleRig::ReleaseHook(int32 Index)
{
	if (bTestPlayer && Hooks[Index].bAttached) UE_LOG(LogTemp, Display, TEXT("SWING off %d after %.2f s of hold, me (%.0f, %.0f, %.0f) speed %.1f%s"), Index, AutoHold, BodyCenter().X / 100, BodyCenter().Y / 100, BodyCenter().Z / 100, Velocity.Size() / 100, Hooks[Index].bPassed ? TEXT(" passed") : TEXT(""));
	Hooks[Index].bAttached = false;
	Hooks[Index].bVault = false;
	Hooks[Index].bPassed = false;
}

// =====================================================================================
//  Pulse: vibrate a VR controller for 0.08 seconds. Amplitude: 0 = nothing, 1 = full.
// =====================================================================================
// Vines: for each one, a quick "is it anywhere near the path?" test against a sphere round
// the whole vine, then the exact test (AGRVine::TrySnap) only for the few that are close.
// A snap gives both hands a light buzz, so you feel it tear.
void AGrappleRig::SnapVines(const FVector& From, const FVector& To)
{
	const float Reach = BodyRadius * 1.2f;   // the body plus a little: vines are thin
	for (const TWeakObjectPtr<AGRVine>& Weak : Vines)
	{
		AGRVine* Vine = Weak.Get();
		if (!Vine || Vine->IsSnapped())
		{
			continue;
		}
		const FVector C = Vine->BoundsCentre();
		const float R = Vine->BoundsRadius() + Reach;
		if (FMath::PointDistToSegmentSquared(C, From, To) > R * R)
		{
			continue;   // nowhere near
		}
		if (Vine->TrySnap(From, To, Reach, Velocity))
		{
			Pulse(0, 0.35f);
			Pulse(1, 0.35f);
		}
	}
}

void AGrappleRig::AddVine(AGRVine* Vine)
{
	Vines.Add(Vine);
}

// Remember a grapple rock, and where its middle is. (Working out an actor's size is slowish,
// and aim assist looks through every rock for both hands every frame, so it's done once here.)
void AGrappleRig::AddAnchor(AActor* Anchor)
{
	if (!Anchor)
	{
		return;
	}
	FVector Origin, Extent;
	Anchor->GetActorBounds(true, Origin, Extent);
	FAnchor A;
	A.Actor = Anchor;
	A.Centre = Origin;
	A.Radius = static_cast<float>(Extent.Size());
	Anchors.Add(A);
}

// VR only: darken the edges of the view as you speed up (see "VR comfort" in the .h).
// (On desktop the weapons own the vignette, for the sniper scope.)
void AGrappleRig::UpdateComfort(float DeltaSeconds)
{
	UCameraComponent* Eyes = Camera.Get();
	if (!bVR || !Eyes)
	{
		return;
	}
	const float Fast = FMath::Clamp((static_cast<float>(Velocity.Size()) - VignetteStartSpeed) / FMath::Max(1.f, VignetteFullSpeed - VignetteStartSpeed), 0.f, 1.f);
	VignetteNow = FMath::FInterpTo(VignetteNow, bSpeedVignette ? Fast * VignetteStrength : 0.f, DeltaSeconds, 4.f);   // eases in and out, never pops
	Eyes->PostProcessSettings.bOverride_VignetteIntensity = true;
	Eyes->PostProcessSettings.VignetteIntensity = VignetteNow;
}

// Small "getters" the weapons use (see GrappleRig.h). They live here, not in the .h,
// because only this file knows the full camera and player-controller types.
UCameraComponent* AGrappleRig::GetEyes() const { return Camera.Get(); }
USceneComponent* AGrappleRig::GetHand(int32 Index) const { return (Index == 0 || Index == 1) ? Hands[Index].Get() : nullptr; }
APlayerController* AGrappleRig::GetPlayerController() const { return PC.Get(); }

void AGrappleRig::Pulse(int32 Index, float Amplitude)
{
	APlayerController* P = PC.Get();
	if (!bVR || !P)
	{
		return;   // no controllers to vibrate on desktop
	}
	const EControllerHand Hand = Index == 0 ? EControllerHand::Left : EControllerHand::Right;
	P->SetHapticsByValue(0.6f, Amplitude, Hand);   // start vibrating
	PulseUntil[Index] = GetWorld()->GetTimeSeconds() + 0.08f;   // FeelRopeTension leaves this hand alone until then
	// Set a timer to switch the vibration off again after 0.08 seconds.
	FTimerHandle Handle;
	TWeakObjectPtr<APlayerController> WeakPC = P;
	GetWorldTimerManager().SetTimer(Handle, [WeakPC, Hand]()
	{
		if (WeakPC.IsValid())
		{
			WeakPC->SetHapticsByValue(0.f, 0.f, Hand);
		}
	}, 0.08f, false);
}

// =====================================================================================
//  Respawn: put the player back at the start, standing still, hooks off, full gas.
// =====================================================================================
void AGrappleRig::Respawn()
{
	BodyPos = RespawnPoint + FVector(0.f, 0.f, 20.f);   // 20 cm above the spawn so we don't start inside the ground
	BodyPosBefore = ShownPos = BodyPos;                 // no sliding from the old place to the new one
	Velocity = FVector::ZeroVector;
	for (int32 i = 0; i < 2; ++i)
	{
		ReleaseHook(i);                                 // lets go AND forgets a half-finished vault
	}
	bGrounded = false;
	bClimbing = false;                                  // not still "climbing" the wall you left behind
	WallContactTime = -100.f;
	HookChain = 0;
	Gas = GasMax;
	++Falls;                                            // the spawner sees this change and ends the run
}

// =====================================================================================
//  Tick: the heartbeat. Runs every frame.
// =====================================================================================
void AGrappleRig::Tick(float DeltaSeconds)
{
	Super::Tick(DeltaSeconds);
	if (!EnsurePlayer())
	{
		return;   // no player yet
	}

	// Did something else move the player (e.g. the VR template's teleport)? If the player is
	// more than 60 cm from where we left them, accept the new position and start fresh.
	const FVector Now = Pawn->GetActorLocation();
	if (FVector::DistSquared(Now, LastSetLocation) > FMath::Square(60.f))
	{
		BodyPos = BodyPosBefore = ShownPos = Now;
		Velocity = FVector::ZeroVector;
		ReleaseHook(0);
		ReleaseHook(1);
	}

	if (TestTimeLeft > 0.f)
	{
		// A scripted test is running: ignore the controllers/mouse so every run is identical.
		MoveInput = FVector::ZeroVector;
		bBoost = false;
		bReel[0] = bTestReel;
		bReel[1] = false;
	}
	else
	{
		ReadInput(DeltaSeconds);
	}

	// FIXED-STEP PHYSICS
	// Frames can be uneven (11 ms, then 14 ms...). Physics is more stable if it always moves
	// in identical small steps, so we save up the frame time in a "bucket" (Accumulator) and
	// run as many 1/120 s steps as fit. Leftover time waits for next frame.
	// The bucket is capped at 0.1 s, so a big hitch can't launch the player across the map.
	const float Step = 1.f / 120.f;   // same fixed step as the physics bench
	FVector CentreBefore = BodyCenter();         // remembered so we know the path the body took (vines)
	Accumulator = FMath::Min(Accumulator + DeltaSeconds, 0.1f);
	while (Accumulator >= Step)
	{
		const FVector VelocityBefore = Velocity;
		BodyPosBefore = BodyPos;
		Simulate(Step);
		Accumulator -= Step;
		if (TestTimeLeft > 0.f && TestName.StartsWith(TEXT("perf")))
		{
			TestTimeLeft -= Step;            // perf test: just count down (frames are recorded below)
			if (TestTimeLeft <= 0.f)
			{
				EndTest();
			}
		}
		else if (TestTimeLeft > 0.f)
		{
			// During a test, record EVERY physics step (not every frame), so the data lines up
			// step-for-step with the offline model. "Felt" acceleration = the change in velocity
			// minus gravity's share, because your inner ear can't feel gravity while falling.
			const FVector Felt = (Velocity - VelocityBefore) / Step + FVector(0.f, 0.f, Gravity);
			TestPeakFeltG = FMath::Max(TestPeakFeltG, static_cast<float>(Felt.Size() / Gravity));
			if (Hooks[0].bAttached)
			{
				TestMaxStretch = FMath::Max(TestMaxStretch,
					static_cast<float>(FVector::Dist(BodyCenter(), Hooks[0].Anchor)) - Hooks[0].Length);
			}
			RecordTelemetry(Step);
			RopeTension[0] = RopeTension[1] = 0.f;   // each recorded step shows only its own pull
			TestTimeLeft -= Step;
			if (TestTimeLeft <= 0.f)
			{
				EndTest();
			}
		}
	}

	if (BodyPos.Z < KillZ)
	{
		Respawn();   // fell into the mist
		CentreBefore = BodyCenter();   // you didn't FLY back to the start: don't snap the vines in between
	}
	// Flow: standing on the ground for more than a third of a second ends the chain. A quick
	// touch-and-go (landing and hooking straight off again) keeps it.
	GroundedFor = bGrounded ? GroundedFor + DeltaSeconds : 0.f;
	if (GroundedFor > 0.35f)
	{
		HookChain = 0;
	}

	// Actually move the player's body. We show a point BETWEEN the last two physics steps
	// (see "SMOOTH MOTION" in the .h): Accumulator / Step says how far into the next step we are.
	ShownPos = FMath::Lerp(BodyPosBefore, BodyPos, static_cast<double>(FMath::Clamp(Accumulator / Step, 0.f, 1.f)));
	Pawn->SetActorLocation(ShownPos, false, nullptr, ETeleportType::TeleportPhysics);
	LastSetLocation = Pawn->GetActorLocation();

	// Every couple of seconds, forget rocks and vines the endless run has cleared away.
	AnchorTidyIn -= DeltaSeconds;
	if (AnchorTidyIn <= 0.f)
	{
		AnchorTidyIn = 2.f;
		Anchors.RemoveAllSwap([](const FAnchor& A) { return !A.Actor.IsValid(); });
		Vines.RemoveAllSwap([](const TWeakObjectPtr<AGRVine>& V) { return !V.IsValid(); });
	}
	SnapVines(CentreBefore, BodyCenter());   // flew through a vine? it breaks

	UpdateBody();                        // body follows your eyes, plays idle / run / air
	UpdateVisuals();
	FeelRopeTension();                   // VR: vibrate the controllers by how hard each rope pulls
	UpdateWind(DeltaSeconds);            // wind sound follows your speed
	UpdateComfort(DeltaSeconds);         // VR: darker edges at speed
	if (TestName.StartsWith(TEXT("perf")))
	{
		TestFrameTimes.Add(DeltaSeconds);    // perf test: remember how long this frame took
	}
	if (TestTimeLeft <= 0.f || TestName.StartsWith(TEXT("perf")))
	{
		RecordTelemetry(DeltaSeconds);   // normal play: write down this frame for the test log
	}
	RopeTension[0] = RopeTension[1] = 0.f;   // measured afresh every frame
}

// =====================================================================================
//  Simulate: ONE small physics step of Dt seconds (1/120 s). See "THE BIG IDEA" at the top.
// =====================================================================================
void AGrappleRig::Simulate(float Dt)
{
	const bool bAnyHook = Hooks[0].bAttached || Hooks[1].bAttached;
	const FVector C = BodyCenter();   // where the body is right now
	const bool bArc = IsArc();        // the new curved swing, or the old straight pull?
	float StepTension[2] = {0.f, 0.f};   // how hard each rope pulls during THIS step (newtons), added up below

	if (bGrounded && !bAnyHook)
	{
		// ---- On the ground, no hooks: walking ----
		// Smoothly change speed toward the WASD direction (FInterpTo = "ease toward", 10 = how quickly).
		const FVector Wish = MoveInput * WalkSpeed;
		Velocity.X = FMath::FInterpTo(static_cast<float>(Velocity.X), static_cast<float>(Wish.X), Dt, 10.f);
		Velocity.Y = FMath::FInterpTo(static_cast<float>(Velocity.Y), static_cast<float>(Wish.Y), Dt, 10.f);
		Velocity.Z = FMath::Max(Velocity.Z, 0.0);                       // don't sink into the floor
		if (bRefillOnGround)
		{
			Gas = FMath::Min(GasMax, Gas + GasRegenPerSecond * Dt);     // refill gas while standing (not in Endless)
		}
	}
	else
	{
		// ---- In the air (or swinging) ----
		Velocity.Z -= Gravity * Dt;                  // STEP 1a: gravity pulls you down
		Velocity -= Velocity * AirDragPerSecond * Dt; // STEP 1b: air drag slows you slightly
		Velocity += MoveInput * 300.f * Dt;          // a little steering with WASD (desktop)

		// SWING EXAGGERATION: while a rope is tight, add a little extra gravity, but only the
		// part that points ALONG the swing (sideways to the rope). Pulling along the rope would
		// just stretch it; pulling along the swing makes each arc faster and bigger.
		if (SwingExaggeration != 1.f && !bArc)
		{
			for (int32 i = 0; i < 2; ++i)
			{
				const FGrappleHook& H = Hooks[i];
				const FVector D = C - H.Anchor;
				const float Dist = D.Size();
				if (H.bAttached && Dist >= H.Length - 5.f && Dist > KINDA_SMALL_NUMBER)   // rope tight
				{
					const FVector N = D / Dist;                                                  // along the rope
					const FVector Extra(0.f, 0.f, -Gravity * (SwingExaggeration - 1.f));         // the extra gravity
					Velocity += (Extra - N * FVector::DotProduct(Extra, N)) * Dt;               // keep only the sideways part
					break;                                                                       // once, even with two hooks
				}
			}
		}
	}

	// CLIMB AND KICK OFF (see the settings in GrappleRig.h). bBoost = the jump/boost button
	// is held while in the air.
	// (Fixed 23 Dec: climbing used to switch bBoost itself off to save gas. But the button is
	// only read once a FRAME and this runs once a STEP, so on any frame with two steps the
	// second one thought you'd let go and kicked you off the wall. Now the button is left alone
	// and a separate "burn gas this step" flag is used.)
	bool bBurnGas = bBoost;
	{
		const float Now = GetWorld()->GetTimeSeconds();
		const bool bOnWall = !bGrounded && Now - WallContactTime < WallGrace;
		const FVector Look = Camera.IsValid() ? Camera->GetForwardVector() : Pawn->GetActorForwardVector();
		if (bOnWall && bBoost)
		{
			if (!bClimbing)
			{
				Pulse(0, 0.35f);   // a little bump in both hands as you grab on
				Pulse(1, 0.35f);
			}
			bClimbing = true;
			// "Up the wall": straight up, flattened onto the wall's surface (so slanted rock
			// is climbed along its slope), plus a gentle press into the rock to stay on it.
			const FVector UpAlong = (FVector::UpVector - WallNormal * FVector::DotProduct(FVector::UpVector, WallNormal)).GetSafeNormal();
			const FVector Sideways = MoveInput - WallNormal * FVector::DotProduct(MoveInput, WallNormal);   // A/D shuffle along it
			Velocity = UpAlong * ClimbSpeed + Sideways * 200.f - WallNormal * 60.f;
			bBurnGas = false;   // climbing uses no gas
		}
		else if (bClimbing)
		{
			bClimbing = false;
			if (!bBoost)
			{
				// Let go: KICK OFF, away from the wall and up, leaning the way you look.
				FVector LookFlat(Look.X, Look.Y, 0.f);
				LookFlat = LookFlat.GetSafeNormal();
				if (FVector::DotProduct(LookFlat, WallNormal) < -0.2f)
				{
					LookFlat = FVector::ZeroVector;   // looking INTO the wall: just kick straight out
				}
				const FVector Out = (WallNormal + LookFlat * 0.8f).GetSafeNormal();
				Velocity = Out * WallKickSpeed + FVector(0.f, 0.f, WallKickUp);
				KickAnimUntil = Now + 0.6f;
				Pulse(0, 0.7f);
				Pulse(1, 0.7f);
			}
			else
			{
				// Still holding but the wall ended under you: you reached the top. Pull over the edge.
				Velocity = -WallNormal * 380.f + FVector(0.f, 0.f, 320.f);
			}
		}
	}

	const FVector BeforeRope = Velocity;   // (comfort: used below to limit how hard the rope can push)

	// Gas boost: push in the direction the camera is looking, while there's gas left.
	if (bBurnGas && Gas > 0.f && !bGrounded)
	{
		const FVector Dir = Camera.IsValid() ? Camera->GetForwardVector() : Pawn->GetActorForwardVector();
		Velocity += Dir * BoostAccel * Dt;
		if (!bOldFeel) Velocity.Z += Gravity * 0.35f * Dt;   // the jets also carry a third of your weight
		Gas = FMath::Max(0.f, Gas - GasUsePerSecond * GRSettings::GasDrainScale() * Dt);
	}

	// Reeling in: shorten the rope, and tug the player toward the anchor. The rope ALWAYS
	// pulls you toward where you hooked (Naomi, 14 Nov). The reel burns gas; with an empty
	// tank it still pulls, but only at EmptyPullStrength (half speed), so gas still matters.
	const float ReelPower = Gas > 0.f ? 1.f : EmptyPullStrength;   // 1 = full pull, less when the tank is empty
	bool bVaultDone[2] = {false, false};
	const bool bAnyReel = (Hooks[0].bAttached && bReel[0]) || (Hooks[1].bAttached && bReel[1]);
	if (bAnyReel && Gas > 0.f)
	{
		Gas = FMath::Max(0.f, Gas - GasReelPerSecond * GRSettings::GasDrainScale() * Dt);
	}
	for (int32 i = 0; i < 2; ++i)
	{
		FGrappleHook& H = Hooks[i];
		if (H.bAttached && bReel[i] && H.bVault)
		{
			// VAULT: fly to just above the top of what you hooked, then let go and land on it.
			const FVector ToTop = H.VaultTarget - C;
			const float D = ToTop.Size();
			// Hardly moving? You're caught under the edge: let go rather than hang there.
			H.Stalled = Velocity.SizeSquared() < 245.0 * 245.0 ? H.Stalled + Dt : 0.f;
			if (H.Stalled > 1.f && !H.bCounted) { H.bCounted = true; ++LedgeHangs; }
			if (H.Stalled > 0.45f && !bOldFeel) { bVaultDone[i] = true; continue; }
			// Keep the rope long enough that it never drags you below the top.
			H.Length = FMath::Max(H.Length, static_cast<float>(FVector::Dist(H.VaultTarget, H.Anchor)));
			// Steer toward the top: faster when far, easing off as you arrive. A little lift
			// while you're still below it makes the path arc up and over the edge.
			const FVector Want = (ToTop.GetSafeNormal() * FMath::Clamp(D * 2.2f, 500.f, 1800.f) + FVector(0.f, 0.f, ToTop.Z > 0.f ? 250.f : 0.f)) * ReelPower;
			Velocity = FMath::VInterpTo(Velocity, Want, Dt, 4.5f);
			Velocity.Z += Gravity * Dt;   // cancel this frame's gravity while the rope carries you
			StepTension[i] += PlayerMass * ReelPullAccel / 100.f;
			if (D < 110.f)
			{
				bVaultDone[i] = true;     // arrived: let go below so you drop the last bit onto the top
			}
			continue;
		}
		if (H.bAttached && bArc && bReel[i])
		{
			const FVector D = C - H.Anchor;
			const float Dist = static_cast<float>(D.Size());
			if (i != LeadHook && Hooks[LeadHook].bAttached)
			{
				H.Length = FMath::Max(H.Length, Dist);   // two ropes: the newest one steers, the other pays out so they never fight
				continue;
			}
			if (H.Line.Num() > 1)
			{
				// THROUGH A CAVE: the rope carries you along the middle of the tunnel, round its bends. You
				// always aim for the furthest point ahead that you could fly straight to without touching.
				H.LookAgain -= Dt;
				if (H.LookAgain <= 0.f) { H.LookAgain = 0.05f; AimThroughCave(H, C); }                  // 20 times a second is plenty
				const float Slow = FVector::DistSquared(H.Pass, C) < FMath::Square(600.0) ? 0.6f : 1.f;   // a point close by: go gently
				const FVector U = (H.Pass - C).GetSafeNormal();
				const float Along = static_cast<float>(FVector::DotProduct(Velocity, U));
				const float Want = FMath::Max(700.f, CaveSpeed * Slow * FMath::Lerp(0.6f, 1.f, ReelPower));
				Velocity += U * FMath::Clamp((Want - Along) * 2.f, -900.f, ArcPull * ReelPower) * Dt;
				Velocity -= (Velocity - U * FVector::DotProduct(Velocity, U)) * FMath::Min(1.f, ArcSteer * 1.6f * Dt);   // lined up more firmly than outside
				Velocity.Z += Gravity * Dt;                              // the rope takes your weight
				H.Length = FMath::Max(MinRopeLength, Dist);              // and never drags you back
				StepTension[i] += bOldFeel ? PlayerMass * ArcPull * ReelPower / 100.f : SwingLoad(H, C);
				// Pressed against the rock and hardly moving: let go rather than hang there.
				H.Stalled = Velocity.SizeSquared() < 200.0 * 200.0 ? H.Stalled + Dt : 0.f;
				if (H.Stalled > 1.f && !H.bCounted) { H.bCounted = true; ++CaveHangs; }
				if (H.Stalled > 0.7f && !bOldFeel) { H.Stalled = 0.f; H.Line.Reset(); bVaultDone[i] = true; continue; }
				if (FVector::DistSquared(C, H.Line.Last()) < FMath::Square(500.0)) { H.bPassed = true; bVaultDone[i] = true; }   // out the far end: fling
				else if (bAutoLetGo && FVector::DotProduct(D / FMath::Max(Dist, 1.f), U) > 0.7) bVaultDone[i] = true;             // the hook is behind you now: time for the next one
				continue;
			}
			const float PassLength = FMath::Max(500.f, static_cast<float>(FVector::Dist(H.Pass, H.Anchor)));   // rope length at the bottom of the arc
			const FVector ToPass = H.Pass - C;
			const float Far = static_cast<float>(ToPass.Size());
			if (!H.bPassed && (Far < 260.f || (Far < 900.f && FVector::DotProduct(ToPass, Velocity) < 0.0)))
			{
				H.bPassed = true;      // through the gap: now the rope swings you up the far side
				H.PassedWay = FVector(Velocity.X, Velocity.Y, 0.0).GetSafeNormal();
				if (!bOldFeel && CaveAround(C))
				{
					// That gap was a cave's mouth: from here on the rope follows the tunnel. (2 Jan: it used to leave you
					// on a loose rope as long as the cave, which did nothing until you let go yourself.)
					ChooseArc(i, nullptr);
					H.From = static_cast<float>(FVector::Dist(H.Pass, C));
					if (H.Line.Num() > 1) continue;
					H.bPassed = true;  // no tunnel after all: carry on as before
				}
			}
			// Hardly moving for half a second? Something is in the way: look for another way past from here.
			H.Stalled = Velocity.SizeSquared() < 300.0 * 300.0 ? H.Stalled + Dt : 0.f;
			if (H.Stalled > 0.5f)
			{
				H.Stalled = 0.f;
				if (++H.Tries > 2 && !bOldFeel) { bVaultDone[i] = true; continue; }   // tried twice and still stuck: let go
				ChooseArc(i, nullptr);
				H.From = static_cast<float>(FVector::Dist(H.Pass, C));
				if (H.Line.Num() > 1) continue;                                       // it found a tunnel instead: that is steered further up
			}
			if (!H.bPassed)
			{
				// THE WAY IN: pulled towards the open gap, lined up with it, sinking a little so it curves.
				const FVector U = ToPass / FMath::Max(Far, 1.f);
				const float Along = static_cast<float>(FVector::DotProduct(Velocity, U));
				float Want, Grip;
				if (bOldFeel)
				{
					Want = FMath::Max(Along, FMath::Min(ArcTopSpeed * FMath::Lerp(0.6f, 1.f, ReelPower), 700.f + Far * 0.9f));
					Grip = 3.f;
				}
				else
				{
					// WEIGHT: Down = how far down the swing you are, 0 at the top and 1 at the bottom. The speed it aims for
					// climbs with it, gently at both ends. That change of speed is what your body reads as weight.
					const float Down = 1.f - FMath::Min(1.f, Far / FMath::Max(600.f, H.From));
					Want = FMath::Max(Along * 0.985f, ArcTopSpeed * FMath::Lerp(0.6f, 1.f, ReelPower) * FMath::Lerp(ArcSlowStart, 1.f, Down * Down * (3.f - 2.f * Down)));
					Grip = 4.5f;
				}
				Velocity += U * FMath::Min((Want - Along) * Grip, ArcPull * ReelPower) * Dt;
				Velocity -= (Velocity - U * FVector::DotProduct(Velocity, U)) * FMath::Min(1.f, ArcSteer * Dt);
				Velocity.Z += Gravity * ArcLift * Dt;
				H.Length = FMath::Min(H.Length, FMath::Max(Dist, PassLength));
				H.Length = FMath::Max(H.Length - 300.f * Dt, FMath::Max(PassLength, Dist - ReelStallStretch));
				StepTension[i] += bOldFeel ? PlayerMass * ArcPull * ReelPower / 100.f : SwingLoad(H, C);
			}
			else
			{
				// THE WAY OUT: a true swing on a rope of fixed length, kept lively, let go at the top.
				H.Length = PassLength;
				const FVector N = D / FMath::Max(Dist, 1.f);
				const FVector Along = Velocity - N * FVector::DotProduct(Velocity, N);
				if (Along.Size() < ArcKeepSpeed) Velocity += Along.GetSafeNormal() * (bOldFeel ? 700.0 : 1200.0) * Dt;
				const FVector Flat = FVector(Velocity.X, Velocity.Y, 0.0).GetSafeNormal();
				const bool bTop = FVector::DotProduct(N, Flat) > LetGoAt && Velocity.Z > 0.0;
				// Whirling round the hook instead of swinging past it? Let go as soon as you are heading where you look.
				H.PassedFor += Dt;
				const FVector Eyes = Camera.IsValid() ? Camera->GetForwardVector() : Pawn->GetActorForwardVector();
				const double OnLook = FVector::DotProduct(Flat, FVector(Eyes.X, Eyes.Y, 0.0).GetSafeNormal());   // 1 = flying where you look, 0 = sideways, -1 = backwards
				bool bWhirl = false;
				if (!bOldFeel)
				{
					// Turning away from where you were going AND from where you look? Nobody wants to go that way: let go before it
					// takes you backwards. (If you look round the corner, it takes that as meaning to turn, and carries you round.)
					if (FVector::DotProduct(Flat, H.PassedWay) < 0.35 && OnLook < 0.5 && OnLook > -0.3) bWhirl = true;
					if (H.PassedFor > WhirlSeconds && Velocity.Z > -300.0 && OnLook > 0.8) bWhirl = true;
					if (H.PassedFor > WhirlSeconds * 1.6f && OnLook > 0.3) bWhirl = true;      // long enough: any way forwards will do
					// A loose rope does nothing. Let go of it, so the hook is free again.
					H.SlackFor = Dist < PassLength * 0.7f ? H.SlackFor + Dt : 0.f;
					if (H.SlackFor > 0.5f) bWhirl = true;
				}
				if (H.PassedFor > 2.f && !H.bCounted) { H.bCounted = true; ++Whirls; }
				if (H.bOver || (bAutoLetGo && (bTop || bWhirl))) bVaultDone[i] = true;      // (let go further down, once this step is finished)
			}
			continue;
		}
		if (H.bAttached && bReel[i])
		{
			H.Length = FMath::Max(MinRopeLength, H.Length - ReelSpeed * ReelPower * Dt);
			if (bSoftRope)
			{
				// Soft rope: don't wind the rope more than ReelStallStretch shorter than the
				// player's actual distance, or the stretched rope would act like a catapult.
				H.Length = FMath::Max(H.Length, static_cast<float>(FVector::Dist(C, H.Anchor)) - ReelStallStretch);
			}
			Velocity += (H.Anchor - C).GetSafeNormal() * ReelPullAccel * ReelPower * Dt;   // GetSafeNormal = direction only, length 1
			// The reel's tug travels through the rope too, so it counts as rope pull (newtons).
			StepTension[i] += PlayerMass * ReelPullAccel / 100.f;
		}
	}

	// STEP 2b: SOFT ROPE (comfort). If the rope is stretched past its length, it pulls back
	// like a spring: the more it's stretched, the harder it pulls. The "damping" part also
	// pulls harder the faster you're moving away, which stops it bouncing like a bungee.
	// This spreads the jolt of the rope snapping tight over about 1/8 of a second.
	if (bSoftRope)
	{
		const float Omega = FMath::Sqrt(FMath::Max(RopeStiffness, 0.f));   // how fast the rope "springs"
		const float Damping = 2.f * RopeDampingRatio * Omega;               // standard spring-damper formula
		for (int32 i = 0; i < 2; ++i)
		{
			const FGrappleHook& H = Hooks[i];
			if (!H.bAttached)
			{
				continue;
			}
			const FVector D = C - H.Anchor;                 // arrow from the anchor to the player
			const float Dist = D.Size();
			const float Stretch = Dist - H.Length;          // how far past the rope's length we are
			if (Stretch > 0.f && Dist > KINDA_SMALL_NUMBER)
			{
				const FVector N = D / Dist;                                         // direction away from the anchor
				const float Outward = FVector::DotProduct(Velocity, N);            // speed away from the anchor
				// Progressive spring: stiffness grows with the square of the stretch (F6 fix).
				const float Stiff = RopeProgressiveStretch > 0.f
					? RopeStiffness * (1.f + FMath::Square(Stretch / RopeProgressiveStretch))
					: RopeStiffness;
				float Pull = Stiff * Stretch + Damping * Outward;                  // spring + damper
				if (bArc && !H.bVault) Pull = FMath::Min(Pull, 5200.f);            // the arc never needs a harder catch than this
				if (Pull > 0.f)                                                     // a rope can pull, never push
				{
					Velocity -= N * Pull * Dt;
					// Force = mass x acceleration (Newton's second law). Pull is in cm/s^2, so
					// divide by 100 for m/s^2. Keep the biggest pull this frame, per rope.
					StepTension[i] += PlayerMass * Pull / 100.f;
				}
			}
		}
	}

	if (bArc)
	{
		// COMFORT: however the forces add up, the rope can't push you harder than MaxArcAccel.
		if (bAnyHook)
		{
			const FVector Push = Velocity - BeforeRope;
			Velocity = BeforeRope + Push.GetClampedToMaxSize(MaxArcAccel * Dt);
		}
		DodgeRock(C, Dt);
	}
	Velocity = Velocity.GetClampedToMaxSize(MaxSpeed);   // obey the speed limit
	FVector NewC = C + Velocity * Dt;                    // STEP 2: where we'd end up if nothing stopped us

	// STEP 3: THE ROPE'S HARD LIMIT. You can never be further than Length from the anchor
	// (plus MaxRopeStretch when the soft rope is on). Normally the soft rope stops you well
	// before this; it's a safety net for very hard falls.
	const float Give = bSoftRope ? (bArc ? 400.f : MaxRopeStretch) : 0.f;   // (the arc catches you more gently, so it needs more room)
	for (int32 i = 0; i < 2; ++i)
	{
		const FGrappleHook& H = Hooks[i];
		if (!H.bAttached)
		{
			continue;
		}
		const FVector D = NewC - H.Anchor;   // arrow from the anchor to the player
		const float Dist = D.Size();
		const float Limit = H.Length + Give;
		if (Dist > Limit && Dist > KINDA_SMALL_NUMBER)   // too far: the rope is at its absolute limit
		{
			const FVector N = D / Dist;              // direction from anchor to player (length 1)
			NewC = H.Anchor + N * Limit;             // put the player back on the limit circle
			// Remove the part of the speed that was pulling AWAY from the anchor (stretching the rope).
			// What's left is the sideways part, and that sideways motion IS the swing.
			const float Outward = FVector::DotProduct(Velocity, N);
			if (Outward > 0.f)
			{
				Velocity -= N * Outward;
				// The rope stopped that outward speed within one step: force = mass x (speed / time).
				StepTension[i] += PlayerMass * (Outward / Dt) / 100.f;
			}
		}
	}

	// Finished vaults: let go of that rope and keep only a little speed, so you land on top.
	for (int32 i = 0; i < 2; ++i)
	{
		if (bVaultDone[i] && bArc && !Hooks[i].bVault)
		{
			LetGo(i);         // the top of an arc: off you go
		}
		else if (bVaultDone[i])
		{
			ReleaseHook(i);
			Velocity *= 0.25f;
		}
	}

	// Keep the biggest total pull of this frame for each rope (shown on screen, felt as vibration).
	RopeTension[0] = FMath::Max(RopeTension[0], StepTension[0]);
	RopeTension[1] = FMath::Max(RopeTension[1], StepTension[1]);

	// A hook pulling you upward lifts you off the ground.
	if (bGrounded && bAnyHook && Velocity.Z > 30.f)
	{
		bGrounded = false;
	}
	MoveWithCollision(C, NewC);   // STEP 4: move, but don't pass through rocks
}

// =====================================================================================
//  DodgeRock: look a moment ahead along your flight, and lean round any rock in the way.
//  It turns you, it doesn't slow you: your speed stays the same.
// =====================================================================================
void AGrappleRig::DodgeRock(const FVector& C, float Dt)
{
	const float Speed = static_cast<float>(Velocity.Size());
	if (DodgeStrength <= 0.f || bGrounded || bClimbing || Speed < 300.f || Hooks[0].bVault || Hooks[1].bVault) return;
	if (Hooks[LeadHook].bAttached && Hooks[LeadHook].Line.Num() > 1) return;    // inside a cave the rope already steers down the middle
	const FVector Going = Velocity / Speed;
	const float Look = FMath::Clamp(Speed * DodgeSeconds, 350.f, bOldFeel ? 1500.f : 2400.f);   // faster = look further ahead
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRDodge), false, this);
	if (Pawn.IsValid()) Q.AddIgnoredActor(Pawn.Get());
	FHitResult H;
	if (!GetWorld()->SweepSingleByChannel(H, C, C + Going * Look, FQuat::Identity, ECC_Pawn, FCollisionShape::MakeSphere(100.f), Q) || H.bStartPenetrating) return;
	const FVector N = H.ImpactNormal;
	if (N.Z > WalkableNormalZ) return;                                   // the top of something: you may land there
	const FVector Eyes = Camera.IsValid() ? Camera->GetForwardVector() : Going;
	if (bBoost && FVector::DotProduct(Eyes, N) < -0.8) return;           // looking right at it with Space held: you WANT the wall
	if (FVector::DotProduct(Velocity, N) >= 0.0) return;                 // already moving away from it
	// Which way along the wall? The way you're mostly going. Heading straight at it, that's no help, so
	// then it's the way your rope wants to take you, or else the way you're looking.
	const FGrappleHook& Lead = Hooks[LeadHook];
	const FVector Wish = Lead.bAttached && !Lead.bPassed ? FVector((Lead.Pass - C).GetSafeNormal()) : Eyes;
	FVector Side = Going + Wish * 0.6;
	Side -= N * FVector::DotProduct(Side, N);
	if (Side.SizeSquared() < 0.02) Side = FVector::UpVector - N * N.Z;   // no idea: over the top
	const FVector Turned = (Side.GetSafeNormal() + N * 0.25).GetSafeNormal() * Speed;
	const float Near = 1.3f - H.Distance / Look;                         // the closer it is, the harder the lean
	Velocity += ((Turned - Velocity) * FMath::Min(1.f, DodgeStrength * Dt * Near)).GetClampedToMaxSize(MaxArcAccel * (H.Distance > 250.f ? 1.f : 1.8f) * Dt);
	Velocity = Velocity.GetSafeNormal() * Speed;                         // a turn, not a brake
}

// =====================================================================================
//  MoveWithCollision: slide the body's capsule from "From" to "To", stopping at solid
//  surfaces and sliding along them (like running your hand along a wall).
// =====================================================================================
void AGrappleRig::MoveWithCollision(const FVector& From, const FVector& To)
{
	UWorld* World = GetWorld();
	const FCollisionShape Shape = FCollisionShape::MakeCapsule(BodyRadius, BodyHalfHeight);   // the body's pill shape
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GrappleMove), false);
	Q.AddIgnoredActor(this);
	Q.AddIgnoredActor(Pawn.Get());

	FVector Cur = From;
	FVector Target = To;
	bool bHitWalkable = false;

	// Try up to 3 times: move, hit something, slide along it, try the rest of the move.
	for (int32 Iter = 0; Iter < 3; ++Iter)
	{
		// A "sweep" drags the pill shape along a line and reports the first thing it bumps.
		FHitResult Hit;
		if (!World->SweepSingleByChannel(Hit, Cur, Target, FQuat::Identity, ECC_Pawn, Shape, Q))
		{
			Cur = Target;   // nothing in the way: move all the way
			break;
		}
		// The "normal" = the direction the surface faces (straight up for a floor, sideways for a wall).
		const FVector N = Hit.ImpactNormal.IsNearlyZero() ? FVector(Hit.Normal) : FVector(Hit.ImpactNormal);
		// Remember what we bumped into, for the test recording.
		LastHitName = Hit.GetActor() ? Hit.GetActor()->GetActorNameOrLabel() : TEXT("unknown");
		if (const UStaticMeshComponent* Shape3D = Cast<UStaticMeshComponent>(Hit.GetComponent())) if (Shape3D->GetStaticMesh()) LastHitName += TEXT("/") + Shape3D->GetStaticMesh()->GetName();   // and which model it is
		bLastHitPenetrating |= Hit.bStartPenetrating;   // |= : stays true if ANY step this frame started inside
		if (Hit.bStartPenetrating && LastHitName != LastReportedPenetration)
		{
			// Starting a move already INSIDE something is a warning sign, so say so in the
			// Output Log (once per object, so the log doesn't fill up).
			UE_LOG(LogTemp, Warning, TEXT("GrappleRig: body started inside %s (%s), pushed out %.1f cm"),
				*LastHitName, Hit.GetComponent() ? *Hit.GetComponent()->GetName() : TEXT("?"), Hit.PenetrationDepth);
			LastReportedPenetration = LastHitName;
		}
		if (Hit.bStartPenetrating)
		{
			// We started INSIDE something (e.g. spawned in the ground): push out and try again.
			Cur += FVector(Hit.Normal) * (Hit.PenetrationDepth + 1.f);
			Target += FVector(Hit.Normal) * (Hit.PenetrationDepth + 1.f);
			continue;
		}
		Cur = FVector(Hit.Location) + N * 0.5f;   // stop just before the surface (0.5 cm gap)
		// Remove the part of the speed that goes INTO the surface, so we slide instead of sticking.
		const float Vn = FVector::DotProduct(Velocity, N);
		const float SpeedBefore = static_cast<float>(Velocity.Size());
		if (Vn < 0.f)
		{
			Velocity -= N * Vn;
		}
		// A WALL (steep rock, not floor or ceiling): remember it for climbing / kicking off,
		// and if we hit it fast (and aren't climbing), bounce off a little instead of stopping dead.
		if (FMath::Abs(N.Z) < WalkableNormalZ && !bGrounded)
		{
			WallNormal = N;
			WallContactTime = World->GetTimeSeconds();
			if (IsArc() && !bClimbing && Vn < 0.f && !bBoost)
			{
				// 31 Dec: brush along the rock and keep most of your speed, instead of bouncing back.
				const FVector Slide = Velocity.GetSafeNormal();
				Velocity = Slide * FMath::Max(static_cast<float>(Velocity.Size()), SpeedBefore * 0.8f) + N * 120.f;
			}
			else if (!bClimbing && Vn < -500.f)
			{
				Velocity += N * (-Vn) * WallBounce;
			}
		}
		if (N.Z > WalkableNormalZ)
		{
			bHitWalkable = true;   // the surface faces up enough to stand on
		}
		// Whatever movement was left, flatten it along the surface and try again.
		const FVector Remaining = Target - Cur;
		Target = Cur + (Remaining - N * FVector::DotProduct(Remaining, N));
	}

	if (bHitWalkable)
	{
		bGrounded = true;   // we landed
	}
	else if (bGrounded)
	{
		// We were standing last step: is there still ground 12 cm below? (if not, we walked off an edge)
		FHitResult Ground;
		const bool bHit = World->SweepSingleByChannel(Ground, Cur, Cur - FVector(0.f, 0.f, 12.f), FQuat::Identity, ECC_Pawn, Shape, Q);
		bGrounded = bHit && Ground.ImpactNormal.Z > WalkableNormalZ;
	}

	BodyPos = Cur - FVector(0.f, 0.f, BodyHalfHeight);   // convert body centre back to feet position
}

// =====================================================================================
//  UpdateVisuals: draw the ropes, the hook heads, the aiming dots and the desktop readout.
// =====================================================================================
void AGrappleRig::UpdateVisuals()
{
	UStaticMeshComponent* Ropes[2] = {RopeL.Get(), RopeR.Get()};
	UStaticMeshComponent* Heads[2] = {HeadL.Get(), HeadR.Get()};
	UWorld* World = GetWorld();

	for (int32 i = 0; i < 2; ++i)
	{
		const FGrappleHook& H = Hooks[i];
		if (!Ropes[i] || !Heads[i])
		{
			continue;
		}
		if (H.bAttached)
		{
			// Work out the rope's curve, then draw it as short cylinders from each point to the next.
			SimulateRopeShape(i, World ? World->GetDeltaSeconds() : 1.f / 90.f);
			const TArray<FVector>& P = RopePoints[i];
			for (int32 k = 0; k + 1 < P.Num() && i * RopeLinks + k < RopeLinkMeshes.Num(); ++k)
			{
				UStaticMeshComponent* Link = RopeLinkMeshes[i * RopeLinks + k];
				const FVector D = P[k + 1] - P[k];
				const float Len = D.Size();
				if (Len > 0.1f)
				{
					// Put the cylinder halfway between the two points, pointing from one to the other...
					Link->SetWorldLocationAndRotation((P[k] + P[k + 1]) * 0.5f, FRotationMatrix::MakeFromZ(D / Len).Rotator());
					// ...and scale it: Unreal's cylinder is 100 cm tall and 100 cm wide, so divide by 100.
					Link->SetWorldScale3D(FVector(RopeThickness / 100.f, RopeThickness / 100.f, Len / 100.f));
				}
				Link->SetHiddenInGame(false);
			}
			Heads[i]->SetWorldLocation(P.Last());         // the hook rides on the end of the rope
			Heads[i]->SetWorldScale3D(FVector(0.12f));   // a 12 cm ball where the hook bit
			Ropes[i]->SetHiddenInGame(true);              // the old single straight rope is no longer used
			Heads[i]->SetHiddenInGame(false);
		}
		else
		{
			bRopeShapeReady[i] = false;                   // next time this hook fires, start the rope's shape fresh
			for (int32 k = 0; k < RopeLinks && i * RopeLinks + k < RopeLinkMeshes.Num(); ++k)
			{
				RopeLinkMeshes[i * RopeLinks + k]->SetHiddenInGame(true);
			}
			Ropes[i]->SetHiddenInGame(true);
			Heads[i]->SetHiddenInGame(true);
			// Not attached: show a dot where this hook WOULD land (green = left, blue = right).
			FVector P;
			if (FindTarget(i, P))
			{
				DrawDebugPoint(World, P, bVR ? 8.f : 10.f, i == 0 ? FColor(80, 255, 120) : FColor(80, 200, 255), false, -1.f, SDPG_Foreground);
			}
		}
	}

	// Desktop only: a white crosshair in the middle, and speed / gas text in the corner.
	// (VR rules say no text stuck to your face, so this never shows in the headset.)
	if (!bVR && bShowDebugHud && GEngine)
	{
		DrawDebugPoint(World, Camera.IsValid() ? Camera->GetComponentLocation() + Camera->GetForwardVector() * 200.f : BodyCenter(), 4.f, FColor::White, false, -1.f, SDPG_Foreground);
		// Speed in cm/s x 0.036 = km/h.
		GEngine->AddOnScreenDebugMessage(9001, 0.f, FColor::White,
			FString::Printf(TEXT("Speed %.0f km/h   Gas %.0f%%   %s   Rope pull %.0f N (%.1fx body weight)   |  Q/E hooks (LMB/RMB when holstered)  Shift %s  Space jump/boost  R respawn"),
				Velocity.Size() * 0.036f, 100.f * Gas / FMath::Max(1.f, GasMax), bGrounded ? TEXT("ground") : TEXT("air"),
				RopeTension[0] + RopeTension[1], (RopeTension[0] + RopeTension[1]) / FMath::Max(1.f, PlayerMass * 9.8f),
				bAutoPull ? TEXT("stop pulling") : TEXT("reel in")));
	}
}

// =====================================================================================
//  TEST RECORDING ("telemetry" = measurements sent from a machine while it runs)
//  Every frame we add one row to a spreadsheet. When you stop playing, the
//  spreadsheet is saved as a .csv file (opens in Excel or Google Sheets) in
//  Saved/Tests/. Each test in Docs/TESTS.md uses these files as its measured evidence.
// =====================================================================================
void AGrappleRig::RecordTelemetry(float DeltaSeconds)
{
	if (!bRecordTelemetry)
	{
		return;   // recording switched off in the Details panel
	}
	if (Telemetry.IsEmpty())
	{
		// First frame: write the settings at the top (lines starting with # are notes),
		// so anyone reading the file knows exactly what was tested. Then the column names.
		Telemetry.Reserve(4 * 1024 * 1024);   // set aside room for ~4 million letters up front (about 5 minutes of play) so the text doesn't keep resizing
		Telemetry += FString::Printf(TEXT("# Grapple Runner telemetry, recorded %s\n"), *FDateTime::Now().ToString());
		Telemetry += FString::Printf(TEXT("# Gravity=%.1f cm/s2, AirDragPerSecond=%.3f, MaxSpeed=%.0f cm/s, ReelSpeed=%.0f cm/s, ReelPullAccel=%.0f, BoostAccel=%.0f, MaxFireRange=%.0f cm, MinRopeLength=%.0f cm, Body radius %.0f / half-height %.0f cm, VR=%d\n"),
			Gravity, AirDragPerSecond, MaxSpeed, ReelSpeed, ReelPullAccel, BoostAccel, MaxFireRange, MinRopeLength, BodyRadius, BodyHalfHeight, bVR ? 1 : 0);
		Telemetry += FString::Printf(TEXT("# SoftRope=%d, RopeStiffness=%.1f, RopeDampingRatio=%.2f, MaxRopeStretch=%.0f cm, ReelStallStretch=%.0f cm, RopeProgressiveStretch=%.0f cm, SwingExaggeration=%.2f, AutoPull=%d\n"),
			bSoftRope ? 1 : 0, RopeStiffness, RopeDampingRatio, MaxRopeStretch, ReelStallStretch, RopeProgressiveStretch, SwingExaggeration, bAutoPull ? 1 : 0);
		Telemetry += FString::Printf(TEXT("# Swing: %s, top speed %.0f, pull %.0f, lift %.2f, slow start %.2f, fling %.2f + %.0f, cave speed %.0f, limit %.0f\n"),
			bOldFeel ? TEXT("OLD") : TEXT("weight"), ArcTopSpeed, ArcPull, ArcLift, ArcSlowStart, FlingBoost, FlingUp, CaveSpeed, MaxArcAccel);
		Telemetry += TEXT("time_s,frame_ms,x_cm,y_cm,z_cm,vx,vy,vz,speed_cms,grounded,hookL,ropeL_len,ropeL_dist,hookR,ropeR_len,ropeR_dist,reel,boost,gas,last_hit,hit_started_inside,test,tensionL_N,tensionR_N\n");
	}
	TelemetryClock += DeltaSeconds;
	const FVector C = BodyCenter();

	// For each hook: is it attached, how long is the rope, and how far is the body
	// actually from the anchor? If the rope works, distance is never more than length.
	float Len[2] = {0.f, 0.f}, Dist[2] = {0.f, 0.f};
	for (int32 i = 0; i < 2; ++i)
	{
		if (Hooks[i].bAttached)
		{
			Len[i] = Hooks[i].Length;
			Dist[i] = static_cast<float>(FVector::Dist(C, Hooks[i].Anchor));
		}
	}

	// One row: the numbers, separated by commas, in the same order as the column names.
	Telemetry += FString::Printf(TEXT("%.4f,%.2f,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%.1f,%d,%d,%.1f,%.1f,%d,%.1f,%.1f,%d,%d,%.1f,%s,%d,%s,%.0f,%.0f\n"),
		TelemetryClock, DeltaSeconds * 1000.f, BodyPos.X, BodyPos.Y, BodyPos.Z,
		Velocity.X, Velocity.Y, Velocity.Z, Velocity.Size(), bGrounded ? 1 : 0,
		Hooks[0].bAttached ? 1 : 0, Len[0], Dist[0], Hooks[1].bAttached ? 1 : 0, Len[1], Dist[1],
		(bReel[0] || bReel[1]) ? 1 : 0, bBoost ? 1 : 0, Gas, *LastHitName, bLastHitPenetrating ? 1 : 0, *TestName, RopeTension[0], RopeTension[1]);

	// Clear the collision notes, ready for the next frame. (They are only reset here, once a
	// frame, so a bump in ANY of this frame's physics steps gets recorded, not just the last.)
	LastHitName = TEXT("none");
	bLastHitPenetrating = false;
}

void AGrappleRig::SaveTelemetry()
{
	if (Telemetry.IsEmpty())
	{
		return;   // nothing recorded
	}
	// Saved/Tests/telemetry_2026.11.08-16.30.00.csv  (date and time in the name, so files never overwrite)
	const FString Folder = FPaths::ProjectSavedDir() / TEXT("Tests");
	IFileManager::Get().MakeDirectory(*Folder, true);   // make the folder if it isn't there yet
	const FString File = Folder / FString::Printf(TEXT("telemetry_%s.csv"), *FDateTime::Now().ToString());
	if (FFileHelper::SaveStringToFile(Telemetry, *File))
	{
		UE_LOG(LogTemp, Log, TEXT("GrappleRig: test recording saved to %s"), *FPaths::ConvertRelativePathToFull(File));
	}
	Telemetry.Empty();
}

// =====================================================================================
//  EndPlay: runs once when you stop playing. Save the test recording.
// =====================================================================================
void AGrappleRig::EndPlay(const EEndPlayReason::Type EndPlayReason)
{
	SaveTelemetry();
	GRVrLook::Set(false);            // put the full graphics back for the editor and the monitor
	Super::EndPlay(EndPlayReason);   // then let Unreal do its own shutdown
}

// =====================================================================================
//  SimulateRopeShape: works out the curve the rope is drawn along.
//  (31 Dec 2026: this used to be 24 loose links, each with its own physics. You fly at 20 m/s and the
//  links couldn't keep up, so they bunched up and folded into sharp corners. A single curve can't fold.)
//  The curve is three things added together:
//    1. a straight line from the launcher on your hip to the hook. Just after firing, the hook end is
//       still flying out, so you see the rope shoot across;
//    2. one soft bow: down when the rope is slack, and trailing behind you when you move sideways. It
//       follows on a spring, so it sways instead of snapping;
//    3. a ripple that runs along the rope when the hook bites, and dies away in about half a second.
//  This only changes how the rope LOOKS; how you swing is still decided in Simulate().
// =====================================================================================
void AGrappleRig::SimulateRopeShape(int32 Index, float DeltaSeconds)
{
	const FGrappleHook& H = Hooks[Index];
	const FVector S = RopeStart(Index);                                   // rope start: the hip launcher (or your hand)
	const int32 N = RopeLinks;                                            // number of straight bits the curve is drawn with
	const float Dt = FMath::Clamp(DeltaSeconds, 1.f / 240.f, 1.f / 30.f);
	TArray<FVector>& P = RopePoints[Index];
	if (!bRopeShapeReady[Index] || P.Num() != N + 1)                      // just fired: start fresh
	{
		P.SetNum(N + 1);
		RopeAge[Index] = 0.f;
		RopeBow[Index] = RopeBowSpeed[Index] = FVector::ZeroVector;
		bRopeShapeReady[Index] = true;
	}
	RopeAge[Index] += Dt;

	// 1. The line. The hook takes RopeFlySeconds to get there (the swing itself starts straight away).
	const float Out = RopeFlySeconds > 0.f ? FMath::Min(1.f, RopeAge[Index] / RopeFlySeconds) : 1.f;
	const FVector E = FMath::Lerp(S, H.Anchor, Out);
	const float Gap = FMath::Max(1.f, static_cast<float>(FVector::Dist(S, E)));
	const FVector U = (E - S) / Gap;                                      // along the rope
	FVector Side = FVector::CrossProduct(U, FVector::UpVector);           // across it, level
	if (!Side.Normalize()) Side = FVector::RightVector;
	const FVector Lift = FVector::CrossProduct(Side, U);                  // across it, up and down

	// 2. The bow. How much spare rope is there? A little spare makes a surprisingly deep sag, so it's capped:
	// barely any while the rope is pulling you, more when you just hang.
	const float Spare = FMath::Max(0.f, H.Length - Gap) * Out;
	const float Sag = FMath::Min(FMath::Sqrt(0.375f * Gap * Spare), Gap * (bReel[Index] ? 0.025f : 0.10f));
	const FVector Across = Velocity - U * FVector::DotProduct(Velocity, U);                       // how fast you move sideways to the rope
	const FVector Want = (-Lift * Sag - Across * 0.012f).GetClampedToMaxSize(Gap * 0.12f);
	const float Spring = 11.f;                                            // how quickly it follows
	RopeBowSpeed[Index] += ((Want - RopeBow[Index]) * Spring * Spring - RopeBowSpeed[Index] * 2.f * RopeBowDamping * Spring) * Dt;
	RopeBow[Index] = (RopeBow[Index] + RopeBowSpeed[Index] * Dt).GetClampedToMaxSize(Gap * 0.15f);

	// 3. The ripple: biggest when it's fired, gone after about half a second.
	const float Ripple = FMath::Min(Gap * 0.03f, RopeRipple) * FMath::Exp(-RopeAge[Index] * 7.f);
	for (int32 k = 0; k <= N; ++k)
	{
		const float T = static_cast<float>(k) / N;                        // 0 = at your hip, 1 = at the hook
		const float Middle = 4.f * T * (1.f - T);                         // 0 at both ends, 1 half way: the ends never move
		const float Turn = 2.f * PI * (2.5f * T - 4.f * RopeAge[Index]);
		P[k] = FMath::Lerp(S, E, T) + RopeBow[Index] * Middle + (Side * FMath::Cos(Turn) + Lift * FMath::Sin(Turn)) * Ripple * Middle;
	}
}

// =====================================================================================
//  FeelRopeTension: "feel the weight of your body". The harder a rope is pulling you
//  (measured in newtons in Simulate), the harder that hand's controller vibrates.
//  Hanging still = 1x your body weight = a light buzz; a hard swing or snap = strong.
//  Later the same number will drive the EXIT SUIT's haptics.
// =====================================================================================
void AGrappleRig::FeelRopeTension()
{
	APlayerController* P = PC.Get();
	if (!bVR || !P)
	{
		return;   // desktop: shown as "Rope pull" on screen instead
	}
	const float BodyWeight = FMath::Max(1.f, PlayerMass * 9.8f);   // your weight in newtons
	for (int32 i = 0; i < 2; ++i)
	{
		if (GetWorld()->GetTimeSeconds() < PulseUntil[i])
		{
			continue;   // a short "hook bit" buzz is playing on this hand: don't interrupt it
		}
		const EControllerHand Hand = i == 0 ? EControllerHand::Left : EControllerHand::Right;
		// 0 at no pull, 0.25 when hanging still (1x body weight), full strength at 4x body weight.
		const float Strength = Hooks[i].bAttached ? FMath::Clamp(RopeTension[i] / (4.f * BodyWeight), 0.f, 1.f) : 0.f;
		P->SetHapticsByValue(0.3f, Strength, Hand);
	}
}

// =====================================================================================
//  UpdateWind: the faster you move, the louder and higher-pitched the rushing air.
//  "Level" goes from 0 (below WindStartSpeed) to 1 (at WindFullSpeed) and is smoothed so
//  the sound swells and fades rather than jumping. Hearing speed helps your brain make
//  sense of the motion you see, which is also good for comfort.
// =====================================================================================
void AGrappleRig::UpdateWind(float DeltaSeconds)
{
	if (!WindAudio)
	{
		return;   // no wind sound imported yet
	}
	const float Target = FMath::Clamp((Velocity.Size() - WindStartSpeed) / FMath::Max(1.f, WindFullSpeed - WindStartSpeed), 0.f, 1.f);
	WindLevel = FMath::FInterpTo(WindLevel, Target, DeltaSeconds, 3.f);   // ease toward the target
	WindAudio->SetVolumeMultiplier(FMath::Max(0.001f, WindMaxVolume * FMath::Pow(WindLevel, 1.5f)));
	WindAudio->SetPitchMultiplier(0.8f + 0.6f * WindLevel);              // 0.8 when slow, 1.4 when fast
}

// =====================================================================================
//  THE VISIBLE BODY
//  SetUpBody makes a character (Kwang for now) and straps the grapple harness to its hip
//  bone. UpdateBody runs every frame: it stands the body on your feet position, turned the
//  way your head faces, a little BEHIND your eyes, and hides the head bone so the camera
//  is never inside it. It also picks an animation: idle, running, or the in-air pose.
//  (VR arm tracking - hands following the controllers - comes later with IK.)
// =====================================================================================
void AGrappleRig::SetUpBody()
{
	if (!bShowBody)
	{
		return;
	}
	USkeletalMesh* Mesh = BodyMeshAsset.LoadSynchronous();
	if (!Mesh)
	{
		UE_LOG(LogTemp, Warning, TEXT("GrappleRig: body mesh not found (%s)"), *BodyMeshAsset.ToString());
		return;
	}
	Body = NewObject<USkeletalMeshComponent>(this);
	Body->SetSkeletalMeshAsset(Mesh);
	// (No ink outline any more: scenery and characters are realistic, see the art rule of 20 Dec.)
	Body->SetUsingAbsoluteScale(true);
	Body->SetWorldScale3D(FVector(BodyScale));                    // resize so the shoulders sit below your eyes
	Body->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // the body never blocks anything (physics uses the capsule)
	Body->SetUsingAbsoluteLocation(true);
	Body->SetUsingAbsoluteRotation(true);
	Body->RegisterComponent();
	// AttachToComponent (not SetupAttachment) is the call that works for parts made while the game runs.
	Body->AttachToComponent(RootComponent, FAttachmentTransformRules::KeepWorldTransform);
	AddInstanceComponent(Body);                                   // lists the body under this actor, so it shows in the Outliner
	for (const FName& Bone : HiddenBodyBones)                    // no head, no second pair of arms, no sword
	{
		if (Body->GetBoneIndex(Bone) != INDEX_NONE)
		{
			Body->HideBoneByName(Bone, EPhysBodyOp::PBO_None);
		}
	}
	Body->SetAnimationMode(EAnimationMode::AnimationSingleNode);

	// The harness: the belt on the hip bone, and one piece on each thigh so the leg loops and
	// blade boxes swing with your legs when you run.
	Harness = StrapToBone(HarnessAsset.LoadSynchronous(), HarnessBone, HarnessOffset, HarnessRotation.Quaternion());

	// The ODM gear goes on the same hip bone, tilted so the blade boxes' back ends hang lower.
	// The tilt turns round the body's sideways (X) axis.
	// Our own gear first (if it has been imported), otherwise the old downloaded one.
	UStaticMesh* OwnGear = bUseOwnGear ? OwnGearAsset.LoadSynchronous() : nullptr;
	if (OwnGear && IsHealthyMesh(OwnGear))
	{
		// It's modelled at real size with room for the thighs, so no sideways stretch (GearScale).
		const FQuat Tilt(FVector::XAxisVector, FMath::DegreesToRadians(OwnGearTilt));
		Gear = StrapToBone(OwnGear, HarnessBone, GearOffset, Tilt, FVector::OneVector);
	}
	else if (UStaticMesh* GearMesh = GearAsset.LoadSynchronous())
	{
		const FQuat Tilt(FVector::XAxisVector, FMath::DegreesToRadians(GearTilt));
		Gear = StrapToBone(GearMesh, HarnessBone, GearOffset, Tilt, GearScale);
		// Its own material (M_ODMGear_PBR) fails to compile: three texture settings don't match, so
		// Unreal drew the gear in plain placeholder grey. Scripts/fix_look.py makes a corrected
		// copy; use that one if it's there.
		if (Gear)
		{
			if (UMaterialInterface* Fixed = LoadObject<UMaterialInterface>(nullptr, TEXT("/Game/GrappleRunner/Look/M_GR_ODMGear.M_GR_ODMGear"), nullptr, LOAD_NoWarn | LOAD_Quiet))
			{
				for (int32 Slot = 0; Slot < Gear->GetNumMaterials(); ++Slot)
				{
					Gear->SetMaterial(Slot, Fixed);
				}
			}
		}
	}

	// Which thigh piece goes on which leg? Piece A's outer side is +X, so it goes on whichever
	// thigh bone sits on the +X side of the hips. (Checked rather than assumed, so a different
	// body that's built the other way round still gets the boxes on the outside.)
	const FName Thighs[2] = { ThighBoneLeft, ThighBoneRight };
	const FVector HipsAt = Body->GetComponentTransform().InverseTransformPosition(Body->GetBoneLocation(HarnessBone));
	for (int32 i = 0; i < 2; ++i)
	{
		if (Body->GetBoneIndex(Thighs[i]) == INDEX_NONE)
		{
			continue;   // this body has no bone with that name
		}
		const FVector ThighAt = Body->GetComponentTransform().InverseTransformPosition(Body->GetBoneLocation(Thighs[i]));
		const bool bPlusX = ThighAt.X > HipsAt.X;
		const FVector Offset(bPlusX ? ThighHarnessOffset.X : -ThighHarnessOffset.X, ThighHarnessOffset.Y, ThighHarnessOffset.Z);
		// THE ERROR ON EVERY FRAME (open since 10 Nov, found 23 Dec): the imported copy of piece A
		// is damaged: its size is "not a number" (NaN). The renderer choked on it every single
		// frame ("InverseFast: non-invertible matrix"). The two pieces are exact mirror images,
		// so if one is damaged we use the healthy one, flipped sideways (scale -1).
		UStaticMesh* Mine = (bPlusX ? ThighHarnessA : ThighHarnessB).LoadSynchronous();
		UStaticMesh* Other = (bPlusX ? ThighHarnessB : ThighHarnessA).LoadSynchronous();
		const bool bUseOther = !IsHealthyMesh(Mine) && IsHealthyMesh(Other);
		UStaticMeshComponent* Piece = StrapToBone(bUseOther ? Other : Mine, Thighs[i], Offset, FQuat::Identity,
			bUseOther ? FVector(-1.f, 1.f, 1.f) : FVector::OneVector);
		if (i == 0)
		{
			ThighHarnessL = Piece;
		}
		else
		{
			ThighHarnessR = Piece;
		}
	}
}

// ONE PERSON (1 Jan 2027). Body keeps playing Epic's animations, but out of sight. What you see is the Person: the same
// character, posed by GRPlayerBody, with his own arms. The belt, gear and leg loops move over to him, so they follow his hips.
UGRPlayerBody* AGrappleRig::GetPerson() const { return Person.Get(); }

void AGrappleRig::SetUpPerson()
{
	if (!bWholePerson || !Body || !Body->GetSkeletalMeshAsset()) return;
	Body->SetWorldScale3D(FVector(PersonScale));
	UGRPlayerBody* Me = NewObject<UGRPlayerBody>(this);
	Person = Me;
	Me->SetSkinnedAssetAndUpdate(Body->GetSkeletalMeshAsset());
	Me->SetUsingAbsoluteLocation(true);
	Me->SetUsingAbsoluteRotation(true);
	Me->SetUsingAbsoluteScale(true);
	Me->SetWorldScale3D(FVector(PersonScale));
	Me->SetCollisionEnabled(ECollisionEnabled::NoCollision);
	Me->RegisterComponent();
	Me->AttachToComponent(RootComponent, FAttachmentTransformRules::KeepWorldTransform);
	Me->SetWorldTransform(Body->GetComponentTransform());
	Me->SetBoundsScale(3.f);      // its box is measured in the rest pose. Made bigger, so Unreal never thinks he's out of view
	AddInstanceComponent(Me);
	for (UStaticMeshComponent* Part : { Harness.Get(), Gear.Get(), ThighHarnessL.Get(), ThighHarnessR.Get() })
	{
		if (!Part) continue;
		const FName Bone = Part->GetAttachSocketName();
		const FTransform Offset = Part->GetRelativeTransform();
		Part->AttachToComponent(Me, FAttachmentTransformRules::KeepRelativeTransform, Bone);
		Part->SetRelativeTransform(Offset);
	}
	Body->VisibilityBasedAnimTickOption = EVisibilityBasedAnimTickOption::AlwaysTickPoseAndRefreshBones;   // hidden, but it must keep moving
	Body->SetHiddenInGame(true);
}

void AGrappleRig::PosePerson(const FGRGrip& LeftHand, const FGRGrip& RightHand, bool bShowArms, float Dt)
{
	if (!Person.IsValid() || !Body || !Camera.IsValid()) return;
	// The VR template's own pieces: a model of a headset where your face is, and its spare hands, which lie at your feet when
	// there is no headset. You have a real body now, so they go. (In VR without blades, those hands are still yours: they stay.)
	if (Pawn.IsValid())
	{
		TInlineComponentArray<UMeshComponent*> Extras(Pawn.Get());
		for (UMeshComponent* Piece : Extras)
		{
			const bool bHands = Piece->IsA<USkeletalMeshComponent>();
			if (!Piece->bHiddenInGame && (bHands ? !bVR : Piece->IsAttachedTo(Camera.Get()))) Piece->SetHiddenInGame(true);
		}
	}
	UGRPlayerBody::FNow Now;
	Now.Eyes = Camera->GetComponentLocation();
	Now.Yaw = Camera->GetComponentRotation().Yaw;
	Now.Pitch = FRotator::NormalizeAxis(Camera->GetComponentRotation().Pitch);
	Now.FeetZ = static_cast<float>(ShownPos.Z);
	Now.bGrounded = bGrounded;
	Now.Speed = Velocity;
	for (const FGrappleHook& H : Hooks)
	{
		if (H.bAttached) Now.Pull += (H.Anchor - BodyCenter()).GetSafeNormal();
	}
	Now.Pull = Now.Pull.GetClampedToMaxSize(1.0);
	Now.Grip[0] = LeftHand;
	Now.Grip[1] = RightHand;
	Now.bShowArms = bShowArms;
	Person->Pose(Body, Now, Dt);
}

void AGrappleRig::SetLook(float Yaw, float Pitch)
{
	DesktopYaw = Yaw;
	DesktopPitch = FMath::Clamp(Pitch, -85.f, 85.f);
	if (Pawn.IsValid()) Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));
	if (Camera.IsValid()) Camera->SetRelativeRotation(FRotator(DesktopPitch, 0.f, 0.f));
}

// Is this model safe to draw? A damaged import can have a size that is "not a number" (NaN),
// and one such model poisons the renderer's maths every frame.
bool AGrappleRig::IsHealthyMesh(const UStaticMesh* Mesh)
{
	if (!Mesh)
	{
		return false;
	}
	const FBoxSphereBounds B = Mesh->GetBounds();
	return !B.Origin.ContainsNaN() && !B.BoxExtent.ContainsNaN() && FMath::IsFinite(B.SphereRadius) && B.SphereRadius > 0.f;
}

// Fixes one harness piece to a bone. The piece is placed upright in the BODY's directions
// (forward, sideways, up) at the bone, at real-world size, and only THEN attached to the bone.
// Why: every bone has its own private directions (a thigh bone's "forward" points down the
// leg), so a piece attached "straight" to a bone would end up sideways. Placing it first in
// the body's directions, then attaching with "keep where it is", avoids guessing those.
UStaticMeshComponent* AGrappleRig::StrapToBone(UStaticMesh* Mesh, FName Bone, const FVector& OffsetCm, const FQuat& Turn, const FVector& Stretch)
{
	if (!Mesh || !Body || Body->GetBoneIndex(Bone) == INDEX_NONE)
	{
		if (!Mesh)
		{
			UE_LOG(LogTemp, Warning, TEXT("GrappleRig: harness piece for bone %s not found (run Scripts/import_harness.py)"), *Bone.ToString());
		}
		return nullptr;
	}
	if (!IsHealthyMesh(Mesh))
	{
		UE_LOG(LogTemp, Warning, TEXT("GrappleRig: %s is damaged (its size isn't a number): left out. Import it again with Scripts/import_harness.py"), *Mesh->GetName());
		return nullptr;
	}
	UStaticMeshComponent* Part = NewObject<UStaticMeshComponent>(this);
	Part->SetStaticMesh(Mesh);
	Part->SetCollisionEnabled(ECollisionEnabled::NoCollision);   // never blocks anything
	Part->RegisterComponent();
	const FQuat BodyTurn = Body->GetComponentQuat();
	Part->SetWorldLocationAndRotation(Body->GetBoneLocation(Bone) + BodyTurn.RotateVector(OffsetCm),
		BodyTurn * Turn);
	Part->SetWorldScale3D(Stretch * HarnessScale);                // real size, whatever the body's scale
	Part->AttachToComponent(Body, FAttachmentTransformRules::KeepWorldTransform, Bone);
	AddInstanceComponent(Part);
	return Part;
}

void AGrappleRig::UpdateBody()
{
	if (!Body)
	{
		return;
	}
	// Which way is the head facing (left / right only)?
	const FRotator View = Camera.IsValid() ? Camera->GetComponentRotation() : FRotator(0.f, DesktopYaw, 0.f);
	const FRotator Facing(0.f, View.Yaw, 0.f);
	const FVector Eyes = Camera.IsValid() ? Camera->GetComponentLocation() : BodyCenter();
	// Feet under the eyes, nudged back so the camera sits just in front of the (hidden) face.
	const FVector Feet(Eyes.X, Eyes.Y, ShownPos.Z);   // the smoothed height, so the legs don't judder against the view
	Body->SetWorldLocationAndRotation(Feet - Facing.Vector() * BodyBehindEyes,
		FRotator(0.f, View.Yaw - 90.f, 0.f));                        // Paragon meshes face +Y, so turn by -90

	// Pick the animation: in the air, running, or standing.
	UAnimSequence* Want = nullptr;
	if (bClimbing && ClimbAnim.LoadSynchronous())
	{
		Want = ClimbAnim.LoadSynchronous();             // scrambling up a wall
	}
	else if (GetWorld()->GetTimeSeconds() < KickAnimUntil && KickAnim.LoadSynchronous())
	{
		Want = KickAnim.LoadSynchronous();              // just kicked off a wall
	}
	else if (!bGrounded)
	{
		Want = AirAnim.LoadSynchronous();
	}
	else if (FVector(Velocity.X, Velocity.Y, 0.f).Size() > 60.f)
	{
		Want = RunAnim.LoadSynchronous();
	}
	else
	{
		Want = IdleAnim.LoadSynchronous();
	}
	if (Want && Want != BodyAnimPlaying)
	{
		Body->PlayAnimation(Want, true);   // true = loop
		BodyAnimPlaying = Want;
	}
}

// Ropes leave from the harness's left / right launchers (like Attack on Titan gear);
// with no harness they come from your hands.
FVector AGrappleRig::RopeStart(int32 Index) const
{
	if ((Gear || Harness) && Body)
	{
		// The muzzle position in the belt's own directions (X = sideways, Y = forward, Z = up),
		// turned into a world position. The body faces +Y, so its LEFT side is +X: rope 0 (left)
		// leaves from the +X launcher. TransformPosition also applies HarnessScale, so a bigger
		// harness moves the launchers out with it.
		// The gear's nozzles if it's there, otherwise measured from the belt.
		const FVector Muzzle(Index == 0 ? LauncherSpacing : -LauncherSpacing, LauncherForward, LauncherHeight);
		const UStaticMeshComponent* From = Gear ? Gear.Get() : Harness.Get();
		// Our own gear carries two marker points, one in each launcher's mouth. Take whichever is
		// on this rope's side, so the rope always leaves from the real nozzle.
		static const FName Marks[2] = { TEXT("CableA"), TEXT("CableB") };
		if (Gear && Gear->DoesSocketExist(Marks[0]) && Gear->DoesSocketExist(Marks[1]))
		{
			const FVector A = Gear->GetSocketTransform(Marks[0], RTS_Component).GetLocation();
			const bool bWantPlusX = Index == 0;
			return Gear->GetSocketLocation((A.X > 0.f) == bWantPlusX ? Marks[0] : Marks[1]);
		}
		return From->GetComponentTransform().TransformPosition(Muzzle);
	}
	return HandPosition(Index);
}

// =====================================================================================
//  SCRIPTED TESTS
//  Playing by hand is never exactly the same twice. These tests set up an exact
//  situation (same position, speed and rope every time), high in the empty sky so
//  nothing gets in the way, and let the physics run for 3 seconds with no input.
//  That makes them repeatable, and comparable step-for-step with Tools/rope_model.py.
// =====================================================================================
void AGrappleRig::StartTest(const FString& Name, int32 SoftRope)
{
	if (!Pawn.IsValid())
	{
		return;   // not playing yet
	}
	bSoftRopeBeforeTest = bSoftRope;
	SwingExaggerationBeforeTest = SwingExaggeration;
	if (Name == TEXT("swingreal"))
	{
		SwingExaggeration = 1.f;   // real physics for this test only
	}
	if (SoftRope >= 0)
	{
		bSoftRope = (SoftRope == 1);   // the test chooses stiff or soft rope
	}
	if (Name == TEXT("perf"))
	{
		// Frame-rate test: same spot and same view every time, so results can be compared
		// before and after a change (e.g. adding plants). No hooks, no input, 10 seconds.
		Respawn();
		DesktopYaw = 0.f;                                   // face +X: down the route
		DesktopPitch = -5.f;                                // looking very slightly down
		Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));
		if (!bVR && Camera.IsValid())
		{
			Camera->SetRelativeRotation(FRotator(DesktopPitch, 0.f, 0.f));
		}
		TestName = TEXT("perf");
		TestTimeLeft = 10.f;
		TestFrameTimes.Reset();
		UE_LOG(LogTemp, Log, TEXT("GrappleRig: test perf started"));
		return;
	}
	// The anchor floats 300 m up, straight above wherever the player is: open sky.
	const FVector Anchor(BodyPos.X, BodyPos.Y, 30000.f);
	FVector Center;
	if (Name == TEXT("catch"))
	{
		// The F6 case from test T-11: a 13.3 m rope, slack, caught while flying outward at 22 m/s.
		Center = Anchor + FVector(0.f, 0.f, -1300.f);
		Velocity = FVector(500.f, 0.f, -2200.f);
		Hooks[0].Length = 1330.f;
		bTestReel = false;
	}
	else if (Name == TEXT("swing") || Name == TEXT("swingreal"))
	{
		// A pendulum: let go from level with the anchor, on a 15 m rope, starting still.
		// Real physics predicts a bottom speed of sqrt(2 x g x L) = 17.1 m/s (more with exaggeration).
		Center = Anchor + FVector(1500.f, 0.f, 0.f);
		Velocity = FVector::ZeroVector;
		Hooks[0].Length = 1500.f;
		bTestReel = false;
	}
	else if (Name == TEXT("reel"))
	{
		Center = Anchor + FVector(0.f, 0.f, -3730.f);   // hanging still on a 37.3 m rope
		Velocity = FVector::ZeroVector;
		Hooks[0].Length = 3730.f;
		bTestReel = true;                              // and reel in for the whole test
	}
	else   // "snap"
	{
		Center = Anchor + FVector(1200.f, 0.f, -3330.f);   // 4 m inside the rope's reach...
		Velocity = FVector(300.f, 0.f, -1700.f);            // ...falling away at about 17 m/s
		Hooks[0].Length = 3530.f;
		bTestReel = false;
	}
	BodyPos = Center - FVector(0.f, 0.f, BodyHalfHeight);   // BodyPos is the feet; Center is the middle
	Hooks[0].bAttached = true;
	Hooks[0].Anchor = Anchor;
	Hooks[1].bAttached = false;
	bGrounded = false;
	Accumulator = 0.f;
	TestName = FString::Printf(TEXT("%s_%s"), *Name, bSoftRope ? TEXT("soft") : TEXT("stiff"));
	TestTimeLeft = 3.f;
	TestPeakFeltG = 0.f;
	TestMaxStretch = 0.f;
	UE_LOG(LogTemp, Log, TEXT("GrappleRig: test %s started"), *TestName);
}

void AGrappleRig::EndTest()
{
	if (TestName == TEXT("perf"))
	{
		// Sort the frame times and read off the middle (median) and the slow end (95th / 99th).
		TestFrameTimes.Sort();
		const int32 Num = TestFrameTimes.Num();
		auto At = [this, Num](float Fraction) { return Num ? 1000.f * TestFrameTimes[FMath::Min(Num - 1, static_cast<int32>(Fraction * Num))] : 0.f; };
		int32 Over = 0;
		for (float T : TestFrameTimes)
		{
			Over += T > 1.f / 90.f ? 1 : 0;      // slower than a 90 Hz headset allows
		}
		const FString Msg = FString::Printf(TEXT("Test perf: %d frames, median %.2f ms (%.0f fps), 95th %.2f ms, 99th %.2f ms, over 11.1 ms: %.1f%%"),
			Num, At(0.5f), At(0.5f) > 0.f ? 1000.f / At(0.5f) : 0.f, At(0.95f), At(0.99f), Num ? 100.f * Over / Num : 0.f);
		UE_LOG(LogTemp, Log, TEXT("GrappleRig: %s"), *Msg);
		if (GEngine)
		{
			GEngine->AddOnScreenDebugMessage(-1, 8.f, FColor::Cyan, Msg);
		}
		TestName = TEXT("none");
		TestTimeLeft = 0.f;
		return;
	}
	// Report the headline numbers straight away (the full data is in the recording).
	UE_LOG(LogTemp, Log, TEXT("GrappleRig: test %s finished: peak felt %.1f g, max stretch %.0f cm"),
		*TestName, TestPeakFeltG, TestMaxStretch);
	if (GEngine)
	{
		GEngine->AddOnScreenDebugMessage(-1, 8.f, FColor::Cyan, FString::Printf(
			TEXT("Test %s: peak felt %.1f g, max stretch %.0f cm"), *TestName, TestPeakFeltG, TestMaxStretch));
	}
	TestName = TEXT("none");
	TestTimeLeft = 0.f;
	bTestReel = false;
	bSoftRope = bSoftRopeBeforeTest;   // put the rope setting back how it was
	SwingExaggeration = SwingExaggerationBeforeTest;
	Hooks[0].bWasDown = Hooks[1].bWasDown = false;
	Respawn();                         // back to the first island
}

// The console command "gr.Test". Typing it in the game's console runs this function,
// which finds the GrappleRig in the level and starts the test.
static void RunGrappleTest(const TArray<FString>& Args, UWorld* World)
{
	if (!World)
	{
		return;
	}
	const FString Name = Args.Num() > 0 ? Args[0].ToLower() : FString(TEXT("snap"));
	int32 Soft = -1;                                   // -1 = use the current setting
	if (Args.Num() > 1)
	{
		Soft = Args[1].Equals(TEXT("stiff"), ESearchCase::IgnoreCase) ? 0 : 1;
	}
	for (TActorIterator<AGrappleRig> It(World); It; ++It)
	{
		It->StartTest(Name, Soft);
		return;
	}
	UE_LOG(LogTemp, Warning, TEXT("gr.Test: no GrappleRig in this level"));
}

// gr.Hud 1 / gr.Hud 0 : the test text in the corner of the screen (speed, gas, weapon, controls).
static FAutoConsoleCommandWithWorldAndArgs GGrappleHudCommand(TEXT("gr.Hud"), TEXT("gr.Hud 1 or 0: test text in the corner"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& Args, UWorld* World)
	{
		for (TActorIterator<AGrappleRig> It(World); World && It; ++It)
		{
			It->bShowDebugHud = Args.Num() == 0 || FCString::Atoi(*Args[0]) != 0;
		}
	}));

static FAutoConsoleCommandWithWorldAndArgs GGrappleTestCommand(
	TEXT("gr.Test"),
	TEXT("Grapple Runner scripted physics test. Usage: gr.Test snap|reel [stiff|soft]"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateStatic(&RunGrappleTest));


// =====================================================================================
//  AUTOPILOT: swings along the endless route by itself, for filming and route testing.
//  It uses exactly the same hooks, ropes and physics as a player; it only presses the keys.
// =====================================================================================
// Could a body this wide move from one point to the other without touching anything?
bool AGrappleRig::PathClear(const FVector& From, const FVector& To, float Radius) const
{
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRAutoPath), true, this);
	if (Pawn.IsValid()) Q.AddIgnoredActor(Pawn.Get());
	FHitResult H;
	return !GetWorld()->SweepSingleByChannel(H, From, To, FQuat::Identity, ECC_Visibility, FCollisionShape::MakeSphere(Radius), Q);
}

// The best rock to swing from: ahead and above, with open air underneath it and beyond it.
bool AGrappleRig::FindAutoTarget(FVector& Out) const
{
	const FVector C = BodyCenter();
	FCollisionQueryParams Q(SCENE_QUERY_STAT(GRAutoAim), true, this);
	if (Pawn.IsValid()) Q.AddIgnoredActor(Pawn.Get());
	float Best = TNumericLimits<float>::Max();
	for (const FAnchor& A : Anchors)
	{
		if (!A.Actor.IsValid()) continue;
		const FVector D = A.Centre - C;
		if (D.X < 700.0 || D.X > 5200.0 || FMath::Abs(D.Y) > 2600.0 || D.Z < 100.0 || D.Z > 4200.0) continue;
		FHitResult H;
		if (!GetWorld()->LineTraceSingleByChannel(H, C, C + D * 1.05, ECC_Visibility, Q)) continue;
		const FVector P = H.ImpactPoint, To = P - C;
		if (To.X < 600.0 || To.Z < 250.0 || To.Size() > MaxFireRange) continue;
		// The lowest point of the swing, and where we would fly off to after it.
		const FVector Low(P.X, C.Y + To.Y * 0.55, FMath::Min(C.Z, P.Z - To.Size() * 0.62));
		const FVector Off = Low + FVector(1900.0, To.Y * 0.25, 650.0);
		float Score = FMath::Abs(To.X - 2300.0) + FMath::Abs(To.Y) * 0.7 + FMath::Abs(To.Z - 1500.0) * 0.5;
		if (!PathClear(C, Low, 170.f)) Score += 6000.f;
		if (!PathClear(Low, Off, 170.f)) Score += 4000.f;
		if (Score < Best) { Best = Score; Out = P; }
	}
	return Best < TNumericLimits<float>::Max();
}

// Has it hardly moved lately? Looks twice a second at how far it got. (1 Jan: this used to compare one frame with the next.
// At 190 frames a second the body doesn't move on every frame, so it "rescued" a player who was flying along happily.)
bool AGrappleRig::Wedged(const FVector& C, float Dt, float Limit)
{
	WedgeClock += Dt;
	if (WedgeClock >= 0.5f)
	{
		AutoStuck = FVector::Dist(C, AutoWas) < 150.0 ? AutoStuck + WedgeClock : 0.f;
		AutoWas = C;
		WedgeClock = 0.f;
	}
	return AutoStuck >= Limit;
}

void AGrappleRig::AutoPilot(float Dt, bool (&bHookDown)[2])
{
	const FVector C = BodyCenter();
	Gas = FMath::Max(Gas, GasMax * 0.35f);             // it doesn't slice canisters, so it may not run dry
	bReel[0] = bReel[1] = true;
	bBoost = false;
	MoveInput = FVector::ZeroVector;
	bHookDown[0] = bHookDown[1] = false;

	// A CAVE COMING UP, or already inside one? Then go through it: aim at the entrance, then at the roof inside. The rope
	// knows the middle of the tunnel and does the steering, so none of the side jets below are needed.
	for (const FAnchor& A : Anchors)
	{
		TArray<FVector> Row;
		if (!A.Actor.IsValid() || C.X < A.Centre.X - 20000.0 || C.X > A.Centre.X + 20000.0 || !CaveLine(A.Actor.Get(), C, Row)) continue;
		if (C.X < Row[0].X - 2500.0 || C.X > Row.Last().X - 600.0) continue;      // not there yet, or nearly out the far side
		AutoCave.Line = Row;
		const bool bWay = AimThroughCave(AutoCave, C);
		const FVector Next = bWay ? AutoCave.Pass : Row[0];
		bool bHolding = false;
		for (int32 i = 0; i < 2; ++i)
		{
			if (!Hooks[i].bAttached) continue;
			AutoHold += Dt;
			if (AutoHold > 3.f) AutoWait = 0.15f; else { bHookDown[i] = true; bHolding = true; }
		}
		if (!bHolding)
		{
			Velocity = FMath::VInterpTo(Velocity, (Next - C).GetSafeNormal() * FMath::Clamp(Velocity.Size(), 1100.0, 1900.0), Dt, 1.5f);   // between ropes: the jets keep the line
			AutoWait -= Dt;
			if (AutoWait <= 0.f)
			{
				const FVector Along = (Next - C).GetSafeNormal();
				AutoAim = C + Along * 1700.0 + FVector(0.0, AutoHand ? 500.0 : -500.0, C.X < Row[0].X ? 700.0 : 1300.0);
				bHookDown[AutoHand] = true;
				AutoHand = 1 - AutoHand;
				AutoWait = 0.15f;
				AutoHold = 0.f;
			}
		}
		// Wedged in here for 3 seconds? Hop 8 m further along the tunnel, and count it: the long test reports these, so a bad cave can't hide.
		if (Wedged(C, Dt, 3.f))
		{
			float Off = 0.f;
			const FVector Hop = PointOn(Row, AlongLine(Row, C, Off) + 800.f);
			++Rescues;
			UE_LOG(LogTemp, Display, TEXT("RESCUE %d: stuck in %s at (%.0f, %.0f, %.0f) m, %.0f m off the line"), Rescues, *A.Actor->FindComponentByClass<UStaticMeshComponent>()->GetStaticMesh()->GetName(), C.X / 100, C.Y / 100, C.Z / 100, Off / 100);
			BodyPos += Hop - C; Velocity = (Hop - C).GetSafeNormal() * 1000.0; AutoStuck = 0.f; ReleaseHook(0); ReleaseHook(1);
		}
		const FRotator See = ((Next - C).GetSafeNormal() * 0.7 + Velocity.GetSafeNormal() * 0.3).Rotation();
		DesktopYaw += FMath::FindDeltaAngleDegrees(DesktopYaw, FMath::Clamp(static_cast<float>(See.Yaw), -70.f, 70.f)) * FMath::Clamp(1.7f * Dt, 0.f, 1.f);
		DesktopPitch += (FMath::Clamp(static_cast<float>(See.Pitch) * 0.6f, -15.f, 18.f) - DesktopPitch) * FMath::Clamp(1.7f * Dt, 0.f, 1.f);
		Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));
		if (Camera.IsValid()) Camera->SetRelativeRotation(FRotator(DesktopPitch + LookExtra, 0.f, 0.f));
		return;
	}
	AutoCave.bDetour = false;

	// WHERE THE ROUTE GOES: it bends as it runs, so look at the rocks 8 to 55 m ahead and find
	// their middle. If there are none that close, take the nearest one further on.
	FVector Ahead = FVector::ZeroVector; int32 Num = 0; FVector Far = C + FVector(3000.0, 0.0, 0.0); double FarX = 1e12;
	for (const FAnchor& A : Anchors)
	{
		if (!A.Actor.IsValid()) continue;
		const double DX = A.Centre.X - C.X;
		if (DX > 800.0 && DX < 5500.0) { Ahead += A.Centre; ++Num; }
		else if (DX >= 5500.0 && DX < FarX) { FarX = DX; Far = A.Centre; }
	}
	Ahead = Num > 0 ? Ahead / Num : Far;

	// Is there rock straight ahead? Then find the open side and lean that way.
	const FVector Going = FVector(FMath::Max(Velocity.X, 600.0), Velocity.Y, Velocity.Z).GetSafeNormal();
	const bool bBlocked = !PathClear(C, C + Going * 2000.0, 120.f);
	if (bBlocked)
	{
		float BestTurn = 1e9f; FVector Way = FVector(0.3, 0.0, 1.0);
		for (float Side = -70.f; Side <= 70.f; Side += 20.f)
			for (float Up = -20.f; Up <= 60.f; Up += 20.f)
			{
				const FVector Dir = FRotator(Up, Side, 0.f).Vector();
				const float Turn = FMath::Abs(Side) + FMath::Abs(Up - 10.f) * 0.8f;
				if (Turn < BestTurn && PathClear(C, C + Dir * 2200.0, 120.f)) { BestTurn = Turn; Way = Dir; }
			}
		MoveInput = FVector(FMath::Clamp(Way.X, -1.0, 1.0), FMath::Clamp(Way.Y * 2.0, -1.0, 1.0), 0.0);
		Velocity = FMath::VInterpTo(Velocity, Way * FMath::Max(Velocity.Size(), 900.0), Dt, 1.6f);   // a burst from the side jets
	}
	else Velocity.Y += FMath::Clamp((Ahead.Y - C.Y) * 1.1 - Velocity.Y * 1.5, -1500.0, 1500.0) * Dt;     // the side jets keep us with the bends of the route

	// On a rope? Hold it until we have passed under the hook, then let go.
	bool bHanging = false;
	for (int32 i = 0; i < 2; ++i)
	{
		if (!Hooks[i].bAttached) continue;
		AutoHold += Dt;
		const FVector To = Hooks[i].Anchor - C;
		if (To.X < 150.0 || To.Size() < 750.0 || AutoHold > 2.6f || (bBlocked && AutoHold > 0.5f && To.X < 900.0)) { AutoWait = 0.22f; AutoHold = 0.f; }
		else { bHookDown[i] = true; bHanging = true; }
	}

	if (!bHanging)
	{
		AutoWait -= Dt;
		if (AutoWait <= 0.f)
		{
			FVector Target;
			if (FindAutoTarget(Target)) AutoAim = Target;
			else AutoAim = C + FVector(1700.0, (AutoHand ? 700.0 : -700.0), 1500.0);                     // in a cave: the roof, a little to one side
			bHookDown[AutoHand] = true;                // press: the code after this fires the hook
			AutoHand = 1 - AutoHand;
			AutoWait = 0.08f;                          // missed? try again a moment later
			AutoHold = 0.f;
		}
		if (bGrounded)
		{
			MoveInput = FVector(1.f, 0.f, 0.f);        // run down the route and jump off
			Velocity.Z = JumpSpeed * 1.2f; Velocity.X = FMath::Max(Velocity.X, 800.0); bGrounded = false;
		}
		else if (Velocity.Z < -1500.0) bBoost = true;  // falling hard: a burst of gas
	}

	// Stay up among the islands, just above their middles, so there is plenty to see.
	if (C.Z < Ahead.Z + 250.0 && Velocity.Z < 900.0) Velocity.Z += FMath::Clamp((Ahead.Z + 250.0 - C.Z) * 2.0, 0.0, 1900.0) * Dt;   // the gas jets lift us back
	// Wedged in a corner for more than a second? Hop back up onto the route and carry on.
	if (Wedged(C, Dt, 1.5f)) { ++Rescues; UE_LOG(LogTemp, Display, TEXT("RESCUE %d: stuck outside at (%.0f, %.0f, %.0f) m"), Rescues, C.X / 100, C.Y / 100, C.Z / 100); BodyPos = FVector(C.X + 600.0, Ahead.Y, Ahead.Z + 2600.0); Velocity = FVector(1000.0, 0.0, 300.0); AutoStuck = 0.f; ReleaseHook(0); ReleaseHook(1); }
	Velocity.X = FMath::Max(Velocity.X, FMath::Min(Velocity.X + 500.0 * Dt, 1300.0));         // and keep us moving down the route

	// The view: look where we are going, slowly, the way a calm person would.
	const FRotator Way = (Velocity.GetSafeNormal() * 0.35 + (Ahead + FVector(1500.0, 0.0, 0.0) - C).GetSafeNormal() * 0.65).Rotation();
	const float WantYaw = FMath::Clamp(static_cast<float>(Way.Yaw), -55.f, 55.f), WantPitch = FMath::Clamp(static_cast<float>(Way.Pitch) * 0.55f + 2.f, -13.f, 15.f);
	DesktopYaw += FMath::FindDeltaAngleDegrees(DesktopYaw, WantYaw) * FMath::Clamp(1.7f * Dt, 0.f, 1.f);
	DesktopPitch += (WantPitch - DesktopPitch) * FMath::Clamp(1.7f * Dt, 0.f, 1.f);
	Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));
	if (Camera.IsValid()) Camera->SetRelativeRotation(FRotator(DesktopPitch + LookExtra, 0.f, 0.f));
}

// =====================================================================================
//  THE PRETEND PLAYER (gr.Auto 2): tests how the swing feels for somebody who isn't good at it.
//  It aims a bit wrong, reacts late and hangs on for 2 to 4 seconds. No jets, no steering help.
// =====================================================================================
void AGrappleRig::TestPlayer(float Dt, bool (&bHookDown)[2])
{
	const FVector C = BodyCenter();
	Gas = GasMax;                                      // this is a test of the swing, not of the fuel
	bReel[0] = bReel[1] = true;
	bBoost = false;
	bHookDown[0] = bHookDown[1] = false;
	FVector Ahead = FVector::ZeroVector; int32 Num = 0; FVector FarOne = C + FVector(3000.0, 0.0, 0.0); double FarX = 1e12;
	const FAnchor* Pick = nullptr; float Best = 1e9f;
	const FVector Look = FRotator(DesktopPitch, DesktopYaw, 0.f).Vector();
	for (const FAnchor& A : Anchors)
	{
		if (!A.Actor.IsValid()) continue;
		const FVector D = A.Centre - C;
		if (D.X > 800.0 && D.X < 5500.0) { Ahead += A.Centre; ++Num; }
		else if (D.X >= 5500.0 && D.X < FarX) { FarX = D.X; FarOne = A.Centre; }
		const bool bCave = A.Actor->ActorHasTag(FName(TEXT("GRCave")));
		if ((D.X < 700.0 && !(bCave && D.X > -A.Radius * 0.6)) || D.Size() > (bCave ? 9000.0 : 4500.0)) continue;
		const FVector U = D.GetSafeNormal();
		const float Score = FMath::Acos(FMath::Clamp(static_cast<float>(FVector::DotProduct(U, FVector(Look.X, Look.Y, 0.0).GetSafeNormal() * 0.9 + FVector(0.0, 0.0, 0.43))), -1.f, 1.f)) + FMath::Abs(static_cast<float>(D.Size()) - 2300.f) / 3500.f + FMath::FRand() * 0.35f;
		if (Score < Best) { Best = Score; Pick = &A; }
	}
	Ahead = Num > 0 ? Ahead / Num : FarOne;
	const FRotator Way = (Ahead - C).Rotation();
	DesktopYaw += FMath::FindDeltaAngleDegrees(DesktopYaw, FMath::Clamp(static_cast<float>(Way.Yaw), -55.f, 55.f)) * FMath::Clamp(2.f * Dt, 0.f, 1.f);
	DesktopPitch += (FMath::Clamp(static_cast<float>(Way.Pitch) * 0.6f, -12.f, 15.f) - DesktopPitch) * FMath::Clamp(2.f * Dt, 0.f, 1.f);
	Pawn->SetActorRotation(FRotator(0.f, DesktopYaw, 0.f));
	if (Camera.IsValid()) Camera->SetRelativeRotation(FRotator(DesktopPitch + LookExtra, 0.f, 0.f));
	MoveInput = FRotator(0.f, DesktopYaw, 0.f).Vector();   // just holds W

	bool bHanging = false;
	for (int32 i = 0; i < 2; ++i)
	{
		if (!Hooks[i].bAttached) continue;
		AutoHold += Dt;
		if (AutoHold > TestHold) AutoWait = FMath::FRandRange(0.2f, 0.5f);
		else { bHookDown[i] = true; bHanging = true; }
	}
	if (bHanging) return;
	AutoWait -= Dt;
	if (AutoWait <= 0.f && Pick)
	{
		AutoAim = Pick->Centre + FMath::VRand() * Pick->Radius * FMath::FRandRange(0.f, 0.7f);
		FVector In, Out;
		if (CaveDoors(Pick->Actor.Get(), In, Out))   // a cave: a person aims at its entrance, then at the roof once inside
		{
			AutoAim = (C.X < In.X - 300.0 ? In + FVector(0.0, 0.0, 900.0) : C + (Out - C).GetSafeNormal() * 1700.0 + FVector(0.0, 0.0, 1300.0)) + FMath::VRand() * 300.0;
		}
		bHookDown[AutoHand] = true;
		AutoHand = 1 - AutoHand;
		AutoWait = FMath::FRandRange(0.2f, 0.45f);
		AutoHold = 0.f;
		TestHold = FMath::FRandRange(2.f, 4.f);
	}
	if (bGrounded) { Velocity.Z = JumpSpeed; bGrounded = false; }
}

// gr.Weight 0 = the lighter swing from before 2 Jan 2027, for comparing. It restarts nothing: try it in the middle of a run.
static FAutoConsoleCommandWithWorldAndArgs GRWeightCmd(TEXT("gr.Weight"), TEXT("gr.Weight 1: the swing with weight. 0: the one before it"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& Args, UWorld* World)
	{
		AGrappleRig::bOldFeel = Args.Num() > 0 && FCString::Atoi(*Args[0]) == 0;
		for (TActorIterator<AGrappleRig> It(World); World && It; ++It)
		{
			if (AGrappleRig::bOldFeel) { It->UseOldFeel(); continue; }
			const AGrappleRig* New = GetDefault<AGrappleRig>();         // the numbers written in GrappleRig.h
			It->ArcTopSpeed = New->ArcTopSpeed; It->ArcPull = New->ArcPull; It->ArcSteer = New->ArcSteer; It->ArcLift = New->ArcLift;
			It->FlingBoost = New->FlingBoost; It->FlingUp = New->FlingUp; It->DodgeStrength = New->DodgeStrength; It->MaxArcAccel = New->MaxArcAccel;
			It->Gravity = New->Gravity; It->AirDragPerSecond = New->AirDragPerSecond; It->MaxSpeed = New->MaxSpeed; It->CaveSpeed = New->CaveSpeed;
		}
	}));

// gr.OldSwing 1 = the straight pull from before, 0 = the arc swing. For comparing the two.
static FAutoConsoleCommandWithWorldAndArgs GROldSwingCmd(TEXT("gr.OldSwing"), TEXT("gr.OldSwing 1: the old straight pull. 0: the arc swing"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& Args, UWorld* World)
	{
		for (TActorIterator<AGrappleRig> It(World); World && It; ++It) It->bArcSwing = Args.Num() > 0 && FCString::Atoi(*Args[0]) == 0;
	}));

static FAutoConsoleCommandWithWorldAndArgs GRAutoCmd(TEXT("gr.Auto"), TEXT("gr.Auto 1: the autopilot swings for you. 2: a clumsy pretend player, for testing. 0: off"),
	FConsoleCommandWithWorldAndArgsDelegate::CreateLambda([](const TArray<FString>& Args, UWorld* World)
	{
		for (TActorIterator<AGrappleRig> It(World); World && It; ++It) 
		{
			const int32 Mode = Args.Num() ? FCString::Atoi(*Args[0]) : 1;
			if (Mode == 2) It->SetTestPlayer(); else It->SetAutoPilot(Mode != 0);
		}
	}));
