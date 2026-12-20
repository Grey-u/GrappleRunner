# Skills for Claude in this repo

## What this folder is
These are instruction packs ("skills"). When Claude works in this repo, it can load one that matches the task. For example, it loads `blender-animation` when you ask it to retarget a mocap clip.

Each folder holds a `SKILL.md` file, which is the instructions. Some folders also hold a `scripts/` folder of Python helpers that run inside Blender.

The skills were picked from Nick Saraev's resource list (go.nicksaraev.com/resources). Only game, 3D and animation ones were kept.

## Where they came from (open-source; licences kept here)
| Source | Licence | Commit |
|---|---|---|
| github.com/gamedev-skills/awesome-gamedev-agent-skills | Apache 2.0 (`LICENSE-gamedev-skills-Apache2`, `NOTICE-gamedev-skills`) | 4a1a306 |
| github.com/EL4CTEO/blender-skills | MIT (`LICENSE-blender-skills-MIT`) | 164b01d |

## What's in here

**Unreal Engine 5**
- `unreal-cpp-gameplay`
- `unreal-blueprints`
- `unreal-enhanced-input`
- `unreal-niagara`
- `unreal-packaging`

**Game design (works with any engine)**
- `game-feel`
- `physics-tuning`: rope and swing tuning
- `camera-systems`
- `level-design`
- `procedural-gen`: endless chunks
- `game-visuals`
- `shader-programming`
- `audio-design`
- `game-ui-ux`
- `performance-optimization`: 90 fps in VR
- `create-game-assets`

**Blender: modelling and materials**
- `blender-core`: the base skill, and the one that holds `run_in_blender.py`
- `blender-scene-setup`
- `blender-sculpting`
- `blender-hardsurface-modeling`
- `blender-geometry-nodes`
- `blender-environment-kits`
- `blender-pbr-materials`
- `blender-texture-baking`
- `blender-retopology-uv`
- `blender-game-optimization`: LODs
- `blender-export-pipelines`: FBX to Unreal
- `blender-asset-qa`

**Animation and cutscenes**
- `blender-animation`: keyframes, NLA, Mixamo or BVH retargeting, root motion
- `blender-character-rigging`
- `blender-facial-shapekeys`
- `blender-camera-framing`
- `blender-lighting-lookdev`
- `blender-rendering`
- `blender-simulation`: water, cloth and smoke for cutscenes
- `blender-weather-fx`
- `blender-video-editing`
- `blender-pipeline-automation`

## Left out on purpose
- Unity, Godot, Roblox, web and Three.js skills: this game is Unreal.
- Stylized/NPR, hair, clothing and Gaussian splats: they don't serve the realism goal.
- Behaviour trees: enemies are on the "Later" list.

## Checked before adding
The bundled scripts were searched for network calls, file deletion and hidden code; none were found. The only program any of them starts is Blender itself, through `blender-core/scripts/run_in_blender.py`.
