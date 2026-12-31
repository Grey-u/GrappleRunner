# =====================================================================================
#  perf_test.py  -  what is slowing the game down? (31 Dec 2026)
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/perf_test.py").read())
# =====================================================================================
#  Presses Play, stands still at the start, then switches one expensive thing off at a time and measures each one
#  for 200 frames with Unreal's own recorder (files in Saved/Profiling/CSV). It puts every setting back afterwards.
#  Saved/Tests/perf.txt says which recording belongs to which setting. Tools/read_perf.py turns that into a table.
#  Your own list:  PERF = [("name", ["r.Setting 0"], ["r.Setting 1"]), ...] first (what to switch, how to put it back).
# =====================================================================================
import unreal, time, traceback, glob, os
QP = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); QL = QP + "Saved/Tests/perf.txt"; open(QL, "w").write("started %s\n" % time.ctime())
ql, qu = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem), unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
PERF_LIST = globals().get("PERF") or [
    ("as it is", [], []),
    ("half resolution", ["r.ScreenPercentage 50"], ["r.ScreenPercentage 100"]),
    ("no Lumen light", ["r.DynamicGlobalIlluminationMethod 0", "r.ReflectionMethod 2"], ["r.DynamicGlobalIlluminationMethod 1", "r.ReflectionMethod 1"]),
    ("no shadows", ["r.ShadowQuality 0"], ["r.ShadowQuality 5"]),
    ("old shadow maps", ["r.Shadow.Virtual.Enable 0"], ["r.Shadow.Virtual.Enable 1"]),
    ("no clouds", ["r.VolumetricCloud 0"], ["r.VolumetricCloud 1"]),
    ("no fog", ["r.VolumetricFog 0", "r.Fog 0"], ["r.VolumetricFog 1", "r.Fog 1"]),
    ("no grass or plants", ["show InstancedStaticMeshes"], ["show InstancedStaticMeshes"]),
    ("no ray tracing", ["r.RayTracing.ForceAllRayTracingEffects 0"], ["r.RayTracing.ForceAllRayTracingEffects -1"]),
    ("simple edge smoothing", ["r.AntiAliasingMethod 2"], ["r.AntiAliasingMethod 4"]),
    ("as it is again", [], [])]
FLY = globals().get("PERF_FLY", False)      # True: measure while the autopilot flies
qs = {"i": 0, "s": "load", "w": 5, "b": False, "t": 0.0}
def qnote(m): open(QL, "a").write("%s  %s\n" % (time.strftime("%H:%M:%S"), m)); unreal.log("PERF: " + m)
def qcmd(c): unreal.SystemLibrary.execute_console_command(qu.get_game_world() or qu.get_editor_world(), c)
def newest(): f = glob.glob(QP + "Saved/Profiling/CSV/**/*.csv*", recursive=True); return max(f, key=os.path.getmtime) if f else ""
def qtick(dt):
    if qs["b"]: return
    qs["b"] = True
    try:
        if qs["w"] > 0: qs["w"] -= 1; return
        if qs["s"] == "load":
            lv = "/Game/GrappleRunner/Maps/L_EndlessRun"
            if not qu.get_editor_world().get_path_name().startswith(lv): ql.load_level(lv)
            qs.update(s="play", w=60)
        elif qs["s"] == "play": ql.editor_request_begin_play(); qs.update(s="ready", w=500)
        elif qs["s"] == "ready":
            for c in ("r.VSync 0", "t.MaxFPS 0", "t.IdleWhenNotForeground 0"): qcmd(c)
            if FLY: qcmd("gr.Auto 1")
            v = unreal.WidgetLayoutLibrary.get_viewport_size(qu.get_game_world()); qnote("game picture is %d x %d" % (v.x, v.y))
            for a in unreal.GameplayStatics.get_all_actors_of_class(qu.get_game_world(), unreal.Actor):      # anything squashed to nothing? (Unreal complains about those every frame)
                for c in a.get_components_by_class(unreal.PrimitiveComponent):
                    z = c.get_world_scale()
                    if c.is_visible() and min(abs(z.x), abs(z.y), abs(z.z)) < 1e-4: qnote("SIZE ZERO: %s / %s (%s) %s" % (a.get_name(), c.get_name(), c.get_class().get_name(), z))
            qs.update(s="set", w=300)
        elif qs["s"] == "set":
            for c in PERF_LIST[qs["i"]][1]: qcmd(c)
            qs.update(s="rec", w=150)
        elif qs["s"] == "rec": qcmd("csvprofile frames=200"); qs.update(s="done", w=330)
        elif qs["s"] == "done":
            qnote("RESULT %s | %s" % (PERF_LIST[qs["i"]][0], newest().replace("\\", "/").split("/CSV/")[-1]))
            if globals().get("PERF_SHOTS"): qcmd("shot"); qs.update(s="back", w=25); return
            qs.update(s="back", w=1); return
        elif qs["s"] == "back":
            for c in PERF_LIST[qs["i"]][2]: qcmd(c)
            qs["i"] += 1; qs.update(s="set" if qs["i"] < len(PERF_LIST) else "end", w=60)
        elif qs["s"] == "end": ql.editor_request_end_play(); qnote("ALL DONE"); unreal.unregister_slate_post_tick_callback(qs["h"])
    except Exception: qnote(traceback.format_exc()); unreal.unregister_slate_post_tick_callback(qs["h"])
    finally: qs["b"] = False
qs["h"] = unreal.register_slate_post_tick_callback(qtick); qnote("running")
