# =====================================================================================
#  vr_swing3d.py  -  a full 360 degree VR video of the real swinging, in 3D (one picture per eye)
# =====================================================================================
#  HOW IT WORKS: two "eyes" 6.4 cm apart follow the player, six square cameras each. FFmpeg bends each six into a ball.
#  When you turn round in VR, your left eye ends up where your right eye was. So the back half of each ball
#  is taken from the other eye. That gives real depth in front and behind, fading out straight to the sides.
#  The left eye's ball goes on top, the right eye's below ("360 top-bottom").
#  The cameras move with the player but never turn. In VR, a world that turns by itself makes people sick.
#  Runs inside unreal_helper.py. It saves NOTHING into Content. Results: Saved/vr. Lines starting with # are notes.
# =====================================================================================
import os, time, glob, math, subprocess, traceback
import unreal
OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "vr/"; TMP = OUT + "tmp/"; os.makedirs(TMP, exist_ok=True)
GAP = 6.4                # distance between the eyes in cm, like a real person
DARKER = 1.1             # the start island is darker than the open sky, so the whole film is turned down by this much
SECONDS, FPS, FACE, CHUNK = 24, 30, 1536, 30; W2, H2 = 5120, 2560
LOG = open(OUT + "swing3d_log.txt", "a", encoding="utf-8")
def say(t): unreal.log("VRSWING: " + str(t)); LOG.write(time.strftime("%H:%M:%S ") + str(t) + "\n"); LOG.flush()
FF = next(iter(glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))), "ffmpeg")
SIDES = (("r", 90, 0), ("l", -90, 0), ("u", 0, 90), ("d", 0, -90), ("f", 0, 0), ("b", 180, 0))
les, ues = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem), unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem)
GS, RL = unreal.GameplayStatics, unreal.RenderingLibrary

EYES = (("L", -GAP / 2), ("R", GAP / 2))
def stitch(pattern, out, extra):
    cmd = [FF, "-v", "error", "-y"]
    for e, _ in EYES:
        for s, _, _ in SIDES: cmd += ["-framerate", str(FPS), "-i", TMP + pattern % (e + s)]
    q = W2 // 4; f = ""
    for i, e in enumerate("LR"):
        f += "".join("[%d:v]" % (i * 6 + n) for n in range(6)) + "hstack=6,v360=c6x1:equirect:in_forder=rludfb:w=%d:h=%d:interp=cubic,split=3[%sa][%sb][%sc];" % (W2, H2, e, e, e)
        f += "[%sa]crop=%d:%d:0:0[%s1];[%sb]crop=%d:%d:%d:0[%s2];[%sc]crop=%d:%d:%d:0[%s3];" % (e, q, H2, e, e, 2 * q, H2, q, e, e, q, H2, 3 * q, e)
    f += "[R1][L2][R3]hstack=3[top];[L1][R2][L3]hstack=3[low];[top][low]vstack=2,format=yuv420p[v]"
    return subprocess.Popen(cmd + ["-filter_complex", f, "-map", "[v]"] + extra + [out], stderr=open(OUT + "swing_ffmpeg.txt", "a"), creationflags=0x08000000)

def setup(k, rt, size):
    for n, v in (("texture_target", rt), ("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ("fov_angle", 90.0), ("always_persist_rendering_state", True), ("capture_every_frame", False), ("capture_on_movement", False)): k.set_editor_property(n, v)
    pp = k.get_editor_property("post_process_settings")
    for n, v in (("vignette_intensity", 0.0), ("bloom_intensity", 0.15), ("lens_flare_intensity", 0.0), ("motion_blur_amount", 0.0), ("scene_fringe_intensity", 0.0), ("film_grain_intensity", 0.0), ("local_exposure_highlight_contrast_scale", 1.0), ("local_exposure_shadow_contrast_scale", 1.0)):
        try: pp.set_editor_property("override_" + n, True); pp.set_editor_property(n, v)
        except Exception: pass
    k.set_editor_property("post_process_settings", pp)
def light(k, ev):
    pp = k.get_editor_property("post_process_settings")
    for n in ("auto_exposure_min_brightness", "auto_exposure_max_brightness"): pp.set_editor_property("override_" + n, True); pp.set_editor_property(n, ev)
    k.set_editor_property("post_process_settings", pp)

def job():
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    while reg.is_loading_assets(): yield
    try:                                                                    # don't slow down when another window is in front
        q = unreal.get_default_object(unreal.EditorPerformanceSettings); q.set_editor_property("throttle_cpu_when_not_foreground", False)
    except Exception as e: say("throttle: %s" % e)
    les.load_level("/Game/GrappleRunner/Maps/L_EndlessRun"); yield
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
    for a in act.get_all_level_actors():
        if a.get_class().get_name() == "GRStylizedNature": a.set_editor_property("cloud_count", 0)      # the old cartoon clouds, same as film_it.py
    # cameras can't be added once the game runs, so they are put in first. The level is never saved
    for s in [e + x[0] for e, _ in EYES for x in SIDES] + ["m"]:
        c = act.spawn_actor_from_class(unreal.SceneCapture2D, unreal.Vector(0, 0, 5000)); c.tags = ["VRCAP_" + s]
        c.get_component_by_class(unreal.SceneCaptureComponent2D).set_mobility(unreal.ComponentMobility.MOVABLE) if hasattr(c.get_component_by_class(unreal.SceneCaptureComponent2D), "set_mobility") else None
    for _ in range(60): yield
    les.editor_request_begin_play(); end = time.time() + 180
    while not ues.get_game_world() or not GS.get_player_pawn(ues.get_game_world(), 0):
        if time.time() > end: raise RuntimeError("Play did not start")
        yield
    W = ues.get_game_world()
    def cmd(c): unreal.SystemLibrary.execute_console_command(W, c)
    for c in ("gr.Hud 0", "r.MotionBlurQuality 0", "r.ViewDistanceScale 2", "foliage.LODDistanceScale 3"): cmd(c)
    cams, tiny, side = [], None, {}
    for s, yaw, pitch, off in [(e + x, yw, pt, o) for e, o in EYES for x, yw, pt in SIDES] + [("m", 0, 0, 0)]:
        a = GS.get_all_actors_with_tag(W, "VRCAP_" + s)[0]; k = a.get_component_by_class(unreal.SceneCaptureComponent2D); n = 64 if s == "m" else FACE
        rt = RL.create_render_target2d(W, n, n, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB); setup(k, rt, n); a.set_actor_rotation(unreal.Rotator(roll=0, pitch=pitch, yaw=yaw), False)
        if s == "m": tiny = (a, k, rt)
        else: cams.append((s, a, k, rt)); side[a] = off
        if s[-1] == "b":                                                        # looking back: leave out anything closer than 70 cm, which is only the stand-in's neck and collar
            try: k.set_editor_property("override_custom_near_clipping_plane", True); k.set_editor_property("custom_near_clipping_plane", 70.0)
            except Exception as e: say("near clip: %s" % e)
    def eye(): return GS.get_player_camera_manager(W, 0).get_camera_location() + unreal.Vector(14, 0, 6)      # a little forward and up, past the stand-in body's big fur collar
    def move(things):
        p = eye()
        for a in things: a.set_actor_location(p + unreal.Vector(0, side.get(a, 0), 0), False, True)      # the run goes along X, so left and right is Y
        return p
    say("playing; eyes at %s, mode %s" % (eye(), MODE)); end = time.time() + 60
    while time.time() < end: move([tiny[0]]); tiny[1].capture_scene(); yield     # let the world load in
    def mean(): c = RL.read_render_target(W, tiny[2]); return sum(x.r + x.g + x.b for x in c) / (3.0 * max(len(c), 1))
    want = mean(); lo, hi = -8.0, 16.0
    for _ in range(11):
        mid = (lo + hi) / 2; light(tiny[1], mid)
        for _ in range(12): tiny[1].capture_scene(); yield
        lo, hi = (mid, hi) if mean() > want else (lo, mid)
    EV = (lo + hi) / 2 + DARKER; say("brightness wanted %.1f, locked at %.2f" % (want, EV))
    for _, _, k, _ in cams: light(k, EV)
    # parts of the body that the player's own eyes never see in the game (marked "owner no see") must be hidden from these cameras too
    mine = [GS.get_player_pawn(W, 0)] + [a for a in GS.get_all_actors_of_class(W, unreal.Actor) if a.get_owner() == GS.get_player_pawn(W, 0) or a.get_attach_parent_actor() == GS.get_player_pawn(W, 0)]
    for a in mine:
        for m in a.get_components_by_class(unreal.PrimitiveComponent):
            secret = m.get_editor_property("owner_no_see"); say("part: %s / %s%s" % (a.get_class().get_name(), m.get_name(), "  (hidden from the player)" if secret else "")) if isinstance(m, (unreal.SkeletalMeshComponent, unreal.StaticMeshComponent)) and m.is_visible() else None
            if secret:
                for _, _, k, _ in cams: k.hide_component(m)
    def snap():
        p = move([c[1] for c in cams])
        for _, _, k, _ in cams: k.capture_scene()
        return p
    def shoot(name):
        for s, _, _, rt in cams: RL.export_render_target(W, rt, TMP, name % s)
    for _ in range(60): snap(); yield
    start = last = eye(); t0 = time.time(); top = 0
    if MODE == "test":
        cmd("gr.Auto 1")
        for n in range(30 * 14):
            p = snap()
            if n in (120, 330, 410):
                name = "swing3d_%03d" % n; shoot(name + "_%s.png"); w = stitch(name + "_%s.png", OUT + name + ".jpg", ["-frames:v", "1", "-q:v", "2"])
                while w.poll() is None: time.sleep(.05)
                say("still %s at %s" % (name, p))
            yield; yield                                                    # two game steps of 1/60 s = one film frame
    else:
        total, busy = SECONDS * FPS, None
        for n in range(total):
            if n == FPS: cmd("gr.Auto 1")                                   # one calm second first
            p = snap(); c, i = divmod(n, CHUNK); shoot("s%03d_%%s_%04d.png" % (c, i))
            d = (p - last).length() * FPS / 100; top = max(top, d if n else 0); last = p; yield; yield
            if i == CHUNK - 1:
                while busy and busy[0].poll() is None: time.sleep(.05)      # the game must stand still here, so don't hand control back
                if busy: [os.remove(x) for x in glob.glob(TMP + "s%03d_*" % busy[1])]
                busy = (stitch("s%03d_%%s_%%%%04d.png" % c, OUT + "swing3d_part_%03d.mp4" % c, ["-c:v", "hevc_nvenc", "-preset", "p6", "-rc", "vbr", "-cq", "24", "-b:v", "60M", "-maxrate", "90M", "-bufsize", "90M", "-tag:v", "hvc1"]), c)
                say("frame %d of %d, %.0f s so far, fastest %.0f m/s, %.0f m travelled" % (n + 1, total, time.time() - t0, top, (p - start).length() / 100))
        while busy[0].poll() is None: yield
        [os.remove(x) for x in glob.glob(TMP + "s*")]
        with open(OUT + "swing3d_parts.txt", "w") as f: f.writelines("file 'swing3d_part_%03d.mp4'\n" % c for c in range(total // CHUNK))
        r = subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", OUT + "swing3d_parts.txt", "-c", "copy", "-tag:v", "hvc1", "-movflags", "+faststart", OUT + "GrappleRunner_Swing_3D_360_TB.mp4"], creationflags=0x08000000)
        say("film joined, ffmpeg said %s" % r.returncode)
    say("SWING DONE " + MODE); les.editor_request_end_play()
    for _ in range(30): yield

