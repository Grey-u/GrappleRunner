"""
young.py  -  makes the young Halfsong out of the finished grown-up one
================================================================================
Nothing is sculpted again. A baby animal is mostly the same parts in different sizes: a big head, a short nose, big eyes,
a short round body and feet it has not grown into. So this file takes the VR model and gives every joint its own size.
What is different about him, from the art bible:
  - the song bones are soft little nubs that only click        - the bell is still a closed bud
  - the wings are too small to lift him                        - horns are two bumps, whiskers and fangs are short
Run:  python3 young.py build      (writes /tmp/young/Halfsong_young.blend)
      python3 young.py look NAME  (pictures of him)
The skeleton keeps the same joint names, so flight.py can move him with the same code as the adult.
"""
import bpy, sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from mathutils import Matrix, Vector as V; from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; from scipy.spatial import cKDTree
SRC, OUT = "/tmp/game/Halfsong_VR.blend", "/tmp/young/Halfsong_young.blend"; A = np.array; SCALE = .22          # last step: 1 unit of him becomes 22 cm, so he is about 4.5 m long

unit = lambda v: v / np.linalg.norm(v)
def size(n):
    """How big each joint's part becomes: (sideways, along the body, up and down). 1 = the same as the adult."""
    num = int("".join(c for c in n if c.isdigit()) or 0)
    if n.startswith("neck"): r = np.interp(num, [1, 6, 16, 22], [1.12, .98, .98, 1.16]); return (r, .46, r)
    if n.startswith("back"): r = np.interp(num, [1, 6, 14, 22, 28, 40, 53], [1.15, 1.22, 1.3, 1.2, 1.05, .85, .62]); return (r, np.interp(num, [1, 25, 53], [.40, .40, .33]), r)
    if n in ("head", "jaw"): return (1.62,) * 3
    if n.startswith("whisker"): return (.62,) * 3
    if n.startswith("wing") or n in ("upperWing.L", "upperWing.R", "lowerWing.L", "lowerWing.R"): return (.40,) * 3
    if n.startswith("song"): return (.80, .62, .34)
    if n in ("bell", "clapper"): return (.55, .62, .55)
    if n.startswith("mane"): return (1.0, .75, .95)
    if n.startswith(("shoulder", "upperArm")): return (1.12, 1.0, .74)
    if n.startswith("forearm"): return (1.15, 1.05, .74)
    if n.startswith(("hand", "foot")) or "Toe" in n: return (1.32, 1.22, 1.0)
    if n.startswith(("Hip", "thigh", "lowerLeg", "ankle")): return (1.15, .92, .74)
    return (1.12, 1.0, 1.12)                                                                 # root and Origin

def child_face(co, mat, lab):
    """Changes inside the head, done while it is still adult size."""
    co = co.copy(); skull = np.zeros(len(co), bool); big = np.bincount(lab)
    head = (mat == 2) & (co[:, 1] > 4.7)
    main = max(set(lab[head]), key=lambda k: big[k]); skull = lab == main; tree = cKDTree(co[skull]); eyes = A([[-.35, 7.56, 3.77], [.35, 7.56, 3.77]])
    horn = []
    for k in set(lab[head]) - {main}:
        s = lab == k; p = co[s]; c = p.mean(0); ext = np.ptp(p, axis=0)
        if min(np.linalg.norm(eyes - c, axis=1)) < .16:                                        # eyeball, iris and pupil: turn them to look ahead, with a bigger iris and a rounder pupil
            sd = np.sign(c[0]); e = eyes[int(sd > 0)]; v = p - e; ball = big[k] > 90
            if not ball: r = np.linalg.norm(v, axis=1, keepdims=True); m = v.mean(0); m /= np.linalg.norm(m); al = (v @ m)[:, None] * m; tn = (v - al) * (1.32 if big[k] > 55 else A([2.2, 4.2, 1.15])); v = al + tn; v = v / np.linalg.norm(v, axis=1, keepdims=True) * np.maximum(r, .134 if big[k] > 55 else .139)
            a = np.radians(50) * sd; ca, sa = np.cos(a), np.sin(a); co[s] = e + np.c_[v[:, 0] * ca - v[:, 1] * sa, v[:, 0] * sa + v[:, 1] * ca, v[:, 2]] if not ball else p; continue
        if c[2] > 4.55 and c[1] < 7: horn.append(s); continue                                  # both pieces of each horn are shrunk together, below
        d, _ = tree.query(p); base = p[d <= np.quantile(d, .15)].mean(0)                       # where the part is fixed to the skull
        if big[k] > 300: continue                                                            # whiskers have their own joints
        elif c[1] > 7.5 and c[2] < 3.6: f = .46; base = p[np.argmax(p[:, 2])] if c[2] > 3.1 else p[np.argmin(p[:, 2])]         # fangs -> milk teeth
        else: f = .50                                                                          # cheek plates and brow spikes
        co[s] = base + (p - base) * f
    # horns -> two bumps, shrunk towards the place they grow from
    top = skull & (co[:, 2] > 4.12); co[top, 2] = 4.12 + (co[top, 2] - 4.12) * .22            # the skull had tall sockets for the big horns: lower them
    for sd in (-1, 1):
        s = np.zeros(len(co), bool)
        for q in horn:
            if np.sign(co[q][:, 0].mean()) == sd: s |= q
        p = co[s]; root = p[p[:, 1] > np.quantile(p[:, 1], .93)].mean(0); near = tree.query(root)[1]; g = co[skull][near]; co[s] = g + (p - root) * A([.24, .17, .20]) + A([0, -.03, .02])
    h = (mat == 2) & (co[:, 1] > 5.6) | (mat == 3) & (co[:, 1] > 6.3) | (mat == 0) & (co[:, 1] > 6.2)
    for e in eyes:                                                                           # skin that would lie across the bigger iris is tucked in behind the eyeball
        gz = unit(A([np.sign(e[0]) * .62, .78, .06])); v = co - e; r = np.linalg.norm(v, axis=1) + 1e-9; ca = (v @ gz) / r; k = np.clip((ca - .55) / .15, 0, 1) * np.clip((.20 - r) / .03, 0, 1) * skull; co = e + v * (1 - k * (1 - np.minimum(.085 / r, 1)))[:, None]
    q = co[h]
    for e in eyes: v = q - e; r = np.linalg.norm(v, axis=1, keepdims=True); q = e + v * (1 + 1.0 * np.exp(-(r / .27) ** 2))                    # bigger eyes: the sockets stretch with them
    y = q[:, 1]; q[:, 1] = np.where(y > 7.72, 7.72 + (y - 7.72) * (.60 - .10 * np.clip((y - 7.72) / 1.2, 0, 1)), y)                             # shorter nose
    v = q - A([0, 6.95, 3.9]); r = np.linalg.norm(v / A([.75, .8, .7]), axis=1, keepdims=True); up = np.clip(v[:, 2:] / .4 + .3, 0, 1); q = q + v / (np.linalg.norm(v, axis=1, keepdims=True) + 1e-6) * .13 * np.exp(-r ** 2) * up             # rounder forehead
    for sd in (-1, 1): d = q - A([sd * .26, 7.66, 3.98]); q = q + A([-sd * .02, -.05, .25]) * np.exp(-(d[:, :1] / .20) ** 2 - (d[:, 1:2] / .26) ** 2 - (np.minimum(d[:, 2:], 0) / .13) ** 2 - (np.maximum(d[:, 2:], 0) / .32) ** 2)              # lift the inner end of each brow: this is what turns a glare into a worried look
    co[h] = q; return co

def bud(co, lab, mat):
    """The bell has not opened yet: draw its mouth together into a closed bud."""
    s = (co[:, 1] < -41.75) & (mat == 2); p = co[s]; t = np.clip((-42.0 - p[:, 1]) / 2.4, 0, 1); k = (1 - t ** 2.2 * .93) * np.interp(t, [0, .4, 1], [1.0, 1.25, 1.0]); p[:, 0] *= k; p[:, 2] = 3.5 + (p[:, 2] - 3.5) * k; co[s] = p; return co

def build():
    bpy.ops.wm.open_mainfile(filepath=SRC); rig = bpy.data.objects["Halfsong_skeleton"]; o = bpy.data.objects["SK_Halfsong"]; me = o.data; n = len(me.vertices)
    co = np.empty(n * 3); me.vertices.foreach_get("co", co); co = co.reshape(-1, 3); e = np.empty(len(me.edges) * 2, int); me.edges.foreach_get("vertices", e); e = e.reshape(-1, 2); lab = connected_components(coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (n, n)))[1]; mat = np.zeros(n, int)
    for p in me.polygons: mat[list(p.vertices)] = p.material_index
    co = bud(child_face(co, mat, lab), lab, mat)
    # points tied to joints that no longer exist borrow their neighbour's ties (flight.py does the same for the adult)
    B = rig.data.bones; [o.vertex_groups.remove(g) for g in [g for g in o.vertex_groups if g.name not in B or g.name == "Origin"]]
    none = [v.index for v in me.vertices if not v.groups]; have = [v.index for v in me.vertices if v.groups]
    if none:
        nr = cKDTree(co[have]).query(co[none])[1]; todo = [(i, [(g.group, g.weight) for g in me.vertices[have[j]].groups]) for i, j in zip(none, nr)]; [o.vertex_groups[q].add([i], w, "REPLACE") for i, L in todo for q, w in L]
    # new place of every joint: walk down the skeleton, shrinking each step by its parent's size
    new, S = {}, {}
    def walk(b):
        s = A(size(b.name)); S[b.name] = s
        if b.parent is None: new[b.name] = A(b.head_local)
        else: p = b.parent; new[b.name] = new[p.name] + S[p.name] * (A(b.head_local) - A(p.head_local))
        [walk(c) for c in b.children]
    [walk(b) for b in B if b.parent is None]
    # every point follows the joints it is tied to
    names = [g.name for g in o.vertex_groups]; hd = A([B[k].head_local if k in B else (0, 0, 0) for k in names]); nh = A([new.get(k, (0, 0, 0)) for k in names]); sc = A([S.get(k, (1, 1, 1)) for k in names]); out = np.zeros_like(co)
    for v in me.vertices:
        g = [(x.group, x.weight) for x in v.groups]; i = [a for a, _ in g]; w = A([b for _, b in g]); w /= w.sum(); out[v.index] = (w[:, None] * (nh[i] + sc[i] * (co[v.index] - hd[i]))).sum(0)
    ends = {b.name: new[b.name] + S[b.name] * (A(b.tail_local) - A(b.head_local)) for b in B}; low = out[(mat == 0) | (mat == 2)][:, 2]; dz = -np.quantile(out[np.abs(out[:, 0]) > .5][:, 2], .002); out[:, 2] += dz
    # squeezing an adult's muscles together leaves wrinkles: a puppy is smooth, so iron the fur areas out
    f0 = [p.vertices[:] for p in me.polygons if p.material_index == 0]; ed = A([(f[i], f[(i + 1) % len(f)]) for f in f0 for i in range(len(f))]); ed = np.unique(np.sort(np.r_[ed], 1), axis=0); keep = np.unique(ed); dg = np.bincount(ed.ravel(), minlength=n).astype(float)[:, None]; cnt = np.zeros(n)
    fe = np.sort(A([(f[i], f[(i + 1) % len(f)]) for f in f0 for i in range(len(f))]), 1); u_, c_ = np.unique(fe, axis=0, return_counts=True); rim = np.unique(u_[c_ == 1]); free = np.zeros(n, bool); free[keep] = True; free[rim] = False; paw = np.clip((out[:, 2] - .15) / .6, 0, 1)[:, None]
    for k_ in range(26):
        for lam in (.55, -.50 if k_ > 7 else 0):                                              # a step in, a smaller step out: smooths without shrinking him
            sm_ = np.zeros_like(out); np.add.at(sm_, ed[:, 0], out[ed[:, 1]]); np.add.at(sm_, ed[:, 1], out[ed[:, 0]]); sm_ /= np.maximum(dg, 1); out = np.where(free[:, None], out + lam * paw * (sm_ - out), out)
    me.vertices.foreach_set("co", out.ravel()); me.update()
    if me.has_custom_normals: bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
    for b in rig.data.edit_bones: b.use_connect = False
    for b in rig.data.edit_bones: b.head = V(new[b.name] + A([0, 0, dz])); b.tail = V(ends[b.name] + A([0, 0, dz]))
    bpy.ops.object.mode_set(mode="OBJECT"); o.name = "SK_Halfsong_young"; rig.name = "Halfsong_young_skeleton"
    print("length", np.ptp(out[:, 1]) * SCALE, "height", np.ptp(out[mat != 1][:, 2]) * SCALE, "tris", sum(len(p.vertices) - 2 for p in me.polygons)); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)

def line(D, t=0., sway=0., curl=1., up=62.):
    """The line his spine lies along when he stands: a level back, a raised neck, and a tail that curls up behind him. s = distance from his shoulders (forwards is plus)."""
    ds = .05; q = np.arange(-40, 25, ds); L = D.fs[-1]; back = -D.bs[-1]; n = np.clip(q / L, 0, 1); tl = np.clip((-q - back * .40) / (back * .60), 0, 1)
    pitch = np.radians(up) * np.sin(np.pi * np.clip(n * 1.06, 0, 1)) ** .8 * (q > 0) + np.radians(-6) * np.sin(np.pi * np.clip(-q / (back * .40), 0, 1)) * (q < 0) - np.radians(72) * tl ** 1.5 * curl; yaw = np.radians(26) * np.sin(2 * np.pi * (t * .4)) * sway * n + np.radians(18) * n - np.radians(150) * tl ** 1.3 * curl
    d = np.stack([np.sin(yaw) * np.cos(pitch), np.cos(yaw) * np.cos(pitch), np.sin(pitch)], 1); p = np.cumsum(d, 0) * ds; i0 = np.argmin(abs(q)); p = p - p[i0] + A([0, D.CY, D.TZ])
    f = lambda s: np.stack([np.interp(s, q, p[:, k]) for k in range(3)], -1); return f, (lambda s: np.tile(A([0, 0, 1.]), (len(np.atleast_1d(s)), 1)))

def fluff(o, count=90000, seed=3, points=False):
    """Baby down: soft hairs standing off his white fur. Only for pictures; the game version keeps the painted fur."""
    r = np.random.default_rng(seed); dg = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(dg).to_mesh(); m.calc_loop_triangles(); T = A([(*t.vertices, t.material_index) for t in m.loop_triangles]); T = T[T[:, 3] == 0][:, :3]; co = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("co", co); co = co.reshape(-1, 3); vn = np.empty(len(m.vertices) * 3); m.vertices.foreach_get("normal", vn); vn = vn.reshape(-1, 3)
    a, b, c = co[T[:, 0]], co[T[:, 1]], co[T[:, 2]]; ar = np.linalg.norm(np.cross(b - a, c - a), axis=1); t = r.choice(len(T), count, p=ar / ar.sum()); u = r.random((count, 2)); f = u.sum(1) > 1; u[f] = 1 - u[f]; w = np.c_[1 - u.sum(1), u]; P = (co[T[t]] * w[..., None]).sum(1); N = (vn[T[t]] * w[..., None]).sum(1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9
    rest = np.empty(len(o.data.vertices) * 3); o.data.vertices.foreach_get("co", rest); rest = rest.reshape(-1, 3); back = rest + A([0, -.1, 0]); W = N * 0
    # which way the fur lies: away from the nose, following the body as it is posed now (found from the neighbouring points)
    e1, e2 = b - a, c - a; R1, R2 = rest[T[:, 1]] - rest[T[:, 0]], rest[T[:, 2]] - rest[T[:, 0]]; G = np.stack([(R1 * R1).sum(1), (R1 * R2).sum(1), (R2 * R2).sum(1)], 1); want = A([0, -1., -.25]); w1, w2 = R1 @ want, R2 @ want; det = G[:, 0] * G[:, 2] - G[:, 1] ** 2 + 1e-12; lay = e1 * ((G[:, 2] * w1 - G[:, 1] * w2) / det)[:, None] + e2 * ((G[:, 0] * w2 - G[:, 1] * w1) / det)[:, None]; lay /= np.linalg.norm(lay, axis=1, keepdims=True) + 1e-6; lay = lay[t]
    foot = np.clip((P[:, 2] - .12) / .9, .15, 1); ln = (.28 + .30 * r.random(count) ** 1.6) * foot; k = 6; s = np.linspace(0, 1, k)[None, :, None]; cl = r.normal(0, 1, (count, 3)); cl -= (cl * N).sum(1, keepdims=True) * N
    X = P[:, None] + (N[:, None] * (s * .62 - .20 * s ** 2) + lay[:, None] * (s * .55 + .40 * s ** 2) + cl[:, None] * (.16 * s ** 1.5)) * ln[:, None, None]; X[..., 2] = np.maximum(X[..., 2], .01)
    if points: return X
    h = bpy.data.hair_curves.new("Down"); h.add_curves([k] * count); h.position_data.foreach_set("vector", X.astype(np.float32).ravel()); R = h.attributes.get("radius") or h.attributes.new("radius", "FLOAT", "POINT"); R.data.foreach_set("value", np.tile(.0075 * np.linspace(1, .15, k), count).astype(np.float32)); q = bpy.data.objects.new("Down", h); bpy.context.scene.collection.objects.link(q)
    mt = bpy.data.materials.new("Down"); mt.use_nodes = True; T_ = mt.node_tree; b_ = T_.nodes.new("ShaderNodeBsdfHairPrincipled"); b_.model = "CHIANG"; b_.parametrization = "COLOR"; b_.inputs["Color"].default_value = (.86, .84, .80, 1); b_.inputs["Roughness"].default_value = .38; b_.inputs["Radial Roughness"].default_value = .6; T_.links.new(b_.outputs[0], T_.nodes["Material Output"].inputs[0]); h.materials.append(mt); return q

def coat(o, rig, count=42000):
    """The same down, but as thin ribbons tied to his joints, so it moves with him in Blender."""
    old = rig.data.pose_position; rig.data.pose_position = "REST"; bpy.context.view_layer.update(); X = fluff(o, count, 5, True); rig.data.pose_position = old; n = len(X); r = np.random.default_rng(1); d = X[:, -1] - X[:, 0]; side = np.cross(d, r.normal(0, 1, (n, 3))); side /= np.linalg.norm(side, axis=1, keepdims=True) + 1e-9
    P = X[:, [0, 3, 5]]; w = np.array([.013, .011]); V_ = np.stack([P[:, 0] - side * w[0], P[:, 0] + side * w[0], P[:, 1] - side * w[1], P[:, 1] + side * w[1], P[:, 2]], 1).reshape(-1, 3); b = np.arange(n)[:, None] * 5; F_ = np.concatenate([b + [0, 1, 3], b + [0, 3, 2], b + [2, 3, 4]]); me = bpy.data.meshes.new("Down"); me.from_pydata(V_.tolist(), [], F_.tolist()); me.polygons.foreach_set("use_smooth", np.ones(len(F_), bool)); q = bpy.data.objects.new("Down", me); bpy.context.scene.collection.objects.link(q)
    co = A([v.co for v in o.data.vertices]); hide = np.unique(np.concatenate([p.vertices[:] for p in o.data.polygons if p.material_index == 0])); near = hide[cKDTree(co[hide]).query(X[:, 0])[1]]; names = [g.name for g in o.vertex_groups]; G = [q.vertex_groups.new(name=k) for k in names]; by = {}
    for i, v in enumerate(near):
        for g in o.data.vertices[int(v)].groups: by.setdefault((g.group, round(g.weight, 2)), []).extend(range(i * 5, i * 5 + 5))
    for (g, w_), ids in by.items(): G[g].add(ids, w_, "REPLACE")
    m = q.modifiers.new("Armature", "ARMATURE"); m.object = rig; mt = bpy.data.materials.new("M_Halfsong_young_Down"); mt.use_nodes = True; N_ = mt.node_tree; N_.nodes.clear(); mk = N_.nodes.new; lk = N_.links.new; df, tl, m1, tp, m2, lp, mu, ou = (mk(k) for k in ("ShaderNodeBsdfDiffuse", "ShaderNodeBsdfTranslucent", "ShaderNodeMixShader", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader", "ShaderNodeLightPath", "ShaderNodeMath", "ShaderNodeOutputMaterial")); df.inputs[0].default_value = tl.inputs[0].default_value = (.93, .915, .885, 1); m1.inputs[0].default_value = .45; lk(df.outputs[0], m1.inputs[1]); lk(tl.outputs[0], m1.inputs[2]); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .86; lk(lp.outputs["Is Shadow Ray"], mu.inputs[0]); lk(mu.outputs[0], m2.inputs[0]); lk(m1.outputs[0], m2.inputs[1]); lk(tp.outputs[0], m2.inputs[2]); lk(m2.outputs[0], ou.inputs[0])          # white down lets most light through, so it hardly shadows itself
    me.materials.append(mt)
    nm = np.repeat(X[:, 1] - X[:, 0], 5, axis=0); me.normals_split_custom_set_from_vertices((nm / (np.linalg.norm(nm, axis=1, keepdims=True) + 1e-9)).tolist()); return q                          # lit as one soft surface, not as thousands of blades

def person(at):
    """A plain grey figure, 1.75 m, for size."""
    import sculpt_shared as K; g = lambda X: (lambda x: K.melt(K.limb(x, [A([0, 0, .80]), A([0, 0, .53]), A([0, .055, .28]), A([0, .06, .02])], [.072, .070, .038, .028], .02), K.melt(K.limb(x, [A([0, .10, .80]), A([0, .145, .64]), A([0, .15, .47])], [.036, .028, .02], .02), K.limb(X, [A([0, 0, .82]), A([0, 0, .935])], [.032, .060]), .01), .02))(np.c_[X[:, 0], np.abs(X[:, 1]), X[:, 2]]); v, f = K.march(g, A([-.18, -.26, -.03]), A([.18, .26, 1.08]), .011, .6, 8); me = bpy.data.meshes.new("Person"); me.from_pydata((A(v) * 1.75).tolist(), [], [tuple(map(int, q)) for q in f]); me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool)); o = bpy.data.objects.new("Person", me); bpy.context.scene.collection.objects.link(o); o.location = at; m = bpy.data.materials.new("grey"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (.16, .22, .32, 1); me.materials.append(m); return o

def stage(S):
    """The same dark studio as the adult's pictures, sized for him."""
    w = bpy.data.worlds.new("studio"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.035, .042, .055, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .8
    bpy.ops.mesh.primitive_plane_add(size=80); m = bpy.data.materials.new("floor"); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs[0].default_value = (.030, .032, .038, 1); b.inputs["Roughness"].default_value = .55; bpy.context.object.data.materials.append(m)
    for at, e, z, c in (((5.5, 5.5, 6), 620, 3, (1, .94, .86)), ((-6, -3, 6.5), 1000, 3.5, (.78, .87, 1)), ((7, -6, 3), 260, 3, (.85, .90, 1)), ((-5, 7, 1.6), 160, 3, (1, .88, .76))): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = z; l.color = c; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (V((0, -.6, .8)) - V(at)).to_track_quat("-Z", "Y").to_euler()

def look(names, z=1., spp=40, down=90000):
    import flight as F; bpy.ops.wm.open_mainfile(filepath=OUT); S = bpy.context.scene; rig, o = bpy.data.objects["Halfsong_young_skeleton"], bpy.data.objects["SK_Halfsong_young"]; D = F.Dragon(rig); f, u = line(D)
    for i in range(50): D.pose(f, u, i / 24, 1 / 24, dict(fold=.50, lift=52, flap=0, jaw=3, lead=.0, nod=-22, tilt=10, coil=1, look=(.55, 1, -.05), perch=0))
    bpy.context.view_layer.update(); keep = [o]
    if down: keep.append(fluff(o, down))
    root = bpy.data.objects.new("Young", None); S.collection.objects.link(root); rig.parent = root
    for q in keep:
        if q.parent is None: q.parent = root
    root.scale = (SCALE,) * 3; dg = bpy.context.evaluated_depsgraph_get(); q = o.evaluated_get(dg).to_mesh(); z_ = np.empty(len(q.vertices) * 3); q.vertices.foreach_get("co", z_); z_ = z_[2::3]; root.location = (0, 1.1, -SCALE * float(np.quantile(z_, .004))); stage(S); person((-1.15, .55, 0))
    S.render.engine = "CYCLES"; C = S.cycles; C.device = "CPU"; C.samples = spp; C.use_denoising = True; C.max_bounces = 6; C.transparent_max_bounces = 16; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.render.use_persistent_data = True; cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); S.collection.objects.link(cam); S.camera = cam; hd = A(root.matrix_world.to_3x3() @ V((0, 0, 0))); bpy.context.view_layer.update(); h = A(rig.matrix_world @ rig.pose.bones["head"].head); print("head at", h, flush=True)
    W = dict(front=(h + A([.75, 1.9, -.15]), h + A([.10, .12, -.02]), 60, (1200, 900)), hero=((6.6, 4.6, 1.5), (.1, -.35, .75), 50, (1400, 1050)), head=(h + A([1.25, 1.55, .05]), h + A([.12, .16, .03]), 60, (1200, 900)), side=((8, -.6, 1.2), (0, -.6, .8), 50, (1500, 900)), back=((3.4, -5.6, 2.3), (0, -.6, .7), 48, (1300, 975)))
    for k in names.split(","): at, to, ln, r = W[k]; cam.location = at; cam.data.lens = ln; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); S.render.resolution_x, S.render.resolution_y = int(r[0] * z), int(r[1] * z); S.render.filepath = "/tmp/young/%s.png" % k; bpy.ops.render.render(write_still=True); print("photo", k, flush=True)

def moves():
    """Two repeating movements, made with the adult's own code: standing about, and running."""
    import flight as F; bpy.ops.wm.open_mainfile(filepath=OUT); S = bpy.context.scene; S.render.fps = 24; rig, o = bpy.data.objects["Halfsong_young_skeleton"], bpy.data.objects["SK_Halfsong_young"]; D = F.Dragon(rig); F.o_n = D.fs[-1]; S1 = F.S1
    def idle(t, c): f, u = line(D, t * (1 / (6 * .4)), .5, 1 + .06 * S1(c)); g = lambda s: f(s) + A([0, 0, .05]) * S1(c * 2) * np.exp(-(np.asarray(s, float)[:, None] / 5) ** 2); return g, u, dict(fold=.55 + .08 * S1(c), lift=46 + 8 * S1(c * 3), flap=.12, wingrate=2., jaw=1.5 + 14 * max(0, S1(c) - .8) / .2, nod=-20 + 5 * S1(c * 2), tilt=14 * S1(c), coil=1, look=(.5 * S1(c), 1, -.05))
    F.loopclip(D, "A_Halfsong_young_Idle", 144, 3, idle, 2)
    def run(t, c):
        base, u = line(D, 0, 0, .55, 34); return (lambda s: base(s) + np.stack([0 * np.asarray(s, float), 0 * np.asarray(s, float), .42 * S1(np.asarray(s, float) / 13 + t * 2.0) + .25 * abs(S1(t * 1.0))], -1)), u, dict(gallop=.85, stride=2., fold=.45, lift=40, flap=.5, wingrate=4., jaw=9, nod=-14, coil=1, look=(0, 1, 0), fast=1)
    F.loopclip(D, "A_Halfsong_young_Run", 24, 1, run, 4)
    rig.scale = (SCALE,) * 3; q = np.empty(len(o.data.vertices) * 3); S.frame_set(1); dg = bpy.context.evaluated_depsgraph_get(); m = o.evaluated_get(dg).to_mesh(); m.vertices.foreach_get("co", q); rig.location.z = -SCALE * float(np.quantile(q[2::3], .004)); o.parent = rig; o.matrix_parent_inverse = Matrix(); fur_ = coat(o, rig); fur_.parent = rig; rig.animation_data.action = bpy.data.actions["A_Halfsong_young_Idle"]; S.frame_start, S.frame_end = 1, 144; stage(S); S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    cam = bpy.data.objects.get("Camera"); cam.location = (6.2, 5.2, 1.6); cam.data.lens = 42; cam.rotation_euler = (V((0, -1.0, .75)) - V(cam.location)).to_track_quat("-Z", "Y").to_euler(); S.camera = cam; S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath="/mnt/user-data/outputs/Halfsong_young.blend", compress=True)

def film(which="Idle,Run"):
    """A short film of both movements, so they can be watched without Blender."""
    bpy.ops.wm.open_mainfile(filepath="/mnt/user-data/outputs/Halfsong_young.blend"); S = bpy.context.scene; rig = bpy.data.objects["Halfsong_young_skeleton"]; S.render.engine = "CYCLES"; C = S.cycles; C.samples = 8; C.use_denoising = True; C.max_bounces = 4; C.transparent_max_bounces = 12; S.render.use_persistent_data = True; S.camera.data.lens = 62; S.render.resolution_x, S.render.resolution_y = 768, 432; S.render.image_settings.file_format = "JPEG"; os.makedirs("/tmp/young/film", exist_ok=True)
    for k in which.split(","):
        a = bpy.data.actions["A_Halfsong_young_" + k]; rig.animation_data.action = a
        for fr in range(1, int(a.frame_end)): S.frame_set(fr); S.render.filepath = "/tmp/young/film/%s_%03d.jpg" % (k, fr); os.path.exists(S.render.filepath) or bpy.ops.render.render(write_still=True)
if __name__ == "__main__":
    if sys.argv[1] == "build": build()
    elif sys.argv[1] == "moves": moves()
    elif sys.argv[1] == "film": film(*sys.argv[2:3])
    else: look(sys.argv[2], *(float(x) if i == 0 else int(x) for i, x in enumerate(sys.argv[3:6])))
