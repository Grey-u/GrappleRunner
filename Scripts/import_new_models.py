# =====================================================================================
#  import_new_models.py  -  brings the 24 Dec models into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_new_models.py").read())
# =====================================================================================
#  WHAT IT DOES
#   1. the finished blade (v3)            -> /Game/GrappleRunner/New24Dec/Blade
#   2. the Warden, a stone giant          -> /Game/GrappleRunner/New24Dec/Warden   (with its "Wake" animation)
#   3. the drift ray, a flying animal     -> /Game/GrappleRunner/New24Dec/SkyRay   (with its "Flap" animation)
#  IT ONLY ADDS. Everything lands in one new folder. Your current blade is not touched, and the
#  game does not use the new models until you say so. To undo it all, delete that one folder.
#  STATUS: written on 24 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
ROOT = "/Game/GrappleRunner/New24Dec"
eal = unreal.EditorAssetLibrary
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()

def log(m):
    unreal.log("NEW MODELS: " + m)

def bring(file, folder, name, options=None):
    """Import one file. Returns False (and says so) if the file is missing."""
    path = PROJ + file
    if not unreal.Paths.file_exists(path):
        unreal.log_warning("NEW MODELS: missing " + path)
        return False
    t = unreal.AssetImportTask()
    t.filename, t.destination_path, t.destination_name = path, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options:
        t.options = options
    tools.import_asset_tasks([t])
    return True

def picture(file, folder, name, colour):
    """A picture. colour=False means it holds plain numbers (roughness, bumps), so no colour correction."""
    if not bring(file, folder, name):
        return None
    tex = unreal.load_asset(folder + "/" + name)
    if tex:
        tex.set_editor_property("srgb", colour)
        if "Normal" in name:
            tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP)
        elif not colour:
            tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        eal.save_loaded_asset(tex)
    return tex

def material(folder, name, moving):
    path = folder + "/" + name
    m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, folder, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m)
    m.set_editor_property("used_with_skeletal_mesh", moving)      # needed for anything with a skeleton
    return m

def sample(m, tex, y, kind):
    n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -500, y)
    n.set_editor_property("texture", tex)
    n.set_editor_property("sampler_type", kind)
    return n

def number(m, v, y, slot):
    n = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -300, y)
    n.set_editor_property("r", v)
    mel.connect_material_property(n, "", slot)

S, P = unreal.MaterialSamplerType, unreal.MaterialProperty

# ---------------------------------------------------------------- 1. the blade
def blade():
    d = ROOT + "/Blade"
    ui = unreal.FbxImportUI()
    ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False
    ui.static_mesh_import_data.combine_meshes = True
    ui.static_mesh_import_data.auto_generate_collision = False     # a held blade never blocks
    if not bring("Art/Weapons/v3/SM_ODMSword.fbx", d, "SM_ODMSword_V3", ui):
        return
    col = picture("Art/Weapons/v3/T_ODMSword_Colour.png", d, "T_ODMSword_Colour", True)
    orm = picture("Art/Weapons/v3/T_ODMSword_ORM.png", d, "T_ODMSword_ORM", False)
    nrm = picture("Art/Weapons/v3/T_ODMSword_Normal.png", d, "T_ODMSword_Normal", False)
    m = material(d, "M_GR_ODMSwordV3", False)
    if col: mel.connect_material_property(sample(m, col, 0, S.SAMPLERTYPE_COLOR), "RGB", P.MP_BASE_COLOR)
    if orm:
        o = sample(m, orm, 300, S.SAMPLERTYPE_MASKS)
        mel.connect_material_property(o, "G", P.MP_ROUGHNESS)      # green = how rough
        mel.connect_material_property(o, "B", P.MP_METALLIC)       # blue = how metallic
    if nrm: mel.connect_material_property(sample(m, nrm, 600, S.SAMPLERTYPE_NORMAL), "RGB", P.MP_NORMAL)
    mel.recompile_material(m); eal.save_loaded_asset(m)
    mesh = unreal.load_asset(d + "/SM_ODMSword_V3")
    if mesh:
        for i in range(len(mesh.get_editor_property("static_materials"))): mesh.set_material(i, m)
        eal.save_loaded_asset(mesh)
        log("blade in; marker points found: " + ", ".join(n for n in ("Tip", "Base", "Edge") if mesh.find_socket(n)))

# ---------------------------------------------------------------- 2 and 3. things with a skeleton
def creature(folder, name, rough, glow):
    d = ROOT + "/" + folder
    ui = unreal.FbxImportUI()
    ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures = True, True, True, False, False
    ui.create_physics_asset = False
    if not bring("Art/Export/%s.fbx" % name, d, name, ui):
        return
    skin = picture("Art/Export/%s_Colour.png" % name, d, name + "_Colour", True)
    m = material(d, "M_" + name, True)
    if skin: mel.connect_material_property(sample(m, skin, 0, S.SAMPLERTYPE_COLOR), "RGB", P.MP_BASE_COLOR)
    number(m, rough, 300, P.MP_ROUGHNESS); mel.recompile_material(m); eal.save_loaded_asset(m)
    second = material(d, "M_%s_%s" % (name, "Core" if glow else "Eye"), True)      # the red glow, or the dark wet eye
    c = mel.create_material_expression(second, unreal.MaterialExpressionConstant3Vector, -400, 0)
    c.set_editor_property("constant", unreal.LinearColor(9.0, 0.4, 0.1, 1) if glow else unreal.LinearColor(0.01, 0.01, 0.012, 1))
    mel.connect_material_property(c, "", P.MP_EMISSIVE_COLOR if glow else P.MP_BASE_COLOR)
    number(second, .5 if glow else .08, 300, P.MP_ROUGHNESS); mel.recompile_material(second); eal.save_loaded_asset(second)
    mesh = unreal.load_asset(d + "/" + name)
    if mesh and isinstance(mesh, unreal.SkeletalMesh):
        slots = mesh.get_editor_property("materials")
        for s in slots:
            n = str(s.get_editor_property("material_slot_name"))
            s.set_editor_property("material_interface", second if ("Core" in n or "Eye" in n) else m)
        mesh.set_editor_property("materials", slots); eal.save_loaded_asset(mesh)
    log("%s: %s" % (name, ", ".join(a.split("/")[-1].split(".")[0] for a in eal.list_assets(d))))

blade()
creature("Warden", "SK_GR_Warden", .9, True)
creature("SkyRay", "SK_GR_SkyRay", .55, False)
log("DONE - everything is in " + ROOT)
