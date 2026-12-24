# =====================================================================================
#  import_solid_rocks.py  -  brings the solid Blender rocks into Unreal and textures them
#  with REAL scanned rock photos. Run in the editor's Python box (full path + Enter).
# =====================================================================================
#  WHAT IT DOES
#  1. Imports Art/Caves/SM_GR_*.fbx (made by Art/Caves/make_solid_rocks.py: watertight,
#     solid all round) into /Game/GrappleRunner/SolidRocks. Collision = the real shape, so
#     hooks and feet hit exactly what you see.
#  2. Makes one material, M_GR_SolidRock, that WRAPS photos onto the rock from three sides
#     ("triplanar": no stretched UV seams on big shapes), using TILEABLE photos: Brushify's
#     cliff surface and Kite's moss. The rocks carry painted-in WEIGHT MAPS
#     (vertex colours from Blender): R = where moss grows, G = cracks (darker),
#     B = wet streaks (darker and shinier).
#  3. Two looks (material instances): cliff stone and mountain stone, for variety.
#  4. Saves ONLY the new SolidRocks folder (nothing existing is touched).
# =====================================================================================
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
SRC = PROJ + "Art/Caves/"
DEST = "/Game/GrappleRunner/SolidRocks"
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
eal = unreal.EditorAssetLibrary
NAMES = ["GR_Cave_SBend", "GR_Cave_Fork", "GR_Cave_Cavern", "GR_Cave_Arch", "GR_Cave_Twist", "GR_CaveTunnel_A", "GR_CaveTunnel_B", "GR_HangRock_A", "GR_HangRock_B", "GR_HangRock_C", "GR_Crag_A", "GR_Crag_B", "GR_Roots_A", "GR_Roots_B"]

def log(m):
    unreal.log("SOLIDROCKS: " + m)

# ---------------------------------------------------------------- 1. import
tasks = []
for n in NAMES:
    f = SRC + "SM_%s.fbx" % n
    if not unreal.Paths.file_exists(f):
        log("missing " + f)
        continue
    t = unreal.AssetImportTask()
    t.filename = f
    t.destination_path = DEST
    t.automated = True
    t.replace_existing = True
    t.save = False
    ui = unreal.FbxImportUI()
    ui.import_mesh = True
    ui.import_materials = False
    ui.import_textures = False
    ui.import_as_skeletal = False
    ui.static_mesh_import_data.combine_meshes = True
    ui.static_mesh_import_data.generate_lightmap_u_vs = True
    ui.static_mesh_import_data.auto_generate_collision = False
    ui.static_mesh_import_data.vertex_color_import_option = unreal.VertexColorImportOption.REPLACE   # keep the weight maps
    try:
        ui.static_mesh_import_data.build_nanite = True    # high-detail rock drawn cheaply (Nanite)
    except Exception:
        pass
    t.options = ui
    tasks.append(t)
tools.import_asset_tasks(tasks)
log("imported %d meshes" % len(tasks))

# ---------------------------------------------------------------- 2. the material
MAT = DEST + "/M_GR_SolidRock"
if eal.does_asset_exist(MAT):
    mat = unreal.load_asset(MAT)
    mel.delete_all_material_expressions(mat)
else:
    mat = tools.create_asset("M_GR_SolidRock", DEST, unreal.Material, unreal.MaterialFactoryNew())
mat.set_editor_property("tangent_space_normal", False)   # our normal is worked out in world space

def tex_param(name, path, x, y, normal=False):
    e = mel.create_material_expression(mat, unreal.MaterialExpressionTextureObjectParameter, x, y)
    e.set_editor_property("parameter_name", name)
    t = unreal.load_asset(path)
    if t:
        e.set_editor_property("texture", t)
    else:
        log("missing texture " + path)
    if normal:
        e.set_editor_property("sampler_type", unreal.MaterialSamplerType.SAMPLERTYPE_NORMAL)
    return e

def scalar(name, v, x, y):
    e = mel.create_material_expression(mat, unreal.MaterialExpressionScalarParameter, x, y)
    e.set_editor_property("parameter_name", name)
    e.set_editor_property("default_value", v)
    return e

def first_plain(*paths):
    """The first texture that exists and is NOT a virtual texture (this material samples
    textures directly, which virtual textures don't allow)."""
    for p in paths:
        t = unreal.load_asset(p)
        if t and not t.get_editor_property("virtual_texture_streaming"):
            return p
    log("no plain texture among " + str(paths))
    return paths[0]

# TILEABLE photos (made to repeat seamlessly), not the Kite cliff's unique-UV sheet which
# turned into noise when wrapped (20 Dec 2026).
ROCK_D = first_plain("/Game/Brushify/Materials/Landscape/Textures/Cliffs/T_CliffSurface_D", "/Game/ParagonProps/Agora/Props/Textures/T_CliffRockTile_03_D")
ROCK_N = first_plain("/Game/Brushify/Materials/Landscape/Textures/Cliffs/T_CliffSurface_N", "/Game/Brushify/Materials/Landscape/Textures/Rock/T_RockMacro_N")
DETAIL = first_plain("/Game/Brushify/Materials/Landscape/Textures/Rock/T_Rock_D", "/Game/Brushify/Materials/Landscape/ProceduralMeshes/Rocks/Rock_02/Textures/T_Rock_02_D")
MACRO_N = first_plain("/Game/Brushify/Materials/Landscape/Textures/Rock/T_RockMacro_N", "/Game/Brushify/Materials/Landscape/Textures/Cliffs/T_CliffSurface_N")
rock = tex_param("RockColour", ROCK_D, -1400, -300)
rockn = tex_param("RockNormal", ROCK_N, -1400, 0, True)
detail = tex_param("DetailColour", DETAIL, -1600, -300)
macron = tex_param("MacroNormal", MACRO_N, -1600, 300, True)
moss = tex_param("MossColour", "/Game/KiteDemo/Environments/GroundTiles/Grass/T_ground_Moss_D", -1400, 300)
scale = scalar("MetresPerTile", 5.5, -1400, 550)        # the cliff photo repeats every 5.5 m (and again at 13 m, mixed)
dscale = scalar("DetailMetres", 0.9, -1600, 550)        # fine grain every 0.9 m
mossk = scalar("MossAmount", 1.0, -1400, 650)
usevc = scalar("UseWeightMaps", 1.0, -1400, 1050)   # 1 = our rocks' painted weight maps, 0 = ignore them (Brushify's islands have none)
pos = mel.create_material_expression(mat, unreal.MaterialExpressionWorldPosition, -1400, 750)
nrm = mel.create_material_expression(mat, unreal.MaterialExpressionVertexNormalWS, -1400, 850)
vc = mel.create_material_expression(mat, unreal.MaterialExpressionVertexColor, -1400, 950)

def custom(code, ins, out_type, x, y, desc):
    c = mel.create_material_expression(mat, unreal.MaterialExpressionCustom, x, y)
    c.set_editor_property("code", code)
    c.set_editor_property("output_type", out_type)
    c.set_editor_property("description", desc)
    arr = []
    for n in ins:
        ci = unreal.CustomInput(); ci.set_editor_property("input_name", n); arr.append(ci)
    c.set_editor_property("inputs", arr)
    return c

# HOW THE STONE IS MADE (version 3, 23 Dec 2026: checked in Blender with these same photos)
# Triplanar = look up a photo three times (from the side, the front and above) and blend by
# which way the surface faces. Units: world position is in cm, so /100 = metres.
#   1. NO VISIBLE TILES. One photo repeated every few metres shows as a grid. So the same cliff
#      photo is used at two sizes, swapped over in big soft patches (PATCH), and the pattern
#      never lines up.
#   2. LAYERS: broad darker and lighter bands that follow the height, wobbling, like real beds
#      of rock, plus slow drifts between cooler and warmer grey.
#   3. DETAIL: fine grain close up; cracks and wet streaks from the painted weight maps.
#   4. MOSS on whatever faces up, thicker where the weight map says, starting in the darker
#      dips of the photo so its edge is ragged. Version 2's moss sum always came out below
#      zero, so there was no moss at all.
# "SHARED" is the part all three outputs need; it's pasted in front of each.
SHARED = """
float3 n = normalize(N);
float3 w = pow(abs(n), 4.0); w /= (w.x + w.y + w.z);
float3 Wt = VC.rgb * UseVC;
float2 slow = float2(Pos.x + Pos.z * 0.7, Pos.y + Pos.z * 0.3);
float L = saturate((dot(Texture2DSampleLevel(Det, DetSampler, slow / 1900.0, 6).rgb, 0.333) - 0.10) / 0.10);
float L2 = saturate((dot(Texture2DSampleLevel(Det, DetSampler, slow / 3700.0 + 0.2, 6).rgb, 0.333) - 0.10) / 0.10);
float patchy = smoothstep(0.35, 0.65, L);
float3 pa = Pos / (100.0 * Scale);
float3 pb = Pos / (237.0 * Scale) + 0.41;
#undef TRI3
#define TRI3(T, S, P) (Texture2DSample(T, S, (P).yz) * w.x + Texture2DSample(T, S, (P).xz) * w.y + Texture2DSample(T, S, (P).xy) * w.z)
"""
MOSSMASK = """
float3 stone = lerp(TRI3(Rock, RockSampler, pa).rgb, TRI3(Rock, RockSampler, pb).rgb, patchy);
float lum = dot(stone, 0.333);
float grow = saturate((n.z - 0.25) * 1.7);
float amount = (grow + Wt.r * 0.8) * MossK + (L - 0.5) * 0.7 + (0.22 - lum) * 0.8;
float mossMask = smoothstep(0.38, 0.95, amount) * saturate(MossK * 4.0);
"""
TRI = SHARED + MOSSMASK + """
float dl = dot(TRI3(Det, DetSampler, Pos / (100.0 * DScale)).rgb, 0.333);
stone *= lerp(0.75, 1.2, saturate(lum * 2.2));
stone *= lerp(0.82, 1.2, saturate(dl * 3.2));
float h = Pos.z / 420.0 + (L - 0.5) * 1.6;
float band = saturate((dot(Texture2DSampleLevel(Det, DetSampler, float2(h * 0.13, 0.37), 6).rgb, 0.333) - 0.10) / 0.10);
stone *= lerp(0.78, 1.12, band);
stone *= lerp(float3(0.82, 0.88, 0.95), float3(1.02, 0.93, 0.80), L2) * 0.85;
stone *= lerp(1.0, 0.4, saturate((Wt.g - 0.5) * 2.4));
stone *= lerp(1.0, 0.62, Wt.b);
float3 mo = TRI3(Moss, MossSampler, pa * 3.0).rgb * float3(0.34, 0.50, 0.50) * lerp(0.7, 1.25, L2);
return lerp(stone, mo, mossMask);
"""
NOR = SHARED + """
#define N3(P) (Texture2DSample(RockN, RockNSampler, P).rg * 2.0 - 1.0)
#define M3(P) (Texture2DSample(MacN, MacNSampler, P).rg * 2.0 - 1.0)
float3 pm = Pos / 1500.0;
float2 ax = lerp(N3(pa.yz), N3(pb.yz), patchy) + M3(pm.yz) * 0.5;
float2 ay = lerp(N3(pa.xz), N3(pb.xz), patchy) + M3(pm.xz) * 0.5;
float2 az = lerp(N3(pa.xy), N3(pb.xy), patchy) + M3(pm.xy) * 0.5;
return normalize(n + (float3(0, ax) * w.x + float3(ay.x, 0, ay.y) * w.y + float3(az, 0) * w.z) * 0.9);
"""
ROUGH = SHARED + MOSSMASK + """
return lerp(lerp(0.86, 0.4, Wt.b), 0.95, mossMask);
"""
F3 = unreal.CustomMaterialOutputType.CMOT_FLOAT3
F1 = unreal.CustomMaterialOutputType.CMOT_FLOAT1
c_col = custom(TRI, ["Rock", "Det", "Moss", "Pos", "N", "VC", "Scale", "DScale", "MossK", "UseVC"], F3, -600, -200, "Rock v3: colour")
c_nor = custom(NOR, ["RockN", "MacN", "Det", "Pos", "N", "VC", "Scale", "UseVC"], F3, -600, 200, "Rock v3: bumps (world)")
c_rgh = custom(ROUGH, ["Rock", "Det", "Pos", "N", "VC", "Scale", "MossK", "UseVC"], F1, -600, 500, "Rock v3: roughness")

def wire(src, dst, pin, out=""):
    mel.connect_material_expressions(src, out, dst, pin)

for c, ins in ((c_col, {"Rock": rock, "Det": detail, "Moss": moss, "Pos": pos, "N": nrm, "VC": vc, "Scale": scale, "DScale": dscale, "MossK": mossk, "UseVC": usevc}),
               (c_nor, {"RockN": rockn, "MacN": macron, "Det": detail, "Pos": pos, "N": nrm, "VC": vc, "Scale": scale, "UseVC": usevc}),
               (c_rgh, {"Rock": rock, "Det": detail, "Pos": pos, "N": nrm, "VC": vc, "Scale": scale, "MossK": mossk, "UseVC": usevc})):
    for pin, src in ins.items():
        wire(src, c, pin)
mel.connect_material_property(c_col, "", unreal.MaterialProperty.MP_BASE_COLOR)
mel.connect_material_property(c_nor, "", unreal.MaterialProperty.MP_NORMAL)
mel.connect_material_property(c_rgh, "", unreal.MaterialProperty.MP_ROUGHNESS)
mel.recompile_material(mat)
log("material M_GR_SolidRock built")

# ---------------------------------------------------------------- 3. two looks
def look(name, colour, normal, scalars=None):
    p = DEST + "/" + name
    mi = unreal.load_asset(p) if eal.does_asset_exist(p) else tools.create_asset(name, DEST, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(mi, mat)
    t = unreal.load_asset(colour); tn = unreal.load_asset(normal)
    if t: mel.set_material_instance_texture_parameter_value(mi, "RockColour", t)
    if tn: mel.set_material_instance_texture_parameter_value(mi, "RockNormal", tn)
    for k, v in (scalars or {}).items():
        mel.set_material_instance_scalar_parameter_value(mi, k, v)
    mel.update_material_instance(mi)
    return mi
cliff = look("MI_GR_SolidRock_Cliff", ROCK_D, ROCK_N, {"MetresPerTile": 6.5})
island = look("MI_GR_SolidRock_Island", ROCK_D, ROCK_N, {"UseWeightMaps": 0.0, "MetresPerTile": 8.0})
bark = look("MI_GR_SolidRock_Bark", "/Game/KiteDemo/Environments/Trees/HillTree_02/T_Craghead_Oak_Tile_01_D_Tex", "/Game/KiteDemo/Environments/Trees/HillTree_02/T_Craghead_Oak_Tile_01_N_Tex", {"MetresPerTile": 1.5, "DetailMetres": 0.5, "MossAmount": 0.6})
mount = look("MI_GR_SolidRock_Mountain", first_plain("/Game/ParagonProps/Agora/Props/Textures/T_CliffRockTile_03_D", ROCK_D), ROCK_N, {"MetresPerTile": 5.0})

# put a look on each mesh; collision = the exact shape (hooks and feet hit what you see)
for n in NAMES:
    m = unreal.load_asset(DEST + "/SM_" + n)
    if not m:
        continue
    mi = bark if "Roots" in n else (mount if "Crag" in n else cliff)
    sm = m.get_editor_property("static_materials")
    for s in sm:
        s.set_editor_property("material_interface", mi)
    m.set_editor_property("static_materials", sm)
    bs = m.get_editor_property("body_setup")
    if bs:
        bs.set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    log("textured + collision: SM_" + n)

# ---------------------------------------------------------------- 4. save only the new folder
eal.save_directory(DEST, only_if_is_dirty=True, recursive=True)
log("DONE - saved " + DEST)
