"""
photos.py  -  first pass of colour and glow, and the picture set
================================================================================
Run creature.py first (it saves the shapes), then for example:
  python3 photos.py awake,asleep .5 12       (.5 = picture size, 12 = quality)
COLOURS: umber and bronze horn, plum skin, firefly green light. Saturated orange and warm gold are never used,
because in this game they mean "gas" and "hook here".
"""
import bpy, sys, os, math, pickle
import numpy as np
from mathutils import Vector as Vec
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import creature as C
OUT = "/tmp/lp2/"; GLOW = (.36, 1.0, .10)

class Nodes:
    """Small helper so surface recipes read like sums."""
    def __init__(self, name, rough=.5):
        self.m = bpy.data.materials.new(name); self.m.use_nodes = True; self.N, self.L = self.m.node_tree.nodes, self.m.node_tree.links; self.p = self.N["Principled BSDF"]; self.out = self.N["Material Output"]; self.p.inputs["Roughness"].default_value = rough
    def put(self, v, sock):
        if hasattr(v, "links"): self.L.new(v, sock)
        else: sock.default_value = v
    def attr(self, k): n = self.N.new("ShaderNodeAttribute"); n.attribute_name = k; return n.outputs["Fac"]
    def m2(self, op, a, b=0., c=0.):
        q = self.N.new("ShaderNodeMath"); q.operation = op
        for i, v in enumerate((a, b, c)): self.put(v, q.inputs[i])
        return q.outputs[0]
    def ramp(self, v, a, b, c=0., d=1.): q = self.N.new("ShaderNodeMapRange"); q.interpolation_type = "SMOOTHSTEP"; self.put(v, q.inputs[0]); q.inputs[1].default_value, q.inputs[2].default_value, q.inputs[3].default_value, q.inputs[4].default_value = a, b, c, d; return q.outputs[0]
    def noise(self, sc, det=5, r=.6, vec=None): q = self.N.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = sc; q.inputs["Detail"].default_value = det; q.inputs["Roughness"].default_value = r; self.L.new(vec or self.obj(), q.inputs["Vector"]); return q.outputs["Fac"]
    def cells(self, sc, feat="DISTANCE_TO_EDGE", vec=None): q = self.N.new("ShaderNodeTexVoronoi"); q.feature = feat; q.inputs["Scale"].default_value = sc; self.L.new(vec or self.obj(), q.inputs["Vector"]); return q.outputs["Distance"]
    def obj(self):
        if not hasattr(self, "_o"): self._o = self.N.new("ShaderNodeTexCoord").outputs["Object"]
        return self._o
    def vec(self, x, y, z): q = self.N.new("ShaderNodeCombineXYZ"); [self.put(v, q.inputs[i]) for i, v in enumerate((x, y, z))]; return q.outputs[0]
    def col(self, f, a, b): q = self.N.new("ShaderNodeMix"); q.data_type = "RGBA"; self.put(f, q.inputs[0]); [self.put(v if hasattr(v, "links") else (*v, 1), q.inputs[i]) for i, v in ((6, a), (7, b))]; return q.outputs[2]
    def bump(self, h, d=1.): q = self.N.new("ShaderNodeBump"); q.inputs["Distance"].default_value = d; self.L.new(h, q.inputs["Height"]); self.L.new(q.outputs[0], self.p.inputs["Normal"]); return q.outputs[0]

def horn(k):
    """Armour: dark bronze-umber horn, grooved, dusty at the root, thin and see-through at the free edge."""
    n = Nodes("Horn", .42); a, b, r, o, s = [n.attr(q) for q in "ABROS"]; v = n.vec(a, b, n.m2("MULTIPLY", r, 97.)); n1, n2 = n.noise(2.2, 5, .6, v), n.noise(1.6, 6, .6, v); fan = n.m2("SINE", n.m2("ADD", n.m2("MULTIPLY", a, 150.), n.m2("MULTIPLY", n1, 26.))); ring = n.m2("SINE", n.m2("ADD", n.m2("MULTIPLY", n.m2("ADD", b, n.m2("MULTIPLY", n.m2("MULTIPLY", a, a), -.18)), 95.), n.m2("MULTIPLY", n1, 12.))); wear = n.ramp(n2, .42, .72); n.bump(n.m2("MULTIPLY", n.m2("ADD", n.m2("MULTIPLY", n.m2("ADD", n.m2("MULTIPLY", fan, .0030), n.m2("MULTIPLY", ring, .0026)), wear), n.m2("MULTIPLY", n2, .10)), s))
    edge = n.ramp(b, .74, 1.0); tone = n.m2("FRACT", n.m2("MULTIPLY", r, 61.7)); c = n.col(tone, (.105, .066, .044), (.215, .130, .074)); c = n.col(n.ramp(n2, .35, .70), c, (.060, .050, .040)); c = n.col(n.m2("MULTIPLY", n.ramp(ring, -.2, .9), .22), c, (.17, .12, .085)); c = n.col(n.m2("MULTIPLY", edge, .75), c, (.36, .31, .17)); c = n.col(n.m2("MULTIPLY", n.ramp(b, .42, .10), .6), c, (.055, .060, .040)); n.put(c, n.p.inputs["Base Color"]); n.put(n.ramp(n2, .3, .8, .30, .62), n.p.inputs["Roughness"]); n.p.inputs["Coat Weight"].default_value = .18; n.p.inputs["Coat Roughness"].default_value = .25
    t = n.N.new("ShaderNodeBsdfTranslucent"); n.put((.50, .62, .16, 1), t.inputs[0]); x = n.N.new("ShaderNodeMixShader"); n.put(n.m2("ADD", n.m2("MULTIPLY", edge, .50), n.m2("MULTIPLY", n.ramp(b, .30, .85), .16)), x.inputs[0]); n.L.new(n.p.outputs[0], x.inputs[1]); n.L.new(t.outputs[0], x.inputs[2]); n.L.new(x.outputs[0], n.out.inputs[0]); return n.m

def flesh(o, power):
    """Plum-brown leather that thins into lit lantern skin: bright pleats, dark folds, a net of vessels."""
    n = Nodes("Skin", .55); g, st, an, ed, hd, bt = [n.attr(k) for k in ("Glow", "St", "Ang", "Ed", "Hd", "Beat")]; n1, n2, n3 = n.noise(24), n.noise(90), n.noise(300, 7, .7); peb = n.cells(330, "SMOOTH_F1"); pores = n.cells(170)
    crease = lambda v: n.m2("POWER", n.m2("ABSOLUTE", n.m2("SINE", v)), .45); eye = n.m2("MULTIPLY", crease(n.m2("ADD", n.m2("MULTIPLY", ed, 620.), n.m2("MULTIPLY", n2, 9.))), n.m2("MULTIPLY", n.ramp(ed, .050, .018), .0008)); h = n.m2("ADD", eye, n.m2("MULTIPLY", n.m2("SUBTRACT", 1., peb), .00034)); h = n.m2("ADD", h, n.m2("MULTIPLY", pores, .0005)); h = n.m2("ADD", h, n.m2("MULTIPLY", n3, .0004)); h = n.m2("ADD", h, n.m2("MULTIPLY", n2, .0010)); n.bump(h)
    c = n.col(n.ramp(n1, .35, .68), (.105, .058, .050), (.185, .108, .088)); c = n.col(n.m2("MULTIPLY", n.ramp(n2, .52, .75), .5), c, (.055, .035, .035)); c = n.col(n.m2("MULTIPLY", n.ramp(ed, .034, .018), .7), c, (.030, .022, .024))
    # the lantern
    vv = n.vec(n.m2("MULTIPLY", st, 9.), n.m2("MULTIPLY", an, 2.2), n.m2("MULTIPLY", n1, .55)); ves = n.m2("MULTIPLY", n.ramp(n.cells(1.7, "DISTANCE_TO_EDGE", vv), .008, .055, .10, 1.), n.ramp(n.cells(5.5, "DISTANCE_TO_EDGE", vv), .0, .09, .45, 1.)); pl = n.m2("ABSOLUTE", n.m2("COSINE", n.m2("MULTIPLY", an, 9.))); fold = n.ramp(pl, .02, .50, .16, 1.); hoop = n.ramp(n.m2("ABSOLUTE", n.m2("SINE", n.m2("MULTIPLY", n.m2("SUBTRACT", st, .25), math.pi / .062))), .02, .40, .40, 1.); tail = n.ramp(st, .68, .74); joint = n.ramp(n.m2("ABSOLUTE", n.m2("SINE", n.m2("MULTIPLY", bt, math.pi))), .12, .55, .05, 1.)
    q = n.N.new("ShaderNodeMix"); q.data_type = "FLOAT"; n.put(tail, q.inputs[0]); n.put(n.m2("MULTIPLY", fold, hoop), q.inputs[2]); n.put(joint, q.inputs[3]); pat = n.m2("MULTIPLY", n.m2("MULTIPLY", q.outputs[0], ves), n.ramp(n1, .30, .70, .60, 1.15)); lw = n.N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .35; deep = n.ramp(lw.outputs["Facing"], .15, .95, 1.25, .35); e = n.m2("MULTIPLY", n.m2("MULTIPLY", pat, deep), n.m2("MULTIPLY", g, power)); hot = n.col(n.m2("MULTIPLY", pat, deep), (.02, .42, .13), (.36, 1.0, .11)); c = n.col(n.m2("MULTIPLY", g, .8), c, (.10, .13, .055)); n.put(c, n.p.inputs["Base Color"]); n.put(hot, n.p.inputs["Emission Color"]); n.put(e, n.p.inputs["Emission Strength"]); n.p.inputs["Subsurface Weight"].default_value = .12; n.p.inputs["Subsurface Radius"].default_value = (.02, .008, .005); return n.m

def gauze():
    """Wing skin: clear, crinkled, faintly oily with colour; dark horn veins."""
    n = Nodes("Wing", .22); s, t, v, f = [n.attr(k) for k in ("Ws", "Wt", "Wv", "Wf")]; n1, n2 = n.noise(14), n.noise(60); vein = n.ramp(v, .25, .75); n.put(n.col(vein, n.col(n1, (.17, .15, .11), (.24, .20, .15)), (.040, .026, .020)), n.p.inputs["Base Color"]); n.bump(n.m2("ADD", n.m2("MULTIPLY", n1, .010), n.m2("MULTIPLY", n2, .0016))); n.p.inputs["Thin Film Thickness"].default_value = 420; n.p.inputs["Thin Film IOR"].default_value = 1.5
    tr = n.N.new("ShaderNodeBsdfTransparent"); n.put((.93, .97, .90, 1), tr.inputs[0]); tl = n.N.new("ShaderNodeBsdfTranslucent"); n.put((.50, .62, .34, 1), tl.inputs[0]); a = n.N.new("ShaderNodeMixShader"); a.inputs[0].default_value = .30; n.L.new(n.p.outputs[0], a.inputs[1]); n.L.new(tl.outputs[0], a.inputs[2]); b = n.N.new("ShaderNodeMixShader"); cl = n.m2("MULTIPLY", n.m2("SUBTRACT", 1., vein), n.m2("MULTIPLY", n.ramp(n1, .3, .7, .70, .90), n.ramp(t, .84, 1.0, 1., .55))); n.put(cl, b.inputs[0]); n.L.new(a.outputs[0], b.inputs[1]); n.L.new(tr.outputs[0], b.inputs[2]); n.L.new(b.outputs[0], n.out.inputs[0]); return n.m

def simple(name, a, b, rough, sc=40, emit=0., coat=0.):
    n = Nodes(name, rough); q = n.noise(sc); n.put(n.col(n.ramp(q, .35, .7), a, b), n.p.inputs["Base Color"]); n.bump(n.m2("MULTIPLY", q, .0012)); n.p.inputs["Coat Weight"].default_value = coat
    if emit: n.p.inputs["Emission Color"].default_value = (*GLOW, 1); n.p.inputs["Emission Strength"].default_value = emit
    return n.m

def eye_mat():
    n = Nodes("Eye", .10); f = n.cells(330, "F1"); n.put((.006, .008, .007, 1), n.p.inputs["Base Color"]); n.bump(n.m2("MULTIPLY", f, -.0010)); lw = n.N.new("ShaderNodeLayerWeight"); lw.inputs[0].default_value = .5; n.p.inputs["Emission Color"].default_value = (.10, .8, .22, 1); n.put(n.ramp(lw.outputs["Facing"], .55, .0, .0, .025), n.p.inputs["Emission Strength"]); n.p.inputs["Coat Weight"].default_value = 1; n.p.inputs["Coat Roughness"].default_value = .03; return n.m

def mesh(name, v, f, mat, at=None, keys=(), group=None):
    """Make an object. The x axis is flipped so the animal faces +x, as Unreal expects."""
    f = np.asarray(f); t = np.r_[f[:, [0, 1, 2]], f[:, [0, 2, 3]]] if f.shape[1] == 4 else f; t = t[(t[:, 0] != t[:, 1]) & (t[:, 1] != t[:, 2]) & (t[:, 0] != t[:, 2])][:, ::-1]; m = bpy.data.meshes.new(name); m.vertices.add(len(v)); m.vertices.foreach_set("co", (np.asarray(v) * (-1, 1, 1)).astype(np.float32).ravel()); m.loops.add(len(t) * 3); m.loops.foreach_set("vertex_index", t.ravel().astype(np.int32)); m.polygons.add(len(t)); m.polygons.foreach_set("loop_start", np.arange(len(t), dtype=np.int32) * 3); m.update(calc_edges=True); m.polygons.foreach_set("use_smooth", np.ones(len(t), bool))
    for i, k in enumerate(keys): m.attributes.new(k, "FLOAT", "POINT").data.foreach_set("value", at[:, i].astype(np.float32))
    o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o); m.materials.append(mat); o.parent = group; return o

def animal(o, power, at=(0, 0, 0), turn=0., tilt=0.):
    d = pickle.load(open(OUT + "state_%03d.pkl" % round(o * 100), "rb")); g = bpy.data.objects.new("Animal", None); bpy.context.scene.collection.objects.link(g); mesh("Body", d["V"], d["F"], flesh(o, power), d["at"], ("Glow", "St", "Ang", "Ed", "Hd", "Beat"), g); V, F, A, n = d["scales"]; mesh("Scales", V, F, horn(o), A, tuple("ABROS"), g); d["antennae"] and mesh("Antennae", *d["antennae"], simple("Antenna", (.030, .020, .018), (.095, .060, .040), .60, 90), group=g); d["tassel"] and mesh("Tassel", *d["tassel"], simple("Tassel", (.05, .06, .03), (.09, .11, .04), .45, 60, emit=.10 + .30 * o), group=g)
    w = gauze() if d["wings"] else None
    for v, f, a in d["wings"]: mesh("Wing", v, f, w, a, ("Ws", "Wt", "Wv", "Wf"), g)
    c, e = simple("Claw", (.055, .034, .022), (.23, .17, .10), .32, 55, coat=.35), eye_mat()
    for v, f in d["hard"]["Claws"]: mesh("Claw", v, f, c, group=g)
    for v, f in d["hard"]["Eyes"]: mesh("Eye", v, f, e, group=g)
    if 0: l = bpy.data.lights.new("Heart", "POINT"); l.energy = 2.6 * power; l.color = (.45, 1, .16); l.shadow_soft_size = .16; q = bpy.data.objects.new("Heart", l); bpy.context.scene.collection.objects.link(q); q.parent = g; q.location = (-.48, 0, -.02)
    g.location = at; g.rotation_euler = (0, tilt, turn); t = d.get("tip", (0, 0, 0)); g["tip"] = (at[0] - t[0], at[1], at[2] + t[2] - .02); return g

def person(at, face=0., hang=False):
    """A plain grey figure, 1.75 m tall in the real world, for size."""
    from sculpt import limb, melt, lump
    h = 1.75 / C.SCALE; J = lambda *p: np.array(p) * h
    def fn(X):
        x = X.copy(); s = np.sign(x[:, 1]); x[:, 1] = np.abs(x[:, 1]); d = limb(x, [J(0, 0, .53), J(0, 0, .68), J(0, 0, .80)], [.072 * h, .070 * h, .062 * h], .03 * h); d = melt(d, lump(x, J(0, .045, .765), (0, 1, 0), J(.075, .055, .05)), .03 * h); d = melt(d, limb(x, [J(0, 0, .82), J(0, 0, .87)], [.032 * h, .030 * h]), .02 * h); d = melt(d, lump(x, J(.008, 0, .932), (0, 0, 1), J(.068, .046, .056), (1, 0, 0)), .012 * h)
        leg = [J(0, .050, .52), J(.012, .056, .285), J(-.012, .060, .045)] if not hang else [J(0, .050, .52), J(.045, .060, .30), J(-.05, .062, .085)]; d = melt(d, limb(x, leg, [.055 * h, .036 * h, .024 * h], .02 * h), .03 * h); d = melt(d, lump(x, leg[-1] + J(.030, 0, -.028), (1, 0, 0 if not hang else -.6), J(.060, .024, .018)), .015 * h); arm = [J(0, .112, .800), J(-.015, .150, .640), J(.030, .160, .500)] if not hang else [J(0, .105, .810), J(.030, .110, .960), J(.012, .030, 1.075)]; return melt(d, melt(limb(x, arm, [.036 * h, .027 * h, .019 * h], .015 * h), lump(x, arm[-1], arm[-1] - arm[-2], J(.036, .018, .014)), .01 * h), .022 * h)
    v, f = C.march(fn, np.array([-.16, -.26, -.03]) * h / .583 * 1.0, np.array([.16, .26, 1.13 * h + .02]), .0040, .6, 10); o = mesh("Person", v * (-1, 1, 1), f[:, ::-1], simple("Grey", (.16, .16, .17), (.20, .20, .21), .8)); o.location = at; o.rotation_euler = (0, 0, face); return o

def rope(a, b, sag=.0): t = np.linspace(0, 1, 60)[:, None]; P = np.asarray(a) * (1 - t) + np.asarray(b) * t; P[:, 2] -= sag * np.sin(np.pi * t[:, 0]); v, f = C.sweep(P, np.full(60, .0052), 8); return mesh("Rope", v * (-1, 1, 1), f[:, ::-1], simple("Rope", (.10, .10, .10), (.2, .2, .2), .6))

def dusk(night=True):
    """Blue hour: a low cold sky, a soft moon behind, dark wet ground."""
    S = bpy.context.scene; w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; N, L = w.node_tree.nodes, w.node_tree.links; g = N.new("ShaderNodeTexGradient"); tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Rotation"].default_value = (0, math.pi / 2, 0); L.new(tc.outputs["Generated"], mp.inputs[0]); L.new(mp.outputs[0], g.inputs[0]); r = N.new("ShaderNodeValToRGB"); L.new(g.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].color = (.070, .105, .125, 1); e[0].position = .0; e[1].color = (.012, .024, .050, 1); e[1].position = .55; bg = N["Background"]; L.new(r.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 1.0
    n = Nodes("Ground", .75); a, b = n.noise(1.4, 7), n.noise(9, 8, .65); n.put(n.col(n.ramp(a, .35, .65), (.022, .024, .020), (.050, .046, .034)), n.p.inputs["Base Color"]); n.put(n.ramp(a, .40, .60, .35, .9), n.p.inputs["Roughness"]); n.bump(n.m2("ADD", n.m2("MULTIPLY", b, .05), n.m2("MULTIPLY", n.noise(60, 5), .006))); cd = n.N.new("ShaderNodeCameraData"); em = n.N.new("ShaderNodeEmission"); em.inputs[0].default_value = (.072, .108, .128, 1); em.inputs[1].default_value = 1.0; fx = n.N.new("ShaderNodeMixShader"); n.put(n.ramp(cd.outputs["View Distance"], 3.4, 11.0), fx.inputs[0]); n.L.new(n.p.outputs[0], fx.inputs[1]); n.L.new(em.outputs[0], fx.inputs[2]); n.L.new(fx.outputs[0], n.out.inputs[0]); m = bpy.data.meshes.new("g"); m.from_pydata([(-30, -30, 0), (30, -30, 0), (30, 30, 0), (-30, 30, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new("Ground", m); S.collection.objects.link(o); m.materials.append(n.m)
    for at, en, sz, col in (((-2.6, 2.6, 3.0), 120, 1.2, (.62, .78, 1)), ((2.6, -2.2, 2.6), 85, 1.6, (.80, .87, 1)), ((-3, -2.2, 1.2), 34, 1.6, (.55, .70, 1))): l = bpy.data.lights.new("l", "AREA"); l.energy = en; l.size = sz; l.color = col; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (Vec((-.45, 0, .5)) - Vec(at)).to_track_quat("-Z", "Y").to_euler()
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.cycles.max_bounces = 6; S.cycles.transparent_max_bounces = 14; S.cycles.sample_clamp_indirect = 4; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .35

def shoot(name, cam, at, lens, res, spp, bloom=1.):
    import cv2
    S = bpy.context.scene; c = bpy.data.cameras.new("c"); c.lens = lens; o = bpy.data.objects.new("c", c); S.collection.objects.link(o); o.location = cam; o.rotation_euler = (Vec(at) - Vec(cam)).to_track_quat("-Z", "Y").to_euler(); S.camera = o; S.render.resolution_x, S.render.resolution_y = res; S.cycles.samples = spp; S.render.filepath = OUT + name + ".png"; bpy.ops.render.render(write_still=True); a = cv2.imread(OUT + name + ".png").astype(np.float32) / 255; b = np.clip(a - .50, 0, 1); k = res[0] / 1200; g = sum(cv2.GaussianBlur(b, (0, 0), s * k) * w for s, w in ((6, .45), (24, .40), (80, .45))); a = 1 - (1 - a) * (1 - np.clip(g * bloom, 0, 1)); cv2.imwrite(OUT + name + ".png", (np.clip(a, 0, 1) * 255 + .5).astype(np.uint8)); print("photo", name, flush=True)

if __name__ == "__main__":
    HERO = eval(os.environ.get("HERO", "(1.55, -3.35, .42)")); want = sys.argv[1].split(","); k = float(sys.argv[2]) if len(sys.argv) > 2 else 1; spp = int(sys.argv[3]) if len(sys.argv) > 3 else 32; R = lambda w, h: (int(w * k), int(h * k)); new = lambda: (bpy.ops.wm.read_factory_settings(use_empty=True), dusk())
    if "awake" in want: new(); animal(1, 1.2, (0, 0, .80), .0); person((-1.62, -.70, 0), .5); shoot("awake", HERO, (-.62, -.02, 1.08), 37, R(1848, 1240), spp)
    if "asleep" in want: new(); animal(0, .34); person((-1.62, -.70, 0), .5); shoot("asleep", HERO, (-.62, -.02, .60), 52, R(1000, 760), spp)
    if "ball" in want: new(); animal(-1, .8); person((-.30, -1.15, 0), 1.2); shoot("ball", (1.35, -2.0, .75), (-.40, -.05, .33), 55, R(1200, 900), spp)
    if "awake2" in want: new(); animal(1, 1.2, (0, 0, .80), .0); person((-1.62, -.70, 0), .5); shoot("awake2", HERO, (-.62, -.02, .98), 41, R(1000, 760), spp)
    if "act1" in want: new(); animal(0, .34); person((-1.95, -.42, 0), .2); rope((-1.85, -.52, .30), (-1.36, 0, .05), .02); shoot("act1", (1.1, -3.3, .45), (-1.00, -.05, .42), 60, R(900, 900), spp)
    if "act2" in want: new(); g = animal(.55, .95, (.0, 0, .62), 0, .0); person((-1.42, -.16, .06), .35, True); rope((-1.42, -.16, .69), g["tip"]); shoot("act2", (1.1, -3.3, .45), (-.76, -.05, .90), 50, R(900, 900), spp)
    if "act3" in want: new(); g = animal(1, 1.2, (.0, 0, 1.75), 0, 0); person((-1.30, -.10, .42), .35, True); rope((-1.30, -.10, 1.05), g["tip"]); shoot("act3", (1.1, -3.3, .35), (-.76, -.05, 1.68), 44, R(900, 900), spp)
    if "close" in want: new(); animal(1, 1.2, (0, 0, .80)); shoot("close", (.85, -1.15, 1.42), (-.25, -.02, 1.22), 60, R(1200, 900), spp)
    if "tail" in want: new(); animal(1, 1.2, (0, 0, .80)); shoot("tail", (-1.9, -1.5, .70), (-.80, -.02, .62), 58, R(1200, 900), spp)
