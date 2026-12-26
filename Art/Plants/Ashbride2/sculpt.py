"""
ASHBRIDE, second version: half fire lily, half giant silk moth

WHAT IT IS
  One organism about 3 m tall. It eats fire and breathes out ash that hides you.

WHAT IT COPIES
  * Fire lily (Cyrtanthus): long nodding trumpets made of six petals. Here they hang as a gown.
  * Giant silk moths: Bunaea alcinoe (wing outline, veins, window), Antheraea (comb antennae),
    Attacus (ringed abdomen, rolled cocoon). Photos: Wikimedia Commons, for looking only.
  * Elephant grass sheaths, burnt black: they are the plates of the insect-like body.

THE ONE IDEA
  The charred skin a fire lily pushes up through has become wings. Asleep they are its cocoon.
  Smoke wakes it: the body telescopes up out of its own plates, the wings open, the gown flares.

THE NUMBERS THAT MOVE IT (all 0 = asleep, 1 = awake)
  body      telescoped down and straight  ->  reared up in an S
  wings     rolled into the cocoon        ->  spread and lifted
  trumpets  tight bundle, mouths shut     ->  bell-shaped gown, mouths flared
  plates    shut                          ->  lifted, showing the soft glowing skin beneath
  antennae  folded together               ->  arched above

HOW TO RUN IT
  python3 sculpt.py awake       saves /tmp/plants/Ashbride2/awake.npz
  python3 sculpt.py asleep      saves asleep.npz
  python3 sculpt.py half body=.5 wings=.4 trumpets=.3 plates=.6 antennae=.4     any pose you like
  then: python3 render.py awake hero.png view=hero

HOW TO READ IT
  Metres. z is up. The creature faces the camera, which stands on the minus-y side. x is to its left and right.
"""
import sys, os, time, numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from scipy.spatial import cKDTree
from shapes import *
import wings as W

D = np.pi / 180; OUT = '/tmp/plants/Ashbride2/'; MAPS = OUT + 'maps'
SOOT, ASH, BONE, BLOOD, WINE = np.array([.020, .017, .016]), np.array([.30, .275, .262]), np.array([.60, .52, .43]), np.array([.125, .011, .015]), np.array([.045, .007, .009])
POSE = dict(awake=dict(body=1., wings=1., trumpets=1., plates=1., antennae=1.), asleep=dict(body=0., wings=0., trumpets=0., plates=0., antennae=0.))
PARTS = {}

def mix(a, b, t): t = np.clip(t, 0, 1)[..., None]; return a * (1 - t) + np.asarray(b) * t

def put(name, V, Q, mat, col=None, glow=None, s=None, uv=None):
    """Keep one finished part. col = base colour, glow = how brightly it could shine (0..1),
    s = where it sits on the path the light travels (0 = ground, 1 = collar, 2 = trumpet mouths)."""
    n = len(V); col = np.zeros((n, 3)) + .1 if col is None else np.broadcast_to(col, (n, 3))
    PARTS[name] = dict(V=V.astype(np.float32), Q=Q.astype(np.int32), mat=mat, col=col.astype(np.float32), glow=(np.zeros(n) if glow is None else np.broadcast_to(glow, n)).astype(np.float32), s=(np.zeros(n) if s is None else np.broadcast_to(s, n)).astype(np.float32))
    if uv is not None: PARTS[name]['uv'] = uv.astype(np.float32)

class Bag:
    """Collects many small pieces that share one material."""
    def __init__(b): b.v, b.q, b.c, b.g, b.s, b.o = [], [], [], [], [], 0
    def add(b, VQ, col, glow=0., s=0.):
        V, Q = VQ; n = len(V); b.v.append(V); b.q.append(Q + b.o); b.o += n; b.c.append(np.broadcast_to(col, (n, 3))); b.g.append(np.broadcast_to(glow, n)); b.s.append(np.broadcast_to(s, n))
    def put(b, name, mat): put(name, np.concatenate(b.v), np.concatenate(b.q), mat, np.concatenate(b.c), np.concatenate(b.g), np.concatenate(b.s))

# =====================================================================  1. THE BODY LINE
def body_line(b):
    """The middle line of the body. b=0: short and straight. b=1: reared up in an S, like a caterpillar feeling the air."""
    A0 = np.array([(-.24, .05, -.02), (-.22, .06, .22), (-.18, .07, .55), (-.15, .06, .92), (-.14, .02, 1.30)])
    A1 = np.array([(-.24, .05, -.02), (-.50, .12, .40), (-.46, .22, .95), (-.10, .24, 1.52), (.04, .02, 2.12)])
    from scipy.interpolate import CubicSpline
    c = CubicSpline([0, .22, .5, .78, 1], A0 * (1 - b) + A1 * b)(np.linspace(0, 1, 600)); return resample(c, np.linspace(0, 1, 600))

class Body:
    def __init__(o, b):
        o.P = body_line(b); o.T, o.N, o.B = frames(o.P, np.array([0, -1., 0])); o.s = np.linspace(0, 1, 600); o.L = np.linalg.norm(np.diff(o.P, axis=0), axis=1).sum()
        fat = 1 + .14 * (1 - b); o.R = curve([0, .06, .22, .42, .62, .82, .94, 1], np.array([.125, .115, .135, .158, .148, .112, .098, .110]) * fat)
        o.top = o.P[-1]; o.b = b
    def at(o, s):
        f = lambda M: np.stack([np.interp(s, o.s, M[:, c]) for c in range(3)], -1); ext = np.maximum(s - 1, 0)[..., None] * o.L
        return f(o.P) + f(o.T) * ext, unit(f(o.T)), unit(f(o.N)), unit(f(o.B)), o.R(np.clip(s, 0, 1))

NSEG = 13
def body(o, plates):
    """The soft inner body, then the overlapping charred plates. N points forward (belly), so
    the plates wrap the back and sides and leave a soft ladder of skin down the front."""
    edges = np.linspace(.035, .985, NSEG + 1); edges[1:-1] += .010 * np.random.default_rng(3).normal(size=NSEG - 1)
    m, n = 760, 120; s = np.linspace(0, 1, m); C, T, N, B, R = o.at(s); ph = np.arange(n) * 2 * np.pi / n; S = s[:, None]; belly = np.exp(-(np.sin(ph / 2) / .52) ** 2)[None]
    k = np.clip(np.searchsorted(edges, s) - 1, 0, NSEG - 1); f = np.clip((s - edges[k]) / (edges[k + 1] - edges[k]), 0, 1)[:, None]
    q = p3(S * o.L / .05, np.cos(ph) * 2, np.sin(ph) * 2); pw = f * (4.2 + 1.3 * noise(p3(k[:, None] * 3.7, 0), 12)) + .55 * noise(q * [.35, .8, .8], 2) + .16 * noise(q * [1.2, 2, 2], 14); pleat = (1 - 2 * np.abs(np.cos(np.pi * pw)) ** .55) * (.55 + .6 * noise(q * [.5, 1.4, 1.4], 15)); wr = ridged(q * [1.6, 1.1, 1.1], 16, 3); r = R[:, None] * (.80 + .10 * np.sin(np.pi * f) ** .7 * (1 + .4 * belly)) + .0032 * pleat * (.4 + .6 * belly) + (.0045 * fbm(q, 3, 3) + .0022 * wr) - .010 * np.exp(-(np.sin(ph / 2) / .05) ** 2) * np.sin(np.pi * f)
    V = C[:, None] + r[..., None] * (np.cos(ph)[None, :, None] * N[:, None] + np.sin(ph)[None, :, None] * B[:, None]); seam = np.exp(-(f / .16) ** 2) + np.exp(-((1 - f) / .16) ** 2)
    col = mix(np.zeros((m, n, 3)) + WINE * 1.6, BLOOD * 1.6, .5 + .5 * pleat * belly); col = mix(col, WINE * .7, smooth(wr, .1, .7) * .7); col = mix(col, ASH * .7, belly * (1 - np.clip(seam, 0, 1)) * smooth(fbm(q * 1.3, 5, 4), -.05, .4) * .8); col = mix(col, SOOT, smooth(fbm(q * .7, 6, 4), .0, .5) * .8)
    g = np.clip(seam, 0, 1) ** 2 * (.45 + .30 * belly) * (.75 + .5 * noise(q * [.6, 1.6, 1.6], 17)) + .05 * belly * smooth(-pleat, .5, 1)
    # breathing holes: a slit each side of every segment, like the red spiracles of the Bunaea caterpillar
    for j in range(NSEG):
        for sd in (-1, 1):
            c0 = .5 * (edges[j] + edges[j + 1]); da = (np.angle(np.exp(1j * (ph - sd * 25 * D))))[None] * R[:, None]; ds = (S - c0) * o.L; e = np.hypot(da / .013, ds / .022) * (1 + .16 * noise(q * 2, 18)); hole = 1 - smooth(e, .55, .95); rim = np.exp(-((e - 1.25) / .22) ** 2)
            V += ((.007 * rim - .012 * hole)[..., None]) * (np.cos(ph)[None, :, None] * N[:, None] + np.sin(ph)[None, :, None] * B[:, None]); col = mix(col, BONE * .8, rim * .9); col = mix(col, BLOOD, hole); g = np.maximum(g * (1 - rim), hole * 1.0)
    Q = grid_quads(m, n, True); vv = V.reshape(-1, 3); Q = Q if np.sum(normals(vv, Q).reshape(m, n, 3) * (V - C[:, None])) > 0 else Q[:, ::-1]; e0, e1 = m * n, m * n + 1
    vv = np.r_[vv, [C[0], C[-1]]]; j = np.arange(n); j2 = (j + 1) % n; last = (m - 1) * n
    # close the two ends with fans (a tile with one corner used twice would be degenerate, so pair them up)
    k2 = np.arange(0, n, 2); fan = lambda a, c, fl: np.stack([a + k2, a + (k2 + 1) % n, a + (k2 + 2) % n, np.full(len(k2), c)], 1)[:, ::(-1 if fl else 1)]
    a, b = fan(0, e0, 0), fan(last, e1, 1); fl = np.sum(np.cross(vv[a[0, 1]] - vv[a[0, 0]], vv[e0] - vv[a[0, 0]]) * T[0]) > 0; a, b = (a[:, ::-1], b[:, ::-1]) if fl else (a, b); Q = np.concatenate([Q, a, b])
    put('body_skin', vv, Q, 'skin', np.r_[col.reshape(-1, 3), [WINE, WINE]], np.r_[g.ravel(), 0, 0], np.r_[np.repeat(s, n), 0, 1])
    # ---- plates
    pb = Bag(); fr = []; rng = np.random.default_rng(8); mm, nn = 72, 124; Lp = .285
    for j in range(NSEG):
        half = rng.uniform(138, 152) * D; ln = Lp * rng.uniform(.92, 1.10) * curve([0, 5, 12], [.95, 1.08, .72])(j); f = np.linspace(0, 1, mm)[:, None]; a = np.linspace(-1, 1, nn)[None]; tw = rng.normal() * 5 * D
        rag = 1 - .10 * np.abs(a) ** 2.2 + .045 * noise(p3(a * 3.2, j * 3.), 4) + .028 * noise(p3(a * 13, j * 3.), 5) + .016 * noise(p3(a * 45, j * 3.), 6) - .16 * np.exp(-((a - rng.uniform(-.7, .7)) / .018) ** 2) - .11 * np.exp(-((a - rng.uniform(-.7, .7)) / .03) ** 2)      # burnt, split upper edge
        sp = edges[j] + f * rag * ln / o.L; ang = np.pi + a * half * (1.0 - .16 * f ** 2) + tw
        C, T, N, B, R = o.at(sp); lift = plates * (.050 + .012 * rng.normal()) * f ** 2.1 + .010 * f ** 1.2 + .010 * (1 - plates) * f + .0035 * j * (1 - plates) * f * 0; q = p3(ang * R / .035, f * ln / .035, j * 5.)
        keel = .013 * np.exp(-(a / .045) ** 2) * (.3 + .7 * f); horn = .030 * np.exp(-((np.abs(a) - .80) / .075) ** 2) * smooth(f, .35, .95) ** 2; ribs = np.abs(np.sin(a * half * 21 + .7 * noise(q * .3, 7))) ** 3
        r = R * (.90 + .045 * f) + .006 + lift + keel + horn + .0018 * ribs * (1 - .3 * f) + .006 * fbm(q * .5, 8, 3) - .008 * np.exp(-((f - .05) / .04) ** 2)
        # charcoal checking: burnt plant tissue splits into little blocks
        _, _, ed = facets((ang * R / .021).ravel(), (f * ln / .030 * np.ones_like(a)).ravel(), 1., 70 + j, 1.5); ck = smooth(ed.reshape(mm, nn), .012, .085); where = smooth(f + .35 * noise(q * .35, 9), .30, .85); r = r - .0042 * (1 - ck) * where
        d = np.cos(ang)[..., None] * N + np.sin(ang)[..., None] * B; V = C + r[..., None] * d; Qg = grid_quads(mm, nn); Vv = V.reshape(-1, 3); Nn = normals(Vv, Qg)
        if np.sum(Nn * d.reshape(-1, 3)) < 0: Qg = Qg[:, ::-1]; Nn = -Nn
        rim = np.minimum((1 - f) * ln, (1 - np.abs(a)) * half * R); th = (.0022 + .0060 * smooth(rim, 0, .035)).reshape(-1, 1); dust = smooth(fbm(q * .9, 10, 4, .6) + .25 * (T[..., 2] < .6), -.05, .45) * (1 - .6 * where)
        c = np.zeros((mm, nn, 3)) + SOOT * 1.2; c = mix(c, WINE * 1.5, (1 - where) * (.55 + .4 * ribs)); c = mix(c, ASH * .85, dust * .62); c = mix(c, SOOT * .5, (1 - ck) * where); c = mix(c, ASH * 1.5, np.exp(-(rim / .006) ** 2) * smooth(noise(q * 1.5, 11), -.3, .3)); c = mix(c, BONE * .7, np.exp(-(a / .03) ** 2) * .35 * (1 - where))
        vv, qq = shell(Qg, Vv, Vv - Nn * th); n0 = len(Vv); inn = mix(np.zeros((n0, 3)) + BLOOD * .9, WINE, (f * np.ones_like(a)).ravel()); pb.add((vv, qq), np.r_[c.reshape(-1, 3), inn], np.r_[np.zeros(n0), .10 * np.ones(n0)], np.r_[sp.ravel(), sp.ravel()])
        k = rng.integers(6, nn - 6, 260); i = rng.integers(int(mm * .80), mm - 2, 260); id_ = i * nn + k; fr.append(np.c_[Vv[id_], Nn[id_], T.reshape(mm, -1, 3)[i, 0] if T.ndim == 3 else T[i]])      # roots for the fringe of hair at each plate edge
    pb.put('body_plates', 'char'); return np.concatenate(fr)

# =====================================================================  2. ROOT-CLAWS
def claws(o):
    """Seven roots jointed like insect legs. Built as one solid with the foot of the body, so
    the legs grow out of it. Each ends in a horn hook that digs in."""
    rng = np.random.default_rng(12); base = o.P[0] * [1, 1, 0] + [0, 0, .10]; h = .0085; lo = base + [-1.02, -1.0, -.36]; hi = base + [1.02, 1.0, .42]
    ax = [np.arange(lo[c], hi[c], h, dtype=np.float32) for c in range(3)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); d = np.full(G.shape[:3], 9, np.float32); legs = []
    def cone(a, b, ra, rb, box):
        g = G[box]; ab = (b - a).astype(np.float32); t = np.clip(((g - a.astype(np.float32)) @ ab) / (ab @ ab), 0, 1); return np.linalg.norm(g - a.astype(np.float32) - t[..., None] * ab, axis=-1) - (ra + (rb - ra) * t)
    def blend(e, box, k): x = d[box]; d[box] = np.minimum(x, e) - np.maximum(k - np.abs(x - e), 0) ** 2 / (4 * k)
    whole = np.s_[:, :, :]; blend(cone(base + [0, 0, -.10], base + [0, 0, .12], .150, .118, whole), whole, .02)
    for i in range(7):
        a = i * 2 * np.pi / 7 + .25 + rng.normal() * .13; L = rng.uniform(.58, .82) * (.80 + .20 * o.b); hk = rng.uniform(.20, .33) * (.72 + .28 * o.b); u = np.array([np.cos(a), np.sin(a), 0]); sd = np.array([-u[1], u[0], 0]) * rng.normal() * .10
        p = np.array([base + u * .05 + [0, 0, .01], base + u * L * .30 + sd * .3 + [0, 0, hk * .72], base + u * L * .52 + sd + [0, 0, hk], base + u * L * .80 + sd * .8 + [0, 0, .035], base + u * L * .93 + sd * .6 + [0, 0, -.055], base + u * L * 1.02 + sd * .5 + [0, 0, -.075], base + u * L * 1.075 + sd * .45 + [0, 0, -.128], base + u * L * 1.06 + sd * .4 + [0, 0, -.185]])
        r = np.array([.074, .050, .046, .034, .036, .027, .016, .004]) * rng.uniform(.92, 1.1); f = lambda q: tuple(slice(max(int((q.min(0)[c] - .12 - lo[c]) / h), 0), int((q.max(0)[c] + .12 - lo[c]) / h)) for c in range(3)); box = f(p)
        e = np.full(G[box].shape[:3], 9, np.float32)
        for j in range(7): x = cone(p[j], p[j + 1], r[j], r[j + 1], box); e = np.minimum(e, x) - np.maximum(.014 - np.abs(e - x), 0) ** 2 / .056
        for j in (2, 4): x = np.linalg.norm(G[box] - p[j].astype(np.float32), axis=-1) - r[j] * 1.22; e = np.minimum(e, x) - np.maximum(.02 - np.abs(e - x), 0) ** 2 / .08       # knuckles
        blend(e, box, .055); legs.append((p, r))
        for _ in range(3):                                                                      # side rootlets with their own small hooks
            j = rng.integers(1, 4); t = rng.random(); q0 = p[j] * (1 - t) + p[j + 1] * t; b = a + rng.choice([-1, 1]) * rng.uniform(.6, 1.3); l = rng.uniform(.12, .24); v = np.array([np.cos(b), np.sin(b), 0]); q = np.array([q0, q0 + v * l * .5 + [0, 0, .02], q0 * [1, 1, 0] + v * l * .9 + [0, 0, .06], q0 * [1, 1, 0] + v * l + [0, 0, -.07]]); bx = f(q)
            e = np.full(G[bx].shape[:3], 9, np.float32)
            for j in range(3): x = cone(q[j], q[j + 1], [.019, .015, .012][j], [.015, .012, .004][j], bx); e = np.minimum(e, x) - np.maximum(.01 - np.abs(e - x), 0) ** 2 / .04
            blend(e, bx, .022)
    V, F, _, _ = marching_cubes(d, 0, spacing=(h,) * 3); V = V + lo; Nn = np.zeros_like(V); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]])
    for c in range(3): Nn[:, c] = sum(np.bincount(F[:, k], fn[:, c], len(V)) for k in range(3))
    Nn = unit(Nn); along = np.full(len(V), 0.); best = np.full(len(V), 9.); tilt = np.zeros((len(V), 3))
    for p, r in legs:
        c = np.concatenate([np.linspace(p[j], p[j + 1], 24, endpoint=False) for j in range(7)]); dd, i = cKDTree(c).query(V); w = dd < best; best[w] = dd[w]; along[w] = (i[w] / 24.); tg = np.gradient(c, axis=0); tilt[w] = unit(tg)[i[w]]
    x = np.sum(np.cross(Nn, tilt) * [.3, .5, .8], 1); q = p3(V[:, 0] / .05, V[:, 1] / .05, V[:, 2] / .05); horn = smooth(along, 4.3, 5.2)
    s1 = np.arctan2(np.sum(Nn * np.cross(tilt, [0, 0, 1.]), 1), Nn[:, 2]); fib = np.cos(s1 * 9 + 3 * noise(q * .35, 21)); ring = np.exp(-(((along * 7) % 1 - .5) / .13) ** 2)
    V = V + Nn * ((1 - horn) * (.0032 * fib + .0060 * fbm(q, 22, 4, .6) - .0035 * ring * (along > .6) - .004 * ridged(q * [.8, .8, 2.4], 23, 3) ** 4) + .0008 * fib * horn)[:, None]
    c = np.zeros((len(V), 3)) + SOOT * 1.25; c = mix(c, WINE * 1.6, smooth(fbm(q * .6, 24, 3), -.1, .5) * .7); c = mix(c, ASH * .8, smooth(Nn[:, 2], .2, .9) * smooth(fbm(q * 1.4, 25, 4), -.15, .35) * .7); c = mix(c, BONE * .55, smooth(along, 4.4, 5.0) * .85); c = mix(c, SOOT * .6, smooth(along, 5.4, 6.6)); c = mix(c, SOOT * .6, ring * (along > .6) * (1 - horn) * .6)
    put('claws', V, F, 'char', c, .10 * ring * smooth(noise(q * .6, 26), .1, .5) * (along > .6) * (along < 4.5) * (Nn[:, 2] < 0), np.zeros(len(V)) - .1)

# =====================================================================  3. ONE TRUMPET OF THE GOWN
def trumpet(P, u, Ll, openness, seed, q=1., Ne0=None):
    """One lily trumpet along the line P: a ringed breathing tube that opens into six petals.
    Reworked from the first version's flower. u = size of one 'flower millimetre' in metres."""
    rng = np.random.default_rng(seed + 100); P = P / u; Lt = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); K = 6; nc = int(13 * q); n = K * nc; m0 = int(Lt / 2.3 * q); rows = np.linspace(0, 1, m0) ** .92; C = resample(P, rows); sr = rows * Lt; T, N, B = frames(C, np.array([.3, -1., .2]) if Ne0 is None else Ne0)
    o2 = smooth(openness, 0, .5); size = 1.; Rth = 7.6 + 4.2 * o2
    rad = curve([0, Lt * .06, Lt * .18, Lt * .45, Lt * .72, Lt * .90, Lt], [4.0, 3.3, 3.6, 5.2, 7.4, 9.0, Rth]); phi = np.arange(n) / nc * 60 * D - 30 * D; a = (np.arange(n) % nc) / nc * 2 - 1; k = np.arange(n) // nc; S = sr[:, None]; r = rad(sr)[:, None] * np.ones(n)
    rib = np.exp(-(a / .20) ** 2) - .55 * np.exp(-((1 - np.abs(a)) / .16) ** 2); r += .55 * rib * (1 + .5 * noise(p3(S / 26, phi * 3), seed + 6)); r *= 1 + .07 * noise(p3(S / 24, np.cos(phi) * .8, np.sin(phi) * .8), seed + 1) + .05 * np.cos(2 * phi + S / 40 + seed)
    hoop = np.cos(2 * np.pi * (S / 4.6 + .10 * noise(p3(S / 9, np.cos(phi), np.sin(phi)), seed + 2))); r += .20 * hoop * (1 - .6 * smooth(S, Lt * .55, Lt))            # hoops, like the breathing tubes of an insect
    X = C[:, None] + r[..., None] * (np.cos(phi)[None, :, None] * N[:, None] + np.sin(phi)[None, :, None] * B[:, None])
    nl = int(Ll / 1.7 * q); t = np.linspace(0, 1, nl + 1)[1:]; e = m0 - 1; Te, Ne, Be, Ce = T[e], N[e], B[e], C[e]; grav = np.arctan2(-Be[2], -Ne[2]); aa = np.linspace(-1, 1, nc + 1); LX = []; TL = []
    for i in range(K):
        L = Ll * (1 + .16 * rng.normal()) * (1.06 if i % 2 == 0 else .94); L = max(L, Ll * .6); dl = L / nl; pk = i * 60 * D; spread = openness * (1 + .20 * rng.normal()) + .12 * np.cos(pk - grav) * openness; sweep, twist, roll = rng.normal() * 5 * o2, rng.normal() * 22 * o2, rng.uniform(-.2, 1) * o2
        rb = Rth * curve([0, .3, .6, .85, 1], [1, 1.10, .92, .50, .10])(t); psib = np.arcsin(np.clip(np.gradient(rb, dl), -.95, .95)); psio = curve([0, .18, .45, .75, 1], [8, 26, 48, 70, 104 + 40 * rng.random()])(t) * D; psi = (1 - spread) * psib + spread * psio
        rr = np.maximum(r[e, i * nc + nc // 2] + np.cumsum(np.sin(psi)) * dl, .4); zz = np.cumsum(np.cos(psi)) * dl; wide = 1 + .10 * rng.normal(); Wo = curve([0, .16, .42, .68, .88, 1], [Rth * np.pi / 6, 7.6 * wide, 9.6 * wide, 7.4 * wide, 3.4 * wide, .5])(t); Wd = (1 - o2) * rr * np.pi / 6 * (1 + .10 * smooth(t, .05, .3)) + o2 * Wo
        kap = (1 - o2) / np.maximum(rr, .6) + o2 * curve([0, .25, .6, 1], [1 / Rth, .050, .02, -.02 - .05 * roll])(t); kap = np.where(np.abs(kap) < 1e-4, 1e-4, kap); tt = t[:, None]
        Wa = Wd[:, None] * (1 + o2 * smooth(tt, .25, .8) * np.abs(aa) ** 6 * (.22 * noise(p3(tt * L / 2.6, np.sign(aa) * 3, i), seed + 30) + .16 * noise(p3(tt * L / 1.1, np.sign(aa) * 3, i), seed + 31)))         # singed, bitten margin
        ang = aa * Wa * kap[:, None]; kk = kap[:, None]; x, sag = np.sin(ang) / kk, (1 - np.cos(ang)) / kk; tw = twist * tt ** 1.5 * D; x, sag = x * np.cos(tw) - sag * np.sin(tw), x * np.sin(tw) + sag * np.cos(tw)
        edge = np.abs(aa) ** 2.4 * smooth(tt, .05, .5); lift = edge * (2.4 * noise(p3(tt * L / 13, aa * .8, i * 3.1), seed + 11) + .5 * noise(p3(tt * L / 5, aa, i * 3.1), seed + 12)) * (.15 + .85 * o2) + (.3 + 1.0 * o2) * noise(p3(tt * 2.2, aa * 1.1, i * 2.3), seed + 13) * smooth(tt, .1, .6) - .66 * (1 - o2) * edge ** .5 + (.5 if i % 2 == 0 else -.5) * (.6 + .4 * o2) * smooth(tt, .02, .3) - .5 * o2 * np.exp(-(aa / .13) ** 2) * (1 - tt * .5)
        Rk = np.cos(pk) * Ne + np.sin(pk) * Be; Pk = -np.sin(pk) * Ne + np.cos(pk) * Be; nrm = np.cos(psi)[:, None] * Rk - np.sin(psi)[:, None] * Te; ctr = Ce + rr[:, None] * Rk + zz[:, None] * Te + (sweep * t ** 2)[:, None] * Pk
        Y = ctr[:, None] + x[..., None] * Pk + (lift - sag)[..., None] * nrm[:, None]; c = np.r_[X[e, i * nc:(i + 1) * nc], X[e, ((i + 1) * nc) % n][None]]; ideal = Y[0] - dl * (np.cos(psi[0]) * Te + np.sin(psi[0]) * Rk); Y += (1 - smooth(t, 0, .30))[:, None, None] * (c - ideal); LX.append(Y); TL.append(np.ones(nl)[:, None] * (.80 - .5 * np.abs(aa) ** 1.6) * (1 - .35 * tt))
    V = [X.reshape(-1, 3)]; Q = [grid_quads(m0, n, True)]; off = m0 * n; A = [np.tile(a, (m0, 1)).ravel()]; TT = [np.repeat(sr / Lt, n)]; KK = [np.tile(k, (m0, 1)).ravel()]; TH = [np.minimum(.95, .5 * r).ravel()]
    for i in range(K):
        idx = np.r_[np.arange(i * nc, (i + 1) * nc), ((i + 1) * nc) % n] + (m0 - 1) * n; Gd = np.concatenate([idx[None], off + np.arange(nl * (nc + 1)).reshape(nl, nc + 1)]); Q.append(np.stack([Gd[:-1, :-1], Gd[:-1, 1:], Gd[1:, 1:], Gd[1:, :-1]], -1).reshape(-1, 4)); V.append(LX[i].reshape(-1, 3)); off += nl * (nc + 1)
        A.append(np.tile(aa, (nl, 1)).ravel()); TT.append(np.repeat(1 + t, nc + 1)); KK.append(np.full(nl * (nc + 1), i)); TH.append(TL[i].ravel())
    V, Q, A, TT, KK, TH = map(np.concatenate, (V, Q, A, TT, KK, TH)); Nn = normals(V, Q); mid = V[:m0 * n].reshape(m0, n, 3) - C[:, None]
    if np.sum(Nn[:m0 * n].reshape(m0, n, 3) * mid) < 0: Q = Q[:, ::-1]; Nn = -Nn
    wob = A * 5.5 + .35 * noise(p3(TT * 9, A * 2, KK * 2.7), seed + 15); vein = np.cos(2 * np.pi * wob); vein = np.where(vein > 0, np.abs(vein) ** 2.2, .25 * vein); outer = V + Nn * (.12 * vein + .05 * fbm(V / 1.1, seed + 17, 2) + .12 * noise(V / 5, seed + 18))[:, None]; inner = V - Nn * TH[:, None]
    # colour: ash-dusted where it leaves the fur, dried blood down the tube, black singed lips
    n2 = fbm(V / 9, seed + 40, 4); n3 = noise(p3(TT * 3, A * 7, KK * 3.), seed + 41); co = mix(np.zeros((len(V), 3)) + BLOOD * .95, WINE * .8, .55 + .7 * n2); co = mix(co, BLOOD * 1.6, .45 * smooth(vein, .2, 1) * smooth(TT, .2, .9)); co = mix(co, ASH * .95, smooth(.52 - TT + .42 * n2 + .14 * n3, 0, .40) * .85); co = mix(co, ASH * .9, smooth(n2 * .6 + .8 * n3 + .25 * fbm(V / 2.2, seed + 43, 3), .05, .5) * .50 * (.45 + .55 * smooth(-vein, -.3, .2)))
    lip = smooth(TT + .16 * np.abs(A) ** 3 + .10 * n2 + .05 * n3, 1.42, 1.86); co = mix(co, SOOT, lip); co = mix(co, ASH * 1.4, smooth(np.maximum(np.abs(A) ** 8, smooth(TT, 1.96, 2)), .75, 1) * (TT > 1.25) * smooth(noise(V / 2.5, seed + 42), -.1, .4) * .8)
    ci = mix(np.zeros((len(V), 3)) + BLOOD * 1.9, np.array([.30, .05, .07]), .5 + .5 * n2); ci = mix(ci, WINE, .5 * smooth(-vein, 0, .3)); ci = mix(ci, SOOT, lip * .9)
    deep = smooth(1.30 - TT, 0, .55) * smooth(TT, .50, .90) * (.8 + .2 * hoop_at(TT, Lt)); go = .030 * smooth(TT, .35, .85) * smooth(1.30 - TT, 0, .5) * (1 - .7 * smooth(vein, .2, 1)) * (1 + .5 * n2)        # light shows through the tube wall a little
    vv, qq = shell(Q, outer, inner); return vv * u, qq, np.r_[co, ci], np.r_[go, deep], np.r_[1 + TT / 2, 1 + TT / 2], (Ce * u, Te, Ne, Be, Rth * u)

def hoop_at(TT, Lt): return np.cos(2 * np.pi * TT * Lt / 4.6)

def gown(o, w, seed=5):
    """Seventeen trumpets of different lengths, hung in two tiers round the collar."""
    rng = np.random.default_rng(seed); K = o.top; b = Bag(); st = Bag(); mouths = []; ends = []
    for i in range(17):
        long = i % 2 == 0; ps = (i + .5) / 17 * 2 * np.pi + rng.normal() * .07; front = -np.cos(ps)             # ps = 180 deg is the front (minus y)
        back = smooth(-front, .2, .95); L = (rng.uniform(.92, 1.20) if long else rng.uniform(.56, .86)) * (1 - .30 * back); u = (.0061 if long else .0055) * rng.uniform(.92, 1.1); d = np.array([np.sin(ps), np.cos(ps), 0])
        m = 60; f = np.linspace(0, 1, m); splay = (rng.uniform(17, 25) if long else rng.uniform(31, 42)) * (1 - .35 * back)
        th1 = curve([0, .10, .24, .6, 1], [62, 66, splay + 13, splay, splay * (.45 if long else .75)])(f); th0 = curve([0, .10, .22, .6, 1], [70, 58, 9, -1.5 if long else 1.5, 1.])(f); th = (th0 * (1 - w) + th1 * w + 5 * w * noise(p3(f * 2, i), seed)) * D
        ps2 = ps + w * .30 * noise(p3(f * 1.6, i * 2.), seed + 1); dr = np.stack([np.sin(th) * np.sin(ps2), np.sin(th) * np.cos(ps2), -np.cos(th)], 1); L = L * (1 - .16 * (1 - w)); u = u * (1 - .22 * (1 - w))
        r0 = .085 * w + .078 * (1 - w); P = K + d * r0 + [0, 0, .02 if long else -.05] + np.r_[np.zeros((1, 3)), np.cumsum((dr[1:] + dr[:-1]) / 2, 0)] * L / (m - 1); op = np.clip(w * rng.uniform(.80, 1.08) - .02, 0, 1.05); V, Q, c, g, s, (Ce, Te, Ne, Be, Rm) = trumpet(P, u, 50 * rng.uniform(.9, 1.18), op, 40 + i, 1.25 if i in (7, 8, 9) else 1.); b.add((V, Q), c, g, s); mouths.append(np.r_[Ce, Te, Rm]); ends.append(P)
        if w > .3:                                                            # six stamens and a style in every open mouth
            for j in range(7):
                a = j * np.pi / 3 + .1 * rng.normal(); l = rng.uniform(.05, .11) if j < 6 else .19; rr = Rm * (.72 if j < 6 else .05); z = np.linspace(0, 1, 16)[:, None]; e = np.cos(a) * Ne + np.sin(a) * Be; F = Ce - Te * .10 + e * rr * (.95 - .25 * z) + Te * (.10 + l) * z + np.array([0, 0, -1.]) * .02 * z ** 2 + e * .012 * np.sin(z * 3)
                st.add(strand(F, np.linspace(.0030, .0015, 16), 6, up=Ne), BONE * [.9, .55, .55], .10, 1.9)
                if j < 6: q0 = np.linspace(-1, 1, 12); dd = unit(rng.normal(size=3) + Te); st.add(strand(F[-1] + dd * (q0 * .016)[:, None], .0050 * np.sqrt(np.clip(1 - np.abs(q0) ** 3, .01, 1)), 8, up=e, groove=.4), ASH * 1.1)
    b.put('gown', 'flesh'); st.b = 0
    if st.v: st.put('gown_stamens', 'plain')
    global MOUTHS; MOUTHS = np.array(mouths); return np.array(mouths), np.array(ends)

# =====================================================================  4. COLLAR AND ANTENNAE
def collar(o):
    """The furry shoulder that everything grows from: moth thorax outside, lily bulb-plate inside."""
    K = o.top; m, n = 40, 72; th = np.linspace(.02, np.pi - .02, m)[:, None]; ph = np.arange(n)[None] * 2 * np.pi / n; q = p3(np.sin(th) * np.cos(ph) * 2, np.sin(th) * np.sin(ph) * 2, np.cos(th) * 2)
    r = .150 * (1 + .10 * np.cos(2 * ph) * np.sin(th) + .10 * noise(q, 50) + .05 * noise(q * 3, 51)); V = K + [0, .02, .045] + np.stack([r * np.sin(th) * np.sin(ph) * 1.10, r * np.sin(th) * np.cos(ph), r * np.cos(th) * 1.10], -1); vv = np.r_[V.reshape(-1, 3), [V[0].mean(0), V[-1].mean(0)]]
    k2 = np.arange(0, n, 2); Q = grid_quads(m, n, True); la = (m - 1) * n; a = np.stack([(k2 + 2) % n, (k2 + 1) % n, k2, np.full(len(k2), m * n)], 1); b = np.stack([la + k2, la + (k2 + 1) % n, la + (k2 + 2) % n, np.full(len(k2), m * n + 1)], 1); Q = np.concatenate([Q, a, b]); N = normals(vv, Q)
    if np.sum(N * (vv - K)) < 0: Q = Q[:, ::-1]; N = -N
    put('collar', vv, Q, 'plain', WINE); return vv[:m * n], N[:m * n]

def antennae(o, w):
    """Two giant stamens that are also moth feelers. Antheraea photo: about 32 pairs of teeth, longest
    in the middle, all combing toward the tip. The tip still carries a lily's pollen sac."""
    b = Bag(); K = o.top + [0, .0, .13]
    for sd in (-1, 1):
        L = 1.42 * (1.05 if sd > 0 else .97) * (.72 + .28 * w); m = 90; f = np.linspace(0, 1, m); th1 = curve([0, .25, .55, .8, 1], [14, 11, 30, 66, 104])(f); th0 = curve([0, .15, .5, 1], [6, 2, -2, -1])(f); th = (th0 * (1 - w) + th1 * w) * D; az = (74 + 12 * noise(p3(f * 2, sd), 60)) * D      # az: mostly sideways, a little forward
        d = np.stack([sd * np.sin(th) * np.sin(az), -np.sin(th) * np.cos(az), np.cos(th)], 1); P = K + [sd * .035, -.03, 0] + np.r_[np.zeros((1, 3)), np.cumsum((d[1:] + d[:-1]) / 2, 0)] * L / (m - 1); T, N, B = frames(P, np.array([0, -1., 0])); rad = curve([0, .1, .8, 1], [.017, .0125, .006, .003])(f)
        c = mix(np.zeros((m, 3)) + BLOOD * 1.2, BONE * .75, smooth(f, .05, .3)); b.add(strand(P, rad, 10, lump=.10, seed=61), np.repeat(c, 10, 0), .06, 1 + .4 * np.repeat(f, 10))
        for i in range(38):
            for pr in (0, 1):                                                 # two teeth on each side of every joint = four combs, as in male silk moths
                for s2 in (-1, 1):
                    x = .13 + .85 * (i + .5 * pr) / 38; j = x * (m - 1); C = np.array([np.interp(j, np.arange(m), P[:, c]) for c in range(3)]); k = int(j); l = .185 * np.sin(np.pi * np.clip((x - .10) / .90, 0, 1) ** .72) ** .8 + .012; l *= 1 + .07 * noise(p3(i * .7, s2, pr), 62); op = (w * .93 + .07) * (72 - 34 * x) * D
                    e = s2 * B[k] * np.cos(.35 * (1 if pr else -1)) + N[k] * np.sin(.35 * (1 if pr else -1)); z = np.linspace(0, 1, 9); an = op * (1 - .45 * z ** 1.4); st = np.cumsum(np.r_[0, np.diff(z)][:, None] * (np.sin(an)[:, None] * e + np.cos(an)[:, None] * T[k]), 0) * l; F = C + st + np.array([0, 0, -1.]) * (.10 * l * z ** 2)[:, None] * w
                    b.add(strand(F, np.linspace(.0042, .0016, 9), 5 if False else 6, up=T[k] + [.01, .02, .03]), mix(np.zeros((54, 3)) + BONE * .72, SOOT * 1.6, np.repeat(z, 6) * .8))
        z = np.linspace(-1, 1, 20); b.add(strand(P[-1] + T[-1] * (z * .040)[:, None], .0115 * np.sqrt(np.clip(1 - np.abs(z) ** 3, .01, 1)), 14, ell=.7, up=N[-1], lump=.2, groove=.45), BLOOD * 2.2, .55, 1.4)
    b.put('antennae', 'plain')

# =====================================================================  5. FUR
def fur(o, w, roots, ends):
    """Silk-moth fur: long, soft, in clumps, combed down and out. Kept as single hairs
    (5 points each); in the game these become a few flat cards."""
    rng = np.random.default_rng(70); H, Cc, Rr = [], [], []
    def grow(P, N, comb, L, tint, stiff=.9, clump=.35, r=.0011):
        n = len(P); L = np.broadcast_to(L, n) * (.45 + .55 * w['body']) * rng.uniform(.65, 1.2, n); d = unit(N * stiff + comb + .45 * clump * np.stack([noise(P / .022, 71 + i) for i in range(3)], 1) * 2 + .10 * rng.normal(size=(n, 3))); z = np.linspace(0, 1, 6)[None, :, None]
        X = P[:, None] + d[:, None] * L[:, None, None] * z + (comb * .55 + np.array([0, 0, -.30]))[:, None] * L[:, None, None] * z ** 2.2; H.append(X); Cc.append(tint); Rr.append(np.full(n, r))
    P, N = roots; K = o.top; n = 36000; i = rng.integers(0, len(P), n); p = P[i] + rng.normal(size=(n, 3)) * .004; nn = N[i]; up = nn[:, 2]; side = np.abs(nn[:, 0]); az = np.arctan2(nn[:, 0], nn[:, 1])
    lay = smooth(up, -.55, .75); comb = np.c_[nn[:, 0] * (.5 + .5 * lay), nn[:, 1] * (.35 + .4 * lay), -.40 * (1 - lay) + .10 * lay]                    # laid flat on top, standing out like a ruff below
    tuft = noise(np.c_[az * 3.2, up * 2.6, 0 * az], 73); band = up + .13 * np.sin(az * 7) + .20 * tuft + .10 * rng.normal(size=n)
    tint = mix(np.zeros((n, 3)) + ASH * .75, SOOT * 2.2, smooth(band, .45, .95) * .85); tint = mix(tint, BONE * .95, np.exp(-((band - .18) / .20) ** 2) * .85); tint = mix(tint, BLOOD * 1.25, smooth(-band, .10, .45) * .95); tint = mix(tint, SOOT * 2, smooth(tuft, .30, .65) * .55); tint = mix(tint, ASH * 1.3, (rng.random(n) < .10) * .8)
    grow(p, nn, comb, .055 + .075 * smooth(.35 - np.abs(up - .02), 0, .35) + .055 * side ** 2 + .045 * smooth(tuft, .05, .5), tint, 1.0, .95)
    # fur running out along the wing roots, crimson as on the Cameroon moth
    for kind, sd, mf, trim in WINGS:
        n = 5200; x = rng.beta(1.0, 3.0, n) * (.52 if kind == 'fore' else .40); y = rng.uniform(-1, 1, n) * (.07 + .42 * x) + .05; q, no, tx = W.place(kind, sd, w['wings'], mf, x, y, trim); q = q + K; tone = mix(np.zeros((n, 3)) + BLOOD * 1.5, BONE * .8, smooth(x + .08 * rng.normal(size=n), .20, .50)); keep = rng.random(n) < 1 - x / .55
        grow(q[keep], no[keep] * .35, tx[keep] * 1.0, .055 + .06 * (1 - x[keep] / .55), tone[keep], .35, .5)
    # ruff down the top of each trumpet, and a fringe at the edge of every plate
    for e in ends: n = 420; j = rng.integers(0, 14, n); a = unit(rng.normal(size=(n, 3))); T = unit(np.gradient(e, axis=0))[j]; a = unit(a - T * np.sum(a * T, 1, keepdims=True)); grow(e[j] + a * .017, a * .5, T * .9, .06, mix(np.zeros((n, 3)) + BONE * .8, ASH, rng.random(n)), .5)
    f = FRINGE; grow(f[:, :3], f[:, 3:6] * .5, f[:, 6:9] * .9 + [0, 0, -.1], .040 * np.ones(len(f)), mix(np.zeros((len(f), 3)) + ASH * .8, BLOOD, rng.random(len(f)) * .8), .4, .6, .0009)
    PARTS['fur'] = dict(X=np.concatenate(H).astype(np.float32), col=np.concatenate(Cc).astype(np.float32), rad=np.concatenate(Rr).astype(np.float32), mat='fur')

# =====================================================================  6. PUT IT TOGETHER
SEEDS = {('fore', 1): 1, ('fore', -1): 3, ('hind', 1): 2, ('hind', -1): 4}
WINGS = []; FRINGE = None
def build(p):
    global FRINGE
    for (kind, sd), seed in SEEDS.items():
        if not os.path.exists(f'{MAPS}/{kind}{seed}.npz'): W.wingmap(kind, seed, MAPS); print('painted', kind, seed)
    o = Body(p['body']); FRINGE = body(o, p['plates']); claws(o); _, ends = gown(o, p['trumpets']); roots = collar(o); antennae(o, p['antennae'])
    WINGS[:] = [(k, sd, f'{MAPS}/{k}{s}', (.010 if sd > 0 else -.006) + (.0 if k == 'fore' else -.012)) for (k, sd), s in SEEDS.items()]
    for k, sd, mf, trim in WINGS: V, Q, uv = W.wing(k, sd, p['wings'], mf, seed=SEEDS[k, sd] * 7, trim=trim); put(f'wing_{k}{SEEDS[k, sd]}', V + o.top, Q, 'wing', uv=uv, s=1. + 0 * V[:, 0])
    fur(o, p, roots, ends); return o

def save(name):
    d = {'mouths': MOUTHS}; tris = verts = op = bad = 0; lo, hi = np.full(3, 9.), np.full(3, -9.)
    for k, q in PARTS.items():
        for a, v in q.items(): d[f'{k}|{a}'] = v
        if 'Q' not in q: continue
        n = q['Q'].shape[1]; tris += len(q['Q']) * (n - 2); verts += len(q['V']); lo, hi = np.minimum(lo, q['V'].min(0)), np.maximum(hi, q['V'].max(0)); e = np.sort(np.concatenate([q['Q'][:, [i, (i + 1) % n]] for i in range(n)]), 1); c = np.unique(e[:, 0].astype(np.int64) * len(q['V']) + e[:, 1], return_counts=True)[1]; o_, b_ = (c == 1).sum(), (c > 2).sum(); op += o_; bad += b_
        if o_ or b_ or not np.isfinite(q['V']).all(): print('  check', k, 'open', o_, 'shared by 3+', b_, np.isfinite(q['V']).all())
    np.savez(OUT + name + '.npz', **d); print(name, 'size m', (hi - lo).round(2), 'top z', hi[2].round(2), 'points', verts, 'triangles', tris, 'open edges', op, 'hairs', len(PARTS['fur']['X']))

if __name__ == '__main__':
    t = time.time(); name = sys.argv[1] if len(sys.argv) > 1 else 'awake'; p = dict(POSE.get(name, POSE['awake'])); p.update({a.split('=')[0]: float(a.split('=')[1]) for a in sys.argv[2:]}); build(p); save(name); print('seconds', round(time.time() - t), 'peak MB', __import__('resource').getrusage(0).ru_maxrss // 1024)
