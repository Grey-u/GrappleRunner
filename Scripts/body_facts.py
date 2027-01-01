# body_facts.py - READ ONLY. Writes down the player's skeleton and how his hands hold his own sword in Epic's
# animations, so the game can copy that grip. Output: Saved/Tests/body_facts.json and two FBX copies in Saved/Tests/body.
import unreal, json, os
K = "/Game/ParagonKwang/Characters/Heroes/Kwang/"
out = {}
lib = unreal.AnimPoseExtensions
def t(x):
    l, q, s = x.translation, x.rotation, x.scale3d
    return [round(v, 4) for v in (l.x, l.y, l.z, q.x, q.y, q.z, q.w, s.x, s.y, s.z)]
opt = unreal.AnimPoseEvaluationOptions()
for name in ("Idle", "Jump_Apex", "Jog_Fwd", "Idle_TravelMode", "PrimaryAttack_A_Slow", "FrontEndPose", "Jump_TravelMode_Apex"):
    a = unreal.load_asset(K + "Animations/" + name)
    if not a: out[name] = None; continue
    p = lib.get_anim_pose_at_time(a, min(0.2, a.get_play_length() * .5), opt)
    bones = [str(b) for b in lib.get_bone_names(p)]
    out[name] = {"length": a.get_play_length(), "bones": {b: {"local": t(lib.get_bone_pose(p, b, unreal.AnimPoseSpaces.LOCAL)), "world": t(lib.get_bone_pose(p, b, unreal.AnimPoseSpaces.WORLD))} for b in bones}}
    if name == "Idle": out["ref"] = {b: t(lib.get_ref_bone_pose(p, b, unreal.AnimPoseSpaces.WORLD)) for b in bones}
m = unreal.load_asset(K + "Meshes/Kwang_GDC")
out["materials"] = [[str(s.material_slot_name), s.material_interface.get_path_name() if s.material_interface else None] for s in m.materials]
out["bounds"] = str(m.get_bounds())
os.makedirs(unreal.Paths.project_saved_dir() + "Tests/body", exist_ok=True)
with open(unreal.Paths.project_saved_dir() + "Tests/body_facts.json", "w") as f: json.dump(out, f)
def fbx(obj, file, exporter):
    k = unreal.AssetExportTask(); k.object = obj; k.filename = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "Tests/body/" + file
    k.automated = True; k.prompt = False; k.replace_identical = True; k.exporter = exporter
    e = unreal.FbxExportOption(); e.level_of_detail = False; e.collision = False; k.options = e
    print("FBX", file, unreal.Exporter.run_asset_export_task(k))
fbx(m, "kwang.fbx", unreal.SkeletalMeshExporterFBX())
for n in ("Idle", "Jump_Apex"): fbx(unreal.load_asset(K + "Animations/" + n), n + ".fbx", unreal.AnimSequenceExporterFBX())
print("BODY FACTS done")
