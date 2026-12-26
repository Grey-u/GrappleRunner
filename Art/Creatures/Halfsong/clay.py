"""clay.py  -  works out the clay body and photographs it.  python3 clay.py build .008   then   python3 clay.py photo hero,side .6 16"""
import sys, os, pickle, time; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; os.makedirs("/tmp/hs", exist_ok=True)
import numpy as np, sculpt as S
if sys.argv[1] == "build":
    t = time.time(); v, f = S.whole(float(sys.argv[2])); print("body", len(v), "secs", round(time.time() - t)); h = S.hard_parts(); print("hard", {k: len(x) for k, x in h.items()}, "secs", round(time.time() - t), "size m", (np.ptp(v, axis=0) * S.SCALE).round(1)); pickle.dump((v, f, h), open("/tmp/hs/clay.pkl", "wb"))
else:
    sys.path.append(os.path.join(H, "..", "LanternPangolin")); from look import *
    v, f, h = pickle.load(open("/tmp/hs/clay.pkl", "rb")); empty(); stage(); bpy.context.scene.world.node_tree.nodes['Background'].inputs[1].default_value = .16; [setattr(l, 'energy', e) or setattr(l, 'size', z) for l, e, z in zip(sorted(bpy.data.lights, key=lambda q: -q.energy), (0, 0, 0), (1, 1, 1))]
    for at, e, z in (((1.0, -2.6, 2.6), 120, .5), ((-2.6, 1.8, 1.9), 150, .7), ((2.4, 1.6, .9), 22, 1.6)): l = bpy.data.lights.new('k', 'AREA'); l.energy = e; l.size = z; q = bpy.data.objects.new('k', l); bpy.context.scene.collection.objects.link(q); q.location = at; q.rotation_euler = (V((-.45, 0, .45)) - V(at)).to_track_quat('-Z', 'Y').to_euler()
    body = add("Body", v, f, clay("clay", (.36, .31, .27), .6)); C = {"Horn": clay("horn", (.13, .10, .08), .4), "Tooth": clay("tooth", (.55, .50, .40), .35), "Bone": clay("bone", (.50, .45, .36), .55), "Eye": clay("eye", (.01, .009, .008), .06)}
    for k, L in h.items():
        for a, b in L: add(k, a, b, C[k])
    m = 1.75 / S.SCALE; g = lambda X: S.melt(S.melt(S.limb(np.c_[X[:, 0], np.abs(X[:, 1]), X[:, 2]], [S.A([0, 0, .53]) * m, S.A([0, 0, .80]) * m], [.075 * m, .070 * m]), S.limb(np.c_[X[:, 0], np.abs(X[:, 1]), X[:, 2]], [S.A([0, .05, .52]) * m, S.A([0, .058, .28]) * m, S.A([0, .06, .02]) * m], [.055 * m, .038 * m, .028 * m], .02 * m), .02 * m), S.melt(S.limb(np.c_[X[:, 0], np.abs(X[:, 1]), X[:, 2]], [S.A([0, .11, .80]) * m, S.A([0, .145, .64]) * m, S.A([0, .15, .47]) * m], [.036 * m, .028 * m, .02 * m], .02 * m), S.limb(X, [S.A([0, 0, .82]) * m, S.A([0, 0, .935]) * m], [.032 * m, .060 * m]), .01 * m), .02 * m)
    pv, pf = S.march(g, S.A([-.05, -.07, -.01]), S.A([.05, .07, .30]), .003, .6, 8); P = add("Person", pv, pf, clay("grey", (.22, .27, .34), .8)); P.location = (.42, -.36, 0)
    size, spp = float(sys.argv[3]), int(sys.argv[4]); R = lambda x, y: (int(x * size), int(y * size)); mid = (-.62, 0, .50)
    views = dict(hero=((2.55, -2.75, .42), (-.44, 0, .58), 52, R(1600, 1000), None), side=((-.80, -8, .60), (-.80, 0, .56), 80, R(1600, 760), 3.0), other=((-.80, 8, .60), (-.80, 0, .56), 80, R(1600, 760), 3.0), front=((8, 0, .6), (0, 0, .60), 80, R(900, 1000), 1.35), top=((-.80, -.001, 9), (-.80, 0, 0), 80, R(1600, 760), 3.0), head=((1.55, -1.25, .60), (.36, -.10, .56), 80, R(1100, 850), None), bell=((1.9, .35, .86), (.02, .16, .92), 75, R(1100, 850), None), hand=((.9, -1.9, .26), (-.17, -.26, .16), 78, R(1100, 850), None))
    for k in sys.argv[2].split(","): c, a, l, r, o = views[k]; shot("/tmp/hs/%s.png" % k, c, a, l, r, spp, o); print("photo", k, flush=True)
    import bmesh; b = bmesh.new(); b.from_mesh(body.data); print("photo: body points", len(b.verts), "triangles", len(b.faces), "open edges", sum(not e.is_manifold for e in b.edges)); b.free()
