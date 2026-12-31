"""
deliver.py  -  makes everything for one finished animal: big pictures, a moving video and a painted, moving Blender file.
Run: python3 deliver.py <key> <move,move> <out folder>
"""
from rig import *; import species_first as SF, rig as RG, subprocess, time, shutil
def ready(S):
    """Opens in Blender already showing the painted, lit animal, with the timeline set."""
    for s in bpy.data.screens:
        for a in s.areas:
            if a.type == "VIEW_3D": a.spaces[0].shading.type = "MATERIAL"; a.spaces[0].shading.use_scene_lights = True; a.spaces[0].shading.use_scene_world = True; a.spaces[0].overlay.show_overlays = False
def main(key, moves, out, video=True, light_hair=.55):
    os.makedirs(out, exist_ok=True); cls = [c for c in SF.ALL if c.key == key][0]; bpy.ops.wm.read_factory_settings(use_empty=True); b = cls(); b.HAIRS = int(b.HAIRS * light_hair); b.S = dict(b.S, hair=b.S.get("hair", .0011) / light_hair ** .5); b.build(); ob = rig(b); H = limbs(b, ob); S = bpy.context.scene; S.render.fps = 30; hs = b.S["hs"]; studio(hs); p = person((-b.S["w"] * .5 - .75, -.2, 0)); p.hide_render = True
    fl = bpy.data.materials["floor"].node_tree; n = fl.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 5 / hs; n.inputs["Detail"].default_value = 9; r = fl.nodes.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .7; r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (.030, .029, .030, 1), (.072, .066, .060, 1); c = fl.nodes.new("ShaderNodeTexCoord"); B = fl.nodes["Principled BSDF"]; fl.links.new(c.outputs["Object"], n.inputs["Vector"]); fl.links.new(n.outputs[0], r.inputs[0]); fl.links.new(r.outputs[0], B.inputs["Base Color"]); u = fl.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .5; u.inputs["Distance"].default_value = .02 * hs; fl.links.new(n.outputs[0], u.inputs["Height"]); fl.links.new(u.outputs[0], B.inputs["Normal"])
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); S.collection.objects.link(cam); S.camera = cam; S.cycles.samples = 7; S.render.resolution_x, S.render.resolution_y = 840, 630; S.cycles.max_bounces = 4; k = 0; os.makedirs("/tmp/sp/fr_" + key, exist_ok=True); L = b.S["L"] + hs * .8; lights = [(q, q.location.copy()) for q in bpy.data.objects if q.type == "LIGHT"]; base = {o: o.matrix_world.copy() for o in H.values()}
    for mv in moves:
        [setattr(o, "matrix_world", m) for o, m in base.items()]
        for o in [ob, *H.values()]:
            if o.animation_data: o.animation_data.action = None
            o.animation_data_create(); o.animation_data.action = bpy.data.actions.new("%s_%s" % (mv.capitalize(), o.name)); o.animation_data.action.use_fake_user = True
        D = getattr(RG, mv)(b, ob, H); N = int(ob.animation_data.action.frame_range[1]); S.frame_start, S.frame_end = 1, N; a0 = 25 if mv == "walk" else 48 if mv == "dig" else 62
        cam.location = A([np.cos(np.radians(a0)), np.sin(np.radians(a0)), .30]) * L * b.S.get("far", 2.3); cam.rotation_euler = (V((0, .1 * hs, .47 * hs)) - cam.location).to_track_quat("-Z", "Y").to_euler(); cam.data.lens = 58; S.frame_set(1); ready(S); f = "%s/%s_%s.blend" % (out, b.name.replace(" ", "_").replace("-", "_"), mv); bpy.ops.wm.save_as_mainfile(filepath=f, compress=True, copy=True); print("saved", f, os.path.getsize(f) >> 20, "MB", flush=True)
        if not video:                                                                       # no film: just four quick pictures of the move, to check it
            for j in range(4): g_ = (N - 1) // 5 if mv == "shelter" else 8; S.frame_set(1 + j * g_); y = D * j * g_ / max(N - 1, 1); S.render.resolution_x, S.render.resolution_y = 640, 480; cam.location = A([np.cos(np.radians(a0)), np.sin(np.radians(a0)), .28]) * L * b.S.get("far", 2.3) + A([0, y, 0]); [setattr(o, "location", l + V((0, y, 0))) for o, l in lights]; S.render.filepath = "/tmp/sp/chk_%s_%s%d.png" % (key, mv, j); bpy.ops.render.render(write_still=True)
            [setattr(o, "location", l) for o, l in lights]; continue
        loop = 1 if D else 3; one = (N - 1) // loop                                          # moves on the spot repeat, so one round is drawn and copied
        for fr in range(1, one + 1):
            S.frame_set(fr); y = D * (fr - 1) / max(N - 1, 1); q = np.radians(a0 + (22 * np.sin(np.pi * fr / N) if D else 0)); cam.location = A([np.cos(q), np.sin(q), .28]) * L * b.S.get("far", 2.3) + A([0, y, 0]); cam.rotation_euler = (V((0, y + .1 * hs, .47 * hs)) - cam.location).to_track_quat("-Z", "Y").to_euler()
            for o, l in lights: o.location = l + V((0, y, 0))
            S.render.filepath = "/tmp/sp/fr_%s/%04d.png" % (key, k); k += 1; bpy.ops.render.render(write_still=True)
        for j in range(one * (loop - 1)): shutil.copy("/tmp/sp/fr_%s/%04d.png" % (key, k - one), "/tmp/sp/fr_%s/%04d.png" % (key, k)); k += 1
        for o, l in lights: o.location = l
    if video: subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-i", "/tmp/sp/fr_%s/%%04d.png" % key, "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", "%s/%s_moving.mp4" % (out, b.name.replace(" ", "_").replace("-", "_"))]); print("video done", k, "frames", flush=True)
if __name__ == "__main__": main(sys.argv[1], sys.argv[2].split(","), sys.argv[3], "film" in sys.argv)
