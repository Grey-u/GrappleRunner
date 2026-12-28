# export_caves.py - turns the finished caves into FBX files for Unreal, with their markers and weight maps
# Run after make_caves_v3.py:  python3 export_caves.py  ->  SM_GR_Cave_<name>.fbx (metres in Blender, centimetres in Unreal)
import bpy, sys, os, numpy as np
sys.argv, keep = [sys.argv[0]], sys.argv[1:]
import importlib; C = importlib.import_module("make_caves_v3").CAVES
H = os.path.dirname(os.path.abspath(__file__))
for name in keep or C:
    d = np.load("/tmp/cave_%s.npz" % name); v, f, w = d["v"], d["f"], d["w"]; bpy.ops.wm.read_factory_settings(use_empty=True)
    m = bpy.data.meshes.new("SM_GR_Cave_" + name); m.vertices.add(len(v)); m.vertices.foreach_set("co", v.ravel()); m.loops.add(f.size); m.loops.foreach_set("vertex_index", f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set("loop_start", np.arange(0, f.size, 3, dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set("use_smooth", np.ones(len(f), bool))
    a = m.color_attributes.new("Weights", "BYTE_COLOR", "CORNER"); q = w[f.ravel()]; a.data.foreach_set("color", np.c_[q, np.ones(len(q))].astype(np.float32).ravel())
    u = m.uv_layers.new(name="UV"); u.data.foreach_set("uv", (v[f.ravel()][:, :2] * .1).astype(np.float32).ravel())      # the rock material wraps photos by position, so these only need to exist
    o = bpy.data.objects.new(m.name, m); bpy.context.scene.collection.objects.link(o); o.data.materials.append(bpy.data.materials.new("Rock"))
    for kind, pts in C[name]["sockets"].items():
        for i, p in enumerate(pts): e = bpy.data.objects.new("SOCKET_%s_%d" % (kind, i), None); bpy.context.scene.collection.objects.link(e); e.location = p; e.parent = o
    bpy.ops.object.select_all(action="SELECT"); bpy.context.view_layer.objects.active = o
    out = os.path.join(H, "SM_GR_Cave_%s.fbx" % name); bpy.ops.export_scene.fbx(filepath=out, use_selection=True, apply_scale_options="FBX_SCALE_UNITS", mesh_smooth_type="OFF", colors_type="LINEAR", path_mode="STRIP", object_types={"MESH", "EMPTY"})
    print(name, len(f), "triangles", round(os.path.getsize(out) / 1e6, 1), "MB", flush=True)
