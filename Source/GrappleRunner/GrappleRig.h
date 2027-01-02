// =====================================================================================
//  GrappleRig.h  -  the "menu" for the grapple system
// =====================================================================================
//
//  WHAT THIS FILE IS (no coding experience needed)
//  ------------------------------------------------
//  C++ code in Unreal is split into two files:
//    * a ".h" file (this one), called a HEADER. It is like a restaurant menu: it LISTS
//      everything the grapple system has (its settings, its memory, its abilities)
//      without explaining how anything is done.
//    * a ".cpp" file (GrappleRig.cpp). It is the kitchen: it contains the actual
//      step-by-step instructions for each thing listed here.
//
//  WHAT THE GRAPPLE RIG DOES
//  -------------------------
//  You place ONE "GrappleRig" object anywhere in the level. When the game starts it
//  finds the player and takes over how the player moves through the air:
//    - fire a hook from each hand (two hooks, like Attack on Titan gear)
//    - swing on the rope like a pendulum (the rope has a little give, so it doesn't jolt)
//    - draw each rope as a flexible chain that sags, swings and whips
//    - measure how hard the rope pulls on your 70 kg body (in newtons) and let you
//      FEEL it as controller vibration (later: the EXIT SUIT)
//    - reel the rope in to pull yourself up
//    - use gas to boost in the direction you are looking
//    - land on islands and walk, or respawn if you fall into the mist
//
//  CONTROLS
//  --------
//  VR:      Trigger = fire hook / keep holding to stay attached
//           The hook pulls you in by itself (auto-pull); hold Grip to stop pulling and swing
//           A / X / trackpad click = gas boost toward where you look
//  Desktop: Left / right mouse = left / right hook     Shift = stop pulling (swing)
//           Space = jump on the ground, gas boost in the air
//           W A S D = walk     R = respawn on the first island
//  Tests:   press ` while playing, then type  gr.Test snap stiff  (or soft / reel)
//  (Desktop mode exists so the game can be tested without a VR headset.)
//
//  HOW TO TWEAK THE FEEL WITHOUT CODING
//  -----------------------------------
//  Every line below that starts with UPROPERTY(EditAnywhere ...) is a SETTING.
//  In the Unreal editor: click the GrappleRig in the level, look at the Details panel
//  on the right, find the "Grapple" sections and change the numbers. No recompiling.
//
//  UNITS: Unreal measures distance in centimetres. 100 = 1 metre.
//         Speeds are centimetres per second. 1000 cm/s = 36 km/h.
// =====================================================================================

#pragma once   // "only read this file once", stops the compiler reading it twice

// #include = "this file uses things defined in these other files"
#include "CoreMinimal.h"            // Unreal's basic building blocks (vectors, text, lists)
#include "GameFramework/Actor.h"    // "Actor" = anything that can be placed in a level
#include "InputCoreTypes.h"         // names of keyboard keys, mouse buttons, controller buttons
#include "GrappleRig.generated.h"   // auto-written by Unreal; must always be the LAST include

// "Forward declarations": we promise these types exist, without loading their full files yet.
// It keeps compiling fast. The .cpp file includes the real files.
class USkeletalMesh;          // a 3D character with bones (the visible body)
class UAnimSequence;          // one animation (idle, run, in the air)
class USkeletalMeshComponent; // the body placed in the world
class UStaticMesh;            // a 3D shape asset (we use the engine's cylinder for rope links)
class UStaticMeshComponent;   // a visible 3D shape (we use cylinders for ropes, spheres for hook heads)
class UCameraComponent;       // the player's eyes
class USceneComponent;        // anything with a position (we use it for the VR hand controllers)
class APlayerController;      // the bit of Unreal that reads the player's buttons
class APawn;                  // the player's body in the world
class UMaterialInstanceDynamic; // a colour/material we can change while the game runs

// -------------------------------------------------------------------------------------
// One grapple line. There are two of these: [0] = left hand, [1] = right hand.
// A "struct" is just a labelled box that groups a few values together.
// -------------------------------------------------------------------------------------
struct FGrappleHook
{
	bool bAttached = false;                   // true while the hook is stuck in something
	bool bWasDown = false;                    // was the fire button held last frame? (to spot press / release)
	FVector Anchor = FVector::ZeroVector;     // the exact point in the world the hook is stuck to
	float Length = 0.f;                       // current rope length in cm (gets shorter when you reel in)
	// VAULT: the hook bit something LOWER than you. Instead of hanging under it, the rope
	// pulls you up and over so you land on its top (VaultTarget = a point just above the top).
	bool bVault = false;
	FVector VaultTarget = FVector::ZeroVector;
	// THE ARC (31 Dec): the open spot beside or under the rock that this swing carries you through.
	FVector Pass = FVector::ZeroVector;
	bool bDetour = false;                     // flying to a stepping stone first, because rock hides the tunnel
	float LookAgain = 0.f;                    // seconds until we check the way again
	float Stalled = 0.f;                      // how long you've hardly moved on this rope, seconds
	int32 Tries = 0;                          // how many times it has looked for another way past because you were stuck
	float From = 0.f;                         // how far away the bottom of the swing was when the hook bit (so we know how far down you have come)
	float PassedFor = 0.f;                    // seconds since you went through the bottom
	float SlackFor = 0.f;                     // seconds this rope has been hanging loose, doing nothing
	FVector PassedWay = FVector::ZeroVector;  // which way you were flying (seen from above) as you went through the bottom
	bool bCounted = false;                    // (for the long test) this rope has already been written down as a whirl or a hang
	bool bPassed = false;                     // have we been through it yet? (then you're on the way up the other side)
	bool bOver = false;                       // the hook is lower than you: go over it instead of under it
	TArray<FVector> Line;                     // hooked a cave: the middle of its tunnel, as a row of points to fly along (empty = not in a cave)
};

// UCLASS() tells Unreal "this is a type of object you should know about" - so it shows up
// in the editor and can be placed in levels.
UCLASS()
class GRAPPLERUNNER_API AGrappleRig : public AActor   // AGrappleRig IS an Actor (a placeable thing)
{
	GENERATED_BODY()   // Unreal fills in hidden plumbing here. Always needed.

public:
	// The "constructor": runs once when the GrappleRig object is created. It builds the rope shapes.
	AGrappleRig();

	// Tick runs EVERY FRAME (about 90 times a second in VR). This is the heartbeat of the system.
	// DeltaSeconds = how much time passed since the last frame (e.g. 0.011 seconds).
	virtual void Tick(float DeltaSeconds) override;

	// ================================================================================
	//  SETTINGS  (change these in the Details panel, no code needed)
	// ================================================================================

	// ---- Hooks ----
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float MaxFireRange = 6000.f;     // furthest a hook can reach (60 m)
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float AimAssistDegrees = 13.f;   // was 9: easier to hit rocks with a mouse    // if you miss, snap to a grapple rock within this angle
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float MinRopeLength = 250.f;     // reeling stops at 2.5 m so you don't crash into the rock
	// When a hook bites, the rope starts this much SHORTER than the distance (0.9 = 10%
	// shorter), so it pulls tight at once and the swing is tighter (Grey, 15 Nov: "a bit loose").
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float RopeTakeUp = 0.9f;
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float ReelSpeed = 900.f;         // how fast the rope shortens when reeling (9 m/s)
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float ReelPullAccel = 1400.f;    // extra tug toward the hook while reeling
	// Auto-pull (Attack on Titan style): once a hook bites, it reels you toward it by itself.
	// Hold grip (VR) or Shift (desktop) to STOP pulling and swing freely instead.
	// Untick for the old way: swing by default, hold grip / Shift to reel in.
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") bool bAutoPull = true;
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float DesktopHookSpread = 0.08f; // desktop only: left/right hooks aim slightly apart
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float RopeThickness = 1.8f;      // how thick the rope looks (cm)

	// ---- Rope feel (comfort) ----
	// Test T-04 showed a perfectly stiff rope stops you dead when it snaps tight: about 73% of
	// your speed vanishes in one frame. Sudden jolts your inner ear can't feel are a big cause
	// of VR motion sickness. A "soft" rope has a little give, like a spring-loaded reel: it
	// stretches slightly and takes the jolt over a fraction of a second instead.
	// Untick bSoftRope to get the old stiff rope back, so the two can be compared in tests.
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") bool bSoftRope = true;
	// How strongly the rope pulls back for each cm it is stretched. Higher = stiffer, snappier.
	// (The square root of this is how fast the rope "springs": sqrt(64) = 8, so the jolt is
	// spread over roughly 1/8 of a second.)
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") float RopeStiffness = 110.f;  // was 85 (14 Nov), 64 before: Grey found the swing too loose (15 Nov)
	// Stops the rope bouncing like a bungee. 0 = bouncy forever, 1 = no bounce at all.
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") float RopeDampingRatio = 0.65f;
	// Progressive spring (fix for F6): the rope gets stiffer the more it stretches, so a hard
	// catch on a short rope never reaches the safety limit. At this many cm of stretch it is
	// twice as stiff; at double this, five times. 0 = off (plain spring).
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") float RopeProgressiveStretch = 100.f;
	// Safety limit: the rope can never stretch more than this (cm), however hard you fall.
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") float MaxRopeStretch = 115.f;   // was 150 (a little tighter)
	// While reeling in with the soft rope, the reel "stalls" (waits for you to catch up) once
	// the rope is stretched this much (cm). Without this the reel winds faster than you move,
	// the rope stretches like a catapult and flings you (found in the offline model, Tools/rope_model.py).
	UPROPERTY(EditAnywhere, Category = "Grapple|Rope Feel") float ReelStallStretch = 20.f;

	// ---- VR comfort ----
	// At high speed the edges of your view darken, like looking through a wide tunnel. Your
	// eyes' edges sense motion most, so hiding a little there noticeably reduces sickness.
	UPROPERTY(EditAnywhere, Category = "Grapple|Comfort") bool bSpeedVignette = true;
	UPROPERTY(EditAnywhere, Category = "Grapple|Comfort") float VignetteStartSpeed = 1200.f;  // cm/s: starts here...
	UPROPERTY(EditAnywhere, Category = "Grapple|Comfort") float VignetteFullSpeed = 3500.f;   // ...strongest here
	UPROPERTY(EditAnywhere, Category = "Grapple|Comfort") float VignetteStrength = 1.4f;      // 0 = none, 0.4 = normal camera, 2 = strong tunnel
	void UpdateComfort(float DeltaSeconds);

	// ---- The arc swing (31 Dec 2026) ----
	// WHY: the hook used to winch you in a straight line AT the rock. In Grey's own recordings,
	// 56% of the hooks held for more than 1.2 seconds ended with hitting it. Now the game looks
	// for open air under or beside the hook, and the rope carries you through THAT in a curve, up
	// the far side, and lets go at the top so you fly on. Tested first in Tools/swing_model.py.
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") bool bArcSwing = true;           // untick for the old straight pull (console: gr.OldSwing 1)
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcTopSpeed = 3600.f;      // your speed at the BOTTOM of a full swing (cm/s). 2300 before 2 Jan
	// WEIGHT (2 Jan 2027, the same numbers as the browser game, where Grey asked to feel weight): a real swing is slow at
	// the top and fastest at the bottom. This is the top's share of the bottom speed. 1 = the same all the way, like a rail.
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcSlowStart = 0.5f;
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcPull = 4000.f;          // how hard it pulls you along
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcSteer = 3.2f;           // how firmly it lines you up with the open way through
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcLift = 0.22f;           // how much of gravity the rope carries on the way in (1 = you don't sink at all)
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float CaveSpeed = 2600.f;   // top speed on a rope inside a cave, cm/s (slower: tunnels bend)
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float ArcKeepSpeed = 1500.f;     // on the way up the far side, don't get slower than about this
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") bool bAutoLetGo = true;          // let go by itself at the top of the arc (letting go early yourself always works)
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float LetGoAt = 0.45f;           // how far past the hook that is: 0 = right underneath, 1 = level with it
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float FlingBoost = 1.10f;        // letting go past the bottom keeps your speed, and a little more
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float FlingUp = 420.f;           // plus this much upwards
	// Leaning round rock: the game looks this many seconds ahead and bends your flight round anything
	// in the way. It never stops you landing ON something, or climbing (look at the wall and hold Space / A).
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float DodgeSeconds = 0.75f;
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float DodgeStrength = 9.f;       // 0 = off
	// Comfort: nothing the rope does may push you harder than this (cm/s^2; 981 = 1 g).
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float MaxArcAccel = 8500.f;
	// Going round and round level with the hook instead of swinging past it? After this many seconds it lets go as soon as you head where you look.
	UPROPERTY(EditAnywhere, Category = "Grapple|Arc Swing") float WhirlSeconds = 1.1f;

	// ---- Swing feel ----
	// Exaggerates the swing slightly, like a superhero game: while a rope is tight, gravity
	// pulls a bit harder ALONG the swing (never along the rope), so you swing faster and
	// further. 1.0 = real physics; 1.35 = about 16% more speed at the bottom of each arc.
	UPROPERTY(EditAnywhere, Category = "Grapple|Swing Feel") float SwingExaggeration = 1.35f;
	// Wind: a rushing-air sound that gets louder and higher the faster you go.
	UPROPERTY(EditAnywhere, Category = "Grapple|Swing Feel") float WindStartSpeed = 300.f;  // cm/s: wind starts at 11 km/h...
	UPROPERTY(EditAnywhere, Category = "Grapple|Swing Feel") float WindFullSpeed = 3500.f;  // ...and is loudest at 126 km/h
	UPROPERTY(EditAnywhere, Category = "Grapple|Swing Feel") float WindMaxVolume = 0.9f;    // 1.0 = full volume

	// ---- Physics ----
	UPROPERTY(EditAnywhere, Category = "Grapple|Physics") float Gravity = 1400.f;         // real Earth gravity is 980 cm/s^2. A bit more makes you feel heavy in a swing
	UPROPERTY(EditAnywhere, Category = "Grapple|Physics") float AirDragPerSecond = 0.04f; // air resistance: 0.04 = lose 4% of speed per second
	UPROPERTY(EditAnywhere, Category = "Grapple|Physics") float MaxSpeed = 5800.f;        // speed limit (209 km/h) so physics never explodes

	// ---- Gas (the boost) ----
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float GasMax = 100.f;               // full tank
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float GasUsePerSecond = 30.f;       // a full tank lasts about 3 seconds of boosting
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float GasRegenPerSecond = 35.f;     // refills while standing on the ground
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float BoostAccel = 1600.f;          // how hard the boost pushes
	// Endless rules (14 Nov): the rope's reel and every hook burn gas too, so the tank runs out
	// and you have to slice gas canisters to keep going. Empty tank = the rope can't pull you.
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float GasReelPerSecond = 2.5f;      // while a rope is pulling you in (halved 14 Nov: too hard on keyboard)
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float EmptyPullStrength = 0.5f;     // with an empty tank the rope still pulls you in, at this fraction of full strength
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") float GasPerHook = 2.f;             // each hook fired
	UPROPERTY(EditAnywhere, Category = "Grapple|Gas") bool bRefillOnGround = true;        // Endless turns this off: only canisters refill
	// Vault: a hook fired at a point more than this far below you pulls you on top instead of under.
	UPROPERTY(EditAnywhere, Category = "Grapple|Hooks") float VaultBelow = 150.f;

	// ---- The player's body ----
	// The body is treated as a CAPSULE (a pill shape) for bumping into things.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float BodyRadius = 30.f;            // pill is 60 cm wide
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float BodyHalfHeight = 85.f;        // pill is 170 cm tall
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float WalkSpeed = 450.f;            // walking speed on islands
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float JumpSpeed = 520.f;            // jump strength
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float WalkableNormalZ = 0.65f;      // how flat a surface must be to stand on (1 = flat floor, 0 = wall)
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float KillDepthBelowIslands = 4000.f; // fall this far below the lowest island and you respawn

	// ---- Climbing and kicking off rock (15 Nov: "90% of playing is hitting rocks") ----
	// Touch a rock wall in the air and HOLD jump (Space / A): you scramble up it. LET GO: you
	// kick off it, away from the wall and up, towards where you're looking. Reach the top
	// while holding: you pull yourself over the edge. Hit a wall fast without holding: you
	// bounce off a little instead of stopping dead.
	UPROPERTY(EditAnywhere, Category = "Grapple|Climb") float ClimbSpeed = 380.f;      // how fast you scramble up (cm/s)
	UPROPERTY(EditAnywhere, Category = "Grapple|Climb") float WallKickSpeed = 950.f;   // how hard you kick off (cm/s)
	UPROPERTY(EditAnywhere, Category = "Grapple|Climb") float WallKickUp = 650.f;      // plus this much straight up
	UPROPERTY(EditAnywhere, Category = "Grapple|Climb") float WallBounce = 0.35f;      // 0 = stop dead on a wall, 1 = bounce right back
	UPROPERTY(EditAnywhere, Category = "Grapple|Climb") float WallGrace = 0.25f;       // seconds after touching a wall that it still counts
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UAnimSequence> ClimbAnim =
		TSoftObjectPtr<UAnimSequence>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/Jog_Fwd_Uphill.Jog_Fwd_Uphill")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UAnimSequence> KickAnim =
		TSoftObjectPtr<UAnimSequence>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/LaunchPad.LaunchPad")));

	// ---- Desktop testing ----
	UPROPERTY(EditAnywhere, Category = "Grapple|Desktop") float MouseSensitivity = 0.6f;
	UPROPERTY(EditAnywhere, Category = "Grapple|Desktop") float DesktopEyeHeight = 165.f;  // camera height when there is no headset
	UPROPERTY(EditAnywhere, Category = "Grapple|Desktop") bool bShowDebugHud = false;      // test text in the corner (speed, gas, weapon). Off: nothing is stuck to the screen. Console: gr.Hud 1

	// ---- Look ----
	UPROPERTY(EditAnywhere, Category = "Grapple|Look") FLinearColor RopeColor = FLinearColor(1.f, 0.25f, 0.04f); // orange
	// The rope is drawn as one smooth curve made of this many straight bits (more = rounder).
	UPROPERTY(EditAnywhere, Category = "Grapple|Look") int32 RopeLinks = 32;
	UPROPERTY(EditAnywhere, Category = "Grapple|Look") float RopeFlySeconds = 0.10f;       // how long you see the hook flying out. 0 = there at once. Looks only
	UPROPERTY(EditAnywhere, Category = "Grapple|Look") float RopeRipple = 40.f;            // biggest ripple when it's fired, cm. 0 = none
	UPROPERTY(EditAnywhere, Category = "Grapple|Look") float RopeBowDamping = 0.6f;        // how fast its sway settles: 0.2 = sways a lot, 1 = not at all

	// ---- Body ----
	// Your mass in kg. Used to turn the rope's pull into a real force (newtons), which sets
	// how hard the controllers vibrate: the harder the rope pulls, the more you feel it.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float PlayerMass = 70.f;
	// Your visible body (first person): look down and you see your legs, the harness and your
	// arms. Starts as Paragon's Kwang; swap in your own Blender version later.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") bool bShowBody = true;
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<USkeletalMesh> BodyMeshAsset =
		TSoftObjectPtr<USkeletalMesh>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Meshes/Kwang_GDC.Kwang_GDC")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UAnimSequence> IdleAnim =
		TSoftObjectPtr<UAnimSequence>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/Idle.Idle")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UAnimSequence> RunAnim =
		TSoftObjectPtr<UAnimSequence>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/Jog_Fwd.Jog_Fwd")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UAnimSequence> AirAnim =
		TSoftObjectPtr<UAnimSequence>(FSoftObjectPath(TEXT("/Game/ParagonKwang/Characters/Heroes/Kwang/Animations/Jump_Apex.Jump_Apex")));
	// Body parts NOT drawn in first person (12 Nov): the head (you'd see inside it), Kwang's
	// arms (YOUR hands are the game's hands; his arms clipped through them and made two pairs)
	// and his sword (on his back and in his hands in the idle animation). Hiding a bone hides
	// everything below it too: hiding "upperarm_r" hides the whole right arm and hand.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TArray<FName> HiddenBodyBones = {
		TEXT("head"), TEXT("upperarm_l"), TEXT("upperarm_r"), TEXT("weapon_l"), TEXT("weapon_r"), TEXT("weapon_backMount_r") };
	// How far the body sits BEHIND your eyes (cm), so the camera never ends up inside the head.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float BodyBehindEyes = 18.f;
	// Size of the body (1 = as made). Kwang is very tall, so he's scaled down to match a
	// 165 cm eye height; adjust if your shoulders show in front of the camera.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float BodyScale = 0.85f;
	// One whole person, whose own hands hold the blades (1 Jan 2027). Off = the old way: legs only, with separate gloves.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") bool bWholePerson = true;
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float PersonScale = 0.97f;    // his size: at 1 he is 186 cm tall
	// The grapple harness v2 (Art/Harness/make_harness.py): a real climbing harness with
	// ODM gear on it, in three pieces so each follows the bone it's strapped to.
	//   Waist piece -> hip bone: belt, buckle, belay loop, gas engine box, two cable launchers.
	//   Thigh pieces -> each thigh bone: leg loop, straps, blade box and gas tank.
	// Offsets are in the BODY's directions (cm): X = sideways, Y = forward, Z = up.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UStaticMesh> HarnessAsset =
		TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Harness/SM_Harness_Waist.SM_Harness_Waist")));
	// Thigh piece whose outer side is +X, and its mirror image (outer side -X).
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UStaticMesh> ThighHarnessA =
		TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Harness/SM_Harness_ThighA.SM_Harness_ThighA")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UStaticMesh> ThighHarnessB =
		TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Harness/SM_Harness_ThighB.SM_Harness_ThighB")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FName HarnessBone = TEXT("pelvis");   // the hip bone the belt is strapped to
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FName ThighBoneLeft = TEXT("thigh_l");
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FName ThighBoneRight = TEXT("thigh_r");
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FVector HarnessOffset = FVector::ZeroVector;     // nudge the belt (cm)
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FRotator HarnessRotation = FRotator::ZeroRotator; // turn it (Yaw 180 if it faces backwards)
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FVector ThighHarnessOffset = FVector::ZeroVector; // nudge both thigh pieces (X is mirrored per leg)
	// Size of the harness. 1 = made for a normal adult waist; raise it if it sinks into the body.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float HarnessScale = 1.f;
	// The ODM gear itself (harness v3): the sculpted, textured model Naomi downloaded
	// (Art/ThirdParty/make_odm_gear.py). Reel unit at the small of the back, blade boxes and
	// gas tanks along the hips. Held on by the straps above. Empty = no gear.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UStaticMesh> GearAsset =
		TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Harness/SM_ODM_Gear.SM_ODM_Gear")));
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FVector GearOffset = FVector::ZeroVector;   // nudge it (cm): X sideways, Y forward, Z up
	// OUR OWN gear (Art/HipGear, 25 Dec 2026), which replaces the downloaded model above because
	// that one has no licence on record. If it has been imported (Scripts/import_hip_gear.py) the
	// game uses it; if not, nothing changes and the old gear stays. Untick to go back to the old one.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") bool bUseOwnGear = true;
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") TSoftObjectPtr<UStaticMesh> OwnGearAsset =
		TSoftObjectPtr<UStaticMesh>(FSoftObjectPath(TEXT("/Game/GrappleRunner/HipGear/SM_GR_HipGear.SM_GR_HipGear")));
	// Its tilt: gentler than the old gear's, because our sheaths already sweep downwards.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float OwnGearTilt = 6.f;
	// Tilt (degrees): positive lowers the back ends of the blade boxes, like real ODM gear.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float GearTilt = 12.f;
	// Stretch: X widens the gap between the blade boxes so they clear the thighs.
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") FVector GearScale = FVector(1.2f, 1.f, 1.f);
	// Where the rope comes out of each launcher nozzle, in the GEAR's own directions (cm).
	// (With no gear, these are measured from the belt instead.)
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float LauncherSpacing = 15.f;  // sideways from the middle
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float LauncherForward = -7.5f; // forward (minus = behind the hip bone)
	UPROPERTY(EditAnywhere, Category = "Grapple|Body") float LauncherHeight = 2.f;    // up

	// ---- Testing ----
	// When ticked, every frame of play is written to a spreadsheet file (CSV) in
	// Saved/Tests/ when you stop playing: time, position, speed, rope lengths, gas, and
	// what the body last bumped into. These files are the measured evidence for the
	// tests in Docs/TESTS.md (for example, "does the rope ever stretch?").
	UPROPERTY(EditAnywhere, Category = "Grapple|Testing") bool bRecordTelemetry = true;

	// Runs a scripted, repeatable physics test high in the empty sky, with no player input,
	// so the result can be compared exactly with the offline model (Tools/rope_model.py).
	// Start it from the in-game console (press ` while playing):  gr.Test snap stiff
	//   Name: "snap" = hook fired while falling away at 17 m/s; "reel" = hang, then reel in;
	//         "catch" = slack 13.3 m rope caught at 22 m/s (the F6 case from test T-11);
	//         "swing" = let go from level with the anchor on a 15 m rope (a pendulum);
	//         "swingreal" = the same pendulum with SwingExaggeration switched off (real physics);
	//         "perf" = stand at the start looking down the route for 10 s and time every frame.
	//   SoftRope: 0 = stiff rope, 1 = soft rope, -1 = keep the current setting.
	void StartTest(const FString& Name, int32 SoftRope);

	// For other parts of the game (the endless spawner): add a new grapple rock to aim assist,
	// a new vine to the snap check, and read where the player is.
	void AddAnchor(AActor* Anchor);                    // (written out in the .cpp)
	// Every grapple rock's middle, for anyone who needs to pick one (the AI partner).
	struct FAnchor { TWeakObjectPtr<AActor> Actor; FVector Centre = FVector::ZeroVector; float Radius = 0.f; };
	const TArray<FAnchor>& GetAnchors() const { return Anchors; }
	// Endless: the height that counts as "fallen into the mist" follows the route as it climbs.
	void SetKillHeight(float Z) { KillZ = Z; }
	// How many times you've fallen or restarted since Play. The spawner watches this number to
	// know a run is over (it used to guess from how far back you jumped, and missed short runs).
	int32 GetFalls() const { return Falls; }
	// FLOW: hooks landed in a row without standing on the ground. Drives the score multiplier.
	int32 GetHookChain() const { return HookChain; }
	// The weapons zoom the view when aiming; this slows the mouse to match. (They used to
	// overwrite MouseSensitivity itself, which quietly undid the setting in the menu.)
	void SetLookScale(float Scale) { LookScale = Scale; }
	void AddVine(class AGRVine* Vine);
	FVector GetBodyPosition() const { return BodyPos; }

	// For the weapons (GRArsenal): where your eyes and hands are, and how you're moving.
	UCameraComponent* GetEyes() const;                 // (written out in the .cpp)
	USceneComponent* GetHand(int32 Index) const;
	APlayerController* GetPlayerController() const;
	bool IsUsingVR() const { return bVR; }
	class UGRPlayerBody* GetPerson() const;
	void Buzz(int32 Index, float Strength) { Pulse(Index, Strength); }   // for other actors: vibrate a controller
	void PosePerson(const struct FGRGrip& LeftHand, const struct FGRGrip& RightHand, bool bShowArms, float Dt);   // the weapons call this once they know where the handles are
	void SetLook(float Yaw, float Pitch);              // for tests: look this way
	void EndRun() { Respawn(); }                       // something caught you: back to the start (the spawner sees it and builds a fresh run)
	bool bLookAt = false; FVector LookAt = FVector::ZeroVector;      // for tests: while the autopilot flies, keep your eyes on this point
	float LookExtra = 0.f;                             // for tests: the autopilot looks this much further up (+) or down (-)
	float GetGas() const { return Gas; }               // gas left in the tank (the menu's gas bar)
	float GetGasMax() const { return GasMax; }
	void AddGas(float Amount) { Gas = FMath::Clamp(Gas + Amount, 0.f, GasMax); }   // a canister, or the partner sharing
	FVector GetVelocity() const { return Velocity; }
	void UseEndlessRules() { bRefillOnGround = false; }   // called by the endless spawner
	bool IsGrounded() const { return bGrounded; }
	// FOR THE ENEMIES (GREnemies), and nothing more than this: see a hook, drop a hook, jam one hand briefly.
	bool GetHookPoint(int32 Hand, FVector& Out) const { if ((Hand != 0 && Hand != 1) || !Hooks[Hand].bAttached) { return false; } Out = Hooks[Hand].Anchor; return true; }
	FVector GetRopeStart(int32 Hand) const { return RopeStart(Hand == 1 ? 1 : 0); }   // the hip launcher, where the rope leaves your body
	void DropHook(int32 Hand) { if (Hand == 0 || Hand == 1) { ReleaseHook(Hand); } }
	void JamHook(int32 Hand, float Seconds) { if (Hand == 0 || Hand == 1) { JammedUntil[Hand] = GetWorld()->GetTimeSeconds() + Seconds; } }
	void UnjamHook(int32 Hand) { if (Hand == 0 || Hand == 1) { JammedUntil[Hand] = 0.0; } }
	// Is one of your hooks stuck within Radius of this point? (The Hangwell asks: are you hanging from me?)
	bool IsHookedNear(const FVector& Point, float Radius) const
	{
		return (Hooks[0].bAttached && FVector::Dist(Hooks[0].Anchor, Point) < Radius) || (Hooks[1].bAttached && FVector::Dist(Hooks[1].Anchor, Point) < Radius);
	}
	FVector GetBodyVelocity() const { return Velocity; }
	// AUTOPILOT (for filming and for testing the route): picks rocks ahead, aims, fires, lets go.
	// Console: gr.Auto 1 to start, gr.Auto 0 to stop. Desktop only.
	void PutBodyAt(const FVector& Feet, const FVector& Push) { ReleaseHook(0); ReleaseHook(1); BodyPos = Feet; Velocity = Push; bGrounded = false; }   // for tests: stand here, moving like this
	void SetAutoPilot(bool bOn) { bAutoPilot = bOn; bTestPlayer = false; }
	// gr.Auto 2: a clumsy pretend PLAYER for testing. It only presses keys, aims a bit wrong and
	// hangs on too long. No help from the jets, so it shows what the swing itself does.
	void SetTestPlayer() { bAutoPilot = bTestPlayer = true; }
	const TArray<TWeakObjectPtr<class AGRVine>>& GetVines() const { return Vines; }
	// Desktop: with a weapon out, the mouse buttons fire and aim, so the hooks move to Q and E.
	// With empty hands (weapon put away), the mouse buttons fire the hooks again.
	void SetMouseFiresHooks(bool bHooks) { bMouseHooks = bHooks; }
	// VR: is this hand's grip squeezed? (0 left, 1 right). The weapons use it to grab magazines and bolts.
	bool IsTriggerDown(int32 Index) const { return (Index == 0 || Index == 1) && bTriggerNow[Index]; }
	void SetHandBusy(int32 Index, bool bBusy) { if (Index == 0 || Index == 1) bHandBusy[Index] = bBusy; }      // VR: this hand's trigger belongs to a weapon now, not to its hook
	bool IsSwapDown() const { return bSwapNow; }      // VR: the B button, to change weapon
	bool IsGripping(int32 Index) const { return (Index == 0 || Index == 1) && bGripNow[Index]; }
	// Recoil: nudge where you're looking (degrees up, degrees right). Desktop only; in VR your
	// head is never moved for you (that causes motion sickness).
	void AddLookKick(float UpDegrees, float RightDegrees)
	{
		if (!bVR)
		{
			DesktopPitch = FMath::Clamp(DesktopPitch + UpDegrees, -85.f, 85.f);
			DesktopYaw += RightDegrees;
		}
	}

protected:
	// BeginPlay runs ONCE when you press Play. We use it to find grapple rocks and controller buttons.
	virtual void BeginPlay() override;

	// EndPlay runs ONCE when you stop playing. We use it to save the test recording.
	virtual void EndPlay(const EEndPlayReason::Type EndPlayReason) override;

private:
	bool bAutoPilot = false;
	FGrappleHook AutoCave;                                            // the autopilot's own plan for getting through a cave (not a real hook)
	bool bTestPlayer = false;
	void TestPlayer(float DeltaSeconds, bool (&bHookDown)[2]);
	float TestHold = 0.f;                                             // how long the pretend player hangs on this time
	int32 LeadHook = 0;                                               // the hook fired last: that one steers the arc
	float ClearFor(const FVector& From, const FVector& To, float Radius) const;    // 0..1: how much of this way is open air
	void DodgeRock(const FVector& C, float Dt);                       // leans you round rock in your way
	static bool CaveDoors(const AActor* Cave, FVector& OutIn, FVector& OutOut);   // a cave's mouth and main exit
public:
	static void CavePaths(const AActor* Cave, TArray<TArray<FVector>>& Out);   // every way through a cave, as points in the world (the level uses it to keep them open)
	// Only the gear: no day/night clock, planets, extra grass, trees or pollen. For levels that are already finished, like the
	// load-in area (1 Jan: without this it planted 703,000 clumps of grass in there and halved the speed).
	UPROPERTY(EditAnywhere, Category = "Grapple") bool bKeepLevelLook = false;
	// gr.Weight 0 = the swing as it was before 2 Jan 2027 (one speed, little weight, and its three bugs), 1 = the new one. For comparing.
	static bool bOldFeel;
	void UseOldFeel();                                                // puts the old numbers back in
	// For the long test: how often a rope whirled you round, held you against rock in a cave, or hung you under a ledge.
	static int32 Whirls;
	static int32 CaveHangs;
	static int32 LedgeHangs;
	static int32 Swings;
	int32 GetRescues() const { return Rescues; }                      // how often the autopilot had to be lifted out of a corner (the long test writes it down)
private:
	int32 Rescues = 0;
	float WedgeClock = 0.f;                                           // see Wedged
	bool Wedged(const FVector& C, float Dt, float Limit);             // true if the autopilot has hardly moved for this many seconds
	bool CaveLine(const AActor* Cave, const FVector& C, TArray<FVector>& Out) const;   // the middle of a cave's tunnel, as points in the world
	const AActor* CaveAround(const FVector& C) const;                 // the cave you are inside right now (or nothing)
	static float AlongLine(const TArray<FVector>& Line, const FVector& P, float& OutAway);   // how far along the line you are, and how far off it
	static FVector PointOn(const TArray<FVector>& Line, float Along); // the point this many cm along the line
	bool AimThroughCave(FGrappleHook& H, const FVector& C) const;     // picks the next point to fly to on the way through a cave
	void ChooseArc(int32 Index, const AActor* Bitten);                                      // finds the open way past the hook
	float SwingLoad(const FGrappleHook& H, const FVector& C) const;   // how hard the rope holds you right now, in newtons
	void LetGo(int32 Index);                                          // releases a hook, with the fling if you've earned it
	bool IsArc() const { return bArcSwing && TestTimeLeft <= 0.f; }   // the old scripted tests still measure the old pull
	int32 AutoHand = 0;            // which hook fires next (they take turns)
	float AutoHold = 0.f;          // seconds on this rope
	float AutoWait = 0.5f;         // short pause between letting go and the next shot
	float AutoStuck = 0.f; FVector AutoWas = FVector::ZeroVector;   // how long it has been wedged, and where it was
	FVector AutoAim = FVector::ZeroVector;   // where its next hook goes. Your view does NOT follow it, so the picture stays calm
	bool FindAutoTarget(FVector& Out) const;
	bool PathClear(const FVector& From, const FVector& To, float Radius) const;
	void AutoPilot(float DeltaSeconds, bool (&bHookDown)[2]);
	// ================================================================================
	//  MEMORY  (things the rig keeps track of while the game runs; not editable)
	// ================================================================================

	// The four visible shapes: a rope and a hook head for each hand.
	// UPROPERTY() here (without EditAnywhere) just tells Unreal "don't delete these while we use them".
	UPROPERTY() TObjectPtr<UStaticMeshComponent> RopeL;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> RopeR;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> HeadL;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> HeadR;
	UPROPERTY() TObjectPtr<UMaterialInstanceDynamic> RopeMaterial;   // the orange colour
	UPROPERTY() TObjectPtr<UStaticMesh> CylinderAsset;
	UPROPERTY() TObjectPtr<class UAudioComponent> WindAudio;      // plays the wind sound (see UpdateWind)
	UPROPERTY() TObjectPtr<USkeletalMeshComponent> Body;          // plays the body's animations (see UpdateBody). Hidden when there is a Person
	TWeakObjectPtr<class UGRPlayerBody> Person;           // the body you actually see: legs, chest, arms and hands in one (GRPlayerBody)
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Harness;         // the grapple gear on your hips
	UPROPERTY() TObjectPtr<UStaticMeshComponent> Gear;            // the ODM gear (reels, blade boxes, tanks)
	UPROPERTY() TObjectPtr<UStaticMeshComponent> ThighHarnessL;   // leg loop + blade box on the left thigh
	UPROPERTY() TObjectPtr<UStaticMeshComponent> ThighHarnessR;   // ... and on the right thigh
	UPROPERTY() TObjectPtr<UAnimSequence> BodyAnimPlaying;        // which animation the body is playing now
	float WindLevel = 0.f;                                          // 0..1, smoothed, how windy it is right now              // the cylinder shape each rope link is drawn with
	UPROPERTY() TArray<TObjectPtr<UStaticMeshComponent>> RopeLinkMeshes; // left rope's links, then right rope's links

	// The drawn rope (see SimulateRopeShape): the points along its curve, how long ago it was fired, and its bow.
	TArray<FVector> RopePoints[2];
	float RopeAge[2] = {0.f, 0.f};
	FVector RopeBow[2] = {FVector::ZeroVector, FVector::ZeroVector};        // how far the middle is pushed off the straight line
	FVector RopeBowSpeed[2] = {FVector::ZeroVector, FVector::ZeroVector};   // and how fast that is changing
	bool bRopeShapeReady[2] = {false, false};      // has this rope's shape been started since it was fired?
	float RopeTension[2] = {0.f, 0.f};             // how hard each rope is pulling you this frame (newtons)
	float PulseUntil[2] = {0.f, 0.f};              // game time until which a short "hook bit" buzz is playing

	// "Weak" pointers = "I'm looking at this object, but if it disappears, don't crash, just tell me".
	TWeakObjectPtr<APlayerController> PC;       // reads the player's buttons
	TWeakObjectPtr<APawn> Pawn;                 // the player's body
	TWeakObjectPtr<UCameraComponent> Camera;    // the player's eyes / headset
	TWeakObjectPtr<USceneComponent> Hands[2];   // left and right VR controllers
	TArray<FAnchor> Anchors;                    // every rock tagged "GrappleAnchor" and its middle (for aim assist)
	float AnchorTidyIn = 2.f;                   // seconds until rocks that no longer exist are dropped from that list
	TArray<TWeakObjectPtr<class AGRVine>> Vines; // every vine in the level (they snap when you fly through)

	// Lists of controller button names. Different headsets name their buttons differently
	// (Vive, Quest, Index...), so we keep a list per action and accept any of them.
	TArray<FKey> TriggerKeys[2], TriggerAxes[2], GripKeys[2], GripAxes[2], BoostKeys, SwapKeys;
	bool bTriggerNow[2] = { false, false }, bHandBusy[2] = { false, false }, bSwapNow = false;

	FGrappleHook Hooks[2];                         // the two grapple lines: [0] left, [1] right
	double JammedUntil[2] = { 0.0, 0.0 };          // a Snapjaw has this hand's hook until this game time
	FVector BodyPos = FVector::ZeroVector;         // where the player's feet are
	// SMOOTH MOTION: physics moves in fixed 1/120 s steps, but frames don't line up with them
	// (at 90 Hz it's 1 step, 1 step, 2 steps...). Showing the raw position would make the world
	// judder, which is a classic cause of VR sickness. So we remember the previous step and
	// show you the right fraction of the way between the two.
	FVector BodyPosBefore = FVector::ZeroVector;   // the feet one physics step ago
	FVector ShownPos = FVector::ZeroVector;        // the smoothed position actually shown this frame
	int32 Falls = 0;                               // see GetFalls
	int32 HookChain = 0;                           // see GetHookChain
	float GroundedFor = 0.f;                       // seconds stood on the ground (a quick touch doesn't break the chain)
	float LookScale = 1.f;                         // see SetLookScale
	float VignetteNow = 0.f;                       // VR comfort vignette, smoothed
	FVector LastSetLocation = FVector::ZeroVector; // where WE last put the player (to notice teleports)
	FVector Velocity = FVector::ZeroVector;        // current speed AND direction (an arrow in 3D)
	FVector MoveInput = FVector::ZeroVector;       // which way WASD is pushing (desktop)
	FVector RespawnPoint = FVector::ZeroVector;    // the first island's spawn spot
	float Gas = 100.f;                             // gas left in the tank
	float KillZ = -20000.f;                        // fall below this height = respawn
	float Accumulator = 0.f;                       // leftover time for the fixed-step physics (explained in the .cpp)
	float DesktopYaw = 0.f, DesktopPitch = 0.f;    // where the mouse is looking (left-right, up-down)
	bool bGrounded = false;                        // standing on something?
	FVector WallNormal = FVector::ZeroVector;      // which way the last wall we touched faces
	float WallContactTime = -100.f;                // when we last touched a wall (seconds)
	bool bClimbing = false;                        // scrambling up a wall right now?
	float KickAnimUntil = 0.f;                     // show the kick-off animation until then
	bool bVR = false;                              // is a VR headset being used right now?
	bool bReel[2] = {false, false};                // is each hand reeling in?
	bool bBoost = false;                           // is the boost button held?
	bool bJumpWasDown = false;                     // was Space held last frame? (press detection)
	bool bRespawnWasDown = false;                  // was R held last frame?
	bool bDesktopSetupDone = false;                // have we set up the mouse-and-keyboard camera yet?
	bool bGripNow[2] = { false, false };            // VR grip squeezed, per hand (read by the weapons)
	bool bMouseHooks = true;                       // desktop: do the mouse buttons fire the hooks? (no when a weapon is out)

	// Test recording (see bRecordTelemetry above)
	FString Telemetry;                             // the spreadsheet rows collected so far, as text
	float TelemetryClock = 0.f;                    // seconds since Play was pressed
	FString LastHitName = TEXT("none");            // what the body bumped into on the latest physics step
	bool bLastHitPenetrating = false;              // did that bump START inside the object? (a sign of a collision bug)
	FString LastReportedPenetration;               // so the "started inside" warning is logged once per object, not every frame

	// Scripted test in progress (see StartTest)
	FString TestName = TEXT("none");               // which test is running ("none" = normal play)
	float TestTimeLeft = 0.f;                      // seconds until the test ends
	bool bTestReel = false;                        // does this test hold the reel button?
	bool bSoftRopeBeforeTest = true;               // so the rope setting can be put back afterwards
	float SwingExaggerationBeforeTest = 1.f;       // likewise for the swing exaggeration
	float TestPeakFeltG = 0.f;                     // biggest jolt during the test, in g
	float TestMaxStretch = 0.f;                    // most the rope stretched during the test, in cm
	TArray<float> TestFrameTimes;                  // perf test: how long each frame took (seconds)
	void EndTest();                                // finish the test, report, and respawn

	// ================================================================================
	//  ABILITIES  (each one is written out step by step in GrappleRig.cpp)
	// ================================================================================
	bool EnsurePlayer();                              // find the player, camera and hands
	void ReadInput(float DeltaSeconds);               // read buttons / mouse
	void Simulate(float Dt);                          // one small step of physics
	void MoveWithCollision(const FVector& From, const FVector& To); // move without going through rocks
	void UpdateVisuals();                             // draw the ropes and aim dots
	void FireHook(int32 Index);                       // shoot hook 0 (left) or 1 (right)
	void ReleaseHook(int32 Index);                    // let go of a hook
	void Respawn();                                   // put the player back on the first island
	void Pulse(int32 Index, float Amplitude);         // vibrate a VR controller
	void SnapVines(const FVector& From, const FVector& To);   // break any vine the body flew through this frame
	void SimulateRopeShape(int32 Index, float DeltaSeconds); // works out the curve the rope is drawn along
	void FeelRopeTension();                           // vibrate each controller by how hard its rope pulls
	void UpdateWind(float DeltaSeconds);              // wind sound louder / higher the faster you move
	void SetUpPerson();                               // swaps the plain animated body for the Person, gear included
	void SetUpBody();                                 // create the visible body and harness (once)
	void UpdateBody();                                // keep the body under your eyes and pick its animation
	static bool IsHealthyMesh(const UStaticMesh* Mesh);   // false for a missing or damaged model (size "not a number")
	UStaticMeshComponent* StrapToBone(UStaticMesh* Mesh, FName Bone, const FVector& OffsetCm, const FQuat& Turn, const FVector& Stretch = FVector::OneVector); // fix one harness piece to a bone
	FVector RopeStart(int32 Index) const;             // where a rope leaves the body (harness launcher, or hand)
	void RecordTelemetry(float DeltaSeconds);         // add this frame as one row of the test spreadsheet
	void SaveTelemetry();                             // write the spreadsheet to Saved/Tests/

	void GetAim(int32 Index, FVector& OutStart, FVector& OutDir) const;   // where a hand is pointing
	bool FindTarget(int32 Index, FVector& OutPoint, AActor** OutActor = nullptr) const;               // what a hook would hit
	FVector HandPosition(int32 Index) const;                             // where the rope starts
	FVector BodyCenter() const { return BodyPos + FVector(0.f, 0.f, BodyHalfHeight); } // middle of the body (feet + half height)

	bool AnyDown(const TArray<FKey>& Keys) const;                    // is ANY of these buttons pressed?
	bool AnyAxis(const TArray<FKey>& Keys, float Threshold) const;   // is ANY of these triggers squeezed past a point?
	static void AddKeys(TArray<FKey>& Out, std::initializer_list<const TCHAR*> Names); // build a button list
};
