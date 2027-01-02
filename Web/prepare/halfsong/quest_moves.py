"""
quest_moves.py  -  Halfsong for the Quest browser game (step 2 of 2: his skeleton, his movements, and the finished file)
================================================================================
WHAT THIS DOES, IN ORDER
  1. Opens the full dragon and works out all his movements: swimming through the air, galloping, roaring and the 12 attacks.
  2. Keeps 59 of his joints out of about 270 (a Quest can't move more than that quickly). For each picture of each movement
     it writes down exactly where those 59 joints are on the full dragon, so the light one moves the same way.
  3. Hands every point of the light model over to the joints that are left. Between two kept joints along his neck and back
     a point belongs partly to each, so he still bends in a smooth curve.
  4. Saves halfsong.glb: two meshes (skin, hair), one skeleton, all movements. Plus halfsong.json: facts about the attacks.
Run:  python3 quest_moves.py <Halfsong_VR.blend> <folder from step 1>
"""
import os, sys, json, runpy; SRC, OUT = sys.argv[1], sys.argv[2].rstrip("/") + "/"; HERE = os.path.dirname(os.path.abspath(__file__)); ART = os.path.join(HERE, "../../../Art/Creatures/Halfsong")
os.environ["HS"] = "nofbx,nopic"; sys.argv = ["attacks.py", SRC, OUT + "moves"]; sys.path[:0] = [ART]
import bpy, numpy as np; from mathutils import Matrix
import attacks; attacks.main(); facts = json.load(open(OUT + "moves/attacks.json"))
S = bpy.context.scene; rig = bpy.data.objects["Halfsong_skeleton"]; B = rig.data.bones
KEEP = ["Origin", "root", "neck05", "neck10", "neck15", "neck20", "head", "jaw"] + ["back%02d" % i for i in (4, 8, 12, 16, 20, 25, 30, 35, 40, 45, 50, 53)] + ["bell"]
for s in ".L", ".R": KEEP += [n + s for n in ("upperArm", "forearm", "hand", "upperWing", "lowerWing", "wingHand", "wingPointer3", "wingMiddle1", "wingMiddle4", "wingMiddle7", "wingRing2", "wingRing5", "wingPinky2", "wingPinky5", "thigh", "lowerLeg", "ankle", "whisker1", "whisker4")]
KEEP = [b.name for b in B if b.name in KEEP]; print("joints", len(KEEP)); assert len(KEEP) <= 60
def up(b):                                            # the nearest kept joint above this one
    b = b.parent
    while b and b.name not in KEEP: b = b.parent
    return b.name if b else None
def share(name):                                      # which kept joints does this old joint's skin go to, and how much to each?
    if name in KEEP: return {name: 1.}
    b = B[name]; n = 0; lo = b
    while lo.name not in KEEP: lo = lo.parent; n += 1
    base = name.split(".")[0].rstrip("0123456789"); m, hi = 0, b                # the next kept joint further along the same chain
    while True:
        k = [c for c in hi.children if c.name.split(".")[0].rstrip("0123456789") == base]
        if not k: return {lo.name: 1.}
        hi = k[0]; m += 1
        if hi.name in KEEP: return {lo.name: m / (m + n), hi.name: n / (m + n)}
SHARE = {b.name: share(b.name) for b in B}
# ---- where the kept joints are, in every picture
CLIPS = [("Swim", 2), ("Gallop", 1), ("Roar", 2)] + [(f["name"], 2) for f in facts]; film = {}; rest = {n: B[n].matrix_local.copy() for n in KEEP}; parent = {n: up(B[n]) for n in KEEP}
for name, step in CLIPS:
    a = bpy.data.actions["A_Halfsong_" + name]; rig.animation_data.action = a
    if a.slots: rig.animation_data.action_slot = a.slots[0]
    f0, f1 = (int(x) for x in a.frame_range); frames = list(range(f0, f1 + 1, step)); frames += [f1] * (frames[-1] != f1); film[name] = []
    for f in frames: S.frame_set(f); film[name].append((f - f0, {n: rig.pose.bones[n].matrix.copy() for n in KEEP}))
    print(name, len(frames), "pictures", flush=True)
# ---- the light dragon
bpy.ops.wm.open_mainfile(filepath=OUT + "quest_mesh.blend"); S = bpy.context.scene; S.render.fps = 24; old = bpy.data.objects["Halfsong_skeleton"]; meshes = [bpy.data.objects["Halfsong"], bpy.data.objects["low_Hair"]]
length = {b.name: b.length for b in old.data.bones}; bpy.data.objects.remove(old); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]
arm = bpy.data.objects.new("Halfsong_rig", bpy.data.armatures.new("rig")); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
for n in KEEP: e = arm.data.edit_bones.new(n); e.head, e.tail = (0, 0, 0), (0, max(length[n], .2), 0); e.matrix = rest[n]; e.parent = arm.data.edit_bones.get(parent[n]) if parent[n] else None
bpy.ops.object.mode_set(mode="OBJECT")
for o in meshes:
    W = [{} for _ in o.data.vertices]
    for v in o.data.vertices:
        for g in v.groups:
            for n, k in SHARE[o.vertex_groups[g.group].name].items(): W[v.index][n] = W[v.index].get(n, 0) + g.weight * k
    o.vertex_groups.clear(); vg = {n: o.vertex_groups.new(name=n) for n in KEEP}
    for i, w in enumerate(W):
        top = sorted(w.items(), key=lambda x: -x[1])[:4] or [("root", 1.)]; t = sum(x for _, x in top) or 1
        for n, x in top: vg[n].add([i], x / t, "REPLACE")
    o.parent = arm; m = o.modifiers.new("Armature", "ARMATURE"); m.object = arm
    for a in list(o.data.attributes):
        if a.name.startswith("custom") or a.data_type == "FLOAT_COLOR": 
            try: o.data.attributes.remove(a)
            except Exception: pass
arm.animation_data_create()
for b in arm.pose.bones: b.rotation_mode = "QUATERNION"
RI = {n: rest[n].inverted() for n in KEEP}
for name, _ in CLIPS:
    act = bpy.data.actions.new(name); arm.animation_data.action = act; last = {}
    for f, M in film[name]:
        for n in KEEP:
            p = parent[n]; local = (RI[p] @ rest[n]).inverted() @ (M[p].inverted() @ M[n]) if p else RI[n] @ M[n]; loc, q, sc = local.decompose()
            if n in last and last[n].dot(q) < 0: q.negate()
            last[n] = q; b = arm.pose.bones[n]; b.location, b.rotation_quaternion = loc, q; b.keyframe_insert("rotation_quaternion", frame=f); b.keyframe_insert("location", frame=f)
    act.use_fake_user = True; t = arm.animation_data.nla_tracks.new(); t.name = name; t.strips.new(name, 0, act); t.mute = True
arm.animation_data.action = None
def paint(name, colour, normal=None, alpha=False, rough=.72):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = t.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = rough; i = t.nodes.new("ShaderNodeTexImage"); i.image = bpy.data.images.load(colour); t.links.new(i.outputs[0], b.inputs["Base Color"])
    if normal: k = t.nodes.new("ShaderNodeTexImage"); k.image = bpy.data.images.load(normal); k.image.colorspace_settings.name = "Non-Color"; nn = t.nodes.new("ShaderNodeNormalMap"); t.links.new(k.outputs[0], nn.inputs[1]); t.links.new(nn.outputs[0], b.inputs["Normal"])
    if alpha: r = t.nodes.new("ShaderNodeMath"); r.operation = "GREATER_THAN"; r.inputs[1].default_value = .5; t.links.new(i.outputs[1], r.inputs[0]); t.links.new(r.outputs[0], b.inputs["Alpha"])
    m.use_backface_culling = False; return m
from PIL import Image
Image.open(OUT + "halfsong_c.png").convert("RGB").save(OUT + "halfsong_c.jpg", quality=88); Image.open(OUT + "halfsong_n.png").convert("RGB").resize((1024, 1024), Image.LANCZOS).save(OUT + "halfsong_n.jpg", quality=90); 
# The hair picture: the see-through part was white, and that white leaked in round every strand. Fill it with the colour of the hair next to it.
# Strands are also darker at the root than at the tip, which is what makes a mane look deep instead of flat.
from PIL import ImageFilter
h = np.asarray(Image.open(OUT + "hair.png").convert("RGBA").resize((1024, 1024), Image.LANCZOS)).astype(float) / 255; k = h[..., 3:] > .5; rgb = np.where(k, h[..., :3], 0.); near, much = rgb, k.astype(float)
for size in (4, 16, 64):
    f = lambda x: np.stack([np.asarray(Image.fromarray((x[..., i] * 255).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(size))) / 255. for i in range(x.shape[2])], 2)
    b, w = f(near), f(much); near = np.where(much > .5, near, np.where(w > .02, b / np.maximum(w, .02), 0)); much = np.where(w > .02, 1., much)
near = np.where(much > .5, near, rgb[k[..., 0]].mean(0)); root = np.linspace(.50, .95, 1024)[:, None, None]; out = np.concatenate([near * root, np.maximum(h[..., 3:], 3 / 255)], 2); Image.fromarray((out.clip(0, 1) * 255).astype(np.uint8)).save(OUT + "hair_small.png")
for o, m in zip(meshes, (paint("skin", OUT + "halfsong_c.jpg", OUT + "halfsong_n.jpg"), paint("hair", OUT + "hair_small.png", alpha=True, rough=.6))): o.data.materials.clear(); o.data.materials.append(m); [setattr(p, "material_index", 0) for p in o.data.polygons]
meshes[1].name = "Halfsong_hair"; bpy.ops.wm.save_as_mainfile(filepath=OUT + "quest_halfsong.blend", compress=True)
bpy.ops.export_scene.gltf(filepath=OUT + "halfsong.glb", export_format="GLB", export_animations=True, export_animation_mode="NLA_TRACKS", export_force_sampling=False, export_optimize_animation_size=True, export_tangents=False, export_yup=True, export_def_bones=False, export_image_format="WEBP", export_image_quality=86)
json.dump(dict(joints=len(KEEP), fps=24, units="metres, full size; the PC game shows him at the same size as its BodyScale says", attacks=facts), open(OUT + "halfsong.json", "w"), indent=1); print("GLB", os.path.getsize(OUT + "halfsong.glb") // 1000, "KB")
