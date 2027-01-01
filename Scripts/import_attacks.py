# =====================================================================================
#  import_attacks.py  -  brings Halfsong's twelve attacks into Unreal (1 Jan 2027)
# =====================================================================================
#  Run by Tools/0l_Chase.bat, without opening the editor. The dragon himself is already in (/Game/GrappleRunner/Halfsong).
#  This only ADDS twelve movements to his Animations folder. What happened is written to Saved/Tests/attacks.txt
# =====================================================================================
import unreal, traceback
P = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); D = "/Game/GrappleRunner/Halfsong"; out = open(P + "Saved/Tests/attacks.txt", "w")
def say(*a): out.write(" ".join(str(x) for x in a) + "\n"); out.flush()
NAMES = ["SideBite", "RisingBite", "DropBite", "ClawRake", "ClawSlam", "HornScythe", "TailWhip", "BellHammer", "WingSlash", "RoarBlast", "CoilTrap", "CorkDrill"]
try:
    mesh = unreal.load_asset(D + "/SK_Halfsong"); tools = unreal.AssetToolsHelpers.get_asset_tools()
    for m in mesh.get_editor_property("materials"): say("MATERIAL", m.get_editor_property("material_slot_name"), m.get_editor_property("material_interface").get_name() if m.get_editor_property("material_interface") else None)
    for n in NAMES:
        ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_animations, ui.import_materials, ui.import_textures = False, True, False, False      # only the movement
        ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_ANIMATION; ui.skeleton = mesh.get_editor_property("skeleton")
        t = unreal.AssetImportTask(); t.filename = P + "Art/Models/Dragons/Halfsong_Unreal/A_Halfsong_%s.fbx" % n; t.destination_path, t.destination_name = D + "/Animations", "A_Halfsong_" + n
        t.automated = t.replace_existing = t.save = True; t.options = ui; tools.import_asset_tasks([t]); a = unreal.load_asset(D + "/Animations/A_Halfsong_" + n)
        say(n, "MISSING" if not a else "%.3f seconds" % a.get_play_length(), a.get_class().get_name() if a else "")
    say("DONE")
except Exception: say(traceback.format_exc())
out.close()
