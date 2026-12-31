"""
ground_plants.py  -  plants that fill the floor of the tower, made to be copied many times. Each one is grown from a number, so no two are alike.
Obsidian agave (floor 8): an agave whose leaf edges are real volcanic glass.   Marigold road (floor 10): drops its petals in a line, and they glow blue after dark.
Run: python3 ground_plants.py <agave|marigold|night> <picture> <size> <samples>
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../Creatures/Engine"))
from outdoors import *
def grid(n, m): i = np.arange(n * m).reshape(n, m); return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def agave(seed, size=1., n_leaf=52):
    """Returns leaf skin and glass as (points, faces, colours)."""
    g = np.random.default_rng(seed); S_, G_ = [], []; ga = np.pi * (3 - 5 ** .5)
    for k in range(n_leaf):
        age = 1 - k / (n_leaf - 1); az = k * ga + g.normal(0, .10); el = np.radians(84 - 88 * age ** .85 + g.normal(0, 4)); dead = age > .87; Ln = size * (.30 + .52 * np.sin(np.pi * (.22 + .62 * age))) * g.uniform(.88, 1.12); W = Ln * .105 * g.uniform(.9, 1.1); bend = (-.55 + .20 * g.normal()) * age ** 1.3 * (2.2 if dead else 1) + .16 * (1 - age)
        if g.random() < .10 and age > .4: bend -= .9
        n, m = 46, 15; u = np.linspace(0, 1, n); a = el + bend * u ** 1.7; ds = Ln / (n - 1); y = np.r_[0, np.cumsum(np.cos(a[:-1]) * ds)]; z = np.r_[0, np.cumsum(np.sin(a[:-1]) * ds)]; y = y + size * .030 * (.3 + age); T = np.c_[0 * u, np.cos(a), np.sin(a)]; N = np.c_[0 * u, -np.sin(a), np.cos(a)]; wd = W * (np.interp(u, [0, .06, .22, .50, .80, .95, 1], [.95, .80, .72, 1.0, .62, .20, .02])); cup = (.62 - .25 * u) * (1.6 if dead else 1); tw = g.normal(0, .10) * u ** 2; v = np.linspace(-1, 1, m); X = A([1., 0, 0]); C0 = np.c_[0 * u, y, z] + X * (g.normal(0, .03) * Ln * u ** 2)[:, None]
        sx, sn = np.sin(v * cup.max()) / np.sin(cup.max()), v ** 2; rip = .020 * np.sin(u * 21 + g.uniform(0, 6))[:, None] * np.abs(v)[None] ** 3; top = C0[:, None] + X * (wd[:, None] * sx)[..., None] + N[:, None] * (wd[:, None] * (cup[:, None] * sn + rip + tw[:, None] * v))[..., None]; thk = (.016 + .040 * (1 - u) ** 2)[:, None] * size * .9 * (1 - np.abs(v) ** 2.5) * (.35 if dead else 1); bot = top - N[:, None] * thk[..., None]
        P = np.r_[top.reshape(-1, 3), bot.reshape(-1, 3)]; F = np.r_[grid(n, m), grid(n, m)[:, ::-1] + n * m]; q = np.c_[np.repeat(u, m) * 4 + k * 3.3, np.tile(v, n), np.full(n * m, k * 1.7)]; uu, vv = np.repeat(u, m), np.tile(v, n)
        c = mixc((.135, .215, .190), (.225, .300, .265), np.clip(.5 + .5 * noise(q, .6, 3), 0, 1)); band = np.sin(uu * 34 + 1.6 * noise(q, .5, 7)) * .5 + .5; c = mixc(c, (.30, .36, .32), band * .30); ghost = np.exp(-((np.abs(vv) - .74 + .10 * np.abs(np.sin(uu * 24))) / .035) ** 2) * ss(.05, .2, uu); c = mixc(c, (.34, .40, .355), ghost * .55); c = mixc(c, (.30, .285, .10), ss(.62, .95, age + .22 * noise(q, .7, 9) + .12 * uu) * .75); c = mixc(c, (.62, .58, .42), ss(.10, .0, uu) * .7); sc = ss(.75, .95, noise(q, 5, 11, 2)); c = mixc(c, (.16, .10, .06), sc * .6)
        if dead: c = mixc((.20, .13, .075), (.34, .25, .15), np.clip(.5 + .6 * noise(q, 1.5, 13), 0, 1))
        rot = np.array(Matrix.Rotation(az, 3, "Z")); base = A([0, 0, size * (.02 + .10 * (1 - age))]); S_.append((P @ rot.T + base, F, np.r_[c, c * .80]))
        # the glass: a chipped black blade along each edge, thick at the leaf and thin outside, and a long needle at the tip
        for sd in (-1, 1):
            e = 90; ue = np.linspace(.10, .985, e); ip = lambda B: np.stack([np.interp(ue, u, B[:, j]) for j in range(3)], 1); edge = ip(top[:, 0 if sd < 0 else -1]); inn = ip(top[:, 2 if sd < 0 else -3]); Ne = ip(N); out = edge - inn; out /= np.linalg.norm(out, axis=1, keepdims=True) + 1e-9
            tooth = np.abs(((ue * (13 + 3 * g.random()) + g.random()) % 1) - .5) * 2; tooth = tooth ** 2.2; chip = g.uniform(.55, 1.2, e) * (g.random(e) > .07); h = Ln * (.008 + .026 * tooth) * chip * np.interp(ue, [.1, .2, .9, 1], [.3, 1, .8, .3]) * (.35 if dead else 1); tk = Ln * .0042
            pr = np.stack([edge - out * Ln * .006 + Ne * tk, edge + out * (h * .55)[:, None] + Ne * (tk * .75 * g.uniform(.4, 1.3, e))[:, None], edge + out * h[:, None], edge + out * (h * .55)[:, None] - Ne * (tk * .75 * g.uniform(.4, 1.3, e))[:, None], edge - out * Ln * .006 - Ne * tk], 1); G_.append((pr.reshape(-1, 3) @ rot.T + base, grid(e, 5), None))
        tv, tf = tube(np.stack([C0[-3], C0[-1] + T[-1] * Ln * .03, C0[-1] + T[-1] * Ln * .075]), A([.0065, .0045, .0004]) * Ln, 6); G_.append((tv @ rot.T + base, tf, None))
    def glue(L): o = 0; V_, F_, C_ = [], [], []; [(V_.append(a), F_.append(b + sum(len(x) for x in V_[:-1])), C_.append(c)) for a, b, c in L]; return np.concatenate(V_), np.concatenate(F_), (np.concatenate(C_) if C_[0] is not None else None)
    return glue(S_), glue(G_)
def glass():
    """Obsidian: black in the middle, smoky brown where the light gets through the thin edge."""
    m = mat("Obsidian", (.10, .070, .055), .035, trans=.55, ior=1.50, coat=.6, spec=.7); return m
def agave_skin(): m = mat("AgaveSkin", rough=.52, attr="Col", bump=.10, scale=120, sss=.10, coat=.05); return m
def place(L, at, turn, name, m, flat=False):
    v, f, c = L; R = np.array(Matrix.Rotation(turn, 3, "Z")); return add(name, v @ R.T + A(at), f, m, c, flat=flat)
def shards(seed, at, r, n=70):
    """Broken glass on the ground: an old one flowers once and then shatters."""
    g = np.random.default_rng(seed); V_, F_ = [], []
    for i in range(n): l = .012 + .05 * g.random() ** 2.5; w = l * g.uniform(.25, .6); p = A([(-w, 0, 0), (0, -l * .7, 0), (w * .8, -.1 * l, 0), (.1 * w, l, 0), (0, 0, l * .16), (0, .1 * l, -l * .10)]) * g.uniform(.7, 1.3, (6, 1)); R = spin(1, g, .5)[0]; a, d = g.uniform(0, 7), r * g.random() ** .6; V_.append(p @ R.T + A([at[0] + d * np.cos(a), at[1] + d * np.sin(a), .010 + ground_z(at[0] + d * np.cos(a), at[1] + d * np.sin(a))])); F_.append(A([(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (1, 0, 5), (2, 1, 5), (3, 2, 5), (0, 3, 5)]) + 6 * i)
    return np.concatenate(V_), np.concatenate(F_), None
# ------------------------------------------------------------------ marigold
def petal(g, L, W, n=9, m=9):
    """One ruffled petal: narrow foot, wide frilled lip, curling back."""
    u, v = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, m), indexing="ij"); w = W * (.16 + .84 * ss(.05, .8, u)); ph = g.uniform(0, 7, 3); fr = ss(.45, 1, u) * (.20 * np.sin(v * 7.5 + ph[0]) + .12 * np.sin(v * 13 + ph[1])); x = w * v; y = L * u + L * .05 * ss(.7, 1, u) * np.sin(v * 9 + ph[2]) - L * .10 * ss(.6, 1, u) * v ** 2; z = L * (.22 * u - .52 * ss(.5, 1, u) ** 1.6 * u) + W * fr + .10 * W * v ** 2; return np.stack([x, y, z], -1).reshape(-1, 3), grid(n, m), u.ravel(), v.ravel()
def bloom(g, R, dn=(.62, .33, .012), up=(.80, .56, .035)):
    """A full marigold head: about 190 petals packed from the rim to the heart."""
    V_, F_, C_, I_, n = [], [], [], [], 0; ga = np.pi * (3 - 5 ** .5); N = 185
    for i in range(N):
        t = (i / (N - 1)) ** .85; el = np.radians(-22 + 110 * t); az = i * ga + g.normal(0, .15); L = R * (.92 - .22 * t) * g.uniform(.9, 1.1); p, f, u, v = petal(g, L * .78, R * (.26 - .07 * t) * g.uniform(.85, 1.15)); M = np.array(Matrix.Rotation(az, 3, "Z") @ Matrix.Rotation(el, 3, "X") @ Matrix.Rotation(g.normal(0, .3), 3, "Y")); V_.append(p @ M.T + A([0, 0, R * .10 + R * .12 * t]) + (M @ A([0, L * .20, 0]))); F_.append(f + n); n += len(p); c = mixc(dn, up, ss(.25, 1, u)) * g.uniform(.86, 1.08); c = mixc(c, (.30, .085, .006), ss(.45, .0, u) * .75); C_.append(c); I_.append(np.repeat(ss(.55, 1, u)[None], 1, 0).ravel())
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_), np.concatenate(I_)
def feather_leaf(g, L):
    """A marigold leaf: a thin rib with 6 or 7 pairs of narrow toothed leaflets."""
    V_, F_, C_, n = [], [], [], 0; rib = spline([(0, 0, 0), (0, L * .5, L * .10), (0, L, -L * .06)], 24); v, f = tube(rib, np.linspace(.0016, .0006, 24), 5); V_.append(v); F_.append(f); C_.append(np.tile((.10, .17, .045), (len(v), 1))); n = len(v); k = 7
    for i in range(2 * k + 1):
        t = 1. if i == 2 * k else .20 + .74 * (i // 2) / k; sd = 0 if i == 2 * k else (-1, 1)[i % 2]; l = L * (.36 if sd else .40) * np.sin(np.pi * (.22 + .62 * t)) * g.uniform(.85, 1.1); w = l * .155; a, b = 19, 5; u, vv = np.meshgrid(np.linspace(0, 1, a), np.linspace(-1, 1, b), indexing="ij"); pr = np.sin(np.pi * u ** .8) ** .75 * (1 + .22 * (np.arange(a)[:, None] % 2) * (np.abs(vv) > .9)); x = w * vv * pr; y = l * u; z = l * (.10 * np.sin(np.pi * u) - .16 * u ** 2) + w * .35 * np.abs(vv) * pr; an = sd * -1. * (1.05 - .35 * t) + g.normal(0, .08); p = np.stack([x, y, z], -1).reshape(-1, 3) @ np.array(Matrix.Rotation(an, 3, "Z") @ Matrix.Rotation(g.normal(0, .18), 3, "Y")).T + rib[int(t * 23)]; V_.append(p); F_.append(grid(a, b) + n); n += len(p); C_.append(mixc((.040, .100, .026), (.085, .165, .045), g.random()) * (1 + .5 * np.exp(-(vv.ravel() / .22) ** 2))[:, None])
    return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_)
def marigold(seed, H=.42):
    g = np.random.default_rng(seed); green, heads = [], []; lib = [feather_leaf(g, .115) for _ in range(5)]
    for s_ in range(g.integers(5, 8)):
        az = g.uniform(0, 7) if s_ else 0; ln = H * g.uniform(.72, 1.08); lean = g.uniform(.12, .55) if s_ else .06; d = A([np.cos(az), np.sin(az), 0]); st = spline([(0, 0, 0), d * lean * ln * .45 + (0, 0, ln * .42), d * lean * ln * .85 + (0, 0, ln)], 40); v, f = tube(st, np.linspace(.0062, .0034, 40), 8); green.append((v, f, mixc((.115, .155, .055), (.17, .10, .07), np.r_[np.repeat(ss(.4, 0, np.linspace(0, 1, 40)), 8), 0, 0])))
        for k in range(17):
            t = .10 + .82 * k / 17 + g.normal(0, .015); q = st[int(np.clip(t, 0, 1) * 39)]; lv, lf, lc = lib[g.integers(5)]; sz = (1.10 - .45 * t) * g.uniform(.8, 1.15); M = np.array(Matrix.Rotation(k * 2.4 + az, 3, "Z") @ Matrix.Rotation(np.radians(g.uniform(5, 48)), 3, "X")); green.append((lv * sz @ M.T + q, lf, lc * g.uniform(.75, 1.2)))
        up = unit(st[-1] - st[-4]); bud = g.random() < .22; R = .017 if bud else g.uniform(.036, .050); ax = np.array(V((0, 0, 1)).rotation_difference(V(unit(up + g.normal(0, .16, 3)))).to_matrix()); cv, cf = tube(np.stack([st[-1] - up * .004, st[-1] + up * .010, st[-1] + up * (.026 if bud else .020)]), A([.0045, .0105, .0115 if not bud else .0085]), 12); green.append((cv, cf, np.tile((.105, .185, .050), (len(cv), 1)))); bv, bf, bc, bi = bloom(g, R); heads.append((bv @ ax.T + st[-1] + up * (.014 if not bud else .017), bf, bc, bi))
    def glue(L, k): n = 0; o_ = [[] for _ in range(k)]; [(o_[0].append(x[0]), o_[1].append(x[1] + sum(len(z) for z in o_[0][:-1])), [o_[j].append(x[j]) for j in range(2, k)]) for x in L]; return [np.concatenate(z) for z in o_]
    return glue(green, 3), glue(heads, 4)
def road(x): return .55 * np.sin(x * .55 + .4) + .12 * np.sin(x * 1.7)
def marigolds(glow, seed=3, n=46, detail=1.):
    """The road: plants on both sides, and a line of dropped petals down the middle."""
    g = np.random.default_rng(seed); kinds = [marigold(seed * 10 + i) for i in range(5)]; gm = through(mat("MarigoldGreen", rough=.55, attr="Col"), .30); pm = mat("Petal", rough=.55, attr="Col", sss=.15); T = pm.node_tree; b = T.nodes["Principled BSDF"]
    q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Glow"; b.inputs["Emission Color"].default_value = (.02, .16, 1., 1); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .55 * glow; T.links.new(q.outputs["Fac"], mu.inputs[0]); T.links.new(mu.outputs[0], b.inputs["Emission Strength"]); through(pm, .38, (1.25, 1.1, .6)); base = {}
    for i, (gr, hd) in enumerate(kinds): a = add("MarigoldLeaves", *gr[:2], gm, gr[2]); h = add("MarigoldHeads", *hd[:2], pm, hd[2], dict(Glow=hd[3])); base[i] = (a, h)
    for i in range(n):
        y = -6 + 13 * (i // 2) / (n / 2) + g.normal(0, .08); sd = (-1, 1)[i % 2]; x = road(y) + sd * g.uniform(.36, .85); k = i % 5; sz = g.uniform(.75, 1.25)
        for o in base[k]: c = bpy.data.objects.new(o.name, o.data); bpy.context.scene.collection.objects.link(c); c.location = (x, y, ground_z(x, y) - .01); c.rotation_euler = (g.normal(0, .05), g.normal(0, .05), g.uniform(0, 7)); c.scale = (sz,) * 3
    for a, h in base.values(): a.hide_render = h.hide_render = True
    pv, pf, pu, pvv = petal(g, .034, .012); k = 5200; y = g.uniform(-6, 7, k); x = road(y) + g.normal(0, .055, k) * (1 + 1.2 * (g.random(k) < .15)); at = np.c_[x, y, ground_z(x, y) + .012 + .012 * g.random(k)]; W = scatter("RoadPetals", pv, pf, np.ones((len(pv), 3)), at, spin(k, g, .45), g.uniform(.7, 1.3, k), mixc((.66, .36, .014), (.82, .58, .04), g.random(k)), pm); a = W.data.attributes.new("Glow", "FLOAT", "POINT"); a.data.foreach_set("value", (np.tile(ss(.2, 1, pu), k) * np.repeat(g.uniform(.35, 1, k), len(pv))).astype(np.float32))
if __name__ == "__main__":
    what, out, z, spp = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); bpy.ops.wm.read_factory_settings(use_empty=True); g = np.random.default_rng(5); size = (int(1200 * z), int(900 * z)); lite = out.endswith(".blend")
    if what == "agave":
        set_outdoors(seed=4, sun=(42, 232), grass=30000, lite=lite); sk, gl = agave_skin(), glass(); kinds = [agave(20 + i, 1.) for i in range(4)]; spots = [(0, 0, 1.15, 0)] + [(1.05, .75, .62, 1), (-1.15, .95, .85, 2), (.35, 1.9, 1.0, 3), (-2.1, 2.4, 1.1, 1), (1.9, 2.6, 1.05, 2), (-.62, -.55, .30, 3), (.78, -.35, .24, 1), (3.0, 4.2, 1.1, 0), (-3.4, 4.4, 1., 3), (.2, 4.4, .9, 1)]
        for x, y, s_, k in spots:
            for L, nm, m in ((kinds[k][0], "Agave", sk), (kinds[k][1], "AgaveGlass", gl)): place((L[0] * s_, L[1], L[2]), (x, y, float(ground_z(x, y))), x * 3 + y, nm, m, nm == "AgaveGlass")
        add("Shards", *shards(2, (.55, -.62), .38)[:2], gl, flat=True)
        if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
        photo(out, (.55, -3.5, 1.05), (.02, .2, .38), 58, size, spp, 2.8, (0, -.1, .4))
    else:
        night = what == "night"; set_outdoors(seed=6, sun=(54, 238), strength=.10 if night else 1., grass=50000, lite=lite)
        if night: bpy.data.lights["Sun"].color = (.55, .70, 1.); bpy.data.lights["Sun"].energy = .55
        marigolds(1. if night else 0.)
        if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
        photo(out, (road(-3.0) + .15, -3.3, .78), (road(.3), .3, .20), 40, size, spp, 2.8, (road(-1.6), -1.5, .3))
