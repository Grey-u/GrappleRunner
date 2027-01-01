"""
light_teacliff.py  -  the Teacliff camellia for the headset.
SK_Teacliff_root: root, hand and trunk, with shapes Finger1 to Finger5 (one at a time, so four always hold) and Sway. The gold lichen is a part of its own, so it can glow.
SM_Teacliff_bush: limbs, leaves and flowers. Its zero point is where the bush turns, so the sway is a small rotation (1.5 degrees when Sway = 1).
SM_Tea_flush: one pickable shoot. SM_Teacliff_rock: the piece of cliff under the root, with edges that run back into the wall it is set in. places.json: where the pickable shoots are.
Run: python3 light_teacliff.py <folder for the results>
"""
from light_props import *; import json, teacliff as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Teacliff_camellia"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; X.teacliff(S, True); S.frame_set(1); bpy.context.view_layer.update(); PIV = A([0, -.10, -.02]); g = np.random.default_rng(2)
def co(o): q = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", q); return q.reshape(-1, 3).astype(float)
def cols(o): q = np.empty(len(o.data.vertices) * 4, np.float32); o.data.attributes["Col"].data.foreach_get("color", q); return q.reshape(-1, 4)[:, :3].astype(float)
def faces(o): q = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", q); return q
obs = {k: [o for o in bpy.data.objects if o.name.split(".")[0].rstrip("0123456789") == k] for k in ("TeaSpray", "TeaFlush", "TeaFlower", "TeaBud")}
# 1. what has to be read from the big scene, before it goes
LEAF = [(q[0], q[2]) for q in [X.tealeaf(.13, .027, s) for s in range(8)]]; YOUNG = [(q[0], q[2]) for q in [X.tealeaf(.088, .0176, 7 + s, .55 + .2 * s, 24, 9) for s in range(2)]]
mats_ = lambda L: [(o.data.name, np.array(o.matrix_world), o.color[0], bool(o.animation_data)) for o in L]; SPR, FLU, FLO, BUD = (mats_(obs[k]) for k in ("TeaSpray", "TeaFlush", "TeaFlower", "TeaBud")); DAT = {o.data.name: (co(o), cols(o)) for k in obs for o in obs[k][:60]}
lb = bpy.data.objects["TeacliffLimbs"]; li = of(lb, 5200, .72); li.v = li.v - PIV; li.rv = np.full(len(li.v), .72); fg = bpy.data.objects["TeacliffFigs"]; fv = co(fg).reshape(-1, 256, 3); fc = cols(fg).reshape(-1, 256, 3); LI = lichen(900, (0, 0, 0), .0075)
root, hair = bpy.data.objects["TeacliffRoot"], bpy.data.objects["TeacliffRootHairs"]; kb = lambda o: {k.name: np.array([0.] * 0) for k in o.data.shape_keys.key_blocks}
def shapes(o): r = {}; [(lambda q: (k.data.foreach_get("co", q), r.__setitem__(k.name, q.reshape(-1, 3).astype(float))))(np.empty(len(o.data.vertices) * 3, np.float32)) for k in o.data.shape_keys.key_blocks]; return r
SR, SH = shapes(root), shapes(hair); rp = of(root, 15000, .72); rp.v = SR["Rest"]; rp.rv = np.full(len(rp.v), .72); hv, hc = SH["Rest"], cols(hair); cl = bpy.data.objects["CliffNear"]; cp = of(cl, 9000, .88); hf = np.asarray([p.vertices[:] for p in hair.data.polygons if len(set(p.vertices)) == 4]); clear()
# 2. the root. Every second root hair stays, as a three-sided thread
per = 98; n_ = len(hv) // per; V_, F_, n = [], [], 0
for i in range(0, n_, 2):
    G = hv[i * per:i * per + 96].reshape(16, 6, 3)[[0, 4, 8, 12, 15]]; m_ = G.mean(1, keepdims=True); G = (m_ + (G - m_) * 1.5)[:, ::2].reshape(-1, 3); e = np.arange(15).reshape(5, 3); j_ = np.roll(e, -1, 1); F = np.stack([e[:-1], j_[:-1], j_[1:], e[1:]], -1).reshape(-1, 4); O = G - np.repeat(m_[:, 0], 3, 0); F = F[:, ::-1] if (vnorm(G, F) * O).sum() < 0 else F; V_.append(G); F_.append(F + n); n += 15
hp = Piece(hv, hf, hc, 0, .8, low=(np.concatenate(V_), np.concatenate(F_))); hp.rv = np.full(len(hv), .8); lo, _ = light("Teacliff_root", [rp, hp], OUT, 4096, .0012, angle=70); q = co(lo); nr = 0
ALL = np.r_[SR["Rest"], SH["Rest"]]; isr = np.r_[np.zeros(len(SR["Rest"])), np.ones(len(SH["Rest"]))]; me = lo.data; k0 = len(q) - n; _, jr = cKDTree(SR["Rest"]).query(q[:k0]); _, jh = cKDTree(SH["Rest"]).query(q[k0:]); lo.shape_key_add(name="Rest")
for nm in ["Finger%d" % i for i in range(1, 6)] + ["Sway"]:
    D = np.r_[(SR[nm] - SR["Rest"])[jr], (SH[nm] - SH["Rest"])[jh] if nm in SH else np.zeros((n, 3))]; k = lo.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (q + D).astype(np.float32).ravel()); k.value = 0
lv, lf = LI; gold = add("Lichen", lv, lf, mat("LichenGlow", (.62, .40, .10), .6)); gold.data.uv_layers.new(name="UVMap"); print("  lichen", len(lf), "triangles"); ar = skeleton("TeacliffRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(q))); gold.vertex_groups.new(name="root").add(list(range(len(lv))), 1., "REPLACE"); gold.parent = ar; gold.modifiers.new("Armature", "ARMATURE").object = ar; fbx(OUT + "/SK_Teacliff_root.fbx", [ar, lo, gold]); clear()
# 3. the rock under it
v = cp.v.copy(); ed = np.minimum(np.minimum(v[:, 0] + 3.0, 1.5 - v[:, 0]), np.minimum(v[:, 2] + 1.3, 2.7 - v[:, 2])); cp.v = v + A([0, 1., 0]) * (.55 * ss(.45, 0, ed) ** 1.5)[:, None]; cp.rv = np.full(len(v), .88); lo, _ = light("Teacliff_rock", [cp], OUT, 2048, .002, angle=80); fbx(OUT + "/SM_Teacliff_rock.fbx", [lo]); clear()
# 4. one picture for everything leafy: 8 leaves, 2 young leaves, the silver bud, the fig, the flower bud. 16 upright strips
W, H = 2048, 512; T = W // 16; img = np.zeros((H, W, 3), np.float32)
def fill(s, C): n, m, _ = C.shape; y, x = np.mgrid[0:H, 0:T]; u, w = y / (H - 1) * (n - 1), x / (T - 1) * (m - 1); i, j = np.minimum(u.astype(int), n - 2), np.minimum(w.astype(int), m - 2); a, b = (u - i)[..., None], (w - j)[..., None]; img[:, s * T:(s + 1) * T] = (C[i, j] * (1 - a) + C[i + 1, j] * a) * (1 - b) + (C[i, j + 1] * (1 - a) + C[i + 1, j + 1] * a) * b
[fill(s, c.reshape(34, 11, 3)) for s, (_, c) in enumerate(LEAF)]; [fill(8 + s, c.reshape(24, 9, 3)) for s, (_, c) in enumerate(YOUNG)]; z = np.linspace(0, 1, 40)[:, None] * np.ones((1, 9)); w9 = np.linspace(-1, 1, 9)[None]
fill(10, mixc((.50, .60, .36), (.80, .84, .70), .5 + .5 * np.sin(z * 20 + w9 * 3))); fill(11, mixc((.30, .33, .12), (.33, .13, .10), ss(.2, .8, z + .2 * w9)) * 1.); fill(12, mixc((.20, .28, .08), (.72, .74, .58), ss(.35, .75, z))); fill(13, np.tile(A((.17, .22, .06)), (4, 4, 1)))
sr = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); cv2.imwrite(OUT + "/T_Tea_leaves_Color.png", np.round(np.clip(sr(img[::-1]), 0, 1)[..., ::-1] * 255).astype(np.uint8))
class Leafy:
    def __init__(o): o.V, o.F, o.U, o.n = [], [], [], 0
    def put(o, v, f, u, s): o.V.append(v); o.F.append(np.asarray(f) + o.n); o.U.append(np.c_[(s + .03 + .94 * np.asarray(u)[:, 1]) / 16, np.asarray(u)[:, 0]]); o.n += len(v)
    def make(o, nm): v, f, u = np.concatenate(o.V), np.concatenate(o.F), np.concatenate(o.U); q = add(nm, v, f, bpy.data.materials.get("TeaLeaves") or mat("TeaLeaves")); ix = faces(q); q.data.uv_layers.new(name="UVMap").data.foreach_set("uv", u[ix].astype(np.float32).ravel()); print("  ", nm, len(f), "triangles"); return q
def quads(n, m): e = np.arange(n * m).reshape(n, m); q = np.stack([e[:-1, :-1], e[1:, :-1], e[1:, 1:], e[:-1, 1:]], -1).reshape(-1, 4); return np.r_[q[:, :3], q[:, [0, 2, 3]]]
GEM = A([(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)]); gem = lambda a, b, d1, d2, k=.5: np.stack([a, *(a * (1 - k) + b * k + q for q in (d1, d2, -d1, -d2)), b]); gu = A([(0, .5), (.5, 0), (.5, .35), (.5, .7), (.5, 1), (1, .5)])
LF = Leafy(); w = lambda M, v: v @ M[:3, :3].T + M[:3, 3]
for nm, M, _, _ in [SPR[i] for i in np.sort(g.choice(len(SPR), 760, replace=False))]:
    q = DAT[nm][0]; nl = (len(q) - 212) // 394
    for j in g.choice(nl, 6, replace=False): t = q[212 + j * 394 + 20:212 + (j + 1) * 394].reshape(34, 11, 3)[[0, 15, 33]][:, [0, 10]]; c0 = t[:1].mean(1, keepdims=True); t = (c0 + (t - c0) * 1.55); LF.put(w(M, t.reshape(-1, 3)) - PIV, quads(3, 2), np.stack(np.meshgrid([.01, .45, .99], [0, 1], indexing="ij"), -1).reshape(-1, 2), int(g.integers(8)))
def shoot_(LF, q, M, at, full=True):
    ci = [0, 4, 8] if full else [0, 8]
    for j in range(2): t = q[162 + j * 216:162 + (j + 1) * 216].reshape(24, 9, 3)[[0, 11, 23]][:, ci]; LF.put(w(M, t.reshape(-1, 3)) - at, quads(3, len(ci)), np.stack(np.meshgrid([.01, .48, .99], A(ci) / 8, indexing="ij"), -1).reshape(-1, 2), 8 + j)
    if not full: return
    b = q[594:594 + 240].reshape(24, 10, 3); LF.put(w(M, gem(b[0].mean(0), b[23].mean(0), b[11, 0] - b[11].mean(0), b[11, 3] - b[11].mean(0))) - at, GEM, gu, 10); s = q[:160].reshape(20, 8, 3)[[0, 19]][:, [0, 3, 6]].reshape(-1, 3); LF.put(w(M, s) - at, [(0, 1, 3), (1, 4, 3), (1, 2, 4), (2, 5, 4), (2, 0, 5), (0, 3, 5)], A([(.1, .5)] * 6), 13)
pk = [q for q in FLU if q[3]]; [shoot_(LF, DAT[nm][0], M, PIV, False) for nm, M, _, an in FLU if not an]
for i in range(0, len(fv)): a = fv[i]; c0 = a.mean(0); ax = np.linalg.svd(a - c0, full_matrices=False)[2] * np.linalg.norm(a - c0, axis=1).max() * .95; LF.put(gem(c0 - ax[0], c0 + ax[0], ax[1], ax[2]) - PIV + (0 if np.ptp(fv) else 0), GEM, gu, 11) if i % 4 == 0 else None
for nm, M, _, _ in BUD: q = DAT[nm][0][:360].reshape(18, 20, 3); LF.put(w(M, gem(q[0].mean(0), q[17].mean(0), q[9, 0] - q[9].mean(0), q[9, 5] - q[9].mean(0))) - PIV, GEM, gu, 12)
# 5. flowers: two kinds, seven petals of eight triangles and a round brush, painted from the fine flower
FM = []
for k in range(2):
    clear(); v, f, c = X.flower(k + 1, (1., .9)[k]); Lw = []; n = 0
    for j in range(7): G = v[j * 546:(j + 1) * 546].reshape(26, 21, 3)[[0, 14, 25]][:, [0, 10, 20]].reshape(-1, 3); Lw.append((G, quads(3, 3) + n)); n += 9
    a = np.arange(6) * np.pi / 3; D = np.r_[[(0, 0, .034)], np.c_[.0165 * np.cos(a), .0165 * np.sin(a), 0 * a + .029], np.c_[.021 * np.cos(a + .5), .021 * np.sin(a + .5), 0 * a + .012]]; i = np.arange(6); j = (i + 1) % 6; Fd = np.r_[np.c_[0 * i, 1 + i, 1 + j], np.c_[1 + i, 7 + i, 1 + j], np.c_[1 + j, 7 + i, 7 + j]]; np_ = 7 * 546; pf = f[(f < np_).all(1)]; rest = f[(f >= np_).all(1)]; br = Piece(v, rest, c, 0, .6, low=(D, Fd)); pp = Piece(v, pf, c, 0, .45, low=(np.concatenate([q[0] for q in Lw]), np.concatenate([q[1] for q in Lw])))
    lo, _ = light("Tea_flower_%d" % k, [pp, br], OUT, 512, .01); me = lo.data; u = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", u); FM.append((co(lo), faces(lo).reshape(-1, 3), u.reshape(-1, 3, 2).copy()))
clear(); lo, _ = light("Teacliff_limbs", [li], OUT, 1024, .004); parts_ = [lo, LF.make("TeaLeaves")]
for k in range(2):
    V_, F_, U_, n = [], [], [], 0; v, f, u = FM[k]
    for i, (nm, M, _, _) in enumerate(FLO):
        if i % 2 == k: V_.append(w(M, v) - PIV); F_.append(f + n); U_.append(u); n += len(v)
    o = add("TeaFlowers%d" % k, np.concatenate(V_), np.concatenate(F_), mat("TeaFlower%d" % k)); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.concatenate(U_).astype(np.float32).ravel()); print("  flowers", len(V_), "triangles", sum(map(len, F_))); parts_.append(o)
fbx(OUT + "/SM_Teacliff_bush.fbx", parts_); clear(); F1 = Leafy(); shoot_(F1, DAT[pk[0][0]][0], np.eye(4), A([0, 0, 0])); fbx(OUT + "/SM_Tea_flush.fbx", [F1.make("TeaFlush")])
pl = []
for nm, M, _, _ in pk: s_ = np.linalg.norm(M[:3, 0]); pl.append(dict(at=np.round(M[:3, 3], 3).tolist(), up=np.round(M[:3, 2] / s_, 3).tolist(), size=round(float(s_), 2)))
json.dump(dict(note="metres, the root's shoulder at 0, the cliff faces -y. bush_pivot is where SM_Teacliff_bush goes", bush_pivot=PIV.tolist(), hook=[-.55, -.25, .18], flush=pl), open(OUT + "/places.json", "w"), indent=0); print("pickable", len(pl), "DONE")
