"""
make_skyray.py  -  the drift ray: a gentle 9-metre animal that flies between the islands
=========================================================================================
WHAT THIS IS
  Ambient wildlife (our own design, based on how manta rays swim). They're big, slow and far
  away, which suits VR comfort: nothing rushes past your face. One mesh, 14 bones, one looping
  flap animation.
HOW IT IS MADE
  A wing is a row of cross-sections, like slices of bread: each slice says where the front edge
  is, where the back edge is and how thick the flesh is. The flap is a wave that starts at the
  body and reaches the wing tips a little later, which is what makes it look like swimming.
HOW TO READ THIS (no coding experience needed): lines starting with # are notes. Metres.
  It faces -y, wings along x, z is up.
Run:  python3 make_skyray.py
"""
import math, os, sys
import bpy
import numpy as np
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "Cutscenes")); import filmkit as K
SPAN, LOOP = 4.5, 72                                   # half the wingspan; frames in one flap (3 seconds)
TAIL = [(0, 1.5 + .85 * i, .02) for i in range(6)]

def build(name="SK_GR_SkyRay"):
    S = bpy.context.scene; ns, nc = 181, 88; s = np.linspace(-1, 1, ns); a = np.abs(s); V = []
    lead = -1.95 + 3.0 * a ** 1.85 + .16 * np.exp(-(a / .10) ** 2); trail = 1.55 - .60 * np.sin(np.pi * a ** .9); trail = lead + (trail - lead) * np.sqrt(np.clip(1 - a ** 7, 0, 1)) + .02      # broad swept wings that end in points
    thick = .34 * np.exp(-(a / .24) ** 2) + .10 * (1 - a) ** .8 + .005
    for i in range(ns):
        t = 2 * math.pi * np.arange(nc) / nc; c = (1 - np.cos(t)) / 2; prof = np.sin(t) * (1 - c) ** .35 * 1.08; top = prof > 0        # an aerofoil: blunt nose, thin tail
        V.append(np.stack([np.full(nc, SPAN * s[i]), lead[i] + (trail[i] - lead[i]) * c, thick[i] * np.where(top, prof, prof * .62) + .05 * np.exp(-(a[i] / .3) ** 2)], 1))
    V = np.concatenate(V); idx = np.arange(ns * nc).reshape(ns, nc); q = lambda A, B, C, D: np.stack([A, B, C, D], -1).reshape(-1, 4); F = q(idx[:-1], np.roll(idx[:-1], -1, 1), np.roll(idx[1:], -1, 1), idx[1:]).tolist(); F += [idx[0][::-1].tolist(), idx[-1].tolist()]
    U = [V]; n0 = len(V)
    def tube(path, r, flat=1.0, k=16):
        nonlocal n0; P = [Vector(p) for p in path]; R = []
        for i, p in enumerate(P):
            d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); x = d.cross(Vector((0, 0, 1))).normalized(); z = x.cross(d); R += [p + x * (r[i] * math.cos(2 * math.pi * j / k)) + z * (r[i] * flat * math.sin(2 * math.pi * j / k)) for j in range(k)]
        m = len(P); F.extend([n0 + i * k + j, n0 + i * k + (j + 1) % k, n0 + (i + 1) * k + (j + 1) % k, n0 + (i + 1) * k + j] for i in range(m - 1) for j in range(k)); F.append([n0 + j for j in range(k)][::-1]); F.append([n0 + (m - 1) * k + j for j in range(k)]); U.append(np.array(R)); n0 += m * k
    tube([(0, .9 + .1 * i, .05 - .03 * min(1, i / 10)) for i in range(50)], [max(.012, .17 * (1 - i / 50) ** 1.5) for i in range(50)])                      # tail
    for sx in (-1, 1): tube([(sx * (.42 + .10 * math.sin(i / 11 * 2.6)), -1.25 - .085 * i, .10 - .02 * i) for i in range(12)], [max(.02, .17 * (1 - (i / 11) ** 2.2) + .03) for i in range(12)], .45)   # the two scoops beside the mouth
    V = np.concatenate(U); me = bpy.data.meshes.new(name); me.from_pydata(V.tolist(), [], F); me.flip_normals(); me.shade_smooth(); ob = bpy.data.objects.new(name, me); S.collection.objects.link(ob); bpy.context.view_layer.update()
    # colours painted on the points: deep slate-teal back with pale freckles, cream belly, thin edges
    N = np.empty(len(V) * 3, np.float32); me.vertices.foreach_get("normal", N); N = N.reshape(-1, 3); L = lambda a, b, t: a + (b - a) * t[:, None]; C = lambda *k: np.array(k)
    back = L(C(.030, .058, .070), C(.075, .125, .130), K.step(K.bumps(V, 1.6, 1, 4), -.8, .9)); fr = K.step(K.bumps(V * C(1, 1, .3), .34, 2, 2), .95, 1.25) * K.step(np.abs(V[:, 0]), .25, .8); back = L(back, C(.46, .54, .50), .8 * fr); back = L(back, C(.20, .28, .27), K.step(np.abs(V[:, 0]) / SPAN, .72, 1))
    # shoulder chevrons, like a real manta
    ch = np.abs(V[:, 1] + .55 - .45 * np.abs(V[:, 0])); back = L(back, C(.40, .47, .44), .75 * np.exp(-(ch / .13) ** 4) * K.step(np.abs(V[:, 0]), .35, .6) * (1 - K.step(np.abs(V[:, 0]), 1.2, 1.9)))
    col = L(L(C(.62, .60, .53), C(.40, .42, .40), K.step(K.bumps(V, .8, 4, 4), .2, 1)), back, K.step(N[:, 2], -.25, .15)); me.attributes.new("paint", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[col, np.ones(len(V))].astype(np.float32).ravel())
    m = bpy.data.materials.new("M_SkyRay"); n = K.Net(m); n.put(n.p.inputs["Base Color"], n.new("Attribute", attribute_name="paint").outputs["Color"]); n.p.inputs["Roughness"].default_value = .58; n.p.inputs["Subsurface Weight"].default_value = 0; n.p.inputs["Sheen Weight"].default_value = .2
    tr = n.new("BsdfTranslucent"); tr.inputs[0].default_value = (.30, .42, .36, 1); mx = n.new("MixShader"); tc = n.new("SeparateXYZ"); g = n.new("TexCoord"); n.put(tc.inputs[0], g.outputs["Object"]); mx.inputs[0].default_value = .16; n.put(mx.inputs[1], n.p.outputs[0]); n.put(mx.inputs[2], tr.outputs[0]); n.put(n.out.inputs[0], mx.outputs[0]); K.air(n); me.materials.append(m)
    em = bpy.data.materials.new("M_SkyRay_Eye"); e = K.Net(em); e.p.inputs["Base Color"].default_value = (.01, .01, .012, 1); e.p.inputs["Roughness"].default_value = .08
    # skeleton: a body, four bones along each wing, five down the tail
    ad = bpy.data.armatures.new(name + "_Rig"); arm = bpy.data.objects.new(name + "_Rig", ad); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
    def bone(k, a, b, par=None): e = ad.edit_bones.new(k); e.head, e.tail = a, b; e.parent = ad.edit_bones[par] if par else None
    bone("body", (0, 1.0, .05), (0, -1.4, .05)); X = [.45, 1.45, 2.45, 3.45, 4.5]
    for sx, t in ((1, "l"), (-1, "r")):
        for i in range(4): bone(f"wing_{t}{i+1}", (sx * X[i], .3 * X[i] ** .7 - .35, .04), (sx * X[i + 1], .3 * X[i + 1] ** .7 - .35, .02), f"wing_{t}{i}" if i else "body")
    for i in range(5): bone(f"tail{i+1}", TAIL[i], TAIL[i + 1], f"tail{i}" if i else "body")
    bpy.ops.object.mode_set(mode="OBJECT"); names = [b.name for b in ad.bones]; W = {k: np.zeros(len(V)) for k in names}; ax = np.abs(V[:, 0]); tail = K.step(V[:, 1], 1.5, 1.9) * (ax < .3)
    for t, side in (("l", V[:, 0] >= 0), ("r", V[:, 0] < 0)):                      # each point follows the two nearest bones, blended, so the wing bends smoothly
        pos = np.interp(ax, [.2, .95, 1.95, 2.95, 3.95], [0, 1, 2, 3, 4])
        for i in range(1, 5): W[f"wing_{t}{i}"] = np.clip(1 - np.abs(pos - i), 0, 1) * side * (1 - tail)
    pos = np.interp(V[:, 1], [t[1] + .4 for t in TAIL[:5]], range(1, 6))
    for i in range(1, 6): W[f"tail{i}"] = np.clip(1 - np.abs(pos - i), 0, 1) * tail
    W["body"] = np.clip(1 - sum(W[k] for k in names if k != "body"), 0, 1)
    for k in names:
        vg = ob.vertex_groups.new(name=k)
        for lv in np.unique(np.round(W[k], 2)):
            if lv > 0: vg.add(np.nonzero(np.round(W[k], 2) == lv)[0].tolist(), float(lv), "REPLACE")
    ob.parent = arm; ob.modifiers.new("rig", "ARMATURE").object = arm
    for sx in (-1, 1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.055, location=(sx * .60, -1.18, .10), segments=16, ring_count=10); o = bpy.context.active_object; bpy.ops.object.transform_apply(location=True); o.data.materials.append(em); o.data.shade_smooth(); o.vertex_groups.new(name="body").add(range(len(o.data.vertices)), 1, "REPLACE"); o.parent = arm; o.modifiers.new("rig", "ARMATURE").object = arm
    # the flap: every bone follows the same wave, each one a little later than the one before
    act = bpy.data.actions.new("Flap"); arm.animation_data_create(); arm.animation_data.action = act
    for f in range(0, LOOP + 1, 4):
        w = 2 * math.pi * f / LOOP
        for b in arm.pose.bones:
            b.rotation_mode = "QUATERNION"; k = b.name; B = b.bone.matrix_local.to_3x3()
            if k.startswith("wing"): i = int(k[-1]); sg = 1 if "_l" in k else -1; ang = (.06 + (.20, .20, .24, .32)[i - 1] * math.sin(w - .62 * i)) * -sg; R = Matrix.Rotation(ang, 3, "Y") @ Matrix.Rotation(.10 * math.cos(w - .62 * i) * i / 4, 3, "X")
            elif k.startswith("tail"): i = int(k[-1]); R = Matrix.Rotation(.05 * math.sin(w - .8 * i + 2), 3, "X") @ Matrix.Rotation(.04 * math.sin(w - .7 * i), 3, "Z")
            else: R = Matrix.Rotation(.035 * math.sin(w + 1.2), 3, "X"); b.location = B.inverted() @ Vector((0, 0, -.16 * math.sin(w - .5))); b.keyframe_insert("location", frame=f)
            b.rotation_quaternion = (B.inverted() @ R @ B).to_quaternion(); b.keyframe_insert("rotation_quaternion", frame=f)
    return arm, ob

if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = 24; arm, ob = build()
    K.sky(); K.cloud_sea(); K.fast(1000, 640, 24); S = bpy.context.scene; S.frame_set(24); arm.location = (0, 0, 8); arm.rotation_euler = (0, .25, .5); S.camera = K.camera((5.5, -8.5, 15.5), (0, 0, 7.9), 40); S.render.filepath = os.environ.get("GR_OUT", HERE) + "/skyray.jpg"; bpy.ops.render.render(write_still=True)
