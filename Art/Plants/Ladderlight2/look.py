"""
look.py  -  materials, dusk light, the grey scale figure, spores and cameras.
There are no photo textures. Every point already carries its own colour (made
in bell.py, trunk.py and strands.py); the material here adds fine grain, wetness,
light shining through thin skin, and the sea-green glow.
"""
import math, glob, os
import numpy as np
import bpy
from mathutils import Vector
from skimage.measure import marching_cubes
from fields import smin, noise, step

OUT = '/tmp/plants/Ladderlight2/'
SEA = (.035, .62, .40)                 # cold sea-green, linear light

# glow of each bell, bottom to top. The climber is on bell 3, so bell 4 is next.
CALM = [.05, .09, .16, .38, 1.0, .26, .13, .07, .05, .04]
DIM = [.008] * 10
LAND = [.05, .08, .16, .75, .16, .10, .06, .05, .04, .03]; PUMP = [.05, .08, .14, 1.0, .55, .10, .06, .05, .04, .03]; NEXT = [.05, .08, .12, .28, 1.15, .14, .07, .05, .04, .03]
ACT = ((-4.3, 9.3, 7.75), (-.35, .55, 7.45), 47, 616, 760)
SHOTS = {   # state, detail, camera, look at, lens, width, height, glow, figure, extras
    'hero': ('awake', 2.6, (3.0, -17.5, 2.9), (.45, 0, 6.95), 34.5, 1040, 900, CALM, ('stand', (3.1, -2.2, 0), 200), ''),
    'awake': ('awake', 2.6, (1.2, -24.5, 5.4), (.35, 0, 6.95), 56, 600, 900, CALM, ('stand', (2.7, -2.4, 0), 200), ''),
    'asleep': ('asleep', 2.6, (1.2, -24.5, 5.4), (.35, 0, 6.95), 56, 600, 900, DIM, ('stand', (2.7, -2.4, 0), 200), ''),
    # the climb. Figure place = (bell number, height above its crown, sideways shift)
    'act1': ('land', 2.0, *ACT, LAND, ('crouch', (3, 0., (0, 0)), 112), ''),
    'act2': ('pump', 2.0, *ACT, PUMP, ('leap', (3, .60, (.02, .85)), 100), 'puff'),
    'act3': ('next', 2.0, *ACT, NEXT, ('crouch', (4, 0., (-.62, .22)), 112), 'dust'),
    'close1': ('awake', 1.0, (-4.15, -2.95, 5.15), (-1.45, -.62, 3.62), 48, 900, 700, [.05, .30] + CALM[2:], None, ''),
    'close2': ('awake', 1.0, (1.75, -4.9, 6.9), (.45, -1.0, 8.75), 42, 900, 700, CALM[:4] + [.55, .42] + CALM[6:], None, ''),
}


def soft_material():
    m = bpy.data.materials.new('organism'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    N = lambda t, **k: (lambda q: ([setattr(q, a, b) for a, b in k.items()], q)[1])(n.new(t))
    col = N('ShaderNodeAttribute', attribute_name='col'); dat = N('ShaderNodeAttribute', attribute_name='dat'); sep = N('ShaderNodeSeparateXYZ'); l.new(dat.outputs['Vector'], sep.inputs[0])
    tc = N('ShaderNodeTexCoord'); a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = 38; a.inputs['Detail'].default_value = 7; a.inputs['Roughness'].default_value = .68
    l.new(tc.outputs['Object'], a.inputs['Vector'])
    bump = N('ShaderNodeBump'); bump.inputs['Distance'].default_value = .012; l.new(a.outputs['Fac'], bump.inputs['Height'])
    st = N('ShaderNodeMapRange'); st.inputs['To Min'].default_value = .75; st.inputs['To Max'].default_value = .12; l.new(sep.outputs['Z'], st.inputs['Value']); l.new(st.outputs[0], bump.inputs['Strength'])
    hv = N('ShaderNodeMapRange'); hv.inputs['From Min'].default_value = .3; hv.inputs['From Max'].default_value = .7; hv.inputs['To Min'].default_value = .62; hv.inputs['To Max'].default_value = 1.35; l.new(a.outputs['Fac'], hv.inputs['Value'])
    mul = N('ShaderNodeVectorMath', operation='SCALE'); l.new(col.outputs['Color'], mul.inputs[0]); l.new(hv.outputs[0], mul.inputs['Scale'])
    p = N('ShaderNodeBsdfPrincipled'); l.new(mul.outputs[0], p.inputs['Base Color']); l.new(bump.outputs[0], p.inputs['Normal'])
    ro = N('ShaderNodeMapRange'); ro.inputs['To Min'].default_value = .88; ro.inputs['To Max'].default_value = .26; l.new(sep.outputs['Z'], ro.inputs['Value']); l.new(ro.outputs[0], p.inputs['Roughness'])
    tl = N('ShaderNodeBsdfTranslucent'); l.new(mul.outputs[0], tl.inputs['Color']); l.new(bump.outputs[0], tl.inputs['Normal'])
    tr = N('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.92, .86, .92, 1)
    half = N('ShaderNodeMath', operation='MULTIPLY'); half.inputs[1].default_value = .55; l.new(sep.outputs['X'], half.inputs[0])
    clear = N('ShaderNodeMath', operation='MULTIPLY'); clear.inputs[1].default_value = .30; l.new(sep.outputs['X'], clear.inputs[0])
    m1 = N('ShaderNodeMixShader'); l.new(half.outputs[0], m1.inputs[0]); l.new(p.outputs[0], m1.inputs[1]); l.new(tl.outputs[0], m1.inputs[2])
    m2 = N('ShaderNodeMixShader'); l.new(clear.outputs[0], m2.inputs[0]); l.new(m1.outputs[0], m2.inputs[1]); l.new(tr.outputs[0], m2.inputs[2])
    em = N('ShaderNodeEmission'); em.inputs[0].default_value = (*SEA, 1); pw = N('ShaderNodeObjectInfo'); k = N('ShaderNodeMath', operation='MULTIPLY'); k.inputs[1].default_value = 2.8
    sepc = N('ShaderNodeSeparateColor'); l.new(pw.outputs['Color'], sepc.inputs[0]); mm = N('ShaderNodeMath', operation='MULTIPLY'); l.new(sep.outputs['Y'], mm.inputs[0]); l.new(sepc.outputs[0], mm.inputs[1])
    l.new(mm.outputs[0], k.inputs[0]); l.new(k.outputs[0], em.inputs['Strength'])
    ad = N('ShaderNodeAddShader'); l.new(m2.outputs[0], ad.inputs[0]); l.new(em.outputs[0], ad.inputs[1]); out = N('ShaderNodeOutputMaterial'); l.new(ad.outputs[0], out.inputs[0])
    m.cycles.emission_sampling = 'NONE'      # the hidden lamps do the lighting; saves a lot of memory
    return m


def matte():
    """Soil and dead leaves: colour only, no shine at all."""
    m = bpy.data.materials.new('soil'); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    a = n.new('ShaderNodeAttribute'); a.attribute_name = 'col'; d = n.new('ShaderNodeBsdfDiffuse'); o = n.new('ShaderNodeOutputMaterial'); l.new(a.outputs['Color'], d.inputs[0]); l.new(d.outputs[0], o.inputs[0]); return m


def plain(name, c, rough=.9, emit=0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    return m


def add(name, v, f, mat, c=None, d=None, glow=0.):
    me = bpy.data.meshes.new(name); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel())
    me.loops.add(len(f) * 3); me.loops.foreach_set('vertex_index', np.asarray(f, np.int32).ravel())
    me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, len(f) * 3, 3, dtype=np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(f), bool))
    if c is not None:
        a = me.attributes.new('col', 'BYTE_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[np.clip(c, 0, 1), np.ones(len(c))].astype(np.float32).ravel())
        a = me.attributes.new('dat', 'FLOAT_VECTOR', 'POINT'); a.data.foreach_set('vector', np.asarray(d, np.float32).ravel())
    me.materials.append(mat); me.update(); o = bpy.data.objects.new(name, me); o.color = (glow, 0, 0, 1); bpy.context.collection.objects.link(o); return o


# ---- the plain grey figure, 1.75 m. Just joints and capsules melted together.
POSES = {   # hips z, lean, then for arms and legs: (upper swing, bend) front/back in degrees
    'stand': (.93, 2, (6, 12), (-8, 14), (3, -4), (-5, -6), .16),
    'crouch': (.50, 34, (62, 30), (-45, 25), (82, -118), (58, -112), .30),
    'leap': (.95, 10, (172, 12), (158, 22), (38, -62), (-22, -24), .22),
    'reach': (.95, 8, (165, 8), (120, 30), (52, -70), (-14, -40), .25)}


def person(pose):
    hz, lean, aL, aR, lL, lR, sp = POSES[pose]; s = lambda a: np.array([0, np.sin(np.radians(a)), -np.cos(np.radians(a))]); bones = []
    hip = np.array([0, 0, hz]); up = np.array([0, np.sin(np.radians(lean)), np.cos(np.radians(lean))]); neck = hip + up * .54; X = np.array([1., 0, 0])
    bones += [(hip, hip + up * .22, .115, .105), (hip + up * .22, hip + up * .44, .110, .135), (neck - up * .06, neck + up * .10, .055, .050), (neck + up * .175, neck + up * .215, .088, .092)]
    for sd, (a, b) in ((1, aL), (-1, aR)):
        sh = neck - up * .07 + X * sd * .185; el = sh + s(a) * .29 + X * sd * .05; wr = el + s(a + b) * .26; bones += [(sh, el, .050, .038), (el, wr, .037, .026), (wr, wr + s(a + b) * .13, .030, .020), (neck - up * .06, sh, .07, .055)]
    for sd, (a, b) in ((1, lL), (-1, lR)):
        h = hip + X * sd * .09; kn = h + s(a) * .43 + X * sd * sp * .25; an = kn + s(a + b) * .42; bones += [(h, kn, .085, .055), (kn, an, .055, .036), (an, an + np.array([0, .16, -.05]) @ np.eye(3), .040, .030)]
    P = np.array([b[0] for b in bones] + [b[1] for b in bones]); lo, hi = P.min(0) - .16, P.max(0) + .16; h = .014
    g = np.meshgrid(*[np.arange(lo[i], hi[i], h, np.float32) for i in range(3)], indexing='ij'); G = np.stack(g, -1); f = None
    for a, b, r0, r1 in bones:
        d = b - a; t = np.clip(((G - a) @ d) / (d @ d + 1e-9), 0, 1); q = np.linalg.norm(G - a - t[..., None] * d, axis=-1) - (r0 + (r1 - r0) * t); f = q if f is None else smin(f, q, .045)
    v, F, _, _ = marching_cubes(f, 0, spacing=(h,) * 3); return v + lo, F


def figure(pose, at, turn):
    v, F = person(pose); a = math.radians(turn); R = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    if pose == 'stand':
        v = v - [0, 0, v[:, 2].min()]
    add('figure', v @ R.T + np.array(at), F, plain('grey', (.82, .82, .82), .75))


def ground(cam, at):
    """Forest floor: humps, soil, and a few thousand curled dead leaves."""
    from soft import grid_ring, part, unit
    n = 240; r = np.linspace(0, 1, n) ** 1.9 * 70; a = np.linspace(0, 2 * np.pi, 260, endpoint=False); R, A = np.meshgrid(r, a, indexing='ij'); X, Y = R * np.cos(A), R * np.sin(A)
    hum = lambda x, y: .11 * noise(x, y, 0 * x, 1.1, 3) + .05 * noise(x, y, 0 * x, .30, 4) - .03 + .14 * np.exp(-((np.hypot(x, y)) / 1.0) ** 2) + .25 * noise(x, y, 0 * x, 6., 2) * step(4, 12, np.hypot(x, y))
    v, f = grid_ring(np.stack([X, Y, hum(X, Y)], -1)); nn = noise(v[:, 0], v[:, 1], 0 * v[:, 0], .4, 5) + .7 * noise(v[:, 0], v[:, 1], 0 * v[:, 0], .07, 6); t = step(-.6, .8, nn)[:, None]
    c = np.array([.006, .005, .004]) * (1 - t) + np.array([.022, .018, .013]) * t; g = step(.1, .7, noise(v[:, 0], v[:, 1], 0 * v[:, 0] + 9, 1.3, 7))[:, None]; c = c * (1 - g) + np.array([.008, .017, .009]) * g
    far = step(12, 45, np.hypot(v[:, 0], v[:, 1]))[:, None]; c = c * (1 - far) + np.array([.006, .009, .010]) * far
    soil = matte(); add('ground', v, f, soil, c, np.zeros((len(v), 3)))
    rg = np.random.default_rng(1); m = 7000; q = 12 * rg.uniform(0, 1, m) ** .75; b = rg.uniform(0, 2 * np.pi, m); x, y = q * np.cos(b), q * np.sin(b); L = rg.uniform(.05, .17, m)
    u = np.linspace(-1, 1, 6); w = np.array([-1, 0, 1.]); U, V = np.meshgrid(u, w, indexing='ij'); wd = np.sqrt(np.clip(1 - np.abs(U) ** 2.2, .0, 1)) * .36 + .01
    P = np.stack([U, V * wd, 0 * U], -1).reshape(-1, 3); curl = rg.uniform(-.5, .9, (m, 1)); fold = rg.uniform(0, 1.0, (m, 1)); Q = np.repeat(P[None], m, 0); Q[..., 2] = curl * Q[..., 0] ** 2 * .5 + fold * np.abs(Q[..., 1])
    Q = Q * L[:, None, None] * .5; ca, sa = np.cos(b * 7), np.sin(b * 7); tl = rg.normal(0, .35, m)[:, None]; Q[..., 2] += Q[..., 0] * tl
    vx = Q[..., 0] * ca[:, None] - Q[..., 1] * sa[:, None] + x[:, None]; vy = Q[..., 0] * sa[:, None] + Q[..., 1] * ca[:, None] + y[:, None]; vz = Q[..., 2] + hum(x, y)[:, None] + .022
    I, J = np.meshgrid(np.arange(5), np.arange(2), indexing='ij'); k = (I * 3 + J).ravel(); F = np.r_[np.c_[k, k + 3, k + 4], np.c_[k, k + 4, k + 1]]; F = (F[None] + (np.arange(m) * 18)[:, None, None]).reshape(-1, 3)
    pal = np.array([[.075, .052, .034], [.11, .085, .060], [.045, .034, .026], [.085, .060, .050], [.05, .055, .032]])[rg.integers(0, 5, m)] * rg.uniform(.6, 1.3, (m, 1))
    undergrowth(hum, np.array(cam), np.array(at, float) - cam); add('leaves', np.stack([vx, vy, vz], -1).reshape(-1, 3), F, soil, np.repeat(pal, 18, 0) * .5, np.tile([.25, 0, .35], (m * 18, 1)))


def undergrowth(hum, cam, fw):
    """Broad-leaved seedlings and ferny tufts, so the ground is a forest floor."""
    from soft import part
    rg = np.random.default_rng(12); V, F, C, o = [], [], [], 0; na, nw = 6, 3; u = np.linspace(0, 1, na); w = np.linspace(-1, 1, nw); I, J = np.meshgrid(np.arange(na - 1), np.arange(nw - 1), indexing='ij'); k = (I * nw + J).ravel(); f0 = np.r_[np.c_[k, k + nw, k + nw + 1], np.c_[k, k + nw + 1, k + 1]]
    for _ in range(2300):
        q = 3.2 + 30 * rg.random() ** 1.25; b = rg.uniform(0, 2 * np.pi); x, y = q * np.cos(b), q * np.sin(b); z = hum(np.array([x]), np.array([y]))[0]; e_ = np.array([x, y]) - cam[:2]
        if e_ @ fw[:2] < .62 * np.linalg.norm(e_) * np.linalg.norm(fw[:2]):      # out of the picture
            continue
        big = rg.uniform(.22, .75) * (1 + .05 * q); n = int(rg.integers(5, 12)); col = np.array([.022, .060, .026]) * rg.uniform(.6, 1.6) + np.array([.012, .0, .010]) * rg.random(); wd = rg.uniform(.10, .30)
        for a in np.arange(n) * 2.4 + rg.uniform(0, 6):
            L = big * rg.uniform(.6, 1.15); up = rg.uniform(.5, 1.25); r = L * (u * np.cos(up * (1 - .2 * u)) + .10 * u ** 2); h = L * (np.sin(up) * u - rg.uniform(.35, .85) * u ** 2.4); wdt = L * wd * np.sin(np.pi * u ** .75) ** .8 + .002; d = np.array([np.cos(a), np.sin(a)]); s_ = np.array([-d[1], d[0]])
            P = np.stack([x + r[:, None] * d[0] + w * wdt[:, None] * s_[0], y + r[:, None] * d[1] + w * wdt[:, None] * s_[1], z + h[:, None] + np.abs(w) * wdt[:, None] * .45 + .02 * L * np.sin(9 * u + a)[:, None] * w], -1)
            V.append(P.reshape(-1, 3)); F.append(f0 + o); o += na * nw; C.append(np.repeat((col * (1 - .35 * (1 - u[:, None]))) [:, None], nw, 1).reshape(-1, 3))
    V = np.concatenate(V); add('plants', V, np.concatenate(F), MAT[0], np.concatenate(C), np.tile([.6, 0, .12], (len(V), 1)))


def backdrop(cam, at, lens, w, h):
    """A misty rainforest painted with noise only (no photo), hung far behind and
    kept soft, the way a long lens would blur it. Pale mist sits behind the subject."""
    from scipy.ndimage import gaussian_filter
    H, Wd = 640, 1280; y, x = np.mgrid[0:H, 0:Wd].astype(np.float32); X, Y = (x / Wd - .5) * 2, 1 - y / H; rg = np.random.default_rng(3)
    lo, hi = np.array([.030, .040, .088]), np.array([.006, .012, .036]); im = lo + (hi - lo) * step(.12, 1.0, Y)[..., None]; im = im + np.array([.016, .030, .064]) * np.exp(-(X / .34) ** 2 - ((Y - .45) / .42) ** 2)[..., None]
    for k, (n, wd, t, bl) in enumerate(((26, 9, .30, 5), (15, 17, .52, 7), (7, 34, .78, 10))):       # far, middle, near trees
        m = np.zeros((H, Wd), np.float32)
        for c in np.linspace(0, Wd, n) + rg.uniform(-50, 50, n):
            if k == 2 and abs(c - Wd / 2) < 260 or k == 1 and abs(c - Wd / 2) < 120:
                continue
            cx = c + rg.normal(0, .06) * (y - H) + 9 * np.sin(y / rg.uniform(60, 140) + c); r = wd * rg.uniform(.5, 1.2) * (.75 + .35 * y / H + .9 * np.exp(-(H * .97 - y) / 26)); m = np.maximum(m, np.clip((r - np.abs(x - cx)) / 2 + .5, 0, 1))
        leaf = noise(x / 70, y / 48, 0 * x + k * 5, 1., 1) + .55 * noise(x / 28, y / 22, 0 * x + k, 1., 2) + .35 * noise(x / 10, y / 9, 0 * x + k, 1., 3)
        edge = .95 - 1.35 * step(.38, 1.05, Y + .30 * np.abs(X) + .10 * k) + (.55 - .2 * k) * np.exp(-(X / .33) ** 2) * (k > 0); m = np.maximum(m, np.clip((leaf - edge) * 5 + .5, 0, 1))
        bush = np.clip((.10 + .035 * k + .055 * noise(x / 60, 0 * x + k, 0 * x, 1., 1) + .030 * noise(x / 14, y / 20, 0 * x + k, 1., 2) - Y) * 60, 0, 1); m = np.maximum(m, bush); m = gaussian_filter(m, bl)
        im = im * (1 - m[..., None] * t) + np.array([.003, .006, .013]) * m[..., None] * t
    im = np.stack([gaussian_filter(im[..., q], 3) for q in range(3)], -1); g = bpy.data.images.new('bg', Wd, H, float_buffer=True, is_data=True); g.pixels.foreach_set(np.concatenate([im[::-1], np.ones((H, Wd, 1))], -1).astype(np.float32).ravel())
    D = 60.; fw = np.array(at, float) - cam; fl = unit_(fw * [1, 1, 0]); rt = np.array([fl[1], -fl[0], 0]); half = D * 18 / lens * ((1.7 if w >= h else 2.4) * (1.7 if fw[2] > 1. and cam[2] > 6 else 1.)); c = np.array(cam) * [1, 1, 0] + fl * D; ht = half * 2 * H / Wd * (1.0 if w >= h else 1.15)
    ang = math.atan2(fw[2], np.linalg.norm(fw[:2])); mid = cam[2] + math.tan(ang) * D; z0 = max(-1.0, mid - ht * .5) if cam[2] > 6 else -1.0
    v = np.array([c - rt * half + [0, 0, z0], c + rt * half + [0, 0, z0], c + rt * half + [0, 0, z0 + ht], c - rt * half + [0, 0, z0 + ht]]); me = bpy.data.meshes.new('bg'); me.from_pydata(v.tolist(), [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); uv.data.foreach_set('uv', [0, 0, 1, 0, 1, 1, 0, 1])
    m = bpy.data.materials.new('bg'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); t = n.new('ShaderNodeTexImage'); t.image = g; e = n.new('ShaderNodeEmission'); o = n.new('ShaderNodeOutputMaterial'); l.new(t.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; me.materials.append(m); ob = bpy.data.objects.new('bg', me); bpy.context.collection.objects.link(ob); ob.visible_diffuse = ob.visible_glossy = ob.visible_transmission = ob.visible_shadow = False


def unit_(a):
    return a / np.linalg.norm(a)


def spores(c, M, R, kind):
    """The pulse throws out a smoke-ring of spores. A swimming jellyfish leaves
    the same rolling ring of water at its rim; here it is spores in air."""
    rg = np.random.default_rng(8); n = 5200 if kind == 'puff' else 1500; a = rg.uniform(0, 2 * np.pi, n)
    if kind == 'puff':
        b = rg.uniform(0, 2 * np.pi, n); q = rg.normal(.30, .075, n) * R; rr = R * .86 + q * np.cos(b); z = -.62 * R + q * np.sin(b) * .8
        up = rg.random(n) < .30; rr = np.where(up, np.abs(rg.normal(0, .26, n)) * R, rr); z = np.where(up, rg.uniform(.05, 1.0, n) ** .8 * R * 1.0, z)
    else:
        rr = np.abs(rg.normal(0, .85, n)) * R; z = rg.uniform(-.8, 1.6, n) * R
    wob = 1 + .16 * np.sin(3 * a) + .10 * np.sin(5 * a + 1); p = np.stack([rr * wob * np.cos(a), rr * wob * np.sin(a), z + .10 * R * np.sin(2 * a)], -1) @ M.T + c; s = np.exp(rg.normal(-4.75, .42, n))
    O = np.array([[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1.]]); F = np.array([[0, 2, 4], [2, 1, 4], [1, 3, 4], [3, 0, 4], [2, 0, 5], [1, 2, 5], [3, 1, 5], [0, 3, 5]])
    v = (p[:, None] + O[None] * s[:, None, None]).reshape(-1, 3); f = (F[None] + np.arange(n)[:, None, None] * 6).reshape(-1, 3); m = plain('sp', (.42, .95, .78), .6, 1.1); m.cycles.emission_sampling = 'NONE'; add('spores', v, f, m)


def FAR(c):
    m = bpy.data.materials.new('far'); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear(); e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*c, 1); e.inputs[1].default_value = .8; o = n.new('ShaderNodeOutputMaterial'); l.new(e.outputs[0], o.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m


MAT = [None]


def picture(name, scale=1., spp=48, sil=0):
    state, q, cam, at, lens, w, h, glow, fig, extra = SHOTS[name]; bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = int(spp); s.cycles.use_denoising = True; s.cycles.max_bounces = 6; s.cycles.transparent_max_bounces = 12; s.cycles.sample_clamp_indirect = 4
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .03; s.render.threads_mode = 'FIXED'; s.render.threads = 1; s.render.resolution_x, s.render.resolution_y = int(w * scale), int(h * scale)
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = .80
    W = bpy.data.worlds.new('w'); s.world = W; W.use_nodes = True; n, l = W.node_tree.nodes, W.node_tree.links; tc = n.new('ShaderNodeTexCoord'); sp = n.new('ShaderNodeSeparateXYZ'); r = n.new('ShaderNodeValToRGB'); l.new(tc.outputs['Generated'], sp.inputs[0]); l.new(sp.outputs[2], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = 0; e[0].color = (.215, .170, .205, 1); e[1].position = .75; e[1].color = (.030, .045, .085, 1); q1 = e.new(.16); q1.color = (.150, .140, .195, 1); q2 = e.new(.38); q2.color = (.070, .085, .140, 1)
    l.new(r.outputs[0], n['Background'].inputs[0]); n['Background'].inputs[1].default_value = .85
    MAT[0] = soft_material()
    if sil:
        l.remove(n['Background'].inputs[0].links[0]); n['Background'].inputs[0].default_value = (1, 1, 1, 1); s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'; black = plain('k', (0, 0, 0)); black.node_tree.nodes['Principled BSDF'].inputs['Specular IOR Level'].default_value = 0
    tri = 0
    fine = {os.path.basename(p): p for p in glob.glob(f'{OUT}{state}_{q:g}/*.npz')}; files = {**({os.path.basename(p): p for p in glob.glob(f'{OUT}{state}_2.6/*.npz')} if q < 1.5 else {}), **fine}
    fw_ = unit_(np.array(at, float) - cam); rt_ = unit_(np.cross(fw_, [0, 0, 1.])); up_ = np.cross(rt_, fw_); lx = 18 / lens * (1 if w >= h else w / h); ly = lx * h / w
    for b_, p in sorted(files.items()):
        a = np.load(p)
        if len(fine) and q < 2.5:                                     # leave out parts the camera cannot see
            rel = a['v'][::7] - np.array(cam); z_ = rel @ fw_
            if not ((np.abs(rel @ rt_) < lx * z_ + .3) & (np.abs(rel @ up_) < ly * z_ + .3) & (z_ > 0)).any():
                continue
        a = dict(a)
        if b_.startswith('piece') and not sil:                        # solid wood: skip the skin on its far side
            c_ = a['v'][a['f']].astype(np.float32); n_ = np.cross(c_[:, 1] - c_[:, 0], c_[:, 2] - c_[:, 0]); a['f'] = a['f'][(n_ * (np.array(cam, np.float32) - c_[:, 0])).sum(1) > 0]; del c_, n_
            us = np.unique(a['f']); re_ = np.zeros(len(a['v']), np.int32); re_[us] = np.arange(len(us)); a['f'] = re_[a['f']]; a['v'], a['c'], a['d'] = a['v'][us], a['c'][us], a['d'][us]
        k = int(a["bell"]); g = 0 if k < 0 else glow[k]; tri += len(a['f']); add(os.path.basename(p)[:-4], a['v'], a['f'], black if sil else MAT[0], a['c'], a['d'], g)
        if p.endswith('gills.npz') and g > .05 and not sil:            # the gills light what is around them
            c = a['v'].mean(0); li = bpy.data.lights.new('b', 'POINT'); li.energy = 30 * g; li.color = (.10, 1., .68); li.shadow_soft_size = .35; o = bpy.data.objects.new('b', li); o.location = c - np.array([0, 0, .30]); bpy.context.collection.objects.link(o)
    if not sil:
        ground(cam, at); backdrop(cam, at, lens, w, h)
        for side, up, en, colr, ang in ((150, 30, 3.6, (.88, .82, 1.), 6), (-140, 22, 2.6, (.66, .78, 1.), 6), (-58, 38, 1.7, (.70, .78, 1.), 25)):      # last sky light behind, cool fill in front
            d = np.array(cam) - np.array(at); az = math.atan2(d[1], d[0]) + math.radians(side); el = math.radians(up); vv = Vector((math.cos(az) * math.cos(el), math.sin(az) * math.cos(el), math.sin(el)))
            li = bpy.data.lights.new('s', 'SUN'); li.energy = en; li.color = colr; li.angle = math.radians(ang); o = bpy.data.objects.new('s', li); o.rotation_euler = vv.to_track_quat('Z', 'Y').to_euler(); bpy.context.collection.objects.link(o)
        if fig:
            pose, place, turn = fig
            if state in ('land', 'pump', 'next'):                       # stand on, or above, a bell's crown
                k, dz, sh = place; v = np.load(f'{OUT}{state}_{q:g}/bell{k:02d}_body.npz')['v']; crown = v[:200].mean(0); lo = person(pose)[0][:, 2].min(); x_, y_ = crown[0] + sh[0], crown[1] + sh[1]; near = v[np.hypot(v[:, 0] - x_, v[:, 1] - y_) < .10]; z_ = near[:, 2].max() if dz == 0 and len(near) else crown[2]; place = (x_, y_, z_ + dz - lo - .02)
            figure(pose, place, turn)
        if extra:
            import trunk as tk, sculpt as sc
            B = sc.Body(tk.Trunk(OUT + 'trunk.npz'), *sc.STATES[state]); k = 3 if extra == 'puff' else 4; cc, M = B.bell_frame(k); spores(cc, M, sc.BELLS[k][4], extra)
    c = bpy.data.cameras.new('c'); c.lens = lens; c.clip_start = .02
    if not sil:
        c.dof.use_dof = True; c.dof.focus_distance = float(np.linalg.norm(np.array(cam) - at)); c.dof.aperture_fstop = .30 if c.dof.focus_distance > 9 else 2.8
    o = bpy.data.objects.new('c', c); o.location = cam; o.rotation_euler = (Vector(at) - Vector(cam)).to_track_quat('-Z', 'Y').to_euler(); bpy.context.collection.objects.link(o); s.camera = o
    import gc; gc.collect()
    s.render.filepath = f'{OUT}{"sil" if sil else "v"}_{name}.png'; bpy.ops.render.render(write_still=True); print(name, tri, 'triangles')
