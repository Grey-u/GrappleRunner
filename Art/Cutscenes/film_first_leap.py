"""
film_first_leap.py  -  "First Leap": the opening cutscene
==========================================================
THE STORY (about 12 seconds)
  A  Dawn above the clouds. A deer grazes on a floating island; drift rays glide past.
  B  The runner sprints along the island, blades out.
  C  Across the gap, a giant stone statue lifts its head. The Warden is awake.
  D  Close on its face: the eyes light.
  E  She leaps off the edge and fires both cables. Title.

HOW TO READ THIS (no coding experience needed)
  Lines starting with # are notes. Metres. 24 frames = 1 second. The film is a set of SHOTS;
  each has a length, a camera and the things that move in it. Change a number, render again.
Run:  python3 film_first_leap.py still          one test picture from every shot
      python3 film_first_leap.py A              render shot A (or B, C, D, E)
      python3 film_first_leap.py join           stitch the shots together and add the title
"""
import math, os, sys
import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector
from scipy.ndimage import label
from skimage.measure import marching_cubes
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, "..")
for d in ("Cutscenes", "Avatar", "Creatures", "Enemies"): sys.path.insert(0, os.path.join(ART, d))
import filmkit as K, avatar as A, make_skyray as RAY, make_colossus as WAR
OUT = os.environ.get("GR_FRAMES", "/tmp/film"); WARDEN = os.environ.get("GR_WARDEN", "/tmp/colossus.blend"); os.makedirs(OUT, exist_ok=True)
LENGTH = dict(A=56, B=38, C=56, D=30, E=42); W, H, SAMPLES = 896, 504, 6
rng = np.random.default_rng(11); EDGE = -13.0                     # she jumps at y = -13


# ---------------------------------------------------------------- the world
def island(name, at, rx, ry, deep, cell, mat, seed, moss=1.25, path=False):
    """A floating island: flat mossy top, ragged rock tapering underneath. Solid all round."""
    lo = np.array((-rx * 1.35, -ry * 1.35, -deep * 1.15)); hi = np.array((rx * 1.35, ry * 1.35, 2.4)); ax = [np.arange(a, b, cell) for a, b in zip(lo, hi)]; X = np.stack(np.meshgrid(*ax, indexing="ij"), -1); P = X.reshape(-1, 3); z = P[:, 2]
    r = np.hypot(P[:, 0] / rx, P[:, 1] / ry); r = r + .16 * K.bumps(P * (1, 1, .35), 9, seed, 4) + .05 * K.bumps(P, 2.6, seed + 1, 4); down = np.clip(-z / deep, 0, 1.2); wide = (1 - down ** 1.15) * (1 - .22 * K.step(-z, .3, 3)); side = (r - wide) * min(rx, ry) * .8
    ledge = .45 * np.abs(((z * .55 + .35 * K.bumps(P, 7, seed + 2, 2)) % 1) - .5); top = z - .30 * K.bumps(P * (1, 1, 0), 5, seed + 3, 4) * (K.step(np.abs(P[:, 0]), .8, 3.5) if path else 1) + (0 if path else .1)
    d = np.maximum(side - ledge * (z < -.6) + .30 * K.bumps(P, 1.9, seed + 4, 5) * K.step(-z, .1, 1.5), top); d = d.reshape(X.shape[:3]); d = np.pad(d, 1, constant_values=5.0); lab, n = label(d < 0)
    if n > 1: big = np.argmax(np.bincount(lab.ravel())[1:]) + 1; d = np.where((d < 0) & (lab != big), .3, d)
    v, f, _, _ = marching_cubes(d, 0.0); v = (v - 1) * cell + lo; me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], f.tolist()); me.shade_smooth(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    bpy.context.view_layer.update(); K.tag(o, 2.2, moss, seed=seed); me.materials.append(mat); o.location = at; return o

def grass(land, count, near, reach, mask=None, tall=1.0):
    """Clumps of real curved blades that sway, thickest near the camera's subject."""
    S = bpy.context.scene; m = bpy.data.materials.new("grass"); n = K.Net(m); t = n.attr("tip"); oi = n.new("ObjectInfo"); c = n.mix(t, (.018, .034, .008), (.21, .25, .065)); c = n.mix(n.math("MULTIPLY", oi.outputs["Random"], .55), c, n.mix(t, (.04, .04, .012), (.36, .31, .13))); n.put(n.p.inputs["Base Color"], c); n.p.inputs["Roughness"].default_value = .6; tr = n.new("BsdfTranslucent"); n.put(tr.inputs[0], c); mx = n.new("MixShader"); mx.inputs[0].default_value = .42; n.put(mx.inputs[1], n.p.outputs[0]); n.put(mx.inputs[2], tr.outputs[0]); n.put(n.out.inputs[0], mx.outputs[0]); K.air(n); kinds = []
    for k in range(5):
        V, F, T = [], [], []
        for b in range(34):
            a = rng.uniform(0, 6.28); r = .16 * math.sqrt(rng.uniform()); h = rng.uniform(.13, .34) * tall; lean = rng.uniform(.15, .7) * h; d = rng.uniform(0, 6.28); w = rng.uniform(.003, .0055); i0 = len(V); side = (-math.sin(d) * w, math.cos(d) * w)
            for j in range(4): u = j / 4; x, y, z = r * math.cos(a) + math.cos(d) * lean * u * u, r * math.sin(a) + math.sin(d) * lean * u * u, h * u * (1 - .18 * u); V += [(x - side[0] * (1 - u * .6), y - side[1] * (1 - u * .6), z), (x + side[0] * (1 - u * .6), y + side[1] * (1 - u * .6), z)]; T += [u, u]
            V.append((r * math.cos(a) + math.cos(d) * lean, r * math.sin(a) + math.sin(d) * lean, h * .82)); T.append(1); F += [(i0 + 2 * j, i0 + 2 * j + 1, i0 + 2 * j + 3, i0 + 2 * j + 2) for j in range(3)] + [(i0 + 6, i0 + 7, i0 + 8)]
        me = bpy.data.meshes.new(f"clump{k}"); me.from_pydata(V, [], F); me.attributes.new("tip", "FLOAT", "POINT").data.foreach_set("value", np.array(T, np.float32)); me.materials.append(m); kinds.append(me)
        V = np.array(V); T = np.array(T)[:, None]; tmp = bpy.data.objects.new("sway", me); S.collection.objects.link(tmp); tmp.shape_key_add(name="Basis"); sk = tmp.shape_key_add(name="wind"); sk.data.foreach_set("co", (V + T ** 1.6 * np.array((.02, .085, -.015)) * tall).astype(np.float32).ravel()); tmp.location = (0, 0, -900)
        for f in range(1, 80, 5): sk.value = .5 + .32 * math.sin(f * .16 + k * 1.3) + .15 * math.sin(f * .41 + k); sk.keyframe_insert("value", frame=f)
    me = land.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); q = np.empty_like(v).ravel(); me.vertices.foreach_get("normal", q); up = q.reshape(-1, 3)[:, 2] > .86; v = v[up] + np.array(land.location); dist = np.linalg.norm(v[:, :2] - np.array(near), axis=1); w = np.exp(-(dist / reach) ** 2) * K.step(K.bumps(v, 3.2, 21, 3), -.75, .2)
    if mask is not None: w = w * mask(v)
    w = w / w.sum(); pick = rng.choice(len(v), count, p=w); jit = rng.uniform(-.14, .14, (count, 2))
    for i, j in zip(pick, jit): o = bpy.data.objects.new("g", kinds[rng.integers(5)]); S.collection.objects.link(o); o.location = (v[i, 0] + j[0], v[i, 1] + j[1], v[i, 2] - .02); o.rotation_euler = (rng.normal(0, .08), rng.normal(0, .08), rng.uniform(0, 6.28)); o.scale = (rng.uniform(.7, 1.35),) * 3

def world(shot):
    """Everything that stays still. Faraway pieces are the game's own rocks and caves."""
    S = bpy.context.scene; K.sky(); K.cloud_sea(cells=460); rock = K.stone("rock", 2.6); far = K.stone("far", 7)
    main = island("main", (0, 0, 0), 10.5, 15.5, 21, .27 if shot in "AB" else .36, rock, 3, path=True); C = f"{ART}/Caves/SM_GR_"
    if shot in "CDE": island("throne", (0, -42, -5.0), 13, 13, 26, .42, rock, 8)
    # name, where, how big (metres), turned by
    for n, at, k, r in (("Crag_A", (-62, 44, -22), 46, .4), ("Crag_B", (-112, 66, -30), 78, 1.9), ("Cave_Arch", (-52, 128, 2), 52, 1.1), ("Crag_A", (34, 120, -26), 60, 2.6), ("Crag_B", (-190, 150, -40), 130, .3), ("Crag_A", (-150, 4, -30), 70, 3.3), ("Crag_B", (74, -108, -28), 74, .9), ("Crag_A", (-70, -130, -26), 84, 4.1), ("Cave_Arch", (128, -170, 4), 64, 2.4), ("Crag_B", (-30, -230, -40), 150, 5.2), ("HangRock_B", (30, -120, 24), 26, 1.0), ("HangRock_A", (-40, 78, 20), 14, 2.0)):
        if (at[1] > 0) != (shot in "ABE"): continue                          # this shot looks the other way: leave it out, it renders faster
        o = K.rock(f"{C}{n}.fbx", at, 1, (0, 0, r), far, 6.0, 1.15, big=k)
        if len(o.data.polygons) > 90000: d = o.modifiers.new("thin", "DECIMATE"); d.ratio = 80000 / len(o.data.polygons)
    return main

def ground(land, x, y):
    ok, p, *_ = land.ray_cast(Vector((x, y, 2.3)) - land.location, Vector((0, 0, -1))); return p.z + land.location.z if ok else 0.0

def rays(paths, start=1, end=80):
    """Drift rays gliding along straight, slightly rising lines, each out of step with the others."""
    first, _ = RAY.build(); group = [o for o in bpy.data.objects if o == first or o.parent == first]
    for k, (a, b, size, off) in enumerate(paths):
        if k == 0: arm = first
        else:
            arm = first.copy(); bpy.context.scene.collection.objects.link(arm)
            for o in group[0:]:
                if o is first: continue
                c = o.copy(); c.parent = arm; bpy.context.scene.collection.objects.link(c)
                for m in c.modifiers: m.object = arm
        act = RAYFLAP; ad = arm.animation_data or arm.animation_data_create(); ad.action = None; tr = ad.nla_tracks.new(); st = tr.strips.new("flap", 1, act); st.repeat = 4; st.frame_start = 1 - off; ad.use_nla = True
        d = Vector(b) - Vector(a); arm.scale = (size,) * 3; e = bpy.data.objects.new("path", None); bpy.context.scene.collection.objects.link(e); arm.parent = e; e.rotation_euler = (math.atan2(d.z, math.hypot(d.x, d.y)) * .6, .12 * (-1) ** k, math.atan2(d.y, d.x) + math.pi / 2); e.location = a; e.keyframe_insert("location", frame=start); e.location = b; e.keyframe_insert("location", frame=end)
        straight(e)

def straight(o):
    """Make an object's keys move at a steady speed (no slow start and stop)."""
    for c in curves(o.animation_data.action):
        for k in c.keyframe_points: k.interpolation = "LINEAR"
def curves(act):
    try: return list(act.fcurves)
    except AttributeError: return [c for l in act.layers for s in l.strips for b in s.channelbags for c in b.fcurves]

def deer(at, turn, frames):
    """The Rocketbox roe deer (MIT): grazing, then something makes it look up."""
    d = f"{A.RB}/Assets/Animals/Deer_Roe_Tabby_01/"; new = A._new(d + "Export/Deer_Roe_Tabby_01.fbx"); arm = next(o for o in new if o.type == "ARMATURE"); ob = next(o for o in new if o.type == "MESH"); m = bpy.data.materials.new("deer"); n = K.Net(m); i = n.new("TexImage"); i.image = bpy.data.images.load(d + "Textures/roe_deer_tabby_color.tga"); n.put(n.p.inputs["Base Color"], i.outputs[0]); n.p.inputs["Roughness"].default_value = .75; n.p.inputs["Sheen Weight"].default_value = .3; b = n.new("Bump"); b.inputs["Strength"].default_value = .4; b.inputs["Distance"].default_value = .004; n.put(b.inputs["Height"], i.outputs[0]); n.put(n.p.inputs["Normal"], b.outputs[0]); K.air(n); ob.data.materials.clear(); ob.data.materials.append(m); ob.data.shade_smooth()
    e = bpy.data.objects.new("deer", None); bpy.context.scene.collection.objects.link(e); [setattr(o, "parent", e) for o in new if not o.parent]; e.location = at; e.rotation_euler = (0, 0, turn); arm.animation_data_clear(); AM = arm.matrix_world.to_3x3().normalized()
    def bend(name, deg, f, axis=(1, 0, 0)):
        p = arm.pose.bones["roe_deer " + name]; p.rotation_mode = "QUATERNION"; R = Matrix.Rotation(math.radians(deg), 3, axis); M = AM @ p.bone.matrix_local.to_3x3(); p.rotation_quaternion = (M.inverted() @ R @ M).to_quaternion(); p.keyframe_insert("rotation_quaternion", frame=f)
    for f, up in frames:
        for k, v in (("Neck", -30), ("Neck1", -24), ("Neck2", -14), ("Head", 26)): bend(k, v * up, f)
        bend("Ear L", 24 * up, f, (0, 0, 1)); bend("Ear R", -24 * up, f, (0, 0, 1))
    return e

def warden(shot):
    """The statue, on its own island, facing her."""
    with bpy.data.libraries.load(WARDEN) as (src, dst): dst.objects = [o for o in src.objects]
    for o in dst.objects:
        if o: bpy.context.scene.collection.objects.link(o)
    arm = next(o for o in dst.objects if o.type == "ARMATURE"); body = next(o for o in dst.objects if o.name.startswith("SK_GR")); K.tag(body, 1.4, 1.12); me = body.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); g = np.empty(len(v), np.float32); me.attributes["moss"].data.foreach_get("value", g); g -= 3 * ((v[:, 1] < -.35) & (v[:, 2] > 10.2) & (v[:, 2] < 11.75) & (np.abs(v[:, 0]) < .9)); me.attributes["moss"].data.foreach_set("value", g);      # no moss on the face
    K.stone("warden", 1.9, old=body.data.materials[0], haze=.8); arm.rotation_euler = (0, 0, math.pi); arm.location = (0, -40, -5.1); arm.animation_data_clear()
    P = lambda f, a, r=WAR.DROP: WAR.pose(arm, f, a, r)
    if shot == "C": P(1, WAR.SLEEP); P(10, WAR.SLEEP); P(44, WAR.LIFT, (0, .1, -2.3)); P(74, WAR.REACH, (0, -.2, -2.2))
    elif shot == "D": P(1, dict(WAR.SLEEP, neck=(8, 0, 0), head=(6, 0, 0), chest=(8, 0, 0))); P(26, WAR.LIFT, (0, .1, -2.3)); P(40, dict(WAR.LIFT, head=(-20, 0, -4)), (0, .1, -2.3))
    else: P(1, WAR.REACH, (0, -.2, -2.2)); P(60, dict(WAR.REACH, chest=(12, 0, 20), upperarm_r=(-104, -14, -10)), (0, -.3, -2.1))
    m = bpy.data.materials["M_Warden_Core"]; e = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; on = dict(C=(26, 40), D=(10, 20), E=(-9, -8))[shot]
    for f, v in ((on[0] - 1, .05), (on[0], .05), (on[0] + 3, 5), (on[0] + 5, 1.2), (on[1], 9)): e.default_value = v; e.keyframe_insert("default_value", frame=f)
    return arm

def rubble(centre, spread, n, t0, floor):
    """Loose stones shaken off as it moves. Each falls under real gravity."""
    m = K.stone("bits", .7, haze=.8); src = []
    for k in range(4): o = K.rock(f"{ART}/Caves/SM_GR_Crag_{'AB'[k % 2]}.fbx", (0, 0, -900), 1, (k, k * 2, 0), m, 3, .5); s = max(max(abs(c) for c in v.co) for v in o.data.vertices) * 2; o.data.transform(Matrix.Scale(1 / s, 4)); src.append(o.data)
    for i in range(n):
        o = bpy.data.objects.new("bit", src[i % 4]); bpy.context.scene.collection.objects.link(o); o.scale = (rng.uniform(.10, .5) ** 1.3,) * 3; p = np.array(centre) + rng.normal(size=3) * spread; v = rng.normal(size=3) * (.7, .7, .3); s = t0 + rng.uniform(0, 34); r = rng.normal(size=3) * 3
        for f in range(1, 75, 3): t = max(0, (f - s) / 24); z = max(floor, p[2] + v[2] * t - 4.9 * t * t); o.location = (p[0] + v[0] * t, p[1] + v[1] * t, z) if t > 0 else (0, 0, -900); o.rotation_euler = r * t; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f)
        straight(o)

def move(cam, keys, S):
    """Slide a camera between set positions: (frame, where, looking at)."""
    for f, a, b in keys: cam.location = a; cam.rotation_mode = "QUATERNION"; q = (Vector(b) - Vector(a)).to_track_quat("-Z", "Y"); q = -q if cam.rotation_quaternion.dot(q) < 0 else q; cam.rotation_quaternion = q; cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_quaternion", frame=f)
    straight(cam); S.camera = cam

# ---------------------------------------------------------------- the shots
def build(shot):
    global RAYFLAP
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 24; N = LENGTH[shot]; main = world(shot); fr = range(1, N + 1)
    if shot in "ACE":
        a0, _ = RAY.build("tmp"); RAYFLAP = a0.animation_data.action
        for o in [o for o in bpy.data.objects if o == a0 or o.parent == a0]: bpy.data.objects.remove(o)
        RAYFLAP.use_fake_user = True
    if shot == "A":
        x, y = -4.6, 2.0; deer((x, y, ground(main, x, y) - .01), 2.15, ((1, 0), (24, 0), (42, 1), (64, 1))); grass(main, 3600, (-1.5, .2), 4.2, tall=.95)
        rays((((-8, 40, 3), (-46, 26, 7), 1.0, 10), ((6, 58, 9), (-40, 46, 12), 1.0, 40), ((-30, 66, 0), (-74, 50, 3), 1.0, 60)))
        move(K.camera((0, 0, 0), (0, 1, 0), 34), ((1, (.7, -2.6, 1.05), (-5.4, 4.2, 1.35)), (N, (.1, -2.2, 1.15), (-5.7, 4.2, 1.55))), S)
    if shot in "BCE":
        run, idle = A.Motion("f_run_fast_01"), A.Motion("f_idle_look_around_01"); R = A.Runner(); R.kit(); v = 5.38 * 1.05; calm = idle.at(.5)[0]; wide = {"L UpperArm": ((0, 1, 0), -24), "R UpperArm": ((0, 1, 0), 24)}
        if shot == "B":
            Y = lambda f: 6.5 - v * (f - 1) / 24
            for f in range(1, N + 1): q, p = run.at((f - 1) / 24 * 1.05); R.pose(f, A.low_arms(q, calm), p + Vector((0, Y(f), .02)), extra=dict(wide, Spine=((1, 0, 0), 7)))
            A.scarf(R, fr, (0, 1.2, .3)); grass(main, 4200, (0, -.5), 7.5, lambda g: K.step(np.abs(g[:, 0]), .35, .8))
            move(K.camera((0, 0, 0), (0, 1, 0), 34), [(f, (2.5 - .5 * f / N, Y(f) - 3.5 + .5 * f / N, .85 + .1 * f / N), (-.1, Y(f) - .1, 1.02)) for f in fr], S)
        if shot == "C":
            for f in range(1, N + 1): q, p = idle.at(f / 24 * .8); R.pose(f, q, p + Vector((-1.5, EDGE + 1.6, ground(main, -1.5, EDGE + 1.6))), extra={"L UpperArm": ((0, 1, 0), -14), "R UpperArm": ((0, 1, 0), 14)})
            A.scarf(R, fr, (-3.4, 2.2, .8)); grass(main, 1500, (-.5, EDGE + 2.5), 3.2, tall=.8); warden("C"); rubble((0, -40, 2.2), (2.2, .8, 1.3), 60, 14, -5.0); rays((((40, -88, 12), (16, -98, 15), 1.3, 20), ((52, -100, 6), (28, -112, 8), 1.3, 50)))
            move(K.camera((0, 0, 0), (0, 1, 0), 36), ((1, (-2.9, EDGE + 7.2, 1.35), (.1, -40, 1.9)), (N, (-2.75, EDGE + 6.3, 1.45), (.1, -40, 2.3))), S)
        if shot == "E":
            hop = 9; q0, _ = run.at(.30); t0 = .30
            for f in range(1, N + 1):
                if f <= hop: q, p = run.at((f - hop) / 24 * 1.05 + t0); R.pose(f, A.low_arms(q, calm), p + Vector((0, EDGE + 1.0 - v * (f - hop) / 24, .0)), extra=dict(wide, Spine=((1, 0, 0), 6))); last = p.z
                else:                                                      # in the air: slower time, a real falling arc, and our own flying pose blended in
                    t = (f - hop) / 24 * .62; q, _ = run.at(t0 + t * .35); q = A.low_arms(q, calm); u = float(K.step(np.float64(t), 0, .42)); z = last + 4.3 * t - 4.9 * t * t * .8; ex = {"Spine": ((1, 0, 0), 6 + 24 * u), "Head": ((1, 0, 0), -30 * u), "L UpperArm": ((0, 1, 0), -24 - 34 * u), "R UpperArm": ((0, 1, 0), 24 + 34 * u), "L Forearm": ((1, 0, 0), 48 * u), "R Forearm": ((1, 0, 0), 48 * u), "L Thigh": ((1, 0, 0), 26 * u), "R Thigh": ((1, 0, 0), 10 * u)}; R.pose(f, q, Vector((0, EDGE + 1.0 - v * t, z)), extra=ex)
            A.scarf(R, fr, (0, 5.5, 1.0)); grass(main, 1400, (0, EDGE + 2), 3.5)
            # the two cables: shot from the canisters, racing past the camera
            m = R._mat("cable", (.09, .09, .10), 1, .35); bpy.context.view_layer.update()
            for sx in (1, -1):
                cu = bpy.data.curves.new("cable", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .013; cu.bevel_resolution = 2; sp = cu.splines.new("POLY"); sp.points.add(23); o = bpy.data.objects.new("cable", cu); S.collection.objects.link(o); cu.materials.append(m)
                for f in range(1, N + 1):
                    S.frame_set(f); a = R.arm.matrix_world @ R.arm.pose.bones[A.B + "Pelvis"].matrix @ R.arm.data.bones[A.B + "Pelvis"].matrix_local.inverted() @ R.base.inverted() @ (R.rest[A.B + "Pelvis"].translation + Vector((sx * .225, -.16, .015))); far = Vector((sx * 9 + 3, -44, 15)); g = float(np.clip((f - hop - 7) / 9, 0, 1))
                    for i, pt in enumerate(sp.points): u = i / 23 * g; w = a.lerp(far, u); w.x += sx * .22 * math.sin(u * 26 - f * .9) * (1 - u) * u * 5 * (1 - g); w.z -= 1.5 * u * (1 - u) * g; pt.co = (*w, 1); pt.keyframe_insert("co", frame=f)
            move(K.camera((0, 0, 0), (0, 1, 0), 30), ((1, (3.3, EDGE - 5.8, -.35), (0, EDGE + 1.6, .9)), (12, (3.3, EDGE - 6.0, -.4), (0, EDGE + .4, 1.0)), (N, (2.9, EDGE - 8.2, -.7), (.05, EDGE - 4.6, .75))), S)
    if shot == "D":
        warden("D"); rubble((0, -39.6, 3.6), (1.3, .5, .8), 44, 4, -5.0); move(K.camera((0, 0, 0), (0, 1, 0), 62), ((1, (4.6, -24.0, 3.3), (0, -38.5, 3.9)), (N, (4.0, -25.2, 3.2), (0, -38.5, 4.25))), S)
    K.fast(W, H, SAMPLES); return N

def title(img, k):
    """The name of the game over the last second, fading to near-black."""
    import cairocffi as ca
    h, w = img.shape[:2]; img = (img.astype(np.float32) * (1 - .86 * min(1, k * 2.2))).astype(np.uint8); s = ca.ImageSurface(ca.FORMAT_ARGB32, w, h); c = ca.Context(s); c.select_font_face("DejaVu Sans"); a = max(0, min(1, (k - .25) * 3)); c.set_font_size(h * .078); txt = "GRAPPLE RUNNER"; gap = h * .030; ws = [c.text_extents(t)[4] + gap for t in txt]; x = (w - sum(ws) + gap) / 2; c.set_source_rgba(.95, .95, .93, a)
    for t, q in zip(txt, ws): c.move_to(x, h * .53); c.show_text(t); x += q
    b = np.frombuffer(s.get_data(), np.uint8).reshape(h, w, 4); al = b[..., 3:].astype(np.uint16); return (b[..., :3] + img * (255 - al) // 255).astype(np.uint8)

if __name__ == "__main__":
    what = sys.argv[1]
    if what == "join":
        import cv2, glob, subprocess
        final = os.environ.get("GR_FILM", os.path.join(OUT, "first_leap.mp4")); ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1280x720", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", final], stdin=subprocess.PIPE); n = 0
        def put(i):
            i = cv2.resize(i, (1280, 720), interpolation=cv2.INTER_LANCZOS4); bar = 46; i[:bar] = 0; i[-bar:] = 0; ff.stdin.write(i.tobytes())
        for s in LENGTH:
            for f in sorted(glob.glob(f"{OUT}/{s}/*.jpg")): last = cv2.imread(f); put(last); n += 1
        big = cv2.resize(last, (1280, 720), interpolation=cv2.INTER_LANCZOS4)
        for k in range(48): put(title(big, k / 47))
        ff.stdin.close(); ff.wait(); print("frames", n + 48, final)
    elif what == "still":
        for s in (sys.argv[2] if len(sys.argv) > 2 else "ABCDE"):
            N = build(s); S = bpy.context.scene
            for f in ([int(x) for x in sys.argv[3].split(",")] if len(sys.argv) > 3 else [int(N * .75)]): S.frame_set(f); S.render.filepath = f"{OUT}/still_{s}_{f}.jpg"; bpy.ops.render.render(write_still=True)
    else:
        for s in what:
            N = build(s); S = bpy.context.scene; os.makedirs(f"{OUT}/{s}", exist_ok=True)
            S.frame_start, S.frame_end = 1, N; S.render.filepath = f"{OUT}/{s}/"; S.render.use_overwrite = False      # frames already rendered are skipped, so it can be stopped and restarted
            bpy.ops.render.render(animation=True)
