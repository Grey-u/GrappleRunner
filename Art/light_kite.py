"""
light_kite.py  -  the Cloud-forest kite for the headset.
SK_Cloud_forest_kite: 10 bones and one action, Soar (360 frames: a glide, a hard lean while it pours at frames 150 to 214, and three beats to climb back).
Three materials: the solid body and plants with their own pictures; feathers as soft cut-out cards that share one painted picture; and the water in the cups.
Every flight feather and tail feather is there, one card each. Small feathers are thinned out, and the body underneath wears their colours.
flight.json: how the game should carry it round, and where the water leaves the cups.
Run: python3 light_kite.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/CloudKite")); import cloud_kite as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Cloud_forest_kite"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); rg = np.random.default_rng(6); PC, WT = [], []
CB, CH, CW = X.clay_body(), X.clay_head(), {s: X.clay_wing(s) for s in (1, -1)}; FE = X.plumage(CB, CH, CW); P, Z, Kd, Tn = (np.concatenate([np.asarray(q[i]) for q in FE]) for i in (0, 3, 4, 5)); small = (Kd != 0) & (Kd != 1) & (Kd != 4); tk = cKDTree(P[small]); tc = Tn[small]
def dress(v, n=8): d, j = tk.query(v, n); w = np.exp(-(d / .018) ** 2) + 1e-5; return (tc[j] * .85 * w[..., None]).sum(1) / w.sum(1)[:, None]
def put(v, f, c, ro, tris, w, low=None): p = Piece(v, f, c, tris, .6, bone=len(PC), low=low); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); PC.append(p); WT.append(w)
one = lambda b: {b: None}; st = lambda v: 1 + .25 * noise(v * (1, .25, 1), 55, 4, 3)[:, None] + .12 * noise(v, 14, 5, 2)[:, None]
v, f, N = X.skin_of(CB, .004); put(v + N * .004, f, np.clip(dress(v) * st(v), 0, 1), .8, 1500, one("body")); v, f, N = X.skin_of(CH, .0016); h = v - X.HB; e = np.linalg.norm(np.c_[np.abs(h[:, 0]), h[:, 1:]] - X.EY, axis=1); put(v + N * (.0035 * ss(.010, .018, e) * ss(.060, .045, h[:, 1]))[:, None], f, np.clip(mixc((.10, .10, .11), dress(v) * st(v), ss(.0095, .0125, e)), 0, 1), .75, 1700, one("head"))
for s, n in ((1, ".R"), (-1, ".L")): v, f, N = X.skin_of(CW[s], .005); ax = np.abs(v[:, 0]); a, t = ss(.36, .54, ax), ss(.70, 1.05, ax); put(v + N * .003, f, np.clip(dress(v) * st(v), 0, 1), .7, 1300, {"arm" + n: 1 - a, "hand" + n: a * (1 - t), "tip" + n: a * t})
(bv, bf, bc), _ = X.head_parts(); w = bv[:, 1] > .2
for m, b, k in ((w, "head", 420), (~w, "body", 260)): ix = np.full(len(w), -1); ix[m] = np.arange(m.sum()); put(bv[m], ix[bf[m[bf].all(1)]], bc[m], .35, k, one(b))
for s in (-1, 1): fw = unit((s * .90, .42, .05)); c = X.HB + X.EY * (s, 1, 1) - fw * .0026; a, b, t_, _ = ball_mesh(c, .0102, fw, 56, .12, .4); put(a, b, mixc((.003, .002, .002), (.060, .030, .018), ss(.42, .60, t_)), .05, 0, one("head"), ball_mesh(c, .0102, fw, 12, .12, .4)[:2])
cups = []
for c, k, ln, sd in X.ROS:
    (v, f, col), cup = X.rosette(c, k, ln, sd, 26 if k > .7 else 17); cups.append(cup); per = 44 * 9; r, q = A([0, 5, 13, 23, 34, 43]), A([0, 4, 8]); I = (r[:, None] * 9 + q[None]).ravel(); G = grid = X.grid(6, 3); n_ = len(v) // per; N = vnorm(v, f); lv = np.concatenate([v[i * per + I] for i in range(n_)]); lf = np.concatenate([G + i * 18 for i in range(n_)]); put(v, f, col, .5, 0, one("body"), (lv, lf))
v, f, c = X.spike(X.ROS[2][0]); put(v, f, c, .5, 1300, one("body")); (v, f, c), strands = X.roots_and_moss(CB, CW); k_ = 50 * 6 + 2; r, q = A([0, 12, 25, 37, 49]), A([0, 2, 4]); I = r[:, None] * 6 + q[None]; J = np.roll(I, -1, 1); F0 = np.stack([I[:-1], J[:-1], J[1:], I[1:]], -1).reshape(-1, 4); u_, k0 = np.unique(F0, return_inverse=True); F0 = k0.reshape(-1, 4); nr = len(v) // k_; lv = np.concatenate([v[i * k_ + u_] for i in range(0, nr, 2)]); lf = np.concatenate([F0 + j * len(u_) for j in range(len(range(0, nr, 2)))]); N0 = vnorm(v, f); N1 = np.concatenate([N0[i * k_ + u_] for i in range(0, nr, 2)]); lf = lf if (vnorm(lv, lf) * N1).sum() > 0 else lf[:, ::-1]; put(v, f, c, .8, 0, one("body"), (lv, lf))
lo, tg = light("Cloud_forest_kite", PC, OUT, 4096, .0015, angle=72); nv = len(lo.data.vertices); q = np.empty(nv * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3).astype(float); WV = {}
for i, p in enumerate(PC):
    k = np.nonzero(tg == i)[0]; j = cKDTree(p.v).query(q[k])[1]
    for b, w in WT[i].items(): WV.setdefault(b, np.zeros(nv))[k] = 1. if w is None else w[j]
# the feather picture: eight tall tiles, drawn barb by barb. 0 primary, 1 secondary, 2 covert, 3 body feather, 4 tail feather, 5 leaf-feather, 6 moss, 7 spare covert
def feather_picture(path, tw=512, th=1024):
    g = np.random.default_rng(4); im = np.zeros((2 * th, 4 * tw, 4), np.float32); im[..., :3] = .5; enc = lambda c: np.clip(1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055, 0, 1); spec = [(.28, 1.15, .84, 0), (.38, .95, .86, 0), (.5, .82, .92, .15), (.5, .80, .95, .8), (.32, 1.05, .84, 0), (.5, 1.5, .80, 0), None, (.5, .75, .95, .1)]
    for t, sp in enumerate(spec):
        ti = np.zeros((th, tw, 4), np.float32); ti[..., :3] = .55; ln = lambda a, b, w, c: cv2.line(ti, (int(a[0] * 16), int(a[1] * 16)), (int(b[0] * 16), int(b[1] * 16)), (c, c, c, 1.), w, cv2.LINE_AA, 4)
        if sp is None:
            for _ in range(46): x = g.uniform(.25, .75) * tw; u = np.linspace(0, 1, 60); l_ = g.uniform(.5, 1.) * th * .97; px = x + (np.cumsum(g.normal(0, 1, 60)) * 2.2 + 30 * np.sin(u * 9 + g.uniform(0, 6))) * u; py = th - 4 - u * l_; k = g.uniform(.45, .85); [ln((px[i], py[i]), (px[i + 1], py[i + 1]), 3 if i < 40 else 2, k) for i in range(59)]; [ln((px[i], py[i]), (px[i] + g.normal(0, 26), py[i] - g.uniform(6, 34)), 1, k * 1.1) for i in g.integers(3, 58, 40)]
        else:
            lead, tp, wd, down = sp; gap = [(g.uniform(.3, .93), s) for s in (-1, 1) for _ in range(3)] if t in (0, 1, 4) else []
            qq = np.linspace(0, 1, 160); hw = lambda q_, s: wd * tw * (lead if s > 0 else 1 - lead) * np.sin(np.pi * np.clip(q_, 0, 1) ** (.5 * tp)) ** .45 * .985; c0 = tw * (.5 + (.5 - lead) * wd); yy = lambda q_: th - 8 - q_ * .93 * th - .10 * th * (.35 + .4 * q_) * ss(0, .1, q_) * ss(1.02, .9, q_); q2 = qq[qq > (.24 if down else .0)]
            pl = np.r_[np.c_[c0 - hw(q2, -1), yy(q2)], np.c_[c0 + hw(q2, 1), yy(q2)][::-1]]; cv2.fillPoly(ti, [np.round(pl * 16).astype(np.int32)], (.5, .5, .5, 1.), cv2.LINE_AA, 4)                     # a closed sheet first, so the edge is clean
            for s in (-1, 1):
                for q_ in np.linspace(.03, .985, 620):
                    w = wd * tw * (lead if s > 0 else 1 - lead) * np.sin(np.pi * q_ ** (.5 * tp)) ** .45; off = sum(np.exp(-((q_ - a) / .006) ** 2) * np.sign(q_ - a) * 9 for a, b in gap if b == s); x0, y0 = tw * (.5 + (.5 - lead) * wd * .0 + (lead - .5) * -.0), th - 8 - q_ * .93 * th; cx = tw * (.5 + (.5 - lead) * .5 * wd * 1.0 * -1 * -1) if 0 else tw * (.5 + (.5 - lead) * wd); k = float(np.clip(.52 + .035 * np.cos(q_ * 90) + g.normal(0, .07) + .10 * (w > 0) * 0, 0, 1)); j = g.normal(0, 14) * down * (q_ < .3); ln((cx, y0), (cx + s * w, y0 - .10 * th * (.35 + .4 * q_) - off + j), 3, k)
            ln((tw * (.5 + (.5 - lead) * wd), th - 2), (tw * (.5 + (.5 - lead) * wd), .08 * th), 6 if t in (0, 1, 4) else 4, .92)
        im[(t // 4) * th:(t // 4 + 1) * th, (t % 4) * tw:(t % 4 + 1) * tw] = ti
    im[..., :3] = enc(im[..., :3]); cv2.imwrite(path, np.round(im * 255).astype(np.uint8))
feather_picture(OUT + "/T_Kite_feathers_Color.png")
def spread(V_, k):
    d = np.full(len(V_), 9.); o = [0]
    for _ in range(min(k, len(V_)) - 1): d = np.minimum(d, np.linalg.norm(V_ - V_[o[-1]], axis=1)); o.append(int(np.argmax(d)))
    return np.array(o)
Vv, Ff, Uu, Cc, Nn, WW, n = [], [], [], [], [], [], 0; WD = {0: .064 / .84, 1: .105 / .86, 2: .225 / .92, 3: .21 / .95, 4: .050 / .84, 5: .090 / .80, 6: .26 / .92, 7: .20 / .92, 8: .24 / .92}; CU = {0: .060, 1: .03, 2: -.035, 3: .08, 4: .05, 5: .13, 6: -.34, 7: .02, 8: -.13}
for (p, x, y, z, k, t, W) in FE:
    big = len(p) <= 33; cap = len(p) if big else 330 if (np.abs(p[:, 0]).mean() > .15) else 300; j = np.arange(len(p)) if big else spread(p, cap); grow = 1. if big else 1.45; p, x, y, z, k, t = p[j], x[j], y[j], z[j] * grow, k[j], t[j]; no = np.cross(x, y); rows = 6 if k[0] in (0, 4) and big else 4 if big else 3; us = np.linspace(0, 1, rows)
    for i in range(len(p)):
        kd = int(k[i]); wd = z[i] * WD[kd] * (1.25 if not big else 1.08); ld = {0: .28, 1: .38, 4: .32}.get(kd, .5); cx = -(.5 - ld) * wd * 2 * (.84 if kd in (0, 4) else .86 if kd == 1 else 1); cols = (-1, 0, 1) if kd in (0, 1, 4) else (-1, 1); G = []
        for u in us:
            for c_ in cols: G.append(p[i] + y[i] * z[i] * (u * 1.04 - .02) + x[i] * (c_ * wd + cx) + no[i] * (CU[kd] * u ** 2.2 * z[i] - (.10 * wd if c_ else 0) + .0008))
        m = len(cols); Vv.append(A(G)); Ff.append(A([[a * m + b, a * m + b + 1, (a + 1) * m + b + 1, (a + 1) * m + b] for a in range(rows - 1) for b in range(m - 1)]) + n); n += rows * m; tl = {6: 2, 7: 7, 8: 2}.get(kd, kd); Uu.append(A([((tl % 4 + .004 + .992 * (c_ + 1) / 2) / 4, 1 - (tl // 4 + .996 - .992 * u) / 2) for u in us for c_ in cols])); Cc.append(np.tile(np.clip(t[i] * .5, 0, 1), (rows * m, 1))); Nn.append(np.tile(no[i], (rows * m, 1))); WW.append((rows * m, {b: float(w[j[i]]) for b, w in W.items()}))
for X_, ln in strands[::3]:                                                                   # the air-moss: wide soft cards
    a, b = X_[0], X_[-1]; d = b - a; s_ = unit(np.cross(d, rg.normal(0, 1, 3))) * .034; c0 = a + d * .5 + A([0, 0, .012]); Vv.append(A([a - s_, a + s_, c0 - s_, c0 + s_, b - s_, b + s_])); Ff.append(A([(0, 1, 3, 2), (2, 3, 5, 4)]) + n); n += 6; Uu.append(A([((2 + .01 + .98 * i) / 4, .01 + .48 * u) for u in (0, .5, 1) for i in (0, 1)])); Cc.append(np.tile((.12, .137, .115), (6, 1))); Nn.append(np.tile((0, 0, 1.), (6, 1))); WW.append((6, {"body": 1.}))
cv = np.concatenate(Vv); co = add("KiteFeathers", cv, np.concatenate(Ff), mat("KiteFeathers"), np.concatenate(Cc)); li = np.empty(len(co.data.loops), np.int32); co.data.loops.foreach_get("vertex_index", li); co.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.concatenate(Uu)[li].astype(np.float32).ravel()); co.data.normals_split_custom_set_from_vertices([tuple(q) for q in np.concatenate(Nn)]); WC = {}; o = 0
for m, W in WW: [WC.setdefault(b, np.zeros(len(cv))).__setitem__(slice(o, o + m), w) for b, w in W.items()]; o += m
V_, F_, n = [], [], 0
for c, r in cups: v, f = ball_mesh((0, 0, 0), 1., (0, 0, 1), 7, 0, .4)[:2]; V_.append(c + v * (r, r, r * .34)); F_.append(f + n); n += len(v)
wa = add("KiteWater", np.concatenate(V_), np.concatenate(F_), mat("KiteWater")); tri = lambda o: (o.data.calc_loop_triangles(), len(o.data.loop_triangles))[1]; print("feather cards", tri(co), "water", tri(wa)); S = bpy.context.scene; ob = X.skeleton(S); ob.name = ob.data.name = "KiteRig"; X.bind(lo, ob, WV); X.bind(co, ob, WC); X.bind(wa, ob, {"body": 1.}); X.fly(ob, False); S.frame_start, S.frame_end, S.render.fps = 1, X.LOOP, 30; S.frame_set(1); fbx(OUT + "/SK_Cloud_forest_kite.fbx", [ob, lo, co, wa], True)
json.dump(dict(note="Ideas for the game, not coded yet. Metres, seconds and degrees.", wingspan=round(float(np.ptp(cv[:, 0])), 2), circle_radius=X.RAD, seconds_per_circle=X.LOOP / 30, lean=19, lean_when_pouring=60, pours_from_frame=X.SHED[0], pours_to_frame=X.SHED[1], cups=[dict(at=np.round(c, 3).tolist(), size=round(r, 4)) for c, r in cups]), open(OUT + "/flight.json", "w"), indent=0); print("DONE")
