# NOW (updated 20 Dec 2026, evening)

Handover: Claude project docs `claude/grapple-runner-handover.md` + `claude/grapple-runner-design-bible.md`.

## This session (20 Dec)
- Realism pass done in scripts + code (see DEVLOG 20 Dec): real sky, green mixed-height grass, real plants, solid rocks only (0 paper pieces in the running game), caves v2 (5 shapes, lakes, waterfalls, vines, fork reward branch), gas gauge on the hip.
- To apply after pulling: close Unreal, run `Tools/Rebuild.bat`, then paste `Scripts/run_all.py`'s path in the Python box. It does NOT save the level: Ctrl+S in L_Endless if happy.
- Half done: arm stubs at the bottom of the view (test cameras now fixed to look at them); cave mouths a bit pipe-like; AC Odyssey colour / level design / UI / living-world research to fold into the design bible and build.
- Paper meshes: report in `Saved/paper_audit.txt`. Nothing moved or deleted yet: Grey to decide (quarantine option in `paper_audit.py`).

## Works
- Rule (Grey): only rocks that are solid all the way round, never open-backed scans or flat slabs.
- UE 5.8.4 project (VR / OpenXR template), level `L_FloatingIslands_2`, start menu `L_MainMenu`, Endless Runner mode, day/night match clock, 4 planets, pollen/spores (`GRAmbientLife`), haptic glove bridge (`GRHandFeel`, untested without gloves).
- `GrappleRig`: twin hooks, soft rope, swing, Kwang body with ODM gear, vines snap.
- Weapons (`GRArsenal`): 1 twin ODM blades (new, see below), 2 rifle with the animated arms pack (draw/fire/reload montages), 3 bolt-action sniper. Desktop hands reload; VR manual reload written for the headset.
- 8,709 plants swapped to Project Nature photoscans in four colour zones, 680 glowing at night.

## Half done
- **Real arms on the blades (5 Dec), written but NOT compiled or seen yet:** close Unreal, double-click `Tools/Rebuild.bat`, Play L_Endless with the blades (key 1). Check the fists close round the grips, knuckles on top, forearms running back to you, elbows down. Tune live with `gr.Fist` (fingers, thumb, twist, elbows) and `gr.Blades` (stance). If it fails to compile or the arms look wrong, set `bRealArmsOnBlades` off on GRArsenal to get the old hands back.
- **New blade model v2 (28 Nov):** `Art/Weapons/v2/SM_ODMSword.fbx` + renders, not imported; waiting for Grey's yes.
- **Grass works (15 Nov, checked in the editor by Claude):** bake_grass.py gave L_FloatingIslands_2 532,493 clumps and L_Endless 24,259 (StyleHex grass, flowers, bushes, pebbles, foot height). To re-bake after moving islands: run `Scripts/bake_grass.py`, or put a file `Saved/bake_grass_on_start.flag` and reopen Unreal. `Scripts/gr_look.py` counts the grass and flies the camera to it. Next: check frame rate in VR with this much grass (raise GrassSpacing if needed); endless rocks/islands spawned during play are dressed at runtime (now that movable counts as ground) - check in Play.
- **Anime world v2 (14 Nov late):** rebuild (`Tools/Rebuild.bat`), then run `Scripts/anime_world.py`, Play. Check the sky, the toon look, that grass is on the islands near you, and that no paper rocks are left (the log lists each PAPER mesh).
- **Anime world v1 (14 Nov night):** close Unreal, double-click `Tools/Rebuild.bat`, then paste `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_stylized.py").read())` and press Play. Check: log line "Stylized nature: N grass clumps..."; grass sways; birds face the way they fly (else set BirdYawOffset 90); frame rate OK (else raise GrassSpacing). Old photoscan plants may now clash with the anime grass: Grey to decide whether to remove them.
- **Genshin-style look, ready to run:** after the rebuild, paste in Unreal's Python box: `exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/genshin_look.py").read())` then press Play. Not tested yet.
- **Map rotation (5 maps, random, no repeats):** coded, needs the rebuild; only Floating Islands exists.
- **Keyboard fixes (14 Nov, late), synced to the PC but NOT compiled yet:** the rope always pulls you to the hook (half strength on an empty tank), reel gas cost halved, aim assist 13 degrees, fly within 2.2 m of a canister to collect it. To build: close Unreal, open GrappleRunner.uproject, click Yes to rebuild.
- **Endless run (14 Nov pm), built, needs a full play-test:** gas runs out, canisters to slice, gauge, closer rocks, caves, vault onto lower points, AI partner with CSV lines, start-up/menu flow, L_Endless. Check: the spawner says "active 1" in the log on L_Endless; canisters burst; vault feels right; partner keeps up; gauge readable.
- **VR loading splash** still to add (its header moved in 5.8).
- **Writer:** Naomi's film friend could replace the placeholder partner lines (brief in the portfolio doc).
- **Menu (`GRMenu`, 14 Nov):** SAO-style floating menu, dark mode with sage-green highlights. Tab/M/VR menu button. Opens and renders correctly; hover + click now use our own hit test (`FindUnder`): confirm it in Play, then in the headset with the right-hand ray. Remove the temporary read-out if any remains.
- **Characters:** Naomi wants semi-realistic anime (realistic shading on anime proportions), original characters. Options: a MetaHuman sculpted toward anime proportions with a custom groom, or a free stylised character from Fab. Not started; needs her pick.
- **Blades work** (built and tested 12 Nov): key 1, LMB/V slash, RMB/C cross-cut, F9 slow motion. Cutting works on plants. Still to check by hand: felling a tree (2-5 hacks on the trunk), the grip with `GripSlide` 4, and how it feels at full speed with a real mouse.
- **Rendering is now deferred + Lumen** (instanced stereo off). Check frame rate in the headset when it arrives; if it's under 90, drop Lumen to Lite / lower scalability.
- **Islands dressed** with free Megascans (cliffs under, rocks round, roots) plus 1,474 more photoscanned plants. Plant actors are now about 10,000: convert to instanced foliage for memory and VR frame time.
- **Disk space: C: has under 5 GB free.** Free some space before adding more assets (high-quality Megascans are 4K).
- Cutting in a packaged build needs "Allow CPU Access" on each cuttable mesh (works in the editor without it, with a warning). Ask Naomi first.
- The arms pack offsets read from the demo still need baking into the defaults (`gr.Arms` / `gr.Gun` for now).
- **Bug:** "InverseFast non-invertible matrix" logged every frame since the 10 Nov vines work.

## Decided
- **Art direction (14 Nov):** "anime realism": stylised shapes and colours, realistic lighting and materials. Menu inspired by SAO, dark mode, sage-green accent (no yellow).
- **Game objective (12 Nov, Claude Doc "Grapple Runner: game objective"):** keep the run alive as long as you can. Score = metres × flow multiplier (×1-×5, rises with hooks in a row without touching ground). Gas drains with reel/boost; slicing glowing gas pods refills it; trees take several hacks and felling one opens a route. One second-wind canister per run. Runs of 3-8 min, three missions at a time, a daily run with the same islands for everyone. No kill quotas.
- Graphics are a selling point: move from forward shading to deferred + Lumen Lite + Nanite for PC VR (RTX 4070 Ti). Waiting on Naomi's go-ahead; turn instanced stereo off first (5.8 bug).
- Free assets only for now (12 Nov). Shortlist: Claude Sheets "Grapple Runner asset shortlist".
- Art direction: living Pandora / Log Horizon (giant plants, ivy-covered ruins, colour zones, glowing at night), rendered as realistically as PC VR allows.
- First person is the main view; third person later with no advantage. Shots and cuts trace from the eyes/hands.
- Third-party models stay out of the public repo (`.gitignore` now lists every Fab pack folder).

## Next
1. Objective, step 1: gas gauge on the hip, gas drain, glowing gas pods to slice, flow multiplier on the wrist.
2. Convert plant actors to instanced foliage (memory, frame time).
3. Free disk space, then more free assets: scanned vines over the island edges, Goddess Temple / Dark Ruins pieces, Megaplants ginkgo and cherry for colour zones.
4. Fix the InverseFast error.

## Tried and dropped
- Physical Sky Atmosphere (renders black below the horizon here).
- Typing editor commands with select-all/backspace (unsafe); the Output Log box needs `exec(open("...py").read())`.
- Weapon orientation from "the thin end is the barrel" alone.
- A left hand playing the right-hand grasp animation: it stays open. Use the right hand mirrored.
- Hitting things with a ball swept out from the eyes: it can't reach plants (no collision) and doesn't know the blade's angle. Replaced by tracing the blade's own path (`GRCutter`).
