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
#     cliff surface (with large-scale colour drift and fine grain on top) and Kite's moss. The rocks carry painted-in WEIGHT MAPS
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
MACRO = first_plain("/Game/Brushify/Materials/Landscape/Textures/T_Macro_NoTile", "/Game/Brushify/Materials/Landscape/Textures/Rock/T_Rock_D")
MACRO_N = first_plain("/Game/Brushify/Materials/Landscape/Textures/Rock/T_RockMacro_N", "/Game/Brushify/Materials/Landscape/Textures/Cliffs/T_CliffSurface_N")
rock = tex_param("RockColour", ROCK_D, -1400, -300)
rockn = tex_param("RockNormal", ROCK_N, -1400, 0, True)
detail = tex_param("DetailColour", DETAIL, -1600, -300)
macro = tex_param("MacroVariation", MACRO, -1600, 0)
macron = tex_param("MacroNormal", MACRO_N, -1600, 300, True)
moss = tex_param("MossColour", "/Game/KiteDemo/Environments/GroundTiles/Grass/T_ground_Moss_D", -1400, 300)
scale = scalar("MetresPerTile", 3.5, -1400, 550)        # the cliff photo repeats every 3.5 m
dscale = scalar("DetailMetres", 0.9, -1600, 550)        # fine grain every 0.9 m
mossk = scalar("MossAmount", 1.0, -1400, 650)
usevc = scalar("UseWeightMaps", 1.0, -1400, 1050)   # 1 = our rocks' painted weight maps, 0 = work moss out from facing up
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

# Triplanar = look up the photo three times (from the side, the front and above) and blend
# by which way the surface faces. Units: world position is in cm, so /100 = metres.
# Three scales of variation, like real stone: MACRO (whole-cliff colour and brightness drift,
# so no two areas match), the tileable CLIFF photo, and fine DETAIL grain up close.
# Moss grows where the weight map says, broken up by the stone's own grain; wet areas go
# dark and glossy; cracks go dark.
TRI = """
float3 n = normalize(N);
float3 Wt = lerp(float3(saturate((n.z - 0.45) * 2.2), 0.15, 0.1), VC.rgb, UseVC);
float3 w = pow(abs(n), 6.0); w /= (w.x + w.y + w.z);
float3 p = Pos / (100.0 * Scale);
float3 q = Pos / (100.0 * DScale);
float3 stone = Texture2DSample(Rock, RockSampler, p.yz).rgb * w.x + Texture2DSample(Rock, RockSampler, p.xz).rgb * w.y + Texture2DSample(Rock, RockSampler, p.xy).rgb * w.z;
float3 det = Texture2DSample(Det, DetSampler, q.yz).rgb * w.x + Texture2DSample(Det, DetSampler, q.xz).rgb * w.y + Texture2DSample(Det, DetSampler, q.xy).rgb * w.z;
float dl = dot(det, float3(0.333, 0.333, 0.333));
stone *= lerp(0.78, 1.22, saturate(dl * 1.6));
float m1 = Texture2DSample(Mac, MacSampler, Pos.xy / 4000.0).r;
float m2 = Texture2DSample(Mac, MacSampler, Pos.yz / 2600.0 + 0.37).g;
float mac = m1 * 0.6 + m2 * 0.4;
stone *= lerp(0.7, 1.18, mac);
stone *= lerp(float3(0.97, 0.98, 1.03), float3(1.05, 1.0, 0.92), m2);
stone *= lerp(1.0, 0.4, Wt.g);
stone *= lerp(1.0, 0.58, Wt.b);
float3 mo = Texture2DSample(Moss, MossSampler, p.xy * 2.5).rgb * w.z + Texture2DSample(Moss, MossSampler, p.yz * 2.5).rgb * w.x + Texture2DSample(Moss, MossSampler, p.xz * 2.5).rgb * w.y;
float mossMask = saturate((Wt.r * MossK * saturate(n.z * 1.6 + 0.35) - (1.0 - dl) * 0.45) * 2.2);
return lerp(stone, mo * 0.75, mossMask);
"""
NOR = """
float3 n = normalize(N);
float3 w = pow(abs(n), 6.0); w /= (w.x + w.y + w.z);
float3 p = Pos / (100.0 * Scale);
float2 ax = Texture2DSample(RockN, RockNSampler, p.yz).rg * 2 - 1;
float2 ay = Texture2DSample(RockN, RockNSampler, p.xz).rg * 2 - 1;
float2 az = Texture2DSample(RockN, RockNSampler, p.xy).rg * 2 - 1;
float3 pm = Pos / 1500.0;
float2 bx = Texture2DSample(MacN, MacNSampler, pm.yz).rg * 2 - 1;
float2 by = Texture2DSample(MacN, MacNSampler, pm.xz).rg * 2 - 1;
float2 bz = Texture2DSample(MacN, MacNSampler, pm.xy).rg * 2 - 1;
float3 nx = float3(0, ax.x + bx.x * 0.5, ax.y + bx.y * 0.5);
float3 ny = float3(ay.x + by.x * 0.5, 0, ay.y + by.y * 0.5);
float3 nz = float3(az.x + bz.x * 0.5, az.y + bz.y * 0.5, 0);
return normalize(n + (nx * w.x + ny * w.y + nz * w.z) * 0.9);
"""
ROUGH = """
float3 n = normalize(N);
float3 Wt = lerp(float3(saturate((n.z - 0.45) * 2.2), 0.15, 0.1), VC.rgb, UseVC);
return lerp(lerp(0.84, 0.32, Wt.b), 0.95, saturate(Wt.r * MossK * saturate(n.z * 1.6 + 0.35)));
"""
F3 = unreal.CustomMaterialOutputType.CMOT_FLOAT3
F1 = unreal.CustomMaterialOutputType.CMOT_FLOAT1
c_col = custom(TRI, ["Rock", "Det", "Mac", "Moss", "Pos", "N", "VC", "Scale", "DScale", "MossK", "UseVC"], F3, -600, -200, "Triplanar rock: macro + cliff + detail + moss")
c_nor = custom(NOR, ["RockN", "MacN", "Pos", "N", "Scale"], F3, -600, 200, "Triplanar rock normal (world)")
c_rgh = custom(ROUGH, ["VC", "N", "MossK", "UseVC"], F1, -600, 500, "Roughness")

def wire(src, dst, pin, out=""):
    mel.connect_material_expressions(src, out, dst, pin)

for c, ins in ((c_col, {"Rock": rock, "Det": detail, "Mac": macro, "Moss": moss, "Pos": pos, "N": nrm, "VC": vc, "Scale": scale, "DScale": dscale, "MossK": mossk, "UseVC": usevc}),
               (c_nor, {"RockN": rockn, "MacN": macron, "Pos": pos, "N": nrm, "Scale": scale}),
               (c_rgh, {"VC": vc, "N": nrm, "MossK": mossk, "UseVC": usevc})):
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
cliff = look("MI_GR_SolidRock_Cliff", ROCK_D, ROCK_N)
island = look("MI_GR_SolidRock_Island", ROCK_D, ROCK_N, {"UseWeightMaps": 0.0, "MetresPerTile": 5.0})
bark = look("MI_GR_SolidRock_Bark", "/Game/KiteDemo/Environments/Trees/HillTree_02/T_Craghead_Oak_Tile_01_D_Tex", "/Game/KiteDemo/Environments/Trees/HillTree_02/T_Craghead_Oak_Tile_01_N_Tex", {"MetresPerTile": 1.5, "DetailMetres": 0.5, "MossAmount": 0.6})
mount = look("MI_GR_SolidRock_Mountain", first_plain("/Game/ParagonProps/Agora/Props/Textures/T_CliffRockTile_03_D", ROCK_D), ROCK_N, {"MetresPerTile": 4.5})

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
