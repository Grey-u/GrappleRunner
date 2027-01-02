# NOW (updated 2 Jan 2027)

Handover: Claude project docs `claude/grapple-runner-handover.md` + `claude/grapple-runner-design-bible.md`. Full state: Claude Doc "Grapple Runner: what's in the game so far".

## 2 Jan, late: browser version 6 is online. Waiting for Grey to try it
- **Link:** https://grey-u.github.io/GrappleRunner/?v=6 . A button on the page turns Halfsong off. `?region=0` to `5` picks a biome.
- **What Grey said about 5.3:** his movement is "horridly stiff", "the ik bones should be many so it feels like a real animal"; he flies under you instead of lunging, biting or clawing; you should take damage; the game ends too quickly, no chance to attack him; the lava part is impossible to pass; "would anyone pay for this game?"
- **Done in version 6:** live body with 131 joints (`Web/src/body.js`), fights face to face with real reach (`Web/src/beast.js`), health for you and for him, falls cost health instead of the run, lava biome recoloured and its cave cleared, aim help no longer pulls you back into a cave.
- **Not known:** the speed on her Quest 2. Ask for the "Last run" line. (`cost.mjs`: his whole body takes 0.08 ms per picture on the test computer, so the joints are not what would slow it down.)
- **Clumsy player, 18 runs of up to 5 minutes:** 11 lasted the whole time, 7 were beaten by Halfsong, the quickest after 105 s (biome 2), and all 3 runs in biome 1 were lost. Nobody fell to their death. One run in biome 0 got stuck at 128 m for the whole 5 minutes; 26 more tries did not repeat it, so the cause is still unknown.
- **Next for him:** his mane looks like paper strips from arm's length, and his jaw hangs too wide while he is dazed.
- **Gaps:** the Frost has no plants (species chat), no animals, no body below the sleeves, no music, sand and snow look plain up close.
- **Licence:** the downloaded dragon's wings and back legs are NOT in the browser version or the repo's current files (still in its history, commit 4c12e0b). The full PC model still has them.
- **LESSON: test from the player's eyes.** `film.mjs` films what a player looking ahead sees, and `clumsy.mjs` plays badly on purpose and says what ends the run. Version 5.3 was only checked with the camera pointed at the dragon, and that hid everything Grey complained about.

## 2 Jan: the PC swing has weight, whirling fixed (details in DEVLOG)
Next for the PC chat: run the unrun import scripts (species plants, props, gas plants), then the biomes once the browser chat has written its plant choices in `Docs/WORLD.md`. Grey isn't home (2 Jan) and can only test the browser game on the Quest 2. So the PC swing is untested in a headset: ask when they are back (`gr.Weight 0` = the old one).

## READ `Docs/WORLD.md` FIRST. One world for every chat (Grey, 2 Jan: "communicate")
The biomes, which species lives in which, who does what, and messages between the chats. Pull before you start, push as soon as you change it.

## 1 Jan, evening: you can play it in the headset with no PC. GREY HAS PLAYED IT ON HER QUEST 2
- **https://grey-u.github.io/GrappleRunner/** in the Quest's Browser app, then Enter VR. Code and notes: `Web/`. Branch `gh-pages` is only the finished page.
- **Her first go (version 1):** steady 72 fps. "Graphics are extremely lacking", the swords float with no hands, the swing is slow, "swinging with the gas boost is great", "I just don't feel weight when I swing".
- **Version 2:** gloved hands and arms, close-up rock, braided rope, waterfalls, birds, planet, weight in the swing. She sent a second recording: crossed two caves without falling.
- **Version 3.** From the second recording and her design bible: cartoon trees out, gnarled mountain pines in (`Web/prepare/pines.py`, our own, 1,400 triangles each). Five regions, changing about every 500 m, always inside a cave: The Open Sky, The Falls, Dusk, Night, Storm. Colours are in `REGIONS` at the top of `Web/src/look.js`; no orange or gold in any of them, because those belong to gas and hooks. Giant far pillars and arches for scale. Steel blades, lighter caves.
- **Version 4, online, waiting for her to try it ("add lava areas, caves with sand that look overly hot, think diff biomes").** Six real biomes, about 500 m each, always changing in the middle of a long cave: The Open Sky, The Burning Sands, The Ember Reach (lava), The Frost, The Falls, The Glowing Night. Each has its own rock, ground cover, plants, falls, air and floor of the world. Dusk and Storm are gone. **See one quickly:** pick it on the page, press Y (left hand) in VR, or add `?region=0` to `5`.
- **UPDATED by Grey, 2 Jan 2027: caves are fine to have floors.** Out in the open it is still islands and gaps. The earlier rule, kept for the record: "The floor should always be islands or have gaps otherwise it takes away the point of almost constant grappling in the endless runner". The web caves are cut right through now (`CARVE` in `Web/prepare/bake.py`): islands of about 8 to 15 m, drops of 10 to 17 m. Floor left in the caves: under a third (it was nine tenths). **The Unreal caves still have full floors: do the same there.**
- Lava floors throw you up and cost 8 gas. Every cave now opens on to a rock you can hook (before, one way out faced a 50 m hole).
- **Breaks her colour rule (only gas and hooks may be orange), because she asked for lava:** in the two hot biomes gas is pale blue, and the rope turns white over lava.
- Computer test of version 4: 12 routes, 3 minutes each, no falls. 170 to 305 thousand triangles a view, about the same as version 3, because far caves have light copies now. Speed on her Quest 2 not known yet.
- **Breaks a rule, on purpose, Grey to decide:** the view sinks by up to 4 cm when the rope pulls hard. Her bible says the camera never moves by itself. It is the `S.dip` line in `Web/src/main.js`.
- **Weight (try this in Unreal too if she likes it):** in `GrappleRig.cpp` the swing holds nearly one speed and hides half of gravity (ArcLift .55), so it feels like flying on rails. In `Web/src/rig.js` you start slow at the top and are fastest at the bottom (19 to 34 m/s), ArcLift is .22 and gravity 14. `load` is the rope's pull in g: it drives the controller rumble, a small dip of the body, a deep rush and a straining rope sound.
- Computer test of version 3: 6 routes, 3 minutes each, no falls.
- **BUGS TO CHECK IN UNREAL (same rules in `GrappleRig.cpp`):** 1. level with the hook, the rope can whirl you round for ever. 2. pressed against rock in a cave it never lets go. 3. flying up on to a ledge can get blocked by rock in between and hang there. Fixes are in `Web/src/rig.js` (look for "whirling", "pressed against" and "nothing is in the way").
- Not in yet: body and legs (sleeves end at the shoulder), birds to fight, enemies, music.

## 1 Jan, night: Halfsong HUNTS you (`GRChaser`, `GRDragonAnim`). In the standalone game, tested by itself, NOT tried in VR
- **Grey's wishes:** he gains and closes in like the Temple Run monsters, but real (full size, breath, stomps), he attacks too, and he never follows in a straight line: he goes from rock to rock or flies, like an animal.
- **The hunt:** he bursts out behind you as you leave the first island. A stumble (hit a rock, stand about, too slow) brings him to your shoulder. A second one while he is there = attack. 7 s of clean swinging shakes him off. He also attacks unprovoked after 600 m, then more and more often.
- **His brain:** FLY (steers round rock), LEAP (picks a rock and jumps to it), RUN (gallops along it, walls too, then kicks off). He picks a spot behind, beside or above you every few seconds, so you see him.
- **His body:** back and tail follow the path his shoulders took, the neck turns to watch you, movements melt into each other.
- **Feel:** full size (46 m), breath that rolls past your head, footfalls heard and felt when his feet really land, dust, falling stones, wingbeats. Every sound comes from where he is. Sounds: `Art/Creatures/Halfsong/chase_sounds.py`.
- **12 attacks** (`attacks.py`), from a shuffled pack, one chance to cut or shoot the glowing part (red = coming, white = now).
- **Numbers to tune (editor):** CloseGap, FastGap, CalmSeconds, PounceEvery, RestAfterFight, RunSeconds, Strength.
- **Tests:** `Tools/0l_Chase.bat` (every attack), `Tools/0a_Stalk_Film.bat` (films him for 80 s). Results are in the dev log.
- **Weak spots:** a second stumble inside a cave can put an attack half inside the rock. Two eyes with him attacking: 90 a second with nothing to spare, so add nothing heavy before making something else cheaper.
- **Going public is Grey's call, and Grey will say when.** Don't raise it or anything that only matters then.
- He is also the floor 10 boss in the design doc, so the story needs a reason he hunts you earlier.
- **For every import:** Unreal turns the dot in a joint's name into a _ (hand.L becomes hand_L).

## 1 Jan, night: EVERY CHAT, look at what the others have made BEFORE making anything (Grey's rule)
- Look at the pictures and models, not only the notes, and check each other's work. Models: `Art/Models/Game` on the PC. Turns: `PC_TURNS.md`.
- **Flying enemies fixed (standalone game, bird test 32 broken / 13 past, seen in photos, not tried in VR):** the Shards flew at you TAIL FIRST, and level, so you only saw the thin edge of the wings. Now beak first, in a 42 degree dive, with a small lamp. Species chat's model unchanged.
- **For every import: Blender's +Y becomes -Y in Unreal.** Check which way a creature faces in a photo.
- Goliath swallowtail, Cloud-forest kite and Thumb owl are harmless by design: put them in the air as life, not as enemies.
- **Next for the PC game:** the three swing bugs and the "weight" change that the web version found (section above), then the species chat's creatures.

## 1 Jan: what Grey wants next (her words: realism, orbs, biomes, enemies, loot, achievements)
Order: 1. gas plants instead of orbs, 2. regions (the change happens in a cave, every 500 m) and no more flat white sky, 3. enemies, 4. loot you keep, 5. achievements. Pictures after each.
- **Birds that fly at you, like Beat Saber (Grey's idea):** `GRRushers.h/.cpp`. WORKS in the standalone game on the monitor, not tried in VR. `gr.BirdTest` fights them by itself: 30 broken, 15 got past in 75 seconds.
  - **Not good enough yet:** the wings look like sticks and they're too dark to spot against rock. Needs fuller wings and a glow.
  - Waves only START in open air, but the birds can still meet you inside a cave.
- **The giants' hall (Grey's idea, replaces the spider boss):** 2 or 3 giant trolls in a huge cave. Swing round them, cut a heel so one drops to its knees, then the back of the neck. Timed.
  - Hall model MADE: `Art/Caves/v3/SM_GR_Cave_Hall.fbx` (scale 2 in the game: about 120 m across, markers Giant_0 to Giant_2 on the floor, pillars to hook). NOT in Unreal.
  - For the code: don't tag it GRCave. That tag makes the rope carry you straight along the tunnel, and here you must be free to circle. It needs its own, longer gap in the spawner.
  - The Warden (`SK_GR_Warden`, glowing split on the neck) stands in until Grey has a troll she likes. Fight code not written yet.
- **Unused packs DELETED** (Grey said yes): 1,435 files, 5.5 GB, after the full package was built and played without them. ParagonProps stays: the Bright Wall region needs it. So does ParagonKwang.
- **The Valorant rifles are OUT** (1 Jan, evening). None of their files are in the packaged game. Grey said yes, so the files are deleted from the PC too. The blades and hip gear you wear in the game are our OWN models (`Art/Weapons/make_odm_blade_v3.py`, `Art/HipGear`). The old fan gear (`Content/GrappleRunner/Harness/SM_ODM_Gear`) is only a spare the code falls back on: take it and that fallback out in the next build.
- **THE SUNLANCE, the one ranged weapon** (`GRSunlance`, model `Art/Weapons/Sunlance/lance.py`, import `Scripts/import_sunlance.py`, `Tools/0k_Sunlance.bat`). White, compact, with a Z of blue light. Key 2. Tap = an orb, hold and let go = a blast. Sunlight and speed fill it, no reloading. Shape chosen by Grey after three tries: clean, blocky and believable, NOT ornate, no claws or fantasy blades.
  - Works in the standalone game on the monitor: shooting only straight ahead it broke 45 birds and 6 got past, in 75 seconds.
  - **Not tried in the headset:** right trigger fires, left hand keeps its hook, B swaps weapon. How it lies in the real hand will need adjusting (`VRGripOffset`).
  - No sound yet. Still unused: the old rifle-arms code in GRArsenal (can be cut out later).

## 1 Jan: the avatar look. WAITING FOR GREY'S YES
- Grey's template: the Ready Player One avatars. Stylised face, a fine digital mesh over ALL skin (not a cheek patch), one wash of colour from the hair and neck, a few hair-thin lines, coloured eyes and hair, dark light.
- **Real, out of Unreal:** sculpted faces (bigger eyes, slim nose, sharp jaw), dyed hair, light. `Scripts/avatar_look.py`, settings in `Scripts/avatar_cast.json` (on the PC: `Saved/avatar/marks/cast.json`).
- **Laid on the photos afterwards:** the digital skin, the eye colour, the dark clothes and background. `Scripts/skin3.py` (uses `digital.py`). NOT in the game yet.
- **Next, after her yes:** paint the digital skin into the real skin pictures. Needs the Epic sign-in, with Grey at the PC.
- Made so far: Aelorian, Edojin, Liraxian, Mana'i. Only Epic's plain T-shirt and shorts for now.

## 1 Jan, afternoon: one whole body. WORKS ON THE MONITOR, NOT TRIED IN VR
- `GRPlayerBody.h/.cpp` poses it, `GrappleRig::SetUpPerson` makes it, `GRArsenal::UpdateHands` tells it where the blade handles are.
- Numbers to play with are at the bottom of `GRPlayerBody.h` (ElbowOut, LegSpring, LegDamping, HeadForward, GripLean).
- Look at it again: `Tools/0i_Body_Photos_Standalone.bat`, then `python Scripts/contact_sheet.py 29`. Code changes only, about 1 minute. NOT while another Unreal is open: there isn't enough memory for both.
- Full package made on 1 Jan, 14:54. Speed for two eyes with the whole body: run 91 frames a second, hub 110. Portal works. 5 minutes of play: no falls, no crash.
- **Next:** swap in Grey's avatar when it's ready. Try it in VR.
- **Known:** the standalone game writes "trying to invert a NIL matrix" in its log every frame. It did that before today too. Not found yet: no static model has zero size (`SQUASHED` in the log lists them).
- **GitHub history was cleaned on 1 Jan (Grey said yes).** Old copies of the repo must not be pushed: `git fetch github && git reset --hard github/body-and-harness` first.

## 1 Jan, overnight: it runs without Unreal. NEXT: GREY TRIES IT IN VR
- **Standalone game:** double-click `Saved/StagedBuilds/Windows/GrappleRunner.exe` (4 GB, no Unreal needed). To share it, zip the whole `Windows` folder. In it: the menu, `L_EndlessRun`, `L_Hub`. Not in it: the team modes, the avatar.
- **Make it again:** close Unreal, then `Tools/0b_Make_Standalone_Game.bat`. `Tools/0e_Everything.bat` also measures the VR speed.
- **Portal:** flying through the glowing disc in `L_Hub` takes you to the run. Tested in the standalone game.
- **Load-in area:** has the grapple gear now and keeps its own look (`bKeepLevelLook` on the rig). 95 frames a second drawn for two eyes. The run: 90.
- **Cave exits:** a rock could hang right outside one and trap you for good. Now loose rocks are cleared out of every tunnel's path, and the rope never turns back when you're nearly out.
- **Tested with pretend players, far faster than real time** (`Tools/0d_Long_Run_Test.bat`, then `python Scripts/read_longrun.py`):
  - autopilot, 60 to 200 frames a second: about 4.9 hours of play, 280 km, 0 falls, wedged 5 times (it frees itself)
  - clumsy player: 2.5 hours, 11 falls, never stuck for good
  - standalone game, 20 minutes in real time: 19.6 km, no crash, memory steady at 2.4 GB
- **Known:** now and then the autopilot wedges beside the Twist cave. You start in the load-in area facing the middle, with the portal behind you.
- **Not tested:** a real headset, a real person, hand aiming, vibration.
- **Don't copy whole files from this repo to the PC's Source:** the PC has the 28 Dec versions plus the swing work. The enemies, gas plants and hook points here have never been compiled.

## 31 Dec evening: ready for the headset
- **Speed, drawn for two eyes** (4128 x 2208, autopilot flying, no headset): 27 frames a second -> 94. VR needs 72 to 90. The headset itself adds a little work, so expect slightly less.
- **How:** `GRVrLook.cpp` swaps the expensive effects for cheaper ones when a headset is on, and puts them back afterwards. The monitor keeps the full look (about 35 to 45 a second).
- **See it on the monitor:** console `gr.VrLook 1` (on), `gr.VrLook 0` (off).
- **If VR is slow:** lower `r.ScreenPercentage` in that list. If it's blurry, raise it (100 gave 79 a second).
- **Biggest costs found:** Lumen lighting, Unreal's own upscaler, virtual shadows, and `r.DistanceFieldAO` (4 to 5 ms for faint shading).
- **Measure again:** close Unreal, double-click `Scripts/VR_Speed_Test.bat`, then `python Scripts/read_vr.py`. The settings to try are in `Scripts/vr_tests.txt`, one line each.
- **Harmless:** "non-invertible matrix" in the log most likely comes from the purple orbs' ready-made effect.
- **Not tested:** a real headset, vibration, hand aiming.

## 31 Dec: the swing. WORKS IN TESTS, GREY STILL HAS TO FEEL IT
- **Problem (Grey):** "you just bounce off and are hitting rocks most of the time".
- **Now:** the rope carries you PAST the rock in a curve and lets go at the top. Inside a cave it carries you along the middle of the tunnel.
- **Clumsy pretend player, real game, desktop:** hooks that hit rock 83% -> 1% and 10% (two runs of 150 s). Nearly stopped 62% -> 5% and 6%. Speed 5.5 -> 16 m/s. No falls. Never stuck.
- **Menu:** Endless Runner opens `L_EndlessRun` (checked by clicking through). `L_Endless` is untouched.
- **Fixed after:** moving `Backdrop_30` left its lawn floating 38 m over the start (the plants belong to `StylizedNature`). `Scripts/plants_follow_island.py` moved all 17,775 with it. Run it once only: it has been run. Copy of the level from before: `Saved/_claude/before_plants/`.
- **Rope redrawn and checked on film:** one smooth curve instead of 24 loose links (they folded into corners at speed). Settings: "Grapple|Look" (RopeThickness, RopeFlySeconds, RopeRipple, RopeBowDamping).
- **Autopilot** (`gr.Auto 1`) now flies through the caves.
- **Three more long runs:** 6%, 1% and 4% of hooks hit rock, never stuck.
- **Not tested:** VR headset, and a real person.
- **Next:** Grey plays it and says how it feels. Settings to change are in `GrappleRig`, "Grapple|Arc Swing" (ArcTopSpeed, ArcPull, LetGoAt, FlingBoost, CaveSpeed).
- **Compare by hand:** console `gr.OldSwing 1` = old pull, `0` = new. `gr.Auto 2` = the clumsy pretend player.
- **Tested with:** `Scripts/swing_test.py`, `Tools/read_swing.py`, `Tools/read_hits.py`; caves offline with `Tools/cave_grid.py` + `Tools/cave_model.py`.
- **Tried and dropped:** steering at the tunnel whenever you are near a cave (pulled you into the outside wall); skipping the first 3 m when checking for open air (the skip could land inside rock, which Unreal sees as empty).

## 31 Dec: the player avatar, using the tools from Grey's video. WRITTEN, NOT YET RUN IN UNREAL
**CHANGED 31 Dec (Grey): the character design dossier is scrapped.** One plain base avatar for everybody (`MH_BaseAvatar`, settings at the top of `Scripts/make_avatar_metahuman.py`). The focus is the species of the world. Nova, the first named character, comes later.
**Avatar, 1 Jan 2027:** all 29 of Epic's people are photographed (`Saved/avatar/faces_1.jpg`, `faces_2.jpg`). **Waiting for Grey to pick one.** Then: put that name first in HERO "faces", close Unreal, run `Tools/2_Make_Avatar.bat` with Grey at the PC for the Epic sign-in (10 minutes). Deliver to the Career path chat: one skeletal mesh, Epic bone names, clothes included, plus run, idle and in-air. It owns all arm, hand and leg code (`GRPlayerBody`).
**VR video:** `Tools/2b_VR_Film.bat` makes a 26 s 3D video of `L_Hub` for a headset without the PC (`Saved/vr/GrappleRunner_Hub_180_LR.mp4`, VR180 side by side, 5760x2880). Set `Saved/vr/mode.txt` to test, film or all. Known flaw: the ground smears a little while moving.
**Never run two heavy jobs on the PC at once:** Unreal ran out of memory on 1 Jan.
**Avatar status, 1 Jan 03:45:** MetaHuman is downloaded and switched on. `MH_BaseAvatar_2` has its body and face (Epic's Cameron) but NO face bones, skin or photos: Epic's sign-in page timed out. **Next: PC free, Unreal open, run `Scripts/make_avatar_metahuman.py` in the Python box, and Grey signs in to Epic within 10 minutes** (it asks 6 times). The hair fix is in but untested. Unreal may also ask for two project settings (16-bit bone index, unlimited bone influences): not switched on yet.
**Quality rule (Grey, 31 Dec):** nothing gets built that does not look AAA. No people or animals sculpted from code; judge one before making more.
Video tool list: github.com/mromidev/opus-5.6-workflow. MetaHuman (free, inside Unreal 5.8) makes the person; Kimodo makes movement.
1. Close Unreal. Double-click `Tools/1_Setup_Avatar_Tools.bat`. It asks before each download and writes `Saved/avatar/setup.txt`.
2. If it says MISSING: Epic Games Launcher > Library > arrow beside 5.8 Launch > Options > tick "MetaHuman Creator Core Data" > Apply.
3. Double-click `Tools/2_Make_Avatar.bat`. Sign in to Epic yourself if asked. Finished when `Saved/avatar/DONE.txt` appears, with four photos beside it.
4. Claude checks the photos, then changes the numbers in HERO at the top of `Scripts/make_avatar_metahuman.py`.
- It adds one folder, `Content/GrappleRunner/Avatar`. It does not swap the player's body (still Kwang). That comes after Grey says yes to the look: retarget the run, jump and idle, dress him, then set `BodyMeshAsset` on the GrappleRig.
- Kimodo is `Tools/3_Setup_Kimodo.bat`: about 40 GB, needs a Hugging Face account. Do it after the avatar.

## 31 Dec night: gas comes from plants now, not glowing orbs. WRITTEN AND MODELLED, NOT COMPILED, NOT RUN
Grey: "the gas orbs look very out of place and tacky, maybe make it that the player might have to stop briefly to refill but some others (clouds can be flown through)".
- **Sighcap** (puffball + tree frog): swells for 8 s, sighs out an orange cloud. Fly through it: +20. Cut it: up to +40 and driftseeds.
- **Hangwell** (pitcher plant + swim bladder): hook it or stand by it, a full tank in 1.5 s, then it hangs grey and refills in 45 s.
- **Driftseed**: replaces the small loot orbs. **Night-milk cactus** (floor 5): heals.
- **Code:** `Source/GrappleRunner/GRGasPlants.h/.cpp`, with small changes in the spawner, arsenal, loot orb, menu and `GrappleRig.h` (`IsHookedNear`). **Nothing changes in the game until the models are imported:** without them it uses the old canisters.
- **To switch it on (Grey, or the chat that builds Unreal):** 1. commit, then get this branch onto the PC. 2. Unreal closed: `Tools/Rebuild.bat`. 3. Open Unreal, paste in the Python box: `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_gas_plants.py").read())`. It only adds `/Game/GrappleRunner/GasPlants`. 4. Play `L_EndlessRun`. To go back: untick `bGasPlants` on the endless spawner, or delete that folder.
- **Check first when it runs:** clouds sit on the swing path; a cloud never blocks the view; hooks bite the Hangwell's ring; three see-through layers per cloud are cheap enough for 90 a second.
- **Known gap:** the arc swing carries you PAST whatever you hook, so you won't hang still from a Hangwell yet. It fills while the hook is in, and when you're close. Hanging still needs a change in the swing code, after Grey says how the swing feels.
- **Design:** game doc tab "Gas, herbs and field gear": both refills, herbs, five things made by hand in the field, and which plants go into camp crafting. **Waiting for Grey:** wounds (a new idea), yes or no.
- **Models:** `Art/Plants/Gas/` (`sighcap.py`, `hangwell.py`, `driftseed.py`, light versions `game_gas.py`: 5,760, 13,210 and 328 triangles). On the PC in `Art/Models/Plants` and `Art/Models/Game`.

## Overnight plan (31 Dec to 1 Jan; Grey asked for overnight work)
Tick each one off here. One at a time, photos first, judged outdoors, honest about failures. No PC screen control, nothing in `Content/`.
- [x] 1. Art bible: add the hog, okapi, agave, marigold road and Snapjaw
- [x] 2. Shards, the second enemy: `Art/Enemies/shards.py` (swift + knapped flint + rattlesnake; a 120-frame loop of 42 sawing at a rope). Waiting for Grey
- [x] 3. Tapir of the ash (walk; beckon: looks back to see who follows, then nods the way). Waiting for Grey
- [x] 4. Light game versions of the hog (24,000 triangles), okapi (19,000) and tapir (17,000): `Art/Creatures/Engine/game.py`. Skeleton, two moves each, one 2K picture set. Checked by importing the FBX back into Blender. NOT run in Unreal: `Scripts/import_animals.py` is written, not tested. Files on the PC in `Art/Models/Game/<name>`
- [x] 5a. Gas plants (Grey's message, evening of 31 Dec) and the Night-milk cactus
- [x] 5b. Light versions: agave (5,900 triangles, 3 kinds), Night-milk cactus (13,600 to 19,600), marigold (8,500 to 9,900, 3 kinds), Snapjaw (18,500, 2 bones, "Trap"), Shard (2,640, 3 bones, "Flap"). Made by `Art/light.py`, checked by importing them back into Blender. On the PC in `Art/Models/Game`. Import with `Scripts/import_plants_enemies.py`: written, NOT run in Unreal
- [x] 5c. **Rubberheart** (floor 3) and **Books-of-bark tree** (floor 5): `Art/Plants/Ground/`. Both move (knots beat, pages turn in wind). Waiting for Grey. Light versions: see 5d
- [x] 5d. Light versions of both trees: Rubberheart (47,300 triangles, shapes Beat1 to Beat3), Books-of-bark (41,300, shape Gust). Checked by importing them back into Blender. Import is in `Scripts/import_plants_enemies.py`: written, NOT run in Unreal
- [x] 5e. **Honeyguard fig** (floor 3): `Art/Plants/Ground/honeyguard.py`. Cage of roots packed with honey pots, wax doors, bees that fly. Waiting for Grey. No light version yet
- [x] 5f. **Snapjaw and Shards behaviour**: `GREnemies.h/.cpp`. Written, NOT compiled, NOT run. OFF by default: tick `bEnemies` on the endless spawner. They only see hooks, drop a hook, or jam one hand for up to 3 seconds. They never push or turn the player (sickness)
- [x] 5g. **Fault found before it bit:** all three import scripts changed a COPY of the material list, the same mistake that left the rocks grey on 28 Dec. Fixed in all three, not yet run
- [x] 5h. **Hook points people left behind**: mooring ring and bell on a beam (`Art/Props/hook_points.py`), and the **camp kettle** (`Art/Props/camp_kettle.py`). All move, all judged outdoors against photos. Waiting for Grey. The bell's timber does the job of the planned scaffold beam, so that one is dropped
- [x] 5i. `GRHookPoints.h/.cpp`: the ring or bell swings and sounds when a hook lands. Written, NOT compiled, NOT run
- [x] 5j. Light versions (`Art/light_props.py`): mooring ring (3,600 triangles + gold lichen), bell (6,200 + lichen), camp kettle (10,100 + 52 flame cards), Honeyguard fig (37,400 + 8,700 leaves + 134 bees). Checked by importing back into Blender. Import: `Scripts/import_props.py`, written, NOT run
- [x] 5k. **Drumbeetle** (floor 2, mount): `Art/Creatures/Drumbeetle/drumbeetle.py`. Goliath beetle + forest elephant, 6 m. Walks in a 48-frame loop and the drum skin jumps on every step. Waiting for Grey. No light version yet
- [x] 5l. Light Drumbeetle (`Art/light_drumbeetle.py`): 37,400 triangles + bristles, 20 bones, baked 48-frame walk, shape "Boom". Checked by importing back into Blender, mid-walk. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5m. **Knife-back armadillo** (floors 4 and 8): `Art/Creatures/KnifebackArmadillo/knifeback.py`. Trots (frames 1-48), snaps into a ball (49-64), rolls two turns (65-128). Waiting for Grey. No light version yet
- [x] 5n. Light Knife-back (`Art/light_knifeback.py`): 23,400 triangles, 29 bones, three moves (Walk, Curl, Roll). Checked by importing back into Blender. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5o. **Copal ant queen** (floors 4 and 6) and her hanging workers: `Art/Creatures/CopalAnt/copal_ant.py`. 48-frame walk, feelers and jaws move, the jars sway. Waiting for Grey. No light version yet. Clear resin is expensive in VR: the light version should fake it with a painted picture, not real see-through glass
- [x] 5p. Light Copal ant (`Art/light_copal.py`): queen 15,400 triangles, 21 bones, baked walk; hanging worker 5,300. The resin is a painted picture of what is inside plus a shiny coat, not real glass. Checked by importing back into Blender. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5q. **Strangling vanilla** (floor 3, "Vanilla noose" in the species list): `Art/Plants/Ground/vanilla.py`. Squeezes and lets go over 150 frames (shape "Squeeze"). Waiting for Grey. I modelled it as coils only, with no hanging loop, and used a different name in the art bible because a noose is a grim picture to put in a game. The species list is unchanged: Grey decides the name
- [x] 5r. Light Strangling vanilla (`Art/light_vanilla.py`): about 56,000 triangles, one 4096 picture set, "Squeeze" shape kept. Heavy for one plant: use one or two per area, not a forest. Checked by importing back into Blender. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5s. **Reading spider** (floors 3 and 5): `Art/Creatures/ReadingSpider/reading_spider.py`. Walks, taps the ground with its feelers, carries a cut leaf; burrow and laid leaves included. 48-frame loop. Waiting for Grey. The leaf pattern is invented: it does not copy any real reading or its signs
- [x] 5t. Light Reading spider (`Art/light_spider.py`): 14,000 triangles + 18,700 fur blades, 28 bones, 48-frame walk; burrow 1,600 + 700 silk threads; four single leaves the game can lay in any pattern. Checked by importing back into Blender. Known fault: up close the legs look smoother than the full model. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5u. **Drowned ahuehuete** (floor 4, hook point): `Art/Plants/Ground/ahuehuete.py`. 29 m tall, trunk 13.6 m wide just above the water and 8 m wide higher up, raft 22 m across, 8 burls with gold lichen, canoe for size. Bobs over 240 frames. Waiting for Grey. Drifting between visits is an idea, not coded
- [x] 5v. Light ahuehuete (`Art/light_ahuehuete.py`): tree about 52,000 triangles, five hyacinth rosettes of 900 to 1,600 each, canoe 900. `places.json` lists where the 78 rosettes go; nothing reads it yet. Checked by importing back into Blender. Known faults: faint dashes round the trunk at 5 m where two pictures meet; crown thinner than the full model; the simple collision shape needs checking in Unreal. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5w. **Cacao of the deep** (floor 4, food): `Art/Plants/Ground/cacao_deep.py`. Five braided root ropes from the rim to the water, 38 pods, sinkhole wall with moving water light. Sways over 240 frames. Waiting for Grey. Big pictures must be made one at a time (`main`, `pods`, `open`) or memory runs out. Eating a pod is an idea, not coded
**Overnight chat rule (Grey, 1 Jan): read `PC_TURNS.md` in the PC folder before every copy to the PC. If a run is STARTED and not DONE, hold the files in the cloud and try again later. Held now: nothing (all copied 1 Jan, 07:45 UTC).**
- [x] 5x. Light Cacao (`Art/light_cacao.py`): ropes 11,000 + leaves 11,600 triangles with both sways, pods 470 each (opened one 3,100), cave wall 17,600. Checked by importing back into Blender. The moving water light is not in the Unreal import yet. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5y. **Cenote blindray** (floor 4, danger): `Art/Creatures/CenoteBlindray/blindray.py`. Swims with two mixed shapes (WaveA, WaveB) and a red heartbeat, 50-frame loop with two beats. Waiting for Grey. Hunting by heartbeat is an idea, not coded
- [x] 5z. Light blindray (`Art/light_blindray.py`): 4,800 triangles, both waves kept, heart glow as a mask the game can drive ("HeartBeat"). Checked by importing back into Blender. Small dark nick beside one breathing hole. Import added to `Scripts/import_props.py`: written, NOT run
- [x] 5za. **Axolotl regent** (floor 4, healing): `Art/Creatures/AxolotlRegent/axolotl_regent.py`. Swims (WaveA, WaveB), gills change through three moods over 240 frames. Waiting for Grey. The mood as a real lake signal and the healing are ideas, not coded
- [x] 5zb. Light Axolotl regent: `Art/light_axolotl.py`, 35,508 triangles, WaveA/WaveB, "MoodColour". Checked by re-importing into Blender. Unreal import written, not run
- [x] 5zc. **Cenote bell-shrimp** (floor 4, guide): `Art/Creatures/BellShrimp/bell_shrimp.py`, light version `Art/light_bellshrimp.py` (19,456 triangles, WaveA/WaveB, thumb bone, EchoAt/EchoSide). Waiting for Grey. Finding the way out is an idea, not coded. Unreal import written, not run
- [x] 5zd. **Feather-gill serpentfish** (floor 4, a place to breathe): `Art/Creatures/FeatherGill/feather_gill.py`, light version `Art/light_feathergill.py` (38,946 triangles, WaveA/WaveB; air beads separate, 6,000 triangles). Waiting for Grey. Taking a breath from it is an idea, not coded. Unreal import written, not run
- [x] 5ze. **Jade parrotfish** (shallow sea, ambient): `Art/Creatures/JadeParrotfish/jade_parrotfish.py`, light version `Art/light_parrotfish.py` (17,118 triangles, WaveA/WaveB, plus a sand puff for particles). Waiting for Grey. Unreal import written, not run
- [x] 5zf. **Loomstalk** (plant, material for rope): `Art/Plants/Ground/loomstalk.py`. Snaps, waits, heals over 240 frames (Snap1 to Snap3, SwayA/B). Light version `Art/light_loomstalk.py`: clump 22,600, snapping stalk 9,890, silk 12,000, dried hank 6,932 triangles. Waiting for Grey. Gathering the silk and the healing are ideas, not coded. The light clump has no wind yet. Unreal import written, not run
- [x] 5zg. **Breath mangrove** (plant, healing): `Art/Plants/Ground/breath_mangrove.py`, 229 pods, BreathA/B and Burst over 240 frames. Light version `Art/light_mangrove.py`: tree 24,000, limbs 5,200, leaves 22,480, fronds about 650 each, pencil roots 84 each, places.json. Waiting for Grey. The extra dive time is an idea, not coded. The light fronds do not sway yet. Unreal import written, not run
- [x] 5zh. **Teacliff camellia** (plant, food, hook point): `Art/Plants/Ground/teacliff.py`. Shapes Finger1 to Finger5 and Sway over 240 frames, pickable shoots that grow back. Light version `Art/light_teacliff.py`: root 19,200, bush about 41,700 (leaves 26,200, flowers 10,300, limbs 5,200), rock 9,000, one shoot 30, places.json with the 21 shoots. Waiting for Grey. Picking, food and the hook are not coded. Unreal import written, not run; the gold lichen still needs its glowing material there
- [x] 5zi. **Candle anole** (land animal, light): `Art/Creatures/CandleAnole/candle_anole.py`, 11,300 separate scales. Shapes Fan, Bob, Cases, Breath; two of them take turns over 240 frames. Light version `Art/light_anole.py`, 16,500 triangles, flashes.json with both patterns. Waiting for Grey. It does not walk yet, and the lighting-up is not coded. Unreal import written, not run
- [x] 5zj. **Kava dreamer** (plant, healing, soft landing): `Art/Plants/Ground/kava_dreamer.py`, 300 frames: buds untwist, one flower is landed on at frame 130. Light version `Art/light_kava.py`: shrub about 23,000 triangles, each landing flower 1,400, stalk 900, bud 260, places.json. Waiting for Grey. The soft landing and the healing dust are not coded; the light leaves have no wind yet. Unreal import written, not run
- [x] 5zk. **Goliath swallowtail** (air, harmless): `Art/Creatures/GoliathSwallowtail/goliath_swallowtail.py`, 180 frames, one circle round a vine. Light version `Art/light_goliath.py`: about 18,400 triangles, 18 bones, action Fly, three materials, flight.json. Waiting for Grey. Circling the player and turning the ears are not coded. Unreal import written, not run
- [x] 5zl. **Thumb owl** (air, harmless): `Art/Creatures/ThumbOwl/thumb_owl.py`, 480 frames, comes apart and forms again on the other roof, then goes back. The Blender file is ten times life size. Light version `Art/light_owl.py`: about 11,900 triangles, true size, loose seed and feather for the effect, seeds.json. Waiting for Grey. The coming apart is not made in Unreal yet. Unreal import written, not run
- [x] 5zm. **Cloud-forest kite** (air, harmless): `Art/Creatures/CloudKite/cloud_kite.py`, 360 frames, one wide circle, pours rain at 150 to 214, then beats its wings. Light version `Art/light_kite.py`: about 22,500 triangles, 10 bones, action Soar, flight.json. Waiting for Grey. The flight path and the rain are not made in Unreal yet. Unreal import written, not run
- [x] 5zn. **Dragon-kite lizard** (air, harmless): `Art/Creatures/DragonKite/dragon_kite.py`, 360 frames, hangs on its own line and steers. Light version `Art/light_dragonkite.py`: about 14,600 triangles, 11 bones, action Hang, flight.json. Waiting for Grey. The line and the path are not made in Unreal yet. Unreal import written, not run
- [x] 5zo. **Swing-chain bat** (air, harmless, HOOK POINT): `Art/Creatures/SwingBat/swing_bat.py`, 216 frames, a chain of five swings and the lowest pumps with its wings. Light version `Art/light_swingbat.py`: one hanging bat, about 11,500 triangles, 4 bones, shape Open; SM_Hook_bloom is the glowing flower; chain.json says how to hang them on each other and how they swing. Waiting for Grey. The chain itself is not made in Unreal yet. Unreal import written, not run
- [x] 5zp. **Steelpan beetle** (air, harmless, sound): `Art/Creatures/SteelpanBeetle/steelpan_beetle.py`, 240 frames, rain plays a short tune on its back. Light version `Art/light_steelpan.py`: about 9,400 triangles, 13 bones, actions Sit and Fly, notes.json (where the bumps are and which note each plays). Waiting for Grey. No sounds made yet, and rain and notes are not made in Unreal. Unreal import written, not run
- [x] 5zq. **Shadow-eating colugo** (air, harmless): `Art/Creatures/ShadowColugo/shadow_colugo.py`, 300 frames, one hides on the trunk with its young, another glides in, lands and fades into the bark. Light version `Art/light_colugo.py`: about 9,100 triangles, 2 bones, actions Glide and Cling, shapes Hug_wide and Hug_thin, a Copy slider in the material, landing.json. Waiting for Grey. Landing is not made in Unreal yet. Unreal import written, not run
- [ ] 5zr. PAUSED by Grey on 2 Jan (no more species today). Snowlung lotus part done: `Art/Plants/Frost/snowlung_lotus.py`, main picture and .blend made; still to do: four close pictures, check the new wool on the light and Quest versions (`Art/light_snowlung.py`), art bible, PC copy. Then: the Frost plants (asked for in `Docs/WORLD.md`): Snowlung lotus, Snowbell butterbur, Frostfire reed, Giant's candle. Light version and a Quest-size one of each
- **Blender files:** new ones open through a camera set to the picture's view. Older ones have no camera yet; see `take=False` in `outdoors.py`
- Known faults: a few grass blades poke through the kettle's flat stone and bark page. No reference photo was opened for the bell or the timber (the photo site was limiting me); the ring, plate rust and pot were built from photos
- [x] 6. Everything copied to the PC and checked against the repo and art bible, 02:20 on 1 Jan; summary sent

## 31 Dec: animals, ground plants and the first enemy, all WAITING FOR GREY except the hog. Not in Unreal
- **Porridge-pot hog** (walk, dig): "Looks good so far" (Grey).
- **Umbrella okapi** (walk, shelter): Grey said the first one "looks very artificial". Redone: folds, ribs and muscle edges carved into the skin, dirtier coat, thinner stripes, torn and chewed leaf ears. Waiting for a second look.
- **Obsidian agave** (floor 8) and **Marigold road** (floor 10; petals glow BLUE at night, because warm gold is kept for hook points): `Art/Plants/Ground/ground_plants.py`. Each plant grows from a number, so copies differ.
- **Snapjaw**, the first enemy: `Art/Enemies/snapjaw.py`. Waits half buried and looks like a rock, rises, gapes, snaps shut, shakes the hook (180 frames). Tells: crooked seam, one eye slit, no moss. Weak point: the pale hinge cords at the back.
- **Judge everything outdoors** (`Art/Creatures/Engine/outdoors.py`: sun, soil, fallen leaves, forest behind), not in a grey room.
- Not game ready: far too many points and hairs for VR, no image textures, no hit areas.
- Known faults: a dark fold opens at the hog's armpit while it digs; the Snapjaw's feet are plain.
- In `species_first.py` only the hog and okapi are checked. The jaguar, tapir, gorilla, coati, porcupine and oracle are failed or unchecked: do not use them.
- **Next:** Grey's verdicts, then lighter game versions of the ones she keeps, Shards (the second enemy), more ground plants, Tapir of the ash.

## 31 Dec: how every creature lives, and a young Halfsong. Models are NOT IN UNREAL YET
- **Every one of the 366 animals and dragons now has exact floors, food, a way of living together and a young version.** The lists are in `Art/Species/` (`eco.py` reads them). They show in the art bible and in the sheet tab "How they live".
- **Young Halfsong** (`Art/Creatures/Halfsong/young.py`): made from the finished adult by resizing every joint. Same joint names, so the adult's movement code works on him. Two animations: Idle and Run. **Waiting for Grey's yes.** His baby down is 42,000 ribbons and is for Blender only; Unreal needs a lighter version.
- **Where Halfsong can be hit** (`Art/Creatures/Halfsong/Halfsong_hit_areas.csv`, made by `hit_areas.py`): 53 capsules measured on the model. A PROPOSAL, not tried in Unreal.
- **Next for Halfsong:** the sound waves as an Unreal effect, the hit areas in Unreal, and his second form (needs Grey's idea).

## 28 Dec evening: the overgrown tower, the portal, the new endless look. ALL RUN IN UNREAL
- **Works, seen on film:** `L_Hub` (load-in area, 40 m portal, colossal tower lost in cloud) and `L_EndlessRun` (a COPY of `L_Endless` with the new sky; the original is unchanged).
- **Big fault found:** Unreal 5.8's importer had left every rock, cave, Halfsong, the Warden and the rays on the grey placeholder material. `Scripts/fix_materials.py` repairs it and writes `Saved/showcase/materials.txt`. **Run it after every model import.**
- **Also fixed:** grass hanging off rocks (it checked 45 cm out, but clumps are metres wide); green grass that was never saved (`make_grass_green.py`); cave shapes for hooks and feet (`fix_rock_shapes.py`).
- **New tools (console):** `gr.Auto 1` = the autopilot swings the route. `gr.Film Name Seconds` = films the real game. Or `FILM=("Run",45)` then exec `Scripts/film_it.py`.
- **To rebuild the hub:** exec `Scripts/showcase_5_overgrown.py`. The models come from `Art/Overgrown/` (the FBX files are on the PC only, too big for GitHub).
- **Half done:** the portal doesn't take you anywhere; Halfsong flies on the spot; the menu still opens the old `L_Endless` (change EndlessLevel in GRMenuGameMode.h when Grey says yes); arms are stiff while swinging.
- **Next:** Grey plays `L_EndlessRun` by hand and says what feels wrong. Then make the portal lead to floor 1.
- **Slip to remember:** saving a copy with save_map and then "save level" wrote over `L_Endless`. It was restored from the backup, exact match. Copy the FILE first, then open the copy.

## 26 Dec: fantasy creatures, second design. NOTHING IN UNREAL YET
- Grey liked the realistic finish but said the first four "still look like earth species". Rule from now on: **every creature and plant is a visible hybrid, and it does something to the player.**
- New designs, each with a sleeping and a waking state: Lantern pangolin (`Art/Creatures/LanternPangolin2/`), Gongpod tree, Ladderlight, Ashbride (`Art/Plants/*2/`).
- **Lantern pangolin: Grey is happy with it (26 Dec).** Waiting for a yes or no on Gongpod tree, Ladderlight and Ashbride.
- **Halfsong, floor 10 boss dragon: APPROVED by Grey (28 Dec). VR version made, NOT YET IN UNREAL.** He is in the game design doc and the art bible. 96,223 triangles, 255 joints, 4 materials, 9 animations. Mouth opens and shuts; roar, strike and half-song sounds included. The sound waves are in the Blender file only: Unreal needs its own effect for them (next step). Files on the PC in `Art/Models/Dragons/Halfsong_Unreal/`.
  **To bring him in:** open Unreal, then paste in the Python box: `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_halfsong.py").read())`. It only adds the folder `/Game/GrappleRunner/Halfsong`.
  Scripts: `halfsong.py` (sculpt), `game_mesh.py` (light version), `flight.py` (movement), `export_game.py`. **Needs from Grey:** the red dragon's artist and licence (his wings and back legs come from it).
- **Blender files:** on the PC in `Art/Models/` (not on GitHub, too big). They need Blender 5.3 or newer; Grey is updating from 3.6. Made by `Art/export_models.py`.
- **Art bible page:** `Art/make_art_bible.py`. Add each new model and its progress pictures.
- After a yes: light game versions (the sculpts are far too heavy), baked textures, skeleton and animation, then the Unreal import.

## 25 Dec: our own hip gear + the game design. NOT RUN IN UNREAL YET
- New hip gear in `Art/HipGear/` replaces the downloaded fan model. After the 23 Dec rebuild below, paste in the Python box:
  `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_hip_gear.py").read())`
  Then press Play and look down at your hips. To go back: untick "Use Own Gear" on the GrappleRig.
- Check in Play: does it sit on the hips or float; do ropes leave the nozzles; do the sheaths clear the legs when running.
- Creatures: Claude Sheet "Grapple Runner: every creature and plant" (432 species, 42 stray dragons, 19 elders, 56 thinking beings). Design only. For floors 1-10 pick a small set first; do not model them all.
- Design doc: Claude Doc "Grapple Runner: game design" (100-floor tower, story, co-op, powers). Decisions waiting on Grey are at the end of it.

## 24 Dec: new models and a cutscene. MADE IN BLENDER, NOT IN UNREAL YET
- Finished blade v3, the Warden (stone giant), the drift ray (flying animal), and the cutscene "First Leap" (`Docs/media/film/first_leap.mp4`).
- **To bring the models in (do the 23 Dec steps below first):** paste `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_new_models.py").read())` in the Python box. It only adds one folder, `Content/GrappleRunner/New24Dec`. The game keeps the old blade until Grey says yes to v3.
- **Waiting on Grey:** blade v3, yes or no? Is the Warden the right kind of enemy? The avatar in the film is a stand-in: who is the real hero?
- **Before 23 Dec step 3:** copy `Content/GrappleRunner` somewhere safe. It isn't on GitHub, and `run_all.py` saves over `Content/GrappleRunner/SolidRocks`.

## 23 Dec: the big fix pass. WRITTEN, NOT YET RUN IN UNREAL
**To try it (about 10 minutes, mostly waiting):**
1. Close every Unreal window.
2. Double-click `Tools/Rebuild.bat`. It compiles (1-5 min) and opens the project. If it says BUILD FAILED, tell Claude.
3. In the Python box at the bottom of the editor, paste: `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/run_all.py").read())` and press Enter. Leave it for 5 minutes or so: it imports the caves and stone, does the look pass, presses Play and takes screenshots.
4. Then press Play yourself. It does NOT save the level: Ctrl+S in L_Endless if you like it.

**What should be different, to check one by one:**
- Two gloved hands holding the blades, wrists nearly straight. Slash = LMB, cross-cut = RMB.
- Rock looks like stone (no TV static), moss on top, shade is grey-brown (not navy), grass is meadow green (not lime).
- Every third gap has a cave you can fly through (before, that gap was empty and too long to cross).
- Hold Space against a wall: you climb steadily instead of being thrown off.
- Fall early: the distance goes back to 0 and the route rebuilds.
- The gauge at your hip shows gas, distance, flow (x1 to x5), score and best. No text in the corner (`gr.Hud 1` brings it back).
- The Output Log no longer fills with "InverseFast ... non-invertible matrix".
- No freeze when a new island appears.
**How it was checked so far:** every game file passes a syntax check against the real UE 5.8 headers; the grip, swings, rock and caves were rendered in Blender with the game's own meshes and textures; the motion smoothing and the climb were simulated. None of that replaces step 4.

## Works
- Rule (Grey): only rocks that are solid all the way round, never open-backed scans or flat slabs.
- UE 5.8.4 project (VR / OpenXR template), level `L_FloatingIslands_2`, start menu `L_MainMenu`, Endless Runner mode, day/night match clock, 4 planets, pollen/spores (`GRAmbientLife`), haptic glove bridge (`GRHandFeel`, untested without gloves).
- `GrappleRig`: twin hooks, soft rope, swing, Kwang body with ODM gear, vines snap.
- Weapons (`GRArsenal`): 1 twin ODM blades (new, see below), 2 rifle with the animated arms pack (draw/fire/reload montages), 3 bolt-action sniper. Desktop hands reload; VR manual reload written for the headset.
- 8,709 plants swapped to Project Nature photoscans in four colour zones, 680 glowing at night.

## Half done
- **Blade v2 (28 Nov) is replaced by v3 (24 Dec):** `Art/Weapons/v3/`, waiting for Grey's yes.
- **Grass works (15 Nov, checked in the editor by Claude):** bake_grass.py gave L_FloatingIslands_2 532,493 clumps and L_Endless 24,259 (StyleHex grass, flowers, bushes, pebbles, foot height). To re-bake after moving islands: run `Scripts/bake_grass.py`, or put a file `Saved/bake_grass_on_start.flag` and reopen Unreal. `Scripts/gr_look.py` counts the grass and flies the camera to it. Next: check frame rate in VR with this much grass (raise GrassSpacing if needed); endless rocks/islands spawned during play are dressed at runtime (now that movable counts as ground) - check in Play.
- **Map rotation (5 maps, random, no repeats):** coded, needs the rebuild; only Floating Islands exists.
- **Endless run (14 Nov pm), built, needs a full play-test:** gas runs out, canisters to slice, gauge, closer rocks, caves, vault onto lower points, AI partner with CSV lines, start-up/menu flow, L_Endless. Check: the spawner says "active 1" in the log on L_Endless; canisters burst; vault feels right; partner keeps up; gauge readable.
- **VR loading splash** still to add (its header moved in 5.8).
- **Writer:** Naomi's film friend could replace the placeholder partner lines (brief in the portfolio doc).
- **Menu (`GRMenu`, 14 Nov):** SAO-style floating menu, dark mode with sage-green highlights. Tab/M/VR menu button. Opens and renders correctly; hover + click now use our own hit test (`FindUnder`): confirm it in Play, then in the headset with the right-hand ray. Remove the temporary read-out if any remains.
- **Characters:** Naomi wants semi-realistic anime (realistic shading on anime proportions), original characters. Options: a MetaHuman sculpted toward anime proportions with a custom groom, or a free stylised character from Fab. Not started; needs her pick.
- **Blades work** (built and tested 12 Nov): key 1, LMB/V slash, RMB/C cross-cut, F9 slow motion. Cutting works on plants. Still to check by hand: felling a tree (2-5 hacks on the trunk), the grip with `GripSlide` 4, and how it feels at full speed with a real mouse.
- **Rendering is now deferred + Lumen** (instanced stereo off). Check frame rate in the headset when it arrives; if it's under 90, drop Lumen to Lite / lower scalability.
- **Islands dressed** with free Megascans (cliffs under, rocks round, roots) plus 1,474 more photoscanned plants. Plant actors are now about 10,000: convert to instanced foliage for memory and VR frame time.
- **Disk space: C: has under 5 GB free.** Free some space before adding more assets (high-quality Megascans are 4K).
- Cutting in a packaged build needs "Allow CPU Access" on trees and props (works in the editor without it, with a warning). Ask Grey first. Grass, flowers and ferns no longer need it: they are cut short instead of sliced (23 Dec).
- The arms pack offsets read from the demo still need baking into the defaults (`gr.Arms` / `gr.Gun` for now).

## Decided
- **Art direction (14 Nov):** "anime realism": stylised shapes and colours, realistic lighting and materials. Menu inspired by SAO, dark mode, sage-green accent (no yellow).
- **Game objective (12 Nov, Claude Doc "Grapple Runner: game objective"):** keep the run alive as long as you can. Score = metres × flow multiplier (×1-×5, rises with hooks in a row without touching ground). Gas drains with reel/boost; slicing glowing gas pods refills it; trees take several hacks and felling one opens a route. One second-wind canister per run. Runs of 3-8 min, three missions at a time, a daily run with the same islands for everyone. No kill quotas.
- Graphics are a selling point: move from forward shading to deferred + Lumen Lite + Nanite for PC VR (RTX 4070 Ti). Waiting on Naomi's go-ahead; turn instanced stereo off first (5.8 bug).
- Free assets only for now (12 Nov). Shortlist: Claude Sheets "Grapple Runner asset shortlist".
- Art direction: living Pandora / Log Horizon (giant plants, ivy-covered ruins, colour zones, glowing at night), rendered as realistically as PC VR allows.
- First person is the main view; third person later with no advantage. Shots and cuts trace from the eyes/hands.
- Third-party models stay out of the public repo (`.gitignore` now lists every Fab pack folder).

## Next
1. Grey runs the four steps at the top and says what looks wrong. Claude reads `Saved/run_all/` (log + screenshots).
2. Tune the hold live if needed: `gr.Fist 74 92 60 0.55 0.9 25 180 0.9 30` (fingers, thumb, twist, elbows, lean) and `gr.Blades`.
3. If the shade or haze colour is off: GRDayNight > Day and Night > Looks (SkyLight, SkyTint, Bounce, FogColor for each time of day).
4. The one-per-run second-wind canister (in the objective, not built yet).
2. Convert plant actors to instanced foliage (memory, frame time).
3. Free disk space, then more free assets: scanned vines over the island edges, Goddess Temple / Dark Ruins pieces, Megaplants ginkgo and cherry for colour zones.

## Tried and dropped
- Slicing grass clumps as real geometry: slow, and impossible in a packaged game without changing the pack's files. They're mown short instead.
- Planting a whole island's grass in one frame: froze the game for up to half a second. Now a to-do list with a time limit per frame.
- One cliff photo wrapped at one size (rock material v2): the repeat showed as a grid. v3 mixes two sizes in soft patches.
- Physical Sky Atmosphere (renders black below the horizon here).
- Typing editor commands with select-all/backspace (unsafe); the Output Log box needs `exec(open("...py").read())`.
- Weapon orientation from "the thin end is the barrel" alone.
- A left hand playing the right-hand grasp animation: it stays open. Use the right hand mirrored.
- Hitting things with a ball swept out from the eyes: it can't reach plants (no collision) and doesn't know the blade's angle. Replaced by tracing the blade's own path (`GRCutter`).
