# =====================================================================================
#  realism_pass2.py  -  second look pass: REPLACE (not just hide) the cartoon scenery,
#  and give L_Endless a real sky. Run in the editor's Python box (full path + Enter).
#  It runs realism_pass.py first, so it works on a freshly opened level too.
# =====================================================================================
#  WHAT IT DOES (plain English)
#  1. SKY: the level had no sky at all (only fog colour). Adds Brushify's sky dome with a
#     photographed afternoon sky (real clouds), made huge so you never reach its edge.
#  2. GRASS: Kite Demo field grass, recoloured greener (a new material instance, nothing
#     overwritten), with mixed heights: mostly short, some knee-high, a few tall tufts.
#  3. DENSE PLANTS BACK: every spot the cartoon pieces stood on gets a real plant instead:
#     cartoon flower clumps -> real buttercups / yarrow / field scabious; blue flowers ->
#     heather; cartoon bushes -> photoscanned ferns; cartoon stones -> scanned river rocks;
#     cartoon trees -> European Beech trees.
#  4. ROCKS: Brushify's spiky cliffs, spike "roots", cone stalactites and untextured white
#     rocks (and any Megascans open-shell scans) are swapped for OUR SOLID pieces made in
#     Blender (Art/Caves), hanging ones top-aligned, standing ones bottom-aligned. The island
#     bodies get real scanned stone wrapped on (import_solid_rocks.py must have run first).
#  NOTHING IS SAVED until you press Ctrl+S. Close without saving = all undone.
#  New assets made (only added, never overwriting): /Game/GrappleRunner/Look/MI_GR_*.
# =====================================================================================
import random
import unreal

exec(open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Scripts/realism_pass.py").read())   # pass 1 first

random.seed(20)
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
mel = unreal.MaterialEditingLibrary
tools = unreal.AssetToolsHelpers.get_asset_tools()
LOOK = "/Game/GrappleRunner/Look"
rep = []

def say(m):
    rep.append(m)
    unreal.log("REALISM2: " + m)

def load(p):
    a = unreal.load_asset(p)
    if not a:
        say("MISSING " + p)
    return a

def make_mi(name, parent):
    """A new material instance (a recoloured copy that points at the original)."""
    path = LOOK + "/" + name
    if unreal.EditorAssetLibrary.does_asset_exist(path):
        return unreal.load_asset(path)
    mi = tools.create_asset(name, LOOK, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    mel.set_material_instance_parent(mi, parent)
    return mi

def size_of(m):
    b = m.get_bounding_box()
    return b.max - b.min, (b.max + b.min) * 0.5

# ---------------------------------------------------------------- 1. the sky
dome_mesh = load("/Game/Brushify/Materials/Sky/S_Skydome")
sky_mat = load("/Game/Brushify/Materials/Sky/M_SkyHDR")
sky_tex = load("/Game/Brushify/Materials/Sky/T_Skydome_Afternoon")
if dome_mesh and sky_mat and sky_tex:
    mi = make_mi("MI_GR_Sky_Afternoon", sky_mat)
    mel.set_material_instance_texture_parameter_value(mi, "SkyTexture", sky_tex)
    mel.set_material_instance_scalar_parameter_value(mi, "SkyMultiplier", 1.0)
    mel.set_material_instance_scalar_parameter_value(mi, "Desaturation", 0.0)
    mel.update_material_instance(mi)
    dome = None
    for a in asub.get_all_level_actors():
        if a.get_actor_label() == "GR_SkyDome":
            dome = a
    if not dome:
        dome = asub.spawn_actor_from_object(dome_mesh, unreal.Vector(0, 0, 0), unreal.Rotator())
        dome.set_actor_label("GR_SkyDome")
    ext, _ = size_of(dome_mesh)
    k = 3000000.0 / max(ext.x, ext.y)          # 30 km across: the run never reaches the edge
    dome.set_actor_scale3d(unreal.Vector(k, k, k))
    sm = dome.get_component_by_class(unreal.StaticMeshComponent)
    sm.set_material(0, mi)
    sm.set_cast_shadow(False)
    sm.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION)
    for a in asub.get_all_level_actors():
        if isinstance(a, unreal.SkyLight):
            kc = a.get_component_by_class(unreal.SkyLightComponent)
            try_set(kc, ["source_type"], unreal.SkyLightSourceType.SLS_CAPTURED_SCENE)
            kc.recapture_sky()
        if isinstance(a, unreal.ExponentialHeightFog):
            # fog stops before the dome so the clouds stay crisp
            try_set(a.get_component_by_class(unreal.ExponentialHeightFogComponent), ["fog_cutoff_distance"], 1200000.0)
    say("sky dome added: photographed afternoon sky, %.0f km across" % 30)

# ---------------------------------------------------------------- 2+3. plants on the nature actor
grass = load("/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/SM_FieldGrass_01")
grass_parent = load("/Game/KiteDemo/Environments/Foliage/Grass/FieldGrass/M_FieldGrass_Inst_01")
grass_mi = None
if grass_parent:
    grass_mi = make_mi("MI_GR_FieldGrass_Lush", grass_parent)
    LC = unreal.LinearColor
    # Meadow green. The 20 Dec version (0.07, 0.17, 0.02) had 8 times more green than blue and
    # looked neon lime in the sun. Real grass is much greyer: about 1.7 parts green to 1 part
    # red and 0.4 blue. The light passing THROUGH the blades ("SSS") is toned down the same way.
    mel.set_material_instance_vector_parameter_value(grass_mi, "GrassTipColor", LC(0.070, 0.115, 0.030, 1))
    mel.set_material_instance_vector_parameter_value(grass_mi, "GrassDeadColor", LC(0.045, 0.075, 0.022, 1))
    mel.set_material_instance_vector_parameter_value(grass_mi, "SubsurfaceColorTint", LC(0.065, 0.105, 0.028, 1))
    mel.set_material_instance_vector_parameter_value(grass_mi, "SSS", LC(0.045, 0.080, 0.018, 1))
    mel.set_material_instance_vector_parameter_value(grass_mi, "SSS_Bottom", LC(0.020, 0.035, 0.010, 1))
    mel.set_material_instance_scalar_parameter_value(grass_mi, "SpecularAmount", 0.15)
    mel.set_material_instance_scalar_parameter_value(grass_mi, "Roughness", 0.85)
    mel.update_material_instance(grass_mi)

# cartoon mesh name -> (real mesh, target height range in cm)
SWAP = {
    "SM_Fol_Flower_Clump_1": ("/Game/KiteDemo/Environments/Foliage/Flowers/Buttercup/SM_Buttercup_Patch_01", (25, 45)),
    "SM_Fol_Flower_Clump_2": ("/Game/KiteDemo/Environments/Foliage/Flowers/Yarrow/SM_Yarrow", (35, 65)),
    "SM_Fol_Flower_Clump_3": ("/Game/KiteDemo/Environments/Foliage/Flowers/FieldScabious/SM_FieldScabious_01", (35, 70)),
    "SM_GR_Flowers_Blue":    ("/Game/KiteDemo/Environments/Foliage/Flowers/Heather/SM_Heather_Mesh_Clumps2", (25, 50)),
    "SM_Fol_Bush_1":         ("/Game/PN_Fern/Meshes/fern_06_06", (70, 140)),
    "SM_Stone_1":            ("/Game/KiteDemo/Environments/Rocks/River_Rock_01/SM_River_Rock_01", (20, 60)),
    "SM_Stone_2":            ("/Game/KiteDemo/Environments/Rocks/Medium_Boulder_001/Medium_Boulder_001", (40, 110)),
    "SM_Tree_Broadleaf_1":   ("/Game/EuropeanBeech/Geometry/SimpleWind/SM_EuropeanBeech_Forest_01", (1100, 1600)),
    "SM_Tree_Broadleaf_2":   ("/Game/EuropeanBeech/Geometry/SimpleWind/SM_EuropeanBeech_Forest_04", (1100, 1600)),
    "SM_Tree_Birch_1":       ("/Game/EuropeanBeech/Geometry/SimpleWind/SM_EuropeanBeech_Sapling_01", (500, 800)),
    "SM_Tree_Birch_2":       ("/Game/EuropeanBeech/Geometry/SimpleWind/SM_EuropeanBeech_Forest_02", (1000, 1400)),
}

def grass_height():
    r = random.random()                     # mostly short, some knee-high, a few tall tufts
    if r < 0.6:
        return random.uniform(20, 40)
    if r < 0.9:
        return random.uniform(45, 75)
    return random.uniform(85, 130)

def refit(c, new_mesh, pick_height):
    """Put new_mesh on every spot of instanced set c, each sized to a chosen height."""
    ext, _ = size_of(new_mesh)
    h = max(1.0, ext.z)
    ts = []
    for i in range(c.get_instance_count()):
        t = c.get_instance_transform(i, False)
        if t is None:
            continue
        k = pick_height() / h
        w = k * random.uniform(0.85, 1.2)   # a little wider or narrower: no two clumps alike
        t.scale3d = unreal.Vector(w, w, k)
        r = t.rotation.rotator()            # random turn so repeats don't line up
        t.rotation = unreal.Rotator(roll=r.roll, pitch=r.pitch, yaw=random.uniform(0, 360)).quaternion()
        ts.append(t)
    c.set_editor_property("static_mesh", new_mesh)
    try:
        c.set_editor_property("override_materials", [])    # drop the cartoon paint
    except Exception:
        pass
    if ts:
        c.batch_update_instances_transforms(0, ts, False, True, True)
    c.set_visibility(True, True)
    c.set_hidden_in_game(False, True)
    return len(ts)

for a in asub.get_all_level_actors():
    if a.get_class().get_name() != "GRStylizedNature":
        continue
    for c in a.get_components_by_class(unreal.InstancedStaticMeshComponent):
        m = c.get_editor_property("static_mesh")
        name = m.get_name() if m else ""
        if grass and "grass" in name.lower():
            n = refit(c, grass, grass_height)
            if grass_mi:
                for s in range(c.get_num_materials()):
                    c.set_material(s, grass_mi)
            say("grass: %d clumps, greener, mixed short/medium/tall" % n)
        elif name in SWAP:
            path, (lo, hi) = SWAP[name]
            new = load(path)
            if new:
                n = refit(c, new, lambda lo=lo, hi=hi: random.uniform(lo, hi))
                say("%s -> %s (%d)" % (name, path.split("/")[-1], n))

# ---------------------------------------------------------------- 4. rocks and roots in the level
# Every rock-ish piece is swapped for one of OUR SOLID pieces (Art/Caves, made in Blender,
# watertight, textured with real scanned stone by import_solid_rocks.py). The Megascans
# scans are NOT used: they are open shells ("paper") seen from behind.
#   mode "hang":  the piece hangs from above (its TOP stays where the old top was)
#   mode "stand": the piece stands on something (its BOTTOM stays where the old bottom was)
SR = "/Game/GrappleRunner/SolidRocks/"
ROCKS = {
    "S_Cliff_Spiky_01": (["SM_GR_Crag_A", "SM_GR_Crag_B"], "stand"),
    "S_Cliff_Spiky_02": (["SM_GR_Crag_B", "SM_GR_Crag_A"], "stand"),
    "S_Stalagtite_01": (["SM_GR_HangRock_A", "SM_GR_HangRock_B", "SM_GR_HangRock_C"], "hang"),
    "S_Stalagtite_02": (["SM_GR_HangRock_B", "SM_GR_HangRock_C"], "hang"),
    "S_Roots_01": (["SM_GR_Roots_A", "SM_GR_Roots_B"], "hang"),
    "S_Roots_02": (["SM_GR_Roots_B", "SM_GR_Roots_A"], "hang"),
    "S_Roots_03": (["SM_GR_Roots_A"], "hang"),
    "wgxjfhr_tier_1": (["SM_GR_Roots_A", "SM_GR_Roots_B"], "hang"),          # Megascans roots (open shell)
    "S_Overgrowth_01": (["SM_GR_Roots_B", "SM_GR_Roots_A"], "hang"),         # flat hanging sheets (paper, 11% open)
    "S_Overgrowth_02": (["SM_GR_Roots_A", "SM_GR_Roots_B"], "hang"),
    "S_Rock_03": (["SM_GR_Crag_A"], "stand"),
    "S_Rock_06": (["SM_GR_Crag_B"], "stand"),
    "plFhY_tier_1": (["SM_GR_Crag_A"], "stand"),                              # Megascans rock formation (open shell)
    "rivav_tier_1": (["SM_GR_Crag_B"], "stand"),                              # Granite cliff scan (open shell)
    "venrdcgga_tier_1": (["SM_GR_Crag_A"], "stand"),                          # Nordic cliff scan (open shell)
}
swapped = {}

def corners(mid, ext):
    hx, hy, hz = ext.x * 0.5, ext.y * 0.5, ext.z * 0.5
    return [unreal.Vector(mid.x + sx * hx, mid.y + sy * hy, mid.z + sz * hz) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]

def fitted(world_t, old_mesh, new_mesh, mode):
    """Where the new solid piece goes for one old piece (world transform in, world transform out):
    same middle (x, y), its top (hang) or bottom (stand) at the old one's, one even scale."""
    oext, omid = size_of(old_mesh)
    pts = [world_t.transform_location(c) for c in corners(omid, oext)]
    zs = [p.z for p in pts]
    top, bottom = max(zs), min(zs)
    cx = sum(p.x for p in pts) / 8.0
    cy = sum(p.y for p in pts) / 8.0
    wide = max(max(p.x for p in pts) - min(p.x for p in pts), max(p.y for p in pts) - min(p.y for p in pts))
    next_ext, nmid = size_of(new_mesh)
    k = max((top - bottom) / max(1.0, next_ext.z), 0.7 * wide / max(1.0, max(next_ext.x, next_ext.y)))
    t = unreal.Transform(unreal.Vector(cx, cy, 0.0), unreal.Rotator(roll=0.0, pitch=0.0, yaw=random.uniform(0, 360)), unreal.Vector(k, k, k))
    now = t.transform_location(nmid)
    h = next_ext.z * k
    dz = (top - (now.z + h * 0.5)) if mode == "hang" else (bottom - (now.z - h * 0.5))
    t.translation = unreal.Vector(cx - (now.x - cx), cy - (now.y - cy), dz)
    return t

def clear_paint(c):
    # the old mesh's paint ("override materials") would cover the new rock's real-stone material
    try:
        c.set_editor_property("override_materials", [])
    except Exception:
        for slot in range(c.get_num_materials()):
            c.set_material(slot, None)

for a in asub.get_all_level_actors():
    if a.get_class().get_name() == "GRStylizedNature":
        continue
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m = c.get_editor_property("static_mesh")
        if not m:
            continue
        if m.get_path_name().startswith(SR):
            clear_paint(c)          # pieces swapped by an earlier run: make sure the stone shows
            continue
        if m.get_name() not in ROCKS:
            continue
        names, mode = ROCKS[m.get_name()]
        new = load(SR + random.choice(names))
        if not new:
            continue
        if isinstance(c, unreal.InstancedStaticMeshComponent):
            ts = []
            for i in range(c.get_instance_count()):
                wt = c.get_instance_transform(i, True)
                if wt is not None:
                    ts.append(fitted(wt, m, new, mode))
            c.set_editor_property("static_mesh", new)
            clear_paint(c)
            if ts:
                c.batch_update_instances_transforms(0, ts, True, True, True)
            n = len(ts)
        else:
            t = fitted(c.get_world_transform(), m, new, mode)
            c.set_editor_property("static_mesh", new)
            clear_paint(c)
            c.set_world_transform(t, False, False)
            n = 1
        c.set_collision_enabled(unreal.CollisionEnabled.QUERY_AND_PHYSICS)
        c.set_visibility(True, True)
        c.set_hidden_in_game(False, True)
        swapped[m.get_name()] = swapped.get(m.get_name(), 0) + n
say("rocks/roots swapped for solid pieces: %s" % swapped)

# the island bodies (Brushify's painted mountains, cones underneath included) get real stone
island_mi = load(SR + "MI_GR_SolidRock_Island")
nisl = 0
if island_mi:
    for a in asub.get_all_level_actors():
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            m = c.get_editor_property("static_mesh")
            if m and m.get_name().startswith("S_FloatingMountain"):
                for slot in range(c.get_num_materials()):
                    c.set_material(slot, island_mi)
                nisl += 1
say("island bodies wrapped in real scanned stone: %d" % nisl)

back = 0
for a in asub.get_all_level_actors():
    for c in a.get_components_by_class(unreal.StaticMeshComponent):
        m = c.get_editor_property("static_mesh")
        if m and "InfinityBladeGrassLands" in m.get_path_name() and "Env_Plains_Flora" not in m.get_path_name():
            if not c.is_visible():
                c.set_visibility(True, True)
                c.set_hidden_in_game(False, True)
                back += 1
say("stone ruins shown again: %d" % back)

unreal.log("REALISM2: DONE - " + " | ".join(rep))
