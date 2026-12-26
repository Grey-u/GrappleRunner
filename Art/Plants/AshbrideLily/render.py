"""
render.py  -  takes clay photographs of the Ashbride lily

HOW TO RUN IT
  python3 render.py mid.npz out.png view=whole w=480 h=640 s=8
  Views are listed in VIEWS below: where the camera looks (mm), how far away it
  is, which side it stands on (az), how high (el), and the lens.
"""
import sys, bpy, numpy as np, re
from mathutils import Vector
OUT = '/tmp/plants/AshbrideLily/'
A = dict(x.split('=') for x in sys.argv[3:]); w, h, spp = int(A.get('w', 480)), int(A.get('h', 480)), int(A.get('s', 8))
from views import VIEWS
tgt, dist, az, el, lens = VIEWS[A['view']] if 'view' in A else (0, 0, 0, 0, 0)
if 'tgt' in A: tgt = [float(x) for x in A['tgt'].split(',')]
dist, az, el, lens = float(A.get('dist', dist)), float(A.get('az', az)), float(A.get('el', el)), float(A.get('lens', lens))
only = re.compile(A.get('only', '.')); mask = 'mask' in A

a_, e_ = np.radians(az), np.radians(el); d_ = Vector((np.cos(e_) * np.cos(a_), np.cos(e_) * np.sin(a_), np.sin(e_))); t_ = Vector(tgt) * .001
r_ = Vector((-np.sin(a_), np.cos(a_), 0)); u_ = d_.cross(r_)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def clay(name, col, rough):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; return m
M = [clay('clay', (.44, .39, .35), .5), clay('dark clay', (.205, .165, .135), .7), clay('ground clay', (.25, .23, .21), .85)]
D = np.load(sys.argv[1] if '/' in sys.argv[1] else OUT + sys.argv[1]); tris = 0
for k in [k[2:] for k in D.files if k.startswith('V_')]:
    if not only.search(k): continue
    V, Q, c = D['V_' + k] * .001, D['Q_' + k], int(D['C_' + k]); n = Q.shape[1]
    if 'crop' in A:                                 # leave out what the camera cannot see (saves memory)
        q = V - np.array(t_ + d_ * dist * .001); z = -(q @ np.array(d_)); keep = (np.abs(q @ np.array(r_)) < z * 18 / lens * 1.18 * max(1, 1)) & (np.abs(q @ np.array(u_)) < z * 18 / lens * 1.18 * max(1, h / w)) & (z > 0)
        Q = Q[keep[Q].any(1)]
        if not len(Q): continue
        us, inv = np.unique(Q, return_inverse=True); V = V[us]; Q = inv.reshape(-1, n).astype(np.int32)
    me = bpy.data.meshes.new(k); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(Q.size); me.loops.foreach_set('vertex_index', Q.ravel())
    me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start', np.arange(0, Q.size, n, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(Q), n, np.int32))
    me.polygons.foreach_set('use_smooth', np.ones(len(Q), bool)); me.update(calc_edges=True); me.materials.append(M[c]); tris += len(Q) * (n - 2)
    sc.collection.objects.link(bpy.data.objects.new(k, me)); del V, Q
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = lens; cam.clip_start = .005
t = Vector(tgt) * .001; a, e = np.radians(az), np.radians(el); d = Vector((np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e)))
co.location = t + d * dist * .001; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = spp; sc.cycles.use_denoising = True; sc.cycles.denoising_prefilter = 'FAST'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 1
for p_ in ('debug_use_compact_bvh',):
    if hasattr(sc.cycles, p_): setattr(sc.cycles, p_, True)
sc.render.resolution_x, sc.render.resolution_y = w, h; sc.view_settings.view_transform = 'AgX' if not mask else 'Standard'; sc.view_settings.look = 'AgX - Medium High Contrast' if not mask else 'None'
W = bpy.data.worlds.new('w'); sc.world = W; W.use_nodes = True; W.node_tree.nodes['Background'].inputs[0].default_value = (.62, .68, .78, 1); W.node_tree.nodes['Background'].inputs[1].default_value = .30
if mask:
    sc.render.film_transparent = True; sc.cycles.samples = 2; sc.cycles.use_denoising = False
else:
    def lamp(da, de, energy, size, col, far=2.2):
        L = bpy.data.lights.new('l', 'AREA'); L.energy = energy; L.size = size; L.color = col; o = bpy.data.objects.new('l', L); sc.collection.objects.link(o)
        q, r = np.radians(az + da), np.radians(de); v = Vector((np.cos(r) * np.cos(q), np.cos(r) * np.sin(q), np.sin(r))); o.location = t + v * far; o.rotation_euler = (-v).to_track_quat('-Z', 'Y').to_euler()
    lamp(-52, 42, 62, .35, (1, .95, .88)); lamp(150, 30, 40, .5, (.85, .92, 1)); lamp(60, 12, 9, 1.4, (.9, .95, 1)); lamp(-48 if 'low' in A else 10, -20 if 'low' in A else 8, float(A.get('low', 4)), .5, (1, .97, .92))
    # studio floor and curved back wall, mid grey like the pangolin board
    n = 40; g = np.linspace(-1, 1, 2) * 12; prof = [(-4 + 0, 0)]; pr = [(x, 0) for x in (6, -2)] + [(-2 - 2 * np.sin(q), 2 - 2 * np.cos(q)) for q in np.linspace(0, 1.57, 24)] + [(-4, 12)]
    r = Vector((np.cos(a), np.sin(a), 0)); s = Vector((-np.sin(a), np.cos(a), 0)); vs = [tuple(r * p + s * y + Vector((0, 0, q - .0002 - float(A.get('drop', 0))))) for p, q in pr for y in g]
    me = bpy.data.meshes.new('b'); me.from_pydata(vs, [], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pr) - 1)]); me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.materials.append(clay('floor', (.16, .165, .17), .8)); sc.collection.objects.link(bpy.data.objects.new('b', me))
sc.render.filepath = sys.argv[2] if sys.argv[2][0] == '/' else OUT + sys.argv[2]; bpy.ops.render.render(write_still=True); import resource; print('tris', tris, 'peak MB', resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024)
