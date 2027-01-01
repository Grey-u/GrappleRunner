"""
light_copal.py  -  the Copal ant queen and one hanging worker for the headset.
Real see-through glass is far too slow in VR. So from every point of the clear body a straight line is sent inwards, and what it meets first is painted there: a leaf, an insect, or just gold, darker the deeper it is.
With a shiny coat on top it reads as resin. Run: python3 light_copal.py <Copal_ant_queen.blend> <folder for the results>
"""
from light_props import *; from mathutils.bvhtree import BVHTree
src, out = sys.argv[1], sys.argv[2].rstrip("/")
def seen_inside(bag, caught, C0, deep, scale):
    """The picture of what is inside, painted on the outside."""
    V_, F_, K_, n = [], [], [], 0
    for p in caught: V_.append(p.v); F_.append(p.f + n); K_.append(p.c); n += len(p.v)
    V_, F_, K_ = np.concatenate(V_), np.concatenate(F_), np.concatenate(K_); V_ = C0 + (V_ - C0) * 1.42; g = np.random.default_rng(4); n = len(V_); extra = []
    for k in range(18):                                                                 # a few more leaves, lying flat just under the surface
        z_ = 1 - 2 * (k + .5) / 18; d = unit(A([np.sqrt(1 - z_ * z_) * np.cos(k * 2.4), np.sqrt(1 - z_ * z_) * np.sin(k * 2.4), z_]) + g.normal(0, .15, 3)); t = unit(np.cross(d, g.normal(size=3))); R_ = np.linalg.norm(bag.v - C0, axis=1).mean(); L = scale * g.uniform(.34, .62); v, f, (u, w) = leaf(C0 + d * R_ * g.uniform(.72, .86) - t * L / 2, t, d, L, L * g.uniform(.24, .36), .35, (.85, .7), .08, 30, 15, k, -.25); f = np.asarray(f); f = np.r_[f[:, :3], f[:, [0, 2, 3]]]; extra.append((v, f + n, mixc((.060, .032, .010), (.020, .011, .005), np.exp(-(w / .08) ** 2)))); n += len(v)
    V_, F_, K_ = np.concatenate([V_] + [e[0] for e in extra]), np.concatenate([F_] + [e[1] for e in extra]), np.concatenate([K_] + [e[2] for e in extra]); T = BVHTree.FromPolygons(V_.tolist(), F_.tolist()); N = vnorm(bag.v, bag.f); N = N if (N * (bag.v - C0)).sum() > 0 else -N; q = (bag.v - C0) / scale; cloud = noise(q + .3 * np.stack([noise(q, 1.1, s, 3) for s in (1, 2, 3)], 1), 1.3, 7, 5); c = np.empty((len(q), 3)); up = N[:, 2]
    base = mixc((.055, .024, .007), (.36, .195, .055), np.clip(.42 + .18 * up + .85 * cloud, 0, 1)); base = mixc(base, (.50, .38, .21), ss(.25, .85, noise(q, .9, 17, 5)) * .65); base = mixc(base, (.58, .36, .10), ss(-.25, -.95, up) * (.35 + .5 * ss(-.2, .5, noise(q, 4, 18, 4))))              # light gathers at the bottom of a clear ball
    sp = noise(q, 9, 8, 3); base = mixc(base, (.85, .72, .42), ss(.62, .85, sp) * .5); hit = np.zeros(len(q)); col = base.copy()
    for i in range(len(q)):
        h = T.ray_cast(V(bag.v[i]), V(-N[i]), deep)
        if h[0] is not None: hit[i] = np.exp(-h[3] / (deep * 1.1)); col[i] = K_[F_[h[2]][0]]
    print('  rays that met something: %.0f%%, caught points %d, bag middle %s' % (100 * (hit > 0).mean(), len(V_), np.round(bag.v.mean(0), 2)), 'caught middle', np.round(V_.mean(0), 2), flush=True)
    return np.clip(base * (1 - hit[:, None] * .92) + col * (hit[:, None] * .92), 0, 1)
def gather(pick, rest_of, budget):
    P, bones = [], []
    for o in pick: k = o.name.split(".")[0]; t, r = budget[k]; p = piece(o, t, r); P.append(p); bones.append(rest_of(o))
    return P, bones
def hang(ar, o, W, names):
    for i, b in enumerate(names):
        j = np.nonzero(W == i)[0]; vg = o.vertex_groups.new(name=b); vg.add(j.tolist(), 1., "REPLACE") if len(j) else None
    o.parent = ar; o.modifiers.new("Armature", "ARMATURE").object = ar
# ------------------------------------------------ the queen
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; ar = ob["CopalRig"]; names = [b.name for b in ar.data.bones]; tr = []
for fr in range(1, 50): S.frame_set(fr); M = np.array(ar.matrix_world); tr.append({n: M @ np.array(ar.pose.bones[n].matrix) for n in names})
S.frame_set(1); ar.animation_data_clear(); ar.location = (0, 0, 0); ar.rotation_euler = (0, 0, 0); ar.data.pose_position = "REST"; bpy.context.view_layer.update()
B = dict(Head=(1500, .4), Jaw=(330, .35), Eye=(120, .14), Feeler=(260, .4), Leg=(70, .4), Thorax=(2000, .4), FallenResin=(700, .18), CopalBag=(2600, .07), Plate=(150, .35)); mine = [o for o in ob if o.type == "MESH" and o.parent is ar]; cau = [of(o, 10) for o in mine if o.name.startswith("Caught")]; P, bones = gather([o for o in mine if o.name.split(".")[0] in B], lambda o: o.parent_bone, B); nm = [o.name.split(".")[0] for o in mine if o.name.split(".")[0] in B]
for p, k, o in zip(P, nm, [o for o in mine if o.name.split(".")[0] in B]):
    big = np.ptp(p.v, 0).max()
    if k == "Leg": p.tris = 260 if big > .35 else 44
    if k == "FallenResin": p.c = np.tile((.40, .235, .075), (len(p.v), 1))
    if k == "CopalBag": p.c = seen_inside(p, cau, A([0, -.70, .67]), .60, .5); p.rv = np.full(len(p.v), .07)
for o in list(ob):
    if o is not ar: bpy.data.objects.remove(o)
[bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
for i, q in enumerate(P): q.bone = float(i)
lo, tag = light("Copal_queen", P, out + "/Copal_ant", 4096, .0012, angle=75); hang(ar, lo, np.array([names.index(bones[int(t)]) for t in tag]), names); ar.data.pose_position = "POSE"; [b.constraints.remove(c) for b in ar.pose.bones for c in list(b.constraints)]; ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new("Walk"); rest = {n: np.array(ar.data.bones[n].matrix_local) for n in names}; inv = np.linalg.inv
for f, M in enumerate(tr):
    for n in names: pa = ar.data.bones[n].parent; loc = inv(rest[pa.name]) @ rest[n] if pa else rest[n]; cur = inv(M[pa.name]) @ M[n] if pa else M[n]; b = ar.pose.bones[n]; b.rotation_mode = "QUATERNION"; b.location, b.rotation_quaternion, _ = Matrix((inv(loc) @ cur).tolist()).decompose(); [b.keyframe_insert(k, frame=f + 1) for k in ("location", "rotation_quaternion")]
S.frame_start, S.frame_end = 1, 49; S.render.fps = 24; S.frame_set(1); fbx(out + "/Copal_ant/SK_Copal_queen.fbx", [ar, lo], True)
# ------------------------------------------------ one worker, hanging. Its zero point is where its feet hold the roof
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; S.frame_set(1); ob = bpy.data.objects; e = ob["Jar1"]; e.animation_data_clear(); e.location = (0, 0, 0); e.rotation_euler = (0, np.pi, 0); bpy.context.view_layer.update(); mine = [o for o in ob if o.type == "MESH" and o.parent is e]; cau = [of(o, 10) for o in mine if o.name.startswith("Caught")]; B = dict(Head=(260, .4), Jaw=(60, .35), Eye=(24, .14), Feeler=(70, .4), Leg=(20, .4), Thorax=(320, .4), CopalBag=(900, .07), Plate=(70, .35)); use = [o for o in mine if o.name.split(".")[0] in B]; P, _ = gather(use, lambda o: 0, B)
for p, o in zip(P, use):
    k = o.name.split(".")[0]
    if k == "Leg": p.tris = 70 if np.ptp(p.v, 0).max() > .14 else 12
    if k == "CopalBag": p.c = seen_inside(p, cau, p.v.mean(0), .26, .21); p.rv = np.full(len(p.v), .07)
for o in list(ob): bpy.data.objects.remove(o)
lo, _ = light("Copal_worker", P, out + "/Copal_ant", 1024, .002, angle=75); fbx(out + "/Copal_ant/SM_Copal_worker.fbx", [lo]); print("DONE")
