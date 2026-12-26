"""
head2.py  -  Halfsong's face, sculpted on its own at about ten times the detail of the body
================================================================================
Built for beauty first and fear second: a long fine skull, high cheekbones, layered horns swept back, a wet
mouth held open on thin webs of skin, dark bare skin like a gorilla's face. Thousands of overlapping scales
are pressed into the surface one by one, tiny on the lips and broad on the cheeks.
Space: h forward from the back of the skull, s sideways, u up. Multiply by QH for the real size.
"""
import numpy as np; from scipy.spatial import cKDTree; from scipy.interpolate import CubicSpline
from sculpt_shared import melt, carve, Loft, lump, limb, bone, march, relax
A = np.array; JAW = np.radians(40); PIV = A([.030, 0, -.020]); cj, sj = np.cos(JAW), np.sin(JAW)
def toj(p): q = p - PIV; return np.stack([q[:, 0] * cj - q[:, 2] * sj, q[:, 1], q[:, 0] * sj + q[:, 2] * cj], 1) + PIV
def fromj(q): q = np.atleast_2d(A(q, float)) - PIV; return np.stack([q[:, 0] * cj + q[:, 2] * sj, q[:, 1], -q[:, 0] * sj + q[:, 2] * cj], 1) + PIV
UP = Loft([(-.110, 0, .000), (-.040, 0, .020), (.030, 0, .026), (.090, 0, .024), (.145, 0, .018), (.200, 0, .008), (.255, 0, .001), (.305, 0, -.005), (.336, 0, -.018), (.345, 0, -.032)], [(.048, .050, .050, 2), (.058, .044, .068, 2.1), (.058, .038, .072, 2.3), (.049, .036, .061, 2.4), (.042, .034, .049, 2.5), (.034, .029, .040, 2.5), (.031, .027, .037, 2.5), (.031, .029, .034, 2.3), (.020, .024, .021, 2.1), (.005, .009, .007, 2)], (0, 0, 1), 900)
LO = Loft([(-.030, 0, -.028), (.030, 0, -.034), (.090, 0, -.034), (.150, 0, -.031), (.205, 0, -.028), (.255, 0, -.026), (.292, 0, -.022), (.307, 0, -.016)], [(.022, .042, .058, 2.2), (.020, .046, .061, 2.4), (.014, .036, .053, 2.4), (.012, .029, .043, 2.4), (.011, .025, .036, 2.3), (.011, .024, .031, 2.2), (.010, .018, .021, 2), (.004, .006, .007, 2)], (0, 0, 1), 800)
TONG = Loft([(.020, 0, -.026), (.080, 0, -.014), (.140, 0, -.012), (.190, 0, -.006), (.225, .004, .012), (.246, .010, .034)], [(.012, .010, .030, 2), (.012, .009, .027, 2.2), (.010, .008, .021, 2.2), (.008, .006, .015, 2), (.005, .004, .009, 2), (.002, .002, .003, 2)], (0, 0, 1), 400)
def WF(p):
    """Shapes the muzzle: a third shorter than the lizard's, arched over the nose, dropping to a hooked tip."""
    p = np.array(p, float); one = p.ndim == 1; p = np.atleast_2d(p); x = np.maximum(p[:, 0] - .100, 0); p[:, 0] = np.minimum(p[:, 0], .100) + x * .74; t = x / .235; p[:, 2] += (.005 * np.sin(np.pi * np.clip(t, 0, 1)) - .002 * t ** 2.5) * np.clip((p[:, 2] + .10) / .08, 0, 1); return p[0] if one else p
def WI(p):
    """The same bend undone, so each point can be looked up in the straight sculpt."""
    p = np.array(p, float); x = np.maximum(p[:, 0] - .100, 0) / .74; t = x / .235; lift = .005 * np.sin(np.pi * np.clip(t, 0, 1)) - .002 * t ** 2.5; p[:, 0] = np.minimum(p[:, 0], .100) + x; z = p[:, 2].copy()
    for _ in range(4): z = p[:, 2] - lift * np.clip((z + .10) / .08, 0, 1)
    p[:, 2] = z; return p
EYE, RE = A([.116, .0500, .0300]), .0195; wid = lambda h, up=True: np.interp(h, [-.04, .03, .09, .145, .2, .255, .305, .333], [.066, .070, .060, .048, .042, .038, .032, .017]) if up else np.interp(h, [-.03, .03, .09, .15, .205, .255, .29], [.056, .061, .053, .043, .036, .031, .020])
def cavity(m):
    """The inside of the mouth: roof, floor and throat."""
    a = lump(m, (.165, 0, -.030), (1, 0, -.10), (.165, .040, .020)); a = np.maximum(a, np.abs(m[:, 1]) - (wid(m[:, 0]) - .0075)); q = toj(m); b = lump(q, (.150, 0, -.016), (1, 0, .02), (.142, .040, .016)); b = np.maximum(b, np.abs(q[:, 1]) - (wid(q[:, 0], False) - .0070)); return np.minimum(np.minimum(a, b), lump(m, (.020, 0, -.030), (1, 0, -.35), (.062, .030, .024)))
G = [([(.004, .058, .050), (-.066, .090, .086), (-.165, .122, .106), (-.285, .134, .150), (-.385, .112, .240)], .0275, 30), ([(-.014, .072, .016), (-.090, .118, .022), (-.195, .156, .022), (-.300, .166, .062)], .0215, 24), ([(-.018, .072, -.024), (-.080, .114, -.044), (-.165, .142, -.044), (-.240, .140, -.010)], .0165, 18),
     ([(.140, .044, .052), (.124, .054, .076), (.096, .060, .102)], .0078, 8), ([(.098, .060, .066), (.060, .076, .104), (.008, .088, .142)], .0120, 12), ([(.050, .068, .064), (-.006, .092, .102), (-.076, .108, .138)], .0140, 14), ([(.030, .078, -.006), (-.018, .108, -.002), (-.074, .124, .016)], .0090, 9)]      # path, thickness at the root, number of growth rings
def shape(p):
    m = p.copy(); m[:, 1] = np.abs(m[:, 1]); d = UP.dist(m); L = lambda pts, r, k: melt(d, limb(m, A(pts), r, .008), k)
    d = melt(d, lump(m, (.000, .050, .010), (.9, .1, -.55), (.070, .026, .040)), .018)                       # jaw muscle
    d = L([(.215, .036, .002), (.145, .053, .008), (.085, .064, .006), (.020, .074, -.004), (-.045, .070, -.020)], [.005, .008, .011, .012, .007], .010)       # the high cheekbone
    d = L([(.170, .030, .030), (.140, .043, .046), (.105, .056, .056), (.060, .064, .058), (.005, .062, .056)], [.005, .0095, .0125, .0110, .006], .008)       # brow, hooded over the eye
    d = L([(.125, .010, .058), (.190, .016, .046), (.250, .016, .036), (.300, .014, .022)], [.005, .0070, .0065, .005], .010)                                   # two ridges down the nose
    for i in range(9): d = melt(d, lump(m, (.115 + i * .021, 0, np.interp(.115 + i * .021, [.1, .2, .3], [.070, .047, .026])), (1, 0, .45), (.0145, .0085, .0070)), .003)   # a row of small plates between them
    d = L([(.050, .067, -.012), (.110, .057, -.014), (.170, .045, -.017), (.235, .038, -.022), (.290, .032, -.030), (.328, .015, -.043)], [.005, .0060, .0062, .0066, .0064, .005], .0045)   # upper lip
    d = melt(d, lump(m, (.312, .0215, .006), (1, -.45, -.55), (.021, .0110, .0115)), .006); d = carve(d, lump(m, (.318, .0290, .003), (.7, .5, -.5), (.0125, .0052, .0070)), .0025)   # nostril
    d = carve(d, lump(m, EYE + (0, .008, -.001), (1, 0, .12), (.0265, .020, .0165)), .004)
    for sg, h, r in ((1, .0130, .0046), (-1, .0125, .0040), (1, .0210, .0030), (-1, .0195, .0027), (-1, .0260, .0023)):                                         # eyelids, then the folds round them
        w = .0260 + .35 * (h - .013); P = [EYE + (w * c, .0095 - .0085 * c * c - .25 * (h - .0085), sg * h * (1 - abs(c) ** 2.2) + .0025 * c) for c in np.linspace(-1, 1, 7)]; d = melt(d, limb(m, P, [r * .5, r * .9, r, r, r, r * .9, r * .5], .003), .0022)
    d = melt(d, lump(m, (.045, .073, .014), (1, .05, .1), (.017, .006, .012)), .006); d = carve(d, lump(m, (.043, .082, .013), (.3, 0, 1), (.0100, .0080, .0060)), .003)               # ear
    d = melt(d, lump(m, (-.015, .046, .030), (1, .15, .05), (.085, .036, .040)), .016)                      # broad temples
    d = L([(.190, .030, .040), (.155, .047, .062), (.108, .064, .073), (.055, .070, .066), (-.010, .068, .060)], [.005, .0110, .0150, .0130, .007], .007)      # the brow juts out and shades the eye
    for P, r0, _ in G: P = A(P); n_ = 5; C_ = CubicSpline(np.linspace(0, 1, len(P)), P)(np.linspace(-.02, .36, n_)); d = melt(d, limb(m, C_, list(r0 * A([1.75, 1.45, 1.10, .84, .50])), .006), .016)   # skin climbs the root of every horn, so none looks stuck on
    q = toj(m); j = LO.dist(q); j = melt(j, limb(q, A([(.020, .055, -.030), (.090, .050, -.024), (.150, .038, -.021), (.205, .0305, -.019), (.255, .0245, -.018), (.288, .013, -.015)]), [.006, .0060, .0058, .0058, .0056, .005], .006), .0045); j = melt(j, lump(q, (.262, 0, -.040), (1, 0, .3), (.026, .012, .010)), .010); j = melt(j, limb(q, A([(-.020, .054, -.040), (.060, .050, -.050), (.130, .034, -.046)]), [.010, .008, .004], .01), .010); d = melt(d, j, .010); d = melt(d, limb(m, A([(.045, .012, -.105), (-.020, .016, -.085), (-.110, .012, -.050)]), [.022, .040, .050], .02), .030)            # throat, running from the chin back into the neck
    d = carve(d, cavity(m), .0030); c = A([.098, .0480, -.026]); c2 = fromj([.108, .0425, -.020])[0]
    for t in np.linspace(0, 1, 9): x = c * (1 - t) + c2 * t; d = melt(d, bone(m, x - (.050, -.010, 0), x - (.030 * np.sin(np.pi * t), 0, 0) + (.016 * (1 - np.sin(np.pi * t)), 0, 0), .0052, .0026), .010)   # the web of skin at the corner of the mouth
    q = toj(p); return melt(d, np.maximum(TONG.dist(q), -lump(q, (.150, 0, -.001), (1, 0, .03), (.10, .0016, .006))), .004)
def hornlet(P, r0, rings, tip=.0008, n=36, k=150, seed=0, spikes=0):
    """A horn that grew in layers: each ring overlaps the next, with long cracks and worn edges."""
    P = A(P, float); t = np.linspace(0, 1, k); c = CubicSpline(np.linspace(0, 1, len(P)), P)(t); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(T); u = A([.3, .2, .9]); N[0] = u - (u @ T[0]) * T[0]
    for i in range(1, k): N[i] = N[i - 1] - (N[i - 1] @ T[i]) * T[i]; N[i] /= np.linalg.norm(N[i])
    N[0] /= np.linalg.norm(N[0]); B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, n, endpoint=False)[None]; tt = t[:, None]; r = (r0 * (1 - tt) ** .80 + tip); saw = ((tt * rings) ** 1.0 + .16 * np.sin(2 * a + seed) + .07 * np.sin(5 * a + 2 * seed)) % 1; R = r * (1 + .24 * (saw ** 1.8 - .45) * (1 - tt ** 2) + .050 * np.abs(np.sin(6 * a + 1.5 * np.sin(tt * 9 + seed))) - .05 * (np.sin(11 * a + 7 * tt + seed) > .93))
    V = c[:, None] + (N[:, None] * np.cos(a)[..., None] + B[:, None] * np.sin(a)[..., None] * .88) * R[..., None]; i = np.arange(k * n).reshape(k, n); f = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); return V.reshape(-1, 3), f
def horns():
    out = []
    for s in (1, -1):
        for i, (P, r, n) in enumerate(G): out.append(hornlet(A(P) * (1, s, 1), r, n, seed=i + s))
        for i, (P, r, n) in enumerate([([(-.010, .058, -.048), (-.055, .078, -.066), (-.105, .086, -.062)], .0100, 9), ([(.060, .050, -.052), (.030, .060, -.076), (-.006, .062, -.092)], .0070, 7), ([(.235, .012, -.040), (.216, .017, -.062), (.186, .019, -.078)], .0062, 6), ([(.180, .022, -.044), (.158, .029, -.062), (.130, .031, -.072)], .0050, 5)]): out.append(hornlet(fromj(A(P) * (1, s, 1)), r, n, seed=9 + i))
    out.append(hornlet([(.292, 0, .004), (.276, 0, .032), (.244, 0, .054)], .0095, 7)); return [(WF(v), f) for v, f in out]
def teeth():
    out = []; rng = np.random.default_rng(4)
    def one(b, d, L, r, back): b, d = A(b, float), A(d, float); P = [b - d * .008, b + d * L * .35, b + d * L * .72 + back * L * .10, b + d * L + back * L * .30]; return hornlet(P, r, 1.0, .0004, 16, 26)
    for s in (1, -1):
        for i in range(16):
            h = .322 - .0158 * i + rng.normal(0, .0012); big = {2: .046, 3: .026, 7: .020}.get(i, rng.uniform(.0085, .0145)); w = wid(h) - .0075; u = np.interp(h, [.05, .11, .17, .235, .29, .325], [-.013, -.015, -.018, -.024, -.034, -.046]); out.append(one((h, s * w, u), (.02, s * .06, -1), big, .0026 + big * .135, A([-1, 0, 0.])))
            if i < 15: h = .284 - .0158 * i + rng.normal(0, .0012); big = {1: .040, 2: .018}.get(i, rng.uniform(.0075, .0125)); w = wid(h, False) - .0068; b = fromj([h, s * w, np.interp(h, [.05, .15, .25, .29], [-.024, -.020, -.017, -.014])])[0]; d = fromj([h + .02 * .1, s * (w + .06 * .02), 1.0])[0] - fromj([h, s * w, 0])[0]; out.append(one(b, d / np.linalg.norm(d), big, .0024 + big * .130, A([-.9, 0, -.2])))
    return [(WF(v), f) for v, f in out]
def build(neck, step=.0013):
    """neck(p) = distance to the neck, in this space, so the face flows into it."""
    v, f = march(lambda p: np.maximum(melt(shape(WI(p)), neck(p), .020), -.105 - p[:, 0]), A([-.20, -.145, -.265]), A([.31, .145, .16]), step, .7); fn = lambda p: melt(shape(WI(p)), neck(p), .020); e = .0012; N = np.stack([fn(v + np.eye(3)[k] * e) - fn(v - np.eye(3)[k] * e) for k in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; m = WI(v) * (1, 0, 1) + np.abs(v) * (0, 1, 0)
    flesh = np.clip(1 - (cavity(m) - .0002) / .0022, 0, 1); ed = np.linalg.norm((m - EYE) * (1, .6, 1.2), axis=1); lid = np.clip((ed - .0165) / .012, 0, 1)
    size = np.interp(m[:, 0], [-.10, -.02, .06, .14, .22, .33], [.0100, .0088, .0070, .0052, .0040, .0032]) * np.clip(.62 + ed / .08, .5, 1.05); rng = np.random.default_rng(2); o = rng.permutation(len(v)); keep = np.zeros(len(v), bool); cell = np.round(v / (size[:, None] * .5)).astype(int)
    pts, tree = [], None                                          # scatter one seed per scale: big gaps where scales are big
    idx = o[:90000]; alive = np.ones(len(idx), bool); P = v[idx]; Z = size[idx]; T = cKDTree(P)
    for q in range(len(idx)):
        if alive[q]: pts.append(idx[q]); alive[T.query_ball_point(P[q], Z[q])] = False
    seed = v[pts]; d2, i2 = cKDTree(seed * (1, 1, 1)).query(v, k=2, workers=2); s0 = size[A(pts)][i2[:, 0]]; gap = np.clip((d2[:, 1] - d2[:, 0]) / (s0 * .34), 0, 1); gap = gap * gap * (3 - 2 * gap); r = v - seed[i2[:, 0]]; tilt = np.clip(-r[:, 0] / s0, -.6, .6); keel = np.exp(-((r[:, 1] ** 2 + r[:, 2] ** 2) ** .5 / (s0 * .22)) ** 2)
    tg = np.clip(1 - (TONG.dist(toj(WI(v))) - .0004) / .0012, 0, 1); flesh = np.maximum(flesh, tg)
    skin = (1 - flesh) * (.20 + .80 * lid); disp = skin * s0 * (.19 * gap + .13 * tilt * gap + .035 * keel - .10); wr = np.sin(v[:, 0] * 520 + 6 * np.sin(v[:, 1] * 60)) * .00022 * flesh; v2 = v + N * (disp + wr)[:, None]
    n = np.sin(v @ A([31, 17, -23.]) + 2 * np.sin(v @ A([-13, 29, 11.]))); back = (np.clip((-.075 - m[:, 0]) / .06, 0, 1) * np.clip(1 - (np.hypot(m[:, 1], v[:, 2] * 1.0) - .062) / .02, 0, 1))[:, None]; dark = A([.034, .028, .031]) * (1 + .25 * n[:, None]); pale = A([.52, .49, .44]); base = dark * (1 - back) + pale * back; lipz = np.exp(-(cavity(m) / .011) ** 2); under = np.clip(np.clip((-N[:, 2] - .05) * 1.3, 0, 1) + .8 * lipz + .55 * np.exp(-((ed - .026) / .009) ** 2), 0, 1)[:, None] * (1 - back); base = base * (1 - .75 * under) + A([.25, .185, .150]) * .75 * under; base = base * (.45 + .55 * gap[:, None]) + (A([.16, .145, .135]) * (gap * np.clip(-tilt, 0, 1))[:, None]) * 1.1 * (1 - back)
    meat = A([.27, .060, .062]) * (.75 + .25 * np.sin(v[:, 0:1] * 260)); depth = np.clip((m[:, 0] - .0) / .14, .10, 1)[:, None]; col = base * (1 - flesh[:, None]) + meat * depth * flesh[:, None]; rim = np.exp(-((flesh - .5) / .22) ** 2)[:, None]; col = col * (1 - .45 * rim) + A([.10, .028, .030]) * .45 * rim; return v2, f, np.clip(col, .004, 1), flesh, len(pts)

def horn_colour(V, n, seed=0):
    """Dark where the horn grows out of the skin, ivory towards the tip, with stains in the grooves."""
    k = len(V) // n; t = np.repeat(np.linspace(0, 1, k), n); g = np.clip((t - .06) / .55, 0, 1) ** .7; c = A([.040, .032, .031])[None] * (1 - g[:, None]) + A([.50, .41, .28])[None] * g[:, None]; return c * (.80 + .20 * np.sin(t * 60 + seed)[:, None] * (1 - t[:, None]) + .06 * np.sin(np.arange(len(V)) * 2.4)[:, None])
