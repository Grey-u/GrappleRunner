"""
copal_ant.py  -  Copal ant queen (floors 4 and 6): honeypot ant + amber, 2.4 m long.
Her body is a clear bag of copal, the tree resin that turns to amber. Leaves, seeds and insects are caught in it. Her workers hang from the roof as living jars.
From a photo of real honeypot ants: the clear swollen body, and the dark plates of her back stretched so far apart that they float on it like islands.
Pale gold, never bright orange: bright orange means gas in this game.
Metres. y = forwards, z = up.   Run: python3 copal_ant.py <picture or blend> <size> <samples> [film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../Drumbeetle")); from drumbeetle import *
SIX = dict(front=((.10, .44, .50), (.40, .70, .84), (.70, .98, .055), (.83, 1.14, .0)), mid=((.115, .27, .485), (.54, .26, .90), (.94, .28, .055), (1.13, .31, .0)), back=((.10, .10, .50), (.47, -.16, .96), (.90, -.70, .055), (1.02, -.90, .0)))
GC, GR = A([0, -.70, .67]), A([.475, .560, .470])                                        # middle and size of the queen's clear body
def shellpaint(v, f, seed, dark=0., N=None):
    """Ant skin: dark mahogany, finely wrinkled like a fingerprint, blacker at the joints."""
    N = vnorm(v, f) if N is None else N; n1, n2, n3 = noise(v, 3.2, seed, 4), noise(v, 15, seed + 1, 3), noise(v, 60, seed + 2, 2); w = v + .010 * np.stack([noise(v, 7, seed + q, 3) for q in (3, 4, 5)], 1); fine = np.abs(np.sin((w[:, 1] * 1.1 + w[:, 2] * .6 + np.abs(w[:, 0]) * .7) * 420)) ** .8; v = v + N * (.0022 * n1 + .0007 * n2 - .0006 * (1 - fine))[:, None]
    c = mixc((.030, .012, .009), (.118, .040, .022), np.clip(.48 + .5 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.016, .010, .009), np.clip(np.asarray(dark) * np.ones(len(v)), 0, 1)); c = c * (1 - .22 * (1 - fine))[:, None]; c = mixc(c, (.22, .16, .10), ss(.35, .9, n3 * .4 + n1) * .25); return v, np.clip(c, 0, 1), np.clip(.40 + .14 * n2 + .12 * (1 - fine) - .10 * n1, .18, .9)
def head():
    """A broad heart-shaped head, a keel down the face, round cheeks."""
    C = Clay(); C.pill("h", (0, .66, .615), (0, .86, .580), .158, .118, .05, (0, 0, 1), .80, mirror=0); C.ball("h", (.085, .645, .622), (.108, .092, .096), melt=.05); C.pill("h", (.06, .86, .575), (.055, .965, .548), .078, .050, .04, (0, 0, 1), .62); C.pill("h", (0, .90, .600), (0, .985, .560), .034, .024, .03, mirror=0); C.pill("h", (.038, .86, .662), (.050, .925, .640), .020, .012, .018); C.ball("h", (.062, .902, .648), (.026, .026, .020), melt=.012, cut=1); C.pill("h", (0, .50, .590), (0, .58, .600), .045, .055, .03, mirror=0)
    v, f = C.skin((-.3, .42, .40), (.3, 1.05, .80), .0038); N = C.normal(v, .002); groove = np.exp(-(v[:, 0] / .0035) ** 2) * ss(.0, .5, N[:, 2]) * ss(.64, .70, v[:, 1]) * ss(.90, .86, v[:, 1]); v2, c, ro = shellpaint(v - N * (.0035 * groove)[:, None], f, 11, .55 * ss(.90, .99, v[:, 1]) + .5 * ss(.60, .55, v[:, 1]) + .8 * groove, N); return v2, f, c, ro
def jaws():
    out = []
    for sg in (-1, 1):
        C = Clay(); P_ = [(sg * .092, .945, .535), (sg * .112, 1.015, .520), (sg * .088, 1.090, .508), (sg * .022, 1.135, .500)]; X = spline(P_, 9); r = np.linspace(.030, .012, 9)
        for i in range(8): C.pill("j", X[i], X[i + 1], r[i], r[i + 1], .012, (0, 0, 1), .62, mirror=0)
        for i, t in enumerate((3.2, 4.2, 5.2, 6.2, 7.1)): p = X[int(t)] + (X[min(int(t) + 1, 8)] - X[int(t)]) * (t % 1); C.pill("j", p, p + A([-sg * .047, -.018, -.002]), .0125, .0025, .006, mirror=0)
        v, f = C.skin((min(-.17 * (sg < 0), -.05), .88, .44), (max(.17 * (sg > 0), .05), 1.17, .60), .0026); v2, c, ro = shellpaint(v, f, 21 + sg, .35 + .6 * ss(1.02, 1.10, v[:, 1])); out.append((v2, f, c, ro * .8))
    return out
def thorax():
    """A queen's is huge, because it once held wings: a dome, a small second dome behind it, and the scars where the wings broke off."""
    C = Clay(); C.pill("t", (0, .43, .600), (0, .16, .615), .125, .135, .05, (1, 0, 0), .92, mirror=0); C.ball("t", (0, .340, .690), (.150, .112, .098), melt=.03, mirror=0); C.ball("t", (0, .165, .700), (.070, .082, .066), melt=.018, mirror=0); C.pill("t", (0, .10, .640), (0, -.005, .565), .095, .070, .04, mirror=0); C.pill("t", (.085, .40, .560), (.090, .14, .545), .070, .070, .035); C.pill("t", (.118, .285, .675), (.112, .215, .690), .020, .016, .010); C.pill("t", (.110, .150, .668), (.100, .100, .670), .015, .012, .010); C.ball("t", (.136, .262, .682), (.022, .009, .010), melt=.006, cut=1)
    C.pill("t", (0, .03, .545), (0, -.055, .548), .040, .036, .02, mirror=0); C.pill("t", (0, -.075, .560), (0, -.090, .668), .046, .026, .02, (0, 1, 0), .55, mirror=0); C.pill("t", (0, -.09, .556), (0, -.19, .585), .036, .044, .02, mirror=0)
    v, f = C.skin((-.25, -.25, .40), (.25, .60, .85), .0036); N = C.normal(v, .002); seam = np.zeros(len(v)); ax = np.abs(v[:, 0])
    for g_ in (np.linalg.norm((v - (0, .340, .690)) / (.152, .114, .1), axis=1) - 1.02, np.linalg.norm((v - (0, .165, .700)) / (.071, .083, .067), axis=1) - 1.03, (v[:, 1] - .292 - .25 * (v[:, 2] - .55)) * 9, (v[:, 1] - .148 - .2 * (v[:, 2] - .55)) * 9): seam = np.maximum(seam, np.exp(-(g_ / .028) ** 2))
    line = np.exp(-((ax - .034) / .0025) ** 2) * ss(.2, .6, N[:, 2]) * ss(.24, .27, v[:, 1]) * ss(.44, .41, v[:, 1]); v2, c, ro = shellpaint(v - N * (.0042 * seam + .0022 * line)[:, None], f, 31, .75 * seam + .6 * line + .6 * ss(.0, -.1, v[:, 1]), N); return v2, f, c, ro
def segs(nm, sg):
    """One leg as hard pieces: hip, thigh, shin with two spurs, and five little foot joints with a pair of hooks."""
    h, k, a, t = (A(p) * (sg, 1, 1) for p in SIX[nm]); up, lo = [], []; sd = {"front": 1, "mid": 2, "back": 3}[nm] * 10 + sg
    def piece_(X, r, seed, dk=.3, m=44): v, f = tube(X, r, m); vv, c, ro = shellpaint(v, f, seed, dk); return vv, f, c, ro
    d = unit(k - h); s_ = np.linspace(0, 1, 130); bow = A([0, 0, .025]); X = h + (k - h) * s_[:, None] + bow * np.sin(np.pi * s_)[:, None]; up.append(piece_(X, np.interp(s_, [0, .04, .10, .15, .22, .5, .85, .97, 1], [.020, .038, .040, .020, .032, .043, .023, .027, .012]), 100 + sd, .25 + .4 * ss(.85, 1, np.r_[np.repeat(s_, 44), 0, 1])))
    X = k + (a - k) * s_[:, None] + A([sg * .02, 0, .018]) * np.sin(np.pi * s_)[:, None]; lo.append(piece_(X, np.interp(s_, [0, .03, .07, .12, .5, .9, .98, 1], [.010, .026, .023, .0135, .0165, .025, .027, .010]), 120 + sd))
    for q in (-1, 1): p = k + (a - k) * .97; e = p + unit(a - k) * .055 + unit(np.cross(a - k, (0, 0, 1))) * q * .020; lo.append(piece_(np.linspace(p, e, 14), np.linspace(.0065, .001, 14), 140 + sd, .1, 10))
    J = spline([a, a + (t - a) * .35 + A([0, 0, .004]), t + A([0, 0, .012])], 6)
    for i in range(5): X = np.linspace(J[i], J[i + 1], 26); lo.append(piece_(X, np.interp(np.linspace(0, 1, 26), [0, .1, .8, .95, 1], [.006, .0085, .0145, .0145, .006]) * (1 - .07 * i), 150 + sd + i, .2, 20))
    for q in (-1, 1): e = unit(t - a); w = unit(np.cross(e, (0, 0, 1))); p = J[-1]; lo.append(piece_(spline([p, p + e * .022 + w * q * .012 + A([0, 0, .006]), p + e * .040 + w * q * .016 + A([0, 0, -.010])], 16), np.linspace(.0055, .0008, 16), 170 + sd, .7, 10))
    return up, lo
def feeler(sg):
    """Elbowed: one long joint, then a whip of eleven beads."""
    b, e, t = A([sg * .062, .905, .655]), A([sg * .235, 1.045, .800]), [(sg * .235, 1.045, .800), (sg * .275, 1.16, .770), (sg * .285, 1.29, .690), (sg * .262, 1.40, .590)]; s_ = np.linspace(0, 1, 90); v, f = tube(b + (e - b) * s_[:, None], np.interp(s_, [0, .04, .10, .2, .9, 1], [.010, .014, .009, .011, .0155, .008]), 30); v, c, ro = shellpaint(v, f, 200 + sg, .3); A1 = [(v, f, c, ro)]; X = spline(t, 300); u = np.linspace(0, 1, 300); bead = (u * 11) % 1; r = np.interp(u, [0, .1, .85, 1], [.0095, .0105, .0145, .006]) * (.72 + .28 * np.sin(np.pi * np.clip(bead, .04, .96)) ** .5); v, f = tube(X, r, 26); v, c, ro = shellpaint(v, f, 210 + sg, .15); return A1, [(v, f, c, ro)]
def bag(C0, R, seed, tip=True, n=300, m=420):
    """The clear body. Returns the bag, the dark plates floating on it, and what is caught inside."""
    g = np.random.default_rng(seed); th, ph = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing="ij"); D = np.stack([np.sin(th) * np.cos(ph), np.cos(th), np.sin(th) * np.sin(ph)], -1).reshape(-1, 3); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4); sag = lambda d: (1 + .035 * np.clip(-d[:, 2], 0, 1) ** 2 - .05 * ss(.75, 1, d[:, 1]) + .012 * noise(d, .6, seed, 3)); surf = lambda d: d * R * sag(d)[:, None]; P = surf(D); F = F if (vnorm(P, F) * D).sum() > 0 else F[:, ::-1]; pl = []
    for y0, half, wide, back_ in [(.90, .62, .085, 1), (.52, 1.02, .070, 1), (.08, 1.12, .066, 1), (-.38, 1.0, .064, 1), (-.80, .80, .075, 1), (.45, .62, .050, 0), (-.05, .70, .046, 0), (-.50, .55, .046, 0)][:None if tip else 4]:
        u, w = np.meshgrid(np.linspace(-1, 1, 260), np.linspace(-1, 1, 46), indexing="ij"); wd = wide * np.sqrt(np.clip(1 - np.abs(u) ** 2.6, 0, 1)) + .002; a = u * half + .03 * np.sin(u * 3 + seed); yy = np.clip(y0 + w * wd + .05 * (1 - u ** 2) * (1 if y0 < 0 else -.4) + .008 * noise(np.stack([u * 3, 0 * u + y0, w], -1).reshape(-1, 3), 1., seed, 3).reshape(u.shape), -.995, .995); rr = np.sqrt(1 - yy ** 2); d = np.stack([rr * np.sin(a), yy, rr * np.cos(a) * (1 if back_ else -1)], -1).reshape(-1, 3); G = (surf(d) * 1.004).reshape(260, 46, 3); v, f, N, top, e = shell(G, .0060); v2, c, ro = shellpaint(v, f, seed + 40, .72); pl.append((v2, f, c, ro * .8))
    ins = []; q = lambda s: (lambda d: d / np.linalg.norm(d) * g.random() ** .5 * s)(g.normal(size=3))
    for k in range(9): p = q(.62) * R; L = g.uniform(.10, .21) * R[0] / .47; v, f, (u, w) = leaf(p, unit(g.normal(size=3)), unit(g.normal(size=3)), L, L * g.uniform(.20, .36), .5, (.85, .7), .10, 40, 21, seed + k, .3); c = mixc((.050, .030, .010), (.13, .085, .025), np.clip(.5 + .6 * noise(v, 12, k, 3), 0, 1)); ins.append((v, f, mixc(c, (.03, .018, .008), np.exp(-(w / .07) ** 2)), np.full(len(v), .6)))
    bug = Clay(); bug.ball("b", (0, 0, 0), (.040, .025, .020), mirror=0); bug.ball("b", (0, .046, .002), (.018, .019, .014), melt=.006, mirror=0); bug.ball("b", (0, .068, .0), (.011, .013, .010), melt=.004, mirror=0)
    for t in (-1, 0, 1): bug.pill("b", (.016, .034 + t * .010, -.008), (.042, .034 + t * .030, .004), .0030, .0022, .003); bug.pill("b", (.042, .034 + t * .030, .004), (.055, .030 + t * .046, -.022), .0022, .0010, .002)
    bv, bf = bug.skin((-.07, -.06, -.04), (.07, .10, .04), .0017)
    for k in range(3): M = np.array(Matrix.Rotation(g.uniform(0, 6), 3, unit(g.normal(size=3)))); v = bv * g.uniform(.9, 1.5) * R[0] / .47 @ M.T + q(.55) * R; ins.append((v, np.c_[bf, bf[:, 2]] * 0 + np.c_[bf, bf[:, 2]], np.tile((.028, .016, .008), (len(v), 1)), np.full(len(v), .3)))
    return (P, F), pl, ins, surf
def bubbles(R, k, seed):
    g = np.random.default_rng(seed); th, ph = np.meshgrid(np.linspace(0, np.pi, 14), np.linspace(0, 2 * np.pi, 20), indexing="ij"); B = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3); BF = grid(14, 20); V_, F_ = [], []
    for i in range(k): d = g.normal(size=3); d /= np.linalg.norm(d); p = d * R * g.random() ** .4 * .84 + (0, 0, .10 * R[2]); V_.append(B * g.uniform(.003, .012) * (1 + 1.2 * (g.random() < .1)) + p); F_.append(BF + i * len(B))
    return np.concatenate(V_), np.concatenate(F_)
def resin_mat(name="Copal", thick=2.9):
    """Clear copal: the colour comes from how much of it the light has to cross, so thin parts are pale and thick parts are honey gold."""
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; b = T.nodes["Principled BSDF"]; I = b.inputs; I["Roughness"].default_value = .05; I["IOR"].default_value = 1.22; I["Coat Weight"].default_value = .6; I["Coat Roughness"].default_value = .03; I["Subsurface Weight"].default_value = .8; I["Subsurface Radius"].default_value = (.12, .07, .03); v = T.nodes.new("ShaderNodeVolumeAbsorption"); v.inputs[0].default_value = (.90, .64, .28, 1); v.inputs[1].default_value = thick; T.links.new(v.outputs[0], T.nodes["Material Output"].inputs["Volume"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9; nz.inputs["Detail"].default_value = 5; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .25; bp.inputs["Distance"].default_value = .010; tc = T.nodes.new("ShaderNodeTexCoord"); T.links.new(tc.outputs["Object"], nz.inputs["Vector"]); T.links.new(nz.outputs[0], bp.inputs["Height"]); T.links.new(bp.outputs[0], I["Normal"])
    cl = T.nodes.new("ShaderNodeTexNoise"); cl.inputs["Scale"].default_value = 3.2; cl.inputs["Detail"].default_value = 6; cl.inputs["Distortion"].default_value = 1.4; T.links.new(tc.outputs["Object"], cl.inputs["Vector"]); mp = T.nodes.new("ShaderNodeMapRange"); mp.inputs[1].default_value, mp.inputs[2].default_value, mp.inputs[3].default_value, mp.inputs[4].default_value = .44, .74, .985, .80; T.links.new(cl.outputs[0], mp.inputs[0]); T.links.new(mp.outputs[0], I["Transmission Weight"]); rp = T.nodes.new("ShaderNodeMixRGB"); rp.inputs[1].default_value = (1., .93, .78, 1); rp.inputs[2].default_value = (.86, .62, .30, 1); T.links.new(cl.outputs[0], rp.inputs[0]); T.links.new(rp.outputs[0], I["Base Color"]); return m      # milky clouds drift through real copal
def drips(at, seed, big=1.):
    """Old resin that ran, dripped and set."""
    g = np.random.default_rng(seed); C = Clay()
    for p, L in at: p = A(p, float); C.ball("d", p, (.030 * big, .036 * big, .0085 * big), melt=.014, mirror=0); C.pill("d", p, p + A([g.normal(0, .006), g.normal(0, .006), -L * .7]), .0095 * big, .0055 * big, .012, mirror=0); C.ball("d", p + A([0, 0, -L]), (.0125 * big, .0105 * big, .0105 * big), (0, 0, 1), (1, 0, 0), melt=.014, mirror=0)
    Q = A([p for p, _ in at], float); return C.skin(Q.min(0) - .10, Q.max(0) + .06, .0034)
def join4(L):
    V_, F_, C_, R_, n = [], [], [], [], 0
    for v, f, c, r in L: f = np.asarray(f); f = np.c_[f, f[:, :1]] if f.shape[1] == 3 and False else f; V_.append(v); F_.append([f + n]); C_.append(c); R_.append(r); n += len(v)
    return V_, F_, C_, R_
def put(name, L, m):
    """Adds parts one by one, because some are made of triangles and some of squares."""
    return [add(name, v, f, m, np.clip(c, 0, 1), dict(Ro=r)) for v, f, c, r in L]
def hairs(parts, k, ln, g, name):
    p = Pelt(); ar = A([np.linalg.norm(np.ptp(v, 0)) ** 2 for v, *_ in parts]); ar = ar / ar.sum()
    for (v, f, *_), w in zip(parts, ar): q = max(int(k * w), 12); i = g.integers(0, len(v), q); N = vnorm(v, f); N = (N if (N * (v - v.mean(0))).sum() > 0 else -N)[i]; p.grow(v[i], N, g.normal(0, 1, (q, 3)) + (0, -1.2, -.4), g.uniform(.4, 1., q) * ln, mixc((.20, .13, .06), (.46, .34, .18), g.random(q)), .00042, lift=.62, curl=.06, k=5, clump=.05, rng=g)
    b4 = set(bpy.data.objects); p.make(bpy.data.materials.get("AntHair") or mat("AntHair", rough=.4, attr="Col")); new = list(set(bpy.data.objects) - b4)
    for o in new: o.name = name
    return new
def ant(mats, queen=True, seed=1, lite=False):
    """Every part, sorted by the bone that will carry it."""
    sh, rs, inn, eye = mats; g = np.random.default_rng(seed); O = {}; give = lambda b, L: O.setdefault(b, []).extend(L); H = [head()]; give("head", put("Head", H, sh) + hairs(H, 1500, .034, g, "HairHead"))
    for sg, J in zip((-1, 1), jaws()): give("jaw_L" if sg < 0 else "jaw_R", put("Jaw", [J], sh))
    for sg in (-1, 1):
        th, ph = np.meshgrid(np.linspace(0, np.pi, 50), np.linspace(0, 2 * np.pi, 70), indexing="ij"); E = np.stack([np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)], -1).reshape(-1, 3); E = E * (.022, .044, .034) + (sg * .147, .755, .622); ef = grid(50, 70); ef = ef if (vnorm(E, ef) * (E - E.mean(0))).sum() > 0 else ef[:, ::-1]; cl = cells(E, .0042, 5) * .7; give("head", put("Eye", [(E - vnorm(E, ef) * (.0006 * cl)[:, None], ef, mixc((.014, .010, .009), (.050, .034, .024), 1 - cl), np.full(len(E), .16))], eye))
        a, b = feeler(sg); s = "L" if sg < 0 else "R"; give("scape_" + s, put("Feeler", a, sh)); give("whip_" + s, put("Feeler", b, sh) + hairs(b, 160, .012, g, "HairFeeler"))
        for nm in SIX: u, l = segs(nm, sg); give("thigh_%s_%s" % (nm, s), put("Leg", u, sh) + hairs(u, 260, .034, g, "HairLeg")); give("shin_%s_%s" % (nm, s), put("Leg", l, sh) + hairs(l[:1], 420, .036, g, "HairLeg"))
    Tx = [thorax()]; give("body", put("Thorax", Tx, sh) + hairs(Tx, 2400, .036, g, "HairThorax"))
    if queen:
        v, f, _, _ = Tx[0]; f = np.asarray(f); N = vnorm(v, f); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; q = noise(v, 2.6, 61, 3) + .55 * ss(.1, .8, N[:, 2]) + .35 * ss(.62, .74, v[:, 2]) - .78 + .25 * noise(v * A([1, 1, .35]), 9, 62, 3); k = ss(.0, .30, q); keep_ = (k[f] > .004).any(1); u, inv = np.unique(f[keep_], return_inverse=True); vv = (v + N * (.0135 * k ** .6 - .0015 + .0022 * k * noise(v, 11, 63, 3))[:, None])[u]; give("body", [add("FallenResin", vv, inv.reshape(-1, f.shape[1]), mat("CopalCrust", (.40, .205, .050), .20, sss=.35, coat=.45, bump=.25, scale=60))])      # old resin that ran over her back and set
    C0, R = (GC, GR) if queen else (A([0, -.33, 1.10]), A([.50, .50, .53])); (P, F), pl, ins, surf = bag(C0, R, seed + 5, queen); give("bag", [add("CopalBag", P + C0, F, rs if queen else bpy.data.materials.get("CopalSmall") or resin_mat("CopalSmall", 5.5))] + put("Plate", [(v + C0, f, c, r) for v, f, c, r in pl], sh) + put("Caught", [(v + C0, f, c, r) for v, f, c, r in ins], inn)); bv, bf = bubbles(R, 90, seed + 9); air = bpy.data.materials.get("Air") or mat("Air", (1, .95, .85), .02, trans=1., ior=.74); give("bag", [add("Bubbles", bv + C0, bf, air)])
    return O
def stand(O, S):
    """Bones. Ants are armour all over, so every part simply rides on one."""
    ar = bpy.data.objects.new("CopalRig", bpy.data.armatures.new("CopalRig")); S.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); E = ar.data.edit_bones
    def bone(n, a, b, pa=None): e = E.new(n); e.head, e.tail = V(a), V(b); e.parent = E[pa] if pa else None
    bone("body", (0, .05, .6), (0, .40, .6)); bone("head", (0, .52, .595), (0, .80, .60), "body"); bone("bag", (0, -.17, .585), (0, -.60, .65), "body")
    for sg, s in ((-1, "L"), (1, "R")):
        m = A([sg, 1, 1]); bone("jaw_" + s, A((.095, .935, .538)) * m, A((.10, 1.05, .515)) * m, "head"); bone("scape_" + s, A((.062, .905, .655)) * m, A((.235, 1.045, .80)) * m, "head"); bone("whip_" + s, A((.235, 1.045, .80)) * m, A((.285, 1.29, .69)) * m, "scape_" + s)
        for nm, (h, k, a, t) in SIX.items(): bone("thigh_%s_%s" % (nm, s), A(h) * m, A(k) * m, "body"); bone("shin_%s_%s" % (nm, s), A(k) * m, A(a) * m, "thigh_%s_%s" % (nm, s))
    bpy.ops.object.mode_set(mode="OBJECT"); up = bpy.context.view_layer.update; up()
    for n, L in O.items():
        for o in L: M = o.matrix_world.copy(); o.parent = ar; o.parent_type = "BONE"; o.parent_bone = n; up(); o.matrix_world = M
    return ar
def walk_ant(ar, S, beats=48):
    """She walks slowly, for she is heavy: the bag sways a little behind every step, and the feelers never stop."""
    P = ar.pose.bones
    for i, (nm, s) in enumerate((("front", "R"), ("mid", "L"), ("back", "R"), ("front", "L"), ("mid", "R"), ("back", "L"))):
        sg = 1 if s == "R" else -1; f = A(SIX[nm][2]) * (sg, 1, 1); e = bpy.data.objects.new("Step_%s_%s" % (nm, s), None); e.empty_display_size = .08; S.collection.objects.link(e); kn = bpy.data.objects.new("Knee_%s_%s" % (nm, s), None); S.collection.objects.link(kn); kn.empty_display_size = .05; kn.location = A(SIX[nm][1]) * (sg, 1, 1) + (0, 0, .8); kn.parent = ar; c = P["shin_%s_%s" % (nm, s)].constraints.new("IK"); c.target = e; c.chain_count = 2; ph = 0 if i < 3 else .5; st = .26
        for fr in range(1, beats + 2):
            t = ((fr - 1) / beats + ph) % 1
            if t < .60: y, z = st * (.5 - t / .60), 0.
            else: q = (t - .60) / .40; y, z = st * (-.5 + q * q * (3 - 2 * q)), .11 * np.sin(np.pi * q) ** 1.2
            e.location = f + (0, y, z); e.keyframe_insert("location", frame=fr)
    for b in P: b.rotation_mode = "XYZ"
    for fr in range(1, beats + 2, 2):
        t = (fr - 1) / beats * 2 * np.pi; key = lambda n, r: (setattr(P[n], "rotation_euler", r), P[n].keyframe_insert("rotation_euler", frame=fr)); ar.location = (.010 * np.sin(t), 0, .008 * np.cos(2 * t)); ar.keyframe_insert("location", frame=fr); key("body", (.012 * np.sin(2 * t), 0, .018 * np.sin(t))); key("head", (.05 * np.sin(2 * t + .6), 0, .09 * np.sin(t + .9))); key("bag", (.022 * np.sin(2 * t - .9), 0, .035 * np.sin(t - .8)))
        for s, q in (("L", 1), ("R", -1)): key("jaw_" + s, (0, 0, q * (.06 + .07 * np.sin(2 * t)))); key("scape_" + s, (.16 * np.sin(2 * t + q), .10 * np.sin(t * 2 + 2 * q), .18 * np.sin(t + q))); key("whip_" + s, (.22 * np.sin(3 * t + q * 1.3), 0, .20 * np.sin(2 * t - q)))
    S.frame_start, S.frame_end = 1, beats; S.render.fps = 24; S.frame_set(1)
def nest(mats, at, S, lite):
    """A rock roof with four living jars hanging from it."""
    sys.path.insert(0, os.path.join(H_, "../../Props")); from camp_kettle import stone; g = np.random.default_rng(9); rk = bpy.data.materials.get("NestRock") or mat("NestRock", rough=.9, attr="Col", bump=.6, scale=90); v, f = stone(g, 1.45, (1.35, 1.0, .42)); v[:, 2] = np.where(v[:, 2] < -.34, -.34 + (v[:, 2] + .34) * .12, v[:, 2]); n1, n2 = noise(v, 1.6, 3, 4), noise(v, 9, 4, 3); c = mixc((.060, .052, .044), (.200, .175, .145), np.clip(.5 + .5 * n1 + .3 * n2, 0, 1)); zc = 2.05; add("NestRoof", v + A(at) + (0, 0, zc), f, rk, c); tree_ = cKDTree(v[:, :2][v[:, 2] < -.05]); low = v[v[:, 2] < -.05]; O = ant(mats, False, 21, lite); parts = [o for L in O.values() for o in L]; root = []
    for i, (x, y, rz, s) in enumerate(((-.52, .62, .5, .40), (.16, .74, 2.6, .44), (.80, .42, 1.2, .38), (.62, -.16, 4.0, .36))):
        e = bpy.data.objects.new("Jar%d" % (i + 1), None); S.collection.objects.link(e); z = low[tree_.query((x, y))[1], 2]; e.location = A(at) + (x, y, zc + z + .004); e.rotation_euler = (0, np.pi, rz); e.scale = (s,) * 3; root.append(e)
        for o in parts: q = o if i == 0 else o.copy(); (i and S.collection.objects.link(q)); q.parent = e
        for fr in range(1, 50, 6): t = (fr - 1) / 48 * 2 * np.pi; e.rotation_euler = (.018 * np.sin(t + i * 1.7), np.pi + .022 * np.sin(t + i), rz); e.keyframe_insert("rotation_euler", frame=fr)
    dv, df = drips([((x, y, -.335), L) for x, y, L in ((-.20, .70, .10), (.50, .66, .07), (-.75, .45, .12), (1.0, .1, .08))], 5, 1.3); add("RoofResin", dv + A(at) + (0, 0, zc), df, mats[1]); return root
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=19, sun=(44, 62), grass=50000, litter=14000, radius=9., lite=lite); S = bpy.context.scene; S.cycles.max_bounces = 12; S.cycles.transmission_bounces = 10; sm = lambda nm, **k: rough_mat(mat(nm, attr="Col", **k)); mats = (sm("AntShell", coat=.10, spec=.45, bump=.35, scale=210), resin_mat(), sm("Caught"), sm("AntEye", coat=1.)); O = ant(mats, True, 1, lite); ar = stand(O, S); walk_ant(ar, S); nest(mats, (0, -4.2, 0), S, lite)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z))
    if "film" in sys.argv:
        for fr in (1, 13, 25, 37): S.frame_set(fr); photo(out.replace(".png", "_%02d.png" % fr), (2.5, 2.1, 1.05), (0, .05, .52), 46, size, spp, 5.6, (.1, .2, .6))
        sys.exit()
    S.frame_set(9); photo(out, (2.45, 2.0, 1.10), (0, .03, .52), 47, size, spp, 5.6, (.15, .2, .6))
    photo(out.replace(".png", "_nest.png"), (1.75, -1.25, 1.30), (.20, -3.72, 1.50), 50, size, spp, 5.6, (.2, -4.0, 1.4))
    if spp > 9: photo(out.replace(".png", "_head.png"), (1.15, 1.75, .98), (.03, .78, .60), 55, size, spp, 6.3, (.05, .85, .62))
