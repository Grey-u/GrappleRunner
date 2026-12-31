# =====================================================================================
#  import_animals.py  -  brings the light game animals into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_animals.py").read())
# =====================================================================================
#  WHAT IT DOES, for every folder inside Art/Models/Game:
#   1. brings in the animal, its skeleton and its moves
#   2. builds two materials: Body, and Hair (cut out by its picture, seen from both sides)
#   3. makes three lighter copies (LODs) that Unreal swaps in when it is further away
#  IT ONLY ADDS. Everything lands in /Game/GrappleRunner/Animals/<name>. To undo it, delete that folder.
#  STATUS: written on 31 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal, os

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
ROOT = PROJ + "Art/Models/Game/"
eal, mel = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
S, P = unreal.MaterialSamplerType, unreal.MaterialProperty
def log(m): unreal.log("ANIMALS: " + m)

def bring(path, folder, name, options=None):
    """Import one file. If the file is missing it says so and carries on."""
    if not os.path.exists(path): unreal.log_warning("ANIMALS: missing " + path); return None
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = path, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t]); return unreal.load_asset(folder + "/" + name)

def picture(src, folder, name):
    tex = bring(src + name + ".png", folder, name)
    if tex:
        tex.set_editor_property("srgb", name.endswith(("_Color", "_Hair")))
        if name.endswith("_Normal"):
            tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
            tex.set_editor_property("flip_green_channel", True)      # Blender and Unreal disagree about which way is up in a bump picture
        if name.endswith("_Rough"): tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        eal.save_loaded_asset(tex)
    return tex

def material(folder, name, pics, hair):
    path = folder + "/" + name
    m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, folder, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m); m.set_editor_property("used_with_skeletal_mesh", True)
    def sample(tex, y, kind):
        n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -600, y); n.set_editor_property("texture", tex); n.set_editor_property("sampler_type", kind); return n
    if hair:
        m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); m.set_editor_property("two_sided", True); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE)
        if pics[0]: s = sample(pics[0], 0, S.SAMPLERTYPE_COLOR); mel.connect_material_property(s, "RGB", P.MP_BASE_COLOR); mel.connect_material_property(s, "A", P.MP_OPACITY_MASK); mel.connect_material_property(s, "RGB", P.MP_SUBSURFACE_COLOR)
        k = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -400, 600); k.set_editor_property("r", .6); mel.connect_material_property(k, "", P.MP_ROUGHNESS)
    else:
        for tex, y, kind, out, prop in ((pics[0], 0, S.SAMPLERTYPE_COLOR, "RGB", P.MP_BASE_COLOR), (pics[1], 300, S.SAMPLERTYPE_NORMAL, "RGB", P.MP_NORMAL), (pics[2], 600, S.SAMPLERTYPE_MASKS, "R", P.MP_ROUGHNESS)):
            if tex: mel.connect_material_property(sample(tex, y, kind), out, prop)
    mel.recompile_material(m); eal.save_loaded_asset(m); return m

def one(name):
    src, D = ROOT + name + "/", "/Game/GrappleRunner/Animals/" + name; ui = unreal.FbxImportUI()
    ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures = True, True, True, False, False; ui.create_physics_asset = True
    mesh = bring(src + "SK_%s.fbx" % name, D, "SK_" + name, ui)
    if not mesh or not isinstance(mesh, unreal.SkeletalMesh): log(name + " did not come in; skipping"); return
    body = material(D, "M_%s_Body" % name, [picture(src, D, "T_%s_%s" % (name, k)) for k in ("Color", "Normal", "Rough")], False)
    hair = material(D, "M_%s_Hair" % name, [picture(src, D, "T_%s_Hair" % name)], True) if os.path.exists(src + "T_%s_Hair.png" % name) else None
    slots = mesh.get_editor_property("materials")
    # Unreal hands us a COPY of the list, so build new slots and set the whole list (changing the copy once left every rock grey)
    slots = [unreal.SkeletalMaterial(material_interface=hair if hair and "Hair" in str(s.get_editor_property("material_slot_name")) else body, material_slot_name=s.get_editor_property("material_slot_name")) for s in slots]
    mesh.set_editor_property("materials", slots)
    try: unreal.SkeletalMeshEditorSubsystem.regenerate_lod(mesh, 4) if hasattr(unreal, "SkeletalMeshEditorSubsystem") else None
    except Exception as e: log("lighter copies not made for %s: %s" % (name, e))
    eal.save_directory(D); log(name + " is in " + D)

for n in sorted(os.listdir(ROOT)) if os.path.isdir(ROOT) else []: one(n)
log("finished")
