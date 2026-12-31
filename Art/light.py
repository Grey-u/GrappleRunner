"""
light.py  -  turns any finished model into a light version for the headset: fewer triangles, with the lost detail painted into pictures.
How: each piece is simplified, all pieces are unfolded into one square, then every pixel asks the nearest point of the fine model "what colour are you, and which way do you face?"
Run: python3 light.py <agave|cactus|marigold|snapjaw|shards> <folder>     Makes SK_ or SM_<name>.fbx, T_<name>_Color / _Normal / _Rough.png
"""
import sys, os; ROOT = os.path.dirname(os.path.abspath(__file__)); [sys.path.insert(0, os.path.join(ROOT, p)) for p in ("Enemies", "Plants/Ground", "Creatures/Engine")]
from outdoors import *; import cv2
from scipy.ndimage import distance_transform_edt
class Piece:
    """One part: fine points, triangles, colours; how many triangles it may keep; how rough it is; which bone moves it. low = a hand-made simple shape, if simplifying would ruin it."""
    def __init__(o, v, f, c, tris, rough=.6, bone=0, low=None, grain=None): o.grain = grain; o.v = np.asarray(v, float); f = np.asarray(f); o.f = np.r_[f[:, :3], f[:, [0, 2, 3]]] if f.shape[1] == 4 else f; o.f = o.f[(o.f[:, 0] != o.f[:, 1]) & (o.f[:, 1] != o.f[:, 2]) & (o.f[:, 0] != o.f[:, 2])]; o.c = np.broadcast_to(np.asarray(c, float), (len(o.v), 3)); o.tris, o.rough, o.bone, o.low = tris, rough, bone, low
def of(ob, tris, rough=.6, bone=0, col=None):
    """Reads a finished Blender object, where it stands."""
    me = ob.data; me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", f); a = me.attributes.get("Col"); v = v.reshape(-1, 3)
    if a and col is None: c = np.empty(len(v) * 4, np.float32); a.data.foreach_get("color", c); c = c.reshape(-1, 4)[:, :3]
    else: c = col if col is not None else (.5, .5, .5)
    M = np.array(ob.matrix_world); return Piece(v @ M[:3, :3].T + M[:3, 3], f.reshape(-1, 3), c, tris, rough, bone)
def simplify(p):
    if p.low is not None: v, f = p.low[:2]; f = np.asarray(f); return np.asarray(v, float), (np.r_[f[:, :3], f[:, [0, 2, 3]]] if f.shape[1] == 4 else f)
    ob = add("t", p.v, p.f, bpy.data.materials.new("t")); me = ob.data
    if len(p.f) > p.tris: d = ob.modifiers.new("d", "DECIMATE"); d.ratio = p.tris / len(p.f); bpy.context.view_layer.objects.active = ob; bpy.ops.object.modifier_apply(modifier="d")
    me = ob.data; me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", f); bpy.data.objects.remove(ob); return v.reshape(-1, 3), f.reshape(-1, 3)
def light(name, pieces, out, tex=2048, margin=.002, split=.75, angle=66, post=None):
    """Returns the light object and which bone each of its points belongs to."""
    os.makedirs(out, exist_ok=True); L = [simplify(p) for p in pieces]; vs, fs, tg, n = [], [], [], 0
    for i, (v, f) in enumerate(L): vs.append(v); fs.append(f + n); tg.append(np.full(len(v), i)); n += len(v)
    v, f, tg = map(np.concatenate, (vs, fs, tg)); lo = add(name, v, f, mat("Body")); me = lo.data; bpy.context.view_layer.objects.active = lo; bpy.ops.object.select_all(action="DESELECT"); lo.select_set(True); own = np.concatenate([pc.low[2] if pc.low is not None and len(pc.low) > 2 else np.full((len(q[0]), 2), np.nan) for pc, q in zip(pieces, L)]); fv = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", fv); free = np.isnan(own[fv.reshape(-1, 3)[:, 0], 0]); bpy.ops.object.mode_set(mode="EDIT"); bpy.context.tool_settings.mesh_select_mode = (False, False, True); bpy.ops.mesh.select_all(action="DESELECT"); bpy.ops.object.mode_set(mode="OBJECT"); me.polygons.foreach_set("select", free); me.update(); bpy.ops.object.mode_set(mode="EDIT")
    if free.any(): bpy.ops.uv.smart_project(angle_limit=np.radians(angle), island_margin=margin, scale_to_bounds=False); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(rotate=True, margin=margin, shape_method="CONCAVE")
    bpy.ops.object.mode_set(mode="OBJECT")
    if not free.all():                                                                 # shapes that came with their own neat strips take the lower part of the picture, the odds and ends go above
        if not me.uv_layers: me.uv_layers.new(name="UVMap")
        u_ = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", u_); u_ = u_.reshape(-1, 2); fr_ = np.repeat(free, 3); top = split if free.any() else 1.; u_[~fr_] = own[fv[~fr_]] * (1, top); u_[fr_] = u_[fr_] * (1, 1 - top) + (0, top); me.uv_layers[0].data.foreach_set("uv", u_.astype(np.float32).ravel())
    uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2).astype(float); f = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", f); f = f.reshape(-1, 3); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3).astype(float); px = uv * tex; px[..., 1] = tex - px[..., 1]; tid = np.full((tex, tex), -1, np.int32)
    for i in range(len(f)): cv2.fillConvexPoly(tid, np.round((px[i] - .5) * 16).astype(np.int32), int(i), shift=4)
    Y_, X_ = np.nonzero(tid >= 0); Nv = vnorm(v, f); un = lambda X: X / (np.linalg.norm(X, axis=1, keepdims=True) + 1e-12); img, nrm, rgh = np.zeros((tex, tex, 3), np.float32), np.zeros((tex, tex, 3), np.float32), np.zeros((tex, tex), np.float32); xtr = np.zeros((tex, tex, 2), np.float32); tp_ = tg[f[:, 0]]
    d1, d2 = v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]; u1, u2 = uv[:, 1] - uv[:, 0], uv[:, 2] - uv[:, 0]; T0 = (d1 * u2[:, 1:] - d2 * u1[:, 1:]); B0 = (d2 * u1[:, :1] - d1 * u2[:, :1]); sg = np.sign(u1[:, 0] * u2[:, 1] - u1[:, 1] * u2[:, 0])[:, None]; T0, B0 = un(T0 * sg), un(B0 * sg)
    for i, pc in enumerate(pieces):                                                     # one piece at a time, in slices, so big pictures fit in memory
        sel = np.nonzero(tp_[tid[Y_, X_]] == i)[0]
        if not len(sel): continue
        Nh = vnorm(pc.v, pc.f); e = np.random.default_rng(i).random((min(max(len(pc.f), 300000), 1500000), 3)); area = np.linalg.norm(np.cross(pc.v[pc.f[:, 1]] - pc.v[pc.f[:, 0]], pc.v[pc.f[:, 2]] - pc.v[pc.f[:, 0]]), axis=1); k = np.random.default_rng(i + 1).choice(len(pc.f), len(e), p=area / area.sum()); r1 = np.sqrt(e[:, :1]); bw = np.c_[1 - r1, r1 * (1 - e[:, 1:2]), r1 * e[:, 1:2]]; F3 = pc.f[k]; HP = (pc.v[F3] * bw[..., None]).sum(1); HN = un((Nh[F3] * bw[..., None]).sum(1)).astype(np.float32); HC = (pc.c[F3] * bw[..., None]).sum(1).astype(np.float32); HR = (pc.rv[F3] * bw).sum(1).astype(np.float32) if getattr(pc, 'rv', None) is not None else None; HX = (pc.ex[F3] * bw[..., None]).sum(1).astype(np.float32) if getattr(pc, 'ex', None) is not None else None; tree_ = cKDTree(HP); del e, k, bw, F3, HP
        for q0 in range(0, len(sel), 700000):
            s = sel[q0:q0 + 700000]; yy, xx = Y_[s], X_[s]; t = tid[yy, xx]; q = px[t]; p = np.c_[xx + .5, yy + .5]; e0, e1, w = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0], p - q[:, 0]; den = e0[:, 0] * e1[:, 1] - e0[:, 1] * e1[:, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den); a, b = (w[:, 0] * e1[:, 1] - w[:, 1] * e1[:, 0]) / den, (e0[:, 0] * w[:, 1] - e0[:, 1] * w[:, 0]) / den; W = np.clip(np.c_[1 - a - b, a, b], 0, 1); W /= W.sum(1, keepdims=True); P = (v[f[t]] * W[..., None]).sum(1); Nl = un((Nv[f[t]] * W[..., None]).sum(1)); T, B = T0[t], B0[t]; T = un(T - (T * Nl).sum(1, keepdims=True) * Nl); B2 = np.cross(Nl, T); B2 *= np.sign((B2 * B).sum(1, keepdims=True))
            _, j = tree_.query(P, 6, workers=2); face = np.einsum("nkj,nj->nk", HN[j], Nl); ok = np.where(face > .05, 1., 1e-4); ok = ok / ok.sum(1, keepdims=True); cp = (HC[j] * ok[..., None]).sum(1); cn = un((HN[j] * ok[..., None]).sum(1)); rr = np.full(len(s), pc.rough) if HR is None else (HR[j] * ok).sum(1)
            if pc.grain:                                                                # the fine model got its grain from its material, so it is made again here: (size, strength)
                fq, am = pc.grain; am = am * np.clip((rr - .35) / .4, 0, 1)[:, None]; g_ = lambda X: noise(X, fq, 91, 4) + .8 * np.abs(noise(X, fq * .37, 92, 3)); e_ = .22 / fq / 6.283; n0 = g_(P); gt = (g_(P + T * e_) - n0) / e_ / fq / 6.283; gb = (g_(P + B2 * e_) - n0) / e_ / fq / 6.283; cn = un(cn - am * (T * gt[:, None] + B2 * gb[:, None])); cp = cp * np.clip(1 + .30 * (n0 - .25) * np.clip((rr - .35) / .4, 0, 1), .5, 1.6)[:, None]; rr = np.clip(rr + .06 * n0, 0, 1)
            ts = un(np.stack([(cn * T).sum(1), (cn * B2).sum(1), np.maximum((cn * Nl).sum(1), .2)], 1)); img[yy, xx], nrm[yy, xx], rgh[yy, xx] = cp, ts, rr
            if HX is not None: xtr[yy, xx] = (HX[j] * ok[..., None]).sum(1)
    img = post(img) if post else img; _, (iy, ix) = distance_transform_edt(tid < 0, return_indices=True); img, nrm, rgh, xtr = img[iy, ix], nrm[iy, ix], rgh[iy, ix], xtr[iy, ix]; srgb = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); F = lambda k: "%s/T_%s_%s.png" % (out, name, k); cv2.imwrite(F("Color"), np.round(np.clip(srgb(img), 0, 1)[..., ::-1] * 255).astype(np.uint8)); cv2.imwrite(F("Normal"), np.round((nrm * .5 + .5)[..., ::-1] * 255).astype(np.uint8)); cv2.imwrite(F("Rough"), np.round(rgh * 255).astype(np.uint8)) if not any(getattr(q, "ex", None) is not None for q in pieces) else cv2.imwrite(F("Mask"), np.round(np.clip(np.dstack([xtr[..., 1], xtr[..., 0], rgh]), 0, 1) * 255).astype(np.uint8)); print("LIGHT", name, "triangles", len(f), "from", sum(len(p.f) for p in pieces), "picture used %.0f%%" % (100 * (tid >= 0).mean()), flush=True); return lo, np.concatenate([(p.bone(v[tg == i]) if callable(p.bone) else np.full((tg == i).sum(), float(p.bone))) for i, p in enumerate(pieces)])
def fbx(path, obs, anim=False):
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active = obs[0]; bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, bake_anim=anim, bake_anim_use_all_actions=anim, bake_anim_use_nla_strips=False, bake_anim_simplify_factor=.1, mesh_smooth_type="FACE", path_mode="STRIP", colors_type="SRGB")
def skeleton(name, bones, lo, bn):
    """bones = [(name, position, parent or None)]"""
    ar = bpy.data.objects.new(name, bpy.data.armatures.new(name)); bpy.context.scene.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT")
    for b, at, pa in bones: e = ar.data.edit_bones.new(b); e.head = at; e.tail = A(at) + A([0, .2, 0]) * max(np.ptp(np.array([q.co for q in lo.data.vertices])[:, 1]) * .5, .05); e.parent = ar.data.edit_bones[pa] if pa else None
    bpy.ops.object.mode_set(mode="OBJECT")
    for i, (b, _, _) in enumerate(bones): lo.vertex_groups.new(name=b).add(np.nonzero(bn == i)[0].tolist(), 1., "REPLACE")
    for i in np.nonzero(bn != np.round(bn))[0]: k = int(bn[i]); w = float(bn[i] - k); [lo.vertex_groups[bones[j][0]].add([int(i)], q, "REPLACE") for j, q in ((k, 1 - w), (k + 1, w))]      # in-between points follow both bones, so cords stretch
    lo.parent = ar; m = lo.modifiers.new("Armature", "ARMATURE"); m.object = ar; return ar
def agave(out):
    import ground_plants as G
    for k, s in enumerate((20, 21, 22)):
        bpy.ops.wm.read_factory_settings(use_empty=True); sk, gl = G.agave(s, 1.); n, m = 46, 15; per = 2 * n * m; R_, C_ = [0, 5, 11, 18, 25, 32, 38, 42, 45], [0, 3, 7, 11, 14]; q = G.grid(len(R_), len(C_)); Lv, Lf, Lu, o = [], [], [], 0
        for i in range(len(sk[0]) // per):                                              # keep a few rows of each leaf, top side only; the material shows both sides
            v = sk[0][i * per:i * per + n * m].reshape(n, m, 3)[R_][:, C_].reshape(-1, 3); Lv.append(v); Lf.append(q + o); o += len(v); a, b = np.meshgrid(A(R_) / 45, A(C_) / 14, indexing='ij'); Lu.append(np.c_[(i % 13 + .03 + .94 * b.ravel()) / 13, (i // 13 + .02 + .96 * a.ravel()) / 4])
        nm = "Obsidian_agave_%s" % "ABC"[k]; lo, _ = light(nm, [Piece(sk[0], sk[1], sk[2], 0, .52, low=(np.concatenate(Lv), np.concatenate(Lf), np.concatenate(Lu))), Piece(gl[0], gl[1], (.020, .014, .011), 2600, .06)], out + "/Obsidian_agave", 2048); fbx(out + "/Obsidian_agave/SM_%s.fbx" % nm, [lo])
def cactus(out):
    import night_milk as M
    for nm, shut in (("Night", 0.), ("Day", 1.)):
        bpy.ops.wm.read_factory_settings(use_empty=True); keep = []; col = M.column
        def spy(*a): r = col(*a); keep.append(r); return r
        M.column = spy; body, fl, ne, pl = M.cactus(3, 2.7, 17, shut, 20); M.column = col; Lv, Lf, Lu, o = [], [], [], 0; Pc = []; ki = -1; Hm = max(q[4][0][-1][2] for q in keep)
        for v, f, c, sp, ax in keep:
            n = int(f.max() + 1); m = int(np.nonzero(f[:, 0] == 0)[0][0] * 0 + (f[0, 3] - f[0, 0])); n = len(v) // m; ribs = m // 10; j = np.sort(np.r_[np.arange(ribs) * 10, np.arange(ribs) * 10 + 5]); i = np.unique(np.r_[np.linspace(0, n - 14, 8).astype(int), n - 9, n - 5, n - 2, n - 1]); g = v.reshape(n, m, 3)[i][:, np.r_[j, j[:1]]]; q = G2(len(i), len(j) + 1); Lv.append(g.reshape(-1, 3)); Lf.append(q + o); o += g.shape[0] * g.shape[1]; ki += 1; a, b = np.meshgrid(i / (n - 1), np.r_[j, m] / m, indexing='ij'); Lu.append(np.c_[(ki % 9 + .02 + .96 * b.ravel()) / 9, (ki // 9 + .01 + .98 * a.ravel()) / 2])
            E = A([s[0] for s in sp]); d = cKDTree(E).query(v)[0]; c = mixc(c, (.34, .30, .23), ss(.0075, .0035, d) * .85); c = mixc(c, (.045, .040, .030), ss(.013, .009, d) * ss(.0060, .0080, d) * .35); Pc.append((v, f, c))                       # the spines are too fine to keep, so they become pale stars painted on each rib
        V_, F_, C_, k = [], [], [], 0
        for v, f, c in Pc: V_.append(v); F_.append(f + k); C_.append(c); k += len(v)
        name = "Night_milk_cactus_" + nm; lo, _ = light(name, [Piece(np.concatenate(V_), np.concatenate(F_), np.concatenate(C_), 0, .52, low=(np.concatenate(Lv), np.concatenate(Lf), np.concatenate(Lu))), Piece(fl[0], fl[1], fl[2], 9000 if not shut else 3000, .45)], out + "/Night_milk_cactus", 2048, .002); fbx(out + "/Night_milk_cactus/SM_%s.fbx" % name, [lo])
def G2(n, m): i = np.arange(n * m).reshape(n, m); return np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
def snapjaw(out):
    import snapjaw as J; bpy.ops.wm.read_factory_settings(use_empty=True); body, piv = J.build(.0125); bpy.context.view_layer.update(); bud = dict(Rock=(5200, .92), Flesh=(900, .22), Teeth=(1100, .45), Tongue=(900, .30), Eye=(120, .10), Feet=(1300, .92), Claws=(260, .45), Hinge=(420, .30)); P = []
    for ob in list(bpy.data.objects):
        if ob.type != "MESH": continue
        key = ob.name.split()[0].split(".")[0]; t, r = bud.get(key, (200, .6)); t, r = (200, .92) if ob.name.startswith("Eye lid") else (t, r); up = ob.parent == piv; p = of(ob, t, r, 1 if up else 0); p.grain = (9., .55) if key in ('Rock', 'Feet') else None; p.bone = (lambda v: np.clip(ss(-.10, .12, v[:, 2]), .001, .999)) if ob.name.startswith('Hinge') else p.bone; P.append(p)
    J.moves(body, piv); S = bpy.context.scene; tr = []
    for fr in range(1, 181): S.frame_set(fr); tr.append((np.array(body.matrix_world), np.array(piv.rotation_euler)))
    old = [o for o in bpy.data.objects]; lo, bn = light("Snapjaw", P, out + "/Snapjaw", 4096, .0012, angle=80); [bpy.data.objects.remove(o) for o in old]; [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; ar = skeleton("SnapjawRig", [("body", (0, 0, 0), None), ("jaw", tuple(J.HINGE), "body")], lo, bn); hi = [i for i, p in enumerate(P)][-1]
    ar.animation_data_create(); act = bpy.data.actions.new("Trap"); ar.animation_data.action = act
    for b in ar.pose.bones: b.rotation_mode = "QUATERNION"
    for i, (M, r) in enumerate(tr): ar.pose.bones["body"].matrix = Matrix(M.tolist()) @ ar.data.bones["body"].matrix_local; bpy.context.view_layer.update(); ar.pose.bones["jaw"].rotation_quaternion = Matrix.Rotation(r[0], 3, "X").to_quaternion(); [(ar.pose.bones[b].keyframe_insert("rotation_quaternion", frame=i + 1), ar.pose.bones[b].keyframe_insert("location", frame=i + 1)) for b in ("body", "jaw")]
    S.frame_start, S.frame_end = 1, 180; S.render.fps = 30; S.frame_set(1); fbx(out + "/Snapjaw/SK_Snapjaw.fbx", [ar, lo], True)
def marigold(out):
    """Three plants. Each flower keeps fewer, bigger petals; everything is painted on its corners, so the only picture it needs is none at all."""
    import ground_plants as G; full = G.petal; bl = G.bloom; fl = G.feather_leaf
    G.petal = lambda g, L, W, n=9, m=9: full(g, L * 1.04, W * 1.95, 3, 4)
    def bloom(g, R, dn=(.62, .33, .012), up=(.80, .56, .035)):
        V_, F_, C_, I_, n = [], [], [], [], 0; N = 48
        for i in range(N):
            t = (i / (N - 1)) ** .85; el = np.radians(-22 + 110 * t); az = i * 2.39996 + g.normal(0, .15); L = R * (.92 - .22 * t) * g.uniform(.9, 1.1); p, f, u, v = G.petal(g, L * .78, R * (.26 - .07 * t) * g.uniform(.85, 1.15)); M = np.array(Matrix.Rotation(az, 3, "Z") @ Matrix.Rotation(el, 3, "X") @ Matrix.Rotation(g.normal(0, .3), 3, "Y")); V_.append(p @ M.T + A([0, 0, R * .10 + R * .12 * t]) + (M @ A([0, L * .20, 0]))); F_.append(f + n); n += len(p); c = mixc(dn, up, ss(.25, 1, u)) * g.uniform(.80, 1.10); C_.append(mixc(c, (.30, .085, .006), ss(.55, .0, u) * .85)); I_.append(ss(.55, 1, u))
        return map(np.concatenate, (V_, F_, C_, I_))
    G.bloom = lambda *a, **k: tuple(bloom(*a, **k)); tb = G.tube
    def tube_(P, r, seg=12, **k):                                                       # keeps every point in its own place (so the paint still fits) but joins up only a few of them
        v, _ = tb(P, r, seg, **k); R_ = np.unique(np.linspace(0, len(P) - 1, 6 if len(P) > 6 else len(P)).astype(int)); C_ = np.arange(0, seg, 2 if seg < 10 else 3); i = R_[:, None] * seg + C_[None]; j = np.roll(i, -1, 1); return v, np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    G.tube = tube_
    for k, s in enumerate((30, 31, 33)):
        bpy.ops.wm.read_factory_settings(use_empty=True); mk = np.random.default_rng; green, heads = tidy(G, s); V_ = np.r_[green[0], heads[0]]; F_ = np.r_[green[1], heads[1] + len(green[0])]; C_ = np.clip(np.r_[green[2], heads[2]], 0, 1); gl = np.r_[np.zeros(len(green[0])), heads[3]]; faces = [list(dict.fromkeys(q)) for q in F_.tolist()]; faces = [q for q in faces if len(q) > 2]; us = np.unique(np.concatenate(faces)); re_ = np.full(len(V_), -1); re_[us] = np.arange(len(us)); V_, C_, gl = V_[us], C_[us], gl[us]; faces = [[int(re_[i]) for i in q] for q in faces]; nm = "Marigold_%s" % "ABC"[k]; me = bpy.data.meshes.new(nm); me.from_pydata(V_.tolist(), [], faces); me.polygons.foreach_set("use_smooth", np.ones(len(faces), bool)); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", li); u = me.uv_layers.new(name="UVMap"); u.data.foreach_set("uv", np.c_[gl[li], np.zeros(len(li))].astype(np.float32).ravel()); a = me.color_attributes.new("Col", "BYTE_COLOR", "CORNER"); a.data.foreach_set("color", np.c_[C_[li], np.ones(len(li))].astype(np.float32).ravel()); ob = bpy.data.objects.new("SM_" + nm, me); bpy.context.scene.collection.objects.link(ob); me.materials.append(bpy.data.materials.new("Marigold")); os.makedirs(out + "/Marigold_road", exist_ok=True); me.calc_loop_triangles(); print("LIGHT", nm, "triangles", len(me.loop_triangles)); fbx(out + "/Marigold_road/SM_%s.fbx" % nm, [ob])
def tidy(G, s):
    """The leaves: every leaflet becomes a simple four-cornered blade."""
    def leaf_(g, L):
        V_, F_, C_, n = [], [], [], 0; k = 5
        for i in range(2 * k + 1):
            t = 1. if i == 2 * k else .20 + .74 * (i // 2) / k; sd = 0 if i == 2 * k else (-1, 1)[i % 2]; l = L * (.36 if sd else .40) * np.sin(np.pi * (.22 + .62 * t)) * g.uniform(.85, 1.1); w = l * .24; p = A([(0, 0, 0), (-w, l * .45, l * .10), (0, l * .5, l * .06), (w, l * .45, l * .10), (0, l, -l * .06)]) @ np.array(Matrix.Rotation(sd * -1. * (1.05 - .35 * t), 3, "Z")).T + A([0, L * t, L * .10 * np.sin(np.pi * t)]); V_.append(p); F_.append(A([(0, 2, 1, 1), (0, 3, 2, 2), (1, 2, 4, 4), (2, 3, 4, 4)]) + n); n += 5; C_.append(mixc((.040, .100, .026), (.085, .165, .045), g.random()) * A([.7, 1., 1.5, 1., 1.1])[:, None])
        rib = A([(0, 0, 0), (.0016, L * .5, L * .10), (0, L, -L * .02), (-.0016, L * .5, L * .10)]); V_.append(rib); F_.append(A([(0, 1, 2, 3)]) + n); C_.append(np.tile((.10, .17, .045), (4, 1))); return np.concatenate(V_), np.concatenate(F_), np.concatenate(C_)
    G.feather_leaf = leaf_; return G.marigold(s)
def shards(out):
    import shards as H; bpy.ops.wm.read_factory_settings(use_empty=True); parts = H.stones(); L = [*parts[:2], *parts[2]]; print([(o.name, len(o.data.vertices), tuple(np.round(o.location, 3))) for o in L]); P = []
    for i, o in enumerate(L): r = .85 if "Stone" in o.data.materials[0].name else .42; p = of(o, 900 if i < 2 else 420, r, max(i - 1, 0)); P.append(p)
    SH = [(0, 0, 0), (-.034, .012, .006), (.034, .012, .006)]
    for p in P[2:]: p.v = p.v + A(SH[p.bone])
    [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; lo, bn = light("Shard", P, out + "/Shards", 1024); ar = skeleton("ShardRig", [("body", SH[0], None), ("wing_L", SH[1], "body"), ("wing_R", SH[2], "body")], lo, bn); ar.animation_data_create(); ar.animation_data.action = bpy.data.actions.new("Flap"); S = bpy.context.scene; S.render.fps = 30
    for b in ar.pose.bones: b.rotation_mode = "QUATERNION"
    for fr in range(1, 14):                                                             # a fast beat: twelve frames, held a moment on the way down
        w = np.sin((fr - 1) / 12 * 2 * np.pi); a = .15 + .85 * w
        for b, s in (("wing_L", 1), ("wing_R", -1)): ar.pose.bones[b].rotation_quaternion = Matrix.Rotation(s * a, 3, "Y").to_quaternion(); ar.pose.bones[b].keyframe_insert("rotation_quaternion", frame=fr)
        ar.pose.bones["body"].location = (0, 0, -.008 * w); ar.pose.bones["body"].keyframe_insert("location", frame=fr)
    S.frame_start, S.frame_end = 1, 12; fbx(out + "/Shards/SK_Shard.fbx", [ar, lo], True)
def tree(v, f, target):
    """Branches: a few-sided version of each."""
    ob = add("t", v, f, bpy.data.materials.new("t")); d = ob.modifiers.new("d", "DECIMATE"); d.ratio = 1.; ob.data.calc_loop_triangles(); d.ratio = target / len(ob.data.loop_triangles); ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles(); V_ = np.array([q.co for q in ev.vertices]); F_ = np.array([q.vertices for q in ev.loop_triangles]); bpy.data.objects.remove(ob); return V_, F_
def leafcards(tips, seed, size, pic, per=1):
    """The crown as flat cards with a whole twig of leaves painted on each. Returns points, faces and picture places."""
    g = np.random.default_rng(seed); V_, F_, U_, n = [], [], [], 0
    for p, d, l in tips:
        if l == 0: continue
        for _ in range(per):
            u = unit(d + g.normal(0, .45, 3)); w = unit(np.cross(u, g.normal(0, 1, 3))); s = size * g.uniform(.75, 1.25); nr = np.cross(u, w); o = p - u * s * .18 + g.normal(0, .08, 3); q = [o - w * s * .5, o + w * s * .5, o + w * s * .5 + u * s * .55 + nr * s * .10, o - w * s * .5 + u * s * .55 + nr * s * .10, o + w * s * .45 + u * s - nr * s * .05, o - w * s * .45 + u * s - nr * s * .05]; V_ += q; F_ += [(n, n + 1, n + 2, n + 3), (n + 3, n + 2, n + 4, n + 5)]; k = g.integers(0, 2); U_ += [(k * .5 + a * .5, b) for a, b in ((0, 0), (1, 0), (1, .55), (0, .55), (1, 1), (0, 1))]; n += 6
    return np.array(V_), np.array(F_), np.array(U_)
def twig_picture(path, kind, seed=3, n=1024):
    """Two leafy twigs side by side, drawn leaf by leaf with a clear background. The alpha says where there is leaf."""
    g = np.random.default_rng(seed); im = np.zeros((n, n, 4), np.float32); im[..., :3] = (.05, .10, .025); h = n // 2; srgb = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055)
    for side in (0, 1):
        x0 = h * side + h / 2; stem = np.array([(x0 + 26 * np.sin(t * 3 + side), n - 10 - t * n * .80) for t in np.linspace(0, 1, 12)]); cv2.polylines(im, [np.round(stem * 16).astype(np.int32)], False, (.10, .09, .05, 1.), 7, cv2.LINE_AA, 4); L = []
        for i in range(46 if kind == "palm" else 78): t = g.uniform(.04, 1) ** .8; b = stem[int(t * 11)]; a = g.uniform(-2.5, 2.5) * (1.05 - .55 * t) - np.pi / 2; L.append((g.random(), b, a, t))
        for z, b, a, t in sorted(L, key=lambda q: q[0]):
            c = mixc((.020, .052, .012), (.105, .175, .040), np.clip(z + g.normal(0, .15), 0, 1)); st = g.uniform(20, 105); b = b + st * np.array([np.cos(a), np.sin(a)]); parts_ = [(a + (k - 3) * .52, 92 * (1 - .07 * abs(k - 3)), .17) for k in range(7)] if kind == "palm" else [(a + g.normal(0, .3), g.uniform(70, 112), .30)]
            for aa, ln, wd in parts_:
                u = np.linspace(0, 1, 12); w = np.sin(np.pi * u ** .75) ** .8 * ln * wd; ax, nr = np.array([np.cos(aa), np.sin(aa)]), np.array([-np.sin(aa), np.cos(aa)]); mid = b + np.outer(u * ln, ax) + np.outer(u ** 2 * ln * .10, nr); lft, rgt = mid + nr * w[:, None], mid - nr * w[:, None]
                if min(lft[:, 0].min(), rgt[:, 0].min()) < h * side + 4 or max(lft[:, 0].max(), rgt[:, 0].max()) > h * side + h - 4: continue
                for A_, sh in ((lft, 1.), (rgt, .78)): cv2.fillPoly(im, [np.round(np.r_[A_, mid[::-1]] * 16).astype(np.int32)], (*(c * sh), 1.), cv2.LINE_AA, 4)
                cv2.polylines(im, [np.round(mid * 16).astype(np.int32)], False, (*(c * 1.7), 1.), 1, cv2.LINE_AA, 4)
    im[..., :3] = np.clip(srgb(im[..., :3]), 0, 1); cv2.imwrite(path, np.round(im[..., [2, 1, 0, 3]] * 255).astype(np.uint8))
def whole_tree(name, out, trunk_pieces, branches, bcol, tips, kind, size, tex, split, post=None, per=1, margin=.002, angle=66):
    """Trunk with its own pictures (material 1) and leaf cards (material 2) as one model."""
    lo, bn = light(name, trunk_pieces + [Piece(*branches, bcol, 0, .8, low=tree(*branches, 5200))], out, tex, split=split, post=post, margin=margin, angle=angle); twig_picture(out + "/T_%s_Leaves.png" % name, kind); tips = [t for t in tips if t[2] > 0][::3]; v, f, u = leafcards(tips, 5, size * 1.5, None, per); lv = add("Leaves", v, f, mat("LeafCards")); li = np.zeros(len(lv.data.loops), np.int32); lv.data.loops.foreach_get("vertex_index", li); lv.data.uv_layers.new(name="UVMap").data.foreach_set("uv", u[li].astype(np.float32).ravel()); print("  leaves", len(f) * 2, "triangles", flush=True); return lo, lv
def rubberheart(out):
    import rubberheart as R; bpy.ops.wm.read_factory_settings(use_empty=True); n, m = 1150, 1000; P, F, c, wet, kn, rib = R.trunk(0., n, m); N = vnorm(P, F); z = P[:, 2].reshape(n, m)[:, 0]
    # more rows and columns where the knots are
    want = np.array([sum(np.exp(-((zz - h) / (s * 1.3)) ** 2) for h, t, s in R.KNOTS) for zz in z]) * 1.6 + .7 + 2.2 * np.exp(-np.clip(z, 0, None) / .5); cs = np.cumsum(want * np.gradient(z)); R_ = np.unique(np.searchsorted(cs, np.linspace(cs[0], cs[-1], 118)).clip(0, n - 1)); C_ = np.arange(0, m, 14); G = P.reshape(n, m, 3)[R_][:, np.r_[C_, 0]]; a, b = np.meshgrid(z[R_], np.r_[C_, m] / m, indexing="ij"); hh = (a - a.min()) / np.ptp(a); lu = np.c_[(b * .98 + .01).ravel(), (hh ** .72 * .98 + .01).ravel()]; tv, tf, tc = R.thorns(P, N, kn, rib, P[:, 2], m, k=1500); keep = np.concatenate([np.arange(28 * i, 28 * i + 28)[[0, 3, 6, 27]] for i in range(1500)]); tl = tv[keep]; tl_f = np.concatenate([np.array([(0, 1, 3), (1, 2, 3), (2, 0, 3)]) + 4 * i for i in range(1500)]); (bv, bf), tips = R.crown(); q = noise(bv, 1.5, 3, 3); bc = mixc((.10, .10, .055), (.25, .24, .17), np.clip(.5 + .5 * q, 0, 1)); tk = Piece(P, F, c, 0, .82, low=(G.reshape(-1, 3), G2(len(R_), len(C_) + 1), lu), grain=(9., .35)); tk.rv = .82 - .55 * wet
    lo, lv = whole_tree("Rubberheart", out + "/Rubberheart", [tk, Piece(tv, tf, tc, 0, .6, low=(tl, tl_f))], (bv, bf), bc, tips, "palm", 1.15, 4096, .80); sh = [R.trunk([1. if i % 3 == h else 0. for i in range(len(R.KNOTS))], n, m)[0].reshape(n, m, 3)[R_][:, np.r_[C_, 0]].reshape(-1, 3) for h in range(3)]; V0 = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", V0); V0 = V0.reshape(-1, 3); d, j = cKDTree(G.reshape(-1, 3)).query(V0); on = d < 1e-4; lo.shape_key_add(name="Basis")
    for h in range(3): k = lo.shape_key_add(name="Beat%d" % (h + 1)); X = V0.copy(); X[on] = sh[h][j[on]]; k.data.foreach_set("co", X.astype(np.float32).ravel()); k.value = 0
    ar = skeleton("RubberheartRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(V0))); lv.parent = ar; lv.vertex_groups.new(name="root").add(range(len(lv.data.vertices)), 1., "REPLACE"); md = lv.modifiers.new("Armature", "ARMATURE"); md.object = ar; fbx(out + "/Rubberheart/SK_Rubberheart.fbx", [ar, lo, lv])
def books(out):
    import books_of_bark as K; bpy.ops.wm.read_factory_settings(use_empty=True); n, m = 1150, 1150; P, F, c = K.bole(n, m); z = P[:, 2].reshape(n, m)[:, 0]; R_ = np.unique(np.r_[np.linspace(0, 300, 30), np.linspace(300, n - 1, 40)].astype(int)); C_ = np.arange(0, m, 16); G = P.reshape(n, m, 3)[R_][:, np.r_[C_, 0]]; a, b = np.meshgrid(z[R_], np.r_[C_, m] / m, indexing="ij"); hh = (a - a.min()) / np.ptp(a); lu = np.c_[(b * .98 + .01).ravel() * .5, (hh ** .75 * .98 + .01).ravel()]; ink = K.tunnels(40, 1000); L_, Hv, Hf, Hc, Lv, Lf, Lu, o, ho = [], [], [], [], [], [], [], 0, 0; g = np.random.default_rng(2); cnt = sum(q[3] for q in K.BOOKS); cols = 11; rows = int(np.ceil(cnt / cols)); idx = 0; nu, nv = 74, 92; gust = []; tiles = []
    from scipy.ndimage import map_coordinates; art = [K.tunnels(40 + i, 1000) for i in range(3)]
    for i, (h, th, tall, pg, op) in enumerate(K.BOOKS):
        v, f, col = K.book(i + 1, h, th, tall, pg, op); vg = K.book(i + 1, h, th, tall, pg, op, 1.)[0]; ik = K.INK[i + 1]; per = 2 * nu * nv
        for p in range(pg):
            s = slice(p * per, p * per + nu * nv); pv, pc, pk = v[s], col[s], ik[s]; t = (pk[:, 0] * 3) % 1; w = np.clip((pk[:, 0] * 3).astype(int), 0, 2)[0]; r_ = [0, 14, 30, 48, 62, 73]; c_ = [0, 18, 37, 55, 73, 91]; Gp = pv.reshape(nu, nv, 3)[r_][:, c_].reshape(-1, 3); gust.append(vg[s].reshape(nu, nv, 3)[r_][:, c_].reshape(-1, 3)); a_, b_ = np.meshgrid(np.array(r_) / 73, np.array(c_) / 91, indexing="ij"); cx, cy = idx % cols, idx // cols; idx += 1; Lv.append(Gp); Lf.append(grid_(6, 6) + o); o += 36; Lu.append(np.c_[.5 + (cx + .03 + .94 * a_.ravel()) / cols * .5, (cy + .03 + .94 * b_.ravel()) / rows])
            Hv.append(pv); Hf.append(grid_(nu, nv) + ho); Hc.append(pc); ho += len(pv); tiles.append((cx, cy, t.reshape(nu, nv), pk[:, 1].reshape(nu, nv), pk[:, 2].reshape(nu, nv), w))
    (bv, bf), tips = K.crown(11); sc = np.array([1, 1, .80]); bv = bv * sc; tips = [(t * sc, d, l) for t, d, l in tips]; bc = mixc((.22, .20, .165), (.42, .40, .35), np.clip(.5 + .5 * noise(bv, 2, 3, 3), 0, 1)); PG = Piece(np.concatenate(Hv), np.concatenate(Hf), np.concatenate(Hc), 0, .58, low=(np.concatenate(Lv), np.concatenate(Lf), np.concatenate(Lu))); print("pages", idx, flush=True)
    def beetles(im):
        X = im.shape[0]
        for cx, cy, t, tv_, on, w in tiles:
            x0, x1, y0, y1 = int((.5 + (cx + .03) / cols * .5) * X), int((.5 + (cx + .97) / cols * .5) * X), int((1 - (cy + .97) / rows * .86) * X), int((1 - (cy + .03) / rows * .86) * X); a_, b_ = np.meshgrid(np.linspace(0, nv - 1, y1 - y0)[::-1], np.linspace(0, nu - 1, x1 - x0), indexing="ij"); g_ = lambda M: map_coordinates(M, [b_, a_], order=1); k = map_coordinates(art[w], [(1 - g_(tv_)) * 999, g_(t) * 999], order=1) * g_(on); im[y0:y1, x0:x1] = im[y0:y1, x0:x1] * (1 - k[..., None]) + np.array([.055, .028, .016]) * k[..., None]
        return im
    lo, lv = whole_tree("Books_of_bark", out + "/Books_of_bark", [Piece(P, F, c, 0, .62, low=(G.reshape(-1, 3), G2(len(R_), len(C_) + 1), lu)), PG], (bv, bf), bc, tips, "fig", .95, 4096, .86, beetles); V0 = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", V0); V0 = V0.reshape(-1, 3); d, j = cKDTree(np.concatenate(Lv)).query(V0); on = d < 1e-5; lo.shape_key_add(name="Basis"); k = lo.shape_key_add(name="Gust"); X = V0.copy(); X[on] = np.concatenate(gust)[j[on]]; k.data.foreach_set("co", X.astype(np.float32).ravel()); k.value = 0
    ar = skeleton("BooksRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(V0))); lv.parent = ar; lv.vertex_groups.new(name="root").add(range(len(lv.data.vertices)), 1., "REPLACE"); md = lv.modifiers.new("Armature", "ARMATURE"); md.object = ar; fbx(out + "/Books_of_bark/SK_Books_of_bark.fbx", [ar, lo, lv])
def grid_(n, m): i = np.arange(n * m).reshape(n, m); return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
if __name__ == "__main__": globals()[sys.argv[1]](sys.argv[2].rstrip("/"))
