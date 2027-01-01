"""
light_knifeback.py  -  the Knife-back armadillo for the headset: plates on bones, and three separate moves: Walk (loop), Curl, Roll (loop).
Roll turns on the spot. The game moves the animal forward itself, one ball's edge (2.37 m) for each turn.
Run: python3 light_knifeback.py <Knifeback_armadillo.blend> <folder for the results>
"""
from light_props import *
src, out = sys.argv[1], sys.argv[2].rstrip("/"); bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; ar = ob["KnifebackRig"]; up = bpy.context.view_layer.update; names = [b.name for b in ar.data.bones]
# 1. write the moves down. A plate's own size changes are kept too, because legs, head and belly shrink a little inside the ball
tr = {}
for fr in range(1, 129): S.frame_set(fr); tr[fr] = {n: np.array(ar.pose.bones[n].matrix) for n in names}
# 2. stand still and read every part
ar.data.pose_position = "REST"; up(); P, bones, blades = [], [], []
T = lambda n, glass: (26 if glass else 0)
for o in list(ob):
    if o.type != "MESH" or o.parent is not ar: continue
    if o.name.startswith(("Hide", "Claws")): P.append(piece(o, 5200 if o.name.startswith("Hide") else 640, .7)); bones.append(o.name.split(".")[0]); continue
    n = o.parent_bone; gl = "Obsidian" in o.data.materials[0].name
    if gl and n != "head": blades.append((o, n)); continue
    tri = 120 if gl else 2200 if n in ("hip", "shoulder") else 620 if n.startswith("band") else 2200 if n == "head" else 420 if n == "ears" else 260; p = piece(o, tri, .5)
    if n.startswith("band"): p.low = None
    P.append(p); bones.append(n)
def weights(o, v, take=4):
    me = o.data; X = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", X); X = X.reshape(-1, 3); M = np.array(o.matrix_world); X = X @ M[:3, :3].T + M[:3, 3]; W = np.zeros((len(X), len(names)), np.float32); gi = {g.index: names.index(g.name) for g in o.vertex_groups}
    for i, q in enumerate(me.vertices):
        for g in q.groups: W[i, gi[g.group]] = g.weight
    return X, W
skin = {k: weights(ob[k], None) for k in ("Hide", "Claws")}
# 3. blades: each one is an island of 8,640 points; keep a 12-sided knife with flat faces and its own colour
V_, F_, B_, n_ = [], [], [], 0; prof = [(0, 0), (.45, 1), (1, 0)]
for o, bn in blades:
    p = of(o, 10, .1); k = 2 * 120 * 36
    for i in range(len(p.v) // k):
        G = p.v[i * k:(i + 1) * k].reshape(2, 120, 36, 3)
        for r_, c_ in (((0, 30, 70, 119), (0, 11, 24, 35)),): top, bot = G[0][np.ix_(r_, c_)], G[1][np.ix_(r_, c_)]; rim = np.concatenate([top[:, 0], top[-1, 1:3], top[::-1, 3], top[0, 2:0:-1]]); 
        mid = [top[1, 1], top[1, 2], top[2, 1], bot[1, 1], bot[1, 2], bot[2, 2]]; L0, L1, L2, L3 = top[0, 0], top[1, 0], top[2, 0], top[3, 1]; R0, R1, R2 = top[0, 3], top[1, 3], top[2, 3]; T1, B1 = (top[1, 1] + top[1, 2]) / 2, (bot[1, 1] + bot[1, 2]) / 2; V_ += [L0, L1, L2, L3, R2, R1, R0, T1, B1]; f = [(0, 1, 7), (1, 2, 7), (2, 3, 7), (3, 4, 7), (4, 5, 7), (5, 6, 7), (1, 0, 8), (2, 1, 8), (3, 2, 8), (4, 3, 8), (5, 4, 8), (6, 5, 8)]; F_ += [tuple(n_ + q for q in t) for t in f]; B_ += [names.index(bn)] * 9; n_ += 9
print("  blades", n_ // 9, "with", len(F_), "triangles", flush=True)
for o in list(ob):
    if o is not ar: bpy.data.objects.remove(o)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
# 4. bake and hang
for i, q in enumerate(P): q.bone = float(i)
lo, tag = light("Knifeback", P, out + "/Knifeback_armadillo", 4096, .0010, angle=75); lv = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", lv); lv = lv.reshape(-1, 3); W = np.zeros((len(lv), len(names)), np.float32); tag = tag.astype(int)
for i, b in enumerate(bones):
    s = np.nonzero(tag == i)[0]
    if b in skin: X, HW = skin[b]; _, j = cKDTree(X).query(lv[s], 3); w = HW[j].mean(1); cut = np.sort(w, 1)[:, -4:-3]; w = np.where(w >= np.maximum(cut, .01), w, 0); W[s] = w / w.sum(1, keepdims=True)
    else: W[s, names.index(b)] = 1
def hang(o, W):
    for i, b in enumerate(names):
        vg = o.vertex_groups.new(name=b); w = W[:, i]
        for j in np.nonzero(w > 0)[0]: vg.add([int(j)], float(w[j]), "REPLACE")
    o.parent = ar; o.modifiers.new("Armature", "ARMATURE").object = ar
hang(lo, W); bl = add("Blades", np.array(V_), np.array(F_), mat("Obsidian", (.010, .010, .011), .08), flat=True); bl.data.uv_layers.new(name="UVMap"); hang(bl, np.eye(len(names), dtype=np.float32)[B_])
# 5. three moves, bone by bone
ar.data.pose_position = "POSE"; rest = {n: np.array(ar.data.bones[n].matrix_local) for n in names}; inv = np.linalg.inv; ar.animation_data_clear(); ar.animation_data_create(); cz = .262 + .115
def write(name, frames_):
    act = bpy.data.actions.new(name); act.use_fake_user = True; ar.animation_data.action = act
    for f, M in enumerate(frames_):
        for n in names: pa = ar.data.bones[n].parent; loc = inv(rest[pa.name]) @ rest[n] if pa else rest[n]; cur = inv(M[pa.name]) @ M[n] if pa else M[n]; b = ar.pose.bones[n]; b.rotation_mode = "QUATERNION"; b.location, b.rotation_quaternion, b.scale = Matrix((inv(loc) @ cur).tolist()).decompose(); [b.keyframe_insert(k, frame=f + 1) for k in ("location", "rotation_quaternion", "scale")]
def spun(a): C = np.array(Matrix.Translation((0, 0, cz)) @ Matrix.Rotation(-a, 4, "X") @ Matrix.Translation((0, 0, -cz))); return {n: (C @ m if n != "root" else m) for n, m in tr[64].items()}
write("Walk", [tr[f] for f in range(1, 34)]); write("Curl", [tr[f] for f in range(46, 65)]); write("Roll", [spun(2 * np.pi * i / 24) for i in range(25)])
S.render.fps = 24; fbx(out + "/Knifeback_armadillo/SK_Knifeback.fbx", [ar, lo, bl], True); print("DONE", [a.name for a in bpy.data.actions])
