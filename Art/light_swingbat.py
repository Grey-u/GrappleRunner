"""
light_swingbat.py  -  the Swing-chain bat for the headset.
SK_Swing_bat: ONE bat, already hanging: its feet are at 0 and its clasped thumbs at 60 cm below. The game makes a chain by hanging each bat on the "grip" bone of the one above.
4 bones (root, neck, grip, bloom) and one action, Hang (216 frames: it looks about). The extra shape "Open" (0 to 1) opens its wings.
SM_Hook_bloom: the big flower with the glowing throat. Hang it on the grip of the lowest bat and put the hook point there.
Materials: skin, wings (Mask: red = roughness, green = light that goes through), soft fur cards, and petals that carry their colour on their corners.
Run: python3 light_swingbat.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/SwingBat")); import swing_bat as X; import json
out = sys.argv[1].rstrip("/"); OUT = out + "/Swing_bat"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC, WT = [], []; turn = lambda v: np.asarray(v, float) * (-1, 1, -1); g = np.random.default_rng(5); un = X.un
def put(v, f, c, ro, tris, b, low=None): p = Piece(turn(v), f, c, tris, .6, bone=len(PC), low=(turn(low[0]), low[1]) if low else None); p.rv = np.broadcast_to(ro, (len(v),)).astype(float); p.ex = np.zeros((len(v), 2)); PC.append(p); WT.append(b)
def thin(v, f, seg, r, c): i = A(r)[:, None] * seg + A(c)[None]; j = np.roll(i, -1, 1); q = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); u, k = np.unique(q, return_inverse=True); w = v[u]; F = k.reshape(-1, 4); return w, (F if (vnorm(w, F) * vnorm(v, f)[u]).sum() > 0 else F[:, ::-1])
def split(v, f, c, sizes):
    """Takes a joined mesh apart again, by the number of points in each part."""
    o = 0
    for k in sizes: m = (f >= o).all(1) & (f < o + k).all(1); yield v[o:o + k], f[m] - o, c[o:o + k]; o += k
O, hd = X.parts(False); NK = X.NK
def coat(v, D, c, grow):
    """The colour of the nearest hairs, painted on the skin below them."""
    P, N_, lay, ln, hc, _ = D; d, j = cKDTree(P).query(v, 14); w = np.exp(-(d / .006) ** 2) + 1e-6; h = (hc[j] * w[..., None]).sum(1) / w.sum(1)[:, None]; near = ss(.008, .003, d[:, 3]); st = 1 + .40 * noise(v * (1, 1, .25), 70, 3, 3) + .22 * noise(v, 30, 4, 3); return mixc(c, np.clip(h * st[:, None] * .95, 0, 1), near), near * grow
v, f, c = O["skin"]; N = vnorm(v, f); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; c2, gr = coat(v, O["fur"], c, .008); put(v + N * gr[:, None], f, c2, .5 + .25 * (gr > .002), 3000, "root")
v, f, c, ro = O["head"]; N = vnorm(v, f); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; h = hd.l(v); c2, gr = coat(v, O["headfur"], c, .0030); put(v + N * gr[:, None], f, c2, ro, 1700, "neck")
for s in (1, -1): ec = hd.w(A(X.EYE) * (s, 1, 1)); fw = hd.v(unit((s * .78, .62, .06))); er = X.ER * X.HSZ; v, f, c = next(split(*[q for q in O["eyes"]], [64 * 64])) if s > 0 else list(split(*O["eyes"], [64 * 64] * 2))[1]; put(v, f, c, .05, 0, "neck", ball_mesh(ec, er, fw, 12, .10, .4)[:2])
for v, f, c in split(*O["lids"], [72 * 10 + 2] * 2): put(v, f, c, .5, 0, "neck", thin(v, f, 10, np.linspace(0, 71, 13).astype(int), (0, 3, 5, 8)))
I = (A([0, 8, 18, 30, 42, 54, 63, 69])[:, None] * 41 + A([0, 7, 14, 20, 26, 33, 40])[None]).ravel(); G = G2(8, 7)
for v, f, c in split(*O["ears"], [70 * 41] * 2):
    Ne = vnorm(v, f)
    for sd in (1, -1): a = v + Ne * .0005 * sd; put(a, f if sd > 0 else f[:, ::-1], c, .45, 0, "neck", (a[I], G if (vnorm(v[I], G) * Ne[I]).sum() * sd > 0 else G[:, ::-1]))
v, f, c = O["claws"]; put(v, f, c, .3, 300, "root"); v, f, c = O["vine"]; put(v, f, c, .5, 1400, "root"); lo, tg = light("Swing_bat", PC, OUT, 2048, .002, angle=72); nv = len(lo.data.vertices); WV = {}
for i, b in enumerate(WT): WV.setdefault(b, np.zeros(nv))[tg == i] = 1.
# wings: the painted leaf-skin as one square picture. Across = from finger to body, up = from arm to free edge
T = 1024; n_, q_ = T, 257; va, vb, _, col, ro = X.wing_mesh(n_, q_); Q = 4 * (q_ - 1) + 1; cimg = cv2.resize(col.reshape(n_, Q, 3).astype(np.float32), (T, T), interpolation=cv2.INTER_AREA); rel = cv2.resize(X.wing_mesh.rel.reshape(n_, Q).astype(np.float32), (T, T)); rimg = cv2.resize(ro.reshape(n_, Q).astype(np.float32), (T, T)); xs = np.linspace(0, 4, T); bone = sum(np.exp(-((xs - k) / .035) ** 2) for k in (0, 1, 2))[None, :, None]; cimg = cimg * (1 - bone) + A([.085, .050, .060]) * bone; gx, gy = cv2.Sobel(rel, cv2.CV_32F, 1, 0, ksize=3) / 8 * 900, cv2.Sobel(rel, cv2.CV_32F, 0, 1, ksize=3) / 8 * 1500; nn = np.dstack([-gx, -gy, np.ones_like(rel)]); nn /= np.linalg.norm(nn, axis=2, keepdims=True); sr = lambda c: np.clip(1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055, 0, 1); up = lambda im: np.round(np.clip(im[::-1], 0, 1) * 255).astype(np.uint8)
cv2.imwrite(OUT + "/T_Swing_bat_wings_Color.png", up(sr(cimg)[..., ::-1])); cv2.imwrite(OUT + "/T_Swing_bat_wings_Normal.png", up((nn * .5 + .5)[..., ::-1])); cv2.imwrite(OUT + "/T_Swing_bat_wings_Mask.png", up(np.dstack([0 * rimg, .55 * (1 - bone[..., 0]) * np.ones_like(rimg), rimg])))
def mesh(nm, V_, F_, U_, m_, C_=None):
    n = 0; FF = []
    for a, b in zip(V_, F_): FF.append(np.asarray(b) + n); n += len(a)
    o = add(nm, np.concatenate(V_), np.concatenate(FF), m_, None if C_ is None else np.clip(np.concatenate(C_), 0, 1))
    if U_ is not None: li = np.empty(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.concatenate(U_)[li].astype(np.float32).ravel())
    o.data.calc_loop_triangles(); print(nm, len(o.data.loop_triangles), flush=True); return o
nr, mc = 10, 5; wa, wb = X.wing(X.CLOSED, .26, nr, mc), X.wing(X.OPEN, .10, nr, mc); qn = wa.shape[1]; uu = np.stack(np.meshgrid(np.linspace(0, 1, nr), np.linspace(0, 1, qn), indexing="ij")[::-1], -1).reshape(-1, 2) * .996 + .002; Va, Vb, Fw, Uw = [], [], [], []; Fa, Fb = X.lines(X.CLOSED, 70), X.lines(X.OPEN, 70); rr = A([0, 12, 25, 36, 47, 58, 69])
for s in (1, -1):
    M = A([s, 1, 1]); F = G2(nr, qn); Va.append(turn(wa.reshape(-1, 3) * M)); Vb.append(turn(wb.reshape(-1, 3) * M)); Fw.append(F if s > 0 else F[:, ::-1]); Uw.append(uu)
    for k in range(3):                                                                    # the long fingers: three-sided canes that lie on the skin's dark lines
        t = rr / 69; r = np.interp(t, [0, .1, .36, .68, 1], [.0085, .0062, .0060, .0045, .0012])
        for L_, Y in ((Va, Fa), (Vb, Fb)): a, _ = tube(Y[k][rr] * M, r, 3); L_.append(turn(a[:21]))
        i = np.arange(21).reshape(7, 3); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); a = Va[-1]; F = F if (vnorm(a, F) * (a - np.repeat(a.reshape(7, 3, 3).mean(1), 3, 0))).sum() > 0 else F[:, ::-1]; Fw.append(F); Uw.append(np.stack([np.full(21, np.clip(k / 4, .002, .998)), np.repeat(t, 3) * .996 + .002], 1))
wo = mesh("Wings", Va, Fw, Uw, mat("SwingBatWings")); wo.shape_key_add(name="Basis"); k = wo.shape_key_add(name="Open"); k.value = 0.; k.data.foreach_set("co", np.concatenate(Vb).astype(np.float32).ravel()); WW = {"root": 1.}
# petals: colour on the corners, no picture
fv, ff, fc, fg = X.flower(); PI = (A([0, 15, 32, 45])[:, None] * 23 + A([0, 11, 22])[None]).ravel(); LI = (A([0, 20, 38, 59])[:, None] * 41 + A([0, 10, 20, 30, 40])[None]).ravel(); np_ = 46 * 23
def few(scale=1.):
    v = [fv[i * np_ + PI] for i in range(5)] + [fv[5 * np_ + LI]]; c = [fc[i * np_ + PI] for i in range(5)] + [fc[5 * np_ + LI]]; f = [G2(4, 3)] * 5 + [G2(4, 5)]; return [a * scale for a in v], f, c
Vp, Fp, Cp = [], [], []
for at, d, z in O["spots"]:
    y = unit(d); x = unit(np.cross(y, (0, 0, -1.))); R = np.stack([x, y, np.cross(x, y)], 1); a, b, c = few(z); n = 0
    for i, j, l in zip(a, b, c): Vp.append(turn(i @ R.T + at)); Fp.append(j); Cp.append(l)
RI = (A([0, 18, 34, 49])[:, None] * 21 + A([0, 10, 20])[None]).ravel()
for v, f, c in split(*O["ruff"], [50 * 21] * 15): Vp.append(turn(v[RI])); Fp.append(G2(4, 3)); Cp.append(c[RI])
po = mesh("Petals", Vp, Fp, None, mat("SwingBatPetals"), Cp)
# fur: soft cards with painted hairs, laid like roof tiles
def tufts(path, n=512, seed=4):
    r_ = np.random.default_rng(seed); im = np.zeros((2 * n, 2 * n, 4), np.float32); im[..., :3] = .55
    for t in range(4):
        tile = np.zeros((n, n, 4), np.float32); tile[..., :3] = .55
        for z in np.sort(r_.random(210)):
            r = r_.uniform(.10, .90); h = (1 - abs(r - .5) * 1.1) * r_.uniform(.55, 1.) * .96; u = np.linspace(0, 1, 16); cx = (r + (r - .5) * .12 * u + .035 * np.sin(u * r_.uniform(1, 4) + r_.uniform(0, 6)) * u) * n; cy = n - 1 - u * h * n; w = r_.uniform(3.2, 6.) * (1 - u ** 1.6) + .5; k = .34 + .60 * z
            for i in range(15): c = float(np.clip(k * (.55 + .65 * u[i]), 0, 1)); cv2.line(tile, (int(cx[i] * 16), int(cy[i] * 16)), (int(cx[i + 1] * 16), int(cy[i + 1] * 16)), (c, c, c, 1.), max(1, int(round(w[i]))), cv2.LINE_AA, 4)
        im[(t // 2) * n:(t // 2 + 1) * n, (t % 2) * n:(t % 2 + 1) * n] = tile
    cv2.imwrite(path, np.round(np.clip(im, 0, 1) * 255).astype(np.uint8))
def spread(P, k):
    d = np.full(len(P), 9.); o = [0]
    for _ in range(k - 1): d = np.minimum(d, np.linalg.norm(P - P[o[-1]], axis=1)); o.append(int(np.argmax(d)))
    return np.array(o)
tufts(OUT + "/T_Swing_bat_fur_Color.png"); SETS = []
for D, k, ln0, who in ((O["fur"], 330, 1.9, 0), (O["headfur"], 90, 1.9, 1)):
    P, N_, lay, ln, hc, _ = D; h = hd.l(P); ok = np.ones(len(P), bool) if who == 0 else (h[:, 1] < .22); P, N_, lay, ln, hc = (q[ok] for q in (P, N_, lay, ln, hc)); j = spread(P[::4], k) * 4; SETS.append((P[j], N_[j], lay[j], ln[j] * ln0, hc[j], np.full(k, who)))
P, Np, lay, ln, hc, who = (np.concatenate([q[i] for q in SETS]) for i in range(6)); d = lay - (lay * Np).sum(1, keepdims=True) * Np; d = un(un(d) + g.normal(0, .13, d.shape)); w = un(np.cross(d, Np)); ln = ln[:, None]; B0 = P + Np * .004; m1, tp = B0 + d * ln * .5 + Np * ln * .16, B0 + d * ln + Np * ln * .22; wd = ln * .58; Fv = np.stack([B0 - w * wd, B0 + w * wd, m1 - w * wd, m1 + w * wd, tp - w * wd, tp + w * wd], 1).reshape(-1, 3); k = len(P); Ff = np.concatenate([A([(0, 1, 3, 2), (2, 3, 5, 4)]) + 6 * i for i in range(k)]); tl = g.integers(0, 4, k); Fu = np.stack([np.stack([(tl % 2 + a) * .5, (tl // 2 + b) * .5], 1) for a, b in ((0, 0), (1, 0), (0, .5), (1, .5), (0, 1), (1, 1))], 1).reshape(-1, 2); fo = mesh("FurCards", [turn(Fv)], [Ff], [Fu], mat("SwingBatFur"), [np.repeat(hc * g.normal(1, .18, (k, 1)).clip(.5, 1.5), 6, 0)]); fo.data.normals_split_custom_set_from_vertices([tuple(q) for q in np.repeat(turn(Np), 6, 0)])
# bones and the small movement
S = bpy.context.scene; ar = bpy.data.armatures.new("SwingBatRig"); ob = bpy.data.objects.new("SwingBatRig", ar); S.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode="EDIT"); E = {}
for n, p, pa in (("root", (0, 0, 0), None), ("neck", tuple(turn(NK)), "root"), ("grip", (0, 0, -X.LINK), "root"), ("bloom", (0, .012, -.64), "grip")): e = ar.edit_bones.new(n); e.head = p; e.tail = A(p) + A([0, .05, 0]); e.roll = 0; e.parent = E.get(pa); E[n] = e
bpy.ops.object.mode_set(mode="OBJECT"); [setattr(p, "rotation_mode", "XYZ") for p in ob.pose.bones]; X.CKT.bind(lo, ob, WV); X.CKT.bind(wo, ob, WW); X.CKT.bind(po, ob, WW); X.CKT.bind(fo, ob, {"root": np.repeat(1. - who, 6), "neck": np.repeat(who * 1., 6)}); w_ = 2 * np.pi / X.LOOP
for f in range(1, X.LOOP + 2, 6): u = w_ * (f - 1); b = ob.pose.bones["neck"]; b.rotation_euler = (np.radians(4 * np.sin(2 * u)), np.radians(15 * np.sin(u) ** 3 + 6 * np.sin(2 * u)), np.radians(4 * np.sin(u + 1))); b.keyframe_insert("rotation_euler", frame=f)
ob.animation_data.action.name = "Hang"; S.frame_start, S.frame_end, S.render.fps = 1, X.LOOP, 30; S.frame_set(1); fbx(OUT + "/SK_Swing_bat.fbx", [ob, lo, wo, po, fo], True)
# the hook bloom, with its zero point where it joins the stalk
PI = (np.r_[0:44:5, 45][:, None] * 23 + A([0, 4, 8, 11, 14, 18, 22])[None]).ravel(); LI = (np.r_[0:58:4, 59][:, None] * 41 + np.r_[0:41:4][None]).ravel(); gv, gf, gc, gg = X.flower(3.3, True); b1 = mesh("Hook_bloom", [gv[i * np_ + PI] for i in range(5)], [G2(10, 7)] * 5, None, mat("SwingBatPetals_bloom"), [gc[i * np_ + PI] for i in range(5)]); lc = mixc((.30, .22, .085), (1., .42, .045), np.clip(gg[5 * np_ + LI], 0, 1)); b2 = mesh("Hook_glow", [gv[5 * np_ + LI]], [G2(16, 11)], None, mat("HookGlow"), [lc]); fbx(OUT + "/SM_Hook_bloom.fbx", [b1, b2])
json.dump(dict(note="Ideas for the game, not coded yet. Metres, seconds, degrees. In Blender its front is +Y; in Unreal that becomes -Y, so check which way it faces in a photo.", bats_in_a_chain=5, next_bat_hangs_from_bone="grip", link_length=X.LINK, looks_towards_degrees=X.YAW, swing=dict(seconds_per_swing=X.LOOP / 60, first_link_degrees=7.5, other_links_degrees="2.2 + 1.1 x its number", each_link_later_by_radians=.42), wings="Shape Open: the lowest one goes from 0.1 to 0.9 twice per swing, the others stay near 0.05", hook="Put AGRHookPoint on the lowest bat's bloom bone. Only this flower glows gold."), open(OUT + "/chain.json", "w"), indent=0); print("DONE")
