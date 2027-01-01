// =====================================================================================
//  GRArsenal.h  -  your weapons: switch, aim, scope, fire, reload, slash
// =====================================================================================
//
//  WHAT THIS IS
//  One actor that looks after every weapon the player can hold. The grapple rig spawns it
//  when you press Play. Each weapon is one "slot" in the Weapons list (edit them in the
//  Details panel). What a weapon does depends on its Kind:
//    Rifle / SMG    hold the left mouse button to keep firing
//    Burst          one click = 3 quick shots
//    Pistol         one click = one shot
//    Sniper         one shot, then a pause; aiming looks through the scope (zoom + reticle)
//    Knife / Swords left click = quick slash, right click = heavy stab
//    Hands          nothing in your hands: the mouse buttons fire the grapple hooks again
//
//  THREE WEAPONS (Naomi, 11 Nov; blades 12 Nov): 1 twin ODM blades, 2 rifle, 3 sniper.
//
//  THE TWIN BLADES (12 Nov)
//  One sword in each hand, Attack on Titan style. Left click = a quick slash (the blades take
//  turns), right click = a heavy X-shaped cross-cut with both. The blades really cut: every
//  frame of a swing, each blade's path is handed to GRCutter, which slices plants and props in
//  one hit and takes several hacks to fell a tree (see GRCutter.h).
//  The hands are fitted to the grip automatically: from the curled finger joints of the
//  "grasp" pose we work out where the hollow of the fist is and which way it points, then
//  move the hand so that hollow sits exactly round the sword's grip (FitHandToBlade).
//
//  HANDS DO THE RELOADING
//  Two hands are drawn (the VR template's hand models): the right one on the grip, the left on
//  the foregrip. A reload is the left hand doing the work: it grabs the magazine, pulls it out,
//  drops to the belt for a fresh one and slaps it in. The sniper is bolt action: after each
//  shot the left hand works the bolt. In VR this becomes MANUAL (see VRReload in the .cpp):
//    grip near the magazine and pull = eject   |   grip at your left hip = take a fresh one
//    bring it to the magwell = it clicks in    |   sniper: grab the bolt, pull back = next round
//
//  DESKTOP CONTROLS (for testing before the headset arrives)
//    1 / 2 / 3, mouse wheel  switch weapon     X  put the weapon away (hands free)
//    Left mouse            fire / slash        Right mouse  aim down sights / heavy stab
//    T                     reload              Q / E  left / right grapple hook
//
//  "RIGGED" ANIMATION WITHOUT AN ANIMATOR
//  These models have no animations of their own, so the movement is worked out in code
//  every frame ("procedural animation"). The weapon's place in front of your eyes is the
//  sum of a few small motions, each explained in the .cpp:
//    hip <-> aim (blend)  +  recoil kick  +  sway (lags behind the mouse)  +  walk bob
//    +  switch (lower, swap, raise)  +  reload (tilt and dip)  +  slash / stab curves.
//  Aiming uses the "Sight" point saved in each model (see Art/ThirdParty/make_skin_weapons.py):
//  the gun is moved so that point sits exactly on the line your eye looks along.
//
//  THE CAMERA RULE (CLAUDE.md)
//  Shots are traced from the player's EYES (first person: the camera is the eyes) or, in VR,
//  from the weapon in the hand. Never from a third-person camera.
//
//  VR NOTE
//  In the headset the weapon is held by the controller and the view is never zoomed or
//  kicked for you (zooming the whole view makes people sick). Trigger-to-fire in VR comes
//  with the headset step; for now VR just holds the weapon.
//
//  HOW TO READ THIS FILE
//  - "UENUM" / "USTRUCT" / "UCLASS" + "UPROPERTY(EditAnywhere)" = Unreal can show and edit it.
//  - Distances are centimetres, angles are degrees, times are seconds.
// =====================================================================================
#pragma once

#include "CoreMinimal.h"
#include "GameFramework/Actor.h"
#include "Brushes/SlateColorBrush.h"
#include "GRArsenal.generated.h"

class AGrappleRig;
class AGRCutter;
class UStaticMesh;
class UStaticMeshComponent;
class UPointLightComponent;
class UMaterialInterface;
class UMaterialInstanceDynamic;
class SWidget;

// What kind of weapon a slot holds (decides how it fires and moves).
UENUM(BlueprintType)
enum class EGRWeaponKind : uint8
{
	Hands,     // nothing held
	Rifle,     // automatic
	SMG,       // automatic, fast, weaker
	Burst,     // 3-round bursts
	Pistol,    // one shot per click
	Sniper,    // one big shot, scope
	Knife,     // melee, one blade
	Swords,    // melee, a blade in each hand (ODM swords)
	Sunlance         // Aeloria's light-caster: see GRSunlance.h
};

// -------------------------------------------------------------------------------------
// One weapon slot. Everything here can be changed in the Details panel (Weapons > [n]).
// -------------------------------------------------------------------------------------
USTRUCT(BlueprintType)
struct FGRWeapon
{
	GENERATED_BODY()

	UPROPERTY(EditAnywhere, Category = "Weapon") FString Name;
	UPROPERTY(EditAnywhere, Category = "Weapon") EGRWeaponKind Kind = EGRWeaponKind::Rifle;
	UPROPERTY(EditAnywhere, Category = "Weapon") TSoftObjectPtr<UStaticMesh> Mesh;       // right hand
	UPROPERTY(EditAnywhere, Category = "Weapon") TSoftObjectPtr<UStaticMesh> LeftMesh;   // left hand (twin blades)
	UPROPERTY(EditAnywhere, Category = "Weapon") TSoftObjectPtr<UStaticMesh> FallbackMesh; // used until Mesh has been imported
	UPROPERTY(EditAnywhere, Category = "Weapon") float Scale = 0.75f;                    // the models are a little big for a person

	// ---- Where it's held (desktop, from the eyes: forward, right, up) ----
	UPROPERTY(EditAnywhere, Category = "Weapon|Hold") FVector HipOffset = FVector(30.f, 13.f, -15.f);
	UPROPERTY(EditAnywhere, Category = "Weapon|Hold") FRotator HipTurn = FRotator(0.f, -4.f, 0.f);   // angled in a little, like a real hold
	UPROPERTY(EditAnywhere, Category = "Weapon|Hold") float AimDistance = 20.f;   // how far in front of the eye the sight sits when aiming

	// ---- Firing ----
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float Damage = 40.f;
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float FireRate = 9.75f;      // shots per second
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") int32 Magazine = 25;
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float ReloadSeconds = 2.5f;
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float SpreadHip = 2.f;       // degrees of random spread from the hip...
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float SpreadAim = 0.25f;     // ...and when aiming
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float RecoilKick = 0.7f;     // degrees your view climbs per shot
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float Range = 25000.f;       // 250 m
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") float AimFOV = 70.f;         // view angle when aiming (desktop); 0 = no zoom
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") bool bScope = false;         // aiming looks through a scope (hide the gun, show a reticle)
	UPROPERTY(EditAnywhere, Category = "Weapon|Fire") FLinearColor TracerColour = FLinearColor(1.f, 0.55f, 0.15f);

	// ---- Melee ----
	UPROPERTY(EditAnywhere, Category = "Weapon|Melee") float Reach = 160.f;        // how far a slash reaches from your eyes

	// ---- Hands and reloading (points on the weapon, in the model's own centimetres; X = toward the muzzle) ----
	UPROPERTY(EditAnywhere, Category = "Weapon|Reload") FVector SupportHand = FVector(28.f, 0.f, -4.f);   // where the left hand holds (foregrip)
	UPROPERTY(EditAnywhere, Category = "Weapon|Reload") FVector MagazinePoint = FVector(10.f, 0.f, -9.f); // the magazine / magwell
	UPROPERTY(EditAnywhere, Category = "Weapon|Reload") FVector BoltPoint = FVector(-2.f, 4.f, 5.f);      // the bolt handle (bolt-action rifles)
	UPROPERTY(EditAnywhere, Category = "Weapon|Reload") bool bBoltAction = false;   // pull the bolt after every shot
	UPROPERTY(EditAnywhere, Category = "Weapon|Reload") TSoftObjectPtr<UStaticMesh> MagazineMesh;   // optional: the magazine shown in the hand

	// ---- Animated arms (First Person Rifle Animation pack): real hands + rigged gun, real reload ----
	UPROPERTY(EditAnywhere, Category = "Weapon|Arms") bool bAnimatedArms = false;
	UPROPERTY(EditAnywhere, Category = "Weapon|Arms") TSoftObjectPtr<class USkeletalMesh> ArmsWeapon;   // rigged gun (magazine and bolt move)
};

UCLASS()
class GRAPPLERUNNER_API AGRArsenal : public AActor
{
	GENERATED_BODY()

public:
	// For the menu (GRMenu): pick a weapon slot, and which slot is in your hands (-1 = none).
	void Equip(int32 Slot) { StartSwitch(Slot); }
	int32 HeldSlot() const { return (!bHolstered && Weapons.IsValidIndex(Current)) ? Current : -1; }

	AGRArsenal();
	void ApplyTuning(bool bArms, const FVector& Location, const FRotator& Turn);   // gr.Arms / gr.Gun console commands
	bool GetAmmo(int32& OutNow, int32& OutMax) const;   // rounds left in the held gun; false if it's not a gun
	void TestSlash(bool bBoth) { StartMelee(bBoth); }   // for tests
	void TestWeapon(int32 Slot) { StartSwitch(Slot); }
	void TestShoot(float HoldSeconds);                  // for tests: press the Sunlance's fire button for this long
	void TuneBlades(const FVector& Location, const FRotator& Turn, float Slide, float Twist);   // gr.Blades console command
	virtual void Tick(float DeltaSeconds) override;

	// The slots. Keys 1-9 and 0 pick the first ten; the mouse wheel steps through all of them.
	UPROPERTY(EditAnywhere, Category = "Arsenal") TArray<FGRWeapon> Weapons;
	UPROPERTY(EditAnywhere, Category = "Arsenal") int32 StartWeapon = 0;   // 0 = the first slot (the blades)

	// ---- Feel ----
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float AimSeconds = 0.18f;    // time to raise the sights
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float SwitchSeconds = 0.3f; // time to put one weapon away and draw the next
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float SwayAmount = 0.6f;     // how much the weapon lags behind the mouse
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float BobAmount = 1.f;       // walk bob strength
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float RecoilRecovery = 10.f; // how fast the gun settles after a shot
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float SlashSeconds = 0.32f;
	UPROPERTY(EditAnywhere, Category = "Arsenal|Feel") float StabSeconds = 0.55f;

	// ---- Hands (the VR template's hand models) ----
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") TSoftObjectPtr<class USkeletalMesh> RightHandModel =
		TSoftObjectPtr<class USkeletalMesh>(FSoftObjectPath(TEXT("/Game/XRMannequins/Meshes/SKM_MannyXR_right.SKM_MannyXR_right")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") TSoftObjectPtr<class USkeletalMesh> LeftHandModel =
		TSoftObjectPtr<class USkeletalMesh>(FSoftObjectPath(TEXT("/Game/XRMannequins/Meshes/SKM_MannyXR_left.SKM_MannyXR_left")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") TSoftObjectPtr<class UAnimationAsset> GraspPose =
		TSoftObjectPtr<class UAnimationAsset>(FSoftObjectPath(TEXT("/Game/XRMannequins/Animations/A_MannequinsXR_Grasp_Right.A_MannequinsXR_Grasp_Right")));
	// How a hand model sits on a grip point (tune these if a hand looks twisted).
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") float GraspAmount = 1.f;   // how closed the fists are (0 open .. 1 fist)
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") TSoftObjectPtr<class UMaterialInterface> HandMaterial =
		TSoftObjectPtr<class UMaterialInterface>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Weapons/Materials/M_GR_Glove.M_GR_Glove")));   // dark leather gloves
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") FVector RightHandOffset = FVector(-3.f, -3.5f, 4.5f);
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") FRotator RightHandTurn = FRotator(-25.f, 0.f, 90.f);
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") FVector LeftHandOffset = FVector(-3.f, 3.5f, 4.5f);
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") FRotator LeftHandTurn = FRotator(-25.f, 0.f, -90.f);
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") FVector BeltPoint = FVector(10.f, -16.f, -60.f);   // left hip pouch, from the eyes (desktop)
	UPROPERTY(EditAnywhere, Category = "Arsenal|Hands") float BoltSeconds = 0.7f;

	// ---- Animated arms: hands, gloves and the animations they play (from the Fab pack) ----
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TSoftObjectPtr<class USkeletalMesh> ArmsModel =
		TSoftObjectPtr<class USkeletalMesh>(FSoftObjectPath(TEXT("/Game/FirstPersonRifleAnimations/Hands/Female/SKM_FirstPersonHand_Female.SKM_FirstPersonHand_Female")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TSoftObjectPtr<class USkeletalMesh> GlovesModel =
		TSoftObjectPtr<class USkeletalMesh>(FSoftObjectPath(TEXT("/Game/FirstPersonRifleAnimations/Hands/Female/SKM_GlovesHalf_Female.SKM_GlovesHalf_Female")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") FVector ArmsOffset = FVector(-5.f, 0.f, -155.f);   // from the eyes (arms mesh origin is at the feet)
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") FRotator ArmsTurn = FRotator(0.f, -90.f, 0.f);
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") FName GunBone = TEXT("hand_r");                 // where the gun is held
	// The pack's own animation blueprints run the idle / walk / aim layers; we play its montages
	// (one-off clips: draw, fire, reload) on top, exactly like the pack's demo character does.
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TSoftClassPtr<class UAnimInstance> ArmsAnimBP =
		TSoftClassPtr<class UAnimInstance>(FSoftObjectPath(TEXT("/Game/FirstPersonRifleAnimations/Demo/FirstPersonArms/Animations/FirstPerson_AnimBP.FirstPerson_AnimBP_C")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TSoftClassPtr<class UAnimInstance> GunAnimBP =
		TSoftClassPtr<class UAnimInstance>(FSoftObjectPath(TEXT("/Game/FirstPersonRifleAnimations/Animations/Weapons/ABP_Weapon_Rifle.ABP_Weapon_Rifle_C")));
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TMap<FName, TSoftObjectPtr<class UAnimMontage>> ArmsMontages;   // Draw, Holster, Fire, ADSFire, Reload, ReloadEmpty
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TMap<FName, TSoftObjectPtr<class UAnimMontage>> GunMontages;    // Fire, Reload, ReloadEmpty
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TMap<FName, TSoftObjectPtr<class UAnimSequenceBase>> ArmsAnims;    // fallback clips if the blueprint is missing
	UPROPERTY(EditAnywhere, Category = "Arsenal|Arms") TMap<FName, TSoftObjectPtr<class UAnimSequenceBase>> GunAnims;     // Idle, Fire, Reload, ReloadEmpty

	// ---- Twin blades: how the hands hold them, and how fast a VR swing must be to cut ----
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") bool bRealArmsOnBlades = true;   // hold the blades with the realistic arms (false = old template hands)
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") FVector FingerCurl = FVector(74.f, 92.f, 60.f);   // degrees each finger joint bends (knuckle, middle, tip) to close the fist
	// How the thumb closes over the index and middle fingers: X and Y = how far its first two joints
	// turn towards those fingertips (0 = not at all, 1 = all the way), Z = degrees its tip bends in.
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") FVector ThumbWrap = FVector(0.55f, 0.9f, 25.f);
	// Turn the real fists round the handles. 180 = the back of each hand faces up and outwards and the
	// wrist stays nearly straight (worked out on 23 Dec by posing the arms outside Unreal: 0 bent the
	// wrists by up to 98 degrees, which no real wrist can do).
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float ArmsGripTwist = 180.f;
	// A real hand holds a handle diagonally across the palm, not straight across: this is that angle.
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float GripLean = 30.f;
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float ElbowOut = 0.9f;        // how much the elbows point outwards (0 = straight down)
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float GripSlide = 0.f;      // move both hands along the grip (cm, + = toward the blade); 0 = fist centred on the grip
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float GripTwist = 115.f;    // turn the hands round the grip (degrees; the left hand turns the opposite way). 115 = back of each hand facing outwards, fingers wrapped on the inside, like a normal sword grip
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") FRotator GripFix = FRotator(90.f, 0.f, 0.f);   // extra turn of the fists on the grips (pitch, yaw, roll in the grip frame); 90 pitch = grip runs through the fist, lined up live 28 Nov
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") float MinCutSpeed = 250.f;  // VR: the blade tip must move this fast (cm/s) to cut
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") FVector VRGripOffset = FVector(2.f, 0.f, -3.f);   // VR: where the grip sits in the controller
	UPROPERTY(EditAnywhere, Category = "Arsenal|Blades") FRotator VRGripTurn = FRotator(-55.f, 0.f, 0.f);  // VR: blade tilted forward out of the fist

	// Glowing material for tracers and sparks (made by Scripts/import_skin_weapons.py).
	UPROPERTY(EditAnywhere, Category = "Arsenal|Effects") TSoftObjectPtr<UMaterialInterface> GlowMaterial =
		TSoftObjectPtr<UMaterialInterface>(FSoftObjectPath(TEXT("/Game/GrappleRunner/Weapons/FX/M_WeaponGlow.M_WeaponGlow")));

protected:
	virtual void BeginPlay() override;
	virtual void EndPlay(const EEndPlayReason::Type Reason) override;

private:
	// ---- Who and what ----
	TWeakObjectPtr<AGrappleRig> Rig;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> RightMesh;     // the weapon in your right hand
	UPROPERTY() TObjectPtr<UStaticMeshComponent> LeftMesh;      // the second blade
	UPROPERTY() TObjectPtr<UPointLightComponent> MuzzleLight;   // the flash of light when a gun fires
	UPROPERTY() TArray<TObjectPtr<UStaticMeshComponent>> Effects;   // tracers and sparks, reused
	UPROPERTY() TObjectPtr<UStaticMesh> Cylinder;                   // the shape tracers and sparks are drawn with
	TArray<float> EffectLife;                                    // seconds left for each effect
	TArray<float> EffectLifeStart;
	TArray<FVector> EffectScale;

	// ---- State ----
	int32 Current = -1;           // slot being held (or being drawn)
	int32 Pending = -1;           // slot we're switching to (-1 = not switching)
	bool bHolstered = false;      // X: hands free
	TArray<int32> Ammo;           // bullets left in each slot's magazine
	float AimAlpha = 0.f;         // 0 = hip, 1 = fully aimed
	float SwitchTime = 0.f;       // counts up during a switch
	float Cooldown = 0.f;         // time until the next shot is allowed
	float ReloadLeft = 0.f;       // >0 while reloading
	int32 BurstLeft = 0;          // shots still to come in this burst
	float RecoilPitch = 0.f;      // visual kick of the gun (degrees), settles back to 0
	float RecoilBack = 0.f;       // visual push back toward you (cm)
	FVector2D Sway = FVector2D::ZeroVector;
	float BobPhase = 0.f;
	float MeleeTime = -1.f;       // <0 = not swinging; otherwise seconds into the swing
	bool bHeavy = false;          // this swing is the heavy stab
	bool bMeleeHit = false;       // already checked for hits this swing
	bool bLeftBlade = false;      // swords: which blade swings this time
	float BaseFOV = 90.f;
	float BaseVignette = 0.4f;
	bool bHaveBaseFOV = false;
	float MuzzleFlash = 0.f;      // seconds of muzzle light left
	bool bWantAim = false;        // right mouse held (guns)
	bool bSwapped = false;        // during a switch: has the new weapon been swapped in yet?
	float BoltTime = -1.f;        // sniper: <0 = not working the bolt; otherwise seconds into it
	// VR manual reload
	bool bMagIn = true;           // is a magazine in the gun?
	bool bMagInLeftHand = false;  // is the left hand holding a magazine?
	bool bChambered = true;       // is a round ready to fire? (bolt action)
	bool bGripWas[2] = { false, false };
	FVector BoltGrabStart = FVector::ZeroVector;
	bool bBoltHeld = false;
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> HandR;     // the hands
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> HandL;
	UPROPERTY() TObjectPtr<UStaticMeshComponent> HeldMag;           // magazine in the left hand during a reload
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> Arms;      // animated first-person arms
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> Gloves;
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> ArmsGun;   // the rigged gun in the arms' right hand
	FName ArmsState;              // which arms animation is playing
	float ArmsOneShotLeft = 0.f;  // time left in a one-off animation (fire, reload, draw) before going back to idle
	bool UsingArms() const;
	void PlayArms(FName Anim, bool bLoop, bool bAlsoGun = true);
	void UpdateArms(float Dt, const FVector& LocDelta, const FRotator& TurnDelta);
	void HandsToPerson(float Dt);  // guns: your body's hands follow the gun's own (unseen) hands
	void UpdateHands(float Dt);   // place the hands on the weapon (and do the reload / bolt choreography)
	void VRReload();              // the manual VR reload (headset only)

	// ---- Twin blades ----
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> HandLM;
	// ---- Real arms on the blades (28 Nov / 5 Dec) ----------------------------------
	// The template VR hands have one stiff grab pose and no forearms, so they could never hold
	// a handle properly. Instead the blades are held by the realistic first-person arms (the same
	// arms the rifle uses): every finger and the thumb are bent into a fist by code, and each arm
	// reaches its grip by bending the shoulder and elbow (two-bone IK). See UpdateBladeArms.
	UPROPERTY() TObjectPtr<class UPoseableMeshComponent> BladeArms;   // arms we pose bone by bone
	UPROPERTY() TObjectPtr<class USkeletalMeshComponent> BladeGloves; // the half gloves, copying the arms
	bool UpdateBladeArms();                                           // false = couldn't (missing mesh/bones): fall back to the old hands
	void SolveBladeArm(bool bRight, const UStaticMeshComponent* Blade, TArray<FTransform>& Local, TArray<FTransform>& CS);   // left hand on the blades: the right hand mirrored (so it gets the same grasp pose)
	TWeakObjectPtr<AGRCutter> Cutter;                              // does the actual cutting
	FVector BladePrev[2][2] = { { FVector::ZeroVector, FVector::ZeroVector }, { FVector::ZeroVector, FVector::ZeroVector } };                                       // [left/right][handle end, tip] last frame
	bool bBladePrevValid[2] = { false, false };
	int32 SwingIds[2] = { 0, 0 };                                  // each swing gets a number so a thing is hit once per swing
	int32 NextSwingId = 1;
	bool bVRSwinging[2] = { false, false };
	float HapticLeft[2] = { 0.f, 0.f };
	FQuat SwordFrame(const UStaticMeshComponent* Part) const;      // which way the blade points and the edge faces, in the model's own space
	bool BladeEnds(const UStaticMeshComponent* Part, FVector& Base, FVector& Tip) const;
	void AnimateSwords(float Dt, const FVector& ExtraLoc, const FRotator& ExtraTurn);
	void FitHandToBlade(class USkeletalMeshComponent* Hand, const UStaticMeshComponent* Blade);
	void CutWithBlades(float Dt);

	// ---- Scope reticle (a flat overlay; desktop only) ----
	TSharedPtr<SWidget> Reticle;
	FSlateColorBrush ReticleBrush = FSlateColorBrush(FLinearColor(0.f, 0.f, 0.f, 0.9f));

	// ---- Steps (each one explained in the .cpp) ----
	bool FindRig();
	void SetDefaultWeapons();
	void ReadInput(float Dt);
	void UseSunlance(float Dt);                                     // fire button, charge and moving parts of the Sunlance
	UPROPERTY() TObjectPtr<class AGRSunlance> Sunlance;
	bool bSunFire = false, bSwapWas = false;
	bool HoldsSunlance() const;
	void StartSwitch(int32 Slot);
	void ShowSlot(int32 Slot);
	void Fire();
	void StartReload();
	void StartMelee(bool bHeavyStab);
	void MeleeHit();
	void Animate(float Dt);
	void UpdateEffects(float Dt);
	void ShowEffect(const FVector& From, const FVector& To, float Thickness, float Life, const FLinearColor& Colour);
	void SnapVinesAlong(const FVector& From, const FVector& To, float Radius);
	void ShowReticle(bool bShow);
	FVector SightPoint(const UStaticMeshComponent* Part) const;    // the model's "Sight" point, in its own space
	FVector MuzzleWorld() const;                                   // where the barrel ends, in the world
	bool IsGun(EGRWeaponKind Kind) const;
	bool IsBlade(EGRWeaponKind Kind) const { return Kind == EGRWeaponKind::Knife || Kind == EGRWeaponKind::Swords; }
	const FGRWeapon* Held() const { return (!bHolstered && Weapons.IsValidIndex(Current)) ? &Weapons[Current] : nullptr; }
};
