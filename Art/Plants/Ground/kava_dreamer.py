"""
kava_dreamer.py  -  Kava dreamer: kava + moonflower, a shrub about 2.3 m tall. Healing; it softens a fall.
It opens at dusk. The big flowers on top untwist from a spiral bud into white cushions as wide as a cartwheel, and they give when something lands on them: down, a breath of pale sleepy dust, and slowly up again.
From photos: the kava's stems, jointed like bamboo and dotted with pale spots under every joint, its great heart-shaped leaves with all the veins starting at the stalk, and its thin upright flower spikes; the moonflower's twisted bud, flat white disc with a five-pointed star in it, and its vine.
Shapes: on the big flowers Bud, Turn1 and Turn2 (the untwisting) and Press (the landing); on the leaves SwayA and SwayB, slow, like breathing.
Metres. Run: python3 kava_dreamer.py <picture or blend> <size> <samples> [main|pad|stem|film]
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "Creatures", "Engine")); from outdoors import *
LOOP = 300; LAND = 130; UP = A([0, 0, 1.]); un = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)
def grid(n, m, closed=False):
    i = np.arange(n * m).reshape(n, m)
    if closed: j = np.roll(i, -1, 1); return np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def merge(L):
    V_, F_, n = [], [], 0
    for q in L: V_.append(q[0]); F_.append(np.asarray(q[1]) + n); n += len(q[0])
    return np.concatenate(V_), np.concatenate(F_), np.concatenate([q[2] for q in L])
PADS = [(A([.02, -.18, 1.92]), .50, 0.), (A([-.92, .10, 1.42]), .40, .25), (A([.86, .22, 1.55]), .42, .4), (A([.16, .92, 1.66]), .36, .6)]      # the landing flowers: where, how wide, how far behind the first one they open
def stem(P, r, seed, joints):
    """One cane. joints = how far along (0 to 1) each joint is. Swollen at the joints, with a scar ring, and pale dots crowding under it."""
    g = np.random.default_rng(seed); Ln = np.linalg.norm(np.diff(P, axis=0), axis=1).sum(); n = int(Ln / .0045); m = 44; X = spline(P, n); t = np.linspace(0, 1, n); J = A(joints); d = (t[:, None] - J[None]) * Ln; k = np.argmin(np.abs(d), 1); dd = d[np.arange(n), k]; R = r * (1 - .42 * t) * (1 + .46 * np.exp(-(np.abs(dd) / .030) ** 1.5) + .10 * np.exp(-((dd - .010) / .008) ** 2)); R = R * (1 - .10 * np.exp(-((dd + .004) / .0030) ** 2)); v, f = tube(X, R, m); N = vnorm(v, f); N = N if (N[:-2] * (v[:-2] - np.repeat(X, m, 0))).sum() > 0 else -N; dv, tv = np.r_[np.repeat(dd, m), 0, 0], np.r_[np.repeat(t, m), 0, 1]; n1, n2, n3 = noise(v, 3, seed, 4), noise(v * (1, 1, .3), 26, seed + 1, 3), noise(v, 80, seed + 2, 3)
    i = g.choice(len(v), int(n * 1.3), replace=False); w = np.exp(-((dv[i] + .028) / .020) ** 2) + .05; S = v[i[g.random(len(i)) < w]]; ds = cKDTree(S).query(v)[0] if len(S) else 9 + 0 * tv; sp = ss(.0042, .0026, ds + .0005 * n3); scar = np.exp(-((dv + .0045) / .0026) ** 2) * ss(-.7, .1, n2 + .4)
    v = v + N * (.0010 * sp + .0011 * n2 * ss(.5, 0, tv) + .0016 * scar * n3 + .0006 * n3)[:, None]; young = ss(.25, .85, tv + .15 * n1); c = mixc(mixc((.062, .040, .040), (.155, .098, .068), np.clip(.5 + .5 * n1 + .3 * n2, 0, 1)), mixc((.090, .115, .035), (.170, .225, .060), np.clip(.5 + .5 * n1, 0, 1)), young); c = mixc(c, (.055, .026, .046), np.exp(-(np.abs(dv) / .030) ** 2) * .75); c = mixc(c, (.48, .44, .30), sp * .85); c = mixc(c, (.36, .29, .19), scar * .85); c = mixc(c, (.16, .17, .12), ss(.45, .7, noise(v, 7, seed + 4, 4)) * (1 - young) * .5); return v, f, np.clip(c, 0, 1), X
def heart(seed, size=.34):
    """One leaf. It starts at the stalk (origin), points along +x, face up. Every main vein begins at the stalk and bends to the tip."""
    g = np.random.default_rng(seed); O = spline([(.0, .012, 0), (-.115, .085, 0), (-.225, .235, 0), (-.170, .430, 0), (.04, .545, 0), (.32, .520, 0), (.62, .365, 0), (.87, .135, 0), (1.05, 0, 0)], 90)[:, :2] * (1, g.uniform(.90, 1.02)); O = np.r_[O, O[::-1][1:] * (1, -1)]; n, m = 46, len(O); a = np.linspace(0, 1, n) ** .9; P = a[:, None, None] * O[None]; x, y = P[..., 0], P[..., 1]; ph = np.arctan2(y, x); rr = np.hypot(x, y); best = np.full(x.shape, 9.); who = np.zeros(x.shape)
    for q, a0 in enumerate((0, .30, -.30, .66, -.66, 1.10, -1.10, 1.62, -1.62, 2.15, -2.15)): bend = a0 * (1 - .52 * ss(0, 1.15, rr) * (abs(a0) < 1.3)); dist = np.abs(np.sin(ph - bend)) * rr * (np.cos(ph - bend) > 0) + 9 * (np.cos(ph - bend) <= 0); who = np.where(dist < best, q, who); best = np.minimum(best, dist)
    vein = np.exp(-(best / (.0075 * (1.15 - .8 * rr))) ** 2); net = ss(.16, .0, np.abs(noise(np.c_[x.ravel(), y.ravel(), 0 * x.ravel()], 3.4, seed, 2))).reshape(x.shape) * ss(.02, .07, best); puff = ss(0, .055, best) * (1 - .45 * net); e = np.repeat(a[:, None], m, 1); z = .034 * puff - .03 + .10 * np.abs(y) ** 1.3 - .30 * np.clip(x, 0, 2) ** 2 * .62 + .030 * np.sin(ph * 5 + seed) * e ** 3 + .010 * np.sin(ph * 17 + seed * 2) * e ** 5; v = np.stack([x, y, z], -1).reshape(-1, 3) * size; f = grid(n, m); f = f if vnorm(v, f)[:, 2].mean() > 0 else f[:, ::-1]
    n1, n2 = noise(v, 5, seed, 3), noise(v, 22, seed + 1, 3); c = mixc((.024, .088, .028), (.085, .205, .050), np.clip(.45 + .5 * n1 + .25 * (puff.ravel() - .5), 0, 1)); c = mixc(c, (.17, .27, .10), np.clip(.9 * vein + .28 * net, 0, 1).ravel()); S = v[g.choice(len(v), 11, replace=False)]; d = cKDTree(S).query(v)[0]; sp = ss(.0058, .0040, d); rim = np.exp(-((d - .0055) / .0014) ** 2); c = mixc(c, (.24, .17, .10), sp * .85); c = mixc(c, (.05, .032, .018), rim * .8); c = mixc(c, (.15, .13, .035), ss(.93, 1., e.ravel() + .05 * n2) * .7); return v, f, np.clip(c, 0, 1)
def bloom(R, o, seed=1, n=70, m=300):
    """A moonflower. o = 0 twisted shut, 1 open flat. Faces +z, throat at the origin."""
    th = np.linspace(0, 2 * np.pi, m, endpoint=False); s = np.linspace(0, 1, n) ** .9; S, T = np.meshgrid(s, th, indexing="ij"); star = np.abs(((T * 5 / (2 * np.pi)) % 1) - .5) * 2                # 1 on a ray of the star, 0 half way between
    edge = 1 - .060 * np.exp(-(star / .16) ** 2) * S ** 7 - .030 * np.exp(-((1 - star) / .05) ** 2) * S ** 7 + .006 * np.sin(T * 23 + seed) * S ** 8 + .004 * np.sin(T * 67 + seed) * S ** 10; ro = R * (.085 + .915 * S ** .92) * edge; zo = R * (-.16 * np.exp(-S / .060) + .115 * S - .17 * S ** 3.2 + .020 * np.sin(T * 3 + seed) * S ** 3 + (.060 * np.sin(np.pi * np.clip(star, 0, 1)) ** .7 - .016 * np.exp(-(star / .05) ** 2)) * S ** 1.3)
    sb = S; rb = R * (.060 + .135 * np.sin(np.pi * np.clip(sb * .93 + .05, 0, 1)) ** .8 * (1 - .45 * sb)) * (1 - .30 * (1 - star) * ss(0, .3, sb)); zb = R * 1.28 * sb - R * .05; q = ss(0, 1, o); r = rb * (1 - q) + ro * q; z = zb * (1 - q) + zo * q + R * .30 * np.sin(np.pi * q) * S ** 1.5; r = r + R * .10 * np.sin(np.pi * q) * S; tw = (1 - q) * 2.9 * S + .10 * S; a = T + tw; return np.stack([r * np.cos(a), r * np.sin(a), z], -1).reshape(-1, 3), S.ravel(), star.ravel()
def flower(R, seed):
    """The flower's poses and paint. Crepe-thin white, five thicker greenish bands that make the star, and a soft cold light along them."""
    v, S, st = bloom(R, 1., seed); f = grid(70, 300, True); f = f if vnorm(v, f)[:, 2].mean() > 0 else f[:, ::-1]; N = vnorm(v, f); n1, n2 = noise(v / R, 1.6, seed, 4), noise(v / R, 9, seed + 1, 3); bw = .020 + .36 * np.clip(1 - S, 0, 1) ** 1.25; band = ss(1.12, .92, (1 - st) / bw); seam = np.exp(-((1 - st) / .010) ** 2) * .4 + np.exp(-(((1 - st) - bw) / .016) ** 2) + .8 * np.exp(-(st / .018) ** 2) * ss(.1, .3, S); lines_ = np.abs(np.sin((1 - st) / bw * 9)) ** 4 * band; th = np.arctan2(v[:, 1], v[:, 0]); crepe = np.sin(th * 120 + 5 * n1) * ss(.15, .6, S) + .8 * np.sin(th * 61 + 9 * n1); h = R * (.0035 * crepe * (1 - .6 * band) * S + .012 * band * ss(.02, .2, S) + .006 * n2 * S - .004 * seam); D = N * h[:, None]
    c = mixc((.70, .74, .74), (.90, .91, .89), np.clip(.55 + .5 * n1 + .05 * crepe, 0, 1)); c = mixc(c, (.36, .52, .15), band * (.95 - .35 * S)); c = mixc(c, (.34, .46, .15), lines_ * .35 * ss(1, .5, S)); c = mixc(c, (.52, .62, .36), ss(.16, .02, S) * .9); c = mixc(c, (.52, .58, .40), np.clip(seam, 0, 1) * .45 * ss(.05, .3, S)); gl = np.clip(band * (1 - .45 * S) * 1.0 + ss(.30, .0, S) * .9 + .05, 0, 1); P = {k: bloom(R, o, seed)[0] + D * o for k, o in (("Bud", 0.), ("Turn1", .34), ("Turn2", .68))}; rr = np.hypot(v[:, 0], v[:, 1]) / R; P["Press"] = v + D + np.stack([-v[:, 0] * .10 * rr, -v[:, 1] * .10 * rr, R * (-.50 * np.exp(-(rr / .58) ** 2) + .26 * rr ** 2.2)], 1); return v + D, f, np.clip(c, 0, 1), gl, P
def heart_(R):
    """Five stamens with pale pollen and the two-knobbed style, standing in the throat."""
    L = []; sv, sf = ball_mesh((0, 0, 0), 1., (0, 1, 0), 14, 0, .4)[:2]
    for j in range(6):
        a = j * 1.2566 + .3; d = A([np.cos(a), np.sin(a), 0]) * (1 if j < 5 else .12); X = spline([d * .02 * R - UP * .16 * R, d * .07 * R + UP * .03 * R, d * .15 * R + UP * (.15 if j < 5 else .22) * R], 24); v, f = tube(X, .0075 * R, 9); L.append((v, f, mixc((.62, .70, .40), (.88, .90, .80), np.r_[np.repeat(np.linspace(0, 1, 24), 9), 0, 1]))); n1 = noise(sv, 2.5, j, 3); L.append((sv * (1 + .10 * n1)[:, None] * (.040, .026, .026) * R @ np.array(Matrix.Rotation(a, 3, "Z")).T + X[-1], sf, mixc((.74, .74, .62), (.93, .92, .84), np.clip(.5 + .6 * n1, 0, 1))))
    return merge(L)
def calyx(R):
    """The long green tube under the flower and five pointed leaves round its foot."""
    X = spline([(0, 0, -.62 * R), (.012 * R, 0, -.35 * R), (0, 0, -.16 * R), (0, 0, -.085 * R)], 60); t = np.linspace(0, 1, 60); v, f = tube(X, R * np.interp(t, [0, .25, .7, 1], [.050, .042, .052, .080]), 26); q = np.r_[np.repeat(t, 26), 0, 1]; L = [(v, f, mixc((.10, .17, .045), (.42, .50, .30), q))]
    for j in range(5): a = j * 1.2566; p, F, (u, w) = leaf((np.cos(a) * .045 * R, np.sin(a) * .045 * R, -.60 * R), (np.cos(a) * .55, np.sin(a) * .55, .9), (-np.cos(a), -np.sin(a), .3), .30 * R, .055 * R, .8, (.6, .6), .0, 20, 9, j, .1); L.append((p, F, mixc((.06, .12, .03), (.14, .22, .06), u)))
    return merge(L)
def key(o, nm, D, K): k = o.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", np.asarray(D, np.float32).ravel()); [(setattr(k, "value", float(x)), k.keyframe_insert("value", frame=int(f))) for f, x in K]
def opening(late):
    """How far open a flower is, over the 300 frames: shut, then it untwists, stays open, and shuts again at the very end so the film can loop."""
    t0 = 12 + late * 40; return lambda fr: float(ss(t0, t0 + 62, fr) * (1 - ss(262, 298, fr)))
def press(fr):
    """A landing: down fast, one small bounce, and then slowly back."""
    t = fr - LAND; return 0. if t < 0 else float(ss(0, 7, t) * np.exp(-np.clip(t - 7, 0, None) / 24) * (1 - .22 * np.sin(np.clip(t - 7, 0, None) / 4.2)))
DIP = .30
def dreamer(S, lite=False):
    g = np.random.default_rng(7); canes, nodes, tips = [], [], []
    def cane(P, r, seed, lvl, pad=False):
        if not pad:                                                                      # a cane that would grow through a flower stops short of it
            Q = spline(P, 120); bad = np.zeros(120, bool)
            for q_, R_, _ in PADS: bad |= (np.hypot(*(Q - q_)[:, :2].T) < R_ * 1.12) & (Q[:, 2] > q_[2] - .34)
            if bad.any(): P = list(Q[:max(int(np.argmax(bad)) - 4, 12)][::10])
        Ln = np.linalg.norm(np.diff(spline(P, 60), axis=0), axis=1).sum(); J = []; s = g.uniform(.05, .12)
        while s < Ln - .04: J.append(s / Ln); s += g.uniform(.135, .215) * (1 - .25 * s / Ln)
        X0 = spline(P, 200); T = un(np.gradient(X0, axis=0)); sd = unit(np.cross(T[100], g.normal(0, 1, 3))); K = [X0[0]] + [X0[int(j * 199)] + sd * (.016 * (1 if i % 2 else -1)) for i, j in enumerate(J)] + [X0[-1]]; v, f, c, X = stem(A(K), r, seed, J); canes.append((v, f, c)); n = len(X)
        for i, j in enumerate(J): q = min(int(j * n), n - 2); nodes.append((X[q], unit(X[q + 1] - X[max(q - 2, 0)]), sd * (1 if i % 2 else -1), r * (1 - .42 * j) * 1.4, j, lvl))
        tips.append((X[-1], unit(X[-1] - X[-6]), r * .55)); return X, J
    sd = 20; stalks = []
    for i, (p, R, _) in enumerate(PADS): b = A([p[0] * .22, p[1] * .22, -.02]); top = p - UP * R * .60; X, J = cane([b, b * .5 + (p * (1, 1, 0)) * .30 + UP * p[2] * .34, p * (.86, .86, 0) + UP * p[2] * .62, top], .034 if i == 0 else .029, sd, 0, True); stalks.append(len(canes) - 1); sd += 9
    for i in range(11):
        a = i * 2.4 + g.normal(0, .2); H = g.uniform(1.0, 1.75) * (1 - .25 * (i / 11)); o = g.uniform(.45, 1.15); d = A([np.cos(a), np.sin(a), 0]); b = d * g.uniform(.08, .26) - UP * .02; X, J = cane([b, b + d * o * .22 + UP * H * .42, b + d * o * .62 + UP * H * .80, b + d * o + UP * H], g.uniform(.020, .029), sd, 0); sd += 9
        for j in range(2): q = int(len(X) * g.uniform(.45, .85)); e = unit(d * .5 + g.normal(0, .5, 3) + UP * .7); cane([X[q], X[q] + e * .18 + UP * .05, X[q] + e * .40 + UP * .16], .013, sd, 1); sd += 9
    sm = mat("KavaStem", rough=.42, attr="Col", bump=.12, scale=220, coat=.25, sss=.05); main_ = [k for k in range(len(canes)) if k != stalks[0]]; v, f, c = merge([canes[k] for k in main_]); add("KavaStems", v, f, sm, c)
    # the first stalk bends when its flower is landed on
    v, f, c = canes[stalks[0]]; o = add("KavaPadStem", v, f, sm, c); o.shape_key_add(name="Rest"); w = ss(.55, 1.72, v[:, 2]) ** 1.6; key(o, "Press", v + np.stack([.05 * w * np.sin(w * 3), -.16 * w * (1 - w) * 2, -DIP * w], 1), [(fr, press(fr)) for fr in range(1, LOOP + 2, 3)])
    RT = []
    for i in range(20):
        a = i * 2.4; d = A([np.cos(a), np.sin(a), 0]); ln = g.uniform(.28, .65); q = [d * .12 + UP * .05]; e = d.copy()
        for k in range(6): e = unit(e + g.normal(0, .28, 3) * (1, 1, 0)); p = q[-1] + e * ln / 6; p[2] = float(ground_z(p[0], p[1])) + .012 - .004 * k; q.append(p)
        X = spline(q, 90); v, f = tube(X, .020 * np.linspace(1, .12, 90) * (1 + .12 * np.sin(np.arange(90) * .5)), 16); n1, n2 = noise(v, 9, i, 3), noise(v, 40, i + 1, 3); v = v + vnorm(v, f) * (.0018 * n1 + .0009 * n2)[:, None] * 0; RT.append((v, f, mixc((.07, .045, .030), (.20, .145, .095), np.clip(.5 + .5 * n1 + .3 * n2, 0, 1))))
    v, f, c = merge(RT); add("KavaRoots", v, f, mat("KavaRoot", rough=.85, attr="Col", bump=.3, scale=160), c)
    # leaves: one at every joint, hanging from a long stalk, each with its own tint
    lm = through(mat("KavaLeaf", rough=.46, attr="Col", coat=.08), .26); T = lm.node_tree; b_ = T.nodes["Principled BSDF"].inputs["Base Color"]; src = b_.links[0].from_socket; oi, mx = T.nodes.new("ShaderNodeObjectInfo"), T.nodes.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1; T.links.new(src, mx.inputs[1]); T.links.new(oi.outputs["Color"], mx.inputs[2]); [T.links.new(mx.outputs[0], l.to_socket) for l in list(src.links) if l.to_node != mx]
    H_ = []
    for k in range(5):
        v, f, c = heart(k + 1); o = add("KavaLeaf%d" % k, v, f, lm, c); o.shape_key_add(name="Rest"); x = np.clip(v[:, 0] / .34 + .2, 0, 1.4) ** 1.6; y = v[:, 1] / .17
        for nm, q in (("SwayA", 0.), ("SwayB", np.pi / 2)): key(o, nm, v + np.stack([0 * x, .010 * x * np.sin(q + k), .030 * x * np.sin(q + k * 1.3) + .010 * np.abs(y) * np.sin(q + 1 + k)], 1), [(fr, (np.cos if nm == "SwayA" else lambda z: -np.sin(z))((fr - 1) / LOOP * 2 * np.pi * 2)) for fr in range(1, LOOP + 2, 10)])
        H_.append(o)
    used = set(); pet = []
    def inst(src_, p, M, s, tint):
        o = src_ if src_.name not in used else bpy.data.objects.new(src_.name.rstrip("0123456789.") + "L", src_.data)
        if src_.name in used: S.collection.objects.link(o)
        used.add(src_.name); o.matrix_world = Matrix.Translation(p) @ Matrix(M.tolist()).to_4x4() @ Matrix.Scale(s, 4); o.color = (*tint, 1); return o
    for p, t, sdv, r, j, lvl in nodes:
        if j < (.46 if lvl == 0 else .05) and g.random() < .92: continue
        out = unit(p * (1, 1, 0) + g.normal(0, .25, 3) * (1, 1, 0) + 1e-3); d = unit(sdv * .9 + out * .75 + g.normal(0, .25, 3)); d = unit(d * (1, 1, 0)); L = g.uniform(.07, .15); e = p + d * L + UP * L * .55; X = spline([p + d * r * .6, p + d * L * .5 + UP * L * .42, e], 24); v, f = tube(X, np.linspace(.0062, .0036, 24), 9); pet.append((v, f, np.tile(A((.13, .17, .05)) * g.uniform(.8, 1.2), (len(v), 1)))); x_ = unit(d * 1. - UP * g.uniform(.15, .75)); y_ = unit(np.cross(UP, x_) + g.normal(0, .18, 3)); y_ = unit(y_ - (y_ @ x_) * x_); M = np.stack([x_, y_, np.cross(x_, y_)], 1)
        if any(np.hypot(*(e - q_)[:2]) < R_ * 1.05 and e[2] > q_[2] - (.74 if R_ == .50 else .22) for q_, R_, _ in PADS): pet.pop(); continue      # no leaf in front of a flower
        old = g.random() < .06; tint = A((2.6, 1.75, .8)) if old else A((1., 1., 1.)) * g.uniform(.70, 1.35) * A((g.uniform(.85, 1.25), 1, g.uniform(.8, 1.2))); lf_ = inst(H_[int(g.integers(5))], e, M, g.uniform(.80, 1.28) * (.72 if lvl else 1) * (1 - .15 * j), tint)
        if e[2] < .50: pet.pop(); (bpy.data.objects.remove(lf_) if lf_.name not in [h.name for h in H_] else setattr(lf_, "location", (0, 0, -9)))      # the canes stay bare near the ground
        if g.random() < .30 and j > .5:                                                  # the thin flower spikes stand up opposite the leaf
            X = spline([p, p - d * .03 + UP * .05, p - d * .045 + UP * .13], 40); v, f = tube(X, np.r_[np.full(8, .0016), np.full(28, .0038), .0033, .0027, .0018, .0006], 12); v = v + vnorm(v, f) * (.0006 * np.sin(np.arange(len(v)) * 2.4))[:, None]; pet.append((v, f, np.tile((.40, .43, .22), (len(v), 1))))
    v, f, c = merge(pet); add("KavaStalks", v, f, sm, np.clip(c, 0, 1))
    # the moonflower vine: it winds up the canes and dangles small twisted buds
    VN = []; bm = through(mat("MoonBud", rough=.45, attr="Col", sss=.1), .3, (1., 1.05, .9)); bv, bS, bst = bloom(.075, 0., 3, 40, 90); bf = grid(40, 90, True); bf = bf if (vnorm(bv, bf) * (bv - bv.mean(0))).sum() > 0 else bf[:, ::-1]; bc = mixc((.30, .42, .18), (.84, .86, .78), ss(.1, .6, bS) * (.55 + .45 * (1 - bst))); cv, cf, cc = calyx(.075); BD = add("MoonBudSmall", *merge([(bv, bf, bc), (cv, cf, cc)])[:2], bm, merge([(bv, bf, bc), (cv, cf, cc)])[2])
    for k in range(9):
        q = canes[(stalks + [6, 9, 12, 15, 18])[k]][0]; n = (len(q) - 2) // 44; ax = q[:n * 44].reshape(n, 44, 3).mean(1); ra = np.linalg.norm(q[:n * 44].reshape(n, 44, 3)[:, 0] - ax, axis=1); i = np.arange(4, n - 4, 2); Tn = un(np.gradient(ax, axis=0)); u1 = un(np.cross(Tn, (.3, .9, .2))); u2 = np.cross(Tn, u1); an = i * .0045 / .145 * 2 * np.pi + k; rr = ra[i] + .0042 + .004 * np.abs(np.sin(an * .7)); X = ax[i] + u1[i] * (np.cos(an) * rr)[:, None] + u2[i] * (np.sin(an) * rr)[:, None]
        if k == 0: X = X[:int(len(X) * .40)]
        v, f = tube(X, np.linspace(.0046, .0026, len(X)), 9); VN.append((v, f, mixc((.10, .075, .050), (.16, .24, .07), np.clip(np.r_[np.repeat(np.linspace(0, 1, len(X)), 9), 0, 1] * 1.5, 0, 1))))
        for j in range(4): z = int(len(X) * g.uniform(.35, .97)); p = X[z]; d = unit(p * (1, 1, 0) + g.normal(0, .3, 3) * (1, 1, 0) + 1e-3); e = p + d * .09 - UP * .01; Y = spline([p, p + d * .05 + UP * .03, e], 20); v, f = tube(Y, .0024, 7); VN.append((v, f, np.tile((.16, .23, .07), (len(v), 1)))); dd = unit(d * .5 + UP * .9 + g.normal(0, .2, 3)); x_ = unit(np.cross(dd, (.2, .9, .1))); M = np.stack([x_, np.cross(dd, x_), dd], 1); o = inst(BD, e + dd * .045, M, g.uniform(.7, 1.15), (1, 1, 1))
    v, f, c = merge(VN); add("MoonVine", v, f, sm, c)
    # the landing flowers
    pm = mat("MoonPetal", rough=.52, attr="Col", sss=.25); pm.node_tree.nodes["Principled BSDF"].inputs["Subsurface Radius"].default_value = (.02, .025, .03); T = pm.node_tree; I = T.nodes["Principled BSDF"].inputs; q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Glow"; mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .55; T.links.new(q.outputs["Fac"], mu.inputs[0]); T.links.new(mu.outputs[0], I["Emission Strength"]); I["Emission Color"].default_value = (.55, .80, 1., 1); through(pm, .42, (.95, 1.02, 1.1)); cm = mat("MoonCalyx", rough=.5, attr="Col", sss=.1)
    for i, (p, R, late) in enumerate(PADS):
        v, f, c, gl, P = flower(R, 3 + i); o = add("MoonPad%d" % i, v, f, pm, c, dict(Glow=gl)); o.shape_key_add(name="Open"); op = opening(late); fr_ = range(1, LOOP + 2, 3); kn = A([0, .34, .68, 1.])
        for a_, nm in enumerate(("Bud", "Turn1", "Turn2")): key(o, nm, P[nm], [(fr, max(0., 1 - abs(op(fr) - kn[a_]) / .34)) for fr in fr_])
        key(o, "Press", P["Press"], [(fr, press(fr) if i == 0 else 0) for fr in (fr_ if i == 0 else (1, LOOP))]); e = bpy.data.objects.new("MoonPadHold%d" % i, None); S.collection.objects.link(e); cv, cf, cc = calyx(R); k = add("MoonCalyx%d" % i, cv, cf, cm, cc); o.parent = k.parent = e; sv_, sf_, sc_ = heart_(R); h_ = add("MoonHeart%d" % i, sv_, sf_, cm, sc_); h_.parent = e; [(setattr(h_, "scale", (max(.02, op(fr)),) * 3), h_.keyframe_insert("scale", frame=fr)) for fr in fr_]
        for w_, z_ in ((k, cv), (h_, sv_)):
            if i == 0: w_.shape_key_add(name="Rest"); key(w_, "Press", z_ - UP * (R * .50 * ss(-.80 * R, -.42 * R, z_[:, 2]))[:, None], [(fr, press(fr)) for fr in fr_])
        lean = p * (1, 1, 0) * .34; e.location = p; e.rotation_euler = (.34 - lean[1] * .7, lean[0] * .8, 0)
        if i == 0: [(setattr(e, "location", tuple(p + A([0, 0, -DIP * press(fr)]))), e.keyframe_insert("location", frame=fr)) for fr in fr_]
    dust(S, PADS[0][0], PADS[0][1]); return v
def dust(S, p, R):
    """The sleepy dust: pale grains that lift off the flower in a slow ring and sink."""
    g = np.random.default_rng(5); t = A([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 1.7; tf = A([(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)]); m = mat("MoonDust", (.75, .85, .95), .6, glow=(.60, .82, 1., 2.4))
    for k in range(7):
        n = 2400; a = g.uniform(0, 7, n); q = g.uniform(.35, 1.1, n) ** .7; P = np.stack([np.cos(a) * q, np.sin(a) * q, .10 + np.abs(g.normal(0, .22, n)) * (1.15 - q)], 1) + g.normal(0, 1, (n, 3)) * (.06, .06, .15) * R * 1.0; r = g.uniform(.0007, .0021, n); V_ = (P[:, None] + t[None] * r[:, None, None]).reshape(-1, 3); F_ = (np.arange(n)[:, None, None] * 4 + tf[None]).reshape(-1, 3); o = add("MoonDust", V_, F_, m); t0 = LAND + 3 + 2 * k
        for fr in (1, t0 - 1, t0, t0 + 12, t0 + 30, t0 + 60, t0 + 100, t0 + 101, LOOP + 1): u = np.clip((fr - t0) / 100, 0, 1); on = t0 <= fr <= t0 + 100; s = (.45 + 1.15 * u ** .55) if on else .001; o.scale = (s, s, s * (1.1 + 1.2 * u) if on else .001); o.location = p + A([.05 * np.sin(k * 2.), .05 * np.cos(k * 2.), -.14 + .62 * np.sin(np.pi * min(u * .62, 1)) * (.7 + .09 * k)]); o.rotation_euler = (0, 0, .8 * u + k); [o.keyframe_insert(c_, frame=int(fr)) for c_ in ("scale", "location", "rotation_euler")]
def night(S):
    """Just after sunset: cold sky, a moon behind the plant, a little light from the front."""
    for o in S.objects:
        if o.type == "LIGHT": o.data.energy *= .16; o.data.color = (.62, .78, 1.); o.rotation_euler = V((-.45, .62, .62)).to_track_quat("Z", "Y").to_euler()
    for n in S.world.node_tree.nodes:
        if n.type == "BACKGROUND": [S.world.node_tree.links.remove(l) for l in list(n.inputs[0].links)]; n.inputs[0].default_value = (.050, .095, .165, 1); n.inputs[1].default_value = 1.5
    for nm, at, to, e, z, col in (("MoonRim", (-1.8, 3.2, 3.6), (0, 0, 1.3), 210, 1.2, (.66, .82, 1.)), ("FrontSoft", (1.6, -3.6, 2.6), (0, 0, 1.2), 105, 2.8, (.66, .78, 1.)), ("LowGreen", (-2.4, -1.4, .5), (0, 0, .8), 30, 1.2, (.55, .9, .7))): l = bpy.data.lights.new(nm, "AREA"); l.energy = e; l.size = z; l.color = col; o = bpy.data.objects.new(nm, l); S.collection.objects.link(o); o.location = at; o.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); o.visible_camera = False
def mist(S):
    """Low mist between the trees: sheets that are thick near the ground and thin out upwards."""
    m = bpy.data.materials.new("Mist"); m.use_nodes = True; T = m.node_tree; L = T.links.new; T.nodes.remove(T.nodes["Principled BSDF"]); N_ = lambda k: T.nodes.new("ShaderNode" + k); e, t, x, a = N_("Emission"), N_("BsdfTransparent"), N_("MixShader"), N_("Attribute"); e.inputs[0].default_value = (.17, .30, .44, 1); e.inputs[1].default_value = .55; a.attribute_name = "Al"; L(a.outputs["Fac"], x.inputs[0]); L(t.outputs[0], x.inputs[1]); L(e.outputs[0], x.inputs[2]); L(x.outputs[0], T.nodes["Material Output"].inputs["Surface"])
    for i, y in enumerate((3.6, 5., 6.6, 8.6, 11.)): X, Z = np.meshgrid(np.linspace(-16, 16, 120), np.linspace(-.3, 7, 50), indexing="ij"); v = np.stack([X, 0 * X + y + .03 * X ** 2, Z], -1).reshape(-1, 3); al = (.62 * np.exp(-np.clip(v[:, 2], 0, None) / 1.5) + .16) * (.6 + .5 * noise(v * (1, 1, 2), .16, i, 3)); add("Mist", v, grid(120, 50), m, None, dict(Al=np.clip(al * (.45 + .12 * i) * ss(.02, 1.1, v[:, 2]), 0, .8))).visible_shadow = False
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); only = [q for q in ("main", "pad", "stem", "film") if q in sys.argv] or ["main", "pad", "stem"]; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=9, sun=(42, 30), grass=190000, litter=9000, lite=lite); S = bpy.context.scene; night(S); mist(S); dreamer(S, lite); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.render.use_persistent_data = False; S.frame_set(120)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    S.view_settings.exposure = .55; size = (int(1300 * z), int(1100 * z)); p, R, _ = PADS[0]
    if "main" in only: photo(out, (1.35, -4.0, 2.75), (0, 0, 1.12), 40, size, spp, 4., (.2, -.6, 1.4))
    if "pad" in only: S.frame_set(LAND + 15); photo(out.replace(".png", "_pad.png"), (.75, -1.75, 2.75), tuple(p + A([0, 0, -.10])), 42, size, spp, 5.6, tuple(p))
    if "stem" in only: photo(out.replace(".png", "_stem.png"), (.75, -1.75, .62), (.0, 0, .42), 42, size, spp, 5.)
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (1.35, -3.6, 2.35), (0, 0, 1.35), 40, size, spp, 5., (.1, -.4, 1.6))) for fr in (6, 44, 62, 120, LAND + 7, LAND + 30)]
