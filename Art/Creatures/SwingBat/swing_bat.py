"""
swing_bat.py  -  Swing-chain bat: fruit bat + vine orchid. 60 cm each, in chains of five, 3 m long. A hook point.
The first one grips a branch. The next grips its clasped thumbs, and so on down. An orchid vine climbs along them and flowers on their backs.
The lowest one holds a big bloom with a glowing throat (warm gold: in this game that always means "you can hook on here"). It half opens its wings and swings the whole chain.
From photos: flying foxes hang by long curved claws with their forearms crossed in front, the thumb claw at the wrist, folded fingers running back up like umbrella ribs, a thick soft mane, a fox face with big dark eyes and small ears. Necklace orchids hang in sprays of white stars with a marked lip.
The hybrid parts: petals for ears and for the ruff, wings with the long veins of an orchid leaf.
The mane is ivory, not orange as on a real one: orange means gas here.
One bat is modelled the right way up (feet at 0, thumbs at +.60) and then turned over. Metres. y = its front.
Run: python3 swing_bat.py <picture or blend> <size> <samples> [main|face|below|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, p)) for p in ("../Engine", "../GoliathSwallowtail", "../ThumbOwl", "../CloudKite")]; from outdoors import *; import cloud_kite as CKT; from beast import Head, face; from thumb_owl import Nodes, grid, merge, un; from scipy.interpolate import PchipInterpolator, CubicSpline
LOOP = 216; UP = A([0, 0, 1.]); LINK = .60; NB = 5
W0, E0, S0 = A([.040, 0, .600]), A([.142, -.058, .268]), A([.074, -.012, .318])                       # wrist, elbow, shoulder
IVORY, PLUM, WINE, LEAF = (.80, .76, .62), (.040, .022, .062), (.115, .050, .165), (.090, .190, .040)
NK = A([0, -.005, .380]); HAT, HSZ, HPI = A([0, -.050, .395]), .190, 36                            # neck turn point; back of the skull, head length, tilt
# ---- wings: lines that run from the arm to the free edge. Each has a folded and a half-open place
CLOSED = [[W0, (.148, .020, .46), (.160, .030, .27), (.088, .074, .060)], [W0, (.160, -.040, .45), (.165, -.066, .26), (.108, -.045, .060)], [W0, (.142, -.084, .45), (.128, -.124, .29), (.076, -.100, .110)], [E0, (.126, -.092, .215), (.094, -.095, .15), (.046, -.050, .060)], [S0, (.072, -.050, .24), (.058, -.050, .13), (.030, -.014, .030)]]
OPEN = [[W0, (.205, -.020, .590), (.395, -.060, .470), (.560, -.020, .250)], [W0, (.195, -.055, .520), (.345, -.115, .320), (.430, -.090, .060)], [W0, (.165, -.090, .455), (.250, -.140, .240), (.270, -.100, .010)], [E0, (.158, -.090, .215), (.142, -.105, .130), (.108, -.060, .020)], [S0, (.072, -.050, .24), (.058, -.050, .13), (.030, -.014, .030)]]
def lines(K, n):
    t = np.linspace(0, 1, n); return np.stack([CubicSpline([0, .36, .68, 1], A([tuple(p) for p in k]))(t) for k in K])
def wing(K, sag, n=120, m=33):
    """The skin between the lines: it bags between two fingers, and its free edge is cut in a curve."""
    t = np.linspace(0, 1, n); out_ = []; k_ = len(K) - 1
    for i in range(k_):
        s = np.linspace(0, 1, m)[:-1] if i < k_ - 1 else np.linspace(0, 1, m); cut = (.17, .15, .16, .10)[i]; T, S_ = np.meshgrid(t, s, indexing="ij"); T = T * (1 - cut * np.sin(np.pi * S_) ** .8 * T ** 1.5); a, b = (CubicSpline([0, .36, .68, 1], A([tuple(p) for p in K[j]]))(T) for j in (i, i + 1)); P = a + (b - a) * S_[..., None]; d = b - a; g = np.gradient(a + b, axis=0); N_ = un(np.cross(d, g) + 1e-9); N_ = N_ * np.where((N_ * (P - A([0, 0, .3]))).sum(-1, keepdims=True) > 0, 1, -1); w = np.linalg.norm(d, axis=-1); out_.append(P + N_ * (w * sag * np.sin(np.pi * S_) * (.5 + .5 * T) + .0035 * sag * 5 * np.sin(np.pi * 3 * S_) * np.sin(T * 5 + i) * np.minimum(1, w / .05))[..., None])
    return np.concatenate(out_, 1)
def wing_mesh(n=230, m=49):
    a, b = wing(CLOSED, .26, n, m), wing(OPEN, .10, n, m); q = a.shape[1]; c, t = np.meshgrid(np.linspace(0, 4, q), np.linspace(0, 1, n), indexing="ij"); c, t = c.T.ravel(), t.T.ravel(); P = b.reshape(-1, 3); n1, n2, n3 = noise(P, 9, 3, 4), noise(P, 34, 4, 3), noise(P, 130, 5, 2); w = c - np.round(c); edge_ = ss(.955, .99, t)
    vein = np.exp(-(((c * 7 + .10 * n2) % 1 - .5) / .085) ** 2) * ss(.02, .15, t); fine = np.exp(-(((c * 28 + .25 * n2) % 1 - .5) / .16) ** 2); el = ss(.62, .95, np.sin(t * 88 + 5 * n1 + 3 * np.sin(c * 3))) * ss(.1, .3, np.abs(w)); col = mixc(PLUM, WINE, np.clip(.45 + .5 * n1 + .15 * n3, 0, 1)); col = mixc(col, (.080, .100, .045), ss(.45, 1., t) * .55); col = mixc(col, (.26, .30, .12), vein * .55); col = mixc(col, (.14, .13, .07), fine * .28); col = mixc(col, (.030, .012, .028), el * .35); col = mixc(col, (.62, .60, .36), edge_ * .75); rel = .0007 * vein + .00025 * fine + .00045 * el + .0004 * n2
    wing_mesh.rel = rel; f = grid(n, q); out_ = []
    for v in (a, b): v = v.reshape(-1, 3); N = vnorm(v, f); out_.append(v + N * rel[:, None])
    return out_[0], out_[1], f, np.clip(col, 0, 1), np.clip(.46 - .10 * vein + .12 * n2, .2, .8)
def fingers(K):
    """Three long fingers, thin as canes, with knuckles."""
    L = []; X_ = lines(K, 70)
    for i in range(3): t = np.linspace(0, 1, 70); r = np.interp(t, [0, .1, .36, .68, .97, 1], [.0078, .0056, .0042, .0033, .0021, .0008]) * (1 + .55 * np.exp(-((t - .36) / .020) ** 2) + .5 * np.exp(-((t - .68) / .018) ** 2)); v, f = tube(X_[i], r, 12); L.append((v, f, mixc((.060, .032, .040), (.150, .090, .090), np.clip(.5 + .7 * noise(v, 40, 6, 3), 0, 1))))
    return merge(L)
# ---- body and head
def toes(s):
    """Five long toes curled round the bar they hold."""
    return [A([0, 0, 0]) + np.c_[np.full(11, s * (.0075 + .0066 * k)) + s * .002 * np.sin(np.linspace(0, 3, 11)), .0172 * np.sin(a), -.0172 * np.cos(a)] for k in range(5) for a in [np.linspace(np.pi * .93, -np.pi * (.42 + .03 * (k % 2)), 11)]]
def clay_body():
    C = Clay(); P = lambda a, b, ra, rb, m=.02, sq=(1, 0, 0), k=1.: C.pill("b", a, b, ra, rb, m, sq, k, mirror=0); B = lambda c, r, ax=(0, 0, 1), m=.03, side=(1, 0, 0): C.ball("b", c, r, ax, side, m, mirror=0)
    P((0, -.020, .125), (0, -.008, .300), .046, .064, .03, k=1.10); B((0, .006, .285), (.070, .078, .064)); B((0, .014, .200), (.078, .058, .056)); P((0, -.008, .31), (0, -.012, .400), .058, .046, .03); B((0, -.022, .120), (.044, .056, .044))
    for s in (1, -1):
        M = A([s, 1, 1]); S_, E, W = S0 * M, E0 * M, W0 * M; P(S_, E, .0200, .0125, .020); B(S_ * .62 + E * .38, (.045, .0180, .0190), E - S_, .014); P(E, W, .0125, .0078, .010); B(E * .74 + W * .26, (.070, .0165, .0150), W - E, .014); B(E, (.0118,) * 3, m=.010); P(S_ - UP * .012, E * .6 + W * .4, .0085, .0060, .020); B(W, (.0135, .0120, .0110), m=.008)
        Kn, An = A([s * .062, .022, .100]), A([s * .024, .004, .030]); P((s * .030, -.016, .135), Kn, .024, .0135, .018); P(Kn, An, .0130, .0068, .010); B(An, (.0110, .0095, .0090), m=.006)
        for T in toes(s): [P(T[i], T[i + 1], np.interp(i / 10, [0, .5, 1], [.0042, .0037, .0030]), np.interp((i + 1) / 10, [0, .5, 1], [.0042, .0037, .0030]), .0015) for i in range(10)]
        P(An, T[0] * (0, 1, 1) + A([s * .020, 0, 0]), .0085, .0100, .006)
        X = thumb(s); [P(X[i], X[i + 1], .0062, .0060, .003) for i in range(len(X) - 1)]
    return C
def thumb(s):
    """The thumbs reach across and hook into each other: that is the bar the next bat holds."""
    return spline([tuple(W0 * (s, 1, 1)), (s * .024, .004 * s, .6035), (0, .0055 * s, .6030), (-s * .018, .0050 * s, .5985), (-s * .026, .001 * s, .592)], 9)
EYE, ER = A([.158, .455, .066]), .088
def clay_head():
    """A flying fox's head: round skull, long narrow muzzle, two nostrils like short tubes with a groove between them."""
    C = Clay(); hd = Head(C, HAT, HSZ, HPI); b, p = hd.ball, hd.pill; b((0, .20, .045), (.28, .250, .235), melt=1.2, mirror=0); b((0, .40, .090), (.20, .195, .140), melt=1.3, mirror=0); p((0, .46, .005), (0, .855, -.040), .165, .084, 1.0, (1, 0, 0), 1.0, mirror=0); p((0, .50, .095), (0, .85, .020), .060, .042, 1.1, mirror=0); p((0, .845, -.098), (.110, .30, -.115), .046, .080, 1.0)
    b((.120, .30, -.030), (.17, .095, .130), (0, 1, .1), melt=1.3); b((.080, .66, -.038), (.15, .062, .064), (-.25, 1, 0), melt=.9); p((.150, .34, .135), (.120, .56, .140), .034, .026, 1.1); b(EYE + (.018, 0, 0), (ER * .98,) * 3, melt=.25, cut=1)
    b((.036, .915, -.018), (.040, .030, .030), (.35, 1, .1), melt=.25); b((.050, .953, -.016), (.022, .0125, .0135), (.55, 1, .05), melt=.10, cut=1); p((0, .930, .016), (0, .955, -.055), .0065, .0065, .18, cut=1, mirror=0); hd.eye, hd.er, hd.nose = EYE, ER, A([0, .925, -.018]); return C, hd
def skin_of(C, step):
    q = A([k[3:9] for k in C.q]); b = A([k[0] for k in C.q])[:, None] == 1; B = np.where(b, q[:, :3], q[:, 3:]); v, f = C.skin(np.minimum(q[:, :3], B).min(0) - .05, np.maximum(q[:, :3], B).max(0) + .05, step); N = C.normal(v, step * .8); f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; return v, f, N
def claws():
    L = []
    def one(X, d, n_, ln, r): q = np.linspace(0, 1, 10)[:, None]; v, f = tube(X + d * ln * q + n_ * ln * .45 * q ** 2, r * (1 - q[:, 0] ** 1.6 * .93), 8); L.append((v, f, mixc((.030, .024, .022), (.16, .13, .10), np.r_[np.repeat(q[:, 0], 8), 0, 1])))
    for s in (1, -1):
        for T in toes(s): d = unit(T[-1] - T[-2]); one(T[-1] - d * .001, d, unit(-T[-1] * (0, 1, 1)), .0130, .0026)
        X = thumb(s); d = unit(X[-1] - X[-2]); one(X[-1] - d * .002, d, A([s * .5, 0, -.6]), .020, .0052)
    return merge(L)
def petal(L_, W_, n=46, m=23, cup=.3, curl=.3, peak=.45, wave=0., seed=1):
    """One petal: stands along +z and faces +y. Returns points, faces, how far up, how far across."""
    u, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); w = PchipInterpolator([0, .08, peak, .82, .96, 1], [.16, .34, 1, .62, .18, .01])(u) * W_ * .5; x = a * w; y = cup * w * a ** 2 + -curl * L_ * u ** 2 * .5 - .05 * w * np.cos(a * np.pi * 5) * .5 + wave * W_ * np.sin(u * 17 + seed + a * 2) * np.abs(a) ** 2; return np.stack([x, y, L_ * u], -1).reshape(-1, 3), grid(n, m), u.ravel(), a.ravel()
def stand(v, root, d, fc):
    """Turns a petal so that it points along d and faces fc."""
    d = unit(A(d, float)); y = A(fc, float); y = unit(y - (y @ d) * d); return v @ np.stack([np.cross(y, d), y, d], 0) + A(root)
def petal_paint(v, u, a, base=IVORY, throat=(.30, .36, .12), seed=2, vein=(.42, .20, .32), k=.35): n1 = noise(v, 60, seed, 3); c = mixc(base, tuple(x * .80 for x in base), np.clip(.5 + .7 * n1, 0, 1)); c = mixc(c, throat, ss(.30, .0, u) * .7); return np.clip(mixc(c, vein, np.exp(-(((a * 3.5 + .5) % 1 - .5) / .10) ** 2) * k * ss(1., .6, u)), 0, 1)
def flower(scale=1., gold=False):
    """A necklace-orchid flower: five pale arms and a cupped lip with two dark combs. gold = the big glowing one."""
    L, G_ = [], []
    for an, ln, wd, pk in ((0, .036, .0135, .42), (118, .037, .0135, .42), (-118, .037, .0135, .42), (62, .034, .0072, .5), (-62, .034, .0072, .5)): r_ = np.radians(an); d = A([np.sin(r_), .22, np.cos(r_)]); v, f, u, a = petal(ln, wd, cup=.25, curl=.22, peak=pk); c = petal_paint(v, u, a, seed=int(an) % 7 + 2); v = stand(v, (0, 0, 0), d, (0, 1, 0)); L.append((v, f, c)); G_.append(np.zeros(len(v)))
    n, m = 60, 41; u, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); w = PchipInterpolator([0, .2, .5, .62, .85, 1], [.0035, .0075, .0092, .0068, .0098, .0050])(u); th = a * np.interp(u, [0, .5, .65, 1], [1.9, 1.75, .9, .5]); R = w / np.maximum(np.sin(np.minimum(np.interp(u, [0, .5, .65, 1], [1.9, 1.75, .9, .5]), np.pi / 2)), .3); Y = .003 + .020 * np.sin(u * 1.7) ** 1.0; Z = -.001 - .004 * u - .016 * u ** 2.6; P = np.stack([R * np.sin(th), Y + .0015 * np.sin(a * 22) * ss(.75, 1, u), Z + R * (1 - np.cos(th)) * 1.0 + .0010 * np.sin(a * 24 + 1) * ss(.7, 1, u)], -1).reshape(-1, 3); uu, aa = u.ravel(), a.ravel(); rid = np.exp(-((np.abs(aa) - .22) / .07) ** 2) * ss(.1, .25, uu) * ss(.92, .7, uu); P[:, 2] += .0016 * rid; c = petal_paint(P, uu, aa, seed=9, k=.0); mk = np.clip(ss(.30, .42, uu) * ss(.80, .68, uu) * ss(.72, .50, np.abs(aa) + .12 * np.sin(uu * 40)) + rid, 0, 1); c = mixc(c, (1.0, .50, .05) if gold else (.23, .035, .13), mk * .92); L.append((P, grid(n, m), np.clip(c, 0, 1))); G_.append(np.clip(mk * 1.2 + .5 * ss(.5, .1, uu), 0, 1))
    t = np.linspace(0, 1, 14); v, f = tube(np.c_[0 * t, .002 + .014 * np.sin(t * 1.5), .004 + .0035 * np.sin(t * 2.6)], np.interp(t, [0, .8, 1], [.0021, .0026, .0010]), 10); L.append((v, f, np.tile((.74, .72, .46), (len(v), 1)))); G_.append(np.zeros(len(v))); v, f, c = merge(L); return v * scale, f, c, np.concatenate(G_)
def vine():
    """The orchid on one bat: a stem that climbs its back, fat ribbed bulbs with long leaves at the hips, roots that hug the fur, and two flower stalks."""
    g = np.random.default_rng(12); L = []; X = spline([(0, -.012, .004), (-.030, -.050, .070), (.020, -.082, .160), (-.028, -.098, .270), (.018, -.088, .370), (-.012, -.050, .480), (0, -.014, .600)], 150); t = np.linspace(0, 1, 150); kn = np.exp(-((((t * 11) % 1) - .5) / .07) ** 2); v, f = tube(X, .0062 * (1 + .30 * kn), 14); L.append((v, f, mixc((.10, .13, .045), (.24, .20, .10), np.clip(.5 + .8 * noise(v, 50, 3, 3), 0, 1))))
    for z_, sd in ((.095, 1), (.120, -1), (.150, .3), (.300, -1)):
        i = int(np.argmin(np.abs(X[:, 2] - z_))); d = unit(A([sd * .9, -.75, .35])); h = .052; q = np.linspace(0, 1, 40); a = np.arange(36) / 36 * 2 * np.pi; r = .0155 * np.sin(np.pi * np.clip(q, 0, 1) ** .72) ** .75 + .0018; v, f = tube(X[i] + d * h * q[:, None], r, 36); N = vnorm(v, f); an = np.r_[np.tile(a, 40), 0, 0]; rb = np.cos(an * 7); v = v + N * (.0013 * rb)[:, None] * (1 if (N[:1440] * (v[:1440] - np.repeat(X[i] + d * h * q[:, None], 36, 0))).sum() > 0 else -1); L.append((v, f, mixc(mixc((.10, .17, .035), (.25, .31, .08), np.clip(.5 + .5 * rb + .4 * noise(v, 60, 8, 3), 0, 1)), (.32, .25, .13), np.r_[np.repeat(ss(.25, .0, q), 36), 1, 0]))); tp = X[i] + d * h
        for k in range(2): dl = unit(d + A([g.normal(0, .25) + (k - .5) * .5, -.25, .35])); pv, pf, u, w = petal(g.uniform(.16, .22), .030, 60, 15, cup=.35, curl=-.45 if k else .55, peak=.5); c = mixc((.040, .110, .022), (.115, .225, .045), np.clip(.5 + .5 * noise(pv, 30, k, 3) - .3 * np.exp(-(w / .08) ** 2), 0, 1)); L.append((stand(pv, tp, dl, -d + UP * .2), pf, mixc(c, (.16, .24, .07), np.exp(-(((w * 4) % 1 - .5) / .12) ** 2) * .35)))
    for q in range(16): i = int(g.integers(10, 130)); sd = g.choice([-1, 1]); n = 26; s = np.linspace(0, 1, n); ln = g.uniform(.05, .15); Y = X[i] + np.c_[sd * (.072 * np.sin(s * 1.9)) + .006 * np.sin(s * 11 + q), .030 * s ** 2 + .004 * np.sin(s * 9), ln * s]; v, f = tube(Y, np.interp(s, [0, .9, 1], [.0026, .0021, .0010]), 8); L.append((v, f, mixc((.42, .44, .36), (.26, .31, .17), np.r_[np.repeat(ss(.75, 1, s), 8), 0, 1])))
    ST = []
    for z_, sd, ln in ((.16, 1, .30), (.31, -1, .24)):                                          # flower stalks arch out and hang down; "down" is +z while it is modelled the right way up
        i = int(np.argmin(np.abs(X[:, 2] - z_))); s = np.linspace(0, 1, 60); Y = X[i] + np.c_[sd * (.085 * np.sin(s * 1.5)), -.105 * np.sin(np.clip(s * 1.5, 0, 1.57)), ln * s ** 1.35 - .05 * np.sin(s * np.pi)]; v, f = tube(Y, np.interp(s, [0, 1], [.0030, .0012]), 9); L.append((v, f, mixc((.15, .19, .05), (.36, .20, .10), np.r_[np.repeat(s, 9), 0, 1])))
        for k in range(8): j = int(14 + k * 45 / 7.5); sg = (-1) ** k; o = unit(A([sd * .55 + sg * .65, -.85, 0]) + g.normal(0, .16, 3)); R0 = Y[min(j, 59)]; tp = R0 + o * .024 + UP * .006; s2 = np.linspace(0, 1, 9)[:, None]; v, f = tube(R0 * (1 - s2) + tp * s2 - UP * .006 * np.sin(s2 * np.pi), .0011, 6); L.append((v, f, np.tile((.42, .30, .14), (len(v), 1)))); ST.append((tp, unit(o + UP * .30), g.uniform(.9, 1.15) * (1 - .25 * (k > 6))))
    return merge(L), ST
def parts(lite):
    """Everything one bat is made of. Each item: name, points, faces, colours, material, what carries it."""
    O = {}; g = np.random.default_rng(5); C = clay_body(); v, f, N = skin_of(C, .0016 if not lite else .0023); dF = cKDTree(np.concatenate([np.linspace(0, 1, 30)[:, None] * (b - a) + a for s in (1, -1) for a, b in ((E0 * (s, 1, 1), W0 * (s, 1, 1)),)] + [thumb(1), thumb(-1)])).query(v)[0]; low = ss(.075, .050, v[:, 2]); arm = np.clip(ss(.030, .016, dF) + low, 0, 1); n1, n2, n3 = noise(v, 16, 2, 4), noise(v, 75, 3, 3), noise(v, 260, 4, 2); wr = ss(.14, .0, np.abs(noise(v * (1, 1, 1.6), 90, 9, 2))); c = mixc((.055, .034, .036), (.145, .092, .088), np.clip(.5 + .6 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.028, .016, .018), wr * .6); O["skin"] = (v + N * (.0005 * n2 - .0006 * wr * arm + .0002 * n3)[:, None], f, c)
    far = ss(.016, .034, dF) * ss(.050, .085, v[:, 2]) * ss(.006, .016, np.linalg.norm(np.abs(v) * (1, 0, 1) - A([.066, 0, .322]), axis=1) * 0 + .02); k = 62000 if not lite else 15000; i = g.choice(len(v), k, p=far ** 4 / (far ** 4).sum()); p, n_ = v[i], N[i]; z = p[:, 2]; mane = ss(.275, .320, z + .012 * noise(p, 22, 8, 2)); lay = np.tile(A([0, 0, -1.]), (k, 1)) + n_ * 0 + g.normal(0, .10, (k, 3)); base = mixc((.016, .010, .011), (.070, .045, .038), np.clip(.45 + .5 * noise(p, 20, 6, 3) + g.normal(0, .18, k), 0, 1)); base = mixc(base, (.22, .18, .15), (g.random(k) < .10) * .8); man = mixc((.26, .18, .095), (.66, .52, .31), np.clip(.5 + .4 * noise(p, 26, 7, 3) + g.normal(0, .2, k), 0, 1)); man = mixc(man, (.20, .085, .15), ss(.31, .255, z) * .8); col = mixc(base, man, mane); ln = .020 + .020 * mane - .006 * ss(.14, .09, z); O["fur"] = (p, n_, lay, ln, col, .00016 if not lite else .00032)
    CH, hd = clay_head(); v, f, N = skin_of(CH, .00085 if not lite else .0013); h = hd.l(v); ax = np.abs(h[:, 0]); e = A(hd.eye); de = np.linalg.norm(np.c_[ax, h[:, 1:]] - e, axis=1); n1, n2 = noise(v, 60, 2, 3), noise(v, 300, 3, 3); no = np.exp(-(np.linalg.norm((h - A(hd.nose)) * (1, 1., 1.1), axis=1) / .068) ** 4); ml = -.088 + .012 * ss(.9, .6, h[:, 1]) + .030 * ss(.60, .40, h[:, 1]); mouth = np.exp(-((h[:, 2] - ml) / .0075) ** 2) * ss(.37, .43, h[:, 1]) * (np.abs(h[:, 0]) < .2); lip = np.exp(-((h[:, 2] - ml) / .030) ** 2) * ss(.40, .55, h[:, 1]); pore = ss(.25, .05, np.abs(noise(v, 620, 4, 2))); c = mixc((.045, .030, .032), (.125, .085, .078), np.clip(.5 + .5 * n1, 0, 1)); c = mixc(c, (.016, .012, .013), np.clip(no * .85 + ss(.108, .084, de) + mouth + lip * .6, 0, 1)); O["head"] = (v + N * (-.00022 * pore * no + .00010 * n2 - .0016 * mouth)[:, None], f, c, mixc(np.full(len(v), .55), np.full(len(v), .30), no) if 0 else .55 - .25 * no)
    bare = np.clip(no * 1.4 + ss(.112, .090, de) + lip * .55, 0, 1); k = 42000 if not lite else 11000; w = np.clip(1 - bare, 0, 1) ** 2; i = g.choice(len(v), k, p=w / w.sum()); p, n_, hh = v[i], N[i], h[i]; fwd = hd.v((0, 1, 0)); lay = np.tile(-fwd, (k, 1)) + g.normal(0, .12, (k, 3)) + (-UP) * ss(.45, .1, hh[:, 1])[:, None] * .5; ln = .0042 + .0125 * ss(.60, .10, hh[:, 1]); cf = mixc((.040, .028, .024), (.165, .120, .095), np.clip(.45 + .4 * noise(p, 60, 6, 3) + g.normal(0, .18, k), 0, 1)); cf = mixc(cf, (.60, .46, .27), ss(.20, .0, hh[:, 1]) * .9); cf = mixc(cf, (.66, .54, .34), np.exp(-(np.abs(hh[:, 0]) / .040) ** 2) * ss(.42, .55, hh[:, 1]) * ss(.0, .06, hh[:, 2]) * .75); cf = mixc(cf, (.030, .020, .024), ss(.17, .10, np.linalg.norm(np.c_[np.abs(hh[:, 0]), hh[:, 1:]] - e, axis=1)) * .8); O["headfur"] = (p, n_, lay, ln, cf, .00010 if not lite else .0002)
    L, Ex, Ld = [], [], []
    for s in (1, -1):
        ec = hd.w(e * (s, 1, 1)); fw = hd.v(unit((s * .78, .62, .06))); er = hd.er * HSZ; p, f, t, ph = ball_mesh(ec, er, fw, 64, .10, .4); L.append((p, f, np.clip(mixc(mixc((.002, .002, .002), (.110, .046, .017), ss(.44, .50, t)) * (1 + .35 * np.sin(ph * 31) * np.sin(ph * 12 + 1) * ss(.4, .6, t))[:, None], (.010, .006, .005), ss(.66, .84, t)), 0, 1))); e1 = unit(hd.v((0, 1, 0)) - (hd.v((0, 1, 0)) @ fw) * fw); e2 = np.cross(fw, e1); u_ = np.linspace(0, 2 * np.pi, 72); R_ = ec + fw * er * (.52 - .12 * np.cos(u_) ** 2)[:, None] + (e1 * np.cos(u_)[:, None] * .93 + e2 * np.sin(u_)[:, None] * .80) * er; lv, lf = tube(R_, er * .13, 10); Ld.append((lv, lf, np.tile((.026, .019, .019), (len(lv), 1))))
        root = hd.w((s * .170, .16, .150)); d = hd.v(unit((s * .75, -.10, .72))); pv, pf, u, a = petal(.082, .052, 70, 41, cup=.95, curl=-.10, peak=.42, wave=.03, seed=s); c = petal_paint(pv, u, a, base=(.62, .56, .44), throat=(.24, .10, .16), vein=(.34, .10, .24), k=.6); Ex.append((stand(pv, root, d, hd.v((s * .45, .9, 0))), pf, mixc(c, WINE, ss(.72, 1., u) * .55)))
    O["eyes"], O["ears"], O["lids"] = merge(L), merge(Ex), merge(Ld); L = []                                          # the ruff: long petals under the mane
    for q in range(15): a_ = 2 * np.pi * (q + .3 * g.normal()) / 15; o = A([np.sin(a_), np.cos(a_), 0]); ln = g.uniform(.060, .088); pv, pf, u, a = petal(ln, .024, 50, 21, cup=.4, curl=.55, peak=.42, wave=.04, seed=q); c = petal_paint(pv, u, a, seed=q + 2, k=.5); L.append((stand(pv, A([0, -.006, .322]) + o * A([.050, .046, 0]), unit(o * .95 - UP * g.uniform(.35, .75)), o * .5 + UP), pf, c))
    O["ruff"] = merge(L); O["claws"] = claws(); O["vine"], O["spots"] = vine(); return O, hd
# ---- putting five of them together
YAW = [150, -12, 168, 24, -6]                                                               # which way each one looks; the lowest looks at you
def glowing(nm, strength=3.):
    """Petal material whose marked lip shines (only the hook bloom)."""
    m = through(mat(nm, rough=.42, attr="Col", sss=.12, spec=.35), .38, (1.15, 1.1, .85)); T = m.node_tree; b = T.nodes["Principled BSDF"]; a = T.nodes.new("ShaderNodeAttribute"); a.attribute_name = "G"; x = T.nodes.new("ShaderNodeMath"); x.operation = "MULTIPLY"; x.inputs[1].default_value = strength; T.links.new(a.outputs["Fac"], x.inputs[0]); T.links.new(x.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = (1., .47, .06, 1); return m
def empty(S, n, par=None, loc=(0, 0, 0), rot=(0, 0, 0)): o = bpy.data.objects.new(n, None); S.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = rot; o.empty_display_size = .05; return o
def hairs(nm, D, m, seed, droop): p = Pelt(); q0 = set(bpy.data.objects); P_, N_, lay, ln, c, r = D; p.grow(P_, N_, lay, ln, np.clip(c, 0, 1), r, lift=.42, curl=.13, droop=droop, k=6, clump=.45, rng=np.random.default_rng(seed)); p.make(m); o = [o for o in bpy.data.objects if o not in q0][0]; o.name = nm; return o
def chain(S, lite):
    O, hd = parts(lite); sk = mat("BatSkin", rough=.5, attr="Col", sss=.05, spec=.4); hm = mat("BatHead", rough=.5, attr="Col", spec=.45); q = hm.node_tree.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; hm.node_tree.links.new(q.outputs["Fac"], hm.node_tree.nodes["Principled BSDF"].inputs["Roughness"]); pm = through(mat("Petal", rough=.45, attr="Col", sss=.1, spec=.35), .35, (1.15, 1.1, .85)); em = mat("BatEye", rough=.04, attr="Col", coat=1., spec=.8); vm = mat("Vine", rough=.45, attr="Col", spec=.4); cm = mat("Claw", rough=.3, attr="Col", spec=.5); wm = through(mat("WingLeaf", rough=.46, attr="Col", spec=.45), .42, (1.15, 1.25, 2.1)); wm.node_tree.nodes["Principled BSDF"].inputs["Sheen Weight"].default_value = .15; fm = fur_mat(.38)
    B_ = [add("Body", *O["skin"][:2], sk, O["skin"][2]), add("Claws", *O["claws"][:2], cm, O["claws"][2]), add("Ruff", *O["ruff"][:2], pm, O["ruff"][2]), add("OrchidVine", *O["vine"][:2], vm, O["vine"][2]), hairs("BodyFur", O["fur"], fm, 3, -.25)]; H = [add("Head", *O["head"][:2], hm, O["head"][2], dict(Ro=O["head"][3])), add("Eyes", *O["eyes"][:2], em, O["eyes"][2]), add("Eyelids", *O["lids"][:2], sk, O["lids"][2]), add("EarPetals", *O["ears"][:2], pm, O["ears"][2]), hairs("HeadFur", O["headfur"], fm, 4, -.12)]
    wa, wb, wf, wc, wr = wing_mesh(*((230, 49) if not lite else (120, 25))); fa, fb = fingers(CLOSED), fingers(OPEN); Wk = []
    for low_ in (0, 1):
        for s, n in ((1, ".R"), (-1, ".L")):
            M = A([s, 1, 1]); F = wf if s > 0 else wf[:, ::-1]; o = add("Wing" + n, wa * M, F, wm, wc); o2 = add("Fingers" + n, fa[0] * M, fa[1] if s > 0 else fa[1][:, ::-1], sk, fa[2])
            for ob, b in ((o, wb), (o2, fb[0])): ob.shape_key_add(name="Basis"); k = ob.shape_key_add(name="Open"); k.data.foreach_set("co", (b * M).astype(np.float32).ravel()); LOW_KEYS[ob.data.shape_keys.name] = low_; Wk.append(k)
            (LOW if low_ else UPP).extend([o, o2])
    fv, ff, fc, fg = flower(); fl = add("Flower", fv, ff, pm, fc); par = None; LK, BT, HD, FL = [], [], [], []; top = empty(S, "Chain"); src = B_ + H + LOW + UPP + [fl]
    def put(o, p, loc=(0, 0, 0), rot=(0, 0, 0), sc=1.): q = bpy.data.objects.new(o.name, o.data); S.collection.objects.link(q); q.parent = p; q.location = loc; q.rotation_euler = rot; q.scale = (sc,) * 3; return q
    for i in range(NB):
        L = empty(S, "Link%d" % (i + 1), LK[-1] if LK else top, (0, 0, -LINK if LK else 0)); LK.append(L); B = empty(S, "Bat%d" % (i + 1), L, rot=(0, np.pi, np.radians(YAW[i]))); BT.append(B); hp = empty(S, "Neck%d" % (i + 1), B, NK); HD.append(hp); [put(o, B) for o in B_ + (LOW if i == NB - 1 else UPP)]; [put(o, hp, -NK) for o in H]
        for at, d, z in O["spots"]:
            if i == NB - 1 and at[2] > .5: continue
            y = unit(d); x = unit(np.cross(y, -UP)); R = np.stack([x, y, np.cross(x, y)], 1); FL.append(put(fl, B, at, Matrix(R.tolist()).to_euler(), z))
    gv, gf, gc, gg = flower(3.3, True); o = add("HookBloom", gv, gf, glowing("HookPetal"), gc, dict(G=gg)); o.parent = BT[-1]; o.location = (0, .012, .640); o.rotation_euler = (np.radians(8), 0, 0); X = spline([(0, .002, .598), (.006, -.006, .618), (0, .004, .640)], 20); v, f = tube(X, .0042, 10); st = add("BloomStalk", v, f, vm, np.tile((.25, .27, .09), (len(v), 1))); st.parent = BT[-1]; l = bpy.data.lights.new("HookGlow", "POINT"); l.energy = .16; l.color = (1., .58, .18); l.shadow_soft_size = .03; lo = bpy.data.objects.new("HookGlow", l); S.collection.objects.link(lo); lo.parent = BT[-1]; lo.location = (0, .085, .66)
    [bpy.data.objects.remove(o) for o in src]; move(LK, BT, HD, FL, Wk, o); return top
UPP, LOW = [], []
def move(LK, BT, HD, FL, Wk, bloom):
    """The lowest one pumps: it opens its wings at the end of each swing. The push runs up the chain, so every bat follows a little later."""
    w = 2 * np.pi / (LOOP / 2); g = np.random.default_rng(3); ky = lambda o, n, f: o.keyframe_insert(n, frame=f)
    for f in range(1, LOOP + 2, 6):
        t = f - 1
        for i, L in enumerate(LK): L.rotation_euler = (np.radians(1.6 * np.sin(w * t * .5 - .5 * i + 1)), np.radians((7.5 if i == 0 else 2.2 + 1.1 * i) * np.sin(w * t - .42 * i)), 0); ky(L, "rotation_euler", f)
        for i, h in enumerate(HD): u = w * .5 * t; h.rotation_euler = (np.radians(4 * np.sin(u * 2 + 2 * i)), 0, np.radians(15 * np.sin(u + 1.9 * i) ** 3 + 6 * np.sin(2 * u + i))); ky(h, "rotation_euler", f)
    for o in FL:
        r0 = tuple(o.rotation_euler); p, a = g.uniform(0, 6), g.uniform(.04, .10)
        for f in range(1, LOOP + 2, 12): t = f - 1; o.rotation_euler = (r0[0] + a * np.sin(w * t * 2 + p), r0[1] + a * np.sin(w * t + p), r0[2]); ky(o, "rotation_euler", f)
    for k in Wk:
        lw = LOW_KEYS.get(k.id_data.name, 0)
        for f in range(1, LOOP + 2, 6): t = f - 1; k.value = float(np.clip(.52 + .40 * np.sin(w * 2 * t - 1.2), 0, 1)) if lw else float(.05 + .05 * np.sin(w * t)); k.keyframe_insert("value", frame=f)
LOW_KEYS = {}
# ---- the place: a giant limb over the fog, at dusk
def limb(S, lite):
    g = np.random.default_rng(21); n, m = (700, 420) if not lite else (300, 180); X = spline([(-6.5, -1.6, -.9), (-3.2, -.5, .12), (-.9, 0, .33), (.6, 0, .335), (3.0, -.3, .62), (7, -1.2, 1.5)], n); r = np.interp(np.linspace(0, 1, n), [0, .4, .6, 1], [.52, .335, .315, .24]); v, f = tube(X, r, m); N = vnorm(v, f); ax = np.r_[np.repeat(X, m, 0), X[:1], X[-1:]]; N = N if (N * (v - ax)).sum() > 0 else -N; a = np.r_[np.tile(np.arange(m) / m * 2 * np.pi, n), 0, 0]; sg = np.r_[np.repeat(np.linspace(0, 14, n), m), 0, 14]; Q = np.c_[np.cos(a) * 1.1, np.sin(a) * 1.1, sg * .35]; wob = Q + .10 * np.stack([noise(Q, 2, 42 + q, 3) for q in range(3)], 1); rid = np.abs(noise(wob, 4.2, 46, 3)); crk = ss(.15, 0, rid); n2, n3 = noise(v, 6, 47, 4), noise(v, 24, 48, 3); rr = .030 * noise(Q, 2, 41, 3) + .016 * n2 + .006 * n3 - .034 * crk; near = np.exp(-((v[:, 0]) / .10) ** 2) * (N[:, 2] < -.2); v = v + N * (rr * (1 - near))[:, None]
    c = mixc((.060, .048, .040), (.190, .160, .130), np.clip(.5 + .4 * n2 + .35 * n3, 0, 1)); c = mixc(c, (.012, .010, .008), crk * .9); li = ss(.28, .42, noise(v, 3, 51, 4) + .15 * n3); c = mixc(c, mixc((.20, .25, .21), (.42, .47, .40), np.clip(.5 + .8 * n3, 0, 1)), li * .75); mo = ss(-.25, .35, N[:, 2] + .5 * noise(v, 2.2, 52, 4) + .2 * n2); c = mixc(c, (.032, .060, .014), mo * .85); add("Limb", v, f, CKT.fogged(mat("LimbBark", rough=.88, attr="Col", bump=.5, scale=60)), np.clip(c, 0, 1)); k = 60000 if not lite else 9000; w = mo * (np.abs(v[:, 0]) < 3.2); i = g.choice(len(v), k, p=w / w.sum()); p = Pelt(); p.grow(v[i], N[i], g.normal(0, 1, (k, 3)) + (0, 0, -.5), g.uniform(.02, .07, k), mixc((.035, .075, .012), (.14, .20, .040), g.random(k)), .0012, lift=1., curl=.35, droop=.5, k=4, clump=.5, rng=g); p.make(mat("LimbMoss", rough=.7, attr="Col"))
    L = []                                                                              # the bar the first one holds: a loop of old vine round the limb
    a = np.linspace(0, 2 * np.pi, 160); Y = np.c_[.05 * np.sin(a * 2), .385 * np.sin(a), .333 - .345 * np.cos(a)]; Y = Y[:-1]; z0 = Y[:, 2].min(); Y[:, 2] -= 0; bar = spline([(-.30, .10, .10), (-.12, .012, .005), (0, 0, 0), (.12, -.012, .006), (.30, -.10, .11)], 80); v, f = tube(bar, .0125 * (1 + .2 * noise(bar, 20, 3, 2)), 14); L.append((v, f, mixc((.09, .07, .05), (.22, .19, .13), np.clip(.5 + noise(v, 50, 3, 3), 0, 1))))
    for q in range(26): x0 = g.uniform(-3, 3); ln = g.uniform(.4, 2.6) * (1 if abs(x0) > .5 else .25); s = np.linspace(0, 1, 50); i = int(np.argmin(np.abs(X[:, 0] - x0))); Y = X[i] + A([0, g.uniform(-.2, .2), -.27]) + np.c_[.05 * np.sin(s * 5 + q) * s, .05 * np.cos(s * 4 + q) * s, -ln * s]; v, f = tube(Y, np.interp(s, [0, 1], [g.uniform(.004, .010), .0016]), 7); L.append((v, f, mixc((.10, .09, .06), (.20, .22, .12), np.clip(.5 + noise(v, 9, q, 2), 0, 1))))
    add("HangingVines", *merge(L)[:2], CKT.fogged(mat("VineWood", rough=.8, attr="Col")), merge(L)[2]); lv, lf, (u, w) = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), 1., .17, .25, (.7, .6), .03, 9, 5, 1, -.15); SV, SF, SC = [], [], []
    for q in range(34): t = q / 33; sd = (-1) ** q; R_ = np.array(Matrix.Rotation(-1.25 * sd, 3, "Z") @ Matrix.Rotation(-.15, 3, "X")); SV.append(lv @ R_.T * (.26 * np.sin(np.pi * (.12 + .86 * t)) ** .8) + A([0, t, .42 * t - .62 * t * t])); SF.append(lf); SC.append(mixc((.030, .085, .016), (.105, .205, .045), u) * (.85 + .3 * t))
    at, Rr, sz = [], [], []
    for q in range(20):
        x0 = g.uniform(-3.4, 3.6); i = int(np.argmin(np.abs(X[:, 0] - x0)))
        for _ in range(6): d = unit(A([g.normal(0, .7), g.normal(0, .9), g.uniform(.1, .9)])); x = unit(np.cross(d, UP)); Rr.append(np.stack([x, d, np.cross(x, d)], 1)); at.append(X[i] + A([0, .10 * np.sign(d[1]), .26])); sz.append(g.uniform(.22, .55))
    scatter("LimbFerns", *merge([*zip(SV, SF, SC)]), A(at), A(Rr), A(sz), g.uniform(.7, 1.3, (len(at), 1)) * A([[1, 1, 1]]), through(mat("FernLeaf", rough=.4, attr="Col"), .4, (1.4, 1.6, .5)))
SUNV = unit((-.62, -.74, .26))
def scene(S, lite):
    for o in list(S.objects): bpy.data.objects.remove(o)
    CKT.FOG, CKT.GLOW, CKT.SUN = (.100, .125, .200), (.86, .45, .36), SUNV; CKT.cloudforest(S, lite); ql = set(S.objects); limb(S, lite); q0 = set(S.objects); lm = bpy.data.collections.new("OneLimb"); S.collection.children.link(lm); [(S.collection.objects.unlink(o), lm.objects.link(o)) for o in q0 - ql]; top = chain(S, lite); mine = [o for o in S.objects if o not in q0]; col = bpy.data.collections.new("OneChain"); S.collection.children.link(col)
    for o in mine: S.collection.objects.unlink(o); col.objects.link(o)
    for x, y, z, r, lr in ((-2.5, -1.9, .0, 1.4, 3.5), (2.6, -2.6, .35, 2.6, -.45), (1.0, -5.6, .2, .4, 2.9)):
        e = bpy.data.objects.new("FarLimb", None); e.instance_type = "COLLECTION"; e.instance_collection = lm; S.collection.objects.link(e); e.location = (x, y, z); e.rotation_euler = (0, 0, lr)         # every chain needs its own branch to hold
        e = bpy.data.objects.new("FarChain", None); e.instance_type = "COLLECTION"; e.instance_collection = col; S.collection.objects.link(e); e.location = (x, y, z); e.rotation_euler = (0, 0, r)
    l = bpy.data.lights.new("LowSun", "SUN"); l.energy = 7.5; l.angle = np.radians(2); l.color = (1, .74, .56); o = bpy.data.objects.new("LowSun", l); S.collection.objects.link(o); o.rotation_euler = V(SUNV).to_track_quat("Z", "Y").to_euler()
    for nm, at, en, sz, c in (("SkyFill", (1.8, 3.6, .4), 95., 2.6, (.72, .82, 1.)), ("FogBounce", (0, 1.2, -5.2), 30., 3., (.70, .78, 1.))): l = bpy.data.lights.new(nm, "AREA"); l.energy = en; l.shape = "DISK"; l.size = sz; l.color = c; o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V((0, 0, -1.7)) - V(at)).to_track_quat("-Z", "Y").to_euler()
    return top
VIEW = dict(main=(30, (.95, 4.7, -2.25), (.10, 0, -1.72), 41, 5.6), below=(84, (.75, 1.55, -4.15), (.0, 0, -1.9), 27, 5.6))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "face", "below", "film", "one") if q in sys.argv] or ["main", "face", "below"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=5, grass=0, litter=20, lite=True); S = bpy.context.scene; size = (int(1300 * z), int(1000 * z)); top = scene(S, lite); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.render.use_persistent_data = False; S.cycles.max_bounces = 6; S.cycles.transparent_max_bounces = 14; S.view_settings.exposure = .40
    if lite: f, at, to, ln, fs = VIEW["main"]; S.frame_set(f); photo("", at, to, ln, (1430, 1100), 32, fs, take=False); ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    for k in ("main", "below"):
        if k in only: f, at, to, ln, fs = VIEW[k]; S.frame_set(f); photo(out if k == "main" else out.replace(".png", "_%s.png" % k), at, to, ln, size, spp, fs)
    if "face" in only: S.frame_set(150); M = bpy.data.objects["Bat%d" % NB].matrix_world.copy(); w = lambda p: tuple(M @ V(p)); photo(out.replace(".png", "_face.png"), w((-.30, .95, .60)), w((.0, .02, .470)), 62, size, spp, 8., w((.02, .09, .47)))
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (.9, 5.4, -2.0), (.0, 0, -1.6), 34, size, spp, 8.)) for fr in range(1, 217, 27)]
