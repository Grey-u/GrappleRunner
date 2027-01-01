"""
light_parrotfish.py  -  the Jade parrotfish for the headset.
SK_Jade_parrotfish: one still bone and two shapes, WaveA and WaveB (cos(t) and -sin(t) make the wings beat).
SM_Jade_sand_puff: one puff of green grains for a particle effect: start it small at the vent, let it grow and fall.
Run: python3 light_parrotfish.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/JadeParrotfish")); import jade_parrotfish as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Jade_parrotfish"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, WG = [], []
def put(v, f, c, ro, tris, low=None, wing=0.):
    p = Piece(v, f, c, tris, .3); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); p.low = low; PC.append(p); WG.append(wing); return p
def net(v, f, n, m, ri, ci, closed=False):
    """Keep some rows and some columns of a shape that was made as a grid."""
    ri, ci = np.array(ri), np.array(ci); I = (ri[:, None] * m + ci[None]).ravel(); a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); g = v[I]; N = vnorm(v, np.asarray(f))[I]; return g, (F[:, ::-1] if (vnorm(g, F) * N).sum() < 0 else F)
rd = lambda n, k: np.unique(np.linspace(0, n - 1, k).astype(int)); v, f, c, r, _ = X.body(); put(v, f, c, r, 13000)
for sg in (-1, 1): v, f, c, r = X.wing(sg); half_ = np.r_[0, 8, 24, 48, 76, 100, 114]; put(v, f, c, r, 0, net(v, f, 300, 240, np.unique(np.r_[0, 10, 24, 44, rd(300, 15)]), np.r_[half_, 120, 240 - half_[:0:-1]], True), 1.)
for v, f, c, r in X.beak(): put(v, f, c, r, 0, net(v, f, 180, 60, rd(180, 25), [0, 4, 9, 14, 19, 24, 28, 30, 34, 42, 52], True))
for (n, m, a, b), (v, f, c, r, al) in zip(((620, 34, 46, 4), (360, 34, 26, 4), (560, 60, 41, 6), (90, 41, 8, 5), (90, 41, 8, 5)), X.fins()): put(v, f, c, r, 0, net(v, f, n, m, rd(n, a), rd(m, b)))
for (n, m, a, st), (v, f, c, r, al) in zip(((420, 20, 30, 4), (40, 9, 5, 3), (40, 9, 5, 3)), X.fins()[5:]): put(v, f, c, r, 0, net(v, f, n, m, rd(n, a), range(0, m, st), True))
for v, f, c, r in X.eyes(): d = A([np.sign(v[:, 0].mean()), .15, .15]) * .0035; put(v + d, f, c, r, 420)                # a touch further out: the simpler skin round it is not as deep
lo, tg = light("Jade_parrotfish", PC, OUT, 4096, .0018, angle=72); v = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); wings = np.concatenate([p.v for p, w in zip(PC, WG) if w]); rest = np.concatenate([p.v for p, w in zip(PC, WG) if not w]); iw = (cKDTree(wings).query(v)[0] < cKDTree(rest).query(v)[0]).astype(float); lo.shape_key_add(name="Basis")
for nm, D in zip(("WaveA", "WaveB"), X.beatw(v.astype(float), iw)): k = lo.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (v + D).astype(np.float32).ravel()); k.value = 0
ar = skeleton("ParrotfishRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(v))); fbx(OUT + "/SK_Jade_parrotfish.fbx", [ar, lo]); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
g = np.random.default_rng(3); n = 420; t = A([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 1.7; P = g.normal(0, 1, (n, 3)) * (.050, .070, .085); r = g.uniform(.003, .0065, n); ob = add("Puff", (P[:, None] + t[None] * r[:, None, None]).reshape(-1, 3), (np.arange(n)[:, None, None] * 4 + A([(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)])[None]).reshape(-1, 3).astype(int), mat("JadeGrain")); col = np.repeat(mixc(*X.GREEN, g.random(n)), 4, 0); a = ob.data.color_attributes.new("Color", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype(np.float32).ravel()); ob.data.uv_layers.new(name="UVMap"); fbx(OUT + "/SM_Jade_sand_puff.fbx", [ob]); print("wing points", int(iw.sum()), "DONE")
