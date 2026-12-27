"""
game_mesh.py  -  the light Halfsong for VR
================================================================================
The sculpt (halfsong.py) has about 1.5 million triangles and 800,000 hairs, far too much for a headset. This makes a twin
that looks the same but is light:
  1. every part gets a simple version with far fewer triangles;
  2. the fine detail (scales, cracks, muscle) is "baked": photographed into a normal map, a picture that tells light how to bend;
  3. the short fur is painted, strand by strand, into the texture, following the same hairs as the sculpt;
  4. every lock of mane and beard becomes one curved ribbon with hair painted on it (a "hair card").
Four materials: Hide (4K), Hard parts (4K), Wings (2K), Hair (2K).     Run:  python3 game_mesh.py
"""
import bpy, bmesh, os, sys, numpy as np, cv2, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from scipy.spatial import cKDTree; from scipy.ndimage import gaussian_filter
SRC, OUT, TEX = "/mnt/user-data/outputs/Halfsong.blend", "/tmp/game/Halfsong_VR.blend", "/tmp/game/tex/"; os.makedirs(TEX, exist_ok=True); A = np.array; rng = np.random.default_rng(3); T0 = time.time()
say = lambda *a: print("[%4ds]" % (time.time() - T0), *a, flush=True); unit = lambda q: q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9)
bpy.ops.wm.open_mainfile(filepath=SRC); O = bpy.data.objects; S = bpy.context.scene; RIG = O["Halfsong_skeleton"]; RIG.animation_data_clear(); [setattr(p, "matrix_basis", p.matrix_basis.Identity(4)) for p in RIG.pose.bones]; bpy.context.view_layer.update()
def verts(m): a = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", a); return a.reshape(-1, 3).astype(float)
def tris(m): m.calc_loop_triangles(); a = np.empty(len(m.loop_triangles) * 3, np.int32); m.loop_triangles.foreach_get("vertices", a); b = np.empty_like(a); m.loop_triangles.foreach_get("loops", b); return a.reshape(-1, 3), b.reshape(-1, 3)
def weights(o):
    """{joint: strength for every point}"""
    gi = {g.index: g.name for g in o.vertex_groups}; W = {}
    for v in o.data.vertices:
        for g in v.groups:
            if g.weight > 1e-4 and gi[g.group] in RIG.data.bones and not gi[g.group].endswith("_end") and gi[g.group] != "Origin": W.setdefault(gi[g.group], np.zeros(len(o.data.vertices)))[v.index] = g.weight
    return W
def put(o, W, most=4):
    """Tie points to joints. A game engine allows about four joints for each point, so only the strongest four are kept."""
    o.vertex_groups.clear(); names = list(W); M = np.stack([W[k] for k in names], 1); keep = np.argsort(-M, 1)[:, :most]; Z = np.zeros_like(M); np.put_along_axis(Z, keep, np.take_along_axis(M, keep, 1), 1); Z /= Z.sum(1, keepdims=True) + 1e-9
    for j, k in enumerate(names):
        i = np.flatnonzero(Z[:, j] > .004)
        if len(i):
            g = o.vertex_groups.new(name=k)
            for q in i: g.add([int(q)], float(Z[q, j]), "REPLACE")
    if "Skeleton" not in o.modifiers: m = o.modifiers.new("Skeleton", "ARMATURE"); m.object = RIG
    o.parent = RIG
def make(name, v, f): m = bpy.data.meshes.new(name); m.from_pydata(np.asarray(v, float).tolist(), [], [list(map(int, q)) for q in f]); m.update(); o = bpy.data.objects.new(name, m); S.collection.objects.link(o); m.polygons.foreach_set("use_smooth", np.ones(len(m.polygons), bool)); return o
def only(*os_): bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in os_]; bpy.context.view_layer.objects.active = os_[-1]
def light(o, want, name=None):
    """A copy with about `want` triangles that keeps the shape as well as it can."""
    c = o.copy(); c.data = o.data.copy(); c.name = name or "low " + o.name; S.collection.objects.link(c); n = sum(len(p.vertices) - 2 for p in c.data.polygons); only(c); [c.data.uv_layers.remove(u) for u in list(c.data.uv_layers)]; [c.data.color_attributes.remove(u) for u in list(c.data.color_attributes)]; b = bmesh.new(); b.from_mesh(c.data); bmesh.ops.remove_doubles(b, verts=b.verts, dist=.0004); bmesh.ops.triangulate(b, faces=b.faces); b.to_mesh(c.data); b.free()
    if want < n: d = c.modifiers.new("less", "DECIMATE"); d.ratio = want / n; bpy.ops.object.modifier_move_to_index(modifier="less", index=0); bpy.ops.object.modifier_apply(modifier="less")
    c.data.polygons.foreach_set("use_smooth", np.ones(len(c.data.polygons), bool)); return c
def image(name, n, colour=True): i = bpy.data.images.new(name, n, n, alpha=False, float_buffer=False); i.colorspace_settings.name = "sRGB" if colour else "Non-Color"; return i
def pixels(i): a = np.empty(i.size[0] * i.size[1] * 4, np.float32); i.pixels.foreach_get(a); return a.reshape(i.size[1], i.size[0], 4)[::-1, :, :3]
def save(name, a): cv2.imwrite(TEX + name + ".png", (np.clip(a, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8) if a.ndim == 3 else (np.clip(a, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 4])
srgb = lambda c: np.where(c < .0031308, c * 12.92, 1.055 * np.clip(c, 1e-6, None) ** (1 / 2.4) - .055)
def bake(low, high, img, kind, reach):
    print("bake", low.name, kind, flush=True)
    m = low.data.materials[0] if low.data.materials else None
    if not m or m.name != "bake": m = bpy.data.materials.get("bake") or bpy.data.materials.new("bake"); m.use_nodes = True; low.data.materials.clear(); low.data.materials.append(m)
    T = m.node_tree; n = T.nodes.get("img") or T.nodes.new("ShaderNodeTexImage"); n.name = "img"; n.image = img; T.nodes.active = n; [setattr(x, "hide_render", x not in (low, high)) for x in O if x.type == "MESH"]; only(high, low); S.render.engine = "CYCLES"; S.cycles.samples = 1; S.cycles.use_denoising = False; b = S.render.bake; b.use_selected_to_active = True; b.cage_extrusion = reach; b.max_ray_distance = reach * 2.2; b.margin = 10; b.use_clear = False; bpy.ops.object.bake(type=kind)
def glow(o, rough=None):
    """For the colour photograph: make a part shine with its own paint, so no shadow gets into the texture."""
    for sl in o.material_slots:
        if sl.material is None: continue
        m = sl.material.copy(); sl.material = m; T = m.node_tree; out = next(n for n in T.nodes if n.type == "OUTPUT_MATERIAL"); p = next(n for n in T.nodes if n.type == "BSDF_PRINCIPLED"); e = T.nodes.new("ShaderNodeEmission")
        if rough is not None: e.inputs[0].default_value = (rough,) * 3 + (1,)
        elif p.inputs["Base Color"].is_linked: T.links.new(p.inputs["Base Color"].links[0].from_socket, e.inputs[0])
        else: e.inputs[0].default_value = p.inputs["Base Color"].default_value
        T.links.new(e.outputs[0], out.inputs[0])
# ------------------------------------------------------------------ hair data, read once
hair = {}
for o in [o for o in O if o.type == "CURVES"]: k = o.data.curves[0].points_length; a = np.empty(len(o.data.points) * 3, np.float32); o.data.position_data.foreach_get("vector", a); s = o.data.attributes.get("Shade"); z = np.zeros(len(o.data.curves), np.float32); (s.data.foreach_get("value", z) if s else None); hair[o.name] = (a.reshape(-1, k, 3).astype(float), z)
[bpy.data.objects.remove(o) for o in [o for o in O if o.type == "CURVES" or o.name.startswith(("Person", "Ground", "Light", "Moon"))]]; say("hair read", {k: v[0].shape for k, v in hair.items()})
# ------------------------------------------------------------------ hide: body tube, one arm, one leg (the other side is a mirror)
N = 4096; body = O["Body"]; bv = verts(body.data).reshape(1500, 88, 3); yy = bv[:, 0, 1]; TY, NY = yy[0], yy[-1]; R_, C_ = 236, 26
# more rings where he bends most (neck), points round him at even angles
ri = np.interp(np.linspace(0, 1, R_), np.linspace(0, 1, 1500), np.arange(1500)); ci = np.arange(C_) * 88 / C_; lo = lambda i: np.floor(i).astype(int); g = lambda r, c: bv[r % 1500][:, c % 88]
r0, c0 = np.minimum(lo(ri), 1498), lo(ci); fr, fc = (ri - r0)[:, None, None], (ci - c0)[None, :, None]; lv = (g(r0, c0) * (1 - fc) + g(r0, c0 + 1) * fc) * (1 - fr) + (g(r0 + 1, c0) * (1 - fc) + g(r0 + 1, c0 + 1) * fc) * fr
i = np.arange(R_ * C_).reshape(R_, C_); f = np.stack([i[:-1], i[1:], np.roll(i, -1, 1)[1:], np.roll(i, -1, 1)[:-1]], -1).reshape(-1, 4); f = f if np.einsum("j,j", np.cross(lv[R_ // 2 + 1, 6] - lv[R_ // 2, 6], lv[R_ // 2, 7] - lv[R_ // 2, 6]), lv[R_ // 2, 6] - lv[R_ // 2].mean(0)) > 0 else f[:, ::-1]; lowb = make("low Body", lv.reshape(-1, 3), f); W = weights(body); near = cKDTree(bv.reshape(-1, 3)).query(lv.reshape(-1, 3))[1]; put(lowb, {k: w[near] for k, w in W.items()})
LEN = (NY - TY) / 3; HB = 640 / N; TZ = 3.5
def buv(y, a, strip):
    """Body texture: his length is cut into three strips; the height of a strip runs from belly to spine. a = 0 belly .. 1 spine."""
    return np.stack([(y - TY) / LEN - strip, (strip + .012 + a * .976) * HB], -1)
ang = lambda p: np.arctan2(p[..., 2] - TZ, np.abs(p[..., 0]) + 1e-9) / np.pi + .5
uv = lowb.data.uv_layers.new(name="UVMap"); LO = np.empty(len(lowb.data.loops), np.int32); lowb.data.loops.foreach_get("vertex_index", LO); L4 = LO.reshape(-1, 4); pv = lv.reshape(-1, 3); an = np.clip((np.arange(C_) * 2 * np.pi / C_ + np.pi) % (2 * np.pi) - np.pi, -9, 9)
aa = np.tile(np.where(np.abs(an) <= np.pi / 2, an, np.sign(an) * np.pi - an) / np.pi + .5, R_); ym = pv[L4, 1].mean(1); st = np.clip(((ym - TY) / LEN).astype(int), 0, 2); uv.data.foreach_set("uv", buv(pv[L4, 1], aa[L4], st[:, None]).astype(np.float32).ravel()); say("body", len(f) * 2, "triangles")
arm = light(O["Arm.L"], 3300, "low Arm.L"); legs = O["Back legs"]; b = bmesh.new(); hl = legs.copy(); hl.data = legs.data.copy(); S.collection.objects.link(hl); b.from_mesh(hl.data); sx = np.sign(np.mean(verts(O["Arm.L"].data)[:, 0])); bmesh.ops.delete(b, geom=[v for v in b.verts if v.co.x * sx < 0], context="VERTS"); b.to_mesh(hl.data); b.free(); leg = light(hl, 2300, "low Leg.L")
only(arm, leg); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.25, island_margin=.004); bpy.ops.object.mode_set(mode="OBJECT")
for o in (arm, leg):                                               # they share the top half of the hide picture
    u = o.data.uv_layers[0]; u.name = "UVMap"; q = np.empty(len(u.data) * 2, np.float32); u.data.foreach_get("uv", q); q = q.reshape(-1, 2); q = q * (.5, .5) + (0, .48); u.data.foreach_set("uv", q.ravel())
nor = image("hide_n", N, False); nor.pixels.foreach_set(np.tile(A([.5, .5, 1, 1], np.float32), N * N)); bake(lowb, body, nor, "NORMAL", .12); bake(arm, O["Arm.L"], nor, "NORMAL", .05); bake(leg, hl, nor, "NORMAL", .05); NB = pixels(nor).copy(); say("hide normals")
# paint the fur
alb = np.full((N, N, 3), A([.60, .59, .57]), np.float32); alb = (srgb(alb) * 255).astype(np.uint8); hgt = np.full((N, N), 40, np.uint8); lo_, hi_, dk = A([.50, .485, .47]), A([.95, .95, .94]), A([.27, .235, .20])
def strands(P, shade, thick=1):
    """P: strands in pixels (n, k, 2). Every strand gets its own white and its own height."""
    g0 = P[:, 0] / 26.; cl = np.sin(g0[:, 0] * .55 + 2.1 * np.sin(g0[:, 1] * .8)) * np.sin(g0[:, 1] * 1.7 + 1.6 * np.sin(g0[:, 0] * .31)); r = np.clip(.5 + .30 * cl + rng.normal(0, .24, len(P)), 0, 1); c = lo_ + (hi_ - lo_) * r[:, None] ** .8; s = np.clip(shade, 0, 1)[:, None] * .85; c = srgb(c * (1 - s) + dk * s) * 255; Q = np.round(P * 16).astype(np.int32); hh = 70 + 185 * r * (1 - .5 * s[:, 0])
    for q in rng.permutation(len(P)): cv2.polylines(alb, [Q[q]], False, c[q].tolist(), thick, cv2.LINE_AA, 4); cv2.polylines(hgt, [Q[q]], False, float(hh[q]), thick, cv2.LINE_AA, 4)
X, sh = hair["Fur body"]; X = np.concatenate([X, X + rng.normal(0, .035, (len(X), 1, 3)) * (1, 1, 1)]); sh = np.tile(sh, 2)
for s in range(3): p = buv(X[..., 1], ang(X), s); ok = (p[:, 0, 0] > -.03) & (p[:, 0, 0] < 1.03); q = p[ok] * N; q[..., 1] = np.clip(q[..., 1], s * 640 + 1, (s + 1) * 640 - 1); q[..., 1] = N - q[..., 1]; strands(q, sh[ok])
def mapped(o, X):
    """Move hairs from space into the flat texture of a small part."""
    v = verts(o.data); t, l = tris(o.data); q = np.empty(len(o.data.uv_layers[0].data) * 2, np.float32); o.data.uv_layers[0].data.foreach_get("uv", q); U = q.reshape(-1, 2)[l].astype(float); V = v[t]; ar = np.linalg.norm(np.cross(V[:, 1] - V[:, 0], V[:, 2] - V[:, 0]), axis=1); i = rng.choice(len(t), 400000, p=ar / ar.sum()); r1 = np.sqrt(rng.random((len(i), 1))); r2 = rng.random((len(i), 1)); bc = np.c_[1 - r1, r1 * (1 - r2), r1 * r2]; P = (V[i] * bc[..., None]).sum(1); u = (U[i] * bc[..., None]).sum(1); j = cKDTree(P).query(X[:, 0])[1]; k = i[j]; E = np.stack([V[k, 1] - V[k, 0], V[k, 2] - V[k, 0]], 2); D = np.stack([U[k, 1] - U[k, 0], U[k, 2] - U[k, 0]], 2); J = D @ np.linalg.pinv(E); return u[j][:, None] + np.einsum("nij,nkj->nki", J, X - X[:, :1])
for o, X, sh in ((arm, *hair["Fur left arm"]), (leg, hair["Fur back legs"][0][hair["Fur back legs"][0][:, 0, 0] * sx > 0], hair["Fur back legs"][1][hair["Fur back legs"][0][:, 0, 0] * sx > 0])):
    # bare skin first (hands and feet), then the fur over it
    base = image("tmp", 2048); src = O["Arm.L"] if o is arm else hl; keep = [s_.material for s_ in src.material_slots]; glow(src); bake(o, src, base, "EMIT", .05); q = pixels(base); m = q.sum(2) > .002; q = cv2.resize((np.clip(q, 0, 1) * 255).astype(np.uint8), (N, N), interpolation=cv2.INTER_LINEAR); m = cv2.resize(m.astype(np.uint8), (N, N), interpolation=cv2.INTER_NEAREST) > 0; alb[m] = q[m]; p = mapped(o, np.concatenate([X, X + rng.normal(0, .02, (len(X), 1, 3))])) * N; p[..., 1] = N - p[..., 1]; strands(p, np.tile(sh, 2))
h_ = cv2.GaussianBlur(hgt, (0, 0), .7).astype(np.float32) / 255; gx, gy = cv2.Sobel(h_, cv2.CV_32F, 1, 0, ksize=3), cv2.Sobel(h_, cv2.CV_32F, 0, 1, ksize=3); n1 = NB * 2 - 1; furry = cv2.GaussianBlur((hgt > 45).astype(np.float32), (0, 0), 6); furry[int(N * .52):] = 0; n1[..., :2] *= (1 - .85 * furry)[..., None]; n2 = np.stack([n1[..., 0] - gx * .85, n1[..., 1] + gy * .85, n1[..., 2]], -1); n2 /= np.linalg.norm(n2, axis=2, keepdims=True); save("T_Halfsong_Hide_N", n2 * .5 + .5); cv2.imwrite(TEX + "T_Halfsong_Hide_BC.png", alb[..., ::-1]); say("fur painted")
del NB, n1, n2, h_, gx, gy, hgt, alb; bpy.data.images.remove(nor); [bpy.data.images.remove(q) for q in [q for q in bpy.data.images if q.name.startswith("tmp")]]; [hair.pop(k) for k in list(hair) if k.startswith("Fur")]; import gc; gc.collect()
def mirror(o, name):
    c = o.copy(); c.data = o.data.copy(); c.name = name; S.collection.objects.link(c); v = verts(c.data) * (-1, 1, 1); c.data.vertices.foreach_set("co", v.astype(np.float32).ravel()); c.data.flip_normals(); swap = lambda k: k[:-2] + (".R" if k.endswith(".L") else ".L") if k.endswith((".L", ".R")) else k; put(c, {swap(k): w for k, w in weights(o).items()}); return c
for o in (arm, leg): put(o, weights(o))
arm2, leg2 = mirror(arm, "low Arm.R"), mirror(leg, "low Leg.R"); hide = [lowb, arm, arm2, leg, leg2]
# ------------------------------------------------------------------ hard parts
want = {"Face": 11000, "Plates": 6300, "Horns": 4000, "Fangs": 2600, "Bell": 2400, "Bell collar": 1700, "Clapper": 380, "Claws.L": 460, "Claws.R": 460, "Whisker.L": 640, "Whisker.R": 640, "Eyes": 420, "Irises": 260, "Pupils": 200, "Song bone 01": 470, "Song bone 02": 470, "Song bone 03": 470}; low = {k: light(O[k], n) for k, n in want.items()}; say("hard parts", {k: len(o.data.polygons) for k, o in low.items()})
only(*low.values()); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.2, island_margin=.002); bpy.ops.object.mode_set(mode="OBJECT"); [setattr(o.data.uv_layers[0], "name", "UVMap") for o in low.values()]
hn, hc, hr = image("hard_n", N, False), image("hard_c", N), image("hard_r", 2048, False); hn.pixels.foreach_set(np.tile(A([.5, .5, 1, 1], np.float32), N * N))
rough = {"Eyes": .08, "Irises": .06, "Pupils": .04, "Fangs": .20, "Face": .32, "Clapper": .30}; reach = {"Face": .05, "Bell": .05, "Bell collar": .03, "Horns": .03, "Whisker.L": .01, "Whisker.R": .01, "Pupils": .004, "Irises": .006, "Eyes": .008, "Fangs": .012, "Claws.L": .012, "Claws.R": .012}
for k, o in low.items(): bake(o, O[k], hn, "NORMAL", reach.get(k, .03)); glow(O[k]); bake(o, O[k], hc, "EMIT", reach.get(k, .03)); glow(O[k], rough.get(k, .42 if k.startswith("Song") else .29)); bake(o, O[k], hr, "EMIT", reach.get(k, .03))
def fill(a):
    """Spread paint into the empty pixels round every island, and into any pixel the camera missed."""
    from scipy.ndimage import distance_transform_edt; hole = a.sum(2) < .012; ix = distance_transform_edt(hole, return_distances=False, return_indices=True); return a[ix[0], ix[1]]
NN = pixels(hn).copy(); NN[NN[..., 2] < .56] = 0; miss = NN.sum(2) == 0; save("T_Halfsong_Hard_N", fill(NN))          # normals that point backwards are misses too; save("T_Halfsong_Hard_BC", (lambda q: (q.__setitem__(miss, 0), fill(q))[1])(pixels(hc).copy())); save("T_Halfsong_Hard_R", fill(pixels(hr))[..., 0]); say("hard parts photographed")
# the 38 song bones are three shapes: move each light bone the way its heavy one was moved
tm = []
for k in (1, 2, 3):
    hv = verts(O["Song bone %02d" % k].data); t, _ = tris(O["Song bone %02d" % k].data); lv_ = verts(low["Song bone %02d" % k].data); c = cKDTree(hv).query(lv_, 8)[1]; tm.append((hv, c, lv_))
songs = []
for n in range(1, 39):
    k = (n - 1) % 3; o0 = low["Song bone %02d" % (k + 1)]; o = o0
    if n > 3:
        o = o0.copy(); o.data = o0.data.copy(); o.name = "low Song bone %02d" % n; S.collection.objects.link(o); hv, c, lv_ = tm[k]; h2 = verts(O["Song bone %02d" % n].data); P, Q = hv[c], h2[c]; pm, qm = P.mean(1, keepdims=True), Q.mean(1, keepdims=True); F_ = np.linalg.solve(np.einsum("nki,nkj->nij", P - pm, P - pm) + 1e-7 * np.eye(3), np.einsum("nki,nkj->nij", P - pm, Q - qm)); new = qm[:, 0] + np.einsum("ni,nij->nj", lv_ - pm[:, 0], F_); far = np.linalg.norm(new - Q[:, 0], axis=1) > .15; new[far] = Q[far, 0]; o.data.vertices.foreach_set("co", new.astype(np.float32).ravel())
        if (n % 2) != ((k + 1) % 2): o.data.flip_normals()
    put(o, {"song%02d" % (n - 1): np.ones(len(o.data.vertices))}); songs.append(o)
hard = [o for k, o in low.items() if not k.startswith("Song")] + songs
for o in hard[:-38]: put(o, weights(o))
say("song bones placed")
# ------------------------------------------------------------------ wings: already light; keep their own picture
wings = O["Wings"]; put(wings, weights(wings)); im = cv2.imread("/tmp/hr/normal.png"); cv2.imwrite(TEX + "T_Halfsong_Wings_N.png", cv2.resize(im, (2048, 2048), interpolation=cv2.INTER_AREA)); z = cv2.resize(im, (2048, 2048), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; cav = z[..., 0] * 1.0; fold = np.clip(.5 + (cv2.GaussianBlur(z[..., 1], (0, 0), 1.2) - .5) * .55, 0, 1); save("T_Halfsong_Wings_BC", srgb(np.clip(A([.66, .57, .46]) * (.72 + .56 * fold[..., None]), 0, 1)))
# ------------------------------------------------------------------ hair cards
G = 2048; ha, hcol, hh = np.zeros((G, G), np.uint8), np.zeros((G, G, 3), np.uint8), np.zeros((G, G), np.uint8); hcol[:] = (srgb(A([.80, .79, .77])) * 255).astype(np.uint8)
for c in range(4):                                                 # four different painted locks, root at the top, tip at the bottom
    x0 = (c + .5) * G / 4; subs = [(rng.uniform(-.55, .55), rng.uniform(.22, .42), rng.uniform(.80, 1.) if m else 1., rng.uniform(-.5, .5), rng.uniform(0, 6)) for m in range(7)]           # seven small wisps, each with its own point
    for q in range(1300): mid_, wd, end, bend_, ph = subs[rng.integers(7)]; t = np.linspace(0, end * (1 if rng.random() < .8 else rng.uniform(.6, .95)), 26); r = rng.uniform(-1, 1); u_ = t / end; w = np.interp(u_, [0, .15, .5, .8, 1], [.8, 1., .8, .42, .03]); x = x0 + G / 8 * .90 * np.clip(mid_ * np.interp(u_, [0, .4, 1], [.55, 1., .85]) + wd * w * r + .16 * bend_ * np.sin(3.4 * u_ + ph), -1, 1); P = np.round(np.stack([x, t * (G - 30) + 6], -1) * 16).astype(np.int32); b_ = rng.random(); col = srgb(A([.70, .67, .61]) * (1 - b_) + A([.97, .96, .94]) * b_) * (.80 + .20 * b_) * 255; tk = 2 if q < 800 else 1; cv2.polylines(ha, [P], False, 255, tk, cv2.LINE_AA, 4); cv2.polylines(hcol, [P], False, col.tolist(), tk + 1, cv2.LINE_AA, 4); cv2.polylines(hh, [P], False, int(60 + 190 * b_), tk, cv2.LINE_AA, 4)
root = np.interp(np.arange(G), [0, G * .16], [.80, 1])[:, None, None]; bc = (hcol * root).astype(np.uint8); cv2.imwrite(TEX + "T_Halfsong_Hair_BC.png", np.dstack([bc[..., ::-1], ha])); q = cv2.GaussianBlur(hh, (0, 0), 1.0).astype(np.float32) / 255; gx = cv2.Sobel(q, cv2.CV_32F, 1, 0, ksize=3); n3 = np.stack([-gx * .8, gx * 0, np.ones_like(gx)], -1); save("T_Halfsong_Hair_N", n3 / np.linalg.norm(n3, axis=2, keepdims=True) * .5 + .5)
only(RIG); bpy.ops.object.mode_set(mode="EDIT"); EB = RIG.data.edit_bones; my = np.linspace(NY - .3, TY + .8, 20); chain_ = [b_ for b_ in EB if b_.name.startswith(("neck", "back"))]
for q, y in enumerate(my): top = bv.reshape(-1, 3)[cKDTree(bv.reshape(-1, 3)[:, 1:2]).query([y], 60)[1]][:, 2].max(); e = EB.new("mane%02d" % (q + 1)); e.head, e.tail = (0, y, top), (0, y - .9, top + .35); e.parent = min(chain_, key=lambda b_: abs((b_.head.y + b_.tail.y) / 2 - y))
bpy.ops.object.mode_set(mode="OBJECT")
sizes = {"Mane": (150, 75, 7, 1), "Mane crown": (260, 0, 8, 2), "Beard": (200, 0, 7, 2), "Tail tuft": (170, 85, 6, 1), "Fringe heels": (120, 0, 3, 1), "Fringe left elbow": (120, 0, 3, 1), "Fringe right elbow": (120, 0, 3, 1)}; host = {"Mane": body, "Tail tuft": body, "Mane crown": O["Face"], "Beard": O["Face"], "Fringe heels": legs, "Fringe left elbow": O["Arm.L"], "Fringe right elbow": O["Arm.R"]}; CV, CF, CU, CW, off = [], [], [], {}, 0; bmid = {}
for b_ in RIG.data.bones:
    if b_.name.startswith(("neck", "back")): bmid[b_.name] = (b_.head_local.y + b_.tail_local.y) / 2
nm = sorted(bmid, key=bmid.get); mid = A([bmid[k] for k in nm])
for name, (n1_, n2_, seg, cross) in sizes.items():
    X = hair[name][0]; per = n1_ + n2_; X = X[:len(X) // per * per].reshape(-1, per, X.shape[1], 3); o = host[name]; hv = verts(o.data); W = weights(o); tr = cKDTree(hv); cnt = 0
    for lk in X:
        full = lk[:n1_]; ln = np.linalg.norm(full[:, -1] - full[:, 0], axis=1); g_ = full[ln > np.percentile(ln, 35)].mean(0); k = np.linspace(0, len(g_) - 1, seg + 1).round().astype(int); C = g_[k]; D = unit(np.gradient(C, axis=0)); mids = full[:, k] - C; cov = np.einsum("nki,nkj->ij", mids[:, 1:-1], mids[:, 1:-1]); wdir = np.linalg.eigh(cov)[1][:, -1]; half = max(np.percentile(np.abs(np.einsum("nki,i->nk", mids[:, 1:-1], wdir)), 90) * 1.25, .03); body_n = unit(C[0] - A([0, C[0][1], TZ])) if o is body else A([0, 0, 1.]); near = tr.query(C[0])[1]; col = rng.integers(4)
        for cr in range(cross):
            sdir = unit(np.cross(D, np.cross(wdir, D) if cr == 0 else np.cross(D, np.cross(wdir, D))) * (1 if cr == 0 else 1)); sdir = unit(np.cross(D, unit(np.cross(D, wdir)))) if cr == 0 else unit(np.cross(D, wdir)); up = np.cross(sdir, D); up *= np.sign((up * body_n).sum(1).mean()) or 1; wide_ = 2 if name == "Mane" else 3; rows = np.stack([C - sdir * half, C + sdir * half] if wide_ == 2 else [C - sdir * half, C + up * half * .38, C + sdir * half], 1)            # three points across: a gently bowed ribbon, so it is never paper-flat
            t = np.linspace(0, 1, seg + 1); m = (seg + 1) * wide_; CV.append(rows.reshape(-1, 3)); q = np.arange(m).reshape(-1, wide_) + off; fc_ = np.concatenate([np.stack([q[:-1, a_], q[:-1, a_ + 1], q[1:, a_ + 1], q[1:, a_]], 1) for a_ in range(wide_ - 1)]); fc_ = fc_ if (np.cross(rows[1, 0] - rows[0, 0], rows[0, 1] - rows[0, 0]) @ up[0]) < 0 else fc_[:, ::-1]; CF.append(fc_); CU.append(np.stack([np.tile((col + np.linspace(.02, .98, wide_)) / 4, seg + 1), np.repeat(1 - t * .985 - .004, wide_)], -1))
            if name in ("Mane", "Tail tuft"):                      # long hair is tied to the stretch of back it lies over, so it bends with him like a ribbon
                y = np.repeat(np.clip(C[:, 1], mid[0], mid[-1]), wide_); j = np.clip(np.searchsorted(mid, y) - 1, 0, len(mid) - 2); f_ = np.clip((y - mid[j]) / (mid[j + 1] - mid[j]), 0, 1)
                for a_ in range(m):
                    sw = .75 * (a_ // wide_ / seg) ** 1.3; qm = float(np.interp(-C[0][1], -my, np.arange(20))); q0 = min(int(qm), 18)
                    for w_, k_ in ((1 - f_[a_]) * (1 - sw), nm[j[a_]]), (f_[a_] * (1 - sw), nm[j[a_] + 1]), (sw * (1 - qm + q0), "mane%02d" % (q0 + 1)), (sw * (qm - q0), "mane%02d" % (q0 + 2)): CW.setdefault(k_, {}); CW[k_][off + a_] = CW[k_].get(off + a_, 0) + w_
            else:
                for k_, w_ in W.items():
                    if w_[near] > .01:
                        for a_ in range(m): CW.setdefault(k_, {})[off + a_] = w_[near]
            off += m; cnt += 1
    say("cards", name, cnt)
cards = make("low Hair", np.concatenate(CV), np.concatenate(CF)); uv = cards.data.uv_layers.new(name="UVMap"); l = np.empty(len(cards.data.loops), np.int32); cards.data.loops.foreach_get("vertex_index", l); uv.data.foreach_set("uv", np.concatenate(CU)[l].astype(np.float32).ravel()); WW = {}
for k_, d in CW.items(): a = np.zeros(off); a[list(d)] = list(d.values()); WW[k_] = a
put(cards, WW)
# ------------------------------------------------------------------ materials, join, save
def mat(name, bc, nr, rough, rmap=None, alpha=False, sub=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = T.nodes["Principled BSDF"]; tx = lambda f_, c_: (lambda n: (setattr(n, "image", bpy.data.images.load(TEX + f_ + ".png")), setattr(n.image.colorspace_settings, "name", c_), n)[2])(T.nodes.new("ShaderNodeTexImage")); a = tx(bc, "sRGB"); T.links.new(a.outputs[0], p.inputs["Base Color"]); b = tx(nr, "Non-Color"); q = T.nodes.new("ShaderNodeNormalMap"); T.links.new(b.outputs[0], q.inputs[1]); T.links.new(q.outputs[0], p.inputs["Normal"]); p.inputs["Roughness"].default_value = rough; p.inputs["Subsurface Weight"].default_value = sub; p.inputs["Subsurface Radius"].default_value = (.12, .08, .05)
    if rmap: r = tx(rmap, "Non-Color"); T.links.new(r.outputs[0], p.inputs["Roughness"])
    if alpha:
        T.links.new(a.outputs[1], p.inputs["Alpha"]); p.inputs["Specular IOR Level"].default_value = .25; tl = T.nodes.new("ShaderNodeBsdfTranslucent"); T.links.new(a.outputs[0], tl.inputs[0]); tr_ = T.nodes.new("ShaderNodeBsdfTransparent"); m1, m2 = T.nodes.new("ShaderNodeMixShader"), T.nodes.new("ShaderNodeMixShader"); m1.inputs[0].default_value = .55; T.links.new(p.outputs[0], m1.inputs[1]); T.links.new(tl.outputs[0], m1.inputs[2]); lp = T.nodes.new("ShaderNodeLightPath"); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .72; sb = T.nodes.new("ShaderNodeMath"); sb.operation = "SUBTRACT"; sb.inputs[0].default_value = 1; T.links.new(lp.outputs["Is Shadow Ray"], mu.inputs[0]); T.links.new(mu.outputs[0], sb.inputs[1]); al = T.nodes.new("ShaderNodeMath"); al.operation = "MULTIPLY"; T.links.new(a.outputs[1], al.inputs[0]); T.links.new(sb.outputs[0], al.inputs[1]); T.links.new(al.outputs[0], m2.inputs[0]);            # light passes through white hair, so locks only half-shade each other
        T.links.new(tr_.outputs[0], m2.inputs[1]); T.links.new(m1.outputs[0], m2.inputs[2]); p.inputs["Alpha"].default_value = 1; [T.links.remove(l_) for l_ in list(p.inputs["Alpha"].links)]; T.links.new(m2.outputs[0], next(n_ for n_ in T.nodes if n_.type == "OUTPUT_MATERIAL").inputs[0])
    return m
M = {"hide": mat("M_Halfsong_Hide", "T_Halfsong_Hide_BC", "T_Halfsong_Hide_N", .62), "hard": mat("M_Halfsong_Hard", "T_Halfsong_Hard_BC", "T_Halfsong_Hard_N", .3, "T_Halfsong_Hard_R"), "wing": mat("M_Halfsong_Wings", "T_Halfsong_Wings_BC", "T_Halfsong_Wings_N", .48, sub=.15), "hair": mat("M_Halfsong_Hair", "T_Halfsong_Hair_BC", "T_Halfsong_Hair_N", .42, alpha=True)}
for k, L in (("hide", hide), ("hard", hard), ("wing", [wings]), ("hair", [cards])):
    for o in L:
        o.data.materials.clear(); o.data.materials.append(M[k]); o.data.polygons.foreach_set("material_index", np.zeros(len(o.data.polygons), np.int32)); [o.data.uv_layers.remove(u) for u in [u for u in o.data.uv_layers if u.name != "UVMap"]]; [o.data.attributes.remove(o.data.attributes[n_]) for n_ in ("Fur", "Col") if n_ in o.data.attributes]
parts = hide + hard + [wings, cards]; tot = {k: sum(len(p.vertices) - 2 for o in L for p in o.data.polygons) for k, L in (("hide", hide), ("hard", hard), ("wings", [wings]), ("hair", [cards]))}; say("TRIANGLES", tot, "TOTAL", sum(tot.values()))
for o in parts:
    if o is not cards: o.data.shade_smooth() if hasattr(o.data, "shade_smooth") else None
[setattr(x, "hide_render", False) for x in O]; only(*parts); bpy.context.view_layer.objects.active = lowb; bpy.ops.object.join(); o = bpy.context.object; o.name = "SK_Halfsong"; o.data.name = "SK_Halfsong"; [bpy.data.objects.remove(q) for q in [q for q in O if q.type == "MESH" and q is not o]]
only(RIG); bpy.context.view_layer.objects.active = RIG; bpy.ops.object.mode_set(mode="EDIT"); [RIG.data.edit_bones.remove(b_) for b_ in [b_ for b_ in RIG.data.edit_bones if b_.name.endswith("_end")]]; bpy.ops.object.mode_set(mode="OBJECT"); [bpy.data.materials.remove(m) for m in [m for m in bpy.data.materials if m.users == 0]]; [bpy.data.images.remove(q) for q in [q for q in bpy.data.images if q.users == 0]]
bad = [v.index for v in o.data.vertices if not v.groups]; say("points without a joint", len(bad), "joints", len(RIG.data.bones), "materials", [m.name for m in o.data.materials]); bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); say("SAVED", os.path.getsize(OUT) // 1000000, "MB")
