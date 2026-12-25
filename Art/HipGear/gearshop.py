"""
gearshop.py  -  counts, checks, photographs, bakes and exports the hip gear
================================================================================
"look"  = quick studio pictures, to judge the design
"final" = also bakes the surfaces into picture files and writes the FBX for Unreal
"""
import bpy, bmesh, math, os, json
import numpy as np
from mathutils import Vector as V, Matrix
import gearkit as K
S = bpy.context.scene

def join(objs, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join()
    o = bpy.context.active_object; o.name = o.data.name = name; return o

def check():
    """Look for broken parts: holes in the surface, or edges shared by too many faces."""
    bad = {}
    for o in K.PARTS:
        bm = bmesh.new(); bm.from_mesh(o.data); n = sum(1 for e in bm.edges if not e.is_manifold); bm.free()
        if n: bad[o.name] = n
    return bad

def report(objs, label):
    lo, hi = V((9, 9, 9)), V((-9, -9, -9)); v = t = 0
    for o in objs:
        o.data.calc_loop_triangles(); v += len(o.data.vertices); t += len(o.data.loop_triangles)
        for p in o.data.vertices:
            for i in range(3): lo[i] = min(lo[i], p.co[i]); hi[i] = max(hi[i], p.co[i])
    print("%s: size %.1f x %.1f x %.1f cm, %d vertices, %d triangles" % (label, *((hi - lo) * 100), v, t), flush=True)

def mirrored(side):
    o = side.copy(); o.data = side.data.copy(); S.collection.objects.link(o); o.name = "other_hip"
    o.data.transform(Matrix.Scale(-1, 4, (1, 0, 0))); o.data.flip_normals(); return o

def aim(o, at): o.rotation_euler = (V(at) - o.location).to_track_quat("-Z", "Y").to_euler()

def studio(dummy=True):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; bg = w.node_tree.nodes["Background"]; bg.inputs[0].default_value = (.36, .40, .46, 1); bg.inputs[1].default_value = .35
    for loc, sx, sy, e, c in (((-1.1, 1.0, 1.3), 1.2, .5, 34, (1, .95, .88)), ((1.5, .9, .5), .35, 1.5, 24, (.82, .91, 1)), ((.3, -1.4, 1.0), 1.4, .35, 26, (.9, .95, 1)), ((0, 1.7, -.3), 1.6, .3, 7, (1, .97, .92)), ((1.3, -.7, 1.2), .6, .6, 18, (1, .96, .9))):
        l = bpy.data.lights.new("a", "AREA"); l.shape = "RECTANGLE"; l.size, l.size_y, l.energy, l.color = sx, sy, e, c; o = bpy.data.objects.new("a", l); S.collection.objects.link(o); o.location = loc; aim(o, (0, .1, 0))
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0, 0, -.62)); f = bpy.context.active_object; m = bpy.data.materials.new("floor"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (.16, .165, .17, 1); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .6; f.data.materials.append(m)
    if dummy:                       # a plain grey body, only to judge size and fit; never exported
        m = bpy.data.materials.new("dummy"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs[0].default_value = (.20, .20, .21, 1); m.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = .85
        n0 = len(K.PARTS); F = Matrix.Identity(4)
        K.body("torso", F, [(-.10, .165, .110, 2.3), (-.05, .172, .122, 2.4), (.03, .170, .122, 2.4), (.12, .145, .108, 2.3), (.25, .150, .112, 2.3), (.42, .185, .125, 2.4), (.46, .150, .10, 2.3)], m, 48)
        for s in (-1, 1): K.body("leg", F, [(-.62, .058, .062, 2, s * .10, 0), (-.40, .072, .078, 2, s * .098, 0), (-.12, .086, .100, 2, s * .088, 0), (-.04, .080, .095, 2, s * .085, 0)], m, 36)
        extra = K.PARTS[n0:]; del K.PARTS[n0:]; return extra
    return []

SHOTS = {  # name: (camera position, looking at, lens, width, height)
    "back34": ((.95, 1.25, .62), (.02, .13, -.02), 70, 1400, 1000),
    "side": ((2.1, .12, .10), (0, .12, -.01), 85, 1500, 800),
    "front34": ((1.05, -1.25, .55), (.03, .06, -.02), 70, 1400, 1000),
    "launcher": ((.66, -.30, .34), (.215, -.01, .005), 80, 1400, 1000),
    "reels": ((.16, .72, .26), (0, .17, .0), 75, 1400, 1000),
    "lookdown": ((.0, -.20, .66), (.13, .0, .0), 26, 1400, 1000),
}
def shoot(out, names, spp=40, scale=1.0):
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = spp; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
    c = bpy.data.objects.get("cam") or bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    if c.name not in S.collection.objects: S.collection.objects.link(c)
    S.camera = c; c.data.clip_start = .01
    for n in names:
        for o in bpy.data.objects:
            if o.name.startswith("torso"): o.hide_render = n == "lookdown"        # you can't see your own chest from inside
        loc, at, lens, rx, ry = SHOTS[n]; c.location = loc; aim(c, at); c.data.lens = lens; S.render.resolution_x, S.render.resolution_y = int(rx * scale), int(ry * scale)
        S.render.filepath = os.path.join(out, n + ".png"); bpy.ops.render.render(write_still=True)

def run(mode, out, M):
    bad = check(); print("parts with open edges:", bad or "none", flush=True)
    groups = {s: [o for o in K.PARTS if o["side"] == s] for s in ("centre", "side")}; K.PARTS.clear()
    centre, side = join(groups["centre"], "centre"), join(groups["side"], "side")
    if mode == "look":
        other = mirrored(side); report([centre, side, other], "HIP GEAR"); studio()
        shoot(out, os.environ.get("SHOTS", "back34,side,front34").split(","), int(os.environ.get("SPP", 24)), float(os.environ.get("SCALE", .6))); return
    import gearbake; gearbake.final(out, centre, side, mirrored)
