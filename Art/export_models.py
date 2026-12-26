"""
export_models.py  -  packs each creature into one .blend file you can open, press Space, and watch
================================================================================
python3 export_models.py pangolin|gongpod|ladderlight|ashbride   ->  /mnt/user-data/outputs/<Name>.blend
Real size (1 unit = 1 metre). The Lantern pangolin and Ashbride change shape by showing a new sculpt on each
step (like stop motion). The Ladderlight and wing beats use shape keys. These are heavy display models, not game models.
Saved from Blender 5.3: open them in Blender 5.3 or newer (3.6 cannot read them).
"""
import bpy, sys, os, pickle, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); OUT = "/mnt/user-data/outputs/"
def new(): bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 24; S.view_settings.view_transform = "Filmic"; w = bpy.data.worlds.new("Dusk"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .14, .20, 1); l = bpy.data.lights.new("Sun", "SUN"); l.energy = 2.5; l.angle = .1; o = bpy.data.objects.new("Sun", l); o.rotation_euler = (.9, .1, .7); S.collection.objects.link(o); return S
def material(name, base=None, glow=None, strength=2., rough=.6, alpha=1.):
    """Uses colours stored on the model's points: 'Col' for paint, 'Glow' for light."""
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = T.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value = rough; p.inputs["Alpha"].default_value = alpha
    if base is not None: p.inputs["Base Color"].default_value = (*base, 1)
    else: a = T.nodes.new("ShaderNodeVertexColor"); a.layer_name = "Col"; T.links.new(a.outputs[0], p.inputs["Base Color"])
    if glow is not None: a = T.nodes.new("ShaderNodeAttribute"); a.attribute_name = "Glow"; k = T.nodes.new("ShaderNodeMath"); k.operation = "MULTIPLY"; k.inputs[1].default_value = strength; T.links.new(a.outputs["Fac"], k.inputs[0]); T.links.new(k.outputs[0], p.inputs["Emission Strength"]); p.inputs["Emission Color" if "Emission Color" in p.inputs else "Emission"].default_value = (*glow, 1)
    return m
def add(name, V, F, mat, col=None, glow=None, scale=1., flip=False, coll=None):
    V = np.asarray(V, np.float32) * scale; F = np.asarray(F); V = V * (-1, 1, 1) if flip else V; F = F[:, ::-1] if flip else F; n = F.shape[1]; m = bpy.data.meshes.new(name); m.vertices.add(len(V)); m.vertices.foreach_set("co", V.ravel().astype(np.float32)); m.loops.add(F.size); m.loops.foreach_set("vertex_index", F.ravel().astype(np.int32)); m.polygons.add(len(F)); m.polygons.foreach_set("loop_start", np.arange(0, F.size, n, dtype=np.int32)); bpy.app.version < (4, 0, 0) and m.polygons.foreach_set("loop_total", np.full(len(F), n, np.int32)); m.update(calc_edges=True); m.validate(); m.polygons.foreach_set("use_smooth", np.ones(len(m.polygons), bool))
    if col is not None: a = m.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[np.clip(col, 0, 1), np.ones(len(V))].astype(np.float32).ravel())
    if glow is not None: a = m.attributes.new("Glow", "FLOAT", "POINT"); a.data.foreach_set("value", np.asarray(glow, np.float32).ravel())
    m.materials.append(mat); o = bpy.data.objects.new(name, m); (coll or bpy.context.scene.collection).objects.link(o); return o
def show(objs, a, b):
    """This sculpt is only visible from frame a up to frame b."""
    for o in objs:
        for fr, hid in ((1, a > 1), (a, False), (b, True)):
            o.hide_viewport = o.hide_render = hid; o.keyframe_insert("hide_viewport", frame=fr); o.keyframe_insert("hide_render", frame=fr)
def save(name, end, cam, at):
    from mathutils import Vector as V; S = bpy.context.scene; S.frame_start, S.frame_end = 1, end; c = bpy.data.cameras.new("Camera"); c.lens = 45; o = bpy.data.objects.new("Camera", c); o.location = cam; o.rotation_euler = (V(at) - V(cam)).to_track_quat("-Z", "Y").to_euler(); S.collection.objects.link(o); S.camera = o; S.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=OUT + name + ".blend", compress=True); print("saved", name, round(os.path.getsize(OUT + name + ".blend") / 1e6, 1), "MB", flush=True)

def pangolin():
    sys.path[:0] = [H + "/Creatures/LanternPangolin2", H + "/Creatures/LanternPangolin"]; import creature as C; kp = C.K.plates; C.K.plates = lambda D, nx, ny: kp(D, 8, 7)      # fewer points on each scale
    S = new(); G = (.38, 1., .12); M = dict(skin=material("Lantern skin", (.10, .16, .05), G, 2.2, .45), horn=material("Scales", (.105, .066, .042), rough=.42), wing=material("Wings", (.30, .34, .24), rough=.3, alpha=.45), dark=material("Horn", (.03, .022, .018), rough=.35), eye=material("Eyes", (.004, .02, .008), rough=.05)); fr = 1
    seq = [(o, 3) for o in np.linspace(0, 1, 11)]; seq = [(0, 24)] + seq[1:-1] + [(1.0, 60), (-1, 40)]
    for o, hold in seq:
        d = C.ball(.0075) if o < 0 else C.build(float(o), .0075); L = [add("Skin", d["V"], d["F"], M["skin"], glow=d["at"][:, 0] * max(o, .12) if o >= 0 else d["at"][:, 0] * .1, scale=3, flip=True), add("Scales", d["scales"][0], d["scales"][1], M["horn"], scale=3, flip=True)]
        L += [add("Wing", w[0], w[1], M["wing"], scale=3, flip=True) for w in d["wings"]]
        for k in ("antennae", "tassel"):
            if d[k] is not None: L += [add(k, q[0], q[1], M["dark" if k == "antennae" else "skin"], glow=np.ones(len(q[0])) if k == "tassel" else None, scale=3, flip=True) for q in (d[k] if isinstance(d[k], list) else [d[k]])]
        for k, q in d["hard"].items(): L += [add(k, v, f, M["eye" if k == "Eyes" else "dark"], scale=3, flip=True) for v, f in q]
        lift = 3.2 * max(o, 0) ** 1.3
        for ob in L: ob.location.z = lift
        if o == 1.0:                                              # hovers gently, wings flicker
            for ob in L:
                for t in range(0, 61, 10): ob.location.z = lift + .18 * np.sin(t / 60 * 2 * np.pi); ob.keyframe_insert("location", index=2, frame=fr + t)
            for ob in L:
                if ob.name.startswith("Wing"):
                    co = np.array([v.co for v in ob.data.vertices]); r = np.abs(co[:, 1]); ob.shape_key_add(name="Basis"); q = ob.shape_key_add(name="Beat"); co[:, 2] -= .55 * np.maximum(r - .2, 0); q.data.foreach_set("co", co.astype(np.float32).ravel())
                    for t in range(0, 60, 2): q.value = (t // 2) % 2; q.keyframe_insert("value", frame=fr + t)
        if o < 0:
            for ob in L:
                for t, z in ((0, 3.4), (10, 0), (15, .5), (20, 0), (39, 0)): ob.location.z = z; ob.keyframe_insert("location", index=2, frame=fr + t)
        show(L, fr, fr + hold); fr += hold; print("pose", round(float(o), 2), flush=True)
    save("Lantern_pangolin", fr - 1, (9, -10, 3.2), (-1.2, 0, 2.2))

def gongpod():
    import glob; S = new(); B = "/tmp/plants/GongpodTree2/build/"; M = dict(body=material("Hide and bark", (.17, .145, .12), rough=.85), pod=material("Gong pods", (.16, .10, .07), rough=.7), leaf=material("Leaves", (.05, .10, .03), rough=.6)); fr = 1
    for p, h in (("asleep", 48), ("awake", 48), ("hit1", 8), ("hit2", 8), ("hit3", 24)):
        L = []
        for f in sorted(glob.glob(B + p + "_*.npz")): b = np.load(f); L.append(add(os.path.basename(f)[:-4], b["V"], b["F"], M["body" if "body" in f else "leaf" if "mane" in f else "pod"]))
        if L: show(L, fr, fr + h); fr += h; print(p, len(L))
    save("Gongpod_tree", fr - 1, (22, -34, 9), (0, 0, 9))

def ladderlight():
    import glob; S = new(); B = "/tmp/plants/Ladderlight2/"; c0 = "asleep_2.6"; mat = material("Ladderlight", None, (.10, 1., .55), 1.0, .6); n = 0
    for f in sorted(glob.glob(B + c0 + "/*.npz")):
        a = np.load(f); g = B + "awake_2.6/" + os.path.basename(f)
        if not os.path.exists(g) or "v" not in a.files: continue
        b = np.load(g); same = a["v"].shape == b["v"].shape
        if not same: continue
        gl = np.clip((a["c"][:, 1] - a["c"][:, 0]) * 2.0, 0, 1) if "c" in a.files else None; o = add(os.path.basename(f)[:-4], a["v"], a["f"], mat, a["c"] if "c" in a.files else np.full((len(a["v"]), 3), .15), gl); o.shape_key_add(name="Asleep"); q = o.shape_key_add(name="Awake"); q.data.foreach_set("co", b["v"].astype(np.float32).ravel()); n += 1
        for t, v in ((1, 0), (24, 0), (84, 1), (140, 1), (200, 0)): q.value = v; q.keyframe_insert("value", frame=t)
    print("parts", n); save("Ladderlight", 200, (16, -22, 6), (0, 0, 6.5))

def ashbride():
    S = new(); fr = 1; M = {}
    for p, h in (("asleep", 36), ("half", 10), ("awake", 48), ("breathe", 40)):
        d = np.load("/tmp/plants/Ashbride2/%s.npz" % p, allow_pickle=True); L = []
        for k in sorted({x.split("|")[0] for x in d.files if "|V" in x}):
            m = str(d[k + "|mat"]) if k + "|mat" in d.files else k; M.setdefault(m, material(m, None, (1., .06, .10), 3.0, .7)); L.append(add(k, d[k + "|V"], d[k + "|Q"], M[m], d[k + "|col"], d[k + "|glow"]))
        show(L, fr, fr + h); fr += h; print(p, len(L), flush=True)
    save("Ashbride", fr - 1, (5.5, -7, 1.6), (0, 0, 1.8))
if __name__ == "__main__":
    for k in sys.argv[1:]: globals()[k]()
