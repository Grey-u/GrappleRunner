"""
light_spider.py  -  the Reading spider, its burrow and its leaves for the headset.
Half a million hairs are far too many for VR. So every hair is painted into the picture where it lies, and about nine thousand small blades are kept so the edge still looks furry.
Each blade is told to face the same way as the skin under it, so light falls on the fur softly instead of flickering.
Run: python3 light_spider.py <Reading_spider.blend> <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/ReadingSpider")); import reading_spider as RS
src, out = sys.argv[1], sys.argv[2].rstrip("/"); OUT = out + "/Reading_spider"; rg = np.random.default_rng(5)
def hairs_of(o):
    """All hairs of one fur object: points (hair, step, xyz) and one colour each."""
    M = np.array(o.matrix_world); X = np.empty(len(o.data.points) * 3, np.float32); o.data.attributes["position"].data.foreach_get("vector", X); X = X.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]; c = np.empty(len(o.data.curves) * 4, np.float32); o.data.attributes["Col"].data.foreach_get("color", c); return X.reshape(len(o.data.curves), -1, 3), c.reshape(-1, 4)[:, :3]
def finer(p):
    """Cuts every triangle in four, so thin hairs fit in the paint."""
    f = p.f.astype(np.int64); n = len(p.v); E = np.sort(np.concatenate([f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]), 1); u, j = np.unique(E[:, 0] * n + E[:, 1], return_inverse=True); a, b = u // n, u % n; m = (j + n).reshape(3, -1); mid = lambda x: np.concatenate([x, (x[a] + x[b]) / 2]); p.v, p.c, p.rv, p.ex = mid(p.v), mid(p.c), mid(p.rv), mid(p.ex); p.f = np.concatenate([np.stack(q, 1) for q in ((f[:, 0], m[0], m[2]), (m[0], f[:, 1], m[1]), (m[2], m[1], f[:, 2]), (m[0], m[1], m[2]))]); return p
def painthair(p, furs, strength=.9, reach=.009, a_=.50, b_=.85):
    """Every point of the skin takes the colour of the hair that passes closest. Roots are dark, tips are light, so the strokes show."""
    X, C = zip(*furs); P = np.concatenate([x.reshape(-1, 3) for x in X]); s = np.concatenate([np.tile(np.linspace(0, 1, x.shape[1]), len(x)) for x in X]); c = np.concatenate([np.repeat(c, x.shape[1], 0) for x, c in zip(X, C)]); d, i = cKDTree(P).query(p.v, 3, workers=2); w = np.exp(-(d / .0022) ** 2) + 1e-6; w /= w.sum(1, keepdims=True); hc = (c[i] * (a_ + b_ * s[i])[..., None] * w[..., None]).sum(1); k = (ss(reach, reach * .3, d[:, 0]) * strength)[:, None]; p.c = np.clip(p.c * (1 - k) + hc * k, 0, 1); N = vnorm(p.v, p.f); p.v = p.v + N * (.0016 * ((s[i] * w).sum(1) - .4) * k[:, 0] * min(b_, 1.))[:, None]; p.rv = p.rv * (1 - k[:, 0]) + .62 * k[:, 0]; return p
def blades(X, C, k, skin_v, skin_n, width, gain=1.25, lo=.0):
    """k hairs become single thin triangles, a little longer and wider than the real ones."""
    L = np.linalg.norm(X[:, -1] - X[:, 0], axis=1); i = rg.choice(len(X), min(k, len(X)), replace=False, p=(L + lo) ** 2 / ((L + lo) ** 2).sum()); a, b = X[i, 0], X[i, -1]; b = a + (b - a) * gain; n = skin_n[cKDTree(skin_v).query(a)[1]]; w = np.cross(b - a, n); w = w / (np.linalg.norm(w, axis=1, keepdims=True) + 1e-9) * width * rg.uniform(.7, 1.3, (len(i), 1)); m = len(i); return np.stack([a - w, a + w, b], 1).reshape(-1, 3), np.arange(m * 3).reshape(m, 3), np.repeat(n, 3, 0), np.clip(np.stack([C[i] * .65, C[i] * .65, C[i] * 1.08], 1).reshape(-1, 3), 0, 1)
def bladeset(name, B):
    V_, F_, N_, C_, n = [], [], [], [], 0
    for v, f, nn, c in B: V_.append(v); F_.append(f + n); N_.append(nn); C_.append(c); n += len(v)
    o = add(name, np.concatenate(V_), np.concatenate(F_), mat(name, (.3, .2, .1), .6)); N_, C_ = np.concatenate(N_), np.concatenate(C_); li = np.zeros(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); a = o.data.color_attributes.new("Col", "BYTE_COLOR", "CORNER"); a.data.foreach_set("color", np.c_[C_[li], np.ones(len(li))].astype(np.float32).ravel()); o.data.uv_layers.new(name="UVMap"); o.data.normals_split_custom_set_from_vertices([tuple(q) for q in N_.tolist()]); print("  %s: %d blades" % (name, len(F_) and n // 3), flush=True); return o
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; ar = ob["SpiderRig"]; names = [b.name for b in ar.data.bones]; tr = []
for fr in range(1, 50): S.frame_set(fr); M = np.array(ar.matrix_world); tr.append({n: M @ np.array(ar.pose.bones[n].matrix) for n in names})
S.frame_set(1); ar.animation_data_clear(); ar.location = (0, 0, 0); ar.rotation_euler = (0, 0, 0); ar.data.pose_position = "REST"; bpy.context.view_layer.update()
B = dict(Back=(2600, .3), Belly=(1100, .6), Silker=(40, .6), Leg=(110, .6), Claw=(8, .25), Jaw=(480, .3), Feeler=(150, .4), Eye=(56, .06), CutLeaf=(420, .34)); mine = [o for o in ob if o.type == "MESH" and o.parent is ar and o.name.split(".")[0] in B]; furs = {}
for o in ob:
    if o.type == "CURVES" and o.parent is ar: furs.setdefault(o.parent_bone, []).append((o.name.split(".")[0], *hairs_of(o)))
P, bones, BL = [], [], []
for o in mine:
    k = o.name.split(".")[0]; p = piece(o, *B[k])
    if k == "Leg": L = np.ptp(p.v, 0).max(); p.tris = int(np.clip(70 + 420 * L, 80, 220))
    F = [(x, c) for n, x, c in furs.get(o.parent_bone, []) if (k in ("Leg", "Belly", "Silker") and n in ("FurLeg", "FurBelly", "FurSilker")) or (k == "Back" and n == "FurRim")]
    if k in ("Leg", "Belly", "Silker"): p = finer(p)
    if F: p = painthair(p, F, *((.40, .0045) if k == "Back" else ()))
    if k == "Eye": p = rows(p, 26, 26, [0, 3, 7, 12, 18, 25], range(0, 26, 3))
    P.append(p); bones.append(o.parent_bone)
for b, L in furs.items():
    q = [p for p, k in zip(P, bones) if k == b]; sv = np.concatenate([p.v for p in q]); sn = np.concatenate([vnorm(p.v, p.f) for p in q])
    for n, x, c in L:
        k = {"FurBelly": 3000, "FurLeg": int(len(x) * .027), "FurRim": 260, "FurSilker": 30, "HairBack": 40, "HairFeeler": 20}.get(n, 0)
        if k: BL.append((b, blades(x, c, k, sv, sn, {"FurBelly": .0016, "FurLeg": .0013, "HairFeeler": .0007}.get(n, .0012), 1.5 if n == "FurLeg" else 1.1)))
# the burrow, read before the file is emptied. Its silk is painted on, with some loose threads kept
dr = finer(piece(ob["BurrowDoor"], 1500, .9)); dk = piece(ob["BurrowDark"], 60, 1.); dk.c = np.tile((.0015, .001, .001), (len(dk.v), 1)); silk = [o for o in ob if o.type == "CURVES" and o.name.startswith("Silk")]; X, C = hairs_of(silk[0]); at = A([dk.v[:, 0].mean(), dk.v[:, 1].mean(), 0.]); dr = painthair(finer(dr), [(X, C)], .75, .004, 1., .0); dr.grain = (7., .35); N = vnorm(dr.v, dr.f); thr = blades(X, C, 700, dr.v, N, .0011, 1.25)
for p in (dr, dk): p.v = p.v - at
thr = (thr[0] - at, *thr[1:])
for o in list(ob):
    if o is not ar: bpy.data.objects.remove(o)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
for i, q in enumerate(P): q.bone = float(i)
lo, tag = light("Reading_spider", P, OUT, 4096, .0010, angle=75); fur = bladeset("SpiderFurBlades", [q for _, q in BL])
def hang(o, W):
    for i, b in enumerate(names):
        j = np.nonzero(W == i)[0]; vg = o.vertex_groups.new(name=b); vg.add(j.tolist(), 1., "REPLACE") if len(j) else None
    o.parent = ar; o.modifiers.new("Armature", "ARMATURE").object = ar
hang(lo, np.array([names.index(bones[int(t)]) for t in tag])); hang(fur, np.concatenate([np.full(len(q[0]), names.index(b)) for b, q in BL]))
ar.data.pose_position = "POSE"; [b.constraints.remove(c) for b in ar.pose.bones for c in list(b.constraints)]; ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new("Walk"); rest = {n: np.array(ar.data.bones[n].matrix_local) for n in names}; inv = np.linalg.inv
for f, M in enumerate(tr):
    for n in names: pa = ar.data.bones[n].parent; loc = inv(rest[pa.name]) @ rest[n] if pa else rest[n]; cur = inv(M[pa.name]) @ M[n] if pa else M[n]; b = ar.pose.bones[n]; b.rotation_mode = "QUATERNION"; b.location, b.rotation_quaternion, _ = Matrix((inv(loc) @ cur).tolist()).decompose(); [b.keyframe_insert(k, frame=f + 1) for k in ("location", "rotation_quaternion")]
S.frame_start, S.frame_end = 1, 49; S.render.fps = 24; S.frame_set(1); fbx(OUT + "/SK_Reading_spider.fbx", [ar, lo, fur], True)
# ------------------------------------------------ the burrow: zero point on the ground in the middle of the hole
clear(); lo, _ = light("Spider_burrow", [dr, dk], OUT, 2048, .002); th = bladeset("SilkThreads", [thr]); fbx(OUT + "/SM_Spider_burrow.fbx", [lo, th])
# ------------------------------------------------ four single leaves, so the game can lay any pattern. Zero point = the stalk end, pointing forwards
clear(); L = []
for i, (kind, seed, bites) in enumerate((("jade", 31, 1), ("pale", 44, 2), ("dry", 52, 1), ("dark", 63, 2))): v, f, *W_ = RS.bitten((0, 0, .012), (0, 1, .02), (0, 0, 1.), .28, .076, seed, bites, .28); u = np.unique(f); re_ = np.full(len(v), -1); re_[u] = np.arange(len(u)); c = RS.leafpaint(kind, *W_)[u]; p = Piece(v[u] + (i * 1., 0, 0), re_[f], c, 130, .48, float(i)); p.rv = np.full(len(u), .48); p.ex = np.zeros((len(u), 2)); L.append(p)
lo, tag = light("Laid_leaves", L, OUT, 1024, .004); me = lo.data; fv = np.array([q.vertices for q in me.polygons]); co = np.array([q.co for q in me.vertices]); uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2)
for i, nm in enumerate(("Jade", "Pale", "Dry", "Dark")): s = tag[fv[:, 0]] == i; u, j = np.unique(fv[s], return_inverse=True); o = add("Leaf" + nm, co[u] - (i * 1., 0, 0), j.reshape(-1, 3), me.materials[0]); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", uv[s].astype(np.float32).ravel()); fbx(OUT + "/SM_Laid_leaf_%s.fbx" % nm, [o])
print("DONE")
