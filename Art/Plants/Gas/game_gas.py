"""
game_gas.py  -  light versions of the Sighcap and the Hangwell for VR, with their movement kept as morph targets.
Run: python3 game_gas.py <folder>      Makes <folder>/Sighcap and <folder>/Hangwell: SK_*.fbx plus pictures.
  Sighcap morphs:   Slack (empty and wrinkled), Open (lips open, sighing)       Hangwell morphs: Half, Dry
  Pictures: Full_Color (its alpha is where the gas glows), Full_Normal, Slack/Dry_Color, Slack/Dry_Normal. Small parts are painted on their corners (vertex colour).
"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from hangwell import *; import cv2
SZ = 1024
def srgb(c): c = np.clip(c, 0, 1); return np.where(c <= .0031308, c * 12.92, 1.055 * c ** (1 / 2.4) - .055)
def big(X, n, m):
    """Grid values -> a square picture. The last column wraps round to the first."""
    X = X.reshape(n, m, -1).astype(np.float32); X = np.concatenate([X, X[:, :1]], 1); mx, my = np.meshgrid(np.linspace(0, m, SZ, dtype=np.float32), np.linspace(0, n - 1, SZ, dtype=np.float32)); out = cv2.remap(X, mx, my, cv2.INTER_CUBIC if X.shape[2] <= 4 else cv2.INTER_LINEAR); return out.reshape(SZ, SZ, -1)
def save(path, im): im = np.round(np.clip(im, 0, 1) * 255).astype(np.uint8)[::-1]; cv2.imwrite(path, im[..., [2, 1, 0, 3]] if im.shape[2] == 4 else im[..., ::-1])
def low(P, F, n, m, R_, C_):
    """Picks a few rows and columns of the grid."""
    G = P.reshape(n, m, 3)[R_][:, np.r_[C_, 0]]; a, b = G.shape[:2]; i = np.arange(a * b).reshape(a, b); q = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); uv = np.stack(np.meshgrid(np.r_[C_, m] / m, np.asarray(R_) / (n - 1)), -1).reshape(-1, 2); return G.reshape(-1, 3), q, uv, (a, b)
def pictures(folder, key, P, F, c, gl, n, m, R_, C_):
    """Colour straight from the paint; the bump picture is the fine skin measured against the light one."""
    L, q, uv, (a, b) = low(P, F, n, m, R_, C_); Nh = vnorm(P, F); rad = P - P.reshape(n, m, 3).mean(1).repeat(m, 0)
    if (Nh * rad).sum() < 0: Nh = -Nh
    Nl = vnorm(L, q).reshape(a, b, 3); e = Nl[:, 0] + Nl[:, -1]; Nl[:, 0] = Nl[:, -1] = e
    if (Nl.reshape(-1, 3) * (L - L.reshape(a, b, 3).mean(1).repeat(b, 0))).sum() < 0: Nl = -Nl
    fr, fc = np.interp(np.linspace(0, n - 1, SZ), R_, np.arange(a)), np.interp(np.linspace(0, m, SZ), np.r_[C_, m], np.arange(b)); mx, my = np.meshgrid(fc.astype(np.float32), fr.astype(np.float32)); up = lambda X: cv2.remap(X.reshape(a, b, 3).astype(np.float32), mx, my, cv2.INTER_LINEAR); Lp, Nn = up(L), up(Nl); un = lambda X: X / (np.linalg.norm(X, axis=2, keepdims=True) + 1e-9); Nn = un(Nn); T = np.gradient(Lp, axis=1); T = un(T - (T * Nn).sum(2, keepdims=True) * Nn); B = np.gradient(Lp, axis=0); B = un(B - (B * Nn).sum(2, keepdims=True) * Nn - (B * T).sum(2, keepdims=True) * T); H = un(big(Nh, n, m)); nm = np.stack([(H * T).sum(2), (H * B).sum(2), (H * Nn).sum(2)], 2); nm[..., 2] = np.maximum(nm[..., 2], .15); nm = un(nm); save(folder + "_%s_Normal.png" % key, nm * .5 + .5); col = srgb(big(c, n, m)); save(folder + "_%s_Color.png" % key, np.concatenate([col, np.clip(big(gl[:, None], n, m), 0, 1)], 2) if gl is not None else col); return L, q, uv
def body(name, meshes, shapes, mats_):
    """meshes = [(points, faces, uv or None, colour or None)]; shapes = {morph: [points of each mesh]}. One object, one bone."""
    V_, F_, UV, C_, M_, o = [], [], [], [], [], 0
    for k, (v, f, uv, c) in enumerate(meshes):
        f = np.c_[f, f[:, -1]] if f.shape[1] == 3 else f; V_.append(v); F_.append(f + o); UV.append(uv if uv is not None else np.zeros((len(v), 2))); C_.append(c if c is not None else np.ones((len(v), 3))); M_.append(np.full(len(f), 0 if uv is not None else 1)); o += len(v)
    V_, F_, UV, C_, M_ = map(np.concatenate, (V_, F_, UV, C_, M_)); me = bpy.data.meshes.new(name); faces = [list(dict.fromkeys(q)) for q in F_.tolist()]; keep = [i for i, q in enumerate(faces) if len(q) > 2]; me.from_pydata(V_.tolist(), [], [faces[i] for i in keep]); me.polygons.foreach_set("material_index", M_[keep].astype(np.int32)); me.polygons.foreach_set("use_smooth", np.ones(len(keep), bool)); li = np.zeros(len(me.loops), np.int32); me.loops.foreach_get("vertex_index", li); u = me.uv_layers.new(name="UV"); u.data.foreach_set("uv", UV[li].astype(np.float32).ravel()); a = me.color_attributes.new("Col", "BYTE_COLOR", "CORNER"); a.data.foreach_set("color", np.c_[C_[li], np.ones(len(li))].astype(np.float32).ravel()); ob = bpy.data.objects.new("SK_" + name, me); bpy.context.scene.collection.objects.link(ob); [me.materials.append(m) for m in mats_]; ob.shape_key_add(name="Basis")
    for nm, L in shapes.items(): k = ob.shape_key_add(name=nm); k.data.foreach_set("co", np.concatenate(L).astype(np.float32).ravel()); k.value = 0
    ar = bpy.data.objects.new(name, bpy.data.armatures.new(name)); bpy.context.scene.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); b = ar.data.edit_bones.new("root"); b.head, b.tail = (0, 0, 0), (0, 0, .2); bpy.ops.object.mode_set(mode="OBJECT"); g = ob.vertex_groups.new(name="root"); g.add(range(len(V_)), 1., "REPLACE"); ob.parent = ar; md = ob.modifiers.new("Armature", "ARMATURE"); md.object = ar; return ar, ob
def write(folder, name, ar, ob):
    bpy.ops.object.select_all(action="DESELECT"); ar.select_set(True); ob.select_set(True); bpy.context.view_layer.objects.active = ar; bpy.ops.export_scene.fbx(filepath=folder + "SK_%s.fbx" % name, use_selection=True, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, bake_anim=False, use_mesh_modifiers=False, mesh_smooth_type="FACE", colors_type="SRGB", use_tspace=True); ob.data.calc_loop_triangles(); print(name, "triangles", len(ob.data.loop_triangles), "morphs", [k.name for k in ob.data.shape_keys.key_blocks][1:], flush=True)
def thin(v, f, c, target):
    """Fewer triangles for the small parts, keeping their colour."""
    import bmesh; me = bpy.data.meshes.new("t"); me.from_pydata(v.tolist(), [], [list(dict.fromkeys(q)) for q in f.tolist()]); ob = bpy.data.objects.new("t", me); bpy.context.scene.collection.objects.link(ob); d = ob.modifiers.new("d", "DECIMATE"); me.calc_loop_triangles(); d.ratio = min(1., target / len(me.loop_triangles)); ev = ob.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh(); ev.calc_loop_triangles(); V_ = np.array([q.co for q in ev.vertices]); F = np.array([q.vertices for q in ev.loop_triangles]); bpy.data.objects.remove(ob); return V_, F, c[cKDTree(v).query(V_)[1]]
if __name__ == "__main__":
    out = sys.argv[1].rstrip("/") + "/"; bpy.ops.wm.read_factory_settings(use_empty=True); m1, m2 = bpy.data.materials.new("Skin"), bpy.data.materials.new("Parts")
    # ---- Sighcap, life size (74 cm wide)
    d = out + "Sighcap/"; os.makedirs(d, exist_ok=True); R = .37; n, m = 330, 560; R_ = np.unique(np.r_[0, 8, 15, 21, 26, 31, 37, 44, 52, 60, np.linspace(66, 329, 23).astype(int)]); C_ = np.arange(0, m, 14); st = {k: sac(1, R, *a) for k, a in dict(Full=(1., 0.), Slack=(.12, 0.), Open=(1., 1.)).items()}; L, q, uv = pictures(d + "T_Sighcap", "Full", *st["Full"], n, m, R_, C_); S1, _, _ = pictures(d + "T_Sighcap", "Slack", st["Slack"][0], st["Slack"][1], st["Slack"][2], None, n, m, R_, C_); O1 = low(st["Open"][0], None, n, m, R_, C_)[0]
    # the toes were made to lie on a trunk; here they lie on level ground so they fit any ledge
    keep = globals()["log_top"]; import sighcap; sighcap.log_top = lambda x, y: np.zeros(np.shape(np.asarray(x, float) + np.asarray(y, float))); sighcap.LOG_R = 50.; tv, tf, tc = sighcap.toes(1, R, A([0, 0, -.13 * R]), 1.); sighcap.log_top = keep; tv, tf, tc = thin(tv, tf, np.clip(tc, 0, 1), 3200); up = A([0, 0, -.13 * R]); ar, ob = body("Sighcap", [(L + up, q, uv, None), (tv + up, tf, None, tc)], dict(Slack=[S1 + up, tv + up], Open=[O1 + up, tv + up]), (m1, m2)); write(d, "Sighcap", ar, ob); [bpy.data.objects.remove(o) for o in (ob, ar)]
    # ---- Hangwell, 1.2 m long, hanging point at the top of its stem
    d = out + "Hangwell/"; os.makedirs(d, exist_ok=True); H = 1.22; n = m = 420; R_ = np.unique(np.r_[0, 4, 12, 24, np.linspace(38, 419, 30).astype(int)]); C_ = np.arange(0, m, 12); ms = [None] * 5; P = {k: parts((0, 0, 0), H, f, 1, ms, 0.)[0] for k, f in dict(Full=1., Half=.5, Dry=0.).items()}; by = lambda k, nm: [q for q in P[k] if q[0] == nm][0]; sk = {k: by(k, "Hangwell") for k in P}; L, q, uv = pictures(d + "T_Hangwell", "Full", sk["Full"][1], sk["Full"][2], sk["Full"][4], sk["Full"][5]["Glow"], n, m, R_, C_); D1, _, _ = pictures(d + "T_Hangwell", "Dry", sk["Dry"][1], sk["Dry"][2], sk["Dry"][4], None, n, m, R_, C_); H1 = low(sk["Half"][1], None, n, m, R_, C_)[0]; meshes = [(L, q, uv, None)]; half, dry = [H1], [D1]
    for nm, tgt in (("HangwellLip", 6500), ("HangwellLid", 900), ("HangwellFringe", 2600), ("HangwellTendril", 900)):
        a = by("Full", nm); v, f, c = thin(a[1], a[2], np.clip(a[4], 0, 1), tgt); d_, i_ = cKDTree(a[1]).query(v, k=3); w = 1 / (d_ + 1e-6); w /= w.sum(1, keepdims=True); mv = lambda k: v + ((by(k, nm)[1] - a[1])[i_] * w[..., None]).sum(1); meshes.append((v, f, None, c)); half.append(mv("Half")); dry.append(mv("Dry"))
    ar, ob = body("Hangwell", meshes, dict(Half=half, Dry=dry), (m1, m2)); write(d, "Hangwell", ar, ob)
