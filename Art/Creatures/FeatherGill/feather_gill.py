"""
feather_gill.py  -  Feather-gill serpentfish (floor 4): ribbon eel + sea pen, about 2.8 m long. Ambient, and a place to breathe.
It can lie still in dead water for a week, because the plumes along its whole back do the breathing. They open and close in a slow wave.
Beads of fresh air gather on the plume tips. A diver could take a breath from them (an idea, not in the game yet).
From photos: the ribbon eel's slim gaping jaws, flared nostrils, chin beard, small ringed eye, skin folds running along the body and one long fin; the sea pen's fat quill with two rows of curved leaves, each edged with tiny flower-like mouths.
The body is built straight, then laid along a curve (see lay). Each plume is built upright, then set on the back (see stand). WaveA and WaveB are the breathing.
Metres. y = forwards, z = up.   Run: python3 feather_gill.py <picture or blend> <size> <samples> [main|face|top|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, q)) for q in ("../CenoteBlindray", "../AxolotlRegent")]; from blindray import *; from axolotl_regent import sheet
LOOP = 150; NP = 25; LEN = 2.55                                                              # frames, plumes, body length behind the head
def ground(x, y):
    """Height of the sand, the same sum as in blindray.cave()."""
    P = A([[x, y, 0.]]); w = x * .5 + y * .9 + .5 * noise(P, .4, 34, 3); return float(((.30 * noise(P, .13, 31, 4) + .05 * noise(P, .7, 32, 4)) * ss(.5, 3, np.hypot(x, y)) - .022 * np.abs(np.sin(w * 15)) ** 1.5 + .006 * noise(P, 5, 33, 3))[0])
_Q = [(.50, .54, .60), (.42, .38, .615), (.33, .16, .53), (.24, -.07, .36), (.11, -.27, .175), (-.10, -.41, None), (-.38, -.41, None), (-.63, -.22, None), (-.68, .08, None), (-.47, .32, None), (-.17, .38, None), (.08, .28, None), (.30, .33, None)]
_X = spline([(x, y, z if z is not None else ground(x, y) + .050 - .018 * max(0, k - 7) / 4) for k, (x, y, z) in enumerate(_Q)], 2400); _S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(_X, axis=0), axis=1))]; _k = _S <= LEN + .12; _X, _S = _X[_k], _S[_k]; _T = unit_(np.gradient(_X, axis=0)); _R = unit_(np.cross(-_T, UP)); _U = np.cross(_R, -_T)
if (_U[:, 2] < 0).mean() > .5: _U, _R = -_U, -_R
def _at(Q, s): return np.stack([np.interp(s, _S, Q[:, k]) for k in range(3)], -1)
def lay(v):
    """Lay straight-body points along the resting curve. The head carries straight on."""
    s = np.clip(-v[:, 1], 0, _S[-1]); fr = np.where(v[:, 1] > 0, v[:, 1], 0) + np.where(-v[:, 1] > _S[-1], v[:, 1] + _S[-1], 0); return _at(_X, s) + _at(_R, s) * v[:, :1] + _at(_U, s) * v[:, 2:] - _at(_T, s) * fr[:, None]
def sway_(v, q):
    """The raised neck drifts from side to side, and the head nods. The part on the sand stays still."""
    w = ss(1.05, -.1, -v[:, 1]); D = np.zeros_like(v); D[:, 0] = .034 * w ** 1.5 * np.sin(q); D[:, 2] = .014 * w ** 1.5 * np.sin(q + 1.1); return D
def stand(v, s0, h, tilt=0.):
    """Set something built upright at (0,0,0) onto the back, s0 metres behind the head."""
    s = np.full(len(v), s0); c, n = np.cos(tilt), np.sin(tilt); x, z = v[:, :1] * c + v[:, 2:] * n, -v[:, :1] * n + v[:, 2:] * c; return _at(_X, s) + _at(_R, s) * x - _at(_T, s) * v[:, 1:2] + _at(_U, s) * (z + h)
def rad(s): return np.interp(s, [-.1, 0, .25, .9, 1.6, 2.15, 2.45, 2.56], [.045, .048, .055, .054, .043, .026, .012, .004])
class Lot:
    """Pieces that share one skin: points, faces, colour, roughness, see-through, movement A, movement B (all in their final place)."""
    def __init__(o): o.P = []
    def put(o, w, f, c, ro, al, D): n = len(w); o.P.append((w, np.asarray(f), np.clip(c, 0, 1), *(np.broadcast_to(x, (n,)).astype(float) for x in (ro, al)), *D))
    def laid(o, v, f, c, ro=.3, al=1.): w = lay(v); o.put(w, f, c, ro, al, [lay(v + sway_(v, q)) - w for q in (0, np.pi / 2)])
    def all(o):
        tri = all(p[1].shape[1] == 3 for p in o.P); cat = lambda k: np.concatenate([p[k] for p in o.P])
        if tri: n = np.cumsum([0] + [len(p[0]) for p in o.P]); return cat(0), np.concatenate([p[1] + k for p, k in zip(o.P, n)]), cat(2), cat(3), cat(4), cat(5), cat(6)
        return (*merge([p[:4] for p in o.P]), cat(3), cat(4), cat(5), cat(6))
    def make(o, nm, m):
        v, f, c, ro, al, DA, DB = o.all(); ob = add(nm, v, f, m, c, dict(Ro=ro, Al=al)); ob.shape_key_add(name="Rest")
        for k_, D in enumerate((DA, DB)):
            k = ob.shape_key_add(name="WaveA" if k_ == 0 else "WaveB"); k.slider_min = -1; k.data.foreach_set("co", (v + D).astype(np.float32).ravel())
            for fr in range(1, LOOP + 2, 5): w = (fr - 1) / LOOP * 2 * np.pi; k.value = np.cos(w) if k_ == 0 else -np.sin(w); k.keyframe_insert("value", frame=fr)
        return ob
DEEP, TEAL, JADE, SHELL = (.004, .030, .040), (.008, .115, .135), (.030, .300, .200), (.60, .56, .44); EYE_ = None
def body():
    """Eel, in one piece of clay: a slim deep body, a long beak of a head with the mouth open."""
    global EYE_; C = Clay(); s = [-.06, .10, .35, .7, 1.1, 1.5, 1.85, 2.15, 2.38, 2.55]
    for a, b in zip(s[:-1], s[1:]): C.pill("b", (0, -a, 0), (0, -b, 0), float(rad(a)), float(rad(b)), .03, (1, 0, 0), .74, mirror=0)
    C.pill("h", (0, .02, .003), (0, .085, .010), .047, .036, .03, (1, 0, 0), .80, mirror=0); C.pill("h", (0, .075, .020), (0, .232, .046), .0285, .0105, .022, (1, 0, 0), .86, mirror=0); C.pill("h", (0, .050, -.018), (0, .205, -.060), .0265, .0080, .018, (1, 0, 0), .84, mirror=0); C.ball("h", (.0215, .088, .030), (.017, .020, .013), melt=.012)
    d = unit((.90, .05, .30)); t_ = np.linspace(0, .08, 600)[:, None]; P_ = A([0, .098, .020]) + d * t_; EYE_ = P_[int(np.argmax(C.d(P_) > 0))]
    v, f = C.skin((-.075, -2.62, -.09), (.075, .27, .09), .0026); N = C.normal(v, .002); N = N if (N * (v - v * (0, 1, 0))).sum() > 0 else -N; f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; x, y, z = v.T; ax = np.abs(x); s = -y; r = rad(s); hd = ss(-.02, .09, y)
    th = np.arctan2(ax / .74, z); n1, n2, n3 = noise(v * (1, .5, 1), 5, 3, 4), noise(v, 18, 4, 3), noise(v, 70, 5, 2); q = th * 11 + 2.2 * n1 + 1.1 * np.sin(y * 9) + y * 7; fold = np.abs(np.sin(q)) ** .55; q2 = th * 23 + 3 * n1 - y * 11; fine = np.abs(np.sin(q2)) ** .6; on = ss(.10, .02, y)
    gill = np.exp(-(((y + .060) / .016) ** 2 + ((z + .006) / .0060) ** 2)) * ss(.02, .03, ax); eye = np.exp(-((((v * (1, 1, 1) * np.c_[np.sign(x), 1 + 0 * x, 1 + 0 * x]) - EYE_) / .0105) ** 2).sum(1)); up_ = (.0 + y * .165 + .006); gap = y - .0 ; inside = ss(.085, .11, y) * np.where(z > y * -.045 + .005, ss(.15, -.45, N[:, 2]), ss(-.15, .45, N[:, 2])); lipl = np.exp(-((N[:, 2] + .05) / .16) ** 2) * ss(.10, .13, y)
    v2 = v + N * (-.0013 * (1 - fold) * (on * .8 + .2) - .0006 * (1 - fine) * on - .007 * gill - .0045 * eye + .0016 * n2 * on + .0004 * n3)[:, None]
    bell = ss(.4, -.75, N[:, 2]); c = mixc(DEEP, TEAL, np.clip(.45 + .55 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.010, .060, .190), ss(0, .8, noise(v, 2.2, 8, 3)) * .65); c = mixc(c, (.04, .33, .31), np.clip(1 - fold, 0, 1) ** 1.6 * .75 * on + np.clip(1 - fine, 0, 1) ** 2 * .35 * on); c = mixc(c, mixc((.20, .045, .085), (.46, .22, .22), np.clip(.5 + .6 * n1, 0, 1)), ss(.0, -.75, N[:, 2] + .18 * n2) * .88 * (1 - .35 * (1 - fold))); spk = ss(.50, .66, noise(v, 42, 9, 2)) * ss(.1, .8, N[:, 2] + .4); c = mixc(c, (.13, .50, .36), spk * .6)
    beak = ss(.030, .125, y + .030 * n2 + .020 * n1 - .25 * np.maximum(z - .01, 0)); c = mixc(c, mixc(mixc((.20, .26, .13), (.47, .47, .27), np.clip(.5 + .7 * n2 + .3 * n1, 0, 1)), (.05, .20, .17), np.clip(ss(.2, .9, N[:, 2]) * ss(.19, .05, y) * .8 + ss(.35, .7, noise(v, 30, 12, 3)) * .45 + (1 - fold) * .30 * ss(.16, .05, y), 0, .9)), beak); c = mixc(c, (.34, .085, .115), np.clip(inside, 0, 1) * ss(.10, .13, y) * .85); c = mixc(c, (.70, .66, .48), lipl * .5); c = mixc(c, (.010, .008, .012), np.clip(gill * 1.3, 0, 1)); c = mixc(c, (.015, .030, .030), np.clip(eye * 1.3, 0, .9)); return v2, f, np.clip(c, 0, 1), np.clip(.24 + .10 * n2 + .12 * (1 - fold) * on, .1, .6)
def face(L):
    """Flared nostrils like two little horns of silk, a chin beard, teeth and the small ringed eye."""
    g = np.random.default_rng(3)
    for sg in (-1, 1):
        n, m = 60, 44; u, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(-np.pi * .80, np.pi * .80, m), indexing="ij"); ax_ = spline([(sg * .0055, .222, .050), (sg * .011, .238, .068), (sg * .020, .250, .094), (sg * .036, .258, .122)], n); T = unit_(np.gradient(ax_, axis=0)); e1 = unit_(np.cross(T, A([0, 1., .2]))); e2 = np.cross(T, e1); r = np.interp(u, [0, .25, .6, .85, 1], [.0042, .0050, .0125, .0250, .0330]) * (1 + .13 * np.sin(a * 5 + sg) * u ** 3); G = ax_[:, None] + (e1[:, None] * np.cos(a)[..., None] + e2[:, None] * np.sin(a)[..., None]) * r[..., None] + T[:, None] * (.010 * np.cos(a * 2) * u ** 4)[..., None]; v = G.reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); u, a = u.ravel(), a.ravel(); ray = np.exp(-((a * 4.5 - np.round(a * 4.5)) / .2) ** 2) * ss(.2, .6, u); c = mixc(mixc((.50, .50, .28), (.62, .62, .42), u), (.10, .42, .36), ss(.55, 1., u) * .75); c = mixc(c, (.74, .72, .55), ray * .45 + ss(.96, 1, u) * .5); L.laid(v + vnorm(v, F) * (.0005 * ray)[:, None], F, c, .3, np.clip(1 - .42 * ss(.3, .9, u) + .3 * ray, 0, 1))
        for y0, ln, d in ((.198, .034, (sg * .35, .55, -1)), (.186, .026, (sg * .8, .1, -1)), (.205, .020, (sg * .2, 1., -.5))): p = A([sg * .0035, y0, -.062 + (.205 - y0) * .25]); v, f, (u, w) = leaf(p, unit(d), (0, 1, .4), ln, .0042, .4, (.55, .5), .1, 24, 9, 3, .15); L.laid(v, f, mixc((.45, .46, .25), (.10, .40, .33), ss(.3, 1, u)), .3)
        for k in range(15):
            for up in (1, 0): y = .118 + .0074 * k; zc = (.046 - .0105 - .0 + (y - .232) * .166 - (.232 - y) * .115 * 1.) if up else (-.060 + .0080 + (.205 - y) * .271 + (.205 - y) * .12); x = (.0068 + (.232 - y) * .105) if up else (.0052 + (.205 - y) * .105)
            for up in (1, 0):
                y = .118 + (.0074 if up else .0058) * k; zc = (.0355 - (.232 - y) * .281) if up else (-.052 + (.205 - y) * .391); x = (.0066 + (.232 - y) * .100) if up else (.0050 + (.205 - y) * .100); h = (.0075 if k % 3 else .0115) * g.uniform(.8, 1.15); p = A([sg * x, y, zc]); d = A([sg * .15, -.35, -1. if up else 1.]); X = spline([p - unit(d) * .002, p + unit(d) * h * .5, p + unit(d + A([0, -.35, 0])) * h], 9); v, f = tube(X, np.linspace(.0012, .0002, 9), 7); L.laid(v, f, np.tile((.80, .77, .66), (len(v), 1)), .15)
        e = EYE_ * (sg, 1, 1); fw = unit((sg * .92, .22, .22)); b, bf, t, _ = ball_mesh(e - fw * .0046, .0092, fw, 44, .10, .42); c = mixc((.003, .003, .004), (.24, .19, .05), ss(.60, .68, t)); c = mixc(c, (.03, .16, .15), ss(.72, .84, t)); c = mixc(c, (.015, .03, .035), ss(.98, 1.08, t)); L.laid(b, bf, c, .03)
def fins(L):
    """One long fin down the back, and one under the tail."""
    for top, y0, y1, hh, sd in ((1, .0, -LEN, .050, 21), (0, -1.15, -LEN, .034, 22)):
        n = 900; u = np.linspace(0, 1, n); y = y0 + (y1 - y0) * u; a = np.linspace(0, 1, 30); h = hh * ss(0, .06, u) * (1 - .45 * u) * (1 + .12 * np.sin(u * 60)); z0 = rad(-y) * .93; sgn = 1 if top else -1; G = np.stack([(.010 * np.sin(u * 95 + sd)[:, None] + .005 * np.sin(u * 221)[:, None]) * a ** 2, y[:, None] - .012 * a ** 2, sgn * (z0[:, None] + h[:, None] * a)], -1); v, f, c, ro, mo = sheet(G, sd, "fin"); aa = np.tile(a, n); c = mixc(mixc(DEEP, (.02, .22, .20), aa) + c * .18, (.48, .56, .38), ss(.86, .97, aa) * .8); L.laid(v, f, c, .3, np.clip(1 - .45 * ss(.1, .6, aa) + .4 * ss(.86, .97, aa), 0, 1))
def polyp():
    """One tiny flower-mouth: a short trumpet with six arms. Made once, used thousands of times."""
    v, f = tube(A([[0, 0, z] for z in (-.002, .003, .0062, .0078)]), A([.0009, .0009, .0013, .0022]), 6); L = [(v, f, np.r_[np.repeat([0, .3, .6, .8], 6), 0, .5])]
    for k in range(6): a = k * np.pi / 3; d = A([np.cos(a), np.sin(a), .55]); p, q, (u, w) = leaf(d * (.0018, .0018, 0) + A([0, 0, .0076]), d, (0, 0, 1), .0062, .0009, .2, (.6, .5), 0, 5, 3, k, .2); L.append((p, q, .8 + .2 * u))
    V_, F_, t = merge([(a, b, np.repeat(c[:, None], 3, 1), None) for a, b, c in L]); return V_, F_, t[:, 0]
PL = [(.085 + (LEN - .36) * (k / (NP - 1)) ** 1.04, .36 * np.interp(k / (NP - 1), [0, .10, .30, .62, .86, 1], [.42, .78, 1., .80, .46, .22])) for k in range(NP)]
def plume(k, beads=None):
    """A sea pen: a fat quill, two rows of curved leaves, flower-mouths on their edges. Returns pieces in their own upright space."""
    g = np.random.default_rng(40 + k); ln = PL[k][1]; L = []; X = spline([(0, .004, -.018), (0, 0, ln * .10), (g.normal(0, .012), -ln * .07, ln * .50), (g.normal(0, .02), -ln * .24, ln * .84), (g.normal(0, .02), -ln * .44, ln * 1.02)], 120); s = np.linspace(0, 1, 120); k_ = (ln / .36) ** .6; v, f = tube(X, np.interp(s, [0, .10, .22, .5, .9, 1], [.0120, .0150, .0125, .0090, .0040, .0015]) * k_, 20); q = np.r_[np.repeat(s, 20), 0, 1]; N = vnorm(v, f); n1 = noise(v, 30, k, 3); bump_ = ss(.35, .6, noise(v, 95, k + 3, 2)); v = v + N * (.0007 * n1 + .0009 * bump_)[:, None]; c = mixc(mixc((.20, .055, .12), (.42, .20, .26), np.clip(.5 + .5 * n1, 0, 1)), (.50, .46, .36), ss(.15, .7, q) * .8); L.append((v, f, mixc(c, (.62, .56, .46), bump_ * .5), np.full(len(v), .3), np.ones(len(v)), q))
    T = unit_(np.gradient(X, axis=0)); pv, pf, pt = polyp(); M = 27; PV, PF, PC, PQ, no = [], [], [], [], 0; SD = []
    for sg in (-1, 1):
        for j in range(M):
            t = .15 + .83 * (j + .5 * (sg > 0) * .8) / M; i = int(t * 119); bl = ln * .36 * np.sin(np.pi * (.12 + .80 * ((t - .15) / .85))) ** .8 * g.uniform(.92, 1.08) + .006; fwd = unit(np.cross(T[i], (1., 0, 0))); d = unit(A([sg * 1., 0, 0]) + T[i] * .55 + fwd * .10 * g.normal()); v, f, (u, w) = leaf(X[i] + A([sg, 0, 0]) * .004, d, unit(T[i] * .8 - fwd * .8), bl, bl * .105 + .0024, .75, (.55, .42), .05, 15, 9, j + k, .34); N = vnorm(v, f); rb = np.exp(-(w / .16) ** 2); vein = np.exp(-(((u * 9 + np.abs(w) * 1.3) % 1 - .5) / .16) ** 2); v = v + N * (.0009 * rb + .0004 * vein)[:, None]; n1 = noise(v, 16, k + j, 2); c = mixc((.006, .085, .075), (.014, .300, .165), np.clip(.1 + .9 * u + .3 * n1, 0, 1)); c = mixc(c, (.012, .145, .430), ss(.45, 1., u + .35 * np.abs(w) + .2 * n1) * .62 * g.uniform(.5, 1.2)); c = mixc(c, (.13, .42, .26), rb * .40 * (1 - u) + vein * .30); c = mixc(c, (.25, .50, .40), ss(.82, 1, np.abs(w)) * .40); c = c * g.uniform(.72, 1.15); L.append((v, f, c, np.full(len(v), .46), np.clip(.80 + .2 * rb, 0, 1), np.full(len(v), t)))
            SD.append((v.reshape(15, 9, 3), d, bl, t, c.reshape(15, 9, 3)))
            G = v.reshape(15, 9, 3); Ng = N.reshape(15, 9, 3); np_ = max(3, int(round(6 * (bl / (.36 * .36)) ** .7)))
            for h in range(np_ * 2 + 1):
                a = 14 if h == np_ * 2 else int(4 + 9.5 * (h // 2 + .5) / np_); b = 4 if h == np_ * 2 else (0 if h % 2 else 8); p = G[a, b]; o_ = unit((p - G[max(a - 2, 0), 4]) + 1e-6 + Ng[a, 4] * .008 * np.sign((Ng[a, 4] * T[i]).sum()) + g.normal(0, .004, 3)); e1 = unit(np.cross(o_, (.3, .9, .2))); e2 = np.cross(o_, e1); sc = k_ * g.uniform(.8, 1.15) * 1.15; PV.append(p + sc * (pv[:, :1] * e1 + pv[:, 1:2] * e2 + pv[:, 2:] * o_)); PF.append(pf + no); no += len(pv); PC.append(mixc((.14, .46, .40), (.86, .84, .72), pt)); PQ.append(np.full(len(pv), t))
                if beads is not None and g.random() < .095 * k_ ** 1.5: beads.append((k, p + o_ * .0165 * sc, k_ * g.uniform(.0045, .0105) * (1 if g.random() < .85 else 1.5)))
    BV, BF, BC, nb = [], [], [], 0                                                            # soft barbs along both edges of every leaf
    for G, d, bl, t, cg in SD:
        u_ = np.linspace(.12, .99, 34) * 14; i0 = np.minimum(u_.astype(int), 13); f_ = (u_ - i0)[:, None]
        for e_ in (0, 8): r_ = G[i0, e_] * (1 - f_) + G[i0 + 1, e_] * f_; md = G[i0, 4] * (1 - f_) + G[i0 + 1, 4] * f_; o_ = unit_(unit_(r_ - md + 1e-9) * .8 + d * .75 + g.normal(0, .12, (34, 3))); h = (bl * .085 + .0022) * g.uniform(.7, 1.2, (34, 1)); sd = unit_(np.cross(o_, g.normal(0, 1, (34, 3)))) * .00042; q_ = np.stack([r_ - sd, r_ + sd, r_ + o_ * h * .6 + sd * .8 - d * 0, r_ + o_ * h * .6 - sd * .8, r_ + o_ * h + d * h * .25 + sd * .2, r_ + o_ * h + d * h * .25 - sd * .2], 1).reshape(-1, 3); b0 = np.arange(34)[:, None] * 6 + nb; BV.append(q_); BF.append(np.r_[b0 + A([0, 1, 2, 3]), b0 + A([3, 2, 4, 5])].astype(int)); BC.append(np.repeat(mixc(cg[i0, e_] * 1.2, (.30, .62, .50), .35 * np.ones(34)), 6, 0)); nb += len(q_)
    v = np.concatenate(BV); L.append((v, np.concatenate(BF), np.concatenate(BC), np.full(len(v), .5), np.ones(len(v)), np.zeros(len(v)))); v = np.concatenate(PV); L.append((v, np.concatenate(PF), np.concatenate(PC), np.full(len(v), .3), np.ones(len(v)), np.concatenate(PQ))); return L
TILT = [.16 * (-1) ** k * (1 if k % 3 else .4) for k in range(NP)]
def breathe(v, k):
    """The plume opens wide and lifts, then folds back. Each one is a little later than the one before, so the breath runs down the back."""
    ln = PL[k][1]; z = np.clip(v[:, 2] / ln, 0, 1.2); ph = -k * .50; out = []
    for q in (0, np.pi / 2): b = np.sin(ph + q); D = np.zeros_like(v); D[:, 0] = v[:, 0] * .17 * b * ss(0, .2, z) + .012 * z ** 1.6 * np.sin(ph * .7 + q + 1); D[:, 1] = -.085 * ln * z ** 1.7 * np.sin(ph + q + .5) + .10 * np.abs(v[:, 0]) * b; D[:, 2] = np.abs(v[:, 0]) * .26 * b * ss(0, .2, z); out.append(D)
    return out
def put_plume(L, k, v, f, c, ro, al):
    s0 = PL[k][0]; h = float(rad(s0)) * .86; w = stand(v, s0, h, TILT[k]); b = A([[0, -s0, h]]); B = breathe(v, k); L.put(w, f, c, ro, al, [stand(v + B[i], s0, h, TILT[k]) - w + (lay(b + sway_(b, q)) - lay(b)) for i, q in enumerate((0, np.pi / 2))])
def skin(nm, alpha=False, film=420., bump=.12, coat=.4):
    m = mat(nm, attr="Col", sss=.22, coat=coat, spec=.5, alpha="Al" if alpha else None); T = m.node_tree; L = T.links.new; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.012, .010, .008); q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; L(q.outputs["Fac"], I["Roughness"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 260; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .001; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], I["Normal"])
    for k, x in (("Thin Film Thickness", film), ("Thin Film IOR", 1.45)):
        if k in I: I[k].default_value = x
    return m
def air():
    """A bead of air under water: clear in the middle, silver at the edge."""
    m = bpy.data.materials.new("AirBead"); m.use_nodes = True; T = m.node_tree; L = T.links.new; T.nodes.remove(T.nodes["Principled BSDF"]); N_ = lambda k: T.nodes.new("ShaderNode" + k); g, t, x, w, r, e, a = N_("BsdfGlossy"), N_("BsdfTransparent"), N_("MixShader"), N_("LayerWeight"), N_("ValToRGB"), N_("Emission"), N_("AddShader"); g.inputs["Roughness"].default_value = .03; g.inputs["Color"].default_value = (.92, 1, 1, 1); w.inputs[0].default_value = .5; r.color_ramp.elements[0].position = .25; r.color_ramp.elements[0].color = (.30,) * 3 + (1,); r.color_ramp.elements[1].position = .60; r.color_ramp.elements[1].color = (.95,) * 3 + (1,); e.inputs[0].default_value = (.55, .95, 1, 1); e.inputs[1].default_value = .22; L(w.outputs["Facing"], r.inputs[0]); L(r.outputs[0], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(g.outputs[0], a.inputs[0]); L(e.outputs[0], a.inputs[1]); L(a.outputs[0], x.inputs[2]); L(x.outputs[0], T.nodes["Material Output"].inputs["Surface"]); return m
def serpent(S):
    b = Lot(); b.laid(*body()); b.make("Body", skin("SerpentSkin")); h = Lot(); face(h); fins(h); h.make("FaceAndFins", skin("SerpentFin", True)); p = Lot(); bd = []
    for k in range(NP): [put_plume(p, k, *q[:5]) for q in plume(k, bd)]
    p.make("Plumes", skin("PlumeSkin", True, 480., .10, .06)); a = Lot(); sv, sf, _, _ = ball_mesh((0, 0, 0), 1., (0, 1, 0), 14, 0, .4)
    for k, c, r in bd: put_plume(a, k, c + sv * r * (1, 1, .93), sf, np.ones((len(sv), 3)), .05, 1.)
    am = air(); a.make("AirBeads", am); g = np.random.default_rng(7); print("beads", len(bd))
    for i in range(16):                                                                  # a few let go and rise
        k = int(g.integers(2, 17)); s0, ln = PL[k]; p0 = stand(A([[g.normal(0, .05), -.05, ln * 1.02]]), s0, .05)[0]; r = g.uniform(.007, .014); o = add("RisingAir", sv * (1, 1, .85), sf, am, np.ones((len(sv), 3))); off = int(g.integers(0, LOOP))
        for fr in range(1 - LOOP, 2 * LOOP + 2, 10): t = ((fr + off) % LOOP) / LOOP; o.location = p0 + A([.02 * np.sin(t * 19 + i), .02 * np.cos(t * 15 + i), 1.1 * t ** 1.25]); sc = r * ss(0, .06, t) * ss(1, .93, t) + 1e-4; o.scale = (sc,) * 3; [o.keyframe_insert(c_, frame=fr) for c_ in ("location", "scale")]
def dim(S, k=.62):
    """Still, dead water: less daylight than by the opening."""
    for o in S.objects:
        if o.type == "LIGHT": o.data.energy *= k
    for m in bpy.data.materials:
        if m.node_tree and m.name.startswith(("PoolSand", "DrownedRock")): T = m.node_tree; e = T.nodes["Principled BSDF"].inputs["Emission Strength"]; q = T.nodes.new("ShaderNodeMath"); q.operation = "MULTIPLY"; q.inputs[1].default_value = .35; T.links.new(e.links[0].from_socket, q.inputs[0]); T.links.new(q.outputs[0], e)
    l = bpy.data.lights.new("OpenWater", "AREA"); l.energy = 46; l.size = 1.6; l.color = (.80, .97, 1.); o = bpy.data.objects.new("OpenWater", l); S.collection.objects.link(o); o.location = (2.4, 1.0, 2.4); o.rotation_euler = (V((0, .1, .3)) - V(o.location)).to_track_quat("-Z", "Y").to_euler()
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; underwater(S, lite); cave(lite, lambda p: np.hypot(p[0], p[1]) < 2.9 or (p[0] > 0 and p[1] > -.5 and np.hypot(p[0], p[1]) < 6)); serpent(S); dim(S); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.frame_set(12)
    for a_ in bpy.data.materials:
        ad = a_.node_tree.animation_data if a_.node_tree else None
        if ad and ad.action and a_.name.startswith(("PoolSand", "DrownedRock")): vo = [n for n in a_.node_tree.nodes if n.type == "TEX_VORONOI" and n.voronoi_dimensions == "4D"][0]; a_.node_tree.animation_data_clear(); [(setattr(vo.inputs["W"], "default_value", w), vo.inputs["W"].keyframe_insert("default_value", frame=fr)) for fr, w in ((1, 0), (76, .7), (151, 0))]
    if lite: S.view_settings.exposure = .5; ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.view_settings.exposure = .25; S.render.use_persistent_data = False; only = [q for q in ("main", "face", "top", "film") if q in sys.argv] or ["main", "face", "top"]
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (2.0, 1.75, 1.10), (-.045, -.03, .345), 58, size, spp, 9.)) for fr in (1, 38, 75, 112)]
    if "main" in only: photo(out, (2.0, 1.75, 1.10), (-.045, -.03, .345), 58, size, spp, 9., (.3, .3, .5))
    if "face" in only: photo(out.replace(".png", "_face.png"), (1.34, 1.02, .78), (.47, .48, .66), 50, size, spp, 9., (.45, .5, .7))
    if "top" in only: photo(out.replace(".png", "_top.png"), (.35, .75, 2.6), (-.08, .05, .2), 42, size, spp, 10., (0, 0, .2))
