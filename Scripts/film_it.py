# =====================================================================================
#  film_it.py  -  presses Play and films the real game, one picture per frame
#  FILM = ("Hub", 26); exec(open("C:/Users/User/Documents/Unreal Projects/GrappleRunner/Scripts/film_it.py").read())
#  FILM = ("Run", 40) films the endless run with the autopilot swinging.
#  The pictures go to Saved/Film/<name>/. Keep Unreal in front while it films; it stops Play when it has finished.
# =====================================================================================
import unreal, os, time, traceback
FN, FS = globals().get("FILM", ("Hub", 26))[:2]; FF = (globals().get("FILM", ()) + (30,))[2] if len(globals().get("FILM", ())) > 2 else 30
FP = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()); FD = FP + "Saved/Film/%s/" % FN; os.makedirs(FD, exist_ok=True); FL = FP + "Saved/Film/log_%s.txt" % FN; open(FL, "w").write("start\n")
fl, fu = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem), unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
def fnote(m): unreal.log("FILM: " + m); open(FL, "a").write("%s  %s\n" % (time.strftime("%H:%M:%S"), m))
def cmd(c): unreal.SystemLibrary.execute_console_command(fu.get_game_world(), c)
def go():
    lv = "/Game/GrappleRunner/Maps/" + ("L_Hub" if FN == "Hub" else "L_EndlessRun")
    if os.path.exists(FD + "DONE.txt"): open(FD + "DONE.txt", "w").write("")
    if not fu.get_editor_world().get_path_name().startswith(lv): fl.load_level(lv)
    for a in unreal.get_editor_subsystem(unreal.EditorActorSubsystem).get_all_level_actors():
        if a.get_class().get_name() == "GRStylizedNature": a.set_editor_property("cloud_count", 0)      # the old cartoon clouds: the new sky has real ones
def roll():
    for c in ("gr.Hud 0", "r.MotionBlurQuality 0", "r.ViewDistanceScale 2", "foliage.LODDistanceScale 3", "r.ForceLOD -1"): cmd(c)
    if FN != "Hub": cmd("gr.Auto 1")
    cmd("gr.Film %s %s %d 4" % (FN, FS, FF)); fnote("rolling")
def finished(): return os.path.exists(FD + "DONE.txt") and os.path.getsize(FD + "DONE.txt") > 0
def window():
    if not hasattr(unreal, "LevelEditorPlaySettings"): return
    """Film in a play window of exactly 1920 x 1080, so every picture is the whole view."""
    q = unreal.get_default_object(unreal.LevelEditorPlaySettings)
    for k, v in (("new_window_width", 1920), ("new_window_height", 1080), ("center_new_window", True), ("last_executed_play_mode_type", unreal.PlayModeType.PLAY_MODE_IN_EDITOR_FLOATING if hasattr(unreal, "PlayModeType") else 1)):
        try: q.set_editor_property(k, v)
        except Exception as e: fnote("skip %s: %s" % (k, str(e)[:160]))
FQ = [(3, go), (5, window), (60, lambda: fl.editor_request_begin_play()), (200, roll)]; fs = {"i": 0, "w": 3, "b": False}
def ftick(dt):
    if fs["b"]: return
    fs["b"] = True
    try:
        if fs["w"] > 0: fs["w"] -= 1; return
        if fs["i"] < len(FQ):
            try: FQ[fs["i"]][1]()
            except Exception: fnote(traceback.format_exc())
            fs["i"] += 1; fs["w"] = FQ[fs["i"]][0] if fs["i"] < len(FQ) else 10
        elif finished() or not fu.get_game_world(): fl.editor_request_end_play(); fnote("ALL DONE"); unreal.unregister_slate_post_tick_callback(fs["h"])
        else: fs["w"] = 20
    finally: fs["b"] = False
fs["h"] = unreal.register_slate_post_tick_callback(ftick)
