# =====================================================================================
#  unreal_helper.py  -  keeps one Unreal open and runs Claude's jobs in it, one after another
# =====================================================================================
#  Saved/claude/do.txt says what to do next:
#     run avatar_explore.py      runs Scripts/avatar_explore.py (only files inside Scripts can be run)
#     stop                       closes Unreal
#  It writes "idle" after each job, and closes Unreal by itself after 60 minutes without work.
#  Lines starting with # are notes.
# =====================================================================================
import os, time, traceback
import unreal
P = unreal.Paths; ROOT = P.convert_relative_path_to_full(P.project_dir()); OUT = ROOT + "Saved/claude/"; DO = OUT + "do.txt"; os.makedirs(OUT, exist_ok=True)
def note(t):
    with open(OUT + "helper_log.txt", "a", encoding="utf-8") as f: f.write(time.strftime("%H:%M:%S ") + t + "\n")
def helper():
    idle = time.time(); note("ready")
    while time.time() - idle < 3600:
        try: want = open(DO).read().strip()
        except Exception: want = ""
        if want == "stop": break
        if want.startswith("run "):
            name = os.path.basename(want[4:].strip()); note("start " + name); g = {"__name__": "job"}
            try:
                exec(compile(open(ROOT + "Scripts/" + name, encoding="utf-8").read(), name, "exec"), g)
                yield from g["job"]()
                note("DONE " + name)
            except Exception: note("FAILED " + name + "\n" + traceback.format_exc())
            with open(DO, "w") as f: f.write("idle")
            for _ in range(30): yield
            g.clear(); unreal.SystemLibrary.collect_garbage(); idle = time.time()
        else: time.sleep(.2)
        yield
    note("closing")
_hw = helper(); _hh = None; _hb = False
def _hk(_dt):
    global _hb
    if _hb: return                      # Unreal can call again while it is busy. Ignore that call
    _hb = True
    try: next(_hw)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_hh); unreal.SystemLibrary.quit_editor()
    except Exception: note("HELPER FAILED\n" + traceback.format_exc()); unreal.unregister_slate_post_tick_callback(_hh); unreal.SystemLibrary.quit_editor()
    finally: _hb = False
_hh = unreal.register_slate_post_tick_callback(_hk)
