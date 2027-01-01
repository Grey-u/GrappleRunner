"""
light_drumbeetle.py  -  the Drumbeetle for the headset: one skin, 19 bones, the walk, and the drum skin's "Boom" shape.
The legs were moved by helpers (they find the ground themselves). Unreal can't read those, so the walk is written down here bone by bone, frame by frame.
Run: python3 light_drumbeetle.py <Drumbeetle.blend> <folder for the results>
"""
from light_props import *
B = dict(WingCase=(2400, .4), Sinew=(4200, .5), Shield=(2600, .4), Keystone=(220, .4), Hide=(15000, .78), Head=(1500, .4), Horn=(700, .35), Eye=(180, .06), Tusk=(260, .35), Feeler=(240, .35), ThighPlate=(330, .35), ShinPlate=(430, .35), Nails=(280, .4))
src, out = sys.argv[1], sys.argv[2].rstrip("/"); bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; ar = ob["DrumbeetleRig"]; up = bpy.context.view_layer.update; names = [b.name for b in ar.data.bones]
# 1. write the walk down
tr = []
for fr in range(1, 50): S.frame_set(fr); tr.append([np.array(ar.matrix_world @ ar.pose.bones[n].matrix) for n in names])
boom = [(S.frame_set(fr), ob["DrumSkin"].data.shape_keys.key_blocks["Boom"].value)[1] for fr in range(1, 50)]
# 2. stand still, in the pose it was built in
ar.animation_data_clear(); ar.location = (0, 0, 0); ar.rotation_euler = (0, 0, 0); ar.data.pose_position = "REST"; up(); P, bones = [], []
for k, (t, r) in B.items():
    for o in objs(k): p = piece(o, t, r); p.grain = (6., .22) if k == "Hide" else None; P.append(p); bones.append(o.parent_bone if k != "Hide" else None)
d = objs("DrumSkin")[0]; ri, ci = np.linspace(0, 759, 30).astype(int), np.linspace(0, 149, 15).astype(int); p = piece(d, 0, .42); G = p.v.reshape(760, 150, 3); p.low = (G[ri][:, ci].reshape(-1, 3), G2(30, 15)); q = vnorm(*p.low)
if q[:, 2].mean() < 0: p.low = (p.low[0], p.low[1][:, ::-1])
kb = d.data.shape_keys.key_blocks; K = np.empty(len(p.v) * 3, np.float32); kb["Boom"].data.foreach_get("co", K); R0 = np.empty(len(p.v) * 3, np.float32); kb["Rest"].data.foreach_get("co", R0); move = (K - R0).reshape(760, 150, 3)[ri][:, ci].reshape(-1, 3); P.append(p); bones.append("body"); drum_at = p.low[0]
hd = ob["Hide"]; Hv = P[[i for i, b in enumerate(bones) if b is None][0]].v; HW = np.zeros((len(Hv), len(names)), np.float32); gi = {g.index: names.index(g.name) for g in hd.vertex_groups}
for i, v in enumerate(hd.data.vertices):
    for g in v.groups: HW[i, gi[g.group]] = g.weight
# 3. bristles: a few hundred stiff blades instead of thousands of hairs
g = np.random.default_rng(3); V_, F_, W_, n = [], [], [], 0
for o in [o for o in ob if o.type == "CURVES" and o.name.startswith("Bristle")]:
    X = np.empty(len(o.data.points) * 3, np.float32); o.data.attributes["position"].data.foreach_get("vector", X); X = X.reshape(len(o.data.curves), -1, 3); M = np.array(o.matrix_world); X = X @ M[:3, :3].T + M[:3, 3]; k = 700 if "Shield" in o.name else 190
    for h in X[g.choice(len(X), k, replace=False)]: a, m, b = h[0], h[len(h) // 2], h[-1]; w = unit(np.cross(b - a, g.normal(size=3))) * .0085; V_ += [a - w, a + w, m + w * .8, m - w * .8, b]; F_ += [(n, n + 1, n + 2), (n, n + 2, n + 3), (n + 3, n + 2, n + 4)]; n += 5; W_ += [names.index(o.parent_bone)] * 5
for o in list(ob):
    if o is not ar: bpy.data.objects.remove(o)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
# 4. bake, then hang everything on the bones
lo, tag = (lambda ps: ([setattr(q, "bone", float(i)) for i, q in enumerate(ps)], light("Drumbeetle", ps, out + "/Drumbeetle", 4096, .0010, angle=75))[1])(P); lv = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", lv); lv = lv.reshape(-1, 3); W = np.zeros((len(lv), len(names)), np.float32); tag = tag.astype(int)
for i, b in enumerate(bones):
    s = np.nonzero(tag == i)[0]
    if b: W[s, names.index(b)] = 1
    else: _, j = cKDTree(Hv).query(lv[s], 4); w = HW[j].mean(1); top = np.sort(w, 1)[:, -4:-3]; w = np.where(w >= np.maximum(top, .01), w, 0); W[s] = w / w.sum(1, keepdims=True)      # Unreal likes four bones a point at most
def hang(o, W):
    for i, b in enumerate(names):
        vg = o.vertex_groups.new(name=b); w = W[:, i]
        for j in np.nonzero(w > 0)[0]: vg.add([int(j)], float(w[j]), "REPLACE")
    o.parent = ar; o.modifiers.new("Armature", "ARMATURE").object = ar
hang(lo, W); lo.shape_key_add(name="Basis"); k = lo.shape_key_add(name="Boom"); dd, j = cKDTree(drum_at).query(lv); on = dd < 1e-4; X = lv.copy(); X[on] += move[j[on]]; k.data.foreach_set("co", X.ravel()); k.value = 0; print("  drum points", int(on.sum()))
br = add("Bristles", np.array(V_), np.array(F_), mat("Bristle", (.46, .26, .075), .5)); br.data.uv_layers.new(name="UVMap"); hang(br, np.eye(len(names), dtype=np.float32)[W_]); print("  bristles", len(F_), "triangles")
# 5. put the walk back, bone by bone
ar.data.pose_position = "POSE"; [b.constraints.remove(c) for b in ar.pose.bones for c in list(b.constraints)]; ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new("Walk"); rest = {n: np.array(ar.data.bones[n].matrix_local) for n in names}; inv = np.linalg.inv
for f, Ms in enumerate(tr):
    M = dict(zip(names, Ms))
    for n in names:
        pa = ar.data.bones[n].parent; loc = inv(rest[pa.name]) @ rest[n] if pa else rest[n]; cur = inv(M[pa.name]) @ M[n] if pa else M[n]; b = ar.pose.bones[n]; b.rotation_mode = "QUATERNION"; l, q_, s_ = Matrix((inv(loc) @ cur).tolist()).decompose(); b.location, b.rotation_quaternion = l, q_; b.keyframe_insert("location", frame=f + 1); b.keyframe_insert("rotation_quaternion", frame=f + 1)
S.frame_start, S.frame_end = 1, 49; S.render.fps = 24; S.frame_set(1); np.savetxt(out + "/Drumbeetle/boom.txt", boom, "%.4f"); fbx(out + "/Drumbeetle/SK_Drumbeetle.fbx", [ar, lo, br], True); print("DONE")
