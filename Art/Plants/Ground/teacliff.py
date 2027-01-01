"""
teacliff.py  -  Teacliff camellia: tea bush + rock fig, about 2.5 m wide, growing straight out of a bare cliff. Food.
The whole bush hangs on ONE root. It climbs the rock like an arm and ends in a hand, and the hand is alive: one finger at a time lets go, feels about, and grips again.
A stretch of the root stands clear of the rock. That is the hook point, so that is where the gold lichen grows.
The food is the flush: two new leaves and a bud. Pick it and a new one uncurls, copper first, then silver-green when it is ready.
From photos: the rock fig's pale roots, poured over the stone and forking into every crack; the tea leaf's small teeth and puffed-up skin between the veins; the white flower, its petals cupped and crinkled round a brush of yellow.
Metres. The cliff faces -y and the root's shoulder is at the origin. Run: python3 teacliff.py <picture or blend> <size> <samples> [main|hand|flush|film]
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Props")); from hook_points import *
LOOP = 240; PICK = 60; UP = A([0, 0, 1.]); OUT_ = A([0, -1., 0])
un = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
G_ = np.random.default_rng(11); LAY = np.cumsum(np.r_[-11., np.where(G_.random(60) < .3, G_.uniform(.10, .30, 60), G_.uniform(.7, 2.1, 60))]); JOI = [np.sort(G_.uniform(-12, 12, int(G_.integers(5, 13)))) for _ in LAY]; OFF = [G_.normal(0, .036, 24) for _ in LAY]; TIL = [G_.normal(0, .020, (24, 2)) for _ in LAY]
CHP = np.c_[G_.uniform(-12, 12, 2600), G_.uniform(-10, 10, 2600)]; CHT = G_.normal(0, .11, (2600, 2)); CHO = G_.uniform(-.022, .022, 2600); CTR = cKDTree(CHP * (1, 1.5))
def face(x, z, fine=True):
    """The cliff as a height map: beds of old sandstone, split into blocks by joints. Returns how far back it is, and how deep in a crack each spot is."""
    x, z = np.asarray(x, float).ravel(), np.asarray(z, float).ravel(); P = np.c_[x, z, 0 * x]; w1 = noise(P, .22, 1, 3); zz = z + .10 * w1 + .07 * x + .015 * noise(P, 1.7, 2, 3); xx = x + .05 * noise(P, 1.1, 3, 3) - .10 * z; i = np.clip(np.searchsorted(LAY, zz) - 1, 0, len(LAY) - 2); y = np.zeros(len(x)); ed = np.zeros(len(x))
    for k in np.unique(i):
        q = i == k; J = JOI[k]; j = np.searchsorted(J, xx[q]); a, b = np.r_[-20, J][j], np.r_[J, 20][j]; dz = np.minimum(zz[q] - LAY[k], LAY[k + 1] - zz[q]); dx = np.minimum(xx[q] - a, b - xx[q]); d = np.minimum(dz, dx * 1.3); y[q] = OFF[k][j] + TIL[k][j, 0] * (xx[q] - (a + b) / 2).clip(-1, 1) + TIL[k][j, 1] * (zz[q] - LAY[k]) * 2; ed[q] = np.exp(-(d / .009) ** 2); y[q] += .014 * np.exp(-d / .012) + .045 * ed[q]
    y += .30 * noise(P, .10, 5, 2) + .035 * noise(P, 1.3, 6, 4) + .10 * z * .25
    _, c = CTR.query(np.c_[x + .05 * noise(P, 2.3, 12, 3), z + .05 * noise(P, 2.1, 13, 3)] * (1, 1.5)); dl = np.c_[x, z] - CHP[c]; chip = ss(-.15, .35, noise(P, .55, 14, 3)); y += chip * (CHO[c] + dl[:, 0] * CHT[c, 0] + dl[:, 1] * CHT[c, 1])
    if fine: bed = noise(np.c_[x * .8, zz * 7, 0 * x], 1., 7, 4); y += .0035 * bed + .0065 * noise(P, 5, 8, 5) + .0030 * noise(P, 26, 9, 4) + .010 * ss(.5, .75, noise(P, 2.6, 10, 3))
    return y, ed
Y0 = float(np.mean(face(A([0, .05, -.05]), A([0, .05, -.05]), False)[0]))
back = lambda x, z, fine=True: (lambda r: (r[0] - Y0, r[1]))(face(x, z, fine))
def front(x, z, r=.07):
    """The rock a root lies on: the parts that stick out, not the cracks."""
    a = np.linspace(0, 2 * np.pi, 9)[:-1]; x, z = np.atleast_1d(x), np.atleast_1d(z); S_ = np.stack([back(x + r * np.cos(t), z + r * np.sin(t), False)[0] for t in a] + [back(x, z, False)[0]]); return np.percentile(S_, 25, axis=0)
def sm(x, k):
    x = np.pad(x, k, mode="edge"); return np.convolve(x, np.hanning(2 * k + 3)[1:-1] / np.hanning(2 * k + 3).sum(), "same")[k:-k]
def rocks(q=1.):
    """A fine sheet where the plant is, coarser ones further out."""
    L = []; k_ = lambda n: int(n * q)
    def sheet_(x, z, hole=None):
        X, Z = np.meshgrid(x, z, indexing="ij"); y, ed = back(X, Z); v = np.c_[X.ravel(), y, Z.ravel()]; f = grid(len(x), len(z))
        if hole: c = v[f].mean(1); f = f[~((c[:, 0] > hole[0]) & (c[:, 0] < hole[1]) & (c[:, 2] > hole[2]) & (c[:, 2] < hole[3]))]
        f = f if vnorm(v, f)[:, 1].mean() < 0 else f[:, ::-1]; L.append((v, f, ed))
    bx = (-3.0, 1.5, -1.3, 2.7); sheet_(np.linspace(-3.02, 1.52, k_(1250)), np.linspace(-1.32, 2.72, k_(1120))); sheet_(np.r_[np.linspace(-11, -3.0, k_(420)), np.linspace(-2.99, 1.49, 230), np.linspace(1.5, 11, k_(640))], np.r_[np.linspace(-9, -1.3, k_(480)), np.linspace(-1.29, 2.69, 220), np.linspace(2.7, 9, k_(380))], bx); return L
def rockpaint(v, f, ed):
    P = v * A([1, .4, 1]); n1, n2, n3 = noise(P, .5, 21, 4), noise(P, 3.1, 22, 4), noise(P, 15, 23, 3); N = vnorm(v, f); c = mixc((.150, .082, .046), (.350, .215, .122), np.clip(.5 + .45 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.245, .225, .200), ss(.0, .7, noise(P, .33, 24, 3)) * .75); c = c * (1 + .16 * n3)[:, None]
    st = ss(.10, .60, noise(P * A([5.0, 1, .34]), .55, 25, 4) + .25 * n2); c = mixc(c, (.040, .036, .034), st * .80); w = ss(.35, .7, noise(P * A([6, 1, .4]), .6, 26, 3)); c = mixc(c, (.50, .46, .40), w * .35); li = ss(.40, .50, noise(P, 4.2, 27, 4)) * ss(-.3, .4, n1); c = mixc(c, mixc((.36, .37, .31), (.20, .235, .135), np.clip(.5 + n3, 0, 1)), li * .65); led = ss(.25, .70, N[:, 2]); c = mixc(c, (.060, .085, .020), led * ss(-.35, .25, n2) * .85); c = mixc(c, (.022, .017, .013), np.clip(ed * 1.1, 0, 1) * .85); return np.clip(c, 0, 1), N, led * ss(-.35, .25, n2)
def arm(seed=6):
    """The one root: a path up the rock, its five fingers, and every finger's own forks. A piece = points, radii, finger number (-1 = arm), how far along the finger."""
    g = np.random.default_rng(seed); K = A([(.10, -.34), (.05, -.14), (-.06, .05), (-.30, .16), (-.56, .18), (-.76, .36), (-.78, .64), (-.94, .88), (-1.14, 1.00)]); Q = spline(np.c_[K[:, 0], 0 * K[:, 0], K[:, 1]], 90); t = np.linspace(0, 1, 90); r = np.interp(t, [0, .10, .25, .5, .8, 1], [.040, .095, .112, .078, .066, .070]); arch = np.exp(-(((t - .50) / .13) ** 2) ** 1.5); y = sm(front(Q[:, 0], Q[:, 2]), 5) - r * .35 - .175 * arch; X = np.c_[Q[:, 0], y, Q[:, 2]]; L = [(X, r, -1, 0 * t)]; palm = X[-1]; F = []
    for k, (an, ln) in enumerate(((3.75, .95), (2.95, 1.20), (2.30, 1.35), (1.62, 1.30), (.90, 1.10))):                # the hand, spread over the stone above
        m = 64; s = np.linspace(0, 1, m); a = an + .55 * np.sin(s * 7.5 + k * 1.9) * (.4 + .6 * s) + .22 * np.sin(s * 19 + k * 3) + (an - 2.3) * .2 * s; st = ln / (m - 1); x = palm[0] + np.cumsum(np.cos(a)) * st; z = palm[2] + np.cumsum(np.sin(a)) * st; rr = (.040 * (1 - s) ** .55 * (1 + .16 * np.sin(s * 17 + k)) + .0075); yy = sm(front(x, z, .05), 4) - rr * .30 - .050 * np.exp(-((s - .28) / .16) ** 2); yy[:10] = palm[1] * (1 - s[:10] / s[10]) + yy[:10] * (s[:10] / s[10]); X_ = np.c_[x, yy, z]; L.append((X_, rr, k, s)); F.append(X_)
        for j in range(6):                                                               # forks that go looking for cracks
            i0 = int(m * (.22 + .125 * j)) ; n = 30; s2 = np.linspace(0, 1, n); a2 = a[i0] + (1 if j % 2 else -1) * (.85 - .5 * s2) + .55 * np.sin(s2 * 8 + j * 2); l2 = ln * (.46 - .05 * j); x2 = X_[i0, 0] + np.cumsum(np.cos(a2)) * l2 / n; z2 = X_[i0, 2] + np.cumsum(np.sin(a2)) * l2 / n; r2 = rr[i0] * .55 * (1 - s2) ** .6 + .0048; y2 = sm(front(x2, z2, .035), 3) - r2 * .25; y2[:6] = X_[i0, 1] * (1 - s2[:6] / s2[6]) + y2[:6] * (s2[:6] / s2[6]); L.append((np.c_[x2, y2, z2], r2, k, s[i0] + s2 * (1 - s[i0]) * .9))
    for sx, l_ in ((1, .46), (-1, .34)):                                                   # the heel: it pushes, the hand pulls
        s = np.linspace(0, 1, 24); x = .04 + sx * l_ * s ** 1.2 * .8; z = -.14 - .30 * s; L.append((np.c_[x, front(x, z, .05) - .02 - .03 * (1 - s), z], .075 * (1 - s) ** .7 + .012, -1, 0 * s))
    T = spline([(0, -.02, .02), (.02, -.17, -.05), (.05, -.36, -.06), (.04, -.55, .04), (.03, -.68, .20)], 60); L.append((T, np.interp(np.linspace(0, 1, 60), [0, .2, 1], [.135, .105, .080]), -2, np.linspace(0, 1, 60))); return L, F, T
def body(L):
    """Every finger gets a skin of its own, so one can lift without dragging its neighbour."""
    V_, F_, N_, W_, n = [], [], [], [], 0
    for grp in ((-1, -2), (0,), (1,), (2,), (3,), (4,)):
        c = Clay(); M = [q for q in L if q[2] in grp]
        for X, r, k, s in M:
            st = 2 if len(X) > 40 else 3; I = np.r_[np.arange(0, len(X) - 1, st), len(X) - 1]
            for a, b in zip(I[:-1], I[1:]): c.pill("r", X[a], X[b], float(r[a]), float(r[b]), melt=.030 if k == -1 else .010, sq=(0, 1, 0), k=1. if k == -2 else .80, mirror=0)
        al = np.concatenate([q[0] for q in M]); v, f = c.skin(al.min(0) - .17, al.max(0) + .17, .0075); V_.append(v); F_.append(f + n); N_.append(c.normal(v)); W_.append(who(v, M)); n += len(v)
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(N_), [np.concatenate(q) for q in zip(*W_)]
def who(v, L):
    X = np.concatenate([q[0] for q in L]); k = np.concatenate([np.full(len(q[0]), q[2]) for q in L]); s = np.concatenate([q[3] for q in L]); T = np.concatenate([un(np.gradient(q[0], axis=0)) for q in L]); R = np.concatenate([q[1] for q in L]); d, i = cKDTree(X).query(v, k=6); w = np.exp(-(d / (d[:, :1] + .012)) ** 2 * 2); w /= w.sum(1, keepdims=True); return k[i[:, 0]], (s[i] * w).sum(1), T[i[:, 0]], R[i[:, 0]], d[:, 0]
def lift(v, k, s, q, F):
    """One finger peels off from its tip, curls up and away from the rock."""
    h = (k == q) * ss(.10, 1., s); d = un(F[q][-1] - F[q][8]); return OUT_ * (.30 * h)[:, None] - d * (.09 * h ** 2.2)[:, None] + UP * (.05 * h)[:, None]
def bark(v, N, W):
    k, s, T, R, d = W; al = (v * T).sum(1); n1, n2, n3 = noise(v, 2.2, 31, 4), noise(v, 11, 32, 4), noise(v, 42, 33, 3); wr = np.abs(np.sin(al * 105 + 3 * n1 + 1.5 * n2)) ** 5 * ss(-.5, .4, n2); fl = np.abs(noise(v - T * (al * .82)[:, None], 16, 34, 3)); gro = ss(.16, .0, fl) * ss(.03, .08, R); len_ = ss(.50, .62, noise(v + T * (al * .5)[:, None], 27, 35, 2))
    h = .0046 * n2 + .0014 * n3 - .0022 * wr - .0085 * gro + .0028 * len_; v2 = v + N * (h * np.clip(R / .05, .42, 1.))[:, None]
    c = mixc((.120, .090, .064), (.345, .285, .215), np.clip(.5 + .42 * n1 + .35 * n2 + .12 * n3, 0, 1)); c = mixc(c, (.230, .105, .050), ss(.05, .55, noise(v, 4.1, 36, 3)) * .6); c = mixc(c, c * .42, wr * .62); c = mixc(c, (.085, .060, .042), gro * .75); c = mixc(c, (.46, .43, .36), len_ * .55); c = mixc(c, (.42, .37, .22), ss(.6, 1., s) * (k >= 0) * .5); y, _ = back(v[:, 0], v[:, 2], False); near = np.exp(-np.clip(y - v[:, 1], 0, None) / .016); c = mixc(c, (.080, .062, .040), near * .7 * (k != -2)); c = mixc(c, (.075, .100, .028), ss(.25, .8, N[:, 2]) * ss(.0, .5, n1 - .2 * n3) * .55); return v2, np.clip(c, 0, 1), k, s
def threads(L, seed=3):
    """Fine root hairs that fan out from the forks. They lift with their finger."""
    g = np.random.default_rng(seed); V_, K_, S_ = [], [], []; src = [q for q in L if q[2] >= 0]
    for X, r, k, s in src:
        for _ in range(16 if len(X) > 40 else 9):
            i = int(g.integers(len(X) // 4, len(X) - 2)); d = un(X[i + 1] - X[i]); a = np.arctan2(d[2], d[0]) + g.normal(0, .7); ln = g.uniform(.05, .24); n = 16; u = np.linspace(0, 1, n); a = a + np.cumsum(g.normal(0, .16, n)); x, z = X[i, 0] + np.cumsum(np.cos(a)) * ln / n, X[i, 2] + np.cumsum(np.sin(a)) * ln / n; rr = g.uniform(.0022, .0052) * (1 - u) ** .6 + .0006; y = sm(front(x, z, .015), 2) - rr * .2; y[:4] = X[i, 1] * (1 - u[:4] / u[4]) + y[:4] * (u[:4] / u[4]); v, f = tube(np.c_[x, y, z], rr, 6, up=(0, 1, 0)); V_.append((v, f)); ss_ = np.clip(s[i] + u * (1 - s[i]) * .5, 0, 1); K_.append(np.full(len(v), k)); S_.append(np.r_[np.repeat(ss_, 6), ss_[0], ss_[-1]])
    v, f = join(V_); return v, f, np.concatenate(K_), np.concatenate(S_)
def tealeaf(L, W, seed, young=0., n=34, m=11):
    """One tea leaf, lying along +x with its face up: small teeth, a sunk middle rib, skin that puffs up between the side veins, a tip that turns down."""
    g = np.random.default_rng(seed); u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); pr = np.sin(np.pi * u ** .86) ** .80 * (1 - .25 * u); pr = np.maximum(pr, .05 * (1 - u)); th = 1 + .050 * (((u * 15) % 1) - .5) * (np.abs(w) > .95) * (1 - young); hw = W * pr * th; vein = np.abs(np.sin((u * 7.5 - np.abs(w) * 1.15) * np.pi)); puff = (vein ** .6) * np.clip(1 - np.abs(w) ** 6, 0, 1) * np.abs(w) ** .35; fold = .22 + 1.05 * young; y = hw * w * np.cos(fold * np.abs(w)); z = hw * np.abs(w) * np.sin(fold) * (1 - .25 * np.abs(w)) + .020 * W * 4 * puff * .22 * (1 - .6 * young) + .05 * W * np.sin(u * 9 + seed + 2 * w) * np.abs(w) ** 2; x = L * u; z = z - L * (.16 - .22 * young) * u ** 2 * (1 + .6 * u) + L * .10 * u; tw = g.normal(0, .25) * u; y, z = y * np.cos(tw) - z * np.sin(tw), y * np.sin(tw) + z * np.cos(tw); v = np.stack([x, y, z], -1).reshape(-1, 3); rib = np.exp(-(w / .050) ** 2); ve = (1 - vein) ** 3 * (np.abs(w) < .92)
    q = noise(v / L, 2.2, seed, 3).reshape(n, m); c = mixc((.014, .052, .012), (.050, .135, .022), np.clip(.42 + .45 * q + .25 * puff, 0, 1)); c = mixc(c, (.125, .215, .055), np.clip(.85 * rib + .30 * ve, 0, 1)); c = mixc(c, (.12, .20, .04), (np.abs(w) > .95) * .5)
    if young: c = mixc((.200, .340, .075), (.38, .54, .17), np.clip(.45 + .5 * q + .3 * (1 - u), 0, 1)); c = mixc(c, (.52, .66, .32), np.clip(rib + .3 * ve, 0, 1) * .35)
    f = grid(n, m); return v, (f if vnorm(v, f)[:, 2].mean() > 0 else f[:, ::-1]), np.clip(c, 0, 1).reshape(-1, 3)
def turn(d, up): x = unit(d); y = unit(np.cross(up + 1e-4, x)); return np.stack([x, y, np.cross(x, y)], 1)
def merge3(L): n = 0; V_, F_, C_ = [], [], []; [(V_.append(v), F_.append(np.asarray(f) + sum(len(q) for q in V_[:-1])), C_.append(c)) for v, f, c in L]; return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_)
def spray(seed):
    """A twig along +z with its grown leaves, each on a short stalk."""
    g = np.random.default_rng(seed); n = int(g.integers(7, 10)); H = .20; X = spline([(0, 0, 0), (*g.normal(0, .010, 2), H * .5), (*g.normal(0, .016, 2), H)], 30); tv, tf = tube(X, np.linspace(.0048, .0026, 30), 7); L = [(tv, tf, mixc((.16, .11, .065), (.17, .23, .06), np.r_[np.repeat(np.linspace(0, 1, 30), 7), 0, 1]))]
    for j in range(n):
        t = (j + .6) / n; p = X[int(t * 29)]; a = j * 2.4 + g.normal(0, .2); el = np.radians(8 + 42 * t + g.normal(0, 9)); d = A([np.cos(a) * np.cos(el), np.sin(a) * np.cos(el), np.sin(el)]); ln = g.uniform(.105, .150) * (1 - .22 * t); q = p + d * .010; sv, sf = tube(np.stack([p, p + d * .006, q + d * .004]), A([.0024, .0021, .0019]), 6); v, f, c = tealeaf(ln, ln * g.uniform(.185, .225), seed * 31 + j); M = turn(d, UP + d * .2); old = g.random(); c = mixc(c, (.20, .165, .03), (.55 if old < .05 else 0.) * np.ones(len(c))) * g.uniform(.80, 1.2); L += [(sv, sf, np.tile((.14, .20, .05), (len(sv), 1))), (v @ M.T + q, f, c)]
    return merge3(L)
def flush(seed):
    """Two new leaves and a bud, pale and downy. Along +z."""
    g = np.random.default_rng(seed); H = .085; X = spline([(0, 0, 0), (.003, .002, H * .5), (.001, .004, H)], 20); tv, tf = tube(X, np.linspace(.0030, .0022, 20), 8); L = [(tv, tf, np.tile((.30, .40, .14), (len(tv), 1)))]
    for j, (t, ln, el) in enumerate(((.50, .088, 50), (.84, .066, 66))): a = j * 2.7 + g.uniform(0, .5); e = np.radians(el); d = A([np.cos(a) * np.cos(e), np.sin(a) * np.cos(e), np.sin(e)]); v, f, c = tealeaf(ln, ln * .20, seed * 7 + j, .55 + .2 * j, 24, 9); M = turn(d, UP - d * .2); L.append((v @ M.T + X[int(t * 19)], f, c))
    u = np.linspace(0, 1, 24); B = X[-1] + np.c_[.006 * u ** 2, 0 * u, .048 * u]; bv, bf = tube(B, .0052 * np.sin(np.pi * (.12 + .88 * u)) ** .75 + .0004, 10); sp = .5 + .5 * np.sin(np.r_[np.repeat(u, 10), 0, 1] * 20 + np.r_[np.tile(np.linspace(0, 2 * np.pi, 10, endpoint=False), 24), 0, 0]); L.append((bv, bf, mixc((.50, .60, .36), (.80, .84, .70), sp))); return merge3(L)
def flower(seed, open_=1.):
    """White, seven cupped petals with crinkled rims, and a thick brush of yellow. Faces +z, 13 cm across."""
    g = np.random.default_rng(seed); L = []; n, m = 26, 21
    for j in range(7):
        in_ = j % 2; a = j * 2 * np.pi / 7 * 3 + g.normal(0, .08); u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); R = .066 * (1 - .10 * in_) * g.uniform(.93, 1.05); wd = R * .60 * np.sin(np.pi * np.clip(u * .90 + .06, 0, 1) ** 1.25) ** .62; notch = 1 - .06 * np.exp(-(w / .25) ** 2) * u ** 6; ph = g.uniform(0, 6); el = np.radians(14 + 16 * in_ + 62 * (1 - open_)) ; r = R * u * notch; cup = .020 * np.sin(u * np.pi * .9) * -1 + .030 * u ** 2.6; cr = .0030 * np.sin(w * 9 + ph + 3 * u) * u ** 3 + .0016 * np.sin(w * 21 + ph * 2) * u ** 6; x = r * np.cos(el) + .004; z = r * np.sin(el) + cup * .8 + .016 * np.abs(w) ** 2 * np.sin(np.pi * np.clip(u, .1, 1)) + cr + .004 * in_; y = wd * w; ca, sa = np.cos(a), np.sin(a); v = np.stack([x * ca - y * sa, x * sa + y * ca, z], -1).reshape(-1, 3); q = noise(v, 30, seed + j, 3); st = np.abs(np.sin(w.ravel() * 16)) ** 3; c = mixc((.78, .77, .69), (.90, .90, .86), np.clip(.6 + .4 * q - .25 * st, 0, 1)); c = mixc(c, (.62, .66, .34), ss(.30, .0, u.ravel()) * .7); c = mixc(c, (.60, .50, .36), ss(.93, 1., u.ravel()) * ss(.0, .6, q) * .5); f = grid(n, m); L.append((v, f if vnorm(v, f)[:, 2].mean() > 0 else f[:, ::-1], c))
    bx, bf = ball_mesh((0, 0, 0), 1., (0, 1, 0), 8, 0, .4)[:2]
    for i in range(170): a = i * 2.39996; q = np.sqrt((i + .5) / 170); d = unit(A([np.cos(a) * q * .95, np.sin(a) * q * .95, 1.05 - .35 * q])); h = g.uniform(.024, .033) * (1 - .12 * q); p0 = A([np.cos(a), np.sin(a), 0]) * .006 * q + A([0, 0, .002]); X = np.stack([p0, p0 + d * h * .5 + A([0, 0, .002]), p0 + d * h]); tv, tf = tube(X, .00042, 4); L.append((tv, tf, np.tile((.88, .84, .46), (len(tv), 1)))); M = turn(d + g.normal(0, .5, 3), UP + A([.1, .2, 0])); L.append((bx * (.0023, .0014, .0013) @ M.T + X[-1], bf, np.tile(A((.90, .60, .050)) * g.uniform(.75, 1.15), (len(bx), 1))))
    for j in range(5): a = j * 2 * np.pi / 5; v, f, _ = leaf((np.cos(a) * .004, np.sin(a) * .004, -.006), (np.cos(a), np.sin(a), .35), (0, 0, 1), .018, .010, .8, (.5, .9), 0, 8, 7); L.append((v, f, np.tile((.16, .24, .07), (len(v), 1))))
    X = spline([(0, 0, -.004), (.002, 0, -.020), (0, 0, -.040)], 12); v, f = tube(X, np.linspace(.0045, .0028, 12), 8); L.append((v, f, np.tile((.17, .25, .07), (len(v), 1)))); return merge3(L)
def bud(seed):
    th, ph = np.meshgrid(np.linspace(0, np.pi, 18), np.linspace(0, 2 * np.pi, 20, endpoint=False), indexing="ij"); r = .0115 * (1 + .06 * np.cos(ph * 5 + th * 2)); v = np.stack([r * np.sin(th) * np.cos(ph), r * np.sin(th) * np.sin(ph), .0125 * (1 - np.cos(th))], -1).reshape(-1, 3); i = np.arange(18 * 20).reshape(18, 20); j = np.roll(i, -1, 1); f = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4); f = f if (vnorm(v, f) * (v - v.mean(0))).sum() > 0 else f[:, ::-1]; c = mixc((.20, .28, .08), (.72, .74, .58), ss(.35, .75, th.ravel() / np.pi + .12 * np.cos(ph.ravel() * 5 + th.ravel() * 2))); X = A([(0, 0, .002), (0, .001, -.012), (.001, 0, -.026)]); tv, tf = tube(X, A([.0042, .0026, .0024]), 7); return merge3([(v, f, c), (tv, tf, np.tile((.17, .25, .07), (len(tv), 1)))])
def crown(T, seed=8):
    """Limbs that fork and wander, then reach for the light. Returns the wood and every twig's end."""
    g = np.random.default_rng(seed); W_, tips, wood = [], [], []
    def grow(p, d, r, ln, lvl):
        X = [p]; e = d
        for _ in range(6): e = unit(e + g.normal(0, .20, 3) + UP * (.10 if lvl else .05) + OUT_ * .015); X.append(X[-1] + e * ln / 6)
        X = spline(X, 44); rr = np.linspace(r, r * .52, 44) * (1 + .10 * np.sin(np.linspace(0, 9, 44) + g.uniform(0, 6))); W_.append(tube(X, rr, 18 if lvl < 2 else 8)); wood.append((X, rr, lvl))
        if lvl >= 3: tips.extend([(X[i], unit(X[i] - X[i - 3])) for i in (20, 32, 43)]); return
        for j in range((4, 4, 4)[lvl]): i = int(43 * (.42 + .56 * (j + .3 + g.random() * .5) / 4)); t = unit(X[i] - X[i - 2]); s_ = unit(np.cross(t, g.normal(0, 1, 3))); grow(X[i], unit(t * .75 + s_ * .75 + UP * .12), rr[i] * .74, ln * g.uniform(.58, .78), lvl + 1)
    base = T[-1]
    for a, el, ln in ((.2, .30, .52), (1.45, .10, .36), (2.75, .35, .52), (3.75, .15, .60), (4.75, .28, .64), (5.6, .22, .58), (4.2, 1.05, .46)): d = A([np.cos(a) * np.cos(el), np.sin(a) * np.cos(el) * .9 - .08, np.sin(el)]); grow(base - unit(T[-1] - T[-4]) * .03, unit(d), .046, ln, 0)
    v, f = join(W_); return v, f, tips, wood
def barkmat(nm="TeacliffBark"): return mat(nm, rough=.72, attr="Col", bump=.35, scale=150, spec=.35)
def freshmat():
    """The flush changes colour with age: the object's own colour holds it (0 = just sprouted and copper, 1 = ready and silver-green)."""
    m = through(mat("TeaFlush", rough=.42, attr="Col", sss=.1), .42, (1.2, 1.3, .7)); T = m.node_tree; L = T.links.new; b = T.nodes["Principled BSDF"]; b.inputs["Sheen Weight"].default_value = .22; a = b.inputs["Base Color"].links[0].from_socket; oi, sp, mx = (T.nodes.new("ShaderNode" + q) for q in ("ObjectInfo", "SeparateColor", "MixRGB")); L(oi.outputs["Color"], sp.inputs[0]); L(sp.outputs[0], mx.inputs[0]); mx.inputs[1].default_value = (.36, .115, .060, 1); L(a, mx.inputs[2]); [L(mx.outputs[0], q.to_socket) for q in list(a.links) if q.to_node != mx]; return m
def key(o, nm, d, vals):
    k = o.shape_key_add(name=nm); v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", v); k.data.foreach_set("co", (v.reshape(-1, 3) + d).astype(np.float32).ravel()); k.slider_min = -1; [(setattr(k, "value", float(x)), k.keyframe_insert("value", frame=int(f))) for f, x in vals]
SW = lambda fr: np.sin(2 * np.pi * (fr - 1) / LOOP * 2) * .55 + np.sin(2 * np.pi * (fr - 1) / LOOP * 5 + 1) * .18 + (np.exp(-(fr - PICK - 14) / 16) * np.sin((fr - PICK - 14) / 3.4) * 1.5 if PICK + 14 <= fr < PICK + 110 else 0)
def grip(q, fr):
    """When each finger is off the rock: 42 frames each, one after the other, so four are always holding."""
    t = ((fr - 1 - q * 48) % LOOP) / 42; return 0. if t >= 1 else float(np.sin(np.pi * t) ** 1.3)
REACH = A([-.55, -1.20, .42])
def teacliff(S, lite=False):
    g = np.random.default_rng(4); rk = mat("TeaCliffRock", rough=.88, attr="Col", bump=.45, scale=120)
    for i, (v, f, ed) in enumerate(rocks(.62 if lite else 1.)):
        c, N, mo = rockpaint(v, f, ed); add(("CliffNear", "CliffFar")[i], v, f, rk, c); w = np.clip(mo, 0, None) + 1e-9; k = (30000, 60000)[i] // (4 if lite else 1); j = g.choice(len(v), k, p=w / w.sum()); p = Pelt(); p.grow(v[j], N[j], g.normal(0, 1, (k, 3)), g.uniform(.008, .026, k), mixc((.045, .085, .010), (.16, .20, .030), g.random(k)), .0011, lift=1.3, curl=.3, k=4, clump=.4, rng=g); p.make(bpy.data.materials.get("Moss") or mat("Moss", rough=.7, attr="Col"))
    L, F, T = arm(); v, f, N, W = body(L); print("root points", len(v), flush=True); v2, c, k, s = bark(v, N, W); root = add("TeacliffRoot", v2, f, barkmat(), c); tv, tf, tk, ts = threads(L); hair = add("TeacliffRootHairs", tv, tf, barkmat("TeacliffHair"), mixc((.16, .11, .065), (.42, .34, .22), np.clip(.5 + .6 * noise(tv, 6, 3, 3), 0, 1)))
    # the sway: the bush turns about the shoulder and the trunk bends along with it
    piv = bpy.data.objects.new("BushSway", None); S.collection.objects.link(piv); piv.location = (0, -.10, -.02); ang = np.radians(1.5); fr_ = np.unique(np.r_[np.arange(1, LOOP + 2, 5), PICK + 14, PICK + 18]); w = np.where(k == -2, ss(.10, .95, s), 0.); rel = v2 - A(piv.location); rot = np.cross(A([1., 0, 0]), rel) * ang; 
    for o, vv, kk, sk in ((root, v2, k, s), (hair, tv, tk, ts)):
        o.shape_key_add(name="Rest")
        for q in range(5): key(o, "Finger%d" % (q + 1), lift(vv, kk, sk, q, F), [(fr, grip(q, fr)) for fr in range(1, LOOP + 2, 4)])
    key(root, "Sway", rot * w[:, None], [(fr, SW(fr)) for fr in fr_])
    for fr in fr_: piv.rotation_euler = (ang * SW(fr), .5 * ang * SW(fr + 20), 0); piv.keyframe_insert("rotation_euler", frame=int(fr))
    def hang(o): o.parent = piv; o.matrix_parent_inverse = Matrix.Translation(-piv.location); return o
    bv, bf, tips, wood = crown(T); n1, n2 = noise(bv, 5, 51, 4), noise(bv, 24, 52, 3); hang(add("TeacliffLimbs", bv, bf, barkmat("TeacliffLimb"), np.clip(mixc((.120, .092, .066), (.34, .29, .22), np.clip(.5 + .5 * n1 + .35 * n2, 0, 1)), 0, 1))); print("tips", len(tips), flush=True)
    lm = through(mat("TeaLeaf", rough=.24, attr="Col", coat=.30), .20); SP = [add("TeaSpray%d" % i, *q[:2], lm, q[2]) for i in range(7) for q in [spray(i + 1)]]; fm = freshmat(); FL = [add("TeaFlush%d" % i, *q[:2], fm, q[2]) for i in range(4) for q in [flush(i + 1)]]; pm = through(mat("TeaPetal", rough=.45, attr="Col", sss=.12), .30, (1.05, 1.05, .95)); BL = [add("TeaFlower%d" % i, *q[:2], pm, q[2]) for i in range(4) for q in [flower(i + 1, (1., .9, .97, .45)[i])]] + [add("TeaBud", *bud(1)[:2], pm, bud(1)[2])]
    mid = A([p for p, _ in tips]).mean(0); used = set()
    def put(src, p, d, sc, roll=None):
        o = src if src.name not in used else bpy.data.objects.new(src.name.rstrip("0123456789.") or src.name, src.data)
        if src.name in used: S.collection.objects.link(o)
        used.add(src.name); o.location = p; o.rotation_euler = (V(unit(d)).to_track_quat("Z", "Y").to_matrix() @ Matrix.Rotation(g.uniform(0, 6.28) if roll is None else roll, 3, "Z")).to_euler(); o.scale = (sc,) * 3; return hang(o)
    pick = []; nf = 0
    for i, (p, d) in enumerate(tips):
        out = unit(p - mid + UP * .25); e = unit(d + out * .5 + UP * .30 + g.normal(0, .25, 3)); k_ = g.uniform(.85, 1.18); put(SP[int(g.integers(7))], p - e * .03, e, k_); put(SP[int(g.integers(7))], p - e * .05, unit(e + g.normal(0, .55, 3)), k_ * .9)
        if out @ unit(A([-.3, -.7, .8])) > -.15 and g.random() < .62:
            q = p + e * (.155 * k_); o = put(FL[int(g.integers(4))], q, unit(e + UP * .5), g.uniform(1.05, 1.5)); age = float(np.clip(g.normal(1.05, .25), .0, 1)) if g.random() > .10 else .1; o.color = (age, 0, 0, 1)
            if np.linalg.norm(q - REACH) < .42: pick.append(o)
        if g.random() < .17 and out @ unit(A([-.4, -.8, .35])) > .0: nf += 1; put(BL[int(g.choice(4, p=(.34, .28, .28, .10)))], p + out * .17 + UP * -.01, unit(out + A([-.25, -.5, .1]) + g.normal(0, .2, 3)), g.uniform(.85, 1.1))
        if g.random() < .20: put(BL[4], p + out * .05 + g.normal(0, .02, 3), unit(out + g.normal(0, .4, 3)), g.uniform(.8, 1.3))
    print("flowers", nf, "pickable", len(pick), flush=True)
    for i, o in enumerate(sorted(pick, key=lambda o: o.location[0])):                      # picked one after another; each comes back small and copper, and turns silver-green
        t0 = PICK + int(14 * i / max(len(pick) - 1, 1)); sc = o.scale[0]
        for fr, k_, a_ in ((1, 1, 1), (t0, 1, 1), (t0 + 2, .02, 0), (t0 + 30, .05, 0), (t0 + 75, .55, .05), (t0 + 115, .88, .45), (LOOP - 8, 1, 1), (LOOP + 1, 1, 1)): o.scale = (sc * k_,) * 3; o.color = (a_, 0, 0, 1); o.keyframe_insert("scale", frame=fr); o.keyframe_insert("color", frame=fr)
    # figs on the bare wood: the other parent showing
    pv, pf = ball_mesh((0, 0, 0), 1., (0, 1, 0), 16, 0, .4)[:2]; pv = pv * A([1, 1, 1.1]); pv[:, 2] += .25 * np.exp(-((pv[:, 2] - 1.1) / .3) ** 2); at, rt, sz, ti = [], [], [], []
    for X, rr, lvl in wood:
        if lvl > 1: continue
        for _ in range(5 if lvl else 9):
            i = int(g.integers(6, 40)); d = unit(np.cross(X[i + 1] - X[i], g.normal(0, 1, 3)))
            for _ in range(int(g.integers(1, 4))): e = unit(d + g.normal(0, .35, 3)); at.append(X[i] + e * (rr[i] + .010)); rt.append(np.array(V(e).to_track_quat("Z", "Y").to_matrix())); sz.append(g.uniform(.009, .0145)); ti.append(mixc((.30, .33, .12), (.33, .12, .10), g.random()))
    hang(scatter("TeacliffFigs", pv, pf, mixc((1, 1, 1), (.55, .5, .5), ss(.9, 1.2, pv[:, 2])), A(at), A(rt), A(sz), A(ti), mat("TeaFig", rough=.4, attr="Col", sss=.15)))
    # gold lichen where the root stands clear: hook here
    X = L[0][0]; h_ = np.exp(-(np.linalg.norm(v2 - X[47], axis=1) / .30) ** 4); w = h_ * ss(-.5, .4, N @ unit(A([-.4, -.6, .5]))) * ss(-.12, .12, noise(v2, 7, 61, 3)) + 1e-12; lichen(v2, f, w, 30000, g, .015); return root, pick
def far_(S):
    """The valley: tall old peaks standing in mist, going back into haze."""
    g = np.random.default_rng(9); m_ = hazed(); q = add("Mist", A([(-400, -400, -26), (500, -400, -26), (500, 400, -26), (-400, 400, -26)]), A([(0, 1, 2, 3)]), m_, np.ones((4, 3)), dict(Haze=np.ones(4)))
    for i in range(34):
        d = 24 + 4.2 * i * (1 + .035 * i); a = np.radians(g.uniform(-34, 22)); c0 = A([-3.5 + np.cos(a) * d, -2.7 + np.sin(a) * d, 0]); H, R = g.uniform(17, 33) * (1 + .010 * d), g.uniform(2.6, 5.4) * (1 + .008 * d); n, m = (230, 250) if i < 8 else (110, 120); t, b = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing="ij"); P = np.stack([np.cos(b), np.sin(b), t * 5], -1).reshape(-1, 3); q, q2 = noise(P + i * 7, .28, i, 4).reshape(n, m), noise(P * (1.6, 1.6, .5) + i, .9, i + 50, 4).reshape(n, m); q3 = noise(P * (3.2, 3.2, .8) + 2 * i, 1.6, i + 90, 4).reshape(n, m); r = R * (1 - t ** 5) ** .5 * (1.22 - .5 * t) * (1 + .34 * q + .10 * q2 - .09 * np.abs(q3)) + .02; z = -27 + H * t + 1.6 * q; v = np.stack([r * np.cos(b), r * np.sin(b), z], -1).reshape(-1, 3) + c0; k = np.arange(n * m).reshape(n, m); j = np.roll(k, -1, 1); f = np.stack([k[:-1], j[:-1], j[1:], k[1:]], -1).reshape(-1, 4); N = vnorm(v, f); tr = ss(.22, .32, N[:, 2] + .30 * noise(v, .22, 3, 3) + .34 * noise(v, 1.5, 6, 4)); c = mixc(mixc((.13, .095, .070), (.34, .28, .22), np.clip(.5 + .8 * noise(v * (1, 1, .22), .8, 4, 5), 0, 1)), mixc((.016, .034, .010), (.050, .085, .026), np.clip(.5 + .8 * noise(v, 2.2, 7, 3), 0, 1)), tr); hz = np.clip(1 - np.exp(-d / 75) + ss(-9, -25, v[:, 2] + 3 * noise(v, .05, 5, 3)), 0, 1); add("FarPeak", v, f, m_, c, dict(Haze=hz))
def hazed():
    m = mat("FarPeak", rough=.95, attr="Col"); T = m.node_tree; L = T.links.new; e = T.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (.58, .68, .76, 1); e.inputs[1].default_value = .82; a = T.nodes.new("ShaderNodeAttribute"); a.attribute_name = "Haze"; x = T.nodes.new("ShaderNodeMixShader"); L(a.outputs["Fac"], x.inputs[0]); L(T.nodes["Principled BSDF"].outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], T.nodes["Material Output"].inputs["Surface"]); return m
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "hand", "flush", "film", "grip", "regrow") if q in sys.argv] or ["main", "hand", "flush"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=5, sun=(46, 222), grass=0, litter=20, lite=lite); S = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.startswith(("Soil", "Litter", "Twigs", "Pebbles", "Under", "Far")): bpy.data.objects.remove(o)
    root, pick = teacliff(S, lite); far_(S); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.render.use_persistent_data = False; S.frame_set(20)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    S.view_settings.exposure = .25; size = (int(1300 * z), int(1000 * z)); print("pick mean", np.mean([o.location for o in pick], 0) if pick else None)
    if "main" in only: photo(out, (-4.05, -3.20, .02), (-.40, -.40, .90), 30, size, spp, 9., (-.5, -.6, .5))
    if "hand" in only: S.frame_set(70); photo(out.replace(".png", "_hand.png"), (-2.55, -2.00, .95), (-1.12, -.02, 1.12), 32, size, spp, 8., (-1.1, -.1, 1.1))
    if "flush" in only: S.frame_set(40); photo(out.replace(".png", "_flush.png"), tuple(REACH + A([-.62, -.72, .30])), tuple(REACH + A([.10, .12, 0])), 42, size, spp, 6.3, tuple(REACH + A([0, 0, .02])))
    if "regrow" in only: S.frame_set(PICK + 84); photo(out.replace(".png", "_regrow.png"), tuple(REACH + A([-.62, -.72, .30])), tuple(REACH + A([.10, .12, 0])), 42, size, spp, 6.3, tuple(REACH + A([0, 0, .02])))
    if "grip" in only: [(S.frame_set(fr), photo(out.replace(".png", "_g%03d.png" % fr), (-2.55, -2.00, .95), (-1.12, -.02, 1.12), 32, size, spp, 8., (-1.1, -.1, 1.1))) for fr in (22, 70, 166)]
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (-3.4, -3.0, .45), (-.55, -.35, .80), 31, size, spp, 8., (-.4, -.8, .5))) for fr in (40, 90, 140, 200)]
