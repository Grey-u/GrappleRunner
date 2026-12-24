"""
filmkit.py  -  the shared "look" for our Blender renders and cutscenes
=======================================================================
WHAT THIS IS
  Recipes used by every shot, so they all look like the same world:
    stone()   layered rock with cracks, and moss on whatever faces up
    air()     haze: far things turn paler and bluer, and warmer towards the sun
    sky()     a real computed sun and sky, plus a sea of cloud below
    fast()    render settings that suit a computer with no graphics card
  Follows the design bible: realistic materials, strong light and haze, no cel shading.
HOW TO READ THIS (no coding experience needed): lines starting with # are notes.
"""
import math
import bpy
import numpy as np
from mathutils import Vector
from scipy.ndimage import gaussian_filter, map_coordinates

SUN = Vector((-.62, .70, .30)).normalized()      # which way the sun is. Shots mostly look towards it: rim light
FAR = 420.0                                      # haze: at this many metres most of a thing has faded


class Net:
    """Shorthand for wiring up a material: net.math('MULTIPLY', a, b) and so on."""
    def __init__(s, m): m.use_nodes = True; s.t = m.node_tree; s.m = m; s.p = s.t.nodes.get("Principled BSDF"); s.out = next(n for n in s.t.nodes if n.type == "OUTPUT_MATERIAL")
    def new(s, k, **a):
        n = s.t.nodes.new("ShaderNode" + k)
        for x, v in a.items(): setattr(n, x, v)
        return n
    def put(s, sock, v):
        if hasattr(v, "links") or isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, tuple) and len(v) == 3 and sock.type == "RGBA": sock.default_value = (*v, 1)
        else: sock.default_value = v
    def math(s, op, a, b=0.0, c=0.0, clamp=False):
        n = s.new("Math", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b, c)[:len(n.inputs)]): s.put(n.inputs[i], v)
        return n.outputs[0]
    def noise(s, vec, scale, detail=5, rough=.55, kind=None):
        n = s.new("TexNoise"); s.put(n.inputs["Vector"], vec); n.inputs["Scale"].default_value = scale; n.inputs["Detail"].default_value = detail; n.inputs["Roughness"].default_value = rough; return n.outputs[0]
    def ramp(s, v, a, b, lo=0.0, hi=1.0):
        n = s.new("MapRange", interpolation_type="SMOOTHSTEP"); s.put(n.inputs[0], v)
        for i, k in enumerate((a, b, lo, hi)): n.inputs[i + 1].default_value = k
        return n.outputs[0]
    def mix(s, f, a, b, mode="MIX"):
        n = s.new("Mix", data_type="RGBA", blend_type=mode); s.put(n.inputs[0], f); s.put(n.inputs[6], a); s.put(n.inputs[7], b); return n.outputs[2]
    def attr(s, name, vec=False): n = s.new("Attribute", attribute_name=name); return n.outputs["Vector" if vec else "Fac"]


def air(net, strength=1.0):
    """Fade the finished surface into the colour of the air, by distance from the camera."""
    m = net; cam = m.new("CameraData"); geo = m.new("NewGeometry"); d = m.math("MULTIPLY", cam.outputs["View Distance"], strength / FAR)
    f = m.math("SUBTRACT", 1.0, m.math("EXPONENT", m.math("MULTIPLY", m.math("POWER", d, 1.25), -1.0)))
    z = m.new("SeparateXYZ"); m.put(z.inputs[0], geo.outputs["Position"]); low = m.ramp(z.outputs[2], -10, -70, 0, .75)                    # thicker air lower down
    f = m.math("MULTIPLY", m.math("MAXIMUM", f, m.math("MULTIPLY", low, m.ramp(cam.outputs["View Distance"], 15, 160))), .97)
    dot = m.new("VectorMath", operation="DOT_PRODUCT"); m.put(dot.inputs[0], geo.outputs["Incoming"]); dot.inputs[1].default_value = -SUN                # looking towards the sun?
    col = m.mix(m.ramp(dot.outputs["Value"], .55, 1.0), (.33, .47, .60), (1.0, .60, .33))
    e = m.new("Emission"); m.put(e.inputs[0], col); lp = m.new("LightPath"); f = m.math("MULTIPLY", f, lp.outputs["Is Camera Ray"])
    mx = m.new("MixShader"); m.put(mx.inputs[0], f); src = m.out.inputs[0].links[0].from_socket; m.put(mx.inputs[1], src); m.put(mx.inputs[2], e.outputs[0]); m.put(m.out.inputs[0], mx.outputs[0])


# ---------------------------------------------------------------- noise, worked out once instead of per pixel
_R = None
def bumps(p, size, seed=0, octaves=5, ridged=False):
    """Soft random values around 0 for a list of points; 'size' = metres across one blob."""
    global _R
    if _R is None: _R = [gaussian_filter(np.random.default_rng(90 + i).standard_normal((64, 64, 64)), .8, mode="wrap") for i in range(3)]; _R = [r / r.std() for r in _R]
    out = 0; amp = 1; tot = 0
    for o in range(octaves):
        v = map_coordinates(_R[(seed + o) % 3], ((p / size * 2 ** o * 2 + 13.7 * seed + 4.3 * o) % 64).T, order=1, mode="grid-wrap"); out = out + amp * (1 - 2 * np.abs(v).clip(0, 1) if ridged else v); tot += amp; amp *= .55
    return out / tot
def step(v, a, b): t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def tile(kind, n=1024):
    """A repeating picture of fine stone grain or moss, made from random waves (no photo, so no licence)."""
    if "gr_" + kind in bpy.data.images: return bpy.data.images["gr_" + kind]
    g = np.random.default_rng(5 if kind == "grain" else 6); f = np.hypot(np.fft.fftfreq(n)[:, None], np.fft.rfftfreq(n)) * n
    def field(power, lo, hi): z = np.fft.rfft2(g.standard_normal((n, n))); a = np.fft.irfft2(z * np.where((f > lo) & (f < hi), 1 / np.maximum(f, 1) ** power, 0), s=(n, n)); return a / a.std()
    if kind == "grain":                                           # pits, grit and hairline cracks
        a = field(1.15, 2, 400); r = np.abs(field(1.5, 2, 90)); b = field(.6, 30, 500); h = .5 + .15 * a + .05 * b - .30 * np.exp(-(r / .035) ** 2) - .16 * step(field(.9, 12, 120), 1.2, 2.0)
    else: a = field(.75, 14, 500); h = .45 + .17 * a + .06 * field(.2, 90, 500)
    h = np.clip(h, 0, 1).astype(np.float32); px = np.ones((n, n, 4), np.float32); px[..., :3] = h[..., None]
    im = bpy.data.images.new("gr_" + kind, n, n, alpha=False); im.colorspace_settings.name = "Non-Color"; im.pixels.foreach_set(px.ravel()); im.pack(); return im


def tag(ob, size=1.0, moss=1.0, tint=(1, 1, 1), seed=0):
    """Paint the big pattern straight on to a rock's points: beds, patches, cracks, and moss on whatever faces up.
    It is stored with the model, so it stays stuck to a thing that moves."""
    me = ob.data; n = len(me.vertices); v = np.empty(n * 3, np.float32); me.vertices.foreach_get("co", v); v = v.reshape(-1, 3); q = np.empty(n * 3, np.float32); me.vertices.foreach_get("normal", q); M = np.array(ob.matrix_world.to_3x3()); P = v @ M.T; N = q.reshape(-1, 3) @ np.linalg.inv(M); N /= np.linalg.norm(N, axis=1)[:, None] + 1e-9
    p = P / size; big, mid = bumps(p, 5, seed, 4), bumps(p, 1.3, seed + 1, 5); z = p[:, 2] + .5 * bumps(p, 6, seed + 2, 3); beds = bumps(np.stack([z * 1.3, z * .07 + 3, p[:, 0] * .03], 1), 1.0, seed + 3, 4)
    c = lambda *k: np.array(k) * np.array(tint); L = lambda a, b, t: a + (b - a) * t[:, None]
    col = L(c(.150, .135, .118), c(.345, .312, .262), step(beds, -.8, .9)); col = L(col, c(.245, .250, .248), .65 * step(big, -.3, .9)); col *= (1 + .22 * mid)[:, None]
    crack = np.exp(-(bumps(p, 3.2, seed + 4, 4) / .035) ** 2) * step(big, -.1, .5); col = L(col, c(.045, .040, .034), .8 * crack); col = L(col, np.array((.40, .41, .30)), .45 * step(bumps(p, .8, seed + 5, 4), .75, 1.05))
    grow = (N[:, 2] * .95 + .38 * mid + .34 * big - .42) * 1.6 + (moss - 1); me.attributes.new("rest", "FLOAT_VECTOR", "POINT").data.foreach_set("vector", P.astype(np.float32).ravel()) if "rest" not in me.attributes else me.attributes["rest"].data.foreach_set("vector", P.astype(np.float32).ravel())
    for k, t, d in (("paint", "FLOAT_COLOR", np.c_[np.clip(col, .01, 1), np.ones(n)]), ("moss", "FLOAT", grow if moss else np.full(n, -9.)), ("face", "FLOAT_VECTOR", np.abs(N) ** 6 / (np.abs(N) ** 6).sum(1)[:, None])):
        a = me.attributes[k] if k in me.attributes else me.attributes.new(k, t, "POINT"); a.data.foreach_set({"FLOAT_COLOR": "color", "FLOAT": "value", "FLOAT_VECTOR": "vector"}[t], np.asarray(d, np.float32).ravel())


def stone(name, grain=1.6, old=None, haze=1.0, bump=1.0):
    """The rock surface: the painted colours from tag(), plus fine grain that repeats every 'grain' metres."""
    mat = old or bpy.data.materials.new(name); n = Net(mat); r = n.new("SeparateXYZ"); n.put(r.inputs[0], n.attr("rest", True)); w = n.new("SeparateXYZ"); n.put(w.inputs[0], n.attr("face", True)); X, Y, Z = r.outputs
    def look(kind, size):
        tot = None
        for (a, b), k in zip(((Y, Z), (X, Z), (X, Y)), w.outputs):           # photo laid on from the side, the front and above
            v = n.new("CombineXYZ"); n.put(v.inputs[0], n.math("DIVIDE", a, size)); n.put(v.inputs[1], n.math("DIVIDE", b, size)); t = n.new("TexImage", image=tile(kind)); n.put(t.inputs[0], v.outputs[0]); x = n.math("MULTIPLY", t.outputs[0], k); tot = x if tot is None else n.math("ADD", tot, x)
        return tot
    g = look("grain", grain); m = look("moss", grain * .8); g2 = look("grain", grain * 4.7)
    pa = n.new("Attribute", attribute_name="paint"); lum = n.math("MULTIPLY", n.math("ADD", .25, n.math("MULTIPLY", g, 1.5)), n.math("ADD", .35, n.math("MULTIPLY", g2, 1.3))); c = n.mix(1.0, pa.outputs["Color"], lum, "MULTIPLY")
    f = n.ramp(n.math("ADD", n.attr("moss"), n.math("MULTIPLY", n.math("SUBTRACT", g2, .5), 1.4)), .0, .22); c = n.mix(f, c, n.mix(n.ramp(m, .2, .8), (.022, .036, .008), (.150, .185, .045)))
    n.put(n.p.inputs["Base Color"], c); n.p.inputs["Roughness"].default_value = .88; n.p.inputs["Specular IOR Level"].default_value = .3
    b = n.new("Bump"); b.inputs["Strength"].default_value = .8 * bump; b.inputs["Distance"].default_value = .06 * grain; h = n.math("ADD", g, n.math("MULTIPLY", n.math("MULTIPLY", f, m), .8)); n.put(b.inputs["Height"], h); n.put(n.p.inputs["Normal"], b.outputs[0])
    if haze: air(n, haze)
    return mat


def cloud_sea(z=-46, size=1500, seed=3, cells=760, tall=34):
    """A heaped white floor of cloud far below. Tops catch the sun, valleys are blue shade."""
    x = np.linspace(-.5, .5, cells) * size; X, Y = np.meshgrid(x, x, indexing="ij"); P = np.stack([X, Y, np.zeros_like(X)], -1).reshape(-1, 3); h = 0
    for k, (w, a) in enumerate(((330, 1.0), (150, .62), (68, .36), (30, .20), (14, .10))): h = h + a * (1 - np.abs(bumps(P + 40 * bumps(P, 200, seed + 7, 2)[:, None], w, seed + k, 1)).clip(0, 1.6)) ** 1 * (1 if k == 0 else .5 + .5 * h.clip(0, 2))   # rounded heaps on rounded heaps
    h = -h; h = (h - np.percentile(h, 1)) / (np.percentile(h, 99.5) - np.percentile(h, 1)); h = h.clip(0, 1.1).reshape(cells, cells); V = np.stack([X, Y, z + (h - .5) * tall], -1).reshape(-1, 3); i = np.arange(cells * cells).reshape(cells, cells)
    F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); me = bpy.data.meshes.new("clouds"); me.from_pydata(V.tolist(), [], F.tolist()); me.shade_smooth(); o = bpy.data.objects.new("clouds", me); bpy.context.scene.collection.objects.link(o)
    hollow = step(h - gaussian_filter(h, 7), -.10, .07).ravel()[:, None]; col = np.array((.40, .50, .64)) * (1 - hollow) + np.array((.95, .93, .90)) * hollow; me.attributes.new("paint", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    m = bpy.data.materials.new("cloud"); n = Net(m); c = n.new("Attribute", attribute_name="paint").outputs["Color"]; n.put(n.p.inputs["Base Color"], c); n.p.inputs["Roughness"].default_value = 1; n.p.inputs["Specular IOR Level"].default_value = 0; n.put(n.p.inputs["Emission Color"], c); n.p.inputs["Emission Strength"].default_value = .10; air(n, .75); me.materials.append(m); return o


def sky(sun=4.2, light=1.5, seed=4, clouds=1.0):
    """Sun lamp + a painted sky picture: warm near the sun, blue away from it, with heaped clouds lit from the sun's side."""
    S = bpy.context.scene; H, W = 900, 1800; v, u = np.meshgrid((np.arange(H) + .5) / H, (np.arange(W) + .5) / W, indexing="ij"); el = (v - .5) * math.pi; az = (u - .5) * 2 * math.pi      # Blender's layout: middle of the picture looks along +X... -Y is a quarter turn left
    D = np.stack([np.cos(el) * np.cos(az), -np.cos(el) * np.sin(az), np.sin(el)], -1); s = D @ np.array(SUN); up = D[..., 2]; C = lambda *k: np.array(k); L = lambda a, b, t: a + (b - a) * t[..., None]
    c = L(C(.30, .47, .62), C(.040, .125, .32), step(up, -.02, .62)); c = L(c, C(1.0, .47, .20), .88 * step(s, .66, 1.0) * (1 - .55 * step(up, .15, .8))); c = c + C(1.5, 1.05, .62) * (np.exp((s - 1) * 60))[..., None] + C(12, 9, 6) * (np.exp((s - 1) * 4500))[..., None]
    def dens(D): k = D[..., 2].clip(0) + .16; p = np.stack([D[..., 0] / k, D[..., 1] / k, np.zeros_like(k) + 2], -1).reshape(-1, 3); return bumps(p, 2.3, seed, 7).reshape(k.shape) + .25 * bumps(p, 6, seed + 1, 2).reshape(k.shape)
    d = dens(D); toward = dens(D + .05 * (np.array(SUN) - D)); a = step(d, .02, .46) * step(up, .02, .16) * clouds; lit = np.clip(.62 + .9 * (d - toward), 0, 1.25) * (1 - .35 * step(d, .5, 1.6)); warm = step(s, 0, 1); cl = L(C(.20, .27, .38), C(.86, .80, .74), lit); cl = cl * (1 + warm[..., None] * C(.45, .15, -.12)); c = L(c, cl, np.clip(a, 0, 1) * .93)
    c = L(c, L(C(.36, .50, .62), C(1.0, .60, .33), step(s, .5, 1)), 1 - step(np.abs(up), 0, .10))                       # haze line on the horizon
    px = np.ones((H, W, 4), np.float32); px[..., :3] = c; im = bpy.data.images.new("sky", W, H, float_buffer=True); im.colorspace_settings.name = "Linear Rec.709"; im.pixels.foreach_set(px.ravel()); im.pack()
    w = bpy.data.worlds.new("sky"); S.world = w; w.use_nodes = True; t = w.node_tree; e = t.nodes.new("ShaderNodeTexEnvironment"); e.image = im; bg = t.nodes["Background"]; t.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = light; w.cycles.sampling_method = "MANUAL"; w.cycles.sample_map_resolution = 256
    l = bpy.data.lights.new("sun", "SUN"); l.energy = sun; l.angle = math.radians(1.2); l.color = (1, .80, .58); o = bpy.data.objects.new("sun", l); S.collection.objects.link(o); o.rotation_euler = SUN.to_track_quat("Z", "Y").to_euler(); return o


def fast(w=1280, h=720, samples=24):
    S = bpy.context.scene; r = S.render; r.engine = "CYCLES"; c = S.cycles; c.device = "CPU"; c.samples = samples; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoising_prefilter = 'ACCURATE'; c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transparent_max_bounces = 8; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 4
    r.resolution_x, r.resolution_y = w, h; r.use_persistent_data = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; r.image_settings.file_format = "JPEG"; r.image_settings.quality = 95; r.fps = 24


def camera(loc, at, lens=35, name="cam", focus=None, fstop=2.8):
    d = bpy.data.cameras.new(name); d.lens = lens; d.clip_end = 5000; o = bpy.data.objects.new(name, d); bpy.context.scene.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    if focus: d.dof.use_dof = True; d.dof.focus_distance = focus; d.dof.aperture_fstop = fstop
    return o


def rock(path, loc=(0, 0, 0), scale=1.0, rot=(0, 0, 0), mat=None, size=3.0, moss=1.0, big=None):
    """Bring in one of the game's own rocks and dress it in stone. big = how long its longest side should be, in metres."""
    old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=path); new = [o for o in bpy.data.objects if o not in old]; o = max((x for x in new if x.type == "MESH"), key=lambda x: len(x.data.vertices))
    M = o.matrix_world.copy(); o.parent = None; o.data.transform(M); o.matrix_world.identity()
    for x in new:
        if x is not o: bpy.data.objects.remove(x)
    if big: scale = big / max((max(v.co[i] for v in o.data.vertices) - min(v.co[i] for v in o.data.vertices)) for i in range(3))
    o.scale = (scale,) * 3; o.rotation_euler = rot; o.location = loc; bpy.context.view_layer.update()
    if mat: tag(o, size, moss); o.data.materials.clear(); o.data.materials.append(mat)
    return o
