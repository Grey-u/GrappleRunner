"""
head4.py  -  Halfsong's face, the angular one
================================================================================
Grey's brief: a sharp, angular dragon snout like a traditional Chinese dragon's, not a rounded one. A heavy brow, a hard
step down to a flat straight bridge, a boxed nose with raised flared nostrils, a hard-edged lip and an open jaw with big
curved fangs. The muzzle is cut from flat planes so its edges stay crisp. Space: h forward, s sideways, u up.
"""
import numpy as np; from scipy.spatial import cKDTree; from scipy.interpolate import CubicSpline
from sculpt_shared import melt, carve, Loft, lump, limb, bone, march, relax
A = np.array; JAW = np.radians(17); PIV = A([.030, 0, -.020]); cj, sj = np.cos(JAW), np.sin(JAW)
def toj(p): q = p - PIV; return np.stack([q[:, 0] * cj - q[:, 2] * sj, q[:, 1], q[:, 0] * sj + q[:, 2] * cj], 1) + PIV
def fromj(q): q = np.atleast_2d(A(q, float)) - PIV; return np.stack([q[:, 0] * cj + q[:, 2] * sj, q[:, 1], -q[:, 0] * sj + q[:, 2] * cj], 1) + PIV
def smax(a, b, k): return -melt(-a, -b, k)                    # keep only what is inside both shapes, with a small bevel along the edge
def poly(p, P):
    """Distance to a flat outline drawn in the side view."""
    P = A(P, float); x = p[:, [0, 2]]; best = np.full(len(x), 9.); ins = np.zeros(len(x), bool)
    for a, b in zip(P, np.roll(P, -1, 0)):
        e = b - a; w = x - a; t = np.clip((w @ e) / (e @ e), 0, 1); best = np.minimum(best, np.hypot(*(w - t[:, None] * e).T)); c = (a[1] > x[:, 1]) != (b[1] > x[:, 1]); ins ^= c & (x[:, 0] < a[0] + (x[:, 1] - a[1]) / (b[1] - a[1] + 1e-12) * e[0])
    return np.where(ins, -best, best)
TOPLINE = [(.050, .070), (.112, .068), (.146, .043), (.214, .027), (.232, .032), (.249, .045), (.270, .044), (.289, .027)]
LIPLINE = [(.293, .006), (.284, -.012), (.266, -.025), (.240, -.012), (.206, -.010), (.182, -.023), (.150, -.012), (.100, -.008), (.050, -.018)]
MUZ, CHIN = TOPLINE + LIPLINE, [(-.010, -.020), (.090, -.020), (.150, -.023), (.200, -.026), (.236, -.017), (.262, -.018), (.270, -.036), (.254, -.054), (.214, -.047), (.170, -.054), (.100, -.066), (.030, -.082), (-.030, -.070)]
wid = lambda h, up=True: np.interp(h, [.05, .10, .15, .182, .206, .240, .266, .284, .293], [.066, .060, .049, .047, .041, .041, .039, .029, .020]) if up else np.interp(h, [-.02, .03, .09, .15, .20, .236, .262, .270], [.058, .058, .051, .043, .038, .038, .029, .018])
lip = lambda h: np.interp(h, [k[0] for k in LIPLINE[::-1]], [k[1] for k in LIPLINE[::-1]]); jawlip = lambda h: np.interp(h, [-.01, .09, .15, .2, .236, .262], [-.020, -.020, -.023, -.026, -.017, -.018])
SKULL = Loft([(-.110, 0, .000), (-.040, 0, .018), (.030, 0, .022), (.080, 0, .024), (.115, 0, .020)], [(.046, .050, .050, 2), (.054, .044, .066, 2.2), (.054, .040, .070, 2.5), (.046, .034, .060, 2.6), (.030, .028, .048, 2.6)], (0, 0, 1), 700)
class UP:
    """Skull and upper jaw. The muzzle is its side outline cut by two slanting flat sides, so the bridge is a flat top with hard edges."""
    def dist(p):
        m = p.copy(); m[:, 1] = np.abs(m[:, 1]); h_ = m[:, 0]; tl = np.interp(h_, [k[0] for k in TOPLINE], [k[1] for k in TOPLINE]); top = np.interp(h_, [.05, .112, .146, .214, .236, .262, .289], [.044, .034, .0205, .0150, .0235, .0260, .0150]); v = np.clip((m[:, 2] + .012) / (tl + .012), 0, 1.2); side_ = (m[:, 1] - (wid(h_) * (1 - v) + top * v)) * .88; return melt(SKULL.dist(m), smax(poly(m, MUZ), side_, .0042), .012)
class LO:
    def dist(q):
        m = q.copy(); m[:, 1] = np.abs(m[:, 1]); v = np.clip((-.018 - m[:, 2]) / .034, 0, 1.3); side_ = (m[:, 1] - wid(m[:, 0], False) * (1 - .34 * v)) * .92; return smax(poly(m, CHIN), side_, .0050)
UP.dist, LO.dist = staticmethod(UP.dist), staticmethod(LO.dist)
TONG = Loft([(.015, 0, -.030), (.070, 0, -.020), (.120, 0, -.017), (.165, 0, -.012), (.196, .003, -.002), (.214, .006, .014)], [(.012, .010, .030, 2), (.012, .009, .027, 2.2), (.010, .008, .021, 2.2), (.008, .006, .015, 2), (.005, .004, .009, 2), (.002, .002, .003, 2)], (0, 0, 1), 400)
WF = lambda p: np.array(p, float)
WI = lambda p: np.array(p, float)
EYE, RE = A([.108, .0520, .0350]), .0170
def cavity(m):
    """The inside of the mouth: roof, floor and throat."""
    a = lump(m, (.150, 0, -.016), (1, 0, -.02), (.128, .040, .017)); a = np.maximum(a, np.abs(m[:, 1]) - (wid(m[:, 0]) - .0085)); q = toj(m); b = lump(q, (.135, 0, -.014), (1, 0, .02), (.122, .040, .020)); b = np.maximum(b, np.abs(q[:, 1]) - (wid(q[:, 0], False) - .0075)); return np.minimum(np.minimum(a, b), lump(m, (.020, 0, -.030), (1, 0, -.35), (.062, .030, .024)))
G = [([(.040, .046, .068), (.010, .066, .122), (-.055, .094, .176), (-.150, .112, .204), (-.245, .104, .214)], .0250, 34)]      # one big horn a side: path, thickness at the root, growth rings
def shape(p):
    m = p.copy(); m[:, 1] = np.abs(m[:, 1]); d = UP.dist(m); L = lambda pts, r, k: melt(d, limb(m, A(pts), r, .008), k)
    d = melt(d, lump(m, (.000, .050, .010), (.9, .1, -.55), (.070, .026, .040)), .018)                       # jaw muscle
    d = L([(.176, .045, .000), (.140, .054, .010), (.092, .066, .012), (.030, .075, .000), (-.045, .070, -.020)], [.003, .0070, .0110, .0120, .007], .005)       # a sharp cheekbone
    d = L([(.158, .018, .046), (.138, .036, .062), (.104, .056, .070), (.055, .066, .070), (.000, .064, .060)], [.0045, .0110, .0135, .0120, .006], .005)      # the brow: a hard angry ledge over the eye
    d = L([(.148, .010, .048), (.180, .0135, .0365), (.212, .0145, .029)], [.0035, .0042, .0035], .003)                                                        # two thin edges down the flat bridge
    for (a_, b_, r_) in (((.172, .020, .036), (.158, .046, .010), .0040), ((.190, .018, .031), (.180, .043, .006), .0038), ((.207, .017, .028), (.202, .040, .004), .0034)): d = L([a_, tuple((A(a_) + A(b_)) / 2 + A([.004, .006, .003])), b_], [r_ * .6, r_, r_ * .5], .0035)   # the skin of the snout wrinkles up in a snarl
    d = L([(.060, .066, -.010), (.105, .058, -.006), (.150, .049, -.010), (.182, .047, -.020), (.206, .041, -.008), (.240, .041, -.010), (.266, .037, -.022), (.286, .020, -.012)], [.004, .0046, .0046, .0050, .0040, .0042, .0046, .003], .0028)   # hard rim of the upper lip
    d = L([(.232, .034, .006), (.236, .0400, .026), (.252, .0400, .0415), (.272, .0320, .0420), (.288, .0200, .026)], [.0045, .0075, .0085, .0080, .0050], .0035)    # the raised, flared rim of the nostril
    d = carve(d, limb(m, A([(.250, .0470, .010), (.262, .0440, .020), (.276, .0330, .0215)]), [.0045, .0098, .0060], .003), .0016); d = carve(d, lump(m, (.292, 0, .020), (0, 0, 1), (.026, .0030, .0040), (1, 0, 0)), .002)    # nostril, and the groove between the two
    d = carve(d, lump(m, EYE + (0, .008, -.001), (1, 0, .20), (.0245, .020, .0135)), .003)
    for sg, h, r in ((1, .0100, .0040), (-1, .0112, .0036), (1, .0160, .0028), (-1, .0156, .0026), (-1, .0212, .0022)):                                         # narrow slanted eyelids, then the folds round them
        w = .0215 + .35 * (h - .010); P = [EYE + (w * c, .0080 - .0080 * c * c - .25 * (h - .0070), sg * h * (1 - abs(c) ** 2.2) + (-.0045) * c) for c in np.linspace(-1, 1, 7)]; d = melt(d, limb(m, P, [r * .5, r * .9, r, r, r, r * .9, r * .5], .003), .0020)
    d = melt(d, lump(m, (.045, .073, .014), (1, .05, .1), (.017, .006, .012)), .006); d = carve(d, lump(m, (.043, .082, .013), (.3, 0, 1), (.0100, .0080, .0060)), .003)               # ear
    d = melt(d, lump(m, (-.015, .046, .030), (1, .15, .05), (.085, .036, .040)), .016)                      # broad temples
    for P, r0, _ in G: P = A(P); n_ = 5; C_ = CubicSpline(np.linspace(0, 1, len(P)), P)(np.linspace(-.02, .36, n_)); d = melt(d, limb(m, C_, list(r0 * A([1.75, 1.45, 1.10, .84, .50])), .006), .016)   # skin climbs the root of every horn, so none looks stuck on
    q = toj(m); j = LO.dist(q); j = melt(j, limb(q, A([(.020, .056, -.020), (.090, .050, -.020), (.150, .042, -.023), (.200, .037, -.026), (.236, .037, -.018), (.262, .026, -.018)]), [.005, .0050, .0046, .0046, .0050, .004], .005), .003); j = melt(j, limb(q, A([(-.020, .055, -.050), (.050, .052, -.068), (.120, .040, -.058), (.180, .030, -.050)]), [.010, .0085, .0060, .003], .008), .005); d = melt(d, j, .008); d = melt(d, limb(m, A([(.030, .012, -.098), (-.030, .016, -.080), (-.110, .012, -.050)]), [.022, .040, .050], .02), .026)            # hard jaw line, and the throat running back into the neck
    d = carve(d, cavity(m), .0030); c = A([.074, .0560, -.018]); c2 = fromj([.080, .0500, -.022])[0]
    for t in np.linspace(0, 1, 9): x = c * (1 - t) + c2 * t; d = melt(d, bone(m, x - (.050, -.010, 0), x - (.030 * np.sin(np.pi * t), 0, 0) + (.016 * (1 - np.sin(np.pi * t)), 0, 0), .0052, .0026), .010)   # the web of skin at the corner of the mouth
    q = toj(p); return melt(d, np.maximum(TONG.dist(q), -lump(q, (.150, 0, -.001), (1, 0, .03), (.10, .0016, .006))), .004)
def hornlet(P, r0, rings, tip=.0008, n=36, k=150, seed=0, spikes=0):
    """A horn that grew in layers: each ring overlaps the next, with long cracks and worn edges."""
    P = A(P, float); t = np.linspace(0, 1, k); c = CubicSpline(np.linspace(0, 1, len(P)), P)(t); T = np.gradient(c, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(T); u = A([.3, .2, .9]); N[0] = u - (u @ T[0]) * T[0]
    for i in range(1, k): N[i] = N[i - 1] - (N[i - 1] @ T[i]) * T[i]; N[i] /= np.linalg.norm(N[i])
    N[0] /= np.linalg.norm(N[0]); B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, n, endpoint=False)[None]; tt = t[:, None]; r = (r0 * (1 - tt) ** .80 + tip); saw = ((tt * rings) ** 1.0 + .16 * np.sin(2 * a + seed) + .07 * np.sin(5 * a + 2 * seed)) % 1; R = r * (1 + .24 * (saw ** 1.8 - .45) * (1 - tt ** 2) + .050 * np.abs(np.sin(6 * a + 1.5 * np.sin(tt * 9 + seed))) - .05 * (np.sin(11 * a + 7 * tt + seed) > .93))
    V = c[:, None] + (N[:, None] * np.cos(a)[..., None] + B[:, None] * np.sin(a)[..., None] * .88) * R[..., None]; i = np.arange(k * n).reshape(k, n); f = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); return V.reshape(-1, 3), f
def horns():
    """Each horn sweeps back, then splits into two long prongs, like a tuning fork."""
    out = []
    for s in (1, -1):
        m = lambda P: A(P) * (1, s, 1); out.append(hornlet(m(G[0][0]), .0250, 30, .0105, 40, 170, s, 0))
        out.append(hornlet(m([(-.222, .106, .212), (-.300, .086, .222), (-.400, .080, .262), (-.490, .100, .345)]), .0135, 26, .0012, 30, 120, 2 + s)); out.append(hornlet(m([(-.222, .108, .212), (-.295, .132, .206), (-.390, .152, .222), (-.480, .150, .276)]), .0125, 24, .0012, 30, 120, 4 + s))
        out.append(hornlet(m([(-.030, .080, .156), (-.024, .082, .200), (-.052, .088, .244)]), .0100, 9, .0010, 24, 60, 6 + s))
    return [(WF(v), f) for v, f in out]
def leaf(b, d, up, L, W, curl=.18, n=26, m=11):
    """One big overlapping plate: broad at the root, pointed at the tip, ridged down the middle, lifting off the skin."""
    b, d, up = (A(q, float) for q in (b, d, up)); d /= np.linalg.norm(d); sd = np.cross(up, d); sd /= np.linalg.norm(sd); up = np.cross(d, sd); s = np.linspace(0, 1, n)[:, None]; k = np.linspace(-1, 1, m)[None]; w = W * (np.clip(1 - s, 0, 1) ** .62) * (.72 + .55 * np.sin(np.pi * np.clip(s * 1.15, 0, 1))); h = curl * L * s ** 1.8 + W * (.42 * (1 - np.abs(k) ** 1.3) - .10 * np.cos(k * 9 + s * 3) * (1 - np.abs(k))) * (1 - .55 * s); P = b + d * (L * (s - .12))[..., None] + sd * (w * k)[..., None]; T = P + up * h[..., None]; B = P + up * (h - .10 * W * (1 - k ** 2) - .03 * W)[..., None]; N = n * m; i = np.arange(N).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); r = np.r_[i[0], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]]; q = np.roll(r, -1); return np.r_[T.reshape(-1, 3), B.reshape(-1, 3)], np.r_[f, f[:, ::-1] + N, np.stack([q, r, r + N, q + N], 1)], np.r_[np.repeat(s, m, 1).ravel(), np.repeat(s, m, 1).ravel()]
def plates():
    """Rows of plates that grow longer towards the back, so the whole face seems to sweep backwards."""
    out = []; rg = np.random.default_rng(8)
    def on(p):
        p = np.atleast_2d(A(p, float)).copy()
        for _ in range(12): e = .001; d = shape(p); g = np.stack([shape(p + np.eye(3)[k] * e) - d for k in range(3)], 1); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9; p -= g * d[:, None]
        return p[0], g[0]
    R = [([(.128, .046, .072), (.090, .064, .080), (.035, .078, .080), (-.030, .080, .074)], 6, (.046, .135), (.019, .030), (-1, .30, .42), .30),      # brow
         ([(.090, .072, .012), (.045, .080, .006), (.000, .084, .004), (-.055, .078, .020)], 6, (.044, .135), (.018, .030), (-1, .40, .05), .26),      # cheekbone
         ([(.075, .070, -.022), (.020, .078, -.036), (-.030, .076, -.044), (-.070, .066, -.040)], 5, (.048, .125), (.018, .029), (-1, .38, -.20), .24),      # corner of the jaw
         ([(.090, .054, -.070), (.050, .062, -.076), (.000, .064, -.074), (-.050, .056, -.072)], 6, (.034, .085), (.014, .022), (-1, .25, -.50), .26),      # along the lower jaw
         ([(.060, .030, .086), (.010, .030, .094), (-.045, .034, .088)], 4, (.050, .095), (.019, .027), (-1, .10, .32), .24)]                             # crown
    for path, n, (L0, L1), (W0, W1), d, curl in R:
        C = CubicSpline(np.linspace(0, 1, len(path)), A(path))
        for i, t in enumerate(np.linspace(0, 1, n)):
            p, g = on(C(t))
            for s in (1, -1): m = A([1, s, 1]); k = rg.uniform(.9, 1.12); v, f, q = leaf(p * m - g * m * .004, (A(d) + rg.normal(0, .05, 3)) * m, g * m, (L0 + (L1 - L0) * t) * k, (W0 + (W1 - W0) * t) * k, curl); out.append((WF(v), f if s > 0 else f[:, ::-1], q))
    for i, h in enumerate(np.linspace(.128, -.06, 8)): p, g = on((h, 0, .10)); v, f, q = leaf(p - g * .004, (-1, 0, .42), g, .046 + .054 * i / 7, .015 + .011 * i / 7, .34); out.append((WF(v), f, q))
    return out
def teeth():
    out = []; rng = np.random.default_rng(4)
    def one(b, d, L, r, back): b, d = A(b, float), A(d, float); P = [b - d * .008, b + d * L * .35, b + d * L * .72 + back * L * .10, b + d * L + back * L * .30]; return hornlet(P, r, 1.0, .0004, 16, 26)
    for s in (1, -1):
        for h_, big in ((.283, .012), (.268, .050), (.246, .016), (.230, .013), (.214, .015), (.184, .040), (.164, .015), (.146, .013), (.128, .012), (.110, .010)): out.append(one((h_, s * (wid(h_) - .0060), lip(h_) + .002), (.10 if big > .03 else .02, s * .10, -1), big, .0028 + big * .125, A([-1, 0, 0.])))
        for h_, big in ((.262, .013), (.250, .044), (.226, .014), (.206, .028), (.186, .013), (.166, .012), (.146, .011), (.126, .010)): b = fromj([h_, s * (wid(h_, False) - .0055), jawlip(h_) - .002])[0]; d = fromj([h_ + .10, s * .14, 1.])[0] - fromj([h_, 0, 0])[0]; out.append(one(b, d / np.linalg.norm(d), big, .0026 + big * .120, A([-.9, 0, -.2])))
    return [(WF(v), f) for v, f in out]
def build(neck, step=.0013):
    """neck(p) = distance to the neck, in this space, so the face flows into it."""
    v, f = march(lambda p: np.maximum(melt(shape(WI(p)), neck(p), .020), -.105 - p[:, 0]), A([-.20, -.145, -.265]), A([.31, .145, .16]), step, .7); fn = lambda p: melt(shape(WI(p)), neck(p), .020); e = .0012; N = np.stack([fn(v + np.eye(3)[k] * e) - fn(v - np.eye(3)[k] * e) for k in range(3)], 1); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; m = WI(v) * (1, 0, 1) + np.abs(v) * (0, 1, 0)
    flesh = np.clip(1 - (cavity(m) - .0002) / .0022, 0, 1); ed = np.linalg.norm((m - EYE) * (1, .6, 1.2), axis=1); lid = np.clip((ed - .0140) / .010, 0, 1)
    size = np.interp(m[:, 0], [-.10, -.02, .06, .14, .22, .33], [.0140, .0120, .0092, .0062, .0050, .0044]) * np.clip(.62 + ed / .08, .5, 1.05); rng = np.random.default_rng(2); o = rng.permutation(len(v)); keep = np.zeros(len(v), bool); cell = np.round(v / (size[:, None] * .5)).astype(int)
    pts, tree = [], None                                          # scatter one seed per scale: big gaps where scales are big
    idx = o[:90000]; alive = np.ones(len(idx), bool); P = v[idx]; Z = size[idx]; T = cKDTree(P)
    for q in range(len(idx)):
        if alive[q]: pts.append(idx[q]); alive[T.query_ball_point(P[q], Z[q])] = False
    seed = v[pts]; d2, i2 = cKDTree(seed * (1, 1, 1)).query(v, k=2, workers=2); s0 = size[A(pts)][i2[:, 0]]; gap = np.clip((d2[:, 1] - d2[:, 0]) / (s0 * .34), 0, 1); gap = gap * gap * (3 - 2 * gap); r = v - seed[i2[:, 0]]; tilt = np.clip(-r[:, 0] / s0, -.6, .6); keel = np.exp(-((r[:, 1] ** 2 + r[:, 2] ** 2) ** .5 / (s0 * .22)) ** 2)
    tg = np.clip(1 - (TONG.dist(toj(WI(v))) - .0004) / .0012, 0, 1); flesh = np.maximum(flesh, tg)
    nose = np.clip((m[:, 0] - .226) / .014, 0, 1); skin = (1 - flesh) * (.20 + .80 * lid) * (1 - .80 * nose) * np.interp(m[:, 0], [.06, .15], [1, .62]); disp = skin * s0 * (.19 * gap + .13 * tilt * gap + .035 * keel - .10); wr = np.sin(v[:, 0] * 520 + 6 * np.sin(v[:, 1] * 60)) * .00022 * flesh; v2 = v + N * (disp + wr)[:, None]
    n = np.sin(v @ A([31, 17, -23.]) + 2 * np.sin(v @ A([-13, 29, 11.]))); white = A([.70, .67, .61]) * (1 + .05 * n[:, None]); gold = A([.30, .165, .050]); crack = np.clip(1 - gap * 1.12, 0, 1)[:, None] ** .8; soft = np.clip(np.exp(-(cavity(m) / .006) ** 2) * .55 + .75 * np.exp(-((ed - .019) / .007) ** 2), 0, 1)[:, None]; base = white * (1 - crack) + gold * crack; base = base * (1 - .55 * soft) + gold * .55 * soft
    meat = A([.27, .060, .062]) * (.75 + .25 * np.sin(v[:, 0:1] * 260)); depth = np.clip((m[:, 0] - .0) / .14, .10, 1)[:, None]; col = base * (1 - flesh[:, None]) + meat * depth * flesh[:, None]; rim = np.exp(-((flesh - .5) / .22) ** 2)[:, None]; col = col * (1 - .45 * rim) + A([.10, .028, .030]) * .45 * rim; return v2, f, np.clip(col, .004, 1), flesh, len(pts)

def horn_colour(V, n, seed=0):
    """Porcelain white, with old gold gathered in the grooves and at the root."""
    k = len(V) // n; t = np.repeat(np.linspace(0, 1, k), n); g = np.clip(np.exp(-(t / .10) ** 2) + .30 * np.clip(np.sin(t * 190 + seed), 0, 1) * (1 - t), 0, 1)[:, None]; return A([.68, .64, .56]) * (1 - g) + A([.30, .165, .050]) * g

RINGS = [40, 30, 30, 24] * 2                                       # how many points round each horn, in the order horns() makes them
