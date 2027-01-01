"""
light_vanilla.py  -  the Strangling vanilla for the headset, with its "Squeeze" shape.
Every point of the light plant is one of the fine plant's own points, so the squeezed shape comes across exactly.
Every stem, leaf and petal is unrolled into a neat strip, and all the strips are packed into one picture.
Run: python3 light_vanilla.py <Strangling_vanilla.blend> <folder for the results>
"""
from light_props import *; import vanilla as Z
src, out = sys.argv[1], sys.argv[2].rstrip("/"); NAME = "Strangling_vanilla"
def key_rows(X, r, eps):
    """Which rings of a stem matter: start with the two ends, then keep adding the one that is furthest off the straight line."""
    Q = np.c_[X, r * 1.5]; keep = [0, len(Q) - 1]; todo = [(0, len(Q) - 1)]
    while todo:
        a, b = todo.pop()
        if b - a < 2: continue
        d = Q[b] - Q[a]; t = np.clip(((Q[a:b + 1] - Q[a]) @ d) / (d @ d + 1e-12), 0, 1); e = np.linalg.norm(Q[a:b + 1] - Q[a] - t[:, None] * d, axis=1); i = int(e.argmax())
        if e[i] > eps: keep.append(a + i); todo += [(a, a + i), (a + i, b)]
    return sorted(set(keep))
def strip(v, n, m, ri, ci, closed):
    """Picks rings ri and sides ci out of a grid of n x m points. Returns the chosen point numbers, faces, picture places 0-1, and the real width and length."""
    ci = list(ci) + ([ci[0]] if closed else []); I = (np.array(ri)[:, None] * m + np.array(ci)[None]).ravel(); G = v[I].reshape(len(ri), len(ci), 3); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G, axis=0), axis=2).mean(1))]; w = np.linalg.norm(np.diff(G, axis=1), axis=2).sum(1).max(); a = np.array(ci, float); a = np.linspace(0, 1, len(ci)) if closed else a / a[-1]; U = np.stack(np.meshgrid(L / L[-1], a, indexing="ij"), -1).reshape(-1, 2)[:, ::-1]; return I, G2(len(ri), len(ci)), U, w, L[-1]
def parts(kind, L):
    """Turns each fine part into (numbers, faces, places, width, length, picture weight). None = leave it out."""
    R = []
    for i, (v, f, c, r) in enumerate(L):
        k = len(v)
        def tube_(seg, sides, eps, wt): n = (k - 2) // seg; G = v[:n * seg].reshape(n, seg, 3); X = G.mean(1); rr = np.linalg.norm(G - X[:, None], axis=2).mean(1); return (*strip(v, n, seg, key_rows(X, rr, eps), np.round(np.arange(sides) * seg / sides).astype(int).tolist(), True), wt)
        if kind == "Vine": q = tube_(26, 6, .013, 1.)
        elif kind == "Root": q = tube_(8, 3, .022, .9) if i % 5 < 3 else None
        elif kind == "Leaf": q = (*strip(v, 44, 19, [0, 3, 9, 18, 30, 38, 43], [0, 9, 18], False), 1.25)
        elif kind == "Pod": q = tube_(20 if k == 1802 else 14, 5, .008, 1.1)
        elif k == 510: q = (*strip(v, 34, 15, [0, 9, 20, 33], [0, 7, 14], False), 1.9)                      # the arms of the flower
        elif k == 18000: q = (*strip(v, 60, 150, [0, 24, 45, 59], list(range(0, 150, 9)) + [149], False), 1.9)   # its lip
        else: q = tube_(*{1982: (22, 6, .008, 1.2), 110: (9, 3, .02, 1.2), 642: (16, 5, .010, 1.4), 386: (16, 4, .02, 1.5)}[k])
        R.append(q)
    return R
def pack(W, H, pad):
    """Stands all the strips side by side on shelves, tallest first, and finds the biggest scale at which they all fit."""
    o = np.argsort(-H)
    def go(s):
        x = y = sh = 0.; P = np.zeros((len(W), 2))
        for i in o:
            w, h = W[i] * s + pad, H[i] * s + pad
            if x + w > 1: x, y, sh = 0., y + sh, 0.
            if w > 1 or y + h > 1: return None
            P[i] = (x + pad / 2, y + pad / 2); x += w; sh = max(sh, h)
        return P
    a, b = .001, 2.
    for _ in range(40):
        m = (a + b) / 2
        if go(m) is None: b = m
        else: a = m
    return go(a), a
# ------------------------------------------------ the same plant, grown slack and squeezed
bpy.ops.wm.open_mainfile(filepath=src); bpy.context.scene.frame_set(1); rp = piece(objs("LostRope")[0], 1700, .85); st = [(p[0], p[1], p[2], p[3]) for p in Z.stump()][:1]; (A0, _, _), (A1, _, _) = Z.grow(0.), Z.grow(1.)
chk = np.concatenate([q[0] for q in A0["Vine"]]); o = bpy.data.objects["VanillaVine"]; X = np.empty(len(o.data.vertices) * 3, np.float32); o.data.vertices.foreach_get("co", X); print("  same plant as the Blender file:", X.size // 3 == len(chk) and np.abs(X.reshape(-1, 3) - chk).max() < 1e-4, flush=True)
T_ = []                                                                                 # (kind, fine part, squeezed points, strip)
for kind in ("Vine", "Leaf", "Root", "Flower", "Pod"):
    for p0, p1, q in zip(A0[kind], A1[kind], parts(kind, A0[kind])):
        if q is not None: T_.append((kind, p0, p1[0], q))
v, f, c, r = st[0]; T_.append(("Stump", st[0], v, (*strip(v, 560, 520, [0, 40, 110, 200, 300, 400, 480, 538, 552, 559], list(range(0, 520, 20)), True), .8)))
W = np.array([t[3][3] * t[3][5] for t in T_]); H = np.array([t[3][4] * t[3][5] for t in T_]); turn = (H > 6.2) ; P_, s = pack(W, H, 5 / 4096); print("  strips", len(T_), "picture: %.0f points per metre" % (s * 4096), flush=True)
pieces, sq, groups = [], [], {}
for i, (kind, (v, f, c, r), v1, (I, F, U, w, h, wt)) in enumerate(T_):
    N = vnorm(v, np.asarray(f) if np.asarray(f).shape[1] == 4 else np.c_[f, np.asarray(f)[:, 2]])[I]; F = F[:, ::-1] if (vnorm(v[I], F) * N).sum() < 0 else F
    g = (kind, i if kind in ("Vine", "Stump") else i // (110 if kind == "Root" else 25)); groups.setdefault(g, []).append((v, f, c, r, v1[I], v[I], F, P_[i] + U * (w * wt * s, h * wt * s)))
for g, Q in groups.items():
    hv, hf, hc, hr, l1, l0, lf, lu, n, k = [], [], [], [], [], [], [], [], 0, 0
    for v, f, c, r, s1, s0, F, U in Q: f = np.asarray(f); f = f if f.shape[1] == 4 else np.c_[f, f[:, 2]]; hv.append(v); hf.append(f + n); hc.append(np.broadcast_to(c, (len(v), 3))); hr.append(r); l1.append(s1); l0.append(s0); lf.append(F + k); lu.append(U); n += len(v); k += len(s0)
    p = Piece(np.concatenate(hv), np.concatenate(hf), np.clip(np.concatenate(hc), 0, 1), 0, .5, low=(np.concatenate(l0), np.concatenate(lf), np.concatenate(lu))); p.rv = np.concatenate(hr); p.ex = np.zeros((len(p.v), 2)); pieces.append(p); sq.append(np.concatenate(l1))
    if g[0] == "Stump": p.grain = (7., .4)
tri = {}; [tri.__setitem__(g[0], tri.get(g[0], 0) + len(p.low[1]) * 2) for g, p in zip(groups, pieces)]; print("  triangles:", tri, flush=True); pieces.append(rp); del A0, A1, T_, groups; clear()
lo, _ = light(NAME, pieces, out + "/" + NAME, 4096, .001, split=.965); S1 = np.concatenate(sq); V0 = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", V0); V0 = V0.reshape(-1, 3); print("  points in order:", np.abs(V0[:len(S1)] - np.concatenate([p.low[0] for p in pieces[:-1]])).max() < 1e-4); V1 = V0.copy(); V1[:len(S1)] = S1; lo.shape_key_add(name="Basis"); k = lo.shape_key_add(name="Squeeze"); k.data.foreach_set("co", V1.astype(np.float32).ravel()); k.value = 0
ar = skeleton("VanillaRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(V0))); fbx(out + "/%s/SK_%s.fbx" % (NAME, NAME), [ar, lo]); print("DONE")
