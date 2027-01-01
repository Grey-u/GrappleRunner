# Grapple Runner in the headset's browser

**Play it:** https://grey-u.github.io/GrappleRunner/ (open it in the Browser app on a Quest, then press Enter VR)

A small version of the endless runner that needs no PC and nothing installed. It is for trying the swing anywhere. It is NOT the Unreal game: the rope rules are copied from `GrappleRig.cpp`, but the pictures are simpler so a Quest 2 can keep up.

- `src/` the game. Start with `main.js`; every file begins with notes on how to read it. `rig.js` holds the rope numbers.
- `prepare/` makes the models light and paints sunlight into the rocks (`bake.py`, `paint.py`), gets the trees, grass and blades ready (`grow.py`) and paints the sky (`clouds.py`, `deck.py`, `grade.py`).
- `test.mjs`, `auto.mjs`, `vr.mjs`... open the page with a pretend headset. `auto.mjs` lets the computer play a route to prove it can be crossed.
- `ship.sh` builds it and puts it online (branch `gh-pages`).

Everything in it is our own: rocks, caves, trees, grass, blades, sky and sounds. No packs. Made with three.js and three-mesh-bvh (both MIT licence).
The scripts use the folder names of the cloud computer they were made on (`/home/claude/web`); change those to run them somewhere else.
