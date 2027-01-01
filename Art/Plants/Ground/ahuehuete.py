"""
ahuehuete.py  -  Drowned ahuehuete (floor 4): Montezuma cypress + water hyacinth. A hook point the size of a house.
Forty people could not reach round the trunk. It stands on no ground at all: its roots have swollen into green floats, like a water hyacinth's, and woven themselves into a raft.
In the game: it drifts. Anything you tied to it yesterday is somewhere else today. Gold lichen on the burls shows where a hook holds.
From a photo of the widest tree in the world: a bundle of columns grown into one, stringy pale bark over rust-red furrows, and burls like melted faces.
Metres, water level at z = 0. Run: python3 ahuehuete.py <picture or blend> <size> <samples>
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../../Props")); from hook_points import *
unit_ = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9); UP = A([0, 0, 1.])
RAD = lambda z: 3.75 - .075 * np.asarray(z, float) + 1.9 * np.exp(-np.clip(z, 0, None) / 1.25)
def plan(seed=4):
    """Where each of the columns runs, and which ones lean out and turn into limbs."""
    g = np.random.default_rng(seed); K = 15; C_ = []
    for k in range(K): a = 2 * np.pi * k / K + g.normal(0, .07); C_.append(dict(a=a, sw=g.normal(0, .020), r=g.uniform(.60, 1.35), ph=g.uniform(0, 7), dr=g.uniform(-.55, .75), top=g.uniform(10.5, 13.2), limb=k % 3 != 1))
    return C_
def col(c, z): z = np.asarray(z, float); a = c["a"] + c["sw"] * z + .035 * np.sin(z * .55 + c["ph"]); r = RAD(z) + c["dr"] + .16 * np.sin(z * .5 + c["ph"]) - c["r"] * .30 + .035 * np.clip(z - 6, 0, None) ** 1.55 * (1 if c["limb"] else -.6); return np.stack([r * np.cos(a), r * np.sin(a), z], -1)
def burls(C_, seed=6):
    g = np.random.default_rng(seed); out = []
    for k, z, s in ((9, 3.1, 1.30), (11, 1.35, 1.55), (10, 6.3, 1.0), (8, 1.5, 1.2), (2, 3.6, 1.2), (5, 1.6, 1.4), (13, 4.0, 1.1), (12, 7.8, .85)): p = col(C_[k], z); d = unit(p * (1, 1, 0)); out.append((p + d * C_[k]["r"] * .62, d, s))
    return out
def trunk(C_):
    """All the columns as one body, with flares where they meet the raft, and the burls."""
    c = Clay(); g = np.random.default_rng(1); zz = np.linspace(-.7, 13.4, 15)
    for i in range(7): z = zz[i * 2]; z1 = zz[i * 2 + 2]; c.pill("t", (0, 0, z), (0, 0, z1), float(RAD(z)) * .70, float(RAD(z1)) * .62, melt=.15, mirror=0)
    for q in C_:
        P = col(q, zz); r = lambda z: q["r"] * (1 + .10 * np.sin(z * .9 + q["ph"]) + .55 * np.exp(-max(z, 0) / .9) - .018 * z) * (1 if q["limb"] else float(ss(q["top"] + .6, q["top"] - 4.5, z)) * .85 + .15)
        for i in range(14):
            if zz[i] < q["top"]: c.pill("t", P[i], P[i + 1], r(zz[i]), r(zz[i + 1]), melt=.10, mirror=0)
        d = unit(P[2] * (1, 1, 0)); s = np.cross(d, UP)
        for w in (-.5, .45): e = P[1] + d * g.uniform(1.0, 2.2) + s * w * g.uniform(.6, 1.7); e[2] = .12; c.pill("t", P[2] + d * .2 + s * w * .5, e, q["r"] * .50, .20, melt=.30, mirror=0)
    for p, d, s in burls(C_):
        t = np.cross(d, UP)
        for _ in range(34): o = g.normal(0, 1, 3); q = p + (t * o[0] * .42 + UP * o[1] * .40 + d * (abs(o[2]) * .16)) * s; k = g.uniform(.20, .50) * s; c.ball("t", q, (k, k * g.uniform(.6, 1.), k * g.uniform(.6, 1.)), unit(g.normal(size=3)), unit(g.normal(size=3)), melt=.13, mirror=0)
    v, f = c.skin((-8.6, -8.6, -.6), (8.6, 8.6, 13.7), .05); N = c.normal(v, .02); return v, f, N
def bark(v, N, C_, seed, burl=True):
    """Stringy bark: long pale ribbons, rust in the furrows, swirls on the burls, moss near the water. Moves the points and returns colours."""
    b = np.zeros(len(v))
    if burl:
        for p, d, s in burls(C_): b = np.maximum(b, ss(1.15 * s, .55 * s, np.linalg.norm(v - p, axis=1)))
    tw = np.stack([noise(v, .22, seed + 7, 2), noise(v, .22, seed + 8, 2), 0 * b], 1) * .5; U = (v + tw) * A([1, 1, .085]); n1, n2, n3 = noise(U, .55, seed, 3), noise(U, 1.7, seed + 1, 3), noise(U, 4.2, seed + 2, 2); rid = 1 - np.clip(np.abs(n2) * 2.4, 0, 1); rid3 = 1 - np.clip(np.abs(n3) * 2.2, 0, 1)
    W = v + .55 * np.stack([noise(v, .9, seed + q, 3) for q in (11, 12, 13)], 1); sw = np.sin(W[:, 2] * 15 + 6 * noise(W, .7, seed + 14, 3)); k = b[:, None]
    h = (.075 * n1 - .100 * rid ** 2 - .026 * rid3 ** 2) * (1 - b) + b * (.045 * sw + .09 * noise(v, 1.6, seed + 15, 3)); v2 = v + N * h[:, None]; pale = np.clip(.52 + .30 * n1 + .35 * noise(U, 2.7, seed + 3, 3), 0, 1); c = mixc((.150, .112, .082), (.440, .385, .315), pale); c = mixc(c, (.155, .068, .036), rid ** 1.3 * .85); c = mixc(c, (.045, .028, .020), rid ** 3 * .95 + .35 * rid3 ** 3); cb = mixc((.100, .070, .050), (.400, .335, .260), np.clip(.5 + .42 * sw + .2 * n1, 0, 1)); c = c * (1 - k) + cb * k
    wet = ss(1.5, .1, v[:, 2] + .7 * noise(v, .5, seed + 4, 3)); c = mixc(c, (.045, .034, .024), wet * .75); m = ss(.05, .55, noise(v, .42, seed + 5, 4) + .45 * np.clip(N[:, 2], -.3, 1) + .6 * np.exp(-np.clip(v[:, 2], 0, None) / 1.3) - .28); c = mixc(c, mixc((.040, .065, .012), (.110, .150, .030), np.clip(.5 + .6 * noise(v, 3.2, seed + 6, 2), 0, 1)), m * .85); return v2, np.clip(c, 0, 1), np.clip(.80 - .45 * wet + .1 * m, .2, .95)
def bark_mat():
    """Fine fibres that are too small to model: a bump picture stretched along the trunk."""
    m = mat("CypressBark", rough=.8, attr="Col", spec=.3); T = m.node_tree; b = T.nodes["Principled BSDF"]; tc, mp, n, v, ad, bp = (T.nodes.new("ShaderNode" + k) for k in ("TexCoord", "Mapping", "TexNoise", "TexNoise", "Math", "Bump")); mp.inputs["Scale"].default_value = (1, 1, .06); n.inputs["Scale"].default_value = 11; n.inputs["Detail"].default_value = 8; v.inputs["Scale"].default_value = 38; v.inputs["Detail"].default_value = 4; bp.inputs["Strength"].default_value = .9; bp.inputs["Distance"].default_value = .045; L = T.links.new; L(tc.outputs["Object"], mp.inputs[0]); [L(mp.outputs[0], q.inputs["Vector"]) for q in (n, v)]; L(n.outputs[0], ad.inputs[0]); L(v.outputs[0], ad.inputs[1]); L(ad.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], b.inputs["Normal"]); q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; L(q.outputs["Fac"], b.inputs["Roughness"]); return m
def limbs(C_, seed=9):
    """Nine columns bend outwards into limbs. Each splits and splits again, and the last twigs hang."""
    g = np.random.default_rng(seed); big, small, tips = [], [], []
    def grow(p, d, r, L, lvl):
        k = {0: 7, 1: 5, 2: 4}[lvl]; X = [p]; e = unit(d)
        for i in range(k): e = unit(e + g.normal(0, .14 + .04 * lvl, 3) + UP * ({0: .10, 1: -.02, 2: -.30}[lvl])); X.append(X[-1] + e * L / k)
        X = spline(X, {0: 260, 1: 90, 2: 30}[lvl]); r1 = r * (.10, .30, .30)[lvl]; (big if lvl == 0 else small).append((X, np.linspace(r, r1, len(X)), lvl)); T = unit_(np.gradient(X, axis=0))
        tips.extend([(X[i], T[i]) for i in (-1, -1, -max(len(X) // 14, 2), -max(len(X) // 8, 3), -max(len(X) // 5, 4))]) if lvl < 2 else None
        if lvl == 2: [tips.append((X[i], T[i])) for i in range(5, 30, 3)]; return
        for j in range({0: 9, 1: 7}[lvl]): t = .26 + .74 * (j + g.random() * .6) / {0: 9, 1: 7}[lvl]; t = min(t, .99); i = int(t * (len(X) - 1)); s = unit(np.cross(T[i], g.normal(size=3))); grow(X[i], unit(T[i] * .55 + s * .95 + UP * (.15 if lvl == 0 else .0)), np.interp(t, [0, 1], [r, r1]) * .62, L * g.uniform(.38, .55), lvl + 1)
    for q in C_:
        if q["limb"]: P = col(q, [11.2, 12.2, 13.0]); grow(P[0], unit(unit(P[0] * (1, 1, 0)) * g.uniform(.55, 1.15) + UP * .9), q["r"] * .80 + .08, g.uniform(9.5, 14.5), 0)
    return big, small, tips
def sprays(tips, k, seed=3):
    """Feathery cypress leaves: a thin stalk with two rows of soft needles, hanging like hair."""
    g = np.random.default_rng(seed); n = 26; V_, F_ = [], []; 
    for i in range(n):
        t = (i + .5) / n; w = .17 * np.sin(np.pi * t ** .8) ** .7 + .01
        for s in (-1, 1): p = A([0, t, -.10 * t ** 2]); q = len(V_); V_ += [p, p + (s * w * .55, .030, -.012), p + (s * w, .055, -.05), p + (s * w * .5, .008, -.016)]; F_.append((q, q + 1, q + 2, q + 3))
    V_, F_ = A(V_), A(F_); i = g.integers(0, len(tips), k); P = A([tips[j][0] for j in i]) + g.normal(0, .22, (k, 3)); R_ = np.empty((k, 3, 3))
    for j in range(k): y = unit(tips[i[j]][1] * .35 + g.normal(0, .42, 3) - UP * g.uniform(.5, 1.8)); x = unit(np.cross(y, UP + g.normal(0, .5, 3))); R_[j] = np.stack([x, y, np.cross(x, y)], 1)
    hi = ss(13, 23, P[:, 2]); ti = mixc((.055, .100, .018), (.150, .205, .045), np.clip(.25 + .45 * hi + g.normal(0, .22, k), 0, 1)); return V_, F_, np.ones((len(V_), 3)), P, R_, g.uniform(.65, 1.45, k), ti
def foliage(tips, parent, S, seed=8):
    """Five different hanging tufts, used again and again, so the whole crown costs little memory."""
    g = np.random.default_rng(seed); lm = through(mat("CypressLeaf", rough=.5, attr="Col"), .40); tuft = []
    for k in range(5): o = scatter("CypressTuft%d" % k, *sprays([(A([0, 0, 0.]), unit((g.normal(0, .5), g.normal(0, .5), -.3))) for _ in range(6)], 34, 40 + k), lm); a = o.data.attributes["Col"]; n = len(o.data.vertices); c = np.empty(n * 4, np.float32); a.data.foreach_get("color", c); c = c.reshape(-1, 4); c[:, :3] *= (.75, .95, 1.1, 1.35, 1.6)[k]; a.data.foreach_set("color", c.ravel()); o.parent = parent; tuft.append(o.data); bpy.data.objects.remove(o)
    top = max(p[2] for p, _ in tips); use = [tips[i] for i in g.permutation(len(tips))[:2700]]
    for p, d in use: h = np.clip((p[2] - 11) / (top - 11), 0, 1); k = int(np.clip(round(h * 3.2 + g.normal(.4, .8)), 0, 4)); o = bpy.data.objects.new("Tuft", tuft[k]); S.collection.objects.link(o); o.parent = parent; o.location = p + g.normal(0, .10, 3); o.rotation_euler = (g.normal(0, .18), g.normal(0, .18), g.uniform(0, 7)); o.scale = (g.uniform(.8, 1.25),) * 3
def raft(C_, seed=12):
    """Roots that left the trunk, lay down on the water and wove themselves together."""
    g = np.random.default_rng(seed); L = []
    for k in range(64):
        a = 2 * np.pi * k / 64 + g.normal(0, .05); R1 = g.uniform(8.0, 10.8); ph = g.uniform(0, 7); X = []
        for t in np.linspace(0, 1, 9): r = 4.3 + (R1 - 4.3) * t; b = a + .16 * np.sin(t * 6 + ph) * t + .22 * np.sin(ph) * t; X.append((r * np.cos(b), r * np.sin(b), .55 * (1 - t) ** 2 + .10 + .14 * np.sin(t * 9 + ph) * (1 - t * .5)))
        L.append((spline(X, 150), np.interp(np.linspace(0, 1, 150), [0, .5, 1], [g.uniform(.30, .48), g.uniform(.17, .28), .07])))
    for k in range(70): a, r, da = g.uniform(0, 7), g.uniform(5.6, 9.4), g.uniform(.25, .7) * g.choice([-1, 1]); ph = g.uniform(0, 7); X = [((r + .45 * np.sin(t * 5 + ph)) * np.cos(a + da * t), (r + .45 * np.sin(t * 5 + ph)) * np.sin(a + da * t), .14 + .16 * np.sin(t * 11 + ph)) for t in np.linspace(0, 1, 8)]; L.append((spline(X, 110), np.interp(np.linspace(0, 1, 110), [0, .5, 1], [.05, g.uniform(.10, .20), .04])))
    return L
def hyacinth(seed, flower):
    """One rosette, much bigger than a real one: swollen shiny floats, a round paddle on each, and sometimes a spike of lilac flowers."""
    g = np.random.default_rng(seed); L = []; n_ = g.integers(6, 9)
    for k in range(n_):
        a = k * 2.4 + g.normal(0, .2); o = A([np.cos(a), np.sin(a), 0]); t_ = k / n_; out_ = 1. - .65 * t_; h = g.uniform(.85, 1.15) * (.75 + .6 * t_); X = spline([o * .07, o * (.20 + .16 * out_) + UP * .13 * h, o * (.28 + .30 * out_) + UP * .42 * h, o * (.30 + .42 * out_) + UP * .78 * h], 80); s = np.linspace(0, 1, 80); r = np.interp(s, [0, .08, .22, .36, .55, .75, 1], [.045, .085, .135, .125, .055, .030, .024]) * g.uniform(.85, 1.15); v, f = tube(X, r, 26); q = np.r_[np.repeat(s, 26), 0, 1]; n1 = noise(v, 3, seed + k, 3); rb = np.sin(np.r_[np.tile(np.arange(26), 80), 0, 0] * 1.45) * .5 + .5; c = mixc((.115, .190, .035), (.300, .370, .105), np.clip(.45 + .4 * n1 + .2 * rb, 0, 1)); c = mixc(c, (.085, .035, .030), ss(.14, .0, q) * .9); L.append((v, f, c, np.full(len(v), .22)))
        T = unit(X[-1] - X[-3]); fc = unit(-o * .8 + UP * .9); n, m = 30, 31; u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); W = .27 * h ** .5; Ln = .46 * h ** .5; t = unit(T + o * .35); sd = np.cross(t, fc); nn = np.cross(sd, t); wd = W * np.sqrt(np.clip(1 - (2 * np.clip(u, .004, .985) - 1) ** 2, 0, 1)) ** .8; cup = .28; P = X[-1] + t * (u * Ln)[..., None] + sd * (wd * w * (1 - .15 * w ** 2))[..., None] + nn * (cup * wd * w ** 2 + .05 * Ln * np.sin(u * 5 + k) + .018 * np.sin(u * 14 + k) * w ** 2)[..., None] - UP * (.16 * Ln * u ** 2.5)[..., None]; P = P.reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); uu, ww = u.ravel(), w.ravel(); ve = np.abs(np.sin(ww * 13)) ** 6; c = mixc((.035, .090, .018), (.100, .195, .040), np.clip(.5 + .5 * noise(P, 4, seed + k + 30, 3) + .25 * ve, 0, 1)); c = mixc(c, (.25, .24, .07), ss(.86, 1., np.abs(ww)) * .5 * (g.random() < .5)); c = mixc(c, (.14, .075, .030), ss(.35, .7, noise(P, 6, seed + k + 60, 3)) * (g.random() < .35)); L.append((P, F, c, np.full(len(P), .20)))
    fl = []
    if flower:
        X = spline([(0, 0, .1), (.03, .02, .6), (.0, .03, 1.12), (.03, .0, 1.52)], 60); v, f = tube(X, np.linspace(.040, .018, 60), 14); fl.append((v, f, np.tile((.16, .24, .06), (len(v), 1)), np.full(len(v), .35)))
        for k in range(15):
            i = 30 + 2 * k; a = k * 2.4; o = A([np.cos(a), np.sin(a), .35 - .02 * k]); p = X[min(i, 59)]; ax = unit(o)
            for j in range(6): b = 2 * np.pi * j / 6 + .5; e = unit(np.cross(ax, UP)); q = unit(e * np.cos(b) + np.cross(ax, e) * np.sin(b) + ax * .55); v, f, (u, w) = leaf(p + ax * .05, q, ax, .20, .062, .2, (.7, .6), .05, 16, 9, seed + k * 7 + j, -.25); c = mixc((.34, .22, .56), (.60, .47, .76), np.clip(u + .2 * w ** 2, 0, 1)); c = mixc(c, (.20, .10, .46), np.exp(-(w / .22) ** 2) * .5); c = mixc(c, (.70, .58, .10), np.exp(-((u - .50) / .14) ** 2 - (w / .40) ** 2) * (j == 1)); fl.append((v, f, c, np.full(len(v), .5)))
    return L, fl
def merge(L):
    V_, F_, C_, n = [], [], [], 0
    for v, f, c, _ in L: f = np.asarray(f); V_.append(v); F_.append((f if f.shape[1] == 4 else np.c_[f, f[:, 2]]) + n); C_.append(c); n += len(v)
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_)
def canoe():
    """A dugout, 4.6 m long, to show how big the tree is."""
    n, m = 120, 60; u, a = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, np.pi, m), indexing="ij"); w = .40 * (1 - np.abs(u) ** 3.2) ** .7 + .012; h = .36 + .16 * np.abs(u) ** 3; G = lambda k: np.stack([-np.cos(a) * (w - k), u * 2.3 * (1 - k * .08), .20 + .16 * np.abs(u) ** 3 - np.sin(a) ** .8 * (h - k * 1.3)], -1).reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); O_, I_ = G(0), G(.045); k = n * m; rim = [np.stack([i[:-1, e], i[1:, e], i[1:, e] + k, i[:-1, e] + k], -1) for e in (0, m - 1)]; v = np.r_[O_, I_]; q = v * A([6, .6, 6]); n1 = noise(q, .8, 5, 4); ad = noise(v * A([1, 1, 1]), 5, 6, 3); v = v + np.c_[0 * n1, 0 * n1, .008 * ad]; c = mixc((.055, .034, .020), (.230, .155, .095), np.clip(.5 + .5 * n1 + .3 * ad, 0, 1)); c = mixc(c, (.030, .022, .015), ss(.04, -.06, v[:, 2]) * .8); return v, np.r_[F, F[:, ::-1] + k, *rim], c
def water(far):
    m = mat("Water", (.008, .016, .011), .035, spec=.55); T = m.node_tree; tc, a, b, ad, bp = (T.nodes.new("ShaderNode" + k) for k in ("TexCoord", "TexNoise", "TexNoise", "Math", "Bump")); L = T.links.new
    for q, s, d in ((a, .55, 3), (b, 2.6, 4)): q.noise_dimensions = "4D"; q.inputs["Scale"].default_value = s; q.inputs["Detail"].default_value = d; L(tc.outputs["Object"], q.inputs["Vector"]); [(setattr(q.inputs["W"], "default_value", w), q.inputs["W"].keyframe_insert("default_value", frame=fr)) for fr, w in ((1, 0), (121, .55), (241, 0))]
    L(a.outputs[0], ad.inputs[0]); L(b.outputs[0], ad.inputs[1]); bp.inputs["Strength"].default_value = .22; bp.inputs["Distance"].default_value = .10; L(ad.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], T.nodes["Principled BSDF"].inputs["Normal"]); R = far; add("Water", A([(-R, -R, 0), (R, -R, 0), (R, R, 0), (-R, R, 0)]), A([[0, 1, 2, 3]]), m)
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=33, sun=(38, 208), grass=0, litter=60, radius=9., lite=lite); S = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.startswith(("Soil", "Litter", "Twigs", "Pebbles", "Under")): bpy.data.objects.remove(o)
        elif o.name.startswith("Far"): o.scale = (2.9, 2.9, 2.3)
    tree_, flo = bpy.data.objects.new("Ahuehuete", None), [bpy.data.objects.new("Floats%d" % (i + 1), None) for i in range(4)]; [S.collection.objects.link(o) for o in (tree_, *flo)]; own = lambda o, p=tree_: (setattr(o, "parent", p), o)[1]; bm = bark_mat(); C_ = plan(); v, f, N = trunk(C_); N = N if (N * (v - (0, 0, 5)) * (1, 1, 0)).sum() > 0 else -N; print("trunk", len(v), flush=True); v2, c, r = bark(v, N, C_, 20); own(add("Trunk", v2, f, bm, c, dict(Ro=r)))
    big, small, tips = limbs(C_); print("tips", len(tips), flush=True); L = []
    for X, R, _ in big: w, wf = tube(X, R, 90); L.append((w, wf, None, None))
    bv, bf, _ = merge([(w, wf, w, 0) for w, wf, _, _ in L]); bn = vnorm(bv, bf); q, c, r = bark(bv, bn, C_, 40, False); own(add("Limbs", q, bf, bm, c, dict(Ro=r))); sv, sf = join([tube(X, R, 12 if l == 1 else 6) for X, R, l in small]); q = noise(sv, 1.2, 3, 3); own(add("Boughs", sv, sf, mat("Bough", rough=.8, attr="Col"), mixc((.085, .055, .038), (.27, .21, .155), np.clip(.5 + .5 * q, 0, 1)))); foliage(tips, tree_, S)
    rv, rf = join([tube(X, R, 22) for X, R in raft(C_)]); rn = vnorm(rv, rf); q, c, r = bark(rv, rn, C_, 60, False); own(add("RaftRoots", q, rf, bm, c, dict(Ro=r))); g = np.random.default_rng(15); vm, pm = mat("Hyacinth", rough=.24, attr="Col", coat=.35, sss=.08), through(mat("HyacinthFlower", rough=.5, attr="Col"), .35, (1, 1, 1)); kinds = [hyacinth(s, s in (1, 4)) for s in range(5)]; at = []
    while len(at) < 78:
        a, rr = g.uniform(0, 2 * np.pi), 6.6 + 4.6 * g.random() ** .6; p = A([rr * np.cos(a), rr * np.sin(a), .02]); s = g.uniform(.75, 1.35)
        if all(np.linalg.norm(p[:2] - q[:2]) > .62 * (s + t) for q, t, _ in at) and not (abs(((a - 4.05 + np.pi) % (2 * np.pi)) - np.pi) < .17): at.append((p, s, int(g.integers(0, 5))))
    for i, (L, fl) in enumerate(kinds):
        for j in range(4):
            P = [(p, s) for n, (p, s, k) in enumerate(at) if k == i and n % 4 == j]
            if not P: continue
            at_, sz, rt = A([p for p, _ in P]), A([s for _, s in P]), spin(len(P), g, .06); v, f, c = merge(L); own(scatter("Hyacinth", v, f, c, at_, rt, sz, g.uniform(.85, 1.15, (len(P), 1)) * np.ones(3), vm), flo[j])
            if fl: v, f, c = merge(fl); own(scatter("HyacinthFlowers", v, f, c, at_, rt, sz, np.ones((len(P), 3)), pm), flo[j])
    p = Pelt(); k = 9000; i = g.integers(0, len(at), k); a = g.uniform(0, 2 * np.pi, k); P0 = A([at[j][0] for j in i]) + np.c_[np.cos(a), np.sin(a), 0 * a] * (.10 * g.random(k))[:, None] + (0, 0, .03); p.grow(P0, np.tile(UP, (k, 1)), np.c_[np.cos(a), np.sin(a), 0 * a], g.uniform(.35, 1.0, k), mixc((.030, .014, .030), (.11, .060, .085), g.random(k)), .0045, lift=.04, curl=.12, droop=.03, k=9, clump=.3, rng=g); b4 = set(bpy.data.objects); p.make(mat("FeatherRoot", rough=.3, attr="Col")); [own(o) for o in set(bpy.data.objects) - b4]
    # gold lichen where a hook holds: on top of each burl
    p = Pelt(); T_ = cKDTree(v2)
    for b, d, s in burls(C_): q = T_.query_ball_point(b + d * .35 * s + UP * .25 * s, .62 * s); q = np.array(q); q = q[noise(v2[q], 1.7, 77, 3) > -.1]; q = q[g.integers(0, len(q), 6500)]; p.grow(v2[q] + g.normal(0, .02, (len(q), 3)), N[q], g.normal(0, 1, (len(q), 3)), g.uniform(.018, .045, len(q)), mixc((.55, .34, .07), (.85, .62, .20), g.random(len(q))), .0045, lift=1., curl=.4, k=4, clump=.5, rng=g)
    b4 = set(bpy.data.objects); p.make(mat("GoldLichen", rough=.6, attr="Col", glow=(.75, .46, .12, .55))); [own(o) for o in set(bpy.data.objects) - b4]
    cv, cf, cc = canoe(); ca = add("Canoe", cv, cf, mat("CanoeWood", rough=.6, attr="Col", bump=.3, scale=40), cc); ca.rotation_euler = (0, 0, .75); ca.location = (11.6 * np.cos(4.05), 11.6 * np.sin(4.05), .05); e0, e1 = A([7.2 * np.cos(4.05), 7.2 * np.sin(4.05), .42]), A(ca.location) + A([-np.sin(.75), np.cos(.75), 0]) * 2.1 + (0, 0, .30); w, wf, wc, _, _ = rope(spline([e0, (e0 * .6 + e1 * .4) - (0, 0, .22), (e0 * .25 + e1 * .75) - (0, 0, .16), e1], 1500), .028, 7, 1500); own(add("MooringRope", w, wf, mat("Hemp", rough=.85, attr="Col"), np.clip(wc, 0, 1))); water(70 if not lite else 30)
    for fr in range(1, 242, 15):
        t = (fr - 1) / 240 * 2 * np.pi; tree_.location = (0, 0, .045 * np.sin(t)); tree_.rotation_euler = (.0035 * np.sin(t + 1), .0035 * np.sin(2 * t), 0); ca.location[2] = .05 + .035 * np.sin(2 * t + 1); ca.rotation_euler = (.02 * np.sin(2 * t), .045 * np.sin(2 * t + 2), .75 + .01 * np.sin(t)); [o.keyframe_insert(k, frame=fr) for o in (tree_, ca) for k in ("location", "rotation_euler")]
        for j, o in enumerate(flo): o.location = (0, 0, .040 * np.sin(2 * t + j * 1.6) - .01); o.rotation_euler = (.0040 * np.sin(2 * t + j), .0040 * np.sin(t * 2 + 2 * j), 0); o.keyframe_insert("location", frame=fr); o.keyframe_insert("rotation_euler", frame=fr)
    S.frame_start, S.frame_end = 1, 240; S.render.fps = 30; S.frame_set(1)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1000 * z), int(1200 * z)); S.view_settings.exposure = .85; photo(out, (-17.5, -27., 3.2), (.0, 0, 10.2), 24, size, spp, 8., (-3, -4., 5.)); photo(out.replace(".png", "_raft.png"), (-9.6, -16.2, 2.1), (-4.6, -5.6, 1.5), 30, size, spp, 8., (-5, -7., 1.))
    if spp > 9: photo(out.replace(".png", "_bark.png"), (-5.4, -11.2, 3.3), (-1.2, -3.6, 3.3), 32, size, spp, 8., (-1.5, -4.6, 3.))
