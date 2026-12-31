# =====================================================================================
#  swing_test.py  -  lets the clumsy pretend player try the old swing, then the new one, in the real game
#  exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/swing_test.py").read())
#  Each go lasts 90 seconds of game time. The game writes its usual recordings to Saved/Tests, and
#  Saved/Tests/swing_test.txt says which recording is which. Read them with Tools/read_swing.py.
# =====================================================================================
import unreal, time, traceback, glob, os
TP = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); TL = TP + "Saved/Tests/swing_test.txt"; open(TL, "w").write("started %s\n" % time.ctime())
tl, tu = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem), unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
RUNS = globals().get("SWING_RUNS", ["old", "new"]); SECS = globals().get("SWING_SECS", 90); ts = {"i": 0, "s": "load", "w": 5, "b": False, "t": 0.0}
def tnote(m): open(TL, "a").write("%s  %s\n" % (time.strftime("%H:%M:%S"), m)); unreal.log("SWING TEST: " + m)
def tcmd(c): unreal.SystemLibrary.execute_console_command(tu.get_game_world(), c)
def ttick(dt):
    if ts["b"]: return
    ts["b"] = True
    try:
        if ts["w"] > 0: ts["w"] -= 1; return
        w = tu.get_game_world()
        if ts["s"] == "load":
            lv = "/Game/GrappleRunner/Maps/L_EndlessRun"
            if not tu.get_editor_world().get_path_name().startswith(lv): tl.load_level(lv)
            ts.update(s="play", w=60)
        elif ts["s"] == "play": tl.editor_request_begin_play(); ts.update(s="go", w=200)
        elif ts["s"] == "go":
            if not w: ts["w"] = 30; return
            tcmd("gr.OldSwing %d" % (RUNS[ts["i"]] == "old")); tcmd("gr.Auto 2"); ts["t"] = unreal.GameplayStatics.get_time_seconds(w); tnote("%s swing: flying" % RUNS[ts["i"]]); ts["s"] = "wait"
        elif ts["s"] == "wait":
            if not w or unreal.GameplayStatics.get_time_seconds(w) - ts["t"] > SECS: tl.editor_request_end_play(); ts.update(s="saved", w=120)
        elif ts["s"] == "saved":
            f = sorted(glob.glob(TP + "Saved/Tests/telemetry_*.csv"), key=os.path.getmtime); tnote("RESULT %s %s" % (RUNS[ts["i"]], os.path.basename(f[-1]) if f else "none")); ts["i"] += 1
            if ts["i"] >= len(RUNS): tnote("ALL DONE"); unreal.unregister_slate_post_tick_callback(ts["h"]); return
            ts.update(s="play", w=60)
    except Exception: tnote(traceback.format_exc()); unreal.unregister_slate_post_tick_callback(ts["h"])
    finally: ts["b"] = False
ts["h"] = unreal.register_slate_post_tick_callback(ttick); tnote("running")
