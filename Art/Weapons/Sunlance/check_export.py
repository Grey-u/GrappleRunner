"""check_export.py  -  loads the finished files the way the game will (only the baked pictures) and takes pictures, to catch baking mistakes"""
import bpy, os, sys
from mathutils import Vector as V
bpy.ops.wm.read_factory_settings(use_empty=True); import sunlance_shop as W
E = os.path.join(os.path.dirname(os.path.abspath(__file__)), "export"); ob = {}
m = bpy.data.materials.new("baked"); m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; p = N["Principled BSDF"]
def im(k, srgb): t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(E + "/T_Sunlance_%s.png" % k); t.image.colorspace_settings.name = "sRGB" if srgb else "Non-Color"; return t
L.new(im("Colour", 1).outputs[0], p.inputs["Base Color"]); s = N.new("ShaderNodeSeparateColor"); L.new(im("ORM", 0).outputs[0], s.inputs[0]); L.new(s.outputs[1], p.inputs["Roughness"]); L.new(s.outputs[2], p.inputs["Metallic"])
nt = im("Normal", 0); c = N.new("ShaderNodeSeparateColor"); d = N.new("ShaderNodeCombineColor"); i = N.new("ShaderNodeMath"); i.operation = "SUBTRACT"; i.inputs[0].default_value = 1; L.new(nt.outputs[0], c.inputs[0]); L.new(c.outputs[0], d.inputs[0]); L.new(c.outputs[1], i.inputs[1]); L.new(i.outputs[0], d.inputs[1]); L.new(c.outputs[2], d.inputs[2]); nm = N.new("ShaderNodeNormalMap"); L.new(d.outputs[0], nm.inputs[1]); L.new(nm.outputs[0], p.inputs["Normal"])
L.new(im("Glow", 0).outputs[0], p.inputs["Emission Strength"]); p.inputs["Emission Color"].default_value = (.02, .30, 1, 1)
glow = bpy.data.materials.new("g"); glow.use_nodes = True; q = glow.node_tree.nodes["Principled BSDF"]; q.inputs["Emission Color"].default_value = (.03, .28, 1, 1); q.inputs["Emission Strength"].default_value = 5
glass = bpy.data.materials.new("gl"); glass.use_nodes = True; q = glass.node_tree.nodes["Principled BSDF"]; q.inputs["Transmission Weight"].default_value = 1; q.inputs["Roughness"].default_value = .03; q.inputs["IOR"].default_value = 1.15
for n in ("SM_Sunlance", "SM_Sunlance_Jaw"):
    bpy.ops.object.select_all(action="DESELECT"); bpy.ops.import_scene.fbx(filepath=E + "/%s.fbx" % n); new = list(bpy.context.selected_objects); o = [x for x in new if x.type == "MESH"][0]; print(n, [round(x, 3) for x in o.dimensions], [x.name for x in new if x.type == "EMPTY"])
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM"); bpy.ops.object.transform_apply(location=False)
    for k, sl in enumerate(o.material_slots): sl.material = {"M_SunGlass": glass, "M_SunLight": glow}.get(sl.material.name.split(".")[0], m)
    ob[n] = o
from mathutils import Matrix; import math
for o in ob.values(): o.location = (0, 0, 0)
j = ob["SM_Sunlance_Jaw"]
for w in (1, -1):
    c = j.copy(); bpy.context.scene.collection.objects.link(c); c.matrix_world = Matrix.Translation((.421, 0, .0983 + w * .0013)) @ Matrix.Diagonal((1, 1, w, 1))
j.hide_render = True
W.studio(os.path.join(os.path.dirname(E), "look"), "baked", [("held", (.86, -.62, .34), (.095, 0, .060), 48), ("close", (-.10, -.30, .34), (.13, 0, .11), 48)], spp=32)
