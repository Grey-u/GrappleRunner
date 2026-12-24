"""
avatar.py  -  the runner: a rigged person wearing our gear, for cutscenes
==========================================================================
WHAT THIS IS
  A stand-in lead so scenes can be staged and animated NOW. The person and the motion capture
  come from Microsoft's Rocketbox library (MIT licence: free for any use, credit kept here).
  The harness, gas canisters, scarf and blades are ours. The final hero is still to be sculpted;
  anything with the same skeleton can take her place without redoing the animation.

  The Rocketbox files are NOT stored in this repo. Get them from
  github.com/microsoft/Microsoft-Rocketbox and point GR_ROCKETBOX at that folder.

HOW IT WORKS
  1. load() brings the person in and links the skin, cloth and hair pictures.
  2. kit() straps on the harness and canisters, and puts a blade in each closed fist.
  3. Motion(...) reads a motion-capture file; pose() copies it on to our person bone by bone.
  4. twist() adds our own acting on top (for example, leaning into a leap).
HOW TO READ THIS (no coding experience needed): lines starting with # are notes. Metres.
"""
import math, os, sys
import bpy
import numpy as np
from mathutils import Matrix, Quaternion, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, ".."); sys.path.insert(0, os.path.join(ART, "Cutscenes")); import filmkit as K
RB = os.environ.get("GR_ROCKETBOX", "/home/claude/ext/rb"); WHO = "Female_Adult_04"; TEX = "f004"; B = "Bip01 "


def _new(path): old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=path); return [o for o in bpy.data.objects if o not in old]


class Runner:
    def __init__(s, haze=1.0):
        s.haze = haze; d = f"{RB}/Assets/Avatars/Adults/{WHO}/"; new = _new(d + f"Export/{WHO}.fbx"); s.arm = next(o for o in new if o.type == "ARMATURE"); s.body = next(o for o in new if o.type == "MESH")
        s.arm.animation_data_clear(); s.root = bpy.data.objects.new("runner", None); bpy.context.scene.collection.objects.link(s.root); s.rest = {b.name: s.arm.matrix_world @ b.matrix_local for b in s.arm.data.bones}; s.base = s.arm.matrix_world.copy()
        for o in new:
            if o not in (s.arm, s.body): bpy.data.objects.remove(o)
        s.arm.parent = s.root
        for m in s.body.data.materials: s._skin(m, d + "Textures/")
        # her boots came with thin high heels: widen those into square riding-boot heels
        MW = s.body.matrix_world; inv = MW.inverted()
        for v in s.body.data.vertices:
            w = MW @ v.co
            if w.z < .085 and w.y > .055:
                cx = .118 if w.x > 0 else -.118; k = 1 - K.step(np.float64(w.z), .055, .085); w.x = cx + (w.x - cx) * (1 + 1.5 * k); w.y -= .045 * k * (w.y < .10); v.co = inv @ w
        s.body.data.shade_smooth()

    def _skin(s, m, d):
        kind = m.name.split("_")[1].split(".")[0]; m.node_tree.nodes.clear() if m.node_tree else None; m.use_nodes = True; t = m.node_tree; t.nodes.clear(); p = t.nodes.new("ShaderNodeBsdfPrincipled"); o = t.nodes.new("ShaderNodeOutputMaterial"); t.links.new(p.outputs[0], o.inputs[0]); n = K.Net(m); n.p = p
        def pic(k, data=False): i = n.new("TexImage"); i.image = bpy.data.images.load(f"{d}{TEX}_{k}.tga", check_existing=True); i.image.colorspace_settings.name = "Non-Color" if data else "sRGB"; return i
        c = pic(kind + "_color"); n.put(p.inputs["Base Color"], c.outputs[0]); p.inputs["Roughness"].default_value = .62; p.inputs["Specular IOR Level"].default_value = .35
        if kind == "opacity": n.put(p.inputs["Alpha"], c.outputs[1])
        else:
            nm = n.new("NormalMap"); n.put(nm.inputs[1], pic(kind + "_normal", True).outputs[0]); n.put(p.inputs["Normal"], nm.outputs[0])
        if kind == "head": p.inputs["Subsurface Weight"].default_value = .12; p.inputs["Subsurface Radius"].default_value = (1, .35, .2); p.inputs["Subsurface Scale"].default_value = .006; p.inputs["Roughness"].default_value = .48
        if s.haze: K.air(n, s.haze)

    # ------------------------------------------------------------ hanging things on her
    def hang(s, o, bone):
        """Fix an object to a bone so it moves with it, staying exactly where it was placed on the resting body."""
        bpy.context.view_layer.update(); w = o.matrix_world.copy(); o.parent = s.arm; o.parent_type = "BONE"; o.parent_bone = bone; b = s.arm.data.bones[bone]
        o.matrix_parent_inverse = Matrix.Identity(4); o.matrix_basis = (s.base @ b.matrix_local @ Matrix.Translation((0, b.length, 0))).inverted() @ w; return o

    def _mat(s, name, col, metal, rough):
        m = bpy.data.materials.new(name); n = K.Net(m); n.p.inputs["Base Color"].default_value = (*col, 1); n.p.inputs["Metallic"].default_value = metal; n.p.inputs["Roughness"].default_value = rough
        if s.haze: K.air(n, s.haze)
        return m

    def kit(s, blades=True):
        H = f"{ART}/Harness/SM_Harness_"; R = lambda b: s.rest[B + b].translation
        dark, steel, leather, orange = s._mat("k_dark", (.05, .052, .058), .9, .38), s._mat("k_steel", (.42, .43, .45), 1, .3), s._mat("k_leather", (.075, .040, .022), 0, .55), s._mat("k_gas", (.95, .25, .03), 0, .4)
        def bring(f, at, k):
            o = next(x for x in _new(f) if x.type == "MESH"); o.scale = k; o.location = at; o.data.materials.clear() if False else None
            for i, m in enumerate(o.data.materials): o.data.materials[i] = leather if "Leather" in m.name else steel if "Steel" in m.name else dark
            return o
        s.hang(bring(H + "Waist.fbx", R("Pelvis") + Vector((0, .012, .055)), (.87, .87, 1.02)), B + "Pelvis")
        s.hang(bring(H + "ThighA.fbx", R("L Thigh") + Vector((.012, .020, -.03)), (.98, .98, .98)), B + "L Thigh"); s.hang(bring(H + "ThighB.fbx", R("R Thigh") + Vector((-.012, .020, -.03)), (.98, .98, .98)), B + "R Thigh")
        def can(sx):                                                        # a gas canister on each hip, lying front to back, with its orange band and valve
            for r, y0, y1, m in ((.043, -.13, .15, steel), (.0445, -.02, .035, orange), (.047, -.075, -.055, dark), (.047, .085, .105, dark), (.030, .15, .175, dark), (.016, .175, .205, steel), (.026, -.165, -.13, dark), (.013, -.21, -.165, steel)):
                bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=y1 - y0, vertices=28, rotation=(math.pi / 2, 0, 0), location=R("Pelvis") + Vector((sx * .225, .045 + (y0 + y1) / 2, .015))); o = bpy.context.active_object; o.data.materials.append(m); o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=.6); b = o.modifiers.new("b", "BEVEL"); b.width = .005; b.segments = 2; s.hang(o, B + "Pelvis")
        can(1); can(-1); s.blade = []
        if blades:
            f = f"{ART}/Weapons/v3/"; m = bpy.data.materials.new("k_blade"); n = K.Net(m)
            def pic(k, data=True): i = n.new("TexImage"); i.image = bpy.data.images.load(f + f"T_ODMSword_{k}.png", check_existing=True); i.image.colorspace_settings.name = "Non-Color" if data else "sRGB"; return i.outputs[0]
            orm = n.new("SeparateColor"); n.put(orm.inputs[0], pic("ORM")); col = pic("Colour", False); n.put(n.p.inputs["Base Color"], col); n.put(n.p.inputs["Roughness"], orm.outputs[1]); n.put(n.p.inputs["Metallic"], orm.outputs[2])
            if s.haze: K.air(n, s.haze)
            # close both fists on the resting body, then lay each grip through the hollow the fingers make
            s.pose(0, {}, R("Pelvis")); bpy.context.scene.frame_set(0); bpy.context.view_layer.update(); at = lambda k: (s.arm.matrix_world @ s.arm.pose.bones[B + k].matrix).translation
            for t in "LR":
                hollow = lambda k: (at(f"{t} Finger{k}") + at(f"{t} Finger{k}1") + at(f"{t} Finger{k}2") + (s.arm.matrix_world @ s.arm.pose.bones[f"{B}{t} Finger{k}2"].tail)) / 4
                a, b = hollow(1), hollow(4); along = (a - b).normalized(); c = (a + b) / 2; edge = at(t + " Finger21") - c; edge = (edge - along * edge.dot(along)).normalized(); M = Matrix.Identity(4)
                M.col[0][:3], M.col[1][:3], M.col[2][:3], M.col[3][:3] = edge, along, edge.cross(along), c - along * .004
                o = next(x for x in _new(f + "SM_ODMSword.fbx") if x.type == "MESH"); o.data.materials.clear(); o.data.materials.append(m); o.data.transform(o.matrix_world); o.matrix_world = M; s.hang(o, f"{B}{t} Hand"); s.blade.append(o)

    # ------------------------------------------------------------ movement
    def pose(s, frame, world, place, turn=0.0, extra=None, fist=1.0):
        """world: bone -> where that bone should point (from motion capture). place: where her hips go."""
        T = Matrix.Rotation(turn, 3, "Z"); W = {}; Rp = s.arm.pose.bones
        for b in s.arm.data.bones:
            q = world.get(b.name); rel = s.rest[b.parent.name].to_quaternion().inverted() @ s.rest[b.name].to_quaternion() if b.parent else None
            W[b.name] = q if q is not None else (W[b.parent.name] @ rel if b.parent else s.rest[b.name].to_quaternion())
        W = {k: T.to_quaternion() @ v for k, v in W.items()}
        for name, (ax, deg) in (extra or {}).items():                        # our own acting on top: turn a bone and everything that hangs from it
            q = Quaternion(T @ Vector(ax), math.radians(deg)); kids = [s.arm.data.bones[B + name]] + list(s.arm.data.bones[B + name].children_recursive)
            for k in kids: W[k.name] = q @ W[k.name]
        A = s.base.to_quaternion()
        for b in s.arm.data.bones:
            loc = b.parent.matrix_local.to_quaternion().inverted() @ b.matrix_local.to_quaternion() if b.parent else b.matrix_local.to_quaternion(); par = W[b.parent.name] if b.parent else A; q = loc.inverted() @ par.inverted() @ W[b.name]
            if fist and " Finger" in b.name:                                 # close the hand round the grip
                k = b.name.split("Finger")[1]; q = Quaternion((0, 0, 1), math.radians((18 if k == "0" else 26) if k.startswith("0") else (62 if len(k) == 1 else 76)) * fist)
            pb = Rp[b.name]; pb.rotation_mode = "QUATERNION"; pb.rotation_quaternion = q if frame is None or pb.rotation_quaternion.dot(q) >= 0 else -q; pb.keyframe_insert("rotation_quaternion", frame=frame)
        pb = Rp[B + "Pelvis"]; pb.location = pb.bone.matrix_local.inverted() @ (s.base.inverted() @ Vector(place)); pb.keyframe_insert("location", frame=frame)


class Motion:
    """One motion-capture clip, read once into plain numbers."""
    def __init__(s, clip):
        import glob
        f = glob.glob(f"{RB}/Assets/Animations/*/{clip}.max.fbx")[0]; S = bpy.context.scene; fps = S.render.fps; keep = S.frame_current; new = _new(f); a = next(o for o in new if o.type == "ARMATURE"); r = [x for x in bpy.data.actions]; n = int(a.animation_data.action.frame_range[1]); s.q, s.p = [], []
        for i in range(1, n + 1):
            S.frame_set(i); s.q.append({b.name: (a.matrix_world @ b.matrix).to_quaternion() for b in a.pose.bones if "Nub" not in b.name}); s.p.append((a.matrix_world @ a.pose.bones[B + "Pelvis"].matrix).translation.copy())
        for o in new: bpy.data.objects.remove(o)
        S.render.fps = fps; S.frame_set(keep); s.n = n; s.speed = (s.p[-1] - s.p[0]) * 30 / (n - 1)
    def at(s, t, loop=True):
        """The pose t seconds in. Looping clips carry on smoothly."""
        x = t * 30; L = s.n - 1; x = x % L if loop else min(max(x, 0), L - 1e-4); i = int(x); f = x - i; j = i + 1; q = {k: v.slerp(s.q[j][k], f) for k, v in s.q[i].items()}; p = s.p[i].lerp(s.p[j], f); base = s.p[0] + (s.p[-1] - s.p[0]) * (x / L); return q, Vector((p.x - base.x, p.y - base.y, p.z))


def low_arms(q, calm, t=.8):
    """Running with long blades: keep the arms low, so the steel never swings past her face."""
    return {k: (v.slerp(calm[k], t) if any(w in k for w in ("UpperArm", "Forearm", "Hand", "Finger")) and k in calm else v) for k, v in q.items()}


def mix(a, b, t): return {k: a[k].slerp(b[k], t) for k in a if k in b}


def scarf(run, frames, wind, length=1.05, links=16, col=(.17, .235, .145), seed=1):
    """A sage-green scarf: a wrap round the neck and a tail that is simulated as a string of beads (each bead
    keeps its distance from the last, while gravity, wind and her own speed pull at it)."""
    S = bpy.context.scene; mat = bpy.data.materials.new("scarf"); n = K.Net(mat); n.p.inputs["Base Color"].default_value = (*col, 1); n.p.inputs["Roughness"].default_value = .9; n.p.inputs["Sheen Weight"].default_value = .4
    if run.haze: K.air(n, run.haze)
    bpy.ops.mesh.primitive_torus_add(major_radius=.079, minor_radius=.031, major_segments=48, minor_segments=14); w = bpy.context.active_object; w.scale = (1, 1.12, 1.15); w.rotation_euler = (.28, 0, 0); w.location = run.rest[B + "Neck"].translation + Vector((0, -.018, .035)); bpy.ops.object.transform_apply(location=False)
    V = np.array([v.co for v in w.data.vertices]); r = K.bumps(V * np.array((1, 1, 3)), .09, seed, 3); N = np.array([v.normal for v in w.data.vertices]); w.data.vertices.foreach_set("co", (V + N * (r * .008)[:, None]).ravel()); w.data.shade_smooth(); w.data.materials.append(mat); run.hang(w, B + "Neck")
    X = [None]; tails = []; d = length / links; dt = 1 / 24 / 6; g = np.random.default_rng(seed)
    for f in frames:
        S.frame_set(f); M = run.arm.matrix_world @ run.arm.pose.bones[B + "Neck"].matrix @ run.arm.data.bones[B + "Neck"].matrix_local.inverted() @ run.base.inverted(); a = np.array(M @ (run.rest[B + "Neck"].translation + Vector((.045, .085, .045)))); back = np.array((M.to_3x3() @ Vector((0, 1, 0))).normalized())
        if X[0] is None: p = a + back * d * np.arange(links + 1)[:, None] - np.array((0, 0, .5)) * d * np.arange(links + 1)[:, None]; X[0] = (p, p.copy()); a0 = a; warm = 40
        else: warm = 1
        p, q = X[0]
        for k in range(6 * warm):
            u = (k + 1) / (6 * warm); an = a0 + (a - a0) * u; t = f / 24 + k * dt; vel = (p - q) / dt; gust = np.array(wind) * (1 + .35 * math.sin(t * 5.1)) + np.stack([1.6 * np.sin(t * 9 - np.arange(links + 1) * .75), .5 * np.sin(t * 7 - np.arange(links + 1) * .6), 1.9 * np.sin(t * 11 - np.arange(links + 1) * .8 + 1)], 1); acc = np.array((0, 0, -9.8)) + (gust - vel) * 5.5; new = p + (p - q) * .995 + acc * dt * dt; q = p; p = new
            for _ in range(10): p[0] = an; e = p[1:] - p[:-1]; L = np.linalg.norm(e, axis=1)[:, None] + 1e-9; c = e * (1 - d / L) * .5; p[:-1] += c; p[1:] -= c; p[0] = an
        X[0] = (p, q); a0 = a; tails.append((p.copy(), back))
    cols = 7; F = [[i * cols + j, i * cols + j + 1, (i + 1) * cols + j + 1, (i + 1) * cols + j] for i in range(links) for j in range(cols - 1)]; me = bpy.data.meshes.new("tail"); me.from_pydata([(0, 0, 0)] * ((links + 1) * cols), [], F); me.materials.append(mat); me.shade_smooth(); o = bpy.data.objects.new("tail", me); S.collection.objects.link(o); o.shape_key_add(name="Basis"); so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = .006; su = o.modifiers.new("u", "SUBSURF"); su.levels = su.render_levels = 1
    for k, (f, (p, back)) in enumerate(zip(frames, tails)):
        e = np.gradient(p, axis=0); e /= np.linalg.norm(e, axis=1)[:, None]; side = np.cross(e, np.array((0, 0, 1.0))); side /= np.linalg.norm(side, axis=1)[:, None] + 1e-6; roll = .7 * np.sin(np.arange(links + 1) * .55 - f * .35); nn = np.cross(side, e); side = side * np.cos(roll)[:, None] + nn * np.sin(roll)[:, None]; nn = np.cross(side, e); u = np.linspace(-1, 1, cols); w = .035 + .05 * K.step(np.arange(links + 1) / links, 0, .3)
        P = p[:, None] + side[:, None] * (u[None, :, None] * w[:, None, None]) + nn[:, None] * (.014 * np.cos(u * 7)[None, :, None]); sk = o.shape_key_add(name=str(f)); sk.data.foreach_set("co", P.astype(np.float32).ravel())
        for ff, v in ((f - 1, 0), (f, 1), (f + 1, 0)): sk.value = v; sk.keyframe_insert("value", frame=ff)
    return o
