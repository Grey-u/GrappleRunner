"""
flight.py  -  how Halfsong moves
================================================================================
The idea, from Grey's reference clips: he swims through the air like a ribbon. His head picks a line, and every part of
his body passes through the same place a moment later. On top of that one line several animations play at once, each in
its own time: a wave running down the body, galloping or paddling legs, wings that beat, glide or fold, a head that looks
where it is about to go, and loose parts (whiskers, mane, bell) that are pulled about by real little physics springs.
Clips made (each one is a Blender "action", and becomes one Unreal animation):
  Idle_Coil, Roar, Strike, Gallop, Swim, Loop, Corkscrew, CoilDown  and  Showreel (all of them joined up).
Run:  python3 flight.py build     then     python3 flight.py film          Metres, 24 frames a second.
"""
import bpy, os, sys, numpy as np, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from mathutils import Matrix, Vector as V; from scipy.interpolate import CubicSpline; from scipy.ndimage import gaussian_filter1d; import spine as SP
SRC, OUT = "/tmp/game/Halfsong_VR.blend", "/mnt/user-data/outputs/Halfsong_VR.blend"; A = np.array; FPS = 24; unit = lambda q: q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9); sm = lambda x: (lambda x: x * x * (3 - 2 * x))(np.clip(x, 0, 1)); S1 = lambda x: np.sin(2 * np.pi * x)
class Path:
    """A line through the air, measured in metres. It also knows which way his back should point: up when he is level, leaning in when he turns, towards the middle of a loop when he loops (the same reason water stays in a swung bucket)."""
    def __init__(o, pts, soft=1.0, v=17.):
        p = A(pts, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1) ** .5)]; x = CubicSpline(t, p)(np.linspace(0, t[-1], 20000)); x = o.even(x); x = gaussian_filter1d(x, soft / o.ds, axis=0, mode="nearest"); o.x = o.even(x); o.n = len(o.x); o.L = o.ds * (o.n - 1)
        o.lean(np.full(o.n, v))
    def lean(o, v):
        d = unit(np.gradient(o.x, axis=0)); v = np.asarray(v)[:, None]; k = gaussian_filter1d(np.gradient(d, o.ds, axis=0), 1.2 / o.ds, axis=0, mode="nearest"); u = A([0, 0, 9.8]) + k * v ** 2; u -= (u * d).sum(1, keepdims=True) * d; u = gaussian_filter1d(unit(u), 1.6 / o.ds, axis=0, mode="nearest"); o.d, o.u = d, unit(u - (u * d).sum(1, keepdims=True) * d)
    ds = .05
    def even(o, x): s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(x, axis=0), axis=1))]; q = np.arange(0, s[-1], o.ds); return np.stack([np.interp(q, s, x[:, k]) for k in range(3)], 1)
    def at(o, q, w="x"): a = getattr(o, w); q = np.clip(np.asarray(q, float) / o.ds, 0, o.n - 1.001); i = q.astype(int); f = (q - i)[..., None]; return a[i] * (1 - f) + a[i + 1] * f
class Dragon:
    def __init__(o, rig):
        o.rig, o.pb = rig, rig.pose.bones; B = rig.data.bones; o.M = {b.name: b.matrix_local.to_3x3() for b in B}; o.Mi = {k: m.inverted() for k, m in o.M.items()}; o.neck = sorted(b.name for b in B if b.name.startswith("neck")); o.back = sorted(b.name for b in B if b.name.startswith("back")); o.mane = sorted(b.name for b in B if b.name.startswith("mane")); y = lambda b: B[b].head_local.y
        o.CY, o.TZ = y("root"), B["root"].head_local.z; o.fs = A([y(b) for b in o.neck] + [B[o.neck[-1]].tail_local.y]) - o.CY; o.bs = A([y(b) for b in o.back] + [B[o.back[-1]].tail_local.y]) - o.CY; o.rest = {b.name: A((b.tail_local - b.head_local).normalized()) for b in B}; o.len = {b.name: b.length for b in B}; o.par = {b.name: b.parent.name if b.parent else None for b in B}; o.hl = {b.name: A(b.head_local) for b in B}; o.tl = {b.name: A(b.tail_local) for b in B}; o.nw = len([b for b in B if b.name.startswith("whisker")]) // 2; o.reset()
    T = 0.                                                         # length of the loop being made, or 0 for the long flight
    def reset(o): o.keyed, o.last, o.sim = set(), {}, {}
    def rel(o, n, r): p = o.pb[n]; p.rotation_mode = "QUATERNION"; p.rotation_quaternion = (o.Mi[n] @ r @ o.M[n]).to_quaternion(); o.keyed.add(n)
    def turn(o, n, x=0, y=0, z=0):
        if n in o.pb: o.rel(n, Matrix.Rotation(np.radians(z), 3, "Z") @ Matrix.Rotation(np.radians(y), 3, "Y") @ Matrix.Rotation(np.radians(x), 3, "X"))
    def frame(o, d, u): d = unit(A(d, float)); r = unit(np.cross(d, u)); u = np.cross(r, d); return Matrix(((r[0], d[0], u[0]), (r[1], d[1], u[1]), (r[2], d[2], u[2])))
    def spring(o, key, want, stiff, damp, fall, dt, drag=0.):
        """A loose point. It is pulled towards where it belongs, falls a little, is slowed by the air, and always arrives late: that lateness is what looks alive."""
        want = A(want, float)
        if key not in o.sim: o.sim[key] = [want.copy(), np.zeros(3)]
        p, v = o.sim[key]; n = 6; h = dt / n
        want[2] = max(want[2], .15)                                  # nothing loose may sink into the grass
        for _ in range(n): a = (want - p) * stiff - v * damp + A([0, 0, -fall]) - v * np.linalg.norm(v) * drag; v = v + a * h; p = p + v * h; p[2] = max(p[2], .12)
        o.sim[key] = [p, v]; return p
    def pose(o, where, up, t, dt, k):
        """Lay him along a line and add every other movement. k = the settings for this moment (0..1 dials)."""
        g = lambda n, d=0.: k.get(n, d); Hz = lambda f: t * (f if not o.T else max(round(f * o.T), 1) / o.T); pf, pb = where(o.fs), where(o.bs); uf, ub = up((o.fs[1:] + o.fs[:-1]) / 2), up((o.bs[1:] + o.bs[:-1]) / 2); c = where(A([.7, -.7])); base = A([0, 0, 0.]) if g("still") else None
        Rr = o.frame(c[0] - c[1], up(A([0.]))[0]); o.rel("root", Rr); og = o.pb["Origin"]; og.location = o.Mi["Origin"] @ V(where(A([0.]))[0] - A([0, o.CY, o.TZ])); P = {"root": (Rr, where(A([0.]))[0])}; par = Rr; pos = P["root"][1]
        for i, n in enumerate(o.neck): r = o.frame(pf[i + 1] - pf[i], uf[i]); o.rel(n, par.inverted() @ r); P[n] = (r, pos); pos = pos + A(r @ V((0, o.fs[i + 1] - o.fs[i], 0))); par = r
        # head: it looks at where the line will go next
        see = where(A([o.fs[-1] + 4.5]))[0] - where(A([o.fs[-1] + .5]))[0] if not g("coil") else A(k["look"]); now = pf[-1] - pf[-2]; hd = unit(unit(now) * (1 - g("lead", .55)) + unit(see) * g("lead", .55)); rh = o.frame(hd, uf[-1]) @ Matrix.Rotation(np.radians(g("nod")), 3, "X") @ Matrix.Rotation(np.radians(g("tilt")), 3, "Y"); o.rel("head", par.inverted() @ rh); P["head"] = (rh, pos); o.turn("jaw", SHUT - g("jaw", 1.)); par, pos = Rr, P["root"][1]
        for i, n in enumerate(o.back): r = o.frame(pb[i] - pb[i + 1], ub[i]); o.rel(n, par.inverted() @ r); P[n] = (r, pos); pos = pos + A(r @ V((0, o.bs[i + 1] - o.bs[i], 0))); par = r
        # bell: a weight on the end of a rope
        q = o.spring("bell", pos + A(par @ V((0, -1.6, 0))) * .55 + A([0, 0, -.9]) * (1 - .5 * g("fast")), 60., 5., 0., dt); rb = V(par @ V((0, -1, 0))).rotation_difference(V(q - pos)).to_matrix() @ par; o.rel("bell", par.inverted() @ rb); P["bell"] = (rb, pos); q2 = o.spring("clap", pos + A(rb @ V((0, -1.6, 0))), 45., 2.0, 6., dt); rc = V(rb @ V((0, -1, 0))).rotation_difference(V(q2 - pos)).to_matrix(); ax, an = rc.to_quaternion().to_axis_angle(); rc = Matrix.Rotation(np.clip(an, -.42, .42), 3, ax) @ rb; o.rel("clapper", rb.inverted() @ rc)
        # whiskers
        for s, x in ((".L", 1), (".R", -1)):
            pr, pp = rh, P["head"][1] + A(rh @ V(o.hl["whisker1" + s] - o.hl["head"]))
            for i in range(o.nw): n = "whisker%d%s" % (i + 1, s); w = pp + A(pr @ V(o.tl[n] - o.hl[n])); sway = A(rh @ V((S1(Hz(.55) - i * .14 + .2 * x), 0, .6 * S1(Hz(.42) - i * .13)))) * .05 * (i + 1); q = o.spring(n, w + sway, 420. - 48 * i, 12. - .8 * i, 1.5 + i, dt, .016 * (1 + i)); d0, d1 = V(w - pp), V(q - pp); dr = d0.rotation_difference(d1); ax, an = dr.to_axis_angle(); r = Matrix.Rotation(min(an, .62 if pp[2] > 3.4 else 1.25), 3, ax) @ pr; o.rel(n, pr.inverted() @ r); pp = pp + A(r @ V(o.tl[n] - o.hl[n])); pr = r
        # mane: twenty springs along the spine
        for i, n in enumerate(o.mane): r, p0 = P[o.par[n]]; hp = p0 + A(r @ V(o.hl[n] - o.hl[o.par[n]])); w = hp + A(r @ V(o.tl[n] - o.hl[n])); w = w + A(r @ V((S1(Hz(1.1) - i * .23), 0, .5 * S1(Hz(.9) - i * .19)))) * .16; q = o.spring(n, w, 260., 9., 2., dt, .05); dr = V(w - hp).rotation_difference(V(q - hp)); ax, an = dr.to_axis_angle(); o.rel(n, r.inverted() @ (Matrix.Rotation(min(an, .8), 3, ax) @ r))
        # legs: a gallop near the ground, a lazy swimming paddle in the air, folded back when he is fast
        sit, crouch = g("sit"), g("crouch"); gal, pad, tuck, beat = g("gallop"), g("paddle"), g("tuck"), Hz(g("stride", 2.2)); st = 1 - max(gal, pad, tuck)
        for s, x, of in ((".L", 1, 0.), (".R", -1, .13)):
            a = S1(beat + of); b = np.maximum(0, S1(beat + of + .25)); a2, b2 = S1(Hz(.8) + of * 2.4), np.maximum(0, S1(Hz(.8) + of * 2.4 + .25)); f_ = gal * (6 + 44 * a) + pad * (-34 + 22 * a2) + tuck * -58 - 52 * crouch; e_ = gal * (62 * b) + pad * (34 + 30 * b2) + tuck * 46 + 104 * crouch; w_ = gal * (-50 * b + 14 * a) + pad * (-30 - 16 * b2) + tuck * -52 - 40 * crouch; o.turn("upperArm" + s, f_ + g("brace") * 10, x * (6 * pad + 5 * tuck)); o.turn("forearm" + s, e_); o.turn("hand" + s, w_)
            a = S1(beat + of + .46); b = np.maximum(0, S1(beat + of + .46 + .25)); a2, b2 = S1(Hz(.8) + of * 2.4 + .5), np.maximum(0, S1(Hz(.8) + of * 2.4 + .75)); o.turn("thigh" + s, gal * (4 + 40 * a) + pad * (-30 + 20 * a2) + tuck * -52 + sit * 78, x * 3 * pad); o.turn("lowerLeg" + s, gal * (-42 * b) + pad * (-14 - 22 * b2) + tuck * -30 + sit * -112); o.turn("ankle" + s, gal * (34 * b - 16 * a) + pad * (-16 + 14 * b2) + tuck * -26 + sit * 52); o.turn("foot" + s, gal * (-26 * b) - 34 * pad - 40 * tuck - 18 * sit)
        # wings: beat, glide or fold
        F_, W_ = g("fold"), g("flap"); gl = 1 - F_; ph = Hz(g("wingrate", .95)); up_ = 24 * S1(ph) * W_ + 5 * S1(Hz(.31)) * (1 - W_)
        for s, x in ((".L", 1), (".R", -1)):
            o.turn("upperWing" + s, 0, x * (gl * (12 + up_ + g("lift")) + F_ * (17 + 13 * g("perch") + 2 * S1(Hz(.5)))), x * (gl * 2 + F_ * 58)); o.turn("lowerWing" + s, 0, x * (gl * (3 + 15 * S1(ph - .13) * W_) + F_ * 4), x * (gl * -8 + F_ * -110)); o.turn("wingHand" + s, 0, x * (gl * (17 * S1(ph - .25) * W_ - 2) + F_ * 0), x * (gl * 12 + F_ * 120))
            for q3, z in (("wingPointer", 0), ("wingMiddle", -5), ("wingRing", -12), ("wingPinky", -20)): o.turn(q3 + "1" + s, 0, 0, x * F_ * z); [o.turn(q3 + str(i) + s, 0, x * gl * (7 * S1(ph - .30 - .045 * i) * max(W_, .25)), 0) for i in (2, 3, 4, 5)]
    def key(o, fr):
        for n in o.keyed:
            q = o.pb[n].rotation_quaternion.copy()
            if n in o.last and o.last[n].dot(q) < 0: q.negate(); o.pb[n].rotation_quaternion = q
            o.last[n] = q; o.pb[n].keyframe_insert("rotation_quaternion", frame=fr)
        o.pb["Origin"].keyframe_insert("location", frame=fr)
    def knock(o, hits, f0=0):
        """Song bones: a note tips one bone back and its neighbour forward until they touch, then both shiver to a stop."""
        n = SP.NKEY; hy = A([o.hl["song%02d" % i][1] for i in range(n)]); hh = A([o.len["song%02d" % i] for i in range(n)]); gap = np.r_[-np.diff(hy), .5]; K = {i: {} for i in range(n)}
        for f_, k, g_ in hits:
            ln = np.degrees(np.arctan(max(gap[k] - (.50 + .32 * hh[k]) * .54, .05) / hh[k])) * .52
            for who, sg in ((k, 1), (min(k + 1, n - 1), -1)):
                for df, am in ((-4, 0), (-2, -.25), (0, 1.), (2, -.45), (4, .28), (6, -.14), (9, 0)): K[who].setdefault(f_ + df, 0.); K[who][f_ + df] += sg * am * ln if abs(K[who][f_ + df]) < 1e-6 else 0
        for i, d in K.items():
            n_ = "song%02d" % i; o.turn(n_); o.keyed.discard(n_); o.pb[n_].keyframe_insert("rotation_quaternion", frame=1)
            for f_, a_ in sorted(d.items()):
                if f_ > 1: o.turn(n_, a_); o.keyed.discard(n_); o.pb[n_].keyframe_insert("rotation_quaternion", frame=f_ - f0)
# ---------------------------------------------------------------- the long line for the showreel
def master():
    """Coiled -> strike -> low gallop -> climb -> two loops through his own body -> wide turn -> corkscrew -> back into the coil."""
    R = 4.7; th = np.linspace(-1.42 * 2 * np.pi, 0, 26); coil = np.stack([R * np.cos(th), R * np.sin(th), 1.5 + (th - th[0]) / (2 * np.pi) * 2.9], 1); swan = [(4.3, 2.4, 6.0), (3.2, 4.0, 8.4), (1.9, 4.7, 10.9), (1.0, 5.4, 13.1), (.6, 7.4, 14.4), (.5, 10., 13.7)]
    a = np.linspace(0, 4 * np.pi, 34); loops = np.stack([3 + 4.6 * a / (2 * np.pi), 100 + 7.2 * np.sin(a), 19.2 - 7.2 * np.cos(a)], 1); c = np.linspace(0, 1, 15); ca = c * 2 * np.pi; cork = np.stack([-31 + 4.4 * np.sin(ca), 102 - 33 * c, 17.5 + 4.4 * (1 - np.cos(ca)) - .6 * c], 1); glide = [(-31.6, 58, 16.6), (-33.5, 46, 15.4), (-35.5, 34, 12.8), (-34.5, 22.5, 9.6), (-29, 14, 6.9), (-21, 8.6, 4.7), (-13.5, 3.8, 2.9), (-8, .2, 1.95)]; lead = [(-24, 9.5, 4.6), (-16, 5.6, 2.6), (-9, 1.2, 1.7)]
    pts = [(-40, 17, 6), (-32, 13, 5)] + lead + coil.tolist() + swan + [(.4, 14.5, 10.), (0, 21, 5.6), (-.5, 28, 3.7), (1.2, 40, 3.6), (-1.4, 53, 3.6), (.6, 66, 3.7), (1.8, 77, 5.2), (2.6, 88, 9.2)] + loops.tolist() + [(13, 111, 12.6), (10.5, 124, 16), (-1, 134, 20), (-16, 133, 21.5), (-27, 122, 20), (-31.5, 111, 18)] + cork.tolist() + glide + coil.tolist() + swan
    n0 = 2 + len(lead) + len(coil) + len(swan) - 1; return Path(pts, .9), A(pts), n0
def marks(P, pts, n0):
    """Where on the line the interesting places are, in metres."""
    near = lambda p, lo=0, hi=1e9: (lambda i: i * P.ds)(int(np.argmin(np.where((np.arange(P.n) * P.ds >= lo) & (np.arange(P.n) * P.ds <= hi), np.linalg.norm(P.x - A(p), axis=1), 1e9)))); a = near(pts[n0], 0, P.L * .4); m = dict(start=a, ground=near((-.5, 28, 3.7), a), climb=near((1.8, 77, 5.2), a), loop=near((3, 100, 12), a)); m["out"] = near((13, 111, 12.6), m["loop"]); m["turn"] = near((-16, 133, 21.5), m["out"]); m["cork"] = near((-31, 102, 17.5), m["turn"]); m["corkend"] = near((-31, 69, 16.9), m["cork"]); m["home"] = near((-8, .2, 1.95), m["corkend"]); m["end"] = P.L - .1; return m
def timing(P, m):
    """Speed along the line: a wind-up, a burst, easing in the climb, faster out of each dive, and a soft arrival."""
    k = A([(m["start"], .0), (m["start"] + 1.2, 9), (m["start"] + 7, 23), (m["ground"], 24), (m["climb"], 19), (m["loop"], 15.5), (m["loop"] + 22, 12.5), (m["loop"] + 45, 17), (m["loop"] + 67, 12.5), (m["out"], 17), (m["turn"], 13.5), (m["cork"], 16.5), (m["corkend"], 16.5), (m["corkend"] + 26, 14), (m["home"] - 14, 12.5), (m["home"], 11.5), (m["home"] + 36, 9.5), (m["end"] - 8, 4.6), (m["end"], .25)]); q, out = m["start"] + .03, []
    while q < m["end"] - .05 and len(out) < 1200: out.append(q); v = max(np.interp(q, k[:, 0], k[:, 1]), .35); z = P.at(q); q += v * PACE / FPS
    return A(out), PACE * np.where(np.arange(P.n) * P.ds < m["start"] + 9, 2., np.interp(np.arange(P.n) * P.ds + 6, k[:, 0], k[:, 1])) * np.interp(np.arange(P.n) * P.ds, [m["corkend"] + 4, m["corkend"] + 18, m["home"] - 6, m["home"] + 10], [1, .62, .5, .12])        # on the way home he leans only a little
PACE = 1.32
SHUT = 17.5                                                         # he was sculpted with his mouth open by this much, so this closes it
IDLE, ROAR, WIND = 44, 56, 14                                       # frames standing coiled, roaring, and drawing back before the strike
def swim(P, q, t, amp=1., speed=1.):
    """Body line = the path + a wave that runs from head to tail and grows on the way."""
    def f(s): s = np.asarray(s, float); b = o_n - s; a = amp * np.interp(b, [0, 6, 20, 48], [.03, .10, .34, .85]); p = P.at(q + s - o_n); d, u = P.at(q + s - o_n, "d"), P.at(q + s - o_n, "u"); r = np.cross(d, u); w = 2 * np.pi * (b / 17. - t * .95 * speed); return p + r * (a * np.sin(w))[:, None] + u * (a * .55 * np.sin(w * 1. + 1.7))[:, None]
    return f
o_n = 12.
def coilsway(f, t, k=1., roar=0., back=0.):
    """Resting in the coil: he breathes, the raised neck sways like a snake's, and the coil slowly tightens and loosens."""
    def g(s): s = np.asarray(s, float); n = np.clip((s + 2) / 13, 0, 1.05)[:, None] ** 1.6; p = f(s); br = S1(t / 3.0); return p + k * n * (A([1, 0, 0]) * (.85 * S1(t / 4.5 - s * .012))[:, None] + A([0, 0, 1]) * (.28 * S1(t / 3.0 - s * .01))[:, None]) + n * roar * A([0, 1.0, .9]) + n ** 1.2 * back * A([0, -2.6, .5]) + A([0, 0, .07]) * br * (1 - n)
    return g
def showreel(D):
    global o_n; o_n = D.fs[-1]; P, pts, n0 = master(); m = marks(P, pts, n0); Q, vq = timing(P, m); P.lean(gaussian_filter1d(vq, 1.6 / P.ds)); pre = IDLE + ROAR + WIND; song = pre + int(np.argmax(Q > m["climb"])) - 8; hits, tolls = SP.score(song); print("length %.0f m" % P.L, "frames", pre + len(Q) + 40, "song at", song, {k: round(v) for k, v in m.items()}, flush=True); info = dict(tolls=tolls, hits=hits, P=P, m=m, Q=Q, pre=pre, song=song, end=pre + len(Q) + 40); return info
def dials(D, I, fr):
    """All the settings for one frame of the showreel."""
    P, m, Q, pre = I["P"], I["m"], I["Q"], I["pre"]; t = fr / FPS; i = fr - pre; k = {}; q = Q[np.clip(i, 0, len(Q) - 1)] if i >= 0 else Q[0]; v = (Q[min(max(i, 0) + 1, len(Q) - 1)] - Q[min(max(i, 0), len(Q) - 2)]) * FPS if 0 <= i < len(Q) else 0.; roar = sm((fr - IDLE) / 14) * sm((IDLE + ROAR - fr) / 14); back = sm((fr - IDLE - ROAR + 4) / WIND) * sm((pre + 7 - fr) / 7); st = sm((q - m["start"]) / 9); arrive = sm((q - m["home"] - 22) / 26); rest = 1 - st if i < len(Q) / 2 else arrive
    z = P.at(q - o_n)[2]; low = sm((q - m["start"] - 14) / 8) * sm((m["climb"] + 6 - q) / 12); inloop = sm((q - m["loop"] + 2) / 8) * sm((m["out"] + 10 - q) / 10); climb = sm((q - m["climb"] + 4) / 10) * sm((m["loop"] + 4 - q) / 8) + sm((q - m["out"] - 4) / 10) * sm((m["cork"] - 4 - q) / 14); cork = sm((q - m["cork"] + 6) / 10) * sm((m["corkend"] + 20 - q) / 14); low_z = P.at(q - o_n)[2]; back_half = q > m["corkend"]; land = sm((q - m["corkend"] - 16) / 16) if back_half else 0.; near_g = sm((8.6 - low_z) / 3.4) if back_half else 0.; land *= 1 - near_g
    base = swim(P, q, t, amp=np.clip(v / 14, 0, 1) * (1 - .6 * low) * (1 - .5 * rest)); f = coilsway(base, t, k=rest, roar=roar, back=back); u = lambda s: P.at(q + np.asarray(s) - o_n, "u")
    k.update(gallop=low, paddle=np.clip((1 - low) * (1 - rest) * (1 - .75 * cork) * (1 - .4 * inloop), 0, 1), tuck=np.clip((1 - low) * (.75 * cork + .4 * inloop) * (1 - rest), 0, 1), stride=2.3, fold=np.clip(rest * (1 - .75 * roar) + .98 * low + .95 * inloop + .95 * cork + near_g, 0, .98), flap=np.clip(climb + .75 * land + .15 * roar, 0, 1), lift=14 * land + 10 * near_g, wingrate=1.05, fast=np.clip(v / 16, 0, 1), jaw=.6 + .6 * S1(t / 3) + 37 * roar + 27 * sm((fr - pre + 3) / 5) * sm((pre + 24 - fr) / 12) + 5 * low * (.5 + .5 * S1(t * 2.3)) + sum(15 * sm((fr - n_ + 5) / 6) * sm((n_ + 22 - fr) / 14) for n_ in I["tolls"]), nod=7 * roar - 4 * rest, tilt=5 * rest * S1(t / 4.5 - .1) + 3 * roar * S1(t * 3.2), lead=.55); zc, zh = P.at(q - o_n)[2], P.at(q - o_n - 17.)[2]; quiet = i < 60 or q > m["corkend"]; k.update(crouch=float(sm((3.3 - zc) / 1.5)) * quiet, sit=float(sm((3.4 - zh) / 1.3)) * quiet); on = 1 - max(k["crouch"], k["sit"]); k["paddle"] *= on; k["perch"] = rest; return f, u, t, k, q
def action(D, name): D.reset(); a = bpy.data.actions.new(name); a.use_fake_user = True; D.rig.animation_data_create(); D.rig.animation_data.action = a; [setattr(p, "matrix_basis", Matrix()) for p in D.pb]; return a
def level(D, z, waves, bank=None):
    """A straight line that never goes anywhere: for loops that play on the spot while the game moves him."""
    def f(s): s = np.asarray(s, float); b = o_n - s; return np.stack([0 * s, D.CY + s, z + 0 * s], -1) + waves(s, b)
    return f, (lambda s: np.tile(A([0, 0, 1.]), (len(np.atleast_1d(s)), 1)))
def loopclip(D, name, n, step, fn, cycles=3):
    """Plays a repeating movement three times and keeps the last, so the springs have settled and the end meets the start."""
    a = action(D, name); D.T = n / FPS
    for fr in range(0, n * cycles + 1, step):
        f, u, k = fn(fr / FPS, fr / n); D.pose(f, u, fr / FPS, step / FPS, k); w = fr - n * (cycles - 1)
        if w >= 0: D.key(w + 1)
    a.use_frame_range = True; a.frame_start, a.frame_end, a.use_cyclic = 1, n + 1, True; D.T = 0.; print("clip", name, n, flush=True); return a
def slice_(D, I, name, f0, f1, step=2):
    a = action(D, name)
    for fr in range(max(f0 - 16, 1), f1 + 1, step):
        f, u, t, k, q = dials(D, I, fr); D.pose(f, u, t, step / FPS, k)
        if fr >= f0: D.key(fr - f0 + 1)
    a.use_frame_range = True; a.frame_start, a.frame_end = 1, f1 - f0 + 1; print("clip", name, f1 - f0, flush=True); return a
def waves(D, I):
    """Sound you can see. A roar throws out curved shells of shaken air from his mouth. Every note from a song bone, and every toll of the bell, sends out a thin pale ring.
    Low notes are violet, high notes are ice blue."""
    S = bpy.context.scene; rig = D.rig; col = bpy.data.collections.new("Sound waves"); S.collection.children.link(col); body = bpy.data.objects["SK_Halfsong"]; body.hide_viewport = True
    def mesh(name, v, f, u): me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], f.tolist()); a = me.attributes.new("Edge", "FLOAT", "POINT"); a.data.foreach_set("value", u.astype(np.float32)); me.polygons.foreach_set("use_smooth", np.ones(len(f), bool)); return me
    def grid(n, m, fn, close=True): a, b = np.meshgrid(np.arange(n), np.arange(m), indexing="ij"); v, u = fn(a.ravel() / n * 2 * np.pi, b.ravel() / (m - 1)); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 0); return v, np.stack([i[:, :-1], j[:, :-1], j[:, 1:], i[:, 1:]], -1).reshape(-1, 4), u
    # a ring: a thin band, brightest in the middle, fading to nothing at both edges (axis = y)
    ring = mesh("SM_SoundRing", *grid(72, 9, lambda a, b: (np.stack([(1 + .14 * (b - .5)) * np.cos(a), .12 * (b - .5) * 2, (1 + .14 * (b - .5)) * np.sin(a)], 1), np.sin(np.pi * b) ** 2)))
    # a shell: a slice of a growing bubble, clear in the middle and bright at the rim (it travels along +y)
    shell = mesh("SM_RoarShell", *grid(72, 22, lambda a, b: (lambda th: (np.stack([np.sin(th) * np.cos(a), np.cos(th), np.sin(th) * np.sin(a)], 1), np.clip(.95 * np.exp(-((b - .88) / .055) ** 2) + .16 * np.exp(-((b - .62) / .035) ** 2) - .015, 0, 1)))(b * .74)))
    def mat(name, power, bend):
        m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; T.nodes.clear(); out, em, tr, mx = (T.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeEmission", "ShaderNodeBsdfTransparent", "ShaderNodeMixShader")); at, oi, mu, lp, m2 = (T.nodes.new(k) for k in ("ShaderNodeAttribute", "ShaderNodeObjectInfo", "ShaderNodeMath", "ShaderNodeLightPath", "ShaderNodeMath")); at.attribute_name = "Edge"; mu.operation = m2.operation = "MULTIPLY"; T.links.new(oi.outputs["Color"], em.inputs[0]); em.inputs[1].default_value = power; T.links.new(at.outputs["Fac"], mu.inputs[0]); T.links.new(oi.outputs["Alpha"], mu.inputs[1]); T.links.new(mu.outputs[0], m2.inputs[0]); T.links.new(lp.outputs["Is Camera Ray"], m2.inputs[1]); T.links.new(m2.outputs[0], mx.inputs[0]); T.links.new(tr.outputs[0], mx.inputs[1]); T.links.new(em.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], out.inputs[0]); return m
    ring.materials.append(mat("M_SoundRing", 2.6, 0)); shell.materials.append(mat("M_RoarShell", 1.15, 0)); far = (0, 0, -500)
    def emit(name, me, f0, life, place, size, colour, alpha, push=0.):
        """One wave: appears at f0, grows and drifts, and fades away."""
        o = bpy.data.objects.new(name, me); col.objects.link(o); at, ax = place; ax = V(ax).normalized(); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = V((0, 1, 0)).rotation_difference(ax); o.location = far; o.keyframe_insert("location", frame=f0 - 1)
        for j in np.linspace(0, 1, 6): fr = f0 + j * life; e = 1 - (1 - j) ** 1.7; o.location = V(at) + ax * push * e; o.scale = (size[0] + (size[1] - size[0]) * e,) * 3; o.color = (*colour, alpha * (1 - j) ** 1.3 * min(1, j * 8 + .25)); [o.keyframe_insert(q, frame=fr) for q in ("location", "scale", "color")]
        o.location = far; o.keyframe_insert("location", frame=f0 + life + 1)
        for fc in o.animation_data.action.layers[0].strips[0].channelbags[0].fcurves:
            if fc.data_path == "location": fc.keyframe_points[0].interpolation = fc.keyframe_points[-2].interpolation = "CONSTANT"; [setattr(k, "interpolation", "LINEAR") for k in fc.keyframe_points[1:-2]]
        return o
    B = rig.pose.bones; n = 0; pt = lambda b, p: A(B[b].matrix @ rig.data.bones[b].matrix_local.inverted() @ V(p)); dr = lambda b, d: A((B[b].matrix.to_3x3() @ rig.data.bones[b].matrix_local.to_3x3().inverted()) @ V(d))
    pale = A([.72, .84, 1.])
    for f0 in list(range(IDLE + 9, IDLE + ROAR - 12, 4)) + list(range(I["pre"] + 1, I["pre"] + 14, 4)): S.frame_set(f0); emit("Roar %03d" % f0, shell, f0, 20, (pt("head", (0, 8.35, 3.05)), dr("head", (0, 1, -.16))), (.5, 15.), pale, .52); n += 1
    vio, ice = A([.50, .42, 1.]), A([.55, .93, 1.])
    for f0, k, loud in I["hits"]:
        S.frame_set(int(f0)); b = "song%02d" % k; h = D.hl[b]; u = k / (SP.NKEY - 1); r0 = .7 + .9 * (1 - u); emit("Note %03d %02d" % (f0, k), ring, int(f0), 18 if loud > .8 else 12, (pt(b, h + A([0, 0, D.len[b] * .55])), dr(b, (0, 1, 0))), (r0, r0 + (7. if loud > .8 else 3.2)), vio * (1 - u) + ice * u, .95 if loud > .8 else .5); n += 1
    for f0 in I["tolls"]:
        for q in range(3): S.frame_set(int(f0) + 5 * q); emit("Bell %03d %d" % (f0, q), ring, int(f0) + 5 * q, 26, (pt("bell", D.hl["bell"] + A([0, -2.0, 0])), dr("bell", (0, 1, 0))), (1.2, 14.), A([.86, .84, 1.]), 1. - .22 * q); n += 1
    body.hide_viewport = False; print("sound waves", n, flush=True)
def build(clips=True):
    global o_n; bpy.ops.wm.open_mainfile(filepath=SRC); S = bpy.context.scene; S.render.fps = FPS; rig = bpy.data.objects["Halfsong_skeleton"]; sk = bpy.data.objects["SK_Halfsong"]; lost = {g_.index for g_ in sk.vertex_groups if g_.name not in rig.data.bones or g_.name == "Origin"}; print("weights on joints that are gone:", sum(1 for v in sk.data.vertices for g_ in v.groups if g_.group in lost), flush=True); [sk.vertex_groups.remove(g_) for g_ in [g_ for g_ in sk.vertex_groups if g_.name not in rig.data.bones or g_.name == "Origin"]]
    none = [v.index for v in sk.data.vertices if not v.groups]; have = [v.index for v in sk.data.vertices if v.groups]
    if none:                                                       # any point left with no joint copies its nearest neighbour
        from scipy.spatial import cKDTree; co = A([v.co for v in sk.data.vertices]); nr = cKDTree(co[have]).query(co[none])[1]; todo = [(i, [(g_.group, g_.weight) for g_ in sk.data.vertices[have[j]].groups]) for i, j in zip(none, nr)]; [sk.vertex_groups[q].add([i], w, "REPLACE") for i, L in todo for q, w in L]; print("points re-tied", len(none), flush=True)
    bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT"); jb = rig.data.edit_bones["jaw"]; jd = jb.tail - jb.head; jb.head = V((0, 6.95, 3.35)); jb.tail = jb.head + jd; bpy.ops.object.mode_set(mode="OBJECT")          # the hinge of the jaw, exactly where the head was sculpted around it
    D = Dragon(rig); I = showreel(D); at = lambda q: I["pre"] + int(np.argmax(I["Q"] > q)); m = I["m"]
    if clips:
        P = I["P"]; q0 = m["start"]
        def idle(t, c): T = 4.5 * 2; w = c * 2 * np.pi; f = coilsway(lambda s: P.at(q0 + np.asarray(s) - o_n), t, 1.); return f, (lambda s: P.at(q0 + np.asarray(s) - o_n, "u")), dict(perch=1., sit=float(sm((3.4 - P.at(q0 - o_n - 17.)[2]) / 1.3)), fold=.96, jaw=.6 + .6 * S1(t / 3), nod=-4, tilt=5 * S1(t / 4.5 - .1))
        loopclip(D, "A_Halfsong_Idle_Coil", 216, 3, idle, 2)
        gz = lambda t: lambda s, b: np.stack([.35 * np.sin(2 * np.pi * (b / 26 - t * 1.0)), 0 * s, .55 * np.sin(2 * np.pi * (b / 15 - t * 2.0)) * np.interp(b, [0, 8, 40], [.25, .8, 1.])], -1)
        loopclip(D, "A_Halfsong_Gallop", 24, 1, lambda t, c: (*level(D, 3.6, gz(t)), dict(gallop=1, stride=2.0, fold=.85, fast=1, jaw=4)), 5)
        sw = lambda t: lambda s, b: np.stack([1.5 * np.sin(2 * np.pi * (b / 22 - t * .6)) * np.interp(b, [0, 10, 48], [.35, .8, 1.25]), 0 * s, 1.25 * np.sin(2 * np.pi * (b / 22 - t * .6) + 1.6) * np.interp(b, [0, 10, 48], [.3, .8, 1.1])], -1)
        loopclip(D, "A_Halfsong_Swim", 120, 2, lambda t, c: (*level(D, 3.5, sw(t)), dict(paddle=1, fold=0., flap=.55, wingrate=1.0, fast=1, jaw=.8)), 2)
        slice_(D, I, "A_Halfsong_Roar", IDLE - 4, IDLE + ROAR); slice_(D, I, "A_Halfsong_Strike", IDLE + ROAR - 4, at(m["ground"] + 6)); slice_(D, I, "A_Halfsong_Loop", at(m["loop"] - 6), at(m["out"] + 34)); slice_(D, I, "A_Halfsong_Corkscrew", at(m["cork"] - 4), at(m["corkend"] + 12)); slice_(D, I, "A_Halfsong_CoilDown", at(m["home"] - 26), I["end"])
    a = slice_(D, I, "A_Halfsong_Showreel", 1, I["end"]); D.knock(SP.score(I["song"])[0]); S.frame_start, S.frame_end = 1, I["end"]; [S.timeline_markers.new(k, frame=f_) for k, f_ in (("Coiled", 1), ("Roar", IDLE), ("Strike", I["pre"]), ("Gallop", at(m["ground"])), ("Climb, the song starts", I["song"]), ("Loops", at(m["loop"])), ("Turn", at(m["out"] + 10)), ("Corkscrew", at(m["cork"])), ("Coil", at(m["home"])))]; waves(D, I); S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); import json; json.dump(dict(tolls=[int(q) for q in I["tolls"]], hits=[list(map(float, h)) for h in I["hits"]], roar=[IDLE, IDLE + ROAR], song=I["song"], end=I["end"], pre=I["pre"], marks={k: at(v) for k, v in m.items()}), open("/tmp/game/info.json", "w")); print("SAVED", os.path.getsize(OUT) // 1000000, "MB", [x.name for x in bpy.data.actions], flush=True)
def scenery(S):
    """A simple valley under a big evening sky, so speed and height can be seen."""
    w = bpy.data.worlds.new("Sky"); S.world = w; w.use_nodes = True; T = w.node_tree; bg = T.nodes["Background"]; tc = T.nodes.new("ShaderNodeTexCoord"); sp = T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(tc.outputs["Generated"], sp.inputs[0]); rp = T.nodes.new("ShaderNodeValToRGB"); T.links.new(sp.outputs[2], rp.inputs[0]); e = rp.color_ramp.elements; e[0].position, e[0].color = 0., (.42, .44, .47, 1); e[1].position, e[1].color = .55, (.035, .085, .20, 1); x = e.new(.10); x.color = (.24, .33, .44, 1)
    mp = T.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.6, 1.6, 5.5); T.links.new(tc.outputs["Generated"], mp.inputs[0]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.2; nz.inputs["Detail"].default_value = 7; nz.inputs["Roughness"].default_value = .58; T.links.new(mp.outputs[0], nz.inputs[0]); cr = T.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position, cr.color_ramp.elements[1].position = .50, .72; T.links.new(nz.outputs[0], cr.inputs[0]); mx = T.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (.62, .60, .60, 1); T.links.new(cr.outputs[0], mx.inputs[0]); T.links.new(rp.outputs[0], mx.inputs[6]); T.links.new(mx.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .75
    n = 220; g = np.linspace(-420, 420, n); X, Y = np.meshgrid(g, g + 50, indexing="ij"); r = np.hypot((X + 12) / 1.0, (Y - 60) / 1.5); h = sum(np.sin(X * f_ * c + Y * f_ * s_ + p_) * a_ for f_, c, s_, p_, a_ in ((.021, .8, .6, 1, 1.), (.034, -.5, .86, 2, .7), (.055, .95, -.3, .5, .42), (.09, .2, .98, 4, .25), (.15, -.8, .6, 3, .13), (.24, .5, .87, 1, .07))); Z = np.clip((r - 75) / 230, 0, 1.4) ** 1.5 * (62 + 34 * h) + .35 * h * np.clip(r / 60, .2, 1) - .3; v = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(n * n).reshape(n, n); f = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new("Valley"); me.from_pydata(v.tolist(), [], f.tolist()); me.polygons.foreach_set("use_smooth", np.ones(len(f), bool)); o = bpy.data.objects.new("Valley", me); S.collection.objects.link(o)
    m = bpy.data.materials.new("Valley"); m.use_nodes = True; T = m.node_tree; p = T.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value = .95; p.inputs["Specular IOR Level"].default_value = .15; tc = T.nodes.new("ShaderNodeTexCoord"); a1 = T.nodes.new("ShaderNodeTexNoise"); a1.inputs["Scale"].default_value = .045; a1.inputs["Detail"].default_value = 9; T.links.new(tc.outputs["Object"], a1.inputs[0]); c1 = T.nodes.new("ShaderNodeValToRGB"); c1.color_ramp.elements[0].position, c1.color_ramp.elements[0].color = .36, (.028, .042, .019, 1); c1.color_ramp.elements[1].position, c1.color_ramp.elements[1].color = .68, (.100, .108, .046, 1); T.links.new(a1.outputs[0], c1.inputs[0]); a2 = T.nodes.new("ShaderNodeTexNoise"); a2.inputs["Scale"].default_value = 1.3; a2.inputs["Detail"].default_value = 6; T.links.new(tc.outputs["Object"], a2.inputs[0]); bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .7; bp.inputs["Distance"].default_value = .5; T.links.new(a2.outputs[0], bp.inputs["Height"]); T.links.new(bp.outputs[0], p.inputs["Normal"])
    # far things fade into the air
    cd = T.nodes.new("ShaderNodeCameraData"); mr = T.nodes.new("ShaderNodeMapRange"); mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[4].default_value = 70, 520, .92; T.links.new(cd.outputs["View Distance"], mr.inputs[0]); T.links.new(c1.outputs[0], p.inputs["Base Color"]); em = T.nodes.new("ShaderNodeEmission"); em.inputs[0].default_value = (.30, .355, .42, 1); em.inputs[1].default_value = .75; mm = T.nodes.new("ShaderNodeMixShader"); T.links.new(mr.outputs[0], mm.inputs[0]); T.links.new(p.outputs[0], mm.inputs[1]); T.links.new(em.outputs[0], mm.inputs[2]); T.links.new(mm.outputs[0], next(q for q in T.nodes if q.type == "OUTPUT_MATERIAL").inputs[0]); me.materials.append(m)
    # a scatter of standing stones along the run
    rng = np.random.default_rng(5); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1); st = bpy.context.object; c = A([q.co for q in st.data.vertices]); c *= 1 + .22 * np.sin(c @ A([3.1, 2.2, 4.])[:, None] + A([1.])) + .10 * np.sin(c @ A([9.1, 7.2, 8.])[:, None]); st.data.vertices.foreach_set("co", c.astype(np.float32).ravel()); sm_ = bpy.data.materials.new("Stone"); sm_.use_nodes = True; sm_.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (.055, .056, .052, 1); sm_.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .9; st.data.materials.append(sm_)
    for q in range(90):
        x, y = rng.uniform(-75, 60), rng.uniform(-45, 175)
        if min(abs(x), np.hypot(x, y) - 14) < 9 or (abs(x + 30) < 8 and y < 40): continue
        k = rng.uniform(.6, 2.8); d = bpy.data.objects.new("Stone", st.data); S.collection.objects.link(d); d.location = (x, y, -.2); d.scale = (k, k * rng.uniform(.7, 1.3), k * rng.uniform(.7, 2.2)); d.rotation_euler = (rng.uniform(-.2, .2), rng.uniform(-.2, .2), rng.uniform(0, 6))
    st.location = (0, 0, -30); [bpy.data.objects.remove(l) for l in [l for l in bpy.data.objects if l.type == "LIGHT"]]; l = bpy.data.lights.new("Sun", "SUN"); l.energy = 4.2; l.angle = .02; l.color = (1, .87, .70); s = bpy.data.objects.new("Sun", l); S.collection.objects.link(s); s.rotation_euler = V((-.60, -.42, -.52)).to_track_quat("-Z", "Y").to_euler()
def shots(I):
    """Which camera is running at each moment."""
    m, pre = I["marks"], I["pre"]; return [(1, "coil"), (pre + 17, "run"), (m["climb"] - 4, "loops"), (m["out"] + 14, "turn"), (m["cork"] - 6, "cork"), (m["corkend"] + 46, "home")]
def film(frames, size=(640, 360), spp=6, out="/tmp/game/film/"):
    import json; os.makedirs(out, exist_ok=True); bpy.ops.wm.open_mainfile(filepath=OUT); S = bpy.context.scene; I = json.load(open("/tmp/game/info.json")); rig = bpy.data.objects["Halfsong_skeleton"]; scenery(S); S.render.engine = "CYCLES"; C = S.cycles; C.samples = spp; C.use_denoising = True; C.max_bounces = 4; C.transparent_max_bounces = 28; C.caustics_reflective = C.caustics_refractive = False; S.render.use_persistent_data = True; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = *size, 100; S.render.image_settings.file_format = "JPEG"; S.render.image_settings.quality = 94; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .32; S.render.use_motion_blur = False
    cam = S.camera or bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera")); S.camera = cam; cam.data.clip_end = 2000; act = rig.animation_data.action; W = lambda n: A(rig.matrix_world @ rig.pose.bones[n].head); SH = shots(I); trace = "/tmp/game/trace.npz"
    if not os.path.exists(trace):                                  # first note where his chest, head and middle are in every frame, then smooth it: that is a steady cameraman
        T_ = [];  hide = [o for o in bpy.data.objects if o.type == "MESH"]; [setattr(o, "hide_viewport", True) for o in hide]
        for fr in range(1, I["end"] + 1): S.frame_set(fr); T_.append([W("root"), W("head"), W("back20"), W("back45")])
        [setattr(o, "hide_viewport", False) for o in hide]; np.savez(trace, a=A(T_))
    a = np.load(trace)["a"]; ch, hd, mi, tl = (gaussian_filter1d(a[:, k], 5, axis=0, mode="nearest") for k in range(4))
    for fr in frames:
        if os.path.exists(out + "%04d.jpg" % fr): continue
        nm, f0 = [(n, f) for f, n in SH if f <= fr][-1]; i = fr - 1; u = fr - f0; c, h, b, e = ch[i], hd[i], mi[i], tl[i]
        if nm == "coil": at, to, ln = A([10.5 - .012 * u, 27.5, 5.2 + .008 * u]), A([.3, 2.5, 8.2]) * .70 + h * .30, 25
        elif nm == "run": at, to, ln = c * (1, 1, 0) + A([25, 15, 3.6]), c * .75 + b * .25 + A([0, 1.5, .8]), 20
        elif nm == "loops": at, to, ln = A([47, 74 + .05 * u, 9.5]), c * .3 + h * .2 + b * .3 + A([9, 101, 19]) * .2, 24
        elif nm == "turn": at, to, ln = A([-6, 92, 13]), c * .5 + b * .25 + h * .25, 21
        elif nm == "cork": at, to, ln = A([2, c[1] - 12, 15 - 5 * float(sm((fr - I["marks"]["corkend"]) / 46))]), c * .5 + b * .5 + A([0, 3 - 2 * float(sm((fr - I["marks"]["corkend"]) / 46)), 0]), 22
        else: at, to, ln = A([12.5, 25, 7.5]), (lambda z_: A([-1.0, 3.5, 7.4]) * (.25 + .5 * z_) + (c * .35 + h * .65) * (.75 - .5 * z_))(float(sm((u - 20) / 90))), 23
        cam.location = at; cam.data.lens = ln; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); S.frame_set(fr); S.render.filepath = out + "%04d.jpg" % fr; bpy.ops.render.render(write_still=True); print("photo", fr, nm, flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "build": build("quick" not in sys.argv)
    elif sys.argv[1] == "film": film([int(q) for q in sys.argv[2].split(",")] if "," in sys.argv[2] else range(*map(int, sys.argv[2].split(":"))), tuple(map(int, sys.argv[3].split("x"))), int(sys.argv[4]), sys.argv[5] if len(sys.argv) > 5 else "/tmp/game/film/")
