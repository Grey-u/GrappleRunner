# body_export.py - READ ONLY for the project. Saves a copy of the player character as FBX in Saved/Tests/body, for posing outside Unreal.
import unreal, os
K = "/Game/ParagonKwang/Characters/Heroes/Kwang/"
os.makedirs(unreal.Paths.project_saved_dir() + "Tests/body", exist_ok=True)
def fbx(obj, file, exporter):
    k = unreal.AssetExportTask(); k.object = obj; k.filename = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "Tests/body/" + file
    k.automated = True; k.prompt = False; k.replace_identical = True; k.exporter = exporter
    e = unreal.FbxExportOption(); e.level_of_detail = False; e.collision = False; e.vertex_color = False; e.export_morph_targets = False; k.options = e
    print("FBX", file, unreal.Exporter.run_asset_export_task(k))
fbx(unreal.load_asset(K + "Meshes/Kwang_GDC"), "kwang.fbx", unreal.SkeletalMeshExporterFBX())
print("BODY EXPORT done")
