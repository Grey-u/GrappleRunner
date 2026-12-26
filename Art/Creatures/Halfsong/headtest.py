"""headtest.py  -  the head on its own, from the side, three-quarter and front, to compare with the references.  python3 headtest.py .0018 .5 12"""
import sys, os; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; import numpy as np, head2 as K
from sculpt_shared import Loft; nk = Loft([(.02, 0, .01), (-.08, 0, .0), (-.20, 0, -.05), (-.34, 0, -.16)], [(.050, .052, .050, 2)] + [(.054, .058, .052, 2), (.062, .070, .058, 2), (.075, .085, .070, 2)], (0, 0, 1), 500)
v, f, c, fl, n = K.build(lambda p: nk.dist(p), float(sys.argv[1])); print("points", len(v), "scales", n)
sys.path.append(os.path.join(H, "..", "LanternPangolin")); from look import *
empty(); S = bpy.context.scene; o = add("Face", v, f, clay("Face", (.05,) * 3)); a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[c, fl].astype(np.float32).ravel()); T = o.data.materials[0].node_tree; q = T.nodes.new("ShaderNodeVertexColor"); q.layer_name = "Col"; b = T.nodes["Principled BSDF"]; T.links.new(q.outputs[0], b.inputs["Base Color"]); r = T.nodes.new("ShaderNodeMapRange"); r.inputs[3].default_value = .48; r.inputs[4].default_value = .14; T.links.new(q.outputs[1], r.inputs[0]); T.links.new(r.outputs[0], b.inputs["Roughness"])
hm, tm, ey, ir, pu = clay("horn", (.34, .27, .18), .42), clay("tooth", (.60, .53, .38), .22), clay("white", (.55, .48, .38), .08), clay("iris", (.36, .02, .015), .06), clay("pupil", (.004,) * 3, .03)
T = hm.node_tree; vc = T.nodes.new("ShaderNodeVertexColor"); vc.layer_name = "Col"; T.links.new(vc.outputs[0], T.nodes["Principled BSDF"].inputs["Base Color"])
for x, y in K.horns(): o = add("h", x, y, hm); a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[K.horn_colour(x, 36), np.ones(len(x))].astype(np.float32).ravel())
for x, y in K.teeth(): add("t", x, y, tm)
def ball(c, r, n=20): a, b = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, 2 * n, endpoint=False), indexing="ij"); i = np.arange(2 * n * n).reshape(n, 2 * n); return np.stack([np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)], -1).reshape(-1, 3) * r + c, np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4)
for s in (1, -1):
    for h, y, u, R in ((.116, .0425, .0300, .0195), (.040, .0560, .052, .0085), (.176, .0405, .022, .0075)):
        p = K.WF((h, s * y, u)); d = K.WF((h, s * (y + .1), u + .045)) - p; d /= np.linalg.norm(d)
        for g, k, m in ((0, 1, ey), (.50, .60, ir), (.86, .30, pu)): add("e", *ball(p + d * R * g, R * k), m)
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.020, .022, .028, 1)
for at, e, z, k in (((-1.0, -1.1, 1.1), 20, .3, (1, .94, .86)), ((.9, .8, .9), 26, .4, (.78, .87, 1)), ((.6, -1.2, -.1), 5, .6, (.8, .87, 1)), ((-1.2, .5, -.2), 4, .5, (1, .86, .74))): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = z; l.color = k; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (V((-.03, 0, 0)) - V(at)).to_track_quat("-Z", "Y").to_euler()
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; z = float(sys.argv[2])
for k, cam in (("side", (.08, -1.38, .02)), ("three", (-.92, -.82, .10)), ("front", (-1.28, -.10, .04))): shot("/tmp/hs/h_%s.png" % k, cam, (.07 if k != "front" else 0, 0, -.03), 68 if k != "front" else 74, (int(1300 * z), int(1100 * z)), int(sys.argv[3]), None, False); print("photo", k, flush=True)
from PIL import Image; L = [Image.open("/tmp/hs/h_%s.png" % k).convert("RGB") for k in ("side", "three", "front")]; W = L[0].width; B = Image.new("RGB", (W * 3, L[0].height)); [B.paste(i, (W * j, 0)) for j, i in enumerate(L)]; B.save("/tmp/hs/h.png")
import pickle; bpy.ops.wm.save_as_mainfile(filepath="/mnt/user-data/outputs/Halfsong_head.blend", compress=True)
