"""
sunlance_shop.py  -  puts the parts together, takes studio pictures, bakes the surfaces and writes the files for Unreal
"""
import bpy, bmesh, math, os
import numpy as np
from mathutils import Vector as V, Matrix, Euler
S = bpy.context.scene
ATLAS = ("plate", "light", "inner", "steel", "bronze", "rubber", "ink")               # these share one set of pictures. Glass and glow keep their own slots

def join(objs, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o = bpy.context.active_object; o.name = o.data.name = name; return o

def assemble(ob, marks, open_=.35):
    """Put the weapon together the way the game does: turbine in the back, four jaws round the front, opened a little."""
    show = []
    def copy(o, mat): c = o.copy(); bpy.context.scene.collection.objects.link(c); c.matrix_world = mat; show.append(c); return c
    copy(ob["SM_Sunlance"], Matrix()); copy(ob["SM_Sunlance_Wheel"], Matrix.Translation(marks["Wheel"]))
    for k in range(4): copy(ob["SM_Sunlance_Jaw"], Matrix.Translation(marks["Jaw"]) @ Matrix.Rotation(math.pi / 4 + k * math.pi / 2, 4, "X") @ Matrix.Translation((0, 0, .0262)) @ Matrix.Rotation(-math.radians(26) * open_, 4, "Y"))
    for o in ob.values(): o.hide_render = True
    return show

def studio(out, tag, views, size=(1400, 900), spp=48):
    w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; b = n["Background"]; t = n.new("ShaderNodeTexCoord"); g = n.new("ShaderNodeSeparateXYZ"); r = n.new("ShaderNodeValToRGB"); l.new(t.outputs["Generated"], g.inputs[0]); l.new(g.outputs[2], r.inputs[0]); l.new(r.outputs[0], b.inputs[0])
    r.color_ramp.elements[0].color = (.16, .17, .20, 1) # BRIGHT; r.color_ramp.elements[1].color = (.50, .58, .72, 1); e = r.color_ramp.elements.new(.5); e.color = (.40, .43, .50, 1); b.inputs[1].default_value = .7
    for loc, e, sz, col in (((.5, .6, .9), 16, .5, (1, .93, .82)), ((-.5, -.7, .5), 9, .6, (.75, .86, 1)), ((.1, -.2, 1.1), 7, .9, (1, 1, 1)), ((.9, -.5, .1), 5, .3, (1, .9, .75))):
        L = bpy.data.lights.new("a", "AREA"); L.energy = e; L.size = sz; L.color = col; o = bpy.data.objects.new("a", L); S.collection.objects.link(o); o.location = loc; o.rotation_euler = (V((.1, 0, .06)) - V(loc)).to_track_quat("-Z", "Y").to_euler()
    c = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", c); S.collection.objects.link(cam); S.camera = cam; c.clip_start = .01
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = spp; S.cycles.use_denoising = True; S.render.resolution_x, S.render.resolution_y = size; S.view_settings.view_transform = "AgX"; S.render.image_settings.file_format = "PNG"
    for name, at, look, lens in views:
        cam.location = at; cam.rotation_euler = (V(look) - V(at)).to_track_quat("-Z", "Y").to_euler(); c.lens = lens; S.render.filepath = os.path.join(out, "%s_%s.png" % (tag, name)); bpy.ops.render.render(write_still=True); print("PICTURE", name, flush=True)

def bake(objs, size):
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.render.bake.margin = 8; S.render.bake.use_clear = False; got = {}; mats = {m for o in objs for m in o.data.materials if m and m.name in ATLAS}
    for what, spp in (("Colour", 8), ("ORM", 10), ("Glow", 4), ("Normal", 4)):
        S.cycles.samples = spp; img = bpy.data.images.new("b" + what, size, size, alpha=False); img.colorspace_settings.name = "sRGB" if what == "Colour" else "Non-Color"; img.generated_color = {"Normal": (.5, .5, 1, 1), "Colour": (.3, .3, .3, 1), "ORM": (1, .5, 0, 1), "Glow": (0, 0, 0, 1)}[what]; undo = []
        for m in bpy.data.materials:
            if not m.use_nodes: continue
            t = m.node_tree; N, L = t.nodes, t.links; x = N.new("ShaderNodeTexImage"); x.image = img if m in mats else bpy.data.images.get("spare") or bpy.data.images.new("spare", 8, 8); N.active = x; made = [x]; p, out = N["Principled BSDF"], N["Material Output"]
            def feed(name, to):
                i = p.inputs[name]
                if i.is_linked: L.new(i.links[0].from_socket, to)
                else: to.default_value = i.default_value
            if what != "Normal":
                e = N.new("ShaderNodeEmission"); made.append(e)
                if what == "Colour": feed("Base Color", e.inputs[0])
                elif what == "Glow":
                    if "GlowOut" in N: L.new(N["GlowOut"].outputs[0], e.inputs[0])
                    else: e.inputs[0].default_value = (0, 0, 0, 1)
                else:
                    c = N.new("ShaderNodeCombineColor"); ao = N.new("ShaderNodeAmbientOcclusion"); ao.samples = 8; ao.inputs["Distance"].default_value = .02; made += [c, ao]; L.new(ao.outputs["AO"], c.inputs[0]); feed("Roughness", c.inputs[1]); feed("Metallic", c.inputs[2]); L.new(c.outputs[0], e.inputs[0])
                L.new(e.outputs[0], out.inputs[0])
            undo.append((t, p, out, made))
        for o in objs:
            for q in objs: q.hide_render = q is not o
            bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.bake(type="NORMAL" if what == "Normal" else "EMIT")
        a = np.empty(size * size * 4, np.float32); img.pixels.foreach_get(a); got[what] = a.reshape(size, size, 4); print("BAKED", what, flush=True)
        for t, p, out, made in undo:
            t.links.new(p.outputs[0], out.inputs[0])
            for n in made: t.nodes.remove(n)
    return got

def go(models, marks, M, mode, here):
    out = os.path.join(here, "export" if mode == "final" else "look"); os.makedirs(out, exist_ok=True); ob = {k: join(v, k) for k, v in models.items()}
    for k, o in ob.items():
        o.data.calc_loop_triangles(); lo = [min(v.co[i] for v in o.data.vertices) * 100 for i in range(3)]; hi = [max(v.co[i] for v in o.data.vertices) * 100 for i in range(3)]; bm = bmesh.new(); bm.from_mesh(o.data); bad = sum(1 for e in bm.edges if not e.is_manifold); bm.free()
        print("MODEL", k, len(o.data.loop_triangles), "triangles, size cm", [round(h - l, 1) for l, h in zip(lo, hi)], "open edges", bad, flush=True)
    views = [("side", (.18, -1.35, .24), (.18, 0, .07), 42), ("front", (1.12, -.60, .28), (.25, 0, .08), 44), ("held", (-.36, .13, .28), (.28, -.01, .06), 26), ("close", (-.10, -.42, .30), (.10, 0, .095), 48)]
    if mode == "look":
        which = os.environ.get("VIEW"); assemble(ob, marks); studio(out, "sunlance", [v for v in views if not which or v[0] in which.split(",")], spp=int(os.environ.get("SPP", 40))); return
    size = int(os.environ.get("BAKE", 4096)); L = list(ob.values())
    for o in L:                                                  # lay everything flat on one shared picture. Wings get more room: they're what you look at
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(64), island_margin=.0005); bpy.ops.object.mode_set(mode="OBJECT")
    bpy.ops.object.select_all(action="DESELECT")
    for o in L: o.select_set(True)
    bpy.context.view_layer.objects.active = L[0]; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.select_all(action="SELECT"); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0009, rotate=True, shape_method="AABB"); bpy.ops.object.mode_set(mode="OBJECT"); print("UNWRAPPED", flush=True)
    got = bake(L, size); got["Normal"][..., 1] = 1 - got["Normal"][..., 1]          # Unreal reads green the other way up
    for k, a in got.items():
        i = bpy.data.images.new("T_Sunlance_" + k, size, size, alpha=False); i.colorspace_settings.name = "Non-Color"; a[..., 3] = 1; i.pixels.foreach_set(a.ravel()); i.filepath_raw = os.path.join(out, "T_Sunlance_%s.png" % k); i.file_format = "PNG"; i.save()
    slots = [bpy.data.materials.new(n) for n in ("M_Sunlance", "M_SunLight")]
    for k, o in ob.items():
        names = [m.name for m in o.data.materials]; idx = [{"glow": 1}.get(names[p.material_index], 0) for p in o.data.polygons]; o.data.materials.clear()
        for m in slots: o.data.materials.append(m)
        o.data.polygons.foreach_set("material_index", idx); es = []; o.hide_render = False
        if k == "SM_Sunlance":
            for n, at in marks.items(): e = bpy.data.objects.new("SOCKET_" + n, None); S.collection.objects.link(e); e.location = at; e.parent = o; es.append(e)
        bpy.ops.object.select_all(action="DESELECT")
        for q in [o] + es: q.select_set(True)
        bpy.context.view_layer.objects.active = o
        bpy.ops.export_scene.fbx(filepath=os.path.join(out, k + ".fbx"), use_selection=True, apply_scale_options="FBX_SCALE_ALL", mesh_smooth_type="FACE", use_tspace=False, add_leaf_bones=False, bake_space_transform=True, axis_forward="-Z", axis_up="Y", use_custom_props=False)
        for q in es: bpy.data.objects.remove(q)
    print("EXPORTED", flush=True)
