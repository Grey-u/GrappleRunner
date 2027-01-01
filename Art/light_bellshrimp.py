"""
light_bellshrimp.py  -  the Cenote bell-shrimp for the headset.
SK_Cenote_bell_shrimp has two bones (body, thumb) and two shapes, WaveA and WaveB (cos(t) and -sin(t) make it row). Turn the thumb bone up by about 60 degrees to open the bell, then back to 0 in two frames: that is the snap.
The Mask picture: red = roughness, green = how far down the body a spot is, blue = which side it is on (middle grey = neither, white = right, black = left).
With green and blue the material can run the light of the echo down one side: see EchoAt and EchoSide in import_props.py.
Run: python3 light_bellshrimp.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/BellShrimp")); import bell_shrimp as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Cenote_bell_shrimp"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, MV, W_ = [], [], []; rd = lambda n, k: np.unique(np.linspace(0, n - 1, k).astype(int))
def move(lot, I):
    """How the chosen points move: the same sum as in bell_shrimp.py."""
    V = np.concatenate([p[0] for p in lot.P]).astype(float); w = X.lay(V); return [(X.lay(V + np.concatenate([p[7][k] for p in lot.P]) + X.sway_(V, q)) - w)[I] for k, q in enumerate((0, np.pi / 2))]
def simple(lot, box, cols):
    """Every piece keeps a few of its own rows and sides, and gets its own small place in the picture. box = (left, bottom, right, top)."""
    V = X.lay(np.concatenate([p[0] for p in lot.P]).astype(float)); Fd, o = [], 0
    for p in lot.P: f = np.asarray(p[1]); Fd.append((f if f.shape[1] == 4 else np.c_[f, f[:, 2]]) + o); o += len(p[0])
    Fd = np.concatenate(Fd); cat = lambda k: np.concatenate([p[k] for p in lot.P]); pc = Piece(V, Fd, cat(2), 0, .3); pc.rv = cat(3); pc.ex = np.c_[np.clip(cat(5), 0, 1), .5 + .5 * np.clip(cat(6), -1, 1)]; N = vnorm(pc.v, pc.f); nrow = -(-len(lot.P) // cols); cw, ch = (box[2] - box[0]) / cols, (box[3] - box[1]) / nrow; L = [[], [], [], []]; o = n = 0
    for k, p in enumerate(lot.P):
        m = len(p[0]); s = int(np.asarray(p[1])[0].max()) - 1; x0, y0 = box[0] + (k % cols) * cw, box[1] + (k // cols) * ch
        if s == 4:                                                                       # a comb of bristles: every second one stays, twice as wide and flat
            b = np.arange(0, m // 22, 2); I = (o + 22 * b[:, None] + A([0, 2, 16, 18])).ravel(); v = V[I].reshape(-1, 4, 3); c = v.reshape(-1, 2, 2, 3).mean(2, keepdims=True); v = (c + (v.reshape(-1, 2, 2, 3) - c) * 2.1).reshape(-1, 3); F = (np.arange(len(b))[:, None] * 4 + A([0, 1, 3, 2])).astype(int); uv = np.tile(A([(.15, .05), (.85, .05), (.15, .95), (.85, .95)]), (len(b), 1))
        else:
            closed = m % s != 0; r = (m - 2) // s if closed else m // s; ri = rd(r, {16: 3, 26: 3, 54: 6, 60: 7, 50: 4, 90: 13, 160: 15, 420: 52 if s == 40 else 27}[r]); ci = np.arange(s)[:: max(1, round(s / {10: 3, 14: 4, 16: 4, 30: 8, 40: 10}[s]))] if closed else rd(s, {91: 13, 17: 3, 25: 5, 15: 3}[s]); I = (o + ri[:, None] * s + ci[None]).ravel(); v = V[I]; a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); F = F[:, ::-1] if (vnorm(v, F) * N[I]).sum() < 0 else F; h = np.abs(np.linspace(-1, 1, b, endpoint=False)) if closed else ci / (s - 1); uv = np.stack(np.meshgrid(.04 + .92 * ri / (r - 1), .06 + .88 * h), -1).transpose(1, 0, 2).reshape(-1, 2)[:, ::-1]
        L[0].append(v); L[1].append(F + n); L[2].append(uv * (cw, ch) + (x0, y0)); L[3].append(I); n += len(v); o += m
    pc.low = tuple(np.concatenate(q) for q in L[:3]); PC.append(pc); MV.append(move(lot, np.concatenate(L[3]))); W_.append(np.zeros(n))
def fixed(v, f, c, ro, tris, low=None, bone=0):
    p = Piece(v, f, c, tris, .3); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.tile((0., .5), (len(v), 1)); p.low = low; PC.append(p); MV.append(None); W_.append(bone)
r_ = X.Lot(); X.rings(r_); simple(r_, (0, 0, 1, .34), 13); p_ = X.Lot(); X.paddles(p_); X.fan(p_); X.feelers(p_); print("pieces", len(p_.P)); simple(p_, (0, .34, 1, 1), 34)
v, f, c, ro = X.head(); fixed(v, f, c, ro, 2600); b_ = X.Lot(); X.bell(b_); arm, bl = b_.P; fixed(arm[0], arm[1], arm[2], arm[3], 760)
n, m = len(bl[0]) // 168, 168; G = bl[0].reshape(n, m, 3); RI = np.unique(np.r_[rd(300, 15), 186, 192, 200, 296, 299, 305, 311, 314, 340, 380, n - 1]); ci = np.arange(0, m, 6); Nb = vnorm(bl[0], bl[1]).reshape(n, m, 3)
for lo_, hi_ in ((0, 311), (311, n - 1)):                                               # the outside and the inside are painted separately: the wall is so thin that each would pick up the other's colour
    ri = RI[(RI >= lo_) & (RI <= hi_)]; g = G[ri][:, ci].reshape(-1, 3); q = np.arange(len(ri) * len(ci)).reshape(len(ri), -1); j = np.roll(q, -1, 1); F = np.stack([q[:-1], j[:-1], j[1:], q[1:]], -1).reshape(-1, 4); F = F[:, ::-1] if (vnorm(g, F) * Nb[ri][:, ci].reshape(-1, 3)).sum() < 0 else F
    a_, b_ = max(lo_ - 1, 0), min(hi_ + 2, n); keep = slice(a_ * m, b_ * m); q = np.arange((b_ - a_) * m).reshape(-1, m); j = np.roll(q, -1, 1); fd = np.stack([q[:-1], j[:-1], j[1:], q[1:]], -1).reshape(-1, 4); fd = fd[:, ::-1] if (vnorm(bl[0][keep], fd) * Nb.reshape(-1, 3)[keep]).sum() < 0 else fd; fixed(bl[0][keep], fd, bl[2][keep], bl[3][keep], 0, (g, F))
h0 = X.out_(A([[0, X.BL * .985, .0665]]))[0]; v, f, c, ro = X.thumb(); v = h0 + X.BS * (v[:, :1] * X.SIDE_ + v[:, 1:2] * X.AX_ + v[:, 2:] * X.TOP_); fixed(v, f, c, ro, 900, bone=1)
lo, tg = light("Cenote_bell_shrimp", PC, OUT, 4096, .0015, split=.60); v = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); n = sum(len(q[0]) for q in MV if q); lo.shape_key_add(name="Basis")
for k, nm in enumerate(("WaveA", "WaveB")): D = np.zeros((len(v), 3)); D[:n] = np.concatenate([q[k] for q in MV if q]); q = lo.shape_key_add(name=nm); q.slider_min = -1; q.data.foreach_set("co", (v + D).astype(np.float32).ravel()); q.value = 0
from scipy.spatial import cKDTree as KT; on = np.zeros(len(v)); on[n:] = KT(PC[-1].v).query(v[n:])[0] < np.minimum(KT(bl[0]).query(v[n:])[0], KT(arm[0]).query(v[n:])[0]) * .999                 # which points belong to the thumb
ar = skeleton("BellShrimpRig", [("body", (0, 0, 0), None), ("thumb", tuple(h0), "body")], lo, on.astype(float)); fbx(OUT + "/SK_Cenote_bell_shrimp.fbx", [ar, lo]); print("thumb points", int(on.sum()), "DONE")
