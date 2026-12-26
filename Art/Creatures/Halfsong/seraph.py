"""
seraph.py  -  Halfsong, second design: beautiful and frightening, like an angel out of the old books
================================================================================
Grey's notes: no heavy body, no bell. So: a slim, deep-chested animal with a long arched neck, six feathered
wings with eyes in them, and two horns that curve into a broken halo. The second neck is now a long pale
trumpet, and there is a mouth inside it. The gorilla is still in the long arms, knuckles and fangs; the
lizard is in the skull, claws and tail. White fur comes at the next stage. 1 unit = 6.5 metres.
"""
import numpy as np, sculpt as S, head2 as FACE
from sculpt_shared import melt, carve, Loft, lump, limb, march
A = np.array; QA, QH = .84, .88; Q = .66                                            # arms, legs and head reuse the first sculpt's anatomy at two thirds of the thickness
ARMS = {1: [(.330, .125, .670), (.450, .215, .420), (.345, .205, .165), (.318, .203, 0)], -1: [(.305, -.125, .670), (.372, -.218, .415), (.165, -.205, .175), (.115, -.200, 0)]}
LEGS = {1: [(.780, .078, .560), (.672, .108, .360), (.815, .100, .165), (-1, .12, 0)], -1: [(.785, -.078, .560), (.740, -.110, .350), (.900, -.102, .175), (-1, -.12, 0)]}
S.ARMS = {k: [A(p) / QA for p in v] for k, v in ARMS.items()}; S.LEGS = {k: [A(p) / Q for p in v[:3]] + [v[3]] for k, v in LEGS.items()}
HC = A([-.150, -.130, 1.108]); F = A([-1, .06, -.50]); F /= np.linalg.norm(F); SI = np.cross((0, 0, 1), F); SI /= np.linalg.norm(SI); S.FWD, S.HC, S.HR = F, HC / QH, np.stack([F, SI, np.cross(F, SI)], 1); S.JAW = np.radians(27); S.backbone = lambda: []
S.crest = Loft([(-.085, 0, .044), (-.040, 0, .060), (.015, 0, .066), (.065, 0, .062), (.110, 0, .050)], [(.012, .030, .014, 2), (.020, .040, .016, 2), (.022, .040, .016, 2), (.018, .030, .016, 2), (.006, .016, .014, 2)], (0, 0, 1), 400)          # a low crest, not a pointed one
hout = lambda p: S.head_out(A(p, float) / QH) * QH                    # head space (real size) -> the world

SP = A([(.205, 0, .665, .045, .070, .055, 2), (.270, 0, .690, .080, .155, .098, 2.1), (.360, 0, .690, .092, .200, .120, 2.1), (.470, 0, .662, .082, .182, .114, 2.1), (.580, 0, .630, .068, .128, .092, 2), (.680, 0, .606, .062, .092, .076, 2), (.780, 0, .596, .068, .096, .086, 2), (.870, .002, .576, .058, .072, .064, 2), (1.00, .010, .530, .044, .048, .043, 2), (1.20, .050, .440, .034, .036, .031, 2), (1.45, .120, .345, .027, .027, .023, 2), (1.70, .130, .305, .021, .021, .018, 2), (1.95, .050, .350, .015, .015, .013, 2), (2.13, -.040, .470, .010, .010, .009, 2), (2.22, -.080, .570, .004, .004, .004, 2)])
spine = Loft(SP[:, :3], SP[:, 3:], (0, 0, 1), 2600)
NK = A([(.380, -.025, .690, .110, .130, .092, 2), (.265, -.062, .800, .088, .110, .080, 2), (.185, -.095, .920, .068, .080, .062, 2), (.115, -.118, 1.035, .058, .066, .052, 2), (.025, -.130, 1.115, .053, .058, .047, 2), (-.070, -.132, 1.135, .050, .054, .045, 2), (-.150, -.130, 1.108, .046, .048, .043, 2)]); neck = Loft(NK[:, :3], NK[:, 3:], (0, 0, 1), 1200)
TR = A([(.400, .045, .690, .100, .100, .085, 2), (.355, .120, .840, .072, .076, .066, 2), (.322, .190, 1.000, .055, .058, .053, 2), (.262, .245, 1.150, .050, .052, .049, 2), (.165, .280, 1.262, .060, .062, .060, 2), (.045, .296, 1.300, .084, .086, .084, 2), (-.070, .302, 1.285, .112, .116, .112, 2), (-.160, .304, 1.255, .160, .166, .160, 2), (-.195, .304, 1.240, .204, .212, .204, 2)]); horn = Loft(TR[:, :3], TR[:, 3:], (.8, 0, .6), 1400)
HO = A([(.026, .297, 1.300, .070, .072, .070, 2), (.004, .298, 1.298, .078, .080, .078, 2), (-.070, .302, 1.285, .092, .096, .092, 2), (-.160, .304, 1.255, .138, .144, .138, 2), (-.197, .304, 1.239, .191, .199, .191, 2), (-.245, .304, 1.220, .260, .270, .260, 2)]); hole = Loft(HO[:, :3], HO[:, 3:], (.8, 0, .6), 900)
flute = lambda t, a: np.clip((t - .30) / .5, 0, 1) * .0075 * np.abs(np.cos(9 * a)) ** 1.6 + .010 * np.exp(-((t - .985) / .014) ** 2) + .0018 * np.sin(np.pi * 60 * t) * np.clip((.55 - t) / .2, 0, 1)
MO = A([.022, .297, 1.300]); MF = A([-1, 0, -.20]); MF /= np.linalg.norm(MF); MU = np.cross(MF, (0, 1, 0)); MU = MU if MU[2] > 0 else -MU; MY = A([0, 1, 0.])   # the mouth at the bottom of the trumpet
mw = lambda f, y, u: MO + (MF * f + MY * y + MU * u) * 1.55

def body(X):
    m = X.copy(); m[:, 1] = np.abs(m[:, 1]); d = spine.dist(X, lambda t, a: .011 * np.exp(-(a / .16) ** 2) * np.abs(np.sin(np.pi * 40 * t)) ** .7)
    d = melt(d, lump(m, (.300, .062, .690), (.5, .25, -1), (.150, .034, .060), (0, 1, 0)), .020); d = melt(d, lump(X, (.225, 0, .600), (.45, 0, -1), (.130, .040, .040)), .035)      # shoulder blade, and a keel like a bird's breastbone
    for i in range(9): d = melt(d, lump(m, (.345 + i * .030, .112 - .0045 * i - .0006 * i * i, .588 + i * .004), (.42, .02, 1), (.098 - .005 * i, .0085, .0095), (0, 1, 0)), .009)                  # ribs you can count
    for a, r in (((.780, .062, .590), (.095, .038, .046)), ((.600, .050, .660), (.150, .026, .024))): d = melt(d, lump(m, a, (1, .05, -.2), r), .020)
    for s in (1, -1):
        for fn, c, R in ((S.arm, (.32, s * .18, .34), .50), (S.leg, (.78, s * .10, .30), .40)): k = QA if fn is S.arm else Q; n, far = S.within(X, c, R); d[n] = melt(d[n], fn(X[n] / k, s) * k, .022)
    d = melt(d, neck.dist(X, lambda t, a: .010 * np.exp(-(a / .15) ** 2) * np.abs(np.sin(np.pi * 26 * t)) ** .7 + .0040 * (np.abs(a) > 2.2) * np.abs(np.sin(np.pi * 30 * t)) ** .5), .045)
    d = melt(d, horn.dist(X, flute), .045); n, far = S.within(X, (-.06, .30, 1.28), .34); y = X[n]; d[n] = carve(d[n], hole.dist(y), .006)
    c = lump(y, mw(-.020, 0, 0), MY, (.0620, .046, .0370), MU); e = carve(d[n], c, .004); d[n] = melt(e, lump(y, mw(-.016, 0, -.013), MF, (.040, .037, .010), MU), .004)
    return d + .45 * S.folds(X / Q) * Q * np.clip((np.linalg.norm(X - A([-.08, .30, 1.27]), axis=1) - .24) / .12, 0, 1)

def tube(P, r, n=14):
    """A tapering tube through points P with thickness r, closed at both ends."""
    t = np.linspace(0, 1, 60); u = np.linspace(0, 1, len(P)); from_ = __import__("scipy.interpolate", fromlist=["x"]); C = from_.CubicSpline(u, A(P, float))(t); w = np.interp(t, np.linspace(0, 1, len(r)), r); L = Loft(C, np.c_[w, w, w, w * 0 + 2], (0, 1, .001), 60); a = np.linspace(0, 2 * np.pi, n, endpoint=False); V = L.P[:, None] + (L.N[:, None] * np.cos(a)[None, :, None] + L.B[:, None] * np.sin(a)[None, :, None]) * w[:, None, None]; i = np.arange(60 * n).reshape(60, n); f = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); return V.reshape(-1, 3), f

def feather(b, d, up, L, W, bend, rng):
    """One feather: a quill down the middle, a vane that is wider on one side, a soft split or two and a slightly curled tip."""
    n, m = 22, 7; d = d / np.linalg.norm(d); sd = np.cross(up, d); sd /= np.linalg.norm(sd); up = np.cross(d, sd); s = np.linspace(0, 1, n)[:, None]; k = np.linspace(-1, 1, m)[None]; w = W * np.clip(np.sin(np.pi * np.clip(s, .02, 1) ** .80), 0, 1) ** .42 * (.40 + .60 * np.clip(s * 4, 0, 1)); w = w * np.where(k > 0, 1.15, .75) * (1 - rng.uniform(0, .22) * np.exp(-((s - rng.uniform(.4, .85)) / .025) ** 2) * (k > 0)); h = -bend * L * s ** 2 - .16 * W * np.abs(k) ** 1.5 + .05 * W * np.sin(s * 40 + 9 * np.abs(k)); th = .05 * W * np.exp(-(k / .16) ** 2) + .012 * W
    P = b + d * (L * s)[..., None] + sd * (w * k)[..., None]; top = P + up * (h + th)[..., None]; bot = P + up * (h - th)[..., None]; N = n * m; i = np.arange(N).reshape(n, m); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); r = np.r_[i[0], i[1:, -1], i[-1, -2::-1], i[-2:0:-1, 0]]; q = np.roll(r, -1); return np.r_[top.reshape(-1, 3), bot.reshape(-1, 3)], np.r_[f, f[:, ::-1] + N, np.stack([q, r, r + N, q + N], 1)]

#          arm: shoulder, elbow, wrist, tip                                                        feathers point: near the body, at the tip      longest, how many
WINGS = [([(.355, .070, .800), (.520, .230, 1.020), (.440, .400, 1.340), (.520, .500, 1.560)], (1, .06, -.10), (.42, .30, .95), .80, 34), ([(.420, .085, .760), (.580, .330, .860), (.520, .620, 1.010), (.610, .820, 1.060)], (1, .04, -.30), (.62, .80, .02), .66, 32), ([(.490, .085, .700), (.640, .190, .690), (.720, .235, .580), (.790, .250, .470)], (1, .05, -.22), (.72, .10, -.75), .46, 24)]
def wings():
    out = {"Feather": [], "Arm": [], "WingEye": []}; rng = np.random.default_rng(7); CS = __import__("scipy.interpolate", fromlist=["x"]).CubicSpline
    for P, d0, d1, L, n in WINGS:
        P = A(P); c = CS([0, .30, .68, 1], P); d0, d1 = A(d0, float), A(d1, float)
        for s in (1, -1):
            M = A([1, s, 1]); g = (lambda v, f: out["Feather"].append((v * M, f if s > 0 else f[:, ::-1]))); v, f = tube(P, [.040, .030, .024, .009]); out["Arm"].append((v * M, f if s > 0 else f[:, ::-1]))
            for row, (k, W, lo, cnt) in enumerate(((1.0, .034, .10, n), (.58, .030, .06, n), (.33, .025, .02, n + 4), (.17, .019, .0, n + 10))):
                for u in np.linspace(lo, 1, cnt):
                    e = u ** 1.25; d = d0 / np.linalg.norm(d0) * (1 - e) + d1 / np.linalg.norm(d1) * e; b = c(u); t = c(min(u + .01, 1.01)) - c(u - .01); up = np.cross(t, d); up /= np.linalg.norm(up); up = up if up[0] * .2 + up[2] + (.6 if abs(up[2]) < .3 else 0) * -up[0] > 0 else -up; ll = L * k * (.62 + .50 * np.sin(np.pi * min(u * .80 + .12, 1))) * rng.uniform(.95, 1.05); g(*feather(b + up * (.004 + .006 * row), d + rng.normal(0, .018, 3), up, ll, W * 1.55 * (.85 + .3 * (1 - u)), .10 + .05 * rng.random(), rng))
            for u, r in ((.12, .020), (.26, .034), (.42, .026), (.57, .038), (.72, .028), (.86, .020)):          # eyes that open along the arm of each wing
                b = c(u); d = d0 * (1 - u) + d1 * u; d /= np.linalg.norm(d); t = c(u + .01) - c(u - .01); up = np.cross(t, d); up /= np.linalg.norm(up)
                for side in (1, -1): out["WingEye"].append(((b + d * .020 + up * side * .012) * M, up * side * M, d * M, r * .85))
    P = SP[-1, :3]; T = A([.30, -.15, .95])
    for k in range(-4, 5): out["Feather"].append(feather(P - T * .03, T + A([.55, .22, -.35]) * k * .16, A([-.9, .1, .3]), .34 - .022 * abs(k), .030, .10, rng))
    return out

def ball(c, r, n=20):
    a, b = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing="ij"); v = np.stack([np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)], -1).reshape(-1, 3) * r + c; i = np.arange(2 * n * n).reshape(n, 2 * n); return v, np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4)

def build(step, FS=.0013):
    v, f = march(lambda X: np.maximum(np.maximum(body(X), .0005 - X[:, 2]), np.where(np.linalg.norm(X - HC, axis=1) < .2, ((X - HC) @ S.HR)[:, 0] / QH + .092, -1) * QH), A([-.56, -.42, -.02]), A([2.26, .54, 1.56]), step); h = S.hard_parts(); H = [(a * (QA if k % 11 < 6 else Q), b) for k, (a, b) in enumerate(h["Horn"]) if k % 11 > 1]; T = [(hout(a), b) for a, b in FACE.teeth()]; H += [(hout(a), b) for a, b in FACE.horns()]; E, Wh, Ir = [], [], []; HR = S.HR; to = lambda p: hout(p)
    fv, ff, fc, fl, ns = FACE.build(lambda p: neck.dist(to(p)) / QH, FS); print('face points', len(fv), 'scales', ns, flush=True); w = wings(); lids = []
    for s in (1, -1):                                             # the broken halo: two horns that almost meet
        g = np.radians(np.linspace(14, 168, 9)); R = .215; P = [hout((-.030 - .035 * np.sin(q / 2), s * R * np.sin(q), R - .030 - R * np.cos(q) + .010)) for q in g]; P = [hout((.005, s * .030, .030))] + P; H.append(FACE.hornlet(P, .025, 44, k=260, seed=s))
        for q, L in zip(np.radians([38, 60, 82, 104, 126, 148]), (.07, .10, .13, .15, .13, .09)): b = lambda r: hout((-.030 - .035 * np.sin(q / 2) - (r - R) * .25, s * r * np.sin(q), R - .020 - r * np.cos(q))); H.append(FACE.hornlet([b(R - .004), b(R + L * .5), b(R + L)], .0100, 8, k=70, n=24))
    lips = [tube([mw(.004 + .006 * np.cos(q) ** 2, .0405 * np.cos(q), .0225 * np.sin(q) * (1 + .12 * np.cos(2 * q))) for q in np.linspace(0, 2 * np.pi, 25)], [.0085, .0085], 10)]
    for s in (1, -1):                                             # more eyes on the skull than there should be
        for h_, y_, u_, r in ((.116, .0425, .0300, .0195), (.040, .0560, .052, .0085), (.176, .0405, .022, .0075)):
            c = hout(FACE.WF((h_, s * y_, u_))); up = hout(FACE.WF((h_, s * (y_ + .1), u_ + .045))) - c; up /= np.linalg.norm(up); w["WingEye"].append((c, up, F, r))
    for i in range(-5, 6):                                         # the teeth in the trumpet: broad and flat, too much like ours
        q = i / 5.6; y = .0345 * np.sin(q * 1.35); u = .0150 * np.cos(q * 1.35); wd = .0040 - .0006 * abs(q)
        for sg, L in ((1, .0135), (-1, .0115)): c = mw(-.004 - .010 * q * q, y, sg * (u + .004)); T.append(march(lambda X: lump(X, c - MU * sg * L * .70, MU, (L * 1.15, wd * 1.6, .0048), MF), c - .034, c + .034, .0018, .6, 8))
    for c, up, d, r in w["WingEye"]: Wh.append(ball(c, r)); Ir.append(ball(c + up * r * .50, r * .60)); E.append(ball(c + up * r * .86, r * .30)); sd = np.cross(up, d); a = np.linspace(0, 2 * np.pi, 17); lids.append(tube([c + up * r * .50 + (d * np.cos(q) * 1.0 + sd * np.sin(q) * .72) * r * 1.02 for q in a], [r * .24] * 3, 8))
    for t in np.linspace(.10, .97, 26): k = int(t * 1199); c0 = neck.P[k] + neck.N[k] * neck.Q[k, 0] * .8; L = .030 + .055 * np.sin(np.pi * t) ** .8; H.append(FACE.hornlet([c0, c0 + neck.N[k] * L * .6 - neck.T[k] * L * .25, c0 + neck.N[k] * L * .95 - neck.T[k] * L * .75], .0085, 7, k=60, n=20))          # a crest of spines down the neck
    return dict(Face=(hout(fv), ff, fc, fl), Body=[(v, f)], Horn=H, Tooth=T, Eye=E, White=Wh, Iris=Ir, Lid=lids, Lip=lips, Feather=w["Feather"], Arm=w["Arm"])
