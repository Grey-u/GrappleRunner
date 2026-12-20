# =====================================================================================
#  run_fix.py  -  second hands-off run (after run_all.py). Paste its full path into the
#  Python box and press Enter, then leave Unreal alone for ~2 minutes.
# =====================================================================================
#  1. reruns the look pass on the open level: now also swaps the paper pieces hidden inside
#     the islands' grouped ("instanced") parts (cone stalactites, Brushify roots, flat
#     "Overgrowth" sheets, spiky cliffs) for the solid Blender pieces, and strips the old
#     Brushify paint that was covering the real-stone material (why the rocks looked grey)
#  2. paper audit again
#  3. Play, then test cameras (a camera placed in the world for a moment, like a photographer):
#       - in front of you, looking back at your hands on the blades
#       - above your hip, looking at the gas gauge
#       - behind and above you, looking at the scenery ahead
#     plus the same hands shot with the player body's shoulders hidden
#  4. stops Play. Results: Saved/run_all/ (log) and Saved/Screenshots/WindowsEditor/.
#  Nothing is saved, moved or deleted.
# =====================================================================================
import os, time, traceback
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
OUT = PROJ + "Saved/run_all/"
os.makedirs(OUT, exist_ok=True)
LOG = OUT + "log_fix.txt"
open(LOG, "w").write("run_fix started %s\n" % time.ctime())
lsub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
usub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
cams = {"cam": None}

def note(m):
    unreal.log("RUN_FIX: " + m)
    with open(LOG, "a") as f:
        f.write(m + "\n")

def run_script(name):
    try:
        exec(open(PROJ + "Scripts/" + name).read(), {"__name__": "__main__"})
        note("ok   " + name)
    except Exception:
        note("FAIL " + name + "\n" + traceback.format_exc())

def eyes():
    """Where your view is: Unreal's own player camera (works whatever the pawn is)."""
    w = usub.get_game_world()
    pcm = unreal.GameplayStatics.get_player_camera_manager(w, 0) if w else None
    if pcm:
        return w, pcm.get_camera_location(), pcm.get_camera_rotation().yaw
    return w, None, 0.0

def count_paper_in_play():
    """Proof the game swapped the paper pieces: count any still in the running game."""
    w = usub.get_game_world()
    bad = ("S_Stalagtite", "S_Roots_", "S_Overgrowth", "S_Cliff_Spiky", "_tier_1")
    n, mist = 0, 0
    for a in unreal.GameplayStatics.get_all_actors_of_class(w, unreal.Actor):
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            m = c.get_editor_property("static_mesh")
            if not m:
                continue
            if any(b in m.get_name() for b in bad):
                n += c.get_instance_count() if isinstance(c, unreal.InstancedStaticMeshComponent) else 1
            if m.get_path_name().startswith("/Engine/BasicShapes/Plane") and c.is_visible():
                mist += 1
    note("PAPER PIECES LEFT IN THE RUNNING GAME: %d (visible big planes: %d)" % (n, mist))

def frame(fwd, side, up):
    """A point in front/right/up of your eyes (cm), turned with where you face."""
    w, e, yaw = eyes()
    r = unreal.Rotator(roll=0.0, pitch=0.0, yaw=yaw)
    return e + r.get_forward_vector() * fwd + r.get_right_vector() * side + unreal.Vector(0, 0, up)

def photograph(label, at, look_at):
    w, e, yaw = eyes()
    if e is None:
        note("no player found for " + label)
        return
    p, q = frame(*at), frame(*look_at)
    rot = unreal.MathLibrary.find_look_at_rotation(p, q)
    cam = unreal.GameplayStatics.begin_deferred_actor_spawn_from_class(w, unreal.CameraActor, unreal.Transform(p, rot, unreal.Vector(1, 1, 1)))
    cam = unreal.GameplayStatics.finish_spawning_actor(cam, unreal.Transform(p, rot, unreal.Vector(1, 1, 1)))
    cams["cam"] = cam
    pc = unreal.GameplayStatics.get_player_controller(w, 0)
    pc.set_view_target_with_blend(cam, 0.0)
    note("camera: " + label)

def shot(label):
    unreal.SystemLibrary.execute_console_command(usub.get_game_world(), "HighResShot 1600x900")
    note("screenshot: %s at %s" % (label, time.strftime("%H:%M:%S")))

def back_to_player():
    w = usub.get_game_world()
    pc = unreal.GameplayStatics.get_player_controller(w, 0)
    rigs = unreal.GameplayStatics.get_all_actors_of_class(w, unreal.GrappleRig)
    if pc and rigs:
        pc.set_view_target_with_blend(rigs[0], 0.0)
    if cams["cam"]:
        cams["cam"].destroy_actor()
        cams["cam"] = None

def hide_shoulders():
    w = usub.get_game_world()
    for rig in unreal.GameplayStatics.get_all_actors_of_class(w, unreal.GrappleRig):
        for c in rig.get_components_by_class(unreal.SkeletalMeshComponent):
            a = c.get_editor_property("skinned_asset")
            if a and "Kwang" in a.get_name():
                for b in ("clavicle_l", "clavicle_r"):
                    if c.get_bone_index(b) != -1:
                        c.hide_bone_by_name(b, unreal.PhysBodyOp.PBO_NONE)
                note("body shoulders hidden for the test")

STEPS = [
    (5,   lambda: run_script("realism_pass2.py")),
    (30,  lambda: run_script("paper_audit.py")),
    (30,  lambda: lsub.editor_request_begin_play()),
    (600, lambda: shot("A your own view")),
    (20,  lambda: photograph("hands, from in front", (115, 35, 5), (45, 0, -28))),
    (15,  lambda: shot("B hands from in front")),
    (10,  lambda: photograph("hands, from the side", (40, 110, -10), (45, 0, -28))),
    (15,  lambda: shot("C hands from the side")),
    (10,  lambda: photograph("hip gauge, from above", (75, -10, -20), (28, -26, -78))),
    (15,  lambda: shot("D hip gauge")),
    (10,  lambda: photograph("scenery, behind and above you", (-600, 0, 250), (800, 0, -100))),
    (25,  lambda: shot("E scenery")),
    (10,  lambda: (hide_shoulders(), photograph("hands from in front, shoulders hidden", (115, 35, 5), (45, 0, -28)))),
    (15,  lambda: shot("F hands, shoulders hidden")),
    (10,  lambda: (back_to_player(), None)),
    (15,  lambda: shot("G your own view, shoulders hidden")),
    (40,  lambda: lsub.editor_request_end_play()),
    (20,  lambda: open(OUT + "DONE_fix.txt", "w").write("done %s\n" % time.ctime())),
]
state = {"i": 0, "wait": STEPS[0][0], "busy": False, "h": None}

def tick(dt):
    if state["busy"]:
        return
    state["busy"] = True
    try:
        if state["wait"] > 0:
            state["wait"] -= 1
            return
        i = state["i"]
        try:
            STEPS[i][1]()
        except Exception:
            note("FAIL step %d\n%s" % (i, traceback.format_exc()))
        state["i"] = i + 1
        if state["i"] >= len(STEPS):
            unreal.unregister_slate_post_tick_callback(state["h"])
            note("ALL DONE")
            return
        state["wait"] = STEPS[state["i"]][0]
    finally:
        state["busy"] = False

state["h"] = unreal.register_slate_post_tick_callback(tick)
note("running - leave Unreal alone for about 2 minutes")
