# =====================================================================================
#  showcase_5_overgrown.py  -  L_Hub rebuilt: a colossal overgrown tower lost in the clouds, and a great portal
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/showcase_5_overgrown.py").read())
# =====================================================================================
#  1. brings in the pieces from Art/Overgrown (skipped when they are already in)
#  2. makes their materials: ivy, bark, old stone, glowing signs, the portal's light, and the clouds
#  3. rebuilds L_Hub using the parts of showcase_2_hub.py, with the new tower, portal, caves and plants
#  4. lays the camera walk that "gr.Film Hub 26" follows
#  Set BRING = True first to import the models again after changing them.
# =====================================================================================
import unreal, math, random, time, traceback
_P = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); _B = globals().get("BRING", False); BRING = False
exec(open(_P + "Scripts/showcase_2_hub.py").read().split("SHOTS = [")[0])            # reuse sky, island, mesh, ground, beast ...
LOG = OUT + "log_5.txt"; open(LOG, "w").write("started %s\n" % time.ctime())
eal, mel, at = unreal.EditorAssetLibrary, unreal.MaterialEditingLibrary, unreal.AssetToolsHelpers.get_asset_tools()
OG, SR, HS = "/Game/GrappleRunner/Overgrown/", "/Game/GrappleRunner/SolidRocks/", "/Game/GrappleRunner/Halfsong/"
MP, CT = unreal.MaterialProperty, unreal.CustomMaterialOutputType
TX, TK = 100000, 3.7                                             # tower: how far away, how many times bigger than the kit

# ---- materials -------------------------------------------------------------------------
def fresh(name, **props):
    if eal.does_asset_exist(OG + name): m = unreal.load_asset(OG + name); mel.delete_all_material_expressions(m)
    else: m = at.create_asset(name, OG[:-1], unreal.Material, unreal.MaterialFactoryNew())
    for k, v in props.items(): put(m, k, v)
    return m
def node(m, c, **props):
    e = mel.create_material_expression(m, getattr(unreal, "MaterialExpression" + c), -500, 0)
    for k, v in props.items(): put(e, k, v)
    return e
def code(m, text, kind, **ins):
    c = node(m, "Custom", code=text, output_type=kind); a = []
    for k in ins: i = unreal.CustomInput(); i.set_editor_property("input_name", k); a.append(i)
    c.set_editor_property("inputs", a)
    for k, (e, o) in ins.items(): mel.connect_material_expressions(e, o, c, k)
    return c
def done(m): mel.recompile_material(m); eal.save_loaded_asset(m); return m
NOISE = """
struct F { float h(float3 p){ p = frac(p * 0.3183099 + 0.1); p *= 17.0; return frac(p.x * p.y * p.z * (p.x + p.y + p.z)); }
 float n(float3 x){ float3 i = floor(x), f = frac(x); f = f * f * (3 - 2 * f);
  return lerp(lerp(lerp(h(i), h(i + float3(1,0,0)), f.x), lerp(h(i + float3(0,1,0)), h(i + float3(1,1,0)), f.x), f.y), lerp(lerp(h(i + float3(0,0,1)), h(i + float3(1,0,1)), f.x), lerp(h(i + float3(0,1,1)), h(i + float3(1,1,1)), f.x), f.y), f.z); }
 float b(float3 p, int o){ float a = 0.5, s = 0; for (int i = 0; i < o; i++){ s += a * n(p); p = p * 2.03 + 7.1; a *= 0.5; } return s; } } N;
"""
def clouds_like(name, tx, ty):
    # THE CLOUDS: one cloud layer with two parts. A sea far below the land, and a bank high up that always wraps the tower.
    m = fresh(name, material_domain=unreal.MaterialDomain.MD_VOLUME, blend_mode=unreal.BlendMode.BLEND_ADDITIVE, used_with_volumetric_cloud=True); t = node(m, "Time"); p = node(m, "WorldPosition")
    e = code(m, NOISE + """float3 q = P / 100.0; q.x += T * 5.0; float z = P.z / 100.0;                                 // metres; the clouds drift 5 m a second
float far = length(P.xy - float2(%d, %d)) / 100.0; float big = N.b(q / 900.0, 3);
float sea = smoothstep(-1900, -1500, z) * smoothstep(-380, -900, z + 420 * N.n(q / 380.0 + 5.0)) * smoothstep(0.33, 0.54, big);
float bank = smoothstep(560, 860, z + 380 * (N.n(q / 300.0) - 0.35)) * smoothstep(1700, 1250, z); float ring = smoothstep(900, 300, far + 420 * (N.n(q / 330.0 + 2.0) - 0.5)); float cover = max(ring, smoothstep(0.56, 0.70, big) * 0.8); bank *= cover;
float d = max(sea, bank); if (d < 0.01) return 0; float fine = N.b(q / 170.0 + 3.0, 5); d = saturate(d * 1.45 - (1 - smoothstep(0.28, 0.66, fine)) * 1.15); return d * 0.02;""" % (tx, ty), CT.CMOT_FLOAT1, P=(p, ""), T=(t, ""))
    a = node(m, "Constant3Vector", constant=unreal.LinearColor(.97, .97, .98, 1)); mel.connect_material_property(a, "", MP.MP_BASE_COLOR); mel.connect_material_property(e, "", MP.MP_SUBSURFACE_COLOR); done(m)
def materials():
    m = fresh("M_GR_Ivy", two_sided=True, shading_model=unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE, used_with_nanite=True)      # each leaf carries its own green
    vc = node(m, "VertexColor"); mel.connect_material_property(vc, "", MP.MP_BASE_COLOR); s = code(m, "return C * float3(0.9, 1.0, 0.45) * 0.8;", CT.CMOT_FLOAT3, C=(vc, "")); mel.connect_material_property(s, "", MP.MP_SUBSURFACE_COLOR)
    r = node(m, "Constant", r=.62); mel.connect_material_property(r, "", MP.MP_ROUGHNESS); r = node(m, "Constant", r=.25); mel.connect_material_property(r, "", MP.MP_SPECULAR); done(m)
    # the tower's ivy: the same leaves, but deeper and less even, in big drifts of old and new growth
    m = fresh("M_GR_IvyTower", two_sided=True, shading_model=unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE, used_with_nanite=True); vc = node(m, "VertexColor"); p = node(m, "WorldPosition")
    b = code(m, NOISE + "float g = N.b(P / 5200.0, 3); float h = N.b(P / 900.0 + 9.0, 2); return C * lerp(float3(0.30, 0.36, 0.42), float3(0.85, 0.72, 0.60), smoothstep(0.25, 0.65, g)) * lerp(0.55, 1.15, h);", CT.CMOT_FLOAT3, C=(vc, ""), P=(p, ""))
    mel.connect_material_property(b, "", MP.MP_BASE_COLOR); s = code(m, "return B * 0.45;", CT.CMOT_FLOAT3, B=(b, "")); mel.connect_material_property(s, "", MP.MP_SUBSURFACE_COLOR); r = node(m, "Constant", r=.8); mel.connect_material_property(r, "", MP.MP_ROUGHNESS); r = node(m, "Constant", r=.12); mel.connect_material_property(r, "", MP.MP_SPECULAR); done(m)
    m = fresh("M_GR_Signs", shading_model=unreal.MaterialShadingModel.MSM_UNLIT, used_with_nanite=True); t = node(m, "Time"); p = node(m, "WorldPosition")   # the signs breathe slowly, one after another
    e = code(m, "return float3(0.25, 0.85, 1.0) * (5.0 + 3.5 * sin(T * 1.3 + atan2(P.z - 1600, P.y) * 3.0));", CT.CMOT_FLOAT3, T=(t, ""), P=(p, "")); mel.connect_material_property(e, "", MP.MP_EMISSIVE_COLOR); done(m)
    m = fresh("M_GR_PortalLight", two_sided=True, shading_model=unreal.MaterialShadingModel.MSM_UNLIT, blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT); t = node(m, "Time"); u = node(m, "TextureCoordinate")
    e = code(m, NOISE + """float2 q = (UV - 0.5) * 2.0; float r = length(q); float a = atan2(q.y, q.x);
float s = a + 2.6 * log(r + 0.05) + T * 0.35; float2 d = float2(cos(s), sin(s)) * r;                     // everything turns, faster towards the middle
float w = N.b(float3(d * 3.2, T * 0.12), 5); float w2 = N.b(float3(d * 7.0 + w * 2.0, T * 0.2 + 5.0), 4);
float veil = smoothstep(0.38, 0.72, w); float line1 = pow(saturate(1 - abs(w2 - 0.48) * 9.0), 3.0); float rim = smoothstep(0.55, 1.0, r);
float stars = pow(N.n(float3(d * 60.0, T * 0.6)), 24.0) * 6.0; float3 c = lerp(float3(0.05, 0.35, 0.85), float3(0.45, 1.0, 0.95), veil);
c = c * (0.5 + 1.6 * veil) + float3(0.7, 0.95, 1.0) * (line1 * 1.6 + stars) + float3(0.3, 0.9, 1.0) * pow(rim, 3.0) * 5.0;
float o = saturate(0.10 + 0.38 * veil * (0.35 + r) + line1 * 0.35 + stars * 0.5 + pow(rim, 2.0) * 0.75) * smoothstep(1.0, 0.985, r); return float4(c, o);""", CT.CMOT_FLOAT4, UV=(u, ""), T=(t, ""))
    k = node(m, "ComponentMask", r=True, g=True, b=True, a=False); mel.connect_material_expressions(e, "", k, ""); mel.connect_material_property(k, "", MP.MP_EMISSIVE_COLOR)
    k = node(m, "ComponentMask", r=False, g=False, b=False, a=True); mel.connect_material_expressions(e, "", k, ""); mel.connect_material_property(k, "", MP.MP_OPACITY); done(m)
    clouds_like("M_GR_Clouds", TX, TY)
    par = unreal.load_asset(SR + "M_GR_SolidRock"); cl = unreal.load_asset(SR + "MI_GR_SolidRock_Cliff"); bk = unreal.load_asset(SR + "MI_GR_SolidRock_Bark")
    for n, src, kv in (("MI_GR_TowerStone", cl, dict(UseWeightMaps=0, MetresPerTile=34, DetailMetres=6, MossAmount=.8)), ("MI_GR_IslandRock", cl, dict(UseWeightMaps=0, MetresPerTile=24, DetailMetres=4, MossAmount=1)), ("MI_GR_PillarStone", cl, dict(UseWeightMaps=0, MetresPerTile=5, DetailMetres=1, MossAmount=.8)), ("MI_GR_OldStone", cl, dict(UseWeightMaps=1, MetresPerTile=3.6, DetailMetres=.7, MossAmount=.9)), ("MI_GR_GiantRoot", bk, dict(UseWeightMaps=1, MetresPerTile=19, DetailMetres=4, MossAmount=.85)), ("MI_GR_PortalRoot", bk, dict(UseWeightMaps=1, MetresPerTile=1.6, DetailMetres=.5, MossAmount=.7))):
        mi = unreal.load_asset(OG + n) if eal.does_asset_exist(OG + n) else at.create_asset(n, OG[:-1], unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew()); mel.set_material_instance_parent(mi, par)
        for tp in ("RockColour", "RockNormal"): mel.set_material_instance_texture_parameter_value(mi, tp, mel.get_material_instance_texture_parameter_value(src, tp))
        for k, v in kv.items(): mel.set_material_instance_scalar_parameter_value(mi, k, float(v))
        mel.update_material_instance(mi); eal.save_loaded_asset(mi)
    put(par, "used_with_nanite", True); note("materials made")
USES = dict(TowerRoots="MI_GR_GiantRoot", TowerLeaves="M_GR_IvyTower", Portal="MI_GR_OldStone", PortalSteps="MI_GR_OldStone", PortalGlyphs="M_GR_Signs", PortalRoots="MI_GR_PortalRoot", PortalLeaves="M_GR_Ivy")
def bring_og(n):
    if eal.does_asset_exist(OG + "SM_GR_" + n) and not _B: return
    t = unreal.AssetImportTask(); t.filename = _P + "Art/Overgrown/SM_GR_%s.fbx" % n; t.destination_path = OG[:-1]; t.automated = t.replace_existing = True; t.save = False
    ui = unreal.FbxImportUI(); ui.import_mesh = True; ui.import_materials = ui.import_textures = ui.import_as_skeletal = False; d = ui.static_mesh_import_data
    d.combine_meshes = True; d.generate_lightmap_u_vs = False; d.auto_generate_collision = False; d.vertex_color_import_option = unreal.VertexColorImportOption.REPLACE; d.build_nanite = True; d.normal_import_method = unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS
    t.options = ui; at.import_asset_tasks([t]); m = unreal.load_asset(OG + "SM_GR_" + n); q = m.static_materials
    for s in q: s.set_editor_property("material_interface", unreal.load_asset(OG + USES[n]))
    m.set_editor_property("static_materials", q); ns = m.get_editor_property("nanite_settings"); put(ns, "enabled", True)
    if "Leaves" in n and hasattr(unreal, "NaniteShapePreservation"): put(ns, "shape_preservation", unreal.NaniteShapePreservation.PRESERVE_AREA)   # far leaves grow a little as they thin out, so ivy never goes bald
    m.set_editor_property("nanite_settings", ns); m.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE); eal.save_loaded_asset(m); b = m.get_bounding_box(); note("%s in: z %.0f to %.0f m, y %.0f to %.0f" % (n, b.min.z / 100, b.max.z / 100, b.min.y / 100, b.max.y / 100))

_mesh = mesh
def mesh(path, *a, **k):
    """As in script 2, but our own pieces always get their material here: the importer leaves Unreal's grey grid on them."""
    q = _mesh(path, *a, **k); n = path.split("SM_GR_")[-1]
    if q and path.startswith(OG): paint(q, unreal.load_asset(OG + USES[n]))
    return q
# ---- the level --------------------------------------------------------------------------
SIDE = [(4000, -19500, -1800, 9000), (6000, 21000, 1200, 11000), (26000, -24000, 5000, 12000), (30000, 26000, -2500, 14000), (47000, -41000, 9000, 15000), (45000, 43000, 6000, 15000), (-13000, -9000, 2600, 3600), (17000, 11500, 6200, 3000)]
HOPS = [(11800, -2400, 200, 3400), (17500, 2400, 1300, 4200), (24000, -1800, 2300, 5200), (31500, 3000, 3200, 4600), (39000, -2500, 4000, 6000)]
def paint(a, mi):
    c = a.static_mesh_component; [c.set_material(i, mi) for i in range(c.get_num_materials())]; return a
def land():
    mi = unreal.load_asset(OG + "MI_GR_IslandRock"); island(1, 0, 0, 0, 17500, 20)
    for i, (x, y, z, w) in enumerate(HOPS + SIDE): island(1 + (i * 3 + 1) % 4, x, y, z, w, i * 77)
    island(2, TX, TY, 4200, 98000, 40)
    for i in range(22):
        a = i * 2.4; r = 36000 + (i * 7919) % 17000
        if math.cos(a) < -.2 and abs(math.sin(a) * r) < 24000: continue      # keep the view from the plaza to the tower clear
        island(1 + i % 4, TX + math.cos(a) * r, TY + math.sin(a) * r, 15000 + i * 3300, 7000 + (i * 1733) % 8000, i * 50)   # broken land held round the tower, higher and higher
    for a in asub.get_all_level_actors(): a.get_actor_label().startswith("Island") and paint(a, mi)
def tower(tx=None, ty=None, low=4200):
    TX, TY = (100000, 0) if tx is None else (tx, ty)
    st = unreal.load_asset(OG + "MI_GR_TowerStone"); z = 3000.0; k = TK
    z0 = low - 3300 * k
    for tier in range(3):                                       # three stacked lengths: the third is already deep in the cloud
        for yaw in (90, 270):
            for n in ("Dusk_Spire_Bottom", "Dusk_Spire_Top"):      # (the kit's Back and Gate pieces are bare slabs in front of the roots: left out)
                a = mesh(DU + n, V(TX, TY, z0 + 3000 * k), yaw + tier * 180, k, "Tower " + n); a and paint(a, st)
        for n in ("TowerRoots", "TowerLeaves"): mesh(OG + "SM_GR_" + n, V(TX, TY, z0), tier * 180, k, "Tower " + n)
        z0 += (32600 - 3300 - 800) * k * (1 if tier == 0 else .93); k *= .93; z0 += 3300 * k * (0 if tier else 0)
def portal():
    x, z = 5900, CAMS["z"] - 25; CAMS["px"] = x
    for n in ("Portal", "PortalSteps", "PortalGlyphs", "PortalRoots", "PortalLeaves"): mesh(OG + "SM_GR_" + n, V(x, 0, z), 0, 1.0, "Gate " + n)
    d = mesh("/Engine/BasicShapes/Plane", V(x, 0, z + 1700), 90, V(23.4, 23.4, 1)); d.set_actor_rotation(unreal.Rotator(roll=90, pitch=0, yaw=90), False); d.set_actor_label("Gate light"); paint(d, unreal.load_asset(OG + "M_GR_PortalLight")); d.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); put(d.static_mesh_component, "cast_shadow", False)
    for s in (-1, 1):
        l = asub.spawn_actor_from_class(unreal.PointLight, V(x + s * 500, 0, z + 1500)); c = l.light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity_units(unreal.LightUnits.CANDELAS); c.set_intensity(900.0); c.set_light_color(unreal.LinearColor(.35, .85, 1, 1)); c.set_attenuation_radius(5200.0); put(c, "source_radius", 600.0); l.set_actor_label("Gate glow")
def plaza():
    p, _ = ground(0, 0); z = p.z if p else 0; note("plaza ground at %.0f" % z); CAMS["z"] = z; st = unreal.load_asset(OG + "MI_GR_PillarStone")
    mesh(AG + "Core_Floor_Ring_3", V(0, 0, z - 45), 0, 1.0, "Plaza ring"); f = mesh(DN + "Dawn_Turret_Floor_01", V(0, 0, z - 5), 0, 1.0, "Plaza floor")
    for i in range(8):
        a = math.radians(i * 45 + 22.5); s = asub.spawn_actor_from_class(unreal.PlayerStart, V(math.cos(a) * 900, math.sin(a) * 900, z + 260), R(0, i * 45 + 202.5)); s.set_actor_label("Spawn %d" % (i + 1))
        if i in (0, 3, 7): continue                                # leave the way to the gate open
        x, y = math.cos(a) * 3000, math.sin(a) * 3000; g, _ = ground(x, y); q = g and mesh(DN + ("DawnSide_Pillar" if i % 2 else "Dawn_Gate_Pillar"), V(x, y, g.z - 40), i * 45 + 22.5, .55, "Plaza pillar"); q and paint(q, st)
    for s in (-1, 1): mesh("/Game/InfinityBladeGrassLands/Environments/Plains/Env_Plains_Statues/StaticMesh/SM_Plains_Man_Statue_01", V(3500, s * 1750, z - 20), 180, 2.2, "Statue")
def green():
    K = "/Game/KiteDemo/Environments/"; BF = "/Game/Brushify/Meshes/Foliage/Bushes/"; n = 0
    G = [(K + "Foliage/Grass/FieldGrass/SM_FieldGrass_01", 1.0, 340), ("/Game/PN_Fern/Meshes/fern_06_06", 1.2, 34), ("/Game/PN_Fern/Meshes/fern_02_03", 1.2, 34), (K + "Foliage/Flowers/Buttercup/SM_Buttercup_Patch_01", 1.2, 40), (K + "Foliage/Flowers/FieldScabious/SM_FieldScabious_01", 1.3, 50), (K + "Foliage/Flowers/Yarrow/SM_Yarrow", 1.3, 30), (BF + "GenericBush/S_GenericBush_Medium", 1.0, 16), (BF + "MoorlandHeather/S_MoorlandHeather_Purple_01", 1.0, 22)]
    for i, (x, y, zz, w) in enumerate([(0, 0, 0, 17500)] + HOPS + SIDE):
        hub = w == 17500
        for _ in range(9 if hub else (6 if w > 8000 else 2)):    # broad hill trees, sized to the island
            a, r = random.random() * 6.28, (.27 + .13 * random.random()) * w; q, nn = ground(x + math.cos(a) * r, y + math.sin(a) * r)
            if q and nn.z > .75 and abs(q.z - zz) < w * .2 and not (hub and abs(q.y) < 2600 and q.x > -1500): mesh(K + "Trees/HillTree_Tall_02/HillTree_Tall_02", q + V(0, 0, -25), random.random() * 360, (.75 if w < 6000 else 1.25) + .5 * random.random(), "Tree"); n += 1
        for p, k, c in G:
            for _ in range(int(c * (1.0 if hub else (.30 if w > 8000 else .16)))):
                a, r = random.random() * 6.28, w * .44 * random.random() ** .5; px, py = x + math.cos(a) * r, y + math.sin(a) * r
                if hub and (px * px + py * py < 2500 ** 2 or (px > 0 and abs(py) < 1050)): continue
                q, nn = ground(px, py)
                if q and nn.z > .75 and abs(q.z - zz) < w * .2: m = mesh(p, q, random.random() * 360, k * (.8 + .7 * random.random()), "Plant"); m and m.static_mesh_component.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); n += 1
    note("plants: %d" % n)
def caves():
    for n, x, y, z, yaw, k in (("Arch", 21500, 8200, 2600, -10, 1.6), ("Fork", 28500, -12500, 1500, 25, 1.7), ("Cavern", 40000, 17500, 3500, -30, 1.8), ("SBend", 15000, -13500, 3600, 40, 1.2)): mesh(SR + "SM_GR_Cave_" + n, V(x, y, z), yaw, k, "Cave " + n)
def beasts():
    life()
    for a in asub.get_all_level_actors():
        if a.get_actor_label() == "Waterfall": asub.destroy_actor(a)
        elif a.get_actor_label() == "Halfsong":
            a.set_actor_location(V(27000, -9000, 9500), False, True); c = a.skeletal_mesh_component; sk = unreal.load_asset(HS + "SK_Halfsong"); ms = sk.get_editor_property("materials")
            for i, s in enumerate(ms): m = unreal.load_asset(HS + str(s.get_editor_property("material_slot_name"))); s.set_editor_property("material_interface", m); c.set_material(i, m)
            sk.set_editor_property("materials", ms); eal.save_loaded_asset(sk)
    H = unreal.load_asset("/Game/Brushify/Maps/FloatingIslands/PFX/NS_WaterFall_Huge"); L = unreal.load_asset("/Game/Brushify/Maps/FloatingIslands/PFX/NS_WaterFall_Large")
    for i, (x, y, z, w) in enumerate(HOPS + SIDE):
        if w < 5000: continue
        q, _ = ground(x - w * .36, y + w * .1 * (-1) ** i); q and asub.spawn_actor_from_object(L, q + V(-150, 0, -150), R()).set_actor_label("Waterfall")
    for i in range(7): a = math.radians(125 + i * 18); q, _ = ground(TX + math.cos(a) * 44500, math.sin(a) * 44500); q and asub.spawn_actor_from_object(H, q + V(0, 0, -200), R(0, math.degrees(a))).set_actor_label("Waterfall")
def clouds():
    for a in asub.get_all_level_actors():
        if isinstance(a, unreal.VolumetricCloud):
            k = a.get_component_by_class(unreal.VolumetricCloudComponent); put(k, "layer_bottom_altitude", .35); put(k, "layer_height", 3.7); put(k, "material", unreal.load_asset(OG + "M_GR_Clouds")); put(k, "view_sample_count_scale", 3.0); put(k, "tracing_max_distance", 40.0); put(k, "shadow_view_sample_count_scale", 1.0); put(k, "sky_light_cloud_bottom_occlusion", .3)
        elif isinstance(a, unreal.SkyLight): a.light_component.set_intensity(1.9)
        elif isinstance(a, unreal.ExponentialHeightFog): put(a.component, "fog_density", .0035); put(a.component, "fog_max_opacity", .4); put(a.component, "start_distance", 15000.0)
        elif isinstance(a, unreal.DirectionalLight):
            a.light_component.set_light_color(unreal.LinearColor(1, .95, .86, 1)); a.light_component.set_intensity(10.5); a.set_actor_rotation(R(-37, 58), False)       # late sun from behind the player's left shoulder, so tower and gate are lit
WALK = [((-3600, 900, 175), (5900, 0, 2300)), ((-2300, 700, 170), (27000, -9000, 9500)), ((-900, 350, 230), (9000, -2500, 4800)), ((500, 100, 230), (5900, 0, 2600)), ((2000, 0, 175), (5900, 0, 3000)), ((3300, 0, 180), (5900, 0, 2000)), ((4400, 0, 480), (5900, 0, 1500)), ((5500, 0, 745), (12000, 0, 2100)), ((6100, 0, 745), (60000, 0, 24000)), ((6700, 0, 740), (80000, 0, 44000))]
def cams():
    z = CAMS["z"]
    for i, (p, q) in enumerate(WALK): a = V(p[0], p[1], p[2] + z); b = V(q[0], q[1], q[2] + z); t = asub.spawn_actor_from_class(unreal.TargetPoint, a, unreal.MathLibrary.find_look_at_rotation(a, b)); t.set_actor_label("Walk %02d" % i); t.tags = ["GRFilm_Hub_%02d" % i]
    for n, a, b, f in (("arrive", (-3900, 1500, 260), (24000, 0, 9500), 82), ("gate", (1500, -900, 180), (5900, 0, 1900), 80), ("tower", (12000, -21000, 7000), (80000, 0, 26000), 75), ("above", (-19000, -13000, 9500), (22000, 1500, 5000), 65), ("dragon", (19000, -17000, 7500), (27500, -8500, 9500), 60)):
        p, q = V(a[0], a[1], a[2] + z), V(*b); c = asub.spawn_actor_from_class(unreal.CameraActor, p, unreal.MathLibrary.find_look_at_rotation(p, q)); c.camera_component.set_field_of_view(f); c.set_actor_label("Cam " + n)
    lsub.save_current_level(); note("level saved")
S5 = [] if globals().get("PARTS_ONLY") else [(3, materials)] + [(3, lambda n=n: bring_og(n)) for n in USES] + [(3, new_level), (5, sky), (3, land), (5, clouds), (5, tower), (5, plaza), (3, portal), (3, caves), (5, green), (3, beasts), (5, cams), (5, lambda: note("READY FOR PICTURES"))]
st5 = {"i": 0, "w": 3, "b": False}
def tick5(dt):
    if st5["b"]: return
    st5["b"] = True
    try:
        if st5["i"] >= len(S5): unreal.unregister_slate_post_tick_callback(st5["h"]); return
        if st5["w"] > 0: st5["w"] -= 1; return
        try: S5[st5["i"]][1]()
        except Exception: note("FAIL step %d\n%s" % (st5["i"], traceback.format_exc()))
        st5["i"] += 1
        if st5["i"] >= len(S5): unreal.unregister_slate_post_tick_callback(st5["h"]); return
        st5["w"] = S5[st5["i"]][0]
    finally: st5["b"] = False
st5["h"] = unreal.register_slate_post_tick_callback(tick5); note("running")
