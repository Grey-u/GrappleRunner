"""
save_painted.py  -  saves the exact scene that was photographed, WITH its paint, lights and an animation loop
================================================================================
Each creature's own picture script builds its scene; instead of taking the photo it calls go() here.
KIND says which loop to add. Open in Blender 5.3 or newer, hold Z, choose Rendered (or Material Preview), press Space.
"""
import bpy, os, sys, pickle, numpy as np
K, P = os.environ.get("KIND", ""), os.environ["SV"]
co = lambda o: (lambda a: (o.data.vertices.foreach_get("co", a), a.reshape(-1, 3))[1])(np.empty(len(o.data.vertices) * 3, np.float32))
def key(o, name, V):
    if not o.data.shape_keys: o.shape_key_add(name="Basis")
    k = o.shape_key_add(name=name); k.data.foreach_set("co", np.asarray(V, np.float32).ravel()); return k
def wave(k, end, period, phase=0., step=4, lo=0., hi=1.):
    for t in range(1, end + 2, step): k.value = lo + (hi - lo) * (.5 - .5 * np.cos(2 * np.pi * ((t - 1) / period + phase))); k.keyframe_insert("value", frame=t)
def vis(obs, spans):
    for o in obs:
        fr = [(1, True)] + [x for a, b in spans for x in ((a, False), (b, True))]
        for t, h in fr: o.hide_render = o.hide_viewport = h; o.keyframe_insert("hide_render", frame=t); o.keyframe_insert("hide_viewport", frame=t)
def halfsong():
    for o in list(bpy.data.objects):                              # wings beat: the further out, the more they move, and the tips drag behind
        if o.type != "MESH" or o.name.split(".")[0] in ("Person", "Plane"): continue
        V = co(o); f = np.maximum(np.abs(V[:, 1]) - .31, 0)
        if f.max() < .02: continue
        a, b = V.copy(), V.copy(); a[:, 2] -= .62 * f; a[:, 1] -= np.sign(V[:, 1]) * .10 * f; b[:, 2] -= .75 * f ** 2; b[:, 0] -= .20 * f; wave(key(o, "Beat", a), 72, 72); wave(key(o, "Tips", b), 72, 72, -.14)
    return 72
def ladderlight():
    n = 0
    for o in list(bpy.data.objects):
        f = "/tmp/plants/Ladderlight2/asleep_2.6/%s.npz" % o.name
        if o.type != "MESH" or not os.path.exists(f): continue
        v = np.load(f)["v"]
        if len(v) != len(o.data.vertices): print("skip", o.name, len(v), len(o.data.vertices)); continue
        k = key(o, "Asleep", v); n += 1
        for t, x in ((1, 1), (20, 1), (80, 0), (150, 0), (200, 1)): k.value = x; k.keyframe_insert("value", frame=t)
    for l in bpy.data.lights:
        if l.type == "POINT":
            e = l.energy
            for t, x in ((1, 0), (30, 0), (80, 1), (100, .55), (120, 1), (150, 1), (200, 0)): l.energy = e * x; l.keyframe_insert("energy", frame=t)
    print("moving parts", n); return 200
def ashbride():
    Z = np.load("/tmp/plants/Ashbride2/breathe.npz", allow_pickle=True); n = 0
    for o in list(bpy.data.objects):
        k = o.name.split(".")[0]
        if o.type != "MESH" or k + "|V" not in Z.files: continue
        V = co(o); W = Z[k + "|V"]; W = W if len(W) == len(V) else V; f = np.maximum(np.abs(V[:, 0]) - .12, 0) * (V[:, 2] > 1.2)
        if k.startswith("wing"): B = W.copy(); B[:, 1] += .42 * f * (1 + f); B[:, 2] -= .10 * f; wave(key(o, "Wing beat", B), 96, 96)
        elif not np.allclose(W, V): wave(key(o, "Breathe", W), 96, 96)
        n += 1
    print("moving parts", n); return 96
def gongpod():
    base = [o for o in bpy.data.objects if o.type == "MESH" and (o.name.startswith("pair") or o.name in ("body", "mane"))]
    for i, o in enumerate(base):                                   # idle: each pair of pods swings from its own stalk
        if o.name.startswith("pair"):
            V = co(o); h = V[V[:, 2] > np.quantile(V[:, 2], .985)].mean(0); a = np.radians(5.5); R = V - h
            for nm, s in (("Swing left", 1), ("Swing right", -1)): W = V.copy(); W[:, 0] = h[0] + R[:, 0] * np.cos(a) + s * R[:, 2] * np.sin(a); W[:, 2] = h[2] - s * R[:, 0] * np.sin(a) + R[:, 2] * np.cos(a); wave(key(o, nm, W), 96, 48, i * .13 + (.5 if s < 0 else 0))
    end = 96; vis(base, [(1, 97)])
    for p, n in (("hit1", 5), ("hit2", 5), ("hit3", 14)):         # then one is struck
        f = "/tmp/sv/parts/%s.blend" % p
        with bpy.data.libraries.load(f) as (a, b): b.objects = [x for x in a.objects if x.startswith("pair") or x in ("body", "mane")]
        for o in b.objects: bpy.context.scene.collection.objects.link(o); o.animation_data_clear()
        vis(b.objects, [(end + 1, end + n + 1)]); end += n
    return end
def pangolin():
    m = sys.modules["__main__"]; m.OUT = "/tmp/sv/states/"; kill = [o for o in bpy.data.objects if o.name.startswith("Animal")]; kill += [c for g in kill for c in g.children_recursive]
    for o in kill: bpy.data.objects.remove(o)
    fr = 1
    for o, hold in [(0, 24)] + [(x / 10, 3) for x in range(1, 10)] + [(1.0, 72), (-1, 36)]:
        z = 1.15 * max(o, 0) ** 1.3; g = m.animal(o, .34 if o == 0 else .8 if o < 0 else .5 + .7 * o, (0, 0, z)); L = list(g.children_recursive); vis(L, [(fr, fr + hold)])
        if o == 1.0:
            for t in range(0, 73, 9): g.location.z = z + .06 * np.sin(t / 72 * 2 * np.pi); g.keyframe_insert("location", index=2, frame=fr + t)
            for w in L:
                if w.name.startswith("Wing"): V = co(w); W = V.copy(); W[:, 2] -= .55 * np.maximum(np.abs(V[:, 1]) - .07, 0); wave(key(w, "Beat", W), fr + 72, 4, 0, 2)
        if o < 0:
            for t, h in ((0, 1.2), (9, 0), (14, .16), (19, 0), (35, 0)): g.location.z = h; g.keyframe_insert("location", index=2, frame=fr + t)
        fr += hold
    return fr - 1
def go(*a, **k):
    S = bpy.context.scene; S.render.fps = 24; end = globals()[K]() if K else 1; S.frame_start, S.frame_end = 1, end; S.frame_set(1)
    for s in bpy.data.screens:
        for ar in s.areas:
            if ar.type == "VIEW_3D": ar.spaces[0].shading.type = "MATERIAL"; ar.spaces[0].region_3d.view_perspective = "CAMERA"
    try: bpy.ops.file.pack_all()
    except Exception as e: print("pack", e)
    S.cycles.samples = 64; S.cycles.preview_samples = 24; bpy.ops.wm.save_as_mainfile(filepath=P, compress=True); print("SAVED", P, os.path.getsize(P) // 1000000, "MB frames", end, flush=True); os._exit(0)
