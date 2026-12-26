"""
seraph.py  -  Halfsong, second design: beautiful and frightening, like an angel out of the old books
================================================================================
Grey's notes: no heavy body, no bell. So: a slim, deep-chested animal with a long arched neck, six feathered
wings with eyes in them, and two horns that curve into a broken halo. The second neck is now a long pale
trumpet, and there is a mouth inside it. The gorilla is still in the long arms, knuckles and fangs; the
lizard is in the skull, claws and tail. 1 unit = 6.5 metres.
Third body: neck, chest and shoulders flow into each other, the head hangs low and forward, the wings grow out of
real muscle, and the tail starts almost as thick as the hips.
"""
import numpy as np, sculpt as S, head2 as FACE
from sculpt_shared import melt, carve, Loft, lump, limb, march
A = np.array; QA, QH = .96, .88; Q = .86                                            # arms, legs and head reuse the first sculpt's anatomy at two thirds of the thickness
ARMS = {1: [(.290, .172, .640), (.410, .296, .388), (.312, .270, .152), (.282, .266, 0)], -1: [(.262, -.172, .640), (.325, -.298, .382), (.118, -.266, .168), (.064, -.258, 0)]}
LEGS = {1: [(.765, .098, .505), (.640, .162, .300), (.805, .146, .150), (-1, .16, 0)], -1: [(.770, -.098, .505), (.712, -.162, .288), (.900, -.146, .158), (-1, -.16, 0)]}
S.ARMS = {k: [A(p) / QA for p in v] for k, v in ARMS.items()}; S.LEGS = {k: [A(p) / Q for p in v[:3]] + [v[3]] for k, v in LEGS.items()}
HC = A([-.275, -.140, .935]); F = A([-1, .06, -.30]); F /= np.linalg.norm(F); SI = np.cross((0, 0, 1), F); SI /= np.linalg.norm(SI); S.FWD, S.HC, S.HR = F, HC / QH, np.stack([F, SI, np.cross(F, SI)], 1); S.JAW = np.radians(27); S.backbone = lambda: []
S.crest = Loft([(-.085, 0, .044), (-.040, 0, .060), (.015, 0, .066), (.065, 0, .062), (.110, 0, .050)], [(.012, .030, .014, 2), (.020, .040, .016, 2), (.022, .040, .016, 2), (.018, .030, .016, 2), (.006, .016, .014, 2)], (0, 0, 1), 400)          # a low crest, not a pointed one
hout = lambda p: S.head_out(A(p, float) / QH) * QH                    # head space (real size) -> the world

SP = A([(.140, 0, .632, .060, .085, .075, 2), (.205, 0, .650, .112, .172, .138, 2.1), (.305, 0, .652, .138, .220, .176, 2.2), (.420, 0, .628, .126, .206, .166, 2.2), (.535, 0, .592, .106, .160, .136, 2.15), (.645, 0, .560, .092, .122, .112, 2.1), (.755, 0, .538, .094, .118, .114, 2.1), (.860, 0, .510, .086, .102, .100, 2.1), (.990, .008, .462, .073, .080, .078, 2), (1.16, .040, .388, .059, .062, .060, 2), (1.37, .105, .306, .047, .048, .045, 2), (1.61, .150, .248, .036, .036, .034, 2), (1.86, .110, .240, .026, .026, .024, 2), (2.09, .000, .292, .017, .017, .016, 2), (2.26, -.085, .385, .010, .010, .009, 2), (2.34, -.120, .452, .004, .004, .004, 2)])
spine = Loft(SP[:, :3], SP[:, 3:], (0, 0, 1), 2600)
NK = A([(.380, -.035, .680, .150, .175, .140, 2), (.255, -.062, .775, .126, .152, .120, 2), (.140, -.092, .868, .103, .122, .098, 2), (.028, -.118, .940, .086, .099, .081, 2), (-.082, -.134, .976, .072, .082, .069, 2), (-.188, -.140, .968, .061, .068, .060, 2), (-.275, -.140, .935, .053, .056, .051, 2)]); neck = Loft(NK[:, :3], NK[:, 3:], (0, 0, 1), 1200)
TR = A([(.400, .050, .680, .145, .155, .130, 2), (.325, .130, .825, .106, .114, .100, 2), (.262, .202, .968, .078, .084, .076, 2), (.186, .258, 1.086, .064, .068, .063, 2), (.080, .292, 1.160, .067, .071, .067, 2), (-.045, .306, 1.182, .092, .096, .092, 2), (-.150, .311, 1.162, .124, .130, .124, 2), (-.226, .313, 1.132, .172, .180, .172, 2), (-.258, .313, 1.116, .212, .222, .212, 2)]); horn = Loft(TR[:, :3], TR[:, 3:], (.8, 0, .6), 1400)
HO = A([(-.052, .3065, 1.180, .076, .079, .076, 2), (-.074, .307, 1.177, .084, .087, .084, 2), (-.150, .311, 1.161, .106, .111, .106, 2), (-.226, .313, 1.131, .152, .160, .152, 2), (-.260, .313, 1.115, .196, .205, .196, 2), (-.315, .313, 1.088, .280, .290, .280, 2)]); hole = Loft(HO[:, :3], HO[:, 3:], (.8, 0, .6), 900)
flute = lambda t, a: np.clip((t - .30) / .5, 0, 1) * .0075 * np.abs(np.cos(9 * a)) ** 1.6 + .010 * np.exp(-((t - .985) / .014) ** 2) + .0018 * np.sin(np.pi * 60 * t) * np.clip((.55 - t) / .2, 0, 1)
MO = A([-.056, .3065, 1.180]); MF = A([-1, .02, -.24]); MF /= np.linalg.norm(MF); MU = np.cross(MF, (0, 1, 0)); MU = MU if MU[2] > 0 else -MU; MY = A([0, 1, 0.])   # the mouth at the bottom of the trumpet
mw = lambda f, y, u: MO + (MF * f + MY * y + MU * u) * 1.80

#          arm: shoulder, elbow, wrist, tip                                                        feathers point: near the body, at the tip      longest, how many
WINGS = [([(.370, .100, .725), (.545, .280, .960), (.455, .480, 1.290), (.545, .600, 1.540)], (1, .06, -.10), (.42, .30, .95), .92, 36), ([(.455, .118, .690), (.640, .400, .790), (.565, .730, .950), (.665, .970, 1.010)], (1, .04, -.30), (.62, .80, .02), .76, 34), ([(.560, .108, .630), (.715, .235, .620), (.795, .290, .500), (.860, .305, .390)], (1, .05, -.22), (.72, .10, -.75), .52, 26)]

def body(X):
    m = X.copy(); m[:, 1] = np.abs(m[:, 1]); d = spine.dist(X, lambda t, a: .011 * np.exp(-(a / .16) ** 2) * np.abs(np.sin(np.pi * 40 * t)) ** .7)
    for a, ax, r, k in (((.330, .110, .745), (.8, .25, -.22), (.170, .075, .060), .040), ((.200, .095, .560), (.25, .75, .55), (.130, .085, .042), .022), ((.470, .140, .585), (1, -.12, -.45), (.210, .044, .100), .030),   # hump of the shoulders, chest plates, broad back
                        ((.160, .000, .560), (.5, 0, -1), (.150, .050, .046), .045), ((.560, .048, .480), (1, 0, -.10), (.170, .080, .052), .040), ((.790, .070, .535), (1, .08, -.30), (.140, .060, .062), .030), ((.930, .045, .480), (1, .02, -.40), (.150, .040, .052), .030)):   # keel, belly, haunch, tail root
        d = melt(d, lump(m, a, ax, r), k)
    for i in range(7): d = melt(d, lump(m, (.400 + i * .036, .158 - .0075 * i - .0008 * i * i, .520 - i * .004), (.40, .02, 1), (.092 - .006 * i, .0095, .0110), (0, 1, 0)), .010)
    for P, *_ in WINGS:                                           # the wings are arms too: bone, muscle and a tendon that melt into the back
        P = A(P); a, b, c, e = P; q = (np.abs(m[:, 1]) > .02) & (m[:, 2] > .30); y = m[q]; w = limb(y, [a, b, c, e], [.066, .043, .033, .010], .03); w = melt(w, lump(y, a * .62 + b * .38 + (-.012, 0, .018), b - a, (.125, .044, .052)), .022); w = melt(w, lump(y, a * .55 + b * .45 + (.030, 0, -.012), b - a, (.115, .034, .042)), .022); w = melt(w, lump(y, b * .72 + c * .28, c - b, (.120, .030, .036)), .020); w = melt(w, lump(y, b, (0, 0, 1), (.048, .036, .040), (1, 0, 0)), .018); d[q] = melt(d[q], w, .055)
    for s in (1, -1):
        for fn, c, R in ((S.arm, (.24, s * .24, .34), .54), (S.leg, (.76, s * .13, .28), .46)): k = QA if fn is S.arm else Q; n, far = S.within(X, c, R); d[n] = melt(d[n], fn(X[n] / k, s) * k, .040 if fn is S.arm else .034)
    d = melt(d, neck.dist(X, lambda t, a: .010 * np.exp(-(a / .15) ** 2) * np.abs(np.sin(np.pi * 26 * t)) ** .7 + .0040 * (np.abs(a) > 2.2) * np.abs(np.sin(np.pi * 30 * t)) ** .5), .045)
    d = melt(d, horn.dist(X, flute), .045); n, far = S.within(X, (-.16, .31, 1.15), .36); y = X[n]; d[n] = carve(d[n], hole.dist(y), .006)
    c = lump(y, mw(-.020, 0, 0), MY, (.0700, .056, .0430), MU); e = carve(d[n], c, .004); d[n] = melt(e, lump(y, mw(-.016, 0, -.013), MF, (.040, .037, .010), MU), .004)
    return d + .45 * S.folds(X / Q) * Q * np.clip((np.linalg.norm(X - A([-.16, .31, 1.15]), axis=1) - .24) / .12, 0, 1)

def tube(P, r, n=14):
    """A tapering tube through points P with thickness r, closed at both ends."""
    t = np.linspace(0, 1, 60); u = np.linspace(0, 1, len(P)); from_ = __import__("scipy.interpolate", fromlist=["x"]); C = from_.CubicSpline(u, A(P, float))(t); w = np.interp(t, np.linspace(0, 1, len(r)), r); L = Loft(C, np.c_[w, w, w, w * 0 + 2], (0, 1, .001), 60); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = L.P[:, None] + (L.N[:, None] * np.cos(a)[None, :, None] + L.B[:, None] * np.sin(a)[None, :, None]) * w[:, None, None]; i = np.arange(60 * n).reshape(60, n); f = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); return V.reshape(-1, 3), f

def feather(b, d, up, L, W, bend, rng):
    """One feather: a quill down the middle, a vane that is wider on one side, a soft split or two and a slightly curled tip."""
    n, m = 22, 7; d = d / np.linalg.norm(d); sd = np.cross(up, d); sd /= np.linalg.norm(sd); up = np.cross(d, sd); s = np.linspace(0, 1, n)[:, None]; k = np.linspace(-1, 1, m)[None]; w = W * np.clip(np.sin(np.pi * np.clip(s, .02, 1) ** .80), 0, 1) ** .42 * (.40 + .60 * np.clip(s * 4, 0, 1)); w = w * np.where(k > 0, 1.15, .75) * (1 - rng.uniform(0, .22) * np.exp(-((s - rng.uniform(.4, .85)) / .025) ** 2) * (k > 0)); h = -bend * L * s ** 2 - .16 * W * np.abs(k) ** 1.5 + .05 * W * np.sin(s * 40 + 9 * np.abs(k)); th = .05 * W * np.exp(-(k / .16) ** 2) + .012 * W
    P = b + d * (L * s)[..., None] + sd * (w * k)[..., None]; top = P + up * (h + th)[..., None]; bot = P + up * (h - th)[..., None]; N = n * m; i = np.arange(N).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); r = np.r_[i[0], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]]; q = np.roll(r, -1); return np.r_[top.reshape(-1, 3), bot.reshape(-1, 3)], np.r_[f, f[:, ::-1] + N, np.stack([q, r, r + N, q + N], 1)]

def wings():
    out = {"Feather": [], "Arm": [], "WingEye": []}; rng = np.random.default_rng(7); CS = __import__("scipy.interpolate", fromlist=["x"]).CubicSpline
    for P, d0, d1, L, n in WINGS:
        P = A(P); c = CS([0, .30, .68, 1], P); d0, d1 = A(d0, float), A(d1, float)
        for s in (1, -1):
            M = A([1, s, 1]); g = (lambda v, f: out["Feather"].append((v * M, f if s > 0 else f[:, ::-1]))); rad = lambda u: np.interp(u, [0, .30, .68, 1], [.066, .046, .034, .010])
            for row, (k, W, lo, cnt) in enumerate(((1.0, .034, .10, n), (.58, .030, .06, n), (.33, .025, .02, n + 4), (.17, .019, .0, n + 10))):
                for u in np.linspace(lo, 1, cnt):
                    e = u ** 1.25; d = d0 / np.linalg.norm(d0) * (1 - e) + d1 / np.linalg.norm(d1) * e; b = c(u); t = c(min(u + .01, 1.01)) - c(u - .01); up = np.cross(t, d); up /= np.linalg.norm(up); up = up if up[0] * .2 + up[2] + (.6 if abs(up[2]) < .3 else 0) * -up[0] > 0 else -up; ll = L * k * (.62 + .50 * np.sin(np.pi * min(u * .80 + .12, 1))) * rng.uniform(.95, 1.05); g(*feather(b + d * rad(u) * .55 + up * (.004 + .006 * row), d + rng.normal(0, .018, 3), up, ll, W * 1.55 * (.85 + .3 * (1 - u)), .10 + .05 * rng.random(), rng))
            for u, r in ((.12, .020), (.26, .034), (.42, .026), (.57, .038), (.72, .028), (.86, .020)):          # eyes that open along the arm of each wing
                b = c(u); d = d0 * (1 - u) + d1 * u; d /= np.linalg.norm(d); t = c(u + .01) - c(u - .01); up = np.cross(t, d); up /= np.linalg.norm(up)
                for side in (1, -1): out["WingEye"].append(((b + d * .008 + up * side * rad(u) * .92) * M, up * side * M, d * M, r * .85))
    P = SP[-1, :3]; T = A([.30, -.15, .95])
    for k in range(-4, 5): out["Feather"].append(feather(P - T * .03, T + A([.55, .22, -.35]) * k * .16, A([-.9, .1, .3]), .34 - .022 * abs(k), .030, .10, rng))
    return out

def ball(c, r, n=20):
    a, b = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing="ij"); v = np.stack([np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)], -1).reshape(-1, 3) * r + c; i = np.arange(2 * n * n).reshape(n, 2 * n); return v, np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4)

chest = lambda p: np.exp(-(((p[:, 0] - .15) / .055) ** 4 + (p[:, 1] / .105) ** 4 + ((p[:, 2] - .555) / .075) ** 4))      # the bare dark plate a gorilla beats
def skin(v):
    """Paint: dark gorilla skin under the fur, old ivory on the trumpet, wet flesh inside it."""
    n = np.sin(v @ A([31, 17, -23.]) + 2 * np.sin(v @ A([-13, 29, 11.]))); hands = np.maximum(np.clip((.20 - v[:, 2]) / .09, 0, 1) * (v[:, 0] < 1.0), chest(v))[:, None]; c = (A([.060, .050, .052]) * hands + A([.40, .37, .34]) * (1 - hands)) * (1 + .22 * n[:, None]); ih, _, _, _ = horn.local(v); t = horn.t[ih]; on = np.clip((.022 - horn.dist(v)) / .010, 0, 1) * np.clip((t - .40) / .16, 0, 1); streak = .5 + .5 * np.sin(np.arctan2(v[:, 1] - .31, v[:, 2] - 1.14) * 24 + 5 * t); bone = A([.42, .35, .25]) * (.55 + .30 * streak + .15 * n)[:, None]; c = c * (1 - on[:, None]) + bone * on[:, None]
    k, _, _, _ = hole.local(v); inside = np.clip((.004 - hole.dist(v)) / .006, 0, 1) * (v[:, 0] < -.03); q = hole.t[k]; meat = (A([.20, .030, .034]) * (1 - q)[:, None] + A([.40, .20, .165]) * q[:, None]) * (.70 + .30 * np.sin(np.arctan2(v[:, 1] - .31, v[:, 2] - 1.14) * 36))[:, None]; c = c * (1 - inside[:, None]) + meat * inside[:, None]; return np.c_[np.clip(c, .004, 1), np.maximum(inside * .8, 0)]

def build(step, FS=.0013):
    v, f = march(lambda X: np.maximum(np.maximum(body(X), .0005 - X[:, 2]), np.where(np.linalg.norm(X - HC, axis=1) < .2, ((X - HC) @ S.HR)[:, 0] / QH + .092, -1) * QH), A([-.50, -1.04, -.02]), A([2.40, 1.04, 1.62]), step); h = S.hard_parts(); H = [(a * (QA if k % 11 < 6 else Q), b) for k, (a, b) in enumerate(h["Horn"]) if k % 11 > 1]; T = [(hout(a), b) for a, b in FACE.teeth()]; H += [(hout(a), b) for a, b in FACE.horns()]; E, Wh, Ir = [], [], []; HR = S.HR; to = lambda p: hout(p)
    fv, ff, fc, fl, ns = FACE.build(lambda p: neck.dist(to(p)) / QH, FS); print('face points', len(fv), 'scales', ns, flush=True); w = wings(); lids = []
    for s in (1, -1):                                             # the broken halo: two horns that almost meet
        g = np.radians(np.linspace(14, 168, 9)); R = .215; P = [hout((-.030 - .035 * np.sin(q / 2), s * R * np.sin(q), R - .030 - R * np.cos(q) + .010)) for q in g]; P = [hout((.005, s * .030, .030))] + P; H.append(FACE.hornlet(P, .025, 44, k=260, seed=s))
        for q, L in zip(np.radians([38, 60, 82, 104, 126, 148]), (.07, .10, .13, .15, .13, .09)): b = lambda r: hout((-.030 - .035 * np.sin(q / 2) - (r - R) * .25, s * r * np.sin(q), R - .020 - r * np.cos(q))); H.append(FACE.hornlet([b(R - .004), b(R + L * .5), b(R + L)], .0100, 8, k=70, n=24))
    lips = []                                                     # torn, uneven lips: many thin overlapping folds, not one smooth ring
    for g, (r0, w0) in enumerate(((1.0, .0062), (1.10, .0052), (1.22, .0040), (1.36, .0030), (1.52, .0022))): lips.append(tube([mw(.0050 - .0030 * g, .0395 * r0 * np.cos(q) * (1 + .03 * np.sin(5 * q + g)), .0205 * r0 * np.sin(q) * (1 + .16 * np.cos(2 * q) + .07 * np.sin(7 * q + 2 * g))) for q in np.linspace(0, 2 * np.pi, 41)], [w0 * (1 + .35 * np.sin(k * 2.3 + g)) for k in range(41)], 12))
    for ring, (t, n_, L) in enumerate(((.40, 20, .030), (.56, 26, .024), (.71, 32, .018))):      # rings of teeth leading in to the mouth
        k = int(t * 899); q0 = hole.P[k]
        for g in range(n_):
            a = 2 * np.pi * (g + .5 * (ring % 2)) / n_; rd = hole.N[k] * np.cos(a) * hole.Q[k, 0] + hole.B[k] * np.sin(a) * hole.Q[k, 2]; b = q0 + rd * .99; inw = -rd / np.linalg.norm(rd); T.append(FACE.hornlet([b - inw * .006, b + inw * L * .5 + MF * L * .10, b + inw * L - MF * L * .45], L * .17, 1, .0003, 14, 18))
    for t in np.linspace(.10, .93, 40):                           # quills down the back and tail
        k = int(t * 2599); c0 = spine.P[k] + spine.N[k] * spine.Q[k, 0] * .82; L = np.interp(t, [.1, .25, .6, .93], [.050, .075, .055, .022]); H.append(FACE.hornlet([c0, c0 + spine.N[k] * L * .55 + spine.T[k] * L * .35, c0 + spine.N[k] * L * .85 + spine.T[k] * L * 1.0], L * .13, 6, k=40, n=16))
    for s in (1, -1):                                             # more eyes on the skull than there should be
        for h_, y_, u_, r in ((.116, .0425, .0300, .0195), (.040, .0560, .052, .0085), (.176, .0405, .022, .0075)):
            c = hout(FACE.WF((h_, s * y_, u_))); up = hout(FACE.WF((h_, s * (y_ + .1), u_ + .045))) - c; up /= np.linalg.norm(up); w["WingEye"].append((c, up, F, r))
    for i in range(-5, 6):                                         # the teeth in the trumpet: broad and flat, too much like ours
        q = i / 5.6; y = .0345 * np.sin(q * 1.35); u = .0150 * np.cos(q * 1.35); wd = .0040 - .0006 * abs(q)
        for sg, L in ((1, .0135), (-1, .0115)): c = mw(-.004 - .010 * q * q, y, sg * (u + .004)); T.append(march(lambda X: lump(X, c - MU * sg * L * .70, MU, (L * 1.45, wd * 1.95, .0056), MF), c - .042, c + .042, .0020, .6, 8))
    for c, up, d, r in w["WingEye"]: Wh.append(ball(c, r)); Ir.append(ball(c + up * r * .50, r * .60)); E.append(ball(c + up * r * .86, r * .30)); sd = np.cross(up, d); a = np.linspace(0, 2 * np.pi, 17); lids.append(tube([c + up * r * .50 + (d * np.cos(q) * 1.0 + sd * np.sin(q) * .72) * r * 1.02 for q in a], [r * .24] * 3, 8))
    for t in np.linspace(.10, .97, 26): k = int(t * 1199); c0 = neck.P[k] + neck.N[k] * neck.Q[k, 0] * .8; L = .030 + .055 * np.sin(np.pi * t) ** .8; H.append(FACE.hornlet([c0, c0 + neck.N[k] * L * .6 - neck.T[k] * L * .25, c0 + neck.N[k] * L * .95 - neck.T[k] * L * .75], .0085, 7, k=60, n=20))          # a crest of spines down the neck
    return dict(Face=(hout(fv), ff, fc, fl), Body=(v, f, skin(v)), Horn=H, Tooth=T, Eye=E, White=Wh, Iris=Ir, Lid=lids, Lip=lips, Feather=w["Feather"], Mouth=[])
