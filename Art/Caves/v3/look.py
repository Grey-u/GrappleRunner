# look.py - quick picture of a cave (python3 look.py Cavern out.png [inside]) with sun and a grey-brown stone
import bpy, sys, numpy as np, math
from mathutils import Vector as Vv
name, out, inside = sys.argv[1], sys.argv[2], len(sys.argv) > 3
d = np.load("/tmp/cave_%s.npz" % name); v, f, w = d["v"], d["f"], d["w"]
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
m = bpy.data.meshes.new("c"); m.vertices.add(len(v)); m.vertices.foreach_set("co", v.ravel()); m.loops.add(f.size); m.loops.foreach_set("vertex_index", f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set("loop_start", np.arange(0, f.size, 3, dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set("use_smooth", np.ones(len(f), bool))
a = m.color_attributes.new("W", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[w, np.ones(len(w))].astype(np.float32).ravel())
o = bpy.data.objects.new("c", m); S.collection.objects.link(o)
M = bpy.data.materials.new("r"); M.use_nodes = True; T = M.node_tree; p = T.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value = .9
at = T.nodes.new("ShaderNodeVertexColor"); at.layer_name = "W"; se = T.nodes.new("ShaderNodeSeparateColor"); T.links.new(at.outputs[0], se.inputs[0])
def mix(a, b, fac):
    x = T.nodes.new("ShaderNodeMix"); x.data_type = "RGBA"; T.links.new(fac, x.inputs[0])
    for i, q in ((6, a), (7, b)):
        if isinstance(q, tuple): x.inputs[i].default_value = (*q, 1)
        else: T.links.new(q, x.inputs[i])
    return x.outputs[2]
c = mix((.36, .31, .25), (.10, .085, .07), se.outputs[1]); c = mix(c, (.16, .13, .10), se.outputs[2]); c = mix(c, (.07, .11, .025), se.outputs[0]); T.links.new(c, p.inputs["Base Color"])
nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 9; bu = T.nodes.new("ShaderNodeBump"); bu.inputs["Distance"].default_value = .25; bu.inputs["Strength"].default_value = .5; T.links.new(nz.outputs[0], bu.inputs["Height"]); T.links.new(bu.outputs[0], p.inputs["Normal"]); m.materials.append(M)
W = bpy.data.worlds.new("w"); S.world = W; W.use_nodes = True; W.node_tree.nodes["Background"].inputs[0].default_value = (.45, .60, .80, 1); W.node_tree.nodes["Background"].inputs[1].default_value = .9
l = bpy.data.lights.new("s", "SUN"); l.energy = 4.5; l.color = (1, .87, .7); l.angle = .02; q = bpy.data.objects.new("s", l); q.rotation_euler = (.95, .1, -.9); S.collection.objects.link(q)
C = bpy.data.cameras.new("c"); co = bpy.data.objects.new("cam", C); S.collection.objects.link(co); S.camera = co
size = v.max(0) - v.min(0)
if inside: C.lens = 18; pos, tgt = Vv((v[:, 0].min() * .55, 1, 1.5)), Vv((6, 0, 4)); g = bpy.data.lights.new("g", "POINT"); g.energy = 9000; g.color = (.8, .9, 1); g.shadow_soft_size = 2; z = bpy.data.objects.new("g", g); z.location = (0, 0, 8); S.collection.objects.link(z)
else: C.lens = 40; pos, tgt = Vv((-size[0] * 1.15, -size[0] * 1.0, 8)), Vv((0, 0, 0))
co.location = pos; co.rotation_euler = (tgt - pos).to_track_quat("-Z", "Y").to_euler()
S.render.engine = "CYCLES"; S.cycles.samples = 24; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = 900, 600; S.view_settings.view_transform = "AgX"; S.render.filepath = out; bpy.ops.render.render(write_still=True)
