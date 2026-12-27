"""
export_game.py  -  packs Halfsong for Unreal
Writes: SK_Halfsong.fbx (the dragon and his skeleton), one FBX for each animation, and the texture pictures.
Run:  python3 export_game.py
"""
import bpy, os, shutil, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]; SRC, OUT = "/mnt/user-data/outputs/Halfsong_VR.blend", "/tmp/game/unreal/"; shutil.rmtree(OUT, ignore_errors=True); os.makedirs(OUT + "Textures")
bpy.ops.wm.open_mainfile(filepath=SRC); S = bpy.context.scene; rig, body = bpy.data.objects["Halfsong_skeleton"], bpy.data.objects["SK_Halfsong"]; acts = [a for a in bpy.data.actions if a.name.startswith("A_Halfsong")]; rig.name = "Armature"            # Unreal drops a joint named Armature, so the skeleton starts at Origin as it should
def go(path, objs, anim):
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in objs]; bpy.context.view_layer.objects.active = rig; bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, mesh_smooth_type="FACE", use_tspace=False, bake_anim=anim, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True, bake_anim_step=1, bake_anim_simplify_factor=0, axis_forward="-Z", axis_up="Y", apply_unit_scale=True, use_armature_deform_only=False, path_mode="STRIP"); print(os.path.basename(path), os.path.getsize(path) // 1000, "KB", flush=True)
rig.data.pose_position = "REST"; go(OUT + "SK_Halfsong.fbx", [rig, body], False); rig.data.pose_position = "POSE"
for a in acts:
    rig.animation_data.action = a
    if hasattr(rig.animation_data, "action_slot") and a.slots: rig.animation_data.action_slot = a.slots[0]
    f0, f1 = a.frame_range; S.frame_start, S.frame_end = int(f0), int(f1); go(OUT + a.name + ".fbx", [rig], True)
# his sounds: the roar, the strike, the half song, and the whole film track
import json, spine; I = json.load(open("/tmp/game/info.json")); os.makedirs(OUT + "Sounds"); r0, r1 = I["roar"]; call = [(r0 + 7, r1 + 6, .80, 58., 98., 2)]; hit = [(I["pre"] - 2, I["pre"] + 30, .62, 74., 128., 5)]
spine.sound(OUT + "Sounds/S_Halfsong_Roar.wav", r0, r1, 10 ** 6, calls=[(r0 + 3, r1 + 4, .8, 58., 98., 2)]); spine.sound(OUT + "Sounds/S_Halfsong_Strike.wav", 0, 30, 10 ** 6, calls=[(0, 32, .7, 74., 128., 5)]); spine.sound(OUT + "Sounds/S_Halfsong_HalfSong.wav", I["song"] - 6, I["song"] + 270, I["song"]); spine.sound("/tmp/game/song.wav", 1, I["end"], I["song"], calls=call + hit)
[shutil.copy("/tmp/game/tex/" + f, OUT + "Textures/" + f) for f in os.listdir("/tmp/game/tex")]
