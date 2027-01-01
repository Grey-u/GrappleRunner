"""
light_loomstalk.py  -  the Loomstalk for the headset.
SM_Loomstalk_clump: four stalks, an old stump and the flowers. It stands still for now: no wind on it yet.
SK_Loomstalk_snap: the stalk a player can snap, with shapes Snap1, Snap2, Snap3 (blend them in turn) and SwayA, SwayB for the wind. SK_Loomstalk_silk has the same shapes, so the threads stay fixed to both ends.
SM_Loomstalk_hank: the dried silk on the old stump. Hide it when a player takes it.
Silk is coloured at its corners and needs no picture. Prickles are painted on.
Run: python3 light_loomstalk.py <folder for the results>
"""
from light_props import *; import loomstalk as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Loomstalk"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); L, M, Z, B = X.plant(); pick = lambda n, k: np.unique(np.linspace(0, n - 1, max(2, k)).astype(int))
FINE = [16, 14]                                                                          # rows and columns of a sheath: too few, and the inner sheath pokes through the outer
def few(p):
    """Keep a few rows and columns of a piece that was made as a grid. Returns (which points, faces), or nothing if it is too small to keep."""
    v, f = p[0], p[1]; m = int(f[0].max()) - 1; n = len(v) // m if m > 2 and len(v) % m == 0 else 0
    if n < 2 or m < 9: return None
    closed = len(f) == (n - 1) * m
    if m == 46: ri, ci = pick(n, FINE[0]), pick(m, FINE[1])                                       # a sheath
    elif m == 15: ri, ci = pick(n, 20), pick(m, 4)                                     # a leaf stalk
    elif m == 13: ri, ci = pick(n, 2 + n // 12), pick(m, 4)                            # a strip of blade
    elif m == 260: ri, ci = A([8, 40, 79]), np.arange(0, 260, 20)                      # the broken face
    elif m == 160: ri, ci = A([0, 30, 60, 84, 92, 109]), np.arange(0, 160, 12)         # a seed head
    else: ri, ci = pick(n, 7), pick(m, 4)
    I = (ri[:, None] * m + ci[None]).ravel(); a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], q[1:], np.roll(q, -1, 1)[1:], np.roll(q, -1, 1)[:-1]], -1).reshape(-1, 4) if closed else np.stack([q[:-1, :-1], q[1:, :-1], q[1:, 1:], q[:-1, 1:]], -1).reshape(-1, 4); N = vnorm(v, f)[I]; return I, (F[:, ::-1] if (vnorm(v[I], F) * N).sum() < 0 else F)
def petal(p):                                                                            # petals come from leaf(): 46 rows of 25
    I = (pick(46, 6)[:, None] * 25 + pick(25, 4)[None]).ravel(); F = G2(6, 4); N = vnorm(p[0], p[1])[I]; return I, (F[:, ::-1] if (vnorm(p[0][I], F) * N).sum() < 0 else F)
def pipe(p, n, m, a, b):
    ri, ci = pick(n, a), np.arange(0, m, m // b)[:b]; I = (ri[:, None] * m + ci[None]).ravel(); q = np.arange(len(ri) * b).reshape(-1, b); j = np.roll(q, -1, 1); F = np.stack([q[:-1], j[:-1], j[1:], q[1:]], -1).reshape(-1, 4); N = vnorm(p[0], p[1])[I]; return I, (F[:, ::-1] if (vnorm(p[0][I], F) * N).sum() < 0 else F)
def simple(lot):
    """A light copy of a whole lot. Small bits without a light shape only lend their colour to the picture."""
    low = X.Lot(); V, F, C, R, n = [], [], [], [], 0
    for p in lot.P:
        V.append(p[0]); F.append(p[1] + n); C.append(p[2]); R.append(p[3]); n += len(p[0]); k = len(p[0]); r = petal(p) if k == 46 * 25 and int(p[1][0].max()) - 1 == 25 else pipe(p, 140, 18, 12, 5) if k == 140 * 18 + 2 else None if k == 196 or k < 100 else few(p)
        if r is not None: I, f = r; low.put(p[0][I], f, p[2][I], p[3][I], p[4][I], p[5])
    pc = Piece(np.concatenate(V), np.concatenate(F), np.concatenate(C), 0, .4); pc.rv = np.concatenate(R); pc.ex = np.zeros((n, 2)); K, W = low.poses(); f, c, r = low.mesh(); pc.low = (K[0], f); return pc, K, W
def shapes(ob, K, W):
    ob.shape_key_add(name="Whole")
    for nm, v in (("Snap1", K[1]), ("Snap2", K[2]), ("Snap3", K[3]), ("SwayA", W[0]), ("SwayB", W[1])): k = ob.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", v.astype(np.float32).ravel()); k.value = 0
wipe = lambda: [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
both_ = X.Lot(); both_.P = L.P + B.P; pc, K, W = simple(both_); lo, _ = light("Loomstalk_clump", [pc], OUT, 4096, .0012, angle=80); fbx(OUT + "/SM_Loomstalk_clump.fbx", [lo]); wipe()
FINE[:] = [18, 16]; pc, K, W = simple(M); lo, _ = light("Loomstalk_snap", [pc], OUT, 2048, .002, angle=80); shapes(lo, K, W); ar = skeleton("LoomRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(K[0]))); fbx(OUT + "/SK_Loomstalk_snap.fbx", [ar, lo]); wipe()
def ribbons(p, k, sides, every, segs, wide, seed):
    """Silk as flat ribbons: every so many threads stays, and gets wider to make up for the others. Each thread is a tube of k rows of 4."""
    per = k * 4 + 2; n = len(p[0]) // per; t = np.arange(0, n, every); ri = pick(k, segs + 1); I = (t[:, None, None] * per + ri[None, :, None] * 4 + A(sides)[None, None]).reshape(-1).astype(int); q = np.arange(segs)[:, None] * 2 + A([0, 1, 3, 2]); F = (np.arange(len(t))[:, None, None] * (segs + 1) * 2 + q[None]).reshape(-1, 4).astype(int)
    def fat(v): w = v[I].reshape(-1, 2, 3); c = w.mean(1, keepdims=True); return (c + (w - c) * wide).reshape(-1, 3)
    return fat, F, I
def silk(nm, lot, skel):
    K, W = lot.poses(); f, c, r = lot.mesh(); ob = add(nm, K[0], f, mat("LoomSilkThreads"), None); a = ob.data.color_attributes.new("Color", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel()); ob.data.uv_layers.new(name="UVMap"); print("  ", nm, len(f) * 2, "triangles")
    if not skel: fbx(OUT + "/SM_%s.fbx" % nm, [ob]); wipe(); return
    shapes(ob, K, W); ar = skeleton("LoomRig", [("root", (0, 0, 0), None)], ob, np.zeros(len(K[0]))); fbx(OUT + "/SK_%s.fbx" % nm, [ar, ob]); wipe()
th = Z.P[-1]; fat, F, I = ribbons(th, 30, (0, 2), 2, 8, 2.0, 1); S_ = X.Lot(); S_.put(fat(th[0]), F, th[2][I], .3, th[4][I], poses=[fat(v) for v in th[6]]); silk("Loomstalk_silk", S_, True)
# the dried hank: its threads have different lengths, so each one is found by its caps
hk = Z.P[0]; H = X.Lot(); f = hk[1]; per = []; o = 0; cap = np.nonzero(np.diff(np.r_[-1, hk[0][:, 2]]) > .25)[0]
import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components; e = np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 3]]]; _, lab = connected_components(sp.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), (len(hk[0]),) * 2)); st = np.r_[0, np.nonzero(np.diff(lab))[0] + 1, len(lab)]
for i in range(0, len(st) - 1, 4):
    v = hk[0][st[i]:st[i + 1]]; k = (len(v) - 2) // 4; ri = pick(k, max(3, int(20 * k / 110))); J = (ri[:, None] * 4 + A([0, 2])[None]).ravel(); w = v[J].reshape(-1, 2, 3); c = w.mean(1, keepdims=True); w = (c + (w - c) * 3.4).reshape(-1, 3); H.put(w, np.arange(len(ri) - 1)[:, None] * 2 + A([0, 1, 3, 2]), hk[2][st[i]:st[i + 1]][J], .35)
for p in Z.P[1:-1:3]: J = (pick(12, 4)[:, None] * 4 + A([0, 2])[None]).ravel(); w = p[0][J].reshape(-1, 2, 3); c = w.mean(1, keepdims=True); H.put((c + (w - c) * 3).reshape(-1, 3), np.arange(3)[:, None] * 2 + A([0, 1, 3, 2]), p[2][J], .35)
silk("Loomstalk_hank", H, False); print("DONE")
