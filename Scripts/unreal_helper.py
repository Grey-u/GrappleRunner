# =====================================================================================
#  unreal_helper.py  -  keeps one Unreal open and runs Claude's filming jobs in it, one after another
# =====================================================================================
#  Saved/vr/do.txt says what to do next:  test or film = run Scripts/vr_swing3d.py.  stop = close Unreal.
#  It writes "idle" after each job and closes Unreal by itself after 40 minutes without work.
# =====================================================================================
import os, time, traceback
import unreal
OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "vr/"; DO = OUT + "do.txt"
JOB = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()) + "Scripts/vr_swing3d.py"
def note(t): open(OUT + "helper_log.txt", "a").write(time.strftime("%H:%M:%S ") + t + "\n")
def helper():
    idle = time.time(); note("ready")
    while time.time() - idle < 2400:
        try: want = open(DO).read().strip()
        except Exception: want = ""
        if want == "stop": break
        if want in ("test", "film"):
            note("start " + want); g = {"__name__": "job", "MODE": want}
            try:
                exec(compile(open(JOB, encoding="utf-8").read(), JOB, "exec"), g)
                yield from g["job"]()
                note("DONE " + want)
            except Exception:
                note("FAILED " + want + "\n" + traceback.format_exc())
                try: unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_request_end_play()
                except Exception: pass
            open(DO, "w").write("idle"); idle = time.time()
            for _ in range(60): yield
            g.clear(); unreal.SystemLibrary.collect_garbage()
        else: time.sleep(.2)
        yield
    note("closing")
_hw = helper(); _hh = None; _hb = False
def _hk(_dt):
    global _hb
    if _hb: return
    _hb = True
    try: next(_hw)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_hh); unreal.SystemLibrary.quit_editor()
    except Exception: note("HELPER FAILED\n" + traceback.format_exc()); unreal.unregister_slate_post_tick_callback(_hh); unreal.SystemLibrary.quit_editor()
    finally: _hb = False
_hh = unreal.register_slate_post_tick_callback(_hk)
