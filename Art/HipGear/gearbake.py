"""
gearbake.py  -  turns the finished gear into files Unreal can use
================================================================================
WHY BAKE? Blender's surface recipes don't exist in Unreal. "Baking" photographs each surface
onto a flat picture (like a sewing pattern), and Unreal wraps that picture round the model.
MAKES
  SM_GR_HipGear.fbx            the model, with two marker points where the cables come out
  T_GR_HipGear_Colour.png      colour
  T_GR_HipGear_ORM.png         red = shadow in corners, green = roughness, blue = metal
  T_GR_HipGear_Normal.png      small bumps (stitches, leather grain, scratches)
"""
import bpy, math, os
import numpy as np
from mathutils import Matrix, Vector as V
S = bpy.context.scene
SIZE = int(os.environ.get("BAKE", 4096))

def unwrap(objs):
    """Lay every face flat on one shared square, with even detail everywhere and no overlaps."""
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT")
    bpy.ops.uv.smart_project(angle_limit=math.radians(62), island_margin=.0008); bpy.ops.uv.select_all(action="SELECT")
    bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.0012, rotate=True, shape_method="CONCAVE"); bpy.ops.object.mode_set(mode="OBJECT")

def bake(objs):
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.render.bake.margin = 10; S.render.bake.use_clear = False; got = {}
    mats = {m for o in objs for m in o.data.materials if m}
    for what, spp in (("Colour", 8), ("ORM", 8), ("Normal", 4)):
        S.cycles.samples = spp; img = bpy.data.images.new("b" + what, SIZE, SIZE, alpha=False); img.colorspace_settings.name = "sRGB" if what == "Colour" else "Non-Color"
        img.generated_color = (.5, .5, 1, 1) if what == "Normal" else ((.2, .2, .2, 1) if what == "Colour" else (1, .5, 0, 1)); undo = []
        for m in mats:
            t = m.node_tree; N, L = t.nodes, t.links; p, out = N["Principled BSDF"], N["Material Output"]; x = N.new("ShaderNodeTexImage"); x.image = img; N.active = x; made = [x]
            def feed(name, to):
                i = p.inputs[name]
                if i.is_linked: L.new(i.links[0].from_socket, to)
                else: to.default_value = i.default_value
            if what != "Normal":
                e = N.new("ShaderNodeEmission"); made.append(e)
                if what == "Colour": feed("Base Color", e.inputs[0])
                else:
                    c = N.new("ShaderNodeCombineColor"); ao = N.new("ShaderNodeAmbientOcclusion"); ao.samples = 8; ao.inputs["Distance"].default_value = .03; made += [c, ao]
                    L.new(ao.outputs["AO"], c.inputs[0]); feed("Roughness", c.inputs[1]); feed("Metallic", c.inputs[2]); L.new(c.outputs[0], e.inputs[0])
                L.new(e.outputs[0], out.inputs[0])
            undo.append((t, p, out, made))
        for o in objs:
            bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
            bpy.ops.object.bake(type="NORMAL" if what == "Normal" else "EMIT")
        a = np.empty(SIZE * SIZE * 4, np.float32); img.pixels.foreach_get(a); got[what] = a.reshape(SIZE, SIZE, 4); print("baked", what, flush=True)
        for t, p, out, made in undo:
            t.links.new(p.outputs[0], out.inputs[0])
            for n in made: t.nodes.remove(n)
    return got

def save(out, name, a, scale=1):
    n = a.shape[0]; i = bpy.data.images.new(name, n, n, alpha=False); i.colorspace_settings.name = "Non-Color"; a[..., 3] = 1; i.pixels.foreach_set(a.ravel()); i.filepath_raw = os.path.join(out, name + ".png"); i.file_format = "PNG"; i.save()

def final(out, centre, side, mirrored):
    objs = [centre, side]; unwrap(objs); got = bake(objs)
    got["Normal"][..., 1] = 1 - got["Normal"][..., 1]          # Unreal reads green the other way up
    for k, a in got.items(): save(out, "T_GR_HipGear_" + k, a)
    # two slots in the game: everything, and the glowing gas cells (so code can light them one day)
    body, cells = bpy.data.materials.new("M_GR_HipGear"), bpy.data.materials.new("M_GR_GasCells")
    for o in objs:
        glow = [m.name.startswith("cells") for m in o.data.materials]; idx = [1 if glow[p.material_index] else 0 for p in o.data.polygons]
        o.data.materials.clear(); o.data.materials.append(body); o.data.materials.append(cells); o.data.polygons.foreach_set("material_index", idx)
    other = mirrored(side); bpy.ops.object.select_all(action="DESELECT")
    for o in (centre, side, other): o.select_set(True)
    bpy.context.view_layer.objects.active = centre; bpy.ops.object.join(); g = bpy.context.active_object; g.name = g.data.name = "SM_GR_HipGear"
    marks = []
    for n, x in (("SOCKET_CableA", .216), ("SOCKET_CableB", -.216)):
        e = bpy.data.objects.new(n, None); S.collection.objects.link(e); e.location = (x, -.105, .040); e.parent = g; marks.append(e)
    bpy.ops.object.select_all(action="DESELECT")
    for o in [g] + marks: o.select_set(True)
    bpy.context.view_layer.objects.active = g
    bpy.ops.export_scene.fbx(filepath=os.path.join(out, "SM_GR_HipGear.fbx"), use_selection=True, apply_scale_options="FBX_SCALE_ALL", mesh_smooth_type="FACE", use_tspace=False, add_leaf_bones=False, bake_space_transform=True, axis_forward="-Z", axis_up="Y")
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "hip_gear.blend")); print("EXPORTED", flush=True)
