# =====================================================================================
#  make_overgrown.py  -  the overgrown tower and the great portal
#  Run:  python3 make_overgrown.py        ->  /tmp/og_<name>.npz   (then export_overgrown.py makes the FBX files)
# =====================================================================================
#  WHAT IT MAKES (metres; x points from the plaza to the tower, z is up)
#    TowerRoots  giant roots that climb the real tower, meet at the top and become one huge tree
#    TowerLeaves ivy on the walls, curtains hanging off the roots, and the crown of the tree
#    Portal      a 40 m ring of weathered stone blocks with a crown of stone blades
#    PortalSteps the broad stair up to it, both sides
#    PortalGlyphs glowing carved signs, one per block
#    PortalRoots, PortalLeaves  the plants that have got hold of the ring
#  HOW IT FITS THE TOWER: tower.json holds 11,000 real measurements taken inside Unreal
#  (Scripts/showcase_4_measure.py), so roots and ivy sit ON the walls and never float beside them.
# =====================================================================================
import json, math, os, sys, time, numpy as np, numba as nb
from scipy import ndimage
from scipy.spatial import ConvexHull
from skimage.measure import marching_cubes
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, "../Caves/v3")); sys.argv, ARGS = sys.argv[:1], sys.argv[1:]
from make_caves_v3 import noise, fbm, cells, smin
rng = np.random.default_rng(7); T = 2 * math.pi

# ---- the measured tower ---------------------------------------------------------------
J = json.load(open(H + "/tower.json")); NZ, NA = 120, 96; Z0, DZ = 33.0, 3.3
hit = np.full((NZ, NA, 6), np.nan)
for i, row in enumerate(J["side"]):
    for j, q in enumerate(row):
        if q: hit[i, j] = [(q[0] - 62000) / 100, q[1] / 100, q[2] / 100, q[3], q[4], q[5]]
ENV = np.zeros((NZ, NA))
for i in range(NZ):                                   # the outline round the walls at each height (gaps are bridged)
    p = hit[i][np.isfinite(hit[i, :, 0])][:, :2]
    if len(p) < 8 or i > 92: ENV[i] = np.nan; continue
    h = ConvexHull(p); eq = h.equations
    for j in range(NA):
        d = np.array([math.cos(j / NA * T), math.sin(j / NA * T)]); k = eq[:, :2] @ d; ENV[i, j] = min(-eq[m, 2] / k[m] for m in range(len(k)) if k[m] > 1e-6)
ENV[89:] = np.nan; TOPI = 88; ENV[TOPI + 1:] = ENV[TOPI]; TOPZ = Z0 + 91 * DZ
ENV = np.maximum(ENV, ndimage.gaussian_filter(ENV, (1.4, 1.5), mode=("nearest", "wrap")))
def env(z, a):
    z, a = np.atleast_1d(z), np.atleast_1d(a); return ndimage.map_coordinates(ENV, [np.clip((z - Z0) / DZ, 0, NZ - 1), (a / T * NA) % NA], order=1, mode="grid-wrap")[0]

# ---- roots: a tube along a path, fluted and knotted, thinner towards the end -----------
class Mesh:
    def __init__(s): s.v, s.f, s.n, s.c, s.k = [], [], [], [], 0
    def add(s, v, f, n, c): s.v.append(v); s.f.append(f + s.k); s.n.append(n); s.c.append(c); s.k += len(v)
    def save(s, name):
        v, f, n, c = (np.concatenate(q) for q in (s.v, s.f, s.n, s.c)); np.savez("/tmp/og_%s.npz" % name, v=v.astype(np.float32), f=f.astype(np.int32), n=n.astype(np.float32), c=c.clip(0, 1).astype(np.float32)); print(name, len(f), "triangles", v.min(0).round(1), v.max(0).round(1), flush=True)
def smooth(p, step):
    """Points -> an even, smooth curve."""
    p = np.asarray(p, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; from scipy.interpolate import PchipInterpolator as I
    t = np.linspace(0, d[-1], max(6, int(d[-1] / step))); return I(d, p)(t)
def tube(M, P, R, sides=22, seed=0):
    n = len(P); t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True) + 1e-9; u = np.zeros_like(P); u[0] = np.cross(t[0], [.31, .2, .93]); u[0] /= np.linalg.norm(u[0])
    for i in range(1, n): u[i] = u[i - 1] - t[i] * (u[i - 1] @ t[i]); u[i] /= np.linalg.norm(u[i])
    w = np.cross(t, u); a = np.arange(sides) / sides * T; L = np.arange(n)[:, None]; tw = L * .035
    st = np.abs(np.sin(a * 2.5 + tw * 2 + seed + .5 * np.sin(L * .09 + seed))) ** .55; fi = np.abs(np.sin(a * 6.5 + tw * 3.1 + seed * 3 + .7 * np.sin(L * .13 + a))) ** .6; fl = .70 + .26 * st + .13 * fi + .05 * np.sin(L * .11 + seed) + .05 * np.sin(L * .31 + a * 2 + seed)
    r = np.asarray(R)[:, None] * fl; rad = np.cos(a)[None, :, None] * u[:, None] + np.sin(a)[None, :, None] * w[:, None]; v = P[:, None] + rad * r[..., None]
    i, j = np.meshgrid(np.arange(n - 1), np.arange(sides), indexing="ij"); j2 = (j + 1) % sides; A, B, C, D = i * sides + j, i * sides + j2, (i + 1) * sides + j2, (i + 1) * sides + j
    f = np.concatenate([np.stack([A, B, C], -1).reshape(-1, 3), np.stack([A, C, D], -1).reshape(-1, 3)])
    g1 = np.roll(v, -1, 1) - np.roll(v, 1, 1); g0 = np.gradient(v, axis=0); nn = np.cross(g1, g0); nn /= np.linalg.norm(nn, axis=2, keepdims=True) + 1e-9
    if (nn * rad).sum() < 0: nn = -nn
    vv = v.reshape(-1, 3); q = np.cross(vv[f[:, 1]] - vv[f[:, 0]], vv[f[:, 2]] - vv[f[:, 0]])
    if (q * nn.reshape(-1, 3)[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    c = np.zeros((n * sides, 3)); c[:, 0] = np.clip(nn.reshape(-1, 3)[:, 2] * .8 + .25, 0, 1); c[:, 1] = np.clip((.90 - fl.reshape(-1)) * 3.2, 0, .75)       # moss on top, dark in the folds
    M.add(vv, f, nn.reshape(-1, 3), c); return v, nn

# ---- leaves: a folded, pointed shape of four triangles, placed in their thousands -------
def leaves(M, at, nor, size, tint, droop=.35, seed=1):
    r = np.random.default_rng(seed); k = len(at); nor = nor / (np.linalg.norm(nor, axis=1, keepdims=True) + 1e-9)
    n = nor + r.normal(0, .38, (k, 3)); n /= np.linalg.norm(n, axis=1, keepdims=True); d = np.c_[r.normal(0, .8, (k, 2)), -np.full(k, droop) - r.random(k) * droop]; d -= n * (d * n).sum(1, keepdims=True); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9
    s = np.cross(n, d); size = np.broadcast_to(size, k)[:, None] * (.65 + .7 * r.random((k, 1))); p = lambda a, b, c: at + (d * a + s * b + n * c) * size
    v = np.stack([p(-.5, 0, 0), p(-.12, .40, .10), p(.10, 0, -.04), p(-.12, -.40, .10), p(.62, 0, -.14)], 1); f = np.array([[0, 2, 1], [0, 3, 2], [1, 2, 4], [2, 3, 4]]); F = (f[None] + np.arange(k)[:, None, None] * 5).reshape(-1, 3)
    soft = nor * .65 + n * .35; soft /= np.linalg.norm(soft, axis=1, keepdims=True); col = tint * (.62 + .75 * r.random((k, 1))) * (1 + r.normal(0, .07, (k, 3)))
    M.add(v.reshape(-1, 3), F, np.repeat(soft, 5, 0), np.repeat(col, 5, 0))
IVY, FRESH, GOLD, BLOOM = (np.array(c) for c in ([.055, .125, .028], [.115, .215, .040], [.32, .26, .055], [.75, .62, .50]))
def tints(k, r, bloom=.0, gold=.05):
    u = r.random((k, 1)); c = IVY + (FRESH - IVY) * r.random((k, 1)) ** 1.6; c = np.where(u < gold, GOLD, c); return np.where(u > 1 - bloom, BLOOM, c)

CROWN = False                                                        # True = a giant tree on top; False = the tower goes on up into the clouds
def tower_plants():
    M, L = Mesh(), Mesh(); curtains = []; tips = []; crown = np.array([0, 0, TOPZ + 38.0]); on = []
    def climb(a0, turns, top, r0, seed, join):
        r = np.random.default_rng(seed); pts = []; e0 = float(env(36, a0)); out = 26 + 26 * r.random()
        for k in range(7): u = k / 7; rr = e0 + out * (1 - u) ** 1.2 + r0; an = a0 - (1 - u) * .22 * (1 if turns > 0 else -1); pts.append((rr * math.cos(an), rr * math.sin(an), 29 + 9 * u ** 1.6 + 2.2 * math.sin(k * 1.7 + seed) * (1 - u)))
        N = int((top - 40) / 5)
        for k in range(1, N + 1):
            u = k / N; z = 40 + (top - 40) * u; an = a0 + turns * T * u ** .92 + .16 * math.sin(u * 11 + seed) + .07 * math.sin(u * 29 + seed * 3); rr = float(env(z, an)) + r0 * (.35 - .15 * u) + .3; pts.append((rr * math.cos(an), rr * math.sin(an), z))
        if False:  # (the old crown: the top is never seen now, it is lost in cloud)
            pass
        if join and CROWN:                                                     # over the edge at the top, in to the trunk and up
            x, y, z = pts[-1]; an = math.atan2(y, x); rr = math.hypot(x, y)
            for q, h in ((.80, 5), (.45, 7), (.22, 14), (.13, 24), (.07, 38)): pts.append((rr * q * math.cos(an + 1 - q), rr * q * math.sin(an + 1 - q), TOPZ + h))
        P = smooth(pts, .9); u = np.linspace(0, 1, len(P)); R = r0 * ((1 - u) ** .75 * .8 + (.42 if join else .06)); R[:12] *= np.linspace(.35, 1, 12)
        v, n = tube(M, P, R, 64 if r0 > 2.6 else 30, seed); on.append((v, n, R)); return P, R
    mains = []
    for i in range(13): mains.append(climb(i / 13 * T + .2, (.55 if i % 3 else -.6) * (.8 + .6 * rng.random()), TOPZ + 1, 2.9 + 2.9 * rng.random() ** 1.5, 10 + i, True))
    for i in range(54): climb(rng.random() * T, (rng.random() - .5) * 1.9, 80 + 240 * rng.random(), .7 + 1.5 * rng.random(), 40 + i, False)
    if CROWN:
        # the great tree: branches out of the joined trunk
        base = np.array([0, 0, TOPZ + 34.0]); clumps = []
        tube(M, smooth([(0, 0, TOPZ - 4), (0.5, 0, TOPZ + 12), (0, 0, TOPZ + 40)], .9), np.linspace(7.5, 6.0, max(6, int(44 / .9)))[:len(smooth([(0, 0, TOPZ - 4), (0.5, 0, TOPZ + 12), (0, 0, TOPZ + 40)], .9))], 26, 3)
        for i in range(24):
            a = i * 2.39996; far = 34 + 50 * rng.random(); up = 12 + 40 * rng.random() * (1.25 - far / 84); P = smooth([base + [0, 0, -6 + i * .5], base + [far * .25 * math.cos(a), far * .25 * math.sin(a), up * .45], base + [far * .65 * math.cos(a + .12), far * .65 * math.sin(a + .12), up * .85], base + [far * math.cos(a + .2), far * math.sin(a + .2), up]], .9)
            R = np.linspace(3.4, .5, len(P)); tube(M, P, R, 16, i)
            for j in range(7):
                q = P[int(len(P) * (.38 + .088 * j))]; b = a + (1 if j % 2 else -1) * (.6 + .5 * rng.random()); ln = 9 + 11 * rng.random(); e = q + [ln * math.cos(b), ln * math.sin(b), 2 + 9 * rng.random()]; W = smooth([q, (q + e) / 2 + [0, 0, 1.8], e], .9); tube(M, W, np.linspace(1.1, .22, len(W)), 9, j); clumps += [e, (q + e) / 2 + [0, 0, 2.5]]
            clumps.append(P[-1])
        for i, c in enumerate(clumps):                                   # each clump: leaves over a flattened, lumpy ball
            k = 1500; d = rng.normal(size=(k, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); rad = (6.0 + 4.4 * rng.random()) * (.55 + .5 * rng.random((k, 1)) ** .5); lump = 1 + .28 * np.sin(d[:, :1] * 5 + i) * np.cos(d[:, 1:2] * 4 + i * 2); at = c + d * rad * lump * [1.25, 1.25, .62]
            shade = (.55 + .6 * np.clip(d[:, 2:] * .5 + .5, 0, 1)); leaves(L, at, d + [0, 0, .55], 1.15, tints(k, rng, .05, .10) * shade * 1.15, .3, i)
            if i % 2 == 0: curtains.append((c - [0, 0, 3.0], 9 + 16 * rng.random()))
    # ivy on the walls: between neighbouring measurements only, so it always has wall behind it
    k = 900000; zi = rng.random(k) * 92; ai = rng.random(k) * NA; i0 = zi.astype(int); j0 = ai.astype(int); j1 = (j0 + 1) % NA; fz, fa = (zi - i0)[:, None], (ai - j0)[:, None]
    A, B, C, D = hit[i0, j0], hit[i0, j1], hit[i0 + 1, j0], hit[i0 + 1, j1]; spread = np.max([np.linalg.norm(A[:, :2] - q[:, :2], axis=1) for q in (B, C, D)], 0); q = (A * (1 - fa) + B * fa) * (1 - fz) + (C * (1 - fa) + D * fa) * fz
    ok = np.isfinite(q[:, 0]) & (spread < 5.0); q = q[ok]; dn = np.array([fbm(x * .045, y * .045, z * .030, 77, 4) + .35 * noise(x * .22, y * .22, z * .10, 78) for x, y, z in q[:, :3]]); low = np.clip(1 - (q[:, 2] - 33) / 330, 0, 1); keep = dn > -.13 - .24 * low + .10 * rng.random(len(q)); q = q[keep]
    n = q[:, 3:6]; at = q[:, :3] + n * (.15 + .5 * rng.random((len(q), 1))); leaves(L, at, n + [0, 0, .25], .78, tints(len(q), rng, .015, .04), .8, 900)
    # leaves and ferny tufts on the upper side of the roots, and curtains from their undersides
    for m, (v, n, R) in enumerate(on):
        s = v.shape[1]; k = int(len(v) * (24 if len(v[0]) > 40 else 16)); i = rng.integers(3, len(v) - 1, k); j = rng.integers(0, s, k); nn = n[i, j]; good = (nn[:, 2] > -.15) & (np.sin(i * .11 + m) + rng.normal(0, .5, k) > -.1); at = v[i, j][good] + nn[good] * .25; leaves(L, at, nn[good] + [0, 0, .3], .5, tints(good.sum(), rng, .02, .03), .5, 1000 + m)
        for _ in range(len(v) // 11):
            a = rng.integers(20, max(21, len(v) - 2)); lo = v[a, np.argmin(v[a, :, 2])]
            if 45 < lo[2] < TOPZ: curtains.append((lo, 6 + 22 * rng.random() ** 1.5))
    hang(M, L, curtains); M.save("TowerRoots"); L.save("TowerLeaves")
def hang(M, L, C, gap=.26, size=.40, thick=.05):
    """Strands of ivy that hang straight down from where they grow."""
    at, no = [], []
    for i, (p, ln) in enumerate(C):
        k = max(4, int(ln / 1.2)); z = np.linspace(0, ln, k); P = np.c_[p[0] + .05 * z * math.sin(i) + .15 * np.sin(z * .5 + i), p[1] + .05 * z * math.cos(i) + .15 * np.cos(z * .45 + i), p[2] + .4 - z]; tube(M, P, np.linspace(thick, thick * .4, k), 5, i)
        m = int(ln / gap); u = rng.random(m) ** .85 * (k - 1); j = np.minimum(u.astype(int), k - 2); q = P[j] + (P[j + 1] - P[j]) * (u - j)[:, None]; d = rng.normal(size=(m, 3)) * [1, 1, .2]; d /= np.linalg.norm(d, axis=1, keepdims=True); at.append(q + d * .3); no.append(d)
    at, no = np.concatenate(at), np.concatenate(no); leaves(L, at, no, size, tints(len(at), rng, .02, .05), 1.1, 5000)

# ---- the portal ring, worked out as a distance field like the caves ---------------------
CZ, RM = 17.0, 14.25                                                 # height of the ring's centre, radius of its middle line
@nb.njit(fastmath=True)
def box2(a, b, ha, hb):
    p = abs(a) - ha; q = abs(b) - hb; return math.sqrt(max(p, 0.0) ** 2 + max(q, 0.0) ** 2) + min(max(p, q), 0.0)
@nb.njit(fastmath=True)
def ring(x, y, z):
    s = 5; zz = z - CZ; rho = math.sqrt(y * y + zz * zz); an = math.atan2(zz, y); ax = abs(x)
    d = box2(rho - RM, x, 2.55, 1.75) - .12                          # the body of the ring
    d = min(d, box2(rho - 12.05, x, .42, 2.35) - .10)                # a proud inner lip
    d = min(d, box2(rho - 16.55, x, .36, 2.10) - .10)                # and an outer one
    d = max(d, -(box2(rho - 14.25, ax - 1.95, 1.15, .42) - .03))     # the channel the signs sit in
    n = 24.0; q = (an / 6.283185 * n) % 1.0; g = min(q, 1 - q) / n * 6.283185 * rho; blk = math.floor((an / 6.283185 * n) % n)
    d += max(0.0, 1 - g / .16) ** 2 * .22                            # joints between the 24 blocks
    d -= ((h1(int(blk)) - .5) * .16)                                 # no two blocks sit quite the same
    for i in range(-4, 5):                                           # the crown: nine stone blades
        a = 1.5707963 + i * .245; ln = 9.5 - abs(i) * 1.35 - (2.4 if i == 3 else 0.0); ca, sa = math.cos(a), math.sin(a); u = y * ca + zz * sa; w = -y * sa + zz * ca
        t = (u - 16.0) / ln
        if t > -.2: tt = max(t, 0.0); b = box2(w, x, max(.04, 1.05 * (1 - tt) ** .8), max(.04, .95 * (1 - tt) ** .7)) - .06; b = max(b, u - 16.0 - ln); b = max(b, 15.6 - u); d = min(d, b)
    foot = box2(ax * 0 + x, abs(y) - 13.2, 3.1 - z * .10, 3.3 - z * .13); d = smin(d, max(foot, z - 11.5 + .5 * noise(x * .5, y * .5, 1.0, 9)), .5)   # two heavy feet
    d = max(d, 10.95 - rho + (0.0 if z > 5.2 else 99.0 * 0))         # keep the way through clear
    c = cells(x * .42, y * .42, z * .42, s); d += max(0.0, 1 - c / .06) ** 2 * .10                                # cracks
    chip = fbm(x * .55, y * .55, z * .55, s + 9, 3); d += max(0.0, chip - .16) * 2.0 * math.exp(-max(0.0, -d) * 2.2)      # broken corners
    d += .10 * fbm(x * 1.6, y * 1.6, z * 1.6, s + 20, 4) + .05 * abs(noise(x * .9, y * .9, z * .16, s + 30))
    return max(d, -.6 - z)
@nb.njit
def h1(i): return ((i * 7919 + 13) % 101) / 101.0
@nb.njit(fastmath=True)
def steps(x, y, z):
    ax = abs(x); half = 8.0 + (16.5 - min(ax, 16.5)) * -.0 ; t = min(max((17.0 - ax) / 14.0, 0.0), 1.0); k = math.floor(t * 14) ; top = min(k * .42, 5.75)
    e = (t * 14 - k) / 14 * 14.0                                     # how far onto this step
    d = max(z - top, ax - 17.0); wear = .10 * max(0.0, 1 - abs(y) / 3.5) * (.5 + noise(x * .4, y * .4, 0.0, 3)); d += wear + max(0.0, 1 - e / .10) * .05
    d = max(d, abs(y) - half); side = max(max(abs(abs(y) - half - .7) - .75, z - (top + 1.0 if ax < 16.8 else 1.0)), ax - 17.6); d = min(d, side)     # a low wall each side
    for i in range(2): q = math.sqrt((ax - 17.2) ** 2 + (abs(y) - half - .7) ** 2); d = min(d, max(q - 1.15 + .12 * math.floor(z), z - 3.6))            # a stub post at each corner
    c = cells(x * .5, y * .35, z * .8, 8); d += max(0.0, 1 - c / .06) ** 2 * .09; chip = fbm(x * .7, y * .7, z * .7, 44, 3); d += max(0.0, chip - .14) * 1.5 * math.exp(-max(0.0, -d) * 2.5) + .07 * fbm(x * 1.8, y * 1.8, z * 1.8, 50, 3)
    return max(d, -2.6 - z)
@nb.njit(parallel=True, fastmath=True)
def fill(ax, ay, az, which):
    F = np.empty((len(ax), len(ay), len(az)), np.float32)
    for i in nb.prange(len(ax)):
        for j in range(len(ay)):
            for k in range(len(az)): F[i, j, k] = ring(ax[i], ay[j], az[k]) if which == 0 else steps(ax[i], ay[j], az[k])
    return F
def stone(name, lo, hi, step, which):
    t = time.time(); ax = [np.arange(a, b, step) for a, b in zip(lo, hi)]; F = fill(*ax, which); F = ndimage.gaussian_filter(F, .5)
    for k in range(3): q = [slice(None)] * 3; q[k] = 0; F[tuple(q)] = .3; q[k] = -1; F[tuple(q)] = .3
    lab, n = ndimage.label(F < 0); sz = np.bincount(lab.ravel()); sz[0] = 0; F[(lab > 0) & (lab != sz.argmax())] = .3; del lab                      # nothing loose
    v, f, _, _ = marching_cubes(F, 0.0); n = np.stack([ndimage.map_coordinates(np.gradient(F, axis=k), v.T, order=1) for k in range(3)], 1); n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-9
    g = np.mean([np.clip(1 - ndimage.map_coordinates(F, (v + n * h / step).T, order=1, mode="nearest") / h, 0, 1) for h in (.25, .6)], 0); v = v * step + lo
    if (np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]) * n[f[:, 0]]).sum() < 0: f = f[:, ::-1]
    sp = np.array([fbm(a * .25, b * .25, c * .25, 5, 3) for a, b, c in v]); low = np.clip(1 - v[:, 2] / 14, 0, 1); C = np.c_[np.clip(n[:, 2] * .9 + sp * 1.5 + low * .35, 0, 1), np.clip(g * 1.7 - .3, 0, 1), np.clip(sp * 1.2 * (1 - abs(n[:, 2])), 0, .6)]
    M = Mesh(); M.add(v, f, n, C); M.save(name); print("  %.0f s" % (time.time() - t)); return v, n
def portal():
    v, n = stone("Portal", np.array([-3.6, -18.5, -1.0]), np.array([3.6, 18.5, 44.0]), .062, 0); s, _ = stone("PortalSteps", np.array([-19.0, -11.2, -3.0]), np.array([19.0, 11.2, 7.4]), .075, 1)
    G = Mesh(); r = np.random.default_rng(3)                         # the signs: each one a few strokes on a 3 x 4 grid
    for b in range(24):
        a = (b + .5) / 24 * T; pts = [(i, j) for i in (-.62, 0, .62) for j in (-.75, -.25, .25, .75)]; path = [pts[k] for k in r.permutation(12)[:5]]; seg = list(zip(path, path[1:])) + [((-.62, .95), (.62, .95))]
        for side in (-1, 1):
            for (p0, q0), (p1, q1) in seg:
                A, B = np.array([p0, q0]), np.array([p1, q1]); d = B - A; L = np.linalg.norm(d); d /= L; e = np.array([-d[1], d[0]]) * .085; c2 = np.array([A - d * .08 - e, B + d * .08 - e, B + d * .08 + e, A - d * .08 + e]); V = []
                for x in (1.50, 1.72):
                    for (w, h) in c2: rr = RM + h * .95; V.append((side * x, rr * math.cos(a) - w * math.sin(a), CZ + rr * math.sin(a) + w * math.cos(a)))
                V = np.array(V); F = np.array([[4, 5, 6], [4, 6, 7], [0, 1, 5], [0, 5, 4], [1, 2, 6], [1, 6, 5], [2, 3, 7], [2, 7, 6], [3, 0, 4], [3, 4, 7]]); G.add(V, F, np.tile([side, 0, 0], (8, 1)).astype(float), np.ones((8, 3)))
    G.save("PortalGlyphs"); M, L = Mesh(), Mesh(); C = []
    for i in range(9):                                               # roots that climb from the ground and coil round the ring
        side = 1 if i % 2 else -1; a0 = (-1.12 if side > 0 else math.pi + 1.12) + .10 * r.normal(); go = side * (1.5 + 1.5 * r.random()); r0 = .55 + .55 * r.random(); pts = [(r.normal() * 5 + 6 * (-1) ** i, side * (17 + 5 * r.random()), -1.2), (3.4 * (-1) ** i, side * 14.5, .3)]
        for k in range(1, 26): u = k / 25; a = a0 + go * u; ph = u * (3.2 + i % 3) * T * .5 + i; pts.append((math.cos(ph) * 2.75, (RM + math.sin(ph) * 3.45) * math.cos(a), CZ + (RM + math.sin(ph) * 3.45) * math.sin(a)))
        P = smooth(pts[:2] + [q for q in pts[2:] if q[2] > 1.2], .3); R = r0 * (1 - np.linspace(0, 1, len(P))) ** .7 + .05; vv, nn = tube(M, P, R, 14, i)
        k = len(P) * 5; a = r.integers(4, len(P), k); b = r.integers(0, 14, k); leaves(L, vv[a, b] + nn[a, b] * .06, nn[a, b] + [0, 0, .3], .24, tints(k, r, .05, .03), .6, 60 + i)
        for a in r.integers(20, len(P), 9): C.append((P[a], 1.2 + 4.5 * r.random() ** 1.5)) if P[a][2] > 22 or abs(P[a][1]) > 11.5 else None
    pick = r.integers(0, len(v), 260000); q, m = v[pick], n[pick]; dn = np.array([fbm(a * .16, b * .16, c * .16, 31, 4) for a, b, c in q]); up = np.clip((q[:, 2] - 24) / 16, 0, 1); ok = (dn > .10 - .10 * up - .15 * np.clip(1 - q[:, 2] / 9, 0, 1)) & ~((abs(np.hypot(q[:, 1], q[:, 2] - CZ) - RM) < 1.3) & (abs(m[:, 0]) > .7) & (dn < .24))
    leaves(L, q[ok] + m[ok] * .08, m[ok] + [0, 0, .2], .25, tints(ok.sum(), r, .06, .03), .8, 70)
    pick = r.integers(0, len(s), 70000); q = s[pick]; ok = (abs(q[:, 1]) > 5.5) & (np.array([fbm(a * .3, b * .3, c * .3, 33, 3) for a, b, c in q]) > .06); leaves(L, q[ok] + [0, 0, .06], np.tile([0, 0, 1.0], (ok.sum(), 1)), .22, tints(ok.sum(), r, .06, .03), .1, 71)
    for i in range(46): a = math.pi * (.16 + .68 * r.random()); C.append((np.array([r.normal() * 1.1, 11.5 * math.cos(a), CZ + 11.6 * math.sin(a)]), 1.0 + 5.5 * r.random() ** 2 * (1.3 - abs(math.sin(a)) * .7)))
    hang(M, L, C, .13, .23, .035); M.save("PortalRoots"); L.save("PortalLeaves")
if __name__ == "__main__":
    t = time.time()
    if not ARGS or "tower" in ARGS: tower_plants()
    if not ARGS or "portal" in ARGS: portal()
    print("%.0f s" % (time.time() - t))
