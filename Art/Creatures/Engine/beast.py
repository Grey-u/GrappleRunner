"""
beast.py  -  the animal sculptor
================================================================================
Every four-legged animal has the same bones and muscles in different sizes. This file knows that plan once: spine, ribs,
shoulder, elbow, wrist, hip, knee, hock, and the muscles that lie over them. A species (see species_*.py) only gives its
proportions, its colours and its one strange idea.
Metres. x = sideways, y = forwards, z = up. Muscles are written for one side and mirrored.
"""
import numpy as np, ctypes, os, subprocess
A = np.array; H = os.path.dirname(os.path.abspath(__file__)); SO = "/tmp/sp/field.so"
if not os.path.exists(SO): os.makedirs("/tmp/sp", exist_ok=True); subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", "-o", SO, H + "/field.c", "-lm"])
LIB = ctypes.CDLL(SO); unit = lambda v: A(v, float) / (np.linalg.norm(v) + 1e-9); fp = lambda a: a.ctypes.data_as(ctypes.c_void_p)
class Clay:
    """A list of muscles. pill = tapered limb from a to b; ball = squashed ball. bone = which joint it moves with. Fur lies from a to b."""
    def __init__(o): o.q, o.bone, o.lay = [], [], []
    def pill(o, bone, a, b, ra, rb, melt=.05, sq=(1, 0, 0), k=1., cut=0, mirror=1, lay=None): s = unit(sq); o.q.append([0, cut, melt, *a, *b, ra, rb, *s, k, mirror, 1]); o.bone.append(bone); o.lay.append(unit(A(b, float) - A(a, float)) if lay is None else unit(lay)); return o
    def ball(o, bone, c, r, axis=(0, 1, 0), side=(1, 0, 0), melt=.05, cut=0, mirror=1, lay=(0, -1, 0)): u = unit(axis); s = A(side, float); s = unit(s - (s @ u) * u); o.q.append([1, cut, melt, *c, *u, r[0], r[1], *s, 1, mirror, r[2]]); o.bone.append(bone); o.lay.append(unit(lay)); return o
    def d(o, P, who=False):
        P = np.ascontiguousarray(P, np.float32); Q = A(o.q, np.float32); out = np.empty(len(P), np.float32); w = np.empty(len(P), np.int32) if who else None; LIB.field(fp(P), ctypes.c_long(len(P)), fp(np.ascontiguousarray(Q)), len(Q), fp(out), fp(w) if who else None); return (out, w) if who else out
    def normal(o, P, e=.002): g = np.stack([o.d(P + np.eye(3)[k] * e) - o.d(P - np.eye(3)[k] * e) for k in range(3)], 1); return g / (np.linalg.norm(g, axis=1, keepdims=True) + 1e-9)
    def skin(o, lo, hi, step, extra=None):
        """Finds the surface: a coarse look first, then a close look only where the skin is."""
        from skimage.measure import marching_cubes
        B = 12; n = np.ceil((A(hi) - A(lo)) / step / B).astype(int); D = np.full(n * B, .2, np.float32); g = np.stack(np.meshgrid(*[np.arange(k) for k in n], indexing="ij"), -1).reshape(-1, 3); c = A(lo) + (g + .5) * B * step; d = o.d(c); R = B * step * 1.25 + .03; near = np.abs(d) < R
        for q in g[~near & (d < 0)]: D[tuple(slice(k * B, k * B + B) for k in q)] = -.2
        off = np.stack(np.meshgrid(*[np.arange(B)] * 3, indexing="ij"), -1).reshape(-1, 3)
        for i in range(0, near.sum(), 400):
            t = g[near][i:i + 400]; P = (A(lo) + (t[:, None] * B + off[None]) * step).reshape(-1, 3); v = o.d(P); v = v + extra(P) if extra else v; v = v.reshape(len(t), B, B, B)
            for q, w in zip(t, v): D[tuple(slice(k * B, k * B + B) for k in q)] = w
        v, f, _, _ = marching_cubes(D, 0, spacing=(step,) * 3); return v + A(lo), f[:, ::-1]
def smooth(v, f, k=3):
    e = np.unique(np.sort(np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]], 1), axis=0); n = len(v); dg = np.bincount(e.ravel(), minlength=n)[:, None]
    for _ in range(k):
        for lam in (.5, -.52): s = np.stack([np.bincount(e[:, 0], v[e[:, 1], c], n) + np.bincount(e[:, 1], v[e[:, 0], c], n) for c in range(3)], 1); v = v + lam * (s / np.maximum(dg, 1) - v)
    return v

def quadruped(s):
    """Lay out bones and muscles. s = the species' numbers. Returns the clay, the joints and the head frame."""
    g = lambda k, d: s.get(k, d); L, hs, hh = s["L"], s["hs"], s["hh"]; w, dp = s["w"], s["deep"]; t = g("limb", 1.) * hs; hoof = s["foot"] == "hoof"; y0, y1 = L / 2, -L / 2; C = Clay(); J = {}; m = g("melt", 1.) * hs * .055
    lg = 1 + (g("cannon", 1.) - 1) * .75                                                   # thick-ankled animals are thick above the ankle too
    zs, zh = hs - dp * .50, hh - dp * .46; belly = g("belly", 1.); arch = g("arch", 0.); sag = lambda f: arch * 4 * f * (1 - f)
    # spine, ribs, belly
    T = [(y1 - .02 * L, zh, .80), (y1 + .22 * L, zh * .97 + zs * .03 + sag(.25), .84), (0, (zh + zs) / 2 + sag(.5), .93), (y0 - .22 * L, zs + sag(.75) * .6, 1.0), (y0 + .04 * L, zs + .01, .90)]; bn = ["hips", "spine1", "spine2", "chest", "chest"]
    for i in range(4): a, b = T[i + 1], T[i]; f = belly if i in (1, 2) else 1; C.pill(bn[i], (0, a[0], a[1] - (f - 1) * dp * .3), (0, b[0], b[1] - (f - 1) * dp * .3), dp / 2 * a[2] * (1 + (f - 1) * .6), dp / 2 * b[2] * (1 + (f - 1) * .6), m * 1.6, (1, 0, 0), w / dp * 2 * (1 + (f - 1) * .8), mirror=0)
    C.pill("chest", (0, y0 - .30 * L, hs - .035 * hs), (0, y1 + .1 * L, hh - .03 * hs + 0), .045 * t, .035 * t, m * 1.3, mirror=0)                             # the ridge of the back
    if g("hump", 0): C.ball("chest", (0, y0 - .10 * L, hs + g("hump", 0) * .3), (.30 * L, .10 * hs, g("hump", 0)), melt=m * 2, mirror=0)
    # front leg
    wr, el = (.40, .60) if hoof else (.17 if g("plant", 0) == 0 else .10, .50); fx = w * g("stance", .80); S0, SJ, E, W, F = A([w * g("scap", .62), y0 - .10 * L, hs * .93]), A([w * .84, y0 + .10 * L, hs * .66]), A([w * .86, y0 - .03 * L, hs * el]), A([fx, y0 + .025 * L, hs * wr]), A([fx, y0 + (.03 if hoof else .045) * L, hs * (.075 if hoof else .055)])
    J.update({"scapula": (S0, SJ), "upperarm": (SJ, E), "forearm": (E, W), "hand": (W, F)})
    C.pill("scapula", S0, SJ, .060 * t, .085 * t, m * 1.4, (1, 0, 0), .62); C.pill("upperarm", SJ, E, .088 * t, .066 * t, m); C.pill("upperarm", S0 + (.0, -.03 * L, -.10 * hs), E + (0, -.02 * L, .02 * hs), .070 * t, .050 * t, m * 1.3, (1, 0, 0), .60)            # shoulder blade, upper arm, triceps
    C.ball("chest", (w * .30, y0 + .07 * L, zs - .12 * dp), (.17 * dp, .13 * dp, .26 * dp), (0, 1, 0), melt=m * 2.2); C.pill("forearm", E + (0, 0, .01), (E * .45 + W * .55), .060 * t, .040 * t * lg, m * .7); C.pill("forearm", E * .5 + W * .5, W, .040 * t * lg, .030 * t * lg, m * .6); C.ball("forearm", E * .72 + W * .28 + (.012 * t, .012 * t, 0), (.13 * t, .040 * t, .046 * t), W - E, melt=m * .7, lay=W - E); C.pill("hand", W, F, .031 * t * g("cannon", 1.), .028 * t * g("cannon", 1.), m * .35); C.ball("hand", W + (0, .004 * t, 0), (.036 * t,) * 3, melt=m * .3, lay=(0, 0, -1))
    # hind leg
    hk = .45 if hoof else .24 if g("plant", 0) == 0 else .12; hx = w * g("stance", .80); P0, K, Hk, R = A([w * .55, y1 + .02 * L, hh * .84]), A([w * .96, y1 + .15 * L, hh * .55]), A([hx, y1 - (.13 if g("plant", 0) == 0 else .06) * L, hh * hk]), A([hx, y1 - (.095 if hoof else .02) * L, hh * (.075 if hoof else .055)])
    J.update({"thigh": (P0, K), "shin": (K, Hk), "foot": (Hk, R)}); C.pill("thigh", P0, K, .125 * t, .080 * t, m * 1.5, (1, 0, 0), .72); C.pill("thigh", P0 + (0, -.09 * L, -.04 * hh), K * .55 + Hk * .45 + (0, 0, .05 * hh), .100 * t, .046 * t, m * 1.6, (1, 0, 0), .62); C.ball("hips", (w * .50, y1 - .04 * L, hh * .86), (.14 * L, .30 * w, .12 * hh), melt=m * 1.6)
    C.pill("shin", K + (0, 0, .01), K * .45 + Hk * .55, .066 * t, .040 * t * lg, m * .8); C.pill("shin", K * .5 + Hk * .5, Hk, .040 * t * lg, .028 * t * lg, m * .5); C.pill("shin", K * .45 + Hk * .55 + (0, -.035 * t, .01), Hk + (0, -.012 * t, .01), .018 * t, .015 * t, m * .5); C.ball("foot", Hk + (0, -.006 * t, .004 * t), (.038 * t, .026 * t, .036 * t), (0, 1, 0), melt=m * .4, lay=(0, 0, -1)); C.pill("foot", Hk, R, .032 * t * g("cannon", 1.), .029 * t * g("cannon", 1.), m * .35)
    # feet
    fs = g("feet", 1.) * hs; parts = []
    for nm, Q in (("hand", F), ("foot", R)):
        if hoof:
            C.ball(nm, Q + (0, .006 * fs, .012 * fs), (.034 * fs,) * 3, melt=.02 * fs, lay=(0, 0, -1)); C.pill(nm, Q, (Q[0], Q[1] + .045 * fs, .050 * fs), .029 * fs, .028 * fs, .02 * fs); parts += [("hoof", nm, A([Q[0] + o_ * .017 * fs, Q[1] + .060 * fs, 0]), fs) for o_ in (-1, 1)]
        else:
            C.ball(nm, (Q[0], Q[1] + .020 * fs, .036 * fs), (.070 * fs, .052 * fs, .038 * fs), melt=.03 * fs)
            for i, tx in enumerate((-.039, -.014, .013, .037)): fy = .072 - abs(i - 1.5) * .009; C.ball(nm, (Q[0] + tx * fs, Q[1] + fy * fs, .025 * fs), (.034 * fs, .0165 * fs, .024 * fs), (tx * 2, 1, 0), melt=.010 * fs); parts.append(("claw", nm, A([Q[0] + tx * 1.12 * fs, Q[1] + (fy + .028) * fs, .024 * fs]), fs))
    # neck and head
    nl, na, nt = s["neck"] * hs, np.radians(s["neckup"]), g("neckthick", 1.) * hs; N0 = A([0, y0 + .02 * L, zs + .14 * dp]); N2 = N0 + A([0, np.cos(na), np.sin(na)]) * nl; N1 = (N0 + N2) / 2 + A([0, -.02, .02]) * nl; C.pill("neck", N1, N0 + (0, -.02, -.02 * hs), .098 * nt, .150 * nt, m * 1.8, (1, 0, 0), .80, mirror=0); C.pill("neck", N2, N1, .082 * nt, .098 * nt, m * 1.4, (1, 0, 0), .82, mirror=0); C.pill("neck", N2 + (0, -.03 * hs, .02 * hs), (0, y0 - .16 * L, hs * .955), .055 * nt, .060 * nt, m * 1.8, (1, 0, 0), .7, mirror=0); C.pill("neck", N2 + (0, .02 * hs, -.03 * hs), (0, y0 + .12 * L, zs - .02 * dp), .050 * nt, .075 * nt, m * 1.8, (1, 0, 0), .8, mirror=0); J["neck"] = (N0, N2)
    J.update(hips=(A([0, y1 + .02, zh]), A([0, y1 + .25 * L, zh])), spine1=(A([0, y1 + .25 * L, zh]), A([0, 0, zs])), spine2=(A([0, 0, zs]), A([0, y0 - .22 * L, zs])), chest=(A([0, y0 - .22 * L, zs]), N0))
    return C, J, N2, parts, dict(m=m, T=T, zs=zs, zh=zh, y0=y0, y1=y1)

class Head:
    """The head has its own ruler: 0 = back of the skull, 1 = tip of the nose, so a mouse and an elephant use the same numbers."""
    def __init__(o, C, at, size, pitch, roll=0): p = np.radians(pitch); o.C, o.at, o.s = C, A(at), size; o.R = A([[1, 0, 0], [0, np.cos(p), -np.sin(p)], [0, np.sin(p), np.cos(p)]]); o.m = .06 * size
    def w(o, p): return A(p, float) @ o.R.T * o.s + o.at
    def l(o, P): return (P - o.at) @ o.R / o.s
    def v(o, d): return A(d, float) @ o.R.T
    def pill(o, a, b, ra, rb, melt=1., sq=(1, 0, 0), k=1., cut=0, mirror=1, bone="head", lay=None): o.C.pill(bone, o.w(a), o.w(b), ra * o.s, rb * o.s, melt * o.m, o.v(sq), k, cut, mirror, lay=None if lay is None else o.v(lay))
    def ball(o, c, r, axis=(0, 1, 0), side=(1, 0, 0), melt=1., cut=0, mirror=1, bone="head", lay=(0, -1, -.1)): o.C.ball(bone, o.w(c), A(r) * o.s, o.v(axis), o.v(side), melt * o.m, cut, mirror, o.v(lay))
def face(hd, s):
    """Skull, cheeks, muzzle, jaw, nose, lids: the same bones in every mammal, moved by the species' numbers."""
    g = lambda k, d: s.get(k, d); sw = g("skull", .23); mw, mh, mz = g("muzzle", (.105, .12, -.02)); mb = g("muzzlebase", 1.); e = A(g("eye", (.165, .50, .115))); er = g("eyesize", .050); ro = g("roman", 0.)
    hd.ball((0, .20, .04), (.27, sw, .21), melt=1.2, mirror=0); hd.ball((0, .40, .09), (.20, sw * .82, .13), melt=1.4, mirror=0); hd.pill((0, .93 - mw * .6, mz), (0, .46, .02), mh * .92, .150 * mb, 1.4, (1, 0, 0), mw / mh, mirror=0, lay=(0, -1, 0)); hd.ball((0, .68, .06 + ro), (.24, mw * .72, .07 + ro * .5), melt=1.4, mirror=0)
    hd.pill((0, .88, mz - mh * .62), (sw * .55, .26, -.115), mw * .62, .070, 1.1, mirror=1, lay=(0, -1, 0)); hd.ball((sw * .74, .30, -.045), (.17, .055 * g("jowl", 1.), .13), (0, 1, .25), melt=1.3); hd.pill((e[0] * .98, e[1] + .05, e[2] - .065), (sw * .92, .16, .0), .032, .036, 1.1)                                             # jaw, cheek muscle, cheekbone
    bw = g("brow", 1.); hd.ball((e[0] * .78, e[1] - .02, e[2] + er * 1.30), (er * 1.9, er * .85, er * .52 * bw), (.25, 1, -.12), melt=.8)                                      # brow
    if g("lids", 0): hd.ball(e + (er * .12, 0, 0), (er * 1.03,) * 3, melt=.10, cut=1)                          # a neat round socket; studio.py lays real lids over it
    else: hd.ball(e + (er * .25, 0, 0), (er * 1.12, er * .85, er * 1.0), (0, 1, 0), melt=.35, cut=1)                                                        # eye socket
    ax = unit((.05, 1, g("slant", -.18)))
    for sg, r_ in (() if g("lids", 0) else ((1, .30), (-1, .26))): P = [e + ax * c * er * 1.18 + A([er * (.80 - .55 * abs(c) ** 2), 0, sg * er * h_]) for c, h_ in ((-1, .02), (-.5, .62), (0, .80), (.5, .60), (1, .0))]; [hd.pill(P[i], P[i + 1], er * r_, er * r_, .22) for i in range(4)]                                                                  # lids
    n = g("nose", "dog"); T_ = A([0, .985 - mw * .2, mz + mh * .42]); nw = g("nosewidth", mw * .62)
    hd.ball(T_ + (0, -.005, 0), (.055, nw, .055 * g("nosehigh", 1.)), (0, 1, .1), melt=.4, mirror=0); hd.ball(T_ + (nw * .55, .034, -.008), (.034, nw * .24, .022), (.35, 1, .1), melt=.18, cut=1)
    y = .93; hd.pill((0, .985, mz - mh * .32), (mw * .80, .84, mz - mh * .42), .006, .006, .25, cut=1); hd.pill((mw * .80, .84, mz - mh * .42), (mw * .95 + sw * .22, g("mouth", .52), mz - mh * .45 - .02), .007, .005, .25, cut=1); hd.pill((0, .97, mz + mh * .2), (0, .985, mz - mh * .3), .004, .004, .2, cut=1, mirror=0)
    hd.eye, hd.er, hd.nose, hd.nw = e, er, T_, nw
