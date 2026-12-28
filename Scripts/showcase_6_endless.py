# =====================================================================================
#  showcase_6_endless.py  -  the endless run gets the new sky, and the great tower on the horizon
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/showcase_6_endless.py").read())
# =====================================================================================
#  Your L_Endless is NOT changed. This opens it, saves a copy as L_EndlessRun, and works on the copy:
#   1. takes out the old painted sky, its sun, fog and the old day clock
#   2. puts in the real sky and clouds from the load-in area
#   3. stands the overgrown tower far off to the side, so you always see where you are heading
# =====================================================================================
import unreal, time, traceback
PARTS_ONLY = True; exec(open(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Scripts/showcase_5_overgrown.py").read()); PARTS_ONLY = False
LOG = OUT + "log_6.txt"; open(LOG, "w").write("started %s\n" % time.ctime()); FAR = (230000, 95000)
def copy_level():
    """Copies the level FILE first and only then opens the copy, so L_Endless can never be saved over."""
    a, b = "/Game/GrappleRunner/Maps/L_Endless", "/Game/GrappleRunner/Maps/L_EndlessRun"
    if not eal.does_asset_exist(b): eal.duplicate_asset(a, b)
    lsub.load_level(b); w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name(); note("open: " + w)
    if not w.startswith(b): S6.clear(); raise RuntimeError("the copy did not open, so nothing was changed")
def real_plants():
    exec(open(_P + "Scripts/realism_pass2.py").read(), {"__name__": "pass2"}); note("cartoon plants swapped for photoscanned ones")
def finish():
    for a in asub.get_all_level_actors():
        if a.get_class().get_name() == "GRStylizedNature": put(a, "cloud_count", 0)              # the old cartoon clouds go: the new sky has real ones
    w = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name()
    if "L_EndlessRun" in w: lsub.save_current_level(); note("READY")
    else: note("NOT SAVED: wrong level " + w)
def clear_sky():
    n = {}
    for a in asub.get_all_level_actors():
        c = a.get_class().get_name(); m = a.static_mesh_component.static_mesh if isinstance(a, unreal.StaticMeshActor) else None
        if a.get_actor_label().startswith(("Tower Dusk", "Tower Tower", "Island")): asub.destroy_actor(a); continue      # from an earlier go
        if isinstance(a, unreal.PlayerStart): note("start at %s" % a.get_actor_location())
        if isinstance(a, (unreal.DirectionalLight, unreal.SkyLight, unreal.ExponentialHeightFog, unreal.SkyAtmosphere, unreal.VolumetricCloud, unreal.PostProcessVolume)) or c == "GRDayNight" or (m and "ky" in m.get_name() and "ome" in m.get_name()): n[c] = n.get(c, 0) + 1; asub.destroy_actor(a)
    note("taken out: %s" % n); note("left: %s" % sorted({a.get_class().get_name() for a in asub.get_all_level_actors()}))
def far_tower():
    clouds_like("M_GR_CloudsRun", *FAR); clouds()
    for a in asub.get_all_level_actors():
        if isinstance(a, unreal.VolumetricCloud): put(a.get_component_by_class(unreal.VolumetricCloudComponent), "material", unreal.load_asset(OG + "M_GR_CloudsRun"))
    tower(FAR[0], FAR[1], 2000); q = island(2, FAR[0], FAR[1], 2000, 98000, 40); paint(q, unreal.load_asset(OG + "MI_GR_IslandRock"))
S6 = [(3, copy_level), (20, clear_sky), (3, sky), (5, far_tower), (10, finish)]; st6 = {"i": 0, "w": 3, "b": False}
def tick6(dt):
    if st6["b"]: return
    st6["b"] = True
    try:
        if st6["w"] > 0: st6["w"] -= 1; return
        try: S6[st6["i"]][1]()
        except Exception: note("FAIL step %d\n%s" % (st6["i"], traceback.format_exc()))
        st6["i"] += 1
        if st6["i"] >= len(S6): unreal.unregister_slate_post_tick_callback(st6["h"]); return
        st6["w"] = S6[st6["i"]][0]
    finally: st6["b"] = False
st6["h"] = unreal.register_slate_post_tick_callback(tick6); note("running")
