# look.py - quick pictures of the overgrown pieces before they go to Unreal:  python3 look.py tower|portal out.png
import bpy, sys, json, math, numpy as np, mathutils
which, out = sys.argv[1:3]; sys.argv = sys.argv[:1]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
def mat(name, col=None, glow=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = .85
    if col: b.inputs["Base Color"].default_value = (*col, 1)
    else: a = m.node_tree.nodes.new("ShaderNodeVertexColor"); a.layer_name = "C"; m.node_tree.links.new(a.outputs[0], b.inputs["Base Color"])
    if glow: b.inputs["Emission Color"].default_value = (*glow, 1); b.inputs["Emission Strength"].default_value = 6
    return m
def obj(name, v, f, m, c=None):
    e = bpy.data.meshes.new(name); e.vertices.add(len(v)); e.vertices.foreach_set("co", np.asarray(v, np.float32).ravel()); e.loops.add(f.size); e.loops.foreach_set("vertex_index", f.astype(np.int32).ravel()); e.polygons.add(len(f)); e.polygons.foreach_set("loop_start", np.arange(0, f.size, f.shape[1], dtype=np.int32)); e.update(calc_edges=True)
    if c is not None: a = e.color_attributes.new("C", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    o = bpy.data.objects.new(name, e); e.materials.append(m); S.collection.objects.link(o)
bark = lambda c: np.array([.13, .095, .065]) * (1 - c[:, :1]) + np.array([.07, .11, .03]) * c[:, :1]; rock = lambda c: (np.array([.30, .28, .25]) * (1 - c[:, :1]) + np.array([.08, .13, .035]) * c[:, :1]) * (1 - .6 * c[:, 1:2])
names = ["TowerRoots", "TowerLeaves"] if which == "tower" else ["Portal", "PortalSteps", "PortalGlyphs", "PortalRoots", "PortalLeaves"]
for n in names:
    d = np.load("/tmp/og_%s.npz" % n); c = d["c"]; obj(n, d["v"], d["f"], mat(n, glow=(.3, .9, 1.0), col=(.3, .9, 1)) if "Glyph" in n else mat(n), c if "Leaves" in n else (bark(c) if "Roots" in n else rock(c)))
if which == "tower":
    J = json.load(open("tower.json")); P = np.full((120, 96, 3), np.nan)
    for i, r in enumerate(J["side"]):
        for j, q in enumerate(r):
            if q: P[i, j] = [(q[0] - 62000) / 100, q[1] / 100, q[2] / 100]
    F = [];
    for i in range(119):
        for j in range(96):
            k = (j + 1) % 96; q = [P[i, j], P[i, k], P[i + 1, k], P[i + 1, j]]
            if all(np.isfinite(x[0]) for x in q) and max(np.linalg.norm(q[0][:2] - x[:2]) for x in q) < 9: F.append([i * 96 + j, i * 96 + k, (i + 1) * 96 + k, (i + 1) * 96 + j])
    obj("wall", np.nan_to_num(P.reshape(-1, 3)), np.array(F), mat("wall", (.25, .24, .22)))
g = 60; obj("ground", np.array([[-900, -900, 0], [900, -900, 0], [900, 900, 0], [-900, 900, 0]], float) + [0, 0, 33 if which == "tower" else -.6], np.array([[0, 1, 2, 3]]), mat("g", (.08, .12, .04)))
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.45, .62, .9, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .9
l = bpy.data.lights.new("s", "SUN"); l.energy = 4; l.angle = .02; l.color = (1, .9, .75); o = bpy.data.objects.new("s", l); o.rotation_euler = (math.radians(55), 0, math.radians(-40)); S.collection.objects.link(o)
c = bpy.data.cameras.new("c"); o = bpy.data.objects.new("c", c); S.collection.objects.link(o); S.camera = o; c.clip_end = 5000
a, b = ((-420, -170, 90), (0, 0, 215)) if which == "tower" else ((-44, -13, 4.5), (0, 0, 17.5)); o.location = a; o.rotation_euler = (mathutils.Vector(b) - mathutils.Vector(a)).to_track_quat("-Z", "Y").to_euler(); c.angle = math.radians(58)
S.render.engine = "CYCLES"; S.cycles.samples = 14; S.cycles.use_denoising = True; S.cycles.max_bounces = 3; S.render.resolution_x, S.render.resolution_y = (800, 1000); S.view_settings.view_transform = "AgX"; S.render.filepath = out; bpy.ops.render.render(write_still=True)
