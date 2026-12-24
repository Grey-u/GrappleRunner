"""
export_characters.py  -  turns the new models into FBX files Unreal can import
===============================================================================
WHAT IT MAKES (in Art/Export/)
  SK_GR_Warden.fbx    the stone giant + skeleton + "Wake" animation
  SK_GR_SkyRay.fbx    the drift ray + skeleton + looping "Flap" animation
  SK_GR_*_Colour.png  each one's skin as a picture
HOW TO READ THIS (no coding experience needed)
  The models keep their colours on their points. Unreal is happiest with a picture, so this
  unwraps each model flat (like peeling an orange) and paints the colours on to that picture.
Run:  python3 Art/Enemies/make_colossus.py   then   python3 Art/export_characters.py
"""
import os, sys
import bpy
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "Export"); os.makedirs(OUT, exist_ok=True)
for d in ("Cutscenes", "Creatures", "Enemies"): sys.path.insert(0, os.path.join(HERE, d))
import filmkit as K, make_skyray as RAY

def bake(ob, name, size):
    """Unwrap the model and paint its finished colours into a picture."""
    S = bpy.context.scene; bpy.ops.object.select_all(action="DESELECT"); ob.select_set(True); bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.002); bpy.ops.object.mode_set(mode="OBJECT"); mods = [(m, m.show_render) for m in ob.modifiers]
    for m, _ in mods: m.show_render = m.show_viewport = False
    im = bpy.data.images.new(name, size, size, alpha=False); mat = ob.data.materials[0]; t = mat.node_tree; i = t.nodes.new("ShaderNodeTexImage"); i.image = im; t.nodes.active = i; p = next(n for n in t.nodes if n.type == "BSDF_PRINCIPLED"); o = next(n for n in t.nodes if n.type == "OUTPUT_MATERIAL"); e = t.nodes.new("ShaderNodeEmission"); t.links.new(p.inputs["Base Color"].links[0].from_socket, e.inputs[0]); t.links.new(e.outputs[0], o.inputs[0])
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 4; S.render.bake.margin = 6; bpy.ops.object.bake(type="EMIT"); im.filepath_raw = f"{OUT}/{name}.png"; im.file_format = "PNG"; im.save()
    for m, v in mods: m.show_render = m.show_viewport = True

def save(arm, name, start, end):
    S = bpy.context.scene; S.frame_start, S.frame_end = start, end; bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True)
    for c in arm.children: c.select_set(True)
    bpy.context.view_layer.objects.active = arm; bpy.ops.export_scene.fbx(filepath=f"{OUT}/{name}.fbx", use_selection=True, object_types={"ARMATURE", "MESH"}, add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, mesh_smooth_type="FACE", apply_scale_options="FBX_SCALE_ALL")

def thin(ob, target):
    n = len(ob.data.polygons)
    if n > target: bpy.context.view_layer.objects.active = ob; d = ob.modifiers.new("thin", "DECIMATE"); d.ratio = target / n; bpy.ops.object.modifier_move_to_index(modifier="thin", index=0); bpy.ops.object.modifier_apply(modifier="thin")

if __name__ == "__main__":
    # the Warden: about 60,000 triangles, which is fine for one giant on screen
    bpy.ops.wm.open_mainfile(filepath=os.environ.get("GR_WARDEN", os.path.join(HERE, "Enemies", "colossus.blend"))); arm = bpy.data.objects["Warden"]; b = bpy.data.objects["SK_GR_Warden"]; thin(b, 60000); K.tag(b, 1.4, 1.12); K.stone("M_Warden_Stone", 1.9, old=b.data.materials[0], haze=0); bake(b, "SK_GR_Warden_Colour", 4096); save(arm, "SK_GR_Warden", 1, 118); print("Warden", len(b.data.polygons), "triangles,", len(arm.data.bones), "bones")
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 24; arm, ob = RAY.build(); bake(ob, "SK_GR_SkyRay_Colour", 2048); thin(ob, 9000); save(arm, "SK_GR_SkyRay", 0, RAY.LOOP); print("Ray", len(ob.data.polygons), "faces,", len(arm.data.bones), "bones")
    # check: read both files back, the way Unreal will
    for n in ("SK_GR_Warden", "SK_GR_SkyRay"):
        bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=f"{OUT}/{n}.fbx"); o = max((x for x in bpy.data.objects if x.type == "MESH"), key=lambda x: len(x.data.vertices)); print("CHECK", n, [round(v, 2) for v in o.dimensions], "groups", len(o.vertex_groups), "uv", len(o.data.uv_layers), "anim", [tuple(a.frame_range) for a in bpy.data.actions])
