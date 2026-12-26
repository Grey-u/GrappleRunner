"""
ASHBRIDE LILY  -  stage 2, clay form only (no colours, no textures yet)

WHAT IT IS
  A clump of three flower stalks in burnt grassland. It sleeps underground for
  years as a bulb; smoke wakes it.

THE REAL THINGS IT COPIES
  * Fire lily, Cyrtanthus contractus / C. ventricosus: a leafless hollow stalk, a
    ring of nodding narrow trumpets, dry papery bracts, a bulb wrapped in old skins.
  * Elephant grass, Cenchrus purpureus: a jointed cane with a sheath round every
    joint, which is how a stalk can shoot up in days (it stretches at each joint).

THE ONE IDEA
  The stalk pushes up through its own charred bulb-skins and carries them up as a
  papery veil. As the flowers open the veil tears and peels back: the bride in ash.

HOW TO RUN IT
  python3 sculpt.py              builds everything, saves parts to /tmp/plants/AshbrideLily/mid.npz
  python3 sculpt.py fine         the same plant with finer surface detail, for close-ups
  then: python3 render.py ...    takes the pictures

HOW TO READ IT
  Lengths are millimetres. Angles are degrees unless it says otherwise.
  A note beside a number says when it came from a photo or a book. The rest were judged by eye.
  Change a number, run it again, look at the picture: that is the whole game.
"""
import sys, numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from shapes import *

FINE = 'fine' in sys.argv          # True = many more tiles, for close-up pictures
OUT = '/tmp/plants/AshbrideLily/'
D = np.pi / 180
K0 = 1.42                           # our trumpets are ~210 mm. A real C. ventricosus flower is 40-50 mm (PlantZAfrica), so this is a 4-5 x giant
PARTS = {}                          # name -> (points, tiles, clay): clay 0 = living plant, 1 = dry/burnt

def put(name, V, Q, clay=0):
    PARTS[name] = (V.astype(np.float32), Q.astype(np.int32), clay)

# =====================================================================  1. ONE FLOWER
def axis_line(base, az, tilt0, tilt1, Lp, Lt, hook, seed):
    """The middle line of one flower: up the little stalk (pedicel), over a tight
    hook, then down the trumpet. Photo C. contractus 4-0008: the hook is a turn of
    about 150 degrees on a radius of only ~10 mm (at our size)."""
    L = Lp + Lt; s = np.linspace(0, L, 420)
    th = tilt0 + (tilt1 - 22 - tilt0) * smooth(s, Lp - hook * .45, Lp + hook * .75) + 22 * smooth(s, Lp + hook * .5, L)
    th = (th + 5 * noise(p3(s / 38, seed * 1.7), seed)) * D
    a = az + .22 * noise(p3(s / 60, seed * .9), seed + 4)
    d = np.stack([np.sin(th) * np.cos(a), np.sin(th) * np.sin(a), np.cos(th)], 1)
    ds = L / 419
    P = base + np.r_[[[0, 0, 0]], np.cumsum((d[1:] + d[:-1]) / 2 * ds, 0)]
    return s, P

def flower(name, base, az, tilt0, tilt1, Lp, Lt, Ll, openness, wither=0., hook=30, size=1., seed=0, q=1.):
    """openness 0 = closed bud ... 1 = wide open. wither 0 = fresh ... 1 = shrivelled.
    One continuous skin: pedicel -> ovary -> curved tube -> six petals (tepals)."""
    rng = np.random.default_rng(seed + 100)
    s, P = axis_line(base, az, tilt0, tilt1, Lp, Lt, hook, seed)
    up = np.array([np.cos(az), np.sin(az), 0.])
    K = 6; nc = int((44 if FINE else 12) * q); n = K * nc
    # rows of points along the axis: closer together where the shape changes fast
    step = (.85 if FINE else 2.4) / q
    rows = np.linspace(0, 1, int((Lp + Lt) / step)); C = resample(P, rows); T, N, B = frames(C, up); sr = rows * (Lp + Lt)
    o2 = smooth(openness, 0, .5)
    # ---- how fat is it along the way (C. contractus photo + the tube sizes in Snijman's table, scaled to our 150 mm flower)
    Rth = size * (7.7 + 2.9 * o2) * (1 - .25 * wither)
    rad = curve([0, 5, Lp * .5, Lp - 3, Lp + 3, Lp + 8, Lp + 13, Lp + Lt * .3, Lp + Lt * .62, Lp + Lt * .86, Lp + Lt],
                np.array([2.9, 2.35, 2.1, 2.25, 3.2, 3.6, 3.1, 4.8, 6.4, 7.1, Rth / size]) * size)
    phi = np.arange(n) / nc * 60 * D - 30 * D                      # petal k is centred on k*60 degrees
    a = (np.arange(n) % nc) / nc * 2 - 1                           # -1..1 across each petal
    k = np.arange(n) // nc
    r = rad(sr)[:, None] * np.ones(n)
    tube = smooth(sr, Lp + 10, Lp + 28)[:, None]; S = sr[:, None]
    # six raised ribs (the back of each petal's midrib) with soft flutes between them
    rib = np.exp(-(a / .20) ** 2) - .55 * np.exp(-((1 - np.abs(a)) / .16) ** 2)
    r += tube * .30 * size * rib * (1 + .5 * noise(p3(S / 26, phi * 3), seed + 6)) * (1 + 1.2 * wither)
    # not a perfect pipe: slightly squashed and swollen in places
    r *= 1 + .055 * noise(p3(S / 24, np.cos(phi) * .8, np.sin(phi) * .8), seed + 1) + .035 * np.cos(2 * phi + S / 40 + seed)
    # creases on the inside of the hook where the skin is squeezed
    inside = np.clip(-np.cos(phi - .2), 0, 1) * np.exp(-((S - Lp - 2) / (hook * .5)) ** 2)
    r += .16 * inside * np.sin(S * 2.3 + 2 * noise(p3(phi * 2, S / 5), seed + 2))
    X = C[:, None] + r[..., None] * (np.cos(phi)[None, :, None] * N[:, None] + np.sin(phi)[None, :, None] * B[:, None])
    # ---- petals: each starts as one sixth of the tube rim, then widens, flares and curls back
    nl = int(Ll / ((.6 if FINE else 1.7) / q)); t = np.linspace(0, 1, nl + 1)[1:]
    e, m0 = len(rows) - 1, len(rows)
    Te, Ne, Be, Ce = T[e], N[e], B[e], C[e]
    grav = np.arctan2(-Be[2], -Ne[2])                              # which side of the mouth faces the ground
    aa = np.linspace(-1, 1, nc + 1); LX = []; thick_l = []
    slope0 = (rad(Lp + Lt) - rad(Lp + Lt - 1.5)) / 1.5
    for i in range(K):
        L = Ll * (1 + .09 * rng.normal()) * (1.03 if i % 2 == 0 else .97)
        dl = L / nl; pk = i * 60 * D
        spread = openness * (1 + .20 * rng.normal()) + .12 * np.cos(pk - grav) * openness
        sweep, twist, roll = rng.normal() * 3.6 * o2, rng.normal() * 16 * o2, rng.uniform(-.2, 1) * o2
        # psi = lean of the petal away from the tube's axis
        rb = Rth * curve([0, .3, .6, .85, 1], [1, 1.12, .96, .52, .10])(t); psib = np.arcsin(np.clip(np.gradient(rb, dl), -.95, .95))
        psio = curve([0, .18, .45, .75, 1], np.array([np.degrees(np.arctan(slope0)), 26, 42, 54, 72 + 20 * rng.random()]) )(t) * D
        psi = (1 - spread) * psib + spread * psio
        psi += wither * (-.55 * smooth(t, .1, .6) + .5 * noise(p3(t * 3, i), seed + 8))
        rr = r[e, i * nc + nc // 2] + np.cumsum(np.sin(psi)) * dl; zz = np.cumsum(np.cos(psi)) * dl
        rr = np.maximum(rr, .4)
        # half-width: photo close-up, petal is 0.42 as wide as long, widest at 40 %
        wide = 1 + .10 * rng.normal()
        Wo = size * curve([0, .16, .42, .68, .86, .945, .972, 1], np.array([Rth / size * np.pi / 6, 6.9 * wide, 9.0 * wide, 8.1 * wide, 5.6 * wide, 2.5 * wide, 1.0, .35]))(t)      # blunt, with the tiny point (mucro) of the real ones
       
        W = (1 - o2) * rr * np.pi / 6 * (1 + .10 * smooth(t, .05, .3)) + o2 * Wo; W *= 1 - .30 * wither * smooth(t, 0, .5)
        kap = (1 - o2) / np.maximum(rr, .6) + o2 * curve([0, .25, .6, 1], [1 / Rth, .052, .02, -.02 - .05 * roll])(t)
        kap = np.where(np.abs(kap) < 1e-4, 1e-4, kap)
        # nicks: small bites out of the edge
        Wa = W[:, None] * np.ones(nc + 1)
        for _ in range(rng.integers(0, 3)):
            tn, side, dep = rng.uniform(.45, .92), rng.choice([-1, 1]), rng.uniform(.04, .15)
            Wa *= 1 - dep * o2 * np.exp(-((t[:, None] - tn) / rng.uniform(.012, .035)) ** 2) * (aa * side > 0) * np.abs(aa) ** 9
        ang = aa * Wa * kap[:, None]; kk = np.where(np.abs(kap) < 1e-4, 1e-4, kap)[:, None]
        x = np.sin(ang) / kk; sag = (1 - np.cos(ang)) / kk
        tt = t[:, None]; tw = (twist * tt ** 1.5) * D
        x, sag = x * np.cos(tw) - sag * np.sin(tw), x * np.sin(tw) + sag * np.cos(tw)
        # wavy margins, grow towards the edge and tip; petals are never flat
        edge = np.abs(aa) ** 2.4 * smooth(tt, .05, .5)
        lift = edge * (2.0 * noise(p3(tt * L / 14, aa * .8, i * 3.1), seed + 11) + .35 * noise(p3(tt * L / 5.5, aa, i * 3.1), seed + 12)) * (.15 + .85 * o2)
        lift += (.3 + .8 * o2) * noise(p3(tt * 2.2, aa * 1.1, i * 2.3), seed + 13) * smooth(tt, .1, .6)
        lift += -.55 * (1 - o2) * edge ** .5 * 1.2                                  # seam grooves in a closed bud
        lift += (.5 if i % 2 == 0 else -.5) * (.6 + .4 * o2) * smooth(tt, .02, .3)               # outer three sit outside inner three
        lift -= .5 * o2 * np.exp(-(aa / .13) ** 2) * (1 - tt * .5)                    # folded midrib: channel on the face...
        for _ in range(3):                                                            # bruises: soft shallow dents
            c0, c1 = rng.uniform(.2, .9), rng.uniform(-.7, .7); w0 = rng.uniform(.03, .08)
            lift -= rng.uniform(.2, .6) * np.exp(-((tt - c0) / w0) ** 2 - ((aa - c1) / (w0 * 5)) ** 2)
        lift += wither * 1.8 * ridged(p3(tt * 3, aa * 2, i), seed + 14, 2)
        ph = pk
        Rk = np.cos(ph) * Ne + np.sin(ph) * Be; Pk = -np.sin(ph) * Ne + np.cos(ph) * Be
        nrm = np.cos(psi)[:, None] * Rk - np.sin(psi)[:, None] * Te
        ctr = Ce + rr[:, None] * Rk + zz[:, None] * Te + (sweep * t ** 2)[:, None] * Pk
        Y = ctr[:, None] + x[..., None] * Pk + (lift - sag)[..., None] * nrm[:, None]
        # hand over from the true (slightly lumpy) tube rim over the first few rows
        c = np.r_[X[e, i * nc:(i + 1) * nc], X[e, ((i + 1) * nc) % n][None]]
        ideal = Y[0] - dl * (np.cos(psi[0]) * Te + np.sin(psi[0]) * Rk)
        Y += (1 - smooth(t, 0, .30))[:, None, None] * (c - ideal)
        LX.append(Y); thick_l.append(np.ones(nl)[:, None] * (.80 - .52 * np.abs(aa) ** 1.6) * (1 - .35 * tt) + .35 * np.exp(-(aa / .13) ** 2) * (1 - tt))
    # ---- stitch the points into one skin
    V = [X.reshape(-1, 3)]; Q = [grid_quads(m0, n, True)]; off = m0 * n
    A = [np.tile(a, (m0, 1)).ravel()]; TT = [np.repeat(sr, n)]; KK = [np.tile(k, (m0, 1)).ravel()]
    TH = [np.minimum(.95 * size, .58 * r).ravel()]; tipn = []
    for i in range(K):
        idx = np.r_[np.arange(i * nc, (i + 1) * nc), ((i + 1) * nc) % n] + (m0 - 1) * n
        G = np.concatenate([idx[None], off + np.arange(nl * (nc + 1)).reshape(nl, nc + 1)])
        Q.append(np.stack([G[:-1, :-1], G[:-1, 1:], G[1:, 1:], G[1:, :-1]], -1).reshape(-1, 4))
        V.append(LX[i].reshape(-1, 3)); off += nl * (nc + 1)
        A.append(np.tile(aa, (nl, 1)).ravel()); TT.append(np.repeat(Lp + Lt + t * Ll, nc + 1)); KK.append(np.full(nl * (nc + 1), i)); TH.append(thick_l[i].ravel())
    V, Q, A, TT, KK, TH = map(np.concatenate, (V, Q, A, TT, KK, TH))
    Nn = normals(V, Q); mid = V[:m0 * n].reshape(m0, n, 3) - C[:, None]
    if np.sum(Nn[:m0 * n].reshape(m0, n, 3) * mid) < 0: Q = Q[:, ::-1]; Nn = -Nn
    # ---- fine parallel veins, real relief: 11 per petal, wandering a little, plus skin grain
    wob = A * 5.5 + .35 * noise(p3(TT / 13, A * 2, KK * 2.7), seed + 15)
    vein = np.cos(2 * np.pi * wob); vein = np.where(vein > 0, np.abs(vein) ** 2.2, .25 * vein)
    va = (.15 if FINE else .10) * size * smooth(TT, Lp + 8, Lp + 40) * (.6 + .7 * noise(p3(TT / 18, A * 3, KK), seed + 16)) * (1 - .4 * np.abs(A) ** 6)
    grain = .045 * fbm(V / 1.1, seed + 17, 2) + .10 * noise(V / 5, seed + 18)
    shr = wither * (.9 * ridged(p3(TT / 16, A * 2.2, KK * 1.3), seed + 19, 3) - .5) * smooth(TT, Lp + 6, Lp + 25)
    outer = V + Nn * (va * vein + grain + shr)[:, None]
    inner = V - Nn * (TH - .6 * va * vein)[:, None]
    put(name, *shell(Q, outer, inner))
    # ================= stamens and style (C. contractus close-up: 6 stamens just inside the mouth, style longer, 3-lobed)
    if openness < .3: return P
    bits = []; loc = lambda rr, ph, z: Ce + rr * (np.cos(ph) * Ne + np.sin(ph) * Be) + z * Te
    g = np.array([0, 0, -1.])
    for i in range(6):
        ph = i * 60 * D + .1 * rng.normal(); deep = 13 if i % 2 else 7; out = rng.uniform(6, 13) * size * (1 - .5 * wither)
        r0 = float(rad(Lp + Lt - deep)) - 1.25
        pts = np.array([loc(float(rad(Lp + Lt - deep - 3)) - .95, ph, -deep - 3), loc(r0 - .1, ph, -deep), loc(r0 - .9, ph, -deep * .4), loc(Rth * .62, ph + .15 * rng.normal(), out * .45),
                        loc(Rth * rng.uniform(.45, .75), ph + .3 * rng.normal(), out) + g * rng.uniform(0, 1.5)])
        z = np.linspace(0, 1, 5); zz = np.linspace(0, 1, 26); F = np.stack([curve(z, pts[:, c])(zz) for c in range(3)], 1)
        bits.append(strand(F, np.linspace(.72, .34, 26) * size, 10, ell=.75, up=Ne, lump=.12, seed=seed + i))
        # anther: a little loaf, hung by its middle, so each one tips its own way
        d = unit(unit(F[-1] - F[-3]) * rng.uniform(-.2, .7) + unit(rng.normal(size=3)) * .9); La = rng.uniform(5.2, 7) * size
        zz = np.linspace(-1, 1, 22); bow = unit(np.cross(d, rng.normal(size=3)))
        A3 = F[-1] + d * (zz * La / 2)[:, None] + bow * (.8 * zz ** 2)[:, None]
        bits.append(strand(A3, size * 1.12 * np.sqrt(np.clip(1 - np.abs(zz) ** 3.2, .01, 1)), 16, ell=.72, up=bow, lump=.22, seed=seed + 40 + i, groove=.42))
    out = rng.uniform(15, 24) * size; ph = rng.uniform(0, 6.28)
    zz = np.linspace(0, 1, 40); F = Ce + Te * (-22 + (22 + out) * zz)[:, None] + (Ne * np.cos(ph) + Be * np.sin(ph)) * (2.2 * np.sin(zz * 3.4))[:, None] + g * (5 * smooth(zz, .55, 1) ** 2)[:, None]
    bits.append(strand(F, np.linspace(.62, .5, 40) * size, 10, up=Ne, lump=.08, seed=seed))
    for i in range(3):
        ph = i * 2.1 + rng.random(); d = unit(F[-1] - F[-4]); s1 = unit(np.cross(d, [.3, .5, .8])); s2 = np.cross(d, s1)
        zz = np.linspace(0, 1, 10); bits.append(strand(F[-1] - d * .6 + d * (2.4 * zz)[:, None] + (s1 * np.cos(ph) + s2 * np.sin(ph)) * (2. * zz ** 1.6)[:, None], .42 * size, 8, up=s1, lump=.2, seed=i))
    put(name + '_stamens', *join(bits))
    return P

# =====================================================================  2. STRIPS (sheaths, bracts, blades)
def tongue(P, nrm, W, kap, disp=None, thick=.5, cols=40, veins=.12, vgap=1.6, seed=0, margin=.45):
    """A strip that follows line P, faces nrm, is W wide each side and curls round
    with curvature kap (1/radius). Used for grass sheaths, bracts and blades."""
    m = len(P); T = unit(np.gradient(P, axis=0)); nrm = unit(nrm - T * np.sum(nrm * T, 1, keepdims=True)); E = np.cross(nrm, T)
    a = np.linspace(-1, 1, cols + 1); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))][:, None]
    W = np.broadcast_to(W if np.ndim(W) == 2 else np.asarray(W)[:, None], (m, cols + 1)); kk = np.broadcast_to(kap, m)[:, None]; kk = np.where(np.abs(kk) < 1e-4, 1e-4, kk)
    u = a * W; x = np.sin(u * kk) / kk; sag = (1 - np.cos(u * kk)) / kk
    d = 0 if disp is None else disp(s, a, u)
    V = P[:, None] + x[..., None] * E[:, None] + (d - sag)[..., None] * nrm[:, None]
    V = V.reshape(-1, 3); Q = grid_quads(m, cols + 1); N = normals(V, Q)
    if np.sum(N.reshape(m, -1, 3)[:, cols // 2] * nrm) < 0: Q = Q[:, ::-1]; N = -N
    S = np.broadcast_to(s, W.shape); vgap = max(vgap, 9 * W.max() / cols)        # never finer than the tiles can show
    v = np.cos(2 * np.pi * (a * W.max() / vgap + .3 * noise(p3(S / 25, a * 4), seed + 1))); v = np.where(v > 0, np.abs(v) ** 1.6, .4 * v)
    h = veins * v * (.65 + .6 * noise(p3(S / 20, a * 5), seed + 2)) + .04 * fbm(p3(S / 1.5, u / 1.5), seed + 3, 2)
    t = thick * (1 - (1 - margin) * np.abs(a) ** 6) * np.ones((m, 1))
    return shell(Q, V + N * h.reshape(-1, 1), V - N * (t - .5 * h).reshape(-1, 1))

# =====================================================================  3. THE JOINTED STALK
class Stalk: pass

def scorch(q, z, c, seed):
    """Heat blisters: the skin bubbled where the fire ran past; about half have burst and sunk."""
    b = noise(q, seed + 31); o = noise(q * .45, seed + 32); where = smooth(noise(p3(z * .9, c * 1.1), seed + 33), -.12, .22)
    return where * (.75 * smooth(b, .36, .60) - 1.0 * smooth(b, .56, .68) * (o > 0))

def stalk(name, foot, top, R0, R1, nodes, bend, seed):
    """A hollow jointed cane. nodes = heights of the joints (0..1). It kinks a
    degree or two at every joint, like real grass, and leans with a long soft curve."""
    rng = np.random.default_rng(seed); z = np.linspace(0, 1, 900); foot, top = np.array(foot, float), np.array(top, float)
    P = foot + (top - foot) * z[:, None]; side = np.array([bend[0], bend[1], 0.])
    P += side * (np.sin(np.pi * z ** .85))[:, None]
    for j, h in enumerate(nodes):                                 # zigzag: at each joint the cane turns a couple of degrees, left then right
        a = seed * .7 + j * np.pi + rng.normal() * .5; k = rng.uniform(.030, .062) * (top[2] - foot[2]); P[:, :2] += (np.array([np.cos(a), np.sin(a)]) * k) * (np.maximum(z - h, 0) * (1 - z))[:, None]
    L = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); s = np.linspace(0, L, 900); P = resample(P, s / L)
    T, N, B = frames(P, np.array([1., 0, 0])); R = np.interp(s, [0, L * .12, L * .75, L], [R0 * 1.02, R0, (R0 + R1) / 2 * .97, R1])
    S = Stalk(); S.__dict__.update(P=P, T=T, N=N, B=B, R=R, s=s, L=L, nodes=[h * L for h in nodes], seed=seed)
    rows = np.unique(np.r_[np.arange(0, L, 2.6 if not FINE else 1.4), *[np.arange(max(h * L - 6, 0), h * L + 9, .3 if FINE else .6) for h in nodes], L])
    n = 176 if FINE else 80; ph = np.arange(n) * 2 * np.pi / n
    I = lambda M: np.stack([np.interp(rows, s, M[:, c]) for c in range(3)], 1)
    C, Nn, Bn = I(P), unit(I(N)), unit(I(B)); r = np.interp(rows, s, R)[:, None] * np.ones(n); Z = rows[:, None]
    for j, h in enumerate(S.nodes):                               # joint: swollen cushion above a sharp little groove
        lop = 1 + .45 * np.cos(ph - j * np.pi - seed) + .4 * noise(p3(np.cos(ph) * 1.3, np.sin(ph) * 1.3, j), seed + 8); h = h + 1.5 * np.cos(ph - j * 2.1) + .7 * noise(p3(np.cos(ph) * 2, np.sin(ph) * 2, j), seed + 9)   # no two joints alike, none quite level
        r += (.9 + .8 * lop) * smooth(Z, h - 2.6, h - .3) ** 2 * (1 - smooth(Z, h - .25, h + .1))                         # ring scar: climbs to a sharp lip...
        r -= (.55 + .25 * lop) * smooth(Z, h - .15, h + .15) * (1 - smooth(Z, h + .7, h + 1.5))                         # ...then drops off a step
        r += .40 * lop * np.exp(-((Z - h - 4.4) / 2.6) ** 2) + .08 * np.maximum(np.cos(ph * 13 + j), 0) ** 4 * np.exp(-((Z - h - 3.6) / .8) ** 2)   # growth cushion with its row of root buds
        nxt = S.nodes[j + 1] if j + 1 < len(S.nodes) else L       # the shallow groove a side-bud presses into the cane
        r -= .9 * np.exp(-(np.sin((ph - j * np.pi - seed) / 2) / .20) ** 2) * smooth(Z, h + 4, h + 12) * (1 - smooth(Z, h + (nxt - h) * .35, nxt))
    r *= 1 + .03 * np.cos(2 * ph + Z / 160) + .025 * noise(p3(Z / 45, np.cos(ph), np.sin(ph)), seed)
    lines = np.cos(ph * 31 + 5 * noise(p3(Z / 140, np.cos(ph) * 2, np.sin(ph) * 2), seed + 1)) * .5 + 1.2 * noise(p3(Z / 45, np.cos(ph) * 7, np.sin(ph) * 7), seed + 4)   # long fibres in the rind
    r += .075 * lines * (.6 + .6 * noise(p3(Z / 30, ph * 2), seed + 2)) + .05 * fbm(p3(Z / 2.5, ph * 5), seed + 3, 2)
    r += .16 * np.cos(ph * 19 + 4 * noise(p3(Z / 170, np.cos(ph) * 1.5, np.sin(ph) * 1.5), seed + 5)) * smooth(noise(p3(Z / 60, np.cos(ph) * 1.5, np.sin(ph) * 1.5), seed + 6), -.35, .35)      # faint lengthwise ribs that come and go
    r += scorch(p3(Z / 5.5, np.cos(ph) * R0 / 5, np.sin(ph) * R0 / 5), Z / 60, np.cos(ph), seed)
    V = C[:, None] + r[..., None] * (np.cos(ph)[None, :, None] * Nn[:, None] + np.sin(ph)[None, :, None] * Bn[:, None])
    Vi = C[:, None] + (r * .62)[..., None] * (np.cos(ph)[None, :, None] * Nn[:, None] + np.sin(ph)[None, :, None] * Bn[:, None])
    put(name, *shell(grid_quads(len(rows), n, True), V.reshape(-1, 3), Vi.reshape(-1, 3)))
    return S

def at(S, s):
    f = lambda M: np.stack([np.interp(s, S.s, M[:, c]) for c in range(3)], -1)
    return f(S.P), unit(f(S.T)), unit(f(S.N)), unit(f(S.B)), np.interp(s, S.s, S.R)

def sheath(name, S, j, cover, blade, curl, dry, seed):
    """The leaf-base that wraps the cane above each joint (photo: Cenchrus stems, Maui).
    It starts fused to the joint, overlaps itself in a slanting seam, opens at the
    collar, and ends in a short dead tip, because this lily grows no real leaves."""
    rng = np.random.default_rng(seed); h = S.nodes[j]; nxt = S.nodes[j + 1] if j + 1 < len(S.nodes) else S.L
    Ls = (nxt - h) * cover; ph0 = j * np.pi + S.seed + np.pi + rng.normal() * .35
    ds = 1.6 if FINE else 2.4; sa = np.r_[.25, .5, .9, 1.4, np.arange(2.2, Ls, ds)]; C, T, N, B, R = at(S, h + sa)
    e = np.cos(ph0) * N + np.sin(ph0) * B; f = sa / Ls
    gap = -.3 + 1.25 * smooth(sa, .2, .7) + 0.45 * np.exp(-((sa - 4.2) / 3.) ** 2) + .5 * f + (1.0 + 2.6 * dry) * smooth(f, .74, 1) ** 2
    P1 = C + e * (R + gap)[:, None]
    # the free tip: bends away from the cane, more and more
    nb = max(int(blade / ds), 6); f2 = np.linspace(0, 1, nb + 1)[1:]; beta = (curl[0] * f2 + curl[1] * f2 ** 2.5) * D; T1, e1 = T[-1], e[-1]
    side = np.cross(T1, e1); yaw = (rng.normal() * 40 * f2 ** 1.5) * D
    d = np.cos(beta)[:, None] * T1 + np.sin(beta)[:, None] * (np.cos(yaw)[:, None] * e1 + np.sin(yaw)[:, None] * side)
    P2 = P1[-1] + np.cumsum(d, 0) * blade / nb; n2 = np.cos(beta)[:, None] * e1 - np.sin(beta)[:, None] * T1
    P = np.r_[P1, P2]; nrm = np.r_[e, n2]; Rm = R + gap
    W = np.r_[Rm * np.pi * curve([0, .3, .7, 1], [1.13, 1.04, .80, .52])(f), Rm[-1] * np.pi * .52 * curve([0, .10, .3, .7, .93, 1], [1, .66, .42, .26, .09, .02])(f2)]
    kap = np.r_[1 / Rm, (1 / Rm[-1]) * curve([0, .3, 1], [1, .5 + .3 * dry, .4 + 1.6 * dry])(f2)]
    cols = 190 if FINE else 52; a = np.linspace(-1, 1, cols + 1); W2 = W[:, None] * np.ones(cols + 1); full = np.r_[f, 1 + f2 * blade / Ls][:, None]
    for _ in range(3):                                            # splits and bites along the dry margin
        c, w0, dep, sd = rng.uniform(.25, 1.1), rng.uniform(.01, .03), rng.uniform(.03, .16) * (.4 + dry), rng.choice([-1, 1])
        W2 *= 1 - dep * np.exp(-((full - c) / w0) ** 2) * (a * sd > 0) * np.abs(a) ** 4
    W2 *= 1 + (.035 * noise(p3(full * Ls / 30, np.sign(a) * 3), seed) + (.004 + .012 * dry) * noise(p3(full * Ls / 4, np.sign(a) * 3), seed + 1)) * np.abs(a) ** 6
    def disp(s, a, u):
        lap = 1.5 * smooth(a, .55, .95) * (1 - smooth(s, Ls * .8, Ls))                                        # one edge lies over the other
        wave = (.35 + 1.3 * dry) * noise(p3(s / 26, u / 9), seed + 5) * smooth(s, 8, 30) + dry * .8 * ridged(p3(s / 18, u / 8), seed + 6, 2) * smooth(s, 10, 40)
        lip = np.abs(a) ** 5 * (.8 + 2.6 * dry) * smooth(s, Ls * .6, Ls) * (.6 + noise(p3(s / 14, np.sign(a) * 2), seed + 7))
        collar = .5 * np.exp(-((s - Ls + 1) / 1.6) ** 2)
        keel = .8 * np.exp(-(u / 1.1) ** 2) * smooth(s, Ls * .5, Ls)
        lap = lap + scorch(p3(s / 5.5, u / 5, seed), s / 60, a * 1.5, seed) * smooth(s, 6, 14)
        return lap + np.maximum(wave, -.3) + lip + collar + keel
    bits = [tongue(P, nrm, W2, kap, disp, .55, cols, .20, 2.6, seed)]
    # ligule: the fringe of 2-5 mm hairs inside the collar (Tropical Forages fact sheet)
    for _ in range(34 if FINE else 16):
        x = rng.uniform(-1, 1) * W[len(sa) - 1] * .8 / Rm[-1]; er = np.cos(ph0 + x) * N[-1] + np.sin(ph0 + x) * B[-1]; l = rng.uniform(2, 5)
        zz = np.linspace(0, 1, 6)[:, None]; bits.append(strand(C[-1] + er * (Rm[-1] - .3) + T1 * l * zz + (er * rng.uniform(-.2, .8) + side * rng.normal() * .5) * l * .5 * zz ** 2 - T1 * .6, np.linspace(.2, .05, 6), 6, up=er))
    put(name, *join(bits), 0)

# =====================================================================  4. DRY SKIN: veil and bulb coats
def skin(name, centre, axis_at, path_r, path_z, L, wid, flaps, seed, step=2.2, cover=1.0, phi0=0., pleat=(0, 0), leave=None, gravity=.02, collide=None,
         jag=6., top=None, thick=.34, fibre=2.0, relief=.2, pinrows=2, steps=150, crump=.07, holes=3, cs=1., bend=.10, wrinkle=.45, flat=0, rips=0, eat=0., billow=0., sub=None, hairs=20, hold=(.05, .02), crease=(), flake=(0, 0), hole=(1.5, 4.5), curl=0., guard=12., iron=0):
    """One torn layer of papery bulb coat.
      path_r/path_z  the line it lies on when whole (distance along it -> radius, height)
      wid(l)         the true flat width of the skin at distance l (wider than its seat = gathers)
      flaps          list of (start, end, length, leave_at, bend, limit): between two angles the skin
                     has torn free, leaves the surface at leave_at and curls outward"""
    rng = np.random.default_rng(seed); n = int(wid(L * .6) / step); m = int(L / step) + 1
    c = np.linspace(0, 1, n + 1); ph = phi0 + (c - .5) * 2 * np.pi * cover
    Lc = np.zeros(n + 1); LV = np.full(n + 1, 1e9); BD = np.zeros(n + 1); LM = np.zeros(n + 1); CC = c.copy(); cuts = []; late = []; prof = []; where_ = np.zeros(n + 1, int)
    for (c0, c1, ln, lv, bd, lm, dp) in flaps:
        k = (c >= c0 - 1e-6) & (c <= c1 + 1e-6); x = (c[k] - c0) / (c1 - c0)
        tip = 1 - .38 * np.abs(2 * x - 1 + .35 * rng.normal()) ** 3 + .30 * noise(p3(x * 2.6, c0 * 9), seed + 6)      # ragged, not leaf-shaped
        Lc[k] = ln * np.clip(tip, .25, 1); LV[k] = lv; BD[k] = bd; LM[k] = 100 if callable(lm) else lm; where_[k] = len(prof); prof.append((lm, ln)); CC[k] = (c0 + c1) / 2; cuts.append((int(round(c1 * n)), dp))
        for _ in range(rips): late.append((int(n * (c0 + (c1 - c0) * rng.uniform(.12, .88))), ln * rng.uniform(.45, .9)))      # shorter rips running in from the end
    Lc *= 1 + (.10 if cs > 3 else .24) * noise(p3(c * 7, 0), seed + 1); Lc += jag * noise(p3(c * n / 2.7, 0), seed + 2) + jag * .8 * (rng.random(n + 1) - .5); Lc = np.clip(Lc, 6, L * 1.15)
    v = np.linspace(0, 1, m)[:, None] * Lc                          # distance along the fibre of every point
    fine = np.linspace(0, L * 1.2, 500); r0 = path_r(fine); z0 = path_z(fine); b0 = np.arctan2(np.gradient(r0), np.gradient(z0))
    X = np.zeros((m, n + 1, 3)); dl = fine[1]
    for j in range(n + 1):
        be = b0 + np.minimum(np.maximum(fine - LV[j], 0) * BD[j], np.maximum(LM[j] - b0 / D, 0)) * D
        if callable(prof[where_[j]][0]): be = np.maximum(b0, 0) * 0 + prof[where_[j]][0](fine / prof[where_[j]][1]) * D       # a flap that follows its own drawn curve
        rr = r0[0] + np.r_[0, np.cumsum(np.sin(be[1:]) * dl)]; zz = z0[0] + np.r_[0, np.cumsum(np.cos(be[1:]) * dl)]
        r = np.interp(v[:, j], fine, rr) + pleat[1] * 2.2 * smooth(v[:, j], 3, 18) * (1 - (.25 if billow else .6) * smooth(v[:, j], 40, 110)) * noise(p3(c[j] * pleat[0] * 1.6, v[:, j] / 90), seed + 4); z = np.interp(v[:, j], fine, zz)
        r += billow * noise(p3(c[j] * 5.2, v[:, j] / 85), seed + 5) * smooth(v[:, j], 18, 100)      # big slow drapes
        r += .7 * noise(p3(v[:, j] / 12, j / 4), seed + 3) * smooth(v[:, j], 2, 12); r += .8 * (c[j] - .5) * (cover > .95)
        A, e1, e2 = axis_at(z); round_ = A + r[:, None] * (np.cos(ph[j]) * e1 + np.sin(ph[j]) * e2)
        if flat:                                                    # a torn flap opens out into a broad sheet instead of staying wrapped round
            pc = phi0 + (CC[j] - .5) * 2 * np.pi * cover; w = (c[j] - CC[j]) * wid(v[:, j]) / flat; g = (smooth(v[:, j], min(LV[j], 30), min(LV[j], 30) + 45) * (1 if LM[j] > 60 else .75))[:, None]
            er = np.cos(pc) * e1 + np.sin(pc) * e2; et = np.cross([0, 0, 1.], er)
            round_ = round_ * (1 - g) + g * (A + er * (r + flat * (np.cos(w) - 1))[:, None] + et * (flat * np.sin(w))[:, None])
        X[:, j] = round_
    ok = np.ones((m - 1, n), bool)
    for k, dp in cuts:                                              # tears run ALONG the fibres
        if 0 < k < n: ok[(v[:-1, k] > dp), k if k < n else n - 1] = False
    for k, dp in late:
        if 0 < k < n: ok[(v[:-1, k] > dp), k] = False
    u = (c - .5)[None] * wid(v); uv = np.stack([u, v], -1); burns = []
    for _ in range(holes):                                          # burnt-through holes: one bigger, a few pinholes round it
        i, j = int(rng.uniform(.35, .95) * (m - 1)), int(rng.uniform(.06, .94) * n); b = rng.uniform(*hole); burns.append((u[i, j], v[i, j], b))
        for _ in range(rng.integers(1, 5)): burns.append((u[i, j] + rng.normal() * b * 1.7, v[i, j] + rng.normal() * b * 2.2, rng.uniform(.5, 1.2)))
    ru = np.abs(np.diff(u, axis=1)) * (1 + crump * 2.4 * noise(p3((u[:, 1:]) / 8 / cs, v[:, 1:] / 20 / cs), seed + 8) + crump * (1 if cs == 1 else .35)); rv = np.diff(v, axis=0) * (1 + crump * (1.8 if cs == 1 else 1.1) * noise(p3(u[1:] / 9 / cs, v[1:] / 15 / cs), seed + 9) + crump * (.3 if cs == 1 else 0))
    pin = np.zeros((m, n + 1), bool); pin[:pinrows] = True
    X = crumple(X, ok, ru, rv, steps, 5, pin, collide, (0, 0, -gravity), bend, follow=np.where(v < LV, *hold), iron=iron)
    # a rip starts as a hairline and only gapes further along
    for k, dp in cuts + late:
        if 0 < k < n:
            g = .47 * (1 - smooth(v[:, k], dp + 4, dp + 26))[:, None] * (v[:, k] > dp)[:, None]; dx = X[:, k + 1] - X[:, k]; X[:, k] += g * dx; X[:, k + 1] -= g * dx
    sub = sub if sub is not None else (2 if FINE else 1)
    # keep only the biggest connected scrap (no floating confetti)
    from scipy.ndimage import label
    lab, k = label(ok); ok = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    bits = [paper(X, ok, uv, thick, sub, fibre if sub > 1 else max(fibre, 3.2), relief, seed, .22, wrinkle, crease, flake, burns, guard, curl)]
    rp, rd, rv = paper.rim; far = np.where(rv > guard * 1.5)[0]
    for _ in range(hairs if len(far) else 0):                       # loose fibres sticking out of the tears
        i = rng.choice(far); d = rd[i]; l = rng.uniform(3, 11); zz = np.linspace(0, 1, 9)[:, None]
        bits.append(strand(rp[i] + d * (l * zz - .8) + (unit(rng.normal(size=3)) * .5 + [0, 0, -.2]) * l * zz ** 2, np.linspace(.15, .05, 9), 6, up=(.3, .2, .9)))
    put(name, *join(bits), 1); return X

def straight_axis(S, s0):
    """Coordinates that ride on a stalk: height z measured from s0 along it."""
    def f(z):
        C, T, N, B, R = at(S, np.clip(s0 + z, 0, S.L)); extra = np.maximum(s0 + z - S.L, 0) + np.minimum(s0 + z, 0)
        return C + T * extra[:, None], N, B
    return f

def stalk_wall(S, gap=.7):
    from scipy.spatial import cKDTree
    k = cKDTree(S.P)
    def f(X):
        d, i = k.query(X); need = S.R[i] + gap; bad = (d < need) & (i < len(S.P) - 1)
        X = X.copy(); X[bad] = S.P[i[bad]] + (X[bad] - S.P[i[bad]]) * (need[bad] / np.maximum(d[bad], .01))[:, None]; return X
    return f

# =====================================================================  5. WHERE PEDICELS GROW OUT OF THE STALK
def umbel_base(name, S, lines, seed):
    """The swollen top of the stalk. Built as one solid blob-field, so the little
    flower stalks melt into it instead of being stuck on."""
    U, T, N, B, R = at(S, np.array([S.L])); U, T, R = U[0], T[0], R[0]; h = .5 if not FINE else .36
    lo = U - 22; hi = U + 28; g = [np.arange(lo[c], hi[c], h) for c in range(3)]; G = np.stack(np.meshgrid(*g, indexing='ij'), -1).astype(np.float32)
    def cone(a, b, ra, rb):
        ab = b - a; t = np.clip(((G - a) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(G - a - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
    d = cone(U - T * 13, U - T * 3, R * .93, R * 1.13); d2 = cone(U - T * 3, U + T * 1.5, R * 1.13, R * .8); k = 3.
    smin = lambda a, b, k: np.minimum(a, b) - np.maximum(k - np.abs(a - b), 0) ** 2 / (4 * k)
    d = smin(d, d2, 2)
    for s, P in lines:
        i, j, l = np.searchsorted(s, [0.01, 8, 19]); d = smin(d, smin(cone(P[0], P[j], 4.6, 3.9), cone(P[j], P[l], 3.9, 2.7), .6), 2.6)
    V, F, _, _ = marching_cubes(d, 0, spacing=(h,) * 3); V = V + [x[0] for x in g]
    Nn = np.zeros_like(V); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    for c in range(3): np.add.at(Nn, F[:, c], fn)
    V = V + unit(Nn) * (.16 * fbm(V / 3, seed, 3) + .10 * np.cos(np.arctan2((V - U) @ B[0], (V - U) @ N[0]) * 30))[:, None]
    PARTS[name] = (V.astype(np.float32), F.astype(np.int32), 0)

# =====================================================================  6. BULBS
FEET = {'A': (0., -26.), 'B': (55., 16.), 'C': (-52., 30.)}
RB = curve([0, 18, 40, 54, 68, 84, 100, 116], [26, 32, 34.5, 33, 26, 18, 13.6, 10.])      # Hippeastrum bulb photo: round belly, long shoulder, neck a third as wide

def bulbs(stalks):
    """Three bulbs that budded off one another, so they are joined at the hip."""
    h = .9 if FINE else 1.7; lo = np.array([-98, -72, 0]); g = [np.arange(lo[0], 100, h), np.arange(lo[1], 76, h), np.arange(3, 117, h)]
    x, y, z = np.meshgrid(*g, indexing='ij'); d = None
    for i, S in enumerate(stalks):
        fx, fy = np.interp(z, S.P[:, 2], S.P[:, 0]), np.interp(z, S.P[:, 2], S.P[:, 1])
        a = np.arctan2(y - fy, x - fx); r = np.hypot(x - fx, y - fy)
        e = (r - RB(z) * (1 + .05 * np.cos(2 * a + i) + .03 * np.cos(3 * a + 2 * i)) + .22 * np.cos(a * 34 + z / 30)) * .86
        d = e if d is None else np.minimum(d, e) - np.maximum(9 - np.abs(d - e), 0) ** 2 / 36
    d = np.maximum(d, np.maximum(4.2 - z, z - 115.4)); V, F, _, _ = marching_cubes(d.astype(np.float32), 0, spacing=(h,) * 3); V += [c[0] for c in g]
    PARTS['bulbs'] = (V.astype(np.float32), F.astype(np.int32), 0)

def coat(name, S, foot, z0, ztop, off, cover, phi0, flaps, seed, slack=1.05, **kw):
    """One old bulb-skin: sits on the bulb at a small distance and follows it up the neck."""
    col = lambda z: np.maximum(RB(np.clip(z, 0, 108)), np.interp(z, S.P[:, 2], S.R, left=0) + .6) + off
    z = np.linspace(z0, z0 + 130, 600); r = col(z); l = np.r_[0, np.cumsum(np.hypot(np.diff(z), np.diff(r)))]
    L = np.interp(ztop, z, l); pr = lambda q: np.interp(q, l, r); pz = lambda q: np.interp(q, l, z)
    def ax(zz):
        c = np.stack([np.interp(zz, S.P[:, 2], S.P[:, 0], left=foot[0]), np.interp(zz, S.P[:, 2], S.P[:, 1], left=foot[1]), zz], 1)
        return c, np.tile([1., 0, 0], (len(zz), 1)), np.tile([0, 1., 0], (len(zz), 1))
    def push(X):
        c = ax(X[:, 2])[0]; v = X[:, :2] - c[:, :2]; r = np.linalg.norm(v, axis=1); n = col(X[:, 2]) - .3; b = r < n; X = X.copy()
        X[b, :2] = c[b, :2] + v[b] * (n[b] / np.maximum(r[b], .01))[:, None]; X[:, 2] = np.maximum(X[:, 2], 26); return X
    return skin(name, None, ax, pr, pz, L, lambda q: 2 * np.pi * np.interp(q, l, r) * cover * (1 + (slack - 1) * .45), flaps, seed, cover=cover, phi0=phi0, collide=push, step=2.5, thick=.17, relief=.27, fibre=1.9, crump=.022, cs=2.2, bend=.2, rips=2, wrinkle=.3,
                crease=((17, 1.35), (8, .45), (3.6, .1)), iron=5, flake=(7., .42), curl=1.3, holes=2, hole=(1.2, 3.4), guard=6., **kw)

# =====================================================================  7. BURNT GROUND
_c = np.random.default_rng(5); CELLS = np.array([(x * 37 + _c.uniform(-17, 17), y * 37 + _c.uniform(-17, 17)) for x in range(-11, 12) for y in range(-11, 12)]); TILT = _c.normal(size=(len(CELLS), 3))
def soil(x, y, detail=True):
    """Height of the cracked ash crust at (x, y). Plates of dried ash-mud shrink, crack
    apart and curl up at their edges."""
    from scipy.spatial import cKDTree
    q = p3(x / 30, y / 30); wx = x + 7 * noise(q, 31) + 2.2 * noise(q * 3.7, 33); wy = y + 7 * noise(q, 32) + 2.2 * noise(q * 3.7, 34)
    sh = np.shape(x); d, i = cKDTree(CELLS).query(np.stack([wx.ravel(), wy.ravel()], 1), k=2); a, b = CELLS[i[:, 0]], CELLS[i[:, 1]]
    e = (((d[:, 1] ** 2 - d[:, 0] ** 2) / (2 * np.linalg.norm(a - b, axis=1)))).reshape(sh)                      # distance to the nearest crack
    t = TILT[i[:, 0]]; rel = np.stack([wx.ravel(), wy.ravel()], 1) - a
    z = 25 + 5 * noise(p3(x / 120, y / 120), 35) + (t[:, 0] * 1.3 + (t[:, 1] * rel[:, 0] + t[:, 2] * rel[:, 1]) * .045).reshape(sh)
    wd = np.maximum(1.05 + 1.5 * noise(p3(x / 40, y / 40), 36) + .5 * noise(p3(x / 5, y / 5), 37), .15)          # some cracks gape, some close up
    z += 2.6 * np.exp(-np.maximum(e - wd, 0) / 6.5) * (.6 + .7 * noise(p3(x / 25, y / 25), 38)) - 12.5 * (1 - smooth(e, wd * .35, wd * 1.15 + .5))
    hair = np.abs(noise(p3(x / 15, y / 15), 39)); z -= 1.5 * np.exp(-(hair / .035) ** 2) * smooth(noise(p3(x / 45, y / 45), 40), 0, .35)   # hairline second cracks
    for fx, fy in FEET.values():                                                                                # soil heaved up as each neck pushed through
        r = np.hypot(x - fx, y - fy); z += 5 * np.exp(-((r - 40) / 16) ** 2) + 2 * (r < 38)
    if detail:
        z += 1.1 * fbm(p3(x / 9, y / 9), 41, 3) + .75 * np.abs(fbm(p3(x / 2.6, y / 2.6), 44, 3)) + .42 * noise(p3(x / 1.5, y / 1.5), 47) * smooth(noise(p3(x / 22, y / 22), 49), -.3, .4) + .8 * np.maximum(noise(p3(x / 3.4, y / 3.4), 53), .1)
        clod = noise(p3(x / 5.5, y / 5.5), 48) + .35 * noise(p3(x / 1.7, y / 1.7), 54); z += 1.7 * smooth(clod, .46, .58) * (.6 + .8 * noise(p3(x / 3, y / 3), 55))
    return z

def patch_edge(x, y, plates=True):
    """How far the ash reaches in each direction. Whole crust plates have broken away, so the edge steps from plate to plate."""
    from scipy.spatial import cKDTree
    q = p3(x / 30, y / 30); wx = x + 7 * noise(q, 31) + 2.2 * noise(q * 3.7, 33); wy = y + 7 * noise(q, 32) + 2.2 * noise(q * 3.7, 34)      # same wobble as in soil(), so the steps sit on the cracks
    a = np.arctan2(y, x); step = 0
    if plates: i = cKDTree(CELLS).query(np.stack([wx.ravel(), wy.ravel()], 1))[1]; step = 17 * np.clip(TILT[i, 0], -1.6, 1.6).reshape(np.shape(x)) + 9 * noise(p3(x / 9, y / 9), 52) + 4 * noise(p3(x / 2.6, y / 2.6), 56)
    return 268 + step + 24 * noise(p3(np.cos(a) * 1.6, np.sin(a) * 1.6), 50) + 17 * noise(p3(np.cos(a) * 5, np.sin(a) * 5), 51)

def top_of(x, y, detail=True):
    """The real surface height, including where the patch thins out to nothing at its rim."""
    e = patch_edge(x, y); r = np.hypot(x, y * 1.08); return np.where(r > e, 0, np.maximum(soil(x, y, detail) * (1 - smooth(r, patch_edge(x, y, False) - 150, patch_edge(x, y, False) + 14)) ** 1.1, .3))

def ground():
    h = .8 if FINE else 1.9; g = np.arange(-325, 326, h); x, y = np.meshgrid(g, g, indexing='ij'); r = np.hypot(x, y * 1.08); a = np.arctan2(y, x)
    edge = patch_edge(x, y); z = top_of(x, y); n = len(g)
    inside = r < edge; ok = inside[:-1, :-1] & inside[1:, :-1] & inside[:-1, 1:] & inside[1:, 1:]
    from scipy.ndimage import label, binary_fill_holes
    l, _ = label(ok); ok = binary_fill_holes(l == np.argmax(np.bincount(l.ravel())[1:]) + 1)
    V = np.stack([x, y, np.maximum(z, .3)], -1).reshape(-1, 3); Q = grid_quads(n, n)[ok.ravel()]; V, Q = split_pinches(V, Q); e = open_edges(Q)
    for _ in range(4):                                              # take the grid's staircase off the outline
        A = np.zeros_like(V); np.add.at(A, e[:, 0], V[e[:, 1]]); np.add.at(A, e[:, 1], V[e[:, 0]]); k = np.unique(e); V[k] = .5 * V[k] + .25 * A[k]
    V, T = shell(Q, V, V * [1, 1, 0])       # flat underside, closed all round
    PARTS['ground'] = (V.astype(np.float32), T.astype(np.int32), 2)

# =====================================================================  8. BURNT STUBS AND SCORCHED BLADES
def stub(x, y, lean, az, R, H, seed):
    """A hollow grass cane burnt off short: ragged rim, split wall, a joint, charred husk."""
    rng = np.random.default_rng(seed); n = 72 if FINE else 40; m = int(H / (1. if FINE else 2)) + 14; z0 = float(top_of(np.array([[x]]), np.array([[y]]), False)[0, 0]) - 14
    ph = np.arange(n) * 2 * np.pi / n; cc = np.cos(ph); ss = np.sin(ph)
    top = H + 14 + R * 1.0 * noise(p3(cc * .8, ss * .8), seed) + R * .75 * noise(p3(cc * 4, ss * 4), seed + 1) + R * .3 * rng.normal(size=n)
    top -= H * rng.uniform(.1, .45) * np.exp(-(np.sin((ph - rng.uniform(0, 6)) / 2) / .10) ** 2)               # one long split
    s = np.linspace(0, 1, m)[:, None] * top; d = np.array([np.sin(lean) * np.cos(az), np.sin(lean) * np.sin(az), np.cos(lean)]); e1 = unit(np.cross(d, [.2, .9, .1])); e2 = np.cross(d, e1)
    bow = (s / (H + 14)) ** 2 * R * rng.uniform(-1, 1); node = 14 + H * rng.uniform(.25, .6)
    r = R * (1.12 - .18 * s / (H + 14)) + .13 * R * np.exp(-((s - node) / (R * .35)) ** 2) - .05 * R * np.exp(-((s - node + R * .5) / (R * .15)) ** 2)
    r *= 1 + .05 * noise(p3(s / 12, cc, ss), seed + 2) - .10 * smooth(s / top, .7, 1) + .10 * smooth(s / top, .9, 1) * noise(p3(cc * 3, ss * 3), seed + 3)
    r += .16 * np.cos(ph * (R * 3.2 // 1) + noise(p3(s / 9, cc, ss), seed + 4) * 2) * .7 + .25 * ridged(p3(s / 6, cc * 2.5, ss * 2.5), seed + 5, 2) ** 3                       # charring crackle
    V = np.array([x, y, z0]) + s[..., None] * d + (r * cc + bow)[..., None] * e1 + (r * ss)[..., None] * e2
    ri = np.maximum(r - np.clip(R * .26, .7, 2.2) * (1 - .55 * smooth(s / top, .85, 1)), .2) * smooth(s, node - R * .1, node + R * .9) + .2                                            # hollow above the joint, solid below
    Vi = np.array([x, y, z0]) + s[..., None] * d + (ri * cc + bow)[..., None] * e1 + (ri * ss)[..., None] * e2
    bits = [shell(grid_quads(m, n, True), V.reshape(-1, 3), Vi.reshape(-1, 3))]
    for k in range(rng.integers(4, 7)):                                                                          # nested burnt sheaths round it, like the coats of a leek
        a0 = k * 2.5 + rng.uniform(-.5, .5); l = H * rng.uniform(.35, 1.15) * (1 - .06 * k); q = np.linspace(2, 14 + l, max(int(l / (1.5 if FINE else 2.4)), 14)); f = q / q[-1]; o = np.cos(a0) * e1 + np.sin(a0) * e2; off = .5 + .75 * k + rng.uniform(1, 11) * smooth(f, .45, 1) ** 1.8
        P = np.array([x, y, z0]) + q[:, None] * d + o * (R * 1.12 + off)[:, None]; w = (R + k) * rng.uniform(1.5, 2.9) * curve([0, .5, .8, .93, 1], [1.05, .95, .62, .3, .05])(f)
        kc = 28 if FINE else 18; a = np.linspace(-1, 1, kc + 1); w = w[:, None] * (1 + (.12 + .5 * smooth(f, .5, 1))[:, None] * noise(p3(f[:, None] * l / 3.2, np.sign(a) * 2 + a * .8), seed + 9 + k))
        bits.append(tongue(P, np.tile(o, (len(q), 1)), np.maximum(w, .15), 1 / (R * 1.12 + 1 + off * 1.5), lambda s, a, u: 1.3 * noise(p3(s / 9, u / 4), seed + 11 + k) * smooth(s, 14, 24) + .9 * ridged(p3(s / 7, u / 3), seed + 13 + k, 2) * smooth(s, 14, 40), .5, kc, .17, 1.5, seed + k))
    return join(bits)

def tuft(x, y, count, rad, seed, hgt=(10, 42)):
    """The black shaving-brush a burnt grass clump leaves behind (C. contractus 4-0008, right of the stalk)."""
    rng = np.random.default_rng(seed); bits = []
    for i in range(count):
        r, a = rad * np.sqrt(rng.random()), rng.uniform(0, 6.28); bx, by = x + r * np.cos(a), y + r * np.sin(a); H = rng.uniform(*hgt) * (1.15 - .6 * r / rad); z = float(top_of(np.array([[bx]]), np.array([[by]]), False)[0, 0]) - 5
        lean = .75 * r / rad + rng.normal() * .16; aa = a + rng.normal() * .5; m = 14 if FINE else 10; f = np.linspace(0, 1, m); th = lean + rng.normal() * .7 * f ** 2
        d = np.stack([np.sin(th) * np.cos(aa), np.sin(th) * np.sin(aa), np.cos(th)], 1); P = np.array([bx, by, z]) + np.cumsum(d, 0) * (H + 5) / m
        w = rng.uniform(1.1, 3.0) * curve([0, .5, .9, 1], [1, .8, .45, rng.uniform(.05, .4)])(f); nn = np.array([np.cos(aa + rng.normal()), np.sin(aa + rng.normal()), .1])
        bits.append(tongue(P, np.tile(nn, (m, 1)), w, rng.uniform(.15, .5), lambda s, a, u: .5 * noise(p3(s / 5, a * 2), seed + i), rng.uniform(.35, .7), 8 if FINE else 6, .08, 1.2, seed + i, .6))
    return join(bits)

def blade(x, y, az, L, W, rise, curl, seed):
    """A long leaf that the fire dried in seconds: V-folded, arched, twisted, rolled at the tip."""
    rng = np.random.default_rng(seed); m = int(L / (1.2 if FINE else 2.4)); f = np.linspace(0, 1, m); th = (90 - rise + (rise + 62) * smooth(f, 0, .6) + curl * smooth(f, .55, 1) ** 1.5) * D
    a = az + 1.1 * noise(p3(f * 2.2, seed), 3) + rng.normal() * .5 * f; d = np.stack([np.sin(th) * np.cos(a), np.sin(th) * np.sin(a), np.cos(th)], 1)
    z = float(top_of(np.array([[x]]), np.array([[y]]), False)[0, 0]) - 3; P = np.array([x, y, z]) + np.cumsum(d, 0) * L / m
    gz = top_of(P[None, :, 0], P[None, :, 1], False)[0] + 1.5; P[4:, 2] = np.maximum(P[4:, 2], gz[4:]); P[:, 2] = gaussian_filter(P[:, 2], 3 if not FINE else 6, mode='nearest')
    n0 = np.stack([-np.cos(th) * np.cos(a), -np.cos(th) * np.sin(a), np.sin(th)], 1); T = unit(np.gradient(P, axis=0)); tw = (rng.normal() * 150 * f ** 1.6 + 25 * noise(p3(f * 4, seed), 5)) * D
    n0 = n0 * np.cos(tw)[:, None] + np.cross(T, n0) * np.sin(tw)[:, None]; cols = 36 if FINE else 20; aa = np.linspace(-1, 1, cols + 1)
    w = W * curve([0, .15, .5, .85, 1], [.55, .95, 1, .5, .04])(f)[:, None] * (1 + .10 * noise(p3(f[:, None] * L / 7, np.sign(aa) * 3), seed + 2) * np.abs(aa) ** 4)
    for _ in range(4): c, s0, k = rng.uniform(.2, 1), rng.choice([-1, 1]), rng.uniform(.2, .6); w = w * (1 - k * np.exp(-((f[:, None] - c) / .018) ** 2) * (aa * s0 > 0) * np.abs(aa) ** 5)
    kap = -curve([0, .4, 1], [.10, .06 + .10 * rng.random(), .30 + .25 * rng.random()])(f) * 5 / W * -1
    fold = lambda s, a, u: 1.7 * np.abs(a) - .5 * np.exp(-(a / .10) ** 2) + 1.5 * np.abs(a) ** 2 * noise(p3(s / 13, np.sign(a) * 2 + a), seed + 4) + .6 * ridged(p3(s / 9, u / 4), seed + 6, 2)
    return tongue(P, n0, w, kap, fold, .42, cols, .13, 1.3, seed)

def chips(count, seed):
    """Crumbs of charcoal: broken, sharp-cornered, half sunk in the ash."""
    from scipy.spatial import ConvexHull
    rng = np.random.default_rng(seed); VV, FF, o = [], [], 0
    for _ in range(count):
        r, a = 275 * np.sqrt(rng.random()), rng.uniform(0, 6.28); x, y = r * np.cos(a), r * np.sin(a)
        p = rng.normal(size=(14, 3)); p = unit(p) * np.array([1, rng.uniform(.4, .8), rng.uniform(.25, .6)]) * rng.lognormal(.45, .65); R3 = np.linalg.qr(rng.normal(size=(3, 3)))[0]; p = p @ (np.eye(3) * .75 + R3 * .25).T
        h = ConvexHull(p); f = h.simplices.copy(); nn = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]); fl = np.sum(nn * h.equations[:, :3], 1) < 0; f[fl] = f[fl][:, ::-1]
        VV.append(p + [x, y, float(top_of(np.array([[x]]), np.array([[y]]))[0, 0]) + .3]); FF.append(f + o); o += len(p)
    PARTS['chips'] = (np.concatenate(VV).astype(np.float32), np.concatenate(FF).astype(np.int32), 1)

def grit(count, seed, size=(-.15, .5), rim=.62):
    """Loose ash crumbs: thick along the broken rim, thinning out beyond it, a few on top."""
    from scipy.spatial import ConvexHull
    rng = np.random.default_rng(seed); a = rng.uniform(0, 6.283, count); r = np.where(rng.random(count) < rim, 262 + 20 * rng.normal(size=count) + 16 * rng.exponential(size=count), 270 * np.sqrt(rng.random(count))); r = np.minimum(r, 335)
    lump = noise(p3(np.cos(a) * 4, np.sin(a) * 4), seed) > -.25 + .5 * rng.random(count); a = np.where(lump, a, a + .35); x, y = r * np.cos(a), r * np.sin(a) / 1.04; z = top_of(x, y); VV, FF, o = [], [], 0
    for i in range(count):
        p = unit(rng.normal(size=(11, 3))) * rng.uniform(.65, 1.15, (11, 1)) * [1, rng.uniform(.6, 1), rng.uniform(.45, .85)] * rng.lognormal(*size); t = rng.uniform(0, 6.28); p = p @ np.array([[np.cos(t), np.sin(t), 0], [-np.sin(t), np.cos(t), 0], [0, 0, 1]])
        h = ConvexHull(p); f = h.simplices.copy(); nn = np.cross(p[f[:, 1]] - p[f[:, 0]], p[f[:, 2]] - p[f[:, 0]]); fl = np.sum(nn * h.equations[:, :3], 1) < 0; f[fl] = f[fl][:, ::-1]
        used = np.unique(f); m = np.full(11, -1); m[used] = np.arange(len(used)); p = p[used]; f = m[f]
        VV.append(p + [x[i], y[i], z[i] - p[:, 2].min() * .6 if z[i] > 0 else -p[:, 2].min()]); FF.append(f + o); o += len(p)
    return np.concatenate(VV), np.concatenate(FF)

def flakes(count, seed):
    """Feather-light flakes of burnt leaf that settled on the ash."""
    rng = np.random.default_rng(seed); bits = []
    for i in range(count):
        r, a = 285 * np.sqrt(rng.random()), rng.uniform(0, 6.28); L = rng.uniform(5, 19); m = 10; f = np.linspace(0, 1, m); az = rng.uniform(0, 6.28) + rng.normal() * f
        P = np.stack([r * np.cos(a) + np.cumsum(np.cos(az)) * L / m, r * np.sin(a) + np.cumsum(np.sin(az)) * L / m, 0 * f], 1); z = top_of(P[None, :, 0], P[None, :, 1], False)[0]
        if np.ptp(z) > 7: continue
        P[:, 2] = gaussian_filter(z, 2) + .6 + rng.uniform(0, 5) * (f - rng.uniform(.2, .8)) ** 2 * 2
        bits.append(tongue(P, np.tile([rng.normal() * .25, rng.normal() * .25, 1.], (m, 1)), rng.uniform(1.2, 3.4) * curve([0, .2, .7, 1], [.35, 1, .8, .2])(f), rng.uniform(-.35, .35), lambda s, a, u: .5 * noise(p3(s / 3, a * 2), seed + i), .4, 8, .08, 1., seed + i, .7))
    put('flakes', *join(bits), 1)

# =====================================================================  9. PUT THE PLANT TOGETHER
def spread_flowers(S, spec, seed, tries=300):
    """Choose the angle of every flower round the head so that none of them pass
    through each other (they jostle for room, as in the photo)."""
    U, T, N, B, R = (q[0] for q in at(S, np.array([S.L]))); rng = np.random.default_rng(seed); best = (-1e9, None); n = len(spec)
    for _ in range(tries):
        az = np.arange(n) * 2 * np.pi / n + rng.normal(size=n) * .22 + spec[0]['az0']; pts = []; rad = []
        for i, f in enumerate(spec):
            b = U + 4.6 * np.array([np.cos(az[i]), np.sin(az[i]), 0]) - T * 1.5
            s, P = axis_line(b, az[i], f['tilt0'], f['tilt1'], f['Lp'], f['Lt'], f.get('hook', 30), f['seed']); d = unit(P[-1] - P[-8]); k = np.linspace(0, 1, 6)[:, None]
            pts.append(np.r_[P[100::12], P[-1] + d * f['Ll'] * k]); rad.append(np.r_[np.full(len(P[100::12]), 8.5), 11 + 19 * f['openness'] * k[:, 0]])
        m = min(np.min(np.linalg.norm(pts[i][:, None] - pts[j][None], axis=-1) - rad[i][:, None] - rad[j][None]) for i in range(n) for j in range(i))
        if m > best[0]: best = (m, az)
    print('  tightest gap between flowers, mm:', round(best[0], 1)); return U, T, best[1]

def head(tag, S, spec, seed, q=None):
    U, T, az = spread_flowers(S, spec, seed); lines = []
    for i, f in enumerate(spec):
        f = dict(f); f.pop('az0', 0); b = U + 4.6 * np.array([np.cos(az[i]), np.sin(az[i]), 0]) - T * 1.5
        f['q'] = 1. if q is None else q[i] if isinstance(q, (list, tuple)) else q
        P = flower(f'{tag}_flower{i}', b, az[i], **f); s = np.linspace(0, f['Lp'] + f['Lt'], len(P)); lines.append((s, P))
    umbel_base(tag + '_umbel', S, lines, seed)

def bracts(tag, S, many, seed, long=(38, 66)):
    """Withered papery bracts and thread-like bracteoles where the pedicels start (C. obliquus photo)."""
    rng = np.random.default_rng(seed); U, T, N, B, R = (q[0] for q in at(S, np.array([S.L - 4]))); bits = []
    for i in range(many):
        big = i < 3; L = rng.uniform(*long) if big else rng.uniform(16, 36); m = int(L / 1.1); f = np.linspace(0, 1, m); a0 = i * 2.4 + rng.normal() * .4; W0 = rng.uniform(5, 7.5) if big else rng.uniform(.9, 1.8)
        th = (rng.uniform(15, 50) + rng.uniform(70, 150) * smooth(f, .08, .8) + 40 * noise(p3(f * 3, i), seed)) * D; a = a0 + 1.2 * noise(p3(f * 2.5, i), seed + 1)
        d = np.stack([np.sin(th) * np.cos(a), np.sin(th) * np.sin(a), np.cos(th)], 1); P = U + (R * .8) * np.array([np.cos(a0), np.sin(a0), 0]) + np.cumsum(d, 0) * L / m
        n0 = np.stack([-np.cos(th) * np.cos(a), -np.cos(th) * np.sin(a), np.sin(th)], 1); tw = (rng.normal() * 160 * f) * D; TT = unit(np.gradient(P, axis=0)); n0 = n0 * np.cos(tw)[:, None] + np.cross(TT, n0) * np.sin(tw)[:, None]
        bits.append(tongue(P, n0, W0 * curve([0, .2, .55, .9, 1], [.8, 1, .8, .25, .03])(f), curve([0, .4, 1], [1 / R, .1, .45])(f), lambda s, a, u: (1.3 if big else .3) * ridged(p3(s / 8, u / 3.5), seed + i, 3) * smooth(s, 2, 10), .32, 24 if big else 8, .12, 1.4, seed + i))
    put(tag + '_bracts', *join(bits), 1)

def veil(name, S, z0, path, L, wid, flaps, seed, phi0, **kw):
    # everything about the veil is written at real fire-lily scale, then blown up by K0 with the flowers
    p0, w0 = path, wid; path = lambda q: np.where(np.asarray(q) < 14, p0(q) + 1.7, p0(np.asarray(q) / K0) * K0 ** .9 + 1.); wid = lambda q: w0(np.asarray(q) / K0) * K0; L = L * K0; z0 = z0 * K0
    flaps = [(a, b, l * K0, lv * K0, bd / K0, lm, dp * K0) for a, b, l, lv, bd, lm, dp in flaps]
    f = np.linspace(0, L * 1.25, 700); r = gaussian_filter(path(f), 12, mode='nearest'); sl = np.clip(np.gradient(r, f), -.98, .98); z = np.r_[0, np.cumsum(np.sqrt(1 - sl[1:] ** 2)) * f[1]]
    return skin(name, None, straight_axis(S, S.L - z0), lambda q: np.interp(q, f, r), lambda q: np.interp(q, f, z), L, wid, flaps, seed, phi0=phi0, collide=dodge(S, name[0]), **{**dict(step=2.9, thick=.15, wrinkle=.22, relief=.15, fibre=2.1, crump=.03, cs=3.2, bend=.3, holes=4, hole=(2., 5.5), flat=52, rips=1, billow=2.5, hold=(.05, .02),
                crease=((25, 4.6), (12, 1.5), (5, .22)), flake=(8., .24), curl=.6, iron=14), **kw})

def dodge(S, tag):
    """Keeps a veil out of the stalk AND out of the flowers that are already there."""
    from scipy.spatial import cKDTree
    wall = stalk_wall(S); fl = [(V[:len(V) // 2], normals(V, Q)[:len(V) // 2]) for k, (V, Q, c) in PARTS.items() if k.startswith(tag + '_flower') and 'stamens' not in k]
    if not fl: return wall
    P = np.concatenate([a[::3] for a, b in fl]).astype(float); N = np.concatenate([b[::3] for a, b in fl]); k = cKDTree(P)
    def f(X):
        X = wall(X); d, i = k.query(X, distance_upper_bound=9.); near = np.where(np.isfinite(d))[0]; i = i[near]; h = np.sum((X[near] - P[i]) * N[i], 1); b = h < 2.2
        dodge.hits = int((h[b] < 0).sum()); X[near[b]] += N[i[b]] * np.minimum(2.2 - h[b], 1.5)[:, None]; return X
    return f

dodge.hits = 0

def scrap(name, S, s0, L, cover, phi0, seed):
    """A rag of charred skin that snagged on a joint while the stalk shot up through it."""
    r = float(np.interp(s0, S.s, S.R)) + 1.9; rng = np.random.default_rng(seed)
    skin(name, None, straight_axis(S, s0), lambda q: r + 0 * q, lambda q: 1. * q, L, lambda q: 2 * np.pi * r * cover * np.interp(q, [0, L], [1.05, 1.5]),
         [(0, .7, L, rng.uniform(10, 16), 4.5, 172, 12), (.7, 1, L * .4, 14, 5, 130, 9)], seed, phi0=phi0, cover=cover, collide=stalk_wall(S),
         step=2.2, pleat=(6, 1.), crump=.03, cs=1.8, bend=.25, flat=26, rips=1, billow=2, hold=(.05, .02), hairs=5, jag=8, holes=1, hole=(1, 2.5), thick=.15, relief=.14, crease=((11, 1.1), (5, .4)), flake=(6., .4), curl=1.)

def build(what='all'):
    want = lambda k: what == 'all' or k in what
    A = stalk('A_stalk', (*FEET['A'], 40), (-74, -46, 1008), 11.8, 8.8, [.10, .195, .375, .505, .755], (30, -14), 11)
    B = stalk('B_stalk', (*FEET['B'], 40), (186, 52, 846), 11., 8.3, [.115, .245, .375, .615, .775], (-34, 12), 12)
    C = stalk('C_stalk', (*FEET['C'], 40), (-232, 70, 684), 10.6, 8.6, [.135, .245, .475, .66], (-26, 10), 13)
    # -- sheaths. cover = how much of the space between joints is wrapped; blade = length of the dead tip
    if want('stalks'):
        for j, (c, b, k, d) in enumerate([(.95, 26, (60, 90), .8), (.86, 88, (30, 150), .6), (.74, 104, (18, 118), .45), (.66, 40, (18, 60), .15), (.47, 30, (14, 45), .1)]): sheath(f'A_sheath{j}', A, j, c, b, k, d, 200 + j)
        for j, (c, b, k, d) in enumerate([(.97, 30, (75, 60), .85), (.80, 96, (24, 150), .6), (.77, 72, (16, 105), .4), (.70, 34, (16, 60), .12), (.55, 26, (12, 40), .1)]): sheath(f'B_sheath{j}', B, j, c, b, k, d, 220 + j)
        for j, (c, b, k, d) in enumerate([(.92, 34, (50, 120), .7), (.83, 102, (24, 135), .5), (.72, 70, (14, 90), .35), (.70, 40, (12, 34), .1)]): sheath(f'C_sheath{j}', C, j, c, b, k, d, 240 + j)
        for nm, S, j, d, L, cv, p, sd in (('A_scrap0', A, 3, 4, 96, .36, -1.9, 701), ('B_scrap0', B, 1, 5, 66, .44, -1.1, 703), ('C_scrap0', C, 0, 5, 50, .5, -2.4, 705)):
            scrap(nm, S, S.nodes[j] - d - 8, L, cv, p, sd)
    # -- flowers. Every row is a different age; numbers read off the C. contractus umbel photo
    F = lambda t0, t1, Lp, Lt, Ll, o, w=0., hook=30, size=1., seed=0, az0=0.: dict(tilt0=t0, tilt1=t1, Lp=Lp * K0, Lt=Lt * K0, Ll=Ll * K0, openness=o, wither=w, hook=hook * K0, size=size * K0, seed=seed, az0=az0)
    if want('A'):
        # (tilt at the bottom, tilt at the mouth, pedicel, tube, petal, openness, wither ...). Two tiers, as in the photo:
        # tall upright pedicels whose hooks stand high above the stalk, and shorter ones that lean out and hang lower.
        head('A', A, [F(9, 173, 84, 108, 41, .94, seed=21, az0=-1.45), F(22, 166, 54, 100, 38, .80, hook=26, seed=22), F(6, 176, 92, 113, 42, 1.0, seed=23), F(20, 168, 50, 102, 39, .68, hook=27, seed=24), F(8, 170, 86, 106, 40, .86, size=1.04, seed=25),
                      F(26, 170, 47, 98, 36, .97, .28, hook=26, seed=26), F(7, 164, 88, 103, 37, .52, hook=31, seed=27), F(21, 174, 56, 106, 40, .90, seed=28), F(5, 138, 70, 86, 28, .05, hook=38, size=.86, seed=29), F(24, 177, 58, 94, 33, .55, .95, hook=24, size=.93, seed=30)], 31, [1, 1, .62, .55, .5, .5, .55, .8, .7, .8] if FINE else None)
        bracts('A', A, 9, 33)
        # the torn veil: short burnt shards in front, longer ones behind that drop clear of the mouths and then flare outward,
        # and one tall shard still standing at the back of the head, up between the flower stalks
        w = lambda q: 2 * np.pi * np.interp(q, [0, 12, 60, 150], [10, 15, 32, 52]); up = lambda q: np.interp(q, [0, 300], [7.7, 8.4])
        skirt = lambda b: curve([0, .05, .13, .42, .68, 1], [0, 20, 163, 158, 126, b])
        stand = curve([0, .3, .7, 1], [0, 7, 16, 40])
        veil('A_veil', A, 20, up, 175, w, [(0, .10, 74, 9, 8, 150, 12), (.10, .22, 52, 10, 7, 162, 12), (.22, .47, 160, 9, 1, skirt(80), 14), (.47, .72, 146, 9, 1, stand, 40), (.72, 1, 156, 9, 1, skirt(72), 14)], 43, .42,
             flat=62, pleat=(7, 1.), hairs=14, jag=7, rips=1, guard=26., iron=9)
        veil('A_veil2', A, 47, up, 60, lambda q: 2 * np.pi * np.interp(q, [0, 60], [8.6, 15]), [(0, .3, 48, 16, 9, 140, 14), (.3, .62, 30, 20, 6, 70, 22), (.62, 1, 38, 13, 9, 155, 14)], 42, .8, pleat=(8, 1.), hairs=10, jag=5, holes=2, hole=(1, 3), crease=((13, 1.3), (6, .5)), flake=(7., .4), flat=40)
    if want('B'):
        head('B', B, [F(18, 158, 62, 98, 34, .48, hook=32, seed=51, az0=-1.7), F(26, 146, 50, 93, 32, .34, hook=34, seed=52), F(8, 126, 66, 84, 27, .10, hook=40, size=.88, seed=53), F(12, 84, 46, 76, 24, 0., hook=44, size=.80, seed=54), F(22, 162, 54, 99, 35, .62, hook=30, seed=55), F(14, 108, 44, 80, 25, .02, hook=40, size=.84, seed=56)], 61)
        bracts('B', B, 6, 63)
        hood = lambda q: np.interp(q, [0, 14, 45, 85, 115, 135, 160, 195, 260], [7.5, 10, 26, 34, 28, 10, -14, -46, -84]); w = lambda q: 2 * np.pi * np.interp(q, [0, 12, 60, 200], [9, 14, 31, 36])
        veil('B_veil', B, 16, hood, 180, w, [(0, .15, 78, 20, 8, 142, 16), (.15, .41, 180, 900, 1, 0, 24), (.41, .60, 146, 900, 1, 0, 60), (.60, .74, 92, 15, 7, 150, 14), (.74, .87, 66, 24, 6, 112, 20), (.87, 1, 84, 12, 8, 146, 12)], 71, 2.6, flat=44, pleat=(8, 2.), hairs=22, jag=9, gravity=.012)
    if want('C'):
        head('C', C, [F(9, 36, 24, 74, 24, .03, hook=50, size=.80, seed=81, az0=-1.5), F(8, 30, 28, 78, 24, 0., hook=50, size=.82, seed=82), F(7, 28, 30, 70, 22, 0., hook=50, size=.74, seed=83), F(10, 34, 22, 66, 22, 0., hook=50, size=.72, seed=84)], 91)
        sack = lambda q: np.interp(q, [0, 10, 40, 85, 118, 142, 160, 176, 250], [7.6, 10, 27, 31, 26, 15, 6, 2.6, 2.])
        veil('C_veil', C, 14, sack, 192, lambda q: 2 * np.pi * (np.interp(q, [0, 10, 40, 85, 118, 142, 160, 250], [9.4, 12.5, 29, 33, 28, 17, 9, 6])), [(0, .24, 176, 92, .9, 24, 46), (.24, .55, 192, 900, 1, 0, 108), (.55, .82, 190, 900, 1, 0, 128), (.82, 1, 160, 70, 1.3, 42, 52)], 92, 1.75, flat=38, pleat=(7, 1.), hairs=20, jag=7, billow=3, gravity=.006, crease=((20, 3.0), (9, 1.0), (4.2, .2)), iron=6, flake=(9., .4))
        veil('C_veil2', C, 36, lambda q: np.interp(q, [0, 20, 60, 90], [7.8, 9, 21, 26]), 84, lambda q: 2 * np.pi * np.interp(q, [0, 20, 60, 90], [9, 11, 24, 29]), [(0, .34, 76, 26, 6, 158, 24), (.34, .6, 50, 30, 4, 60, 30), (.6, 1, 82, 34, 5, 140, 34)], 93, .2, pleat=(8, 1.), hairs=12, jag=6, holes=3, hole=(1, 3.5), crease=((15, 1.6), (7, .6)), flake=(8., .4))
    if want('base'):
        bulbs((A, B, C))
        k = 0
        for tag, S, ph in (('A', A, -1.6), ('B', B, -.9), ('C', C, -2.2)):
            f = FEET[tag]
            coat(tag + '_coat0', S, f, 60, 128, .7, 1.0, ph + 2.6, [(0, .4, 82, 58, 5, 120, 50), (.4, .7, 60, 900, 1, 0, 40), (.7, 1, 74, 60, 7, 60, 44)], 300 + k, slack=1.10, jag=8, hairs=14)
            coat(tag + '_coat1', S, f, 46, 104, 1.8, 1.0, ph + .5, [(0, .28, 62, 48, 7, 150, 34), (.28, .62, 48, 900, 1, 0, 30), (.62, .8, 66, 44, 8, 172, 36), (.8, 1, 40, 900, 1, 0, 26)], 310 + k, slack=1.08, jag=8, hairs=16)
            coat(tag + '_coat2', S, f, 34, 86, 3.2, .86, ph - .4, [(0, .22, 62, 32, 5, 165, 24), (.22, .5, 40, 30, 9, 100, 20), (.5, .7, 64, 36, 5, 130, 22), (.7, 1, 40, 25, 8, 150, 18)], 320 + k, slack=1.07, jag=9, hairs=16)
            coat(tag + '_coat3', S, f, 26, 70, 4.8, .62, ph + (.9 if k % 2 else -1.0), [(0, .35, 50, 20, 5, 175, 14), (.35, .7, 36, 22, 6, 90, 12), (.7, 1, 48, 22, 6, 150, 12)], 330 + k, slack=1.06, jag=9, hairs=12)
            coat(tag + '_coat4', S, f, 25, 62, 6.6, .55, ph + (3.4 if k % 2 else 2.2), [(0, .3, 46, 12, 4, 168, 10), (.3, .65, 30, 16, 6, 120, 9), (.65, 1, 50, 14, 4.5, 178, 10)], 340 + k, slack=1.06, jag=10, hairs=12)
            k += 1
    if want('ground'):
        ground(); chips(420, 401); flakes(150, 403)
        a, b = grit(2600, 405), grit(230, 406, (1.0, .42), .85); PARTS['grit'] = (np.r_[a[0], b[0]].astype(np.float32), np.r_[a[1], b[1] + len(a[0])].astype(np.int32), 2)
        rng = np.random.default_rng(402); st = []
        spots = [(118, -72, 5), (-128, -58, 4), (-40, 128, 4), (150, 96, 3), (66, -176, 3), (-196, 74, 2)]
        for i, (x, y, c) in enumerate(spots):
            for j in range(c):
                a = j * 2.4 + rng.random(); r = 9 + 7.5 * np.sqrt(j) * 1.35; R = rng.uniform(3.4, 6.6); st.append(stub(x + r * np.cos(a), y + r * np.sin(a), rng.uniform(.05, .34), a + rng.normal() * .3, R, rng.lognormal(3.45, .42) * (1.25 if j < 2 else .8), 410 + i * 10 + j))
        put('stubs', *join(st), 1)
        t = [tuft(118, -72, 70, 38, 501), tuft(-128, -58, 80, 40, 502), tuft(-40, 128, 60, 36, 503), tuft(150, 96, 45, 32, 504), tuft(66, -176, 60, 30, 505, (6, 28)), tuft(-196, 74, 40, 26, 506), tuft(205, -20, 40, 24, 507, (6, 26)), tuft(-60, -190, 36, 22, 508, (5, 22)), tuft(70, 200, 30, 22, 509)]
        put('tufts', *join(t), 1)
        b = []
        for i, (x, y, az, L, W, rise, curl) in enumerate([(128, -60, -.5, 175, 6.5, 62, 210), (108, -88, -2.0, 140, 5.5, 48, 260), (-120, -70, -2.7, 190, 6.5, 66, 170), (-142, -46, 2.5, 150, 5, 55, 300), (-118, -40, -1.1, 120, 4.5, 38, 200), (-30, 134, 1.2, 180, 6, 64, 200), (-52, 118, 2.3, 130, 5, 50, 280), (158, 88, .6, 150, 6, 58, 240),
                 (72, -170, -1.4, 110, 4.6, 40, 330), (58, -182, -2.5, 135, 5.2, 52, 160), (-200, 70, 2.9, 100, 4.4, 45, 300), (208, -14, -.2, 85, 4, 42, 260), (134, -84, .1, 120, 4.8, 74, 120), (76, 205, 1.6, 95, 4.4, 50, 280)]): b.append(blade(x, y, az, L, W, rise, curl, 600 + i))
        put('blades', *join(b), 1)

if __name__ == '__main__':
    import time; t = time.time(); what = [a for a in sys.argv[1:] if a not in ('fine',) and '=' not in a] or 'all'; build(what)
    d = {}; tris = verts = 0
    for k, (V, Q, c) in PARTS.items(): d['V_' + k], d['Q_' + k], d['C_' + k] = V, Q, c; tris += len(Q) * (Q.shape[1] - 2); verts += len(V)
    np.savez(OUT + (('fine' if FINE else 'mid') + ('' if what == 'all' else '_' + '_'.join(what))) + '.npz', **d); print('points', verts, 'triangles', tris, 'seconds', round(time.time() - t), 'peak MB', __import__('resource').getrusage(0).ru_maxrss // 1024)
