"""
studio.py  -  turns a species into a finished animal: skin, fur, eyes, ears, light and pictures.
A species is a class with: numbers S, a head frame, paint(P, N) and extras(). See species_first.py.
"""
import bpy, numpy as np, os, sys; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
from beast import *; from mathutils import Vector as V, Matrix; from scipy.spatial import cKDTree
def noise(P, f, seed=0, oct=4):
    """Soft random patches, the same every time."""
    r = np.random.default_rng(seed); out = np.zeros(len(P)); amp = 1.; tot = 0
    for k in range(oct):
        for _ in range(4): d = unit(r.normal(size=3)); d2 = unit(r.normal(size=3)); out += amp * np.sin((P @ d) * f * 6.283 * 2 ** k * r.uniform(.7, 1.3) + 2.2 * np.sin((P @ d2) * f * 5. * 2 ** k + r.uniform(0, 6)) + r.uniform(0, 6)) / 4
        tot += amp; amp *= .5
    return out / tot * 1.4
ss = lambda a, b, x: (lambda t: t * t * (3 - 2 * t))(np.clip((np.asarray(x, float) - a) / (b - a), 0, 1))
mixc = lambda a, b, t: A(a) * (1 - np.asarray(t)[..., None]) + A(b) * np.asarray(t)[..., None]
def blur(P, X, r, Q=None, m=9000, times=2):
    """Smooths values (fur direction, bone weights) over a distance r, so nothing changes with a hard edge. Q = where to read the answer."""
    from scipy.sparse import csr_matrix
    g = np.random.default_rng(3); M = P[g.choice(len(P), min(m, len(P)), replace=False)]; S = g.choice(len(P), min(60000, len(P)), replace=False); tk = cKDTree(P[S])
    def W(to, tree, src, k): d, i = tree.query(to, k, workers=2); w = np.exp(-(d / r) ** 2 * 2) + 1e-9; w /= w.sum(1, keepdims=True); return csr_matrix((w.ravel(), (np.repeat(np.arange(len(to)), k), i.ravel())), (len(to), src))
    Y = W(M, tk, len(S), 220) @ X[S]; mt = cKDTree(M); K = W(M, mt, len(M), 40)
    for _ in range(times - 1): Y = K @ Y
    return W(P if Q is None else Q, mt, len(M), 12) @ Y
def mat(name, col=(.5, .5, .5), rough=.5, sss=0., attr=None, bump=0., scale=60, metal=0., coat=0., spec=.5, trans=0., alpha=None, glow=None, ior=1.45):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; b = T.nodes["Principled BSDF"]; I = b.inputs; I["Base Color"].default_value = (*col, 1); I["Roughness"].default_value = rough; I["Metallic"].default_value = metal; I["Coat Weight"].default_value = coat; I["Specular IOR Level"].default_value = spec; I["Transmission Weight"].default_value = trans; I["IOR"].default_value = ior
    if sss: I["Subsurface Weight"].default_value = sss; I["Subsurface Radius"].default_value = (.02, .008, .005)
    if attr: q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = attr; T.links.new(q.outputs[0], I["Base Color"])
    if alpha: q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = alpha; T.links.new(q.outputs["Fac"], I["Alpha"])
    if glow: I["Emission Color"].default_value = (*glow[:3], 1); I["Emission Strength"].default_value = glow[3]
    if bump: v = T.nodes.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = scale; n = T.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = scale * .35; n.inputs["Detail"].default_value = 6; ad = T.nodes.new("ShaderNodeMath"); T.links.new(v.outputs[0], ad.inputs[0]); T.links.new(n.outputs[0], ad.inputs[1]); u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = bump; u.inputs["Distance"].default_value = .004; T.links.new(ad.outputs[0], u.inputs["Height"]); T.links.new(u.outputs[0], I["Normal"]); tc = T.nodes.new("ShaderNodeTexCoord"); T.links.new(tc.outputs["Object"], v.inputs["Vector"]); T.links.new(tc.outputs["Object"], n.inputs["Vector"])
    return m
def add(name, v, f, m, col=None, extra=None, flat=False):
    me = bpy.data.meshes.new(name); v = np.asarray(v, float); f = np.asarray(f); me.vertices.add(len(v)); me.vertices.foreach_set("co", v.astype(np.float32).ravel()); k = f.shape[1]; me.loops.add(f.size); me.loops.foreach_set("vertex_index", f.astype(np.int32).ravel()); me.polygons.add(len(f)); me.polygons.foreach_set("loop_start", np.arange(0, f.size, k, dtype=np.int32)); me.polygons.foreach_set("use_smooth", np.full(len(f), not flat)); me.update(calc_edges=True); me.validate()
    if col is not None: a = me.attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    for n, x in (extra or {}).items(): a = me.attributes.new(n, "FLOAT", "POINT"); a.data.foreach_set("value", x.astype(np.float32))
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o
def tube(P, r, seg=12, squash=1., up=(0, 0, 1)):
    P = A(P, float); r = np.broadcast_to(np.asarray(r, float), (len(P),)); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; n = unit(np.cross(T[0], up) + 1e-5); N = [n]
    for t in T[1:]: n = unit(n - (n @ t) * t); N.append(n)
    N = A(N); B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, seg, endpoint=False); W = P[:, None] + (N[:, None] * np.cos(a)[None, :, None] + B[:, None] * np.sin(a)[None, :, None] * squash) * r[:, None, None]; m = len(P); i, j = np.meshgrid(np.arange(m - 1), np.arange(seg), indexing="ij"); k = (j + 1) % seg; F = np.stack([i * seg + j, i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j], -1).reshape(-1, 4); W = W.reshape(-1, 3); e = len(W); W = np.r_[W, P[:1], P[-1:]]; q = np.arange(seg); F = np.r_[F, np.stack([np.full(seg, e), (q + 1) % seg, q, q], 1), np.stack([np.full(seg, e + 1), (m - 1) * seg + q, (m - 1) * seg + (q + 1) % seg, (m - 1) * seg + (q + 1) % seg], 1)]; return W, F
def join(L): V_, F_, n = [], [], 0; [(V_.append(v), F_.append(f + sum(len(q) for q in V_[:-1]))) for v, f in L]; return np.concatenate(V_), np.concatenate(F_)
def spline(P, n): from scipy.interpolate import CubicSpline; P = A(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1) + 1e-9)]; return CubicSpline(d, P)(np.linspace(0, d[-1], n))
def leaf(root, tip, face_, length, width, cup=.5, shape=(.9, .55), wave=0., n=46, m=25, seed=0, bend=0.):
    """An ear, petal or leaf: a cupped blade. tip = where it points, face_ = where its hollow looks. Returns points, faces, (along, across)."""
    t, c = unit(tip), A(face_, float); c = unit(c - (c @ t) * t); s = np.cross(t, c); u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); wd = width * np.sin(np.pi * np.clip(u, 0, 1) ** shape[1]) ** shape[0]; wd = np.maximum(wd, width * .30 * (1 - u) ** 2); ph = np.random.default_rng(seed).uniform(0, 6)
    P = A(root) + t * (u * length)[..., None] + s * (wd * v * np.cos(cup * v * .9))[..., None] + c * (wd * cup * v ** 2 + wave * np.sin(u * 17 + ph + v) * np.abs(v) ** 2 * width + bend * length * u ** 2)[..., None]; i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return P.reshape(-1, 3), F, (u.ravel(), v.ravel())
def vnorm(v, f):
    n = np.zeros_like(v); g = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); [np.add.at(n, f[:, k], g) for k in range(3)]; return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
def lines(P, hs, L):
    """Draws lines on the side of the body, seen from the side (y, z in shoulder heights). Each: points, width, how deep (minus) or raised (plus), soft ends."""
    out = np.zeros(len(P)); Q = P[:, 1:] / hs
    for pts, w, d in L:
        c = spline([(0, *p) for p in pts], 60)[:, 1:]; r, k = cKDTree(c).query(Q, distance_upper_bound=w * 4); ok = np.isfinite(r); t = np.minimum(k, 59) / 59; out[ok] += (d * np.exp(-(r / w) ** 2) * np.sin(np.pi * np.clip(t * .92 + .04, 0, 1)) ** .5)[ok]
    return out * hs
class Pelt:
    """Collects hairs, then makes them in one go."""
    def __init__(o): o.X, o.C, o.R = [], [], []
    def put(o, X, C, r): o.X.append(X.astype(np.float32)); o.C.append(np.broadcast_to(C, (len(X), 3)).astype(np.float32)); o.R.append(np.broadcast_to(r, (len(X),)).astype(np.float32))
    def grow(o, P, N, lay, ln, C, r, lift=.35, curl=.10, droop=0., k=7, rng=None, clump=.35, bend=.6):
        rng = rng or np.random.default_rng(1); n = len(P); lay = lay - (lay * N).sum(1, keepdims=True) * N; lay /= np.linalg.norm(lay, axis=1, keepdims=True) + 1e-6; s = np.linspace(0, 1, k)[None, :, None]; j = rng.normal(0, 1, (n, 3)); ln = np.asarray(ln) * rng.uniform(.65, 1.15, n); L = ln[:, None, None]; lift = np.broadcast_to(np.asarray(lift, float), (n,))[:, None, None]
        X = P[:, None] + L * (N[:, None] * (lift * s * (1 - bend * .55 * s)) + lay[:, None] * (s * (1 - lift * .35)) + j[:, None] * curl * s ** 1.4) + A([0, 0, -1.]) * (droop * L * s ** 2)
        if clump and n > 60:                                                              # neighbouring hairs lean together into locks
            c = rng.choice(n, max(n // 14, 1), replace=False); q = cKDTree(P[c]).query(P)[1]; X = X + (X[c][q] - X) * (clump * s ** 1.3) * np.exp(-(np.linalg.norm(P[c][q] - P, axis=1) / (ln + 1e-6))[:, None, None] ** 2)
        o.put(X, C, r)
    def make(o, m):
        by = {}
        for X, C, R in zip(o.X, o.C, o.R): by.setdefault(X.shape[1], []).append((X, C, R))
        for k, L in by.items():
            X, C, R = (np.concatenate([q[i] for q in L]) for i in range(3)); h = bpy.data.hair_curves.new("Fur"); h.add_curves([k] * len(X)); h.position_data.foreach_set("vector", X.ravel()); a = h.attributes.get("radius") or h.attributes.new("radius", "FLOAT", "POINT"); a.data.foreach_set("value", (R[:, None] * np.linspace(1, .22, k)[None]).astype(np.float32).ravel()); c = h.attributes.new("Col", "FLOAT_COLOR", "CURVE"); c.data.foreach_set("color", np.c_[C, np.ones(len(C), np.float32)].astype(np.float32).ravel()); q = bpy.data.objects.new("Fur", h); bpy.context.scene.collection.objects.link(q); h.materials.append(m)
        return sum(len(x) for x in o.X)
def fur_mat(rough=.42):
    m = bpy.data.materials.new("Fur"); m.use_nodes = True; T = m.node_tree; b = T.nodes.new("ShaderNodeBsdfHairPrincipled"); b.model = "CHIANG"; b.parametrization = "COLOR"; b.inputs["Roughness"].default_value = rough; b.inputs["Radial Roughness"].default_value = .62; b.inputs["Coat"].default_value = 0; a = T.nodes.new("ShaderNodeAttribute"); a.attribute_name = "Col"; T.links.new(a.outputs[0], b.inputs["Color"]); T.links.new(b.outputs[0], T.nodes["Material Output"].inputs[0]); return m
def ball_mesh(c, r, fwd, n=40, bulge=.16, cut=.40):
    """An eyeball with a raised clear cornea at the front. Returns points and how far each is from the pupil."""
    f = unit(fwd); a = unit(np.cross(f, (0, 0, 1.))); b = np.cross(a, f); th, ph = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, n, endpoint=False), indexing="ij"); d = f * np.cos(th)[..., None] + (a * np.cos(ph)[..., None] + b * np.sin(ph)[..., None]) * np.sin(th)[..., None]; i = np.arange(n * n).reshape(n, n); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); return A(c) + (d * r).reshape(-1, 3), F, th.ravel(), ph.ravel()
class Beast:
    name = "Animal"; EYE = ((.45, .25, .05), "round"); SKIN = (.05, .04, .035); NOSE = (.02, .018, .018); HAIRS = 260000; step = .008; BARE = False
    def __init__(o):
        s = o.S; o.C, o.J, tip, o.parts, o.I = quadruped(s); o.hd = Head(o.C, tip + A(s.get("headoff", (0, -.02, .02))) * s["hs"], s["head"] * s["hs"], s.get("headpitch", -20)); o.shape(); face(o.hd, s); o.after()
        o.pelt = Pelt(); o.keep = []; o.rng = np.random.default_rng(7)
    def shape(o): pass                                                                    # extra muscles before the face is cut
    def after(o): pass
    def extras(o): pass
    def tail(o, L, r0, r1, down=.75, curl=.35, n=10, up=False):
        y = o.I["y1"] - .02 * o.S["L"]; z = o.S["hh"] * .93; a0 = np.radians(-40 if not up else 55); P = [A([0, y + .05 * L, z - .03 * L])]; a = a0; 
        for i in range(n): t = i / (n - 1); a = a0 + (np.radians(-85 * down) * ss(0, .5, t) + np.radians(110 * curl) * ss(.55, 1, t) if not up else np.radians(60 * curl) * np.sin(t * 5)); P.append(P[-1] + A([0, -np.cos(a), np.sin(a)]) * L / n)
        o.T = A(P); [o.C.pill("tail%d" % i, P[i], P[i + 1], r0 + (r1 - r0) * i / n, r0 + (r1 - r0) * (i + 1) / n, .03 * o.S["hs"], mirror=0) for i in range(n)]; return o.T
    def build(o):
        C, hd, s = o.C, o.hd, o.S; q = A(C.q); lo = np.minimum(q[:, 3:6], np.where(q[:, :1] < .5, q[:, 6:9], q[:, 3:6])).min(0) - .16 * s["hs"]; hi = np.maximum(q[:, 3:6], np.where(q[:, :1] < .5, q[:, 6:9], q[:, 3:6])).max(0) + .16 * s["hs"]; lo[0] = -hi[0]; lo[2] = -.01
        v, f = C.skin(lo, hi, o.step * s["hs"]); lc = hd.l(v[f].mean(1)); k = (lc[:, 1] > .06) & (np.abs(lc[:, 0]) < .32) & (lc[:, 2] > -.38) & (lc[:, 2] < .43); f = f[~k]; v = smooth(v, f, 5); K = A([[x, y, z] for x in (-.36, .36) for y in (-.12, 1.10) for z in (-.42, .46)]); hw = A([hd.w(p) for p in K]); v2, f2 = C.skin(hw.min(0), hw.max(0), .0105 * hd.s); c = hd.l(v2[f2].mean(1)); k = (c[:, 1] > .02) & (np.abs(c[:, 0]) < .34) & (c[:, 2] > -.40) & (c[:, 2] < .45); v2 = smooth(v2, f2, 1)
        used = np.unique(f2[k]); re = np.full(len(v2), -1); re[used] = np.arange(len(used)); v2, f2 = v2[used], re[f2[k]]; o.v, o.f = np.r_[v, v2], np.r_[f, f2 + len(v)]; used = np.unique(o.f); re = np.full(len(o.v), -1); re[used] = np.arange(len(used)); o.v, o.f = o.v[used], re[o.f]
        if hasattr(o, "relief"):                                                            # carve folds, ribs and muscle edges into the finished skin
            N = C.normal(o.v); o.v = o.v + N * o.relief(o.v, N)[:, None]; o.vn = vnorm(o.v, o.f); o.vn = o.vn * np.sign((o.vn * N).sum(1).mean())      # always pointing outwards
        N = o.vn if hasattr(o, "vn") else C.normal(o.v); col, ln, den, lay = o.paint(o.v, N, True); L = hd.l(o.v); nz = np.exp(-((L - hd.nose) / A([hd.nw * 1.15, .060, .062 * s.get("nosehigh", 1.)])) ** 2 @ np.ones(3)); eyes = np.linalg.norm(np.abs(L) * (1, 1, 1) * (1, 1, 1) - hd.eye * (1, 1, 1) if False else np.c_[np.abs(L[:, 0]), L[:, 1:]] - hd.eye, axis=1) / hd.er; sk = mixc(A(col) * (.55 if not o.BARE else 1.), o.SKIN, np.clip(1 - den, 0, 1) * (0 if o.BARE else 1)); sk = mixc(sk, o.NOSE, ss(.35, .6, nz)); sk = mixc(sk, (.012, .010, .010), ss(1.55, 1.15, eyes)); m = o.skin_mat(); o.keep.append(add("Skin", o.v, o.f, m, sk, dict(See=o.see(o.v))))
        # fur
        tr = o.v[o.f]; a = np.linalg.norm(np.cross(tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]), axis=1); ce = tr.mean(1); lc = hd.l(ce); a = a * (1 + 2.2 * ss(-.15, .30, lc[:, 1]) * ss(.55, .30, np.abs(lc[:, 0]))); i = o.rng.choice(len(tr), o.HAIRS, p=a / a.sum()); u = o.rng.random((o.HAIRS, 2)); fl = u.sum(1) > 1; u[fl] = 1 - u[fl]; P = (tr[i] * np.c_[1 - u.sum(1), u][..., None]).sum(1); N = C.normal(P) if not hasattr(o, "vn") else (lambda w: w / (np.linalg.norm(w, axis=1, keepdims=True) + 1e-9))((o.vn[o.f[i]] * np.c_[1 - u.sum(1), u][..., None]).sum(1)); col, ln, den, lay = o.paint(P, N, False); L = hd.l(P); nz = np.exp(-((L - hd.nose) / A([hd.nw * 1.25, .07, .070])) ** 2 @ np.ones(3)); ey = np.linalg.norm(np.c_[np.abs(L[:, 0]), L[:, 1:]] - hd.eye, axis=1) / hd.er; k = (o.rng.random(len(P)) < den) & (nz < .38) & (ey > (1.62 if s.get("lids") else 1.32)) & (P[:, 2] > .012 * s["hs"]); P, N, col, ln, lay = P[k], N[k], col[k], ln[k], lay[k]
        _, w = C.d(P, True); B = A(C.lay)[w] * np.where(P[:, :1] < 0, (-1, 1, 1), (1, 1, 1)); hf = ss(.0, .25, L[k][:, 1])[:, None]; B = blur(P, B, .11 * s["hs"]) * (1 - hf) + blur(P, B, .035 * s["hs"]) * hf + lay; o.furN = len(P); o.pelt.grow(P, N, B, ln, np.clip(col * o.rng.normal(1, o.S.get("tint", .10), (len(P), 1)).clip(.35, 1.6), 0, 1), s["hs"] * o.S.get("hair", .0011) * np.clip(ln / (.03 * s["hs"]), .5, 1.3), lift=o.S.get("lift", .30), clump=o.S.get("clump", .3), rng=o.rng)
        # eyes, claws, hooves
        for sd in (-1, 1):
            e = hd.w(hd.eye * (sd, 1, 1) + (sd * hd.er * .12, 0, 0)); fw = hd.v((sd * o.S.get("eyeout", .86), .52, .10)); r = hd.er * hd.s; p, f, th, ph = ball_mesh(e, r * .97, fw); iris, kind = o.EYE; x, y = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph); pu = np.sqrt((x * (1 if kind == "round" else 2.3 if kind == "slit" else .42)) ** 2 + (y * (1.05 if kind != "slit" else .72)) ** 2); c = mixc(A(iris) * 1.25, A(iris) * .35, ss(.30, .66, th)); st_ = .75 + .25 * np.sin(ph * 23) * np.sin(ph * 9 + 1); c = c * st_[:, None]; c = mixc(c, (.004,) * 3, ss(.33, .27, pu) if kind != "bar" else ss(.30, .24, np.maximum(pu, np.abs(y) * 2.2))); c = mixc(c, (.03, .02, .015), ss(.66, .74, th)); o.keep.append(add("Eye", p, f, mat("Eye", rough=.35, attr="Col"), c)); p, f, th, ph = ball_mesh(e, r, fw); p = p + unit(fw) * (r * .13 * np.exp(-(th / .5) ** 2))[:, None]; o.keep.append(add("Cornea", p, f, mat("Cornea", (1, 1, 1), .02, trans=1., ior=1.33)))
            if s.get("lids"): o.lid(sd, e, r, unit(fw))
        hoofs, claws = [], []
        for kd, bone, p, fs in o.parts:
            for sd in (-1, 1):
                q = p * (sd, 1, 1)
                if kd == "hoof": t = np.linspace(0, 1, 7)[:, None]; hoofs.append(tube(q + A([0, -.020 * fs, .058 * fs]) * (1 - t) + A([0, .004 * fs, .002]) * t, np.linspace(.020, .029, 7) * fs, 14, 1.35)); hv = hoofs[-1][0]; lowr = np.r_[np.arange(6 * 14, 7 * 14), len(hv) - 1]; hv[lowr, 2] = .001                       # flat underneath, so it stands on its sole
                else: cl = o.S.get("claw", 1.) * (o.S.get("frontclaw", 1.) if bone == "hand" else 1.) * fs; t = np.linspace(0, 1, 9); claws.append(tube(np.c_[np.full(9, q[0]), q[1] - .014 * cl + .040 * cl * t, q[2] + .010 * cl * np.sin(t * 2.6) - .020 * cl * t ** 2], .0078 * cl * (.72 if bone == "hand" and "frontclaw" in o.S else 1.) * (1 - t ** 1.4 * .94), 9, 1.35))
        if hoofs: o.keep.append(add("Hooves", *join(hoofs), mat("Hoof", o.S.get("hoofcol", (.035, .028, .022)), .38, bump=.4, scale=40)))
        if claws:
            cv, cf = join(claws); n = len(claws); k = len(cv) // n; ti = np.tile(np.r_[np.repeat(np.linspace(0, 1, 9), 9), 0, 1], n)[:len(cv)]; g = noise(cv * (6, 1, 1), 22, 5); base = A(o.S.get("clawcol", (.09, .07, .05)))
            cc = mixc(mixc(base * .22, base, ss(.15, .70, ti)), base * 2.2, ss(.70, 1, ti) * .8) * (1 + .45 * g)[:, None]; cc = mixc(cc, (.045, .032, .024), ss(.0, .6, g) * .6); o.keep.append(add("Claws", cv, cf, mat("Claw", rough=.42, attr="Col", bump=.35, scale=90), np.clip(cc, 0, 1)))      # dark at the root, worn pale at the tip, dirt in the grooves
        o.extras(); print(o.name, "points", len(o.v), "hairs", o.pelt.make(fur_mat(getattr(o, "FURROUGH", .42))), flush=True)
    def lid(o, sd, e, r, fw):
        """A real eyelid: an almond opening that hugs the eyeball, rolls over at the edge and runs out into the skin. Lashes on the top lid."""
        hd, s, rg = o.hd, o.S, o.rng; up, lo = s.get("lidopen", (.66, .54)); e1 = hd.v((sd * .05, 1, s.get("slant", -.18))); e1 = unit(e1 - (e1 @ fw) * fw); e2 = np.cross(e1, fw); e2 = e2 * np.sign(e2 @ hd.v((0, 0, 1))); n = 120; ph = np.linspace(0, 2 * np.pi, n, endpoint=False); a, b_ = np.cos(ph) * .93, np.sin(ph); bb = np.sign(b_) * np.abs(b_) ** 1.25 * np.where(b_ > 0, up, lo) + .06 * np.cos(ph) ** 3; rho = np.hypot(a, bb); dr = (a / rho)[:, None] * e1 + (bb / rho)[:, None] * e2
        on = lambda k, R: e + r * R * ((rho * k)[:, None] * dr + np.sqrt(np.clip(1 - (rho * k) ** 2, .02, 1))[:, None] * fw)
        out = []
        for reach in (1.62, 2.05):                                                          # find the real skin around the eye
            p = e + dr * r * reach + fw * r * 2.2
            for _ in range(60): d = o.C.d(p); p = p - fw * np.clip(d * .7, -.02, .02)[:, None]
            out.append(p)
        dk = out[1] + (out[1] - out[0]) * .1 - fw * r * .06; from scipy.interpolate import CubicSpline
        key = np.stack([on(.97, .985), on(.985, 1.045), on(1.04, 1.085), (on(1.10, 1.09) * .62 + out[0] * .38), out[0] + fw * r * .035, dk]); u = A([0, .12, .24, .48, .78, 1.]); uu = np.linspace(0, 1, 26); P = CubicSpline(u, key)(uu); m = len(uu); crease = np.exp(-((uu - .52) / .05) ** 2)[:, None] * np.where(b_ > 0, 1., .55)[None]; P = P - fw * (crease * r * .055)[..., None]; P = P.reshape(-1, 3); i = np.arange(m * n).reshape(m, n); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
        fn = np.zeros_like(P); g = np.cross(P[F[:, 1]] - P[F[:, 0]], P[F[:, 3]] - P[F[:, 0]]); [np.add.at(fn, F[:, k], g) for k in range(4)]; fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-9; sg = np.sign((fn @ fw).mean()); fn *= sg; F = F if sg > 0 else F[:, ::-1]; U = np.repeat(uu, n); col, ln, den, lay = o.paint(P, fn, True); c = mixc(A(s.get("lidcol", (.018, .012, .010))), A(col) * .6, ss(.35, .85, U)); c = c * (1 - .5 * crease.ravel())[:, None]; o.keep.append(add("EyeLid", P, F, mat("Lid", rough=.42, attr="Col", bump=.25, scale=260, sss=.05), c))
        w = ss(.30, .55, U); k = rg.choice(len(P), 5200, p=w / w.sum()); J = rg.normal(0, .02 * r, (5200, 3)); col, ln, den, lay = o.paint(P[k], fn[k], False); o.pelt.grow(P[k] + J - (J * fn[k]).sum(1, keepdims=True) * fn[k], fn[k], np.tile(hd.v((0, -1, -.1)), (5200, 1)) + .5 * dr[np.arange(m * n)[k] % n], ln * (.35 + .65 * ss(.3, .9, U[k])), mixc(c[k] * 1.1, np.clip(A(col), 0, 1), ss(.5, .85, U[k])), s["hs"] * s.get("hair", .0011) * .7, lift=.16, clump=.1, rng=rg)
        k = rg.choice(np.where((b_ > .10))[0], 150); f = P.reshape(m, n, 3)[2][k]; o.pelt.grow(f, unit(fw) + 0 * f, dr[k] * 1.2 + fw * .3 + A([0, 0, .15]), np.full(150, r * s.get("lash", .95)), A([.010, .008, .007]), s["hs"] * .0006, lift=1.1, curl=.06, clump=.25, rng=rg)
    def see(o, P): return np.ones(len(P))
    def skin_mat(o): return mat("Skin", rough=.62, attr="Col", bump=.25, scale=55 / o.S["hs"], sss=.05)
    def ears(o, at, tip, face_, L, W, cup=.75, shape=(.8, .55), out=(.2, .15, .1), inn=(.35, .24, .2), hair=2600, ln=.03, wave=0., bend=0., inside=.5):
        hd = o.hd
        for sd in (-1, 1):
            f = A([sd, 1, 1]); p, F, (u, v) = leaf(hd.w(A(at) * f), hd.v(A(tip) * f), hd.v(A(face_) * f), L * hd.s, W * hd.s, cup, shape, wave, bend=bend); N = np.zeros_like(p); fn = np.cross(p[F[:, 1]] - p[F[:, 0]], p[F[:, 3]] - p[F[:, 0]]); [np.add.at(N, F[:, i], fn) for i in range(4)]; N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; N *= np.sign((N @ hd.v(A(face_) * f)).mean()); th = .012 * hd.s * (1 - .6 * u)[:, None]; V_ = np.r_[p, p - N * th]; n = len(p); G = np.r_[F, F[:, ::-1] + n]; c = np.r_[np.tile(A(inn), (n, 1)), np.tile(A(out), (n, 1))]; o.keep.append(add("Ear", V_, G, mat("Ear", rough=.6, attr="Col", sss=.35), c)); t = unit(hd.v(A(tip) * f)); i = o.rng.integers(0, n, hair); e = o.rng.integers(0, 4, hair); jit = o.rng.normal(0, .02 * hd.s * W / .2, (hair, 3)); P = p[i] - N[i] * th[i] + jit - (jit * N[i]).sum(1, keepdims=True) * N[i]; o.pelt.grow(P, -N[i], np.tile(t, (hair, 1)), np.full(hair, ln * hd.s * 1.0), A(out) * o.rng.normal(1, .1, (hair, 1)), .0016 * hd.s, lift=.25, rng=o.rng)
            if inside: m = int(hair * inside); i = o.rng.choice(np.where((np.abs(v) > .55) | (u < .3))[0], m); s_ = unit(np.cross(hd.v(A(face_) * f), t)); o.pelt.grow(p[i], N[i], np.outer(-np.sign(v[i]), s_) * 1. + t, np.full(m, ln * 1.8 * hd.s), mixc(inn, out, np.full(m, .6)), .0015 * hd.s, lift=.4, rng=o.rng)
def person(at, col=(.16, .22, .32)):
    c = Clay(); [c.pill("b", a, b, r, q, .03) for a, b, r, q in (((.10, 0, .90), (.10, .01, .50), .078, .055), ((.10, .01, .50), (.10, -.01, .09), .055, .038), ((.20, 0, 1.43), (.25, -.02, 1.12), .050, .038), ((.25, -.02, 1.12), (.26, .06, .84), .038, .028))]; c.pill("b", (0, 0, .95), (0, 0, 1.36), .12, .15, .05, (0, 1, 0), .62, mirror=0); c.pill("b", (0, 0, 1.4), (0, .01, 1.55), .055, .05, .04, mirror=0); c.ball("b", (0, .02, 1.65), (.10, .078, .115), melt=.02, mirror=0); c.ball("b", (.10, .06, .035), (.13, .045, .035), melt=.03); v, f = c.skin((-.4, -.2, -.01), (.4, .3, 1.85), .012); o = add("Person", v, f, mat("grey", col, .7)); o.location = at; return o
def studio(hs):
    S = bpy.context.scene; w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.060, .072, .092, 1); bpy.ops.mesh.primitive_plane_add(size=60); fl = bpy.context.object; fl.data.materials.append(mat("floor", (.040, .043, .050), .6))
    for at, e, z, c in (((3.2, 3.4, 3.6), 260, 1.6, (1, .94, .86)), ((-3.6, -1.6, 3.2), 190, 2.6, (.80, .88, 1)), ((3.8, -3.4, 1.8), 170, 1.8, (.86, .91, 1)), ((-2.4, 4.2, .9), 60, 1.8, (1, .88, .76))): l = bpy.data.lights.new("l", "AREA"); l.energy = e * hs * hs; l.size = z * hs; l.color = c; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = A(at) * hs; q.rotation_euler = (V((0, 0, .6 * hs)) - q.location).to_track_quat("-Z", "Y").to_euler()
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.cycles.max_bounces = 5; S.cycles.transparent_max_bounces = 24; S.render.use_persistent_data = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .35
def shoot(b, out, views, z=1., spp=24):
    S = bpy.context.scene; cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); S.collection.objects.link(cam); S.camera = cam; S.cycles.samples = spp; hs, L = b.S["hs"], b.S["L"]; h = b.hd.w((0, .5, .05)); R = b.hd; top = max(hs * 1.1, h[2] + .1 * hs); D = max(L * 1.9 + hs * .5, top * 1.9)
    W = dict(hero=(A([.80, .70, .20]) * D * 1.35 + A([0, 0, top * .35]), (0, h[1] * .22, top * .46), 50, (1300, 1000)), side=((D * 2., .05, top * .55), (0, h[1] * .15, top * .47), 60, (1300, 900)), head=(h + R.v((1.35, 1.75, .28)) * R.s * 1.5, h + R.v((0, .02, .0)) * R.s, 62, (1100, 900)), front=(h + R.v((.45, 2.6, .15)) * R.s * 1.25, h, 62, (1000, 900)))
    W.update(getattr(b, "views", lambda D: {})(D))
    for k in views: at, to, ln, r = W[k]; cam.location = at; cam.data.lens = ln; cam.data.clip_end = 500; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); S.render.resolution_x, S.render.resolution_y = int(r[0] * z), int(r[1] * z); S.render.filepath = "%s/%s_%s.png" % (out, b.key, k); bpy.ops.render.render(write_still=True); print("photo", b.key, k, flush=True)
def run(cls, views=("hero", "head"), z=.5, spp=10, hairs=1., out="/tmp/sp"):
    bpy.ops.wm.read_factory_settings(use_empty=True); b = cls(); b.HAIRS = int(b.HAIRS * hairs); b.build(); studio(b.S["hs"]); p = b.person if hasattr(b, "person") else (-b.S["w"] * .5 - .55, -.25 * b.S["L"], 0); person(p); shoot(b, out, views, z, spp); return b
