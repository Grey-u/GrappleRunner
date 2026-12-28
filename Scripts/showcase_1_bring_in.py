# =====================================================================================
#  showcase_1_bring_in.py  -  brings everything made since 20 December into Unreal, then
#  photographs the building kits we already own, so the tower can be planned from them.
#  Run in the editor's Python box:
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/showcase_1_bring_in.py").read())
# =====================================================================================
#  WHAT IT DOES, IN ORDER
#   1. stops Unreal slowing itself down when it is behind other windows
#   2. runs the import scripts: caves, material fixes, hip gear, blade v3, Warden, drift ray, Halfsong
#   3. writes a list of kit pieces with their real sizes   -> Saved/showcase/kit.json
#   4. in a NEW EMPTY level (never saved) lays the pieces out in rows and photographs them
#                                                          -> Saved/showcase/kit_*.png
#  It does not change or save any of your levels. The steps are a fixed list; when the last
#  one is finished the script removes itself.
#  HOW TO READ IT: STEPS at the bottom is the to-do list. (frames to wait, what to do)
# =====================================================================================
import os, time, json, math, traceback
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
OUT = PROJ + "Saved/showcase/"
os.makedirs(OUT, exist_ok=True)
LOG = OUT + "log_1.txt"
open(LOG, "w").write("started %s\n" % time.ctime())
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
eal = unreal.EditorAssetLibrary

def note(m):
    unreal.log("SHOWCASE: " + m)
    with open(LOG, "a") as f: f.write("%s  %s\n" % (time.strftime("%H:%M:%S"), m))

def run_script(name):
    t = time.time()
    try:
        exec(open(PROJ + "Scripts/" + name, encoding="utf-8").read(), {"__name__": "__main__"})
        note("ok   %s (%.0f s)" % (name, time.time() - t))
    except Exception:
        note("FAIL " + name + "\n" + traceback.format_exc())

def full_speed():
    s = unreal.get_default_object(unreal.EditorPerformanceSettings)
    for k in ("throttle_cpu_when_not_foreground", "bThrottleCPUWhenNotForeground"):
        try: s.set_editor_property(k, False); note("background slowdown off"); return
        except Exception: pass

# ---- the kits to photograph: (short name, folder, words a piece's name must contain, or None for all)
KITS = [
    ("agora", "/Game/ParagonProps/Agora/Props/Meshes", None),
    ("agorarock", "/Game/ParagonProps/Agora/Rocks/Meshes", None),
    ("agoratree", "/Game/ParagonProps/Agora/Trees/Meshes", None),
    ("dawn", "/Game/ParagonProps/Monolith/Dawn/Meshes", None),
    ("dusk", "/Game/ParagonProps/Monolith/Dusk/Meshes", None),
    ("ruins", "/Game/ParagonProps/Monolith/Ruins/Meshes", None),
    ("monorock", "/Game/ParagonProps/Monolith/Rocks/Meshes", None),
    ("ibruins", "/Game/InfinityBladeGrassLands/Environments/Plains/Env_Plains_Ruins/StaticMesh", None),
    ("ibstatue", "/Game/InfinityBladeGrassLands/Environments/Plains/Env_Plains_Statues/StaticMesh", None),
]
K = {"pages": []}

def list_kits():
    info = {}
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    for short, folder, words in KITS:
        got = []
        for d in reg.get_assets_by_path(folder, True):
            if str(d.asset_class_path.asset_name) != "StaticMesh": continue
            m = d.get_asset()
            if not m: continue
            b = m.get_bounding_box(); s = b.max - b.min
            got.append((m, s))
            info[m.get_path_name()] = dict(kit=short, size=[round(s.x), round(s.y), round(s.z)], min=[round(b.min.x), round(b.min.y), round(b.min.z)],
                                           tris=m.get_num_triangles(0), mats=[(str(x.material_interface.get_name()) if x.material_interface else "") for x in m.static_materials])
        got.sort(key=lambda g: -max(g[1].x, g[1].y, g[1].z))
        for i in range(0, len(got), 24): K["pages"].append((short, i // 24, got[i:i + 24]))
        note("%s: %d pieces" % (short, len(got)))
    json.dump(info, open(OUT + "kit.json", "w"), indent=0)
    note("pages to photograph: %d" % len(K["pages"]))

def studio():
    unreal.EditorLoadingAndSavingUtils.new_blank_map(False)      # an empty level, never saved
    sun = asub.spawn_actor_from_class(unreal.DirectionalLight, unreal.Vector(0, 0, 5000), unreal.Rotator(roll=0, pitch=-42, yaw=35))
    sun.light_component.set_intensity(6.0); sun.light_component.set_mobility(unreal.ComponentMobility.MOVABLE)
    asub.spawn_actor_from_class(unreal.SkyAtmosphere, unreal.Vector(0, 0, 0))
    sky = asub.spawn_actor_from_class(unreal.SkyLight, unreal.Vector(0, 0, 3000)); c = sky.light_component
    c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_editor_property("real_time_capture", True); c.set_intensity(1.4)
    pp = asub.spawn_actor_from_class(unreal.PostProcessVolume, unreal.Vector(0, 0, 0)); pp.set_editor_property("unbound", True)
    st = pp.get_editor_property("settings")
    for k, v in (("override_auto_exposure_method", True), ("auto_exposure_method", unreal.AutoExposureMethod.AEM_MANUAL), ("override_auto_exposure_bias", True), ("auto_exposure_bias", 10.0)):
        try: st.set_editor_property(k, v)
        except Exception as e: note("post %s: %s" % (k, e))
    pp.set_editor_property("settings", st)
    K["cam"] = asub.spawn_actor_from_class(unreal.CameraActor, unreal.Vector(-4000, 0, 2500))
    K["cam"].camera_component.set_field_of_view(35); K["cam"].camera_component.set_constraint_aspect_ratio(False)
    K["placed"] = []

def lay_out(page):
    """24 pieces in 4 rows of 6, each scaled to the same size so they can all be seen."""
    for a in K["placed"]: asub.destroy_actor(a)
    K["placed"] = []
    short, n, got = page; cell = 1000.0
    names = []
    for i, (m, s) in enumerate(got):
        k = 780.0 / max(s.x, s.y, s.z, 1.0)
        b = m.get_bounding_box(); mid = (b.max + b.min) * 0.5
        at = unreal.Vector(0, (i % 6 - 2.5) * cell, (1.5 - i // 6) * cell)
        rot = unreal.Rotator(roll=0, pitch=0, yaw=-30)
        off = unreal.MathLibrary.greater_greater_vector_rotator(mid * k, rot) if hasattr(unreal.MathLibrary, "greater_greater_vector_rotator") else rot.transform().transform_location(mid * k)
        a = asub.spawn_actor_from_object(m, at - off, rot)
        a.set_actor_scale3d(unreal.Vector(k, k, k)); K["placed"].append(a); names.append(m.get_name())
    c = K["cam"]; c.set_actor_location_and_rotation(unreal.Vector(-10500, 0, 900), unreal.Rotator(roll=0, pitch=-5, yaw=0), False, True)
    open(OUT + "kit_%s_%d.txt" % (short, n), "w").write("\n".join("%d,%d %s" % (i // 6 + 1, i % 6 + 1, x) for i, x in enumerate(names)))

def snap(page):
    unreal.AutomationLibrary.take_high_res_screenshot(1800, 1200, OUT + "kit_%s_%d.png" % (page[0], page[1]), K["cam"])

STEPS = [
    (5, full_speed),
    (30, lambda: run_script("import_solid_rocks.py")),
    (10, lambda: run_script("fix_look.py")),
    (10, lambda: run_script("import_hip_gear.py")),
    (10, lambda: run_script("import_new_models.py")),
    (10, lambda: run_script("import_halfsong.py")),
    (30, list_kits),
    (10, studio),
]
state = {"i": 0, "wait": STEPS[0][0], "busy": False, "h": None}

def add_pages():
    for p in K["pages"]:
        STEPS.append((30, lambda p=p: lay_out(p)))
        STEPS.append((90, lambda p=p: snap(p)))
    STEPS.append((90, lambda: note("ALL DONE")))
STEPS.append((10, add_pages))

def tick(dt):
    if state["busy"]: return
    state["busy"] = True
    try:
        if state["wait"] > 0: state["wait"] -= 1; return
        try: STEPS[state["i"]][1]()
        except Exception: note("FAIL step %d\n%s" % (state["i"], traceback.format_exc()))
        state["i"] += 1
        if state["i"] >= len(STEPS): unreal.unregister_slate_post_tick_callback(state["h"]); return
        state["wait"] = STEPS[state["i"]][0]
    finally: state["busy"] = False

state["h"] = unreal.register_slate_post_tick_callback(tick)
note("running")
