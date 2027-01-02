# =====================================================================================
#  import_props.py  -  brings the mooring ring, the bell, the camp kettle and the Honeyguard fig into Unreal
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/import_props.py").read())
# =====================================================================================
#  WHAT IT DOES
#   Hook points: each comes as a Fixed and a Moving model with the same zero point (where it hangs from).
#     Make a Blueprint child of GRHookPoint, put them in "Fixed" and "Moving", and it swings by itself.
#   Kettle: one still model, plus its flames as see-through cards that glow without lighting the room.
#   Honeyguard fig: trunk + leaves, and the bees as one small model whose material makes them hover.
#   The gold lichen has its own glowing material, M_GoldLichen: gold always means "you can hook this".
#   Drumbeetle: bones, a walk, and the drum skin's "Boom" shape.
#  IT ONLY ADDS: /Game/GrappleRunner/Props, /Plants/Honeyguard_fig and /Animals/Drumbeetle.
#  STATUS: written on 31 Dec 2026, NOT yet run in Unreal.
# =====================================================================================
import unreal, os

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC = PROJ + "Art/Models/Game/"
eal, mel, tools = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.AssetToolsHelpers.get_asset_tools()
S, P = unreal.MaterialSamplerType, unreal.MaterialProperty
def log(m): unreal.log("PROPS: " + m)

def bring(path, folder, name, options=None):
    """Import one file. If the file is missing it says so and carries on."""
    if not os.path.exists(path): unreal.log_warning("PROPS: missing " + path); return None
    t = unreal.AssetImportTask(); t.filename, t.destination_path, t.destination_name = path, folder, name
    t.automated, t.replace_existing, t.save = True, True, True
    if options: t.options = options
    tools.import_asset_tasks([t]); return unreal.load_asset(folder + "/" + name)

def fresh(folder, name):
    path = folder + "/" + name; m = unreal.load_asset(path) if eal.does_asset_exist(path) else tools.create_asset(name, folder, unreal.Material, unreal.MaterialFactoryNew())
    mel.delete_all_material_expressions(m); return m

def node(m, kind, x, y, **props):
    """Make one material node and fill in its settings."""
    n = mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + kind), x, y)
    for k, v in props.items(): n.set_editor_property(k, v)
    return n
def finish(m): mel.recompile_material(m); eal.save_loaded_asset(m); return m
wire, out = mel.connect_material_expressions, mel.connect_material_property

def picture(m, src, folder, file, kind, y):
    """Import a picture with the right settings for its job and put it in the material."""
    tex = bring(src + "T_%s.png" % file, folder, "T_" + file)
    if not tex: return None
    tex.set_editor_property("srgb", kind == "Color")
    if kind == "Normal": tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_NORMALMAP); tex.set_editor_property("flip_green_channel", True)     # Blender and Unreal disagree about up
    if kind == "Mask": tex.set_editor_property("compression_settings", unreal.TextureCompressionSettings.TC_MASKS)
    eal.save_loaded_asset(tex); return node(m, "TextureSample", -700, y, texture=tex, sampler_type=dict(Color=S.SAMPLERTYPE_COLOR, Normal=S.SAMPLERTYPE_NORMAL, Mask=S.SAMPLERTYPE_MASKS)[kind])

def painted(src, folder, name, embers=False):
    """Three pictures. The Mask holds roughness (red), metal (green) and ember glow (blue)."""
    m = fresh(folder, "M_" + name); c, n, k = picture(m, src, folder, name + "_Color", "Color", 0), picture(m, src, folder, name + "_Normal", "Normal", 300), picture(m, src, folder, name + "_Mask", "Mask", 600)
    if c: out(c, "RGB", P.MP_BASE_COLOR)
    if n: out(n, "RGB", P.MP_NORMAL)
    if k:
        out(k, "R", P.MP_ROUGHNESS); out(k, "G", P.MP_METALLIC)
        if embers: hot, mul = node(m, "Constant3Vector", -700, 900, constant=unreal.LinearColor(4., .44, .06, 1)), node(m, "Multiply", -350, 800); wire(k, "B", mul, "A"); wire(hot, "", mul, "B"); out(mul, "", P.MP_EMISSIVE_COLOR)
    return finish(m)

def gold(folder):
    m = fresh(folder, "M_GoldLichen"); c, g, r = node(m, "Constant3Vector", -400, 0, constant=unreal.LinearColor(.62, .40, .10, 1)), node(m, "Constant3Vector", -400, 200, constant=unreal.LinearColor(.55, .34, .10, 1)), node(m, "Constant", -400, 400, r=.6)
    out(c, "", P.MP_BASE_COLOR); out(g, "", P.MP_EMISSIVE_COLOR); out(r, "", P.MP_ROUGHNESS); return finish(m)

def flame(src, folder):
    """Additive: adds light on top of what is behind it, so the flames never look like solid card. They sway more towards the tip."""
    m = fresh(folder, "M_Driftwood_flame"); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property("two_sided", True); t = picture(m, src, folder, "Driftwood_flame", "Color", 0)
    if t: a, b, s = node(m, "Multiply", -350, 0), node(m, "Multiply", -150, 0), node(m, "Constant", -350, 200, r=2.); wire(t, "RGB", a, "A"); wire(t, "A", a, "B"); wire(a, "", b, "A"); wire(s, "", b, "B"); out(b, "", P.MP_EMISSIVE_COLOR)
    sway(m, 3., unreal.LinearColor(1.6, 1.1, .8, 1), by_height=True); return finish(m)

def sway(m, speed, size, by_height):
    """Moves the points of a model with a sine wave. Each card or bee starts at its own time, read from its place in the picture (UV)."""
    t, uv, u, v = node(m, "Time", -1500, 1200), node(m, "TextureCoordinate", -1500, 1400), node(m, "ComponentMask", -1300, 1350, r=True, g=False), node(m, "ComponentMask", -1300, 1500, r=False, g=True); wire(uv, "", u, ""); wire(uv, "", v, "")
    sp, off, x, y, add1 = node(m, "Constant", -1300, 1100, r=speed), node(m, "Constant", -1300, 1650, r=6.283), node(m, "Multiply", -1100, 1150), node(m, "Multiply", -1100, 1350), node(m, "Add", -900, 1250); wire(t, "", x, "A"); wire(sp, "", x, "B"); wire(u, "", y, "A"); wire(off, "", y, "B"); wire(x, "", add1, "A"); wire(y, "", add1, "B")
    s, amp, mul = node(m, "Sine", -700, 1250, period=6.283), node(m, "Constant3Vector", -700, 1400, constant=size), node(m, "Multiply", -500, 1300); wire(add1, "", s, ""); wire(s, "", mul, "A"); wire(amp, "", mul, "B")
    if by_height: up, last = node(m, "OneMinus", -900, 1500), node(m, "Multiply", -300, 1350); wire(v, "", up, ""); wire(up, "", last, "A"); wire(mul, "", last, "B"); mul = last      # Unreal counts a picture from the top down, so the tip is 0
    out(mul, "", P.MP_WORLD_POSITION_OFFSET)

def leaves(src, folder, name):
    m = fresh(folder, "M_%s_Leaves" % name); m.set_editor_property("two_sided", True); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); t = picture(m, src, folder, name + "_Leaves", "Color", 0)
    if t: [out(t, o, p) for o, p in (("RGB", P.MP_BASE_COLOR), ("RGB", P.MP_SUBSURFACE_COLOR), ("A", P.MP_OPACITY_MASK))]
    out(node(m, "Constant", -400, 300, r=.5), "", P.MP_ROUGHNESS); return finish(m)

def bees(folder):
    m = fresh(folder, "M_Honeyguard_bees"); m.set_editor_property("two_sided", True); out(node(m, "VertexColor", -400, 0), "", P.MP_BASE_COLOR); out(node(m, "Constant", -400, 200, r=.45), "", P.MP_ROUGHNESS); sway(m, 2.4, unreal.LinearColor(9., 7., 11., 1), by_height=False); return finish(m)

def still(fbx, folder, name, body, by_slot=None, solid=False, lighter=True):
    """Import a still model, give every slot its material by name, then read the slots back into the log."""
    ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_materials, ui.import_textures = True, False, False, False; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_STATIC_MESH; d = ui.static_mesh_import_data
    d.set_editor_property("vertex_color_import_option", unreal.VertexColorImportOption.REPLACE); d.set_editor_property("combine_meshes", True); d.set_editor_property("auto_generate_collision", solid); sm = bring(fbx, folder, name, ui)
    if not isinstance(sm, unreal.StaticMesh): log(name + " did not come in"); return None
    for i, s in enumerate(sm.static_materials): sm.set_material(i, (by_slot or {}).get(str(s.get_editor_property("material_slot_name")), body))
    if lighter:                                                                      # two lighter copies that Unreal swaps in further away
        try: o = unreal.StaticMeshReductionOptions(); o.set_editor_property("reduction_settings", [unreal.StaticMeshReductionSettings(percent_triangles=p, screen_size=z) for p, z in ((1., 1.), (.45, .30), (.15, .10))]); unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem).set_lods(sm, o)
        except Exception as e: log("lighter copies not made for %s: %s" % (name, e))
    eal.save_loaded_asset(sm); log("%s in, slots: %s" % (name, ", ".join(sm.get_material(i).get_name() for i in range(len(sm.static_materials))))); return sm

def moving(fbx, folder, name, mat, by_slot=None, keep_normals=False):
    """A model with bones, a walk and extra shapes. The list of slots Unreal hands over is a COPY, so a new list is built and set whole."""
    ui = unreal.FbxImportUI(); ui.import_mesh, ui.import_as_skeletal, ui.import_animations, ui.import_materials, ui.import_textures, ui.create_physics_asset = True, True, True, False, False, True; ui.mesh_type_to_import = unreal.FBXImportType.FBXIT_SKELETAL_MESH; ui.skeletal_mesh_import_data.set_editor_property("import_morph_targets", True);
    if keep_normals: ui.skeletal_mesh_import_data.set_editor_property("normal_import_method", unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    sk = bring(fbx, folder, name, ui)
    if not isinstance(sk, unreal.SkeletalMesh): log(name + " did not come in as a model with bones"); return None
    new = []
    for s in sk.get_editor_property("materials"): slot = str(s.get_editor_property("material_slot_name")); new.append(unreal.SkeletalMaterial(material_interface=(by_slot or {}).get(slot, mat), material_slot_name=slot))
    sk.set_editor_property("materials", new); eal.save_loaded_asset(sk); log(name + " in, slots: " + ", ".join(q.get_editor_property("material_interface").get_name() for q in sk.get_editor_property("materials"))); return sk

def plain(folder, name, colour, rough):
    m = fresh(folder, name); m.set_editor_property("two_sided", True); m.set_editor_property("used_with_skeletal_mesh", True); out(node(m, "Constant3Vector", -400, 0, constant=unreal.LinearColor(*colour, 1)), "", P.MP_BASE_COLOR); out(node(m, "Constant", -400, 200, r=rough), "", P.MP_ROUGHNESS); return finish(m)

PR, HF = "/Game/GrappleRunner/Props", "/Game/GrappleRunner/Plants/Honeyguard_fig"
au = gold(PR)
for n in ("Mooring_ring", "Bell_beam"):
    s, f = SRC + n + "/", PR + "/" + n
    for part in ("Fixed", "Moving"): k = n + "_" + part; still(s + "SM_%s.fbx" % k, f, "SM_" + k, painted(s, f, k), {"LichenGlow": au}, solid=part == "Fixed")
s, f = SRC + "Camp_kettle/", PR + "/Camp_kettle"; still(s + "SM_Camp_kettle.fbx", f, "SM_Camp_kettle", painted(s, f, "Camp_kettle", embers=True), solid=True); still(s + "SM_Camp_kettle_Flames.fbx", f, "SM_Camp_kettle_Flames", flame(s, f), lighter=False)
s = SRC + "Honeyguard_fig/"; still(s + "SM_Honeyguard_fig.fbx", HF, "SM_Honeyguard_fig", painted(s, HF, "Honeyguard_fig"), {"LeafCards": leaves(s, HF, "Honeyguard_fig")}, solid=False); still(s + "SM_Honeyguard_bees.fbx", HF, "SM_Honeyguard_bees", bees(HF), lighter=False)
# the Drumbeetle: walk loop of 48 frames, shape "Boom" pushes the drum skin down (see boom.txt beside the FBX for how far on each frame)
AN = "/Game/GrappleRunner/Animals/Drumbeetle"; s = SRC + "Drumbeetle/"; dm = painted(s, AN, "Drumbeetle"); dm.set_editor_property("used_with_skeletal_mesh", True); dm.set_editor_property("used_with_morph_targets", True); dm.set_editor_property("two_sided", True); finish(dm); moving(s + "SK_Drumbeetle.fbx", AN, "SK_Drumbeetle", dm, {"Bristle": plain(AN, "M_Bristle", (.46, .26, .075), .5)})
# the Knife-back armadillo: three moves, Walk (loop), Curl, Roll (loop, turns on the spot: the game moves it 2.37 m forward for each turn)
KB = "/Game/GrappleRunner/Animals/Knifeback"; s = SRC + "Knifeback_armadillo/"; km = painted(s, KB, "Knifeback"); km.set_editor_property("used_with_skeletal_mesh", True); km.set_editor_property("two_sided", True); finish(km); moving(s + "SK_Knifeback.fbx", KB, "SK_Knifeback", km, {"Obsidian": plain(KB, "M_KnifebackGlass", (.010, .010, .011), .08)})
# the Copal ant queen (walk loop) and one hanging worker, whose zero point is where its feet hold the roof
CA = "/Game/GrappleRunner/Animals/CopalAnt"; s = SRC + "Copal_ant/"; qm = painted(s, CA, "Copal_queen"); qm.set_editor_property("used_with_skeletal_mesh", True); finish(qm); moving(s + "SK_Copal_queen.fbx", CA, "SK_Copal_queen", qm); still(s + "SM_Copal_worker.fbx", CA, "SM_Copal_worker", painted(s, CA, "Copal_worker"))
# the Strangling vanilla: one bone that never moves, and the shape "Squeeze" (0 = slack, 1 = tight) that the game can push up slowly
SV = "/Game/GrappleRunner/Plants/Strangling_vanilla"; s = SRC + "Strangling_vanilla/"; vm = painted(s, SV, "Strangling_vanilla"); [vm.set_editor_property(k, True) for k in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(vm); moving(s + "SK_Strangling_vanilla.fbx", SV, "SK_Strangling_vanilla", vm)
# the Reading spider (walk loop), its burrow, and four single leaves the game can lay in any pattern. Each fur blade carries its own colour and the facing of the skin under it, so normals are imported, not worked out again
def corner_colour(folder, name):
    m = fresh(folder, name); m.set_editor_property("two_sided", True); m.set_editor_property("used_with_skeletal_mesh", True); out(node(m, "VertexColor", -400, 0), "", P.MP_BASE_COLOR); out(node(m, "Constant", -400, 200, r=.6), "", P.MP_ROUGHNESS); return finish(m)
RS = "/Game/GrappleRunner/Animals/ReadingSpider"; s = SRC + "Reading_spider/"; sm = painted(s, RS, "Reading_spider"); sm.set_editor_property("used_with_skeletal_mesh", True); sm.set_editor_property("two_sided", True); finish(sm)      # two-sided for the leaf it carries
moving(s + "SK_Reading_spider.fbx", RS, "SK_Reading_spider", sm, {"SpiderFurBlades": corner_colour(RS, "M_SpiderFur")}, keep_normals=True); still(s + "SM_Spider_burrow.fbx", RS, "SM_Spider_burrow", painted(s, RS, "Spider_burrow"), {"SilkThreads": corner_colour(RS, "M_Silk")})
lm = painted(s, RS, "Laid_leaves"); lm.set_editor_property("two_sided", True); finish(lm); [still(s + "SM_Laid_leaf_%s.fbx" % k, RS, "SM_Laid_leaf_" + k, lm, lighter=False) for k in ("Jade", "Pale", "Dry", "Dark")]
# the Drowned ahuehuete: one still model with five materials (collision on, so you can land on it), five floating rosettes, and the canoe. places.json beside the FBX files says where the 78 rosettes sit round the raft
DA = "/Game/GrappleRunner/Plants/Drowned_ahuehuete"; s = SRC + "Drowned_ahuehuete/"; lowm = painted(s, DA, "Ahuehuete_low")
still(s + "SM_Ahuehuete.fbx", DA, "SM_Ahuehuete", lowm, {"BarkLow": lowm, "BarkTop": painted(s, DA, "Ahuehuete_top"), "BarkRaft": painted(s, DA, "Ahuehuete_raft"), "LeafCards": leaves(s, DA, "Ahuehuete"), "LichenGlow": au}, solid=True)
hm = painted(s, DA, "Hyacinth"); hm.set_editor_property("two_sided", True); finish(hm); [still(s + "SM_Hyacinth_%s.fbx" % k, DA, "SM_Hyacinth_" + k, hm) for k in "ABCDE"]; still(s + "SM_Canoe.fbx", DA, "SM_Canoe", painted(s, DA, "Canoe"), solid=True)
# the Cacao of the deep: ropes and leaves with two sways (SwayX, SwayY, each -1 to 1), four single pods, and the cave wall. places.json says where the 38 pods hang and how far each moves per unit of sway
# NOT made here: the moving water light on the wall (a light function or an animated glow in the wall material)
CD = "/Game/GrappleRunner/Plants/Cacao_of_the_deep"; s = SRC + "Cacao_of_the_deep/"; rm, lm2 = painted(s, CD, "Cacao_ropes"), painted(s, CD, "Cacao_leaves")
for m in (rm, lm2): [m.set_editor_property(k, True) for k in ("used_with_skeletal_mesh", "used_with_morph_targets")]; m.set_editor_property("two_sided", m == lm2); finish(m)
moving(s + "SK_Cacao_ropes.fbx", CD, "SK_Cacao_ropes", rm, {"CacaoLeaves": lm2}); pm = painted(s, CD, "Cacao_pod"); pm.set_editor_property("two_sided", True); finish(pm); [still(s + "SM_Cacao_pod_%s.fbx" % k, CD, "SM_Cacao_pod_" + k, pm) for k in ("Unripe", "Half", "Ripe", "Open")]; still(s + "SM_Sinkhole_wall.fbx", CD, "SM_Sinkhole_wall", painted(s, CD, "Sinkhole_wall"), solid=True)
# the Cenote blindray: shapes WaveA and WaveB (set them to cos(t) and -sin(t) and it swims), and a material number called "HeartBeat" (0 = dark, about 1.5 = the top of a beat) so the game can make its heart follow the player's
BR = "/Game/GrappleRunner/Animals/CenoteBlindray"; s = SRC + "Cenote_blindray/"; bm = fresh(BR, "M_Cenote_blindray"); c, n, k = (picture(bm, s, BR, "Cenote_blindray_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k:
    out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
    red, hb, m1, m2 = node(bm, "Constant3Vector", -700, 900, constant=unreal.LinearColor(1., .035, .03, 1)), node(bm, "ScalarParameter", -700, 1050, parameter_name="HeartBeat", default_value=.8), node(bm, "Multiply", -450, 800), node(bm, "Multiply", -250, 900); wire(k, "B", m1, "A"); wire(hb, "", m1, "B"); wire(m1, "", m2, "A"); wire(red, "", m2, "B"); out(m2, "", P.MP_EMISSIVE_COLOR)
[bm.set_editor_property(q, True) for q in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(bm); moving(s + "SK_Cenote_blindray.fbx", BR, "SK_Cenote_blindray", bm)
# the Axolotl regent: shapes WaveA and WaveB swim like the blindray's, and a material colour called "MoodColour" (violet = calm, blue = something moves, rose = something is hurt)
AX = "/Game/GrappleRunner/Animals/AxolotlRegent"; s = SRC + "Axolotl_regent/"; am = fresh(AX, "M_Axolotl_regent"); c, n, k = (picture(am, s, AX, "Axolotl_regent_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k:
    out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
    md = node(am, "VectorParameter", -700, 900, parameter_name="MoodColour", default_value=unreal.LinearColor(.26, .07, .52, 1)); up = node(am, "Constant", -700, 1100, r=2.1); sh = node(am, "Constant", -700, 1200, r=.07)
    t1, t2, mix_, g1, g2 = node(am, "Multiply", -480, 0), node(am, "Multiply", -330, 0), node(am, "LinearInterpolate", -180, 0), node(am, "Multiply", -480, 900), node(am, "Multiply", -330, 900)
    wire(c, "RGB", t1, "A"); wire(up, "", t1, "B"); wire(t1, "", t2, "A"); wire(md, "", t2, "B")                                   # skin x 2.1 x mood
    wire(c, "RGB", mix_, "A"); wire(t2, "", mix_, "B"); wire(k, "B", mix_, "Alpha"); out(mix_, "", P.MP_BASE_COLOR)                   # only where the mask's blue says so
    wire(md, "", g1, "A"); wire(sh, "", g1, "B"); wire(g1, "", g2, "A"); wire(k, "B", g2, "B"); out(g2, "", P.MP_EMISSIVE_COLOR)      # and a very small glow
[am.set_editor_property(q, True) for q in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(am); moving(s + "SK_Axolotl_regent.fbx", AX, "SK_Axolotl_regent", am)
# the Cenote bell-shrimp: WaveA and WaveB row the paddles, the "thumb" bone opens the bell. EchoAt runs from -0.6 to 1.6 to send the light down the body, EchoSide is 1 for the right and -1 for the left, 0 for off
BS = "/Game/GrappleRunner/Animals/CenoteBellShrimp"; s = SRC + "Cenote_bell_shrimp/"; sm_ = fresh(BS, "M_Cenote_bell_shrimp"); c, n, k = (picture(sm_, s, BS, "Cenote_bell_shrimp_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k:
    out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS); num_ = lambda v, y: node(sm_, "Constant", -900, y, r=v)
    def sum_(kind, a, b, x, y, pa="", pb=""): q = node(sm_, kind, x, y); wire(a, pa, q, "A"); wire(b, pb, q, "B"); return q                                # a two-input sum
    def one(kind, a, x, y): q = node(sm_, kind, x, y); wire(a, "", q, ""); return q                                                                    # a one-input step
    at_, sd_ = node(sm_, "ScalarParameter", -900, 900, parameter_name="EchoAt", default_value=.2), node(sm_, "ScalarParameter", -900, 1000, parameter_name="EchoSide", default_value=1.)
    far_ = one("Abs", sum_("Subtract", k, at_, -700, 900, "G"), -560, 900); near_ = one("Saturate", one("OneMinus", sum_("Divide", far_, num_(.42, 1100), -430, 900), -300, 900), -180, 900)      # 1 where the light is, fading to 0
    way = sum_("Multiply", sum_("Subtract", k, num_(.5, 1200), -700, 1200, "B"), num_(3., 1300), -560, 1200); way = one("Saturate", sum_("Subtract", sum_("Multiply", way, sd_, -430, 1200), num_(.06, 1400), -300, 1200), -180, 1200)      # only the chosen side
    blue = node(sm_, "Constant3Vector", -180, 1400, constant=unreal.LinearColor(.06, .42, 1., 1)); out(sum_("Multiply", sum_("Multiply", near_, way, -60, 1000), blue, 60, 1000), "", P.MP_EMISSIVE_COLOR)
[sm_.set_editor_property(q, True) for q in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(sm_); moving(s + "SK_Cenote_bell_shrimp.fbx", BS, "SK_Cenote_bell_shrimp", sm_)
# the Feather-gill serpentfish: WaveA and WaveB make it breathe. Its beads of air are a model of their own, moved by the same two shapes, so the game can hide them after a player has taken a breath
FG = "/Game/GrappleRunner/Animals/FeatherGill"; s = SRC + "Feather_gill/"; fm = fresh(FG, "M_Feather_gill"); c, n, k = (picture(fm, s, FG, "Feather_gill_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
am_ = fresh(FG, "M_Air_bead"); am_.set_editor_property("blend_mode", unreal.BlendMode.BLEND_ADDITIVE); am_.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_UNLIT); rim = node(am_, "Fresnel", -600, 0, exponent=2.2, base_reflect_fraction=.06); tint = node(am_, "Constant3Vector", -600, 200, constant=unreal.LinearColor(.45, .80, .85, 1)); mu_ = node(am_, "Multiply", -350, 0); wire(rim, "", mu_, "A"); wire(tint, "", mu_, "B"); out(mu_, "", P.MP_EMISSIVE_COLOR)      # bright at the edge, clear in the middle
for q_, two in ((fm, True), (am_, False)): [q_.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]; q_.set_editor_property("two_sided", two); finish(q_)
moving(s + "SK_Feather_gill.fbx", FG, "SK_Feather_gill", fm); moving(s + "SK_Feather_gill_air.fbx", FG, "SK_Feather_gill_air", am_)
# the Jade parrotfish: WaveA and WaveB beat its wings. SM_Jade_sand_puff is for a particle effect: start it small at the vent (0, -30, -17 cm), let it grow and fall
JP = "/Game/GrappleRunner/Animals/JadeParrotfish"; s = SRC + "Jade_parrotfish/"; jm = fresh(JP, "M_Jade_parrotfish"); c, n, k = (picture(jm, s, JP, "Jade_parrotfish_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
[jm.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(jm); moving(s + "SK_Jade_parrotfish.fbx", JP, "SK_Jade_parrotfish", jm)
gm = fresh(JP, "M_Jade_grain"); out(node(gm, "VertexColor", -400, 0), "", P.MP_BASE_COLOR); out(node(gm, "Constant", -400, 200, r=.45), "", P.MP_ROUGHNESS); [gm.set_editor_property(w, True) for w in ("used_with_niagara_mesh_particles",)]; finish(gm); still(s + "SM_Jade_sand_puff.fbx", JP, "SM_Jade_sand_puff", gm)
# the Loomstalk: a still clump, one stalk that can be snapped (blend Snap1, Snap2, Snap3 in turn) and its silk with the same shapes
LM = "/Game/GrappleRunner/Plants/Loomstalk"; s = SRC + "Loomstalk/"; LMM = {}
for nm in ("Loomstalk_clump", "Loomstalk_snap"):
    m = fresh(LM, "M_" + nm); c, n, k = (picture(m, s, LM, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
    m.set_editor_property("two_sided", True)
    if nm.endswith("snap"): [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]
    LMM[nm] = finish(m)
ls = corner_colour(LM, "M_LoomSilk"); ls.set_editor_property("used_with_morph_targets", True); finish(ls); still(s + "SM_Loomstalk_clump.fbx", LM, "SM_Loomstalk_clump", LMM["Loomstalk_clump"]); still(s + "SM_Loomstalk_hank.fbx", LM, "SM_Loomstalk_hank", ls); moving(s + "SK_Loomstalk_snap.fbx", LM, "SK_Loomstalk_snap", LMM["Loomstalk_snap"]); moving(s + "SK_Loomstalk_silk.fbx", LM, "SK_Loomstalk_silk", ls)
# the Breath mangrove: one tree with shapes BreathA, BreathB and Burst, its crown, and single fronds and pencil roots to scatter (places.json has the spots, and every pod, for the bite and the bubbles)
BM = "/Game/GrappleRunner/Plants/BreathMangrove"; s = SRC + "Breath_mangrove/"
def bm_mat(nm, skel=False):
    m = fresh(BM, "M_" + nm); c, n, k = (picture(m, s, BM, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
    if skel: [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]
    m.set_editor_property("two_sided", nm.startswith("Wrack")); return finish(m)
lv = fresh(BM, "M_Mangrove_leaf"); c = picture(lv, s, BM, "Mangrove_leaf_Color", "Color", 0); lv.set_editor_property("two_sided", True)
if c: out(c, "RGB", P.MP_BASE_COLOR); out(node(lv, "Constant", -400, 300, r=.3), "", P.MP_ROUGHNESS)
finish(lv); moving(s + "SK_Breath_mangrove.fbx", BM, "SK_Breath_mangrove", bm_mat("Breath_mangrove", True)); still(s + "SM_Mangrove_crown.fbx", BM, "SM_Mangrove_crown", bm_mat("Mangrove_limbs"), {"MangroveLeaves": lv})
[still(s + "SM_%s.fbx" % nm, BM, "SM_" + nm, bm_mat(nm), lighter=False) for nm in ["Wrack_frond_%d" % k for k in range(3)] + ["Pencil_root_%d" % k for k in range(4)]]
# the Teacliff camellia: the living root (shapes Finger1 to Finger5 and Sway), the bush that hangs on it, one pickable shoot, and the piece of cliff under the root
TC = "/Game/GrappleRunner/Plants/TeacliffCamellia"; s = SRC + "Teacliff_camellia/"
def tc_mat(nm, skel=False):
    m = fresh(TC, "M_" + nm); c, n, k = (picture(m, s, TC, nm + "_" + w, kd, y) for w, kd, y in (("Color", "Color", 0), ("Normal", "Normal", 300), ("Rough", "Mask", 600)))
    if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
    if skel: [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]
    m.set_editor_property("two_sided", nm.startswith("Tea_flower")); return finish(m)
tl = fresh(TC, "M_Tea_leaves"); c = picture(tl, s, TC, "Tea_leaves_Color", "Color", 0); tl.set_editor_property("two_sided", True)
if c: out(c, "RGB", P.MP_BASE_COLOR); out(node(tl, "Constant", -400, 300, r=.3), "", P.MP_ROUGHNESS)
finish(tl); moving(s + "SK_Teacliff_root.fbx", TC, "SK_Teacliff_root", tc_mat("Teacliff_root", True)); still(s + "SM_Teacliff_bush.fbx", TC, "SM_Teacliff_bush", tc_mat("Teacliff_limbs"), {"TeaLeaves": tl, "TeaFlower0": tc_mat("Tea_flower_0"), "TeaFlower1": tc_mat("Tea_flower_1")})
still(s + "SM_Teacliff_rock.fbx", TC, "SM_Teacliff_rock", tc_mat("Teacliff_rock")); still(s + "SM_Tea_flush.fbx", TC, "SM_Tea_flush", tl, lighter=False)
# the Candle anole: shapes Fan, Bob, Cases and Breath; the Mask's blue times the number Pulse makes it flash. flashes.json has the two patterns, the caller's and the answer
CN = "/Game/GrappleRunner/Creatures/CandleAnole"; s = SRC + "Candle_anole/"; m = fresh(CN, "M_Candle_anole"); c, n, k = (picture(m, s, CN, "Candle_anole_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k:
    out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); m.set_editor_property("dithered_lod_transition", False); out(k, "G", P.MP_OPACITY_MASK)
    tint = node(m, "VectorParameter", -500, 900, parameter_name="Glow", default_value=unreal.LinearColor(.42, 1., .20, 1)); pu = node(m, "ScalarParameter", -500, 1100, parameter_name="Pulse", default_value=1.); a1, a2, a3 = (node(m, "Multiply", x, 950) for x in (-250, -120, 0)); wire(k, "B", a1, "A"); wire(pu, "", a1, "B"); wire(a1, "", a2, "A"); wire(tint, "", a2, "B"); wire(a2, "", a3, "A"); wire(c, "RGB", a3, "B"); out(a3, "", P.MP_EMISSIVE_COLOR)
[m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; moving(s + "SK_Candle_anole.fbx", CN, "SK_Candle_anole", finish(m))
# the Kava dreamer: the shrub, one landing flower (shapes Bud, Turn1, Turn2, Press), its bending stalk, and a small bud. places.json says where the four flowers and the buds go
KD = "/Game/GrappleRunner/Plants/KavaDreamer"; s = SRC + "Kava_dreamer/"
def kd_mat(nm, skel=False):
    m = fresh(KD, "M_" + nm); c, n, k = (picture(m, s, KD, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k:
        out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
        if nm == "Moon_pad": t_ = node(m, "VectorParameter", -500, 900, parameter_name="StarGlow", default_value=unreal.LinearColor(.30, .45, .55, 1)); x_ = node(m, "Multiply", -250, 900); wire(t_, "", x_, "A"); wire(k, "B", x_, "B"); out(x_, "", P.MP_EMISSIVE_COLOR)
    if skel: [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]
    m.set_editor_property("two_sided", nm == "Moon_pad"); return finish(m)
kl = fresh(KD, "M_Kava_leaf"); kl.set_editor_property("two_sided", True); c = picture(kl, s, KD, "Kava_leaf_Color", "Color", 0)
if c: vc, x1, x2, k_ = node(kl, "VertexColor", -700, 300), node(kl, "Multiply", -450, 200), node(kl, "Multiply", -250, 200), node(kl, "Constant", -450, 400, r=2.63); wire(c, "RGB", x1, "A"); wire(vc, "", x1, "B"); wire(x1, "", x2, "A"); wire(k_, "", x2, "B"); out(x2, "", P.MP_BASE_COLOR); out(node(kl, "Constant", -250, 500, r=.46), "", P.MP_ROUGHNESS)
still(s + "SM_Kava_shrub.fbx", KD, "SM_Kava_shrub", kd_mat("Kava_stems"), {"KavaLeaves": finish(kl)}); moving(s + "SK_Moon_pad.fbx", KD, "SK_Moon_pad", kd_mat("Moon_pad", True)); moving(s + "SK_Kava_pad_stalk.fbx", KD, "SK_Kava_pad_stalk", kd_mat("Kava_pad_stalk", True)); still(s + "SM_Moon_bud.fbx", KD, "SM_Moon_bud", kd_mat("Moon_bud"), lighter=False)
# the Goliath swallowtail: bones and one action, Fly. The wings have a material of their own that lets sunlight through. flight.json has the circle it flies. Turn bones ear.R and ear.L towards the player
GS = "/Game/GrappleRunner/Creatures/GoliathSwallowtail"; s = SRC + "Goliath_swallowtail/"; GSM = {}
for nm in ("Goliath_swallowtail", "Goliath_wings"):
    m = fresh(GS, "M_" + nm); c, n, k = (picture(m, s, GS, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k:
        out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
        if nm == "Goliath_wings": m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); t_ = node(m, "Multiply", -250, 900); wire(c, "RGB", t_, "A"); wire(k, "G", t_, "B"); out(t_, "", P.MP_SUBSURFACE_COLOR)
    m.set_editor_property("used_with_skeletal_mesh", True); m.set_editor_property("two_sided", True); GSM[nm] = finish(m)
gf = fresh(GS, "M_Goliath_fur"); c = picture(gf, s, GS, "Goliath_fur_Color", "Color", 0); gf.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); [gf.set_editor_property(w, True) for w in ("two_sided", "used_with_skeletal_mesh")]
if c: vc, x1, x2, k_ = node(gf, "VertexColor", -700, 300), node(gf, "Multiply", -450, 200), node(gf, "Multiply", -250, 200), node(gf, "Constant", -450, 400, r=2.6); wire(c, "RGB", x1, "A"); wire(vc, "", x1, "B"); wire(x1, "", x2, "A"); wire(k_, "", x2, "B"); out(x2, "", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY_MASK); out(node(gf, "Constant", -250, 500, r=.7), "", P.MP_ROUGHNESS)
finish(gf); moving(s + "SK_Goliath_swallowtail.fbx", GS, "SK_Goliath_swallowtail", GSM["Goliath_swallowtail"], {"GoliathWings": GSM["Goliath_wings"], "GoliathFur": gf}, keep_normals=True)
# the Thumb owl, 7 cm tall: body, soft cards and a rim of seeds on one skeleton. SM_Owl_seed and SM_Owl_feather are for a Niagara effect that starts from the places in seeds.json
TO = "/Game/GrappleRunner/Creatures/ThumbOwl"; s = SRC + "Thumb_owl/"; om = fresh(TO, "M_Thumb_owl"); c, n, k = (picture(om, s, TO, "Thumb_owl_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
om.set_editor_property("used_with_skeletal_mesh", True); finish(om); oc = fresh(TO, "M_Owl_coat"); c = picture(oc, s, TO, "Owl_coat_Color", "Color", 0); oc.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); [oc.set_editor_property(w, True) for w in ("two_sided", "used_with_skeletal_mesh", "used_with_niagara_mesh_particles")]
if c: vc, x1, x2, k_ = node(oc, "VertexColor", -700, 300), node(oc, "Multiply", -450, 200), node(oc, "Multiply", -250, 200), node(oc, "Constant", -450, 400, r=2.); wire(c, "RGB", x1, "A"); wire(vc, "", x1, "B"); wire(x1, "", x2, "A"); wire(k_, "", x2, "B"); out(x2, "", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY_MASK); out(node(oc, "Constant", -250, 500, r=.75), "", P.MP_ROUGHNESS)
finish(oc); od = fresh(TO, "M_Owl_seed"); out(node(od, "VertexColor", -400, 0), "", P.MP_BASE_COLOR); out(node(od, "Constant", -400, 200, r=.55), "", P.MP_ROUGHNESS); [od.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_niagara_mesh_particles")]; finish(od)
moving(s + "SK_Thumb_owl.fbx", TO, "SK_Thumb_owl", om, {"OwlCoat": oc, "OwlSeed": od}, keep_normals=True); [still(s + "SM_Owl_%s.fbx" % w, TO, "SM_Owl_" + w, oc, {"OwlSeed": od, "OwlSeed_001": od, "OwlSeed.001": od}, lighter=False) for w in ("seed", "feather")]
# the Cloud-forest kite: 10 bones and one action, Soar. flight.json has the circle, how far it leans, and the cups the rain falls from between frames 150 and 214
CK = "/Game/GrappleRunner/Creatures/CloudForestKite"; s = SRC + "Cloud_forest_kite/"; bm_ = fresh(CK, "M_Cloud_forest_kite"); c, n, k = (picture(bm_, s, CK, "Cloud_forest_kite_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
[bm_.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "two_sided")]; finish(bm_); fm_ = fresh(CK, "M_Kite_feathers"); c = picture(fm_, s, CK, "Kite_feathers_Color", "Color", 0); fm_.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); [fm_.set_editor_property(w, True) for w in ("two_sided", "used_with_skeletal_mesh")]
if c: vc, x1, x2, k_ = node(fm_, "VertexColor", -700, 300), node(fm_, "Multiply", -450, 200), node(fm_, "Multiply", -250, 200), node(fm_, "Constant", -450, 400, r=2.4); wire(c, "RGB", x1, "A"); wire(vc, "", x1, "B"); wire(x1, "", x2, "A"); wire(k_, "", x2, "B"); out(x2, "", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY_MASK); out(node(fm_, "Constant", -250, 500, r=.5), "", P.MP_ROUGHNESS)
finish(fm_); wm_ = fresh(CK, "M_Kite_water"); wm_.set_editor_property("used_with_skeletal_mesh", True); out(node(wm_, "Constant3Vector", -400, 0, constant=unreal.LinearColor(.05, .09, .07, 1)), "", P.MP_BASE_COLOR); out(node(wm_, "Constant", -400, 200, r=.03), "", P.MP_ROUGHNESS); finish(wm_)
moving(s + "SK_Cloud_forest_kite.fbx", CK, "SK_Cloud_forest_kite", bm_, {"KiteFeathers": fm_, "KiteWater": wm_}, keep_normals=True)
# the Dragon-kite lizard: 11 bones and one action, Hang. The game draws the line (flight.json has the place on the lips and the path). Silk and wings ripple here, in the material
DK = "/Game/GrappleRunner/Creatures/DragonKite"; s = SRC + "Dragon_kite/"; DKM = {}
def flutter(m, speed, waves, size):
    """A wave that runs along the cloth. Only points with a red corner colour move; time and the place along the strip (V) decide where in the wave each point is."""
    t, uv, v = node(m, "Time", -1500, 1200), node(m, "TextureCoordinate", -1500, 1400), node(m, "ComponentMask", -1300, 1400, r=False, g=True); wire(uv, "", v, ""); sp, wv, x, y, ad = node(m, "Constant", -1300, 1100, r=speed), node(m, "Constant", -1300, 1550, r=-waves), node(m, "Multiply", -1100, 1150), node(m, "Multiply", -1100, 1400), node(m, "Add", -900, 1250); wire(t, "", x, "A"); wire(sp, "", x, "B"); wire(v, "", y, "A"); wire(wv, "", y, "B"); wire(x, "", ad, "A"); wire(y, "", ad, "B")
    si, vc, am, a, b = node(m, "Sine", -700, 1250, period=6.283), node(m, "VertexColor", -700, 1400), node(m, "Constant3Vector", -700, 1600, constant=size), node(m, "Multiply", -500, 1300), node(m, "Multiply", -300, 1350); wire(ad, "", si, ""); wire(si, "", a, "A"); wire(vc, "R", a, "B"); wire(a, "", b, "A"); wire(am, "", b, "B"); out(b, "", P.MP_WORLD_POSITION_OFFSET)
for nm in ("Dragon_kite", "Dragon_kite_wings"):
    m = fresh(DK, "M_" + nm); c, n, k = (picture(m, s, DK, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k:
        out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
        if nm == "Dragon_kite_wings": m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); t_ = node(m, "Multiply", -250, 900); wire(c, "RGB", t_, "A"); wire(k, "G", t_, "B"); out(t_, "", P.MP_SUBSURFACE_COLOR); flutter(m, 12., 9., unreal.LinearColor(0, 0, .8, 1))
    [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "two_sided")]; DKM[nm] = finish(m)
m = fresh(DK, "M_Dragon_kite_silk"); c = picture(m, s, DK, "Dragon_kite_silk_Color", "Color", 0); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_TRANSLUCENT); [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "two_sided")]
if c: out(c, "RGB", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY); out(node(m, "Constant", -250, 500, r=.35), "", P.MP_ROUGHNESS); flutter(m, 7.3, 15., unreal.LinearColor(2., 2., 4.5, 1))
DKM["silk"] = finish(m); moving(s + "SK_Dragon_kite.fbx", DK, "SK_Dragon_kite", DKM["Dragon_kite"], {"DragonKiteWings": DKM["Dragon_kite_wings"], "DragonKiteSilk": DKM["silk"]})
# the Swing-chain bat: ONE bat, already hanging. The game hangs each next one on the "grip" bone (chain.json). The shape Open spreads its wings. SM_Hook_bloom goes on the lowest one, with the hook point
SB = "/Game/GrappleRunner/Creatures/SwingChainBat"; s = SRC + "Swing_bat/"; SBM = {}
for nm in ("Swing_bat", "Swing_bat_wings"):
    m = fresh(SB, "M_" + nm); c, n, k = (picture(m, s, SB, nm + "_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
    if c and n and k:
        out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
        if nm == "Swing_bat_wings": m.set_editor_property("shading_model", unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); t_, t2, tc_ = node(m, "Multiply", -250, 900), node(m, "Multiply", -100, 900), node(m, "Constant3Vector", -250, 1050, constant=unreal.LinearColor(1.15, 1.25, 2.1, 1)); wire(c, "RGB", t_, "A"); wire(k, "G", t_, "B"); wire(t_, "", t2, "A"); wire(tc_, "", t2, "B"); out(t2, "", P.MP_SUBSURFACE_COLOR)
    [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; SBM[nm] = finish(m)
m = fresh(SB, "M_Swing_bat_fur"); c = picture(m, s, SB, "Swing_bat_fur_Color", "Color", 0); m.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); [m.set_editor_property(w, True) for w in ("two_sided", "used_with_skeletal_mesh")]
if c: vc, x1, x2, k_ = node(m, "VertexColor", -700, 300), node(m, "Multiply", -450, 200), node(m, "Multiply", -250, 200), node(m, "Constant", -450, 400, r=2.2); wire(c, "RGB", x1, "A"); wire(vc, "", x1, "B"); wire(x1, "", x2, "A"); wire(k_, "", x2, "B"); out(x2, "", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY_MASK); out(node(m, "Constant", -250, 500, r=.7), "", P.MP_ROUGHNESS)
SBM["fur"] = finish(m); pt = fresh(SB, "M_Swing_bat_petals"); out(node(pt, "VertexColor", -400, 0), "", P.MP_BASE_COLOR); out(node(pt, "Constant", -400, 200, r=.45), "", P.MP_ROUGHNESS); [pt.set_editor_property(w, True) for w in ("two_sided", "used_with_skeletal_mesh")]; finish(pt)
hg = fresh(SB, "M_Hook_glow"); vc, x1, k_ = node(hg, "VertexColor", -600, 0), node(hg, "Multiply", -350, 100), node(hg, "Constant", -600, 200, r=4.); wire(vc, "", x1, "A"); wire(k_, "", x1, "B"); out(vc, "", P.MP_BASE_COLOR); out(x1, "", P.MP_EMISSIVE_COLOR); hg.set_editor_property("two_sided", True); finish(hg)
moving(s + "SK_Swing_bat.fbx", SB, "SK_Swing_bat", SBM["Swing_bat"], {"SwingBatWings": SBM["Swing_bat_wings"], "SwingBatFur": SBM["fur"], "SwingBatPetals": pt}, keep_normals=True); still(s + "SM_Hook_bloom.fbx", SB, "SM_Hook_bloom", pt, {"HookGlow": hg}, lighter=False)
# the Steelpan beetle: 13 bones and two actions, Sit and Fly. notes.json says where its eleven bumps are and which note each one plays
SP = "/Game/GrappleRunner/Creatures/SteelpanBeetle"; s = SRC + "Steelpan_beetle/"; spm = fresh(SP, "M_Steelpan_beetle"); c, n, k = (picture(spm, s, SP, "Steelpan_beetle_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS); out(k, "G", P.MP_METALLIC)
[spm.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "two_sided")]; finish(spm); spx = {}
for nm, mode in (("softwing", unreal.BlendMode.BLEND_TRANSLUCENT), ("brush", unreal.BlendMode.BLEND_MASKED)):
    m = fresh(SP, "M_Steelpan_" + nm); c = picture(m, s, SP, "Steelpan_%s_Color" % nm, "Color", 0); m.set_editor_property("blend_mode", mode); [m.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "two_sided")]
    if c: out(c, "RGB", P.MP_BASE_COLOR); out(c, "A", P.MP_OPACITY if nm == "softwing" else P.MP_OPACITY_MASK); out(node(m, "Constant", -250, 500, r=.3 if nm == "softwing" else .7), "", P.MP_ROUGHNESS)
    spx[nm] = finish(m)
moving(s + "SK_Steelpan_beetle.fbx", SP, "SK_Steelpan_beetle", spm, {"SteelpanSoftWing": spx["softwing"], "SteelpanBrush": spx["brush"]})
# the Shadow-eating colugo: 2 bones, actions Glide and Cling, shapes Hug_wide and Hug_thin fold it round a trunk. Its material has a slider, Copy (0 own coat, 1 copies the bark picture). landing.json has the steps
SC = "/Game/GrappleRunner/Creatures/ShadowColugo"; s = SRC + "Shadow_colugo/"; cb_ = fresh(SC, "M_Colugo_blanket"); c, n, b_ = (picture(cb_, s, SC, "Shadow_colugo_" + w, k, y) for w, k, y in (("Color", "Color", 0), ("Normal", "Normal", 300), ("bark_Color", "Color", 600)))
if c and n and b_: tc_ = node(cb_, "TextureCoordinate", -1100, 600, u_tiling=.64, v_tiling=.37); wire(tc_, "", b_, "UVs"); cp = node(cb_, "ScalarParameter", -600, 900, parameter_name="Copy", default_value=0.); lp = node(cb_, "LinearInterpolate", -300, 200); wire(c, "RGB", lp, "A"); wire(b_, "RGB", lp, "B"); wire(cp, "", lp, "Alpha"); out(lp, "", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(node(cb_, "Constant", -300, 500, r=.8), "", P.MP_ROUGHNESS); flutter(cb_, 8., 9., unreal.LinearColor(0, 0, 1.4, 1))
[cb_.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]; finish(cb_); cf_ = fresh(SC, "M_Colugo_fringe"); c = picture(cf_, s, SC, "Shadow_colugo_fringe_Color", "Color", 0); cf_.set_editor_property("blend_mode", unreal.BlendMode.BLEND_MASKED); [cf_.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets", "two_sided")]
if c: cp, om_, ml = node(cf_, "ScalarParameter", -800, 300, parameter_name="Copy", default_value=0.), node(cf_, "OneMinus", -600, 300), node(cf_, "Multiply", -400, 300); wire(cp, "", om_, ""); wire(c, "A", ml, "A"); wire(om_, "", ml, "B"); out(c, "RGB", P.MP_BASE_COLOR); out(ml, "", P.MP_OPACITY_MASK); out(node(cf_, "Constant", -250, 500, r=.9), "", P.MP_ROUGHNESS); flutter(cf_, 8., 9., unreal.LinearColor(0, 0, 1.4, 1))
finish(cf_); ch_ = fresh(SC, "M_Colugo_head"); c, n, k = (picture(ch_, s, SC, "Shadow_colugo_head_" + w, w, y) for w, y in (("Color", 0), ("Normal", 300), ("Mask", 600)))
if c and n and k: out(c, "RGB", P.MP_BASE_COLOR); out(n, "RGB", P.MP_NORMAL); out(k, "R", P.MP_ROUGHNESS)
ch_.set_editor_property("used_with_skeletal_mesh", True); finish(ch_); cw_ = fresh(SC, "M_Colugo_claw"); out(node(cw_, "Constant3Vector", -400, 0, constant=unreal.LinearColor(.055, .042, .034, 1)), "", P.MP_BASE_COLOR); out(node(cw_, "Constant", -400, 200, r=.35), "", P.MP_ROUGHNESS); [cw_.set_editor_property(w, True) for w in ("used_with_skeletal_mesh", "used_with_morph_targets")]; finish(cw_)
moving(s + "SK_Shadow_colugo.fbx", SC, "SK_Shadow_colugo", ch_, {"ColugoBlanket": cb_, "ColugoFringe": cf_, "ColugoClaw": cw_}); still(s + "SM_Young_head.fbx", SC, "SM_Young_head", ch_)
[eal.save_directory(d) for d in (PR, HF, AN, KB, CA, SV, RS, DA, CD, BR, AX, BS, FG, JP, LM, BM, TC, CN, KD, GS, TO, CK, DK, SB, SP, SC)]; log("finished")
