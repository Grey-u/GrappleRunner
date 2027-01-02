# Grapple Runner: Dev Log

One entry per work session: what was built, what broke, and what was learned. Newest at the bottom.

---



## 1 Jan 2027, night: he hunts like an animal now
The first chase worked, but the dragon hung behind the player on an invisible stick, flew in a straight line and made no sound. I studied how Temple Run does it: the monster is there from the first step, every stumble brings it to your shoulder, a second one gets you caught, and clean running shakes it off. Then I rebuilt him.
**His brain** has three moods: fly, leap, run. He feels for rock with invisible rays, picks a landing spot, jumps along a smooth curve, gallops over the rock and kicks off again. **His body** follows the path his shoulders took, like a train on rails, and his neck turns to watch you. **His feet** make a sound at the moment they really land. All sounds are made from noise and sine waves (`chase_sounds.py`).
**Tested by an automatic player in the standalone game:** 4.8 km without a fall or crash; all 12 attacks can be beaten and doing nothing loses. In an 80 second test he spent 41% flying, 36% leaping and 22% running on rock, and his neck was inside a rock 1.5% of the time. Two eyes: 98 pictures a second while he hunts, 90 while he attacks, on a monitor.
**Mistake:** his breath was invisible at first. The mist stopped in the air while the player flew on at 16 m a second. Now it travels along with the player.

## 1 Jan 2027, late: something is behind you
The endless run had no reason to hurry. Now Halfsong hunts you through it. He has his own steady speed, so swinging well leaves him behind and hanging about lets him catch up. You hear his half song getting louder, and your controllers beat like a heart.
When he catches you, he attacks with one of twelve movements: three bites, a claw rake, a double claw slam, horns, tail, bell, wing, a roar, a coil and a corkscrew. They are made in code by bending the line his body lies along, so he can never stretch. Each has a wind-up, and a light shows which part is coming.
**Tested:** an automatic player beat all twelve with the blades, and lost when it did nothing. 96 pictures a second for two eyes with him beside you, on a monitor.
**Mistakes:** three attacks couldn't be blocked at first, because Unreal had renamed his joints and the game was watching the wrong spot. And once he passed 50 cm from the player's face, so now there is a hard limit of 1.8 m.

## 1 Jan 2027, night: the birds were flying backwards
The stone birds that attack you looked like bundles of sticks. I was about to replace them, but comparing them with the original model showed the model was fine and my code was wrong. Unreal flips one direction when it imports from Blender, so every bird had been flying at the player tail first. They were also level, so you only saw the thin edge of each stone wing.
Now they come beak first in a shallow dive, with a small lamp so they stand out from the rock. In the automatic test 32 were cut and 13 got past. Not tried in a headset yet.
**Lesson:** a passing test didn't notice. The blades could hit the birds perfectly well while they flew backwards. Look at the picture, and compare it with the original.

## 1 Jan 2027, afternoon: digital people, and a VR video that fell flat
- **Asked for:** the swinging as a VR video for the headset, the full way round. Then: cheek designs for the peoples of Nyxos, in the stylised spirit of Parzival.
- **Went wrong:** the first swinging video had one camera, so both eyes saw the same picture. Grey: "horribly flat", "the scale is awful". She was right. Without two eyes, the brain reads near things as huge and far away.
- **Fixed by:** filming again with two eyes 6.4 cm apart (`Scripts/vr_swing3d.py`). When you turn round, your left eye ends up where your right eye was, so the back half of each ball comes from the other eye.
- **Cheek designs, first try: wrong.** I drew flat face paint on Epic's realistic people. Grey wanted the avatar look of Ready Player One: the skin itself is digital, everywhere.
- **Second try: wrong too.** Smooth grey skin, colour in tiles, no hair. Sent too early.
- **What worked:** putting my picture next to hers, up close, and listing every difference. Colour sits in the grain of real skin, the light comes from behind the ear, the lines are hair-thin. Then sculpting the faces in Unreal and dyeing real hair there.
- **Learned:** Epic numbers the 79 face handles differently on each face, so match them by position. It also only goes part of the way per move, so ask four times.
- **Learned:** Epic's skin ignores decals. The digital skin has to be painted into the skin picture.
- **Learned:** look at a VR video the way two eyes do (red and blue overlay) before sending it.

## 1 Jan 2027, afternoon: a whole person instead of two gloves
- **Asked for:** "The hands in the game are shit, there should be legs and a body too."
- **Found:** there were two half people. The arms came from a rifle pack, the legs from another character, and you only saw those when looking straight down.
- **Built:** `GRPlayerBody`. One character from the collar to the boots. His own arms reach for the blade handles, his legs hang away from the rope and arrive a little late, because they have weight.
- **The trick for the hands:** stop inventing a fist in code. Epic's animators had already posed this hand round a sword, so I measured that pose (15 joints) and used it. The handle line through his fingers is within 1 cm of where his own sword sits.
- **Went wrong:** looking down showed the inside of his collar. A real head tips forward over the chest when you look down, so now this one does too. Also, running my build next to another Unreal used up the memory and crashed it. One big job at a time.
- **New test:** `gr.BodyShots` photographs the body 29 times: standing, slashing, flying, from your eyes and from outside.
- **Still open:** not tried in VR. The rifles still use the old separate arms.

## 1 Jan 2027, overnight: a game you can double-click
- **Asked for:** Grey was away until the next day and wanted the work to carry on.
- **Built:** a standalone version that runs without Unreal, a portal that takes you from the load-in area into the run, and a test that plays hours of the game in minutes.
- **Went wrong, in order:**
  1. Packaging ran out of memory two thirds of the way. Fixed by doing fewer jobs at once. Finished pieces are kept, so it carried on from there.
  2. The first 20-minute test never crashed, but the player had been stuck at a cave exit since second 80. A rock hung right outside, and the steering kept turning back into the tunnel. Shorter tests had missed it.
  3. Adding the grapple gear to the load-in area also planted 703,000 clumps of grass there and halved its speed. That level now gets the gear and nothing else.
  4. Without that extra code the portal disc turned out to be solid. The player slid off it like a window.
  5. The autopilot "rescued" a player who was flying fine, only at very high frame rates. It compared one frame with the next. Now it looks at half a second.
- **Learned:** "it didn't crash" isn't the same as "it works". The log has to say how far the player got.
- **Result:** about 4.9 hours of autopilot play, 280 km, 0 falls. Not yet tried in a headset.

## 31 Dec 2026, evening: fast enough for VR
- **Asked for:** Grey left the PC on and said keep working. The next step on the plan is the headset, so I checked the frame rate first.
- **Found:** about 45 frames a second on a monitor, and 27 when drawn for two eyes. VR needs 72 to 90, and stuttering makes people sick.
- **How it was measured:** Unreal can pretend to have two eyes without a headset. A script plays the level with one setting changed each time and records how long every drawing step takes.
- **Built:** `GRVrLook`, a list of cheaper settings that switches itself on with the headset. 27 -> 94 frames a second.
- **Surprise:** turning Lumen off wasn't enough. A faint shading effect was quietly rebuilding a 3D map of the world every frame.
- **Went wrong:** my first "lighter clouds" setting made things slower, and the cheap look came out flat. Dimming the fill light brought the shadows back for free.
- **Also:** the autopilot flies through caves now, instead of over them.

## 31 Dec 2026: making the swing graceful
- **Asked for:** "you just bounce off and are hitting rocks most of the time instead of swinging gracefully."
- **Found by measuring recordings:** the hook pulled straight at the rock, the rocks were wider than the gaps, and a mountain and an island stood on the start.
- **Built:** an arc swing that aims for open air beside the rock, a route with an open middle, and a centre line through each of the five caves.
- **Went wrong:** the first cave version trapped the player against the outside of a cave for two minutes. An offline copy of the caves showed why. The "is it open air?" check skipped 3 m ahead when you touched rock, and that spot could be inside the rock, where the engine finds nothing solid.
- **Result (pretend clumsy player):** hooks that hit rock went from 83% to 1% and 10%, average speed from 5.5 to 16 m/s. Not yet tried in a headset.
- **Went wrong too:** moving the island off the start left its grass and trees hanging in the air above the player. Found by looking up in the game, fixed by moving the plants the same distance.
- **Rope look:** the drawn rope was 24 loose links with their own physics. At 20 m/s they bunched up and folded into sharp corners. It is now one smooth curve: it shoots out, ripples once, then pulls straight.

## 28 December 2026, evening: a tower lost in the clouds

![The portal](media/28dec/gate.jpg)

**Made:** a 40 m stone portal (worked out as a distance field, like the caves), giant roots and ivy grown over the real measured shape of the tower, a cloud layer written as a material so that it always wraps the tower, an autopilot that plays the endless run, and a film camera inside the game.

**Learned:** the game looked bad for a simple reason. Every rock I had imported was wearing Unreal's grey placeholder, because the import script changed a copy of the material list. Reading each slot back after setting it showed the fault straight away.

![The endless run](media/28dec/run_b.jpg)

**Went wrong:** I saved over the original endless level while making a copy. The morning's backup put it back exactly. Now the file is copied before anything is opened.

**Next:** play it by hand, then make the portal lead somewhere.

## Before Nov 2026: Swing physics test bench
- Built `Tools/physics-bench.html`, a 2D canvas pendulum and rope simulation in real units (70 kg player, 1/120 s fixed step, live rope tension readout).
- **Why:** to tune the swing feel cheaply before writing any Unreal code. Settled on rope 18 m, reel speed 2 m/s, hooks 11–21 m high and 7–16 m apart.

## 7 Nov 2026: Project setup and procedural level
- Installed **Unreal Engine 5.8.4**. Created the GrappleRunner project from the VR (OpenXR) template and added the *Brushify Floating Islands* pack.
- Wrote `Scripts/build_floating_islands.py`, which generates the level procedurally: 14 landing islands on a climbing route, 53 grapple anchors (tagged `GrappleAnchor`) spaced using the bench numbers, 45 backdrop islands, sky, fog and a spawn point.
- **Problems fixed:** `Rotator.rotate_vector` doesn't exist in UE 5.8 Python (replaced with trigonometry). A fog property was renamed in 5.8 (added a version-tolerant setter). The editor launched with admin rights and wouldn't accept input (relaunched normally).

## 7 Nov 2026: Lighting, sky and mist
- `setup_lighting.py` sets up a dynamic sun and sky light (no lighting build needed), fixed VR exposure, and post-processing.
- **Problem:** the physical sky rendered black below the horizon with the VR template's forward renderer.
- **Fix:** `sky_and_mist.py` swaps it for Brushify's HDR sky dome, as the pack's own demo does. It adds 54 animated mist cards in three layers under the islands, plus 5 Niagara waterfalls.

## 7 Nov 2026: Weapon kit v1 (Blender)
- `Art/Weapons/make_weapons.py` builds all four weapons procedurally in Blender Python, in real-world metres with origins at the grip:
  - snap-segment blade
  - trigger handle
  - hip grapple gear (gas unit, tanks, launchers with reels, thigh blade boxes)
  - universal sidearm
- Exported as FBX and imported into Unreal with `import_weapons.py`.
- Designed the **agent roster** (Kestrel, Lark, Mistral, Anchor). Weapons are shared like Valorant; abilities modify the grapple.

## 8 Nov 2026: Grapple in C++
- Wrote `Source/GrappleRunner/GrappleRig` (about 600 lines of C++):
  - two independent hooks with ray trace and cone aim assist onto anchor rocks
  - a rope-length constraint that removes outward velocity (the same model as the bench)
  - reel-in with pull, gas boost, capsule sweep collision with sliding and ground detection
  - kill-plane respawn and controller haptics
  - input for Vive, Index, Quest and Windows MR controllers, plus a mouse and keyboard test mode
- Every tuning value is exposed in the Details panel.
- **Blocker:** UE 5.8 rejects the MSVC 14.44 compiler (banned for a compiler bug), and 14.36 is too old. Installing MSVC 14.42.

### Next
- Compile and place the rig, then test-swing on desktop.
- VR test once the headset is back.
- Attach the weapons to the player, add a speed vignette for comfort, and tune the feel.

## 8 Nov 2026 (afternoon): First compile, first swing, first test log
- **Compiled.** The C++ grapple built first time on UE 5.8: 0 errors, 0 warnings, 89 s. Placed the rig in the level and played on desktop.
- **Bug: the player fell through the world.**
  - Tested three possible causes one at a time with a new tool, `Scripts/diagnose_collision.py`. It found the islands' collision was fine.
  - Added frame-by-frame **telemetry** to the C++. It writes a CSV of position, velocity, rope length, distance to anchor, gas and collisions to `Saved/Tests/`.
  - Telemetry showed the real cause: the sky dome was still solid, so the player was "pushed out" 3.6 km through it. Fixed it, and made the scripts check their own changes.
- **Measured the physics against its settings** with `Tools/analyse_telemetry.py`:
  - the rope never stretched: 0.00 cm over 687 frames;
  - reel speed 900.04 vs 900 cm/s;
  - gravity 979.8 vs 980 cm/s²;
  - drag 0.0600 vs 0.060.
- **Found a comfort problem (F1).** When a slack rope snaps tight, the player loses about 73% of their speed in one frame. A sudden deceleration like that is a known motion-sickness trigger, and it's the first thing to fix in feel tuning.
- Full write-up with charts, screenshots and raw data: `Docs/TESTS.md` (T-01 to T-08).
- **Design decision:** first person is the main view. An optional third person may come later, with all aiming and visibility traced from the character's eyes so it can't give an advantage.

## 9 Nov 2026: Rope comfort, flexible rope, auto-pull, plants and music
- **Soft rope (comfort).**
  - Predicted with an offline Python model first (`Tools/rope_model.py`), then tested in Unreal with a new repeatable console test (`gr.Test`).
  - The rope-snap jolt fell from 209 g to 14.7 g. The game and the model agreed to within 0.12 g on every one of 360 physics steps (T-09).
  - The model also caught a problem before it reached the game: with a soft rope, reeling in would catapult you. Fixed with a "reel stall".
- **Flexible rope.** The rope is now a 24-link chain that sags, swings and whips, in orange. Rope pull is measured in newtons from a 70 kg body and drives VR controller vibration, so you feel your weight on the rope.
- **Auto-pull (Naomi's request).** Hooks reel you in by themselves, like Attack on Titan's gear. Hold grip or Shift to stop pulling and swing (T-12).
- **Honest result (F6).** In a real, hand-played swing, the soft rope was too soft for a short rope and hit its safety limit (27 times body weight). The scripted test hadn't covered that case. Next: a progressive spring, then add that case to `gr.Test`.
- **Level.**
  - 805 plants (grass, clover, flowers, heather, bushes) scattered on the islands' tops: no collision, no shadows. Measured cost: +0.3 ms per frame (T-10).
  - The **Aeloria** music by a friend is in the level on a loop. The tracks are kept out of the public repo unless the composer agrees.
- **Mistake and lesson.**
  - While Naomi was typing, the Claude window took keyboard focus. A "select all + backspace" meant for Unreal's command box went to the level instead, and deleted 988 actors in the editor.
  - Nothing had been saved, so Edit, then Undo, restored everything. A check afterwards confirmed the level was intact.
  - New rule for editor automation: never send select-all or delete keys; paste commands from the clipboard instead.

## 9 Nov 2026 (evening): Bigger swings, wind, and new content packs
- **Swing exaggeration.** While the rope is tight, extra gravity acts only along the swing, so arcs are 17% faster at the bottom, exactly as theory predicts (T-14).
- **Wind.**
  - Made a 16-second seamless wind loop from scratch in Python (`Tools/make_wind_sound.py`: filtered noise plus gusts that loop cleanly). No recording, no licence.
  - In game it gets louder and higher-pitched with speed (`UpdateWind`).
- **F6 fixed.**
  - The soft rope now stiffens the more it stretches.
  - A grid search in the model picked the settings, and a new `gr.Test catch` case reproduced the T-11 hard case. It now stays 32 cm inside the stretch limit, at 22.8 g against 272.7 g for the stiff rope (T-13).
- **Content from Naomi's Fab library**, all free and already owned:
  - Paragon: Kwang (the base avatar)
  - Infinity Blade: Grass Lands (ruins)
  - Infinity Blade: Adversaries and Paragon: Grux (monsters)
  - Realistic Starter VFX Pack (blood and impacts)
  - European Beech (trees) and Paragon: Agora & Monolith (ancient structures), queued.
  - Older Unreal 4 packs were added using the closest engine version offered (5.4 or 5.6). MAE Oak Forest wouldn't add to a 5.8 project, so it was skipped.
- **Design notes from Naomi.** Game modes: 1v1, 2v2, 3v3 and PvE against monsters, with realistic gore.

## 9 Nov 2026 (night): Visible body and hip harness (not yet compiled)
- **What was added.** Kwang (Paragon) now stands under your eyes in first person. His head is hidden so the camera is never inside it. He switches between idle, run and in-air animations by speed and whether he's on the ground.
- **Harness.** The grapple gear (`SM_GrappleGear`) is strapped to the hip bone (`pelvis`), and the ropes leave from its left and right launchers (`RopeStart`).
- **Fix made while reviewing the code.** Parts made while the game runs were attached with `SetupAttachment`, which only works for parts built in the constructor. The body and harness now use `AttachToComponent`, and the harness is bound to the hip bone. Both are listed under the actor (`AddInstanceComponent`) so they show in the Outliner.
- **Status.** Code written and reviewed, but not compiled or played yet. Next: rebuild in Unreal, check legs, hands and harness position from the first-person view, then tune `HarnessOffset`, `HarnessRotation` and `BodyScale`.
- **Why it's on a branch.** The code is on the `body-and-harness` branch until it compiles, so `main` stays a version that works.

## 10 Nov 2026: Real ODM gear, ruins and trees, colour pass, start menu
- **Body check.** Naomi played and saw Kwang's legs. Hand and leg tracking will come from real sensors later.
- **Harness, three versions in one day (the design process).**
  - **v2:** all-in-one harness generated in code (`Art/Harness/make_harness.py`), designed from Attack on Titan ODM-gear cosplay builds and climbing-harness anatomy: padded waist belt, belay loop, gear loops, leg loops, plus blade boxes, gas tanks and launchers. Three pieces (hips + each thigh) so the leg parts move with the legs. Renders in `Docs/media/harness/`.
  - **Feedback:** "not up to Half-Life: Alyx / Valorant standard." Fair: shapes generated in code, with flat colours, can't reach a sculpted, hand-textured look.
  - **v3:** Naomi found a sculpted, textured ODM-gear model on Sketchfab (4K PBR textures). `Art/ThirdParty/make_odm_gear.py` splits it into the gear and two swords, sets each origin to its attach point, and drops the cables (the game draws its own ropes). The code straps keep holding it on (the script now builds straps only). The model stays out of the public repo until its licence is confirmed.
  - In game: the gear sits on the hip bone, tilted 12° so the blade boxes hang back and down, and widened 1.2× to clear the thighs. The ropes now fire from the gear's nozzles.
- **Level dressing** (`Scripts/dress_islands.py`): 13 ruin clusters from Infinity Blade Grass Lands (temples, wall lines for cover, gates, towers), European Beech trees and saplings, ponds, extra waterfalls, all kept 7 m clear of grapple rocks.
  - Problem found: the beech trees ship with 8K textures, and Unreal froze for minutes building them on first use. They need smaller texture sizes for VR.
- **Colour** (`Scripts/color_grade.py`): Naomi said the game looked colourless and dull. Golden-hour sun, cool blue shadow fill, turquoise mist with a golden sun glow, a warm/cool grade and more saturation.
- **Start menu** (`GRMenuGameMode`, C++/Slate): the EXIT SUIT portfolio cover is the title card. PLAY leads to 1v1 / 2v2 / 3v3 / 5v5 / PvE, then a loading screen. Multiplayer isn't built, so every mode plays solo for now. The packaged game starts at `L_MainMenu`.

## 10 Nov 2026 (evening): Ethereal fantasy pass and snapping vines
- **Brief from Naomi:** nature taking over architecture, an ethereal fantasy feel with atmosphere, no "white-washed" look, 70% more greenery, and vines that snap when you fly through them. The old harness on the weapon stand is to go.
- **Snapping vines (C++).** Each frame, `AGrappleRig::SnapVines` checks the path your body took. It first checks a sphere round each vine, then the exact distance from the body's path to each short piece of the vine. If you hit a vine faster than 4 m/s, it breaks there. The two halves drop for 0.35 s, then swing like pendulums whose swing dies away over about 1.6 s (period = 2π√(length / g)), and the controllers give a light buzz. The vines are still not solid, so they never stop the player.
- **Overgrown ruins** (`dress_islands.py`): every column, wall, arch, tower and statue gets roots draped over its top, one or two hanging vines and ferns or bushes at its base. 60% of temple courtyards are flooded with still water. Trees, saplings and undergrowth are up 70%. Ground plants go from 90 to 153 tries per island, scaled up for big islands, with ferns added.
- **More vines** (`expand_world.py`): up to 3 per tree, plus vines from the tops of tall ruins to the nearest tree.
- **Atmosphere** (`color_grade.py`, now three moods: rose, amber and teal):
  - a low coloured sun with light shafts;
  - thick coloured volumetric fog that glows toward the sun;
  - a tinted, dimmer sky light, so shadows are coloured rather than grey;
  - a stronger grade (cool shadows, warm highlights);
  - about 90 glowing orbs hanging from the tree canopies, plus soft coloured lights by the ruins, with no shadows to keep them cheap.
- **Performance risk:** all of this adds draw calls and overdraw. Measure with `gr.Test perf` (T-15) before VR testing.

## 11 Nov 2026: Endless Runner, day-to-night matches, planets, and the weapon system
- **Brief from Naomi:**
  - every mode is its own menu choice, with Endless Runner among them;
  - build the endless runner;
  - planets in the sky;
  - each match runs from day to night instead of using a Valorant-style timer;
  - use the downloaded Kuronami and Araxys weapons, switched with the mouse wheel or number keys;
  - every weapon (knives included) can be used, with aim and scope animation.
- **Endless Runner** (`GREndlessSpawner`). It builds island "chunks" 300 m ahead of you and removes them 150 m behind you, so memory stays flat however far you swing. Each chunk has a Brushify island 18–40 m wide, 45–70 m after the last one, with grapple rocks 11–21 m up and 7–16 m apart (the spacing the 2D bench and tests T-01 to T-14 proved swingable). Trees, ferns, an overgrown ruin and a snappable vine are added on top. It keeps a distance score and your best run.
- **Day-to-night match clock** (`GRDayNight`). The sun rises, crosses the sky and sets over one match (12 min by default), then the moon light takes over. Sun colour, sky light and fog are blended between dawn, noon, dusk and night looks. In Endless mode the day loops.
- **Planets** (`GRPlanets`, `Art/Planets/make_planets.py`). Four worlds are painted in code from layered noise: Vael, a ringed gas giant in Arcadium orange; Lun, a cratered moon; Iskra, an ice world; Merrow, an ocean world. Every frame each one is placed 6 km from the camera in a fixed direction, so it behaves like it's infinitely far away (it never gets closer, however far you swing). Their lit side faces the real sun, so dawn and dusk give crescents. They are faint by day and bright at night.
- **Weapons** (`GRArsenal`, a new class; the weapon code moved out of the rig):
  - **Preparing the models** (`Art/ThirdParty/make_skin_weapons.py`, Blender scripted). Each pack was one FBX with every weapon facing a different way, plus separate magazines and scopes.
    - The script joins each weapon's parts, cleans the mesh and points the barrel along +X.
    - Which way the barrel points: for a gun with a magazine, the pistol grip hangs right behind the magazine. For pistols, the barrel tip is the end furthest from the grip. Knives are laid out by PCA (their main length direction).
    - The pivot goes on the grip, and the script saves two sockets: `Muzzle` and `Sight`.
    - First attempts got the revolver and the burst rifle backwards and saw the Araxys knife side-on. A side-view contact sheet showed this, and each rule was fixed.
  - **Import** (`Scripts/import_skin_weapons.py`): one material per texture set (colour, normal, and metal/roughness from the MRS mask), glowing materials for the Kuronami water and the Araxys light strips, and a display rack by the spawn.
  - **Animation is "procedural".** The models have no animations of their own, so the code works out the weapon's place each frame:
    - a blend from hip to aim (the gun moves so its `Sight` socket sits on the eye line);
    - recoil kick;
    - sway that lags behind the mouse, and a walk bob;
    - switching (lower, swap, raise) and a reload tilt;
    - knife slash and heavy-stab curves.
  - **Snipers.** Aiming zooms in and hides the gun behind a reticle and a dark vignette. Mouse sensitivity scales with the zoom.
  - **Shooting.**
    - Shots are line traces from the eyes, following the CLAUDE.md camera rule.
    - Spread is smaller when aiming and bigger in the air.
    - A hit deals Unreal point damage (ready for enemies) and shoves loose physics objects.
    - Shots and blades snap vines.
    - Each shot draws a glowing tracer and a muzzle flash light.
  - **Desktop controls:** 1–0 or the mouse wheel switch weapon, X holsters, left mouse fires or slashes, right mouse aims or heavy-stabs, T reloads, and Q/E fire the hooks. With the weapon holstered, the mouse buttons fire the hooks again.
- **Verified on the PC.** It compiled first time, the planets and weapons imported, and in Play the Kuronami rifle, marksman and blade showed in hand and the rifle fired. Vael and its ring hang over the route.
- **Found while testing.** Every frame of Play logs "InverseFast: non-invertible matrix". The 10 Nov evening log has it too, so it predates this work. The likely cause is a vine or rope piece of zero size; to investigate.
- **Licensing.** The weapons are fan models of Riot Games designs. They stay on Naomi's PC (`Art/ThirdParty/Weapons`, `Content/ThirdParty` are gitignored) and are fine for a private prototype, but can't ship in a release.

## 11 Nov 2026 (evening): Art direction changed to "sepia haze"
- **Brief from Naomi.** A fantasy setting in one warm, hazy, almost colourless palette: peach, amber and umber light through thick dusty mist. Ruins read as dark silhouettes against a bright haze, with a low sun disc. Planets should sit far off in the distance, not loom over you.
- **What changed:**
  - **Day/night looks** (`GRDayNight`): all four keys are now in one warm family. Night is a dark umber, not blue. The sun stays lower (32° at noon), so the light is long and hazy all day.
  - **Grade** (`color_grade.py`, new mood `haze`):
    - saturation drops to 0.4 and an overall warm gain is added, so pinks and greens turn into dusty beige and brown;
    - thicker fog that starts at your feet and reaches higher, with more volumetric extinction, so distant islands become silhouettes;
    - a fine film grain, a softer bloom, and warm, dimmer orb and ruin lights.
  - **Planets** (`GRPlanets`): about 2–2.5× smaller and lower toward the horizon. They're blended toward the current fog colour (60% by day, 30% at night), so they read as far away behind the mist.
  - **Sun disc:** the planets actor now draws a small bright disc where the sunlight comes from. The bloom makes its halo, and at night it becomes a pale moon.
- **First try came out lavender-grey.** Desaturating alone let the pale sky dome dominate. An overall warm colour gain fixed it.
- **Still to do for this look:**
  - wet, reflective stone underfoot;
  - a magenta glow near one floating rock, which isn't from our lights (0 recoloured); probably a light inside a Brushify island, to find;
  - the fog may need tuning so grapple rocks 20 m away stay readable.

## 11 Nov 2026 (night): Art direction changed again to "living Pandora", and haptic glove bridge
- **Naomi's correction.** Sepia wasn't what she meant. What she wants is realism or hyper-realism graphics with a semi-realistic style, plants that feel green, and a world that feels alive and real but fantastical, like Avatar (both the films and the animated series).
- **What changed:**
  - **Day/night keys** (`GRDayNight`): clean daylight, humid blue-green distance, golden dawn and dusk, and a deep teal night.
  - **Bioluminescence:** a new `MPC_World.Night` value (driven by `GRDayNight`) makes the glowing orbs faint by day and bright at night.
  - **Grade:** a new `color_grade.py` mood, "pandora".
- **Problem found.** The Brushify floating islands' rock and hanging-moss materials are red. Raising saturation made the whole scene read red ("wayyy too much red"). The grade now mutes the red channel and lifts green.
  - Proper fix: our own material instances for the islands, plus photoreal plants from Fab (Quixel Megaplants, free).
- **Haptic gloves** (`GRHandFeel`):
  - Fingertip positions come from OpenXR hand tracking (`GEngine->XRSystem->GetHandTrackingState`).
  - A 0.9 cm touch sphere sits on each tip.
  - When a tip touches something, the code sends force feedback to LucidGloves through the OpenGloves pipe `\\.\pipe\vrapplication\ffb\curl\left|right`: five int16 values, 0–1000, thumb to pinky.
  - Plants, vines and water are soft (25%); rock and ruins are firm (100%).
  - A small controller tick plays on first contact, and there is a hook for the EXIT SUIT.
  - **Build fixes in 5.8:**
    - `HeadMountedDisplayFunctionLibrary.h` isn't available, so the code uses `IXRTrackingSystem`.
    - `FOverlapResult` needs `Engine/OverlapResult.h`.

## 12 Nov 2026 (early hours): Three weapons with hands that reload, a living atmosphere, and the plant hunt
- **Weapons cut to three** (Naomi's call): 1 knife, 2 rifle, 3 sniper. Switching is now a quick eased dip (16 cm down, a small roll) instead of a big 50° flip.
- **Hands:** the VR template's hand models are drawn on the weapon, right hand on the grip and left on the foregrip.
  - **Desktop reload:** the left hand grabs the magazine, drops to the belt, comes back with a fresh one and slaps it in.
  - **Sniper:** bolt action; the left hand works the bolt after every shot.
- **VR manual reload** (ready for the headset):
  - grip near the magazine and pull it out;
  - let go to drop it;
  - grip at the left hip for a fresh one;
  - bring it to the magwell and it clicks in;
  - grab the sniper bolt and pull it back.
  - Haptic clicks on each step. Grip state comes from the rig (`IsGripping`).
- **`GRAmbientLife`:** 350 tiny specks drift with the wind around the player as one instanced mesh. By day they're pollen and dust; at night they turn into glowing, twinkling spores (reads the day/night clock).
- **Plant hunt on Fab** (Megascans became free on 6 Nov 2026). Shortlisted photoscanned packs: Project Nature tropical and fern sets with wind and touch interaction, Megascans palms and ferns, Megaplants bamboo, plus a matching sci-fi weapon set.
  - Blocked on signing in to Fab in the agent's browser. Claude doesn't type passwords, and the launcher's Fab search box didn't accept automated typing.
- **Play started at dawn,** whose warm light turned the island rock red. The match now starts mid-morning (`StartAt` 0.18), and the dawn light is less orange.

## 12 Nov 2026 (morning): animated rifle arms, real plants, the asset shortlist
- **Rifle arms:** the First Person Rifle Animations pack (Fab) now drives the rifle: female arms and half gloves running the pack's own `FirstPerson_AnimBP`, the rigged `SKM_Weapon_Full` on `hand_r` running `ABP_Weapon_Rifle`, and draw / fire / reload montages played on top, like the pack's demo character. Exact offsets were read from that demo (`Scripts/tools/inspect_demo_character.py`); live tuning with `gr.Arms` / `gr.Gun`.
- **Plants:** `Scripts/swap_plants.py` replaced 8,709 old plants with Project Nature photoscans (tropical ground plants, fern, banana, pandanus), in four 120 m zones, with 680 of them glowing at night. The editor warned about memory afterwards (8,709 separate actors; to convert to instanced foliage later).
- **Naomi's verdict:** still too bare and too low-poly. Main cause: the project uses forward shading (VR template default), which switches Lumen off. Switching to deferred + Lumen Lite + Nanite is planned (needs her go-ahead; known 5.8 bug with instanced stereo + deferred).
- **Asset shortlist** (Claude Sheets, "Grapple Runner asset shortlist"): 30 Fab assets checked for price, licence, UE version and whether Naomi owns them. Free picks: Megascans cliffs, rocks and roots for the island undersides, Goddess Temple and Dark Ruins samples, scanned tropical plants and vines, Megaplants Ginkgo and Cherry, a free sci-fi sniper with separate parts. Best paid pick (not bought): Scifi Jungle Biome.

## 12 Nov 2026 (day): twin ODM blades that really cut, one pair of hands, and the game's objective
- **Naomi's brief:** "fix the knives as weapons... the 2 swords", hands gripping them properly, slash pretty much everything, trees take several hacks; the hands kept clipping with Kwang, there were two pairs of hands, and Kwang always held his weapon.
- **Our own sword model** (`Art/Weapons/make_odm_swords.py` → `SM_ODMSword.fbx`): trigger handle, guard, finger loop, 95 cm snap-segment blade with a honed edge. Three sockets (Tip, Base, Edge) tell the game which way the blade points and which side is sharp, however Unreal turns the model on import. Import: `Scripts/import_odm_swords.py`.
- **Twin blades** (`GRArsenal`, key 1, now the start weapon): left click = slashes that alternate right/left (wind up out to the side, sweep across, follow through); right click = a two-handed X cross-cut. Each move is a few key poses blended with quaternion slerp.
- **The grip is fitted, not guessed** (`FitHandToBlade`): in the grasp pose each finger's three joints sit on a circle round the hollow of the fist. The circle's centre (the "circumcentre") for each of the four fingers gives the line the grip must lie on; the middle knuckles say which way the edge faces. The hand is moved so that line sits on the sword's grip. The left hand is the right hand model mirrored (scale -1), because the template's grasp animation only curls right-hand fingers: that's why the old left hand looked open.
- **Cutting** (`GRCutter`, new): on the first frame it lists every static object that could be cut in an 8 m grid (plants have no collision, so physics can't see them). Each frame of a swing, the blade's path is checked against the nearby ones. Plants and props: 1 hit. Boulders and statues: 2. Trees and pillars: 2 to 5 hacks by height, and only the trunk counts. Islands, cliffs and big walls can't be cut. A cut copies the model into a procedural mesh, hides the original, slices it along the blade's plane (with caps) and lets the top fall with physics, pushed the way you swung. Pieces disappear after 30 s. Chips fly (green for plants, wood for trees, sparks for stone).
- **One pair of hands:** Kwang's arms, sword and head are hidden in first person (`HiddenBodyBones`). In VR the template's hand models step aside while the blades are out.
- **Game objective** (Claude Doc "Grapple Runner: game objective"): keep the run alive as long as you can; score = metres × flow multiplier; gas is the pressure and slicing pods refills it; no kill quotas. Based on six case studies (Attack on Titan VR: Unbreakable, Swarm, Windlands 2, Sprint Vector, Subway Surfers, Gorilla Tag) and research on motivation, session length, comfort and haptics.
- **Not built or tested yet:** computer control was stopped, so the code is on the PC but not compiled. The build steps are in NOW.md.

## 12 Nov 2026 (afternoon): built, tested, deferred + Lumen on, islands dressed with Megascans
- **Built:** one compile error (a local variable named `Owner` hid `AActor::Owner`, warning C4458 treated as an error); renamed to `Holder`. Everything else compiled first time.
- **Blades tested in Play:** draw, ready stance, alternating slashes and cut plants all work ("cuts 1" in the status line; the Message Log shows the copy-to-procedural-mesh step for banana and tropical plants). The ready stance was too low (hands off screen), so it's raised to (40, 21, -17). The hands sat low on the grips: `GripSlide` default is now 4 cm.
- **Testing aids:** F9 toggles 10% slow motion; the status line shows swing time and number of cuts; V = slash and C = cross-cut on the keyboard. (Automated clicks from the agent's computer control are often too short for Unreal to see; a real mouse is fine.)
- **Rendering switched** (Naomi's go-ahead): `r.ForwardShading=False` (deferred, so Lumen GI and reflections work), `vr.InstancedStereo=False` (5.8 bug with deferred), anti-aliasing TSR. About 2,200 shaders recompiled on first open.
- **Lumen made the island undersides pitch black**, because no sky light reaches under them. `Scripts/tools/lighting_fix.py` sets Lumen skylight leaking to 0.12 on the post-process volume.
- **Free Megascans via the Fab panel in the editor** (Naomi OK'd accepting the Fab licence for free assets): Huge Nordic Coastal Cliff, Granite Cliff, Mossy Rock Formation (high quality), Mossy Forest Roots.
- **`Scripts/dress_megascans.py`** on all 47 landing islands: 221 scanned cliffs hung upside down under the islands, 271 rocks round the rims, 1,474 more plants in clumps (Project Nature photoscans), 102 root sprawls.
- **Disk:** Unreal warned that the C: drive has under 5 GB free. Stopped downloading; high-quality Megascans use 4K textures.
- **Tropical plants out** (Naomi: likes the bushes, not the tropical plants). `Scripts/replace_tropical.py` turned all 6,141 banana, pandanus and big-leaf tropical plants into Project Nature's bushy photoscanned ferns of a similar size, kept their night glow, and added 524 extra ferns where a tall banana or pandanus left a gap. The island dressing now uses ferns only. List of swaps: `Saved/Tests/tropical_swap.csv`.
- **Video memory:** Play showed "video memory has been exhausted". The 4K Megascans textures and about 10,000 separate plant actors are the likely cause; to fix with texture size caps and instanced foliage.

## 14 Nov 2026: a floating menu inspired by Sword Art Online, an "anime realism" look, and dark mode
- **Naomi's brief:** a menu like SAO's (gear silhouette, round icon column, flyout list, quest panel), and an art style that's stylised like anime but drawn with realism. Characters semi-realistic anime (realistic shading, anime proportions), as original characters.
- **The menu** (`GRMenu`, new, all C++/Slate, no Blueprints): Tab / M / the VR menu button opens it; it pops in 1.2 m in front of your eyes, following where you look (pitch clamped to ±25°). Left to right: name + gas bar; a body outline with 8 gear slots; round icons (Player, Party (off until multiplayer), Items, Skills, Map, Settings, Log Out); the list for the picked icon; an info panel with the quest, or what you're pointing at. Items equips a weapon (the held one shows in sage green). Settings changes mouse sensitivity. Log Out returns to the main menu or quits. Our own icons and body outline drawn in `Art/UI/make_menu_icons.py`.
- **VR comfort:** it's a panel in the world, not stuck to the screen. You point with your right hand in VR, or with the centre of your view on desktop, and pull the trigger / click.
- **Colour:** the first version used SAO's yellow; Naomi hates it, so the highlight is **sage green**. Then **dark mode**: charcoal panels with a hint of green, off-white writing, deep sage hover glow.
- **Bugs fixed while testing:** (1) the pointer ray ignored the menu's own actor, which owns the panel, so it could never hit it; (2) Slate's hover and click events don't reach a panel in the 3D world reliably, so the menu now does its own hit test: it turns the hit point into panel pixels and checks each button's rectangle (`FindUnder`).
- **Look:** a new "anime" colour grade (brighter, airy, softer contrast) is applied to the level.

## 14 Nov 2026 (afternoon): the solo endless run is a real game now
- **Naomi's brief:** a loading screen, then modes and settings before any level; the Floating Islands become a multiplayer map; solo = an endless runner where gas runs out and you slice floating canisters to refuel; closer, bigger rocks; hook a lower point and land on top of it; a slightly tighter rope; a gauge you can see while swinging; floating caves; an optional AI partner who talks with you; clean up unused content; martial-arts sword combos in a portfolio doc for a writer friend.
- **Start-up flow** (`GRMenuGameMode`): starting screen with a filling bar, title (Play, Settings, Quit), modes (Solo: Endless, Endless + AI partner; Multiplayer: 1v1-5v5 and PvE on the Floating Islands), settings (mouse sensitivity, gas difficulty, partner chatter, saved via `GRSettings.h`), loading screen (Unreal's loading-screen system in packaged builds). The editor now opens on L_MainMenu.
- **L_Endless** (`Scripts/make_endless_and_look.py`): the islands level stripped to the start island and sky (12,935 actors removed), saved under a new name. First attempt (duplicate the map, then open it) crashed the 5.8 editor; open-strip-save-as works.
- **Gas** (`GrappleRig`): the reel burns 5/s, each hook 2, boost 30/s, scaled by difficulty; no refill on the ground in Endless; empty = the rope stops pulling. **Gauge** (`GRGasGauge`, new): body-locked card just under the centre of view (on the left wrist in VR), green/orange/red, flashes on refill.
- **Gas canisters** (`GRGasPod`, new): bobbing, glowing, with a 7 m light beam. Sliced by either blade, +40% gas, and a burst of 36 bits of light plus a flash in the gauge's colour at that moment. Material `M_GasGlow`.
- **Route** (`GREndlessSpawner`): rocks 4.5-9.5 m apart (was 7-16) and 5-8.5 m wide, extra side rocks half the time, a canister in most gaps, and a floating cave every 3rd gap: rings of Megascans cliff rock, open at the bottom, ceiling rocks hookable, roots inside, a canister in the middle.
- **Vault:** fire at a point more than 1.5 m below you and the rope carries you up and over onto its top, then lets go.
- **Rope:** stiffness 64 to 85, damping 0.6 to 0.65, max stretch 150 to 115 cm, drawn rope settles faster.
- **AI partner** (`GRCompanion`, new): Kwang in his Rosewood skin flying beside you, rope to the nearest rock above, throws you 25% gas when you're nearly out (45 s cooldown), and trades short lines with you on events. Lines live in `Content/GrappleRunner/Dialogue/CompanionLines.csv` (placeholders for a writer).
- **Anime realism:** `M_AnimeOutline` post-process on both levels: ink outline and soft banded shading on anything with custom depth (player body, partner); the world stays realistic.
- **Portfolio doc** (Claude Doc "Grapple Runner: where the game is now"): mostly diagrams for a non-games reader, including six sword moves from kendo, iaido, Filipino sinawali and Chinese double broadsword.
- **Disk:** the asset registry showed which packs nothing uses; with Naomi's OK, deleting ParagonGrux, InfinityBladeAdversaries, PN_tropicalGroundPlants, SampleMap, Realistic_Starter_VFX_Pack_Vol2 and the old builds (about 5.3 GB). ParagonProps stays (KiteDemo rocks use it).

## 14 Nov 2026 (evening): map rotation, Genshin-style shading script, portfolio doc
- **Multiplayer map rotation** (`GRMenuGameMode`): five map slots; each team match draws one at random (like Valorant), skipping maps not built yet and never repeating the last map. Floating Islands is map 1; slots 2-5 are placeholders. The loading screen shows the drawn map.
- **"Aeloria" removed from the game** (menus, loading screen, quest text, comments, CLAUDE.md): Aeloria is the world of Grey's future VR MMO, not this game.
- **Genshin-style look** (`Scripts/genshin_look.py`, not run yet): a new post-process material, M_GenshinToon, replaces M_AnimeOutline on both levels. On characters: two-tone shading with a soft edge, purple-tinted shadows, a warm rim light, coloured (not black) outlines and richer colour; the whole picture gets a little more saturation. The world keeps realistic lighting.
- **Portfolio doc** for a friend (writer, not from games): visual timeline from the EXIT SUIT onwards, what changed, screenshots, 22 sword moves from six martial arts, 8 kicks for the EXIT SUIT, exported as a PDF.

## 14 Nov 2026 (night): anime-style world - grass meadows, sea of clouds, birds, butterflies
- Grey wanted lots of grass and a Genshin-style sky with birds and butterflies. A free "Genshin grass" pack she found turned out to be models extracted from the game itself (texture paths in a datamine folder, miHoYo's internal names), so we didn't use it and made our own instead.
- **Our own meshes** (`Scripts/make_stylized_meshes.py`, Blender, from scratch): grass clumps, tall grass, flower clumps in 4 colours, bush, 2 mossy stones, 3 puffy clouds, a gull, butterflies in 3 colours. Vertex colours only (flat, bright, no textures); the vertex alpha marks what moves (blade tips, wing tips). FBX files in `Art/Stylized/`.
- **`Scripts/import_stylized.py`** imports them to `Content/GrappleRunner/Nature` and makes 4 materials: foliage with wind sway and gusts, clouds with pastel shadows, birds and butterflies with flapping wings (done in the material, so it costs nothing on the CPU).
- **`GRStylizedNature`** (new class, spawned by the rig): traces down on every solid non-moving mesh in the level and plants clumps on flat tops (meadows of one flower colour, patches of tall grass, bare spots, using smooth noise), up to 60,000 clumps, all instanced, culled past 80 m, no grass shadows. Endless mode: every new rock and island is dressed as it spawns (`DressRock`). Sea of clouds below you that drifts and wraps ahead, 4 flocks of birds circling in loose V's, 30 butterflies fluttering over grass near you.
- Noon fog is a brighter anime sky blue.
- `Tools/Rebuild.bat`: double-click after closing Unreal to compile and reopen (log in `Saved/rebuild_log.txt`).

## 14 Nov 2026 (late night): whole-world anime look, anime sky, solid rocks only
- Grey's play-test: "looks exactly the same, dull sky, no clouds, rocks look like paper". Causes: the Genshin shading only touched characters; the grass planter used its whole budget on the first huge mesh it found, so the islands got almost none; the clouds were far away in thick fog; the Megascans "cliff" scans dressing the islands are open shells (no back).
- **`Scripts/anime_world.py`** makes **M_AnimeWorld**, a post-process for the whole picture: painterly Kuwahara filter, two-tone toon light with lilac shadows, richer colour, an anime sky (blue gradient, painted drifting clouds, pale sea of cloud below, follows day/night), haze into the horizon colour, thin coloured outlines near you, rim light on characters. Fog thinned. Open-shell rocks and flat slabs are swapped for solid rocks of the same size.
- **Grass planter fixed:** skips hidden meshes, starts with the meshes nearest you, gives each mesh a fair share of traces. Clouds now 50-280 m away and more of them.
- **Caves** no longer use the open-backed cliff scans (rule: only rocks that are solid all the way round).
- **Sky matched to Grey's Genshin references** (previewed outside Unreal with `Tools/sky_preview.py`, picture in `Docs/sky_preview.png`): cobalt overhead to white-cyan at the horizon, crisp puffy clouds with white tops and blue bases, a sea of clouds below the horizon.
- The rock test in `anime_world.py` measured every rock: all Megascans scans are open shells (incl. the mossy rock formation); Brushify's rocks and cliffs are closed. Caves now use Brushify cliffs only.
- **Anime post-process bug fixed:** the scene is drawn at ~70% size and scaled up, and the material read depth and surface colour with the final picture's coordinates, so outside a rectangle everything looked see-through and smeared (Grey's screenshot). Each image now uses its own coordinates.
- **AI partner swings for real** (Grey: "looks like he's glitching"): hooks a rock ahead, swings on a rope that can't stretch, reels in, lets go past the rock with a flick, hooks the next. Smooth turning (it used to snap to its direction every frame), and poses played once and held (the looping clip popped on every loop). The rope shoots out over 0.12 s.
- **Denser nature + moss + haze** (Grey: "make sure each rock gets enough to look dense, add moss, slight atmospheric fog"): grass spacing 80 cm (was 110), swing rocks up to 700 clumps and islands 5,000; our own moss cushions (SM_GR_Moss_A/B, made in `make_stylized_meshes.py`) under ~45% of clumps and draped down every rock side (traced from four directions; undersides stay bare). The anime post-process now adds a slight soft-blue atmospheric haze that thickens with distance.

## 14 Nov 2026 (night, 3): painterly trees, glow fix, more to swing on
- **Painterly anime trees and leafy bushes** (Grey's reference: a painted tree, lime tops, teal shadows; "high detail, not low poly"): `Scripts/make_leaf_texture.py` paints a 2048 px brush-stroke leaf atlas; `Scripts/make_painterly_trees.py` grows 3 trees (5.5-11 m, ~1,600-4,900 leaf cards) and 2 bushes: branching tapered trunks, leaf clumps of outward-facing cards, and normals bent out from each clump so light falls in big painted shapes. Preview in `Docs/trees_preview.png` (Blender, same two-tone idea). In game: **M_GR_ToonLeaves / M_GR_ToonBark** compute their own lime/teal from the sun direction, which GRDayNight now writes into **MPC_GRToon** every frame. The endless spawner now places these instead of the photoscan beech trees and ferns.
- **White wash-out fixed:** the level's fixed exposure (bias 10.5) blew any material glow out to white: the cloud "wall", pale camo moss, grass you couldn't see. All glow removed (and turned off in the existing materials by import_stylized.py).
- Clouds only 150-400 m away and 50-160 m below you. Grass clumps bigger (knee-high). Side moss off, less moss under grass (Grey: moss looked terrible).
- **More to swing on:** rocks 3-6.5 m apart (was 4.5-9.5), a side rock 85% of the time, a higher rock 40%. **2-3 glowing canisters per gap** (was 0-1). **Caves** 34-42 m wide inside (was 18-24) with the rocks lying along the ring instead of poking in.
- **Characters** (you, the partner, later players) are left out of the toon post-process: Grey wants them semi-realistic 3D anime, like Final Fantasy. Toon on the world is stronger and crisper.

## 14 Nov 2026 (night, 4): Grey's Fab packs, loot, gas warning
- **StyleHex Stylized Forest pack** (added by Grey): its grass clumps (5), flower clumps (3), bushes and stones now carpet the islands and rocks, sized by height (knee-high grass); its birch and broadleaf trees and bushes are mixed with our painterly ones on endless islands. Our own meshes are the fallback if the pack is missing.
- **Loot** (MayuOrbs + Free Spells packs): new `GRLootOrb`, a glowing Niagara orb that homes in on you within 9 m and gives 4 gas. A sliced canister now bursts with the Free Spells explosion and drops 3 orbs; half the gaps have a trail of 6 orbs on a swing arc; distance milestones (100, 250, 500 m, every 500 m) play the level-up effect. Orbs collected show on the distance line. Build.cs now uses Niagara.
- **Gas warning:** the edges of the view pulse orange at 25% gas or less, and flash red faster at 10% or empty (GRGasGauge -> MPC_GRToon GasWarn -> M_AnimeWorld).
- Floating weapon display racks removed from the levels (anime_world.py). Texture streaming pool raised to 3 GB.
- **Grass baked into the levels** (Grey: "STILL NO GRASS"): the log showed her screenshots were the editor view, and the grass was only ever planted while playing, so the editor never showed it; and the planter skipped the start island (built from instanced pieces). Now `GRStylizedNature::PlantGrassNow` (called by `Scripts/bake_grass.py`) plants the StyleHex grass, flowers, bushes and stones into each level and saves them, visible in the editor and the same in Play. The planter now traces whole actors (any piece counts), nearest the player start first.
- **Grass fix 2** (Grey: grass on the trees, not the islands; foot height, very dense): the bake trace hit tree canopies first, so it planted on them and skipped the ground. Plants (trees, ferns, bushes, vines, roots: by class, label or mesh name) are now ignored by the trace and never used as ground. Heights: grass 22-28 cm, flowers 30, bushes 55, stones 35-45. Spacing 40 cm (was 80), up to 400,000 clumps per level, culled from 45-65 m. Endless islands up to 15,000 clumps each.
- **Gas canisters are glowing orbs now** (Grey: "where are the refill gas canisters? just make it a floating orb"): each one shows the big MayuOrbs NS_Orb_1 effect plus a coloured light, the grey cylinder is hidden. They hang lower, right on the swing path (1.5-5.5 m above the island line, was 5-11 m), and three float straight ahead of the start so you see them at once. Slicing or flying through still refills, bursts and drops loot.
- **Grass fix 3:** the bake log said L_Endless got 0 clumps: the plant check counted a whole Brushify island as a "plant" (it carries ferns and bushes), so the trace ignored the island and found no ground. Now only actors NAMED as plants are skipped, and the trace looks through individual plant pieces (by mesh name) layer by layer until it reaches real ground (`GroundTrace`).
- **Grass fix 4:** L_Endless still baked 0 clumps (16,419 traces), so something other than plants sat over the start island. Rule now: grass grows on the first visible, solid, still, flat surface below; the trace looks through plants, invisible things (blocking volumes, triggers), moving things and sky/fog/mist/cloud/water/planet meshes. The log lists what it looked through and why traces didn't plant. `Content/Python/init_unreal.py` bakes automatically when the editor opens if `Saved/bake_grass_on_start.flag` exists (one-shot), so Grey doesn't have to paste anything.
- **Grass: the real cause (15 Nov).** The 22:27 auto-bake log said "no ground below" for all 16,419 traces on L_Endless and listed the islands as "looked through: volume or moving". Brushify's islands (and the endless rocks the spawner makes) are Movable, and the planter skipped movable things both as targets and as ground. Removed that rule; only the player, volumes and the game's own objects (gas pods, loot orbs, partner, rig) are looked through.
- **15 Nov, checked in the editor myself:** the 15:20 auto-bake gave L_FloatingIslands_2 243,641 clumps but L_Endless 0 (baked first, right after the editor opened: no collision ready yet); baking L_Endless again a minute later gave 19,931. bake_grass.py now does L_Endless last. Seen in the viewport: our moss was big pale-green slabs (removed; moss off) and the StyleHex grass clumps were thin tufts with dirt between. Grass is now spread 2.2x wider than tall (still foot height) at 30 cm spacing, up to 700,000 clumps per level.
- **Grass done, seen in the editor (15 Nov 15:29):** with the bake checking itself, L_FloatingIslands_2 has 532,493 clumps and L_Endless 24,259: a stylized grass carpet with flower patches, bushes and pebbles. `Scripts/gr_look.py` added (counts the grass, flies the camera to it).
- **Genshin grass material (15 Nov, tuned in the editor):** `Scripts/genshin_grass.py` makes M_GR_GenshinGrass for the StyleHex grass blades: darker root to bright tip, meadow colour patches (green, golden yellow, orange-red, brown, from world-space noise, ~8 m), two-sided foliage shading so light shines through, slight tip glow, wind. GRStylizedNature puts it on every grass group it makes (baked and runtime). Flower heads shrunk to 17 cm (Grey: too big).
- **Trees (15 Nov):** M_GR_GenshinLeaves (in genshin_grass.py) gives the StyleHex trees the same glow and light-through-leaves as the grass; each tree is mostly lime green, sometimes golden, orange-red or autumn red (picked from where it stands), lighter up the crown. The grass bake now also plants StyleHex birch and broadleaf trees (7-13 m, at least 9 m apart, shadows on); the endless spawner puts 8 trees per island (was 4) and gives the StyleHex ones the Genshin leaves.
- **No floating grass (15 Nov, Grey's screenshot of grass sticking out off a rock ledge):** before planting a (wide) grass clump, four more traces check there's ground under its edges; on ledges too narrow it isn't planted. Grass needs flatter ground (MinFlatness 0.8). bake_grass.py now runs step by step over editor frames (load, wait ~2 s for collision, plant, count, retry if empty, save), which fixes the "first level after the editor opens gets nothing" problem.
- **15 Nov 16:09, checked in the editor:** bake ran cleanly (no double start, no crash): L_FloatingIslands_2 434,659 clumps + 354 StyleHex trees (128,630 ledge spots skipped so nothing overhangs); L_Endless 21,076 clumps + 16 trees. Meadows show golden/orange/green patches with glowing lime, gold and red trees, close to Grey's Genshin autumn reference.

## 15 Nov 2026 (afternoon): tighter rope, climbing and kicking off rock, glowing stone
- **Rope:** a hook's rope now starts 10% shorter than the distance (`RopeTakeUp` 0.9) so it pulls tight at once, and is stiffer (`RopeStiffness` 110, was 85). Grey: "the swing is a bit loose".
- **Climb and kick off** (Grey: "90% of playing is hitting rocks"): touching a rock wall in the air and holding jump/boost (Space, A/X) scrambles up it (along its slope, A/D to shuffle sideways, no gas); letting go kicks off away from the wall and up, leaning the way you look; reaching the top while holding pulls you over the edge. Hitting a wall fast without holding bounces you off (`WallBounce` 0.35) instead of stopping dead. Haptic bumps on grab and kick. Animations: Kwang's own `Jog_Fwd_Uphill` while climbing and `LaunchPad` on the kick (already rigged to his skeleton, nothing to download).
- **Stone glow:** M_AnimeWorld gives greyish/brownish surfaces (walls, ruins, rock) a soft warm inner glow (`WallGlow` 0.22); colourful grass and leaves are left to their own glow.

### 15 Nov 2026 (evening): greener ground
- Grey asked for the ground to be more green with only minimal brown patches.
- `Scripts/genshin_grass.py`: GreenShare 0.5 -> 0.78 (about four fifths of the meadow is now green) and brown only appears at the very top of the patch noise (0.95+), so it is a few small patches.
- To apply: run the script in the editor's Python box. No C++ rebuild needed for this one.
- The brown Grey meant was mostly the islands' bare earth showing between clumps (Brushify's own material, which we don't edit). `Scripts/anime_world.py` step 2b now re-colours up-facing earthy-brown surfaces grass green in the post-process (param `GroundGreen`, 0.9; 0 turns it off). Walls, trunks and grey stone are untouched.

### 22 Nov 2026: our own base body for the agents
- Grey wants the agents to share a semi-realistic base but not look like Final Fantasy characters. The downloaded FF models (Cloud, Tifa, Sephiroth) are Square Enix's work, so they stay out of the game and the repo, even as a base.
- New `Art/Agents/make_base.py` builds an original base in Blender from MakeHuman's CC0 base mesh and shape targets (gender, build, ancestry, height), plus our own gentle "animated film hero" touch: legs 6% longer, head 5% smaller. Runs headless, no screen needed.
- First render: `Art/Agents/base_bodies.png` (male and female base). Next: the ten agents built on it (faces, hair, outfits), then a rig for Unreal.
- All ten agents from the roster doc now built on that base: `Art/Agents/make_agents.py` (bodies: gender mix, build, ancestry, height; skin; eyes in each agent's eye colour; a dark undersuit with seams glowing in their ability colour) and `Art/Agents/agent_hair.py` (real strand hair, about 12-18k strands each, grown and combed per style: twists, knot, undercut, braid, afro, bob, swept, shag, two-block, ponytail).
- Tried first: hair as a solid shell pushed out from the scalp. It looked like helmets, so it was dropped for strands. Then strands were shoved sideways off the face, which left hard shelves at the brow; now they simply stop where they'd cover the face.
- Next: faces (more difference between agents, skin texture, brows), jackets and gear from the roster, then a rig and export to Unreal (hair as a groom).

### 28 Nov 2026: floating objects
- Grey: things float (plants, trees, props hovering or hanging off ledges). New `Scripts/fix_floating.py` checks every plant, tree, rock and ruin in both levels with downward rays: hovering things are dropped onto the ground, plants/trees in mid-air or over a ledge are removed, ruins with no ground are only listed. Baked grass and tree instances are checked one by one. Islands, anchors, clouds, mist, vines, orbs and planets are skipped (they float on purpose).
- Runs by itself next time the editor opens (`Saved/fix_floating_on_start.flag`) and writes exact numbers to `Saved/fix_floating_report.txt`. Not yet run: no result claimed until the report exists.
- **Ran it (28 Nov, 13:17).** Floating Islands: 11,895 objects checked, 544 dropped onto the ground, 271 removed (mid-air or over a ledge), 51 floating rock "tiers" left alone and listed; 290 baked grass/tree instances removed out of ~435k. Endless: 378 checked, 13 dropped, 35 removed. Both levels saved. Full list: `Saved/fix_floating_report.txt`.
- **Problem found:** the first Play straight after the fix crashed the editor, "out of video memory" (the editor still had the 435k-clump Floating Islands level in memory). After a fresh editor start, Play in L_Endless worked. To watch: video memory with all that grass, especially for VR.
- Also seen in the log during Play: two engine "ensure" warnings about a far-away transform (origin too large). Not fixed yet.

### 28 Nov 2026: blades and hands
- Grey: the swords and the hand placement look awful (asked several times). Seen in Play: both blades pointed up and inwards, making an "A" across the middle of the view, and they rendered as flat white planks.
- Ready stance changed: fists low at the sides, blades forward, a bit down and a bit outwards, edge down (`HipOffset 34,25,-34`, `HipTurn -14,12,0`). Fists now centred on the grip (`GripSlide 0`, was 4 cm toward the guard).
- New console command `gr.Blades X Y Z Pitch Yaw Roll [Slide Twist]` to line the stance and fists up live while playing.
- `Scripts/blade_look.py`: satin brushed steel for the blade flat and a brighter honed edge, instead of near-white mirror metal.
- Seen in Play after the first pass: blades too low, and the hands holding them were the template's grey mannequin hands, which read as chrome robot hands. Stance tuned live to `48,24,-24 / -4,8,0`; the hands now wear a dark leather glove material (`M_GR_Glove`, `HandMaterial` on GRArsenal); brushing made finer (it looked blotchy).
- Then found the real hand problem: the hands were OPEN. The grasp animation was looping from open to closed, so most of the time there was no fist round the grip. Now it jumps to the closed end and holds (`GraspAmount 1`). The glove material also needed "used with skeletal mesh" turned on, or Unreal swaps in its default grey.
- With the fists closed, the hands still sat with the wrist pointing up at the camera. Lined up live: each hand turned 70 degrees round its grip, the left one the opposite way because it is a mirror image (`GripTwist 70`).
- Last fix: the grip ran through the back of the hand (the pommel poked out of it). A 90-degree correction (`GripFix 90,0,0`) makes the grip run through the fist with the fingers wrapped over it. Stance raised a little (`46,24,-17 / -6,8,0`). Checked in Play: both fists closed round the grips, gloved, blades forward and slightly out.
- Grey: asked for a NEW blade model, not just hand work, and says the hands look worse. New model built in the cloud workspace (no PC needed): `Art/Weapons/make_odm_blade_v2.py` -> `Art/Weapons/v2/` (real blade cross-section with a ground bevel and polished micro-bevel, snap grooves cut into the steel, chisel tip, clamp with bolts, shaped oval grip angled like a pistol grip, D-shaped trigger guard, cable swivel). Not in the game yet: waiting for Grey's approval of the renders.
- Grey (evening): still getting complaints, wants normal hand placement. Re-tuned live in Play: fists held low in front, back of each hand facing outwards, fingers wrapped round the grip on the inside, pommels pointing down and back, blades rising forward out of the top of the fist. Baked in: `HipOffset 42,22,-14`, `HipTurn 22,6,0`, `GripTwist 115`, `GripFix 90,0,0`.

### 5 Dec 2026: real arms hold the blades
- Grey's verdict on 28 Nov: the template VR hands are too stiff (one baked grab pose, no forearms), so they can never hold a handle like a real hand. Her reference: knuckles on top, handle across the palm, wrist running back to the body.
- New in `GRArsenal` (written without the PC, not compiled yet): when the blades are out on desktop, the realistic first-person arms (the rifle pack's female arms + half gloves) hold them instead:
  1. every finger joint is bent towards the palm and the thumb wraps over (`FingerCurl 72/88/55`, `ThumbCurl 30/30/35`);
  2. the hollow of that fist is measured and lined up with each blade's grip (knuckles toward the sharp edge, index finger by the guard);
  3. shoulder and elbow bend to reach it (two-bone IK, elbows down and slightly out, `ElbowOut 0.6`), and the forearm takes half the wrist twist so the wrist doesn't look wrung.
- Live tuning: `gr.Fist Knuckle Middle Tip Thumb1 Thumb2 Thumb3 [GripTwist ElbowOut]`. `bRealArmsOnBlades` off = the old hands. VR still uses the controller hands.

## 20 Dec 2026: Realism pass, solid rocks, caves v2
- **Art direction enforced** (design bible, locked 20 Dec): scenery is believable painterly realism. Took out the cartoon StyleHex grass/flowers/bushes/trees, the lime "painterly" trees and the toon filters.
- **Look passes** (`Scripts/realism_pass.py`, `realism_pass2.py`): L_Endless had **no sky at all** (only fog colour), so added Brushify's photographed sky dome. Kite Demo field grass recoloured green (`MI_GR_FieldGrass_Lush`) with mixed short/knee/tall clumps; real wildflowers (buttercup, yarrow, scabious, heather), Project Nature ferns, solid Kite rocks and European Beech trees on every spot the cartoon pieces stood. Low late-afternoon sun, blue depth fog with a warm sun glow, volumetric haze, wider eye-adaptation range, higher Lumen quality.
- **No paper, ever (Grey's rule):** `paper_audit.py` tests every rock/cliff/cave mesh for open edges: 117 paper meshes in the project (Megascans scans, Brushify stalactites/roots/overgrowth sheets, mist cards...). Replaced them with **solid pieces built from scratch in Blender** (`Art/Caves/make_solid_rocks.py`): signed-distance solids made of fractured-stone chunks, turned into watertight skins (0 open edges), with moss/crack/wet weight maps. 3 hanging rocks, 2 crags, 2 root clusters, 2 tunnels.
  - **Problem:** Blueprint islands rebuilt their parts from the template and undid the editor swaps. **Fix:** `AGREndlessSpawner::Solidify` swaps paper for solid pieces *in the running game* (start of Play + every spawned island). Proof: the run reported **0 paper pieces left in the running game**.
  - **Problem:** swapped rocks looked grey: the old Brushify paint (override materials) covered the new material. **Fix:** clear override materials on swap.
  - **Problem:** wrapping the Kite cliff texture looked like static noise: it's a unique-UV sheet, not a tileable photo. **Fix:** `M_GR_SolidRock` v2 uses Brushify's tileable cliff surface + macro colour drift + fine detail grain + moss by weight map (triplanar).
- **Endless run is realistic too:** the runtime planter (`GRStylizedNature`) and spawner now use only real plants and the solid pieces.
- **Caves v2** (`Art/Caves/make_caves_v2.py`): five different solid caves (S-bend, fork with two exits, cavern with skylights and a lake basin, short rock tunnel, rising twist) with markers for lakes, waterfalls, vines and exits. `BuildCave` places one per cave gap (gap lengthened to fit), adds a lake, skylight waterfalls, sometimes a waterfall curtain over the entrance, draped/hanging swingable vines, gas canisters down the fork's side branch, a soft fill light, and plants moss/ferns on its ledges.
- **Gas gauge** moved off the screen onto the left hip (desktop) / left wrist (VR).
- **Workflow:** one-shot `Scripts/run_all.py` runs import, look passes, audit, then Play with test cameras and screenshots, so checks don't need someone driving the screen.
- **Still open:** arm stubs at the bottom of the view (diagnosis in progress), cave mouths read a little pipe-like, AC Odyssey colour/level/UI research being folded in next.
- **Claude skills added** (`.claude/skills/`, see its README): 41 open-source skill packs for Unreal C++/Blueprints/Niagara/input/packaging, game feel, physics, level design, procedural generation, VR performance, and Blender modelling, materials, export, rigging, animation/mocap retargeting, camera framing and rendering for future cutscenes. Picked from Nick Saraev's resource list; game/3D/animation only. Licences kept.

## 23 Dec 2026: The fix pass (written off the PC, not yet run in Unreal)
- **Way of working.** Grey was using the PC, so nothing was opened on it. The game code was read end to end, checked against the real UE 5.8 headers with a home-made stand-in for Unreal's code generator (a deliberate typo is caught, so a clean result means something), and the look was tested in Blender with the game's own meshes and textures.
- **The error on every frame since 10 November is found.** "InverseFast: non-invertible matrix", 1 to 3 times a frame, 4,622 lines in one session.
  - *Evidence:* both error messages come from the same engine function (their return addresses are 327 bytes apart), the one that updates distance fields for meshes that move. Exactly one object was wrong, every frame. The old logs dated it to 10 November, before the planets, weapons and grass existed, which ruled those out. Then one line in the log named it: `found NaN in Bounds of SM_Harness_ThighA`.
  - *Cause:* the imported copy of one thigh piece of the harness has a size that is "not a number".
  - *Fix:* the two thigh pieces are exact mirror images (checked: less than a millionth of a centimetre apart), so the game detects a damaged one and uses the other, flipped.
  - *Learned:* the first two theories (vines, then butterflies with no starting position) were wrong. Counting errors per frame is what killed them: the butterflies would have given 30 a frame, not 1.
- **Movement (`GrappleRig`).** Climbing threw you off the wall, because the "stop burning gas" flag also hid the held button from the next physics step (simulated: 300 false kicks in 10 s before, 0 after). The view is now drawn between physics steps: at 90 Hz the world used to move 17 cm one frame and 33 cm the next, now an even 22 cm. VR gets a speed vignette. Respawning forgets climbs and vaults.
- **Endless run (`GREndlessSpawner`).** A cave gap was made 90 m longer even when no cave model existed: impossible to cross. A fall before 200 m never ended the run. Chunks are now built in small timed steps, and the fall height follows the route as it climbs. Score = metres x flow (x1 to x5, one step per 4 hooks in a row), saved between sessions and shown on the gauge.
- **Hitches.** Planting grass on a new island took up to 0.5 s in one frame. It now makes a height map (1 check per spot instead of 5) and plants within 1.2 ms a frame. The sky light re-photographed the sky every 2 s; now every 20 s. The blade cutter's list no longer grows for ever.
- **Hands.** The arms model has no hands: they're in the gloves model, which Unreal was skipping because its bounding box stayed at the resting pose. New grip (handle diagonal in the palm, thumb over the fingers), new stance and swings. The worst wrist bend went from 98 to 68 degrees.
- **Look.** Rock material v3 (two photo sizes mixed, layers, moss), checked in Blender. Shade was lit only by a blue sky photo, so rock went navy: added a warm bounce from below and paler haze. Grass colours toned down from lime. The ODM gear's material never compiled (wrong texture kind), so the gear was placeholder grey: `Scripts/fix_look.py` makes a correct one.
- **Caves v2.1.** Mouths were a round hole in a round collar. Now broken stones, a flared opening, hanging teeth, a floor to land on. Any stone not joined to the cave is removed (nothing floats), and the clear way through is measured for each one.
- **Still to do.** Run it. Everything above is untested in Unreal until then.


## 24 Dec 2026: Finished blade, first enemy, first animal, first cutscene (Blender only, not in Unreal yet)
- **Way of working.** Everything was modelled, animated and rendered in Blender away from the PC. Nothing here has been run in Unreal. The 23 December fix pass still needs its rebuild.
- **Blade v3** (`Art/Weapons/make_odm_blade_v3.py`, `v3/`). Version 2 had a box handle, triggers floating in the air, and bright orange, which broke the colour rule (only gas canisters are orange). Now: leather-wrapped grip, a knuckle bow joining guard to pommel, triggers on a pivot, a ground groove and snap lines in the steel. Its surface is baked into pictures, so Unreal should show the same thing. Same origin and marker points as before.
  - *Caught by looking:* a corner of the steel stuck out beside the bow in the first render. Fixed.
- **The Warden** (`Art/Enemies/make_colossus.py`): a broken stone statue about 13 m tall, for the "one signature moment per run". The glowing split at the back of its neck is the place to cut. 17 solid parts, one bone each, because stone doesn't bend.
  - *Caught by looking:* a smirk, then loose chips floating beside the head, then moss that looked like a moustache. All fixed. The stone's surface was also inside out, which put the moss underneath.
- **Drift ray** (`Art/Creatures/make_skyray.py`): a 9 m flying animal based on how mantas swim. 14 bones, a 3-second looping flap.
- **Cutscene "First Leap"** (`Art/Cutscenes/film_first_leap.py`): five shots and a title, 11 seconds. A stand-in avatar (Microsoft Rocketbox, MIT licence) wears our harness, canisters, scarf and blades, moved by motion capture. The final hero still has to be sculpted.
  - *Learned:* the first test took over 3 minutes a frame because the rock pattern was worked out for every pixel. Painting the pattern on to the models once brought it down to about 15 to 25 seconds.
- **Ready for Unreal:** `Art/Export/` (FBX and pictures) and `Scripts/import_new_models.py`, which only adds one new folder. Written, not run.

## 25 Dec 2026: Our own hip gear, and the game design (Blender and writing; not run in Unreal yet)
- **Hip gear replaced** (`Art/HipGear/`). The gear in the game was a downloaded Attack on Titan fan model with no licence on record, so it could never ship. The new one is our own design, based on real machinery: deep-sea reels, dive cylinders, braided aircraft hose.
  - *Method:* size check against a body dummy, then detail, then render, list what's wrong, fix, repeat (three rounds).
  - *Caught by looking:* a bracket that held nothing, gas cells blown out to white, cloudy steel, paint chips that looked like stickers, drum guards cutting into the bottles.
  - *Numbers:* 48.5 x 64.2 x 28.9 cm, 70,706 vertices, 138,768 triangles, one 4K texture set. No open edges. The exported files were loaded again from scratch and photographed (`Docs/media/hipgear/`).
  - Five glowing gas cells sit on top of each launcher, readable by looking down. They don't follow the gas level yet.
- **Code:** `GrappleRig` uses the new gear if it has been imported, otherwise the old one. Ropes leave from marker points in the nozzles. The function names were checked against the UE 5.8 headers; it has NOT been compiled.
- **Import:** `Scripts/import_hip_gear.py`. Adds one folder only. Written, not run.
- **Game design doc** (Claude Doc "Grapple Runner: game design"): a prelude to the Nyxos MMO that ends at Aeloria's gate; the 100-floor tower, story, multiplayer, avatar powers for co-op, enemies, effects.
- **Design doc, second pass** (design only, nothing built): the tower now follows SAO's floor order (town, open land, field boss, dungeon, boss, gate) with a boss on all 100 floors: 62 open worlds, 38 dungeons; 40 solo, 48 party and 12 raid bosses. Gadget powers replaced by fantasy magic (hand sign + spoken word). Remnants of the Nyxos peoples live on the floors, and the shadow people are enemies. The guide is now Itohan (name to confirm).
- **Design doc, third pass** (design only, nothing built): the modes explained (the Tower is the main co-op story mode), a proper levelling system (levels, skills that awaken from how you move, spell forms, boss weapons, a shadow rival), boss fights rebuilt around break, topple, finish, and the six quests of floors 1-10 written out. Studied Shangri-La Frontier, Genshin Impact, Assassin's Creed and The Witcher 3 for this.
- **Creatures** (design only, nothing built): one shared set of species for Nyxos and this game, in the Claude Doc "Nyxos: dragons and creatures". A different dragon for each of the 13 nations, six wyverns, five elder dragons that can talk, and one creature for each nation. The dragons are now floor bosses in the tower. Age target changed to 18.

## 25 Dec 2026 (late): 400 species, stray dragons and the false sky (design only)
- **Nothing built.** All of this is written design, in Claude Docs and one Claude Sheet ("Grapple Runner: every creature and plant").
- 100 plants, 100 sea, 100 land and 100 air species, sharing 37 base models. Also 39 stray dragons, 18 elder dragons and 52 thinking beings from real mythology.
- **Changed by Naomi:** the thirteen city dragons are for the MMO only, so all thirteen dragon bosses in the tower were replaced with strays. No dragon is legless.
- **Why they are there:** each floor's sky is painted on the underside of the floor above. Dragons who flew up after the war got stuck between floors.
- **Cities stand for regions now**, each with several named peoples, so cultures are not blended into one.
- **Honest limit:** only 23 of the entries have a culture link that was read in a source. The rest say "To check".

## 25 Dec 2026 (night): a fourteenth region, Ninewater (design only)
- **Asked for by Naomi:** an extra region next to Aeloria based on Southeast Asia. Aethos already covers Indonesia and the islands, so this one is the mainland (Vietnam, Thailand, Laos, Cambodia, Myanmar and their smaller peoples).
- **Proposed idea:** it has no city and no god, because its people said no to theirs. No god means no Shadow Self, so the shadow can't take anyone born there. The name is a placeholder until she says yes.
- Added 32 species, 3 dragons, 1 elder and 4 thinking beings. New totals: 432 species, 42 stray dragons, 19 elders, 56 thinking beings.
- The floor 84 boss is now the Puppeteer. Nothing is built.

## 25 Dec 2026 (night, later): Ninewater gets its own god (design only)
- **Changed by Naomi:** the new region has its own god, so it is now a full fourteenth city. This replaces the "no city, no god" idea in the entry above.
- **Proposed:** Namlai, god of rivers and return, one god in two bodies; the Undertow, its Shadow Self; two peoples, the Songlani and the Doiyari; and a city dragon, the Ebbscale (MMO only).
- Everything that said thirteen cities, gods or city dragons now says fourteen, except Naomi's own `NYXOS.docx`, which has not been touched.

## 26 Dec 2026: Creatures, starting again properly
- **What went wrong:** I built three creatures at once, each from one script of tubes and balls. They looked primitive. I threw all three away.
- **The method from now on:** one creature at a time. Photos from four angles, real measurements, clay body, outline laid over the photo, fix proportions, then show it and wait for a yes before scales, before materials, and before export.
- **Lantern pangolin, stage 2 (clay body):** `Art/Creatures/LanternPangolin/sculpt.py`. One continuous solid, no joins, 0 open edges. 1.41 m long, 0.44 m wide, 0.52 m high, measured from a museum specimen.
- **What the outline check caught:** back 5 cm too high over the hips, arms 8 cm too far forward, feet 4 cm too long.
- Research correction: giant pangolins walk on all fours, and have only 15-17 rows of scales across the back.
- Not done: scales, skin detail, colour, glow, low-poly version, skeleton. Not in Unreal.

## 26 Dec 2026 (night): Pangolin scales, and the first three plants
- **Lantern pangolin, stage 3:** 986 scales, each drawn separately (chips, hooked tip, bend to fit the body), plus skin relief. Size follows the photos: about 1 cm on the forehead, 8 cm on the back, five across the tail.
- **How bare spots were fixed:** a step looks for uncovered patches in the armour and grows a scale there that matches its neighbours.
- **Plants, stage 2 (clay shape only):** Gongpod tree (16.9 m, 10 pairs of gong pods), Ladderlight (6.1 m dead trunk, 22 shelves, 293 small mushrooms), Ashbride lily (1.19 m, three stalks at different ages). Made by three helper agents on the same formula, checked and sent back where weak.
- **Known limits:** these are heavy sculpts (up to 19 million triangles). The light game versions don't exist yet. No colour, no glow, nothing in Unreal.
- **Waiting on Grey:** a yes or no on each of the four boards.

## 26 Dec 2026 (evening): From real animals to fantasy ones
- **Feedback:** the finish was a yes, the designs were a no: too close to real species. So the same realism now goes on real hybrids that act on the player.
- **Lantern pangolin 2:** pangolin + firefly + sky lantern, about 4 m long. One number, 0 to 1, takes it from asleep (wrapped in its own wings) to awake (946 scales tilt open, the body swells and glows, four wings spread). A separate shape is the ball it drops as. That number is meant to drive the animation later.
- **What it does:** hook the tail, it wakes and carries you up, then snaps shut and drops.
- **Mistakes fixed on the way:** the ball had a bare gap (a step now finds uncovered skin and adds a scale there); wing veins broke into dashes because they were thinner than the grid they were drawn on; two chest scales hung loose.
- **Plants:** Gongpod tree (oil-bean + elephant + double gong), Ladderlight (bracket fungus + jellyfish), Ashbride (fire lily + emperor moth), made by helpers on the same rules.
- **Not done:** game-ready versions, textures, skeletons, Unreal. All pictures are Blender renders.

## 26 Dec 2026 (night): Three plants finished as pictures, and the first dragon
- **Gongpod tree** 20 m, **Ladderlight** 14.4 m, **Ashbride** 3.4 m: asleep, awake and action pictures done. Known weak spots: sleeping Ladderlight and Ashbride still look a bit like tree stumps; one throat slit on the Gongpod tree shows sky through it.
- **Halfsong, clay shape:** gorilla + Nile monitor, 16.8 m long, 8 m to the top of the bell. One neck sings, the other healed into a bell with the old backbone hanging in it as the clapper. 0 open edges, 833,550 triangles (a sculpt, far too heavy for the game).
- **Fixed on the way:** the clapper first looked like a tongue (now real vertebrae); hands looked like paws (now folded knuckles, copied from gorilla photos); wrinkles looked woven (now patchy and wandering); a hole in the bell wall.
- **Still to fix:** a small slit at the front elbow. No scales, colour, skeleton or Unreal yet.

## 26 Dec 2026 (late): Halfsong, second design
- **Feedback:** first body and bell were a no. Then: "are you following the protocol or taking shortcuts?" I had shrunk the old head and stuck it on the new body. That was a shortcut.
- **New head, on its own, three rounds against Grey's references:** stronger muzzle, real throat, bigger eyes, skin that climbs the horn roots, layered horns. 349,119 points, about 5,000 scales.
- **Still weak:** a visible edge where the big horns leave the skin, the small extra eyes have no lids, the inside of the mouth is plain.
- **Mistake:** saved Blender files in 5.3 without checking her version (3.6), so they did not open. Check first next time.

## 26 Dec 2026 (night): Halfsong on a skeleton, and painted files that move
- **Rigged Halfsong** (`Art/Creatures/Halfsong/rigged.py`): a free rigged red dragon as the base, with our own gorilla arms, six feathered wings, halo, trumpet and mouth, extra eyes, short fur, mane and beard. One loop: breathing, song, take off and fly, land. About 312,000 triangles without hair: about 6 times lighter than the Ashbride sculpt, still too heavy for VR.
- **The base mesh is not in this repo.** Its artist and licence still have to be written in `CREDITS` before release.
- **Not used:** Meleys, Syrax, Drogon (Game of Thrones characters) and Kong (Godzilla vs Kong). A free download of a film character is still the film's character.
- **Painted files with loops** for all creatures: `Art/save_painted.py`.
- **Lessons (Grey: "learn from your mistakes so you don't repeat them"):**
  1. Start big animals from a free rigged base with a clear licence. Sculpting from nothing took hours; this took under one.
  2. Every Blender file goes out painted, lit AND moving, the first time. Check frames before sending.
  3. Check her Blender version first.
  4. Look at any download's texture names and inner label before using it.
  5. Never reuse an old part to save time without saying so.

## 26 Dec 2026 (late night): Halfsong, the version built from Grey's brief
- **Brief:** long slim body like a Chinese dragon's, gorilla arms, normal dragon wings, white fur, angular snout, short beard, two thin whiskers, a mane along the whole spine, a bell for a tail, no feathers, no extra eyes, no halo.
- **Song bones (Grey's idea):** 38 vertebrae stand out of his back, graded like xylophone bars, each on its own joint. He flies in a ring with his body following his head; the bones knock together and play half a song while the tail bell tolls. The whole song only happens when two of them fly together.
- **How the ring works:** one line drives him. Every link of the body is laid along the path the head already took (the same idea as the DragonIK plugin and Epic's Control Rig dragon). No mesh or code from either is used.
- **Fixed on the way:** hair left on the ground when he flew (4 locks had no grip on the skin); 266 loose skin points; neck twisting half a turn where it goes steep; joints pinching the neck (links were too long); "balloon animal" body (now real muscle bands with darker hollows and shorter fur).
- **Lessons:** build exactly the brief and add nothing. Look at the reference for every part (beard, snout, whiskers) before modelling it. When feedback comes, change only what was named and keep what worked.
- **Still weak:** about 1.5 million triangles; nothing in Unreal; the wings' skin is plain.

## 27 Dec 2026: Halfsong made light enough for VR, and taught to fly properly
- **VR version** (`game_mesh.py`): from about 1.5 million triangles and 800,000 hairs down to 96,223 triangles and 4 materials. Scales, cracks and muscle are baked into bump pictures; the short fur is painted strand by strand from the sculpt's own hairs; each of the 747 mane locks is one curved ribbon.
- **Movement** (`flight.py`): Grey's reference clips showed what "circular" meant: the dragon swims like a ribbon, and every part of him passes through the place his head was. One line drives him, with other movements layered on top: a wave down the body, gallop or paddle, wings that beat, glide or fold, a head that looks ahead, and springs on the whiskers, mane and bell.
- **Animations:** Idle_Coil, Roar, Strike, Gallop, Swim, Loop, Corkscrew, CoilDown, and Showreel (all joined).
- **Checked by reading the exported files back:** 96,223 triangles, 4 joints a point at most, and the three loops meet to the millimetre. The first swim loop did not (it jumped 14 m); fixed.
- **Mistakes:** he rolled over when slow, because "lean into the turn" ignored his speed; 339 points were tied to deleted joints; a typo stopped one build and cost 18 minutes because the wait did not check for it.
- **Not done:** nothing run in Unreal, no frame-rate test in a headset, no hit areas for the boss fight.

## 27 Dec 2026 (later): Halfsong's mouth, voice and the way home
- **Grey's notes on the flight film:** "Only the seconds 20-24 looked off", and could he close his mouth or send out sound waves.
- **20-24 s:** he rolled twice in a row and opened his wings upside down, then landed leaning over with a wing through the ground. Now one roll, then a long level glide; wings fold and limbs tuck before the grass.
- **Mouth:** he was sculpted 17 degrees open, so "shut" is a real pose now, with the long fangs outside the lip. The jaw joint was moved to the hinge the head was sculpted around.
- **Sound you can see** (`waves()` in `flight.py`): curved shells for a roar, a thin ring for every bone note (violet = low, ice blue = high), wide rings for the bell. **His voice** is made in `spine.py`.
- **Mistake:** one line of a patch did not match, so none of it went in, and I tested the old version once without noticing.
- **Not done:** the waves in Unreal; nothing has been run in Unreal or a headset.

## 28 Dec 2026: Halfsong approved and written up
- Grey approved the dragon. He now has his own section in the game design doc (looks, why he sings, moves, how to beat him, what is left), with three pictures.
- `Art/make_art_bible.py`: his entry now shows the finished design and a film of him flying; the three rejected designs are kept as dropped versions. New `FILM` list: add a line there to give any other model a video.
- The creature list and the Nyxos creatures doc no longer describe the old two-necked version.
- **Not done:** nothing has been run in Unreal. Still to make: the sound-wave effect, the places that can be hit, his second form.

## 28 Dec 2026: First build since 20 December, new caves, and the load-in map
- The game compiled first time with every fix from 23 and 25 December. Imported into Unreal: hip gear, blade v3, the Warden, the drift ray and Halfsong.
- **Caves v3** (`Art/Caves/v3/`): rebuilt as weathered rock with layers, cracks and stalactites, 0.8 to 1.7 million triangles each, drawn with Nanite.
- **L_Hub** (`Scripts/showcase_2_hub.py`): the place players load into. Real sky and cloud sea, plaza with 8 arrival points, a 400 m tower from Epic's Paragon kit, islands, waterfalls.
- **Known faults:** Halfsong shows brown and frozen (material and animation), loose gold pieces round the tower, trees too thin. The endless run has not been played with the new caves yet.
- **Learned:** Unreal doesn't take pictures while its window is behind others.

## 31 Dec 2026: how the creatures live, and a young Halfsong
- Grey asked which floors the creatures are on, whether they move in herds depending on what they eat, and for young versions.
- Wrote floors, food, groups and young for all 366 animals and dragons, by hand, and checked that every floor belongs to the creature's region.
- Made a young Halfsong from the adult instead of sculpting again: bigger head, eyes and paws; short nose, neck and tail; nubs for song bones; a closed bud for a bell.
- **What went wrong:** the horns came apart (each is two pieces that must shrink together); the iris vanished behind skin; the squeezed neck went wrinkly (smoothed); the first fur ribbons rendered grey (they shadowed each other, so now they let light through).
- **Not done:** no other young animal is modelled, and none of this has been run in Unreal.

## 31 Dec 2026: A new route for the player avatar (MetaHuman, by script)
- **Why.** The player's body is still Paragon's Kwang, and every body built from code has been rejected. The pipeline in a video I follow uses MetaHuman for its people, and Unreal 5.8 lets a script run MetaHuman Creator.
- **Made.** `Tools/1_Setup_Avatar_Tools.bat` (checks and installs), `Tools/2_Make_Avatar.bat` with `Scripts/make_avatar_metahuman.py` (builds and photographs the character), and `Tools/3_Setup_Kimodo.bat` (movement from a sentence).
- **Checked so far.** The avatar script ran start to finish against a stand-in for Unreal, and the setup scripts parse without errors. Neither has run on the PC.
- **Next.** Run it, compare the photos with the character sheet, then hair, face shape and costume.

## 31 Dec 2026: one base avatar, species first
- Grey scrapped the character design dossier. `Scripts/make_avatar_metahuman.py` now makes one plain base person (`MH_BaseAvatar`, 175 cm, short hair) instead of the swordsman. Nova comes later.
- New `Tools/1b_Setup_No_Questions.bat`: the same setup as file 1, answering yes to each install.
- **Not run in Unreal yet.**

## 31 December 2026: one hog, checked against photos

**Made:** the Porridge-pot hog (red river hog + aardvark) with fur, a skeleton and a walk. Waiting for approval.

**Learned:** the first eight animals failed because I skipped laying the shape beside real photos. Doing that for one animal, six times over, fixed more than any amount of extra detail. Fur direction and bone weights both need smoothing over a distance, or dark patches show where one muscle meets the next.

**Went wrong:** the same method gave the jaguar a dog's face. A cat needs its own skull. That is a good reason to start from real sculpted models.

**Later the same day:** Grey liked the hog, so I made the Umbrella okapi, measured from a side-on photo before any detail. Every animal can now have a proper eyelid with lashes. **Learned:** an okapi walks with both legs of one side together, like a giraffe. **Went wrong:** hairs near the hog's ear were pinned to the wrong surface, which first tore the ear tip and then left a bald patch. Now each hair knows whether it grows on the body or the ear.

## 31 December 2026, evening: out of the grey room

**Grey said** the okapi "looks very artificial", and asked for plants to fill the world, and enemies.

**Made:** an outdoor set to judge things in; the okapi again; two ground plants, Obsidian agave and Marigold road; and the first enemy, the Snapjaw.

**Learned:** the okapi looked fake because it was too smooth and stood in an empty room. Real animals have loose skin. Carving folds and ribs into the finished skin did more than more hair. Leaves look real once they are torn, chewed and brown at the tip.

**Went wrong:** the carved version first grew its fur inwards, so it looked like wet vinyl. The first Snapjaw showed its teeth and legs when shut, so it fooled nobody. Now it waits half buried and every tooth hides inside the stone.

**Overnight, first part:** the Shards (second enemy), the Tapir of the ash, and the first three animals light enough for a headset. **Learned:** 600,000 hairs can be painted into one picture, each in its own colour and lying the way it grew, so only the long hairs need real shapes. The hog went from about 300,000 triangles plus 660,000 hairs to 24,000 triangles. **Went wrong:** I spent time hunting a loose tuft of ear hair that turned out to be the ear's shadow.

## 31 Dec 2026, night: gas grows in the world now
- **Asked for:** the glowing orbs looked tacky; some refills should make you stop briefly, others should be clouds you fly through. Also plants and herbs that help, and things to craft.
- **Built (models):** Sighcap (puffball + tree frog, breathes on a loop), Hangwell (pitcher plant + swim bladder, drains and refills), Driftseed, Night-milk cactus. Light versions for VR of the first three, checked by importing them back into Blender.
- **Built (code, not compiled):** `GRGasPlants`. The spawner looks 12 m down from each old canister spot: rock below means a Sighcap that sighs up to that spot, open sky means a cloud that waits there.
- **Learned:** full Sighcaps first looked like plastic pumpkins. Too much glow hides the skin. Turning the glow down and painting the frog's speckles and veins fixed it.
- **Learned:** the toes floated because the trunk swells along its length and the toes used a formula without the swelling. One shared formula for both.
- **Trick worth keeping:** when a skin is laid out as a grid, its pictures can be painted straight from the numbers. No baking, no seams.
- **Design:** another chat had already put camp crafting in the game doc, so this adds only quick things made by hand in the field, and says which plants go into camp gear.
- **Not done:** hanging still from a Hangwell (the arc swing carries you past it).

## 31 Dec 2026, late: light versions, and two trees for field crafting
- **Built:** `Art/light.py`, one tool that makes a light copy of any finished model. Every pixel of the picture asks the nearest point of the fine model for its colour and direction.
- **Built:** Rubberheart (thorny kapok with rubber knots that beat; kick off a knot) and the Books-of-bark tree (birch pages that turn in the wind).
- **Went wrong:** the light marigolds had green flowers. Their simpler stems had fewer points than their paint expected, so every colour after them slid along. Fixed by keeping every point in place and only joining up a few.
- **Went wrong:** the first beetle marks looked like real Chinese characters. Real engraver beetles leave a fan, like a centipede, so now the marks do too. They look like writing from far away and copy nobody's script.
- **Went wrong:** the light Snapjaw lost its stone grain, because that grain lived in the material and not in the model. The tool now makes it again in the picture.

## 31 December 2026, night: enemies that attack the swing
- **Built (written, not compiled or run):** the Snapjaw and the Shards in `GREnemies`. The Snapjaw waits as a fake hook rock, stirs for half a second, then bites and keeps that hand's hook for three seconds. The Shards rattle, find a tight rope and saw through it in about two seconds.
- **The rule I kept to:** an enemy may see a hook, drop a hook, or jam one hand for a moment. It may never push, turn or slow the player, because that makes people sick in a headset. You always keep your speed and your other hand.
- **Fair warnings:** the Snapjaw has a crooked seam and no moss, and letting go during the stir beats it. The Shards only come if a rope has been tight for most of a second, so quick swinging is the best defence.
- **How it works:** each enemy is a state machine. It is always in one state (waiting, stirring, holding, sleeping) and a clock says when to move on.
- **Found by rereading:** three import scripts changed a copy of the material list, the same mistake that turned the rocks grey on 28 December. Fixed before they were ever run.
- **Also:** light versions of the Rubberheart and the Books-of-bark tree, and a new tree, the Honeyguard fig.
- **Hook points people left behind:** a rusted mooring ring with a cut rope and a tally scratched by everyone who made it that far, and a bronze bell on an old beam. Hook the beam and the bell rings. Gold lichen marks both as safe to hook.
- **The camp kettle:** the fire burns blue-green, because old driftwood is full of salts. That keeps orange for gas and red for danger. The first flames looked like plastic ribbons; seventy thin see-through ones, fading at the edges, look like fire.
- **Went wrong:** close up, the cut end of the beam looked like corrugated card. Growth rings are colour far more than they are bumps, so I made the bumps a third of the size.
- **Drumbeetle:** a Goliath beetle on elephant legs, 6 m long, with a drum for a back. Three rounds against photos. The first eye sat on a stalk like a frog's, the first drum skin looked like planks, and the shoulder plates looked like leather armour. It walks three legs at a time, like a real beetle.
- **Light versions** of the ring, bell, kettle and fig. Learned: automatic simplifying eats the edges of round flat things (the kettle's lid came out square), so those keep some of their own rings and spokes instead.

## 1 January 2027, night: an armadillo that turns into a wheel of knives
- **Built:** the Knife-back armadillo. Hexagon scales on the two shields, long two-coloured triangles on the nine bands (copied from a photo), and 200-odd knapped obsidian blades.
- **How the curl works:** the back is one line of fixed length that can be bent. Each band is told where it belongs on that line, so when the line bends into a circle the bands slide over each other and never stretch. That is how a real one does it.
- **Went wrong:** the head lost its snout for a whole round. I had handed Blender triangles written as squares with one corner repeated, and it quietly throws those away.
- **Light Drumbeetle:** its legs were moved by helpers that find the ground, and Unreal can't read those, so the walk is now written down bone by bone for each frame.
- **Copal ant queen:** a honeypot ant whose body is full of tree resin, with leaves and insects caught in it. Getting the resin right took three goes: first it was clean glass, then it was so cloudy it looked like a pearl. Real copal is mostly clear with milky clouds drifting through it.
- **Small lesson:** colour inside glass only works if the shape is closed. The thin crust on her back was an open sheet, so it reflected the sky like ice until it got an ordinary amber surface.
- **Strangling vanilla:** a tree made only of the vines that killed it. Every vine is drawn on the surface of a trunk that isn't there, so squeezing the plant is just making that invisible trunk thinner, and leaves, flowers and pods all follow.
- **Fake amber for VR:** real see-through glass is too slow, so a line is sent inwards from every point of the ant's body and whatever it meets first (leaf, insect, gold) is painted on the outside.
- **Light vanilla:** every point of the light plant is picked from the fine plant's own points, so the squeezed shape is copied exactly instead of guessed. Stems keep a ring only where they bend, which is how 4.8 million triangles became about 56,000.
- **Reading spider:** the first animal here with fur on hard legs. Each leg piece has two coats: short velvet lying along the leg, then a few long stiff hairs. Eight legs walk four at a time, and each foot is pinned to a moving marker so it never slides by accident.
- **Fur in VR:** half a million hairs became a picture (each point of skin takes the colour of the closest hair) plus 18,700 single-triangle blades. Each blade borrows the facing of the skin under it, otherwise the fur sparkles as it moves.
- **A bug worth remembering:** multiplying two big whole numbers ran past what 32 bits can hold and glued random points together, so the belly exploded into spikes. Fixed by using 64-bit numbers.
- **Drowned ahuehuete:** the crown first ran out of memory with every leaf built separately. Now five hanging tufts are used 2,700 times, which looks the same and costs almost nothing. That trick (instancing) is what Unreal does for forests too.
- **Light ahuehuete:** the trunk is so big that one picture would look blurry up close, so the lower 5 m (where you hook and land) gets a 4096 picture to itself and everything above shares another.
- **Cacao of the deep:** the dancing light on the cave wall is a net pattern that slides through the rock, only shown low down and on surfaces that face the water. Real bounced water light would take hours to work out; this costs almost nothing, and the same trick works in Unreal.
- **Light cacao:** the pods are separate models so a player can pick them, but they still have to swing with the ropes. So the list of places also says how far each pod moves when the ropes sway.
- **Cenote blindray:** a ripple that travels needs only two stored shapes. Shape A is the ripple now and shape B is the same ripple a quarter of the way on; turning a dial round between them makes it move for ever. Cheap enough for a whole shoal in VR.
- **Axolotl regent:** every point has a number called Mood. Where it is high, one shared colour takes over. So the whole crown changes from a single dial, and the game can turn that dial when the lake is calm, disturbed or hurt.

## 1 Jan 2027: casting photos for the base avatar
- New `Scripts/casting_photos.py`: photographs Epic's 29 ready-made people with the preview skin, so Grey can pick the base avatar. No Epic sign-in needed. Saves nothing into Content. **Not run yet.**
- `PC_TURNS.md` on the PC (not on GitHub): the chats sign it so they don't fight over the screen.
- **Cenote bell-shrimp:** every spot on the body knows two numbers: how far down the body it is, and which side it is on. The game slides one number, EchoAt, from head to tail, and only spots near that number light up. So a light can run down one side without any animation at all.
- **Feather-gill serpentfish:** the air beads were invisible for three rounds. I first made them bigger, which was guessing. Measuring one showed it was a flat line: the ball shape needs a direction to face, and straight up broke its sums. Lesson: measure before changing sizes.
- **Jade parrotfish:** fish scales overlap like roof tiles. For every point I ask which scales cover it and keep the one nearest the head. Its free edge gets a raised, pale rim. One small rule, and about 20 rows of scales line up by themselves.
- **Loomstalk:** two bugs came from recognising things by how many points they have. A 25-row sheath has exactly as many points as a petal, so it was treated as one and vanished. I first blamed the grid being too rough and made it finer, which changed nothing. Lesson: if a fix changes nothing, the cause was something else. Check what a thing is, not only how big it is.
- **Breath mangrove:** the picture that is half above and half below the water has a trick in it. The camera sits exactly at the water line, and the water surface starts a metre in front of it. So nothing has to be bent through the surface up close, and the line stays sharp.
- **Teacliff camellia:** when one finger of the root lifted, it dragged its neighbour into flat strips, because both shared one skin. Giving every finger a skin of its own fixed it. The joins are hidden in the palm. If two parts have to move on their own, they should not share a surface.
- **Candle anole:** every scale picks one colour, read at its own middle, instead of colour running smoothly across the skin. That one change is most of why it looks like a real lizard. I also only found the sunken wing cases because I looked at it folded as well as open. Check both ends of a movement, not just the pretty one.
- **Kava dreamer:** a flower cannot go from a twisted bud to a flat disc with one shape, because points travel in straight lines and it would collapse through its own middle. So there are four poses on the way (bud, a third open, two thirds open, open) and the film fades from each one to the next.
- **Goliath swallowtail:** the first flying animal. Painting the wings as pictures, with one colour chosen for each of about 200,000 scales, looked far better than any pattern drawn straight on. The first tests looked like pixel art, so the scales became narrower with round tips. In the light version the fur first came out as thorns; soft cards with painted hairs fixed it. The fattened neck also covered both eyes, which I only saw by looking from the side.
- **Thumb owl:** about 4,700 seeds, and each one knows its place on both roofs, so coming apart and gathering are one sum in one node tree and not thousands of keyframes. A real dandelion parachute is about 5 mm across, which happens to be the right size for the down of a 7 cm owl. One comment placed in the middle of a line switched off the rest of that line and the whole coat vanished; the bald test picture also showed the head was not shrinking with the body.
- **Cloud-forest kite:** each feather is three points that ride on the bones, and a node tree puts the drawn feather there, so about 4,000 feathers need only 9 drawings. The first wings were made of loose hairs and the sky showed through; closed sheets fixed it. The front of the arm looked like a tyre until the small feathers lay along it and not round it, as they do on a real bird. The fog is one sum in the material (distance and depth), not a volume, which keeps it cheap.
- **Dragon-kite lizard:** the wing is worked out from six curved ribs, and every point knows which rib it lies by and how far out it is. That one pair of numbers places the sheet, the pattern, the bones' pull and the flutter. First mistake: the arm muscles came out as discs, because a clay ball's first size runs along its axis, not across it. Second: the ribs looked pushed into the body like pins until each root got a ridge of flesh. The line is a node tree between two empties, so it stays fixed at both ends however the lizard swings.
- **Swing-chain bat:** I modelled one bat standing up, then turned it over, because it is far easier to think the right way up. The wing is four sheets of skin between five lines, and each line has a folded and an open place, so one slider opens the whole wing. The chain is five empties, each hanging from the one above and swinging a little later, which makes the wave. The first face used my general animal head and came out like a pig; a flying fox needed its own long narrow muzzle and big eyes. The wings were wine red at first, but red means danger in this game, so they became violet.
- **Found while checking:** none of my newer Blender files had a camera, so pressing Render gave an error. From now on each opens looking through the picture's own camera.
- **Steelpan beetle:** one photo of a rare blue-grey Hercules beetle did most of the design, because its wing cases already look like beaten metal. The dish is one outline spun round in a circle and pushed into a beetle shape, so the rolled rim and the two raised bands are just bumps in that outline. Mistake one: the belly stuck up through the dish, because I had set it taller than the lowest point of the steel. Mistake two: horns built from a few long pieces looked like strings of beads; 59 short pieces look smooth. A drop is a small formula (start, speed, gravity), so the rain and the splashes loop without storing anything.
- **Shadow-eating colugo:** every point of the animal is written down as a place on a flat blanket: across, along, and how high. One rule lays that blanket round the trunk and another spreads it on the air, so the landing is just a slide from one to the other. The bark is one rule too, and the trunk and the animal both ask it for their colour, which is why the pattern runs on across the edge without a seam. The hairs ride on the moving skin through a small node tree. Mistakes: the head looked like a toy until I made the pale ring round the eye thinner and darker, and in the light version the belly poked through the back until both used the same grid.

## 1 Jan 2027: 29 possible faces, and a VR video for the headset
- **Casting photos** work: four people per start of Unreal, because all 29 in one go filled the memory and crashed it. The lamps are still a little too bright on pale skin.
- **VR video:** two eyes 6.4 cm apart, five square pictures each, bent into a half-sphere by FFmpeg. First try showed the joins because every square chose its own brightness; now one brightness is measured and locked for all of them.
- **Lesson:** an unanswered "Restore Packages" pop-up blocked Unreal for an hour. Scripts now start it with `-unattended`.

## 1 Jan 2027, afternoon: the birds fly, and 5.5 GB lighter
- **Full package with the new body.** 91 frames a second in the run and 110 in the load-in area, drawn for two eyes on the monitor.
- **Birds that fly at you** (`GRRushers`): the first test said "29 broken" and I nearly called it done. Then I looked at the photos and there was no bird in any of them. They were the size of a crumb, because the model and its animation were saved in different units. Now the code measures the bones and scales the bird itself. Lesson: a number can be right while the game is wrong, so look at the picture too.
- **Blades without hands in a few photos:** that was the camera test, not the game. Saving a photo makes one slow frame, so the head turned and the picture was taken before the arms had followed. The test waits two frames now.
- **Deleted 1,435 files nothing used** (5.5 GB). First moved out of the project, then the whole game was built and played without them, and only then deleted.
- **Found:** the two rifles are copies of Valorant skins. They can't be in a game we show or sell.

## 1 Jan 2027, evening: the Sunlance
- **The two downloaded rifles are gone.** They were copies of another game's designs. In their place is one weapon made from scratch.
- **Three designs before the right one.** First a gold and glass dragonfly (Grey hated it), then a black rifle with claws (ugly), then four rough outlines (none). Grey's second reference picture explained it: compact, blocky, every part looks like it has a job. Lesson: show rough shapes early, and ask for a picture of what someone likes before modelling for an hour.
- **How it works** (`GRSunlance`): no bullets. Sunlight on the cells on top and the speed of your flying fill it. Tap for an orb, hold to gather a blast between the two jaws. Orbs lean a little towards a bird that is nearly in their way.
- **A flash that was too bright:** the first blast turned the whole picture white. In a headset that is unpleasant and can be dangerous for some people, so its light is now about 15 times weaker.
- **Both hands hold it** with the body's own fingers, checked from outside.
- Tested in the finished standalone game: 45 birds broken and 6 got past. With the blades it was 30 and 15.

## 1 Jan 2027, evening: the endless runner in a web page, playable in the headset
- **Asked for:** to play it herself, away from the PC, with only a Quest 2 and a phone. Videos were not helping: "it won't be good until I can play it myself".
- **Built:** the endless run as a web page (`Web/`). The Quest's browser can run VR by itself (WebXR), so there is nothing to install. The rope rules are copied from `GrappleRig.cpp`, number by number.
- **Why it can look good on a small headset:** nothing works out light while you play. Sun, shade and moss are painted into the rock pictures beforehand. Far rocks and trees swap to copies with about a fifth of the triangles.
- **Sky:** first I tried to cut the sky out of the 360 film, but rocks and blades were in the way and the clouds came out flat. So the clouds are now worked out from scratch: lumps of noise, with sunlight followed through them, and a whole sea of clouds below instead of flat white.
- **Letting the computer play found three things looking at pictures never would:** the rope could whirl you round a hook for ever, it could pin you against a cave wall for ever, and the computer itself did not know how to use a cave. After the fixes it played 48 minutes over 12 routes with one fall.
- **Fooled for a moment:** the page sat on "Loading" in one online browser. That browser simply has no 3D. The page now says in plain words what stopped it.
- **Not proven yet:** how it feels and how fast it runs on a real Quest 2.

## 1 Jan 2027, night: Grey plays it, and version 2
- **She sent a recording from the headset.** It showed in seconds what my test pictures had hidden: no hands, a rope drawn twice as thick as it should be right in front of her face, and rock that turned to blur up close.
- **Hands:** a hand closed round the real handle with sums, then gloved, with steel plates and a leather bracer made with the same workshop tools as the hip gear. The elbow is worked out from where the shoulder and the hand are.
- **Rock up close:** one picture of cracks, chips and grain is laid over every rock from the side it faces, and lit live. The big shapes still come from the painted sunlight.
- **Weight:** a swing feels heavy when it is slow at the top and fast at the bottom. Ours was held at nearly one speed. Now the pull goes from 1 g to 6 g, and the controllers, the sound and a small dip of the body all follow that one number.
- **Silly mistake worth remembering:** I put a // note in the middle of a line, and everything after it on that line stopped being code. The rope lost its pull. A printout of the speed every quarter second showed it at once.

## 1 Jan 2027, late: version 3 of the browser run, five regions
- **The second recording** showed what was still wrong: lime green cartoon trees (some growing out of cliff walls), a planet like a boiled sweet, blades like pale plastic, and the same light everywhere.
- **The design bible already had the answer.** Scenery is Kung Fu Panda realism, each zone keeps 3 or 4 colours, no flat white sky, and nothing but gas and hooks may be orange or gold. I should have read it before drawing trees.
- **Mountain pines:** a bent trunk with flat layers of needles, like the pines on China's yellow mountains. The needles are drawn one by one into a picture, far ones dark and near ones light. They look better and cost a third of the old trees.
- **A tree now checks its ground:** six feelers round it must find level rock, and nothing may be overhead. Pines at an edge lean outwards.
- **Regions:** one set of numbers per region tints sun, shade, mist, sky and leaves. The world drifts from one set to the next over a few seconds while you are inside a cave, so you come out somewhere new.
- **First dusk was pink and orange.** Looked at next to the rule, it was plainly wrong. Now it is mauve and grey rose.

## 1 Jan 2027, late: version 4 of the browser run, real biomes, and floors with holes in them
- **Asked for:** "add lava areas, caves with sand that look overly hot, think diff biomes". Then, while it was being made: "the floor should always be islands or have gaps otherwise it takes away the point of almost constant grappling".
- **Tints were not biomes.** Version 3 only changed the light. Now every rock knows which biome it stands in, and the stone itself changes: sandstone stripes and drifted sand, black basalt with glowing cracks, blue ice under snow, wet moss. The border runs through the middle of a cave, so you see both at once.
- **One picture, three seas:** `ground.webp` holds lava heat, lava crust and sand dunes in its red, green and blue. The same picture makes the lava sea far below, the lava on cave floors and the dunes.
- **How "overly hot" is made:** bleached sky, sand pouring from the roof, shafts of sun through holes, light bouncing up from below, blown sand, and far rocks that shiver.
- **New plants:** lava ohia with burnt trunks, obsidian agave, bleached saxaul bones, salt roses, basalt pillars, broken columns, icicles, crystals, glowing mushrooms. All made in code (`Web/prepare/biomes.py`).
- **Cutting the caves:** rough blocks of nothing are taken out of the cave model, then sun and shade are painted again. Some islands hang on to one wall only.
- **The practice player found a real hole:** three routes fell at about 1,000 m because a cave let you out 50 m from the next rock. It also had bad habits of its own (hooking a wall a metre from its face), so I had to check which falls were the game's fault and which were his.
- **Words that bite:** `long` is a reserved word in shader code. The snow and embers did not show until it was renamed.
- **Not proven yet:** how fast it runs, and whether it is comfortable, on a real Quest 2.

## 2 Jan 2027, night: the PC swing gets weight
- **Made:** the browser game's swing in Unreal. Slower at the top, fastest at the bottom, heavier gravity (14 m/s2), stronger fling. The controllers now rumble with the real load on the rope. `gr.Weight 0` in the console brings the old swing back to compare.
- **Fixed:** whirling round the hook, hanging under a ledge, being held against cave rock, and a loose rope after passing a cave's mouth.
- **Tested** in the standalone game, old against new, without drawing (`Tools/0a_Swing_Test.bat`), about 30 minutes of play each:

| | Clumsy player, old | new | Autopilot, old | new |
|---|---|---|---|---|
| Whirled round | 11 | 0 | 3 | 0 |
| Average speed, m/s | 16.9 | 23.6 | 17.3 | 24.4 |
| Hooks that hit rock | 5% | 4% | 1% | 0% |
| Falls | 3 | 4 | 0 | 0 |
| Hardest pull (99%), g | 6.4 | 12.7 | 6.0 | 8.7 |

- **Not proven:** the cave-hang never happened in any run and the ledge-hang only once, so those two fixes are in but hardly tested.
- **Watch in the headset:** the pull is up to twice as hard. If it makes you queasy, lower `MaxArcAccel` (8500) first, then `ArcTopSpeed` (3600).
- **Learned:** my first copy of the browser fix made whirling worse (21). The comparison run caught it. New settings (UPROPERTY) mean the standalone game must be fully packaged, not only compiled, or it crashes while loading.

## 2 Jan 2027: a Halfsong light enough for the Quest
- **Made** (`Web/prepare/halfsong/`): from 97,000 triangles and about 270 joints to 17,800 and 59, with the same movements and all 12 attacks. The detail is baked on to a picture.
- **Checked** next to the full dragon in Blender, and in three.js, which is what the browser game uses. Not on a Quest yet.
- **Learned:** bake each small part alone in empty space, or spikes get painted with their neighbours. Thin parts need sharp edges, or they shade black. Hair needs clean strips, not simplified ones, all facing outwards.

## 2 Jan 2027: rock you can believe in, Grey's own plants, and a dragon in the browser
**Rock.** Grey called the old rock "flat grain" and hated the tiling. Each of the ten rocks and caves is now sculpted again (ledges, broken blocks, cracks) and gets its own skin, so nothing repeats. Up close a second layer appears: one picture of chipped stone, made by throwing points on a square, giving each a tilted plane and always keeping the lowest. That gives flat chips that meet in sharp edges, which is how stone breaks. The picture jumps to a new spot every few metres so you never see the same bit twice.
**Plants.** Only species from the art bible. Trunks are solid, crowns tear open and drop twigs and leaves.
**Halfsong.** The chase from the PC game, rewritten for the browser with the same rules and numbers. His wings and back legs came from a downloaded model, so they were cut off and new ones made: tubes that follow the bones, and skin stretched between the fingers, where every point knows how much each joint pulls it.
**Checked by the computer:** 4 routes of 3 minutes and 4 chases of 2 to 2.5 minutes without a fall; 131 flights into rocks, 1 ended inside (a giant far-off one); all 12 attacks measured; a slash with a pretend controller beats him. He takes 0.05 ms of thinking per picture on the test computer. NOT measured on a real Quest.
**Mistakes:** the first close-up stone looked like paving slabs, the second like fish scales; patches of worn stone between the broken ones fixed it. Giant rocks stayed blurry because the close-up layer didn't grow with them. And the ring turned white while he was still 15 m away, so a quick slash missed: now slashing towards him is enough.

## 2 Jan 2027, late: the stiff dragon, thrown away and made again
Grey played version 5.3: "horridly stiff", he flies under you instead of biting, and the game is over before you can hit him. I had checked every attack with the camera pointed straight at him. A player looks ahead. So I built two new tests first: a film from the player's eyes, and a clumsy player who reacts late, aims a little wrong and misses. That player lasted about 30 seconds, and every single run ended on the first attack.
**The body.** He had 59 joints and movements saved at 12 poses a second. Now he has 131 joints and no saved movements at all. His back is a chain of springs, stiff at the shoulders and soft at the tip, so every turn runs down him like a whip. His neck keeps its length, so when his head comes close the spare length folds into an S, and a strike is that S shooting straight. Arms and legs use two-bone IK: you say where the hand goes, and there is only one place the elbow can be.
**The fight.** He passes you, turns and faces you. Strikes are aimed at where your eyes are at that moment. In time, and he hangs there dazed while you cut him. Too late, and it costs health, not the run.
**Checked by the computer:** the clumsy player now lasts 4 to 5 minutes, with 7 or 8 fights and about 14 cuts. 225 flights into rocks, none ended inside. In the pretend headset a controller slash beat a bite and landed two cuts.
**Mistakes:** tufts of fur turned into long beams a kilometre into the run, because I skipped tiny joint weights to save time: 1 percent of a point's place is nothing at 10 m from the start and 9 m wrong at 1,000 m. And my filming code would have broken the game completely in a real headset (the browser hands the drawing function a second value I had forgotten about); the headset test caught it.
