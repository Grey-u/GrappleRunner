"""
rig.py  -  gives a finished animal a skeleton and makes it move.
The bones are the same ones the sculptor used, so the joints are in the right places. Fur is pinned to the skin and rides on it.
Walk: each foot follows a path (on the ground going back, then lifted and swung forward); the leg bones work out how to reach it.
"""
from studio import *
def armature(b):
    J, C = b.J, b.C; hs = b.S["hs"]; ar = bpy.data.armatures.new("Bones"); ob = bpy.data.objects.new("Skeleton", ar); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode="EDIT"); E = {}
    def bone(n, a, c, par=None): e = ar.edit_bones.new(n); e.head, e.tail = A(a), A(c); e.roll = 0; e.parent = E.get(par); E[n] = e
    bone("root", (0, 0, 0), (0, .25 * hs, 0)); bone("hips", J["hips"][1], J["hips"][0], "root"); bone("spine1", J["spine1"][0], J["spine1"][1], "hips"); bone("spine2", J["spine2"][0], J["spine2"][1], "spine1"); bone("chest", J["chest"][0], J["chest"][1], "spine2"); bone("neck", J["neck"][0], J["neck"][1], "chest"); bone("head", b.hd.w((0, .05, 0)), b.hd.w((0, .95, 0)), "neck")
    for i in range(len(getattr(b, "T", [])) - 1): bone("tail%d" % i, b.T[i], b.T[i + 1], "tail%d" % (i - 1) if i else "hips")
    for sd, x in (("L", 1), ("R", -1)):
        for L_, par in ((("scapula", "upperarm", "forearm", "hand"), "chest"), (("thigh", "shin", "foot"), "hips")):
            for n in L_: bone(n + "." + sd, A(J[n][0]) * (x, 1, 1), A(J[n][1]) * (x, 1, 1), par); par = n + "." + sd
        if hasattr(b, "earline"): c = b.earline[0 if x < 0 else 1]; bone("ear." + sd, c[0], c[len(c) // 2], "head"); bone("eartip." + sd, c[len(c) // 2], c[-1], "ear." + sd)
    bpy.ops.object.mode_set(mode="OBJECT"); return ob
def weights(b, P, rad):
    """Which bone moves which bit of skin: the muscle it belongs to, softened across the joint."""
    _, w = b.C.d(b.v, True); nm = A(b.C.bone, object)[w]; side = np.where(b.v[:, 0] >= 0, ".L", ".R"); limb = ("scapula", "upperarm", "forearm", "hand", "thigh", "shin", "foot"); nm = A([n + s if n in limb else n for n, s in zip(nm, side)], object); B = sorted(set(nm)); H = np.zeros((len(nm), len(B)), np.float32); H[np.arange(len(nm)), [B.index(n) for n in nm]] = 1
    zt = ss(.70, .92, b.v[:, 2] / b.S["hh"])                                               # the top of the thigh belongs to the hips, so the rump does not bulge at full stride
    for s in (".L", ".R"):
        if "thigh" + s in B: j = B.index("thigh" + s); H[:, B.index("hips")] += H[:, j] * zt; H[:, j] *= 1 - zt
    W = blur(b.v, H, rad, P, m=14000); W[W < .02] = 0; return B, W / W.sum(1, keepdims=True)
def bind(o, ob, B, W):
    for j, n in enumerate(B):
        k = np.where(W[:, j] > .001)[0]
        if len(k): g = o.vertex_groups.new(name=n); q = np.round(W[k, j], 2); [g.add(k[q == x].tolist(), float(x), "REPLACE") for x in np.unique(q) if x > 0]
    m = o.modifiers.new("Skeleton", "ARMATURE"); m.object = ob; o.parent = ob
def rig(b):
    hs = b.S["hs"]; ob = armature(b); tk = None; surf_v, surf_f, surf_w = [], [], []; n = 0; B0, W0 = weights(b, b.v, .075 * hs); names = B0 + ["ear.L", "eartip.L", "ear.R", "eartip.R"]; tk = cKDTree(b.v)
    for o in b.keep:
        me = o.data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); W = np.zeros((len(v), len(names)), np.float32)
        if o.name.startswith("Skin"): W[:, :len(B0)] = W0
        elif o.name.startswith("Soft"): W[:, :len(B0)] = weights(b, v, .075 * hs)[1]          # plates set in the skin bend with it
        elif o.name.startswith("Ear") and hasattr(b, "earline"):
            i = 0 if v[:, 0].mean() < 0 else 1; c = b.earline[i]; t = cKDTree(c).query(v)[1] / (len(c) - 1); sd = "LR"[1 - i]; W[:, names.index("ear." + sd)] = 1 - ss(.35, .65, t); W[:, names.index("eartip." + sd)] = ss(.35, .65, t)
        else:                                                                               # hard parts: each separate piece follows one bone
            k = W0[tk.query(v)[1]].argmax(1)
            if o.name.startswith(("Eye", "Cornea", "Tusk")): k[:] = B0.index("head")
            W[np.arange(len(v)), k] = 1
        bind(o, ob, names, W)
        if o.name.startswith(("Skin", "Ear")): me.calc_loop_triangles(); f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", f); surf_v.append(v); surf_f.append(f.reshape(-1, 3) + n); surf_w.append(W); n += len(v)
    # a hidden copy of skin + ears that the fur hangs on
    v, f, W = np.concatenate(surf_v), np.concatenate(surf_f), np.concatenate(surf_w); h = add("FurBase", v, f, mat("none")); me = h.data; f = np.empty(len(me.polygons) * 3, np.int32); me.loops.foreach_get("vertex_index", f); f = f.reshape(-1, 3); g = int(np.ceil(np.sqrt(len(f)))); i = np.arange(len(f)); c = np.stack([i % g, i // g], 1); T = A([[.1, .1], [.8, .1], [.1, .8]]); uv = ((c[:, None] + T[None]) / g).astype(np.float32); U = me.uv_layers.new(name="FurUV"); U.data.foreach_set("uv", uv.ravel()); a = me.attributes.new("rest_position", "FLOAT_VECTOR", "POINT"); a.data.foreach_set("vector", v.astype(np.float32).ravel()); bind(h, ob, names, W); h.hide_render = True; h.hide_set(True)
    ng = bpy.data.node_groups.new("FurOnSkin", "GeometryNodeTree"); ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry"); a_, d_, z_ = (ng.nodes.new(k) for k in ("NodeGroupInput", "GeometryNodeDeformCurvesOnSurface", "NodeGroupOutput")); ng.links.new(a_.outputs[0], d_.inputs[0]); ng.links.new(d_.outputs[0], z_.inputs[0]); ct = cKDTree(v[f].mean(1))
    for o in [o for o in bpy.data.objects if o.type == "CURVES"]:
        h_ = o.data; X = np.empty(len(h_.points) * 3, np.float32); h_.position_data.foreach_get("vector", X); X = X.reshape(-1, 3); off = np.empty(len(h_.curves), np.int32); h_.attributes[".curve_offsets"].data.foreach_get("value", off) if ".curve_offsets" in h_.attributes else h_.curves.foreach_get("first_point_index", off); R = X[off]; best = np.full(len(R), 9., np.float32); pick = np.zeros(len(R), int); bc = np.zeros((len(R), 3)); cand = ct.query(R, 6, workers=2)[1]
        if hasattr(b, "earline"):                                                           # hairs growing on an ear must hang on the ear, even where it touches the neck
            ec = np.concatenate([c[len(c) // 5:] for c in b.earline]); ef = np.where(cKDTree(ec).query(v[f].mean(1))[0] < .10 * hs)[0]; ef = ef[f[ef].min(1) >= len(b.v)]; on = cKDTree(ec).query(R)[0] < .035 * hs; on[:b.furN if len(R) > b.furN else 0] = False; cand[on] = ef[cKDTree(v[f[ef]].mean(1)).query(R[on], 6)[1]]
        for j in range(6):
            q = v[f[cand[:, j]]]; e0, e1, p = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0], R - q[:, 0]; d00, d01, d11, d20, d21 = (e0 * e0).sum(1), (e0 * e1).sum(1), (e1 * e1).sum(1), (p * e0).sum(1), (p * e1).sum(1); den = d00 * d11 - d01 ** 2 + 1e-20; b1, b2 = (d11 * d20 - d01 * d21) / den, (d00 * d21 - d01 * d20) / den; l = np.clip(np.stack([1 - b1 - b2, b1, b2], 1), .01, 1); l /= l.sum(1, keepdims=True); d = np.linalg.norm((q * l[..., None]).sum(1) - R, axis=1); k = d < best; best[k] = d[k]; pick[k] = cand[k, j]; bc[k] = l[k]
        s = (uv[pick] * bc[..., None]).sum(1); at = h_.attributes.new("surface_uv_coordinate", "FLOAT2", "CURVE"); at.data.foreach_set("vector", s.astype(np.float32).ravel()); h_.surface = h; h_.surface_uv_map = "FurUV"; m = o.modifiers.new("Fur on skin", "NODES"); m.node_group = ng; o.parent = ob; print("fur pinned", len(R), "furthest root from skin %.1f mm" % (best.max() * 1000), flush=True)
    return ob
# ---------------------------------------------------------------- movement
def limbs(b, ob):
    """A handle for each foot. The leg bends to follow it."""
    H = {}; sc = bpy.context.scene
    for n, chain in (("hand", "forearm"), ("foot", "shin")):
        for sd in "LR":
            p = ob.data.bones[n + "." + sd]; e = bpy.data.objects.new("Move_%s.%s" % (n, sd), None); e.empty_display_size = .05; sc.collection.objects.link(e); e.matrix_world = p.matrix_local.copy(); c = ob.pose.bones[chain + "." + sd].constraints.new("IK"); c.target = e; c.chain_count = 2; c = ob.pose.bones[n + "." + sd].constraints.new("COPY_ROTATION"); c.target = e; H[n + "." + sd] = e
    return H
def turn(ob, n, fr, rx=0, ry=0, rz=0):
    """Turn a bone about the world's axes (x = nod, y = roll, z = swing sideways), in degrees."""
    p = ob.pose.bones[n]; M = p.bone.matrix_local.to_3x3(); q = Matrix.Rotation(np.radians(rz), 3, "Z") @ Matrix.Rotation(np.radians(ry), 3, "Y") @ Matrix.Rotation(np.radians(rx), 3, "X"); p.rotation_mode = "QUATERNION"; p.rotation_quaternion = (M.inverted() @ q @ M).to_quaternion(); p.keyframe_insert("rotation_quaternion", frame=fr)
def shift(ob, n, fr, d): p = ob.pose.bones[n]; p.location = p.bone.matrix_local.to_3x3().inverted() @ V(d); p.keyframe_insert("location", frame=fr)
def walk(b, ob, H, frames=32, cycles=2, stride=.36, lift=.10, duty=.66, start=1):
    """A heavy four-beat walk: back foot, front foot on the same side, then the other side."""
    g = b.S.get("gait", {}); stride, lift, frames = g.get("stride", stride), g.get("lift", lift), g.get("frames", frames); hs = b.S["hs"]; st = stride * hs; phase = dict(zip(("foot.L", "hand.L", "foot.R", "hand.R"), g.get("phase", (0., .25, .5, .75)))); rest = {k: e.matrix_world.copy() for k, e in H.items()}; speed = st / duty / frames
    for fr in range(frames * cycles + 1):
        t = fr / frames; w = 2 * np.pi; F = start + fr; go = speed * fr
        for k, e in H.items():
            p = (t - phase[k]) % 1.
            if p < duty: y, z, a = st * (.5 - p / duty), 0., -28 * ss(.72, 1., p / duty) * (1 - 0)
            else: u = (p - duty) / (1 - duty); y, z, a = st * (-.5 + ss(0, 1, u)), lift * hs * np.sin(np.pi * u ** .8), -28 * (1 - ss(0, .55, u)) + 16 * np.sin(np.pi * u) * u
            front = k.startswith("hand"); M = rest[k]; R = Matrix.Rotation(np.radians(a * (1 if front else .8)), 4, "X"); heel = (.030 if front else .035) * hs * max(-a, 0) / 28; e.matrix_world = Matrix.Translation(V((0, y + go, z + heel))) @ Matrix.Translation(M.translation) @ R @ M.to_3x3().to_4x4(); e.rotation_mode = "QUATERNION"; e.keyframe_insert("location", frame=F); e.keyframe_insert("rotation_quaternion", frame=F)
        s, c, s2 = np.sin(w * t), np.cos(w * t), np.sin(2 * w * t + .6); shift(ob, "root", F, (0, go, 0)); shift(ob, "hips", F, (.012 * hs * s, 0, .008 * hs * s2 - .012 * hs)); turn(ob, "hips", F, 1.0 * s2, 2.4 * s, 2.2 * c); turn(ob, "spine1", F, 0, -1.6 * s, -1.4 * c); turn(ob, "spine2", F, -.8 * s2, -1.6 * c, -1.4 * c); turn(ob, "chest", F, .8 * np.sin(2 * w * t + 2.), 1.8 * c, 1.0 * s); turn(ob, "neck", F, 2.2 * np.sin(2 * w * t + 2.6), 0, 1.2 * s); turn(ob, "head", F, 2.6 * np.sin(2 * w * t + 3.1), 1. * s, 1.6 * np.sin(w * t + .8))
        for sd, q in (("L", phase["hand.L"]), ("R", phase["hand.R"])): turn(ob, "scapula." + sd, F, 7 * np.cos(w * (t - q) - .4))
        for i in range(10):
            if "tail%d" % i in ob.pose.bones: turn(ob, "tail%d" % i, F, .8 * np.sin(2 * w * t - i * .5), 0, 2.6 * np.sin(w * t - i * .45))
        for sd, x in (("L", 1), ("R", -1)):
            if "ear." + sd in ob.pose.bones: turn(ob, "ear." + sd, F, 2.5 * np.sin(2 * w * t + 1.8), -x * (3 + 3 * np.sin(2 * w * t + 2.2))); turn(ob, "eartip." + sd, F, 5 * np.sin(2 * w * t + .9), -x * (5 + 4 * np.sin(2 * w * t + 1.3)))
    return speed * frames * cycles
def dig(b, ob, H, frames=26, cycles=3, start=1):
    """Digging: back feet and tail tip stay planted, the front hands take turns to reach, bite in and drag back."""
    hs = b.S["hs"]; rest = {k: e.matrix_world.copy() for k, e in H.items()}
    for fr in range(frames * cycles + 1):
        t = fr / frames; w = 2 * np.pi; F = start + fr; s, c = np.sin(w * t), np.cos(w * t)
        for k, e in H.items():
            M = rest[k]; y = z = a = 0.
            if k.startswith("hand"):
                p = (t + (.5 if k.endswith("R") else 0)) % 1.; u = p / .42 if p < .42 else (p - .42) / .58
                if p < .42: y, z, a = hs * (-.10 + .30 * ss(0, 1, u)), hs * .15 * np.sin(np.pi * u ** .9), -30 * (1 - u) + 24 * np.sin(np.pi * u)
                else: y, z, a = hs * (.20 - .30 * ss(0, 1, u)), -hs * .012 * np.sin(np.pi * u), -30 * ss(.2, 1, u)
            R = Matrix.Rotation(np.radians(a), 4, "X"); e.matrix_world = Matrix.Translation(V((0, y, z))) @ Matrix.Translation(M.translation) @ R @ M.to_3x3().to_4x4(); e.rotation_mode = "QUATERNION"; e.keyframe_insert("location", frame=F); e.keyframe_insert("rotation_quaternion", frame=F)
        shift(ob, "root", F, (0, 0, 0)); shift(ob, "hips", F, (.012 * hs * s, .012 * hs * np.sin(2 * w * t), -.035 * hs)); turn(ob, "hips", F, -5, 1.5 * s, 1.5 * s); turn(ob, "spine1", F, -2, 1 * s, 1.2 * s); turn(ob, "spine2", F, -2, 1.5 * s, 1.2 * s); turn(ob, "chest", F, -2 + 1.2 * np.sin(2 * w * t), 2.5 * s, 1.5 * s); turn(ob, "neck", F, -5 + 2 * np.sin(2 * w * t + 1), 0, -2 * s); turn(ob, "head", F, -6 + 3 * np.sin(2 * w * t + 1.6), 0, -3 * s)
        for sd, x in (("L", 1), ("R", -1)):
            turn(ob, "scapula." + sd, F, 9 * x * c)
            if "ear." + sd in ob.pose.bones: turn(ob, "ear." + sd, F, 2 * np.sin(2 * w * t + 2.2), -x * (11 + 2 * np.sin(2 * w * t + 2.6))); turn(ob, "eartip." + sd, F, 4 * np.sin(2 * w * t + 1.2), -x * (20 + 4 * np.sin(2 * w * t + 1.6)))
        for i in range(10):
            if "tail%d" % i in ob.pose.bones: turn(ob, "tail%d" % i, F, .5, 0, .4 * s)
    return 0.
def shelter(b, ob, H, frames=96, start=1):
    """The umbrella: he plants his feet, lifts both leaves out flat, holds them while the rain runs off, gives one shake and lets them down."""
    hs = b.S["hs"]; rest = {k: e.matrix_world.copy() for k, e in H.items()}
    for fr in range(frames + 1):
        F, t = start + fr, fr / frames; up = ss(.04, .26, t) * (1 - ss(.80, .97, t)); sway = np.sin(2 * np.pi * t * 3); shake = np.sin(2 * np.pi * fr / 5.5) * ss(.62, .66, t) * (1 - ss(.74, .80, t))
        for k, e in H.items(): e.matrix_world = rest[k]; e.rotation_mode = "QUATERNION"; e.keyframe_insert("location", frame=F); e.keyframe_insert("rotation_quaternion", frame=F)
        shift(ob, "root", F, (0, 0, 0)); shift(ob, "hips", F, (.004 * hs * sway, 0, -.006 * hs * up)); br = np.sin(2 * np.pi * t * 2); turn(ob, "hips", F, 0); turn(ob, "spine1", F, .3 * br); turn(ob, "spine2", F, .4 * br); turn(ob, "chest", F, -.5 * br); turn(ob, "neck", F, 7 * up, 2.5 * shake, 0); turn(ob, "head", F, -9 * up, 7 * shake, 5 * shake)
        for sd, x in (("L", 1), ("R", -1)):
            turn(ob, "scapula." + sd, F, 0)
            if "ear." + sd in ob.pose.bones: turn(ob, "ear." + sd, F, 10 * up, 4 * x * up + 5 * shake, 10 * x * up); turn(ob, "eartip." + sd, F, 5 * shake + 1.5 * sway * up, 4 * x * up + 8 * np.sin(2 * np.pi * fr / 5.5 - 1.2) * abs(shake) + 2 * x * sway * up)
        for i in range(10):
            if "tail%d" % i in ob.pose.bones: turn(ob, "tail%d" % i, F, 0, 0, 5 * np.sin(2 * np.pi * t * 2 - i * .4) * ss(.1, .2, t) * (1 - ss(.85, .97, t)))
    return 0.
def beckon(b, ob, H, frames=110, start=1):
    """Guide: he looks back over his shoulder to see who is following, waits, then swings round and nods the way out."""
    hs = b.S["hs"]; rest = {k: e.matrix_world.copy() for k, e in H.items()}
    for fr in range(frames + 1):
        F, t = start + fr, fr / frames; back = ss(.05, .24, t) * (1 - ss(.50, .66, t)); nod = np.sin(np.pi * np.clip((t - .68) / .11, 0, 1)) + .7 * np.sin(np.pi * np.clip((t - .81) / .10, 0, 1)); br = np.sin(2 * np.pi * t * 3); fl = np.sin(2 * np.pi * fr / 7) * ss(.30, .34, t) * (1 - ss(.42, .46, t))
        for k, e in H.items(): e.matrix_world = rest[k]; e.rotation_mode = "QUATERNION"; e.keyframe_insert("location", frame=F); e.keyframe_insert("rotation_quaternion", frame=F)
        shift(ob, "root", F, (0, 0, 0)); shift(ob, "hips", F, (.022 * hs * back, 0, -.004 * hs * back)); turn(ob, "hips", F, 0, 0, 1.5 * back); turn(ob, "spine1", F, .3 * br, 0, 3 * back); turn(ob, "spine2", F, .3 * br, 0, 6 * back); turn(ob, "chest", F, -.4 * br, 2 * back, 9 * back); turn(ob, "neck", F, 5 * back - 9 * nod, 5 * back, 26 * back); turn(ob, "head", F, 6 * back - 10 * nod, 7 * back, 34 * back)
        for sd, x in (("L", 1), ("R", -1)):
            turn(ob, "scapula." + sd, F, 0)
            if "ear." + sd in ob.pose.bones: turn(ob, "ear." + sd, F, 6 * fl, 0, x * (18 * back + 9 * fl)); turn(ob, "eartip." + sd, F, 0)
        for i in range(10):
            if "tail%d" % i in ob.pose.bones: turn(ob, "tail%d" % i, F, 0, 0, 4 * np.sin(2 * np.pi * t * 3 - i * .4) * back)
    return 0.
