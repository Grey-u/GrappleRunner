# =====================================================================================
#  run_all.py  -  the whole look update in ONE go, hands-off.
#  After Tools/Rebuild.bat has reopened Unreal: paste this file's full path into the
#  Python box at the bottom of the editor and press Enter. Then leave it ~3 minutes.
#  Results land in Saved/run_all/ (a log plus screenshots), which Claude reads.
# =====================================================================================
#  WHAT IT DOES, IN ORDER
#   1. opens L_Endless
#   2. imports the solid Blender rocks + builds the real-stone material (import_solid_rocks.py)
#   3. the look passes: real sky, green mixed-height grass, real plants, solid rocks and
#      roots, real stone on the islands (realism_pass2.py, which runs realism_pass.py first)
#   4. the paper-mesh audit (report only: paper_audit.py)
#   5. presses Play, counts any paper pieces left in the running game (the game code swaps
#      them for solid ones as Play starts), and takes screenshots with test cameras: your
#      view, your hands from the front and side, the hip gauge from above, the scenery from
#      behind you, and the hands again with the player body's shoulders hidden
#   6. stops Play and writes Saved/run_all/DONE.txt
#  It does NOT save the level and does not move or delete anything.
#  Why the waiting: Unreal needs a few frames between steps (loading, starting Play), so
#  this runs as a tiny step-by-step machine on the editor's frame tick.
# =====================================================================================
import os, time, traceback
import unreal

PROJ = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())
OUT = PROJ + "Saved/run_all/"
os.makedirs(OUT, exist_ok=True)
LOG = OUT + "log.txt"
open(LOG, "w").write("run_all started %s\n" % time.ctime())
lsub = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
usub = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
cams = {"cam": None}

def note(m):
    unreal.log("RUN_ALL: " + m)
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

def place_test_camera():
    """A camera placed in the level BEFORE Play (Python can't create one inside a running
    game); Play copies it, and we move that copy around like a photographer."""
    asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in asub.get_all_level_actors():
        if a.actor_has_tag("GRTestCam"):
            asub.destroy_actor(a)
    cam = asub.spawn_actor_from_class(unreal.CameraActor, unreal.Vector(0, 0, 0))
    cam.set_editor_property("tags", [unreal.Name("GRTestCam")])
    note("test camera placed")

def remove_test_camera():
    asub = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in asub.get_all_level_actors():
        if a.actor_has_tag("GRTestCam"):
            asub.destroy_actor(a)

def aim_camera(label, p, q):
    w = usub.get_game_world()
    cams = unreal.GameplayStatics.get_all_actors_with_tag(w, "GRTestCam") if w else []
    if not cams:
        note("no test camera in the game for " + label)
        return
    cam = cams[0]
    cam.set_actor_location_and_rotation(p, unreal.MathLibrary.find_look_at_rotation(p, q), False, True)
    unreal.GameplayStatics.get_player_controller(w, 0).set_view_target_with_blend(cam, 0.0)
    note("camera: " + label)

def photograph(label, at, look_at):
    w, e, yaw = eyes()
    if e is None:
        note("no player view for " + label)
        return
    aim_camera(label, frame(*at), frame(*look_at))

def cave_shot(label, inside):
    """Point the camera at the nearest cave the run has built (outside view, or from its mouth)."""
    w, e, yaw = eyes()
    caves = unreal.GameplayStatics.get_all_actors_with_tag(w, "GRCave") if w else []
    if not caves or e is None:
        note("no cave built yet for " + label)
        return
    cave = min(caves, key=lambda c: (c.get_actor_location() - e).length())
    o, ext = cave.get_actor_bounds(False)
    fwd = cave.get_actor_forward_vector()
    if inside:
        p = o - fwd * (ext.x * 0.55) + unreal.Vector(0, 0, 0)
        q = o + fwd * (ext.x * 0.3)
    else:
        side = cave.get_actor_right_vector()
        p = o + side * (max(ext.x, ext.y) * 1.6) + unreal.Vector(0, 0, ext.z * 0.6) - fwd * ext.x * 0.4
        q = o
    aim_camera(label, p, q)

def shot(label):
    unreal.SystemLibrary.execute_console_command(usub.get_game_world(), "HighResShot 1600x900")
    note("screenshot: %s at %s" % (label, time.strftime("%H:%M:%S")))

def back_to_player():
    w = usub.get_game_world()
    pc = unreal.GameplayStatics.get_player_controller(w, 0)
    rigs = unreal.GameplayStatics.get_all_actors_of_class(w, unreal.GrappleRig)
    if pc and rigs:
        pc.set_view_target_with_blend(rigs[0], 0.0)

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
    (5,   lambda: lsub.load_level("/Game/GrappleRunner/Maps/L_Endless")),
    (120, lambda: run_script("import_solid_rocks.py")),
    (30,  lambda: run_script("fix_look.py")),
    (30,  lambda: run_script("realism_pass2.py")),
    (30,  lambda: run_script("paper_audit.py")),
    (10,  lambda: place_test_camera()),
    (30,  lambda: lsub.editor_request_begin_play()),
    (600, lambda: count_paper_in_play()),
    (10,  lambda: shot("A your own view")),
    (20,  lambda: photograph("hands, from in front", (115, 35, 5), (45, 0, -28))),
    (15,  lambda: shot("B hands from in front")),
    (10,  lambda: photograph("hands, from the side", (40, 110, -10), (45, 0, -28))),
    (15,  lambda: shot("C hands from the side")),
    (10,  lambda: photograph("hip gauge, from above", (75, -10, -20), (28, -26, -78))),
    (15,  lambda: shot("D hip gauge")),
    (10,  lambda: photograph("scenery, behind and above you", (-600, 0, 250), (800, 0, -100))),
    (25,  lambda: shot("E scenery")),
    (10,  lambda: cave_shot("a cave from outside", False)),
    (40,  lambda: shot("H cave outside")),
    (10,  lambda: cave_shot("a cave from its mouth, looking in", True)),
    (40,  lambda: shot("I cave inside")),
    (10,  lambda: (hide_shoulders(), photograph("hands from in front, shoulders hidden", (115, 35, 5), (45, 0, -28)))),
    (15,  lambda: shot("F hands, shoulders hidden")),
    (10,  lambda: (back_to_player(), None)),
    (15,  lambda: shot("G your own view, shoulders hidden")),
    (40,  lambda: lsub.editor_request_end_play()),
    (20,  lambda: remove_test_camera()),
    (20,  lambda: open(OUT + "DONE.txt", "w").write("done %s\n" % time.ctime())),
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
