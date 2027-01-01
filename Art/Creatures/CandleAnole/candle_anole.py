"""
candle_anole.py  -  Candle anole: knight anole + firefly, just over a metre long with its tail. Light.
It opens the fan under its throat and the fan is lit from inside, like paper round a candle. It flashes a pattern, and another one answers. They argue all night.
From photos: the knight anole's wedge head and bony brow, cobbled scales with dark skin showing between them, the eye in a scaly turret, cream stripes under the eye and over the shoulder, long toes with pads, and the fan that swings out on a rod of bone.
From the firefly: ridged wing cases along the back with clear wings folded under them, and a lamp of five pale rings at the end of the tail.
Shapes: Fan (0 = folded, 1 = open), Bob (the nod), Cases (the wing cases lift), Breath. The light is a number in the material called Pulse.
Metres. y = towards the head, z = away from the bark, and the branch lies along y with its top at z = 0.   Run: python3 candle_anole.py <picture or blend> <size> <samples> [main|face|fan|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../Engine")); from outdoors import *
LOOP = 240; RB = .165; UP = A([0, 0, 1.])
un = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
def grid(n, m, closed=False):
    i = np.arange(n * m).reshape(n, m)
    if closed: j = np.roll(i, -1, 1); return np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def merge(L):
    V_, F_, n = [], [], 0
    for q in L: V_.append(q[0]); F_.append(np.asarray(q[1]) + n); n += len(q[0])
    return np.concatenate(V_), np.concatenate(F_), np.concatenate([q[2] for q in L])
# ---- where everything is
HB = A([.012, .292, .168]); HF = unit((.13, .985, -.10)); HS = unit(np.cross(HF, UP)); HU = np.cross(HS, HF)
hw = lambda p: HB + A(p)[..., :1] * HS + A(p)[..., 1:2] * HF + A(p)[..., 2:3] * HU                 # head ruler to world
hl = lambda P: np.stack([(P - HB) @ HS, (P - HB) @ HF, (P - HB) @ HU], -1)
SPINE = spline([(0, -.03, .046), (0, .05, .052), (.002, .14, .066), (.004, .215, .092), (.008, .262, .130), tuple(hw((0, .010, .0)))], 60)
TAIL = spline([(0, .00, .046), (.004, -.09, .030), (.030, -.20, .014), (.085, -.32, -.010), (.145, -.43, -.060), (.200, -.53, -.105), (.262, -.60, -.095), (.300, -.625, -.040), (.300, -.600, .010)], 150)
on_bark = lambda a, y, h=0.: A([np.sin(a) * (RB + h), y, np.cos(a) * (RB + h) - RB])
FEET = []                                                                                 # hip, knee, ankle, and the way the toes spread: angle round the branch, y
for sg in (-1, 1): FEET += [(sg, "hand", A([sg * .028, .222, .078]), A([sg * .088, .182 + .02 * sg, .052]), (sg * .46, .258 + .022 * sg), .95), (sg, "foot", A([sg * .024, .008, .042]), A([sg * .092, .070 - .02 * sg, .030]), (sg * .55, -.030 - .03 * sg), 1.2)]
def toes(sg, a0, y0, k, kind):
    """Five long toes that lie on the bark. Returns their paths, and where each pad sits."""
    L = []; fan_ = (-62, -28, 2, 30, 66) if kind == "hand" else (-50, -18, 8, 34, 88); ln = (.030, .040, .046, .042, .028) if kind == "hand" else (.030, .044, .058, .066, .034)
    for an, l_ in zip(fan_, ln):
        t = np.radians(an); P = []
        for q in np.linspace(0, 1, 7): s = l_ * k * q; w = t + .25 * np.sin(an) * q; h = .0068 + .0045 * np.sin(np.pi * q) * (1 - .3 * q) - .0035 * q; P.append(on_bark(a0 + (np.sin(w) * s * -sg * -1) / RB, y0 + np.cos(w) * s, h))
        L.append(A(P))
    return L
def clay():
    C = Clay(); P = lambda a, b, ra, rb, m=.02, sq=(1, 0, 0), k=1.: C.pill("b", a, b, ra, rb, m, sq, k, mirror=0); Bl = lambda c, r, ax=(0, 1, 0), m=.02, side=(1, 0, 0): C.ball("b", c, r, ax, side, m, mirror=0)
    s = np.linspace(0, 1, 60); r = np.interp(s, [0, .12, .35, .58, .76, .90, 1], [.0285, .034, .0415, .0420, .0330, .0300, .0290])
    for i in range(0, 59, 4): j = min(i + 4, 59); P(SPINE[i], SPINE[j], r[i], r[j], .014, (1, 0, 0), .84)
    t = np.linspace(0, 1, 150); rt = np.interp(t, [0, .06, .2, .45, .75, .865, .93, .985, 1], [.0300, .0250, .0165, .0100, .0056, .0054, .0098, .0078, .0040])
    for i in range(0, 149, 4): j = min(i + 4, 149); P(TAIL[i], TAIL[j], rt[i], rt[j], .006 if i > 8 else .016)
    for sg, kind, H, K, (a0, y0), k in FEET:
        An = on_bark(a0, y0, .0105); th = .0150 if kind == "hand" else .0190; M = H * .5 + K * .5 + A([0, 0, .006]); P(H, M, th * 1.15, th, .016); P(M, K, th, th * .66, .010); Bl(K, (.0105 * (1.1 if kind == "foot" else .95),) * 3, m=.008); C_ = K * .6 + An * .4 + A([sg * .004, 0, .003]); P(K, C_, th * .66, th * .60, .008); P(C_, An, th * .60, .0068, .008); Bl(An, (.0125, .0105, .0062), (0, 1, 0), .007, unit(np.cross(unit(An + A([0, 0, RB]) - (0, An[1], 0)), (0, 1, 0))))
        for T in toes(sg, a0, y0, k, kind):
            n_ = un(T * (1, 0, 1) + A([0, 0, RB])); rr = [.0052, .0042, .0040, .0048, .0060, .0052, .0030]
            for i in range(6): P(T[i], T[i + 1], rr[i], rr[i + 1], .0022, n_[i], .66)
    Hp = lambda a, b, ra, rb, m=.010, sq=None, k=1.: P(hw(a), hw(b), ra, rb, m, HU if sq is None else sq, k); Hb = lambda c, r, m=.008: C.ball("b", hw(c), r, HF, HS, m, mirror=0)
    Hp((0, -.006, .004), (0, .060, .004), .0320, .0255, .012, None, .90); Hp((0, .055, .002), (0, .122, -.006), .0240, .0105, .010, None, .72); Hp((0, .060, -.012), (0, .126, -.0135), .0190, .0088, .006, None, .60)
    Hp((0, -.022, .020), (0, .030, .024), .0140, .0120, .014); Hp((0, -.022, .020), (0, .215 - .292, -.02), .012, .016, .02)                            # the bony casque at the back, running down into the neck
    for s_ in (-1, 1):
        Hp((s_ * .019, .004, -.012), (s_ * .0135, .066, -.014), .0165, .0115, .010); Hp((s_ * .0115, .072, .0085), (s_ * .0060, .117, -.001), .0055, .0040, .006); Hp((s_ * .0150, .018, .0250), (s_ * .0130, .070, .0180), .0055, .0050, .008); Hb((s_ * .0245, .047, .0050), (.0170, .0120, .0160), .0028); Hb((s_ * .018, -.010, -.014), (.016, .012, .017), .012)
    return C
EYE = (.0245, .047, .0050); EYD = lambda s_: unit(HS * s_ * .93 + HF * .30 + HU * .10)
def cells(P, size, seed=1):
    """One dot per scale, evenly spread, with the spacing changing smoothly from place to place."""
    g = np.random.default_rng(seed); i = g.permutation(len(P))[:min(len(P), 230000)]; Q, r = P[i], size[i]; T = cKDTree(Q); dead = np.zeros(len(Q), bool); keep = []
    for j in range(len(Q)):
        if dead[j]: continue
        keep.append(j); dead[T.query_ball_point(Q[j], r[j])] = True
    return Q[keep], r[keep]
def mouthline(h): return -.0120 + .0022 * np.sin(np.clip(h[:, 1], 0, .13) * 42) - .0035 * ss(.035, .0, h[:, 1])
def body():
    C = clay(); al = A([q[3:9] for q in C.q]); lo = np.minimum(al[:, :3], np.where(A([q[0] for q in C.q])[:, None] == 1, al[:, :3], al[:, 3:])).min(0) - .045; hi = np.maximum(al[:, :3], np.where(A([q[0] for q in C.q])[:, None] == 1, al[:, :3], al[:, 3:])).max(0) + .045
    v, f = C.skin(lo, hi, .00100); N = C.normal(v, .0008); f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; h = hl(v); ish = ss(-.012, .012, h[:, 1]) * (np.abs(h[:, 0]) < .06) * (h[:, 2] > -.05); ish = ish * (v[:, 2] > .09); ds, js = cKDTree(SPINE).query(v); dt, jt = cKDTree(TAIL).query(v); tail = (dt < ds) & (v[:, 1] < .01); tt = jt / 149. * tail
    Fp = np.concatenate([np.stack([K * (1 - q) + on_bark(a0, y0, .01) * q for q in np.linspace(0, 1, 12)]) for _, _, H, K, (a0, y0), _ in FEET] + [np.stack([H * (1 - q) + K * q for q in np.linspace(.45, 1, 8)]) for _, _, H, K, _, _ in FEET] + [T for sg, kd, _, _, (a0, y0), k in FEET for T in toes(sg, a0, y0, k, kd)]); dl = cKDTree(Fp).query(v)[0]; limb = ss(.034, .016, dl) * (1 - ish) * (1 - tail); bark_d = np.hypot(v[:, 0], v[:, 2] + RB) - RB; toe = ss(.020, .010, bark_d) * limb
    ed = np.minimum(*[np.linalg.norm((h - A(EYE) * (s_, 1, 1)) / (.0180, .0140, .0172), axis=1) for s_ in (-1, 1)]); tur = ss(1.12, .96, ed) * ish * ss(.010, .016, np.abs(h[:, 0])); snout = ss(.03, .09, h[:, 1]) * ish; top = ss(.004, .014, h[:, 2]) * ish
    size = .0041 - .0008 * limb - .0008 * toe; size = size * (1 - ish) + ish * (.0040 + .0026 * top * (1 - snout * .4) + .0010 * snout); size = size * (1 - tur) + tur * .0021; size = np.where(tail, np.interp(tt, [0, .2, .8, 1], [.0042, .0040, .0032, .0028]), size); throat = ss(-.014, -.026, h[:, 2]) * ish; size = size * (1 - .35 * throat)
    Q, r = cells(v, size); d, j = cKDTree(Q).query(v, 3); own = j[:, 0]; e = (d[:, 1] - d[:, 0]) / r[own]; e3 = (d[:, 2] - d[:, 0]) / r[own]; dome = ss(.0, .34, e) * (.80 + .20 * ss(0, .5, e3)); print("scales", len(Q), "points", len(v), flush=True)
    belly = ss(-.25, -.75, N[:, 2]) * (1 - tail) * (1 - limb); hgt = size * (.24 - .08 * ish - .05 * belly + .05 * tur); ml = mouthline(h); groove = np.exp(-((h[:, 2] - ml) / .0011) ** 2) * ish * ss(.000, .010, h[:, 1]); gape = ss(-.0012, .0012, h[:, 2] - ml)
    op = np.zeros(len(v)); 
    for s_ in (-1, 1): c0 = hw(A(EYE) * (s_, 1, 1)); dd = EYD(s_); q = v - c0; along = q @ dd; off = np.linalg.norm(q - along[:, None] * dd, axis=1); op = np.maximum(op, ss(.0070, .0058, off) * (along > .005) * (h[:, 0] * s_ > 0))
    ear = np.exp(-(np.minimum(*[np.linalg.norm((h - A([s_ * .0300, -.004, -.006])) * (.3, 1, .8), axis=1) for s_ in (-1, 1)]) / .0034) ** 2); nos = np.exp(-(np.minimum(*[np.linalg.norm(h - A([s_ * .0062, .121, .0015]), axis=1) for s_ in (-1, 1)]) / .0016) ** 2); n1, n2, n3 = noise(v, 7, 3, 4), noise(v, 32, 4, 3), noise(v, 190, 5, 2)
    tfold = tur * (.5 + .5 * np.sin(ed * 30)); rings = np.where(tail & (tt > .865), np.abs(np.sin((tt - .865) / .135 * np.pi * 5)) ** .5, 1.); lamp = ss(.862, .872, tt); cr = np.exp(-(((v - SPINE[js])[:, 0]) / .0038) ** 2) * ss(.3, .8, N[:, 2]) * (1 - ish)
    v2 = v + N * ((dome - .55) * hgt * (1 - op) * (1 - .75 * lamp) + .00022 * n3 * dome - .0022 * groove - .0042 * op - .0030 * ear - .0016 * nos - .0016 * lamp * (1 - rings) + .0006 * n2 - .0006 * tfold)[:, None]
    # every scale has one colour of its own, read at its middle, as on the real animal
    g = np.random.default_rng(8); k = len(Q); tone = g.normal(0, 1, k); hq = hl(Q); qi = cKDTree(v).query(Q)[1]; q1, q2, q3 = noise(Q, 5, 11, 3), noise(Q, 15, 12, 3), noise(Q, 38, 13, 2); I, Tu, Lm, To, Bl_, Tl, Ttt = ish[qi], tur[qi], limb[qi], toe[qi], belly[qi], tail[qi], tt[qi]; NZ = N[qi]
    c = mixc((.018, .165, .030), (.085, .330, .040), np.clip(.45 + .40 * q1 + .16 * tone, 0, 1)); c = mixc(c, (.012, .190, .135), np.clip(ss(.12, .25, Q[:, 1]) * ss(.62, .2, I) * ss(-.3, .6, NZ[:, 2] + .5 * q2) * .8, 0, 1)); c = mixc(c, (.42, .44, .045), ss(.62, .78, q3 + .35 * q2) * (1 - I) * ss(-.3, .2, NZ[:, 2]) * .9); c = mixc(c, (.30, .40, .25), Bl_ * .85)
    sh = np.abs((Q[:, 2] - .092) + .55 * (Q[:, 1] - .205)) / .0075; stripe = ss(1.15, .85, sh + .18 * q3) * ss(.160, .172, Q[:, 1]) * ss(.262, .250, Q[:, 1]) * (np.abs(Q[:, 0]) > .018) * (1 - I) * (1 - Lm); c = mixc(c, (.66, .68, .44), stripe * .95)
    fc = mixc((.020, .185, .060), (.060, .330, .120), np.clip(.5 + .35 * q2 + .16 * tone, 0, 1)); fc = mixc(fc, (.30, .40, .050), np.clip(ss(.05, .13, hq[:, 1]) * .55 + .25 * q2, 0, .8)); br = np.abs(hq[:, 2] - (-.0055 - .05 * (hq[:, 1] - .05))) / .0054; under = ss(1.15, .8, br + .15 * q3) * ss(-.012, -.002, hq[:, 1]) * ss(.112, .09, hq[:, 1]) * (np.abs(hq[:, 0]) > .012); fc = mixc(fc, (.68, .68, .36), under * .95); fc = mixc(fc, (.035, .030, .020), ss(.52, .66, q3 + .25 * tone) * ss(-.004, .010, hq[:, 2]) * .85); fc = mixc(fc, (.44, .52, .34), ss(-.016, -.030, hq[:, 2]) * .8); c = mixc(c, fc, I)
    c = mixc(c, mixc((.045, .030, .024), (.26, .44, .36), (q3 * 1.4 + .8 * tone > .25).astype(float)), Tu); c = mixc(c, mixc(c, (.14, .17, .030), .7 * np.ones(k)), To); c = np.where(Tl[:, None], mixc(c, (.20, .20, .045), np.clip(ss(.35, .75, Ttt) * .8 + .5 * ss(.2, .8, np.sin(Ttt * 46)) * ss(.1, .3, Ttt), 0, .9)), c)
    sk_ = mixc((.006, .020, .012), (.020, .050, .026), np.clip(.5 + n2, 0, 1)); c2 = mixc(sk_, c[own] * (1 + .10 * n3)[:, None], ss(.06, .24, e)); c2 = mixc(c2, (.010, .010, .008), np.clip(groove * .9 + ear * 1.2 + nos + op * 1.1, 0, 1)); c2 = mixc(c2, mixc((.10, .12, .035), (.50, .60, .24), rings), lamp * .95); c2 = np.clip(c2, 0, 1)
    ro = np.clip(.44 - .10 * ss(.1, .4, e) + .06 * n2 + .1 * limb, .2, .8); return v2, f, N, c2, ro, lamp * (.05 + .95 * np.clip(rings, 0, 1) ** 2.2) * (.55 + .45 * np.clip(.5 + noise(v, 120, 77, 3), 0, 1)), dict(ish=ish, limb=limb, toe=toe, tail=tail, tt=tt)
def eyes():
    L = []
    for s_ in (-1, 1):
        dd = EYD(s_); c0 = hw(A(EYE) * (s_, 1, 1)) + dd * .0032; p, f, t, ph = ball_mesh(c0, .0080, dd, 60, 0, .4); c = mixc((.003, .002, .002), (.34, .25, .10), ss(.36, .40, t)); c = mixc(c, (.075, .032, .018), ss(.42, .50, t)); c = c * (1 + .35 * np.sin(ph * 31) * np.sin(ph * 12 + 1) * ss(.4, .6, t))[:, None]; c = mixc(c, (.010, .006, .005), ss(.78, .9, t)); L.append((p, f, np.clip(c, 0, 1)))
        p, f, t, ph = ball_mesh(c0, .00792, dd, 40, 0, .4)
        u = np.linspace(0, 2 * np.pi, 60, endpoint=False); e1 = unit(HF - (HF @ dd) * dd); e2 = np.cross(dd, e1); ring_ = c0 + dd * .0058 + (e1 * np.cos(u)[:, None] * .0066 + e2 * np.sin(u)[:, None] * .0057); cl = np.r_[ring_, ring_[:1]]; rv, rf = tube(cl, .0009, 8); L.append((rv, rf, mixc((.05, .035, .028), (.30, .46, .38), ss(-.2, .5, noise(rv, 300, 5, 2)))))
    return merge(L)
def claws():
    L = []
    for sg, kd, _, _, (a0, y0), k in FEET:
        for T in toes(sg, a0, y0, k, kd): d = unit(T[-1] - T[-2]); n_ = unit(T[-1] * (1, 0, 1) + A([0, 0, RB])); q = np.linspace(0, 1, 9)[:, None]; X = T[-1] - d * .001 + d * .0105 * q + n_ * (.0022 * np.sin(q * 2.8) - .0038 * q ** 2); v, f = tube(X, .0017 * (1 - q[:, 0] ** 1.5 * .93), 8); L.append((v, f, np.tile((.035, .026, .018), (len(v), 1))))
    return merge(L)
def crest():
    """Small teeth along the neck and back, tallest behind the head."""
    L = []; g = np.random.default_rng(5); P = np.r_[[hw((0, y_, z_)) for y_, z_ in ((-.016, .034), (-.030, .030))], SPINE[::-1][6:]]; X = spline(P, 300); S_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]; r = np.interp(np.linspace(0, 1, 300), [0, .2, .45, .75, 1], [.0, .031, .041, .038, .029])
    for s in np.arange(.004, S_[-1] - .02, .0062): i = int(np.searchsorted(S_, s)); t = unit(X[min(i + 2, 299)] - X[max(i - 2, 0)]); n_ = unit(np.cross(HS, t)); n_ = n_ * np.sign(n_[2]); h = .0072 * (1 - .55 * ss(0, .22, s)) * g.uniform(.8, 1.2); b = X[i] + n_ * (r[i] - .0015); q = np.linspace(0, 1, 7)[:, None]; v, f = tube(b + n_ * h * q + t * (h * .55 * q ** 1.6) * -1 * np.sign(t[1]), .0026 * (1 - q[:, 0]) ** .8 + .0002, 8, .55, up=t); L.append((v, f, mixc((.030, .190, .090), (.42, .52, .26), np.r_[np.repeat(q[:, 0], 8), 0, 1])))
    return merge(L)
def fan():
    """The throat fan, open. A thin skin with rows of small scales, folds where it packs away, and the lamp inside. Returns points, faces, colour, glow, and the folded points."""
    n, m = 300, 210; u, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij"); R0 = spline([tuple(hw((0, .100, -.0185))), tuple(hw((0, .050, -.0235))), tuple(hw((0, .004, -.0285))), (.006, .262, .102), (.003, .236, .064)], n); C0 = R0.mean(0) ; al = np.radians(np.interp(u, [0, .25, .5, .75, 1], [2, -40, -72, -102, -128])); dp = .118 * np.sin(np.pi * np.clip(u * .93 + .045, 0, 1) ** .88) ** .55; fd = A([0, 1, 0.]) + HF * .0; D = np.stack([0 * al, np.cos(al), np.sin(al)], -1); ax = R0[:, None] + D * (dp * a ** .92)[..., None]
    fold = (.0032 * np.sin(u * 62 + 1.2 * np.sin(a * 5)) * np.sin(np.pi * np.clip(a, 0, 1)) ** .7 + .0065 * np.sin(u * 7 + a * 3) * a) * (1 - .35 * a); P = ax + HS * fold[..., None]; row = a * 13 + .35 * np.sin(u * 9); k = np.round(row); off = (k % 2) * .5; sp = 42 * (1 - .25 * a) ; s = u * sp + off; i = np.round(s); dr = np.hypot((s - i) * 1.35, (row - k) * 2.3); sc = ss(.44, .26, dr) * ss(.0, .05, a); v = P.reshape(-1, 3); F = grid(n, m); N = vnorm(v, F); u_, a_ = u.ravel(), a.ravel(); sc = sc.ravel(); v = v + HS * (.0011 * sc)[:, None]
    n1, n2 = noise(np.c_[u_ * 1.2, a_, 0 * u_], 2.2, 21, 4), noise(np.c_[u_ * 3, a_ * 2, 0 * u_], 5., 22, 3); vein = ss(.16, .0, np.abs(noise(np.c_[u_ * 5 - a_ * .6, a_ * 1.1, 0 * u_], 1.1, 23, 3))) * ss(.95, .5, a_); rim = ss(.945, .985, a_)
    c = mixc((.50, .60, .24), (.66, .72, .38), np.clip(.5 + .6 * n1, 0, 1)); c = mixc(c, (.28, .42, .12), vein * .5); c = mixc(c, mixc((.30, .42, .18), (.74, .80, .56), ss(.2, .9, a_)), sc * .8); c = mixc(c, (.70, .76, .50), rim * .8)
    cell = np.exp(-((row.ravel() - np.floor(row.ravel()) - .5) / .30) ** 2); core = np.exp(-(((u_ - .46) / .30) ** 2 + ((a_ - .50) / .38) ** 2)); gl = (.10 + .95 * core) * (.45 + .55 * cell) * (1 - .62 * sc) * (1 - .55 * vein) * (1 + .22 * n2) * (1 - .6 * rim); gl = np.clip(gl, 0, 1.3); c = mixc(mixc((.10, .34, .05), (.62, .80, .20), np.clip(core * 1.15, 0, 1)), c, .35 * np.ones(len(v))); c = mixc(c, (.16, .34, .08), vein * .5); c = mixc(c, (.62, .72, .40), sc * .35 + rim * .5)
    fo = R0[:, None] + D * (dp * .030 * a)[..., None] + HS * (.0032 * np.sin(a * 24 + u * 8) * np.sin(np.pi * u) ** .5)[..., None] + HU * (.0035 + .0025 * a)[..., None]; return v, F, np.clip(c, 0, 1), gl, fo.reshape(-1, 3), R0
def cases():
    """The firefly's wing cases, one each side of the crest, and clear wings folded underneath. Returns closed points, open points, colours."""
    C = clay(); out = []; n, m = 150, 54; tp = lambda y: np.interp(y, SPINE[:, 1], SPINE[:, 2]); rr = lambda y: np.interp(y, [-.03, .03, .09, .15, .20, .24], [.0285, .036, .0415, .0420, .036, .0305])
    for sg in (-1, 1):
        for wing_ in (0, 1):
            y1, y0 = (.208, .004) if not wing_ else (.200, -.030); u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij"); y = y1 + (y0 - y1) * u; en = np.sqrt(np.clip(1 - u ** 7, 0, 1)) * (.62 + .38 * ss(0, .30, u)); th0, th1 = .13, .13 + (1.20 if not wing_ else 1.0) * en; th = th0 * (1 + 2.2 * u ** 9) + (th1 - th0) * w; lift_ = .0042 if not wing_ else .0020; R = rr(y) + lift_ + .0030 * np.sin(np.pi * w) * (1 - wing_); x = sg * np.sin(th) * R * .86; z = tp(y) + np.cos(th) * R; P = np.stack([x, y, z], -1).reshape(-1, 3); F = grid(n, m); N = vnorm(P, F); F = F if N[:, 2].mean() > 0 else F[:, ::-1]; N = vnorm(P, F); uu, ww = u.ravel(), w.ravel(); want = .0030 + (.0032 * np.sin(np.pi * ww) ** .6 + .0016 * (1 - uu) if not wing_ else 0 * ww)
            for _ in range(6): P = P + C.normal(P, .002) * (want - C.d(P))[:, None] * .8       # laid on the real skin, so nothing sinks in
            if not wing_: ri = np.abs(np.sin(ww * np.pi * 5)) ** 3 * ss(0, .1, uu) * ss(1, .88, uu); pit = ss(.35, .6, noise(P, 210, 31, 2)); edge_ = np.maximum(ss(.90, .97, ww), ss(.06, .02, ww)); P = P + N * (.0011 * ri - .0006 * pit + .0010 * edge_)[:, None]; n1 = noise(P, 24, 32, 4); c = mixc((.010, .012, .010), (.040, .048, .030), np.clip(.45 + .5 * n1 + .25 * ri, 0, 1)); c = mixc(c, (.46, .52, .22), edge_ * .85); c = mixc(c, (.34, .42, .16), ss(.16, .05, uu) * ss(.2, .5, ww) * .8); al = np.ones(len(P))
            else: P = P + N * (.0006 * np.sin(ww * 30 + uu * 8))[:, None]; ve = np.maximum(np.exp(-((np.sin(ww * 9 + uu * 2)) / .10) ** 2), np.exp(-((np.sin(uu * 21 + ww * 5)) / .06) ** 2) * .6); c = mixc((.30, .33, .28), (.06, .05, .03), ve); al = .22 + .6 * ve
            hinge = A([sg * .010, .205, tp(.205) + .040]); ax_ = unit((.05 * sg, .55, .8)); an = sg * np.radians(21 if not wing_ else 13); rot = np.array(Matrix.Rotation(an, 3, V(ax_)) @ Matrix.Rotation(np.radians(-13 if not wing_ else -8), 3, "X")); O = (P - hinge) @ rot.T + hinge; out.append((P, F, np.clip(c, 0, 1), al, O, wing_))
    return out
def bob(v):
    """A nod: the front of the body rises on its arms. The toes stay where they are."""
    h = np.hypot(v[:, 0], v[:, 2] + RB) - RB; w = ss(.03, .27, v[:, 1]) * ss(.012, .075, h); d = v - A([0, .03, .04]); return np.stack([0 * w, -d[:, 2] * .16 * w, d[:, 1] * .16 * w], 1)
FANK = ((1, 0), (10, 0), (22, 1), (116, 1), (130, 0), (176, 0), (188, 1), (222, 1), (236, 0), (241, 0)); PULK = [(1, .0), (20, .05)] + [q for t in (28, 42, 56) for q in ((t - 4, .12), (t, 1.), (t + 7, .22))] + [(80, .35), (108, .45), (124, .0), (182, .05)] + [(190, .12), (196, 1.), (214, .55), (232, 0.), (241, 0.)]
FANK2 = ((1, 0), (86, 0), (98, 1), (170, 1), (184, 0), (241, 0)); PULK2 = [(1, 0), (94, .05)] + [q for t, L in ((104, 18), (132, 6), (146, 6), (160, 6)) for q in ((t - 4, .12), (t, 1.), (t + L, .22))] + [(182, 0), (241, 0)]
def skinmat(nm, glow=None, alpha=False, sss=.12, rough=True, coat=.25):
    m = mat(nm, attr="Col", sss=sss, coat=coat, spec=.5, alpha="Al" if alpha else None); T = m.node_tree; L = T.links.new; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.004, .007, .003)
    if rough: q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; L(q.outputs["Fac"], I["Roughness"])
    if glow: q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Glow"; p = T.nodes.new("ShaderNodeValue"); p.name = p.label = "Pulse"; x = T.nodes.new("ShaderNodeMath"); x.operation = "MULTIPLY"; L(q.outputs["Fac"], x.inputs[0]); L(p.outputs[0], x.inputs[1]); y = T.nodes.new("ShaderNodeMath"); y.operation = "MULTIPLY"; y.inputs[1].default_value = glow[3]; L(x.outputs[0], y.inputs[0]); L(y.outputs[0], I["Emission Strength"]); I["Emission Color"].default_value = (*glow[:3], 1)
    return m
def pulse(m, K): p = m.node_tree.nodes["Pulse"].outputs[0]; [(setattr(p, "default_value", x), p.keyframe_insert("default_value", frame=f)) for f, x in K]
def keys(o, nm, D, K): k = o.shape_key_add(name=nm); v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", v); k.data.foreach_set("co", (v.reshape(-1, 3) + D).astype(np.float32).ravel()); [(setattr(k, "value", float(x)), k.keyframe_insert("value", frame=f)) for f, x in K]
def bobk(P): return [(1, 0)] + [q for f, x in P if x == 1. for q in ((f - 5, 0), (f, 1), (f + 6, .15))] + [(241, 0)]
def anole(S, parts_, nm, col, FK, PK):
    root = bpy.data.objects.new(nm, None); S.collection.objects.link(root); sk = skinmat(nm + "Skin", (*col, .75)); BK = bobk(PK); pulse(sk, PK); o_ = []
    def put(n_, v, f, c, m, ro=.35, gl=None, al=None): o = add(nm + n_, v, f, m, c, dict(Ro=np.broadcast_to(ro, (len(v),)).astype(float), Glow=np.zeros(len(v)) if gl is None else gl, **({} if al is None else {"Al": al}))); o.parent = root; o.shape_key_add(name="Rest"); keys(o, "Bob", bob(v), BK); o_.append(o); return o
    v, f, N, c, ro, gl, W = parts_["body"]; o = put("Body", v, f, c, sk, ro, gl); br = np.exp(-((v[:, 1] - .13) / .055) ** 2) * ss(.03, .05, v[:, 2]) * (1 - W["limb"]); keys(o, "Breath", N * (br * .0030)[:, None], [(1 + 24 * i, i % 2) for i in range(11)])
    put("Crest", *parts_["crest"], sk, .4); put("Claws", *parts_["claws"], sk, .25); put("Eyes", *parts_["eyes"], skinmat(nm + "Eye", None, False, 0, True, 1.), .06)
    fm = skinmat(nm + "Fan", (*col, 1.35), False, .1, False, 0); fm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .42; T = fm.node_tree; I_ = T.nodes['Principled BSDF'].inputs; mx = T.nodes.new('ShaderNodeMixRGB'); mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; bw = T.nodes.new('ShaderNodeRGBToBW'); src = I_['Base Color'].links[0].from_socket; T.links.new(src, bw.inputs[0]); T.links.new(bw.outputs[0] if col[2] > .5 else src, mx.inputs[1]); mx.inputs[2].default_value = (*(1.9 * A(col) ** .6), 1); T.links.new(mx.outputs[0], I_['Emission Color']); through(fm, .45, (.9, 1.25, .5) if col[2] < .5 else (.35, .9, 1.4)); pulse(fm, PK); v, f, c, gl, fo, R0 = parts_["fan"]; o = put("Fan", fo, f, c, fm, .4, gl); keys(o, "Fan", v - fo, FK); w_ = bob(v) - bob(fo); 
    cm = skinmat(nm + "Case", None, False, 0, False, .6); cm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .26; wm = skinmat(nm + "Wing", None, True, 0, False, 0); wm.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .15
    for i, (P, F, c, al, O, w) in enumerate(parts_["cases"]): o = put(("Case", "Wing")[w] + str(i // 2), P, F, c, wm if w else cm, .25, None, al); keys(o, "Cases", O - P, [(f_, x * .8) for f_, x in FK])
    for i, (sd, e) in enumerate(((-1, .30), (1, .30))):                                    # what the fan throws on the bark, the throat and the arms
        l = bpy.data.lights.new(nm + "FanLight", "POINT"); l.color = col; l.shadow_soft_size = .03; o = bpy.data.objects.new(nm + "FanLight", l); S.collection.objects.link(o); o.parent = root; o.location = tuple(v[len(v) // 2] * 0 + parts_["fan"][0].mean(0) + HS * sd * .035); o.visible_camera = False; [(setattr(l, "energy", e * x), l.keyframe_insert("energy", frame=f_)) for f_, x in PK]
    l = bpy.data.lights.new(nm + 'TailLight', 'POINT'); l.color = col; l.shadow_soft_size = .012; o = bpy.data.objects.new(nm + 'TailLight', l); S.collection.objects.link(o); o.parent = root; o.location = tuple(TAIL[138] + A([.022, .012, .012])); o.visible_camera = False; [(setattr(l, 'energy', .035 * x), l.keyframe_insert('energy', frame=f_)) for f_, x in PK]
    return root
def branch(L0, L1, seed, R=RB, knot=()):
    """Old bark that has cracked into small plates, with crusts of lichen and moss on top."""
    g = np.random.default_rng(seed); na = 900; ny = int((L1 - L0) / .0022); y, a = np.meshgrid(np.linspace(L0, L1, ny), np.linspace(-np.pi, np.pi, na, endpoint=False), indexing="ij"); U = np.stack([np.cos(a) * R, y, np.sin(a) * R], -1).reshape(-1, 3); w = .010 * np.stack([noise(U, 12, seed + q, 3) for q in range(3)], 1); k = int((L1 - L0) * 2 * np.pi * R / (.021 * .030)); pa, py = g.uniform(-np.pi, np.pi, k), g.uniform(L0, L1, k); Q = np.stack([np.cos(pa) * R, py, np.sin(pa) * R], 1); d, j = cKDTree(Q * (1, .66, 1)).query((U + w) * (1, .66, 1), 2); e = d[:, 1] - d[:, 0]; cr = np.exp(-(e / .0016) ** 1.3) * ss(-.6, .1, noise(U, 9, seed + 5, 3)); pl = g.normal(0, 1, k)[j[:, 0]]; n1, n2, n3 = noise(U, 4, seed + 6, 4), noise(U, 26, seed + 7, 4), noise(U, 95, seed + 8, 3); flat = np.exp(-((a.ravel() - np.pi / 2) / 1.0) ** 2) * ss(-.15, -.05, y.ravel()) * ss(.50, .36, y.ravel()); h = .0020 * pl * .5 + .0035 * n2 + .0012 * n3 - .0085 * cr + .010 * n1 * (1 - flat) - .004; r = R + h; r = np.minimum(r, R + .0015 + .03 * (1 - flat)); v = np.stack([np.cos(a.ravel()) * r, y.ravel(), np.sin(a.ravel()) * r - RB], 1); f = grid(ny, na, True); N = vnorm(v, f); f = f if (N * (v + (0, 0, RB)) * (1, 0, 1)).sum() > 0 else f[:, ::-1]; N = vnorm(v, f)
    c = mixc((.060, .042, .030), (.185, .140, .105), np.clip(.5 + .22 * pl + .35 * n2 + .2 * n3, 0, 1)); c = mixc(c, (.012, .009, .007), np.clip(cr * 1.1, 0, 1)); li = ss(.34, .46, noise(U, 9, seed + 9, 4) + .12 * n3); c = mixc(c, mixc((.20, .25, .19), (.42, .47, .38), np.clip(.5 + .8 * n3, 0, 1)), li * .9); mo = ss(.15, .5, noise(U, 5, seed + 10, 4) + .5 * N[:, 2] - .35) * (1 - .6 * flat); c = mixc(c, (.030, .060, .012), mo * .8); return v, f, np.clip(c, 0, 1), N, mo
def forest(S, lite):
    """Dusk: a cold sky low between trunks, leaves out of focus, and far-off sparks of others arguing."""
    g = np.random.default_rng(14); bm = mat("FarBark", (.020, .018, .016), .9); L = []
    for i in range(20): d = g.uniform(3.4, 12); a = g.uniform(-1.2, 1.2); x, y = .3 + d * np.sin(a), d * np.cos(a) + .5; X = spline([(x, y, -4), (x + g.normal(0, .2), y, 0), (x + g.normal(0, .5), y, 5)], 30); L.append((*tube(X, np.linspace(1.2, .8, 30) * g.uniform(.07, .24) * (1 + d / 12), 14), ))
    v, f = join(L); add("FarTrunks", v, f, bm); lv, lf, (u, w) = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), .16, .045, .4, (.7, .7), .05, 12, 7, 1, -.2); lc = mixc((.03, .09, .02), (.09, .18, .035), u); k = 260 if lite else 900; P = np.c_[g.uniform(-2.6, 2.8, k), g.uniform(1.0, 6.5, k), g.uniform(-1.6, 2.4, k)]; R_ = np.stack([np.array(Matrix.Rotation(g.uniform(0, 6.3), 3, "Z") @ Matrix.Rotation(g.normal(0, .8), 3, "X")) for _ in range(k)]); scatter("FarLeaves", lv, lf, lc, P, R_, g.uniform(.7, 1.9, k), g.uniform(.5, 1.3, (k, 1)) * A([[1, 1, 1]]), through(mat("FarLeaf", rough=.4, attr="Col"), .3))
    sv, sf = ball_mesh((0, 0, 0), 1., (0, 1, 0), 10, 0, .4)[:2]; n = 34; gm = mat("FarSpark", (.1, .3, .1), glow=(.45, 1., .28, 26)); scatter("FarSparks", sv, sf, np.ones((len(sv), 3)), np.c_[g.uniform(-3, 3.2, n), g.uniform(2.5, 9, n), g.uniform(-1.6, 2., n)], np.repeat(np.eye(3)[None], n, 0), g.uniform(.006, .013, n), np.ones((n, 3)), gm)
CAMA = None
def scene(S, lite):
    for o in list(S.objects):
        if o.type == "LIGHT": o.data.energy *= .0
    for n in S.world.node_tree.nodes:
        if n.type == "BACKGROUND": [S.world.node_tree.links.remove(l) for l in list(n.inputs[0].links)]; n.inputs[0].default_value = (.045, .085, .135, 1); n.inputs[1].default_value = .34
    P_ = dict(body=body(), eyes=eyes(), claws=claws(), crest=crest(), fan=fan(), cases=cases()); a = anole(S, P_, "CandleAnole", (.42, 1., .20), FANK, PULK); v, f, c, N, mo = branch(-.95, 1.35, 3); bk = mat("OldBark", rough=.85, attr="Col", bump=.3, scale=500); b = add("Branch", v, f, bk, c); g = np.random.default_rng(6); k = 9000 if lite else 30000; i = g.choice(len(v), k, p=mo / mo.sum()); p = Pelt(); p.grow(v[i], N[i], g.normal(0, 1, (k, 3)), g.uniform(.004, .011, k), mixc((.030, .070, .010), (.10, .17, .030), g.random(k)), .0004, lift=1.3, curl=.35, k=4, clump=.4, rng=g); q0 = set(S.objects); p.make(mat("Moss", rough=.7, attr="Col")); hr = [o for o in S.objects if o not in q0]
    def place(obs, at, tilt, roll, yaw=0.):
        M = Matrix.Translation(at) @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Rotation(tilt, 4, "X") @ Matrix.Rotation(roll, 4, "Y")
        for o in obs: o.matrix_world = M @ o.matrix_world if o.type != "EMPTY" else M
        return M
    MA = place([a, b] + hr, (0, 0, 0), np.radians(30), np.radians(24), np.radians(-90)); 
    b2 = anole(S, P_, "CandleAnswer", (.10, .70, 1.), FANK2, PULK2); v, f, c, N, mo = branch(-1.1, 1.9, 17); bb = add("Branch2", v, f, bk, c); MB = place([b2, bb], (.98, .40, .345), np.radians(20), np.radians(-16), np.radians(90)); forest(S, lite)
    for nm, at, to, e, z, col in (("Moon", (-.5, -1.3, 1.9), (.1, 0, .15), 26., .9, (.62, .80, 1.)), ("SkyRim", (.5, 1.5, 1.2), (.1, 0, .1), 16., 1.2, (.45, .72, 1.)), ("LowDusk", (-1.6, .4, .1), (.1, 0, .1), 5., .8, (.80, .72, .95))): l = bpy.data.lights.new(nm, "AREA"); l.energy = e; l.size = z; l.color = col; o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler()
    return MA, MB
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "face", "fan", "film", "back", "tail", "shut") if q in sys.argv] or ["main", "face", "fan"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=5, sun=(46, 222), grass=0, litter=20, lite=lite); S = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.startswith(("Soil", "Litter", "Twigs", "Pebbles", "Under", "Far")): bpy.data.objects.remove(o)
    MA, MB = scene(S, lite); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.render.use_persistent_data = False; S.frame_set(42); S.cycles.max_bounces = 5
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    S.view_settings.exposure = .55; size = (int(1300 * z), int(1000 * z)); w = lambda p: tuple(MA @ V(tuple(p))); hd = w(hw((0, .05, 0))); fc = w(hw((0, .03, -.06)))
    if "main" in only: S.frame_set(104); photo(out, (.38, -1.42, .30), (.44, 0, .155), 38, size, spp, 2.0, hd); S.frame_set(42)
    if "face" in only: photo(out.replace(".png", "_face.png"), tuple(A(hd) + A([.11, -.38, .08])), tuple(A(hd) + A([.022, 0, -.012])), 62, size, spp, 9., tuple(A(hd) + A([0, -.03, 0])))
    if "fan" in only: photo(out.replace(".png", "_fan.png"), tuple(A(fc) + A([.06, -.62, .10])), tuple(A(fc) + A([-.03, 0, 0])), 55, size, spp, 5.6, fc)
    if "shut" in only: S.frame_set(4); photo(out.replace(".png", "_shut.png"), tuple(w((.40, .02, .42))), tuple(w((.02, .09, .05))), 50, size, spp, 8.); S.frame_set(42)
    if "tail" in only: photo(out.replace(".png", "_tail.png"), tuple(w((.66, -.74, .10))), tuple(w((.25, -.56, -.05))), 48, size, spp, 8., tuple(w((.28, -.6, -.03))))
    if "back" in only: photo(out.replace(".png", "_back.png"), tuple(w((.34, -.10, .62))), tuple(w((0, .05, .04))), 50, size, spp, 8.)
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (.34, -1.55, .34), (.42, 0, .14), 38, size, spp, 2.0, hd)) for fr in (4, 42, 108, 198)]
