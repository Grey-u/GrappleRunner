"""
light_mangrove.py  -  the Breath mangrove for the headset.
SK_Breath_mangrove: trunk, roots and pods in one piece, with shapes BreathA, BreathB (cos(t) and -sin(t)) and Burst (the seven pods near one spot go flat).
SM_Mangrove_crown: limbs and leaves. SM_Wrack_frond_0 to 2, SM_Pencil_root_0 to 3: single pieces to scatter; places.json says where this tree has them, and where its pods are, for the bite and the bubbles.
Run: python3 light_mangrove.py <folder for the results>
"""
from light_props import *; import json, breath_mangrove as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Breath_mangrove"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); wipe = lambda: [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def pc_(v, f, c, r, tris, glow=None, low=None): f = np.asarray(f); p = Piece(v, f, c, tris, .4); p.rv = np.broadcast_to(r, (len(v),)).astype(float); p.ex = np.c_[np.zeros(len(v)), np.zeros(len(v)) if glow is None else glow]; p.low = low; return p
# roots, trunk and pods: the blue of the Mask says where the pods are, so the material can let light into them
L, fk = X.roots(); P = X.pods(L, fk); v, f, N = X.body(L, P); v2, c, r, w, who = X.paint(v, N, L, P); a, b, bu, near = X.moves(v2, N, w, who, P); lo, _ = light("Breath_mangrove", [pc_(v2, f, c, r, 24000, w)], OUT, 4096, .0015, angle=70); q = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3); _, j = cKDTree(v2).query(q); lo.shape_key_add(name="Rest")
for nm, D in (("BreathA", a), ("BreathB", b), ("Burst", bu)): k = lo.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (q + D[j]).astype(np.float32).ravel()); k.value = 0
ar = skeleton("MangroveRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(q))); fbx(OUT + "/SK_Breath_mangrove.fbx", [ar, lo]); wipe()
# the crown: limbs, and every rosette with five simple leaves instead of eleven
S = bpy.context.scene; X.crown(S); bpy.context.view_layer.update(); g = np.random.default_rng(2); lb = bpy.data.objects["MangroveLimbs"]; li = of(lb, 5200, .85); li.rv = np.full(len(li.v), .85); li.ex = np.zeros((len(li.v), 2)); ros = [o for o in bpy.data.objects if o.name.startswith("LeafRosette")]; kinds = {}; V_, F_, U_, n = [], [], [], 0; src = []
for o in ros: kinds.setdefault(o.data.name, len(kinds))
for no, o in enumerate(ros):
    k = kinds[o.data.name]; m = len(o.data.vertices); q = np.empty(m * 3, np.float32); o.data.vertices.foreach_get("co", q); q = q.reshape(-1, 15, 9, 3)
    if len(src) <= k and k == len(src): cc = np.empty(m * 4, np.float32); o.data.attributes["Col"].data.foreach_get("color", cc); src.append((q.copy(), cc.reshape(-1, 4)[:, :3]))
    if no % 2 and len(src) == 4: continue                                                # every second rosette goes, and the others grow a little
    M = np.array(o.matrix_world); pick_ = [0, 2, 4, 6, 9]; t = q[pick_][:, [0, 7, 14]][:, :, [0, 8]]; c0 = t[:, :1].mean(2, keepdims=True); t = (c0 + (t - c0) * 1.55).reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; V_.append(t)
    for s in range(5): e = np.arange(6).reshape(3, 2) + n; F_.append(np.stack([e[:-1, :-1], e[:-1, 1:], e[1:, 1:], e[1:, :-1]], -1).reshape(-1, 4)); u = np.stack(np.meshgrid([.03, .5, .97], [.06, .94], indexing="ij"), -1).reshape(-1, 2); U_.append(np.c_[(k * 5 + s + u[:, 1]) / 20, u[:, 0]]); n += 6
# the leaves are painted flat from one good example each, straight into their own small picture
tex = 1024; img = np.zeros((tex // 4, tex, 3), np.float32); nr = np.zeros_like(img)
for k, (q, cc) in enumerate(src):
    for s, h in enumerate([0, 2, 4, 6, 9]): y, x = np.mgrid[0:tex // 4, 0:tex // 20]; u, w_ = y / (tex // 4 - 1) * 14, x / (tex // 20 - 1) * 8; C = cc.reshape(-1, 15, 9, 3)[h]; i0, j0 = np.minimum(u.astype(int), 13), np.minimum(w_.astype(int), 7); fu, fw = (u - i0)[..., None], (w_ - j0)[..., None]; img[:, (k * 5 + s) * (tex // 20):(k * 5 + s + 1) * (tex // 20)] = (C[i0, j0] * (1 - fu) + C[i0 + 1, j0] * fu) * (1 - fw) + (C[i0, j0 + 1] * (1 - fu) + C[i0 + 1, j0 + 1] * fu) * fw
img[:, (20 * (tex // 20)):] = img[:, 20 * (tex // 20) - 1:20 * (tex // 20)]; sr = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); cv2.imwrite(OUT + "/T_Mangrove_leaf_Color.png", np.round(np.clip(sr(img[::-1]), 0, 1)[..., ::-1] * 255).astype(np.uint8)); V_, F_, U_ = np.concatenate(V_), np.concatenate(F_), np.concatenate(U_); wipe()
lo, _ = light("Mangrove_limbs", [li], OUT, 1024, .004); lf = add("Leaves", V_, F_, mat("MangroveLeaves")); ix = np.zeros(len(lf.data.loops), np.int32); lf.data.loops.foreach_get("vertex_index", ix); lf.data.uv_layers.new(name="UVMap").data.foreach_set("uv", U_[ix].astype(np.float32).ravel()); print("  leaves", len(F_) * 2, "triangles"); fbx(OUT + "/SM_Mangrove_crown.fbx", [lo, lf]); wipe()
# three fronds: every strap keeps a few of its own points, every pod becomes a little eight-sided gem
keep = []; mg = X.merge; X.merge = lambda L: (keep.clear(), keep.extend(L), mg(L))[2]
for k in range(3):
    q, qf, qc, qr = X.frond(20 + k); G_, H_, n = [], [], 0
    for v, f, c, r_ in keep:
        if int(np.asarray(f)[0].max()) - 1 == 17: I = (A([0, 7, 14, 21])[:, None] * 17 + A([0, 8, 16])[None]).ravel().astype(int); t = v[I]; F = G2(4, 3); F = F[:, ::-1] if (vnorm(t, F) * vnorm(v, np.asarray(f))[I]).sum() < 0 else F
        else: c0 = v.mean(0); ax = np.linalg.svd(v - c0, full_matrices=False)[2]; t = np.concatenate([[v[np.argmax((v - c0) @ a_)], v[np.argmin((v - c0) @ a_)]] for a_ in ax]); F = A([(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]).astype(int); F = F[:, ::-1] if (vnorm(t, F) * (t - c0)).sum() < 0 else F; F = F[:, [0, 1, 2]]
        G_.append(t); H_.append((np.r_[F[:, :3], F[:, [0, 2, 3]]] if F.shape[1] == 4 else F) + n); n += len(t)
    lo, _ = light("Wrack_frond_%d" % k, [pc_(q, qf, qc, qr, 0, None, (np.concatenate(G_), np.concatenate(H_)))], OUT, 1024, .004); fbx(OUT + "/SM_Wrack_frond_%d.fbx" % k, [lo]); wipe()
X.merge = mg
# pencil roots
q, qf, qc, qr = X.pencils(); per = 44 * 14 + 2; pick_ = []; has = np.array([(q[i * per:(i + 1) * per - 2].reshape(44, 14, 3)[35] - q[i * per:(i + 1) * per - 2].reshape(44, 14, 3)[35].mean(0)) for i in range(190)]); fat = np.linalg.norm(has, axis=2).mean(1) > .022; pick_ = list(np.nonzero(fat)[0][:2]) + list(np.nonzero(~fat)[0][:2]); at = []
for i in range(190): s = q[i * per:(i + 1) * per]; at.append((s[:14].mean(0).round(3).tolist(), bool(fat[i]), round(float(np.ptp(s[:, 2])), 3)))
ps = []
for s, i in enumerate(pick_):
    v = q[i * per:(i + 1) * per]; v = v - v[:14].mean(0); G = v[:-2].reshape(44, 14, 3)[[0, 14, 26, 31, 35, 39, 43]][:, ::2].reshape(-1, 3); e = np.arange(49).reshape(7, 7); j_ = np.roll(e, -1, 1); F = np.stack([e[:-1], j_[:-1], j_[1:], e[1:]], -1).reshape(-1, 4); ff = qf[(qf >= i * per).all(1) & (qf < (i + 1) * per).all(1)] - i * per; Nn = vnorm(v, ff)[(np.array([0, 14, 26, 31, 35, 39, 43])[:, None] * 14 + np.arange(0, 14, 2)[None]).ravel()]; F = F[:, ::-1] if (vnorm(G, F) * Nn).sum() < 0 else F
    lo, _ = light("Pencil_root_%d" % s, [pc_(v, ff, qc[i * per:(i + 1) * per], qr[i * per:(i + 1) * per], 0, None, (G, F))], OUT, 256, .01); fbx(OUT + "/SM_Pencil_root_%d.fbx" % s, [lo]); wipe()
json.dump(dict(note="metres, water level z = 0", pods=[dict(at=np.round(p[0], 3).tolist(), out=np.round(p[2], 3).tolist(), size=round(float(p[3]), 2), burst=bool(i in near)) for i, p in enumerate(P)], pencil_roots=[dict(at=a_, pod=b_, height=h_) for a_, b_, h_ in at]), open(OUT + "/places.json", "w"), indent=0); print("pods", len(P), "DONE")
