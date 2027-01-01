"""
vanilla.py  -  the strangling vanilla (floor 3): vanilla orchid + strangler vine, about 7.5 m tall.
It smells wonderful and tightens a little every day. The tree inside died long ago. Low down a rotten stump is left; higher up there is nothing but the basket of vines, still in the shape of the tree.
In the game: hook it, and it winds itself round your rope. Old rope from somebody who stayed too long is still tied in it.
From photos: the stem bends the other way at every joint; each joint has one thick leaf and one clinging root; flowers sit on a thorny stalk with white-footed arms; the pods hang in bunches.
Metres. Run: python3 vanilla.py <picture or blend> <size> <samples>
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../../Props")); from hook_points import *
unit_ = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9)
SPINE = [(0, 0, 0), (.08, .03, 1.5), (-.07, .12, 3.0), (.12, .06, 4.4), (.04, -.06, 5.7)]
LIMBS = [([(.03, .08, 3.35), (.85, .10, 4.15), (1.85, -.10, 4.75), (2.95, -.40, 5.05)], .27), ([(.05, .05, 3.9), (-.80, .15, 4.65), (-1.75, .45, 5.35), (-2.65, .95, 5.70)], .27), ([(.10, .0, 4.6), (.55, -.35, 5.5), (1.25, -.80, 6.4), (1.70, -1.25, 7.25)], .23), ([(.05, .0, 4.9), (-.35, -.25, 5.9), (-.95, -.65, 6.9), (-1.25, -1.05, 7.80)], .21), ([(.04, -.05, 5.5), (.10, .30, 6.3), (.35, .65, 7.3), (.45, .85, 8.35)], .24), ([(1.55, -.05, 4.60), (1.95, .45, 5.35), (2.35, .75, 6.15)], .15), ([(-1.5, .36, 5.20), (-1.95, -.05, 5.95), (-2.35, -.35, 6.75)], .15)]
class Limb:
    """A trunk or branch that is no longer there: a middle line and a thickness for the vines to hold on to."""
    def __init__(o, pts, r, sq, give): o.X = spline(pts, 400); o.L = np.linalg.norm(np.diff(o.X, axis=0), axis=1).sum(); o.r = np.interp(np.linspace(0, 1, 400), *r); T = unit_(np.gradient(o.X, axis=0)); n = unit(np.cross(T[0], (.2, 1., .1))); N = [n]; [N.append(unit(n_ - (n_ @ t) * t)) for t in T[1:] for n_ in [N[-1]]]; o.T, o.N = T, A(N); o.B = np.cross(T, o.N); o.sq, o.give = sq, give
    def at(o, s, th, h=0.):
        """Point on the surface, s metres along, at angle th, h above it. Squeezing makes the basket thinner in slow waves."""
        k = np.clip(np.asarray(s, float) / o.L, 0, 1) * 399; g = lambda M: np.stack([np.interp(k, np.arange(400), M[:, j]) for j in range(3)], -1); u = k / 399; r = np.interp(k, np.arange(400), o.r) * (1 - o.sq * np.interp(u, *o.give) * (.65 + .35 * np.sin(u * 17 + 1))); d = g(o.N) * np.cos(th)[..., None] + g(o.B) * np.sin(th)[..., None]; return g(o.X) + d * (r + h)[..., None], unit_(d), unit_(g(o.T))
def skin(v, f, seed, age=0.):
    """Jade-green, smooth and waxy, with pale stripes, yellow bruises and brown scars."""
    n1, n2, n3 = noise(v, .9, seed, 4), noise(v * A([1, 1, .35]), 9, seed + 1, 4), noise(v, 22, seed + 2, 3); c = mixc((.050, .095, .020), (.165, .235, .070), np.clip(.5 + .5 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.34, .38, .12), ss(.35, .9, n1 * .6 + n2 * .5) * .6); br_ = mixc((.060, .040, .024), (.235, .190, .130), np.clip(.5 + .6 * n2 + .2 * n3, 0, 1)); w_ = np.clip(ss(.55, .75, n3 + .25 * n2) * .7 + np.asarray(age) * .95, 0, 1)[:, None]; c = c * (1 - w_) + br_ * w_; return np.clip(c, 0, 1), np.clip(.34 + .12 * n2 + .35 * np.asarray(age), .2, .9)
def vine(limb, s0, s1, th0, twist, g, r0=.046, r1=.030, out=None, layer=0., tip=True):
    """One stem. Returns its skin and a list of its joints: (point, outwards, along, side, thickness)."""
    step = .40; n = max(int((s1 - s0) / step), 2); ph = g.uniform(0, 1); s = np.linspace(s0, s1, max(int((s1 - s0) / .012), 60)); q = (s - s0) / step + ph; tri = (np.abs(q % 2 - 1) * 2 - 1); tri = np.sign(tri) * np.abs(tri) ** 1.15; rr = np.interp(s, np.arange(400) / 399 * limb.L, limb.r); th = th0 + twist * (s - s0) + tri * .060 / np.maximum(rr, .10) + .10 * np.sin(s * 1.9 + th0); h = .030 + layer + .016 * np.sin(s * 2.7 + th0 * 3) + .012 * np.abs(tri); P, D, T = limb.at(s, th, h)
    if out is not None:                                                                 # the foot runs out over the ground
        k = 70; e = unit(A([D[0][0], D[0][1], 0])); w = np.linspace(1, 0, k)[:, None]; side = np.cross(e, (0, 0, 1)); wig = g.normal(0, .16); F_ = P[0] * A([1, 1, 0]) + e * out * w ** 1.0 + side * (wig * np.sin(w * 3.1)) ; F_[:, 2] = P[0][2] * (1 - w[:, 0]) ** 2.2 + .035 - .19 * ss(.62, 1., w[:, 0]) + .030 * np.sin(w[:, 0] * 9) * (w[:, 0] > .1); P = np.r_[F_[:-1], P]; D = np.r_[np.tile(A([0, 0, 1.]), (k - 1, 1)), D]; T = unit_(np.gradient(P, axis=0)); q = np.r_[q[0] - np.linspace(out / step, 0, k)[:-1], q]
    if tip: k = 46; w = np.linspace(0, 1, k)[1:, None]; a = P[-1]; d = unit(T[-1] * .7 + D[-1] * .6); cu = np.cross(d, (0, 0, 1.)) * g.choice([-1, 1]); E = a + d * (.55 * w) + D[-1] * .10 * w ** 2 + cu * .16 * w ** 2 + A([0, 0, -.10]) * w ** 3; P = np.r_[P, E]; D = np.r_[D, np.tile(D[-1], (k - 1, 1))]; T = unit_(np.gradient(P, axis=0)); q = np.r_[q, q[-1] + w[:, 0] * .55 / step]
    P[1:-1] = (P[:-2] + P[1:-1] * 2 + P[2:]) / 4; m = len(P); u = np.linspace(0, 1, m); r = (r0 + (r1 - r0) * u) * (ss(-.06, .10, u) if out is not None else .05 + .95 * ss(.0, .09, u)) * np.minimum(1, (1 - u) * 14 + .22 if tip else 1); fr = np.minimum(q % 1, 1 - q % 1); r = r * (1 + .26 * np.exp(-(fr / .045) ** 2) - .05 * np.exp(-((fr - .14) / .06) ** 2)); v, f = tube(P, r, 26); wood = g.uniform(-.6, 2.6) if out is not None else 0.; old = ss(wood + .7, wood - .5, P[:, 2] + .25 * np.sin(q * 2.1)) * .95 if wood > 0 else 0 * u; age = np.r_[np.repeat(np.maximum(np.exp(-(fr / .022) ** 2) * .9, old), 26), 0, 0]; v = v + vnorm(v, f) * (.0045 * noise(v * A([1, 1, .25]), 26, 3, 3) * age)[:, None]; joints = []
    for i in range(1, m - 2):
        if int(np.floor(q[i])) != int(np.floor(q[i - 1])): joints.append((P[i], D[i], T[i], 1 if int(np.floor(q[i])) % 2 else -1, r[i]))
    return v, f, age, joints
def blade(p, d, up, L, seed, droop):
    """A vanilla leaf: thick, long, flat and shiny, folded a little along the middle, tip bent down."""
    v, f, (u, w) = leaf(p, d, up, L, L * .245, .30, (.46, .40), .03, 44, 19, seed, droop); n1 = noise(v, 2.2, seed, 3); rib = np.cos(w * 24) ** 6 * .5; c = mixc((.022, .070, .012), (.065, .150, .028), np.clip(.5 + .5 * n1 + .2 * rib, 0, 1)); c = mixc(c, (.16, .26, .07), np.exp(-(w / .055) ** 2) * .7); g = np.random.default_rng(seed); old = g.random(); c = mixc(c, (.30, .28, .05), np.clip(ss(.80, 1., old) * .9 + ss(.90, 1.0, np.abs(w)) * .35, 0, 1)); c = mixc(c, (.13, .070, .028), ss(.45, .62, noise(v, 7, seed + 5, 3) + .5 * (u > .9)) * (old > .45) * .9); return v, f, np.clip(c, 0, 1), np.full(len(v), .26)
def flower(p, ax, size, seed):
    """Five narrow pale arms round a rolled lip with a frilled, fringed edge."""
    g = np.random.default_rng(seed); ax = unit(ax); up = unit(A([0, 0, 1.]) - ax * ax[2]); sd = np.cross(ax, up); L = []
    for k, a in enumerate((90, 18, 162, 232, 308)): a = np.radians(a + g.normal(0, 5)); d = sd * np.cos(a) + up * np.sin(a); v, f, (u, w) = leaf(p + d * size * .03, unit(d + ax * g.uniform(.30, .60)), ax, size * g.uniform(.92, 1.08), size * (.21 if k < 3 else .25), .30, (.55, .55), .05, 34, 15, seed + k, -.30); c = mixc((.36, .47, .13), (.62, .68, .36), np.clip(.35 + .5 * u + .2 * noise(v, 8, k, 3), 0, 1)); c = mixc(c, (.70, .74, .52), np.exp(-(w / .25) ** 2) * .5); L.append((v, f, c, np.full(len(v), .42)))
    n, m = 60, 150; t, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(-np.pi * .97, np.pi * .97, m), indexing="ij"); fl = ss(.62, 1., t); r = size * (.055 + .12 * t ** 1.3 + .075 * fl * (1 + .30 * np.sin(a * 11 + seed) + .15 * np.sin(a * 23))); G = p + ax * (size * .80 * t - size * .06 * fl ** 2 * (1 + .3 * np.sin(a * 11 + seed + 1)))[..., None] + sd * (r * np.sin(a))[..., None] - up * (r * np.cos(a) * 1.05 + size * .07 * t ** 2)[..., None]; P, F, N, top, dd = shell_(G, size * .008); tt, aa = np.tile(t.ravel(), 2), np.tile(a.ravel(), 2); c = mixc((.40, .50, .12), (.66, .66, .22), tt); c = mixc(c, (.70, .50, .07), ss(.45, .95, tt) * ss(1.5, .4, np.abs(aa)) * .8); L.append((P, F, c, np.full(len(P), .45))); v, f = tube(spline([p, p + ax * size * .30 + up * size * .05, p + ax * size * .62 + up * size * .06], 24), np.linspace(size * .030, size * .042, 24), 16); L.append((v, f, np.tile((.60, .64, .34), (len(v), 1)), np.full(len(v), .4)))
    tips = []
    for i in range(60): x = g.uniform(-1.1, 1.1); tips.append((p + ax * size * .78 + sd * size * .23 * np.sin(x) - up * size * (.24 * np.cos(x) + .07), ax * .8 - up * .5 * np.cos(x) + sd * .5 * np.sin(x)))
    return L, tips
def shell_(G, t):
    n, m = G.shape[:2]; P = G.reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); N = vnorm(P, F); k = n * m; return np.r_[P + N * t, P - N * t], np.r_[F, F[:, ::-1] + k], np.r_[N, -N], np.r_[np.ones(k), np.zeros(k)], None
def spray(p, d, seed):
    """The flower stalk: thorny with the stumps of old flowers, a few curved arms with white feet, one or two flowers open at a time."""
    g = np.random.default_rng(seed); d = unit(d); X = spline([p, p + d * .16 + A([0, 0, .03]), p + d * .30 + A([0, 0, .13]), p + d * .36 + A([0, 0, .26])], 90); v, f = tube(X, np.linspace(.030, .022, 90), 22); c, ro = skin(v, f, seed); L = [(v, f, c, ro)]; T = unit_(np.gradient(X, axis=0)); hairs_ = []
    for k in range(20): i = int(8 + k * 3.3); a = k * 2.4; e = unit(np.cross(T[i], (.3, .1, 1))); w = np.cross(T[i], e); o = e * np.cos(a) + w * np.sin(a); q = X[i] + o * .024; v, f = tube(spline([q, q + o * .020 + T[i] * .016, q + o * .030 + T[i] * .040], 12), np.linspace(.0125, .001, 12), 9); L.append((v, f, mixc((.20, .30, .08), (.36, .30, .15), np.r_[np.repeat(np.linspace(0, 1, 12), 9), 0, 1]), np.full(len(v), .5)))
    for k in range(8):
        i = 62 + 3 * k; a = k * 2.4 + .5; e = unit(np.cross(T[i], (.3, .1, 1))); w = np.cross(T[i], e); o = e * np.cos(a) + w * np.sin(a); q = X[i] + o * .015; ln = g.uniform(.20, .28); E = spline([q, q + o * ln * .35 + A([0, 0, -.005]), q + o * ln * .75 + A([0, 0, ln * .30]), q + o * ln * .92 + A([0, 0, ln * .80])], 40); s = np.linspace(0, 1, 40); v, f = tube(E, np.interp(s, [0, .1, .9, 1], [.0135, .0125, .0145, .0150]), 16); t = np.r_[np.repeat(s, 16), 0, 1]; c = mixc((.74, .76, .62), (.16, .29, .07), ss(.18, .48, t)); c = mixc(c, (.20, .12, .07), ss(.985, 1., t)); L.append((v, f, c, np.full(len(v), .32)))
        if k in (1, 4, 6): F_, tp = flower(E[-1], unit(o + A([0, 0, .28 + .2 * (k == 4)])), g.uniform(.19, .23), seed * 10 + k); L += F_; hairs_ += tp
    return L, hairs_
def pods(p, seed, n=9):
    """A bunch of beans. Most are green; the ripe ones are dark, wrinkled and shiny: those are the vanilla."""
    g = np.random.default_rng(seed); L = []; v, f = tube(spline([p, p + A([0, 0, -.05]), p + A([.01, 0, -.12])], 14), np.linspace(.024, .020, 14), 14); c, ro = skin(v, f, seed); L.append((v, f, c, ro))
    for k in range(n): a = 2 * np.pi * k / n + g.normal(0, .15); o = A([np.cos(a), np.sin(a), 0]); ln = g.uniform(.48, .74); q = p + A([0, 0, -.05 - .05 * g.random()]); X = spline([q, q + o * .055 + A([0, 0, .022]), q + o * .090 + A([0, 0, -.12]), q + o * .075 + A([0, 0, -ln * .6]), q + o * g.uniform(.04, .10) + A([0, 0, -ln])], 90); s = np.linspace(0, 1, 90); ripe = g.random() < .30; v, f = tube(X, np.interp(s, [0, .05, .16, .5, .93, .985, 1], [.007, .008, .0165, .021, .018, .012, .004]) * (.72 if ripe else 1.), 20); N = vnorm(v, f); w = noise(v * A([1, 1, .25]), 30, seed + k, 3); v = v + N * ((.0030 if ripe else .0006) * w)[:, None]; c = mixc((.014, .008, .005), (.060, .030, .016), np.clip(.5 + .6 * w, 0, 1)) if ripe else mixc((.13, .24, .045), (.32, .40, .11), np.clip(.45 + .4 * w + .3 * noise(v, 3, seed + k, 3), 0, 1)); L.append((v, f, c, np.full(len(v), .20 if ripe else .34)))
    return L
def grow(sq):
    """The whole plant at one tightness, 0 = slack, 1 = squeezed. The same steps every time, so the two can be blended."""
    g = np.random.default_rng(14); O = {k: [] for k in ("Vine", "Leaf", "Root", "Flower", "Pod")}; fr_ = []; give = ([0, .06, .22, .36, .5, 1], [.0, .03, .05, .20, .30, .34]); trunk = Limb(SPINE, ([0, .05, .15, .6, 1], [.80, .58, .49, .40, .28]), sq, give); gb = ([0, .3, 1], [.28, .34, .30]); br = [Limb(q, ([0, .5, 1], [rr, rr * .74, rr * .42]), sq, gb) for q, rr in LIMBS]; V_ = []
    for i in range(15): cw = 1 if i % 3 else -1; V_.append(vine(trunk, .10, g.uniform(5.0, 5.7), 2 * np.pi * i / 15 + g.normal(0, .12), cw * g.uniform(.38, .75) * (1 if cw > 0 else 1.25), g, g.uniform(.046, .066), g.uniform(.026, .034), g.uniform(.8, 2.1), .0 if cw > 0 else .055))
    for b in br:
        nb = 7 if b.r[0] > .2 else 5
        for i in range(nb): cw = 1 if i % 3 else -1; V_.append(vine(b, .0, b.L * g.uniform(.84, 1.0), 2 * np.pi * i / nb + g.normal(0, .15), cw * g.uniform(.8, 1.5), g, g.uniform(.036, .046), g.uniform(.020, .026), None, .0 if cw > 0 else .042))
    js = []
    for k, (v, f, age, J) in enumerate(V_): c, ro = skin(v, f, 100 + k, age); O["Vine"].append((v, f, c, ro)); js += J
    spots = []
    for k, (p, d, t, sd, r) in enumerate(js):
        a, b_, c_, e_ = g.random(), g.uniform(.30, .52), g.uniform(-.25, .75), g.normal(0, .25, 3); side = np.cross(t, d) * sd
        if p[2] > .5 and a < (.46 if p[2] < 4 else .80): dr = unit(d * .9 + side * .8 + t * .10 + A([0, 0, c_ - .55]) + e_); up = unit(np.cross(np.cross(dr, (0, 0, 1.)), dr) + d * .25); O["Leaf"].append(blade(p + unit(d + side) * r * .8, dr, up, b_ * (1 if p[2] < 5 else .8), 300 + k, -.80))
        ln, w1, w2 = g.uniform(.16, .46), g.normal(0, .10), g.normal(0, .12); q = p - side * r * .7; cling = a < .6; X = spline([q, q - side * ln * .35 + (-d if cling else d * .6) * .025 + t * w1 * .4, q - side * ln * .7 + (-d * .03 if cling else d * .10 + A([0, 0, -.06])) + t * w1, q - side * ln + (-d * .05 if cling else d * .05 + A([0, 0, -.20])) + t * w2], 40); v, f = tube(X, np.linspace(.0085, .0022, 40) * (1 + .25 * np.sin(np.arange(40) * 1.3 + k)), 8); n_ = noise(v, 9, k, 3); O["Root"].append((v, f, mixc((.16, .105, .055), (.42, .36, .22), np.clip(.5 + .6 * n_, 0, 1)), np.full(len(v), .7)))
        if 1.2 < p[2] < 7.2: spots.append((p, d, r))
    face = A([.62, .78, 0]); score = [(float(d @ face) + .0 * p[2]) for p, d, r in spots]; order = [i for i in np.argsort(score)[::-1]]; used = []; nF = nP = 0
    for i in order:
        p, d, r = spots[i]
        if any(np.linalg.norm(p - q) < .98 for q in used) or (p[2] < 3.2 and sum(q[2] < 3.2 for q in used) >= 4): continue
        used.append(p)
        if nP * 1.4 < nF and nP < 7 and p[2] > 2.0: O["Pod"] += pods(p + d * (r + .07), 500 + i); nP += 1
        elif nF < 12: L, h = spray(p + d * r * .6, unit(d + A([0, 0, .15])), 600 + i); O["Flower"] += L; fr_ += h; nF += 1
        if nF >= 12 and nP >= 7: break
    return O, fr_, trunk
def stump():
    """What is left of the tree: grey rotten wood, hollow, broken off at head height, squeezed thin where the vines bite."""
    n, m = 560, 520; z = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); ZZ, AA = np.repeat(z, m), np.tile(a, n); H = 2.55; C3 = np.c_[np.cos(AA), np.sin(AA), ZZ * H]; top = 1 - .42 * np.clip(noise(np.c_[np.cos(AA) * 2, np.sin(AA) * 2, 0 * AA], .8, 5, 4) + .35, 0, 1) - .10 * np.abs(noise(np.c_[AA * 6, 0 * AA, 0 * AA], 1., 6, 3)); z_ = ZZ * H * top; X = Limb(SPINE, ([0, .05, .15, .6, 1], [.76, .54, .45, .37, .25]), 0., ([0, 1], [0, 0])); g1, g2 = noise(C3 * A([2.2, 2.2, .35]), 1.3, 7, 4), noise(C3 * A([8, 8, .5]), 1.5, 8, 4); deep = np.exp(-(noise(C3 * A([2.4, 2.4, .22]), 1.1, 9, 3) / .09) ** 2); P, D, T = X.at(z_, AA, .020 * g1 + .010 * g2 - .050 * deep - .11 * ss(.97, 1., ZZ)); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); F = F if (vnorm(P, F) * D).sum() > 0 else F[:, ::-1]; c = mixc((.085, .066, .048), (.255, .220, .175), np.clip(.5 + .45 * g1 + .35 * g2, 0, 1)); c = mixc(c, (.020, .014, .010), deep * .85); c = mixc(c, (.20, .105, .045), ss(.25, .8, noise(C3, 1.3, 10, 3)) * .5); c = mixc(c, (.060, .090, .020), ss(.0, .8, noise(C3, 1.7, 11, 4) + .8 * np.exp(-z_ / .5)) * .7); inner = P - D * .05; return [(P, F, np.clip(c, 0, 1), np.full(len(P), .88)), (inner, F[:, ::-1], np.tile((.030, .020, .013), (len(P), 1)), np.full(len(P), .95))]
def both(L0, L1, name, m):
    """One object for all parts of a kind, with its squeezed shape stored beside it."""
    V0, V1, F_, C_, R_, n = [], [], [], [], [], 0
    for (v, f, c, r), (w, *_) in zip(L0, L1):
        f = np.asarray(f); f = f if f.shape[1] == 4 else np.c_[f, f[:, 2]]; assert len(v) == len(w); V0.append(v); V1.append(w); F_.append(f + n); C_.append(np.broadcast_to(c, (len(v), 3))); R_.append(r); n += len(v)
    o = add(name, np.concatenate(V0), np.concatenate(F_), m, np.clip(np.concatenate(C_), 0, 1), dict(Ro=np.concatenate(R_))); o.shape_key_add(name="Slack"); k = o.shape_key_add(name="Squeeze"); k.data.foreach_set("co", np.concatenate(V1).astype(np.float32).ravel())
    for fr, x in ((1, 0), (48, .25), (72, 1), (84, .93), (96, 1), (150, 0)): k.value = x; k.keyframe_insert("value", frame=fr)
    return o
def ro_mat(nm, **k): m = mat(nm, attr="Col", **k); T = m.node_tree; q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; T.links.new(q.outputs["Fac"], T.nodes["Principled BSDF"].inputs["Roughness"]); return m
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=23, sun=(46, 62), grass=70000, litter=16000, radius=12., lite=lite); S = bpy.context.scene; (A0, h0, tk), (A1, h1, _) = grow(0.), grow(1.)
    for nm, k in (("Vine", dict(sss=.12, coat=.15, bump=.10, scale=70)), ("Leaf", dict(coat=.35, sss=.05)), ("Root", dict()), ("Flower", dict(sss=.25)), ("Pod", dict(sss=.08, coat=.3))): m = ro_mat("Vanilla" + nm, **k); m = through(m, .28) if nm in ("Leaf", "Flower") else m; both(A0[nm], A1[nm], "Vanilla" + nm, m)
    wd = ro_mat("DeadWood", bump=.5, scale=60); [add("DeadTree", v, f, wd, c, dict(Ro=r)) for v, f, c, r in stump()]
    # somebody's rope, pulled tight into the coils
    s = np.linspace(1.15, 1.95, 260); th = .2 + (s - 1.15) * 15; P, D, T = tk.at(s, th, .105 + .012 * np.sin(th * 3)); e = P[-1]; d = unit(P[-1] - P[-2]); X = np.r_[P, [e + d * .06 + D[-1] * .05, e + d * .08 + D[-1] * .09 + A([0, 0, -.14]), e + d * .05 + D[-1] * .07 + A([0, 0, -.38]), e + d * .09 + D[-1] * .08 + A([0, 0, -.62])]]; v, f, c, X2, T2 = rope(spline(X, 2300), .019, 7, 2300); g = np.random.default_rng(3); add("LostRope", v, f, mat("Hemp", rough=.85, attr="Col", bump=.3, scale=900), np.clip(c * .8, 0, 1)); fm = mat("Fibre", rough=.75, attr="Col"); fray(X2[-1], T2[-1], .017, g).make(fm); fuzz(v, f, 6000, g).make(fm)
    p = Pelt(); q = A([a for a, _ in h0]); d = unit_(A([b for _, b in h0])); q, d = np.repeat(q, 2, 0), np.repeat(d, 2, 0); p.grow(q + g.normal(0, .004, q.shape), d, g.normal(0, 1, q.shape), np.full(len(q), .022), A([.72, .60, .16]), .0011, lift=1., curl=.2, k=4, clump=.1, rng=g); p.make(mat("Fringe", rough=.5, attr="Col")); S.frame_start, S.frame_end = 1, 150; S.render.fps = 24; S.frame_set(1)
    for m in bpy.data.materials:                                                        # a darker forest behind, so the plant stands out
        if m.name.startswith(("FarLeaf", "Bark")):
            T = m.node_tree; I = T.nodes["Principled BSDF"].inputs["Base Color"]; mx = T.nodes.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.; mx.inputs[2].default_value = (.30, .34, .36, 1)
            if I.links: T.links.new(I.links[0].from_socket, mx.inputs[1])
            else: mx.inputs[1].default_value = I.default_value
            T.links.new(mx.outputs[0], I)
            for n in T.nodes:
                if n.type == "MIX_SHADER": n.inputs[0].default_value = .08
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(950 * z), int(1250 * z)); photo(out, (6.0, 8.4, 2.1), (.05, .0, 3.95), 34, size, spp, 6., (.2, .3, 3.)); photo(out.replace(".png", "_low.png"), (2.2, 3.0, 2.0), (.02, .05, 1.85), 38, size, spp, 6., (.2, .3, 2.))
    F0 = np.concatenate([q_[0] for q_ in A0["Flower"]]); c_ = F0[np.argmax(F0 @ A([.62, .78, 0]) - 1.2 * np.abs(F0[:, 2] - 2.6))]
    if spp > 9: photo(out.replace(".png", "_flower.png"), tuple(c_ + A([.55, .85, .22])), tuple(c_ + A([-.06, -.08, -.03])), 50, size, spp, 6.3, tuple(c_))
    if spp > 9: photo(out.replace(".png", "_inside.png"), (.02, .10, 2.62), (.06, .02, 5.6), 20, size, spp, 8., (.05, .05, 4.4))
    if "film" in sys.argv: S.frame_set(72); photo(out.replace(".png", "_tight.png"), (6.0, 8.4, 2.1), (.05, .0, 3.95), 34, size, spp, 6., (.2, .3, 3.))
