# =====================================================================================
#  vr_film.py  -  a 3D VR video of L_Hub that can be watched in a headset without the PC
# =====================================================================================
#  HOW IT WORKS: two "eyes", 6.4 cm apart, glide from the plaza to the portal at walking height.
#  Each eye takes five square pictures (front, left, right, up, down). FFmpeg bends them into one
#  half-sphere picture per eye, side by side. That is the "VR180 3D" kind of video.
#  The camera never tilts or turns, because that is what makes people feel sick in VR.
#  It reads Saved/vr/mode.txt:  test = three still pictures.  film = the whole video.
#  It saves NOTHING into Content. Results: Saved/vr. Lines starting with # are notes.
# =====================================================================================
import os, time, glob, math, subprocess, traceback
import unreal
OUT = unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_saved_dir()) + "vr/"; TMP = OUT + "tmp/"
os.makedirs(TMP, exist_ok=True)
MODE = open(OUT + "mode.txt").read().strip() if os.path.exists(OUT + "mode.txt") else "test"
FPS, SECONDS, FACE, EYE, CHUNK, GAP = 30, 26, 1536, 2880, 30, 6.4        # GAP = distance between the eyes in cm
LOG = open(OUT + "log.txt", "a", encoding="utf-8")
def say(t): unreal.log("VRFILM: " + str(t)); LOG.write(time.strftime("%H:%M:%S ") + str(t) + "\n"); LOG.flush()
FF = next((p for p in glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Links\ffmpeg.exe")) + glob.glob(os.path.expandvars(r"%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg*\*\bin\ffmpeg.exe"))), "ffmpeg")
SIDES = (("r", 90, 0), ("l", -90, 0), ("u", 0, 90), ("d", 0, -90), ("f", 0, 0))

def stitch(pattern, out, extra):
    """Ten square pictures per frame in, one side-by-side VR picture out."""
    cmd = [FF, "-v", "error", "-y"]
    for eye in "LR":
        for s, _, _ in SIDES: cmd += ["-framerate", str(FPS), "-i", TMP + pattern % (eye, s)]
    f = "color=black:s=%dx%d:r=%d,split[k0][k1];" % (FACE, FACE, FPS)
    for e in (0, 1):
        f += "".join("[%d:v]" % (e * 5 + i) for i in range(5)) + "[k%d]hstack=6:shortest=1,v360=c6x1:hequirect:in_forder=rludfb:w=%d:h=%d:interp=cubic[e%d];" % (e, EYE, EYE, e)
    return subprocess.Popen(cmd + ["-filter_complex", f + "[e0][e1]hstack=2,format=yuv420p[v]", "-map", "[v]"] + extra + [out], stderr=open(OUT + "ffmpeg.txt", "a"), creationflags=0x08000000)

def job():
    reg = unreal.AssetRegistryHelpers.get_asset_registry()
    while reg.is_loading_assets(): yield
    unreal.EditorLoadingAndSavingUtils.load_map("/Game/GrappleRunner/Maps/L_Hub"); yield
    try: unreal.get_editor_subsystem(unreal.LevelEditorSubsystem).editor_set_viewport_realtime(True)
    except Exception as e: say("realtime: %s" % e)
    act = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); V = unreal.Vector
    pts = {}
    for a in act.get_all_level_actors():
        for t in a.tags:
            if str(t).startswith("GRFilm_Hub_"): pts[str(t)] = a.get_actor_location()
    P = [pts[k] for k in sorted(pts)]; say("walk points: %d, ffmpeg: %s, mode: %s" % (len(P), FF, MODE))
    if len(P) < 4: raise RuntimeError("the camera walk is missing from L_Hub")
    # one smooth line through the points, measured so the speed is even
    line = []
    for i in range(len(P) - 1):
        a, b, c, d = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for k in range(60):
            t = k / 60.0; q = []
            for w in ("x", "y", "z"):
                p0, p1, p2, p3 = getattr(a, w), getattr(b, w), getattr(c, w), getattr(d, w)
                q.append(.5 * (2 * p1 + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
            line.append(q)
    far = [0]
    for a, b in zip(line, line[1:]): far.append(far[-1] + math.dist(a, b))
    def at(u):
        u = min(max(u, 0), 1); e = .06                                     # gentle start and stop
        s = (u * u / (2 * e) if u < e else (1 - e - (1 - u) ** 2 / (2 * e) if u > 1 - e else u - e / 2)) / (1 - e) * far[-1]
        i = min(next((k for k, v in enumerate(far) if v >= s), len(far) - 1), len(line) - 1); j = max(i - 1, 0); g = (s - far[j]) / max(far[i] - far[j], .001)
        return V(*[line[j][w] + (line[i][w] - line[j][w]) * min(g, 1) for w in range(3)])
    say("the glide is %.0f m long, about %.1f m a second" % (far[-1] / 100, far[-1] / 100 / SECONDS))
    world = unreal.get_editor_subsystem(unreal.UnrealEditorSubsystem).get_editor_world(); cams = []
    for eye, off in (("L", -GAP / 2), ("R", GAP / 2)):
        for s, yaw, pitch in SIDES:
            c = act.spawn_actor_from_class(unreal.SceneCapture2D, at(0)); c.set_actor_rotation(unreal.Rotator(roll=0, pitch=pitch, yaw=yaw), False); k = c.get_component_by_class(unreal.SceneCaptureComponent2D)
            rt = unreal.RenderingLibrary.create_render_target2d(world, FACE, FACE, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
            for n, v in (("texture_target", rt), ("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ("fov_angle", 90.0), ("always_persist_rendering_state", True), ("capture_every_frame", False), ("capture_on_movement", False)): k.set_editor_property(n, v)
            # effects that only look at their own square would show as seams between the squares
            pp = k.get_editor_property("post_process_settings")
            for n, v in (("vignette_intensity", 0.0), ("bloom_intensity", 0.15), ("lens_flare_intensity", 0.0), ("motion_blur_amount", 0.0), ("scene_fringe_intensity", 0.0), ("film_grain_intensity", 0.0), ("local_exposure_highlight_contrast_scale", 1.0), ("local_exposure_shadow_contrast_scale", 1.0)):
                try: pp.set_editor_property("override_" + n, True); pp.set_editor_property(n, v)
                except Exception as e: say("no setting %s" % n)
            k.set_editor_property("post_process_settings", pp); cams.append((eye, s, off, c, k, rt))
    def go(u):
        p = at(u)
        for _, _, off, c, _, _ in cams: c.set_actor_location(V(p.x, p.y + off, p.z), False, True)
    def shoot(name):
        for eye, s, _, _, _, rt in cams: unreal.RenderingLibrary.export_render_target(world, rt, TMP, name % (eye, s))
    def snap():
        for x in cams: x[4].capture_scene()
    go(0); say("letting the level and its light settle"); end = time.time() + 120
    while time.time() < end: snap(); yield
    # ---- one brightness for every square. Measure what Unreal's own eye picks for the front view, then find the fixed number that gives the same
    def light(k, ev):
        pp = k.get_editor_property("post_process_settings")
        for n in ("auto_exposure_min_brightness", "auto_exposure_max_brightness"):
            pp.set_editor_property("override_" + n, ev is not None)
            if ev is not None: pp.set_editor_property(n, ev)
        k.set_editor_property("post_process_settings", pp)
    small = act.spawn_actor_from_class(unreal.SceneCapture2D, at(.45)); sk = small.get_component_by_class(unreal.SceneCaptureComponent2D); srt = unreal.RenderingLibrary.create_render_target2d(world, 64, 64, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB)
    for n, v in (("texture_target", srt), ("capture_source", unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR), ("fov_angle", 90.0), ("always_persist_rendering_state", True), ("capture_every_frame", False), ("capture_on_movement", False), ("post_process_settings", cams[0][4].get_editor_property("post_process_settings"))): sk.set_editor_property(n, v)
    def mean():
        c = unreal.RenderingLibrary.read_render_target(world, srt); return sum(x.r + x.g + x.b for x in c) / (3.0 * max(len(c), 1))
    for _ in range(150): sk.capture_scene(); yield
    want = mean(); lo, hi = -8.0, 16.0                                     # higher number = darker picture
    for _ in range(11):
        mid = (lo + hi) / 2; light(sk, mid)
        for _ in range(12): sk.capture_scene(); yield
        if mean() > want: lo = mid
        else: hi = mid
    EV = (lo + hi) / 2; say("brightness wanted %.1f, locked at %.2f, gives %.1f" % (want, EV, mean())); act.destroy_actor(small)
    for x in cams: light(x[4], EV)
    if MODE in ("test", "all"):
        for n, u in (("1_plaza", .04), ("2_gate", .5), ("3_through", .86)):
            go(u)
            for _ in range(60): snap(); yield
            shoot("t_%s_%s.png"); yield
            p = stitch("t_%s_%s.png", OUT + "test_%s.png" % n, ["-frames:v", "1"])
            while p.poll() is None: yield
            say("still picture: " + n)
    if MODE in ("film", "all"):
        go(0)
        for _ in range(60): snap(); yield
        total = FPS * SECONDS; busy = None; start = time.time()
        for n in range(total):
            c, i = divmod(n, CHUNK); go(n / (total - 1)); snap(); shoot("c%03d_%%s_%%s_%04d.png" % (c, i)); yield
            if i == CHUNK - 1:
                while busy and busy[0].poll() is None: yield
                if busy: [os.remove(x) for x in glob.glob(TMP + "c%03d_*" % busy[1])]
                busy = (stitch("c%03d_%%s_%%s_%%%%04d.png" % c, OUT + "part_%03d.mp4" % c, ["-c:v", "hevc_nvenc", "-preset", "p6", "-rc", "vbr", "-cq", "24", "-b:v", "0", "-tag:v", "hvc1"]), c)
                say("frame %d of %d, %.0f s so far" % (n + 1, total, time.time() - start))
        while busy[0].poll() is None: yield
        [os.remove(x) for x in glob.glob(TMP + "c*")]
        with open(OUT + "parts.txt", "w") as f: f.writelines("file 'part_%03d.mp4'\n" % c for c in range(total // CHUNK))
        r = subprocess.run([FF, "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", OUT + "parts.txt", "-c", "copy", "-tag:v", "hvc1", "-movflags", "+faststart", OUT + "GrappleRunner_Hub_180_LR.mp4"], creationflags=0x08000000)
        say("film joined, ffmpeg said %s" % r.returncode)
    say("VR DONE " + MODE)

_vw = job(); _vh = None; _vb = False
def _vt(_dt):
    global _vb
    if _vb: return
    _vb = True
    try: next(_vw)
    except StopIteration: unreal.unregister_slate_post_tick_callback(_vh); LOG.close(); unreal.SystemLibrary.quit_editor()
    except Exception: say("FAILED\n" + traceback.format_exc()); unreal.unregister_slate_post_tick_callback(_vh); unreal.SystemLibrary.quit_editor()
    finally: _vb = False
_vh = unreal.register_slate_post_tick_callback(_vt)
