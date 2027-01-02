"""
quest_mesh.py  -  Halfsong, light enough for the Quest browser game (step 1 of 2: his shape and his skin)
================================================================================
WHAT THIS DOES, IN ORDER
  1. Opens the full game model (Halfsong_VR.blend, 97,000 triangles) and splits it into loose parts: body, legs, head, horns, bells...
  2. Simplifies every part by its own amount. The head keeps the most, because that is what comes at your face.
  3. Gives the simple model fresh texture space, with extra room for the head.
  4. "Bakes": photographs the detailed model's colour, bumps and soft shadows on to the simple one, so the detail is painted on.
  5. Keeps some of the hair cards, makes them wider, and keeps the original hair picture.
Run:  python3 quest_mesh.py <Halfsong_VR.blend> <output folder>        Then quest_moves.py
"""
import bpy, sys, numpy as np, os
from collections import Counter; from mathutils import Vector
SRC, OUT = sys.argv[1], sys.argv[2].rstrip("/") + "/"; os.makedirs(OUT, exist_ok=True); SIZE = 2048
bpy.ops.wm.open_mainfile(filepath=SRC); S = bpy.context.scene; rig = bpy.data.objects["Halfsong_skeleton"]; full = bpy.data.objects["SK_Halfsong"]
for o in list(bpy.data.objects):
    if o not in (rig, full): bpy.data.objects.remove(o)
rig.data.pose_position = "REST"; full.modifiers.clear(); full.parent = None; full.matrix_world.identity()
def only(*obs):
    bpy.ops.object.select_all(action="DESELECT"); [o.select_set(True) for o in obs]; bpy.context.view_layer.objects.active = obs[0]
def tris(o): return sum(len(p.vertices) - 2 for p in o.data.polygons)
def copy(o, name):
    c = o.copy(); c.data = o.data.copy(); c.name = name; S.collection.objects.link(c); return c
# ---- 1. one object for each material, then loose parts
only(full); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.separate(type="MATERIAL"); bpy.ops.object.mode_set(mode="OBJECT")
kind = {}
for o in [o for o in S.objects if o.type == "MESH"]: kind[o.data.materials[o.data.polygons[0].material_index].name.split("_")[-1]] = o
print({k: tris(o) for k, o in kind.items()})
def joint(o):       # which joint moves most of this part?
    c = Counter()
    for v in list(o.data.vertices)[:: max(1, len(o.data.vertices) // 300)]:
        if v.groups: c[o.vertex_groups[max(v.groups, key=lambda g: g.weight).group].name] += 1
    return c.most_common(1)[0][0] if c else ""
def parts(o, name):
    c = copy(o, name); only(c); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.separate(type="LOOSE"); bpy.ops.object.mode_set(mode="OBJECT"); return list(bpy.context.selected_objects)
def simplify(o, want):
    only(o); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.mesh.quads_convert_to_tris(); bpy.ops.object.mode_set(mode="OBJECT"); n = tris(o)
    if n > want: m = o.modifiers.new("d", "DECIMATE"); m.ratio = want / n; m.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier="d")
# ---- 2. how many triangles each part may keep
# While we bake, every part sits alone in empty space, all about the same size. Otherwise a spike would be painted with the spike next to it.
# Each point remembers which part it is, so everything goes back to its place afterwards.
home, pairs = [], []
def apart(hi, lo, n):
    v = np.array([x.co for x in hi.data.vertices]); mid = (v.min(0) + v.max(0)) / 2; big = float((v.max(0) - v.min(0)).max()); k = 1 / min(big, 4.); i = len(home); at = np.array([(i % 14) * 20. , (i // 14) * 20., 0]) if n < 12000 else np.array([-60., 0, 0]); home.append((mid, k, at))
    for o in (hi, lo):
        q = np.array([x.co for x in o.data.vertices]); o.data.vertices.foreach_set("co", ((q - mid) * k + at).ravel()); a = o.data.attributes.new("part", "INT", "POINT"); a.data.foreach_set("value", np.full(len(q), i, np.int32))
def back_home(o):
    i = np.zeros(len(o.data.vertices), np.int32); o.data.attributes["part"].data.foreach_get("value", i); q = np.array([x.co for x in o.data.vertices]); M, K, T = (np.array([h[j] for h in home]) for j in range(3))
    o.data.vertices.foreach_set("co", ((q - T[i]) / K[i][:, None] + M[i]).ravel()); o.data.attributes.remove(o.data.attributes["part"]); o.data.update()
low = {}
for k in ("Hide", "Wings", "Hard"):
    keep = []
    for p in parts(kind[k], "low_" + k):
        n, j = tris(p), joint(p)
        if k == "Hide": want = {12220: 1800, 3292: 460, 2179: 330}.get(n, n)
        elif k == "Wings": want = 1250
        elif n > 10000: want = 2100                         # his head
        elif j == "bell" and n > 2000: want = 420
        elif j.startswith("song"): want = 40                # the 38 chimes along his back
        elif j.startswith("whisker"): want = 70
        elif n > 1000: want = 260                           # horns
        elif n > 400: want = 110
        else: want = max(6, int(n * .12))
        d = sorted(p.dimensions); hi = copy(p, "hi_" + k)
        if j.startswith("whisker") and n > 300:
            only(p); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.remove_doubles(threshold=.0005); bpy.ops.mesh.tris_convert_to_quads(face_threshold=3.1, shape_threshold=3.1); bpy.ops.object.mode_set(mode="OBJECT"); m = p.modifiers.new("d", "DECIMATE"); m.decimate_type = "UNSUBDIV"; m.iterations = 2; bpy.ops.object.modifier_apply(modifier="d")
        else: simplify(p, want if d[0] < .45 * d[2] or n > 400 else max(want, int(n * .30)))
        apart(hi, p, n); pairs.append(hi); keep.append(p)
        if k == 'Hard': spent = globals().setdefault('spent', Counter()); spent[(j.rstrip('0123456789'), n, want)] += tris(p)
    only(*keep); bpy.ops.object.join(); o = bpy.context.object; o.name = "low_" + k; low[k] = o; only(*pairs); bpy.ops.object.join(); kind[k + '_was'] = kind[k]; kind[k] = bpy.context.object; pairs = []; print(k, len(keep), "parts", tris(o))
print(sum(spent.values()), spent.most_common(14))
# ---- 3. fresh texture space for the three together
for o in low.values():
    while o.data.uv_layers: o.data.uv_layers.remove(o.data.uv_layers[0])
    o.data.uv_layers.new(name="UVMap")
    only(o); bpy.ops.object.shade_smooth_by_angle(angle=.95 if o is low['Hard'] else 1.6)      # sharp edges stay sharp, or thin spikes go black
only(*low.values()); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.0, area_weight=.4, correct_aspect=True, scale_to_bounds=False); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode="OBJECT")
for o in low.values():
    ids = np.zeros(len(o.data.vertices), np.int32); o.data.attributes['part'].data.foreach_get('value', ids); L = o.data.uv_layers[0].data
    for p in o.data.polygons:
        r = (.25 / home[ids[p.vertices[0]]][1]) ** .7
        for l in p.loop_indices: L[l].uv = L[l].uv * r
def scale_uv(o, test, k):
    L = o.data.uv_layers[0].data
    for p in o.data.polygons:
        s = test(o, p)
        for l in p.loop_indices: L[l].uv = L[l].uv * (k if s else 1)
g = {n: low["Hard"].vertex_groups[n].index for n in ("head", "jaw")}
def face(o, p): return any(w.group in g.values() and w.weight > .5 for i in p.vertices for w in o.data.vertices[i].groups)
scale_uv(low["Hard"], face, 2.6); scale_uv(low["Wings"], lambda o, p: True, .42)
# his body is one strip 50 m long, which wastes the picture. Cut it into pieces 5 m long: shifting each piece makes it its own island
o = low["Hide"]; L = o.data.uv_layers[0].data
for p in o.data.polygons:
    for l in p.loop_indices: L[l].uv.x += 40 * int((p.center.y * 4 + 60) // 5)
only(*low.values()); bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.pack_islands(rotate=True, scale=True, margin_method="FRACTION", margin=.0016, shape_method="CONCAVE"); bpy.ops.object.mode_set(mode="OBJECT")
# ---- 4. baking
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 1; S.render.bake.use_selected_to_active = True; S.render.bake.margin = 6; S.render.bake.margin_type = "EXTEND"
img = {n: bpy.data.images.new("Q_" + n, SIZE, SIZE, alpha=False, float_buffer=False, is_data=n != "c") for n in "cno"}
img["c"].generated_color = (.6, .57, .52, 1); img["n"].generated_color = (.5, .5, 1, 1); img["o"].generated_color = (1, 1, 1, 1)
skin = bpy.data.materials.new("Halfsong_skin"); skin.use_nodes = True; nt = skin.node_tree; node = nt.nodes.new("ShaderNodeTexImage"); nt.nodes.active = node
for o in low.values(): o.data.materials.clear(); o.data.materials.append(skin); [setattr(p, "material_index", 0) for p in o.data.polygons]
def glow(o, on):            # for the colour we make the detailed model shine with its own picture, so no light or shade gets in
    for m in o.data.materials:
        t = m.node_tree; out = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL")
        if on:
            b = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED"); e = t.nodes.new("ShaderNodeEmission"); e.name = "glow"; t.links.new(b.inputs["Base Color"].links[0].from_socket, e.inputs[0]); m["old"] = out.inputs[0].links[0].from_node.name; t.links.new(e.outputs[0], out.inputs[0])
        else: t.links.new(t.nodes[m["old"]].outputs[0], out.inputs[0]); t.nodes.remove(t.nodes["glow"])
def bake(what, key, hi, lo, ext, samples=1, far=0.):
    node.image = img[key]; S.cycles.samples = samples; only(lo); hi.select_set(True); bpy.context.view_layer.objects.active = lo
    for o in list(low.values()) + list(kind.values()): o.hide_render = o not in (hi, lo)
    bpy.ops.object.bake(type=what, cage_extrusion=ext, max_ray_distance=ext * 2.2, use_clear=False, use_selected_to_active=True, margin=6, normal_space="TANGENT")
for k, ext in (("Hide", .05), ("Wings", .03), ("Hard", .05)):
    glow(kind[k], True); bake("EMIT", "c", kind[k], low[k], ext); glow(kind[k], False); bake("NORMAL", "n", kind[k], low[k], ext); print("baked", k, flush=True)
S.world = S.world or bpy.data.worlds.new("w")
for k, ext in (("Hide", .05), ("Wings", .03), ("Hard", .05)):   # soft shadows in the creases
    bake("AO", "o", kind[k], low[k], ext, 24)
px = {}
for n in img: a = np.zeros(SIZE * SIZE * 4, np.float32); img[n].pixels.foreach_get(a); px[n] = a.reshape(SIZE, SIZE, 4)
c = px["c"].copy(); c[..., :3] *= (.55 + .45 * np.clip(px["o"][..., :1] * 1.15, 0, 1)); img["c"].pixels.foreach_set(c.ravel())
for n in "cn": img[n].filepath_raw = OUT + "halfsong_%s.png" % n; img[n].file_format = "PNG"; img[n].save()
# ---- 5. hair: keep the ones that show, fewer but wider
hair = kind["Hair"]; cards = parts(hair, "low_hair"); rng = np.random.default_rng(4); keep = []
for i, p in enumerate(sorted(cards, key=lambda p: (joint(p), p.name))):
    on_head = joint(p) in ("head", "jaw", "neck22", "neck21")
    if len(p.data.polygons) == 0 or rng.random() > (.75 if on_head else .58): bpy.data.objects.remove(p); continue
    k = 1.2 if on_head else 1.45; v = np.array([x.co for x in p.data.vertices]); uv = {}
    for pl in p.data.polygons:
        for l, vi in zip(pl.loop_indices, pl.vertices): uv[vi] = tuple(p.data.uv_layers[0].data[l].uv)
    rows = {}                                                  # vertices at the same height in the picture are one row across the card
    for vi, (a, b) in uv.items(): rows.setdefault(round(b, 3), []).append(vi)
    for r in rows.values(): m = v[r].mean(0); v[r] = m + (v[r] - m) * k
    # a clean strip: the left and right edge at four heights, two triangles between each pair
    ks = sorted(rows); ks = [ks[int(round(x))] for x in np.linspace(0, len(ks) - 1, 4)]; pts, tex, src = [], [], []
    for r in ks:
        L = sorted(rows[r], key=lambda vi: uv[vi][0])
        for vi in (L[0], L[-1]): pts.append(tuple(v[vi])); tex.append(uv[vi]); src.append(vi)
    me = bpy.data.meshes.new("card"); me.from_pydata(pts, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(3)]); o = bpy.data.objects.new("card", me); S.collection.objects.link(o); u = me.uv_layers.new(name="UVMap")
    for l in me.loops: u.data[l.index].uv = tex[l.vertex_index]
    for i, vi in enumerate(src):
        for g_ in p.data.vertices[vi].groups:
            n_ = p.vertex_groups[g_.group].name; (o.vertex_groups.get(n_) or o.vertex_groups.new(name=n_)).add([i], g_.weight, "REPLACE")
    bpy.data.objects.remove(p); keep.append(o)
only(*keep); bpy.ops.object.join(); h = bpy.context.object; h.name = "low_Hair"; print("hair", len(keep), tris(h))
im = bpy.data.images["T_Halfsong_Hair_BC.png"]; im.filepath_raw = OUT + "hair.png"; im.file_format = "PNG"; im.save()
[back_home(o) for o in low.values()]
only(*low.values()); bpy.ops.object.join(); b = bpy.context.object; b.name = "Halfsong"; b.data.name = "Halfsong"; print("BODY", tris(b), "HAIR", tris(h), "ALL", tris(b) + tris(h))
b.data.validate(); h.data.validate()
# Light the hair like one soft shape: each strand takes the direction straight out from the middle of his neck or back, not its own flat side
spine = np.array([rig.data.bones[n].head_local for n in [x.name for x in rig.data.bones] if n.startswith(("neck", "back")) or n == "head"]); spine[:, 2] -= .6; N = []
for x in h.data.vertices: d = np.array(x.co) - spine[np.linalg.norm(spine - np.array(x.co), axis=1).argmin()]; d[1] *= .3; d[2] += .4; N.append(tuple(d / np.linalg.norm(d)))
# turn every strand so that its front looks outwards (the back of a strand is lit from the wrong side and goes dark)
import bmesh; bm = bmesh.new(); bm.from_mesh(h.data); bm.normal_update(); bm.faces.ensure_lookup_table()
turn = [f for f in bm.faces if sum(f.normal.dot(Vector(N[v.index])) for v in f.verts) < 0]; bmesh.ops.reverse_faces(bm, faces=turn); bm.to_mesh(h.data); bm.free(); print("turned", len(turn), "of", len(h.data.polygons))
for p in h.data.polygons: p.use_smooth = True
h.data.normals_split_custom_set_from_vertices(N)
for o in kind.values(): bpy.data.objects.remove(o)
bpy.ops.wm.save_as_mainfile(filepath=OUT + "quest_mesh.blend", compress=True)
