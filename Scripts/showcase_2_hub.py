# =====================================================================================
#  showcase_2_hub.py  -  builds L_Hub, the place where players load in together
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/showcase_2_hub.py").read())
# =====================================================================================
#  WHAT IT MAKES (one NEW level, /Game/GrappleRunner/Maps/L_Hub; no other level is touched)
#   1. SKY     a real sky: low warm sun, blue air, and a sea of 3D clouds far below the land
#   2. PLAZA   the island everyone lands on: ring floor, statues, pillars, room for 8 players
#   3. TOWER   the Mooring, from the Paragon spire (400 m tall) on its own ring of islands
#   4. ROUTES  smaller islands from the plaza to the tower, close enough to grapple between
#   5. LIFE    trees, waterfalls, Halfsong circling the tower, drift rays, the Warden
#   6. PICTURES from five cameras                      -> Saved/showcase/hub_*.png
#  All distances are centimetres (100 = 1 m). Change LAYOUT and run it again to rearrange.
# =====================================================================================
import os, time, math, random, traceback
import unreal
try: unreal.unregister_slate_post_tick_callback(state["h"])     # stop the kit photographer if it is still going
except Exception: pass
PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); OUT = PROJ + "Saved/showcase/"
LOG = OUT + "log_2.txt"; open(LOG, "w").write("started %s\n" % time.ctime())
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); lsub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
V, R = unreal.Vector, lambda p=0, y=0, r=0: unreal.Rotator(roll=r, pitch=p, yaw=y)
random.seed(11); CAMS = {}
def note(m):
    unreal.log("HUB: " + m); open(LOG, "a").write("%s  %s\n" % (time.strftime("%H:%M:%S"), m))
def put(o, k, v):
    try: o.set_editor_property(k, v)
    except Exception as e: note("skip %s: %s" % (k, str(e)[:90]))
AG, DN, DU, RU = ("/Game/ParagonProps/" + p for p in ("Agora/Props/Meshes/", "Monolith/Dawn/Meshes/", "Monolith/Dusk/Meshes/", "Monolith/Ruins/Meshes/"))
def mesh(path, at, yaw=0, scale=1.0, label=None, pitch=0):
    m = unreal.load_asset(path)
    if not m: note("MISSING " + path); return None
    a = asub.spawn_actor_from_object(m, at, R(pitch, yaw)); a.set_actor_scale3d(scale if isinstance(scale, V) else V(scale, scale, scale))
    if label: a.set_actor_label(label)
    return a

def new_level():
    p = "/Game/GrappleRunner/Maps/L_Hub"
    if unreal.EditorAssetLibrary.does_asset_exist(p): lsub.load_level(p); [asub.destroy_actor(a) for a in asub.get_all_level_actors() if not isinstance(a, (unreal.WorldSettings, unreal.Brush))]
    else: lsub.new_level(p)

def sky():
    sun = asub.spawn_actor_from_class(unreal.DirectionalLight, V(0, 0, 9000), R(-17, 128)); c = sun.light_component
    c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_intensity(9.0); c.set_light_color(unreal.LinearColor(1, .90, .76, 1)); put(c, "atmosphere_sun_light", True); put(c, "cast_cloud_shadows", False); put(c, "volumetric_scattering_intensity", 1.6); put(c, "light_source_angle", .7)
    a = asub.spawn_actor_from_class(unreal.SkyAtmosphere, V(0, 0, -230000)); k = a.get_component_by_class(unreal.SkyAtmosphereComponent); put(k, "transform_mode", unreal.SkyAtmosphereTransformMode.PLANET_TOP_AT_COMPONENT_TRANSFORM)
    cl = asub.spawn_actor_from_class(unreal.VolumetricCloud, V(0, 0, 0)); k = cl.get_component_by_class(unreal.VolumetricCloudComponent); put(k, "layer_bottom_altitude", .35); put(k, "layer_height", 1.35)
    s = asub.spawn_actor_from_class(unreal.SkyLight, V(0, 0, 5000)); c = s.light_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); put(c, "real_time_capture", True); c.set_intensity(1.25); put(c, "lower_hemisphere_is_black", False)
    f = asub.spawn_actor_from_class(unreal.ExponentialHeightFog, V(0, 0, -16000)); c = f.component; put(c, "fog_density", .012); put(c, "fog_height_falloff", .035); put(c, "enable_volumetric_fog", True); put(c, "volumetric_fog_scattering_distribution", .55); put(c, "volumetric_fog_distance", 30000.0); put(c, "fog_max_opacity", .85)
    p = asub.spawn_actor_from_class(unreal.PostProcessVolume, V(0, 0, 0)); put(p, "unbound", True); st = p.get_editor_property("settings")
    for k, v in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_HISTOGRAM, auto_exposure_bias=.55, auto_exposure_min_brightness=-3.0, auto_exposure_max_brightness=14.0, bloom_intensity=.45, vignette_intensity=.28, motion_blur_amount=0.0, color_contrast=unreal.Vector4(1.06, 1.06, 1.06, 1), color_saturation=unreal.Vector4(1.06, 1.06, 1.06, 1), film_grain_intensity=0.0, lumen_scene_lighting_quality=2.0, lumen_final_gather_quality=2.0).items(): put(st, "override_" + k, True); put(st, k, v)
    p.set_editor_property("settings", st)

ISL = "/Game/Brushify/Meshes/FloatingIslands/FloatingIsland_0%d/S_FloatingMountain_0%d"
def island(n, x, y, top, width, yaw=0):
    """A floating island with its TOP at the height we ask for."""
    a = mesh(ISL % (n, n), V(x, y, 0), yaw)
    if not a: return
    o, e = a.get_actor_bounds(False); k = width / (2 * max(e.x, e.y)); a.set_actor_scale3d(V(k, k, k)); o, e = a.get_actor_bounds(False)
    a.add_actor_world_offset(V(x - o.x, y - o.y, top - (o.z + e.z)), False, True); a.set_actor_label("Island"); return a
def ground(x, y, high=60000):
    h = unreal.SystemLibrary.line_trace_single(unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(), V(x, y, high), V(x, y, -60000), unreal.TraceTypeQuery.TRACE_TYPE_QUERY1, True, [], unreal.DrawDebugTrace.NONE, True)
    t = h.to_tuple() if h else None
    return (t[5], t[7]) if t and t[0] else (None, None)

TX, TY = 62000, 0                                               # where the tower stands
HOPS = [(9500, -2600, 300, 3400), (15500, 2400, 1300, 4200), (22500, -1800, 2300, 5200), (30000, 3000, 3200, 4600), (37000, -2500, 4000, 6000)]
SIDE = [(4000, -17000, -1800, 9000), (6000, 19000, 1200, 11000), (26000, -24000, 5000, 12000), (30000, 26000, -2500, 14000), (52000, -36000, 9000, 16000), (56000, 38000, 6000, 15000), (90000, -46000, 2000, 24000), (96000, 42000, 11000, 22000), (-9000, -9000, 2600, 3600), (15000, 9500, 5200, 3000)]
def land():
    island(1, 0, 0, 0, 13000, 20)
    for i, (x, y, z, w) in enumerate(HOPS + SIDE): island(1 + (i * 3 + 1) % 4, x, y, z, w, i * 77)
    island(2, TX, TY, 3500, 42000, 40)
    for i in range(9):                                          # broken land held round the tower
        a = i * 2.4; r = 17000 + 2600 * i % 9000 + 9000; island(1 + i % 4, TX + math.cos(a) * r, TY + math.sin(a) * r, 8000 + i * 3600, 5000 + (i * 1733) % 4500, i * 50)

def tower():
    z = 3000
    for yaw in (90, 270):
        for n in ("Dusk_Spire_Back", "Dusk_Spire_Bottom", "Dusk_Spire_Top", "Dusk_Spire_Gate"): mesh(DU + n, V(TX, TY, z), yaw, 1.0, "Tower " + n)
    for i in range(6): a = math.radians(i * 60 + 30); mesh(DN + "Dawn_TermTower2", V(TX + math.cos(a) * 15500, TY + math.sin(a) * 15500, z - 1500), i * 60 + 120, 1.5, "Tower outer")

def plaza():
    p, _ = ground(0, 0); z = p.z if p else 0; note("plaza ground at %.0f" % z); CAMS["z"] = z
    mesh(AG + "Core_Floor_Ring_3", V(0, 0, z + 20), 0, 1.0, "Plaza ring"); mesh(DN + "Dawn_Turret_Floor_01", V(0, 0, z + 60), 0, 1.0, "Plaza floor")
    for i in range(8):
        a = math.radians(i * 45 + 22.5); x, y = math.cos(a) * 2700, math.sin(a) * 2700; g, _ = ground(x, y)
        if g: mesh(DN + ("DawnSide_Pillar" if i % 2 else "Dawn_Gate_Pillar"), V(x, y, g.z - 40), i * 45 + 22.5, .55, "Plaza pillar")
        s = asub.spawn_actor_from_class(unreal.PlayerStart, V(math.cos(a) * 900, math.sin(a) * 900, z + 260), R(0, i * 45 + 202.5)); s.set_actor_label("Spawn %d" % (i + 1))
    mesh(DN + "Dawn_Gate", V(4300, 0, z - 30), 90, 1.0, "Gate to the tower")
    for s in (-1, 1): mesh("/Game/InfinityBladeGrassLands/Environments/Plains/Env_Plains_Statues/StaticMesh/SM_Plains_Man_Statue_01", V(3600, s * 1500, z - 20), 180, 2.2, "Statue")

def green():
    T = ["SM_EuropeanBeech_Forest_01", "SM_EuropeanBeech_Forest_02", "SM_EuropeanBeech_Forest_04", "SM_EuropeanBeech_Field_01"]; n = 0
    F = ["fern_06_06", "fern_02_03", "fern_06_04", "fern_01_03"]
    for (x, y, zz, w) in [(0, 0, 0, 13000)] + HOPS + SIDE[:6]:
        for i in range(10 if w > 8000 else 5):
            a, r = random.random() * 6.28, (.30 + .16 * random.random()) * w; q, nn = ground(x + math.cos(a) * r, y + math.sin(a) * r)
            if q and nn.z > .8 and abs(q.z - zz) < w * .2 and not (w == 13000 and abs(q.y) < 1400 and q.x > 0): mesh("/Game/EuropeanBeech/Geometry/SimpleWind/" + random.choice(T), q + V(0, 0, -15), random.random() * 360, .8 + .5 * random.random(), "Tree"); n += 1
        for i in range(26 if w > 8000 else 12):
            a, r = random.random() * 6.28, (.10 + .36 * random.random()) * w; q, nn = ground(x + math.cos(a) * r, y + math.sin(a) * r)
            if q and nn.z > .75 and abs(q.z - zz) < w * .2 and q.x * q.x + q.y * q.y > 2300 ** 2: mesh("/Game/PN_Fern/Meshes/" + random.choice(F), q, random.random() * 360, .9 + .7 * random.random(), "Fern"); n += 1
    note("plants: %d" % n)

def life():
    fx = unreal.load_asset("/Game/Brushify/Maps/FloatingIslands/PFX/NS_WaterFall_Large")
    for (x, y, z) in ((6000, 13800, 900), (30000, 19500, -2800), (4000, -12800, -2100), (44500, -3000, 3300), (45500, 6500, 3300)):
        if fx: asub.spawn_actor_from_object(fx, V(x, y, z), R()).set_actor_label("Waterfall")
    def beast(m, anim, at, yaw, k, t):
        s = unreal.load_asset(m)
        if not s: note("MISSING " + m); return
        a = asub.spawn_actor_from_object(s, at, R(0, yaw)); a.set_actor_scale3d(V(k, k, k)); c = a.skeletal_mesh_component; q = unreal.load_asset(anim)
        if q: put(c, "animation_mode", unreal.AnimationMode.ANIMATION_SINGLE_NODE); c.override_animation_data(q, True, True, t, 1.0); put(c, "update_animation_in_editor", True)
        else: note("MISSING " + anim)
        o, e = a.get_actor_bounds(False); note("%s is %.0f m long" % (m.split("/")[-1], 2 * max(e.x, e.y, e.z) / 100)); return a
    H = "/Game/GrappleRunner/Halfsong/"; N = "/Game/GrappleRunner/New24Dec/"
    a = beast(H + "SK_Halfsong", H + "Animations/A_Halfsong_Swim", V(34000, -9000, 13500), 60, 1.0, 1.2); a and a.set_actor_label("Halfsong")
    for i, (x, y, z) in enumerate(((7000, 5200, 2600), (9000, 6600, 3100), (12500, -6500, 4200))): beast(N + "SkyRay/SK_GR_SkyRay", N + "SkyRay/SK_GR_SkyRay_Anim", V(x, y, z), 30 + i * 40, 1.6, .3 * i)
    q, _ = ground(30000, 3000); q and beast(N + "Warden/SK_GR_Warden", N + "Warden/SK_GR_Warden_Anim", q, 180, 1.0, 2.0)

SHOTS = [("arrive", (-3600, -900, 520), (30000, 0, 9500), 78), ("tower", (17000, -15000, 5200), (60000, 0, 17000), 62), ("above", (-15000, -13000, 11500), (16000, 1500, 0), 60), ("dragon", (24000, -20000, 9500), (34500, -8500, 13500), 60), ("back", (47000, -6000, 14500), (0, 0, 0), 58)]
def cams():
    for n, a, b, fov in SHOTS:
        off = V(0, 0, CAMS.get("z", 0)) if n == "arrive" else V(0, 0, 0); p, q = V(*a) + off, V(*b); c = asub.spawn_actor_from_class(unreal.CameraActor, p, unreal.MathLibrary.find_look_at_rotation(p, q)); c.camera_component.set_field_of_view(fov); c.set_actor_label("Cam " + n); CAMS[n] = c
    lsub.save_current_level(); note("level saved")
def snap(n): unreal.AutomationLibrary.take_high_res_screenshot(1920, 1080, OUT + "hub_%s.png" % n, CAMS[n]); note("picture " + n)
STEPS2 = [(3, new_level), (5, sky), (3, land), (10, tower), (5, plaza), (5, green), (5, life), (5, cams)] + [(140 if i == 0 else 60, lambda n=s[0]: snap(n)) for i, s in enumerate(SHOTS)] + [(40, lambda: note("ALL DONE"))]
st2 = {"i": 0, "wait": 3, "busy": False}
def tick2(dt):
    if st2["busy"]: return
    st2["busy"] = True
    try:
        if st2["wait"] > 0: st2["wait"] -= 1; return
        try: STEPS2[st2["i"]][1]()
        except Exception: note("FAIL step %d\n%s" % (st2["i"], traceback.format_exc()))
        st2["i"] += 1
        if st2["i"] >= len(STEPS2): unreal.unregister_slate_post_tick_callback(st2["h"]); return
        st2["wait"] = STEPS2[st2["i"]][0]
    finally: st2["busy"] = False
st2["h"] = unreal.register_slate_post_tick_callback(tick2); note("running")
