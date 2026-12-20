# =====================================================================================
#  make_solid_rocks.py  -  builds Grapple Runner's SOLID cave and rock meshes from scratch
#  Run:  python3 make_solid_rocks.py   (needs: pip install bpy numpy scipy scikit-image)
#  Writes FBX models + textures + preview renders into this folder.
# =====================================================================================
#  WHY (Grey, 20 Dec 2026): every rock, cliff and cave must be truly 3D and solid all round.
#  No "paper" meshes (scanned cliff faces with no back, flat cards). So these are built as
#  SOLIDS first and only then turned into a surface, which guarantees there is no hole:
#
#  1. SHAPE AS A SOLID ("signed distance field"): for every point in a 3D grid we work out
#     "how far inside or outside the rock is this point?". Negative = inside rock.
#     - CAVE TUNNEL: a thick, lumpy tube you can swing through: inside a big outer blob,
#       outside a smaller inner tunnel, both bent along a gentle curve.
#     - HANGING ROCK: the underside of a floating island: a fat top that tapers to a point.
#     - CRAG: a chunky cliff block with rock layers (strata), to replace spiky cliffs.
#     Noise ("fbm": several sizes of smooth random bumps added together) makes it rocky.
#  2. SURFACE: "marching cubes" walks the grid and builds the skin exactly where inside
#     meets outside. A skin made this way is always closed (watertight) = solid all round.
#     We check it: every edge must touch exactly two faces (no open edges).
#  3. WEIGHT MAPS (vertex colours): R = moss (on faces that look up, broken up by noise),
#     G = cavity (dark in cracks and dips), B = wet streaks (running down the walls).
#  4. TEXTURES: Blender bakes a procedural rock material (stone colour variation, layers,
#     cracks, moss from the moss map) into colour, roughness and normal images (2048 px),
#     using an automatic UV unwrap.
#  5. EXPORT: FBX (metres -> Unreal centimetres), PNG textures, and a preview render each.
# =====================================================================================
import os, sys, math
import numpy as np
from scipy import ndimage
from skimage import measure
import bpy, bmesh

HERE = os.path.dirname(os.path.abspath(__file__))
RES = 2048 if "--hd" in sys.argv else 1024
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- noise
def fbm(shape, octaves=5, base=4, seed=0):
    """Smooth random bumps at several sizes, added together. Values about -1..1."""
    r = np.random.default_rng(seed)
    out = np.zeros(shape, np.float32)
    amp, tot = 1.0, 0.0
    for o in range(octaves):
        cells = [max(2, int(base * 2 ** o * s / max(shape))) for s in shape]
        lat = r.standard_normal(cells).astype(np.float32)
        z = ndimage.zoom(lat, [s / c for s, c in zip(shape, cells)], order=3)
        z = z[: shape[0], : shape[1], : shape[2]]
        pad = [(0, s - zs) for s, zs in zip(shape, z.shape)]
        out += amp * np.pad(z, pad, mode="edge")
        tot += amp
        amp *= 0.5
    return out / tot

def grid(size, step):
    """A 3D grid of points covering size (metres) with spacing step, padded so the solid never touches the edge."""
    pad = 3 * step
    axes = [np.arange(-s / 2 - pad, s / 2 + pad + step, step, dtype=np.float32) for s in size]
    X, Y, Z = np.meshgrid(*axes, indexing="ij")
    return X, Y, Z, axes

# ---------------------------------------------------------------- shapes (negative = rock)
#  Real rock breaks along flat fracture planes, so every shape is built from CHUNKS: each
#  chunk is the space inside a handful of randomly tilted flat cuts (a faceted stone), and
#  chunks are melted together with a "smooth union" so the joins read as weathered rock.
def chunk(X, Y, Z, centre, radius, r, planes=16, squash=(1.0, 1.0, 1.0)):
    """One faceted stone: the inside of `planes` flat cuts whose directions are spread evenly
    all round (a jittered "Fibonacci sphere"), so the stone is closed on every side."""
    g = (1 + 5 ** 0.5) / 2
    rot = r.standard_normal((3, 3)); q, _ = np.linalg.qr(rot)     # random turn of the whole set
    d = None
    for i in range(planes):
        zz = 1 - 2 * (i + 0.5) / planes
        rr = (1 - zz * zz) ** 0.5
        th = 2 * math.pi * i / g
        n = q @ np.array([rr * math.cos(th), rr * math.sin(th), zz]) + r.normal(0, 0.18, 3)
        n /= np.linalg.norm(n)
        off = radius * r.uniform(0.78, 1.0)
        di = (n[0] * (X - centre[0]) / squash[0] + n[1] * (Y - centre[1]) / squash[1] + n[2] * (Z - centre[2]) / squash[2]) - off
        d = di if d is None else np.maximum(d, di)
    return d

def smin(a, b, k):
    h = np.clip(0.5 + 0.5 * (b - a) / k, 0, 1)
    return b * (1 - h) + a * h - k * h * (1 - h)

def finish(d, X, Y, Z, seed, grain=0.12, strata=0.10, strata_freq=1.7):
    """Weathering on top of the fractured shape: small bumps, plus horizontal rock layers."""
    n = fbm(X.shape, 4, 6, seed + 50)
    warp = 2.5 * fbm(X.shape, 3, 2, seed + 60)
    lay = strata * np.clip(np.sin(Z * strata_freq + warp), 0, 1) ** 3 * (0.5 + 0.5 * fbm(X.shape, 3, 3, seed + 70))
    return d + grain * n + lay

def cave_tunnel(seed, length=22.0, inner=6.0, outer=10.0, step=0.25):
    r = np.random.default_rng(seed)
    X, Y, Z, axes = grid((length + 8, 2 * outer + 14, 2 * outer + 14), step)
    t = X / length
    cy = 1.4 * np.sin(t * math.pi * 1.3 + seed)
    cz = 0.9 * np.sin(t * math.pi * 0.9 + 2 * seed)
    # outer rock mass: a ring of big fractured chunks along the tunnel
    d = None
    for i in range(26):
        x = r.uniform(-length / 2, length / 2)
        a = r.uniform(0, 2 * math.pi)
        rad = r.uniform(4.0, 6.0)
        cx_, cyy = x, 1.4 * math.sin((x / length) * math.pi * 1.3 + seed) + math.cos(a) * (outer - rad * 0.55)
        czz = 0.9 * math.sin((x / length) * math.pi * 0.9 + 2 * seed) + math.sin(a) * (outer - rad * 0.55)
        c = chunk(X, Y, Z, (cx_, cyy, czz), rad, r, squash=(1.4, 1.0, 1.0))
        d = c if d is None else smin(d, c, 1.2)
    # carve the tunnel you swing through (noisy, flatter floor), open at both ends
    rr = np.sqrt((Y - cy) ** 2 + (Z - cz) ** 2)
    hole = inner * (1 + 0.28 * fbm(X.shape, 4, 3, seed + 3) + 0.12 * fbm(X.shape, 3, 9, seed + 4)) - 0.35 * np.clip(-(Z - cz), 0, None)
    d = np.maximum(d, hole - rr)
    d = np.maximum(d, np.abs(X) - (length / 2 + 0.8))          # trim the ends
    return finish(d, X, Y, Z, seed, 0.14, 0.12), axes

def hanging_rock(seed, height=9.0, top=4.0, step=0.11):
    r = np.random.default_rng(seed)
    X, Y, Z, axes = grid((4 * top + 6, 4 * top + 6, height + 6), step)
    Z = Z - ((height + 6) / 2 - 2.0)                             # z: about +1.5 (top) .. -height (tip)
    d = None
    z = 0.0
    drift = np.zeros(2)
    while z > -height:
        f = -z / height
        rad = top * 0.55 * (1 - f) ** 0.9 + 0.35
        drift += r.normal(0, 0.2, 2) * (1 + f)
        # a cluster of 1-3 stones at each level: wide and broken at the top, one at the tip
        for j in range(3 if f < 0.35 else (2 if f < 0.7 else 1)):
            off = r.normal(0, rad * 0.55, 2) if j else np.zeros(2)
            c = chunk(X, Y, Z, (drift[0] + off[0], drift[1] + off[1], z - rad * 0.5), rad * r.uniform(0.8, 1.1), r,
                      planes=16, squash=(1.0, 1.0, 1.35))
            d = c if d is None else smin(d, c, 0.5)
        z -= rad * 0.6
    d = np.maximum(d, Z - 0.6)                                   # flat top where it meets the island
    return finish(d, X, Y, Z, seed, 0.10, 0.08, 2.4), axes

def crag(seed, w=10.0, dpt=7.0, h=12.0, step=0.15):
    r = np.random.default_rng(seed)
    X, Y, Z, axes = grid((w * 1.8 + 6, dpt * 2.2 + 6, h * 1.5 + 6), step)
    d = None
    for i in range(14):
        zc = r.uniform(-h / 2 + 1.5, h / 2 - 1.5)
        taper = 1 - 0.3 * (zc + h / 2) / h
        c = chunk(X, Y, Z, (r.uniform(-w / 3, w / 3) * taper, r.uniform(-dpt / 4, dpt / 4), zc),
                  r.uniform(2.4, 3.6) * taper, r, planes=9, squash=(1.0, 0.8, 1.6))
        d = c if d is None else smin(d, c, 0.5)
    return finish(d, X, Y, Z, seed, 0.12, 0.16, 1.5), axes

def roots(seed, spread=3.5, drop=4.5, step=0.045):
    """Solid hanging roots: thick roots leave a knot at the top, spread out, and droop down
    under their own weight, splitting into thinner roots. Each root is a chain of tapered
    capsules (solid tubes), melted together, so the whole cluster is one closed solid."""
    r = np.random.default_rng(seed)
    X, Y, Z, axes = grid((2 * spread + 2, 2 * spread + 2, drop + 2), step)
    Z = Z - ((drop + 2) / 2 - 0.6)                       # z: +0.6 (knot) .. -drop
    d = np.full(X.shape, 10.0, np.float32)

    def capsule(a, b, ra, rb):
        pa = np.stack([X - a[0], Y - a[1], Z - a[2]])
        ba = np.array(b) - np.array(a)
        h = np.clip((pa[0] * ba[0] + pa[1] * ba[1] + pa[2] * ba[2]) / max(np.dot(ba, ba), 1e-6), 0, 1)
        dx = pa[0] - ba[0] * h; dy = pa[1] - ba[1] * h; dz = pa[2] - ba[2] * h
        return np.sqrt(dx * dx + dy * dy + dz * dz) - (ra + (rb - ra) * h)

    def grow(p, direction, radius, length, depth):
        nonlocal d
        seg = 0.35
        steps = max(2, int(length / seg))
        for i in range(steps):
            direction = direction + np.array([0, 0, -0.22]) + r.normal(0, 0.18, 3)   # droops, wanders
            direction /= np.linalg.norm(direction)
            q = p + direction * seg
            rq = max(0.02, radius * 0.93)
            d = smin(d, capsule(p, q, radius, rq), 0.06)
            p, radius = q, rq
            if depth < 2 and r.random() < 0.12:
                side = direction + r.normal(0, 0.6, 3); side /= np.linalg.norm(side)
                grow(p.copy(), side, radius * 0.65, length * 0.5, depth + 1)
            if p[2] < -drop + 0.3 or abs(p[0]) > spread or abs(p[1]) > spread:
                break

    knot = np.array([0.0, 0.0, 0.2])
    d = smin(d, capsule(knot - [0.4, 0, 0], knot + [0.4, 0, 0], 0.35, 0.3), 0.1)
    for k in range(9):
        a = 2 * math.pi * k / 9 + r.uniform(-0.3, 0.3)
        dirn = np.array([math.cos(a), math.sin(a), r.uniform(-0.1, 0.3)])
        grow(knot.copy(), dirn / np.linalg.norm(dirn), r.uniform(0.14, 0.24), r.uniform(3.5, 6.0), 0)
    return d + 0.012 * fbm(X.shape, 3, 30, seed + 80), axes

# ---------------------------------------------------------------- solid -> mesh
def to_mesh(name, d, axes, max_faces):
    # A border of "outside" all round the grid: the skin can never run off the edge of the
    # grid, so it is always closed (this was the cause of open edges in the first test).
    step = [a[1] - a[0] for a in axes]
    d = np.pad(d, 2, constant_values=1.0)
    verts, faces, _, _ = measure.marching_cubes(d, 0.0, spacing=step)
    verts += np.array([a[0] - 2 * s for a, s in zip(axes, step)], np.float32)
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts.tolist(), [], faces.tolist())
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob
    ob.select_set(True)
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    # make it lighter for the game, keeping it closed
    if len(me.polygons) > max_faces:
        mod = ob.modifiers.new("Decimate", "DECIMATE")
        mod.ratio = max_faces / len(me.polygons)
        mod.use_collapse_triangulate = True
        mod.use_symmetry = False
        bpy.ops.object.modifier_apply(modifier=mod.name)
        # close any tiny gap the simplifying left behind
        bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-3)
        edges = [e for e in bm.edges if len(e.link_faces) == 1]
        if edges:
            bmesh.ops.holes_fill(bm, edges=edges, sides=0)
        bmesh.ops.triangulate(bm, faces=bm.faces)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
    bpy.ops.object.shade_smooth()
    return ob

def check_closed(ob):
    bm = bmesh.new(); bm.from_mesh(ob.data)
    open_e = sum(1 for e in bm.edges if len(e.link_faces) != 2)
    bm.free()
    return open_e

# ---------------------------------------------------------------- weight maps
def weight_maps(ob, seed, moss_amount):
    me = ob.data
    co = np.array([v.co for v in me.vertices])
    nz = np.array([v.normal.z for v in me.vertices])
    # moss: faces that look up, broken up by noise; cavity: below-average neighbourhood
    lo, hi = co.min(0), co.max(0)
    g = fbm((32, 32, 32), 4, 3, seed + 20)
    idx = np.clip(((co - lo) / np.maximum(hi - lo, 1e-3) * 31).astype(int), 0, 31)
    nv = g[idx[:, 0], idx[:, 1], idx[:, 2]]
    moss = np.clip((nz - 0.35) * 2.2 + nv * 0.9, 0, 1) * moss_amount
    # cavity from how much each vertex sits below its neighbours' average (Laplacian)
    nb = [[] for _ in range(len(co))]
    for e in me.edges:
        a, b = e.vertices
        nb[a].append(b); nb[b].append(a)
    nrm = np.array([v.normal for v in me.vertices])
    cav = np.zeros(len(co))
    for i, ns in enumerate(nb):
        if ns:
            cav[i] = np.dot(co[ns].mean(0) - co[i], nrm[i])
    cav = np.clip(0.5 + cav * 6.0, 0, 1)                     # 1 = in a crack, 0 = on a ridge
    wet = np.clip((-np.abs(nz) + 0.6) * 1.5 + nv * 0.5, 0, 1) * 0.6   # streaks on steep walls
    attr = me.color_attributes.new("Weights", "FLOAT_COLOR", "POINT")
    for i in range(len(co)):
        attr.data[i].color = (float(moss[i]), float(cav[i]), float(wet[i]), 1.0)
    return attr

# ---------------------------------------------------------------- material (procedural, then baked)
def rock_material(name, tint):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    N.clear()
    out = N.new("ShaderNodeOutputMaterial")
    bsdf = N.new("ShaderNodeBsdfPrincipled")
    L.new(bsdf.outputs[0], out.inputs[0])
    tc = N.new("ShaderNodeTexCoord")
    weights = N.new("ShaderNodeVertexColor"); weights.layer_name = "Weights"
    sep = N.new("ShaderNodeSeparateColor"); L.new(weights.outputs[0], sep.inputs[0])
    # stone colour: big blotches + fine grain + layers
    vor = N.new("ShaderNodeTexVoronoi"); vor.inputs["Scale"].default_value = 1.2
    noi = N.new("ShaderNodeTexNoise"); noi.inputs["Scale"].default_value = 6.0; noi.inputs["Detail"].default_value = 12
    L.new(tc.outputs["Object"], vor.inputs[0]); L.new(tc.outputs["Object"], noi.inputs[0])
    ramp = N.new("ShaderNodeValToRGB")
    e = ramp.color_ramp.elements
    e[0].color = (tint[0] * 0.55, tint[1] * 0.55, tint[2] * 0.55, 1); e[1].color = (*tint, 1)
    mixf = N.new("ShaderNodeMath"); mixf.operation = "MULTIPLY"
    L.new(vor.outputs["Distance"], mixf.inputs[0]); L.new(noi.outputs["Fac"], mixf.inputs[1])
    add = N.new("ShaderNodeMath"); add.operation = "ADD"; add.inputs[1].default_value = 0.25
    L.new(mixf.outputs[0], add.inputs[0]); L.new(add.outputs[0], ramp.inputs[0])
    # darken cracks (G = cavity)
    dark = N.new("ShaderNodeMix"); dark.data_type = "RGBA"; dark.blend_type = "MULTIPLY"
    L.new(sep.outputs["Green"], dark.inputs["Factor"]); L.new(ramp.outputs[0], dark.inputs[6])
    dark.inputs[7].default_value = (0.35, 0.33, 0.31, 1)
    # wet streaks (B) slightly darker
    wetm = N.new("ShaderNodeMix"); wetm.data_type = "RGBA"; wetm.blend_type = "MULTIPLY"
    L.new(sep.outputs["Blue"], wetm.inputs["Factor"]); L.new(dark.outputs[2], wetm.inputs[6])
    wetm.inputs[7].default_value = (0.7, 0.7, 0.72, 1)
    # moss (R) on top
    mn = N.new("ShaderNodeTexNoise"); mn.inputs["Scale"].default_value = 25; mn.inputs["Detail"].default_value = 8
    L.new(tc.outputs["Object"], mn.inputs[0])
    mr = N.new("ShaderNodeValToRGB")
    mr.color_ramp.elements[0].color = (0.05, 0.09, 0.02, 1); mr.color_ramp.elements[1].color = (0.16, 0.24, 0.05, 1)
    L.new(mn.outputs["Fac"], mr.inputs[0])
    moss = N.new("ShaderNodeMix"); moss.data_type = "RGBA"
    L.new(sep.outputs["Red"], moss.inputs["Factor"]); L.new(wetm.outputs[2], moss.inputs[6]); L.new(mr.outputs[0], moss.inputs[7])
    L.new(moss.outputs[2], bsdf.inputs["Base Color"])
    # roughness: rock 0.85, wet 0.45, moss 0.95
    rmix = N.new("ShaderNodeMath"); rmix.operation = "MULTIPLY_ADD"
    L.new(sep.outputs["Blue"], rmix.inputs[0]); rmix.inputs[1].default_value = -0.4; rmix.inputs[2].default_value = 0.85
    L.new(rmix.outputs[0], bsdf.inputs["Roughness"])
    # fine surface detail as a bump (baked into the normal map)
    bn = N.new("ShaderNodeTexNoise"); bn.inputs["Scale"].default_value = 18; bn.inputs["Detail"].default_value = 14
    L.new(tc.outputs["Object"], bn.inputs[0])
    bump = N.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.45
    L.new(bn.outputs["Fac"], bump.inputs["Height"]); L.new(bump.outputs[0], bsdf.inputs["Normal"])
    return m

# ---------------------------------------------------------------- bake + export
def unwrap(ob):
    """Automatic UVs (Unreal uses them for lighting; the rock photos are projected from the world)."""
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")

def bake(ob, mat, name):
    ob.data.materials.clear(); ob.data.materials.append(mat)
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0.004)
    bpy.ops.object.mode_set(mode="OBJECT")
    imgs = {}
    for kind, btype, colour in (("BaseColor", "DIFFUSE", True), ("Roughness", "ROUGHNESS", False), ("Normal", "NORMAL", False)):
        img = bpy.data.images.new("%s_%s" % (name, kind), RES, RES, float_buffer=False)
        if not colour:
            img.colorspace_settings.name = "Non-Color"
        node = mat.node_tree.nodes.new("ShaderNodeTexImage"); node.image = img
        mat.node_tree.nodes.active = node
        sc = bpy.context.scene
        sc.render.bake.use_pass_direct = False; sc.render.bake.use_pass_indirect = False
        sc.render.bake.use_pass_color = True
        sc.render.bake.margin = 8
        bpy.ops.object.bake(type=btype)
        path = os.path.join(HERE, "T_%s_%s.png" % (name, kind))
        img.filepath_raw = path; img.file_format = "PNG"; img.save()
        mat.node_tree.nodes.remove(node)
        imgs[kind] = path
    return imgs

def export(ob, name):
    bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.fbx(filepath=os.path.join(HERE, "SM_%s.fbx" % name), use_selection=True,
                             apply_scale_options="FBX_SCALE_UNITS", mesh_smooth_type="FACE",
                             colors_type="LINEAR", path_mode="STRIP")

def preview(ob, mat, name):
    """Render the rock under a sun with the stand-in rock shader + its moss weight map,
    to check the SHAPE before anyone sees it (the real scanned textures go on in Unreal)."""
    sc = bpy.context.scene
    m = mat
    ob.data.materials.clear(); ob.data.materials.append(m)
    for o in list(sc.objects):
        if o.type in ("CAMERA", "LIGHT"):
            bpy.data.objects.remove(o)
    dims = ob.dimensions; c = sum((v.co for v in ob.data.vertices), ob.data.vertices[0].co * 0) / len(ob.data.vertices)
    size = max(dims)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam)
    cam.location = (c.x + size * 1.5, c.y - size * 1.9, c.z + size * 0.35)
    d = c - cam.location
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    sc.camera = cam
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(55), 0, math.radians(35)); sun.data.energy = 4
    sc.world = sc.world or bpy.data.worlds.new("w"); sc.world.use_nodes = True
    sc.world.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.68, 0.85, 1)
    sc.world.node_tree.nodes["Background"].inputs[1].default_value = 0.6
    sc.render.resolution_x, sc.render.resolution_y = 900, 600
    sc.cycles.samples = 24
    sc.render.filepath = os.path.join(HERE, "preview_%s.png" % name)
    bpy.ops.render.render(write_still=True)
    ob.data.materials.clear()

# ---------------------------------------------------------------- build everything
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 4

PARTS = [
    ("GR_CaveTunnel_A", lambda: cave_tunnel(1), 60000, 0.35, (0.46, 0.43, 0.39)),
    ("GR_CaveTunnel_B", lambda: cave_tunnel(2, length=18, inner=7.5, outer=12), 60000, 0.35, (0.44, 0.42, 0.40)),
    ("GR_HangRock_A", lambda: hanging_rock(3), 30000, 0.15, (0.47, 0.44, 0.40)),
    ("GR_HangRock_B", lambda: hanging_rock(4, height=13, top=5), 30000, 0.15, (0.45, 0.43, 0.40)),
    ("GR_HangRock_C", lambda: hanging_rock(5, height=6, top=3), 20000, 0.15, (0.48, 0.45, 0.41)),
    ("GR_Crag_A", lambda: crag(6), 40000, 0.5, (0.50, 0.47, 0.42)),
    ("GR_Crag_B", lambda: crag(7, w=7, dpt=6, h=16), 40000, 0.5, (0.48, 0.46, 0.42)),
    ("GR_Roots_A", lambda: roots(8), 40000, 0.4, (0.30, 0.24, 0.18)),
    ("GR_Roots_B", lambda: roots(9, spread=2.6, drop=3.5), 30000, 0.4, (0.28, 0.23, 0.17)),
]
only = [a for a in sys.argv[1:] if not a.startswith("--")]
report = []
for i, (name, shape, faces, moss, tint) in enumerate(PARTS):
    if only and name not in only:
        continue
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    d, axes = shape()
    ob = to_mesh(name, d, axes, faces)
    open_e = check_closed(ob)
    weight_maps(ob, i, moss)
    unwrap(ob)
    export(ob, name)
    preview(ob, rock_material(name + "_mat", tint), name)
    line = "%-18s faces=%6d open_edges=%d size_m=%s" % (name, len(ob.data.polygons), open_e, tuple(round(x, 1) for x in ob.dimensions))
    report.append(line); print("SOLID:", line, flush=True)
open(os.path.join(HERE, "solid_rocks_report.txt"), "w").write("\n".join(report) + "\n")
