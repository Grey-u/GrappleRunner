"""look.py - puts meshes in an empty Blender scene in grey clay and takes a
picture. Only for checking the shape; no colours or textures."""
import sys, numpy as np, bpy, math
from mathutils import Vector


def scene(w, h, spp):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp
    s.cycles.use_denoising = True; s.cycles.max_bounces = 3
    s.render.threads_mode = 'FIXED'; s.render.threads = 1
    s.render.resolution_x, s.render.resolution_y = w, h
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - High Contrast'
    W = bpy.data.worlds.new('w'); s.world = W; W.use_nodes = True
    W.node_tree.nodes['Background'].inputs[0].default_value = (.36, .40, .45, 1)
    W.node_tree.nodes['Background'].inputs[1].default_value = .50
    return s


def clay(name, c, rough=.75):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    return m


def add(name, v, f, mat):
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel())
    me.loops.add(len(f) * 3); me.loops.foreach_set('vertex_index', np.asarray(f, np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, len(f) * 3, 3, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(len(f), bool))
    me.materials.append(mat); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); return o


def sun(rot, e, ang=6):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.angle = math.radians(ang)
    o = bpy.data.objects.new('s', l); o.rotation_euler = [math.radians(a) for a in rot]
    bpy.context.collection.objects.link(o)


def camera(loc, at, lens):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.clip_start = .01
    o = bpy.data.objects.new('c', c); o.location = loc
    o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o); bpy.context.scene.camera = o


def sun_dir(cam, at, side, up):
    d = np.array(cam) - np.array(at); az = math.atan2(d[1], d[0]) + math.radians(side); el = math.radians(up)
    return np.array([math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)])


def key_from(cam, at, side=-55, up=38, e=4.0, ang=3):
    """Sun placed relative to the camera, so relief always reads."""
    d = Vector(cam) - Vector(at); az = math.atan2(d.y, d.x) + math.radians(side); el = math.radians(up)
    v = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
    l = bpy.data.lights.new('k', 'SUN'); l.energy = e; l.angle = math.radians(ang)
    o = bpy.data.objects.new('k', l); o.rotation_euler = v.to_track_quat('Z', 'Y').to_euler()
    bpy.context.collection.objects.link(o)


def floor(z=0):
    s = 40; add('floor', [(-s, -s, z), (s, -s, z), (s, s, z), (-s, s, z)], [(0, 1, 2), (0, 2, 3)], clay('g', (.30, .30, .31), .9))


def shoot(path):
    bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)
