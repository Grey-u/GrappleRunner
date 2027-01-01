"""
light_cacao.py  -  the Cacao of the deep for the headset.
SK_Cacao_ropes     the braided roots and the leaves, with two swaying shapes, SwayX and SwayY (-1 to 1). Zero point = the middle of the pool at water level
SM_Cacao_pod_*     Unripe, Half, Ripe, Open. Single pods whose zero point is where they hold the root, so a player can pick one
SM_Sinkhole_wall   the cave wall, in the same place as the ropes
places.json        where the 38 pods hang and how ripe each is, plus how far each moves when the ropes sway (so the game can move the pods along)
Run: python3 light_cacao.py <Cacao_of_the_deep.blend> <folder for the results>
"""
from light_props import *; import json, cacao_deep as Z
src, out = sys.argv[1], sys.argv[2].rstrip("/"); OUT = out + "/Cacao_of_the_deep"; os.makedirs(OUT, exist_ok=True)
def grid_low(v, n, m, ri, ci, closed):
    """Keep only some rows and sides of a part that is laid out as a grid."""
    I = (np.array(ri)[:, None] * m + np.array(ci)[None]).ravel(); a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); return I, F
def right_way(v, F, I, N): return F[:, ::-1] if (vnorm(v[I], F) * N[I]).sum() < 0 else F
def split_out(lo, tag, names, shift, folder, prefix):
    """Cuts one baked object into its separate models, each put back at its own zero point."""
    me = lo.data; fv = np.array([q.vertices for q in me.polygons]); co = np.array([q.co for q in me.vertices]); uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2)
    for i, nm in enumerate(names): s = tag[fv[:, 0]] == i; u, j = np.unique(fv[s], return_inverse=True); o = add(prefix + nm, co[u] - (i * shift, 0, 0), j.reshape(-1, 3), me.materials[0]); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", uv[s].astype(np.float32).ravel()); fbx(folder + "/SM_%s%s.fbx" % (prefix, nm), [o]); print("  ", prefix + nm, int(s.sum()), "triangles", flush=True)
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; S.frame_set(1); ob = bpy.data.objects
for nm in ("Ropes", "Pods", "CacaoLeaves"): kb = ob[nm].data.shape_keys.key_blocks; ob[nm].data.shape_keys.animation_data_clear(); [setattr(k, "value", 0) for k in kb]
rp = piece(ob["Ropes"], 0, .8); lv = piece(ob["CacaoLeaves"], 0, .26); wl = piece(ob["SinkholeWall"], 15000, .8); tt = piece(ob["StoneTeeth"], 2600, .6)
# ------------------------------------------------ ropes
rs, mid = Z.ropes(); N = vnorm(rp.v, rp.f); V_, F_, o, n = [], [], 0, 0
for X, r in rs:
    sd = 20 if r.max() > .035 else 8; rows_ = len(X); ri = np.unique(np.linspace(0, rows_ - 1, 40 if sd == 20 else 9).astype(int)); ci = [0, 3, 7, 10, 13, 17] if sd == 20 else [0, 3, 5]; I, F = grid_low(rp.v, rows_, sd, ri, ci, True); I = I + o; F = right_way(rp.v, F, I, N); V_.append(rp.v[I]); F_.append(F + n); n += len(I); o += rows_ * sd + 2
assert o == len(rp.v); rp.low = (np.concatenate(V_), np.concatenate(F_)); rp.grain = (16., .3)
# ------------------------------------------------ leaves: eight are painted, and all the others borrow one of those eight
L_ = 1242 + 98; nl = len(lv.v) // L_; B_ = lv.v[:, None].reshape(nl, L_, 3)[:, 98:]; C_ = lv.c.reshape(nl, L_, 3)[:, 98:]; red = C_.mean(1); bronze = red[:, 0] > red[:, 1]; rg = np.random.default_rng(2); pick = np.r_[rg.choice(np.nonzero(~bronze)[0], 6, replace=False), rg.choice(np.nonzero(bronze)[0], 2, replace=False)]; lf = lv.f[lv.f.min(1) >= 98]; lf = lf[lf.max(1) < L_] - 98; ri, ci = [0, 4, 12, 24, 36, 47, 53], [0, 11, 22]; I, F = grid_low(None, 54, 23, ri, ci, False); uu = np.stack(np.meshgrid(A(ri) / 53, A(ci) / 22, indexing="ij"), -1).reshape(-1, 2); P = []; cell = lambda k: np.c_[(k + .03 + .94 * uu[:, 1]) / 8, .01 + .98 * uu[:, 0]]
for k, i in enumerate(pick): v = B_[i] + (k * 2., 0, 0); nn = vnorm(v, lf); q = Piece(v, lf, C_[i], 0, .26, low=(v[I], right_way(v, F, I, nn), cell(k))); q.rv = np.full(1242, .26); q.ex = np.zeros((1242, 2)); P.append(q)
Vl, Fl, Ul, n = [], [], [], 0
for i in range(nl):
    k = int(rg.integers(6, 8) if bronze[i] else rg.integers(0, 6)); v = B_[i]; Vl.append(v[I]); Fl.append(right_way(v, F, I, vnorm(v, lf)) + n); Ul.append(cell(k)); n += len(I); st = lv.v[i * L_:i * L_ + 96].reshape(12, 8, 3); a = st[[0, 5, 11]][:, [0, 3, 5]].reshape(-1, 3); Vl.append(a); q = np.arange(9).reshape(3, 3); Fl.append(np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) + n); Ul.append(np.tile(((k + .5) / 8, .03), (9, 1))); n += 9
Vl, Fl, Ul = map(np.concatenate, (Vl, Fl, Ul)); clear(); light("Cacao_leaves", P, OUT, 2048, .001, split=1.); clear()
lo, _ = light("Cacao_ropes", [rp], OUT, 4096, .0006); leaves_ = add("Leaves", Vl, Fl, mat("CacaoLeaves")); li = np.zeros(len(leaves_.data.loops), np.int32); leaves_.data.loops.foreach_get("vertex_index", li); leaves_.data.uv_layers.new(name="UVMap").data.foreach_set("uv", Ul[li].astype(np.float32).ravel()); print("  leaves", nl, "with", len(Fl) * 2, "triangles", flush=True)
for o in (lo, leaves_):
    v = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); o.shape_key_add(name="Basis")
    for nm, d, _ in Z.SWAY: k = o.shape_key_add(name=nm); k.slider_min = -1; k.data.foreach_set("co", (v + Z.sway(v, d)).astype(np.float32).ravel()); k.value = 0
ar = skeleton("CacaoRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(lo.data.vertices))); leaves_.vertex_groups.new(name="root").add(range(len(leaves_.data.vertices)), 1., "REPLACE"); leaves_.parent = ar; leaves_.modifiers.new("Armature", "ARMATURE").object = ar; fbx(OUT + "/SK_Cacao_ropes.fbx", [ar, lo, leaves_])
# ------------------------------------------------ pods
clear(); P = []; names = ("Unripe", "Half", "Ripe", "Open")
for i, (ripe, cut, seed) in enumerate(((0., None, 51), (.55, None, 53), (1., None, 57), (1., True, 51))):
    parts_ = Z.pod(A([i * 2., 0, 0]), .55, ripe, seed, (0, 0), cut, -np.pi / 2 if cut else 0., *((320, 360) if cut else ()))
    for j, (v, f, c, r) in enumerate(parts_):
        f = np.asarray(f); u = np.unique(f); nn = vnorm(v, f); sh = {(130 * 150): (130, 150, np.r_[0, 4, 12, 24, 38, 54, 70, 86, 100, 112, 121, 129], range(0, 150, 8), True), 542: (30, 18, [0, 8, 18, 25, 29], range(0, 18, 3), True), 660: (22, 30, [0, 5, 11, 16, 21], range(0, 30, 5), True)}.get(len(v))
        if sh: I, F = grid_low(v, *sh); q = Piece(v, f, c, 0, .3, float(i), low=(v[I], right_way(v, F, I, nn)))
        else: re_ = np.full(len(v), -1); re_[u] = np.arange(len(u)); q = Piece(v[u], re_[f], np.broadcast_to(c, (len(v), 3))[u], 700, .3, float(i)); r = np.asarray(r)[u]
        q.rv = np.asarray(r, float); q.ex = np.zeros((len(q.v), 2)); P.append(q)
lo, tag = light("Cacao_pod", P, OUT, 2048, .002); split_out(lo, tag, names, 2., OUT, "Cacao_pod_")
clear(); wl.grain = (5., .45); lo, _ = light("Sinkhole_wall", [wl, tt], OUT, 4096, .0012); fbx(OUT + "/SM_Sinkhole_wall.fbx", [lo]); print("LIGHT DONE", flush=True)
# ------------------------------------------------ where the pods hang: the same dice as in the big model
g = np.random.default_rng(11); used, rows__ = [], []
for t in range(6000):
    if len(used) >= 38: break
    C, R = mid[g.integers(0, 5)]; i = int(g.uniform(.34, .90) * 900); q = C[i]; a = g.uniform(-2.9, -.25); d = A([np.cos(a), np.sin(a), 0]); L = g.uniform(.40, .68); p = q + d * R * 1.45; cut = len(used) == 0
    if cut: i = int(np.argmin(np.abs(C[:, 2] - 2.35))); p = C[i] + A([0, -1, 0]) * (R * 1.5 + .17); L = .62
    if p[2] < 1.0 or any(np.linalg.norm((p - u) * (1, 1, .58)) < .46 for u in used): continue
    used.append(p); ripe = float(np.clip(1.25 - p[2] / 5.2 + g.normal(0, .16), 0, 1)); g.normal(0, .07); g.normal(0, .07); kind = "Open" if cut else "Unripe" if ripe < .25 else "Half" if ripe < .80 else "Ripe"; mv = [Z.sway(p[None], d_)[0] for _, d_, _ in Z.SWAY]; rows__.append(dict(kind=kind, x_m=round(float(p[0]), 3), y_m=round(float(p[1]), 3), z_m=round(float(p[2]), 3), turn_deg=0 if cut else round(float(rg.uniform(0, 360)), 1), size=round(L * (1.15 if cut else 1) / .55, 3), moves_with_SwayX_m=[round(float(x), 4) for x in mv[0]], moves_with_SwayY_m=[round(float(x), 4) for x in mv[1]]))
json.dump(rows__, open(OUT + "/places.json", "w"), indent=0); from collections import Counter; print("  pods", Counter(q["kind"] for q in rows__), "\nDONE")
