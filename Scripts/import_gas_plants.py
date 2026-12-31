# =====================================================================================
#  import_gas_plants.py  -  brings the gas plants into Unreal (they replace the glowing orbs)
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_gas_plants.py").read())
# =====================================================================================
#  WHAT IT DOES
#   1. Sighcap and Hangwell: the model, its two shapes (morph targets) and four pictures each
#   2. Driftseed: a small model painted on its corners
#   3. Materials: a skin that blends full <-> empty with one number called "Full", one for the
#      small painted parts, and the soft orange cloud
#  IT ONLY ADDS. Everything lands in /Game/GrappleRunner/GasPlants. To undo it, delete that folder:
#  the game then goes back to the old canisters by itself.
#  NEEDS: the C++ built first (Tools/Rebuild.bat), and Art/Models/Game/{Sighcap,Hangwell,Driftseed} on this PC.
#  STATUS: written on 31 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal, os

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC, DST = PROJ + "Art/Models/Game/", "/Game/GrappleRunner/GasPlants"
eal, mel, tools = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.AssetToolsHelpers.get_asset_tools()
S, P = unreal.MaterialSamplerType, unreal.MaterialProperty
def log(m): unreal.log("GASPLANTS: " + m)

def bring(path, folder, name, options=None):
    """Import one file. If the file is missing it says so and carries on."""
    if not os.path.exists(path): unreal.log_warning("GASPLANTS: missing " + path); return None
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = path, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t]); return unreal.load_asset(folder + "/" + name)

def picture(path, folder, name, bump):
    tex = bring(path, folder, name)
    if tex and bump:
        tex.set_editor_property("srgb", False); tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP); tex.set_editor_property("flip_green_channel", True)   # Blender and Unreal disagree about up
        eal.save_loaded_asset(tex)
    return tex

def fresh(folder, name):
    """An empty material, ready to be wired up (an old one of the same name is emptied and reused)."""
    path = folder + "/" + name; m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, folder, unreal.Material, unreal.MaterialFactoryNew()); mel.delete_all_material_expressions(m); return m
def node(m, kind, x, y, **kw):
    n = mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + kind), x, y); [n.set_editor_property(k, v) for k, v in kw.items()]; return n
def wire(a, out, b, inp): mel.connect_material_expressions(a, out, b, inp)
def number(m, name, v, x, y): return node(m, "ScalarParameter", x, y, parameter_name=name, default_value=v)
def done(m): mel.recompile_material(m); eal.save_loaded_asset(m); return m

def skin(folder, name, empty):
    """Full paint and empty paint, blended by 'Full'. The gas glows orange where the full picture's alpha is white."""
    src = SRC + name + "/T_%s_" % name; tx = {k: picture(src + k + ".png", folder, "T_%s_%s" % (name, k), k.endswith("Normal")) for k in ("Full_Color", "Full_Normal", empty + "_Color", empty + "_Normal")}
    if not all(tx.values()): return None
    m = fresh(folder, "M_" + name); m.set_editor_property("used_with_skeletal_mesh", True); m.set_editor_property("used_with_morph_targets", True); full = number(m, "Full", 1., -900, 700)
    smp = lambda k, y: node(m, "TextureSample", -900, y, texture=tx[k], sampler_type=S.SAMPLERTYPE_NORMAL if k.endswith("Normal") else S.SAMPLERTYPE_COLOR)
    fc, ec, fn, en = smp("Full_Color", -400), smp(empty + "_Color", -150), smp("Full_Normal", 100), smp(empty + "_Normal", 350)
    for a, b, prop, y in ((ec, fc, P.MP_BASE_COLOR, -300), (en, fn, P.MP_NORMAL, 200)): l = node(m, "LinearInterpolate", -500, y); wire(a, "RGB", l, "A"); wire(b, "RGB", l, "B"); wire(full, "", l, "Alpha"); mel.connect_material_property(l, "", prop)
    orange = node(m, "VectorParameter", -700, 900, parameter_name="GasColour", default_value=unreal.LinearColor(1., .24, .012, 1)); st = number(m, "GlowStrength", 3., -700, 1100); g1, g2, g3 = node(m, "Multiply", -450, 850), node(m, "Multiply", -300, 850), node(m, "Multiply", -150, 850); wire(orange, "", g1, "A"); wire(fc, "A", g1, "B"); wire(g1, "", g2, "A"); wire(full, "", g2, "B"); wire(g2, "", g3, "A"); wire(st, "", g3, "B"); mel.connect_material_property(g3, "", P.MP_EMISSIVE_COLOR)
    ro = node(m, "LinearInterpolate", -300, 550); ro.set_editor_property("const_a", .85); ro.set_editor_property("const_b", .32); wire(full, "", ro, "Alpha"); mel.connect_material_property(ro, "", P.MP_ROUGHNESS); return done(m)

def painted(folder):
    """For the lips, lid, toes and seeds: colour comes from the paint on the model's own corners."""
    m = fresh(folder, "M_GasPlantParts"); m.set_editor_property("used_with_skeletal_mesh", True); m.set_editor_property("used_with_morph_targets", True); m.set_editor_property("two_sided", True); v = node(m, "VertexColor", -400, 0); mel.connect_material_property(v, "", P.MP_BASE_COLOR); mel.connect_material_property(number(m, "Roughness", .4, -400, 250), "", P.MP_ROUGHNESS); return done(m)

def cloud(folder):
    """Soft, see-through, unlit. Three things make it kind in VR: it fades near your eyes, fades where it meets rock, and never gets fully solid."""
    tex = picture(SRC + "T_GasPuff.png", folder, "T_GasPuff", False)
    if not tex: return None
    m = fresh(folder, "M_GasCloud"); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property("two_sided", True); t = node(m, "TextureSample", -900, 0, texture=tex, sampler_type=S.SAMPLERTYPE_COLOR); col = node(m, "VectorParameter", -900, -250, parameter_name="GasColour", default_value=unreal.LinearColor(1., .24, .012, 1)); br = number(m, "Brightness", 1.6, -900, -400); a, b = node(m, "Multiply", -600, -150), node(m, "Multiply", -400, -150); wire(col, "", a, "A"); wire(t, "RGB", a, "B"); wire(a, "", b, "A"); wire(br, "", b, "B"); mel.connect_material_property(b, "", P.MP_EMISSIVE_COLOR)
    fade, solid = number(m, "Fade", 1., -900, 250), number(m, "Thickness", .55, -900, 350); near = node(m, "CameraDepthFade", -900, 450); near.set_editor_property("fade_length_default", 150.); near.set_editor_property("fade_offset_default", 60.); soft = node(m, "DepthFade", -200, 200); soft.set_editor_property("fade_distance_default", 80.); x1, x2, x3 = node(m, "Multiply", -650, 200), node(m, "Multiply", -500, 200), node(m, "Multiply", -350, 200); wire(t, "A", x1, "A"); wire(fade, "", x1, "B"); wire(x1, "", x2, "A"); wire(solid, "", x2, "B"); wire(x2, "", x3, "A"); wire(near, "", x3, "B"); wire(x3, "", soft, "Opacity"); mel.connect_material_property(soft, "", P.MP_OPACITY); return done(m)

parts = painted(DST); cloud(DST)
for name, empty in (("Sighcap", "Slack"), ("Hangwell", "Dry")):
    D = DST + "/" + name; ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures, ui.create_physics_asset = True, True, False, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeletal_mesh_import_data.set_editor_property("import_morph_targets", True); ui.skeletal_mesh_import_data.set_editor_property("vertex_color_import_option", unreal.VertexColorImportOption.REPLACE)
    mesh = bring(SRC + name + "/SK_%s.fbx" % name, D, "SK_" + name, ui)
    if not isinstance(mesh, unreal.SkeletalMesh): unreal.log_warning("GASPLANTS: %s did not come in as a skeletal mesh" % name); continue
    sk = skin(D, name, empty); slots = mesh.get_editor_property("materials")
    # Unreal hands us a COPY of the list, so build new slots and set the whole list (changing the copy once left every rock grey)
    slots = [unreal.SkeletalMaterial(material_interface=parts if i or not sk else sk, material_slot_name=s.get_editor_property("material_slot_name")) for i, s in enumerate(slots)]
    mesh.set_editor_property("materials", slots); eal.save_loaded_asset(mesh); morphs = [str(q) for q in mesh.get_all_morph_target_names()] if hasattr(mesh, "get_all_morph_target_names") else "?"; log("%s in, %d material slots, shapes: %s" % (name, len(slots), morphs))
ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH; ui.static_mesh_import_data.set_editor_property("vertex_color_import_option", unreal.VertexColorImportOption.REPLACE); sm = bring(SRC + "Driftseed/SM_Driftseed.fbx", DST + "/Driftseed", "SM_Driftseed", ui)
if sm: sm.set_material(0, parts); eal.save_loaded_asset(sm); log("Driftseed in")
eal.save_directory(DST); log("finished: " + DST)
