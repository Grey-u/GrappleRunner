"""
rubberheart.py  -  Rubberheart (floor 3): Panama rubber tree + kapok, with knots that beat like hearts.
The trunk is thorny everywhere except on the knots, where sap has set into rubber under split bark. Kick off a knot and it throws you twice as far.
Run: python3 rubberheart.py <picture or blend> <size> <samples> [film]
"""
from ground_plants import *
H, RIBS = 13.5, 9
KNOTS = [(1.55, -1.75, .50), (2.75, -1.05, .44), (3.75, -2.25, .52), (5.05, -1.45, .46), (6.35, -2.55, .42), (7.6, -.95, .40), (4.4, 1.1, .5), (2.3, 2.3, .46), (6.9, 1.9, .42)]        # height, direction, size
def wrap(a): return (a + np.pi) % (2 * np.pi) - np.pi
def radius(z): return .62 * (1 - .42 * np.clip(z / H, 0, 1)) + .05 * np.sin(z * .55 + 1)
def centre(z): return np.stack([.22 * np.sin(z * .28), .14 * np.sin(z * .36 + 1.), z], -1)
def trunk(beat=0., n=1150, m=1000, seed=3):
    """The whole trunk as one skin. beat swells the knots. Points stay in the same order, so it can move."""
    g = np.random.default_rng(seed); z = (np.linspace(0, 1, n) ** 1.25) * H - .08; a = np.linspace(-np.pi, np.pi, m, endpoint=False); Z, T = np.meshgrid(z, a, indexing="ij"); zz, tt = Z.ravel(), T.ravel(); C = centre(zz); R0 = radius(zz); D = np.stack([np.cos(tt), np.sin(tt), 0 * tt], 1); U = np.c_[D[:, :2] * 1.1, zz * .55]; low = np.exp(-np.clip(zz, 0, None) / .95); r = R0.copy(); ribc = np.zeros(len(zz)); foot = g.uniform(.75, 1.25, RIBS)
    for k in range(RIBS):                                                               # ribs that wander up the trunk and flare into fins at the ground
        th = -np.pi + 2 * np.pi * (k + .5) / RIBS + .16 * np.sin(zz * .8 + k * 2.1) + .20 * np.sin(k * 3.3) * low; d = wrap(tt - th) * R0; w = .115 + .03 * np.sin(k) + .02 * low; p = np.exp(-(np.abs(d) / w) ** 2.2) * (.55 + .45 * np.exp(-zz / 5)); r += p * (.115 + 1.45 * foot[k] * low ** 1.7); ribc = np.maximum(ribc, p)
    r += .030 * noise(U, .7, 5, 3) + .012 * noise(U * A([1, 1, 2.5]), 2.0, 6, 3) + 0.; inside, lip, drip, kn = np.zeros(len(zz)), np.zeros(len(zz)), np.zeros(len(zz)), np.zeros(len(zz)); wob = .10 * noise(U, 1.6, 8, 3)
    for i, (h, th, s) in enumerate(KNOTS):
        x = wrap(tt - th) * R0; y = zz - h; q = np.hypot(x / (s * .92), y / (s * 1.12)); near = q < 2.6
        if not near.any(): continue
        b = beat[i] if np.ndim(beat) else beat; bulge = np.exp(-(q / .95) ** 2.6); r += near * bulge * s * (.60 + .24 * b); op = np.hypot(x / (s * (.46 + .05 * b)), y / (s * .92)) + wob * 1.3 + .06 * np.cos(np.arctan2(y, x) * 9 + i); ins = ss(1.03, .93, op); r += near * (ins * s * .055 * (1 + b) + s * .085 * np.exp(-((op - 1.16) / .13) ** 2) * (1 + .4 * noise(U, 5, 9, 2)) - s * .06 * np.exp(-((op - .985) / .045) ** 2)); inside = np.maximum(inside, ins * near); lip = np.maximum(lip, np.exp(-((op - 1.14) / .16) ** 2) * near); kn = np.maximum(kn, ss(1.42, 1.18, q))
        for j in range(3): xd = (j - 1) * s * .20 + .03 * np.sin(zz * 5 + j); yy = -y - s * .80; ln = s * (1.2, 2.1, .9)[j]; t = np.clip(yy / ln, 0, 1); dr = np.exp(-((x - xd * (1 - .5 * t)) / (.014 + .010 * np.sin(t * 22 + j) ** 2)) ** 2) * ss(-.05, .02, yy) * ss(ln, ln * .93, yy); drip = np.maximum(drip, dr)
    V3 = np.c_[np.cos(tt) * 2.6, np.sin(tt) * 2.6, zz * .9]; plate = np.abs(noise(V3, 1.5, 21, 3)); crack = ss(.13, .0, plate) * (1 - inside) * (1 - .75 * ss(.4, .9, ribc)); wrk = np.sin(zz * 74 + 7 * noise(U, .8, 7, 3)); fineb = noise(V3 * A([1, 1, 1.6]), 7, 22, 3); r += (1 - inside) * (.0055 * wrk * ss(.25, .8, ribc) + .010 * fineb * (1 - .6 * ribc)) - .024 * crack; r += .010 * inside * noise(U * A([1, 1, .6]), 2.2, 23, 3); r += .016 * drip * (1 + .5 * np.sin(zz * 40)); cr = ss(.28, .0, np.abs(noise(U * A([2.2, 2.2, .8]), 1.7, 10, 3))) * (1 - kn) * (1 - inside); r -= .010 * cr; P = C + D * r[:, None]; P[:, 2] += -.02 * low; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    q1, q2, q3 = noise(U, 1.1, 11, 4), noise(U, 5, 12, 3), noise(U * A([1, 1, 3]), 9, 13, 2); bark = mixc((.050, .042, .034), (.215, .190, .150), np.clip(.45 + .4 * q1 + .3 * q2 + .45 * fineb, 0, 1)); green = mixc((.038, .062, .016), (.120, .160, .045), np.clip(.5 + .45 * q1 + .25 * q3 + .22 * wrk, 0, 1)); c = mixc(bark, green, ss(.15, .75, ribc) * ss(-.4, .5, q1 + .6 * ribc) * .85); c = mixc(c, (.018, .014, .011), crack * .85); c = mixc(c, c * .35, cr * .8); li = ss(.42, .52, noise(U, 3.3, 14, 4)); c = mixc(c, (.33, .34, .28), li * .55 * (1 - inside)); c = mixc(c, (.050, .080, .016), low * ss(-.2, .5, q1) * .7); c = mixc(c, (.030, .022, .016), ss(.4, .9, -q1) * (1 - ribc) * .5); c = mixc(c, mixc((.085, .050, .030), (.20, .13, .080), np.clip(.5 + .8 * fineb, 0, 1)), lip * .85); c = mixc(c, (.045, .026, .016), np.exp(-((inside - .35) / .2) ** 2) * .9 * (inside > .02))
    ve = np.exp(-(noise(U, 2.4, 15, 3) / .035) ** 2) + .5 * np.exp(-(noise(U, 5.5, 16, 2) / .05) ** 2); run = noise(U * A([3.2, 3.2, .45]), 1.6, 24, 3); rub = mixc((.150, .082, .038), (.385, .270, .150), np.clip(.5 + .55 * q1 + .45 * run, 0, 1)); rub = mixc(rub, (.60, .52, .38), ss(.45, .85, run + .25 * q2) * .7); rub = mixc(rub, (.085, .032, .022), np.clip(ve, 0, 1) * .75); c = mixc(c, rub, ss(.5, .95, inside)); c = mixc(c, (.66, .62, .52), drip * .92); return P, F, np.clip(c, 0, 1), np.clip(ss(.5, .95, inside) + .8 * drip, 0, 1), kn, ribc
def bark_mat():
    """Dull bark, and glossy rubber where the 'Wet' paint says so."""
    m = mat("RubberheartSkin", rough=.8, attr="Col", bump=.9, scale=34, sss=.12); T = m.node_tree; b = T.nodes["Principled BSDF"]; q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Wet"
    for sock, lo, hi in (("Roughness", .86, .30), ("Coat Weight", 0., .35), ("Subsurface Weight", .02, .45)): mr = T.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value, mr.inputs[4].default_value = lo, hi; T.links.new(q.outputs["Fac"], mr.inputs[0]); T.links.new(mr.outputs[0], b.inputs[sock])
    bp = [n for n in T.nodes if n.type == "BUMP"][0]; mr = T.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value, mr.inputs[4].default_value = .95, .05; T.links.new(q.outputs["Fac"], mr.inputs[0]); T.links.new(mr.outputs[0], bp.inputs["Strength"]); b.inputs["Subsurface Radius"].default_value = (.12, .07, .04); return m
def thorns(P, N, kn, ribc, z, NM, k=6400, seed=5):
    """Short fat cones, thick on the bark and never on a knot."""
    g = np.random.default_rng(seed); w = (1 - kn) ** 3 * (.5 + .6 * ribc) * np.exp(-np.clip(z, 0, None) / 9) * ss(.2, .7, z) * np.gradient(z.reshape(-1, NM), axis=0).ravel(); i = g.choice(len(P), k, p=w / w.sum()); V_, F_ = [], []; a = np.linspace(0, 2 * np.pi, 9, endpoint=False)
    for q in i: n_ = unit(N[q] + A([0, 0, .25]) + g.normal(0, .12, 3)); s1 = unit(np.cross(n_, (.1, .2, 1))); s2 = np.cross(n_, s1); r = g.uniform(.012, .034) * (1.2 if g.random() < .2 else 1); L = r * g.uniform(1.6, 2.6); ring = lambda rr, h: P[q] + n_ * (h - .006) + (s1 * np.cos(a)[:, None] + s2 * np.sin(a)[:, None]) * rr; V_.append(np.r_[ring(r * 1.25, 0), ring(r * .72, L * .30), ring(r * .30, L * .75), (P[q] + n_ * L)[None]]); o = 28 * len(F_); j = np.roll(np.arange(9), -1); F_.append(np.concatenate([np.c_[np.arange(9) + 9 * s_, j + 9 * s_, j + 9 * s_ + 9, np.arange(9) + 9 * s_ + 9] for s_ in (0, 1)] + [np.c_[np.arange(9) + 18, j + 18, np.full(9, 27), np.full(9, 27)]]) + o)
    V_, F_ = np.concatenate(V_), np.concatenate(F_); h = np.tile(np.r_[np.zeros(9), np.full(9, .35), np.full(9, .8), 1], k); return V_, F_, mixc((.16, .13, .095), (.095, .066, .048), h) * np.repeat(g.uniform(.7, 1.3, k), 28)[:, None]
def crown(seed=4):
    """Level branches in tiers, like a kapok, with hand-shaped leaves and a few pods bursting with white floss."""
    g = np.random.default_rng(seed); W_, tips = [], []
    def grow(p, d, L, r, lv):
        q = [p]; dd = d
        for i in range(5): dd = unit(dd + g.normal(0, .13, 3) + A([0, 0, .05 if lv else .02])); q.append(q[-1] + dd * L / 5)
        X = spline(q, 16); W_.append(tube(X, np.linspace(r, r * .45, 16), 9)); [tips.append((X[k], unit(X[k] - X[k - 1]), lv)) for k in range(6 if lv else 11, 16, 1 if lv > 1 else 2)]
        if lv < 3:
            for i in range(4 if lv == 0 else 3): k = int(g.integers(6, 15)); a = g.uniform(.5, 1.0) * g.choice([-1, 1]); e = np.array(Matrix.Rotation(a, 3, "Z")) @ dd; grow(X[k], unit(e + A([0, 0, g.uniform(-.05, .35)])), L * g.uniform(.45, .65), r * .42, lv + 1)
    for h, k, L in ((9.4, 4, 3.6), (11.2, 4, 3.0), (12.8, 5, 2.2)):
        for i in range(k): a = 2 * np.pi * i / k + h + g.normal(0, .2); d = A([np.cos(a), np.sin(a), .22]); c = centre(A([h]))[0]; grow(c + d * radius(h) * .5, unit(d), L * g.uniform(.85, 1.15), .15, 0)
    return join(W_), tips
def foliage(tips, seed=6, per=3):
    g = np.random.default_rng(seed); L, Fl, (u, w) = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), 1., .15, .4, (.75, .85), .0, 5, 3, 1, -.18); lv, lf, lc = [], [], []; n = 0
    for k in range(7): M = np.array(Matrix.Rotation((k - 3) * .74, 3, "Z") @ Matrix.Rotation(-.30, 3, "X")); lv.append(L * (1 - .05 * abs(k - 3)) @ M.T); lf.append(Fl + n); lc.append(mixc((1, 1, 1), (1.7, 1.6, 1.4), np.exp(-(w / .10) ** 2))); n += len(L)
    lv, lf, lc = map(np.concatenate, (lv, lf, lc)); q = [t for t in tips if t[2] > 0]; i = np.repeat(np.arange(len(q)), per); at = A([q[k][0] for k in i]) + g.normal(0, .16, (len(i), 3)); R = spin(len(i), g, .55); return lv, lf, lc, at, R, g.uniform(.16, .30, len(i)), mixc((.028, .066, .016), (.105, .165, .040), g.random(len(i)))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); film = "film" in sys.argv; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=9, sun=(46, 205), grass=60000, litter=16000, radius=11., lite=lite); S = bpy.context.scene; m = bark_mat(); nm = (700, 620) if lite else (1350, 1150) if not film else (600, 520); P, F, c, wet, kn, rib = trunk(0., *nm); N = vnorm(P, F); o_ = add("Rubberheart", P, F, m, c, dict(Wet=wet)); tv, tf, tc = thorns(P, N, kn, rib, P[:, 2], nm[1]); add("Thorns", tv, tf, mat("Thorn", rough=.6, attr="Col"), tc); (bv, bf), tips = crown(); q = noise(bv, 1.5, 3, 3); add("Branches", bv, bf, mat("Branch", rough=.8, attr="Col", bump=.4, scale=60), mixc((.10, .10, .055), (.25, .24, .17), np.clip(.5 + .5 * q, 0, 1))); L = foliage(tips); lm = through(mat("KapokLeaf", rough=.42, attr="Col"), .38); scatter("Leaves", *L, lm); print("leaves", len(L[3]) * 7, flush=True)
    # floss: ripe pods split and spill kapok; a few tufts lie on the ground
    g = np.random.default_rng(8); pl = Pelt(); q = [t for t in tips if t[2] > 1]; ct = A([q[k][0] for k in g.choice(len(q), 26, replace=False)]) - A([0, 0, .16]); gd = np.c_[g.normal(0, 2.2, (9, 2)), np.zeros(9)]; gd[:, 2] = ground_z(gd[:, 0], gd[:, 1]) + .03; ct = np.r_[ct, gd]; i = np.repeat(np.arange(len(ct)), 500); d = g.normal(0, 1, (len(i), 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); pl.grow(ct[i] + d * .05, d, g.normal(0, 1, d.shape), g.uniform(.03, .08, len(i)), A([.82, .80, .74]), .0010, lift=.8, curl=.6, k=5, clump=.3, rng=g); pl.make(mat("Floss", rough=.7, attr="Col")); pods = [tube(spline([p + A([0, 0, .16]), p + A([.01, 0, .06]), p + A([0, 0, -.10])], 9), A([.004, .022, .036, .044, .046, .042, .034, .020, .004]), 9) for p in ct[:26]]; add("Pods", *join(pods), mat("Pod", (.085, .055, .032), .7))
    if lite or film:                                                                    # two beats and a rest, passed up the trunk from knot to knot
        o_.shape_key_add(name="Rest")
        for h in range(3): k = o_.shape_key_add(name="Beat%d" % (h + 1)); k.data.foreach_set("co", trunk([1. if i % 3 == h else 0. for i in range(len(KNOTS))], *nm)[0].astype(np.float32).ravel())
        for h in range(3):
            k = o_.data.shape_keys.key_blocks["Beat%d" % (h + 1)]
            for fr, v in ((1, 0), (1 + h * 7, 0), (6 + h * 7, 1.), (12 + h * 7, .15), (17 + h * 7, .75), (26 + h * 7, 0), (60, 0)): k.value = v; k.keyframe_insert("value", frame=max(fr, 1))
        S.frame_start, S.frame_end = 1, 60; S.render.fps = 30; S.frame_set(1)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    S.view_settings.exposure = .45; size = (int(900 * z), int(1200 * z)); lo_ = A([-1.0, -8.2, 1.6])
    if film: [(S.frame_set(fr), photo(out.replace(".png", "_%02d.png" % fr), (-1.2, -3.8, 2.6), (-.1, -.3, 2.9), 40, size, spp, 5.)) for fr in (1, 6, 13, 20)]; sys.exit()
    photo(out, tuple(lo_), (.1, 0, 4.3), 26, size, spp, 5.6, (0, -.8, 3.)); photo(out.replace(".png", "_knot.png"), (-1.25, -3.1, 2.7), (-.05, -.4, 2.85), 38, size, spp, 4., (-.1, -.95, 2.9))
