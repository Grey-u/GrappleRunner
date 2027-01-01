"""
knifeback.py  -  Knife-back armadillo (floors 4 and 8): nine-banded armadillo + volcanic glass, about 2.3 m with its tail.
Every one of its nine bands grows a row of obsidian blades. When it is frightened it curls up and rolls downhill as a ball of razors. It can't steer.
Built from a photo: hexagon scales on the shoulder and hip shields, long triangle scales in two colours on the bands, leaf-shaped ears, a scaled snout.
Metres. y = forwards, z = up.   Run: python3 knifeback.py <picture or blend> <size> <samples> [film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(H_, p)) for p in ("../../Enemies", "../Drumbeetle", "../Engine")]; from drumbeetle import *; from shards import flake
SH, HI, BD, NB, R = .40, .46, .074, 9, .262                                              # lengths of the two shields and of a band; how many bands; size of the rolled ball
S_ = {"hip": 0.}; x_ = HI / 2
for i in range(NB): x_ += (HI / 2 if i == 0 else BD / 2) * (i == 0) + BD * (i > 0) + (BD / 2 if i == 0 else 0) - (HI / 2 if i == 0 else 0); S_["band%d" % (i + 1)] = x_
S_["shoulder"] = x_ + BD / 2 + SH / 2; S_["head"] = S_["shoulder"] + SH / 2 + .02; S_["tail0"] = -HI / 2 - .01; [S_.__setitem__("tail%d" % i, S_["tail0"] - .135 * i) for i in range(1, 6)]; MID = S_["band5"]
HW, HD = .315, .335                                                                      # half width of the shell, and how deep its sides come down
def section(a, w=1., d=1.): return HW * w * np.sin(a) * (1 + .05 * np.cos(2 * a)), -HD * d * (1 - np.cos(a)) / (1 - np.cos(1.72))
def plate(L, n, m, taper, seed, kind):
    """One plate in its own space: its middle line lies along y at z = 0, the sides hang down. taper(t) gives (width, depth, drop) at each end, t from -1 (back) to 1 (front)."""
    t, v = np.linspace(-1, 1, n), np.linspace(-1, 1, m); w, d, dr = taper(t); a = v * 1.72; x, z = section(a[None], w[:, None], d[:, None]); y = np.repeat((t * L / 2)[:, None], m, 1); bow = kind == "band"; y = y - (.030 if bow else 0) * (1 - np.cos(a))[None]; G = np.stack([x, y, z + dr[:, None]], -1); P, F, N, top, dd = shell(G, .0095 if bow else .012); T, V_ = np.tile(np.repeat(t, m), 2), np.tile(np.tile(v, n), 2); arc = V_ * .62; Y = T * L / 2; n1, n2, n3 = noise(P + seed, .9, 3, 3), noise(P + seed, 5, 4, 4), noise(P, 22, 5, 3); side = ss(.42, .92, np.abs(V_) + .06 * n2)
    dark, mid_, pink = mixc((.020, .020, .023), (.050, .048, .050), np.clip(.5 + .5 * n2, 0, 1)), mixc((.050, .043, .042), (.105, .083, .076), np.clip(.5 + .5 * n2, 0, 1)), mixc((.20, .120, .096), (.36, .235, .185), np.clip(.5 + .45 * n2 + .25 * n3, 0, 1))
    if bow:                                                                              # long pale triangles pointing forwards, dark ones between them pointing back
        wd = .0245; q = (arc + .0012 * n3) / wd; tri = np.abs(q % 1 - .5) * 2; u = np.clip((T + 1) / 2 + .02 * n3, 0, 1); inside = (1 - u * .92) - tri; ed = np.exp(-(inside / .10) ** 2); pale = ss(-.05, .05, inside); h = .0030 * pale * np.clip(1 - tri / np.maximum(1 - u * .92, .05), 0, 1) ** .5 + .0014 * (1 - pale) - .0022 * ed; lip = ss(-.80, -.93, T); c = mixc(dark, mixc(mid_, pink, .22 + .78 * side), pale * (1 - .6 * ss(.4, .9, u))); c = mixc(c, (.012, .010, .010), ed * .7 * (1 - .5 * lip)); h = h + .0022 * lip
    else:                                                                                # rosettes: one round scale in the middle, small ones packed round it
        s = .0235; X, Yh = arc / s, Y / s; row = np.round(Yh / .866); xo = X - .5 * (row % 2); best = np.full(len(P), 9.); idv = np.zeros(len(P))
        for dr_ in (-1, 0, 1):
            rw = row + dr_; o = .5 * (np.mod(rw, 2)); cx = np.round(X - o) + o; dx, dy = X - cx, (Yh - rw * .866); rr = np.sqrt(dx ** 2 + dy ** 2); s_ = rr < best; best = np.where(s_, rr, best); idv = np.where(s_, np.sin(cx * 12.9 + rw * 78.2) * 43758.5 % 1, idv)
        dome_ = np.sqrt(np.clip(1 - (best / .47) ** 2, 0, 1)); h = .0036 * dome_ - .0010; c = mixc(dark, mixc(mid_, pink, .10 + .80 * side), np.clip(dome_ * (.55 + .5 * side) + .25 * (idv - .5), 0, 1)); c = mixc(c, (.014, .012, .012), ss(.42, .54, best) * .8); rimm = ss(.88, .97, np.abs(T)); h = h + .003 * rimm
    P = P + N * (top * (h + .004 * n1 + .0008 * n3))[:, None]; g = np.random.default_rng(seed); scar = np.zeros(len(P))
    for _ in range(3 if bow else 10): cc = P[g.integers(len(P) // 2)]; dr2 = unit(g.normal(size=3)); ln = g.uniform(.02, .09); wv = P - cc; tt = np.clip(wv @ dr2, -ln, ln); scar = np.maximum(scar, np.exp(-(np.linalg.norm(wv - tt[:, None] * dr2, axis=1) / .0022) ** 2))
    P = P - N * (top * scar * .0018)[:, None]; c = mixc(c, (.42, .31, .25), scar * .6); dust = np.clip(ss(.2, .9, n1 + .4 * n2) * .30 + side * .30 * ss(-.3, .6, n2), 0, 1); c = mixc(c, (.21, .155, .105), dust); c = mixc(c, (.05, .032, .028), 1 - top); return P, F, np.clip(c, 0, 1), np.clip(.46 + .10 * n2 + .30 * dust - .12 * n3 * 0, .25, .95), a
def glass(p, f, seed):
    """Obsidian: black, but thin edges let brown light through; a faint grey flow band; a rough white-grey skin where it grew from the shell."""
    q = p * 5 + seed; ln = p[:, 0] / p[:, 0].max(); band = np.sin(p[:, 0] * 45 + p[:, 1] * 130 + 2.4 * noise(q, .6, 9)); c = mixc((.0045, .0045, .0055), (.016, .015, .017), np.clip(.5 + .5 * noise(q, 1, 7), 0, 1)); c = mixc(c, (.040, .036, .036), ss(.55, 1, band) * .5); root = ss(.16, .04, ln + .04 * noise(q, 4, 8)); c = mixc(c, (.20, .175, .15), root * .8); return np.clip(c, 0, 1), np.clip(.055 + .05 * np.clip(noise(q, 3, 6), 0, 1) + .6 * root, .04, .9)
def blades():
    """Six different blades, knapped the way a stone knife is, x = out from the shell."""
    out = []
    for k, (ln, w) in enumerate(((.150, .038), (.160, .034), (.132, .040), (.150, .032), (.140, .037), (.165, .038))): p, f, c = flake(50 + k, [(-.012, 0, 0), (ln * .45, .002 * (k % 3 - 1), 0), (ln, .010 * (k % 2 - .5), 0)], ([0, .15, .45, .8, 1], [w * .62, w * .85, w, w * .62, .0008]), ([0, .15, .45, .8, 1], [w * .55, w * .80, w * .92, w * .5, .0008]), w * .30, 120, 36, .017); out.append((p, f, *glass(p, f, k)))
    return out
def merge(L):
    V_, F_, C_, R_, n = [], [], [], [], 0
    for v, f, c, r in L: V_.append(v); F_.append(f + n); C_.append(c); R_.append(r); n += len(v)
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_), np.concatenate(R_)
def row(B, g, y, zs, span, k, size, tilt=.62, w=1., d=1., drop=0.):
    """A row of blades across a plate, biggest on the spine, leaning back."""
    L = []
    for i in range(k):
        v = -span + 2 * span * (i + .5) / k + g.normal(0, .012); a = v * 1.72; x, z = section(np.array([a]), w, d); x1, z1 = section(np.array([a + .02]), w, d); tg = unit(A([x1[0] - x[0], 0, z1[0] - z[0]])); nr = np.cross(tg, (0, 1, 0)); nr = nr if nr[2] > 0 or abs(v) > .5 and nr[0] * x[0] > 0 else -nr; s = size * (1 - .62 * abs(v / span) ** 1.7) * g.uniform(.82, 1.15); t = tilt + g.normal(0, .07); ax = unit(nr * np.cos(t) - A([0, 1, 0]) * np.sin(t) + tg * g.normal(0, .08)); ay = unit(np.cross(tg, ax)); ay = unit(ay + tg * g.normal(0, .10)); ay = unit(ay - (ay @ ax) * ax); az = np.cross(ax, ay); p, f, c, r = B[g.integers(len(B))]; M = np.stack([ax, ay, az], 1); L.append((p * s @ M.T + A([x[0], y - .030 * (1 - np.cos(a)) * (zs is None), z[0] + drop]), f, c, r))
    return L
# ---- where each piece sits: the back is one line of fixed length that can be bent. bend 0 = walking, 1 = rolled into a ball
def back(s, bend, top):
    """Position and tilt on the back line, s metres from the middle band. The line keeps its length whatever the bend, so the bands slide and never stretch."""
    k0 = .55; k = k0 + (1 / R - k0) * bend; a = -k * (s - MID); return A([0, np.sin(-a) / k, top - (1 - np.cos(a)) / k]), a
TAIL_WALK = (.30, .22, .06, -.12, -.22, -.12); BEAT = lambda w, t, i: .10 * w * np.sin(t - .7 * i)
def frames(bend, top, w=0., t=0.):
    """Where every plate is. The bands follow the bent back line. Each shield is pinned to it by the edge that touches the bands. Head and tail hang on the shields and fold inwards as the ball closes."""
    Rx, Rz, T_ = (lambda a: Matrix.Rotation(a, 4, "X")), (lambda a: Matrix.Rotation(a, 4, "Z")), (lambda *q: Matrix.Translation(V(q))); at = lambda s_: (lambda q: T_(.012 * w * np.sin(t + 3 * s_), *q[0][1:]) @ Rx(q[1]) @ Rz(.05 * w * np.sin(t + 3 * s_)))(back(s_, bend, top)); O = {n: at(S_[n]) for n in S_ if n.startswith("band")}; e1, e0 = S_["shoulder"] - SH / 2, S_["hip"] + HI / 2
    O["shoulder"] = at(e1) @ T_(0, SH / 2, 0); O["hip"] = at(e0) @ T_(0, -HI / 2, 0); mix_ = lambda a, b: a + (b - a) * bend
    O["head"] = O["shoulder"] @ T_(0, SH / 2 + mix_(.0, .035), mix_(-.075, -.195)) @ Rx(mix_(.36, -.95) + .07 * w * np.sin(2 * t)) @ Matrix.Diagonal((*(mix_(1., .70),) * 3, 1)); k = mix_(1., .25); O["ears"] = O["head"] @ T_(0, 0, mix_(0, -.12)) @ Matrix.Diagonal((k, k, k, 1)); M = O["hip"] @ T_(0, -HI / 2 + mix_(.045, .070), mix_(-.120, -.150))
    k = 1 - .58 * min(1., bend * 4); O["gut"] = at(MID) @ T_(0, 0, mix_(-.34, -R)) @ Matrix.Diagonal((k, k, k, 1))                 # the belly tucks in, or it would bulge out of the ball
    for i in range(6): M = M @ (T_(0, -.135, 0) if i else Matrix.Identity(4)) @ Rx(mix_(TAIL_WALK[i], .62 if i else .75)) @ Rz(BEAT(w, t, i)); O["tail%d" % i] = M.copy()
    return O
def build(lite=False):
    g = np.random.default_rng(6); sm = lambda nm, **k: rough_mat(mat(nm, attr="Col", **k)); sc, gl, sk, cl = sm("Scale", bump=.12, scale=420, coat=.08), sm("Obsidian", coat=.4, spec=.6), sm("Skin", bump=.35, scale=300, sss=.06), sm("Claw", coat=.2); B = blades(); ob = {}; col = lambda nm, L, m: (lambda q: ob.setdefault(nm, []).append(add(nm + "_" + m.name, q[0], q[1], m, np.clip(q[2], 0, 1), dict(Ro=q[3]))))(merge(L)); one = lambda t, *p: tuple(tab(t, [-1, -.5, 0, .5, 1], q) for q in p)
    P, F, c, ro, _ = plate(HI, 420, 760, lambda t: one(t, [.62, .88, 1.0, 1.02, 1.0], [.66, .90, 1.0, 1.0, 1.0], [-.175, -.070, -.018, .000, .0]), 11, "shield"); col("hip", [(P, F, c, ro)], sc); q = []
    for y, sp, k, s_, w, dr in ((.13, .80, 15, .80, 1.01, .002), (.03, .74, 13, .72, 1., -.006), (-.07, .66, 11, .60, .93, -.045), (-.16, .52, 8, .48, .80, -.110)): q += row(B, g, y, 1, sp, k, s_, .72, w, 1., dr)
    col("hip", q, gl)
    for i in range(NB): f_ = 1 + .02 * np.sin(np.pi * (i + .5) / NB); P, F, c, ro, _ = plate(BD * 1.45, 90, 1500, lambda t: (np.full(len(t), f_) + .012 * (t < -.2) * 1. - .010 * (t + 1), np.full(len(t), f_), .004 - .007 * (t + 1) / 2), 20 + i, "band"); col("band%d" % (i + 1), [(P, F, c, ro)], sc); col("band%d" % (i + 1), row(B, g, -.030, None, .86, 17 + i % 2, 1.0 if 1 < i < 7 else .90, .60, f_ + .01, f_), gl)
    P, F, c, ro, _ = plate(SH, 400, 760, lambda t: one(t, [1.0, 1.0, .96, .84, .60], [1., 1., .96, .84, .66], [.0, -.004, -.024, -.082, -.185]), 12, "shield"); col("shoulder", [(P, F, c, ro)], sc); q = []
    for y, sp, k, s_, w, dr in ((-.12, .78, 14, .78, 1., .0), (-.02, .68, 12, .66, .97, -.020), (.08, .52, 9, .50, .87, -.058)): q += row(B, g, y, 1, sp, k, s_, .72, w, .97, dr)
    col("shoulder", q, gl)
    # head: origin on the back line at the neck, snout forwards and down
    C = Clay(); C.pill("h", (0, -.10, -.19), (0, .06, -.185), .105, .100, .05, mirror=0); C.pill("h", (0, .06, -.180), (0, .20, -.235), .094, .054, .05, (1, 0, 0), .92, mirror=0); C.pill("h", (0, .20, -.235), (0, .385, -.315), .053, .028, .04, mirror=0); C.ball("h", (0, .405, -.322), (.027, .024, .021), melt=.015, mirror=0); C.ball("h", (.066, .105, -.190), (.030, .040, .024), melt=.02); C.ball("h", (.090, .118, -.197), (.017, .014, .011), melt=.006, cut=1); C.ball("h", (.013, .428, -.318), (.006, .007, .006), melt=.004, cut=1); C.pill("h", (0, .10, -.275), (0, .36, -.345), .040, .018, .03, mirror=0)
    v, f = C.skin((-.2, -.25, -.45), (.2, .47, .0), (.0030)); N = C.normal(v, .0015); n_ = noise(v, 14, 30, 3); cr = cells(v, .019, 31); up_ = ss(.05, .30, N[:, 2] + .10 * n_); n1, n2 = noise(v, 3, 32, 4), noise(v, 14, 33, 3); eye = np.linalg.norm(np.c_[np.abs(v[:, 0]), v[:, 1:]] - A([.085, .118, -.197]), axis=1); up_ = np.maximum(up_, ss(.03, -.05, v[:, 1])) * ss(.018, .035, eye); v = v + N * (up_ * (.0022 * (1 - cr) - .0012) + .0012 * n2 * (1 - up_))[:, None]; c = mixc(mixc((.20, .125, .100), (.36, .245, .20), np.clip(.5 + .5 * n1 + .2 * n2, 0, 1)), mixc((.050, .043, .042), (.190, .135, .112), np.clip(.4 + .5 * n1 + .3 * ss(.1, .35, v[:, 1]), 0, 1)), up_); c = mixc(c, (.018, .014, .013), up_ * cr * .75); c = mixc(c, (.030, .022, .020), ss(.032, .016, eye) * .8); c = mixc(c, (.10, .055, .050), ss(.395, .415, v[:, 1])); L = [(v, f, c, .62 - .12 * up_ + .05 * n2)]
    for sg in (-1, 1):
        n, m = 90, 70; u, w = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); wd = .043 * np.sin(np.pi * np.clip(u * .93 + .05, 0, 1) ** .72) ** .75 + .006 * (1 - u); an = w * 1.25 * (1 - .45 * u); root, ax = A([sg * .047, .040, -.098]), unit(A([sg * .34, -.20, 1.])); fr = unit(A([sg * .45, .9, .0])); fr = unit(fr - (fr @ ax) * ax); sd = np.cross(ax, fr); G = root + ax * (u * .145)[..., None] + sd * (wd * np.sin(an) / .95)[..., None] - fr * (wd * (np.cos(an) - .5) * .9 + .012 * u ** 2)[..., None]; P, F, Nq, top, dd = shell(G, .0032); q = noise(P, 9, 35 + sg, 4); P = P + Nq * (.0008 * noise(P, 40, 36, 3))[:, None]; L.append((P, F, mixc((.105, .062, .055), (.29, .175, .150), np.clip(.5 + .6 * q, 0, 1)), .6 + .08 * q))
    col("head", L[:1], sk); col("ears", L[1:], sk)
    for sg in (-1, 1): th, ph = np.meshgrid(np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 60), indexing="ij"); E = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3) * .0145 + (sg * .078, .117, -.196); EF = grid(40, 60); EF = EF if (vnorm(E, EF) * (E - E.mean(0))).sum() > 0 else EF[:, ::-1]; col("head", [(E, EF, np.tile((.010, .006, .005), (len(E), 1)), np.full(len(E), .05))], gl)
    # tail: rings of armour, a small blade or two on each of the first ones
    for i in range(6):
        L0 = .135; n, m = 200, 260; u = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); r0 = .098 * (1 - i / 6.6) ** 1.05; r1 = .098 * (1 - (i + 1) / 6.6) ** 1.05 + .002; ur, ar_ = np.repeat(u, m), np.tile(a, n); rad = r0 + (r1 - r0) * ur; k_ = 3 if i < 4 else 2; ph = (ur * k_) % 1; sc_ = np.round(2 * np.pi * r0 / .021); tri = np.abs((ar_ * sc_ / (2 * np.pi) + .5 * (np.floor(ur * k_) % 2)) % 1 - .5) * 2; end = ss(0, .06, ur) * (1 if i < 5 else ss(1.0, .90, ur) ** .5); rad = rad * (1 + .10 * (1 - ph) ** 1.5 * (i < 6)) * np.maximum(end, .02) + .0022 * np.clip(1 - tri ** 3, 0, 1); P = np.c_[rad * np.cos(ar_), .012 - ur * L0 * 1.08, rad * np.sin(ar_) - .098 - .012]; ii = np.arange(n * m).reshape(n, m); jj = np.roll(ii, -1, 1); F = np.stack([ii[:-1], jj[:-1], jj[1:], ii[1:]], -1).reshape(-1, 4); F = F if (vnorm(P, F)[:, 2] * np.sin(ar_)).sum() > 0 else F[:, ::-1]; q = noise(P + i, 6, 38, 4); c = mixc(mixc((.060, .050, .048), (.13, .095, .080), np.clip(.5 + .5 * q, 0, 1)), mixc((.24, .15, .12), (.40, .27, .215), np.clip(.5 + .5 * q, 0, 1)), ss(.35, .8, ph)); c = mixc(c, (.016, .013, .013), np.clip(ss(.90, 1, tri) * .7 + ss(.05, .0, ph) * .8, 0, 1)); col("tail%d" % i, [(P, F, c, .55 + .1 * q)], sc); q = []
        for s_ in range(3 if i < 3 else 2 if i < 5 else 0):
            for off in ((-.5, .5) if i < 3 else (0,)): p, f, c, r = B[g.integers(6)]; an = np.pi / 2 + off * .9; ax = unit(A([np.cos(an) * .75, -.75, np.sin(an) * .75])); ay = unit(A([0, 1, 0]) - ax * ax[1]); M = np.stack([ax, ay, np.cross(ax, ay)], 1); y = -.02 - s_ * .045; rr = r0 + (r1 - r0) * (-y / L0); q.append((p * (.42 - .055 * i) * g.uniform(.85, 1.1) @ M.T + A([rr * np.cos(an), y, rr * np.sin(an) - .110]), f, c, r))
        if q: col("tail%d" % i, q, gl)
    return ob, (sk, cl)
TOP = .655                                                                               # height of the middle band when walking
LEG = {}                                                                                 # hip/shoulder, knee, foot (right side), in walking space
def legs():
    yb = lambda n: back(S_[n], 0, TOP)[0][1]; f, h = yb("shoulder"), yb("hip"); LEG.update(front=tuple(map(A, ((.185, f + .02, .30), (.215, f - .035, .165), (.205, f + .045, .035)))), hind=tuple(map(A, ((.180, h + .03, .30), (.225, h + .13, .185), (.215, h + .035, .035))))); return LEG
def hide():
    """Belly, legs and feet: soft wrinkled skin under the armour."""
    legs(); C = Clay(); a, b = back(S_["hip"] - .10, 0, TOP)[0], back(S_["shoulder"] + .12, 0, TOP)[0]; m_ = back(MID, 0, TOP)[0]; C.pill("belly", a + (0, 0, -.27), m_ + (0, 0, -.375), .115, .155, .08, (1, 0, 0), 1.45, mirror=0); C.pill("belly", m_ + (0, 0, -.375), b + (0, 0, -.225), .155, .105, .08, (1, 0, 0), 1.35, mirror=0)
    for nm, (h, k, f) in LEG.items():
        s = 1.12 if nm == "hind" else 1.; C.pill(nm, h, k, .082 * s, .058 * s, .05); C.pill(nm, k, f + (0, -.005, .035), .056 * s, .037 * s, .03); C.pill(nm, f + (0, -.02, .008), f + (0, .055, .0), .036 * s, .032, .02, (0, 0, 1), 1.7)
        for t in range(4): x = (t - 1.5) * .023; C.pill(nm, f + (x, .045, .004), f + (x * 1.25, .098 - .010 * abs(t - 1.3), -.006), .0145, .0125, .010)
    v, f = C.skin((-.5, -1.0, -.02), (.5, 1.1, .62), .0048); N = C.normal(v, .002); n1, n2, n3 = noise(v, 2.5, 41, 4), noise(v, 10, 42, 3), noise(v, 36, 43, 3); cr = cells(v + .008 * np.stack([noise(v, 9, q, 3) for q in (45, 46, 47)], 1), .023, 44, (1, 1, 1.7)) ** 1.4; low = ss(.20, .10, v[:, 2]); fold = np.exp(-(np.sin(v[:, 2] * 150 + 3 * n1) / .35) ** 2) * ss(.32, .22, v[:, 2]) * ss(.05, .10, v[:, 2]); knob = low * (1 - cells(v, .014, 48)); v = v + N * (.004 * n1 + .0014 * n2 - .0030 * cr * (1 - low) - .0035 * fold + .0016 * knob)[:, None]; c = mixc((.155, .098, .080), (.315, .215, .175), np.clip(.5 + .5 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.050, .034, .030), np.clip(.7 * cr + .7 * fold, 0, 1) * .7); c = mixc(c, mixc((.05, .042, .040), (.15, .115, .10), np.clip(.5 + .5 * n2, 0, 1)), low * (.35 + .5 * knob)); c = mixc(c, (.16, .105, .065), ss(.09, .02, v[:, 2] + .02 * n2) * .7); return v, f, np.clip(c, 0, 1), np.clip(.70 + .06 * n2, .4, 1)
def claws():
    out = []
    for nm, (h, k, f) in LEG.items():
        for sg in (-1, 1):
            for t in range(4): x = (t - 1.5) * .023 * 1.25; ln = (.062 if nm == "front" else .044) * (1 - .18 * abs(t - 1.4)); p = f * (sg, 1, 1) + (sg * x, .096 - .010 * abs(t - 1.3), -.004); v, ff = tube(spline([p + (0, -.012, .002), p + (0, ln * .5, .006), p + (0, ln, -.022)], 40), np.interp(np.linspace(0, 1, 40), [0, .3, 1], [.0085, .0082, .0008]), 16, squash=1.25); q = noise(v, 30, 49, 3); out.append((v, ff, mixc((.11, .075, .050), (.40, .32, .235), np.clip(.45 + .5 * q + 4 * (v[:, 1] - p[1]), 0, 1)), .35 + .1 * q))
    return merge(out)
def rig(ob, skins, S):
    """One bone for each plate. They are not chained: every frame each plate is told exactly where on the bent back line it belongs."""
    sk, cl = skins; ar = bpy.data.objects.new("KnifebackRig", bpy.data.armatures.new("KnifebackRig")); S.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); E = ar.data.edit_bones; r = E.new("root"); r.head, r.tail = V((0, 0, 0)), V((0, .2, 0)); F0 = frames(0., TOP); rest = {}
    for n in [*ob, "gut"]: M = F0[n]; p = M.translation; e = E.new(n); e.head = V(p); e.tail = V(p) + M.to_3x3() @ V((0, .08, 0)); e.align_roll(M.to_3x3() @ V((0, 0, 1))); e.parent = E["root"]; rest[n] = M
    legs()
    for nm, (h, k, f) in LEG.items():
        for sg, sd in ((1, "R"), (-1, "L")): m = (sg, 1, 1); a = E.new("%s_up_%s" % (nm, sd)); a.head, a.tail = V(h * m), V(k * m); a.parent = E["hip" if nm == "hind" else "shoulder"]; b = E.new("%s_low_%s" % (nm, sd)); b.head, b.tail = V(k * m), V(f * m); b.parent = a
    bpy.ops.object.mode_set(mode="OBJECT"); up = bpy.context.view_layer.update; up()
    for n, L in ob.items():
        for o in L: o.parent = ar; o.parent_type = "BONE"; o.parent_bone = n; up(); o.matrix_world = rest[n]
    v, f, c, ro = hide(); hd = add("Hide", v, f, sk, c, dict(Ro=ro)); seg = [(b.name, A(b.head_local), A(b.tail_local)) for b in ar.data.bones if b.name.startswith(("front", "hind"))] + [("gut", A((0, -.45, .31)), A((0, .45, .31)))]; D = []
    for n, a, b in seg:
        t = np.clip((v - a) @ (b - a) / ((b - a) @ (b - a) + 1e-9), 0, 1); d = np.linalg.norm((v - a - t[:, None] * (b - a)) * ((1, 1, 1) if "_" in n else (.6, 1, 1)), axis=1) / (.075 if "_" in n else .10)
        if n.endswith("_R"): d += 3 * ss(.07, 0, v[:, 0])
        if n.endswith("_L"): d += 3 * ss(-.07, 0, v[:, 0])
        D.append(d)
    W = 1 / (A(D) + .05) ** 5; W /= W.sum(0); W = np.clip(W - .03, 0, None); W /= W.sum(0)
    for (n, _, _), w in zip(seg, W):
        gp = hd.vertex_groups.new(name=n); q = np.round(w * 100).astype(int)
        for lv in range(1, 101):
            ix = np.nonzero(q == lv)[0]
            if len(ix): gp.add(ix.tolist(), lv / 100, "REPLACE")
    hd.parent = ar; hd.modifiers.new("Armature", "ARMATURE").object = ar; cv, cf, cc, cr = claws(); co = add("Claws", cv, cf, cl, np.clip(cc, 0, 1), dict(Ro=cr))
    for nm, (h, k, f_) in LEG.items():
        for sg, sd in ((1, "R"), (-1, "L")): d = np.linalg.norm((cv - f_ * (sg, 1, 1)) * (1, .6, 1), axis=1); co.vertex_groups.new(name="%s_low_%s" % (nm, sd)).add(np.nonzero((cv[:, 0] * sg > 0) & (np.abs(cv[:, 1] - f_[1] - .1) < .15))[0].tolist(), 1., "REPLACE")
    co.parent = ar; co.modifiers.new("Armature", "ARMATURE").object = ar; return ar, rest
def moves(ar, rest, S):
    """Frames 1-48: trots, nose down. 49-64: fright, snaps into a ball. 65-128: rolls two whole turns."""
    P = ar.pose.bones; up = bpy.context.view_layer.update; inv = {n: ar.data.bones[n].matrix_local.inverted() for n in rest}; rb = ar.data.bones["root"].matrix_local; leg = {}
    for b in P: b.rotation_mode = "QUATERNION"
    for fr in range(1, 129):
        bend = float(ss(49, 62, fr)) * (1 + .03 * np.sin((fr - 62) * .9) * np.exp(-(fr - 62) / 6) * (fr > 62)); w = float(ss(52, 46, fr)); t = (fr - 1) / 16 * 2 * np.pi; hop = .16 * np.sin(np.pi * np.clip((fr - 50) / 14, 0, 1)); top = TOP * (1 - bend) + (2 * R + .115) * bend + .008 * w * np.sin(2 * t) + hop * .5; roll = 0. if fr < 64 else 4 * np.pi * (lambda u: u * u * (1.6 - .6 * u))((fr - 64) / 64); cz = top - R; C = Matrix.Translation(V((0, (R + .115) * roll, cz))) @ Matrix.Rotation(-roll, 4, "X") @ Matrix.Translation(V((0, 0, -cz))); O = frames(bend, top, w, t)
        for n in rest: b = P[n]; b.matrix_basis = inv[n] @ C @ O[n] @ rest[n].inverted() @ ar.data.bones[n].matrix_local; [b.keyframe_insert(k, frame=fr) for k in ("location", "rotation_quaternion", "scale")]
        for nm in LEG:
            for sg, sd in ((1, "R"), (-1, "L")):
                ph = t + (0 if (nm == "front") == (sd == "R") else np.pi); a, b = P["%s_up_%s" % (nm, sd)], P["%s_low_%s" % (nm, sd)]; sw = .42 * np.sin(ph) * w; li = max(0., np.cos(ph)) * w; qx = lambda bn, an: (bn.bone.matrix_local.to_3x3().inverted() @ Matrix.Rotation(an, 3, "X") @ bn.bone.matrix_local.to_3x3()).to_quaternion(); f_ = 1 if nm == "front" else -1; a.rotation_quaternion = qx(a, sw + .30 * li + f_ * 1.0 * bend); b.rotation_quaternion = qx(b, -.75 * li - .3 * sw - f_ * 2.0 * bend); s = 1 - .68 * bend; a.scale = (s,) * 3; [q.keyframe_insert(k, frame=fr) for q in (a, b) for k in ("rotation_quaternion", "scale")]
    S.frame_start, S.frame_end = 1, 128; S.render.fps = 24; S.frame_set(1)
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=15, sun=(50, 48), grass=60000, litter=15000, radius=9., lite=lite); S = bpy.context.scene; ob, skins = build(lite); ar, rest = rig(ob, skins, S); moves(ar, rest, S)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.frame_set(5); photo(out, (2.35, 2.0, .80), (0, .02, .36), 50, size, spp, 5., (.25, .2, .5))
    S.frame_set(64); photo(out.replace(".png", "_ball.png"), (1.75, 1.35, .75), (0, 0, .38), 50, size, spp, 5.6, (.2, .2, .4))
    if "film" in sys.argv:
        for fr in (9, 54, 58, 76, 98, 105): S.frame_set(fr); y = bpy.data.objects["KnifebackRig"].pose.bones["band5"].matrix.translation.y if fr > 64 else 0; c_ = y if fr > 64 else 0; photo(out.replace(".png", "_%03d.png" % fr), (2.6, 1.6 + c_, .85), (0, c_, .36), 46, (int(900 * z), int(700 * z)), spp, 5.6)
        sys.exit()
    if spp > 9: S.frame_set(5); photo(out.replace(".png", "_head.png"), (1.0, 1.75, .55), (.02, .72, .36), 52, size, spp, 5.6, (.05, .8, .38))
