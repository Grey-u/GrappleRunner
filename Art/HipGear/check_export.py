"""
check_export.py  -  opens the EXPORTED files from scratch, the way Unreal will, and photographs them.
If something went wrong in the export (wrong size, missing picture, inside-out faces) it shows here.
Run:  python3 check_export.py <folder with the fbx and pngs> <folder for pictures>
"""
import bpy, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = map(os.path.abspath, sys.argv[1:3]); os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
import gearshop as G
bpy.ops.import_scene.fbx(filepath=SRC + "/SM_GR_HipGear.fbx")
o = next(x for x in bpy.data.objects if x.type == "MESH"); print("markers:", [(x.name, [round(v, 3) for v in x.matrix_world.translation]) for x in bpy.data.objects if x.type == "EMPTY"])
bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o; bpy.ops.object.transform_apply(); G.report([o], "EXPORTED GEAR"); print("slots:", [m.name for m in o.data.materials])
for m in o.data.materials:
    m.use_nodes = True; N, L = m.node_tree.nodes, m.node_tree.links; N.clear(); p = N.new("ShaderNodeBsdfPrincipled"); q = N.new("ShaderNodeOutputMaterial"); L.new(p.outputs[0], q.inputs[0])
    if "Cells" in m.name: p.inputs["Emission Color"].default_value = (.62, .95, .8, 1); p.inputs["Emission Strength"].default_value = .55; p.inputs["Base Color"].default_value = (.02, .03, .02, 1); continue
    def pic(k, c): t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(SRC + "/T_GR_HipGear_%s.png" % k); t.image.colorspace_settings.name = c; return t.outputs[0]
    L.new(pic("Colour", "sRGB"), p.inputs["Base Color"]); s = N.new("ShaderNodeSeparateColor"); L.new(pic("ORM", "Non-Color"), s.inputs[0]); L.new(s.outputs[1], p.inputs["Roughness"]); L.new(s.outputs[2], p.inputs["Metallic"])
    s2, inv, c = N.new("ShaderNodeSeparateColor"), N.new("ShaderNodeMath"), N.new("ShaderNodeCombineColor"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1; L.new(pic("Normal", "Non-Color"), s2.inputs[0])
    L.new(s2.outputs[0], c.inputs[0]); L.new(s2.outputs[1], inv.inputs[1]); L.new(inv.outputs[0], c.inputs[1]); L.new(s2.outputs[2], c.inputs[2]); n = N.new("ShaderNodeNormalMap"); L.new(c.outputs[0], n.inputs[1]); L.new(n.outputs[0], p.inputs["Normal"])
G.studio(); G.shoot(OUT, os.environ.get("SHOTS", "back34,launcher,reels,front34").split(","), int(os.environ.get("SPP", 40)), float(os.environ.get("SCALE", .62)))
