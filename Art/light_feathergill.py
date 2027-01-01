"""
light_feathergill.py  -  the Feather-gill serpentfish for the headset.
SK_Feather_gill: one still bone and two shapes, WaveA and WaveB (cos(t) and -sin(t) make the plumes breathe and the neck drift).
SK_Feather_gill_air: the beads of air as a model of their own with the same two shapes, so the game can hide them once a player has breathed them in.
The flower-mouths become single pale flecks, and the soft barbs are left out.
Run: python3 light_feathergill.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/FeatherGill")); import feather_gill as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Feather_gill"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, MV = [], []; rd = lambda n, k: np.unique(np.linspace(0, n - 1, k).astype(int)); b = X.Lot(); b.laid(*X.body()); h = X.Lot(); X.face(h); X.fins(h); bd = []
def grid_(m, s, closed, ri, ci): a, c = len(ri), len(ci); q = np.arange(a * c).reshape(a, c); return (np.array(ri)[:, None] * s + np.array(ci)[None]).ravel(), (np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, c))
def join_(P, L, uv=True):
    """P = the fine pieces, L = (which points stay, faces, place in the picture) for each of them. All become one piece."""
    F, o = [], 0
    for p in P: f = p[1]; F.append((f if f.shape[1] == 4 else np.c_[f, f[:, 2]]) + o); o += len(p[0])
    cat = lambda k: np.concatenate([p[k] for p in P]); pc = Piece(cat(0), np.concatenate(F), cat(2), 0, .3); pc.rv = cat(3); pc.ex = np.zeros((o, 2)); N = vnorm(pc.v, pc.f); V_, F_, U_, D0, D1, o, n = [], [], [], [], [], 0, 0
    for p, (I, f, u) in zip(P, L):
        if len(I): v = p[0][I]; g = f[:, ::-1] if (vnorm(v, f) * N[o + I]).sum() < 0 else f; V_.append(v); F_.append((g if g.shape[1] == 4 else np.c_[g, g[:, 2]]) + n); U_.append(u); D0.append(p[5][I]); D1.append(p[6][I]); n += len(v)
        o += len(p[0])
    pc.low = (np.concatenate(V_), np.concatenate(F_)) + ((np.concatenate(U_),) if uv else ()); PC.append(pc); MV.append((np.concatenate(D0), np.concatenate(D1)))
# the plumes: quills and leaves share small patches of the picture
P, L, none = [], [], (np.zeros(0, int), None, None); g = np.random.default_rng(2); fl, mvf = [], []
for k in [q for q in range(X.NP) if q != 8] + [8]:                                       # plume 8 is the biggest: it goes last, and its leaves paint the picture for all the others
    lot = X.Lot(); q = X.plume(k, bd); [X.put_plume(lot, k, *e[:5]) for e in q]
    for j, p in enumerate(lot.P):
        m = len(p[0])
        if j == 0: ri, ci = rd(120, 8), range(0, 20, 4); I, f = grid_(m, 20, True, ri, ci); u = np.stack(np.meshgrid(ri / 119, np.abs(np.linspace(-1, 1, 5, endpoint=False)), indexing="ij"), -1).reshape(-1, 2); L.append((I, f, np.c_[(k + .1 + .8 * u[:, 1]) / X.NP, .72 + .24 * u[:, 0]])); P.append(p)
        elif j <= len(lot.P) - 3: ri, ci = A([0, 5, 10, 14]), A([0, 4, 8]); I, f = grid_(m, 9, False, ri, ci); u = np.stack(np.meshgrid(ri / 14, ci / 8, indexing="ij"), -1).reshape(-1, 2); c = (j + k * 7) % 30; L.append((I, f, np.c_[(c + .08 + .84 * u[:, 1]) / 30, .02 + .66 * u[:, 0]])); P.append(p)
        elif j == len(lot.P) - 1:                                                        # each flower-mouth: one pale three-cornered fleck, from the tips of three of its six arms
            t0 = X.polyp()[0]; w = len(t0); tip = [26 + 15 * a + 13 for a in (0, 2, 4)]; n_ = m // w; I = (np.arange(n_)[:, None] * w + A(tip)).ravel().astype(int); v = p[0][I].reshape(-1, 3, 3); c = v.mean(1, keepdims=True); fl.append((c + (v - c) * 1.25).reshape(-1, 3)); mvf.append((p[5][I], p[6][I]))
join_(P, L); pc = PC[-1]; keep, o = [], 0
for i, p in enumerate(P):                                                              # paint only from the quills and the leaves that end up in the picture, never from barbs or flower-mouths
    if len(p[0]) != 135: keep.append((p, L[i]))
last = {}
for i, p in enumerate(P):
    if len(p[0]) == 135: last[round(float(L[i][2][0, 0]), 4)] = p
src = [p for p, _ in keep] + list(last.values()); F, o = [], 0
for p in src: f = p[1]; F.append((f if f.shape[1] == 4 else np.c_[f, f[:, 2]]) + o); o += len(p[0])
F = np.concatenate(F); pc.v = np.concatenate([p[0] for p in src]).astype(float); pc.f = np.r_[F[:, :3], F[:, [0, 2, 3]]]; pc.f = pc.f[(pc.f[:, 0] != pc.f[:, 1]) & (pc.f[:, 1] != pc.f[:, 2]) & (pc.f[:, 0] != pc.f[:, 2])]; pc.c = np.concatenate([p[2] for p in src]); pc.rv = np.concatenate([p[3] for p in src]); pc.ex = np.zeros((o, 2)); print("paint from", len(last), "leaves"); v = np.concatenate(fl); pc = Piece(v, np.arange(len(v)).reshape(-1, 3), np.tile((.66, .68, .56), (len(v), 1)), 0, .3); pc.rv = np.full(len(v), .35); pc.ex = np.zeros((len(v), 2)); pc.low = (v, pc.f, np.tile(A([(.01, .975), (.05, .975), (.03, .995)]), (len(v) // 3, 1))); PC.append(pc); MV.append([np.concatenate([q[i] for q in mvf]) for i in (0, 1)])
L = []
for p in h.P:
    m = len(p[0]); s = int(p[1][0].max()) - 1; closed = m % s != 0; r = (m - 2) // s if closed else m // s; ri = rd(r, {60: 8, 24: 4, 9: 2, 44: 10, 900: 64}.get(r, 6)); eye = m in (44 * 44, 44 * 44 + 2, 44 * 44 + 1) and s == 44; ci = np.arange(0, s, {7: 3, 44: 4}.get(s, 4)) if (closed or eye) else rd(s, {44: 12, 9: 3, 30: 3}.get(s, 4)); I, f = grid_(m, s, closed or eye, ri, ci); L.append((I, f, None))
join_(h.P, L, False); q = b.P[0]; bp_ = Piece(q[0], q[1], q[2], 6400, .3); bp_.rv = q[3]; bp_.ex = np.zeros((len(q[0]), 2)); PC.append(bp_)
lo, _ = light("Feather_gill", PC, OUT, 4096, .0015, split=.40); v = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); n = sum(len(m[0]) for m in MV); near = cKDTree(q[0]).query(v[n:])[1]
def shapes(ob, v, D):
    ob.shape_key_add(name="Basis")
    for nm, d in zip(("WaveA", "WaveB"), D): k = ob.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (v + d).astype(np.float32).ravel()); k.value = 0
shapes(lo, v, [np.concatenate([m[i] for m in MV] + [q[5 + i][near]]) for i in (0, 1)]); ar = skeleton("SerpentRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(v))); fbx(OUT + "/SK_Feather_gill.fbx", [ar, lo]); [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
# the air
g = np.random.default_rng(5); pick = [bd[i] for i in g.choice(len(bd), min(300, len(bd)), replace=False)]; t = (1 + 5 ** .5) / 2; iv = A([(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]) / np.hypot(1, t); fi = A([(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]).astype(int); a = X.Lot()
for k, c, r in pick: X.put_plume(a, k, c + iv * r * 1.15, fi, np.ones((12, 3)), .05, 1.)
v, f, c, _, _, D0, D1 = a.all(); ob = add("Air", v, f, mat("AirBead")); ob.data.uv_layers.new(name="UVMap"); [setattr(p_, "use_smooth", True) for p_ in ob.data.polygons]; shapes(ob, v, (D0, D1)); ar = skeleton("SerpentRig", [("root", (0, 0, 0), None)], ob, np.zeros(len(v))); fbx(OUT + "/SK_Feather_gill_air.fbx", [ar, ob]); print("air", len(pick), "beads", len(f), "triangles DONE")
