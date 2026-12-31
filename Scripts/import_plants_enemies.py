# =====================================================================================
#  import_plants_enemies.py  -  brings the light ground plants and the first two enemies into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_plants_enemies.py").read())
# =====================================================================================
#  WHAT IT DOES
#   Plants (still models): Obsidian agave x3, Night-milk cactus (open and shut), Marigold x3
#   Enemies (with bones and moves): Snapjaw ("Trap", 180 frames), Shard ("Flap", 12 frames, loops)
#   Trees: Rubberheart (floor 3, its knots beat) and Books-of-bark (floor 5, its pages turn). Trunk pictures plus leaf cards
#   Each gets one material from its pictures. The marigolds use the paint on their corners, and their
#   petals can glow blue: change "NightGlow" from 0 to 1 on M_Marigold.
#  IT ONLY ADDS. Plants land in /Game/GrappleRunner/Plants, enemies in /Game/GrappleRunner/Enemies.
#  NOT INCLUDED: the enemies' behaviour. These are models that move, not enemies that think.
#  STATUS: written on 31 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal, os

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC = PROJ + "Art/Models/Game/"
eal, mel, tools = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.AssetToolsHelpers.get_asset_tools()
S, P = unreal.MaterialSamplerType, unreal.MaterialProperty
def log(m): unreal.log("PLANTS+ENEMIES: " + m)

def bring(path, folder, name, options=None):
    """Import one file. If the file is missing it says so and carries on."""
    if not os.path.exists(path): unreal.log_warning("PLANTS+ENEMIES: missing " + path); return None
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = path, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t]); return unreal.load_asset(folder + "/" + name)

def fresh(folder, name):
    path = folder + "/" + name; m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, folder, unreal.Material, unreal.MaterialFactoryNew()); mel.delete_all_material_expressions(m); return m

def painted(src, folder, name, bones=False, leafy=False):
    """Colour, bumps and roughness from three pictures."""
    m = fresh(folder, "M_" + name); m.set_editor_property("used_with_skeletal_mesh", bones); m.set_editor_property("two_sided", leafy)
    for key, y, kind, out, prop in (("Color", 0, S.SAMPLERTYPE_COLOR, "RGB", P.MP_BASE_COLOR), ("Normal", 300, S.SAMPLERTYPE_NORMAL, "RGB", P.MP_NORMAL), ("Rough", 600, S.SAMPLERTYPE_MASKS, "R", P.MP_ROUGHNESS)):
        tex = bring(src + "T_%s_%s.png" % (name, key), folder, "T_%s_%s" % (name, key))
        if not tex: continue
        tex.set_editor_property("srgb", key == "Color")
        if key == "Normal": tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP); tex.set_editor_property("flip_green_channel", True)     # Blender and Unreal disagree about up
        if key == "Rough": tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
        eal.save_loaded_asset(tex); n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -500, y); n.set_editor_property("texture", tex); n.set_editor_property("sampler_type", kind); mel.connect_material_property(n, out, prop)
    mel.recompile_material(m); eal.save_loaded_asset(m); return m

def marigold(folder):
    """Colour from the corners. The petals' share of the glow is stored in the model's first UV (left to right)."""
    m = fresh(folder, "M_Marigold"); m.set_editor_property("two_sided", True); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); mk = lambda k, x, y: mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + k), x, y)
    v = mk("VertexColor", -500, 0); mel.connect_material_property(v, "", P.MP_BASE_COLOR); mel.connect_material_property(v, "", P.MP_SUBSURFACE_COLOR); r = mk("Constant", -500, 200); r.set_editor_property("r", .55); mel.connect_material_property(r, "", P.MP_ROUGHNESS)
    uv, g, blue, a, b = mk("TextureCoordinate", -900, 400), mk("ComponentMask", -700, 400), mk("VectorParameter", -900, 600), mk("Multiply", -500, 450), mk("Multiply", -300, 450); g.set_editor_property("r", True); g.set_editor_property("g", False); blue.set_editor_property("parameter_name", "GlowColour"); blue.set_editor_property("default_value", unreal.LinearColor(.02, .16, 1., 1)); n = mk("ScalarParameter", -700, 700); n.set_editor_property("parameter_name", "NightGlow"); n.set_editor_property("default_value", 0.)
    c = mel.connect_material_expressions; c(uv, "", g, ""); c(g, "", a, "A"); c(blue, "", a, "B"); c(a, "", b, "A"); c(n, "", b, "B"); mel.connect_material_property(b, "", P.MP_EMISSIVE_COLOR); mel.recompile_material(m); eal.save_loaded_asset(m); return m

def still(fbx, folder, name, mat):
    ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH; d = ui.static_mesh_import_data; d.set_editor_property("vertex_color_import_option", unreal.VertexColorImportOption.REPLACE); d.set_editor_property("combine_meshes", True); d.set_editor_property("auto_generate_collision", False)
    sm = bring(fbx, folder, name, ui)
    if not sm: return
    sm.set_material(0, mat)
    try:                                                                             # three lighter copies that Unreal swaps in further away
        o = unreal.StaticMeshReductionOptions(); o.set_editor_property("reduction_settings", [unreal.StaticMeshReductionSettings(percent_triangles=p, screen_size=s) for p, s in ((1., 1.), (.45, .35), (.18, .15), (.06, .06))]); unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).set_lods(sm, o)
    except Exception as e: log("lighter copies not made for %s: %s" % (name, e))
    eal.save_loaded_asset(sm); log(name + " in")

def moving(fbx, folder, name, mat):
    ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures, ui.create_physics_asset = True, True, True, False, False, True; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH; sk = bring(fbx, folder, name, ui)
    if not isinstance(sk, unreal.SkeletalMesh): log(name + " did not come in as a model with bones"); return
    dress(sk, {"": mat}); rename_move(folder, name); eal.save_loaded_asset(sk); log(name + " in")
    return sk

def dress(sk, by_name):
    """Put a material on each slot. The list Unreal hands us is a COPY, so build a new list and set the whole thing (this mistake once left every rock grey)."""
    new = []
    for s in sk.get_editor_property("materials"):
        slot = str(s.get_editor_property("material_slot_name")); new.append(unreal.SkeletalMaterial(material_interface=by_name.get(slot, by_name[""]), material_slot_name=slot))
    sk.set_editor_property("materials", new)
    log("slots now: " + ", ".join(str(s.get_editor_property("material_interface").get_name()) for s in sk.get_editor_property("materials")))     # read it back

def rename_move(folder, name):
    """The importer picks its own name for the animation. The C++ looks for <name>_Anim, so make sure that is what it's called."""
    for path in eal.list_assets(folder, recursive=False):
        a = unreal.load_asset(path)
        if isinstance(a, unreal.AnimSequence) and a.get_name() != name + "_Anim": eal.rename_asset(path.split(".")[0], folder + "/" + name + "_Anim"); log("animation renamed to %s_Anim" % name); return

def leaves(src, folder, name):
    """Leaf cards: a picture of a twig on a flat card. The picture's see-through part is cut away."""
    m = fresh(folder, "M_%s_Leaves" % name); m.set_editor_property("two_sided", True); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); m.set_editor_property("used_with_skeletal_mesh", True); m.set_editor_property("used_with_morph_targets", True)
    tex = bring(src + "T_%s_Leaves.png" % name, folder, "T_%s_Leaves" % name)
    if tex:
        n = mel.create_material_expression(m, unreal.MaterialExpressionTextureSample, -500, 0); n.set_editor_property("texture", tex)
        for out, prop in (("RGB", P.MP_BASE_COLOR), ("RGB", P.MP_SUBSURFACE_COLOR), ("A", P.MP_OPACITY_MASK)): mel.connect_material_property(n, out, prop)
    r = mel.create_material_expression(m, unreal.MaterialExpressionConstant, -500, 300); r.set_editor_property("r", .55); mel.connect_material_property(r, "", P.MP_ROUGHNESS); mel.recompile_material(m); eal.save_loaded_asset(m); return m

def tree(name):
    """A tree that moves by morph targets: Rubberheart's knots (Beat1 to Beat3), Books-of-bark's pages (Gust)."""
    src, folder = SRC + name + "/", PL + "/" + name; trunk, leaf = painted(src, folder, name, bones=True), leaves(src, folder, name); trunk.set_editor_property("used_with_morph_targets", True); mel.recompile_material(trunk); eal.save_loaded_asset(trunk)
    ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures, ui.create_physics_asset = True, True, False, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeletal_mesh_import_data.set_editor_property("import_morph_targets", True); sk = bring(src + "SK_%s.fbx" % name, folder, "SK_" + name, ui)
    if not isinstance(sk, unreal.SkeletalMesh): log(name + " did not come in"); return
    dress(sk, {"": trunk, "LeafCards": leaf}); eal.save_loaded_asset(sk); log(name + " in")

PL, EN = "/Game/GrappleRunner/Plants", "/Game/GrappleRunner/Enemies"
for n in ("A", "B", "C"): k = "Obsidian_agave_" + n; still(SRC + "Obsidian_agave/SM_%s.fbx" % k, PL + "/Obsidian_agave", "SM_" + k, painted(SRC + "Obsidian_agave/", PL + "/Obsidian_agave", k, leafy=True))
for n in ("Night", "Day"): k = "Night_milk_cactus_" + n; still(SRC + "Night_milk_cactus/SM_%s.fbx" % k, PL + "/Night_milk_cactus", "SM_" + k, painted(SRC + "Night_milk_cactus/", PL + "/Night_milk_cactus", k, leafy=True))
mg = marigold(PL + "/Marigold_road")
for n in ("A", "B", "C"): still(SRC + "Marigold_road/SM_Marigold_%s.fbx" % n, PL + "/Marigold_road", "SM_Marigold_" + n, mg)
moving(SRC + "Snapjaw/SK_Snapjaw.fbx", EN + "/Snapjaw", "SK_Snapjaw", painted(SRC + "Snapjaw/", EN + "/Snapjaw", "Snapjaw", bones=True))
moving(SRC + "Shards/SK_Shard.fbx", EN + "/Shards", "SK_Shard", painted(SRC + "Shards/", EN + "/Shards", "Shard", bones=True))
for n in ("Rubberheart", "Books_of_bark"): tree(n)
[eal.save_directory(d) for d in (PL, EN)]; log("finished")
