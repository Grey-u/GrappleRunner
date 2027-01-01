"""
light_steelpan.py  -  the Steelpan beetle for the headset.
SK_Steelpan_beetle: 13 bones and two actions: Sit (240 frames: it dips, nods and feels about in the rain) and Fly (240 frames: steel cases open, soft wings beating).
Three materials: the beetle (Mask: red = roughness, green = metal), the soft wings, and the brush of hair under the horn.
notes.json: where the eleven bumps are, how big they are, which note each one plays and a short tune, so the game can ring them when a drop, a hook or a foot lands there.
Run: python3 light_steelpan.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/SteelpanBeetle")); import steelpan_beetle as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Steelpan_beetle"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, WT = [], []; SD = ((1, ".R"), (-1, ".L"))
def put(v, f, c, ro, me, tris, b, low=None): p = Piece(v, f, c, tris, .6, bone=len(PC), low=low); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.c_[np.broadcast_to(me, (len(v),)).astype(float), np.zeros(len(v))]; PC.append(p); WT.append(b)
def thin(v, f, seg, r, c): i = A(r)[:, None] * seg + A(c)[None]; j = np.roll(i, -1, 1); q = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); u, k = np.unique(q, return_inverse=True); w = v[u]; F = k.reshape(-1, 4); return w, (F if (vnorm(w, F) * vnorm(v, f)[u]).sum() > 0 else F[:, ::-1])
smooth = lambda C, step, tris: (lambda v, f, N: simplify(Piece(v, f, (.5, .5, .5), tris)))(*X.skin_of(C, step))                     # a plain simple shape; the fine one is painted onto it
for s, n in SD:
    v, f, c, x, S_ = X.dish(s, 620, 760); sv = S_[:, 0]; want = np.r_[0, .05, .10, .15, .20, X.SRIM - .018, X.SRIM - .002, X.SRIM + .006, X.SRIM + .016, X.SRIM + .024, X.SRIM + .036, X.SRIM + .056, X.SRIM + .078, X._s[17], X._s[19]]; r = np.unique([int(np.argmin(np.abs(sv - w))) for w in want]); a = np.linspace(0, 759, 25).astype(int); g = v[(r[:, None] * 760 + a[None]).ravel()]; F = G2(len(r), 25); N = vnorm(v, f)[(r[:, None] * 760 + a[None]).ravel()]; put(v, f, c, x["Ro"], x["Me"], 0, "case" + n, (g, F if (vnorm(g, F) * N).sum() > 0 else F[:, ::-1]))
v, f, N = X.skin_of(X.clay_body(), .0026); v, c, ro = X.lacquer(v, N, 20); hid = ss(.06, .02, v[:, 1]) * ss(.15, .19, v[:, 2]); put(v, f, mixc(c, (.050, .032, .024), hid), ro, 0, 0, "body", smooth(X.clay_body(), .005, 2600)); v, f, N = X.skin_of(X.clay_head(), .0014); v, c, ro = X.lacquer(v, N, 30); put(v, f, c, ro, 0, 0, "head", smooth(X.clay_head(), .0026, 1500))
for k, p in X.LEG.items():
    v, f, N = X.skin_of(X.clay_leg(p, k), .00145); v, c, ro = X.lacquer(v, N, 40, .7); lv, lf = smooth(X.clay_leg(p, k), .0020, 520)
    for s, n in SD: M = A([s, 1, 1]); put(v * M, f if s > 0 else f[:, ::-1], c, ro, 0, 0, k + n, (lv * M, lf if s > 0 else lf[:, ::-1]))
(ev, ef, ec), (fv, ff, fc) = X.small(); ne = len(ev) // 2
for i, s in enumerate((1, -1)): m = (ef >= i * ne).all(1) & (ef < (i + 1) * ne).all(1); put(ev[i * ne:(i + 1) * ne], ef[m] - i * ne, ec[i * ne:(i + 1) * ne], .08, 0, 0, "head", ball_mesh((s * .0560, .356, .160), .0125, unit((s * .85, .45, .2)), 9, 0, .4)[:2])
put(fv, ff, fc, .4, 0, 420, "head"); lo, tg = light("Steelpan_beetle", PC, OUT, 4096, .0015, angle=66); nv = len(lo.data.vertices); WV = {}
for i, b in enumerate(WT): WV.setdefault(b, np.zeros(nv))[tg == i] = 1.
def mesh(nm, V_, F_, U_, m_):
    n = 0; FF = []
    for a, b in zip(V_, F_): FF.append(np.asarray(b) + n); n += len(a)
    o = add(nm, np.concatenate(V_), np.concatenate(FF), m_); li = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.concatenate(U_)[li].astype(np.float32).ravel()); o.data.calc_loop_triangles(); print(nm, len(o.data.loop_triangles), flush=True); return o
sr = lambda c: np.clip(1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055, 0, 1)
# soft wings: one picture of the real skin and its veins
n, m = 1024, 384; wv, wf, wc, wa = X.hindwing(n, m); im = np.dstack([sr(wc.reshape(n, m, 3))[..., ::-1], wa.reshape(n, m)]).transpose(1, 0, 2); cv2.imwrite(OUT + "/T_Steelpan_softwing_Color.png", np.round(np.clip(im, 0, 1) * 255).astype(np.uint8)); r, q = np.linspace(0, n - 1, 11).astype(int), np.linspace(0, m - 1, 4).astype(int); g = wv[(r[:, None] * m + q[None]).ravel()]; uv = np.stack([np.repeat(r / (n - 1), 4), 1 - np.tile(q / (m - 1), 11)], 1); Wv = [g * (s, 1, 1) + A([s * .09, .05, .215]) for s in (1, -1)]; G = G2(11, 4); wo = mesh("SoftWings", Wv, [G, G[:, ::-1]], [uv, uv], mat("SteelpanSoftWing")); k = len(g); WS = {"soft.R": np.r_[np.ones(k), np.zeros(k)], "soft.L": np.r_[np.zeros(k), np.ones(k)]}
# the brush: three long soft cards under the horn
H_, W_ = 128, 1024; g_ = np.random.default_rng(4); im = np.zeros((H_, W_, 4), np.float32); im[..., :3] = sr(A([.055, .09, .14]))[None, None]
for _ in range(1500): x = g_.uniform(0, W_); h = g_.uniform(.55, .98) * H_; cc = sr(mixc((.055, .034, .020), (.235, .160, .085), g_.random(1))[0])[::-1]; dx = g_.normal(6, 7); cv2.line(im, (int(x * 16), 0), (int((x + dx) * 16), int(h * 16)), (*[float(t) for t in cc], 1.), 2, cv2.LINE_AA, 4)
cv2.imwrite(OUT + "/T_Steelpan_brush_Color.png", np.round(np.clip(im, 0, 1) * 255).astype(np.uint8)); i = np.linspace(8, 52, 10).round().astype(int); t = X.un(np.gradient(X.HU, axis=0))[i]; dn = X.un(np.stack([0 * t[:, 0], t[:, 2], -t[:, 1]], 1)); rr = np.interp(i / 59, [0, .18, .5, .85, 1], [.058, .040, .025, .0165, .009]); V_, F_, U_ = [], [], []
for a in (-.5, 0, .5): d = X.un(dn + a * A([1, 0, 0])); b0 = X.HU[i] + d * (rr * .92)[:, None]; ln = np.interp(i, [8, 20, 52], [.016, .023, .016])[:, None]; V_.append(np.stack([b0, b0 + d * ln + t * ln * .3], 1).reshape(-1, 3)); F_.append(G2(10, 2)); U_.append(np.stack([np.repeat(np.linspace(0, 1, 10), 2), np.tile((.995, .005), 10)], 1))
bo = mesh("Brush", V_, F_, U_, mat("SteelpanBrush"))
S = bpy.context.scene; S.render.fps = 30; ob = X.skeleton(S, "SteelpanRig"); X.CKT.bind(lo, ob, WV); X.CKT.bind(wo, ob, WS); X.CKT.bind(bo, ob, {"body": 1.}); P = ob.pose.bones
def act(nm, go, k):
    ob.animation_data_create(); ob.animation_data.action = None
    for b in P: b.location = b.rotation_euler = (0, 0, 0); b.scale = (1, 1, 1)
    go(ob); a = ob.animation_data.action; a.name = nm
    for b in P:
        for f in (1, X.LOOP + 1):
            if b.name.startswith("soft"): b.scale = (k,) * 3; b.keyframe_insert("scale", frame=f)
            if b.name.startswith("case") and nm == "Sit": b.rotation_euler = (0, 0, 0); b.keyframe_insert("rotation_euler", frame=f)
    a.use_fake_user = True; return a
act("Fly", X.hover, 1.); act("Sit", X.play, .03); S.frame_start, S.frame_end = 1, X.LOOP; S.frame_set(1); fbx(OUT + "/SK_Steelpan_beetle.fbx", [ob, lo, wo, bo], True)
size = [nt[3] * nt[4] for nt in X.NOTES]; order = np.argsort(size)[::-1]; scale = ["C4", "D4", "E4", "G4", "A4", "C5", "D5", "E5", "G5", "A5", "C6"]; pitch = {int(k): scale[i] for i, k in enumerate(order)}
json.dump(dict(note="Ideas for the game, not coded yet. Metres, in the beetle's own space; fix each bump to its steel case. In Blender its front is +Y; in Unreal that becomes -Y, so check which way it faces in a photo. The bigger the bump, the deeper the note. The notes are five-note scale only, so any order sounds right.", dish_width=.55, bumps=[dict(at=np.round(X.npos(k) + X.DC, 3).tolist(), half_width=X.NOTES[k][3], half_depth=X.NOTES[k][4], bone="case.R" if X.NOTES[k][0] > 0 else "case.L", plays=pitch[k]) for k in range(len(X.NOTES))], tune=[dict(frame=f, bump=k) for f, k in X.HITS], tune_frames=X.LOOP, bigger_beetles="play lower: divide the pitch by the beetle's size"), open(OUT + "/notes.json", "w"), indent=0); print("DONE")
