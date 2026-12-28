# =====================================================================================
#  showcase_3_caves_and_pictures.py  -  the new caves go in, then the load-in map is photographed
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/showcase_3_caves_and_pictures.py").read())
# =====================================================================================
#  1. imports the five weathered caves (Art/Caves/v3) over this morning's blocky ones
#  2. in L_Hub: real mossy stone on the islands, three caves beside the route
#  3. takes the pictures in Saved/showcase/. Unreal must be the window in front for this part.
#  Set PICTURES_ONLY = True first to skip straight to step 3.
# =====================================================================================
import os, time, traceback, unreal
PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); OUT = PROJ + "Saved/showcase/"; LOG = OUT + "log_3.txt"; open(LOG, "w").write("started %s\n" % time.ctime())
asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); lsub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem); eal = unreal.EditorAssetLibrary
SR = "/Game/GrappleRunner/SolidRocks/"; ONLY = globals().get("PICTURES_ONLY", False); PICTURES_ONLY = False
def note(m): unreal.log("SHOW3: " + m); open(LOG, "a").write("%s  %s\n" % (time.strftime("%H:%M:%S"), m))
def bring(n):
    t = unreal.AssetImportTask(); t.filename = PROJ + "Art/Caves/v3/SM_GR_Cave_%s.fbx" % n; t.destination_path = SR[:-1]; t.automated = t.replace_existing = True; t.save = False
    ui = unreal.FbxImportUI(); ui.import_mesh = True; ui.import_materials = ui.import_textures = ui.import_as_skeletal = False; d = ui.static_mesh_import_data
    d.combine_meshes = True; d.generate_lightmap_u_vs = False; d.auto_generate_collision = False; d.vertex_color_import_option = unreal.VertexColorImportOption.REPLACE; d.build_nanite = True
    t.options = ui; unreal.AssetToolsHelpers.get_asset_tools().import_asset_tasks([t]); m = unreal.load_asset(SR + "SM_GR_Cave_" + n); q = m.static_materials
    for s in q: s.set_editor_property("material_interface", unreal.load_asset(SR + "MI_GR_SolidRock_Cliff"))
    m.set_editor_property("static_materials", q); m.get_editor_property("body_setup").set_editor_property("collision_trace_flag", unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    eal.save_loaded_asset(m); b = m.get_bounding_box(); note("cave %s in: %.0f m long, %d sockets" % (n, (b.max.x - b.min.x) / 100, len([1 for k in ("Mouth_0", "Exit_0") if m.find_socket(k)])))
def dress():
    w = "/Game/GrappleRunner/Maps/L_Hub"
    if not unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world().get_path_name().startswith(w): lsub.load_level(w)
    mi = unreal.load_asset(SR + "MI_GR_SolidRock_Island")
    for a in asub.get_all_level_actors():
        if a.get_actor_label().startswith("Island"):
            c = a.static_mesh_component
            for i in range(c.get_num_materials()): c.set_material(i, mi)
        if a.get_actor_label().startswith("Cave"): asub.destroy_actor(a)
    for n, x, y, z, yaw, k in (("Arch", 19500, 7200, 2600, -10, 1.6), ("Fork", 27000, -11500, 1500, 25, 1.7), ("Cavern", 41000, 13500, 3500, -30, 1.8), ("SBend", 12000, -11000, 3600, 40, 1.2)):
        a = asub.spawn_actor_from_object(unreal.load_asset(SR + "SM_GR_Cave_" + n), unreal.Vector(x, y, z), unreal.Rotator(0, 0, yaw)); a.set_actor_scale3d(unreal.Vector(k, k, k)); a.set_actor_label("Cave " + n)
    lsub.save_current_level(); note("islands and caves dressed")
def cam(n): return [a for a in asub.get_all_level_actors() if a.get_actor_label() == "Cam " + n][0]
def snap(n): unreal.AutomationLibrary.take_high_res_screenshot(1920, 1080, OUT + "hub_%s.png" % n, cam(n)); note("picture " + n)
S3 = [] if ONLY else [(3, lambda n=n: bring(n)) for n in ("SBend", "Fork", "Cavern", "Arch", "Twist")] + [(5, dress), (5, lambda: note("READY FOR PICTURES"))]
if ONLY: S3 = [x for n in globals().get("CAM_NAMES", ("arrive", "gate", "tower", "above", "dragon")) for x in ((5, lambda n=n: lsub.pilot_level_actor(cam(n))), (90, lambda n=n: snap(n)))] + [(60, lambda: lsub.eject_pilot_level_actor()), (2, lambda: note("ALL DONE"))]
st3 = {"i": 0, "w": 3, "b": False}
def tick3(dt):
    if st3["b"]: return
    st3["b"] = True
    try:
        if st3["w"] > 0: st3["w"] -= 1; return
        try: S3[st3["i"]][1]()
        except Exception: note("FAIL step %d\n%s" % (st3["i"], traceback.format_exc()))
        st3["i"] += 1
        if st3["i"] >= len(S3): unreal.unregister_slate_post_tick_callback(st3["h"]); return
        st3["w"] = S3[st3["i"]][0]
    finally: st3["b"] = False
st3["h"] = unreal.register_slate_post_tick_callback(tick3); note("running")
