# =====================================================================================
#  import_sunlance.py  -  brings the Sunlance (Aeloria's light-caster) into Unreal (1 Jan 2027)
# =====================================================================================
#  Run by Tools/0k_Sunlance.bat, without opening the editor. It makes, in /Game/GrappleRunner/Weapons/Sunlance:
#    SM_Sunlance, SM_Sunlance_Jaw   the weapon and its moving parts
#    M_Sunlance  white ceramic, graphite, rubber and solar ink. "Charge" makes the solar cells' edges glow
#    M_SunLight  the spine of light. It brightens with "Charge" and light runs along it
#    M_SunCore   the bright middle of an orb
#    M_SunHalo   the soft glow round it: brightest in the middle, nothing at the edge
#  What happened is written to Saved/Tests/sunlance.txt
# =====================================================================================
import unreal, os, traceback
P = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); SRC = P + "Art/Models/Game/Sunlance/"; D = "/Game/GrappleRunner/Weapons/Sunlance"; out = open(P + "Saved/Tests/sunlance.txt", "w")
def say(*a): out.write(" ".join(str(x) for x in a) + "\n"); out.flush()
eal, mel, tools = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.AssetToolsHelpers.get_asset_tools(); MP, ST = unreal.MaterialProperty, unreal.MaterialSamplerType
def bring(path, name, options=None):
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = path, D, name; t.automated = t.replace_existing = t.save = True
    if options: t.options = options
    tools.import_asset_tasks([t]); return unreal.load_asset(D + "/" + name)
class Mat:
    """A tiny helper for building a material: m.n(kind, settings) adds a node, m.link joins two."""
    def __init__(s, name, **kw):
        path = D + "/" + name; s.m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, D, unreal.Material, unreal.MaterialFactoryNew()); mel.delete_all_material_expressions(s.m); s.y = 0
        for k, v in kw.items(): s.m.set_editor_property(k, v)
    def n(s, kind, **kw):
        e = mel.create_material_expression(s.m, getattr(unreal, "MaterialExpression" + kind), -600, s.y); s.y += 160
        for k, v in kw.items(): e.set_editor_property(k, v)
        return e
    def op(s, kind, a, b=None, ao="", bo="", **kw):
        e = s.n(kind, **kw); two = b is not None; mel.connect_material_expressions(a, ao, e, "A" if two else ""); 
        if two: mel.connect_material_expressions(b, bo, e, "B")
        return e
    def num(s, v): return s.n("Constant", r=v)
    def col(s, name, c): return s.n("VectorParameter", parameter_name=name, default_value=unreal.LinearColor(*c, 1))
    def dial(s, name, v): return s.n("ScalarParameter", parameter_name=name, default_value=v)
    def to(s, e, prop, o=""): assert mel.connect_material_property(e, o, prop), prop
    def done(s): mel.recompile_material(s.m); eal.save_loaded_asset(s.m); return s.m
try:
    # ---- pictures
    tex = {}
    for k in ("Colour", "ORM", "Normal", "Glow"):
        t = tex[k] = bring(SRC + "T_Sunlance_%s.png" % k, "T_Sunlance_" + k); t.set_editor_property("srgb", k == "Colour"); C = unreal.TextureCompressionSettings
        t.set_editor_property("compression_settings", {"Colour": C.TC_DEFAULT, "Normal": C.TC_NORMALMAP}.get(k, C.TC_MASKS)); t.set_editor_property("lod_group", unreal.TextureGroup.TEXTUREGROUP_WEAPON); eal.save_loaded_asset(t)
    # ---- everything solid
    m = Mat("M_Sunlance"); S_ = {k: m.n("TextureSample", texture=tex[k], sampler_type={"Colour": ST.SAMPLERTYPE_COLOR, "Normal": ST.SAMPLERTYPE_NORMAL}.get(k, ST.SAMPLERTYPE_MASKS)) for k in tex}
    m.to(S_["Colour"], MP.MP_BASE_COLOR, "RGB"); m.to(S_["Normal"], MP.MP_NORMAL, "RGB"); m.to(S_["ORM"], MP.MP_AMBIENT_OCCLUSION, "R"); m.to(S_["ORM"], MP.MP_ROUGHNESS, "G"); m.to(S_["ORM"], MP.MP_METALLIC, "B")
    g = m.op("Multiply", S_["Glow"], m.op("Multiply", m.dial("Charge", 1.), m.dial("InkGlow", 1.4)), "R"); m.to(m.op("Multiply", m.col("Light", (.02, .30, 1.)), g), MP.MP_EMISSIVE_COLOR); m.done()
    # ---- the light inside: brighter waves run through it, from back to front
    m = Mat("M_SunLight", shading_model=unreal.MaterialShadingModel.MSM_UNLIT); w = m.n("WorldPosition"); lp = m.n("TransformPosition", transform_source_type=unreal.MaterialPositionTransformSource.TRANSFORMPOSSOURCE_WORLD, transform_type=unreal.MaterialPositionTransformSource.TRANSFORMPOSSOURCE_LOCAL); mel.connect_material_expressions(w, "", lp, "")
    x = m.n("ComponentMask", r=True, g=False, b=False, a=False); mel.connect_material_expressions(lp, "", x, ""); run = m.op("Subtract", m.op("Multiply", x, m.num(.07)), m.op("Multiply", m.n("Time"), m.num(.9))); wave = m.n("Sine", period=1.); mel.connect_material_expressions(run, "", wave, "")
    br = m.op("Add", m.op("Multiply", wave, m.num(.45)), m.num(.8)); m.to(m.op("Multiply", m.op("Multiply", m.col("Light", (.03, .28, 1.)), br), m.op("Multiply", m.dial("Charge", 1.), m.dial("Bright", 2.6))), MP.MP_EMISSIVE_COLOR); m.done()
    # ---- an orb: white-blue core, and a soft round glow
    m = Mat("M_SunCore", shading_model=unreal.MaterialShadingModel.MSM_UNLIT); m.to(m.op("Multiply", m.col("Light", (.35, .68, 1.)), m.num(14.)), MP.MP_EMISSIVE_COLOR); m.done()
    m = Mat("M_SunHalo", shading_model=unreal.MaterialShadingModel.MSM_UNLIT, blend_mode=unreal.BlendMode.BLEND_ADDITIVE); f = m.n("Fresnel", exponent=1., base_reflect_fraction=0.); inv = m.n("OneMinus"); mel.connect_material_expressions(f, "", inv, ""); pw = m.n("Power", const_exponent=3.2); mel.connect_material_expressions(inv, "", pw, "Base")
    m.to(m.op("Multiply", m.op("Multiply", m.col("Light", (.03, .24, 1.)), pw), m.num(5.)), MP.MP_EMISSIVE_COLOR); m.done(); say("MATERIALS ok")
    # ---- the models
    mats = {n: unreal.load_asset(D + "/" + n) for n in ("M_Sunlance", "M_SunLight")}
    MARKS = {"Muzzle": (.476, 0, .0983), "Sight": (.035, 0, .1910), "GripR": (0, 0, -.010), "GripL": (.235, 0, -.020), "Heart": (.230, 0, .100), "Jaw": (.420, 0, .0983)}
    for n in ("SM_Sunlance", "SM_Sunlance_Jaw"):
        ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH
        d = ui.static_mesh_import_data; d.set_editor_property("combine_meshes", True); d.set_editor_property("auto_generate_collision", False); d.set_editor_property("normal_import_method", unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
        sm = bring(SRC + n + ".fbx", n, ui); slots = [str(s.material_slot_name) for s in sm.get_editor_property("static_materials")]
        for i, s in enumerate(slots): sm.set_material(i, next((v for k, v in mats.items() if s.startswith(k)), mats["M_Sunlance"]))
        if n == "SM_Sunlance":
            for k, (x, y, z) in MARKS.items():                          # marker points. Unreal's Y runs the other way
                s = sm.find_socket(k)
                if not s: s = unreal.new_object(unreal.StaticMeshSocket, sm); s.set_editor_property("socket_name", k); sm.add_socket(s)
                s.set_editor_property("relative_location", unreal.Vector(x * 100, -y * 100, z * 100)); s.set_editor_property("relative_rotation", unreal.Rotator(0, 0, 0)); s.set_editor_property("relative_scale", unreal.Vector(1, 1, 1))
        try:                                                            # two lighter copies for when it's small on screen
            o = unreal.StaticMeshReductionOptions(); o.set_editor_property("reduction_settings", [unreal.StaticMeshReductionSettings(percent_triangles=p, screen_size=q) for p, q in ((1., 1.), (.4, .25), (.12, .08))]); unreal.EditorStaticMeshLibrary.set_lods(sm, o)
        except Exception as e: say("no lighter copies", e)
        eal.save_loaded_asset(sm); b = sm.get_bounds().box_extent; say(n, "size cm", round(b.x * 2, 1), round(b.y * 2, 1), round(b.z * 2, 1), "slots", slots, "triangles", sm.get_num_triangles(0))
except Exception: say("FAILED", traceback.format_exc())
say("DONE"); out.close()
