"""
light_ahuehuete.py  -  the Drowned ahuehuete for the headset.
SM_Ahuehuete       trunk, limbs, raft roots, gold lichen and hanging leaf cards. Zero point = the middle of the tree at water level
SM_Hyacinth_A..E   five floating rosettes to place again and again round the raft (places.json says where), each free to bob on its own
SM_Canoe           the dugout
The water itself is not made here: Unreal has its own.
Run: python3 light_ahuehuete.py <Drowned_ahuehuete.blend> <folder for the results>
"""
from light_props import *; import json, ahuehuete as H
src, out = sys.argv[1], sys.argv[2].rstrip("/"); OUT = out + "/Drowned_ahuehuete"; os.makedirs(OUT, exist_ok=True)
def part(p, keep, tris):
    """Only the faces where keep is true."""
    f = p.f[keep[p.f].all(1)]; u, j = np.unique(f, return_inverse=True); q = Piece(p.v[u], j.reshape(-1, 3), p.c[u], tris, p.rough); q.rv, q.ex = p.rv[u], p.ex[u]; return q
def grids(p, sizes, pick):
    """A piece made of many tubes or blades laid out in rows: keep a few rows and a few sides of each. sizes = [(rows, sides, closed), ...]"""
    V_, F_, o, n = [], [], 0, 0; N = vnorm(p.v, p.f)
    for r, m, closed in sizes:
        ri, ci = pick(r, m, closed); I = (np.array(ri)[:, None] * m + np.array(ci)[None]).ravel() + o; a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); F = F[:, ::-1] if (vnorm(p.v[I], F) * N[I]).sum() < 0 else F; V_.append(p.v[I]); F_.append(F + n); n += len(I); o += r * m + (2 if closed else 0)
    assert o == len(p.v), (o, len(p.v)); p.low = (np.concatenate(V_), np.concatenate(F_)); return p
ring_ = lambda a, b: lambda r, m, c: (np.unique(np.linspace(0, r - 1, a).astype(int)), np.unique(np.linspace(0, m, b, endpoint=False).astype(int)) if c else np.unique(np.linspace(0, m - 1, b).astype(int)))
def cypress_picture(path, n=1024, seed=4):
    """Four hanging sprays side by side: a bending stalk, side stalks, and soft paired needles, each lit a little differently. Alpha = where there is leaf."""
    g = np.random.default_rng(seed); im = np.zeros((n, n, 4), np.float32); im[..., :3] = (.045, .085, .018); w = n // 4; srgb = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); P = lambda q: [np.round(np.array(q) * 16).astype(np.int32)]
    for k in range(4):
        x0 = k * w + w / 2; lo, hi = k * w + 5, (k + 1) * w - 5
        for s in range(12):
            a = (s / 11 - .5) * 1.25 + g.normal(0, .07); L = n * g.uniform(.50, .95); t = np.linspace(0, 1, 60); sx = x0 + np.sin(a) * L * .34 * t + 16 * np.sin(t * 5 + s); sy = 10 + L * t * np.cos(a * .5); tone = g.uniform(.55, 1.35); col = A([.060, .110, .020]) * tone; cv2.polylines(im, P(np.c_[np.clip(sx, lo, hi), sy]), False, (.10, .075, .040, 1.), 2, cv2.LINE_AA, 4)
            for i in range(2, 60):
                for sd in (-1, 1):
                    ln = 34 * np.sin(np.pi * (.12 + .80 * t[i])) ** .7 * g.uniform(.7, 1.15); e = (sx[i] + sd * ln * .80, sy[i] + ln * .95)
                    if lo < e[0] < hi and e[1] < n - 4 and lo < sx[i] < hi: cv2.line(im, tuple(P((sx[i], sy[i]))[0]), tuple(P(e)[0]), (*(col * g.uniform(.75, 1.5)), 1.), 2, cv2.LINE_AA, 4)
    im[..., :3] = np.clip(srgb(im[..., :3]), 0, 1); cv2.imwrite(path, np.round(im[..., [2, 1, 0, 3]] * 255).astype(np.uint8))
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; S.frame_set(1); ob = bpy.data.objects
for o in ob:
    if o.type == "EMPTY": o.animation_data_clear(); o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
bpy.context.view_layer.update(); tr = piece(ob["Trunk"], 0, .8); z = tr.v[:, 2]; low, top = part(tr, z < 5.35, 11500), part(tr, z > 4.60, 6000); low.grain = top.grain = (9., .35); lb = piece(ob["Limbs"], 0, .8); k = len(lb.v) // (260 * 90 + 2); lb = grids(lb, [(260, 90, True)] * k, ring_(12, 9)); lb.grain = (9., .35); rt = piece(ob["RaftRoots"], 0, .7); rt = grids(rt, [(150, 22, True)] * 64 + [(110, 22, True)] * 70, ring_(8, 5)); bo = piece(ob["Boughs"], 4200, .8); L = lichen(2100, (0, 0, 0), .045); tips = [(np.array(o.matrix_world.translation), o.scale[0]) for o in ob if o.name.startswith("Tuft")]; ca = piece(ob["Canoe"], 900, .6); M = np.array(ob["Canoe"].matrix_world); ca.v = (ca.v - M[:3, 3]) @ M[:3, :3]
clear(); lo1, _ = light("Ahuehuete_low", [low], OUT, 4096, .0015); lo2, _ = light("Ahuehuete_top", [top, lb, bo], OUT, 4096, .0008); lo3, _ = light("Ahuehuete_raft", [rt], OUT, 2048, .0012)
v, f = L; li_ = add("Lichen", v, f, mat("LichenGlow", (.62, .40, .10), .6)); li_.data.uv_layers.new(name="UVMap"); cypress_picture(OUT + "/T_Ahuehuete_Leaves.png"); g = np.random.default_rng(6); V_, F_, U_, N_, n = [], [], [], [], 0; mid = A([0, 0, 14.])
for i in g.permutation(len(tips))[:2600]:
    p, s = tips[i]; a0 = g.uniform(0, 7)
    for q in range(2): a = a0 + q * 1.57 + g.normal(0, .2); w = A([np.cos(a), np.sin(a), 0]) * .62 * s; h = A([g.normal(0, .18), g.normal(0, .18), -1.]) * g.uniform(1.5, 2.1) * s; c = p + A([0, 0, .30]); V_ += [c - w, c + w, c + w + h, c - w + h]; F_.append((n, n + 1, n + 2, n + 3)); n += 4; k = g.integers(0, 4) / 4; U_ += [(k + .004, .996), (k + .246, .996), (k + .246, .004), (k + .004, .004)]; d = unit(p - mid + (0, 0, 3)); N_ += [d] * 4
cd = add("LeafCards", np.array(V_), np.array(F_), mat("LeafCards")); idx = np.zeros(len(cd.data.loops), np.int32); cd.data.loops.foreach_get("vertex_index", idx); cd.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(U_)[idx].astype(np.float32).ravel()); cd.data.normals_split_custom_set_from_vertices([tuple(q) for q in np.array(N_).tolist()])
for o, nm in ((lo1, "Low"), (lo2, "Top"), (lo3, "Raft")): o.data.materials.clear(); o.data.materials.append(mat("Bark" + nm))
print("  lichen", len(f), "cards", len(F_) * 2, flush=True); fbx(OUT + "/SM_Ahuehuete.fbx", [lo1, lo2, lo3, li_, cd])
# ------------------------------------------------ the five rosettes share one picture
clear(); P = []; kinds = [H.hyacinth(s, s in (1, 4)) for s in range(5)]
for i, (a, b) in enumerate(kinds):
    for L_, rough, pk in ((a, .22, None), (b, .5, None)):
        if not L_: continue
        v, f, c = H.merge(L_); p = Piece(v + (i * 4., 0, 0), f, c, 0, rough, float(i)); p.rv = np.full(len(v), rough); p.ex = np.zeros((len(v), 2)); sz = [{2082: (80, 26, True), 930: (30, 31, False), 842: (60, 14, True), 144: (16, 9, False)}[len(q[0])] for q in L_]; P.append(grids(p, sz, lambda r, m, c: {(80, 26): ([0, 12, 24, 38, 56, 79], range(0, 26, 4)), (30, 31): ([0, 3, 9, 16, 23, 29], [0, 8, 15, 22, 30]), (60, 14): ([0, 30, 59], [0, 5, 10]), (16, 9): ([0, 8, 15], [0, 4, 8])}[(r, m)]))
lo, tag = light("Hyacinth", P, OUT, 2048, .0012); me = lo.data; fv = np.array([q.vertices for q in me.polygons]); co = np.array([q.co for q in me.vertices]); uv = np.empty(len(me.loops) * 2, np.float32); me.uv_layers[0].data.foreach_get("uv", uv); uv = uv.reshape(-1, 3, 2)
for i, nm in enumerate("ABCDE"): s = tag[fv[:, 0]] == i; u, j = np.unique(fv[s], return_inverse=True); o = add("Hyacinth" + nm, co[u] - (i * 4., 0, 0), j.reshape(-1, 3), me.materials[0]); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", uv[s].astype(np.float32).ravel()); fbx(OUT + "/SM_Hyacinth_%s.fbx" % nm, [o]); print("  rosette", nm, int(s.sum()))
g = np.random.default_rng(15); at = []
while len(at) < 78:                                                                     # the same places as in the big model
    a, rr = g.uniform(0, 2 * np.pi), 6.6 + 4.6 * g.random() ** .6; p = A([rr * np.cos(a), rr * np.sin(a), .02]); s = g.uniform(.75, 1.35)
    if all(np.linalg.norm(p[:2] - q[:2]) > .62 * (s + t) for q, t, _ in at) and not abs(((a - 4.05 + np.pi) % (2 * np.pi)) - np.pi) < .17: at.append((p, s, int(g.integers(0, 5))))
json.dump([dict(kind="ABCDE"[k], x_m=round(float(p[0]), 3), y_m=round(float(p[1]), 3), turn_deg=round(float(g.uniform(0, 360)), 1), size=round(float(s), 3)) for p, s, k in at], open(OUT + "/places.json", "w"), indent=0)
clear(); lo, _ = light("Canoe", [ca], OUT, 1024, .003); fbx(OUT + "/SM_Canoe.fbx", [lo]); print("DONE")
