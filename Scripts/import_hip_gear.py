# =====================================================================================
#  import_hip_gear.py  -  brings OUR OWN hip gear into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_hip_gear.py").read())
# =====================================================================================
#  WHAT IT DOES, in order
#   1. imports the model and its three pictures (colour, roughness/metal, bumps)
#   2. builds one material from the pictures, and a second, glowing one for the gas cells
#   3. makes three simpler copies (LODs) that Unreal swaps in when the gear is further away
#   4. checks that the two cable marker points came through, and says so in the Output Log
#  IT ONLY ADDS. Everything lands in one new folder, Content/GrappleRunner/HipGear.
#  The game uses it by itself on the next Play (after a rebuild). To go back: untick
#  "Use Own Gear" on the GrappleRig, or delete that one folder.
#  STATUS: written on 25 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC, DST = PROJ + "Art/HipGear/export/", "/Game/GrappleRunner/HipGear"
eal, mel = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
say = lambda m: unreal.log("HIP GEAR: " + m)

def bring(file, name, options=None):
    """Import one file into the new folder."""
    if not unreal.Paths.file_exists(SRC + file):
        raise RuntimeError("HIP GEAR: missing file " + SRC + file)
    t = unreal.AssetImportTask()
    t.filename, t.destination_path, t.destination_name = SRC + file, DST, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t])
    return unreal.load_asset(DST + "/" + name)

def material(name):
    m = unreal.load_asset(DST + "/" + name) if eal.does_asset_exist(DST + "/" + name) else tools.create_asset(name, DST, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m)
    return m

def sample(m, tex, y, kind):
    n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -500, y)
    n.set_editor_property("texture", tex); n.set_editor_property("sampler_type", kind)
    return n

T, S, P = unreal.TextureCompressionSettings, unreal.MaterialSamplerType, unreal.MaterialProperty

# 1. pictures. Only the colour one is a "real" colour; the others hold plain numbers.
colour = bring("T_GR_HipGear_Colour.png", "T_GR_HipGear_Colour")
orm = bring("T_GR_HipGear_ORM.png", "T_GR_HipGear_ORM"); orm.set_editor_property("srgb", False); orm.set_editor_property("compression_settings", T.TC_MASKS)
nrm = bring("T_GR_HipGear_Normal.png", "T_GR_HipGear_Normal"); nrm.set_editor_property("srgb", False); nrm.set_editor_property("compression_settings", T.TC_NORMALMAP)
for t in (orm, nrm): eal.save_loaded_asset(t)

# 2. materials
m = material("M_GR_HipGear")
mel.connect_material_property(sample(m, colour, 0, S.SAMPLERTYPE_COLOR), "RGB", P.MP_BASE_COLOR)
o = sample(m, orm, 300, S.SAMPLERTYPE_MASKS)
mel.connect_material_property(o, "R", P.MP_AMBIENT_OCCLUSION)     # red = shadow in the corners
mel.connect_material_property(o, "G", P.MP_ROUGHNESS)             # green = how rough
mel.connect_material_property(o, "B", P.MP_METALLIC)              # blue = how metallic
mel.connect_material_property(sample(m, nrm, 600, S.SAMPLERTYPE_NORMAL), "RGB", P.MP_NORMAL)
mel.recompile_material(m); eal.save_loaded_asset(m)

g = material("M_GR_GasCells")                                     # "Glow" can be driven by the gas level one day
c = mel.create_material_expression(g, unreal.MaterialExpressionVectorParameter, -500, 0); c.set_editor_property("parameter_name", "Color"); c.set_editor_property("default_value", unreal.LinearColor(.62, .95, .80, 1))
k = mel.create_material_expression(g, unreal.MaterialExpressionScalarParameter, -500, 200); k.set_editor_property("parameter_name", "Glow"); k.set_editor_property("default_value", 1.5)
x = mel.create_material_expression(g, unreal.MaterialExpressionMultiply, -250, 50)
mel.connect_material_expressions(c, "", x, "A"); mel.connect_material_expressions(k, "", x, "B"); mel.connect_material_property(x, "", P.MP_EMISSIVE_COLOR)
mel.recompile_material(g); eal.save_loaded_asset(g)

# 3. the model
ui = unreal.FbxImportUI()
ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False
ui.static_mesh_import_data.combine_meshes = True
ui.static_mesh_import_data.auto_generate_collision = False        # worn gear never blocks anything
ui.static_mesh_import_data.normal_import_method = unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS
mesh = bring("SM_GR_HipGear.fbx", "SM_GR_HipGear", ui)
for i, slot in enumerate(mesh.get_editor_property("static_materials")):
    mesh.set_material(i, g if "GasCells" in str(slot.get_editor_property("material_slot_name")) else m)
try:                                                              # 100% up close, then half, a fifth, a twentieth
    sub = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); opt = unreal.StaticMeshReductionOptions(); opt.set_editor_property("auto_compute_lod_screen_size", False)
    opt.set_editor_property("reduction_settings", [unreal.StaticMeshReductionSettings(percent_triangles=p, screen_size=s) for p, s in ((1, 1), (.5, .45), (.2, .18), (.05, .06))])
    say("detail levels made: %d" % sub.set_lods(mesh, opt))
except Exception as e:
    say("detail levels skipped (%s): add them by hand in the mesh editor, LOD Settings > Number of LODs = 4" % e)
eal.save_loaded_asset(mesh)

# 4. proof
b = mesh.get_bounds().box_extent
say("size %.0f x %.0f x %.0f cm (should be about 49 x 64 x 29)" % (b.x * 2, b.y * 2, b.z * 2))
say("cable markers: " + ", ".join(n for n in ("CableA", "CableB") if mesh.find_socket(n)) + " (should list both)")
say("DONE. Rebuild if you haven't, then press Play and look down at your hips.")
