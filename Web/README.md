# Grapple Runner in the headset's browser

**Play it:** https://grey-u.github.io/GrappleRunner/ (open it in the Browser app on a Quest, then press Enter VR)

A small version of the endless runner that needs no PC and nothing installed. It is NOT the Unreal game: the rope rules are copied from `GrappleRig.cpp` and the dragon's from `GRChaser.cpp`, but the pictures are simpler so a Quest 2 can keep up.

## The game: `src/`
Start with `main.js`. Every file begins with notes on how to read it.
- `rig.js` your body and the ropes. `world.js` touching rock. `level.js` where the rocks go.
- `look.js` the six biomes: colours, air, sky. `skin.js` how rock, plants, grass, water and steel are drawn. `decor.js` which plant goes where, and branches that break.
- `beast.js` Halfsong's mind: the hunt, where he wants to be, the fight. The numbers to play with are in `HUNT` at the top, his strikes in `STRIKES`.
- `body.js` Halfsong's body: 131 joints worked out live for every picture (springs, FABRIK, two-bone IK). Nothing is a saved animation.
- `sound.js` wind, gear, and sounds that come from a place. `pix.js` loads pictures in the form the Quest reads fastest.

## Making the models light: `prepare/`
- Rock: `bake3.py` (sculpts ledges, blocks and cracks, gives every rock its own skin), then `paint3.py`, `slim.py`. `stone.py` makes the close-up layer of broken stone.
- Plants from the species bible: `bible.py`, then `impostor.py` (flat pictures of far trees). `biomes.py` makes columns, basalt, ice and the two hot plants.
- Blades and arms: `grow.py`, `arms.py`, `pack.py`.
- Halfsong: `halfsong/quest_mesh.py` (PC chat), then `halfsong/build.py` (our own wings and back legs, and the 131-joint skeleton) and `halfsong/skin.py`.
- `squash.py` packs pictures for the Quest (ASTC), `zip.py` zips the models. Run `zip.py` last.

## Checking it
- `auto.mjs` lets the computer play a route to prove it can be crossed. `hit.mjs` flies into rocks and trunks. **`clumsy.mjs` plays like a beginner and says what ends the run; `film.mjs` films what a player sees. Use these two before calling anything finished.** `attack.mjs` shows every strike in six pictures. `vr.mjs`, `ybutton.mjs`, `vrslash.mjs` use a pretend headset.
- `pics.sh`, `ipics.sh` (inside caves), take pictures; `dragon.mjs` films Halfsong by himself.
- `ship.sh` builds it and puts it online (branch `gh-pages`): `NOPAINT=1 ./ship.sh "what changed"`.

Everything in it is our own: rocks, caves, plants, dragon, blades, sky and sounds. No packs. The hand under the glove is from the W3C WebXR hand model (MIT). Made with three.js and three-mesh-bvh (both MIT).
The scripts use the folder names of the cloud computer they were made on (`/home/claude/web`); change those to run them somewhere else.
