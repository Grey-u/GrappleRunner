"""
breath_mangrove.py  -  Breath mangrove: stilt-root mangrove + bladderwrack, 6 m across, in about 1.7 m of sea. Healing.
Above the tide it is a tree. Below it, the same roots turn to leathery seaweed and swell into pods of air, in pairs, at every fork. They breathe slowly in and out.
Bite one and its air comes out: a diver gets more time (an idea, not in the game yet). The pod goes flat, then slowly fills again.
From photos: the mangrove's hoops of roots and pencil roots in the mud; the bladderwrack's olive straps that always fork in two, with a raised middle rib, pimpled skin and shiny pods beside the rib.
BreathA and BreathB are the breathing and the drift of the fronds; Burst flattens the pods a diver can reach.
Metres, water level at z = 0. Run: python3 breath_mangrove.py <picture or blend> <size> <samples> [main|pods|above|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, q)) for q in ("../../Creatures/CenoteBlindray", "../../Creatures/FeatherGill", "../../Props")]; from feather_gill import *
LOOP = 240; BITE = 60; BED = -1.70; TOP = A([.05, 0, 1.55])
def bedz(x, y): P = np.stack([np.asarray(x, float).ravel(), np.asarray(y, float).ravel(), 0 * np.asarray(x, float).ravel()], -1); return (BED + .16 * noise(P, .20, 61, 3) + .035 * noise(P, 1.1, 62, 3)).reshape(np.shape(x))
def roots(seed=4):
    """The middle line and thickness of every root: hoops that leave the trunk, drop into the water, fork, and go into the mud."""
    g = np.random.default_rng(seed); L = []; forks = []; K = 17
    for k in range(K):
        a = 2 * np.pi * k / K + g.normal(0, .10); h = g.uniform(.95, 2.15) if k % 2 else g.uniform(.75, 1.35); R = g.uniform(1.15, 1.9) if k % 2 == 0 else g.uniform(1.8, 2.75); o = A([np.cos(a), np.sin(a), 0]); s = A([-np.sin(a), np.cos(a), 0]); w = g.normal(0, .16); p0 = A([.05, 0, h]) + o * .12; e = o * R + s * w * 1.5; e[2] = float(bedz(e[0], e[1])) - .15; zf = g.uniform(-.62, -.28)
        X = spline([p0, p0 + o * R * .28 + UP * .10 + s * w * .3, o * R * .66 + s * w + UP * (h * .55), o * R * .90 + s * w * 1.3 + UP * .02, o * R * .97 + s * w * 1.4 + UP * zf, e], 260); i = int(np.argmin(np.abs(X[:, 2] - zf) + (np.arange(260) < 130) * 9)); r0 = g.uniform(.060, .088); L.append((X, np.interp(np.linspace(0, 1, 260), [0, .2, .6, 1], [r0 * 1.35, r0, r0 * .82, r0 * .70]), False)); forks.append(X[i])
        for sg in (-1, 1)[:1 + (k % 3 != 0)]:                                             # the fork: one or two more legs
            f = X[i]; q = f + s * sg * g.uniform(.35, .70) + o * g.uniform(-.15, .35); q[2] = float(bedz(q[0], q[1])) - .12; Y = spline([f - (X[i] - X[i - 8]) * .8, f + s * sg * .10 - UP * .10, (f + q) / 2 + s * sg * .10 + UP * .06, q], 130); L.append((Y, np.linspace(r0 * .72, r0 * .50, 130), True)); j = 62 + int(g.integers(0, 22)); forks.append(Y[j])
            if g.random() < .6: q2 = Y[j] + o * g.uniform(-.4, .5) + s * sg * .15; q2[2] = float(bedz(q2[0], q2[1])) - .1; Z = spline([Y[j], (Y[j] + q2) / 2 + o * .05, q2], 70); L.append((Z, np.linspace(r0 * .46, r0 * .32, 70), True))
    return L, forks
def pods(L, forks, seed=8):
    """Where the pods of air sit: in pairs on both sides of the root. Returns centre, direction along the root, outwards, size."""
    g = np.random.default_rng(seed); out = []; eye = unit((.55, .83, 0))
    for X, R, _ in L:
        T = unit_(np.gradient(X, axis=0)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; x = g.uniform(.05, .3)
        while x < s[-1]:
            i = int(np.searchsorted(s, x)); i = min(i, len(X) - 1); z = X[i, 2]
            if -1.32 < z < -.13:
                side = unit(np.cross(T[i], eye + g.normal(0, .25, 3))); k = g.uniform(.60, 1.20) * (1.45 if min(np.linalg.norm(X[i] - f) for f in forks) < .16 else 1)
                for sg in (-1, 1):
                    if g.random() < .90: out.append((X[i] + side * sg * (R[i] * .72 + .020 * k), T[i], side * sg, k))
            x += g.uniform(.34, .62)
    return out
ABC = A([.040, .074, .038])                                                              # half the size of a pod: outwards, along, across
def local(v, pod): c, t, o, k = pod; t = unit(t - (t @ o) * o); b = np.cross(o, t); d = v - c; return np.stack([d @ o, d @ t, d @ b], -1) / (ABC * k)
def body(L, P):
    """Trunk, roots and pods as one piece of clay, so a pod is a swelling of the root and not something stuck on."""
    C = Clay(); trunk = [(.05, 0, .55), (.02, .02, 1.5), (-.06, .03, 2.5), (.05, -.04, 3.5)]; X = spline(trunk, 9)
    for a, b, r, q in zip(X[:-1], X[1:], np.linspace(.20, .13, 8), np.linspace(.19, .12, 8)): C.pill("t", a, b, r, q, .07, mirror=0)
    for X, R, _ in L:
        n = max(int(len(X) / 11), 5); i = np.linspace(0, len(X) - 1, n).astype(int)
        for a, b in zip(i[:-1], i[1:]): C.pill("r", X[a], X[b], float(R[a]), float(R[b]), .035, mirror=0)
    for c, t, o, k in P: t = unit(t - (t @ o) * o); C.ball("p", c, (ABC[1] * k, ABC[0] * k, ABC[2] * k), t, o, .022, mirror=0)
    v, f = C.skin((-3.05, -3.05, BED - .30), (3.05, 3.05, 3.45), .0135); N = C.normal(v, .006); N = N if (vnorm(v, f) * N).sum() > 0 else N; f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; return v, f, N
def nearest(v, P):
    """For every point: which pod is nearest, and how much it belongs to it."""
    T = cKDTree(A([p[0] for p in P])); d, j = T.query(v, 3, distance_upper_bound=.22); best = np.full(len(v), 9.); who = np.zeros(len(v), int)
    for c in range(3):
        for k in range(len(P)):
            i = np.nonzero(j[:, c] == k)[0]
            if len(i): q = np.linalg.norm(local(v[i], P[k]), axis=1); b = q < best[i]; best[i[b]] = q[b]; who[i[b]] = k
    return ss(1.55, .95, best), who, best
def paint(v, N, L, P):
    w, who, q = nearest(v, P); z = v[:, 2]; n1, n2, n3 = noise(v, 1.6, 3, 4), noise(v, 9, 4, 4), noise(v, 34, 5, 3); sea = ss(.10, -.22, z + .05 * n1); X = np.concatenate([x for x, _, _ in L]); T = np.concatenate([unit_(np.gradient(x, axis=0)) for x, _, _ in L]); _, j = cKDTree(X).query(v); along = (v * T[j]).sum(1); ringy = np.abs(np.sin(along * 42 + 2.5 * n1)) ** 6; lent = ss(.48, .66, noise(v, 26, 6, 2)) * (1 - sea)
    pim = ss(.50, .68, noise(v, 46, 7, 2)) * sea * (1 - .7 * w); rib = sea * (1 - w); v2 = v + N * ((1 - sea) * (.0050 * n2 + .0018 * n3 - -.0012 * ringy + .0042 * lent) + sea * (.0026 * n2 * (1 - w) + .0032 * pim) + w * .0012 * n2)[:, None]
    dry = mixc((.070, .053, .042), (.290, .245, .200), np.clip(.45 + .5 * n1 + .35 * n2, 0, 1)); dry = mixc(dry, (.165, .060, .038), ss(.0, .7, noise(v, 3.2, 8, 3)) * .45); dry = mixc(dry, (.50, .45, .38), lent * .6); dry = mixc(dry, dry * .45, ringy * .28); wet = mixc((.030, .030, .010), (.130, .115, .032), np.clip(.45 + .5 * n1 + .35 * n2, 0, 1)); wet = mixc(wet, (.20, .175, .060), pim * .7); wet = mixc(wet, (.060, .022, .030), ss(.2, .9, noise(v, 2.3, 9, 3)) * .40); c = mixc(dry, wet, sea)
    tide = np.exp(-((z - .03 - .03 * n1) / .095) ** 2); c = mixc(c, mixc((.012, .016, .008), (.045, .075, .014), np.clip(.5 + .7 * n2, 0, 1)), tide * .92); vein = np.clip(1 - np.abs(noise(v, 13, 10, 2)) * 7, 0, 1) ** 1.5; pd = mixc((.085, .105, .024), (.270, .335, .120), np.clip(.45 + .45 * n1 + .25 * n2 + .25 * ss(1., .55, q), 0, 1)); pd = mixc(pd, (.085, .100, .030), vein * .60); pd = mixc(pd, (.40, .46, .22), ss(.52, .70, noise(v, 40, 12, 2)) * .45); c = mixc(c, pd, w * .95)
    return v2, np.clip(c, 0, 1), np.clip((1 - sea) * (.80 + .1 * n2) + sea * (.30 + .12 * n2) - .14 * w - .35 * tide * (1 - sea), .08, .95), w, who
REACH = A([1.02, 2.05, -.60])
def moves(v, N, w, who, P):
    """Breathing in and out (two halves), and the collapse of the pods a diver can reach."""
    g = np.random.default_rng(3); ph = g.uniform(0, 2 * np.pi, len(P)); near = np.argsort([np.linalg.norm(p[0] - REACH) for p in P])[:7]; C = A([p[0] for p in P])[who]; k = A([p[3] for p in P])[who]; out = [N * (w * k * .0105 * np.sin(ph[who] + q))[:, None] for q in (0, np.pi / 2)]; hit = np.isin(who, near) * w; O = A([p[2] for p in P])[who]; d = ((v - C) * O).sum(1) / (k * ABC[0]); wr = np.abs(noise(v, 17, 31, 2)); D = -O * (hit * k * .060 * ss(-.7, 1., d))[:, None] - N * (hit * k * (.010 + .030 * wr))[:, None] - UP * (hit * .014)[:, None]; return out[0], out[1], D, near
def keyed(ob, D, burst=None):
    v = np.empty(len(ob.data.vertices) * 3, np.float32); ob.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); ob.shape_key_add(name="Rest")
    for i, (nm, d) in enumerate((("BreathA", D[0]), ("BreathB", D[1])) + ((("Burst", burst),) if burst is not None else ())):
        k = ob.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (v + d).astype(np.float32).ravel())
        for fr in range(1, LOOP + 2, 6): w = (fr - 1) / LOOP * 2 * np.pi * 2; k.value = (np.cos(w), -np.sin(w), float(np.interp(fr, [1, BITE, BITE + 6, BITE + 90, LOOP - 6, LOOP + 1], [0, 0, 1, .96, 0, 0])))[i]; k.keyframe_insert("value", frame=fr)
    return ob
def frond(seed):
    """A bladderwrack frond: a leathery strap that forks again and again, with a middle rib and small pods in pairs."""
    g = np.random.default_rng(seed); L = []
    def seg(p, d, n, w, ln, lvl):
        m, c = 22, 17; X = [p]; e = d
        for _ in range(4): e = unit(e + g.normal(0, .10, 3) + UP * .05); X.append(X[-1] + e * ln / 4)
        X = spline(X, m); T = unit_(np.gradient(X, axis=0)); s = unit_(np.cross(T, n)); nn = np.cross(s, T); a = np.linspace(-1, 1, c); t = np.linspace(0, 1, m); wd = w * (1 + .22 * np.sin(t * np.pi)) * (1 if lvl < 4 else np.sqrt(np.clip(1 - t ** 3, 0, 1)) + .02); ruf = .22 * np.sin(t * 9 + seed + lvl)[:, None] * np.abs(a)[None] ** 2; G = X[:, None] + s[:, None] * (wd[:, None] * a[None])[..., None] + nn[:, None] * (w * (ruf + .22 * np.exp(-(a / .16) ** 2)[None]))[..., None]; v = G.reshape(-1, 3); i = np.arange(m * c).reshape(m, c); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); n1 = noise(v, 9, seed + lvl, 3); aa = np.tile(np.abs(a), m); cc = mixc((.050, .050, .012), (.190, .180, .050), np.clip(.35 + .5 * n1 + .12 * lvl, 0, 1)); cc = mixc(cc, (.055, .040, .012), np.exp(-(aa / .15) ** 2) * .6); cc = mixc(cc, (.27, .29, .10), ss(.86, 1, aa) * .6); L.append((v, F, np.clip(cc, 0, 1), np.full(len(v), .28)))
        if g.random() < .60 and lvl > 0:
            q = int(m * .72)
            for sg in (-1, 1): b, bf, _, _ = ball_mesh((0, 0, 0), 1., (0, 1, 0), 18, 0, .4); k = w * g.uniform(.42, .60); v = X[q] + s[q] * sg * w * .52 + np.outer(b[:, 0], s[q]) * k + np.outer(b[:, 1], T[q]) * k * 1.7 + np.outer(b[:, 2], nn[q]) * k; L.append((v, bf, mixc((.20, .24, .075), (.42, .48, .22), np.clip(.5 + .4 * b[:, 2] + .3 * noise(v, 30, 3, 2), 0, 1)), np.full(len(v), .14)))
        if lvl < 4:
            for sg in (-1, 1): a_ = np.radians(g.uniform(17, 31)) * sg; d2 = unit(T[-1] * np.cos(a_) + s[-1] * np.sin(a_)); seg(X[-1] - T[-1] * w * .30 + s[-1] * sg * w * .38, d2, unit(nn[-1] + g.normal(0, .15, 3)), w * .80, ln * g.uniform(.74, .95), lvl + 1)
    seg(A([0, 0, 0.]), A([0, 0, 1.]), A([0, 1., 0]), .0270, .135, 0); v, f, c = merge(L); return v, f, c, np.concatenate([q[3] for q in L])
def drift(v): h = np.clip(v[:, 2] / .5, 0, 1.3) ** 1.5; return [np.stack([.085 * h * np.sin(v[:, 2] * 5 + q), .055 * h * np.sin(v[:, 2] * 4 + q + 1.4), -.020 * h * np.abs(np.sin(v[:, 2] * 5 + q))], -1) for q in (0, np.pi / 2)]
def pencils(seed=5, k=190):
    """Breathing roots that stand up out of the mud. Some have grown a pod near the tip."""
    g = np.random.default_rng(seed); L = []; S_ = []
    for _ in range(k):
        a, r = g.uniform(0, 7), g.uniform(.3, 4.2); p = A([r * np.cos(a), r * np.sin(a), 0]); p[2] = float(bedz(p[0], p[1])) - .05; h = g.uniform(.14, .52) * (1.25 if g.random() < .2 else 1); X = spline([p, p + UP * h * .5 + g.normal(0, .02, 3) * (1, 1, 0), p + UP * h + g.normal(0, .04, 3) * (1, 1, 0)], 44); t = np.linspace(0, 1, 44); rr = np.interp(t, [0, .7, .93, 1], [.0165, .0110, .0080, .0015]) * g.uniform(.85, 1.3); pod = g.random() < .42; b = np.exp(-((t - .80) / .105) ** 2) * (.026 if pod else 0); v, f = tube(X, rr + b, 14); n1 = noise(v, 14, 3, 3); q = np.r_[np.repeat(b / .026, 14), 0, 0]; c = mixc((.050, .042, .022), (.170, .140, .080), np.clip(.5 + .6 * n1, 0, 1)); c = mixc(c, (.34, .42, .18), q * .9); L.append((v, f, c, .5 - .36 * q))
    v, f, c = merge(L); return v, f, c, np.concatenate([q[3] for q in L])
def crown(S, seed=6):
    """Limbs, twigs and thick shiny leaves in rosettes. Four rosettes are used over and over."""
    g = np.random.default_rng(seed); T_, tips = [], []
    def grow(p, d, r, ln, lvl):
        X = [p]; e = d
        for _ in range(5): e = unit(e + g.normal(0, .17, 3) + UP * .03); X.append(X[-1] + e * ln / 5)
        X = spline(X, 40); T_.append(tube(X, np.linspace(r, r * .55, 40), 12 if lvl < 2 else 7)); 
        if lvl >= 2: tips.extend([(X[i], unit(X[i] - X[i - 3])) for i in (15, 24, 32, 39)]); return
        for j in range(4 if lvl else 5): i = int(40 * (.35 + .63 * (j + g.random() * .6) / 5)); i = min(i, 39); t = unit(X[i] - X[i - 2]); grow(X[i], unit(t * .5 + g.normal(0, .55, 3) + UP * .25), r * .55, ln * g.uniform(.45, .65), lvl + 1)
    for k in range(7): a = k * 2.4; grow(A([.03, -.02, 1.80 + .24 * k]), unit((np.cos(a), np.sin(a), .22 + .10 * k)), .075, g.uniform(1.4, 2.1), 0)
    v, f = join(T_); n1 = noise(v, 3, 3, 3); add("MangroveLimbs", v, f, mat("MangroveTwig", rough=.85, attr="Col"), mixc((.11, .085, .068), (.33, .28, .23), np.clip(.5 + .6 * n1, 0, 1))); lm = through(mat("MangroveLeaf", rough=.22, attr="Col", coat=.25), .22); R_ = []
    for k in range(4):
        L = []
        for j in range(11): a = j * 2.4; el = np.radians(12 + 62 * j / 11); d = A([np.cos(a) * np.cos(el), np.sin(a) * np.cos(el), np.sin(el)]); v, f, (u, w) = leaf(d * .01, d, UP + d * .1, g.uniform(.095, .135) * (1 - .25 * j / 11), .029, .25, (.62, .85), .03, 15, 9, j, -.15); old = g.random() < .07; c = mixc((.020, .070, .016), (.075, .165, .032), np.clip(.3 + .5 * u + .2 * g.normal(), 0, 1)) if not old else np.tile((.34, .30, .05), (len(v), 1)); L.append((v, f, mixc(c, (.20, .28, .09), np.exp(-(w / .10) ** 2) * .6), None))
        v, f, c = merge(L); R_.append(add("Rosette%d" % k, v, f, lm, np.clip(c, 0, 1)).data)
    for o in [o for o in bpy.data.objects if o.name.startswith("Rosette")]: bpy.data.objects.remove(o)
    for p, d in tips:
        for _ in range(4): o = bpy.data.objects.new("LeafRosette", R_[int(g.integers(4))]); S.collection.objects.link(o); o.location = p + g.normal(0, .075, 3); o.rotation_euler = (V(unit(d + g.normal(0, .45, 3) + UP * .4))).to_track_quat("Z", "Y").to_euler(); o.scale = (g.uniform(1.0, 1.7),) * 3
    print("rosettes", len(tips) * 4)
def sea(S, hole):
    """The water: a surface that starts just in front of the camera (so a picture can be half above, half below), and green depth under it."""
    m = bpy.data.materials.new("SeaSurface"); m.use_nodes = True; T = m.node_tree; L = T.links.new; T.nodes.remove(T.nodes["Principled BSDF"]); N_ = lambda k: T.nodes.new("ShaderNode" + k); g, t, x, fr, nz, bp = N_("BsdfGlossy"), N_("BsdfTransparent"), N_("MixShader"), N_("Fresnel"), N_("TexNoise"), N_("Bump"); g.inputs["Roughness"].default_value = .02; t.inputs[0].default_value = (.80, .96, .92, 1); fr.inputs[0].default_value = 1.33; nz.noise_dimensions = "4D"; nz.inputs["Scale"].default_value = 2.6; nz.inputs["Detail"].default_value = 4; [(setattr(nz.inputs["W"], "default_value", w), nz.inputs["W"].keyframe_insert("default_value", frame=f)) for f, w in ((1, 0), (121, .5), (241, 0))]; bp.inputs["Strength"].default_value = .30; bp.inputs["Distance"].default_value = .10; L(nz.outputs[0], bp.inputs["Height"]); [L(bp.outputs[0], q.inputs["Normal"]) for q in (g, fr)]; L(fr.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(g.outputs[0], x.inputs[2]); L(x.outputs[0], T.nodes["Material Output"].inputs["Surface"])
    n = 260; u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.7 * 34; X, Y = np.meshgrid(u, u, indexing="ij"); P = np.stack([X, Y, 0 * X], -1).reshape(-1, 3); P[:, 2] = .012 * noise(P, .5, 71, 3); i = np.arange(n * n).reshape(n, n); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
    if hole is not None: c = P[F].mean(1); F = F[np.hypot(c[:, 0] - hole[0], c[:, 1] - hole[1]) > 1.35]
    add("SeaSurface", P, F, m); w = bpy.data.materials.new("SeaDepth"); w.use_nodes = True; T = w.node_tree; T.nodes.remove(T.nodes["Principled BSDF"]); v = T.nodes.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value = (.10, .42, .33, 1); v.inputs["Density"].default_value = .060; v.inputs["Absorption Color"].default_value = (.30, .72, .58, 1); T.links.new(v.outputs[0], T.nodes["Material Output"].inputs["Volume"]); B = 22.; return add("SeaDepth", A([(x, y, z) for z in (-4, -.001) for x, y in ((-B, -B), (B, -B), (B, B), (-B, B))]), A([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]), w)
def bed():
    n = 420; u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.5 * 22; X, Y = np.meshgrid(u, u, indexing="ij"); Z = bedz(X, Y); P = np.stack([X, Y, Z], -1).reshape(-1, 3); n1, n2 = noise(P, .6, 63, 4), noise(P, 5, 64, 3); i = np.arange(n * n).reshape(n, n); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); c = mixc((.062, .056, .036), (.200, .180, .125), np.clip(.5 + .5 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.060, .075, .025), ss(.1, .7, noise(P, .9, 65, 3)) * .5); add("SeaBed", P, F, shimmer2(mat("SeaMud", rough=.9, attr="Col", bump=.5, scale=120)), c)
def rootmat():
    m = mat("BreathRoot", attr="Col", sss=.3, coat=.25, spec=.5); T = m.node_tree; L = T.links.new; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.018, .024, .008); at = lambda n_: (lambda q: (setattr(q, "attribute_name", n_), q.outputs["Fac"])[1])(T.nodes.new("ShaderNodeAttribute")); L(at("Ro"), I["Roughness"]); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .75; L(at("Pod"), mu.inputs[0]); L(mu.outputs[0], I["Subsurface Weight"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 70; nz.inputs["Detail"].default_value = 6; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .22; bp.inputs["Distance"].default_value = .003; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], I["Normal"]); return m
def mangrove(S):
    L, fk = roots(); P = pods(L, fk); print("pods", len(P)); v, f, N = body(L, P); print("points", len(v), flush=True); v2, c, r, w, who = paint(v, N, L, P); a, b, bu, near = moves(v2, N, w, who, P); o = add("BreathMangrove", v2, f, rootmat(), c, dict(Ro=r, Pod=w)); keyed(o, (a, b), bu); g = np.random.default_rng(12); pv, pf, pc, pr = pencils(); add("PencilRoots", pv, pf, rootmat(), pc, dict(Ro=pr, Pod=0 * pr)); fm = through(mat("WrackFrond", rough=.28, attr="Col", coat=.3, sss=.1), .38, (1.3, 1.3, .6)); D = []
    for k in range(6): q, qf, qc, qr = frond(20 + k); o = keyed(add("Frond%d" % k, q, qf, fm, np.clip(qc, 0, 1)), drift(q)); D.append(o)
    wet = np.nonzero((v2[:, 2] < -.12) & (v2[:, 2] > -1.45) & (w < .1) & (N[:, 2] > -.55))[0]; used = []
    for i in g.permutation(wet):
        if len(used) >= 84: break
        if all(np.linalg.norm(v2[i] - q) > .20 for q in used) and np.linalg.norm(v2[i] - REACH) > .30: used.append(v2[i]); k = len(used) % 6; o = D[k] if len(used) <= 6 else bpy.data.objects.new("Frond", D[k].data); (S.collection.objects.link(o) if len(used) > 6 else None); o.location = v2[i] - N[i] * .008; o.rotation_euler = V(unit(N[i] * (1, 1, .3) + UP * .75 + g.normal(0, .3, 3))).to_track_quat("Z", "Y").to_euler(); o.scale = (g.uniform(.70, 1.30),) * 3
    # barnacles at the tide line
    n, m = 9, 14; t, a_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing="ij"); rr = np.interp(t, [0, .75, .8, 1], [1, .55, .42, .30]) * (1 + .10 * np.sin(a_ * 6)); zz = np.interp(t, [0, .75, .8, 1], [0, .95, .95, .45]); bv = np.stack([rr * np.cos(a_), rr * np.sin(a_), zz], -1).reshape(-1, 3); i_ = np.arange(n * m).reshape(n, m); j_ = np.roll(i_, -1, 1); bf = np.stack([i_[:-1], j_[:-1], j_[1:], i_[1:]], -1).reshape(-1, 4); bc = mixc((.9, .88, .80), (.16, .13, .11), ss(.78, .95, t.ravel())); cand = np.nonzero((np.abs(v2[:, 2] + .06) < .17) & (noise(v2, 2.2, 90, 3) > .05))[0]; cand = g.choice(cand, 850, replace=False); R_ = np.empty((850, 3, 3))
    for q, i in enumerate(cand): z_ = N[i]; x_ = unit(np.cross(z_, g.normal(0, 1, 3))); R_[q] = np.stack([x_, np.cross(z_, x_), z_], 1)
    scatter("Barnacles", bv, bf, bc, v2[cand] - N[cand] * .001, R_, g.uniform(.005, .013, 850), A([.62, .58, .50]) * g.uniform(.6, 1.1, (850, 1)), mat("Barnacle", rough=.8, attr="Col"))
    crown(S); am = air(); sv, sf, _, _ = ball_mesh((0, 0, 0), 1., (0, 1, 0), 14, 0, .4)
    for i in range(46):                                                                  # the air from the bitten pods, and now and then a bubble from the others
        bite = i < 34; p0 = P[near[i % 7]][0] if bite else P[int(g.integers(len(P)))][0]; rad_ = g.uniform(.005, .018) if bite else g.uniform(.004, .009); o = add("Bubble", sv * (1, 1, .82), sf, am, np.ones((len(sv), 3))); t0 = BITE + 1 + int(g.integers(0, 26)) if bite else int(g.integers(5, 170)); up = -p0[2] - .02; dur = int(up / .011 * g.uniform(.85, 1.3)); off = g.normal(0, .05, 2)
        for fr in np.unique(np.r_[1, t0 - 1, np.linspace(t0, t0 + dur, 9).astype(int), t0 + dur + 1, LOOP + 1]): q = np.clip((fr - t0) / dur, 0, 1); on = t0 <= fr <= t0 + dur; o.location = p0 + A([off[0] * q * 2 + .018 * np.sin(q * 16 + i), off[1] * q * 2 + .018 * np.cos(q * 13 + i), up * q]); o.scale = (rad_ * (.5 + .7 * q) if on else 1e-4,) * 3; [o.keyframe_insert(c_, frame=int(fr)) for c_ in ("location", "scale")]
    return P
def grove(S):
    """More of the same tree further back, turned and resized. They share one copy in memory."""
    c = bpy.data.collections.new("BreathMangroveTree"); [c.objects.link(o) for o in S.collection.objects if o.type == "MESH" and o.name.startswith(("BreathMangrove", "Frond", "MangroveLimbs", "LeafRosette", "PencilRoots", "Barnacles"))]
    for at, a, k in (((-5.2, -3.6, 0), 2.0, 1.05), ((3.6, -6.2, 0), 4.1, 1.15), ((-1.4, -8.2, 0), .8, 1.25), ((-9.5, -8.0, 0), 3.0, 1.2), ((8.6, -7.0, 0), 5.3, 1.1), ((2.0, -12.5, 0), 1.3, 1.4), ((-6.5, -13.5, 0), 2.6, 1.4), ((6.2, -13.0, 0), .4, 1.35), ((-13.5, -13.0, 0), 4.4, 1.4), ((-3.0, -18.5, 0), 5.0, 1.6), ((12.5, -14.0, 0), 1.9, 1.5), ((3.5, -19.0, 0), 3.4, 1.6), ((-10.0, -20.0, 0), 1.1, 1.7)): o = bpy.data.objects.new("MangroveBehind", None); o.instance_type = "COLLECTION"; o.instance_collection = c; S.collection.objects.link(o); o.location = at; o.rotation_euler = (0, 0, a); o.scale = (k, k, 1.)
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "pods", "above", "film") if q in sys.argv] or ["main", "pods"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=37, sun=(52, 28), grass=0, litter=40, radius=9., lite=lite); S = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.startswith(("Soil", "Litter", "Twigs", "Pebbles", "Under", "Far")): bpy.data.objects.remove(o)
    CAM = A([2.75, 4.55, -.015]); bed(); mangrove(S); grove(S); d_ = sea(S, CAM if not lite else None)
    if lite: bpy.data.objects.remove(d_)
    S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.frame_set(BITE + 40); S.render.use_persistent_data = False; S.cycles.volume_bounces = 0
    for nm, at, to, e, sz in (("SkyGlow", (2.6, 4.2, -.12), (.3, .6, -1.0), 26, 1.6), ("DeepFill", (-2.6, 1.6, -.25), (0, 0, -1.), 12, 1.2)): l = bpy.data.lights.new(nm, "AREA"); l.energy = e; l.size = sz; l.color = (.72, 1., .88); o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False; o.visible_glossy = False
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.view_settings.exposure = .30
    if "main" in only: photo(out, tuple(CAM), (.0, .0, .03), 25, size, spp, 9., (.6, 1., -.3))
    if "pods" in only: S.frame_set(BITE - 8); photo(out.replace(".png", "_pods.png"), tuple(REACH + A([.52, .95, .16])), tuple(REACH + A([-.05, -.05, 0])), 38, size, spp, 7., tuple(REACH))
    if "above" in only: photo(out.replace(".png", "_above.png"), (4.6, 7.6, 1.6), (0, 0, 1.5), 34, size, spp, 8., (0, .5, 1.))
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), tuple(REACH + A([.52, .95, .16])), tuple(REACH + A([-.05, -.05, 0])), 34, size, spp, 7., tuple(REACH))) for fr in (20, BITE + 8, BITE + 30, 190)]
