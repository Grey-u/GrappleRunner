"""
game.py  -  turns a finished animal into a light version for the headset.
1. A low skin (about 9,000 triangles) is laid over the sculpt.   2. Every short hair is painted into one picture, in its own colour, lying the way it grew.
3. Only the long hairs stay as real shapes: flat cards with strands painted on them.   4. Same skeleton and moves. Out: FBX, pictures, and a Blender file to look at.
Run: python3 game.py <key> <move,move> <out folder> [triangles] [texture size]
"""
from rig import *; import species_first as SF, rig as RG, cv2, shutil
from outdoors import set_outdoors, photo, ready
def mesh_of(o):
    me = o.data; me.calc_loop_triangles(); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); f = np.empty(len(me.loop_triangles) * 3, np.int32); me.loop_triangles.foreach_get("vertices", f); v = v.reshape(-1, 3); a = me.attributes.get("Col")
    if a: c = np.empty(len(v) * 4, np.float32); a.data.foreach_get("color", c); c = c.reshape(-1, 4)[:, :3]
    else: c = np.tile(A(me.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value[:3]), (len(v), 1))
    return v, f.reshape(-1, 3), c
def reduce(o, tris):
    me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles)
    if n > tris: m = o.modifiers.new("d", "DECIMATE"); m.ratio = tris / n; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="d")
    return o
def low_parts(b, tris):
    """Skin from one clean pass over the clay (no seam at the neck), denser on the head; then small copies of the eyes, ears, claws and so on."""
    C, hs, hd = b.C, b.S["hs"], b.hd; hi = b.v; lo_, hi_ = hi.min(0) - .03 * hs, hi.max(0) + .03 * hs; v, f = C.skin(lo_, hi_, .0105 * hs); v = smooth(v, f, 6)
    if hasattr(b, "relief"): N = C.normal(v); v = v + N * b.relief(v, N)[:, None]
    P = [reduce(add("Skin", v, f, mat("g")), tris)]; bud = dict(EyeLid=360, Eye=120, Ear=420, Tusks=80, Claws=700, Hooves=400, SoftPlates=5200, Horns=160, EarLeaf=1400)
    for o in b.keep:
        k = o.name.split(".")[0]
        if k in ("Skin", "Cornea"): continue
        v, f, c = mesh_of(o); P.append(reduce(add(k, v, f, mat("g")), bud.get(k, 400)))
    return P
def main(key, moves, out, tris=9000, tex=2048, hairs=1.):
    os.makedirs(out, exist_ok=True); cls = [c for c in SF.ALL if c.key == key][0]; bpy.ops.wm.read_factory_settings(use_empty=True); b = cls(); b.HAIRS = int(b.HAIRS * hairs); keepX = {}
    mk = b.pelt.make; b.pelt.make = lambda m: sum(len(x) for x in b.pelt.X)                    # keep the hairs as numbers, do not build them
    b.build(); hs = b.S["hs"]; name = b.name.replace(" ", "_").replace("-", "_"); high = [mesh_of(o) for o in b.keep if not o.name.startswith("Cornea")]; hv, hc = np.concatenate([q[0] for q in high]), np.concatenate([q[2] for q in high]); parts = low_parts(b, tris); kinds = [o.name.split(".")[0] for o in parts]
    old = list(b.keep); vs, fs, tag, n = [], [], [], 0
    for i, o in enumerate(parts): v, f, _ = mesh_of(o); vs.append(v); fs.append(f + n); tag.append(np.full(len(v), i)); n += len(v)
    v, f, tag = np.concatenate(vs), np.concatenate(fs), np.concatenate(tag); [bpy.data.objects.remove(o) for o in old + parts]; low = add(name, v, f, mat("Body")); me = low.data
    bpy.context.view_layer.objects.active = low; low.select_set(True); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=np.radians(72), island_margin=.0035, scale_to_bounds=False); bpy.ops.object.mode_set(mode="OBJECT")
    uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2); f = np.empty(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", f); f = f.reshape(-1, 3); v = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); vk = tag; tag = vk[f[:, 0]]                                      # Blender drops empty triangles, so read the pieces back from the points
    px = uv * tex; px[..., 1] = tex - px[..., 1]
    # which piece of the picture belongs to which island
    from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import connected_components
    key_ = np.round(np.concatenate([v[f].reshape(-1, 3) * 1e4, uv.reshape(-1, 2) * 1e4], 1)).astype(np.int64); _, inv = np.unique(key_, axis=0, return_inverse=True); g = inv.reshape(-1, 3); k = inv.max() + 1; _, lab = connected_components(csr_matrix((np.ones(len(g) * 2), (np.r_[g[:, 0], g[:, 1]], np.r_[g[:, 1], g[:, 2]])), (k, k)), False); isl = lab[g[:, 0]]; tid = np.full((tex, tex), -1, np.int32); sub = 16
    for i in range(len(f)): cv2.fillConvexPoly(tid, np.round(px[i] * sub).astype(np.int32), int(i), shift=4)
    yy, xx = np.nonzero(tid >= 0); t = tid[yy, xx]; q = px[t]; p = np.c_[xx + .5, yy + .5]; e0, e1, w = q[:, 1] - q[:, 0], q[:, 2] - q[:, 0], p - q[:, 0]; den = e0[:, 0] * e1[:, 1] - e0[:, 1] * e1[:, 0]; den = np.where(np.abs(den) < 1e-9, 1e-9, den); l1 = (w[:, 0] * e1[:, 1] - w[:, 1] * e1[:, 0]) / den; l2 = (e0[:, 0] * w[:, 1] - e0[:, 1] * w[:, 0]) / den; L = np.clip(np.c_[1 - l1 - l2, l1, l2], 0, 1); L /= L.sum(1, keepdims=True); P = (v[f[t]] * L[..., None]).sum(1); d, j = cKDTree(hv).query(P, 3, workers=2); ww = 1 / (d + 1e-5); base = (hc[j] * (ww / ww.sum(1, keepdims=True))[..., None]).sum(1)
    img = np.zeros((tex, tex, 3), np.float32); img[yy, xx] = base; hgt = np.zeros((tex, tex), np.float32); hgt[yy, xx] = .25; rough = np.full((tex, tex), .62, np.float32); small = np.isin(tag[t], [i for i, q_ in enumerate(kinds) if q_ in ("Eye",)]); rough[yy[small], xx[small]] = .08
    for i, q_ in enumerate(kinds):
        s_ = tag[t] == i; rough[yy[s_], xx[s_]] = dict(Eye=.08, EyeLid=.45, Tusks=.32, Claws=.42, Hooves=.42, SoftPlates=.16, EarLeaf=.45).get(q_, .62)
    # paint every hair: root found on the low skin, direction carried into the picture
    ct = cKDTree(v[f].mean(1)); furry = np.isin(tag, [i for i, q_ in enumerate(kinds) if q_ in ("Skin", "Ear", "EyeLid")]); r = np.random.default_rng(0); sc = np.median(np.linalg.norm(px[:, 1] - px[:, 0], axis=1) / (np.linalg.norm(v[f[:, 1]] - v[f[:, 0]], axis=1) + 1e-9)); long_X, long_C, painted = [], [], 0; print("picture scale %.0f px per metre" % sc, flush=True)
    for X, Cc, Rr in zip(b.pelt.X, b.pelt.C, b.pelt.R):
        ln = np.linalg.norm(np.diff(X, axis=1), axis=2).sum(1); lg = ln > .052 * hs; long_X.append((X[lg][:, np.linspace(0, X.shape[1] - 1, 6).round().astype(int)])); long_C.append(Cc[lg]); X, Cc = X[~lg], Cc[~lg]
        if not len(X): continue
        R0 = X[:, 0]; cand = ct.query(R0, 5, workers=2)[1]; best = np.full(len(R0), 9.); pick = np.zeros(len(R0), int); bc = np.zeros((len(R0), 2))
        for c in range(5):
            tr = v[f[cand[:, c]]]; a0, a1, w = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0], R0 - tr[:, 0]; d00, d01, d11, d20, d21 = [(a_ * b_).sum(1) for a_, b_ in ((a0, a0), (a0, a1), (a1, a1), (w, a0), (w, a1))]; dn = d00 * d11 - d01 ** 2 + 1e-20; u1, u2 = (d11 * d20 - d01 * d21) / dn, (d00 * d21 - d01 * d20) / dn; bad = np.maximum(0, np.maximum(-u1, np.maximum(-u2, u1 + u2 - 1))); dist = np.linalg.norm(w - a0 * u1[:, None] - a1 * u2[:, None], axis=1) + bad * .05 + (~furry[cand[:, c]]) * 1.; k = dist < best; best[k] = dist[k]; pick[k] = cand[k, c]; bc[k] = np.c_[u1, u2][k]
        ok = best < .5; X, Cc, pick, bc = X[ok], Cc[ok], pick[ok], bc[ok]; tr, pt = v[f[pick]], px[pick]; a0, a1 = tr[:, 1] - tr[:, 0], tr[:, 2] - tr[:, 0]; dv = X[:, -1] - X[:, 0]; d00, d01, d11, d20, d21 = [(a_ * b_).sum(1) for a_, b_ in ((a0, a0), (a0, a1), (a1, a1), (dv, a0), (dv, a1))]; dn = d00 * d11 - d01 ** 2 + 1e-20; g1, g2 = (d11 * d20 - d01 * d21) / dn, (d00 * d21 - d01 * d20) / dn; E0, E1 = pt[:, 1] - pt[:, 0], pt[:, 2] - pt[:, 0]; A0 = pt[:, 0] + E0 * bc[:, :1] + E1 * bc[:, 1:]; D = E0 * g1[:, None] + E1 * g2[:, None]; m = np.linalg.norm(D, axis=1, keepdims=True); D = D / (m + 1e-9) * np.minimum(m, 60); order = r.permutation(len(X)); lay = r.uniform(.55, 1.12, len(X)); s0, s1 = np.round(A0 * 16).astype(np.int32), np.round((A0 + D) * 16).astype(np.int32); ii = isl[pick]
        for q_ in order:
            a_, b_ = s0[q_], s1[q_]; x0, x1, y0, y1 = min(a_[0], b_[0]) // 16 - 1, max(a_[0], b_[0]) // 16 + 2, min(a_[1], b_[1]) // 16 - 1, max(a_[1], b_[1]) // 16 + 2
            if x0 < 0 or y0 < 0 or x1 >= tex or y1 >= tex: continue
            y, x = int(A0[q_, 1] + D[q_, 1]), int(A0[q_, 0] + D[q_, 0]); tt = tid[min(max(y, 0), tex - 1), min(max(x, 0), tex - 1)]
            if tt < 0 or isl[tt] != ii[q_]: continue                                       # never paint across onto another island
            c = Cc[q_] * lay[q_] ** 1.6; cv2.line(img, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), (float(c[0]), float(c[1]), float(c[2])), 1, cv2.LINE_AA, 4); cv2.line(hgt, (int(a_[0]), int(a_[1])), (int(b_[0]), int(b_[1])), float(lay[q_]), 1, cv2.LINE_AA, 4); painted += 1
    mask = tid < 0; idx = None
    from scipy.ndimage import distance_transform_edt
    _, (iy, ix) = distance_transform_edt(mask, return_indices=True); img, hgt, rough = img[iy, ix], hgt[iy, ix], rough[iy, ix]; hs_ = cv2.GaussianBlur(hgt, (0, 0), .8); gx, gy = np.gradient(hs_, axis=1), np.gradient(hs_, axis=0); nz = np.dstack([-gx * 1.6, gy * 1.6, np.ones_like(gx)]); nz /= np.linalg.norm(nz, axis=2, keepdims=True); srgb = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); ao = np.clip(.72 + .40 * hs_, 0, 1)
    img = np.clip(img * ao[..., None] * A([1.05, 1.24, 1.30]), 0, 1);                       # painted hair looks a little redder than real hair, so lift green and blue
    F = lambda n_: "%s/T_%s_%s.png" % (out, name, n_); cv2.imwrite(F("Color"), (np.clip(srgb(img), 0, 1)[..., ::-1] * 255).astype(np.uint8)); cv2.imwrite(F("Normal"), ((nz * .5 + .5)[..., ::-1] * 255).astype(np.uint8)); cv2.imwrite(F("Rough"), (rough * 255).astype(np.uint8)); print("painted", painted, "hairs", flush=True)
    # hair cards for the long hairs: one card stands for a small lock
    LX, LC = np.concatenate(long_X), np.concatenate(long_C); keep = min(len(LX), int(b.S.get("cards", 2100))); keep = keep if keep > 60 else 0; pick = r.choice(len(LX), keep, replace=False) if len(LX) else np.zeros(0, int); cards = None
    if keep:
        X, Cc = LX[pick], LC[pick]; T = X[:, -1] - X[:, 0]; T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9; Nn = b.C.normal(X[:, 0]); W = np.cross(T, Nn); W /= np.linalg.norm(W, axis=1, keepdims=True) + 1e-9; an = r.uniform(-.7, .7, keep)[:, None]; W = W * np.cos(an) + np.cross(T, W) * np.sin(an); ln = np.linalg.norm(T, axis=1); wd = .0125 * hs * r.uniform(.7, 1.3, keep); s = np.linspace(0, 1, 4); Xi = X[:, [0, 2, 3, 5]]; prof = A([.55, 1., .95, .75]); L_ = Xi - W[:, None] * (wd[:, None] * prof)[..., None]; R_ = Xi + W[:, None] * (wd[:, None] * prof)[..., None]; V_ = np.stack([L_, R_], 2).reshape(-1, 3); o_ = np.arange(keep)[:, None] * 8; quad = np.concatenate([np.c_[2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2] for k in range(3)]); F_ = (o_[:, None] + quad[None]).reshape(-1, 4)
        lum = Cc @ A([.3, .6, .1]); red = Cc[:, 0] / (Cc.mean(1) + 1e-6); cls_ = np.where(lum < .05, 0, np.where(lum < .22, 1, np.where((lum < .45) & (red > 1.35), 2, 3))); pal = [Cc[cls_ == k].mean(0) if (cls_ == k).any() else A([.2, .2, .2]) for k in range(4)]; S_ = 1024; atl = np.zeros((S_, S_, 4), np.float32)
        for k in range(4):
            x0 = k * 256; atl[:, x0:x0 + 256, :3] = pal[k]
            for h in range(30): xa = x0 + 128 + r.uniform(-72, 72); xb = x0 + 128 + (xa - x0 - 128) * r.uniform(.5, 1.7) + r.normal(0, 20); y1 = r.uniform(.45, 1) ** .8 * S_; pts = np.round(np.c_[np.interp(np.linspace(0, 1, 9), [0, .5, 1], [xa, (xa + xb) / 2 + r.normal(0, 14), xb]).clip(x0 + 6, x0 + 249), np.linspace(0, y1, 9)] * 16).astype(np.int32); c = pal[k] * r.uniform(.55, 1.3); m_ = np.zeros((S_, S_), np.float32); cv2.polylines(m_, [pts.reshape(-1, 1, 2)], False, 1., 3 if h % 3 else 2, cv2.LINE_AA, 4); atl[..., :3] = atl[..., :3] * (1 - m_[..., None]) + c * m_[..., None]; atl[..., 3] = np.maximum(atl[..., 3], m_)
        cv2.imwrite(F("Hair"), (np.clip(np.dstack([srgb(atl[..., :3])[..., ::-1], atl[..., 3]]), 0, 1) * 255).astype(np.uint8)); cards = add(name + "_Hair", V_, F_, mat("Hair")); U = np.stack([(cls_[:, None, None] + A([.04, .96])[None, None] + 0 * s[None, :, None]) / 4, np.broadcast_to((1 - s)[None, :, None], (keep, 4, 2))], -1).reshape(-1, 2); lp = np.empty(len(cards.data.loops), np.int32); cards.data.loops.foreach_get("vertex_index", lp); cards.data.uv_layers.new(name="UVMap").data.foreach_set("uv", U[lp].astype(np.float32).ravel())
    def pic(p, data=False): i = bpy.data.images.load(p); i.colorspace_settings.name = "Non-Color" if data else "sRGB"; i.pack(); return i
    M = low.data.materials[0]; T_ = M.node_tree; B_ = T_.nodes["Principled BSDF"]; q = lambda p, d=False: (lambda n_: (setattr(n_, "image", pic(p, d)), n_)[1])(T_.nodes.new("ShaderNodeTexImage")); T_.links.new(q(F("Color")).outputs[0], B_.inputs["Base Color"]); T_.links.new(q(F("Rough"), True).outputs[0], B_.inputs["Roughness"]); nm = T_.nodes.new("ShaderNodeNormalMap"); T_.links.new(q(F("Normal"), True).outputs[0], nm.inputs["Color"]); T_.links.new(nm.outputs[0], B_.inputs["Normal"]); B_.inputs["Specular IOR Level"].default_value = .35
    if cards: M = cards.data.materials[0]; T_ = M.node_tree; B_ = T_.nodes["Principled BSDF"]; h = q(F("Hair")); T_.links.new(h.outputs[0], B_.inputs["Base Color"]); T_.links.new(h.outputs[1], B_.inputs["Alpha"]); B_.inputs["Roughness"].default_value = .6; B_.inputs["Specular IOR Level"].default_value = .2
    # skeleton: at most four bones for each point
    ob = armature(b); BN, W0 = weights(b, b.v, .075 * hs); tk = cKDTree(b.v); names = BN + ["ear.L", "eartip.L", "ear.R", "eartip.R"]
    def skin(o, kind_v=None):
        me = o.data; V_ = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", V_); V_ = V_.reshape(-1, 3); W = np.zeros((len(V_), len(names)), np.float32); W[:, :len(BN)] = W0[tk.query(V_)[1]]
        if kind_v is not None:
            hard = np.isin(kind_v, [i for i, q_ in enumerate(kinds) if q_ in ("Eye", "EyeLid", "Tusks", "Claws", "Hooves", "Horns")]); W[hard] = np.eye(len(names), dtype=np.float32)[W[hard].argmax(1)]; hd_ = np.isin(kind_v, [i for i, q_ in enumerate(kinds) if q_ in ("Eye", "EyeLid", "Tusks", "Horns")]); W[hd_] = 0; W[hd_, names.index("head")] = 1
        if hasattr(b, "earline"):
            for i, c in enumerate(b.earline):
                d, k = cKDTree(c).query(V_); t = k / (len(c) - 1); on = (np.isin(kind_v, [i_ for i_, q_ in enumerate(kinds) if q_.startswith("Ear")]) & (np.sign(V_[:, 0]) == (-1, 1)[i])) if kind_v is not None else (d < .075 * hs) & (t > .30); sd = "RL"[i]; W[on] = 0; W[on, names.index("ear." + sd)] = 1 - ss(.35, .65, t[on]); W[on, names.index("eartip." + sd)] = ss(.35, .65, t[on])
        if kind_v is None: root = np.arange(len(V_)) // 8 * 8; W = W[root]
        th = np.sort(W, 1)[:, -4][:, None]; W = np.where(W >= th, W, 0); W /= W.sum(1, keepdims=True); bind(o, ob, names, W)
    skin(low, vk); tr_n = len(f) + (len(cards.data.polygons) * 2 if cards else 0)
    if cards: skin(cards)
    print("GAME", name, "triangles", tr_n, "body", len(f), "cards", keep, "bones", len(ob.data.bones), "materials", 1 + bool(cards), flush=True)
    H = limbs(b, ob); base_ = {o: o.matrix_world.copy() for o in H.values()}; S = bpy.context.scene; S.render.fps = 30; acts = []
    for mv in moves:
        for o, m in base_.items(): o.matrix_world = m
        for o in [ob, *H.values()]: o.animation_data_create(); o.animation_data.action = None
        ob.animation_data.action = bpy.data.actions.new("tmp_" + mv); D = getattr(RG, mv)(b, ob, H); N = int(ob.animation_data.action.frame_range[1]); src = ob.animation_data.action
        bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True); bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode="POSE"); bpy.ops.pose.select_all(action="SELECT"); bpy.ops.nla.bake(frame_start=1, frame_end=N, only_selected=True, visual_keying=True, clear_constraints=False, use_current_action=False, bake_types={"POSE"}); bpy.ops.object.mode_set(mode="OBJECT"); a_ = ob.animation_data.action; a_.name = mv.capitalize(); a_.use_fake_user = True; acts.append((a_, N)); ob.animation_data.action = None
        if src != a_: bpy.data.actions.remove(src)
    for p_ in ob.pose.bones: [p_.constraints.remove(c) for c in list(p_.constraints)]
    for o in H.values(): bpy.data.objects.remove(o)
    for a_ in [a for a in bpy.data.actions if a not in [x[0] for x in acts]]: bpy.data.actions.remove(a_)
    ob.animation_data.action = acts[0][0]; S.frame_start, S.frame_end = 1, acts[0][1]; S.frame_set(1); bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in (ob, low, cards) if o]; fx = "%s/SK_%s.fbx" % (out, name); bpy.ops.export_scene.fbx(filepath=fx, use_selection=True, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False, bake_anim_simplify_factor=.2, mesh_smooth_type="FACE", path_mode="STRIP", apply_scale_options="FBX_SCALE_NONE"); set_outdoors(seed=2, lite=True, amp=0., sun=(47, 40)); ready(); bpy.ops.wm.save_as_mainfile(filepath="%s/%s_game.blend" % (out, name), compress=True); print("files", sorted((x, os.path.getsize(out + "/" + x) >> 10) for x in os.listdir(out)), flush=True)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2].split(","), sys.argv[3], *(int(x) for x in sys.argv[4:6]))
