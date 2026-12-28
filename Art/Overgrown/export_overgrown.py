# export_overgrown.py - turns /tmp/og_*.npz into FBX files for Unreal (metres here, centimetres there)
# Unreal's y axis runs the other way round from Blender's, so y is mirrored here and the measured tower still lines up.
import bpy, sys, os, numpy as np
sys.argv, keep = [sys.argv[0]], sys.argv[1:]; H = os.path.dirname(os.path.abspath(__file__))
for name in keep or ["TowerRoots", "TowerLeaves", "Portal", "PortalSteps", "PortalGlyphs", "PortalRoots", "PortalLeaves"]:
    d = np.load("/tmp/og_%s.npz" % name); v, f, n, c = d["v"].copy(), d["f"][:, ::-1].copy(), d["n"].copy(), d["c"]; v[:, 1] *= -1; n[:, 1] *= -1; bpy.ops.wm.read_factory_settings(use_empty=True)
    m = bpy.data.meshes.new("SM_GR_" + name); m.vertices.add(len(v)); m.vertices.foreach_set("co", v.ravel()); m.loops.add(f.size); m.loops.foreach_set("vertex_index", f.ravel()); m.polygons.add(len(f)); m.polygons.foreach_set("loop_start", np.arange(0, f.size, 3, dtype=np.int32)); m.update(calc_edges=True); m.polygons.foreach_set("use_smooth", np.ones(len(f), bool))
    m.normals_split_custom_set_from_vertices(n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-9))
    a = m.color_attributes.new("Weights", "BYTE_COLOR", "CORNER"); q = c[f.ravel()]; a.data.foreach_set("color", np.c_[q, np.ones(len(q))].astype(np.float32).ravel())
    u = m.uv_layers.new(name="UV"); u.data.foreach_set("uv", (v[f.ravel()][:, 1:] * .1).astype(np.float32).ravel())
    o = bpy.data.objects.new(m.name, m); bpy.context.scene.collection.objects.link(o); m.materials.append(bpy.data.materials.new("M")); o.select_set(True)
    out = os.path.join(H, "SM_GR_%s.fbx" % name); bpy.ops.export_scene.fbx(filepath=out, use_selection=True, apply_scale_options="FBX_SCALE_UNITS", mesh_smooth_type="OFF", colors_type="LINEAR", path_mode="STRIP", object_types={"MESH"}); print(name, len(f), round(os.path.getsize(out) / 1e6), "MB", flush=True)
