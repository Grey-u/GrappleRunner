"""
steelpan_beetle.py  -  Steelpan beetle: Hercules beetle + the lid of an oil drum. The dish on its back is 55 cm wide; with its horns it is 1.3 m long. Harmless. Sound.
Its wing cases have grown into a steel dish with eleven tuned bumps. Rain plays them: each drop rings one bump, and rings of water run out over the steel. A clearing full of them in a storm is a band.
From photos: a blue-grey Hercules beetle whose wing cases really look like beaten metal, with fine wrinkles, pits and dark streaks; the long upper horn with a brush of hair below and the lower horn with teeth; spurred legs with double claws.
From steel drums: the rolled rim, the two raised bands round the side, bright hammered steel, chipped paint and rust in the folds. The places of the bumps are invented, not taken from a real pan.
Metres. y = forwards, z = up, x = its right.   Run: python3 steelpan_beetle.py <picture or blend> <size> <samples> [main|side|face|pan|drop|fly|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, p)) for p in ("../Engine", "../GoliathSwallowtail", "../ThumbOwl", "../CloudKite")]; from outdoors import *; import cloud_kite as CKT; from thumb_owl import Nodes, grid, merge, un; from scipy.interpolate import PchipInterpolator
LOOP = 240; UP = A([0, 0, 1.]); DC = A([0, -.120, .245])                                       # DC = middle of the rim
# ---- the steel dish
PRO = A([(0, -.050), (.10, -.046), (.18, -.031), (.232, -.011), (.251, .000), (.255, .009), (.262, .0125), (.269, .0095), (.2725, .002), (.2700, -.006), (.2665, -.012), (.2670, -.028), (.2735, -.036), (.2670, -.044), (.2660, -.060), (.2720, -.068), (.2650, -.076), (.2560, -.098), (.2330, -.121), (.1950, -.133)]); _s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(PRO, axis=0), axis=1))]; PR, PZ = PchipInterpolator(_s, PRO[:, 0]), PchipInterpolator(_s, PRO[:, 1]); SRIM = _s[4]
NOTES = [(1, 24, .186, .038, .034), (1, 66, .184, .046, .036), (1, 110, .186, .052, .037), (1, 153, .190, .042, .036), (1, 52, .083, .031, .026), (1, 128, .088, .034, .027), (-1, 33, .182, .054, .038), (-1, 87, .184, .060, .039), (-1, 144, .188, .055, .038), (-1, 62, .084, .035, .028), (-1, 130, .086, .030, .026)]                     # side, angle from the front, distance, half width, half depth
def out_(r, ph): x, y = r * np.sin(ph), r * np.cos(ph); b = ss(.0, -.26, y); return x * (1 - .10 * b ** 2), y * (1 + .17 * b) - .012 * ss(.20, .27, y)
def npos(k): s, a, r, w, d = NOTES[k]; ph = np.radians(a); x, y = out_(A(r), ph); return A([s * float(x), float(y), float(PZ(r)) + .0065])
def dish(sg, ns=620, na=760):
    """One wing case = half a dish: bumps, grooves, hammer marks, rim, bands and the chipped paint on its side."""
    s = np.r_[np.linspace(.0015, SRIM, int(ns * .62)), np.linspace(SRIM, _s[-1], ns - int(ns * .62) + 1)[1:]]; ph = np.linspace(0, np.pi, na); S_, P_ = np.meshgrid(s, ph, indexing="ij"); r, z = PR(S_), PZ(S_); x, y = out_(r, P_); x = np.maximum(x, 0) + .0006; v = np.stack([sg * x, y, z], -1).reshape(-1, 3); f = grid(ns, na); N = vnorm(v, f); f, N = (f, N) if N[:ns * na // 3, 2].mean() > 0 else (f[:, ::-1], -N); S_, P_, r = S_.ravel(), P_.ravel(), r.ravel(); top = ss(SRIM - .002, SRIM - .016, S_); side = ss(SRIM + .030, SRIM + .036, S_); q = v + A([0, 0, 3. * (sg > 0)])
    n0, n1, n2, n3 = noise(q, 3.2, 2, 4), noise(q, 11, 3, 4), noise(q, 38, 4, 3), noise(q, 150, 5, 2); h = np.zeros(len(v)); gr = np.zeros(len(v)); inn = np.zeros(len(v)); tint = np.zeros(len(v))
    for k, (sd, a, rr, w, d) in enumerate(NOTES):
        if sd != sg: continue
        x0, y0 = (float(t) for t in out_(A(rr), np.radians(a))); e1 = unit(A([x0, y0])); dx, dy = np.abs(v[:, 0]) - x0, v[:, 1] - y0; u = (dx * e1[0] + dy * e1[1]) / d; t = (-dx * e1[1] + dy * e1[0]) / w; e = (np.abs(u) ** 2.3 + np.abs(t) ** 2.3) ** (1 / 2.3) + .035 * n1; h += .0075 * ss(1., .15, e) ** .9; gr = np.maximum(gr, np.exp(-((e - 1.04) / .050) ** 2)); inn = np.maximum(inn, ss(1.02, .96, e)); tint = np.maximum(tint, np.exp(-((e - .82) / .30) ** 2))
    g = np.random.default_rng(8 + sg); Q = np.c_[np.abs(v[:, 0]), v[:, 1]]; c = g.uniform((0, -.33), (.28, .28), (2600, 2)); d_, j = cKDTree(c).query(Q, 2); ham = np.clip(1 - (d_[:, 0] / .0056) ** 2, 0, 1) * (.5 + .5 * np.cos(j[:, 0] * 2.4)) * top; cen = ss(.0, .05, r)
    wr = np.exp(-(np.abs(noise(q * (1, 2.6, 1), 15, 12, 3)) / .045) ** 2) * ss(-.1, .4, n0) * (1 - .8 * inn); vein = np.exp(-(np.abs(noise(q * (3.2, .7, 1), 7, 13, 3)) / .030) ** 2) * ss(.1, .5, n1) * (1 - inn); pits = np.exp(-(cKDTree(g.uniform((0, -.33), (.28, .28), (900, 2))).query(Q)[0] / (.0011 + .0009 * (n1 > .2))) ** 2) * top; seam = ss(.0045, .0005, np.abs(v[:, 0])); dent = side * ss(.25, .7, noise(q, 8, 15, 2))
    v2 = v + N * (h * top + (-.0016 * gr - .00042 * ham * (1 - .6 * inn) + .00022 * wr - .0005 * vein - .0007 * pits) * top - .0022 * seam * top + .0008 * n1 * (1 - .6 * top) - .0035 * dent + .00018 * n2)[:, None]
    st = mixc((.245, .290, .345), (.500, .550, .600), np.clip(.5 + .42 * n0 + .22 * n1 + .10 * n3, 0, 1)); st = mixc(st, (.300, .235, .420), tint * .42 * top); st = mixc(st, (.150, .260, .470), np.exp(-((tint - .45) / .16) ** 2) * .55 * top); st = mixc(st, (.56, .58, .58), inn * ss(.2, .9, h / .0075) * .45); dark = np.clip(ss(.28, .62, noise(q * (2.4, .8, 1), 5, 16, 4)) * (1 - inn) * top + .85 * gr * top + vein * .8 + pits + seam, 0, 1); rust = np.clip(ss(.30, .70, noise(q, 9, 17, 4) + .30 * gr + .25 * (S_ > SRIM)) + .6 * np.exp(-((S_ - SRIM - .0005) / .004) ** 2) * ss(-.2, .4, n1), 0, 1) * (1 - .9 * inn)
    c = mixc(st, (.030, .024, .034), dark * .85); c = mixc(c, mixc((.050, .024, .013), (.115, .055, .026), np.clip(.5 + n2, 0, 1)), rust * .94); chip = ss(-.02, .05, noise(q, 13, 18, 4) + .45 * n0 + .22); paint = side * chip * ss(SRIM + .145, SRIM + .130, S_ + .01 * n1); band = np.exp(-(((PRO[12, 1] - v[:, 2]) / .006) ** 2)) + np.exp(-(((PRO[15, 1] - v[:, 2]) / .006) ** 2)); paint = paint * (1 - .85 * ss(.5, .9, band) * ss(-.3, .2, n1)); pc = mixc((.018, .150, .165), (.045, .235, .240), np.clip(.5 + .5 * n1 + .2 * n2, 0, 1)); edge = side * np.exp(-((noise(q, 13, 18, 4) + .45 * n0 + .215) / .05) ** 2); c = mixc(c, (.100, .046, .026), edge * .8); c = mixc(c, pc, paint); under = ss(_s[-1] - .035, _s[-1] - .010, S_); c = mixc(c, (.020, .016, .020), under)
    me = np.clip(1 - .75 * rust - paint - .5 * dark - under - edge, 0, 1); ro = np.clip(.27 + .10 * n1 + .05 * n2 + .30 * rust + .10 * dark + .05 * paint - .05 * inn, .10, .85); return v2 + DC, f, np.clip(c, 0, 1), dict(Me=me, Ro=ro), S_.reshape(ns, na)
# ---- body, horns and legs
HU = spline([(0, .252, .272), (0, .36, .350), (0, .52, .405), (0, .68, .395), (0, .80, .338), (0, .870, .262)], 60); HL = spline([(0, .365, .165), (0, .46, .172), (0, .565, .200), (0, .645, .262), (0, .680, .335)], 50)
LEG = {"front": [(.105, .215, .120), (.205, .300, .165), (.300, .395, .070), (.375, .520, .012)], "mid": [(.125, .045, .115), (.285, .075, .175), (.405, .060, .065), (.505, .045, .012)], "back": [(.115, -.070, .115), (.255, -.190, .170), (.360, -.330, .070), (.430, -.455, .012)]}
def clay_body():
    C = Clay(); P = lambda a, b, ra, rb, m=.03, sq=(1, 0, 0), k=1., cut=0: C.pill("b", a, b, ra, rb, m, sq, k, cut, mirror=0); B = lambda c, r, ax=(0, 1, 0), m=.03, side=(1, 0, 0), cut=0: C.ball("b", c, r, ax, side, m, cut, mirror=0)
    P((0, .10, .125), (0, -.290, .125), .052, .034, .04, k=3.0); B((0, .222, .190), (.128, .148, .090), m=.03); B((0, .252, .218), (.100, .092, .072), m=.05); B((0, .285, .165), (.070, .105, .060), m=.03)
    r = np.interp(np.linspace(0, 1, 60), [0, .18, .5, .85, 1], [.058, .040, .025, .0165, .0090])
    for i in range(59): P(HU[i], HU[i + 1], r[i], r[i + 1], float(np.interp(i, [0, 8, 16], [.030, .012, .0015])), (1, 0, 0), float(np.interp(i, [0, 14, 34], [1.25, 1.2, 1.])))
    P(HU[-1], HU[-1] + (.007, .010, -.008), .0070, .0035, .004); P(HU[-1], HU[-1] + (-.007, .010, -.008), .0070, .0035, .004)
    for s in (1, -1): P((s * .026, .345, .310), (s * .042, .392, .280), .015, .0035, .016)
    return C
def clay_head():
    C = Clay(); P = lambda a, b, ra, rb, m=.01, sq=(1, 0, 0), k=1., cut=0: C.pill("h", a, b, ra, rb, m, sq, k, cut, mirror=0); B = lambda c, r, ax=(0, 1, 0), m=.01, side=(1, 0, 0), cut=0: C.ball("h", c, r, ax, side, m, cut, mirror=0); B((0, .330, .155), (.058, .060, .040), m=.01); B((0, .375, .145), (.040, .044, .026), m=.02); r = np.interp(np.linspace(0, 1, 50), [0, .2, .6, .9, 1], [.034, .024, .0165, .0120, .0080])
    for i in range(49): P(HL[i], HL[i + 1], r[i], r[i + 1], float(np.interp(i, [0, 8], [.012, .0012])))
    P(HL[-1], HL[-1] + (.009, -.002, .012), .0080, .0035, .004); P(HL[-1], HL[-1] + (-.009, -.002, .012), .0080, .0035, .004)
    for i, h in ((20, .026), (32, .022), (41, .012)): t = unit(HL[i + 1] - HL[i - 1]); n = unit(A([0, -t[2], t[1]])); P(HL[i], HL[i] + n * (r[i] + h) - t * .006, r[i] * .62, .0035, .010)
    for s in (1, -1): B((s * .050, .342, .158), (.019, .012, .018), m=.008); P((s * .016, .405, .128), (s * .022, .428, .122), .010, .006, .006); P((s * .030, .395, .122), (s * .040, .412, .096), .0055, .0040, .004); P((s * .040, .412, .096), (s * .034, .424, .076), .0040, .0046, .003)
    return C
def clay_leg(pts, kind):
    """One right leg: thick thigh, shin with spurs, five beads for a foot, two hooks."""
    H, K, An, T = map(A, pts); C = Clay(); P = lambda a, b, ra, rb, m=.008, sq=(1, 0, 0), k=1.: C.pill("l", a, b, ra, rb, m, sq, k, mirror=0); B = lambda c, r, ax=(0, 1, 0), m=.006: C.ball("l", c, r, ax, unit(np.cross(ax, (.3, .2, 1.))), m, mirror=0); d1, d2, d3 = unit(K - H), unit(An - K), unit(T - An); P(H - d1 * .03, H + d1 * .02, .036, .030, .01); P(H, K, .0230, .0150, .01); B(H * .6 + K * .4, (.060, .0235, .0265), d1, .012); B(K, (.0165,) * 3, m=.005); P(K, An, .0110, .0145, .006); side = unit(np.cross(d2, UP))
    for t, sg in ((.42, 1), (.62, 1), (.80, 1), (.55, -1)): X = K + (An - K) * t; P(X, X + side * sg * .024 * (1 if kind == "front" else .7) + d2 * .012, .0085, .0016, .006)
    for sg in (1, -1): P(An, An + d2 * .026 + side * sg * .012 - UP * .004, .0062, .0014, .004)
    n = 5
    for k in range(n): a, b = An + (T - An) * (k / n), An + (T - An) * ((k + .86) / n); a, b = (q + UP * .010 * np.sin(np.pi * (k + .5) / n) for q in (a, b)); P(a, b, .0042, .0072 if k < 4 else .0062, .002)
    X = T + UP * .004
    for sg in (1, -1): q = np.linspace(0, 1, 7); Y = X + d3 * (.024 * np.sin(q * 1.7))[:, None] + side * sg * (.013 * np.sin(q * 2.2))[:, None] + UP * (.004 - .0155 * q ** 1.6)[:, None]; [P(Y[i], Y[i + 1], .0036 * (1 - .78 * q[i]), .0036 * (1 - .78 * q[i + 1]), .001) for i in range(6)]
    return C
def skin_of(C, step):
    q = A([k[3:9] for k in C.q]); b = A([k[0] for k in C.q])[:, None] == 1; B = np.where(b, q[:, :3], q[:, 3:]); v, f = C.skin(np.minimum(q[:, :3], B).min(0) - .20 * (step > .002) - .05, np.maximum(q[:, :3], B).max(0) + .20 * (step > .002) + .05, step); N = C.normal(v, step * .8); f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; return v, f, N
def lacquer(v, N, seed, grain=1.):
    """Black beetle lacquer: deep brown-black, fine grain, tiny pits, polished where it rubs."""
    n0, n1, n2, n3 = noise(v, 5, seed, 4), noise(v, 22, seed + 1, 3), noise(v, 210, seed + 2, 2), noise(v, 620, seed + 3, 1); leather = ss(.30, .0, np.abs(noise(v, 300, seed + 4, 2))); g = np.random.default_rng(seed); k = g.choice(len(v), 700); pit = np.exp(-(cKDTree(v[k]).query(v)[0] / .0011) ** 2); sc = np.exp(-(np.abs(noise(v * (1, .25, 1), 40, seed + 5, 2)) / .012) ** 2) * ss(.2, .6, n1); v2 = v + N * ((.00016 * n2 - .00022 * leather * ss(-.3, .4, n0)) * grain - .0004 * pit - .00018 * sc)[:, None]; c = mixc((.0035, .0032, .0045), (.018, .010, .010), np.clip(.45 + .5 * n0 + .3 * n1, 0, 1)); c = mixc(c, (.075, .050, .040), sc * .5); return v2, np.clip(c, 0, 1), np.clip(.15 + .07 * n1 + .14 * leather * ss(-.3, .4, n0) + .15 * sc, .1, .6)
def brush(lite):
    """The hair brush under the upper horn, and soft hair where the body parts meet."""
    g = np.random.default_rng(4); L = []; k = 5200 if not lite else 1500; i = g.uniform(8, 52, k); P = np.stack([np.interp(i, np.arange(60), HU[:, q]) for q in range(3)], 1); t = un(np.gradient(HU, axis=0))[np.round(i).astype(int)]; dn = un(np.stack([0 * t[:, 0], t[:, 2], -t[:, 1]], 1)); r = np.interp(i / 59, [0, .18, .5, .85, 1], [.060, .038, .0235, .0155, .008]); x = g.normal(0, .30, (k, 1)); N_ = un(dn + x * A([1, 0, 0])); L.append((P + N_ * (r * .93)[:, None], N_, dn + t * .35 + g.normal(0, .15, (k, 3)), g.uniform(.012, .026, k) * np.interp(i, [8, 20, 52], [.7, 1, .7])))
    k2 = 5200 if not lite else 1300; a = g.uniform(-.1, np.pi + .1, k2); L.append((np.c_[.185 * np.cos(a), np.full(k2, .088) + g.normal(0, .008, k2), .130 + .060 * np.sin(a)], np.c_[np.cos(a), 0 * a - .5, np.sin(a)], np.c_[.3 * np.cos(a), np.full(k2, -1.), .2 * np.sin(a)] + g.normal(0, .25, (k2, 3)), g.uniform(.014, .034, k2))); k3 = 3600 if not lite else 900; a = g.uniform(np.pi, 2 * np.pi, k3); y = g.uniform(-.30, .30, k3); L.append((np.c_[.150 * np.cos(a), y, .125 + .048 * np.sin(a)], np.c_[np.cos(a), 0 * a, np.sin(a)], np.c_[.4 * np.cos(a), np.full(k3, -.7), np.full(k3, -.6)] + g.normal(0, .25, (k3, 3)), g.uniform(.012, .030, k3)))
    P, N_, lay, ln = (np.concatenate([np.atleast_1d(q[j]) for q in L]) for j in range(4)); return P, un(N_), un(lay), ln, mixc((.055, .034, .020), (.235, .160, .085), g.random(len(P)) ** 1.3)
def small():
    """Eyes and feelers."""
    E, F_ = [], []
    for s in (1, -1):
        v, f, t, ph = ball_mesh((s * .0560, .356, .160), .0125, unit((s * .85, .45, .2)), 60, 0, .4); gx = np.cos(ph * 26) * np.cos(t * 42); E.append((v * (1, 1, 1) + 0, f, mixc((.050, .030, .016), (.150, .095, .045), np.clip(.5 + .5 * gx, 0, 1) * ss(1.2, .3, t)))); X = spline([(s * .036, .392, .140), (s * .062, .412, .146), (s * .088, .420, .138), (s * .104, .432, .124)], 50); q = np.linspace(0, 1, 50); v, f = tube(X, .0026 * (1 + .30 * np.sin(q * 50)), 10); F_.append((v, f, np.tile((.030, .018, .014), (len(v), 1))))
        for k in range(3): d = unit((s * .62, .55, -.35 + .32 * k)); t_ = np.linspace(0, 1, 16); v, f = tube(X[-1] + d * (.030 * t_)[:, None], .0052 * np.sin(np.pi * np.clip(t_ * .9 + .08, 0, 1)) ** .6 + .0006, 12, .45, up=UP); F_.append((v, f, np.tile((.085, .050, .030), (len(v), 1))))
    return merge(E), merge(F_)
def hindwing(n=150, m=60):
    """The soft wing that unfolds from under the steel when it flies: smoky skin with a few strong veins."""
    u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij"); L_ = .60; ch = .225 * np.sin(np.pi * np.clip(u * .93 + .05, 0, 1)) ** .62 * (1 - .18 * u); ly = .035 * np.sin(u * 2.6) - .07 * u ** 2; x = L_ * u; y = ly - ch * w; z = .010 * np.sin(u * 3) + .012 * np.sin(w * 9 + u * 3) * w * (1 - u) + .020 * u ** 2; P = np.stack([x, y, z], -1).reshape(-1, 3); uu, ww = u.ravel(), w.ravel(); V_ = np.zeros(len(uu))
    for a, b, k in ((.01, .02, .016), (.16, .10, .012), (.32, .30, .010), (.50, .62, .009), (.68, .95, .008)): V_ = np.maximum(V_, np.exp(-((ww - (a + (b - a) * uu ** 1.3 + .02 * np.sin(uu * 7 + a * 20))) / k) ** 2))
    n1 = noise(P, 14, 3, 4); c = mixc((.140, .100, .070), (.230, .190, .150), np.clip(.5 + .5 * n1, 0, 1)); c = mixc(c, (.030, .018, .014), V_); return P + A([0, 0, 1]) * (.0016 * V_)[:, None], grid(n, m), np.clip(c, 0, 1), np.clip(.30 + .10 * n1 + .65 * V_, 0, 1)
HING = lambda s: A([s * .085, .085, .262])
def metal(nm): m = mat(nm, attr="Col", coat=.35, spec=.5); T = m.node_tree; b = T.nodes["Principled BSDF"]; b.inputs["Coat Roughness"].default_value = .04; [(lambda q: (setattr(q, "attribute_name", a), T.links.new(q.outputs["Fac"], b.inputs[i])))(T.nodes.new("ShaderNodeAttribute")) for a, i in (("Me", "Metallic"), ("Ro", "Roughness"))]; return m
def rough(nm, **k): m = mat(nm, attr="Col", **k); q = m.node_tree.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; m.node_tree.links.new(q.outputs["Fac"], m.node_tree.nodes["Principled BSDF"].inputs["Roughness"]); return m
def meshes(S, lite):
    """Builds every part once. Name -> (object data, what bone carries it)."""
    o_ = {}; sm = metal("DrumSteel"); bm = rough("Lacquer", coat=.55, spec=.55); bm.node_tree.nodes["Principled BSDF"].inputs["Coat Roughness"].default_value = .05
    for s, n in ((1, ".R"), (-1, ".L")): v, f, c, x, _ = dish(s, *((620, 760) if not lite else (330, 400))); o_["Dish" + n] = (add("Dish" + n, v, f, sm, c, x), "case" + n)
    v, f, N = skin_of(clay_body(), .0026 if not lite else .0038); v, c, ro = lacquer(v, N, 20); hid = ss(.06, .02, v[:, 1]) * ss(.15, .19, v[:, 2]); c = mixc(c, (.050, .032, .024), hid); o_["Body"] = (add("Body", v, f, bm, c, dict(Ro=ro)), "body"); v, f, N = skin_of(clay_head(), .0014 if not lite else .0022); v, c, ro = lacquer(v, N, 30); o_["Head"] = (add("Head", v, f, bm, c, dict(Ro=ro)), "head")
    for k, p in LEG.items():
        v, f, N = skin_of(clay_leg(p, k), .00145 if not lite else .0022); v, c, ro = lacquer(v, N, 40, .7)
        for s, n in ((1, ".R"), (-1, ".L")): o_["Leg" + k + n] = (add("Leg" + k + n, v * (s, 1, 1), f if s > 0 else f[:, ::-1], bm, c, dict(Ro=ro)), k + n)
    (ev, ef, ec), (fv, ff, fc) = small(); o_["Eyes"] = (add("Eyes", ev, ef, mat("BeetleEye", rough=.08, attr="Col", coat=1.), ec), "head"); o_["Feelers"] = (add("Feelers", fv, ff, mat("Feeler", rough=.4, attr="Col"), fc), "head"); P, N_, lay, ln, hc = brush(lite); p = Pelt(); q0 = set(bpy.data.objects); p.grow(P, N_, lay, ln, hc, .00022 if not lite else .0004, lift=.9, curl=.12, droop=.1, k=5, clump=.35, rng=np.random.default_rng(2)); p.make(fur_mat(.4)); h = [o for o in bpy.data.objects if o not in q0][0]; h.name = "Brush"; o_["Brush"] = (h, "body")
    wv, wf, wc, wa = hindwing(); wm = through(mat("SoftWing", rough=.28, attr="Col", spec=.5, coat=.3, alpha="Al"), .45, (1.1, 1., .9))
    for s, n in ((1, ".R"), (-1, ".L")): o_["SoftWing" + n] = (add("SoftWing" + n, wv * (s, 1, 1) + A([s * .09, .05, .215]), wf if s > 0 else wf[:, ::-1], wm, wc, dict(Al=wa)), "soft" + n)
    return o_
def skeleton(S, nm):
    ar = bpy.data.armatures.new(nm); o = bpy.data.objects.new(nm, ar); S.collection.objects.link(o); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT"); E = {}
    def b(n, p, par=None): e = ar.edit_bones.new(n); e.head = A(p); e.tail = A(p) + A([0, .05, 0]); e.roll = 0; e.parent = E.get(par); E[n] = e
    b("root", (0, 0, 0)); b("body", (0, 0, .15), "root"); b("head", (0, .300, .160), "body")
    for s, n in ((1, ".R"), (-1, ".L")): b("case" + n, HING(s), "body"); b("soft" + n, (s * .09, .05, .215), "body"); [b(k + n, A(p[0]) * (s, 1, 1), "body") for k, p in LEG.items()]
    bpy.ops.object.mode_set(mode="OBJECT"); [setattr(p, "rotation_mode", "XYZ") for p in o.pose.bones]; return o
def beetle(S, O, nm, fly=False):
    """Puts one beetle together from the shared parts."""
    ob = skeleton(S, nm)
    for k, (o, b) in O.items():
        if "SoftWing" in k and not fly: continue
        q = bpy.data.objects.new(k, o.data); S.collection.objects.link(q)
        if q.type == "MESH": q.vertex_groups.new(name=b); q.vertex_groups[b].add(range(len(o.data.vertices)), 1., "REPLACE"); q.parent = ob; m = q.modifiers.new("Bones", "ARMATURE"); m.object = ob
        else: q.parent = ob; q.parent_type = "BONE"; q.parent_bone = b; bo = ob.data.bones[b]; q.matrix_parent_inverse = (bo.matrix_local @ Matrix.Translation((0, bo.length, 0))).inverted()
    return ob
# ---- who gets hit, and when: a short tune that repeats
g_ = np.random.default_rng(12); HITS = [(int(6 + 9.5 * i + g_.choice([0, 0, 3])), int(k)) for i, k in enumerate([7, 2, 9, 4, 8, 1, 6, 3, 10, 0, 7, 5, 2, 9, 8, 4, 6, 1, 3, 10, 7, 0, 5, 2])]
def play(ob):
    """Sitting in the rain: it dips at every beat, nods, and feels about."""
    P = ob.pose.bones; r_ = np.radians
    for f in range(1, LOOP + 2, 3):
        t = 2 * np.pi * (f - 1) / LOOP; dz = -.0035 * (1 - np.cos(t * 12)) / 2 - .004 * np.sin(t); pi_ = r_(1.1 * np.sin(t * 6) + 1.2 * np.sin(t)); ro = r_(1.4 * np.sin(t * 3 + 1)); P["body"].location = (0, 0, dz); P["body"].rotation_euler = (pi_, ro, r_(1.2 * np.sin(t * 2))); [P["body"].keyframe_insert(k, frame=f) for k in ("location", "rotation_euler")]; P["head"].rotation_euler = (r_(5 * np.sin(t * 6 + .5) + 4 * np.sin(t * 2)), 0, r_(5 * np.sin(t * 2 + 1))); P["head"].keyframe_insert("rotation_euler", frame=f)
        for s, n in ((1, ".R"), (-1, ".L")):
            for k, p in LEG.items(): H, T = A(p[0]) * (s, 1, 1), A(p[3]) * (s, 1, 1); up = dz + pi_ * H[1] - ro * H[0]; P[k + n].rotation_euler = (-pi_, -ro + s * up / (abs(T[0] - H[0]) + .05), -r_(1.2 * np.sin(t * 2))); P[k + n].keyframe_insert("rotation_euler", frame=f)
def hover(ob):
    """Flying: steel cases held open, soft wings beating, legs hanging."""
    P = ob.pose.bones; r_ = np.radians
    for f in range(1, LOOP + 2):
        t = 2 * np.pi * (f - 1) / LOOP
        for s, n in ((1, ".R"), (-1, ".L")): P["soft" + n].rotation_euler = (r_(14 * np.cos(np.pi * f / 2.5)), r_(-s * (14 + 46 * np.sin(np.pi * f / 2.5))), r_(-s * 8)); P["soft" + n].keyframe_insert("rotation_euler", frame=f)
        if f % 4 == 1:
            P["body"].location = (0, 0, .012 * np.sin(t * 8)); P["body"].keyframe_insert("location", frame=f); P["head"].rotation_euler = (r_(-8 + 3 * np.sin(t * 4)), 0, 0); P["head"].keyframe_insert("rotation_euler", frame=f)
            for s, n in ((1, ".R"), (-1, ".L")):
                P["case" + n].rotation_euler = (r_(24 + 1.5 * np.sin(t * 20)), r_(-s * 46), r_(-s * 38)); P["case" + n].keyframe_insert("rotation_euler", frame=f)
                for i, k in enumerate(LEG): P[k + n].rotation_euler = (r_((34, 8, -30)[i] + 4 * np.sin(t * 6 + i)), r_(s * (26 + 4 * np.sin(t * 4 + i))), r_(-s * (0, 14, 22)[i])); P[k + n].keyframe_insert("rotation_euler", frame=f)
# ---- rain
def points(S, nm, P, **at_):
    me = bpy.data.meshes.new(nm); me.vertices.add(len(P)); me.vertices.foreach_set("co", A(P).astype(np.float32).ravel()); o = bpy.data.objects.new(nm, me); S.collection.objects.link(o)
    for k, x in at_.items(): x = np.asarray(x, np.float32); vec = x.ndim == 2; me.attributes.new(k, "FLOAT_VECTOR" if vec else "FLOAT", "POINT").data.foreach_set("vector" if vec else "value", x.ravel())
    return o
def proto(nm, m, n=14): v, f = ball_mesh((0, 0, 0), 1., (1, 0, 0), n, 0, .4)[:2]; d = add(nm, v, f, m); [c.objects.unlink(d) for c in list(d.users_collection)]; return d
def tree(nm): T = bpy.data.node_groups.new(nm, "GeometryNodeTree"); [T.interface.new_socket("Geometry", in_out=q, socket_type="NodeSocketGeometry") for q in ("INPUT", "OUTPUT")]; return T, Nodes(T), T.nodes.new("NodeGroupInput"), T.nodes.new("NodeGroupOutput")
def flying(S, nm, P0, V0, born, life, size, d):
    """Drops that are thrown, curve down and are gone again. t counts round with the film, so it loops."""
    o = points(S, nm, P0, Born=born, Life=life, Size=size, Speed=V0); T, N, gi, go = tree(nm); L = T.links.new; t = N.m("MODULO", N.m("ADD", N.m("SUBTRACT", N.n("GeometryNodeInputSceneTime", out=1), N.at("Born", "FLOAT")), float(LOOP)), float(LOOP)); g9 = -9.8 / 900; V_ = N.at("Speed", "FLOAT_VECTOR"); p = N.v("ADD", N.v("ADD", N.n("GeometryNodeInputPosition"), N.sc(V_, t)), N.n("ShaderNodeCombineXYZ", 0., 0., N.m("MULTIPLY", N.m("MULTIPLY", t, t), g9 / 2))); vel = N.v("ADD", V_, N.n("ShaderNodeCombineXYZ", 0., 0., N.m("MULTIPLY", t, g9))); al = T.nodes.new("FunctionNodeAlignRotationToVector"); al.axis = "Z"; L(vel, al.inputs["Vector"]); sp = T.nodes.new("GeometryNodeSetPosition"); L(gi.outputs[0], sp.inputs[0]); L(p, sp.inputs["Position"]); oi = T.nodes.new("GeometryNodeObjectInfo"); oi.inputs[0].default_value = d; ip = T.nodes.new("GeometryNodeInstanceOnPoints"); L(sp.outputs[0], ip.inputs["Points"]); L(N.m("LESS_THAN", t, N.at("Life", "FLOAT")), ip.inputs["Selection"]); L([q for q in oi.outputs if q.name == "Geometry"][0], ip.inputs["Instance"]); L(al.outputs[0], ip.inputs["Rotation"]); z = N.at("Size", "FLOAT"); L(N.n("ShaderNodeCombineXYZ", z, z, N.m("MULTIPLY", z, 1.35)), ip.inputs["Scale"]); L(ip.outputs[0], go.inputs[0]); o.modifiers.new(nm, "NODES").node_group = T; return o
def shower(S, lite):
    """Steady rain, as thin streaks that fall round and round."""
    g = np.random.default_rng(7); n = 2600 if not lite else 1100; P = np.c_[g.uniform(-3.2, 3.2, n), g.uniform(-4.5, 3.2, n), g.uniform(0, 4, n)]; o = points(S, "Shower", P, Size=g.uniform(.6, 1.3, n)); T, N, gi, go = tree("Shower"); L = T.links.new; sx = T.nodes.new("ShaderNodeSeparateXYZ"); L(N.n("GeometryNodeInputPosition"), sx.inputs[0]); t = N.m("MULTIPLY", N.n("GeometryNodeInputSceneTime", out=1), 4. * 15 / LOOP); z = N.m("MODULO", N.m("ADD", N.m("SUBTRACT", sx.outputs[2], t), 400.), 4.); sp = T.nodes.new("GeometryNodeSetPosition"); L(gi.outputs[0], sp.inputs[0]); L(N.n("ShaderNodeCombineXYZ", N.m("ADD", sx.outputs[0], N.m("MULTIPLY", z, .05)), sx.outputs[1], z), sp.inputs["Position"]); oi = T.nodes.new("GeometryNodeObjectInfo"); oi.inputs[0].default_value = proto("Streak", mat("RainStreak", (.80, .86, .90), .1, trans=.6, glow=(.75, .85, .95, .10)), 8); ip = T.nodes.new("GeometryNodeInstanceOnPoints"); L(sp.outputs[0], ip.inputs["Points"]); L([q for q in oi.outputs if q.name == "Geometry"][0], ip.inputs["Instance"]); k = N.at("Size", "FLOAT"); L(N.n("ShaderNodeCombineXYZ", N.m("MULTIPLY", k, .0008), N.m("MULTIPLY", k, .0008), N.m("MULTIPLY", k, .055)), ip.inputs["Scale"]); ip.inputs["Rotation"].default_value = (0, .05, 0); L(ip.outputs[0], go.inputs[0]); o.modifiers.new("Shower", "NODES").node_group = T
def drops_on(S, ob, O, lite):
    """The drops that play the tune: a fat one falls, the bump shivers, a crown jumps up and rings run out."""
    g = np.random.default_rng(3); wm = mat("PanWater", (.92, .97, 1.), .02, trans=1., ior=1.20, spec=.6); d = proto("Splash", wm, 20); P0, V0, B, Lf, Z = [], [], [], [], []
    for f, k in HITS:
        p = npos(k) + DC; P0.append(p + UP * 1.9); V0.append((0, 0, -.16)); B.append(f - 10.4); Lf.append(10.4); Z.append(.0062)
        for i in range(44): a = g.uniform(0, 7); h = g.uniform(.25, 1.) ** 1.5; P0.append(p + A([np.cos(a), np.sin(a), .2]) * g.uniform(.006, .020)); V0.append((.0045 * np.cos(a) * g.uniform(.5, 1.5), .0045 * np.sin(a) * g.uniform(.5, 1.5), .040 * h)); B.append(f + g.uniform(0, 1.6)); Lf.append(2 * .040 * h / (9.8 / 900)); Z.append(.0014 + .0036 * g.random() ** 2)
    P0 = A(P0); t_b = A(B); o = flying(S, "TuneDrops", P0, V0, t_b, Lf, Z, d); o.parent = ob; tv, tf = tube(np.c_[np.cos(np.linspace(0, 2 * np.pi, 73)), np.sin(np.linspace(0, 2 * np.pi, 73)), np.zeros(73)], .055, 8); ring = add("RingWave", tv * (1, 1, .55), tf, wm); R = []
    for k in range(len(NOTES)):
        for j in range(2):
            q = bpy.data.objects.new("Wave%d_%d" % (k, j), ring.data); S.collection.objects.link(q); q.parent = ob; q.location = npos(k) + DC + UP * (.0004 - .0012 * j); q.scale = (0, 0, 0); q.keyframe_insert("scale", frame=1); hs = sorted([f for f, n in HITS if n == k] + [LOOP + 40])
            for f in hs[:-1]:
                f0 = f + 5 * j
                for a, s in ((-1, 0), (0, .004), (4, .013), (9, .023), (14, .031), (15, 0)): q.scale = (s, s, s * (1 - a / 18 if s else 0) * .8); q.keyframe_insert("scale", frame=f0 + a)
    bpy.data.objects.remove(ring); n = 520 if not lite else 200; i = []; 
    for s, nm in ((1, "Dish.R"), (-1, "Dish.L")):                                            # beads of water that stay on the steel
        me = O[nm][0].data; v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); N_ = np.empty(len(me.vertices) * 3, np.float32); me.vertex_normals.foreach_get("vector", N_); N_ = N_.reshape(-1, 3); w = (N_[:, 2] > .25) * np.linalg.norm(v[:, :2] - DC[:2], axis=1); i.append(v[g.choice(len(v), n, p=w / w.sum())])
    b = np.concatenate(i); sz = .0011 + .0042 * g.random(len(b)) ** 4; sv, sf = ball_mesh((0, 0, 0), 1., (1, 0, 0), 12, 0, .4)[:2]; R_ = np.tile(np.eye(3), (len(b), 1, 1)); be = scatter("Beads", sv * (1, 1, .55), sf, np.ones((len(sv), 3)), b, R_, sz, np.ones((len(b), 3)), wm); be.parent = ob
    u = np.linspace(0, 1, 90); a = np.linspace(0, 2 * np.pi, 180); U_, A_ = np.meshgrid(u, a, indexing="ij"); r = .088 * U_; X, Y = r * np.sin(A_), r * np.cos(A_) * 1.05 - .006; z = -.0452 + .00028 * np.sin(np.hypot(X + .02, Y - .02) * 430) * np.exp(-(np.hypot(X + .02, Y - .02) / .035) ** 2) + .00022 * np.sin(np.hypot(X - .035, Y + .025) * 520) * np.exp(-(np.hypot(X - .035, Y + .025) / .025) ** 2) - .0012 * ss(.080, .088, r); pv = np.stack([X, Y, z], -1).reshape(-1, 3) + DC; po = add("Pool", pv, grid(90, 180), wm); po.parent = ob
# ---- a clearing in the forest, in a downpour
def place_(S, lite):
    for o in list(S.objects):
        if o.name.startswith(("Sun",)): bpy.data.objects.remove(o)
    for o in S.objects: o.location.z -= .19
    g = np.random.default_rng(6)
    for n, r, c in (("Soil", .35, .6), ("DeadLeaf", .22, .7), ("Twig", .3, .7), ("Pebble", .18, .6)):                # wet things are darker and shinier
        m = bpy.data.materials.get(n)
        if not m: continue
        b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = r; b.inputs["Coat Weight"].default_value = .5; l = b.inputs["Base Color"].links; x = m.node_tree.nodes.new("ShaderNodeMixRGB"); x.blend_type = "MULTIPLY"; x.inputs[0].default_value = 1; x.inputs[2].default_value = (c, c, c, 1)
        if l: m.node_tree.links.new(l[0].from_socket, x.inputs[1]); m.node_tree.links.new(x.outputs[0], b.inputs["Base Color"])
    C = Clay(); C.ball("b", (0, 0, 0), (.95, .72, .26), melt=.1, mirror=0); C.ball("b", (.35, .15, -.02), (.55, .50, .24), melt=.15, mirror=0); v, f = C.skin((-1.4, -1.2, -.5), (1.4, 1.2, .5), .012 if not lite else .022); N = C.normal(v, .01); n1, n2, n3 = noise(v, 1.6, 5, 4), noise(v, 8, 6, 4), noise(v, 40, 7, 3); v = v + N * (.045 * n1 + .012 * n2 + .0025 * n3)[:, None]; flat = ss(.10, .22, v[:, 2]); v[:, 2] = v[:, 2] * (1 - flat) + (.20 + .010 * n1 + .003 * n2) * flat; mo = ss(.0, .4, n1 + .5 * n2 + .1); c = mixc((.040, .042, .042), (.120, .118, .110), np.clip(.5 + .5 * n2 + .3 * n3, 0, 1)); c = mixc(c, (.030, .060, .014), mo * .9); rk = add("WetRock", v, f, mat("WetRock", rough=.25, attr="Col", coat=.5), c); rk.location = (0, .02, -.20); k = 26000 if not lite else 5000; w = mo * (N[:, 2] > .1); i = g.choice(len(v), k, p=w / w.sum()); p = Pelt(); q0 = set(S.objects); p.grow(v[i] + (0, .02, -.20), N[i], g.normal(0, 1, (k, 3)), g.uniform(.008, .026, k), mixc((.040, .085, .012), (.15, .22, .045), g.random(k)), .0009, lift=1.2, curl=.3, droop=.3, k=4, clump=.5, rng=g); p.make(mat("RockMoss", rough=.5, attr="Col"))
    lm = through(mat("WetLeaf", rough=.30, attr="Col", coat=.2), .35, (1.3, 1.6, .5)); L = []
    for q in range(46):                                                                    # broad-leaved plants round the clearing
        a = g.uniform(0, 2 * np.pi); r = g.uniform(1.5, 3.6); base = A([r * np.cos(a), r * np.sin(a) - .3, -.22])
        if base[1] > .2 and abs(base[0]) < 1.9 and r < 3.2: continue
        for j in range(int(g.integers(5, 10))):
            b = g.uniform(0, 7); h = g.uniform(.25, .95); d = A([np.cos(b), np.sin(b), 0]); ln = g.uniform(.28, .62); X = spline([tuple(base), tuple(base + d * .08 + UP * h * .7), tuple(base + d * .22 + UP * h)], 14); v, f = tube(X, np.linspace(.008, .004, 14), 6); L.append((v, f, np.tile((.06, .11, .025), (len(v), 1)))); v, f, (u, w) = leaf(X[-1], unit(d - UP * g.uniform(.15, .8)), UP + d * .4, ln, ln * .24, .35, (.8, .7), .04, 26, 13, int(g.integers(99)), -.25); cc = mixc((.018, .060, .014), (.060, .150, .028), np.clip(.5 + .4 * np.cos(u * 46 + np.abs(w) * 9) - .25 * np.exp(-(w / .06) ** 2), 0, 1)) * g.uniform(.7, 1.25); L.append((v, f, cc))
    add("WetPlants", *merge(L)[:2], lm, merge(L)[2]); d = proto("LandSplash", CKT.water_mat("Rain")); P0, V0, B, Lf, Z = [], [], [], [], []
    for q in range(260 if not lite else 90):
        x, y = g.uniform(-2.2, 2.2), g.uniform(-2.4, 1.9); 
        if np.hypot(x / .55, (y - .05) / .75) < 1: continue
        f0 = g.uniform(0, LOOP); z = .0 if np.hypot(x / .9, y / .7) < 1 else -.18
        for j in range(5): a = g.uniform(0, 7); h = g.uniform(.3, 1); P0.append((x, y, z)); V0.append((.006 * np.cos(a), .006 * np.sin(a), .030 * h)); B.append(f0); Lf.append(.060 * h / (9.8 / 900)); Z.append(g.uniform(.0010, .0026))
    flying(S, "LandSplashes", P0, V0, B, Lf, Z, d)
MIST = (.150, .205, .215)
def mist(S):
    """Rain haze: everything fades into one pale grey-green with distance, and so does the sky behind it."""
    W = S.world.node_tree; W.nodes.clear(); N = Nodes(W); ou, bg, tc = (W.nodes.new(k) for k in ("ShaderNodeOutputWorld", "ShaderNodeBackground", "ShaderNodeTexCoord")); sx = W.nodes.new("ShaderNodeSeparateXYZ"); W.links.new(tc.outputs["Generated"], sx.inputs[0]); up = N.n("ShaderNodeMapRange", sx.outputs[2], .0, .75, 0., 1.); mx = W.nodes.new("ShaderNodeMixRGB"); W.links.new(up, mx.inputs[0]); mx.inputs[1].default_value = (*MIST, 1); mx.inputs[2].default_value = (.60, .70, .78, 1); W.links.new(mx.outputs[0], bg.inputs[0]); W.links.new(bg.outputs[0], ou.inputs[0])
    for o in S.objects:
        for m in (o.data.materials if o.type in ("MESH", "CURVES") else []):
            if not m or m.name.split(".")[0] not in ("FarLeaf", "Bark", "Blade", "Soil", "DeadLeaf", "Twig", "WetLeaf", "Under") or m.get("mist"): continue
            m["mist"] = 1; T = m.node_tree; N = Nodes(T); ou = T.nodes["Material Output"]; src = ou.inputs[0].links[0].from_socket; d = N.n("ShaderNodeCameraData", out=2); f = N.m("SUBTRACT", 1., N.m("EXPONENT", N.m("MULTIPLY", N.m("MAXIMUM", N.m("SUBTRACT", d, 2.2), 0.), -.105))); e = T.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (*MIST, 1); x = T.nodes.new("ShaderNodeMixShader"); T.links.new(f, x.inputs[0]); T.links.new(src, x.inputs[1]); T.links.new(e.outputs[0], x.inputs[2]); T.links.new(x.outputs[0], ou.inputs[0])
BAND = [((-1.25, -1.10), .78, 2.2), ((1.20, -1.35), 1.10, -2.5), ((-.15, -2.15), .58, .4), ((-1.55, .25), .66, -1.5)]
def scene(S, lite):
    place_(S, lite); O = meshes(S, lite); q0 = set(S.objects); ob = beetle(S, O, "SteelpanBeetle"); play(ob); drops_on(S, ob, O, lite); mine = [o for o in S.objects if o not in q0]; col = bpy.data.collections.new("OneBeetle"); S.collection.children.link(col)
    for o in mine: S.collection.objects.unlink(o); col.objects.link(o)
    for (x, y), k, r in BAND: e = bpy.data.objects.new("Bandmate", None); e.instance_type = "COLLECTION"; e.instance_collection = col; S.collection.objects.link(e); e.location = (x, y, float(ground_z(A([x]), A([y]), .5)[0]) - .19); e.rotation_euler = (0, 0, r); e.scale = (k,) * 3
    fl = beetle(S, O, "FlyingBeetle", True); hover(fl); fl.location = (-1.15, -1.5, .98); fl.rotation_euler = (np.radians(20), np.radians(6), np.radians(-52)); [bpy.data.objects.remove(o) for o, _ in O.values()]; shower(S, lite); mist(S)
    for nm, at, en, sz, c, to in (("SkyHole", (-.6, -1.6, 4.2), 210., 2.8, (.82, .91, 1.), (0, 0, .2)), ("LeftGlow", (-3.6, 1.6, 1.6), 46., 1.6, (.72, .90, 1.), (0, 0, .25)), ("WarmGap", (3.2, -3.0, 1.9), 70., 1.3, (1., .90, .72), (0, 0, .2))): l = bpy.data.lights.new(nm, "AREA"); l.energy = en; l.shape = "DISK"; l.size = sz; l.color = c; o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler()
    return ob, fl
VIEW = dict(main=(126, (1.6, 1.9, 1.02), (-.15, -.25, .36), 34, 8.), side=(126, (1.62, .62, .98), (.0, .215, .18), 42, 7.), face=(126, (.74, 1.08, .36), (.0, .42, .235), 50, 9.), pan=(126, (.50, -.62, .86), (.0, -.10, .225), 48, 9.), drop=(126, (.425, -.505, .442), (.174, -.185, .242), 60, 9.), fly=(22, (.35, -2.35, 1.78), (-.93, -1.36, .99), 41, 5.))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "side", "face", "pan", "drop", "fly", "film") if q in sys.argv] or ["main", "side", "pan", "drop", "fly"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=8, sun=(38, 200), strength=.55, litter=9000, grass=20000, amp=.5, lite=lite); S = bpy.context.scene; size = (int(1300 * z), int(1000 * z)); ob, fl = scene(S, lite); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.render.use_persistent_data = False; S.cycles.max_bounces = 7; S.cycles.transparent_max_bounces = 14; S.view_settings.exposure = .55
    if lite: f, at, to, ln, fs = VIEW["main"]; S.frame_set(f); photo("", at, to, ln, (1430, 1100), 32, fs, take=False); ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    for k, (f, at, to, ln, fs) in VIEW.items():
        S.render.use_motion_blur = k == "fly"; S.render.motion_blur_shutter = .45
        if k in only: S.frame_set(f); photo(out if k == "main" else out.replace(".png", "_%s.png" % k), at, to, ln, size, spp, fs, (0, .1, .25) if k == "main" else None)
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (1.6, 1.9, 1.05), (-.15, -.25, .3), 36, size, spp, 8.)) for fr in range(1, 241, 30)]
