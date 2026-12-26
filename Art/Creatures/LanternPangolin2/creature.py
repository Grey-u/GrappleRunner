"""
creature.py  -  the Lantern pangolin, version 2: a pangolin crossed with a firefly and a sky lantern
================================================================================
Version 1 was a real pangolin with nice scales. Grey wanted a fantasy animal that DOES something, so:
  THE ONE IDEA: it is a living sky lantern. Its armour is hinged like a pinecone. When something hooks it,
  the scales open, the body underneath swells into a glowing pleated lantern, wings unfold and it rises,
  carrying you with it. When it lets go it snaps shut into a ball and drops.
  FROM THE PANGOLIN: armour, snout, digging claws.   FROM THE FIREFLY: beaded comb antennae, big domed eyes,
  few-veined hind wings, a tail made of lit rings.   FROM THE SKY LANTERN: a thin pleated skin over hot light.

ONE NUMBER RUNS IT:  o = 0 asleep and armoured ... 1 wide open and flying. Later that becomes the animation.
Lengths here are in "small metres": the real animal is SCALE = 3 times bigger (about 4 m long).
u = distance back from the nose, y = out to the side, z = up.
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, "..", "LanternPangolin"))
import numpy as np
import sculpt as S, scales as K
from sculpt import Loft, lump, limb, melt, carve, relax
from scipy.interpolate import PchipInterpolator
SCALE = 3.0
mix = lambda a, b, o: np.asarray(a, float) * (1 - o) + np.asarray(b, float) * o
unit = lambda v: np.asarray(v, float) / np.linalg.norm(v)
def turn_y(deg): a = np.radians(deg); c, s = np.cos(a), np.sin(a); return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])       # turn in the side view

OLD = S.BODY.copy(); ST = np.array([.004, .016, .047, .080, .115, .160, .215, .285, .355, .425, .490, .550, .602, .655, .715, .800, .920, 1.05, 1.18, 1.30, 1.375, 1.395])
AWAKE = np.array([(.285, .425), (.360, .417), (.440, .402), (.515, .376), (.585, .335), (.645, .284), (.700, .222), (.755, .148), (.815, .050), (.875, -.075), (.915, -.205), (.955, -.330), (1.025, -.425), (1.095, -.452), (1.112, -.453)])
PIV = np.array([.215, 0, .430])

class Animal:
    def __init__(self, o):
        self.o = o; self.head = turn_y(24 * o); xz = OLD[:, :2].copy(); q = np.c_[xz[:, 0], xz[:, 0] * 0, xz[:, 1]]; h = (q - PIV) @ self.head.T + PIV; xz[:7] = h[:7][:, [0, 2]]; xz[7:] = mix(xz[7:], AWAKE, o)
        Q = OLD[:, 2:].copy(); swell = np.interp(ST, [.16, .285, .40, .50, .60, .70, .80], [1, 1.38, 2.20, 2.36, 1.86, 1.22, 1.0]); Q[:, :3] *= mix(np.ones(len(ST)), swell, o)[:, None]
        tail = np.clip((ST - .68) / .08, 0, 1); Q[:, 0] = Q[:, 0] * (1 - tail) + tail * np.maximum(Q[:, 0], Q[:, 2] * mix(.52, .80, o)); Q[:, 1] = Q[:, 1] * (1 - tail) + tail * np.maximum(Q[:, 1] * mix(1, 1, o), Q[:, 2] * mix(.42, .80, o)); Q[-3:, :3] = [(.040, .040, .045), (.034, .034, .036), (.012, .012, .012)]
        xz[:, 1] += (1 - o) * tail * np.maximum(Q[:, 1] - OLD[:, 3], 0) * .9
        self.t = Loft(np.c_[xz[:, 0], xz[:, 0] * 0, xz[:, 1]], Q, (0, 0, 1)); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(xz, axis=0), axis=1))]; self.st = PchipInterpolator(d / d[-1], ST)(self.t.t)     # which old station each slice belongs to
        # tail rings: the firefly's lit segments bulge between pinched joints
        s = self.st; ring = np.clip((s - .70) / .04, 0, 1) * np.clip((1.40 - s) / .03, 0, 1); self.beat = (s - .70) / .092; self.t.Q[:, :3] *= (1 + ring * (.13 * np.abs(np.sin(np.pi * self.beat)) ** .6 - .06))[:, None]
        self.HIP, self.KNEE, self.SHIN, self.ANK = mix((.520, .098, .205), (.640, .150, .180), o), mix((.466, .140, .142), (.640, .215, .085), o), mix((.500, .148, .098), (.690, .215, .040), o), mix((.508, .150, .040), (.735, .210, .005), o)
        self.SHO, self.ELB, self.WRI = mix((.272, .098, .372), (.262, .150, .380), o), mix((.345, .138, .270), (.250, .235, .290), o), mix((.238, .128, .217), (.160, .235, .235), o)
        self.Rf, self.Rh = turn_y(-58 * o), turn_y(-18 * o)
    # rigid moves: a foot, a hand or the head keeps its own shape and is simply carried to a new place
    def to_foot(self, x): return (x - self.ANK) @ self.Rf + (.508, .150, .040)
    def foot_out(self, p): return (np.asarray(p) - (.508, .150, .040)) @ self.Rf.T + self.ANK
    def to_hand(self, x): return (x - self.WRI) @ self.Rh + S.WRI
    def hand_out(self, p): return (np.asarray(p) - S.WRI) @ self.Rh.T + self.WRI
    def to_head(self, x): return (x - PIV) @ self.head + PIV
    def head_out(self, p): return (np.asarray(p) - PIV) @ self.head.T + PIV

    def pleat(self, x):
        """The lantern skin: tall pleats like folded paper, pinched by rings. Only shows as it swells."""
        i, a, n, b = self.t.local(x); s = self.st[i]; up, dn, w, p = self.t.Q[i].T; an = np.arctan2(b / w, n / np.where(n > 0, up, dn)); m = np.clip((s - .25) / .10, 0, 1) * np.clip((.70 - s) / .08, 0, 1); k = np.abs(np.cos(an * 9)); hoop = np.abs(np.sin(np.pi * (s - .25) / .062)); return self.o * m * (.0135 * k ** .8 + .0085 * hoop ** .7 - .010)

    def body(self, X):
        x = X.copy(); x[:, 1] = np.abs(x[:, 1]); o = self.o; d = self.t.dist(x)
        if o > .02: d = d - np.where(np.abs(d) < .06, self.pleat(x), 0)
        near = d < .30
        if not near.all(): d2 = d.copy(); d2[near] = self._limbs(x[near], d[near]); return d2
        return self._limbs(x, d)
    def _limbs(self, x, d):
        o = self.o; H, Kn, Sh, A = self.HIP, self.KNEE, self.SHIN, self.ANK
        if o < .6: d = melt(d, lump(x, (.300, .092, .388), (.35, .1, -1), (.095, .052, .034), (0, 1, 0)) + o * .05, .045); d = melt(d, lump(x, (.520, .102, .200), (-.5, .15, -1), (.115, .080, .058), (0, 1, 0)) + o * .05, .055); d = melt(d, lump(x, (.625, .100, .098), (1, .12, -.45), (.110, .048, .046)) + o * .05, .05)
        d = melt(d, limb(x, [H, Kn, Sh, A], [.080, .062, .049, .046], .03), .040); d = melt(d, lump(x, (H * .35 + Kn * .65) + (.008, .018, .012), Kn - H, (.075, .040, .054), (0, 1, 0)), .03); d = melt(d, lump(x, (Sh * .6 + A * .4) + (.026, 0, .004), A - Kn, (.058, .030, .022)), .02)
        f = self.to_foot(x); q = np.linalg.norm(f - (.480, .152, .03), axis=1) < .16
        if q.any():
            g = f[q]; e = melt(d[q], lump(g, (.490, .152, .026), (-1, .05, -.10), (.066, .051, .031)), .024)
            for dy, L, w in ((-.037, -.006, .0125), (-.019, .008, .0135), (.001, .012, .0140), (.021, .006, .0130), (.039, -.010, .0115)): e = melt(e, lump(g, (.450 - L, .153 + dy, .019), (-1, dy * 3, -.10), (.026, w, .0165)), .0055)
            d[q] = e
        E, W = self.ELB, self.WRI; kn = self.hand_out(S.KNU + (.012, 0, 0)); mid = E * .53 + W * .47 + (.003, .004, 0)
        d = melt(d, limb(x, [self.SHO, E + (-.006, 0, .010)], [.062, .047]), .042); d = melt(d, limb(x, [E, mid, W, kn], [.040, .048, .036, .030], .025), .022); d = melt(d, lump(x, E * .68 + W * .32 + (0, .014, .003), W - E, (.070, .026, .034)), .02); d = melt(d, lump(x, E + (.026, .002, .002), (.6, 0, .35), (.032, .023, .024)), .02)
        f = self.to_hand(x); q = np.linalg.norm(f - S.KNU, axis=1) < .13
        if q.any():
            g = f[q]; e = melt(d[q], lump(g, S.KNU + (.022, 0, -.002), (-1, 0, -.25), (.050, .042, .024)), .018)
            for dy, L, r in S.CLAWS: e = melt(e, lump(g, S.KNU + (-.012, dy, -.005), (-1, dy * 3, -.42), (.034, r * 1.35, .0175)), .0055)
            for dy, u0 in ((-.043, .014), (.044, .016)): e = melt(e, lump(g, S.KNU + (u0, dy, -.012), (-1, dy * 5, -.5), (.023, .0098, .0115)), .005)
            d[q] = e
        h = self.to_head(x); q = h[:, 0] < .19
        if q.any(): d[q] = self._head(h[q], d[q])
        return d
    EYE = np.array([.0900, .0440, .3700]); BIG = 2.15                                       # a firefly's eye: a dome more than twice the size of a pangolin's
    def _head(self, x, d):
        d = melt(d, lump(x, (.112, .030, .352), (1, .25, .55), (.046, .024, .030)), .020); d = melt(d, lump(x, (.066, 0, .352), (1, 0, .95), (.060, .020, .016)), .016); d = melt(d, lump(x, (.021, 0, .2850), (1, 0, .75), (.030, .0350, .0315)), .012)
        e, B = self.EYE, self.BIG; g = (x - e) / B + S.EYE; near = np.linalg.norm(x - e, axis=1) < .06
        if near.any():
            g = g[near]; dd = melt(d[near], lump(x[near], e + (0, -.008, 0), (1, .2, 1), (.034, .020, .030), (0, 1, 0)), .014); dd = carve(dd, B * lump(g, S.EYE + (0, .004, 0), (1, .2, .9), (.0098, .0095, .0084), (0, 1, 0)), .003); lid = np.array([1, 0, 1.25]) / 1.6; ac = np.array([-1.25, 0, 1]) / 1.6
            for sg, k, r, y0, y1, th in ((1, 1.0, .0118, .0060, .0050, .0036), (-1, .92, .0118, .0060, .0050, .0032)):
                P = [S.EYE + lid * c * r + ac * sg * hh * r * k + np.array([0, y0 - y1 * abs(c) ** 2, 0]) for c, hh in ((-1, 0), (-.55, .80), (0, 1.0), (.55, .80), (1, 0))]; dd = melt(dd, B * Loft(P, [(.6 * th, .6 * th, .7 * th, 2), (th, th, th, 2), (th * 1.1, th * 1.1, th * 1.2, 2), (th, th, th, 2), (.6 * th, .6 * th, .7 * th, 2)], (0, 1, 0), 120).dist(g), .004)
            d[near] = dd
        d = melt(d, lump(x, (.0030, .0190, .2900), (.3, .2, 1), (.0165, .0110, .0150)), .0050); d = carve(d, lump(x, (-.0035, .0225, .2870), (1, -.30, .25), (.0170, .0078, .0098)), .0022)
        m = Loft([(.006, 0, .2640), (.015, .017, .2655), (.033, .0270, .2760), (.050, .0320, .2900)], [(.0011, .0011, .0045, 2)] * 4, (0, 0, 1), 120).dist(x); d = carve(d, m, .0025); d = melt(d, lump(x, (.044, 0, .2740), (1, 0, .72), (.036, .0200, .0100)), .008)
        return melt(d, lump(x, (.128, .032, .432), (.35, .55, 1), (.020, .013, .013)), .012)                                                   # the socket each antenna grows from

def march(fn, lo, hi, step, soft=.8, block=14):
    """Find the surface quickly: test big blocks first and only look closely at the ones the skin passes through."""
    from skimage.measure import marching_cubes
    from scipy.ndimage import gaussian_filter
    n = np.ceil((np.asarray(hi) - lo) / step / block).astype(int) * block; D = np.full(n, .05, np.float32); ax = [lo[i] + np.arange(n[i]) * step for i in range(3)]; g = np.stack(np.meshgrid(*[np.arange(0, k, block) for k in n], indexing="ij"), -1).reshape(-1, 3); c = np.asarray(lo) + (g + block / 2) * step; d = fn(c); r = block * step * .87 * 1.45; todo = g[np.abs(d) < r + .012]
    for q, v in zip(g, d):
        if abs(v) >= r + .012 and v < 0: D[q[0]:q[0] + block, q[1]:q[1] + block, q[2]:q[2] + block] = -.05
    o = np.stack(np.meshgrid(*[np.arange(block)] * 3, indexing="ij"), -1).reshape(-1, 3)
    for i in range(0, len(todo), 60):
        t = todo[i:i + 60]; p = (t[:, None] + o[None]).reshape(-1, 3) * step + lo; v = fn(p).reshape(len(t), block, block, block)
        for q, w in zip(t, v): D[q[0]:q[0] + block, q[1]:q[1] + block, q[2]:q[2] + block] = w
    v, f, _, _ = marching_cubes(gaussian_filter(D, soft), 0, spacing=(step,) * 3); v = v + lo; return relax(v, f, 6), f

def sweep(P, r, seg=10, up=(0, 0, 1)):
    """A thin living strand: points with a thickness at each, rounded ends."""
    P = np.asarray(P, float); r = np.asarray(r, float); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(T); u = np.asarray(up, float); N[0] = unit(u - (u @ T[0]) * T[0] + 1e-9)
    for i in range(1, len(P)): N[i] = unit(N[i - 1] - (N[i - 1] @ T[i]) * T[i])
    B = np.cross(T, N); a = np.linspace(0, 2 * np.pi, seg, endpoint=False); V = P[:, None] + r[:, None, None] * (np.cos(a)[None, :, None] * N[:, None] + np.sin(a)[None, :, None] * B[:, None]); n = len(P); i, j = np.meshgrid(np.arange(n - 1), np.arange(seg), indexing="ij"); k = (j + 1) % seg; F = np.stack([i * seg + j, i * seg + k, (i + 1) * seg + k, (i + 1) * seg + j], -1).reshape(-1, 4); m = n * seg; V = np.r_[V.reshape(-1, 3), P[:1], P[-1:]]; c = np.arange(seg); F = np.r_[F, np.stack([(c + 1) % seg, c, c * 0 + m, c * 0 + m], 1), np.stack([m - seg + c, m - seg + (c + 1) % seg, c * 0 + m + 1, c * 0 + m + 1], 1)]; return V, F

def spline(P, n): P = np.asarray(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; from scipy.interpolate import CubicSpline; return CubicSpline(d, P)(np.linspace(0, d[-1], n))
def bundle(parts):
    V, F, n = [], [], 0
    for v, f in parts: V.append(v); F.append(f + n); n += len(v)
    return np.concatenate(V), np.concatenate(F)

def antennae(an, rng=None):
    """Beaded shafts with a double comb, like a male firefly's. Laid back along the neck asleep, raised awake."""
    rng = np.random.default_rng(3); o = an.o; out = []
    for sd in (1, -1):
        low = np.array([(.128, .036, .440), (.142, .062, .500), (.200, .105, .575), (.290, .150, .625), (.390, .185, .630), (.480, .200, .590)]); high = np.array([(.128, .036, .440), (.112, .058, .492), (.070, .110, .570), (.000, .175, .628), (-.090, .235, .640), (-.170, .265, .600)]); P = an.head_out(spline(mix(low, high, o), 150)) * (1, sd, 1); t = np.linspace(0, 1, 150); bead = np.abs(np.sin(np.pi * t * 30)) ** .5; out.append(sweep(P, (.0072 * (1 - t) ** .7 + .0016) * (.62 + .42 * bead), 10))
        T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); side = np.cross(T, (0, 0, 1.0)); side /= np.linalg.norm(side, axis=1, keepdims=True); up = np.cross(side, T)
        for k in range(3, 30):
            i = int((k + .5) / 30 * 149); L = .058 * np.sin(np.pi * min(1, (k - 1) / 29)) ** .55 * rng.uniform(.88, 1.08)
            for s2 in (1, -1): q = np.linspace(0, 1, 14)[:, None]; d = side[i] * s2 * .80 + T[i] * .60 + up[i] * .10; out.append(sweep(P[i] + d * L * q + up[i] * (-.42 * L * q ** 2) + T[i] * (.18 * L * q ** 2), (.0026 * (1 - q[:, 0]) ** .6 + .0007), 7))
    return bundle(out)

def tassel(an):
    """Soft trailing strands at the tail tip: something for a player's hook to catch."""
    rng = np.random.default_rng(8); out = []; e = an.t.P[-1]; T = an.t.T[-60]
    for k in range(9):
        a = k * 2.4; r = np.array([0, np.cos(a), np.sin(a)]) * .020; L = rng.uniform(.20, .42) * mix(.55, 1, an.o); q = np.linspace(0, 1, 40)[:, None]; fall = mix((1.0, 0, .0), (.32, 0, -1.0), an.o); w = rng.uniform(0, 6.28); P = e - T * .03 + r + (T * .25 + fall * .8 + r * 6) * L * q + np.stack([np.sin(q[:, 0] * 7 + w), np.cos(q[:, 0] * 6 + w), 0 * q[:, 0]], 1) * .022 * q
        if an.o < .5: P[:, 2] = np.maximum(P[:, 2], .006)
        rr = .0042 * (1 - q[:, 0]) ** .5 + .0010; rr[-6:] += np.array([.001, .003, .0048, .0052, .0040, .0012]); out.append(sweep(P, rr, 8))
    return bundle(out)

VEINS = [(0.0, 1.0, .020), (.085, .85, .013), (.20, .80, .011), (.36, .80, .010), (.54, .85, .009), (.74, .95, .008), (.95, 1.1, .007)]
def wing(root, lead, back, L, W, lift, seed, ns=240, nt=110):
    """A firefly's hind wing: a strong front vein, a few fanning veins, thin crinkled skin between them, a fold line and a torn back edge."""
    rng = np.random.default_rng(seed); lead, back = unit(lead), np.asarray(back, float); back = unit(back - (back @ lead) * lead); up = np.cross(lead, back); up = up if up[2] > 0 else -up; s, t = np.meshgrid(np.linspace(0, 1, ns), np.linspace(0, 1, nt), indexing="ij"); chord = W * np.clip(np.sin(np.pi * np.clip(s, 0, 1) ** .62), 0, 1) ** .55 * (.35 + .65 * np.clip(s * 2.2, 0, 1)) + .012 * (1 - s); ed = np.interp(np.linspace(0, 1, ns), np.linspace(0, 1, 46), rng.normal(0, .012, 46))
    for _ in range(5): c, w = rng.uniform(.25, .95), rng.uniform(.008, .022); ed -= rng.uniform(.03, .09) * np.clip(1 - np.abs(np.linspace(0, 1, ns) - c) / w, 0, 1) ** .7
    tt = t * (1 + ed[:, None] * t ** 3); sw = .16 * s ** 2.2; P = np.asarray(root) + lead * (L * s)[..., None] + back * (chord * tt + L * sw)[..., None]; near = np.full(s.shape, 9.); ridge = np.zeros_like(s)
    for a, p, w in VEINS: line = np.clip(a * np.clip(s * 1.6, 0, 1) ** (.5 * p), 0, 1); dd = np.abs(tt - line) * chord / W; ww = np.maximum(w, .85 * chord / W / nt); near = np.minimum(near, dd / ww); ridge = np.maximum(ridge, np.exp(-(dd / ww) ** 2) * w / .020)   # never thinner than the grid, or the vein breaks into dashes
    row = lambda k: np.clip(VEINS[k][0] * np.clip(s * 1.6, 0, 1) ** (.5 * VEINS[k][1]), 0, 1)
    for c, k in ((.40, 0), (.58, 0), (.50, 1), (.68, 1), (.46, 2), (.62, 2), (.55, 3), (.74, 3), (.48, 4)):                    # little cross-veins that run exactly from one long vein to the next
        f = (tt - row(k)) / np.maximum(row(k + 1) - row(k), 1e-6); dd = np.where((f > 0) & (f < 1), np.abs(s - c - .035 * np.sin(np.pi * f) + .02 * f), 9); near = np.minimum(near, np.maximum(dd / .0036, .55)); ridge = np.maximum(ridge, .22 * np.exp(-(dd / .0036) ** 2))
    fold = np.exp(-((s - .60 - .10 * tt) / .012) ** 2); wav = .030 * np.sin(s * 5 + 1) * tt + .020 * np.sin(tt * 9 + s * 7) * tt * s + .006 * np.sin(s * 60 + tt * 23 + 3 * np.sin(tt * 9)) * tt; h = L * (lift * np.sin(s * 1.75) - .10 * s ** 3) + W * (.16 * np.sin(np.pi * tt) * (1 - s * .5)) + L * .55 * wav + .0052 * ridge - .006 * fold
    top = P + up * h[..., None]; th = (.0006 + .0034 * ridge * (1 - .6 * s)); bot = top - up * th[..., None]; n = ns * nt; ix = np.arange(n).reshape(ns, nt); f = np.stack([ix[:-1, :-1], ix[1:, :-1], ix[1:, 1:], ix[:-1, 1:]], -1).reshape(-1, 4); rim = np.r_[ix[0], ix[1:, -1], ix[-1, -2::-1], ix[-2:0:-1, 0]]; F = np.r_[f, f[:, ::-1] + n, np.stack([rim, np.roll(rim, -1), np.roll(rim, -1) + n, rim + n], 1)[:, ::-1]]; A = np.stack([s, tt, np.exp(-near ** 2), fold], -1).reshape(-1, 4); return np.r_[top.reshape(-1, 3), bot.reshape(-1, 3)], F, np.r_[A, A]

def wings(an, beat=.5):
    """Two pairs, growing from under the shoulder armour."""
    out = []; o = an.o
    if o < .4:                                                  # asleep: folded back over the flanks like a torn cape
        for ru, a, L, W, ld, bk, seed in ((.330, 74, .92, .36, (1, .14, -.36), (.42, .30, -1), 21), (.300, 50, 1.02, .30, (1, .10, -.22), (.30, .75, -.80), 22)):
            i = int(np.argmin(np.abs(an.st - ru))); a = np.radians(a); up, dn, w, p = an.t.Q[i]; r = an.t.P[i] + an.t.N[i] * (up + .026) * np.cos(a) + an.t.B[i] * (w + .030) * np.sin(a)
            for sd in (1, -1):
                v, f, A = wing(r * (1, 0, 1) + np.array([0, abs(r[1]) * sd, 0]), (ld[0], ld[1] * sd, ld[2]), (bk[0], bk[1] * sd, bk[2]), L, W, .05, seed + (sd > 0) * 7, 200, 90); q = v.copy()
                for _ in range(10): q2 = q * (1, 1, 1); d = an.body(q2); push = np.maximum(.034 - d, 0); e = .004; g = np.stack([an.body(q + np.eye(3)[k] * e) - d for k in range(3)], 1); g /= np.linalg.norm(g, axis=1, keepdims=True) + 1e-9; q = q + g * push[:, None] * .8
                q[:, 2] = np.maximum(q[:, 2], .012 + .02 * np.abs(np.sin(q[:, 0] * 40))); out.append((q, f, A))
        return out
    for (ru, ang, L, W, sweep_, lift, seed) in ((.300, 50, 1.42, .50, .02, .16, 21), (.430, 66, 1.02, .42, .42, -.10, 22)):
        i = int(np.argmin(np.abs(an.st - ru))); a = np.radians(ang); up, dn, w, p = an.t.Q[i]; r = an.t.P[i] + an.t.N[i] * up * np.cos(a) * .93 + an.t.B[i] * w * np.sin(a) * .93
        for sd in (1, -1): rr = r * (1, 0, 1) + np.array([0, abs(r[1]) * sd, 0]); v, f, A = wing(rr, (sweep_, 1.0 * sd, lift + .35 * beat), (1, .10 * sd, -.12), L, W, .10 + .10 * beat, seed + (sd > 0) * 7); out.append((v, f, A))
    return out

# ---------------------------------------------------------------- the armour, re-used recipe, new plan
def setup(an):
    """Point the scale-drawing recipe from version 1 at the new body."""
    S.body = an.body; S.torso = an.t; K.T_ = an.t; K.ARC = an.t.t * an.t.L; K.u_of = an.st; S.SHO, S.ELB, S.HIP, S.KNEE = an.SHO, an.ELB, an.HIP, an.KNEE

BASE = None; CREST = 1.0
def plan():
    """Decide where every scale sits, once, on the sleeping animal. The same scales then ride on the body as it swells."""
    global BASE
    if BASE is not None: return BASE
    an = Animal(0); setup(an); K.rng = np.random.default_rng(11); big = np.interp(K.KU, [.10, .20, .30, .62, .72, .80, 1.4], [1, 1.12, 1.42, 1.45, 1.25, 1.05, 1.0]); K.GAP = GAP0 * big; out = []; a, k = np.interp(.036, an.st, K.ARC), 0
    while a < K.ARC[-1] - .02:
        i = int(np.searchsorted(K.ARC, a)); u = an.st[i]; g, R = np.interp(u, K.KU, K.GAP), np.interp(u, K.KU, K.REACH); th, arc = K.section(i); J = int(R / g + .35)
        for j in range(-J, J + 1):
            if (j + k) % 2 == 0: q = abs(j) * g * (1 + K.rng.normal(0, .018)); out.append((u, np.interp(q, arc, th) * np.sign(j) if j else K.rng.normal(0, .01), g, abs(j) / max(J, 1)))
        a += .725 * g * (1 + K.rng.normal(0, .02)); k += 1
    BASE = np.array(out); return BASE
GAP0 = K.GAP.copy()

def spots(an):
    b = plan(); setup(an); K.rng = np.random.default_rng(12); u, a, g, e = b.T; I = np.clip(np.searchsorted(an.st, u), 0, len(an.st) - 1); ray = np.cos(a)[:, None] * an.t.N[I] + np.sin(a)[:, None] * an.t.B[I]; P = K.hit(an.t.P[I], ray, .42); part = np.where(u > .70, 2, np.where(u < .17, 1, 0)); ok = an.t.dist(P) < .046
    B = dict(P=P[ok], along=an.t.T[I][ok], g=g[ok], edge=e[ok], u=u[ok], part=part[ok]); mid = an.ELB * .53 + an.WRI * .47; hk = [an.hand_out(q) for q in (S.KNU + (-.034, 0, -.010),)]
    A = K.limb_spots([an.SHO, an.ELB, mid, an.WRI, hk[0]], [.0250, .0215, .0190, .0135, .0084], [.068, .050, .048, .037, .033], [1.0, .92, .84, .78, .62], (.25, 1, .1), 4, .0); ft = [an.foot_out(q) for q in ((.480, .152, .044), (.432, .153, .030))]
    H = K.limb_spots([an.HIP, an.KNEE, an.SHIN, an.ANK, *ft], [.0300, .0230, .0170, .0145, .0125, .0095], [.080, .066, .051, .048, .044, .040], [.55, .74, .84, .80, .50, .45], (.1, 1, 0), 5, .16); D = [B]
    for q in (A, H): m = {k: v.copy() for k, v in q.items()}; m["P"][:, 1] *= -1; m["along"][:, 1] *= -1; D += [q, m]
    D = {k: np.concatenate([d[k] for d in D]) for k in B}; keep = np.linalg.norm((an.to_head(D["P"]) - Animal.EYE * (1, 0, 1)) * (1, 0, 1), axis=1) + 0 * D["u"] > .0
    if an.o < .05: D = K.patch(D)
    D.pop("n", None); return D

def armour(an):
    """Every scale, tilted open by the right amount: most along the spine, less low on the flanks, none on head and legs."""
    D = spots(an); K.rng = np.random.default_rng(13); V, F, at, old = K.plates(D, 17, 15); n = len(D["P"]); m = len(V) // n; r = np.random.default_rng(14); u, e, part = D["u"], D["edge"], D["part"]; body = part <= 2; wave = 8 * np.sin(u * 26); ph = np.where(body, np.interp(u, [.18, .27, .40, .60, .75, 1.1, 1.36], [0, 34, 62, 60, 40, 34, 44]) * (1 - .22 * e ** 1.5) + wave * (u > .26), np.where(part == 4, 7, 5)) + r.normal(0, 4.5, n) * (u > .2); crest = np.where(body & (e < .14), np.interp(u, [.16, .24, .55, .80, 1.3], [0, 30, 34, 20, 26]), 0) + np.where(body & (e >= .14), np.interp(u, [.20, .30, .60, .72], [0, 9, 9, 4]), 0); ph = np.radians(np.maximum(np.clip(ph, 0, 78) * an.o, crest * (1 - an.o) * (an.st[-1] > 0) * CREST))
    N = K.normal(D["P"]); ph = np.where(body & (N[:, 2] < -.05) & (u < .60), ph * .22, ph)      # scales on the underside of the chest lie flat, or they dangle like loose tags
    T = D["along"] - (D["along"] * N).sum(1, keepdims=True) * N; T /= np.linalg.norm(T, axis=1, keepdims=True); B = np.cross(N, T); W = V.reshape(n, m, 3); X = W - D["P"][:, None]; x, y, z = (X * B[:, None]).sum(2), (X * T[:, None]).sum(2), (X * N[:, None]).sum(2); c, s = np.cos(ph)[:, None], np.sin(ph)[:, None]; long = 1 + .22 * an.o * body[:, None] * (u > .25)[:, None]; y = y * long; lift = .006 * an.o * body[:, None]
    W = D["P"][:, None] + x[..., None] * B[:, None] + (y * c - z * s)[..., None] * T[:, None] + (y * s + z * c + lift)[..., None] * N[:, None]; return W.reshape(-1, 3), F, at, n

def build(o, step=.0036):
    an = Animal(o); setup(an); lo = np.array([-.05, -.46, -.52 if o > .3 else -.01]); hi = np.array([1.46 if o < .5 else 1.18, .46, .82])
    fn = an.body if o > .3 else (lambda X: np.maximum(an.body(X), .0005 - X[:, 2])); V, F = march(fn, lo, hi, step); out = dict(o=o, V=V, F=F, tip=an.t.P[-1]); x = V * (1, 1, 1); i, a, n, b = an.t.local(V); up, dn, w, p = an.t.Q[i].T; s = an.st[i]; ang = np.arctan2(b / w, n / np.where(n > 0, up, dn)); skin = an.t.dist(V)
    glow = np.clip((s - .235) / .07, 0, 1) * np.clip(1 - (skin - .012) / .018, 0, 1); hh = an.to_head(V * (1, 0, 1) + np.abs(V) * (0, 1, 0)); out["at"] = np.stack([glow, s, ang, np.linalg.norm(hh - Animal.EYE, axis=1), np.clip(1 - (s - .10) / .10, 0, 1), an.beat[i]], 1)
    out["scales"] = armour(an); out["antennae"] = antennae(an); out["tassel"] = tassel(an); out["wings"] = wings(an); hard = {"Claws": [], "Eyes": []}
    H = S.hard_parts.__globals__; 
    for kind, parts in CLAW.items():
        for v, f, w in parts: sd = np.sign(v[:, 1].mean()); q = v * (1, sd, 1); q = an.foot_out(q) if w == "foot" else an.hand_out(q); hard[kind].append((q * (1, sd, 1), f))
    for sd in (1, -1): a = np.linspace(0, np.pi, 40); b = np.linspace(0, 2 * np.pi, 80, endpoint=False); aa, bb = np.meshgrid(a, b, indexing="ij"); R = .0088 * Animal.BIG; v = np.stack([np.sin(aa) * np.cos(bb), np.cos(aa), np.sin(aa) * np.sin(bb)], -1).reshape(-1, 3) * R + Animal.EYE + (0, .0010, 0); v = an.head_out(v) * (1, sd, 1); ix = np.arange(3200).reshape(40, 80); f = np.stack([ix[:-1], ix[1:], np.roll(ix, -1, 1)[1:], np.roll(ix, -1, 1)[:-1]], -1).reshape(-1, 4); hard["Eyes"].append((v, f))
    out["hard"] = hard; return out

CLAW = {"Claws": []}
def _claws():
    keep = S.SHO, S.ELB, S.HIP, S.KNEE; h = S.hard_parts(); [CLAW["Claws"].append((v, f, "foot" if v[:, 2].mean() < .06 else "hand")) for v, f in h["Claws"]]
_claws()

class Ball(Animal):
    """Snapped shut: nose in the middle, spine round the outside, tail wrapped over the face, flanks folded in like a camera shutter."""
    def __init__(self):
        Animal.__init__(self, 0); d = np.r_[0, np.cumsum(np.hypot(*np.diff(OLD[:, :2], axis=0).T))]; s = d / d[-1]; k = [0, .10, .22, .32, .45, .60, .72, .86, 1]; ang = .35 + np.interp(s, k, [0, .55, 1.15, 1.75, 2.75, 3.95, 4.95, 6.25, 7.55]); rad = np.interp(s, k, [.130, .135, .140, .160, .180, .185, .205, .262, .285]); wide = np.interp(s, k, [1, 1, 1.05, 1.25, 1.25, 1.35, 1.55, 1.75, 1.9]); deep = np.interp(s, k, [1, 1.2, 1.5, 1.52, 1.35, 1.7, 1.9, 1.6, 1]); Q = OLD[:, 2:].copy(); Q[:, 0] *= .92; Q[:, 2] *= wide; Q[:, 1] = np.minimum(Q[:, 1] * deep, rad * .98); self.C = np.array([.40, 0, .345]); self.t = Loft(self.C + np.c_[rad * np.cos(ang), rad * 0, rad * np.sin(ang)], Q, (0, 0, 1)); self.st = PchipInterpolator(s, ST)(self.t.t); self.beat = (self.st - .70) / .092
    def body(self, X): return melt(self.t.dist(X * (1, 1, 1)), lump(X, self.C, (1, 0, 0), (.258, .215, .258)), .02)

def ball(step=.0036):
    global CREST; CREST = 0.0
    an = Ball(); b = plan(); setup(an); K.rng = np.random.default_rng(12); u, a, g, e = b.T; I = np.clip(np.searchsorted(an.st, u), 0, len(an.st) - 1); a = a * np.interp(u, [.1, .3, .6, .8], [1.6, 1.80, 1.85, 1.15]); ray = np.cos(a)[:, None] * an.t.N[I] + np.sin(a)[:, None] * an.t.B[I]; P = an.t.P[I] + ray * .02
    for _ in range(40): P = P + ray * (-an.t.dist(P))[:, None] * .7
    ok = (np.linalg.norm((P - an.C) * (1, 0, 1), axis=1) > .175) & (u > .22); D = dict(P=P[ok], along=an.t.T[I][ok], g=g[ok], edge=e[ok], u=u[ok], part=np.zeros(ok.sum())); R = []
    for sd in (-1, 1):                                          # the shutter: rings of scales closing over each side
        for i, (r, n, sz) in enumerate(((.2535, 18, .052), (.240, 17, .050), (.215, 15, .050), (.172, 13, .046), (.130, 11, .041), (.090, 8, .037), (.050, 5, .032))):
            for k in range(n): q = 2 * np.pi * (k + .5 * (i % 2)) / n; ra = np.array([np.cos(q), 0, np.sin(q)]); tn = np.array([-np.sin(q), 0, np.cos(q)]); R.append((an.C + ra * r + np.array([0, sd * .215 * np.sqrt(1 - (r / .258) ** 2), 0]), tn * .72 - ra * .70, sz, .5, .5, 0))
    for k, j in zip(("P", "along", "g", "edge", "u", "part"), range(6)): D[k] = np.concatenate([D[k], np.array([q[j] for q in R])])
    V, F = march(an.body, np.array([.03, -.27, -.03]), np.array([.78, .27, .72]), step)
    # any skin still showing on the outside gets a scale of its own, until nothing is further than 3.4 cm from one
    from scipy.spatial import cKDTree
    skin = V[np.linalg.norm(V - an.C, axis=1) > .185]; skin = skin[K.rng.permutation(len(skin))[:9000]]; near = cKDTree(D["P"]).query(skin)[0]; extra = []
    for _ in range(260):
        i = int(np.argmax(near))
        if near[i] < .034: break
        p = skin[i]; r = p - an.C; tn = np.array([-r[2], 0, r[0]]); tn /= np.linalg.norm(tn) + 1e-9; extra.append((p, tn, .050, .5, .5, 0)); near = np.minimum(near, np.linalg.norm(skin - p, axis=1))
    print("gap scales", len(extra))
    if extra:
        for k, j in zip(("P", "along", "g", "edge", "u", "part"), range(6)): D[k] = np.concatenate([D[k], np.array([q[j] for q in extra])])
    global spots; keep = spots; spots = lambda _: D; A = armour(an); spots = keep; lo = A[0][:, 2].min()
    out = dict(o=-1, V=V - (0, 0, lo), F=F, at=np.stack([V[:, 0] * 0 + 1, V[:, 0] * 0 + .4, np.arctan2(V[:, 2], V[:, 0]), V[:, 0] * 0 + 1, V[:, 0] * 0, V[:, 0] * 0], 1), scales=(A[0] - (0, 0, lo), *A[1:]), antennae=None, tassel=None, wings=[], hard={"Claws": [], "Eyes": []}); return out

if __name__ == "__main__":
    import pickle, time
    for o in [float(q) for q in sys.argv[1].split(",")]:
        t = time.time(); d = ball() if o < 0 else build(o, float(sys.argv[2]) if len(sys.argv) > 2 else .0036); pickle.dump(d, open("/tmp/lp2/state_%03d.pkl" % round(o * 100), "wb")); print("o", o, "body", len(d["V"]), "scales", d["scales"][3], "secs", round(time.time() - t), "size", np.ptp(np.r_[d["V"], d["scales"][0]], axis=0).round(2), flush=True)
