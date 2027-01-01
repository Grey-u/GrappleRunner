"""
light_goliath.py  -  the Goliath swallowtail for the headset.
SK_Goliath_swallowtail: 18 bones and one action, Fly (180 frames: strong beats, a glide, twice). Three materials: body, wings, fur cards.
The wings keep their real painted scales: both wings share one picture. Their Mask: red = roughness, green = how much sunlight goes through, blue = where there are scales.
The fur is painted on a slightly fatter body, with soft cards of painted hairs laid over it (a third material). The game moves the animal round the player; flight.json says how fast and how close.
Run: python3 light_goliath.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/GoliathSwallowtail")); import goliath_swallowtail as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Goliath_swallowtail"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, WT = [], []
S1, S2 = X.sheet("f", 260, 150), X.sheet("h", 170, 150); SD = ((1, ".R"), (-1, ".L")); four = lambda W, n: {k + n: W[:, i] for i, k in enumerate(("arm", "hand", "tip", "trail"))}
def put(v, f, c, ro, tris, w, low=None): p = Piece(v, f, c, tris, ro, bone=len(PC), low=low); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); PC.append(p); WT.append(w)                 # w = bone weights of the fine points
one = lambda b: (lambda v: {b: np.ones(len(v))})
# arm, fingers and veins: tubes with fewer sides and rings
BL, BP = X.bones_(S1, S2)
def thin(v, f, rings, sides):
    """Keep a few rings and sides of a tube."""
    seg = int(f[0].max() - f[0].min()) - 0; seg = next(s for s in (18, 12, 10, 7) if (len(v) - 2) % s == 0 and f[0].tolist() == [0, 1, s + 1, s]); m = (len(v) - 2) // seg; r = np.unique(np.linspace(0, m - 1, rings).astype(int)); c = np.linspace(0, seg, sides, endpoint=False).astype(int); i = (r[:, None] * seg + c[None]); j = np.roll(i, -1, 1); q = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); u, k = np.unique(q, return_inverse=True); g = v[u]; F = k.reshape(-1, 4); N = vnorm(v, f)[u]; return g, (F if (vnorm(g, F) * N).sum() > 0 else F[:, ::-1])
for s, n in SD:
    for i, ((v, f, c), q) in enumerate(zip(BL, BP)):
        big = i == 0; fing = 1 <= i <= 4; lv, lf = thin(v, f, 9 if big else 15 if fing else 8, 7 if big else 5 if fing else 3); M = A([s, 1, 1]); ff, lf = (f, lf) if s > 0 else (f[:, ::-1], lf[:, ::-1]); put(v * M, ff, c, .5, 0, (lambda W, n: lambda v: four(W, n))(X.wing_weights(q), n) if q is not None else one("hind" + n), (lv * M, lf))
# body: the coat as one soft shape
def coat(v, c, f1=150, seed=3): n1, n2 = noise(v * (1, .22, 1), f1, seed, 3), noise(v, 42, seed + 1, 3); return np.clip(c * (1 + .55 * n1 + .35 * n2)[:, None], 0, 1)
C, _ = X.clay_body(); v, f, N = X.skin_of(C, .0024); c, ab = X.body_paint(v, N); y = v[:, 1]; a1, a2 = ss(-.055, -.085, y), ss(-.17, -.23, y); bw = lambda y: (lambda a1, a2: {"body": 1 - a1, "abd1": a1 * (1 - a2), "abd2": a1 * a2})(ss(-.055, -.085, y), ss(-.17, -.23, y)); fat = .0115 * (1 - ab) + .0035 * ab; fat = fat * ss(.162, .128, y) - .012 * ss(.140, .165, y);                          # the neck slims down inside the head, or it would cover the eyes
put(v + N * (fat * (1 + .22 * noise(v * (1, .3, 1), 60, 5, 3)))[:, None], f, coat(v, c * 1.15), .8, 2200, lambda q, y=y: bw(y))
HC, hm, HN, lf_ = X.head(); hv, hf, hc = hm; h = hv - X.HB; den = np.clip(ss(.022, -.006, h[:, 1] + .25 * np.abs(h[:, 2] - .005)) + .55 * ss(-.010, -.026, h[:, 2]) * ss(.064, .03, h[:, 1]), 0, 1); fc = mixc(mixc((.055, .033, .024), (.125, .075, .050), np.clip(.5 + .6 * noise(hv, 22, 5, 3), 0, 1)), (.40, .29, .15), ss(-.008, -.026, h[:, 2]) * .85); eyd = np.linalg.norm(np.c_[np.abs(h[:, 0]), h[:, 1:]] - A([.0215, .030, .0035]), axis=1); den = den * ss(.008, .014, eyd); put(hv + HN * (den * .0045)[:, None], hf, mixc(hc, coat(hv, fc, 200), ss(.02, .9, den)), .5 + .3 * den, 3600, one("head"))
E_, Fe, Le = X.small(); nl = X.noseleaf(); put(nl[0], nl[1], nl[2], .48, 320, one("head"))
for s, n in SD:
    k = E_[0][:, 0] * s > 0; ix = np.full(len(k), -1); ix[k] = np.arange(k.sum()); ff = E_[1][k[E_[1]].all(1)]; put(E_[0][k], ix[ff], E_[2][k], .05, 130, one("head")); ev, ef, ec, _ = X.ear(s); n_, m_ = 190, 130; K_ = n_ * m_; r, q = np.array([0, 14, 34, 58, 86, 112, 138, 160, 177, 189]), np.array([0, 16, 36, 56, 73, 92, 112, 129]); I = (r[:, None] * m_ + q[None]).ravel(); tr = lambda p, s=s: p @ X.EARR(s).T + X.EARP(s); V_, F_ = tr(ev), ef[(ef < K_).all(1)]; Vb = V_[K_:2 * K_]; N_ = vnorm(V_, ef); G = G2(len(r), len(q)); a, b = V_[:K_], Vb; G1 = G if (vnorm(a[I], G) * N_[:K_][I]).sum() > 0 else G[:, ::-1]; put(a, F_, ec[:K_], .5, 0, one("ear" + n), (a[I], G1)); put(b, F_[:, ::-1], ec[K_:2 * K_], .5, 0, one("ear" + n), (b[I], G1[:, ::-1]))
def per(v, f, L):
    """Splits joined tubes back into single ones. L = (points along, sides) of each."""
    o = 0
    for a, b in L: k = a * b + 2; g = (f >= o).all(1) & (f < o + k).all(1); yield v[o:o + k], f[g] - o, slice(o, o + k); o += k
for (v, f, s), sd in zip(per(Fe[0], Fe[1], [(120, 10)] * 2), SD): r = [0, 12, 30, 52, 76, 96, 106, 114, 119]; i = A(r)[:, None] * 10 + A([0, 3, 7])[None]; j = np.roll(i, -1, 1); q = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); u, k = np.unique(q, return_inverse=True); g = v[u]; F = k.reshape(-1, 4); F = F if (vnorm(g, F) * vnorm(v, f)[u]).sum() > 0 else F[:, ::-1]; put(v, f, Fe[2][s], .4, 0, one("head"), (g, F))
for s, n in SD: k = Le[0][:, 0] * s > 0; ix = np.full(len(k), -1); ix[k] = np.arange(k.sum()); ff = Le[1][k[Le[1]].all(1)]; put(Le[0][k], ix[ff], Le[2][k], .5, 620, one("leg" + n))
lo, tg = light("Goliath_swallowtail", PC, OUT, 4096, .0015, angle=72); nv = len(lo.data.vertices); q = np.empty(nv * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3).astype(float); WV = {}
for i, p in enumerate(PC):
    k = np.nonzero(tg == i)[0]; j = cKDTree(p.v).query(q[k])[1]
    for b, w in WT[i](p.v).items(): WV.setdefault(b, np.zeros(nv))[k] = w[j]
# wings: few points, the real pictures
fs = X.paint("f", 4096, X.pattern1, X.THIN, X.FING); hs = X.paint("h", 2400, X.pattern2, X.HV + X.STEM[:2], None); T = 4096; hf1 = int(round(T * X.DOM["f"][3] / X.DOM["f"][2])); hh = T - hf1; wh = int(hh * X.DOM["h"][2] / X.DOM["h"][3]); col, mp = np.zeros((T, T, 3), np.uint8), np.zeros((T, T, 3), np.uint8)
for im, a, b in ((col, fs[0], hs[0]), (mp, fs[1], hs[1])): im[T - hf1:] = np.asarray(X.Image.open(a).resize((T, hf1), X.Image.LANCZOS)); im[:hh, :wh] = np.asarray(X.Image.open(b).resize((wh, hh), X.Image.LANCZOS)); im[:hh, wh:] = im[:hh, wh - 1:wh]
ht = cv2.GaussianBlur(mp[..., 0].astype(np.float32) / 255, (0, 0), .8); gx, gy = cv2.Sobel(ht, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(ht, cv2.CV_32F, 0, 1, ksize=3) / 8; nn = np.dstack([-gx * 2.6, gy * 2.6, np.ones_like(ht)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True); mk = np.dstack([np.where(mp[..., 2] > 127, 148, 92).astype(np.uint8), mp[..., 1], mp[..., 2]]); [cv2.imwrite(OUT + "/T_Goliath_wings_%s.png" % k, x[..., ::-1]) for k, x in (("Color", col), ("Normal", np.round((nn * .5 + .5) * 255).astype(np.uint8)), ("Mask", mk))]
Wv, Wf, Wu, WW, o = [], [], [], {}, 0; tot = 2 * (30 * 15 + 22 * 13)
for s, n in SD:
    for nm, (a, b) in (("f", (30, 15)), ("h", (22, 13))):
        Q, z, F, uv = X.sheet(nm, a, b); S_ = S1 if nm == "f" else S2; z = X.onwing(nm, Q, S_); v = X.lay(nm, Q, z) * A([s, 1, 1]); F = F if s > 0 else F[:, ::-1]; F = F if vnorm(v, F)[:, 2].mean() > 0 else F[:, ::-1]; Wv.append(v); Wf.append(F + o); Wu.append(uv * (1, hf1 / T) if nm == "f" else uv * (wh / T, hh / T) + (0, hf1 / T)); k = slice(o, o + len(v)); D = four(X.wing_weights(Q), n) if nm == "f" else {"hind" + n: np.ones(len(v))}; [WW.setdefault(x, np.zeros(tot)).__setitem__(k, y) for x, y in D.items()]; o += len(v)
Wv, Wf, Wu = map(np.concatenate, (Wv, Wf, Wu)); wo = add("Wings", Wv, Wf, mat("GoliathWings")); li = np.empty(len(wo.data.loops), np.int32); wo.data.loops.foreach_get("vertex_index", li); wo.data.uv_layers.new(name="UVMap").data.foreach_set("uv", Wu[li].astype(np.float32).ravel()); wo.data.calc_loop_triangles(); print("wings", len(wo.data.loop_triangles))
# fur: soft cards with painted hairs, laid like roof tiles over the coat
def hairs(path, n=512, seed=4):
    """Four tufts in one picture: hairs that start together at the bottom and end at different heights. Alpha = where there is hair."""
    g = np.random.default_rng(seed); im = np.zeros((2 * n, 2 * n, 4), np.float32); im[..., :3] = .55
    for t in range(4):
        x0, y0 = (t % 2) * n, (t // 2) * n; tile = np.zeros((n, n, 4), np.float32); tile[..., :3] = .55
        for z in np.sort(g.random(230)):
            r = g.uniform(.10, .90); h = (1 - abs(r - .5) * 1.1) * g.uniform(.55, 1.) * .96; u = np.linspace(0, 1, 16); cx = (r + (r - .5) * .12 * u + .035 * np.sin(u * g.uniform(1, 4) + g.uniform(0, 6)) * u) * n; cy = n - 1 - u * h * n; w = (g.uniform(3.2, 6.) * (1 - u ** 1.6) + .5); k = .32 + .62 * z
            for i in range(15): c = float(np.clip(k * (.55 + .65 * u[i]), 0, 1)); cv2.line(tile, (int(cx[i] * 16), int(cy[i] * 16)), (int(cx[i + 1] * 16), int(cy[i + 1] * 16)), (c, c, c, 1.), max(1, int(round(w[i]))), cv2.LINE_AA, 4)
        im[y0:y0 + n, x0:x0 + n] = tile
    cv2.imwrite(path, np.round(np.clip(im, 0, 1) * 255).astype(np.uint8))
def spread(P, k):
    """Picks k points that keep their distance from each other, so there are no bald patches."""
    d = np.full(len(P), 9.); out_ = [0]
    for _ in range(k - 1): d = np.minimum(d, np.linalg.norm(P - P[out_[-1]], axis=1)); out_.append(int(np.argmax(d)))
    return np.array(out_)
hairs(OUT + "/T_Goliath_fur_Color.png"); rg = np.random.default_rng(5); bv = C.skin(A([-.16, -.1, -.12]), A([.16, .2, .14]), .004)[0]; bv = bv[(bv[:, 1] > -.085) & (bv[:, 1] < .160)]; P = bv[spread(bv, 620)]; Np = C.normal(P); ct, _ = X.body_paint(P, Np); lay_ = A([0, -1., -.05]) + P * (3, 0, 0); ln = rg.uniform(.034, .050, len(P)); hp = np.nonzero(den > .22)[0]; hp = hp[spread(hv[hp], 420)]; Ph, Nh = hv[hp], HN[hp]; on = np.r_[np.zeros(620), np.ones(420)]; P, Np, ct, lay_, ln = np.r_[P, Ph], np.r_[Np, Nh], np.r_[ct * 1.25, fc[hp] * 1.1], np.r_[lay_, np.tile((0, -1, -.25), (420, 1))], np.r_[ln, .012 + .016 * ss(.03, -.02, h[hp, 1])]
d = lay_ - (lay_ * Np).sum(1, keepdims=True) * Np; d = X.un(X.un(d) + rg.normal(0, .13, d.shape)); w = X.un(np.cross(d, Np)); ln = ln[:, None]; B0 = P + Np * (ln * .08); m1, tp = B0 + d * ln * .5 + Np * ln * .20, B0 + d * ln + Np * ln * .26; wd = ln * .46; Fv = np.stack([B0 - w * wd, B0 + w * wd, m1 - w * wd, m1 + w * wd, tp - w * wd, tp + w * wd], 1).reshape(-1, 3); k = len(P); Ff = np.concatenate([A([(0, 1, 3, 2), (2, 3, 5, 4)]) + 6 * i for i in range(k)]); tl = rg.integers(0, 4, k); Fu = np.stack([np.stack([(tl % 2 + a) * .5, (tl // 2 + b) * .5], 1) for a, b in ((0, 0), (1, 0), (0, .5), (1, .5), (0, 1), (1, 1))], 1).reshape(-1, 2); fo_ = add("FurCards", Fv, Ff, mat("GoliathFur"), np.clip(np.repeat(ct * rg.normal(1, .22, (k, 1)).clip(.5, 1.6), 6, 0), 0, 1)); li = np.empty(len(fo_.data.loops), np.int32); fo_.data.loops.foreach_get("vertex_index", li); fo_.data.uv_layers.new(name="UVMap").data.foreach_set("uv", Fu[li].astype(np.float32).ravel()); fo_.data.normals_split_custom_set_from_vertices([tuple(q) for q in np.repeat(Np, 6, 0)]); print("fur", 4 * k)
S = bpy.context.scene; ob = X.skeleton(S, S1); ob.name = ob.data.name = "GoliathRig"; X.bind(lo, ob, WV); X.bind(wo, ob, WW); X.bind(fo_, ob, {"body": np.repeat(1 - on, 6), "head": np.repeat(on, 6)}); X.fly(ob, 1.25, False); S.frame_start, S.frame_end, S.render.fps = 1, X.LOOP, 30; S.frame_set(1); fbx(OUT + "/SK_Goliath_swallowtail.fbx", [ob, lo, wo, fo_], True)
json.dump(dict(note="Ideas for the game, not coded yet. Metres and seconds.", wingspan=round(float(np.ptp(Wv[:, 0])), 2), circle_radius=1.25, seconds_per_circle=6, lean_into_turn_degrees=25, never_closer_than=.9, ears="turn bones ear.R and ear.L towards the nearest player; the head follows 20 degrees"), open(OUT + "/flight.json", "w"), indent=0); print("DONE")
