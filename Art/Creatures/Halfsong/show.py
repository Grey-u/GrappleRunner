"""show.py  -  python3 show.py build .006   |   python3 show.py photo hero,front .6 14   |   python3 show.py export"""
import sys, os, pickle, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
import numpy as np, sculpt_shared as K; P = "/tmp/hs/seraph.pkl"
if sys.argv[1] == "build":
    import seraph; t = time.time(); d = seraph.build(float(sys.argv[2]), float(sys.argv[3]) if len(sys.argv) > 3 else .0013); pickle.dump(d, open(P, "wb")); print({k: len(v) for k, v in d.items()}, "body", len(d["Body"][0][0]), "secs", round(time.time() - t)); sys.exit()
sys.path.append(os.path.join(H, "..", "LanternPangolin")); from look import *
d = pickle.load(open(P, "rb")); empty(); C = dict(Body=((.60, .56, .50), .62), Horn=((.50, .40, .26), .32), Tooth=((.66, .60, .46), .25), Eye=((.012, .010, .010), .04), White=((.62, .56, .46), .10), Iris=((.42, .02, .015), .08), Lip=((.42, .13, .12), .28), Lid=((.45, .20, .17), .35), Feather=((.80, .78, .73), .60), Arm=((.60, .56, .50), .62))
fv, ff, fc, fl = d.pop("Face"); face = add("Face", fv, ff, clay("Face", (.05, .05, .05), .46)); at = face.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); at.data.foreach_set("color", np.c_[fc, fl].astype(np.float32).ravel()); T = face.data.materials[0].node_tree; q = T.nodes.new("ShaderNodeVertexColor"); q.layer_name = "Col"; bs = T.nodes["Principled BSDF"]; T.links.new(q.outputs[0], bs.inputs["Base Color"]); mr = T.nodes.new("ShaderNodeMapRange"); mr.inputs[3].default_value = .46; mr.inputs[4].default_value = .13; T.links.new(q.outputs[1], mr.inputs[0]); T.links.new(mr.outputs[0], bs.inputs["Roughness"]); bs.inputs["Subsurface Weight"].default_value = .08; bs.inputs["Subsurface Radius"].default_value = (.01, .003, .002); keep = [face]
for k, L in d.items():
    o = 0; V_, F_ = [], []
    for v, f in L: V_.append(v); F_ += (np.asarray(f) + o).tolist(); o += len(v)
    keep.append(add(k, np.concatenate(V_), F_, clay(k, *C[k])))
S = bpy.context.scene
import fur
def hair_mat(): m = bpy.data.materials.new("Fur"); m.use_nodes = True; T = m.node_tree; b = T.nodes.new("ShaderNodeBsdfHairPrincipled"); b.model = "CHIANG"; b.parametrization = "COLOR"; b.inputs["Color"].default_value = (.80, .77, .71, 1); b.inputs["Roughness"].default_value = .32; b.inputs["Radial Roughness"].default_value = .45; T.links.new(b.outputs[0], T.nodes["Material Output"].inputs[0]); return m
hm = hair_mat()
for i, (X, r) in enumerate(fur.coat(d["Body"][0], (fv, ff))):
    n, k = X.shape[:2]; hc = bpy.data.hair_curves.new("Fur%d" % i); hc.add_curves([k] * n); X = X * (-1, 1, 1); hc.position_data.foreach_set("vector", X.astype(np.float32).ravel()); R = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT"); R.data.foreach_set("value", np.tile(r * np.linspace(1, .18, k), n).astype(np.float32)); o = bpy.data.objects.new("Fur%d" % i, hc); S.collection.objects.link(o); hc.materials.append(hm); keep.append(o)
if sys.argv[1] == "export":
    for o in keep: o.scale = (6.5,) * 3
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[2] + ".blend", compress=True); sys.exit()
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.012, .014, .020, 1)
bpy.ops.mesh.primitive_plane_add(size=60); bpy.context.object.data.materials.append(clay("floor", (.020, .021, .025), .55))
for at, e, z, c in (((2.4, -3.2, 3.4), 210, 1.0, (1, .95, .88)), ((-2.6, 2.2, 3.0), 420, 1.2, (.80, .88, 1)), ((-2.2, -2.6, 1.6), 130, 1.2, (.75, .84, 1)), ((3.0, 2.4, .8), 60, 2, (1, .86, .72))): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = z; l.color = c; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (V((-.4, 0, .75)) - V(at)).to_track_quat("-Z", "Y").to_euler()
m = 1.75 / 6.5; A = K.np.array; g = lambda X: (lambda x: K.melt(K.limb(x, [A([0, 0, .80]) * m, A([0, 0, .53]) * m, A([0, .055, .28]) * m, A([0, .06, .02]) * m], [.072 * m, .070 * m, .038 * m, .028 * m], .02 * m), K.melt(K.limb(x, [A([0, .10, .80]) * m, A([0, .145, .64]) * m, A([0, .15, .47]) * m], [.036 * m, .028 * m, .02 * m], .02 * m), K.limb(X, [A([0, 0, .82]) * m, A([0, 0, .935]) * m], [.032 * m, .060 * m]), .01 * m), .02 * m))(np.c_[X[:, 0], np.abs(X[:, 1]), X[:, 2]]); pv, pf = K.march(g, A([-.05, -.07, -.01]), A([.05, .07, .30]), .003, .6, 8); p = add("Person", pv, pf, clay("grey", (.16, .22, .32), .7)); p.location = (.30, -.62, 0)
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; z, spp = float(sys.argv[3]), int(sys.argv[4])
W = dict(hero=((2.6, -3.1, .42), (-.46, .04, .84), 46, (1500, 1300)), front=((5.2, -.6, .75), (0, 0, .86), 62, (1300, 1300)), head=((1.75, -.55, 1.12), (.12, .06, 1.24), 58, (1300, 1000)), face=((1.35, -1.30, 1.00), (.24, -.115, 1.06), 70, (1300, 1000)), side=((-.75, -6.5, .8), (-.75, 0, .78), 62, (1700, 1000)))
for k in sys.argv[2].split(","): c, a, l, r = W[k]; shot("/tmp/hs/s_%s.png" % k, c, a, l, (int(r[0] * z), int(r[1] * z)), spp, None, False); print("photo", k, flush=True)
