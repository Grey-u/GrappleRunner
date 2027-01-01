# =====================================================================================
#  make_caves_v3.py  -  the five caves again, as weathered natural rock
#  Run:  python3 make_caves_v3.py [SBend Fork Cavern Arch Twist Hall]
# =====================================================================================
#  WHY: version 2 was built from cut blocks melted together, and it looked like cut blocks:
#  flat facets, straight edges. Real cave rock is worn. So version 3 keeps the same routes and
#  the same markers (the game code needs no change) but makes the SURFACE the way nature does:
#    1. LAYERS   beds of rock that wobble as they go; the soft ones are worn back into ledges
#    2. WARPING  the whole shape is pushed about by slow noise, so nothing is a neat tube
#    3. JOINTS   deep cracks where big blocks have parted, with worn edges
#    4. FLUTES   water has run down the steep faces and cut grooves
#    5. DRIPSTONE  stalactites under the roof and stubby stalagmites below them
#    6. GRAIN    smaller and smaller bumps, down to about 30 cm
#  HOW: "distance fields". For every point in a 3D grid we work out how far it is from the
#  rock's surface (minus = inside). Where that number is zero is the skin. It's always solid.
#  WEIGHT MAPS painted on the points: R = moss, G = cracks and hollows, B = wet.
# =====================================================================================
import sys, os, math, time
import numpy as np
import numba as nb
from skimage.measure import marching_cubes
from scipy import ndimage
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- a fast, repeatable noise (gradient noise, like Perlin's) -------------------------
@nb.njit(fastmath=True, inline="always")
def h3(i, j, k, s):
    n = (i * 374761393 + j * 668265263 + k * 2147483647 + s * 1274126177) & 0xFFFFFFFF
    n = ((n ^ (n >> 13)) * 1274126177) & 0xFFFFFFFF
    return (n ^ (n >> 16)) & 0xFFFFFFFF

@nb.njit(fastmath=True, inline="always")
def g3(h, x, y, z):
    h &= 15
    u = x if h < 8 else y
    v = y if h < 4 else (x if (h == 12 or h == 14) else z)
    return (u if (h & 1) == 0 else -u) + (v if (h & 2) == 0 else -v)

@nb.njit(fastmath=True)
def noise(x, y, z, s):
    fx, fy, fz = math.floor(x), math.floor(y), math.floor(z)
    i, j, k = int(fx), int(fy), int(fz)
    x -= fx; y -= fy; z -= fz
    u = x * x * x * (x * (x * 6 - 15) + 10); v = y * y * y * (y * (y * 6 - 15) + 10); w = z * z * z * (z * (z * 6 - 15) + 10)
    a = g3(h3(i, j, k, s), x, y, z); b = g3(h3(i + 1, j, k, s), x - 1, y, z)
    c = g3(h3(i, j + 1, k, s), x, y - 1, z); d = g3(h3(i + 1, j + 1, k, s), x - 1, y - 1, z)
    e = g3(h3(i, j, k + 1, s), x, y, z - 1); f = g3(h3(i + 1, j, k + 1, s), x - 1, y, z - 1)
    g = g3(h3(i, j + 1, k + 1, s), x, y - 1, z - 1); q = g3(h3(i + 1, j + 1, k + 1, s), x - 1, y - 1, z - 1)
    p0 = a + u * (b - a); p1 = c + u * (d - c); p2 = e + u * (f - e); p3 = g + u * (q - g)
    r0 = p0 + v * (p1 - p0); r1 = p2 + v * (p3 - p2)
    return r0 + w * (r1 - r0)

@nb.njit(fastmath=True)
def fbm(x, y, z, s, o):
    t = 0.0; a = 0.5
    for i in range(o):
        t += a * noise(x, y, z, s + i * 7); x *= 2.03; y *= 2.03; z *= 2.03; a *= 0.5
    return t

@nb.njit(fastmath=True)
def cells(x, y, z, s):
    """Distance to the nearest gap between big blocks (0 = in the crack)."""
    i, j, k = math.floor(x), math.floor(y), math.floor(z); f1 = 9.0; f2 = 9.0
    for a in range(-1, 2):
        for b in range(-1, 2):
            for c in range(-1, 2):
                h = h3(int(i + a), int(j + b), int(k + c), s)
                px = i + a + (h & 1023) / 1023.0 - x; py = j + b + ((h >> 10) & 1023) / 1023.0 - y; pz = k + c + ((h >> 20) & 1023) / 1023.0 - z
                d = math.sqrt(px * px + py * py + pz * pz)
                if d < f1: f2 = f1; f1 = d
                elif d < f2: f2 = d
    return f2 - f1

@nb.njit(fastmath=True, inline="always")
def smin(a, b, k):
    h = max(k - abs(a - b), 0.0) / k
    return min(a, b) - h * h * k * 0.25

@nb.njit(fastmath=True)
def path(x, y, z, P):
    best = 1e18; hz = 0.0
    for i in range(len(P) - 1):
        ax, ay, az = P[i]; bx, by, bz = P[i + 1][0] - ax, P[i + 1][1] - ay, P[i + 1][2] - az
        t = ((x - ax) * bx + (y - ay) * by + (z - az) * bz) / (bx * bx + by * by + bz * bz + 1e-9); t = min(max(t, 0.0), 1.0)
        d = (x - ax - bx * t) ** 2 + (y - ay - by * t) ** 2 + (z - az - bz * t) ** 2
        if d < best: best = d; hz = az + bz * t
    return math.sqrt(best), hz

@nb.njit(fastmath=True)
def field(x, y, z, R, Rn, V, Vn, inner, outer, B, Vb, M, D, s, big):
    """How far this point is from the rock's skin. Minus = inside the rock."""
    # 2. warping: slow, strong pushes, so there are no neat tubes
    wx = x + 3.4 * fbm(x * .055, y * .055, z * .055, s, 3) + 1.1 * fbm(x * .19, y * .19, z * .19, s + 40, 2)
    wy = y + 3.4 * fbm(x * .055 + 9, y * .055, z * .055, s + 11, 3) + 1.1 * fbm(x * .19, y * .19, z * .19 + 5, s + 51, 2)
    wz = z + 2.2 * fbm(x * .055, y * .055 + 7, z * .055, s + 23, 3)
    # the mass of rock round the routes; wider at the top, hanging points underneath like the islands
    rock = 1e9; a = 0
    for n in range(len(Rn)):
        d, h = path(wx, wy, wz, R[a:a + Rn[n]]); a += Rn[n]
        up = wz - h; side = math.sqrt(max(d * d - up * up, 0.0))
        # underneath it hangs down in uneven points, like the islands do; on top it is broken into knolls
        if up < 0: up /= 1.25 + 1.7 * max(0.0, .25 + fbm(x * .085, y * .085, 0.3, s + 90, 3)) * max(0.0, 1 - side / (outer * 1.25))
        else: up /= 1.0 + .75 * fbm(x * .07, y * .07, 4.3, s + 91, 3)
        d = math.sqrt(side * side + up * up)
        rock = smin(rock, d - outer * (1.04 + .95 * fbm(x * .058, y * .058, z * .058, s + 3, 3)), 3.0)
    for n in range(len(B)):
        zz = wz - B[n, 2]; hang = 1 + .9 * max(0.0, .2 + fbm(x * .07, y * .07, 1.3, s + 92, 3)) if zz < 0 else .82
        rock = smin(rock, math.sqrt((wx - B[n, 0]) ** 2 + (wy - B[n, 1]) ** 2 + (zz / hang) ** 2) - B[n, 3] * (1 + .45 * fbm(x * .05, y * .05, z * .05, s + 5, 3)), 4.0)
    # broken outside: big parted blocks and slabs
    c1 = cells(wx * .13, wy * .13, wz * .19, s + 60); c2 = cells(wx * .31 + 3, wy * .31, wz * .46, s + 61)
    out = 1.0
    crack = max(0.0, 1 - c1 / .13) ** 2 * 1.5 + max(0.0, 1 - c2 / .11) ** 2 * .42
    # 1. layers: beds about 2.5 m thick, soft ones worn back; ledges have a flat top and a soft underside
    bed = wz * .40 + 1.1 * fbm(x * .035, y * .035, z * .02, s + 70, 2); bi = math.floor(bed); bf = bed - bi
    hard = (h3(int(bi), 3, 5, s) & 1023) / 1023.0; hard2 = (h3(int(bi) + 1, 3, 5, s) & 1023) / 1023.0
    e = min(max((bf - .72) / .28, 0.0), 1.0); e = e * e * (3 - 2 * e); ledge = (hard + (hard2 - hard) * e - .5) * 2.1
    fine = (noise(x * .02, y * .02, wz * 2.1, s + 71)) * .28
    # 4. flutes: thin grooves that run downwards
    fl = abs(noise(x * .62, y * .62, z * .07, s + 80)); flute = max(0.0, .30 - fl) * .9
    # 6. grain
    grain = .95 * fbm(x * .22, y * .22, z * .26, s + 100, 5) + .16 * abs(fbm(x * 1.1, y * 1.1, z * 1.3, s + 120, 3))
    rock += crack - ledge - fine + flute - grain * 1.15
    # the way through
    void = 1e9; a = 0
    for n in range(len(Vn)):
        d, h = path(wx, wy, wz, V[a:a + Vn[n]]); a += Vn[n]
        mouth = 0.0
        for m in range(len(M)):
            q = math.sqrt((x - M[m, 0]) ** 2 + (y - M[m, 1]) ** 2 + (z - M[m, 2]) ** 2); mouth = max(mouth, min(max(1.8 - q / (inner * 1.5), 0.0), 1.0))
        hole = d - inner * (1.06 + .42 * mouth + .42 * fbm(x * .10, y * .10, z * .10, s + 7, 3))
        floor = (h - inner * (.66 + .35 * mouth + .30 * fbm(x * .16, y * .16, 0.0, s + 8, 3))) - wz    # a rough floor to land on
        k = 1.2; g = max(k - abs(hole - floor), 0.0) / k; void = min(void, max(hole, floor) + g * g * k * .25)
    for n in range(len(Vb)):
        q = Vb[n]
        if q[7] < .5: d = (math.sqrt((wx - q[0]) ** 2 + (wy - q[1]) ** 2 + ((wz - q[2]) / .74) ** 2) - q[6] * (1 + .22 * fbm(x * .08, y * .08, z * .08, s + 9, 3)))
        else:
            P = np.empty((2, 3)); P[0, 0] = q[0]; P[0, 1] = q[1]; P[0, 2] = q[2]; P[1, 0] = q[3]; P[1, 1] = q[4]; P[1, 2] = q[5]
            d, h = path(wx, wy, wz, P); d -= q[6] * (1 + .5 * fbm(x * .15, y * .15, z * .15, s + 10, 2))
        void = smin(void, d, 2.4)
    void += ledge * .55 + fine * .7 + crack * -.35 + grain * .75 - flute * .5
    d = max(rock, -void)
    # 5. dripstone: only where there is a roof above (the list D was measured beforehand)
    for n in range(len(D)):
        q = D[n]; t = (q[2] - z) / q[3]
        if -.25 < t < 1.25:
            r = q[4] * (max(0.0, 1 - max(t, 0.0)) ** 1.35 + .05) * (1 + .5 * noise(x * 1.3, y * 1.3, z * .9, s + 130)) + .10 * math.sin(z * 5.0 + n)
            dx = x - q[0] - .35 * noise(z * .3, n * 1.7, 0.5, s); dy = y - q[1] - .35 * noise(z * .3, n * 2.9, 9.5, s)
            e = math.sqrt(dx * dx + dy * dy) - r; e = max(e, (t - 1.02) * abs(q[3]) * .6); d = smin(d, e, .9)
    return d

@nb.njit(parallel=True, fastmath=True)
def fill(ax, ay, az, R, Rn, V, Vn, inner, outer, B, Vb, M, D, s):
    F = np.empty((len(ax), len(ay), len(az)), np.float32)
    for i in nb.prange(len(ax)):
        for j in range(len(ay)):
            for k in range(len(az)): F[i, j, k] = field(ax[i], ay[j], az[k], R, Rn, V, Vn, inner, outer, B, Vb, M, D, s, 1.0)
    return F

@nb.njit(parallel=True, fastmath=True)
def at_points(P, R, Rn, V, Vn, inner, outer, B, Vb, M, D, s):
    o = np.empty(len(P), np.float32)
    for i in nb.prange(len(P)): o[i] = field(P[i, 0], P[i, 1], P[i, 2], R, Rn, V, Vn, inner, outer, B, Vb, M, D, s, 1.0)
    return o

@nb.njit(parallel=True, fastmath=True)
def streaks(P, s):
    o = np.empty(len(P), np.float32); q = np.empty(len(P), np.float32)
    for i in nb.prange(len(P)): o[i] = noise(P[i, 0] * .5, P[i, 1] * .5, P[i, 2] * .05, s); q[i] = fbm(P[i, 0] * .2, P[i, 1] * .2, P[i, 2] * .2, s + 5, 4)
    return o, q

# ---- the five routes: the same as version 2, so the game's numbers still fit --------------
CAVES = {
 "SBend": dict(seed=21, inner=6.0, outer=11.0, size=(66, 52, 44), paths=[[(-21, 0, 0), (-10, 6, .5), (0, -5, 1.5), (10, 6, .5), (21, 0, 0)]], tubes=[((0, -5, 1.5), (0, -6, 18), 2.4)],
    sockets={"Mouth": [(-21, 0, 0)], "Exit": [(21, 0, 0)], "Fall": [(0, -5.5, 8)], "Vine": [(-10, 6, 6), (-4, 0, 6.5), (6, 1, 6.5), (12, 5, 6)], "Water": []}),
 "Fork": dict(seed=22, inner=6.0, outer=11.0, size=(72, 72, 44), paths=[[(-23, 0, 0), (-6, 0, .5), (4, 10, 1), (23, 19, 2)], [(-6, 0, .5), (6, -8, 0), (23, -18, -1)]],
    sockets={"Mouth": [(-23, 0, 0)], "Exit": [(23, 19, 2), (23, -18, -1)], "Fall": [], "Vine": [(-14, 0, 6), (-4, 1, 6.5), (8, 12, 6.5), (8, -10, 6), (16, -14, 5.5)], "Water": []}),
 "Cavern": dict(seed=23, inner=6.5, outer=12.0, size=(84, 72, 66), paths=[[(-28, 0, 0), (-14, 0, 0), (14, 0, 0), (28, 0, 0)]], balls=[((0, 0, 1), 17.0), ((0, 0, -10), 9.0)], tubes=[((-6, -6, 10), (-8, -8, 28), 3.2), ((7, 5, 10), (9, 7, 28), 2.6)], masses=[((0, 0, 1), 23.0)],
    sockets={"Mouth": [(-28, 0, 0)], "Exit": [(28, 0, 0)], "Fall": [(-6.5, -6.5, 13), (7.5, 5.5, 13)], "Water": [(0, 0, -9)], "Vine": [(-10, 4, 12), (-2, 8, 13), (4, -6, 13), (10, -2, 12), (0, 0, 14)]}),
 "Arch": dict(seed=24, inner=7.0, outer=11.0, size=(44, 56, 54), paths=[[(-9, 0, 0), (9, 0, 0)]], rock=[[(0, -9, 0), (-1, -12, -8), (0, -13, -15)], [(0, 9, 0), (1, 12, -8), (0, 13, -15)]],
    sockets={"Mouth": [(-9, 0, 0)], "Exit": [(9, 0, 0)], "Fall": [(0, 9, 9)], "Vine": [(-3, 0, 7.5), (3, 2, 7.5)], "Water": []}),
 "Twist": dict(seed=25, inner=5.5, outer=10.0, size=(76, 48, 50), paths=[[(-26, 0, -3), (-14, -4, -1), (-3, 3, 2), (8, -3, 4), (18, 3, 5), (26, 0, 6)]], tubes=[((-3, 3, 2), (-3, 18, 3), 2.8)],
    sockets={"Mouth": [(-26, 0, -3)], "Exit": [(26, 0, 6)], "Fall": [], "Vine": [(-14, -4, 4), (-3, 3, 7), (8, -3, 9), (18, 3, 10)], "Water": []}),
 # THE GIANTS' HALL (1 Jan 2027, Grey's idea: two or three trolls to swing round). Twice as wide as the Cavern. In the game it is about
 # 120 m across and 85 m high, and you fly in level with the giants' heads. "columns" = thick dripstone from roof and floor: something to hook.
 "Hall": dict(seed=31, inner=8.0, outer=12.5, size=(136, 116, 100), paths=[[(-50, 0, 2), (-26, 0, 2), (26, 0, 2), (50, 0, 2)]], masses=[((0, 0, 4), 43.0)],
    balls=[((0, 0, 6), 30.0), ((-9, 5, 2), 24.0), ((10, -5, 2), 24.0)], tubes=[((-12, -10, 20), (-15, -15, 80), 5.0), ((13, 8, 20), (16, 13, 80), 5.6), ((2, -2, 22), (0, 1, 80), 3.4)],
    columns=[(18 * math.cos(a), 15 * math.sin(a), u) for a, u in zip(np.radians((28, 88, 152, 208, 268, 332)), (1, .7, .9, 1, .75, .9))],
    sockets={"Mouth": [(-50, 0, 2)], "Exit": [(50, 0, 2)], "Fall": [(-12.5, -11, 24), (13.5, 9, 24)], "Water": [], "Vine": [(-14, 4, 22), (-5, 10, 24), (6, -9, 24), (15, -3, 22), (0, 1, 26)], "Giant": [(8, 6, -14), (10, -9, -14), (-6, 0, -14)]}),
}

def extend(p, by):
    p = [np.array(q, float) for q in p]; a = p[0] + (p[0] - p[1]) / np.linalg.norm(p[0] - p[1]) * by; b = p[-1] + (p[-1] - p[-2]) / np.linalg.norm(p[-1] - p[-2]) * by
    return [a] + p + [b]

def build(name, step=.21):
    c = CAVES[name]; t0 = time.time(); r = np.random.default_rng(c["seed"]); S = c["sockets"]
    f = lambda L: (np.array([q for p in L for q in p], float).reshape(-1, 3), np.array([len(p) for p in L], np.int64))
    R, Rn = f(c["paths"] + c.get("rock", []))
    starts = [np.array(q, float) for q in S["Mouth"]]; ways = []
    for p in c["paths"]:
        e = extend(p, c["outer"] + 10); ways.append(e if any(np.linalg.norm(np.array(p[0], float) - m) < .1 for m in starts) else e[1:])
    V, Vn = f(ways); M = np.array(S["Mouth"] + S["Exit"], float)
    B = np.array([(*m, q) for m, q in c.get("masses", [])], float).reshape(-1, 4)
    Vb = np.array([(*m, 0, 0, 0, q, 0) for m, q in c.get("balls", [])] + [(*a, *b, q, 1) for a, b, q in c.get("tubes", [])], float).reshape(-1, 8)
    args = (R, Rn, V, Vn, c["inner"], c["outer"], B, Vb, M); none = np.zeros((0, 5)); s = c["seed"]
    # find roofs to hang stalactites from: shoot up from the route until we meet rock
    D = []
    for p in c["paths"]:
        for _ in range(170 if name in ("Cavern", "Hall") else 70):
            i = r.integers(len(p) - 1); u = r.random(); q = np.array(p[i]) * (1 - u) + np.array(p[i + 1]) * u; far = 24 if name == "Hall" else 15 if name == "Cavern" else c["inner"]
            q = q + np.array([r.normal() * far * .55, r.normal() * far * .55, 0])
            zs = np.arange(q[2], q[2] + 24, .3); L = np.c_[np.full(len(zs), q[0]), np.full(len(zs), q[1]), zs]; F = at_points(L, *args, none, s)
            if F[0] < 1.2: continue                                   # started inside rock
            hit = np.where(F < 0)[0]
            if not len(hit): continue                                 # open sky
            roof = zs[hit[0]]; clear = roof - q[2]; ln = min(clear * .42, abs(r.normal()) * 2.0 + .8); D.append((q[0], q[1], roof + .5, ln + .5, ln * .13 + .16))
            zd = np.arange(q[2], q[2] - 24, -.3); L[:, 2] = zd[:len(L)]; F = at_points(L, *args, none, s); low = np.where(F < 0)[0]
            if len(low) and r.random() < .45: D.append((q[0], q[1], zd[low[0]] - .4, -(ln * .45 + .4), ln * .16 + .22))      # a stub below it
    for x, y, u in c.get("columns", []):                               # the thick ones: one from the roof, one from the floor below it
        zs = np.arange(4, 46, .3); L = np.c_[np.full(len(zs), x), np.full(len(zs), y), zs]; F = at_points(L, *args, none, s); hit = np.where(F < 0)[0]
        if len(hit): D.append((x, y, zs[hit[0]] + 2, 31, 4.4 * u))
        zd = np.arange(4, -38, -.3); L[:, 2] = zd[:len(L)]; F = at_points(L, *args, none, s); low = np.where(F < 0)[0]
        if len(low): D.append((x + .5, y - .4, zd[low[0]] - 2, -29, 5.4 * u))
    D = np.array(D, float).reshape(-1, 5)
    ax = [np.arange(-k / 2 - 3, k / 2 + 3, step) for k in c["size"][:2]] + [np.arange(-c["size"][2] / 2 - 14, c["size"][2] / 2 + 3, step)]
    F = fill(*ax, *args, D, s); F = ndimage.gaussian_filter(F, .45)
    for k in range(3):                                                 # the box must be empty at its edges, so the skin closes
        q = [slice(None)] * 3; q[k] = 0; F[tuple(q)] = np.maximum(F[tuple(q)], .3); q[k] = -1; F[tuple(q)] = np.maximum(F[tuple(q)], .3)
    lab, n = ndimage.label(F < 0); sz = np.bincount(lab.ravel()); sz[0] = 0; F[(lab > 0) & (lab != sz.argmax())] = .3   # nothing floats loose
    G = np.gradient(F); v, tri, _, _ = marching_cubes(F, 0.0); nor = np.stack([ndimage.map_coordinates(g, v.T, order=1) for g in G], 1)   # F grows outwards, so its slope points out of the rock
    v = v * step + np.array([a[0] for a in ax]); a_, b_, c_ = (v[tri[:, k]] for k in range(3)); fn = np.cross(b_ - a_, c_ - a_)
    if (fn * nor[tri[:, 0]]).sum() < 0: tri = tri[:, ::-1]                       # triangles must face outwards
    # weight maps
    P = v.astype(float); n_ = nor / (np.linalg.norm(nor, axis=1, keepdims=True) + 1e-9)
    g = np.stack([ndimage.map_coordinates(F, ((P + n_ * h - np.array([a[0] for a in ax])) / step).T, order=1, mode="nearest") for h in (.5, 1.1, 2.2)]); hollow = np.clip(1 - (g / np.array([.5, 1.1, 2.2])[:, None]).mean(0), 0, 1)
    st, sp = streaks(P, s); near = lambda L, rad: np.clip(1 - np.min([np.linalg.norm(P - np.array(q), axis=1) for q in L], 0) / rad, 0, 1) if L else np.zeros(len(P))
    lit, wet = near(S["Mouth"] + S["Exit"] + S["Fall"], 15), near(S["Fall"] + S["Water"], 11)
    moss = np.clip((n_[:, 2] - .35) * 1.8 + sp * 1.6, 0, 1) * np.clip(.35 + lit + wet * .6 + np.clip((P[:, 2] - c["inner"]) / 6, 0, 1), 0, 1)
    W = np.c_[moss, np.clip(hollow * 1.7 - .25, 0, 1), np.clip((.16 - np.abs(st)) * 3.2, 0, 1) * np.clip(1 - np.abs(n_[:, 2]) * 1.3, 0, 1) * .7 + wet * .8].clip(0, 1)
    print("%s: %d points, %d triangles, %d dripstones, %.0f s" % (name, len(v), len(tri), len(D), time.time() - t0), flush=True)
    np.savez("/tmp/cave_%s.npz" % name, v=v.astype(np.float32), f=tri.astype(np.int32), w=W.astype(np.float32)); return v, tri, W

if __name__ == "__main__":
    for k in (sys.argv[1:] or CAVES): build(k, float(os.environ.get("STEP", 0)) or (.34 if os.environ.get("QUICK") else .21))
