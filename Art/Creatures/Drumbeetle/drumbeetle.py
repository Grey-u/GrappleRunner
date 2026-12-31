"""
drumbeetle.py  -  Drumbeetle (floor 2): Goliath beetle + African forest elephant, 6 m long, as big as a house.
Its wing cases have grown apart and its own wing is stretched between them like the skin of a drum. Land on it and it booms. It walks in time.
Built from photos: the cream stripes, Y horn and gold leg fringe of a real Goliath beetle; the hide, feet, trunk and straight tusks of a forest elephant.
Metres. y = forwards, z = up.   Run: python3 drumbeetle.py <picture or blend> <size> <samples>
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Engine")); from outdoors import *
from scipy.interpolate import PchipInterpolator as Smooth
grid = lambda n, m: (lambda i: np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4))(np.arange(n * m).reshape(n, m)); X_, Y_, Z_ = np.eye(3); tab = lambda x, a, b: Smooth(a, b)(x)
def cells(P, size, seed, squash=(1, 1, 1)):
    """0 in the middle of a cell, 1 in the crack between cells: cracked skin, pitted shell."""
    g = np.random.default_rng(seed); Q = P / size * A(squash); k = min(len(P) // 3, int(3.2 * len(np.unique(np.floor(Q), axis=0)))); d, _ = cKDTree(Q[g.choice(len(Q), k, replace=False)] + g.normal(0, .2, (k, 3))).query(Q, k=2, workers=2); return np.exp(-((d[:, 1] - d[:, 0]) / .13) ** 2)
def shell(G, t, edge=None):
    """A curved plate with thickness and a rounded rim. G = grid of points on its middle surface."""
    n, m = G.shape[:2]; P = G.reshape(-1, 3); F = grid(n, m); N = vnorm(P, F); L0 = np.r_[np.zeros((1, m)), np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2), 0)]; L1 = np.c_[np.zeros((n, 1)), np.cumsum(np.linalg.norm(np.diff(G, axis=1), axis=2), 1)]; d = np.minimum(np.minimum(L0, L0[-1:] - L0), np.minimum(L1, L1[:, -1:] - L1)).ravel(); h = t * np.sqrt(np.clip(1 - np.clip(1 - d / (t * 1.5), 0, 1) ** 2, 0, 1)); k = n * m
    if (N * (P - P.mean(0) + (0, 0, .5))).sum() < 0: N = -N; F = F[:, ::-1]
    return np.r_[P + N * h[:, None], P - N * h[:, None]], np.r_[F, F[:, ::-1] + k], np.r_[N, -N], np.r_[np.ones(k), np.zeros(k)], np.r_[d, d]
# ---- the body's outline, seen from above (W) and from the side (H), taken from the photo of the beetle
def dome(u): e = np.clip((u - .55) / .45, 0, 1); f = np.sqrt(np.clip(1 - e ** 2.7, 0, 1)); return tab(np.clip(u, 0, 1), [0, .07, .22, .45, 1], [1.30, 1.56, 1.66, 1.60, 1.34]) * f, tab(np.clip(u, 0, 1), [0, .10, .30, .55, 1], [1.52, 1.78, 1.96, 1.90, 1.55]) * f
yE = lambda u: .92 - 3.62 * u; ZB = 1.98; gap = lambda u: tab(np.clip(u, 0, 1), [0, .10, .30, .62, .85, 1], [.015, .05, .30, .56, .50, .22])
def elytron(sg, n=700, m=520):
    """One wing case: a deep curved shell, cut back from the middle to make room for the drum."""
    u = 1 - (1 - np.linspace(0, 1, n)) ** 1.5; W, H = dome(u); W, H = W + .012, H + .012; ga = np.minimum(gap(u), W * .93); a0, a1 = np.arcsin(ga / W), np.full(n, 1.86); v = np.linspace(0, 1, m); a = a0[:, None] + (a1 - a0)[:, None] * v; r = 1 + .035 * np.cos(2 * a - 1.2); x = W[:, None] * np.sin(a) * r; z = ZB + H[:, None] * np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .92 * np.where(np.cos(a) > 0, 1, .62); lift = .10 * (1 - v) ** 3 * ss(.05, .3, u)[:, None] * ss(1, .85, u)[:, None]; G = np.stack([sg * x, np.repeat(yE(u)[:, None], m, 1), z + lift], -1); P, F, N, top, d = shell(G, .055); U = np.tile(np.repeat(u, m), 2); V_ = np.tile(np.tile(v, n), 2)
    q = P * A([1, .55, 1]); n1, n2, n3 = noise(q, .35, 3, 4), noise(q, 1.7, 4, 4), noise(P, 6, 5, 3); groove = np.zeros(len(P))
    for k in (.22, .40, .58, .76): groove += np.exp(-((V_ - k - .012 * np.sin(U * 9 + k * 30)) / .0055) ** 2) * ss(.03, .12, U) * ss(.97, .80, U)
    pit = cells(P, .040, 7); g = np.random.default_rng(9 + (sg > 0)); scar = np.zeros(len(P))
    for _ in range(26): c = P[g.integers(len(P) // 2)]; dr = unit(g.normal(size=3) * (1, 1.6, 1)); ln = g.uniform(.10, .55); w = P - c; t = np.clip(w @ dr, -ln, ln); scar = np.maximum(scar, np.exp(-(np.linalg.norm(w - t[:, None] * dr, axis=1) / (.0065 * (1.2 - np.abs(t) / ln))) ** 2))
    P = P + N * (top * (.018 * n1 + .0035 * n2 - .0075 * groove - .0022 * pit * ss(-.5, .4, n2) - .0050 * scar))[:, None]
    c = mixc((.028, .006, .008), (.092, .015, .015), np.clip(.50 + .60 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.012, .010, .012), np.clip(ss(.17, .02, d + .035 * n2) + .8 * ss(.10, .0, U) + .55 * groove, 0, 1)); c = mixc(c, (.21, .10, .065), scar * .8); c = mixc(c, (.105, .085, .060), np.clip(ss(.80, 1., V_ + .10 * n2) * .75 + .30 * ss(.2, .8, n3 + n1), 0, 1)); c = mixc(c, (.035, .022, .018), (1 - top) * .9); ro = np.clip(.30 + .10 * n2 + .14 * pit + .30 * scar + .38 * ss(.75, 1., V_ + .1 * n2) + .10 * ss(.1, .6, n1), .16, .95); return P, F, np.clip(c, 0, 1), ro, (U, V_, N, top), G[:, 0]
def drum(e0, e1, n, m=150):
    """The drum skin: the insect's own back wing, dried hard and pulled tight, with its veins still in it."""
    t = np.linspace(0, 1, m); k = np.linspace(0, len(e0) - 1, n); at = lambda e: np.stack([np.interp(k, np.arange(len(e)), e[:, j]) for j in range(3)], 1); a, b = at(e0) + (0, 0, -.075), at(e1) + (0, 0, -.075); G = a[:, None] * (1 - t)[None, :, None] + b[:, None] * t[None, :, None]; U, T = np.repeat(np.linspace(0, 1, n), m), np.tile(t * 2 - 1, n); P = G.reshape(-1, 3); wd = np.repeat(np.linalg.norm(b - a, axis=1), m); P[:, 2] -= .050 * wd * (1 - T ** 2) - .020 * np.exp(-((1 - np.abs(T)) * wd / .03) ** 2); F = grid(n, m); N = vnorm(P, F)
    if N[:, 2].mean() < 0: F = F[:, ::-1]; N = -N
    vein = np.zeros(len(P)); x = P[:, 0] + .05 * noise(P, .7, 3, 3); y = P[:, 1]; g = np.random.default_rng(5); far = lambda pts, w0, w1: (lambda C_: (lambda d_, k_: np.exp(-(d_ / (w0 + (w1 - w0) * k_ / 219)) ** 2))(*cKDTree(C_).query(np.c_[x, y])))(spline([(*q, 0) for q in pts], 220)[:, :2])
    main = [[(-.02, .7), (-.10, -.1), (-.30, -.9), (-.52, -1.7)], [(.02, .7), (.10, .0), (.27, -.8), (.50, -1.5)], [(.0, .7), (.02, -.4), (-.03, -1.4), (.06, -2.4)]]
    for q in main: vein = np.maximum(vein, far(q, .024, .011))
    for q in main:                                                                       # side veins leave each main one, bend away and fork
        C_ = spline([(*z, 0) for z in q], 60)[:, :2]
        for i in range(14, 58, 6): sd = g.choice([-1, 1]); p0 = C_[i]; p1 = p0 + A([sd * g.uniform(.09, .20), -g.uniform(.16, .30)]); p2 = p1 + A([sd * g.uniform(.12, .30), -g.uniform(.10, .30)]); vein = np.maximum(vein, .8 * far([p0, p1, p2], .011, .005)); p3 = p1 + A([-sd * g.uniform(.02, .10), -g.uniform(.20, .36)]); vein = np.maximum(vein, .65 * far([p1, (p1 + p3) / 2 + g.normal(0, .02, 2), p3], .008, .004))
    n2 = noise(P, 2.1, 10, 4); n3 = noise(P * A([1, .5, 1]), .8, 12, 4); cr = np.exp(-(noise(P, 1.5, 14, 4) / .035) ** 2) * ss(0, .6, n3); P = P + N * (.0085 * vein + .006 * n3 + .0018 * n2 - .002 * cr)[:, None]; hit = np.exp(-(((P[:, 1] + .9) / .75) ** 2 + (P[:, 0] / .34) ** 2)) * np.clip(.7 + .6 * n2, 0, 1.2)
    c = mixc((.20, .105, .040), (.44, .295, .145), np.clip(.5 + .35 * n2 + .5 * n3, 0, 1)); c = mixc(c, (.16, .075, .03), cr * .45); c = mixc(c, (.075, .034, .016), np.clip(vein, 0, 1) * .8); c = mixc(c, (.60, .50, .34), np.clip(hit, 0, 1) * .55); c = mixc(c, (.10, .055, .025), np.exp(-((1 - np.abs(T)) * wd / .05) ** 2) * .7); return P, F, np.clip(c, 0, 1), np.clip(.42 - .14 * hit + .1 * n2, .2, .8), a, b
def pronotum(n=620, m=820):
    """The striped shield behind the head. Stripes follow the photo: a thin middle line, two bowed ones, broad cream sides."""
    u, v = np.linspace(0, 1, n), np.linspace(-1, 1, m); W = tab(u, [0, .06, .30, .60, .88, 1], [.56, .74, 1.16, 1.40, 1.36, 1.22]); H = tab(u, [0, .08, .35, .70, 1], [.70, .92, 1.38, 1.62, 1.60]); y = 2.42 - 1.62 * u; a = v[None] * 1.78 * (.56 + .44 * ss(0, .50, u) - .07 * ss(.85, 1, u))[:, None]; x = W[:, None] * np.sin(a) * (1 + .05 * np.cos(2 * a)); z = ZB - .02 + H[:, None] * np.where(np.cos(a) > 0, np.abs(np.cos(a)) ** .85, -.55 * np.abs(np.cos(a))); by = .20 * ss(.55, 1, u)[:, None] * (.4 - np.abs(np.sin(a)) ** 2 * .9) - .10 * (1 - ss(0, .3, u))[:, None] * np.sin(a) ** 2; G = np.stack([x, y[:, None] - by, z], -1); P, F, N, top, d = shell(G, .060); U, V_ = np.tile(np.repeat(u, m), 2), np.tile(np.tile(v, n), 2); av = np.abs(V_); n1, n2, n3 = noise(P, .5, 13, 4), noise(P, 2.2, 14, 4), noise(P, 7, 15, 3); j = .016 * n2 + .008 * n3
    def band(c, w): return ss(w + .006, w - .006, np.abs(av + j - c))
    s1 = band(0 * U, .013 + .018 * ss(.3, 0, U)); s2 = band(.10 + .175 * np.sin(np.pi * np.clip(U * .90 + .03, 0, 1)) ** .8, .024 + .010 * n2); s3 = ss(.578, .592, av + 1.4 * j + .13 * (U - .5) ** 2 - .06 * np.sin(U * 7)); s3 = np.maximum(s3 * (1 - band(.68 + .10 * np.sin(U * 3), .045) * ss(.05, .3, U)), 0); cream = np.maximum.reduce([s1, s2 * ss(1.02, .96, U), s3, ss(.055, .03, U + j) * .9, ss(.955, .975, U + j)]); pit = cells(P, .034, 16); P = P + N * (top * (.012 * n1 + .003 * n2 - .0024 * pit * (1 - cream) + .0045 * cream))[:, None]
    c = mixc((.022, .008, .008), (.105, .026, .016), np.clip(.5 + .6 * n1 + .25 * n2, 0, 1)); cr = mixc((.30, .245, .140), (.50, .435, .290), np.clip(.55 + .5 * n2 + .2 * n3, 0, 1)); cr = mixc(cr, (.20, .15, .085), ss(.3, .9, n3 + .5 * n1) * .6 + ss(.8, 1, av) * .5); c = mixc(c, cr, cream); c = mixc(c, (.03, .02, .016), (1 - top) * .9); return P, F, np.clip(c, 0, 1), np.clip(.30 + .34 * cream + .10 * n2 + .12 * pit, .16, .9), G[-1], (U, V_, N, top)
LEGS = {}                                                                                # hip, knee, foot for the right side
for nm, hip, knee, foot in (("front", (.92, 1.50, 2.02), (1.62, 1.86, 1.36), (1.50, 1.98, .0)), ("mid", (1.05, .10, 1.98), (1.86, .18, 1.36), (1.76, .16, .0)), ("back", (.92, -1.42, 1.98), (1.60, -1.74, 1.34), (1.52, -1.92, .0))): LEGS[nm] = tuple(map(A, (hip, knee, foot)))
TRUNK = [(0, 2.74, 2.02), (0, 3.10, 1.78), (.01, 3.28, 1.38), (.05, 3.36, .95), (.14, 3.52, .56), (.26, 3.84, .33), (.34, 4.16, .38), (.36, 4.31, .60)]
def hide(step=.0135):
    """Everything soft: belly, legs, neck and trunk, as one skin with an elephant's cracks and folds."""
    C = Clay(); C.pill("body", (0, 1.7, 2.12), (0, -2.0, 2.10), .62, .60, .25, (1, 0, 0), 1.85, mirror=0); C.pill("body", (0, 2.45, 2.16), (0, 1.4, 2.12), .40, .62, .2, (1, 0, 0), 1.10, mirror=0); C.ball("body", (.36, 2.46, 2.20), (.27, .34, .30), melt=.10); C.ball("body", (.50, 2.55, 2.30), (.19, .17, .165), melt=.06); C.ball("body", (.700, 2.585, 2.305), (.115, .108, .064), melt=.016, cut=1); C.pill("body", (.625, 2.44, 2.375), (.640, 2.70, 2.355), .030, .024, .022); C.pill("body", (.625, 2.46, 2.235), (.635, 2.69, 2.245), .022, .018, .020)
    for nm, (h, k, f) in LEGS.items():
        C.pill(nm, h * (.55, 1, 1) + (0, 0, .05), h, .50, .47, .22); C.pill(nm, h, k, .44, .345, .16); C.pill(nm, k, k * .35 + f * .65, .335, .262, .10); C.pill(nm, k * .35 + f * .65, f + (0, 0, .16), .262, .315, .08); C.pill(nm, f + (0, .03, .10), f + (0, .06, .06), .345, .355, .05, (0, 0, 1), 3.2); C.ball(nm, k + (.05, 0, .02), (.34, .30, .30), melt=.10)
    T = spline(TRUNK, 30); r = np.interp(np.linspace(0, 1, 30), [0, .12, .35, .7, .93, 1], [.42, .33, .235, .150, .098, .108])
    for i in range(29): C.pill("trunk", T[i], T[i + 1], r[i], r[i + 1], .03, mirror=0)
    C.pill("trunk", T[-1], T[-1] + (.0, .055, .075), .050, .022, .05, mirror=0); C.pill("trunk", T[-1] + (0, -.06, .02), T[-1] + (.0, -.075, .085), .045, .020, .04, mirror=0); C.pill("trunk", T[-1], T[-1] + unit(T[-1] - T[-2]) * .22, .052, .050, .012, cut=1, mirror=0)
    v, f = C.skin((-2.5, -3., -.03), (2.5, 4.6, 3.1), step); N = C.normal(v, .004); n1, n2, n3 = noise(v, .8, 21, 4), noise(v, 3., 22, 4), noise(v, 11, 23, 3); d, ti = cKDTree(spline(TRUNK, 400)).query(v); s = ti / 399; tr = ss(.60, .40, d) * ss(.02, .07, s) * (v[:, 1] > 2.6); ax = np.abs(v[:, 0]); low = ss(1.75, 1.2, v[:, 2]) * (1 - tr)
    crack = cells(v + .030 * np.stack([noise(v, 2.6, q, 3) for q in (31, 32, 33)], 1), .115, 24, (1, 1, 1.9)) ** 1.6; fine = cells(v, .046, 25, (1, 1, 1.6)) ** 1.6; ring = np.abs(np.sin(s * 112 + 3.2 * n1 + 1.2 * n2 + .5 * n3)) ** .6; fold = np.zeros(len(v))
    for nm, (h, k, ft) in LEGS.items():                                                   # skin bunches above the foot and inside the knee
        near = np.exp(-(((ax - k[0]) / .62) ** 2 + ((v[:, 1] - k[1]) / .62) ** 2)); zz = v[:, 2] + .05 * n1 + .10 * (ax - k[0])
        for z0, w, a_ in ((.40, .016, 1.), (.49, .014, .8), (.58, .012, .5), (1.05, .018, .9), (1.16, .016, 1.), (1.28, .016, .8), (.31, .012, .6)): fold += near * a_ * np.exp(-((zz - z0) / w) ** 2)
    eye = np.linalg.norm(v * A([0, 1, 1]) + np.c_[ax, 0 * ax, 0 * ax] - A([.64, 2.58, 2.305]), axis=1); calm = (1 - .55 * ss(1.2, 1.9, v[:, 1]) * ss(1.5, 1.8, v[:, 2])) * ss(.07, .24, eye); fold += .9 * ss(.30, .13, eye) * ss(.085, .11, eye) * np.exp(-((np.sin(eye * 175 + .8 * n1)) / .30) ** 2); fold *= 1 - tr; v2 = v + N * ((.022 * n1 + .010 * n2) * (1 - .75 * tr) * ss(.05, .25, eye) - calm * (.0095 * crack * (1 - tr) + .0032 * fine * (1 - .7 * tr)) - .020 * np.clip(fold, 0, 1.3) * (1 - .55 * ss(.32, .28, eye)) - .0095 * tr * (1 - ring) * np.clip(1 + .8 * n2, .3, 1.6) * (.45 + .55 * ss(.95, .2, s)))[:, None]
    c = mixc((.082, .068, .056), (.205, .178, .148), np.clip(.5 + .45 * n1 + .30 * n2 + .2 * n3, 0, 1)); c = mixc(c, (.026, .021, .018), np.clip(.60 * crack + .30 * fine + .8 * fold + .60 * tr * (1 - ring), 0, 1) * .75); mud = ss(.75, .12, v[:, 2] + .22 * n1 + .10 * n2) * (1 - tr); c = mixc(c, (.115, .072, .042), mud * .85); c = mixc(c, (.235, .185, .135), ss(.25, .8, noise(v, 1.7, 27, 3)) * .35); c = mixc(c, (.045, .034, .028), ss(.135, .10, eye) * .8); c = mixc(c, (.20, .125, .105), tr * ss(.93, 1., s) * .7); return v2, f, np.clip(c, 0, 1), np.clip(.78 - .10 * mud + .06 * n2, .4, 1), (tr, s)
def paint_chitin(v, f, seed, cream=0., green=1.):
    """Black shell with a green sheen, pitted, scuffed brown on the edges."""
    N = vnorm(v, f); n1, n2, n3 = noise(v, 2., seed, 4), noise(v, 9, seed + 1, 3), noise(v, 30, seed + 2, 2); pit = cells(v, .022, seed) if len(v) > 4000 else 0 * n1; v = v + N * (.006 * n1 + .0022 * n2 - .0022 * pit)[:, None]; c = mixc((.010, .013, .011), (.030, .046, .034), np.clip(.45 + .5 * n1 + .2 * n2, 0, 1) * green); c = mixc(c, (.135, .085, .050), ss(.30, .85, n2 * .6 + n1 * .6) * .55); cr = mixc((.28, .225, .130), (.50, .43, .285), np.clip(.55 + .4 * n1 + .3 * n2, 0, 1)); cr = mixc(cr, (.15, .105, .06), ss(.25, .8, n3 * .5 + n2 * .6) * .55); cream = np.asarray(cream) * np.ones(len(v)); c = mixc(c, cr, cream); return v, np.clip(c, 0, 1), np.clip(.30 + .30 * cream + .15 * pit + .12 * n2, .16, .9)
def limb_plate(a, b, r0, r1, face, wrap, seed, n=260, m=230, spike=0., oval=False):
    """A plate strapped round a limb by nature: a curved shield, flared at the bottom, with a tooth at each lower corner like the photo."""
    a, b = A(a, float), A(b, float); T = unit(b - a); f_ = unit(A(face, float) - (A(face, float) @ T) * T); s_ = np.cross(T, f_); u, v = np.linspace(0, 1, n), np.linspace(-1, 1, m); U, V_ = np.meshgrid(u, v, indexing="ij"); R = r0 + (r1 - r0) * U + (.030 * np.sin(np.pi * U) ** .7 - .035 * ss(.75, 1, U) if oval else .040 * ss(.84, 1, U)) - .06 * (1 - ss(0, .16, U)) ** 2; an = V_ * wrap * ((.42 + .58 * np.sin(np.pi * (.10 + .80 * U)) ** .55) if oval else (.58 + .42 * ss(0, .45, U))); R = R * (1 + .13 * np.exp(-(V_ / .16) ** 2) + .035 * np.exp(-((np.abs(V_) - .55) / .06) ** 2)); L = np.linalg.norm(b - a); ex = spike * (np.exp(-((np.abs(V_) - .82) / .13) ** 2)) * ss(.55, 1., U) + (.10 * (1 - V_ ** 2) * (2 * U - 1) if oval else -.10 * (1 - V_ ** 2) * (1 - U) ** 2 + .05 * (1 - V_ ** 2) * U ** 3); G = a + T * ((U * L + ex)[..., None]) + f_ * (R * np.cos(an))[..., None] + s_ * (R * np.sin(an))[..., None]; P, F, N, top, d = shell(G, .030)
    if ((P[:n * m].mean(0) - (a + b) / 2) @ f_) and (N[:n * m] * (P[:n * m] - (a + b) / 2)).sum() < 0: F = F[:, ::-1]
    return P, F
def nails(f, sg):
    out = []
    for k, a in enumerate((-1.05, -.38, .32, .98)): c = Clay(); d = A([np.sin(a) * sg, np.cos(a), 0]); p = A(f) * (sg, 1, 1) + (0, .05, .085) + d * .345; c.ball("n", p, (.050, .095 - .012 * abs(k - 1.5), .095), d, (0, 0, 1), mirror=0); lo = p - .16; hi = p + .16; out.append(c.skin(lo, hi, .0075))
    return join(out)
def head():
    C = Clay(); C.pill("h", (0, 2.20, 2.42), (0, 2.78, 2.36), .47, .39, .10, (1, 0, 0), 1.16, mirror=0); C.pill("h", (0, 2.76, 2.38), (0, 3.16, 2.30), .34, .235, .09, (0, 0, 1), 1.9, mirror=0); C.pill("h", (.30, 2.60, 2.44), (.44, 2.86, 2.44), .10, .025, .05); C.pill("h", (0, 2.3, 2.80), (0, 3.15, 2.48), .10, .05, .10, mirror=0); v, f = C.skin((-.9, 1.6, 1.7), (.9, 3.7, 3.1), .0085); return v, f
def horn():
    """The Y: two flat black paddles, cut off square at the ends."""
    out = []
    for sg in (-1, 1): n, m = 200, 96; X = spline([(sg * .02, 2.98, 2.33), (sg * .10, 3.20, 2.38), (sg * .22, 3.43, 2.52), (sg * .345, 3.60, 2.74), (sg * .40, 3.68, 2.90)], n); s = np.linspace(0, 1, n); v, f = tube(X, np.interp(s, [0, .2, .6, .9, .985, 1], [.13, .098, .085, .125, .128, .112]), m, squash=.46, up=(sg * .75, -.2, .65)); out.append((v, f))
    return join(out)
def build(lite=False):
    g = np.random.default_rng(4); add_ = lambda nm, v, f, m, c, ro, **k: add(nm, v, f, m, np.clip(c, 0, 1), dict(Ro=ro, **k)); sm = lambda nm, coat, **k: rough_mat(mat(nm, attr="Col", coat=coat, **k)); shellm, hidem, wing, ivory, black = sm("Shell", .35, bump=.12, scale=130, spec=.5), sm("Hide", 0, bump=.22, scale=110, spec=.35), through(sm("DrumSkin", .15, sss=.10, bump=.10, scale=90), .38, (1.5, 1.05, .55)), sm("Ivory", .12), sm("Chitin", .3, bump=.10, scale=120)
    ed = []
    for sg in (-1, 1): P, F, c, ro, q, e = elytron(sg); add_("WingCase", P, F, shellm, c, ro); ed.append(e); keep = (P, F, q)
    P, F, c, ro, a, b = drum(ed[0][55:694], ed[1][55:694], 760); add_("DrumSkin", P, F, wing, c, ro); V_, F_, n = [], [], 0
    for sd, (rim, sh) in enumerate(((a, ed[0][55:694]), (b, ed[1][55:694]))):            # sinews hold the skin to the shell, thick and thin, none of them straight
        fine_ = lambda e: np.stack([np.interp(np.linspace(0, len(e) - 1, 760), np.arange(len(e)), e[:, j]) for j in range(3)], 1); rim, sh = fine_(rim), fine_(sh); v, f = tube(rim + (0, 0, .012), .019 * (1 + .25 * np.sin(np.arange(760) * .21)), 12); V_.append(v); F_.append(f + n); n += len(v); out_ = unit(A([1. if sd else -1., 0, 0])); k = 30
        while k < 745: j = int(np.clip(k + g.integers(-13, 14), 0, 759)); X = spline([rim[k] - out_ * .035, rim[k] + (0, 0, .022), (rim[k] + sh[j]) / 2 + (0, 0, .030) + g.normal(0, .006, 3), sh[j] + (0, 0, .045), sh[j] + out_ * .075 + (0, 0, .040), sh[j] + out_ * .115 + (0, 0, .0)], 26); v, f = tube(X, np.interp(np.linspace(0, 1, 26), [0, .15, .5, .9, 1], [.004, .013, .0085, .012, .003]) * g.uniform(.7, 1.35), 9); V_.append(v); F_.append(f + n); n += len(v); k += int(g.integers(15, 28))
    v, f = np.concatenate(V_), np.concatenate(F_); q = noise(v, 9, 31, 3); add_("Sinew", v, f, ivory, mixc((.30, .19, .095), (.56, .45, .29), np.clip(.5 + .6 * q, 0, 1)), .45 + .1 * q)
    P, F, c, ro, back, pq = pronotum(); add_("Shield", P, F, shellm, c, ro)
    n, m = 200, 180; U, V2 = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); G = np.stack([V2 * .34 * (1 - U) ** .9, .98 - .95 * U, ZB + 1.60 + .20 * U ** .7 + .06 * (1 - V2 ** 2) * (1 - U)], -1); P, F, N, top, d = shell(G, .035); u_, v_ = np.tile(U.ravel(), 2), np.tile(V2.ravel(), 2); cm = np.maximum(ss(.16, .10, np.abs(v_)), ss(.12, .06, np.abs(np.abs(v_) - .62))) * ss(.95, .7, u_); P, c, ro = paint_chitin(P, F, 41, cm, .3); add_("Keystone", P, F, shellm, c, ro)
    v, f, c, ro, (tr, s) = hide(.0135 if not lite else .017); add_("Hide", v, f, hidem, c, ro)
    v, f = head(); mk = np.clip(ss(1.985, 2.015, v[:, 2] + .035 * noise(v, 3, 51, 4) - .10 * (v[:, 1] - 2.8)) * ss(3.33, 3.30, v[:, 1] + .05 * noise(v, 4, 52, 4)), 0, 1); v, c, ro = paint_chitin(v, f, 53, mk); add_("Head", v, f, black, c, ro); v, f = horn(); v, c, ro = paint_chitin(v, f, 55); add_("Horn", v, f, black, c, ro)
    for sg in (-1, 1):
        v, f = ball_mesh((sg * .455, 2.42, 2.34), .125, (sg, .3, .05)) [:2] if False else (None, None); th, ph = np.meshgrid(np.linspace(0, np.pi, 60), np.linspace(0, 2 * np.pi, 90, endpoint=True), indexing="ij"); B = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3) * .108 + (sg * .594, 2.585, 2.305); BF = grid(60, 90); BF = BF if (vnorm(B, BF) * (B - B.mean(0))).sum() > 0 else BF[:, ::-1]; add_("Eye", B, BF, sm("EyeGloss", 1.), mixc((.055, .026, .010), (.004, .003, .003), ss(.052, .044, np.linalg.norm(B - A([sg * .698, 2.605, 2.305]), axis=1))), np.full(len(B), .06))
        X = spline([(sg * .20, 2.80, 2.04), (sg * .31, 3.02, 1.80), (sg * .40, 3.24, 1.46), (sg * .45, 3.42, 1.08), (sg * .46, 3.53, .74)], 260); s_ = np.linspace(0, 1, 260); v, f = tube(X, .098 * (1 - s_ ** 2.6) ** .75 * (1 - .22 * s_) + .004, 60); sv = np.r_[np.repeat(s_, 60), 0, 1]; q1, q2 = noise(v * A([1, 1, .25]), 9, 57, 4), noise(v, 3, 58, 3); v = v + vnorm(v, f) * (.0022 * q1)[:, None]; c = mixc((.42, .33, .20), (.70, .63, .47), np.clip(.5 + .4 * q1 + .3 * q2, 0, 1)); c = mixc(c, (.14, .085, .045), np.clip(ss(.22, .02, sv) + .45 * ss(.2, .7, q1) + .4 * ss(.85, 1, sv), 0, 1) * .75); add_("Tusk", v, f, ivory, c, np.clip(.34 + .15 * q1, .15, .8))
        X = spline([(sg * .40, 2.70, 2.26), (sg * .62, 2.82, 2.30), (sg * .74, 3.02, 2.40), (sg * .80, 3.18, 2.52), (sg * .84, 3.36, 2.60)], 150); s_ = np.linspace(0, 1, 150); v, f = tube(X, np.interp(s_, [0, .25, .55, .66, .82, 1], [.030, .026, .023, .046, .056, .012]) * (1 + .16 * np.sin(s_ * 70) * (s_ < .62)), 30); v, c, ro = paint_chitin(v, f, 60); add_("Feeler", v, f, black, c, ro)
        for i, (nm, (h, k, ft)) in enumerate(LEGS.items()):
            S_ = A([sg, 1, 1]); h, k, ft = h * S_, k * S_, ft * S_; fc = A([sg * 1., .55 if nm == "front" else 0 if nm == "mid" else -.55, .1]); v, f = limb_plate(k + (0, 0, .20), k * .42 + ft * .58 + (0, 0, .0), .435, .355, fc, 1.35, 70 + i, spike=.13); v, c, ro = paint_chitin(v, f, 70 + i); add_("ShinPlate", v, f, black, c, ro); v, f = limb_plate(h * .62 + k * .38 + (0, 0, .06), k + (sg * .05, 0, .10), .50, .43, A([sg * .5, fc[1] * .5, 1.]), 1.15, 80 + i, oval=True); v, c, ro = paint_chitin(v, f, 80 + i); add_("ThighPlate", v, f, black, c, ro); v, f = nails(LEGS[nm][2], sg); v, c, ro = paint_chitin(v, f, 90 + i, .15); add_("Nails", v, f, black, c, ro)
    return keep, back
def rough_mat(m): T = m.node_tree; q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; T.links.new(q.outputs["Fac"], T.nodes["Principled BSDF"].inputs["Roughness"]); return m
def fringe(back, g):
    """Gold bristles: along the back edge of the shield and down the inside of each shin plate."""
    p = Pelt(); k = 9000; i = g.uniform(8, len(back) - 9, k); P = np.stack([np.interp(i, np.arange(len(back)), back[:, j]) for j in range(3)], 1); out = np.c_[P[:, 0], 0 * P[:, 0], P[:, 2] - ZB]; out /= np.linalg.norm(out, axis=1, keepdims=True); N = unit(A([0, -1, 0])) * .9 + out * .28; N /= np.linalg.norm(N, axis=1, keepdims=True); gold = lambda n: mixc((.30, .15, .035), (.62, .38, .12), g.random(n)); p.grow(P - out * .05 + (0, .02, 0), N, g.normal(0, 1, (k, 3)), g.uniform(.09, .21, k), gold(k), .0028, lift=1., curl=.10, droop=.12, k=6, clump=.5, rng=g)
    bm = mat("Bristle", rough=.45, attr="Col")
    def grown(pp, name):
        b4 = set(bpy.data.objects); pp.make(bm)
        for o in set(bpy.data.objects) - b4: o.name = name
    grown(p, "BristleShield")
    for sg in (-1, 1):
        for nm, (h, kn, ft) in LEGS.items():
            p = Pelt(); S_ = A([sg, 1, 1]); a, b = kn * S_ + (0, 0, .15), (kn * .42 + ft * .58) * S_; T = unit(b - a); f_ = A([sg * 1., .55 if nm == "front" else 0 if nm == "mid" else -.55, .1]); f_ = unit(f_ - (f_ @ T) * T); s_ = np.cross(T, f_)
            for e in (-1, 1): k = 1500; t = g.random(k); an = e * 1.32; d = f_ * np.cos(an) + s_ * np.sin(an); P = a + (b - a) * t[:, None] + d * .41; N = np.tile(unit(s_ * e * .6 - f_ * .5 + T * .5), (k, 1)); p.grow(P, N, g.normal(0, 1, (k, 3)), g.uniform(.08, .19, k), gold(k), .0028, lift=1., curl=.12, droop=.2, k=6, clump=.5, rng=g)
            grown(p, "Bristle_%s_%s" % (nm, "R" if sg > 0 else "L"))
def walk(S, beats=48):
    """Six legs in time: three step while three stand, twice in every loop. The shell hums and the drum skin jumps when feet land."""
    ob = bpy.data.objects; ar = bpy.data.objects.new("DrumbeetleRig", bpy.data.armatures.new("DrumbeetleRig")); S.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); E = ar.data.edit_bones; seg = []
    def bone(n, a, b, pa=None): e = E.new(n); e.head, e.tail = V(a), V(b); e.parent = E[pa] if pa else None; seg.append((n, A(a, float), A(b, float)))
    bone("body", (0, -1.8, 2.1), (0, 1.6, 2.2)); bone("head", (0, 2.0, 2.3), (0, 2.75, 2.2), "body"); T = spline(TRUNK, 7); [bone("trunk%d" % i, T[i], T[i + 1], "trunk%d" % (i - 1) if i else "head") for i in range(6)]
    for sg, sd in ((1, "R"), (-1, "L")):
        for nm, (h, k, f) in LEGS.items(): m = A([sg, 1, 1]); bone("thigh_%s_%s" % (nm, sd), h * m, k * m, "body"); bone("shin_%s_%s" % (nm, sd), k * m, f * m + (0, 0, .16), "thigh_%s_%s" % (nm, sd))
    bpy.ops.object.mode_set(mode="OBJECT"); hd = ob["Hide"]; v = np.empty(len(hd.data.vertices) * 3, np.float32); hd.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); D = []
    for n, a, b in seg: t = np.clip((v - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); rad = .62 if n == "body" else .42 if n == "head" else .24 if n[0:2] == "tr" else .40; D.append(np.linalg.norm(v - a - t[:, None] * (b - a), axis=1) / rad)
    D = np.array(D); names = [n for n, _, _ in seg]
    for i, n in enumerate(names):                                                        # a leg may not pull skin on the other side, and the trunk may not pull the legs
        if n.endswith("_R"): D[i] += 3 * ss(.45, .0, v[:, 0])
        if n.endswith("_L"): D[i] += 3 * ss(-.45, .0, v[:, 0])
        if n.startswith("trunk"): D[i] += 3 * ss(2.85, 2.35, v[:, 1])
    ey = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - A([.60, 2.58, 2.30]), axis=1); hold = ss(.62, .26, ey)                # the lids must move with the eye, not with the neck
    for i, n in enumerate(names): D[i] = D[i] * (1 - hold) + hold * (0. if n == "head" else 6.)
    W = 1 / (D + .05) ** 5; W /= W.sum(0); W = np.clip(W - .02, 0, None); W /= W.sum(0)
    for n, w in zip(names, W):
        gp = hd.vertex_groups.new(name=n); q = np.round(w * 200).astype(int)
        for lv in range(1, 201):
            ix = np.nonzero(q == lv)[0]
            if len(ix): gp.add(ix.tolist(), lv / 200, "REPLACE")
    hd.modifiers.new("Armature", "ARMATURE").object = ar
    hd.parent = ar                                                                       # without this the skin stays behind when the whole beetle bobs
    def ride(o, bn): M = o.matrix_world.copy(); o.parent = ar; o.parent_type = "BONE"; o.parent_bone = bn; bpy.context.view_layer.update(); o.matrix_world = M
    near = lambda o, pre: min((np.linalg.norm(A(o.bound_box).mean(0) - (a + b) / 2), n) for n, a, b in seg if n.startswith(pre))[1]
    for o in list(ob):
        k = o.name.split(".")[0]
        if k in ("WingCase", "DrumSkin", "Sinew", "Shield", "Keystone"): ride(o, "body")
        elif k in ("Head", "Horn", "Eye", "Tusk", "Feeler"): ride(o, "head")
        elif k == "ThighPlate": ride(o, near(o, "thigh"))
        elif k in ("ShinPlate", "Nails"): ride(o, near(o, "shin"))
        elif o.name.startswith("BristleShield"): ride(o, "body")
        elif o.name.startswith("Bristle_"): ride(o, "shin_" + o.name.split("_", 1)[1].split(".")[0])
    P = ar.pose.bones; F_ = lambda x: x % 1.
    for i, (nm, sd) in enumerate((("front", "R"), ("mid", "L"), ("back", "R"), ("front", "L"), ("mid", "R"), ("back", "L"))):
        sg = 1 if sd == "R" else -1; f = LEGS[nm][2] * (sg, 1, 1) + (0, 0, .16); e = bpy.data.objects.new("Step_%s_%s" % (nm, sd), None); e.empty_display_size = .2; S.collection.objects.link(e); kn = bpy.data.objects.new("Knee_%s_%s" % (nm, sd), None); S.collection.objects.link(kn); kn.location = LEGS[nm][1] * (sg, 1, 1) + (sg * 1.6, 0, .6); kn.parent = ar; c = P["shin_%s_%s" % (nm, sd)].constraints.new("IK"); c.target = e; c.chain_count = 2; ph = 0 if i < 3 else .5; stride = .62
        for fr in range(1, beats + 2):
            t = F_((fr - 1) / beats + ph)
            if t < .58: y, z = stride * (.5 - t / .58), 0.
            else: q = (t - .58) / .42; y, z = stride * (-.5 + q * q * (3 - 2 * q)), .30 * np.sin(np.pi * q) ** 1.3 * (1 - .25 * q)
            e.location = f + (0, y, z); e.keyframe_insert("location", frame=fr)
    for b in P: b.rotation_mode = "XYZ"
    for fr in range(1, beats + 2, 2):
        t = (fr - 1) / beats * 2 * np.pi; ar.location = (.030 * np.sin(t), 0, -.030 + .030 * np.cos(2 * t + .5)); ar.rotation_euler = (.010 * np.sin(2 * t), .020 * np.sin(t), .012 * np.cos(t)); ar.keyframe_insert("location", frame=fr); ar.keyframe_insert("rotation_euler", frame=fr); P["head"].rotation_euler = (.045 * np.sin(2 * t - .8), 0, .05 * np.sin(t)); P["head"].keyframe_insert("rotation_euler", frame=fr)
        for i in range(6): P["trunk%d" % i].rotation_euler = ((.015 if i < 2 else .05) * np.sin(2 * t - .7 * i), 0, (.02 if i < 2 else .10) * np.sin(t - .55 * i)); P["trunk%d" % i].keyframe_insert("rotation_euler", frame=fr)
    d = ob["DrumSkin"]; v = np.empty(len(d.data.vertices) * 3, np.float32); d.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); wd = np.interp(v[:, 1], np.sort(v[::50, 1]), np.sort(v[::50, 1]) * 0 + 1); edge = np.abs(v[:, 0]); half = tab(np.clip((.92 - v[:, 1]) / 3.62, 0, 1), [0, .10, .30, .62, .85, 1], [.03, .06, .30, .56, .50, .22]); X = np.clip(1 - (edge / half) ** 2, 0, 1); d.shape_key_add(name="Rest"); k = d.shape_key_add(name="Boom"); v2 = v.copy(); v2[:, 2] -= .13 * X * half; k.data.foreach_set("co", v2.ravel())
    for fr in range(1, beats + 2): t = F_((fr - 1) / beats * 2 + .16); k.slider_min = -1; k.value = float(np.exp(-t * 4.2) * np.cos(t * 2 * np.pi * 4)); k.keyframe_insert("value", frame=fr)
    S.frame_start, S.frame_end = 1, beats; S.render.fps = 24; S.frame_set(1); return ar
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=8, sun=(44, 62), grass=90000, litter=22000, radius=15., lite=lite); g = np.random.default_rng(12); keep, back = build(lite); fringe(back, g); walk(S := bpy.context.scene)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z))
    if "film" in sys.argv:
        for fr in (1, 13, 25, 37): S.frame_set(fr); photo(out.replace(".png", "_%02d.png" % fr), (6.4, 6.4, 2.0), (.05, .35, 1.75), 38, size, spp, 6., (.8, 2., 2.2))
        sys.exit()
    S.frame_set(17); photo(out, (5.6, 8.0, 2.15), (.05, .35, 1.95), 40, size, spp, 6., (.8, 2., 2.2))
    if spp > 9: photo(out.replace(".png", "_top.png"), (3.6, -7.2, 6.6), (0, -.5, 2.6), 42, size, spp, 6., (0, -1., 3.6))
    if spp > 9: photo(out.replace(".png", "_head.png"), (2.7, 6.1, 2.0), (.05, 2.9, 1.85), 52, size, spp, 6., (.2, 3., 2.))
