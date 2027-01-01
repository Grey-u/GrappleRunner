"""
bell_shrimp.py  -  Cenote bell-shrimp (floor 4): remipede + pistol shrimp, about 80 cm with its feelers. A guide.
It has no eyes. It rings a bell instead: its big claw is a hollow bell, and the stub inside the thumb is the clapper. It snaps, then listens.
When the echo comes back, its paddles light up one after another on the side where the water is open. Follow that side and you are never lost.
From photos: the remipede's long row of body rings with a pair of split, fringed paddles on each; the pistol shrimp's smooth head shield, fan tail, glassy legs and one huge claw with a plunger.
Everything is built on a straight body first, then laid along a curve (see lay). WaveA and WaveB are the rowing (see blindray.py).
Metres. y = forwards, z = up.   Run: python3 bell_shrimp.py <picture or blend> <size> <samples> [main|face|top|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../CenoteBlindray")); from blindray import *
LOOP = 150; SNAP = 60; NS = 25; LEN = .60; ROWS = 5                                         # frames, when it snaps, body rings, length of the body, paddle strokes per loop
_X = spline([(0, .10, 0), (0, .05, 0), (0, 0, 0), (0, -.06, .002), (.012, -.18, .016), (.040, -.32, .026), (.040, -.46, .010), (.0, -.62, .030)], 1200); _i0 = int(np.argmin(np.linalg.norm(_X, axis=1))); _C = _X[_i0:] - _X[_i0]; _S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_C, axis=0), axis=1))]; _T = unit_(np.gradient(_C, axis=0)); _R = unit_(np.cross(-_T, UP)); _R = _R * np.sign(_R[:, :1]); _U = np.cross(_R, -_T); _U = _U * np.sign(_U[:, 2:])
def lay(v):
    """Lay straight-body points along the real curve of the back. The head stays where it is."""
    s = np.clip(-v[:, 1], 0, _S[-1]); g = lambda Q: np.stack([np.interp(s, _S, Q[:, k]) for k in range(3)], -1); w = g(_C) + g(_R) * v[:, :1] + g(_U) * v[:, 2:]; over = np.clip(-v[:, 1] - _S[-1], 0, None)[:, None]; w = w + over * _T[-1]; return np.where(v[:, 1:2] < 0, w, v)
def sway_(v, q):
    """The whole body bends a little as it rows."""
    s = np.clip(-v[:, 1] / LEN, 0, 1.3); D = np.zeros_like(v); D[:, 0] = .016 * s ** 1.3 * np.sin(s * 5.2 + q); D[:, 2] = .006 * s * np.sin(s * 4. + q + 1); return D
def half(s): return np.interp(s, [0, .12, .4, .75, 1], [.0340, .0375, .0360, .0265, .0170])   # half the width of the body
class Lot:
    """Collects pieces that share one skin. Each piece: points, faces, colour, roughness, see-through, place along the body, glow (+ right side, - left side), stroke (two arrays or None)."""
    def __init__(o): o.P = []
    def put(o, v, f, c, ro=.25, al=1., s=0., gl=0., st=None, head=False): n = len(v); o.P.append((v, f, np.clip(c, 0, 1), *(np.broadcast_to(x, (n,)).astype(float) for x in (ro, al, s, gl)), st if st is not None else (np.zeros_like(v), np.zeros_like(v)), head))
    def make(o, nm, m, root):
        tri = o.P[0][1].shape[1] == 3; V_, F_, C_ = o.P[0][:3] if tri else merge([(*q[:3], q[3]) for q in o.P]); cat = lambda k: np.concatenate([q[k] for q in o.P]); W = lay(V_); ob = add(nm, W, F_, m, C_, dict(Ro=cat(3), Al=cat(4), Along=cat(5), Echo=cat(6))); ob.shape_key_add(name="Rest"); ob.parent = root; o.D = []
        for k_, q in enumerate((0, np.pi / 2)):
            S_ = np.concatenate([p[7][k_] for p in o.P]); D = lay(V_ + S_ + sway_(V_, q)) - W; o.D.append(D); k = ob.shape_key_add(name="WaveA" if k_ == 0 else "WaveB"); k.slider_min = -1; k.data.foreach_set("co", (W + D).astype(np.float32).ravel())
            for fr in range(1, LOOP + 2, 2): w = (fr - 1) / LOOP * 2 * np.pi * ROWS; k.value = np.cos(w) if k_ == 0 else -np.sin(w); k.keyframe_insert("value", frame=fr)
        return ob
PALE, MILK, WINE, INK = (.50, .45, .46), (.17, .20, .27), (.125, .018, .060), (.022, .014, .045)
def grid(G, flip=False): n, m = G.shape[:2]; i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return G.reshape(-1, 3), F[:, ::-1] if flip else F
def head():
    """The head shield: one smooth piece of clay with a short spike over the brow, and two blind domes where eyes would be."""
    C = Clay(); C.pill("h", (0, .010, .002), (0, .075, .004), .0365, .0350, .02, (1, 0, 0), .96, mirror=0); C.pill("h", (0, .070, .004), (0, .125, -.002), .0340, .0185, .02, (1, 0, 0), .95, mirror=0); C.pill("h", (0, .085, .030), (0, .178, .024), .0100, .0012, .016, mirror=0); C.ball("h", (.0165, .128, .010), (.0125, .0135, .0120), melt=.006); C.pill("h", (0, .025, -.018), (0, .105, -.022), .022, .012, .015, mirror=0)
    v, f = C.skin((-.06, -.045, -.06), (.06, .195, .06), .0015); N = C.normal(v, .001); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; x, y, z = v.T; ax = np.abs(x)
    gr = np.exp(-((y - .088 - .30 * (z - .01)) / .0022) ** 2) * ss(.034, .022, np.abs(z)) ; seam = np.exp(-((z + .016 - .16 * (y - .03)) / .0016) ** 2) * ss(.12, .09, y); keel = np.exp(-(x / .0030) ** 2) * ss(.03, .07, y) * ss(-.0, .5, N[:, 2]); n1, n2, n3 = noise(v, 9, 3, 4), noise(v, 34, 4, 3), noise(v, 110, 5, 2); pit = ss(.35, .6, n3); v2 = v + N * (-.0014 * gr - .0011 * seam + .0010 * keel + .0006 * n2 - .0003 * pit)[:, None]
    top = ss(-.5, .7, N[:, 2]); c = mixc(PALE, MILK, np.clip(.5 + .5 * n1, 0, 1)); c = mixc(c, WINE, np.clip(top * (.55 + .5 * n1) + .7 * np.exp(-(x / .009) ** 2) * ss(.3, .8, N[:, 2]), 0, .85)); org = np.exp(-((y - .045) / .030) ** 2 - ((z - .004) / .014) ** 2); c = mixc(c, INK, org * .62 * (.7 + .5 * n2)); dot = ss(.52, .66, noise(v, 60, 7, 2)); c = mixc(c, (.20, .03, .07), dot * .6); c = mixc(c, (.66, .62, .60), np.clip(gr + seam, 0, 1) * .6); dome = np.exp(-(((ax - .0175) / .0125) ** 2 + ((y - .131) / .0125) ** 2 + ((z - .012) / .0115) ** 2) ** 1.5); c = mixc(c, (.74, .72, .74), dome * .8); return v2, f, c, np.clip(.20 + .12 * n2 + .1 * pit, .08, .5)
def rings(B):
    """The body rings: each a thin curved plate that slides under the one in front, drawn out into a soft point on both sides. Under them the soft belly."""
    for k in range(NS):
        s0 = k / NS; hw = half(s0 + .5 / NS); n, m = 26, 91; u, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); ab = np.abs(a); an = a * 1.92; r = hw * (1 + .060 * u + .030 * np.sin(np.pi * u) - .05 * ss(.20, 0, u)); pt = ss(.80, 1., ab); y = .012 - s0 * LEN - u * (LEN / NS) * 1.34 - pt * u * .010; x = r * np.sin(an) * (1 + .20 * pt); z = r * .80 * np.cos(an) + .002 - .002 * pt; G = np.stack([x, y, z], -1); v, f = grid(G); N = vnorm(v, f); s_ = 1. if (N * np.c_[v[:, 0], 0 * v[:, 0], v[:, 2]]).sum() > 0 else -1.; f = f if s_ > 0 else f[:, ::-1]; N = N * s_; u, a, ab = u.ravel(), a.ravel(), ab.ravel(); n1, n2 = noise(v, 12, 11, 4), noise(v, 45, 12, 3); lip = np.exp(-((u - .965) / .030) ** 2); cr = np.exp(-((u - .30) / .045) ** 2) * ss(1, .8, ab); v = v + N * (.0008 * lip - .0009 * cr + .00045 * n2)[:, None]
        c = mixc(PALE, MILK, np.clip(.45 + .5 * n1, 0, 1)); c = mixc(c, WINE, np.clip(ss(.92, .0, ab) * (.58 + .5 * n1) * ss(0, .5, u) + .65 * np.exp(-(a / .13) ** 2), 0, .9)); c = mixc(c, INK, np.exp(-((ab - .36) / .05) ** 2) * .55 * (.6 + .6 * n2)); c = mixc(c, (.20, .03, .07), ss(.50, .64, noise(v, 60, 13, 2)) * .6); c = mixc(c, (.66, .58, .58), lip * .8 + pt.ravel() * .30); B.put(v, f, c, np.clip(.20 + .12 * n2, .1, .5), np.clip(.80 + .2 * np.maximum(lip, 1 - ab), 0, 1), s0)
    y = np.linspace(.02, -LEN - .006, 420); s = np.clip(-y / LEN, 0, 1); q = (-y / LEN * NS) % 1; r = half(s) * .80 * (1 + .07 * np.abs(np.sin(np.pi * q)) ** .6); v, f = tube(np.stack([0 * y, y, 0 * y - .002], -1), r, 40, .86, (0, 0, 1)); n1 = noise(v, 14, 14, 4); sv = np.clip(-v[:, 1] / LEN, 0, 1); gut = np.exp(-(v[:, 0] / (.30 * half(sv))) ** 2); c = mixc((.34, .30, .31), (.52, .48, .47), np.clip(.5 + .5 * n1, 0, 1)); B.put(v, f, mixc(c, INK, gut * .7), .3, 1., sv)
def stroke(v, hinge, ph, k, am, sg):
    """A paddle swings back and forth around its hinge, and turns edge-on a little on the way forward."""
    r = v - hinge; out = []
    for q in (0, np.pi / 2): t = am * np.sin(ph + q); D = np.zeros_like(v); D[:, 0] = -sg * np.abs(r[:, 1]) * 0 + t * r[:, 1] * sg; D[:, 1] = -t * r[:, 0] * sg; D[:, 2] = am * .42 * np.sin(ph + q + 1.3) * np.abs(r[:, 0]); out.append(D)
    return out
def fringe(P, D, ln, B, g, st, r0=.00042, **kw):
    """A comb of fine bristles along an edge. P = roots, D = directions."""
    V_, F_ = [], []; n = 0
    for p, d, l in zip(P, D, ln): v, f = tube(p + d * l * np.linspace(0, 1, 5)[:, None] + A([0, -1., 0]) * l * .25 * np.linspace(0, 1, 5)[:, None] ** 2, np.linspace(r0, r0 * .3, 5), 4); V_.append(v); F_.append(f + n); n += len(v)
    v = np.concatenate(V_); B.put(v, np.concatenate(F_), np.broadcast_to((.70, .70, .72), v.shape), .3, .8, st=st(v), **kw)
def paddles(B):
    """A split paddle on both sides of every ring, like a remipede's."""
    g = np.random.default_rng(4)
    for k in range(NS):
        s0 = (k + .55) / NS; hw = half(s0); big = np.interp(s0, [0, .10, .35, .7, 1], [.55, .85, 1., .80, .30]); ph = -k * .62; am = .46
        for sg in (-1, 1):
            h = A([sg * hw * .86, -s0 * LEN, -.012 * hw / .036]); st = lambda v: stroke(v, h, ph, k, am, sg); W = 1. if sg > 0 else -1.; e = h + A([sg * .020, -.005, -.007]) * big; X = spline([h - A([sg * .008, 0, 0]), (h + e) / 2 + A([0, .001, .001]), e], 16); v, f = tube(X, np.interp(np.linspace(0, 1, 16), [0, .6, 1], [.0078, .0062, .0066]) * big, 14); B.put(v, f, mixc(PALE, WINE, .30 * np.ones(len(v))), .22, .95, s0, W * .25, st(v))
            for j, (d, l, w, zz) in enumerate((((sg * 1., -.38, -.10), .088, .0105, .0), ((sg * .92, -.72, -.34), .070, .0088, -.002))):
                l, w = l * big * g.uniform(.94, 1.05), w * big; d = unit(d); v, f, (u, a) = leaf(e - d * .004 + A([0, 0, zz]), d, (0, .35, 1.), l, w, .30, (.55, .62), .02, 54, 17, k * 2 + j, -.07); N = vnorm(v, f); jn = np.exp(-((u - .36) / .016) ** 2) + np.exp(-((u - .68) / .014) ** 2); mid = np.exp(-(a / .14) ** 2); v = v + N * (.0011 * mid * (1 - u) - .0008 * jn)[:, None]; edge_ = ss(.78, .97, np.abs(a)); c = mixc(MILK, PALE, np.clip(.3 + .6 * u, 0, 1)); c = mixc(c, WINE, np.clip(mid * .55 * (1 - .6 * u) + .5 * ss(.9, 1, u), 0, 1)); c = mixc(c, (.80, .78, .78), np.clip(edge_ + jn * .6, 0, 1) * .7); B.put(v, f, c, .18, np.clip(.52 + .4 * edge_ + .4 * mid, 0, 1), s0 + .03 * u, W * np.clip(mid * 1. + edge_ * .8 + .22, 0, 1), st(v))
                G = v.reshape(54, 17, 3); i = np.linspace(9, 52, 26).astype(int); E = np.r_[G[i, 0], G[i, -1]]; Dn = unit_(np.r_[G[i, 0] - G[i, 8], G[i, -1] - G[i, 8]] * .7 / w + d * .8); fringe(E, Dn, l * .17 * g.uniform(.7, 1.1, len(E)) * (1.15 - .4 * np.r_[i, i] / 53), B, g, st, s=s0 + .03, gl=W * .45)
def fan(B):
    """The shrimp's fan tail: five fringed blades."""
    g = np.random.default_rng(5); y0 = -LEN + .004
    for d, l, w, t in (((0, -1, .05), .058, .0115, .004), ((-.42, -1, 0), .066, .0150, .001), ((.42, -1, 0), .066, .0150, .001), ((-.95, -1, -.05), .064, .0145, -.002), ((.95, -1, -.05), .064, .0145, -.002)):
        v, f, (u, a) = leaf((d[0] * .010, y0, t), d, (0, 0, 1), l, w, .22, (.60, .85), .02, 60, 25, int(abs(d[0]) * 9), .05); N = vnorm(v, f); q = a * 5; ray = np.exp(-((q - np.round(q)) / .18) ** 2); v = v + N * (.0006 * ray)[:, None]; c = mixc(mixc(WINE, MILK, ss(0, .45, u)), PALE, u * .6); c = mixc(c, (.78, .74, .74), ray * .35); c = mixc(c, WINE, ss(.80, .97, u) * .6); B.put(v, f, c, .2, np.clip(.62 + .3 * ray + .3 * ss(.3, 0, u), 0, 1), 1., 0.); G = v.reshape(60, 25, 3); i = np.linspace(22, 57, 26).astype(int); E = np.r_[G[i, 0], G[i, -1], G[58, 3:22]]; Dn = unit_(np.r_[(G[i, 0] - G[i, 12]) / w * .5 + unit(d), (G[i, -1] - G[i, 12]) / w * .5 + unit(d), np.tile(unit(d), (19, 1))]); fringe(E, Dn, .011 * g.uniform(.7, 1.1, len(E)), B, g, lambda v: None, s=1.)
def limb(B, X, r, c0, c1, al=.7, joints=(), st=None, seg=16, n=90, squash=1., s=0., gl=0.):
    """A jointed glassy leg or feeler along a curve, swollen at the joints."""
    X = spline(X, n); t = np.linspace(0, 1, n); R = np.interp(t, np.linspace(0, 1, len(r)), r); jn = sum((np.exp(-((t - j) / .016) ** 2) for j in joints), 0 * t); cut = sum((np.exp(-((t - j - .022) / .007) ** 2) for j in joints), 0 * t); v, f = tube(X, R * (1 + .30 * jn - .22 * cut), seg, squash); q = np.r_[np.repeat(t, seg), 0, 1]; j_ = np.r_[np.repeat(jn, seg), 0, 0]; c = mixc(mixc(c0, c1, q), (.74, .70, .70), np.clip(j_, 0, 1) * .6); B.put(v, f, c, .16, np.clip(al + .3 * j_, 0, 1), s, gl, st(v, q) if st else None); return X
def drift(am, ph): return lambda v, q: [np.stack([am * q ** 1.6 * np.sin(ph + w + q * 2), am * .3 * q * np.sin(ph + w), am * .8 * q ** 1.6 * np.sin(ph + w + 1 + q * 2)], -1) for w in (0, np.pi / 2)]
def feelers(B):
    g = np.random.default_rng(8)
    for sg in (-1, 1):
        # long banded feelers, the short forked ones, and the flat scale beside them
        for (p, a, b, e), r, j in (((( .016, .134, -.006), (.050, .215, .012), (.135, .330, .050), (.285, .400, .030)), (.0040, .0021, .0012, .0003), 0), (((.008, .140, -.002), (.022, .205, .022), (.055, .275, .070), (.095, .335, .130)), (.0030, .0013, .0008, .0003), 1), (((.009, .140, -.002), (.030, .195, .008), (.075, .235, .030), (.120, .245, .060)), (.0026, .0012, .0007, .0003), 2)):
            X = spline([A(q) * (sg, 1, 1) for q in (p, a, b, e)], 420); t = np.linspace(0, 1, 420); bead = np.abs(np.sin(t * (130 if j == 0 else 80))) ** .6; v, f = tube(X, np.interp(t, np.linspace(0, 1, 4), r) * (.80 + .28 * bead * ss(.1, .2, t)), 10); q = np.r_[np.repeat(t, 10), 0, 1]; band = ss(.1, .5, np.sin(q * 38)); c = mixc(mixc(WINE, PALE, ss(0, .2, q)), (.34, .07, .14), band * .6); B.put(v, f, c, .2, .92, 0., sg * .35 * (1 - band), drift(.020, j + (sg > 0) * .8)(v, q))
            if j < 2: i = np.linspace(60, 405, 70).astype(int); T = unit_(np.gradient(X, axis=0)); D = unit_(np.cross(T[i], g.normal(0, 1, (len(i), 3))) + T[i] * .5); fringe(X[i], D, .0085 * (1 - .6 * t[i]), B, g, lambda v, q_=np.repeat(t[i], 22): drift(.020, j + (sg > 0) * .8)(v, q_) if len(q_) == len(v) else None, r0=.00022)
        v, f, (u, a) = leaf((sg * .020, .126, -.010), (sg * .35, 1, .02), (0, 0, 1), .048, .0088, .3, (.6, .7), 0, 50, 15, 3); B.put(v, f, mixc(WINE, PALE, ss(0, .5, u)), .2, np.clip(.6 + .4 * ss(.7, 1, np.abs(a)), 0, 1))
        # the remipede's folded grabbing limbs under the chin, then the shrimp's thin glassy legs
        for k in range(3): y = .108 - .018 * k; X = [(sg * .012, y, -.024), (sg * (.030 + .004 * k), y + .020, -.046), (sg * (.034 + .004 * k), y + .050, -.044), (sg * .016, y + .062, -.030)]; limb(B, X, (.0052, .0062, .0042, .0006), WINE, PALE, .85, (.36, .70), drift(.004, k))
        for k in range(4):
            if k == 0 and sg > 0: continue
            y = .066 - .020 * k; a = .55 - .42 * k; X = [(sg * .020, y, -.026), (sg * .060, y + .020 * a, -.022), (sg * (.098 + .006 * k), y + .055 * a, -.052), (sg * (.112 + .006 * k), y + .085 * a, -.105), (sg * (.104 + .005 * k), y + .100 * a, -.138)]; limb(B, X, (.0048, .0040, .0030, .0020, .0005), (.42, .30, .34), (.66, .66, .68), .62, (.28, .52, .80), drift(.007, k + sg))
    # the small claw: a plain shrimp pincer on the left
    limb(B, [(-.020, .085, -.026), (-.055, .110, -.030), (-.072, .150, -.036)], (.0055, .0058, .0062), (.40, .22, .28), PALE, .8, (.5,)); limb(B, [(-.072, .148, -.036), (-.076, .172, -.036), (-.073, .196, -.034), (-.064, .222, -.034)], (.0060, .0098, .0062, .0006), PALE, WINE, .85, ()); limb(B, [(-.066, .186, -.031), (-.056, .204, -.028), (-.059, .222, -.033)], (.0042, .0034, .0005), PALE, WINE, .85, ())
HINGE = A([.082, .168, -.036]); AX_ = unit((.20, 1., .16)); SIDE_ = unit(np.cross(AX_, UP)); SIDE_ = SIDE_ * np.sign(SIDE_[0]); TOP_ = np.cross(SIDE_, AX_); BL = .165; BS = .80; out_ = lambda q: HINGE + BS * (q[:, :1] * SIDE_ + q[:, 1:2] * AX_ + q[:, 2:] * TOP_)   # the bell's own directions: side, along, up
def bell(B):
    """The big claw. Outside: a grown shell with rings, folds and a worn lip, longer underneath (the fixed finger). Inside: hollow and smooth."""
    limb(B, [(.022, .078, -.026), (.050, .105, -.046), (.074, .122, -.056), (.083, .148, -.046), (.083, .174, -.035)], (.0075, .0120, .0095, .0125, .0100), (.30, .10, .17), (.48, .30, .34), 1., (.30, .66), seg=30, n=160)
    m = 168; to = np.linspace(0, 1, 300); ro = np.interp(to, *zip(*((0, .010), (.03, .020), (.09, .0335), (.20, .0420), (.38, .0440), (.58, .0440), (.76, .0480), (.89, .0575), (.965, .0665), (1, .0700)))); from scipy.ndimage import gaussian_filter1d as gf; ro = gf(ro, 7, mode="nearest"); ti = np.linspace(1, .22, 130); ri = np.interp(ti, to, ro) - .0052 * ss(1.0, .97, ti) - .0004; ri = ri * ss(.20, .34, ti) ** .5; lipt = np.linspace(0, np.pi, 14)[1:-1]; t = np.r_[to, 1 + .018 * np.sin(lipt), ti]; r = np.r_[ro, .0700 - .0026 * (1 - np.cos(lipt)), ri]; ins = np.r_[0 * to, .5 + 0 * lipt, 1 + 0 * ti]
    a = np.linspace(0, 2 * np.pi, m, endpoint=False); T_, Q_ = np.meshgrid(t, a, indexing="ij"); R_ = np.broadcast_to(r[:, None], T_.shape); I_ = np.broadcast_to(ins[:, None], T_.shape); dn = np.exp(-((np.angle(np.exp(1j * (Q_ + np.pi / 2)))) / .50) ** 2); reach = ss(.66, 1., T_); x = R_ * np.cos(Q_) * (1 - .10 * np.sin(np.pi * T_)); z = R_ * np.sin(Q_); y = T_ * BL + .088 * dn ** 1.3 * reach ** 1.6; z = z + .030 * dn ** 2 * reach ** 2; x = x * (1 - .55 * dn * reach ** 1.6 * ss(.2, .0, 0 * x)); G = np.stack([x, y, z], -1); n = len(t); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); v = G.reshape(-1, 3); N = vnorm(v, F); k_ = (I_.ravel() == 0); s_ = 1 if (N[k_] * np.c_[v[k_, 0], 0 * v[k_, 0], v[k_, 2]]).sum() > 0 else -1; F = F if s_ > 0 else F[:, ::-1]; N = N * s_
    T_, Q_, ins = T_.ravel(), Q_.ravel(), I_.ravel(); n1, n2, n3 = noise(v, 11, 31, 4), noise(v, 40, 32, 3), noise(v, 120, 33, 2); outs = 1 - ss(0, .5, ins); q = T_ * 15 + .5 * n1; grow = np.abs(np.sin(np.pi * q)) ** 8; bandz = np.exp(-((T_ - .63) / .012) ** 2) + np.exp(-((T_ - .675) / .010) ** 2); ridge = np.exp(-((np.angle(np.exp(1j * (Q_ - np.pi / 2 * 1.))) ) / .10) ** 2) * ss(.1, .25, T_) * ss(.95, .85, T_); wart = ss(.42, .62, noise(v, 52, 35, 2)) * ss(.60, .30, T_); v = v + N * (outs * (.0009 * n1 - .0009 * grow + .0015 * bandz + .0022 * ridge + .0010 * wart + .0004 * n2) + (1 - outs) * .0005 * n1)[:, None]
    c = mixc((.155, .030, .080), (.33, .115, .175), np.clip(.45 + .55 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.52, .40, .42), ss(.50, .95, T_ + .10 * n1) * .75); c = mixc(c, INK, grow * .45 + ss(.2, .0, T_) * .3); c = mixc(c, (.66, .58, .56), np.clip(wart * .55 + bandz * .6 + ridge * .5, 0, 1)); lip = ss(.93, 1.0, T_); c = mixc(c, (.80, .74, .69), lip * (.75 + .2 * n2)); inn = mixc((.10, .035, .070), (.56, .47, .50), ss(.25, 1., T_)); c = mixc(c, inn, ss(.5, 1, ins)); B.put(out_(v), F, c, np.clip(.26 + .14 * n2 + .1 * wart + .1 * n3, .12, .6), 1., 0., 0.)
def thumb():
    """The moving finger, in the hinge's own space (x side, y along, z up). The stub that hangs from it is the clapper."""
    L = []; n = 150; t = np.linspace(0, 1, n); X = spline([(0, -.022, .002), (0, .006, .010), (0, .040, .004), (0, .070, -.020), (0, .086, -.052)], n); from scipy.ndimage import gaussian_filter1d as gf; sm = lambda q, k: gf(q, k, mode="nearest") * ss(1.004, .97, t) ** .5; r = sm(np.interp(t, [0, .10, .30, .7, .93, 1], [.0085, .0150, .0125, .0074, .0030, .0010]), 5); v, f = tube(X, r, 36, .74); N = vnorm(v, f); q = np.r_[np.repeat(t, 36), 0, 1]; n1, n2 = noise(v, 16, 41, 4), noise(v, 50, 42, 3); wart = ss(.42, .62, noise(v, 60, 43, 2)) * ss(.6, .3, q); v = v + N * (.0007 * n1 + .0009 * wart)[:, None]; c = mixc((.20, .045, .10), (.42, .20, .25), np.clip(.5 + .5 * n1, 0, 1)); c = mixc(c, (.78, .72, .68), ss(.55, .95, q)); L.append((v, f, mixc(c, (.64, .56, .55), wart * .5), np.clip(.24 + .14 * n2, .1, .5)))
    Y = spline([(0, .024, .004), (0, .016, -.020), (0, .000, -.042), (0, -.012, -.056)], 80); t = np.linspace(0, 1, 80); v, f = tube(Y, np.interp(t, [0, .25, .5, 1], [.0090, .0058, .0050, .0050]) * ss(1.0, .9, t) + np.sqrt(np.clip(1 - ((t - .80) / .1999) ** 2, 0, 1)) * .0125, 30); q = np.r_[np.repeat(t, 30), 0, 1]; n1 = noise(v, 30, 44, 3); L.append((v, f, mixc(mixc((.40, .20, .25), (.80, .75, .70), ss(.3, .7, q)), (.55, .42, .40), np.clip(n1, 0, 1) * .5), np.full(len(v), .18))); V_, F_, C_ = merge([p[:4] for p in L]); return V_, F_, np.clip(C_, 0, 1), np.concatenate([p[3] for p in L])
def shell(nm, echo=True, alpha=True, bump=.10):
    """Thin wet shell, a little see-through. EchoAt = how far down the body the answer has travelled; EchoSide = 1 right, -1 left."""
    m = mat(nm, attr="Col", sss=.35, coat=.45, spec=.5, alpha="Al" if alpha else None); T = m.node_tree; L = T.links.new; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.010, .004, .005); at = lambda n_: (lambda q: (setattr(q, "attribute_name", n_), q.outputs["Fac"])[1])(T.nodes.new("ShaderNodeAttribute")); L(at("Ro"), I["Roughness"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 420; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .0006; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], I["Normal"])
    for k, x in (("Thin Film Thickness", 300.), ("Thin Film IOR", 1.36)):
        if k in I: I[k].default_value = x
    if echo:
        def M(op, a, b=None, cl=False):
            n = T.nodes.new("ShaderNodeMath"); n.operation = op; n.use_clamp = cl
            for p_, x in zip(n.inputs, (a, b)):
                if x is None: continue
                if hasattr(x, "links"): L(x, p_)
                else: p_.default_value = x
            return n.outputs[0]
        ea, es = T.nodes.new("ShaderNodeValue"), T.nodes.new("ShaderNodeValue"); ea.name, es.name = "EchoAt", "EchoSide"; es.outputs[0].default_value = 1; near = M("SUBTRACT", 1, M("DIVIDE", M("ABSOLUTE", M("SUBTRACT", at("Along"), ea.outputs[0])), .42), True); L(M("MULTIPLY", M("POWER", near, 1.4), M("MULTIPLY", M("MULTIPLY", at("Echo"), es.outputs[0], True), 1.5)), I["Emission Strength"]); I["Emission Color"].default_value = (.06, .42, 1., 1)
        for fr, x in ((1, -.6), (SNAP + 8, -.6), (SNAP + 52, 1.6), (LOOP + 1, 1.6)): ea.outputs[0].default_value = x; ea.outputs[0].keyframe_insert("default_value", frame=fr)
    return m
def shrimp(S, at_=(0, 0, .62)):
    root = bpy.data.objects.new("BellShrimp", None); S.collection.objects.link(root); hd = Lot(); v, f, c, ro = head(); hd.put(v, f, c, ro); hd.make("Head", shell("HeadShell", False, False), root); hd = Lot(); bell(hd); hd.make("Bell", shell("BellShell", False, False), root); b = Lot(); rings(b); b.make("Rings", shell("RingShell", False), root); p = Lot(); paddles(p); fan(p); feelers(p); p.make("Paddles", shell("PaddleShell"), root)
    hi = bpy.data.objects.new("ThumbHinge", None); S.collection.objects.link(hi); hi.parent = root; from mathutils import Matrix; h0 = out_(A([[0, BL * .985, .0665]]))[0]; M_ = np.eye(4); M_[:3, 0], M_[:3, 1], M_[:3, 2], M_[:3, 3] = SIDE_ * BS, AX_ * BS, TOP_ * BS, h0; hi.matrix_local = Matrix(M_.tolist()); v, f, c, ro = thumb(); th = add("Thumb", v, f, bpy.data.materials["BellShell"], c, dict(Ro=ro)); th.parent = hi
    for fr, a in ((1, .0), (18, .0), (48, .98), (SNAP, 1.05), (SNAP + 2, -.05), (SNAP + 4, .03), (SNAP + 7, 0), (LOOP + 1, 0)): th.rotation_euler = (a, 0, 0); th.keyframe_insert("rotation_euler", frame=fr)
    bb, bf, _, _ = ball_mesh((0, 0, 0), .020, (0, 1, 0), 40, 0, .4); bu = add("SnapBubble", bb, bf, mat("SnapLight", (.5, .8, 1), .05, glow=(.45, .78, 1., 7.))); bu.parent = hi; bu.location = (0, .030, -.055)
    for fr, k in ((1, .001), (SNAP + 1, .001), (SNAP + 2, 1.), (SNAP + 4, .55), (SNAP + 6, .001), (LOOP + 1, .001)): bu.scale = (k,) * 3; bu.keyframe_insert("scale", frame=fr)
    for fr in range(1, LOOP + 2, 10): t = (fr - 1) / LOOP * 2 * np.pi; root.location = A(at_) + A([0, 0, .012 * np.sin(t)]); root.rotation_euler = (.10 + .02 * np.sin(t + 1), .05 * np.sin(t), 0); [root.keyframe_insert(k, frame=fr) for k in ("location", "rotation_euler")]
    return root
def dusk(S, k=.11):
    """Far from the hole in the roof: the same cave with most of the daylight gone."""
    for o in S.objects:
        if o.type == "LIGHT": o.data.energy *= k
    for n in S.world.node_tree.nodes:
        if n.type == "BACKGROUND": n.inputs[1].default_value *= k * 1.1
    for m in bpy.data.materials:                                                         # the dancing light on the sand and rock fades too
        if not (m.node_tree and m.name.startswith(("PoolSand", "DrownedRock"))): continue
        T = m.node_tree; b = T.nodes["Principled BSDF"]; e = b.inputs["Emission Strength"]
        if e.links: q = T.nodes.new("ShaderNodeMath"); q.operation = "MULTIPLY"; q.inputs[1].default_value = .07; T.links.new(e.links[0].from_socket, q.inputs[0]); T.links.new(q.outputs[0], e)
        else: e.default_value *= .07
    for nm, at, to, e, z, col in (("DiversLamp", (1.0, .95, 1.55), (.04, 0, .6), 9., .10, (1., .93, .82)), ("ColdEdge", (-.9, -.7, 1.15), (0, -.1, .62), 7., .35, (.45, .85, 1.))):
        l = bpy.data.lights.new(nm, "AREA"); l.energy = e; l.size = z; l.color = col; o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler()
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; underwater(S, lite); cave(lite, lambda p: p[0] > .9 and abs(p[1]) < 1.8); shrimp(S); dusk(S); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.frame_set(SNAP + 24)
    if lite: S.view_settings.exposure = .5; ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.view_settings.exposure = .25; only = [q for q in ("main", "face", "top", "film") if q in sys.argv] or ["main", "face", "top"]
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (.95, .62, .92), (.03, -.10, .60), 42, size, spp, 8.)) for fr in (10, 55, 62, 100)]
    if "main" in only: photo(out, (.84, .74, .86), (.045, -.035, .585), 50, size, spp, 9., (.05, .05, .6))
    if "face" in only: S.frame_set(SNAP - 6); photo(out.replace(".png", "_face.png"), (-.20, .66, .74), (.055, .120, .595), 40, size, spp, 9., (.06, .2, .6))
    if "top" in only: S.frame_set(SNAP + 24); photo(out.replace(".png", "_top.png"), (.34, -.02, 1.55), (.045, -.03, .60), 37, size, spp, 10., (0, -.1, .6))
