"""look.py  -  the clay photo set, plus the check against the real animal's outline."""
import bpy, math, sys, os
import numpy as np
from mathutils import Vector as V
def empty(): bpy.ops.wm.read_factory_settings(use_empty=True)
def add(name, v, f, mat, smooth=True):
    m = bpy.data.meshes.new(name); m.from_pydata(np.c_[-v[:, 0], v[:, 1], v[:, 2]].tolist(), [], [tuple(int(i) for i in q) for q in f]); m.update(); m.polygons.foreach_set("use_smooth", [smooth] * len(m.polygons)); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); m.materials.append(mat); import bmesh; b = bmesh.new(); b.from_mesh(m); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(m); b.free(); return o
def clay(name, c, r=.55): m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (*c, 1); p.inputs["Roughness"].default_value = r; return m
def stage():
    S = bpy.context.scene; w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.62, .64, .66, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .35
    g = clay("floor", (.32, .32, .32), .9); m = bpy.data.meshes.new("sweep"); a = np.linspace(0, math.pi / 2, 16); prof = [(-6, 0)] + [(3 + 1.5 * math.sin(t), 1.5 - 1.5 * math.cos(t)) for t in a] + [(4.5, 7)]; vs = []; [vs.extend([(-9, y, z), (9, y, z)]) for y, z in prof]; m.from_pydata(vs, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(prof) - 1)]); o = bpy.data.objects.new("sweep", m); m.materials.append(g); m.polygons.foreach_set("use_smooth", [True] * len(m.polygons)); S.collection.objects.link(o); S["sweep"] = o.name
    for at, e, s in (((1.2, -1.6, 2.0), 60, .8), ((-2.0, -1.0, 1.0), 14, 1.4), ((-1.6, 1.6, 1.6), 45, .7)): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = s; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (V((-.6, 0, .2)) - V(at)).to_track_quat("-Z", "Y").to_euler()
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
def shot(path, cam, at, lens=75, res=(1200, 800), spp=24, ortho=None, turn_sweep=True):
    S = bpy.context.scene; c = bpy.data.cameras.new("c"); c.lens = lens; c.clip_end = 200; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); o.location = cam; o.rotation_euler = (V(at) - V(cam)).to_track_quat("-Z", "Y").to_euler()
    if ortho: c.type = "ORTHO"; c.ortho_scale = ortho
    if turn_sweep: s = bpy.data.objects["sweep"]; d = V(at) - V(cam); s.rotation_euler = (0, 0, math.atan2(d.y, d.x) - math.pi / 2); s.location = (at[0], at[1], 0)
    S.camera = o; S.render.resolution_x, S.render.resolution_y = res; S.cycles.samples = spp; S.render.filepath = path; S.render.image_settings.file_format = "PNG"; bpy.ops.render.render(write_still=True)
