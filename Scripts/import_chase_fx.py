# =====================================================================================
#  import_chase_fx.py  -  Halfsong's breath, dust and sounds into Unreal (1 Jan 2027)
# =====================================================================================
#  Run by Tools/0a_Stalk_Film.bat, without opening the editor. Only ADDS things to /Game/GrappleRunner/Halfsong.
#  The cloud picture is the creature chat's T_GasPuff. What happened is written to Saved/Tests/chasefx.txt
# =====================================================================================
import unreal, traceback
PR = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); D = "/Game/GrappleRunner/Halfsong"; out = open(PR + "Saved/Tests/chasefx.txt", "w")
mel, eal, tools, P = unreal.MaterialEditingLibrary, unreal.EditorAssetLibrary, unreal.AssetToolsHelpers.get_asset_tools(), unreal.MaterialProperty
def say(*a): out.write(" ".join(str(x) for x in a) + "\n"); out.flush()
def bring(path, folder, name):
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = PR + path, folder, name; t.automated = t.replace_existing = t.save = True; tools.import_asset_tasks([t]); a = unreal.load_asset(folder + "/" + name); say(name, a.get_class().get_name() if a else "MISSING"); return a
try:
    for n in ("BreathOut", "BreathIn", "Stomp", "Land", "Wingbeat", "Rubble", "Snap"): bring("Art/Models/Dragons/Halfsong_Unreal/Sounds/S_Halfsong_%s.wav" % n, D + "/Sounds", "S_Halfsong_" + n)
    tex = bring("Art/Models/Game/T_GasPuff.png", D + "/Textures", "T_Halfsong_Puff")
    path = D + "/M_Halfsong_Puff"; m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset("M_Halfsong_Puff", D, unreal.Material, unreal.MaterialFactoryNew()); mel.delete_all_material_expressions(m)
    m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT); m.set_editor_property("two_sided", True)
    m.set_editor_property("translucency_lighting_mode", unreal.TranslucencyLightingMode.TLM_VOLUMETRIC_NON_DIRECTIONAL)      # the sun and sky light the mist, so it is never brighter than the world
    def node(kind, x, y, **kw):
        n = mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + kind), x, y); [n.set_editor_property(k, v) for k, v in kw.items()]; return n
    def wire(a, o, b, i): say("wire", o, i, mel.connect_material_expressions(a, o, b, i))
    t = node("TextureSample", -900, 0, texture=tex); tint = node("VectorParameter", -900, 300, parameter_name="Tint", default_value=unreal.LinearColor(.9, .92, .95, 1)); fade = node("ScalarParameter", -900, 500, parameter_name="Fade", default_value=.3)
    c = node("Multiply", -500, 50); wire(t, "RGB", c, "A"); wire(tint, "", c, "B"); mel.connect_material_property(c, "", P.MP_BASE_COLOR)
    a = node("Multiply", -500, 350); wire(t, "A", a, "A"); wire(fade, "", a, "B")
    soft = node("DepthFade", -250, 350, fade_distance_default=90.); wire(a, "", soft, "Opacity"); say("opacity", mel.connect_material_property(soft, "", P.MP_OPACITY))      # melts where it meets rock, no hard edge
    r = node("Constant", -250, 550, r=1.); mel.connect_material_property(r, "", P.MP_ROUGHNESS); mel.recompile_material(m); eal.save_loaded_asset(m); say("material saved")
    # his skin must be allowed on a body whose joints are moved by code: it already is, he is a skeletal mesh
    say("DONE")
except Exception: say(traceback.format_exc())
out.close()
