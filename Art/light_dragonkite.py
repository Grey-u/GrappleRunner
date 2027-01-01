"""
light_dragonkite.py  -  the Dragon-kite lizard for the headset.
SK_Dragon_kite: 11 bones and one action, Hang (360 frames: it lets out line, steers from side to side, and winds itself back in).
Three materials: the solid lizard with its ribs; the wings, which keep their painted scales (Mask: red = roughness, green = how much sunlight goes through, blue = scales); and the loose silk.
The red corner colour of wings and silk says how much they may flutter (0 = held, 1 = free). The ripples themselves are made by the game's material, not by bones.
flight.json: where the line leaves the lips, where it is stuck, and the path it swings along.
Run: python3 light_dragonkite.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/DragonKite")); import dragon_kite as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Dragon_kite"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, WT = [], []; SD = ((1, ".R"), (-1, ".L")); TAU = 2 * np.pi
def put(v, f, c, ro, tris, w, low=None): p = Piece(v, f, c, tris, .6, bone=len(PC), low=low); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); PC.append(p); WT.append(w)
one = lambda b: (lambda v: {b: np.ones(len(v))})
def thin(v, f, seg, r, c):
    """Keep only some rings (r) and some sides (c) of a tube."""
    i = A(r)[:, None] * seg + A(c)[None]; j = np.roll(i, -1, 1); q = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); u, k = np.unique(q, return_inverse=True); g = v[u]; F = k.reshape(-1, 4); return g, (F if (vnorm(g, F) * vnorm(v, f)[u]).sum() > 0 else F[:, ::-1])
(tv, tf, tc), _, Xt = X.tail()
def legs(v): W = X.tailw(v[:, 1], Xt); lg = {n: ss(.034, .060, v[:, 0] * s) * (v[:, 1] < -.16) for s, n in SD}; k = 1 - lg[".R"] - lg[".L"]; return {**{a: b * k for a, b in W.items()}, "leg.R": lg[".R"], "leg.L": lg[".L"]}
# the skin: a smooth simple shape first, then every scale is painted onto it
C, v, f, N, c, ro, D = X.lizard(); q = A([k[3:9] for k in C.q]); lo_, hi_ = v.min(0) - .02, v.max(0) + .02; sv, sf = C.skin(lo_, hi_, .0021); sn = C.normal(sv, .001); sf = sf if (vnorm(sv, sf) * sn).sum() > 0 else sf[:, ::-1]; hd = X.hl(sv); head = (hd[:, 1] > -.012) & (np.linalg.norm(hd * (1, .6, 1), axis=1) < .09); print("smooth", len(sf), flush=True)
low = simplify(Piece(sv, sf, (.5, .5, .5), 10400)); put(v, f, c, ro, 0, legs, low)
m = 36; n = (len(tv) - 2) // m; put(tv, tf, tc, .5, 0, lambda v: X.tailw(v[:, 1], Xt), thin(tv, tf, m, np.unique((np.linspace(0, 1, 30) ** 1.25 * (n - 1)).astype(int)), np.arange(0, m, 5)[:7]))
E_, K_ = X.eyes_claws_crest(True)
for i, s in enumerate((-1, 1)): dd = X.EYD(s); c0 = X.hw(A(X.EYE) * (s, 1, 1)) + dd * .0052; a, b, k = E_[2 * i]; put(a, b, k, .05, 0, one("body"), ball_mesh(c0, .0094, dd, 12, .10, .4)[:2]); a, b, k = E_[2 * i + 1]; put(a, b, k, .5, 0, one("body"), thin(a, b, 8, np.arange(0, 61, 5), (0, 2, 4, 6)))
legc = lambda v: (lambda R, L: {"body": 1 - R - L, "leg.R": R, "leg.L": L})((v[:, 0] > .03) * (v[:, 1] < -.16) * 1., (v[:, 0] < -.03) * (v[:, 1] < -.16) * 1.); kv, kf, kc = X.merge(K_); Lv, Lf, o = [], [], 0
for a, b, _ in K_: r = (len(a) - 2) // 8; g, F = thin(a, b, 8, (0, r // 2, r - 1), (0, 3, 5)); Lv.append(g); Lf.append(F + o); o += len(g)
put(kv, kf, kc, .35, 0, legc, (np.concatenate(Lv), np.concatenate(Lf)))
gv, gf, gc, _ = X.flag(); I = (A([0, 18, 40, 65, 92, 115, 129])[:, None] * 60 + A([0, 15, 30, 45, 59])[None]).ravel(); G = G2(7, 5); Ng = vnorm(gv, gf)
for s in (1, -1): F = gf if s > 0 else gf[:, ::-1]; g = gv + Ng * .0004 * s; put(g, F, gc, .45, 0, one("body"), (g[I], G if s > 0 else G[:, ::-1]))
(rv, rf, rc), rs = X.ribs_(); k = 260 * 14 + 2
for s, n_ in SD:
    M = A([s, 1, 1])
    for i in range(6): a = rv[i * k:(i + 1) * k] * M; b = rf[(rf >= i * k).all(1) & (rf < (i + 1) * k).all(1)] - i * k; b = b if s > 0 else b[:, ::-1]; put(a, b, rc[i * k:(i + 1) * k], .42, 0, (lambda S_, a, n_: lambda v: (lambda w: {"wing" + n_: w, "body": 1 - w})(ss(0, .10, S_[cKDTree(a).query(v)[1]])))(rs[i * k:(i + 1) * k], a, n_), thin(a, b, 14, (0, 24, 60, 100, 145, 190, 230, 259), (0, 4, 7, 11)))
lo, tg = light("Dragon_kite", PC, OUT, 4096, .0015, angle=72); nv = len(lo.data.vertices); q = np.empty(nv * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3).astype(float); WV = {}
for i, p in enumerate(PC):
    k = np.nonzero(tg == i)[0]
    for b, w in WT[i](q[k]).items(): WV.setdefault(b, np.zeros(nv))[k] = w
# wings: few points, the real pictures
fs = X.wing_pictures(4096); T = 4096; col, mp = (np.asarray(X.G.Image.open(a).convert("RGB")) for a in fs); ht = cv2.GaussianBlur(mp[..., 0].astype(np.float32) / 255, (0, 0), .8); gx, gy = cv2.Sobel(ht, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(ht, cv2.CV_32F, 0, 1, ksize=3) / 8; nn = np.dstack([-gx * 2.4, gy * 2.4, np.ones_like(ht)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True); mk = np.dstack([np.where(mp[..., 2] > 127, 130, 92).astype(np.uint8), mp[..., 1], mp[..., 2]]); [cv2.imwrite(OUT + "/T_Dragon_kite_wings_%s.png" % k, x[..., ::-1]) for k, x in (("Color", col), ("Normal", np.round((nn * .5 + .5) * 255).astype(np.uint8)), ("Mask", mk))]
def joined(nm, V_, F_, U_, R_, W_, m_):
    """One mesh out of many sheets, with its pictures' places, flutter colour and bones."""
    n = 0; FF = []
    for a, b in zip(V_, F_): FF.append(b + n); n += len(a)
    R = np.concatenate(R_); o = add(nm, np.concatenate(V_), np.concatenate(FF), m_, np.c_[R, R, R]); li = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.concatenate(U_)[li].astype(np.float32).ravel()); o.data.calc_loop_triangles(); W = {}; k = 0
    for a, w in zip(V_, W_): [W.setdefault(b, np.zeros(n)).__setitem__(slice(k, k + len(a)), q) for b, q in w.items()]; k += len(a)
    print(nm, len(o.data.loop_triangles), flush=True); return o, W
B = [[], [], [], [], []]; H = [[], [], [], [], []]; put2 = lambda L, *a: [x.append(y) for x, y in zip(L, a)]
for s, n_ in SD:
    M = A([s, 1, 1]); Q, z, F, cc, s_ = X.sheet(37, 9); v = np.c_[Q, z] * M; F = F if s > 0 else F[:, ::-1]; F = F if vnorm(v, F)[:, 2].mean() > 0 else F[:, ::-1]; w = ss(0, .10, s_); put2(B, v, F, (Q / X.U - A(X.G.DOM["k"][:2])) / A(X.G.DOM["k"][2:]), np.sin(np.pi * cc) ** 2 * ss(.15, .6, s_), {"wing" + n_: w, "body": 1 - w})
    (lv, lf, lc), lw, la = X.silk(); per = 150 * 9
    for i in range(len(lv) // per): r = (np.linspace(0, 1, 15 if i < 4 else 8) ** 1.5 * 149).astype(int); I = (r[:, None] * 9 + A([0, 4, 8])[None]).ravel(); g = lv[i * per + I] * M; Gd = G2(len(r), 3); w = lw[i * per + I]; put2(H, g, Gd if s > 0 else Gd[:, ::-1], np.stack([np.tile((.02, .5, .98), len(r)), 1 - np.repeat(r / 149, 3)], 1), np.clip(w / .9, 0, 1), {"wing" + n_: np.ones(len(g))})
e = Xt[-1]; u = np.linspace(0, 1, 5); g = np.stack([e + np.c_[x_ * np.interp(u, [0, .3, 1], [.12, 1, .15]), -.24 * u, .012 * np.sin(u * 5)] for x_ in (-.009, 0, .009)], 1).reshape(-1, 3); put2(H, g, G2(5, 3), np.stack([np.tile((.02, .5, .98), 5), 1 - np.repeat(u, 3)], 1), np.repeat(u, 3) * .4, {"tail%d" % (X.TB - 1): np.ones(15)})
wo, WW = joined("Wings", *B[:4], B[4], mat("DragonKiteWings")); so, WS = joined("Silk", *H[:4], H[4], mat("DragonKiteSilk"))
# the silk picture, top to bottom: see-through cloth with firm edges and fine threads
h, w = 1024, 128; t, b = np.meshgrid(np.linspace(0, 1, h), np.linspace(-1, 1, w), indexing="ij"); c = mixc(mixc(X.JADE, X.CREAM, ss(0, .35, t)), X.VIO, ss(.55, 1, t) * .8); bar = ss(.72, .84, np.sin(t * .75 * 75 + .8 * b * b)) * ss(.05, .15, t); c = mixc(c, (.05, .10, .10), bar * .6); c = mixc(c, X.CREAM, ss(.72, .86, np.abs(b)) * .7) * (1 + .12 * np.sin(b * 90) + .08 * np.sin(t * 1400))[..., None]; al = np.clip(.42 + .14 * np.sin(b * 9 + t * 6) + .55 * ss(.74, .90, np.abs(b)) + .3 * bar + .5 * ss(.08, 0, t), 0, 1) * ss(1.0, .985, np.abs(b) * np.interp(t, [0, .9, 1], [1, 1, 1.0])); sr = lambda c: np.clip(1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055, 0, 1); cv2.imwrite(OUT + "/T_Dragon_kite_silk_Color.png", np.round(np.dstack([sr(c)[..., ::-1], al]) * 255).astype(np.uint8))
S = bpy.context.scene; ob = X.skeleton(S, Xt); ob.name = ob.data.name = "DragonKiteRig"; X.bind(lo, ob, WV); X.bind(wo, ob, WW); X.bind(so, ob, WS); X.fly(ob, False); ob.animation_data.action.name = "Hang"; S.frame_start, S.frame_end, S.render.fps = 1, X.LOOP, 30; S.frame_set(1); fbx(OUT + "/SK_Dragon_kite.fbx", [ob, lo, wo, so], True)
path = [dict(frame=f, at=np.round(X.place(f)[0] - X.ANC, 3).tolist(), turn_xyz_degrees=np.round(np.degrees(X.place(f)[1]), 1).tolist()) for f in range(1, X.LOOP + 1, 15)]
json.dump(dict(note="Ideas for the game, not coded yet. Metres, seconds and degrees. Places on the path are measured from the spot where the line is stuck.", span=round(float(np.ptp(np.concatenate(B[0])[:, 0])), 2), line_from=np.round(X.MO, 4).tolist(), line_thickness=.0023, line_sag=.16, loop_seconds=X.LOOP / 30, path=path, shows="Rising air. It only hangs where the air goes up.", flutter="Corner colour red, 0 to 1. Silk waves: about 1.2 a second. Wing ripples: about 2 a second, 8 mm."), open(OUT + "/flight.json", "w"), indent=0); print("DONE")
