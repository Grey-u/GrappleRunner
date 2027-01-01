"""
light_owl.py  -  the Thumb owl for the headset, at its true size: seven centimetres tall.
SK_Thumb_owl: 3 bones (root, body, head) and two materials: the solid body, and soft cards with painted down and feathers.
SM_Owl_seed and SM_Owl_feather: one parachute seed and one loose feather, for the particle effect when it comes apart.
seeds.json: where 420 of the seeds sit on the owl, so the effect can start from its own shape and end in it again.
Run: python3 light_owl.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/ThumbOwl")); import thumb_owl as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Thumb_owl"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); K_ = .1; PC = []
(P, Q, Z, Kd, Tn, Hd), C = X.plumage(); bd, ey, bk, lg = X.solids(C); Tn = Tn * .68 + Tn.mean(1, keepdims=True) * .32; rg = np.random.default_rng(6)
# the solid body wears the average colour of the feathers above it
def dress(v, n=24): d, j = cKDTree(P).query(v, n); w = np.exp(-(d / .016) ** 2) + 1e-6; fe = (Kd >= 6) & (Kd < 9); c = np.where(fe[:, None], Tn * (.40, .30, .20), np.where((Kd == 9)[:, None], Tn * (.11, .07, .045), Tn * (.80, .79, .77))); return (c[j] * w[..., None]).sum(1) / w.sum(1)[:, None]
def put(v, f, c, ro, tris, low=None): p = Piece(v, f, c, tris, ro, bone=len(PC), low=low); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); PC.append(p)
v, f = bd[:2]; N = vnorm(v, f); N = N if (N * C.normal(v)).sum() > 0 else -N; st = noise(v * (1, 1, .3), 30, 4, 3); put(v + N * .006, f, np.clip(dress(v) * (1 + .22 * st)[:, None], 0, 1), .85, 2600)
n1 = len(ey[0]) // 2
for sd in (-1, 1):                                                                        # clean round eyes with a dark lid painted on, set a little proud so no down covers them
    c = X.face_p(A(sd * X.EY[0]), A(X.EY[2])) + A([0, .0062, 0]); fw = unit((sd * .42, .90, -.04)); bv, bf, t_, ph_ = ball_mesh(c, .0180, fw, 64, .12, .4); bc = mixc(mixc((.0025, .002, .003), (.030, .017, .012), ss(.50, .75, t_)), (.085, .05, .04), ss(.92, 1.0, t_)); lv, lf = ball_mesh(c, .0180, fw, 13, .12, .4)[:2]; put(bv, bf, bc, .06, 0, (lv, lf))
put(bk[0] + A([0, .0125, .002]), *bk[1:], .4, 260); put(*lg, .5, 1500); t0 = 0
for p in PC: p.v = p.v * K_; p.low = (p.low[0] * K_, p.low[1]) if p.low is not None else None
lo, tg = light("Thumb_owl", PC, OUT, 2048, .002, angle=72)
# the coat: pictures of six tufts, four of down and two of feathers
def coat_picture(path, n=512):
    g = np.random.default_rng(4); im = np.zeros((2 * n, 3 * n, 4), np.float32); im[..., :3] = .8; enc = lambda c: np.clip(1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055, 0, 1)
    for t in range(6):
        ti = np.zeros((n, n, 4), np.float32); ti[..., :3] = .8 if t % 3 < 2 else .35; dn = t % 3 < 2; ln = lambda a, b, w, c: cv2.line(ti, (int(a[0] * 16), int(a[1] * 16)), (int(b[0] * 16), int(b[1] * 16)), (*[float(q) for q in c], 1.), w, cv2.LINE_AA, 4)
        if dn:                                                                                # a fan of fine hairs
            for z in np.sort(g.random(210)): a = g.normal(0, .46); l_ = g.uniform(.55, .96) * n * (1 - .25 * abs(a)); u = np.linspace(0, 1, 9); b = (.5 + g.normal(0, .07)) * n; px = b + np.sin(a) * u * l_ * .9 + g.normal(0, 5) * u ** 2; py = n - 3 - np.cos(a) * u * l_; k = .50 + .46 * z; [ln((px[i], py[i]), (px[i + 1], py[i + 1]), max(1, int(3.4 * (1 - u[i]))), np.full(3, k * (.80 + .2 * u[i]))) for i in range(8)]
        else:                                                                                 # a flat feather: barbs on both sides, grey speckled tip, and its seed
            for s in (-1, 1):
                for q in np.linspace(.04, .97, 260): w = .30 * n * np.sin(np.pi * q ** .62) ** .55; x0, y0 = n / 2, n - 6 - q * .90 * n; sp = ss(.52, .78, q + g.normal(0, .08)); c = mixc((.56, .40, .235), (.150, .142, .150), A([np.clip(sp * .85 + .3 * ss(.35, .6, np.sin(q * 15 + .6)) + g.normal(0, .12), 0, 1)]))[0][::-1]; ln((x0, y0), (x0 + s * w, y0 - .11 * n * (.5 + q)), 3, c)
            ln((n / 2, n - 2), (n / 2, .10 * n), 4, (.27, .40, .52)); cv2.ellipse(ti, (n // 2, int(.20 * n)), (13, 32), 0, 0, 360, (.035, .05, .08, 1.), -1, cv2.LINE_AA)
        im[(t // 3) * n:(t // 3 + 1) * n, (t % 3) * n:(t % 3 + 1) * n] = ti
    im[..., :3] = enc(im[..., :3]); cv2.imwrite(path, np.round(im * 255).astype(np.uint8))
coat_picture(OUT + "/T_Owl_coat_Color.png")
def spread(V_, k):
    d = np.full(len(V_), 9.); o = [0]
    for _ in range(min(k, len(V_)) - 1): d = np.minimum(d, np.linalg.norm(V_ - V_[o[-1]], axis=1)); o.append(int(np.argmax(d)))
    return np.array(o)
ax = lambda k: A([np.array(Matrix.Identity(3)) if 0 else np.array(__import__("mathutils").Quaternion(Q[i]).to_matrix()) for i in k]); pick = []
for m, k in (((Kd >= 3) & (Kd < 6) & (Hd < .5), 380), ((Kd < 3) & (Hd < .5), 150), ((Kd < 3) & (Hd > .5), 40), ((Kd >= 6) & (Kd < 9) & (Hd < .5), 420), ((Kd >= 6) & (Kd < 9) & (Hd > .5), 260), ((Kd >= 3) & (Kd < 6) & (Hd > .5) & (Z < .029), 330)): j = np.nonzero(m & ~((Hd > .5) & (np.linalg.norm((np.c_[np.abs(P[:, 0]), P[:, 2]] - A([X.EY[0], X.HC_[2] + X.EY[2]])) * (1, 1.2), axis=1) < .0235) & (P[:, 1] > X.HC_[1])))[0]; pick.append(j[spread(P[j], k)])
Vv, Ff, Uu, Cc, Nn, Hh, n = [], [], [], [], [], [], 0
for gi, j in enumerate(pick):
    M = ax(j); x, y, z = M[:, :, 0], M[:, :, 1], M[:, :, 2]; fe = gi in (3, 4); up = gi in (1, 2); face_ = gi == 5; l_ = Z[j][:, None] * (1.15 if fe else 1.35 if not up else 1.15) * (1.35 if face_ else 1.); wd = l_ * (.34 if fe else .50 if not up else .62); k = len(j); p = P[j]
    if up: a = rg.uniform(0, 7, k)[:, None]; w = x * np.cos(a) + y * np.sin(a); d = z * .9; b = p; mid, tip = b + d * l_ * .8, b + d * l_ * 1.6; n_ = z; wd = l_ * .8
    else: w, d, n_ = x, y, z; b = p + z * .0045; mid, tip = b + d * l_ * .5 + z * l_ * (.02 if fe else .10 if not face_ else .03), b + d * l_ - z * l_ * (.01 if not face_ else -.02)
    Vv.append(np.stack([b - w * wd, b + w * wd, mid - w * wd, mid + w * wd, tip - w * wd, tip + w * wd], 1).reshape(-1, 3)); Ff.append(np.concatenate([A([(0, 1, 3, 2), (2, 3, 5, 4)]) + 6 * i for i in range(k)]) + n); n += 6 * k; tx = np.full(k, 2) if fe else rg.integers(0, 2, k); ty = rg.integers(0, 2, k); Uu.append(np.stack([np.stack([(tx + .01 + .98 * a) / 3, (ty + .01 + .98 * c_) / 2], 1) for a, c_ in ((0, 0), (1, 0), (0, .5), (1, .5), (0, 1), (1, 1))], 1).reshape(-1, 2)); Cc.append(np.repeat(np.clip(Tn[j] * .5, 0, 1), 6, 0)); Nn.append(np.repeat(X.un(n_ + X.un(C.normal(p)) * .6), 6, 0)); Hh.append(np.repeat(Hd[j], 6))
# the rim of seeds, each one a little four-sided spindle
j = np.nonzero((Kd == 9) & (Hd > .5) & (Z > .0155))[0]; j = j[spread(P[j], 190)]; M = ax(j); L_ = Z[j][:, None] * 1.25; b = P[j] + M[:, :, 2] * .002; x, y, z = M[:, :, 0], M[:, :, 1], M[:, :, 2]; r = L_ * .17; sv = np.stack([b - y * L_ * .5, b + x * r, b + z * r, b - x * r, b + y * L_ * .5], 1).reshape(-1, 3); sf = np.concatenate([A([(0, 1, 2, 2), (0, 2, 3, 3), (4, 2, 1, 1), (4, 3, 2, 2)])[:, :3] + 5 * i for i in range(len(j))])
Vv, Ff, Uu, Cc, Nn, Hh = map(np.concatenate, (Vv, Ff, Uu, Cc, Nn, Hh)); co = add("Coat", Vv * K_, Ff, mat("OwlCoat"), Cc); li = np.empty(len(co.data.loops), np.int32); co.data.loops.foreach_get("vertex_index", li); co.data.uv_layers.new(name="UVMap").data.foreach_set("uv", Uu[li].astype(np.float32).ravel()); co.data.normals_split_custom_set_from_vertices([tuple(q) for q in Nn]); rm = add("RimSeeds", sv * K_, sf, mat("OwlSeed"), np.tile((.105, .066, .044), (len(sv), 1)) * np.repeat(rg.normal(1, .2, (len(j), 1)), 5, 0)); tri = lambda o: (o.data.calc_loop_triangles(), len(o.data.loop_triangles))[1]; print("coat", tri(co), "rim", tri(rm))
ar = bpy.data.objects.new("OwlRig", bpy.data.armatures.new("OwlRig")); S = bpy.context.scene; S.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); E = None
for nm, p in (("root", (0, 0, 0)), ("body", (0, 0, .024)), ("head", tuple(X.PIV * K_))): e = ar.data.edit_bones.new(nm); e.head = p; e.tail = A(p) + A([0, .01, 0]); e.parent = E; E = e
bpy.ops.object.mode_set(mode="OBJECT"); q = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3) / K_; h = np.where(tg == 0, ss(.49, .52, q[:, 2]), np.isin(tg, (1, 2, 3)) * 1.); leg = tg == 4
def bind(o, W):
    for nm, w in W.items():
        g = o.vertex_groups.new(name=nm); w = np.round(w, 2)
        for a in np.unique(w):
            if a > 0: g.add(np.nonzero(w == a)[0].tolist(), float(a), "REPLACE")
    m = o.modifiers.new("Armature", "ARMATURE"); m.object = ar; o.parent = ar
bind(lo, dict(root=leg * 1., body=(1 - h) * ~leg, head=h * ~leg)); bind(co, dict(body=1 - Hh, head=Hh)); bind(rm, dict(head=np.ones(len(sv))))
hb, bb = ar.pose.bones["head"], ar.pose.bones["body"]; hb.rotation_mode = bb.rotation_mode = "XYZ"; cyc = lambda K, f: float(np.interp(f, *zip(*K)))
for f in range(1, 242, 3): t = (f - 1) / 240; hb.rotation_euler = (0, cyc([(1, 0), (30, 0), (46, .2), (80, .2), (96, 0), (150, -.1), (170, -.3), (200, -.3), (216, 0), (241, 0)], f), cyc([(1, 0), (20, .25), (60, .25), (78, -.35), (120, -.35), (136, .05), (190, .05), (210, 0), (241, 0)], f)); hb.keyframe_insert("rotation_euler", frame=f); bb.scale = (1 + .012 * np.sin(t * 8 * np.pi),) * 3; bb.keyframe_insert("scale", frame=f)
S.frame_start, S.frame_end, S.render.fps = 1, 240, 30; S.frame_set(1); fbx(OUT + "/SK_Thumb_owl.fbx", [ar, lo, co, rm], True)
# one loose seed and one loose feather, zero point where they balance
for nm in ("seed", "feather"):
    V_, F_, U_, c_ = [], [], [], []; n = 0
    if nm == "seed":
        for a in np.arange(3) * np.pi / 3: w = A([np.cos(a), np.sin(a), 0]) * .030; V_ += [-w * .9, w * .9, w * 1.0 + A([0, 0, .034]), -w * 1.0 + A([0, 0, .034])]; F_.append((n, n + 1, n + 2, n + 3)); U_ += [(.02 / 3, .02), (.98 / 3, .02), (.98 / 3, .49), (.02 / 3, .49)]; c_ += [(.5, .5, .5)] * 4; n += 4
    else: V_ = [A([-.022, -.06, 0]), A([.022, -.06, 0]), A([.022, .06, .008]), A([-.022, .06, .008])]; F_ = [(0, 1, 2, 3)]; U_ = [(2.01 / 3, .01), (2.99 / 3, .01), (2.99 / 3, .49), (2.01 / 3, .49)]; c_ = [(.5, .46, .40)] * 4
    o = add("Loose_" + nm, A(V_) * K_, A(F_), mat("OwlCoat"), A(c_)); li = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", A(U_)[li].astype(np.float32).ravel()); L = [o]
    if nm == "seed": a = np.arange(4) * np.pi / 2; r = .0042; sv = np.r_[[(0, 0, -.060)], np.c_[r * np.cos(a), r * np.sin(a), np.full(4, -.046)], [(0, 0, -.030), (.0006, 0, 0), (-.0006, 0, 0)]]; sf = A([(0, 2, 1), (0, 3, 2), (0, 4, 3), (0, 1, 4), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 1, 5), (5, 6, 7), (5, 7, 6)]); L.append(add("Loose_grain", sv * K_, sf, mat("OwlSeed"), np.tile((.105, .066, .044), (8, 1))))
    fbx(OUT + "/SM_Owl_%s.fbx" % nm, L)
j = spread(P, 420); json.dump(dict(note="Centimetres, true size. Ideas for the effect, not coded yet: start one seed or feather at each place, let it go over two seconds from the side the breath comes from, drift for three seconds, and settle in the same places on the next roof. Hide the owl while it is in the air.", let_go_seconds=round(X.SPAN / 30, 1), flight_seconds=round(X.DUR / 30, 1), seeds=[dict(at=np.round(P[i] * 10, 2).tolist(), feather=bool(6 <= Kd[i] < 9)) for i in j]), open(OUT + "/seeds.json", "w")); print("DONE")
