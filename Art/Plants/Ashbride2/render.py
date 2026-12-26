"""
render.py  -  first pass of colour, glow and light for the Ashbride

HOW TO RUN IT
  python3 render.py awake hero.png view=hero w=1200 h=800 s=96
  Extra words you can add:
    tail=.5       the first half of each flame has already been swallowed
    glow=1        how hard the deep parts shine (asleep uses about .15)
    pulse=.5      where the travelling light is on the body: 0 = ground, 1 = collar (leave out for none)
    pull=1        flames on, bent into the trumpets        fire=0  flames standing up
    ash=1         the cloud pouring out from under the wings
    man=1         the grey 1.75 m figure            flat=1  black shape on white, for the silhouette test
"""
import sys, bpy, numpy as np, time
from mathutils import Vector
import scene as S
from shapes import *
OUT = '/tmp/plants/Ashbride2/'; T0 = time.time()
A = dict(x.split('=') for x in sys.argv[3:]); F = lambda k, d: float(A.get(k, d)); w, h, spp = int(F('w', 480)), int(F('h', 480)), int(F('s', 16)); flat = 'flat' in A
# name: look-at point, distance, az (which side the camera stands: -90 = in front), el (height angle), lens
VIEWS = dict(hero=((.36, 0, 1.76), 5.3, -80, -13, 34), pair=((0, 0, 1.68), 9.4, -80, 1, 78), act=((.10, 0, 1.62), 8.6, -84, 2, 66), collar=((.03, -.05, 2.13), 3.15, -64, 4, 80), throat=((.15, -.40, 1.35), 1.75, -72, -22, 75), body=((-.32, .1, .62), 2.7, -58, 8, 80))
tgt, dist, az, el, lens = VIEWS[A.get('view', 'pair')]; tgt = [float(x) for x in A['tgt'].split(',')] if 'tgt' in A else tgt; dist, az, el, lens = F('dist', dist), F('az', az), F('el', el), F('lens', lens)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
glow, pulse = F('glow', 1.), F('pulse', -9); HAZE = tuple(np.array([.235, .165, .185]) * F('sky', .85))

# ------------------------------------------------------------------ materials
class Mat:
    """Tiny helper so that materials read like sums instead of forty lines of wiring."""
    def __init__(m, name): m.m = bpy.data.materials.new(name); m.m.use_nodes = True; m.t = m.m.node_tree; m.t.nodes.clear(); m.out = m.n('ShaderNodeOutputMaterial')
    def n(m, kind, **kw):
        x = m.t.nodes.new(kind)
        for k, v in kw.items(): setattr(x, k, v)
        return x
    def put(m, sock, v):
        if isinstance(v, bpy.types.NodeSocket): m.t.links.new(v, sock)
        elif v is not None: sock.default_value = v
    def attr(m, name, kind='Color'): return m.n('ShaderNodeAttribute', attribute_name=name).outputs[kind]
    def math(m, op, a, b=0., c=None, clamp=False):
        x = m.n('ShaderNodeMath', operation=op, use_clamp=clamp); m.put(x.inputs[0], a); m.put(x.inputs[1], b)
        if c is not None: m.put(x.inputs[2], c)
        return x.outputs[0]
    def mixc(m, f, a, b, mode='MIX'): x = m.n('ShaderNodeMix', data_type='RGBA', blend_type=mode); m.put(x.inputs[0], f); m.put(x.inputs[6], a); m.put(x.inputs[7], b); return x.outputs[2]
    def mixs(m, f, a, b): x = m.n('ShaderNodeMixShader'); m.put(x.inputs[0], f); m.put(x.inputs[1], a); m.put(x.inputs[2], b); return x.outputs[0]
    def adds(m, a, b): x = m.n('ShaderNodeAddShader'); m.put(x.inputs[0], a); m.put(x.inputs[1], b); return x.outputs[0]
    def noise(m, scale, detail=4, rough=.6, stretch=None):
        c = m.n('ShaderNodeTexCoord').outputs['Object']
        if stretch: v = m.n('ShaderNodeMapping'); m.put(v.inputs[0], c); v.inputs['Scale'].default_value = stretch; c = v.outputs[0]
        x = m.n('ShaderNodeTexNoise'); m.put(x.inputs['Vector'], c); x.inputs['Scale'].default_value = scale; x.inputs['Detail'].default_value = detail; x.inputs['Roughness'].default_value = rough; return x.outputs[0]
    def bump(m, hgt, dist, strength=1.): x = m.n('ShaderNodeBump'); m.put(x.inputs['Height'], hgt); x.inputs['Distance'].default_value = dist; x.inputs['Strength'].default_value = strength; return x.outputs[0]
    def pbr(m, **kw):
        x = m.n('ShaderNodeBsdfPrincipled')
        for k, v in kw.items(): m.put(x.inputs[k.replace('_', ' ')], v)
        return x.outputs[0]
    def ember(m, g, power=1.):
        """Glow colour: dull crimson when weak, hot crimson-pink when strong. Never orange, never gold."""
        r = m.n('ShaderNodeValToRGB'); m.put(r.inputs[0], g); e = r.color_ramp.elements; e[0].position, e[0].color = 0, (.55, .004, .022, 1); e[1].position, e[1].color = 1, (1, .30, .40, 1); k = e.new(.5); k.color = (1, .035, .10, 1)
        x = m.n('ShaderNodeEmission'); m.put(x.inputs[0], r.outputs[0]); m.put(x.inputs[1], m.math('MULTIPLY', m.math('POWER', g, 1.35), power)); return x.outputs[0]
    def haze(m, s, far=13.):
        d = m.n('ShaderNodeCameraData').outputs['View Distance']; f = m.math('SUBTRACT', 1., m.math('POWER', 2.718, m.math('DIVIDE', m.math('MAXIMUM', m.math('SUBTRACT', d, 9.5), 0.), -far))); e = m.n('ShaderNodeEmission'); e.inputs[0].default_value = (*HAZE, 1); return m.mixs(f, s, e.outputs[0])
    def done(m, s, vol=False): m.put(m.out.inputs['Volume' if vol else 'Surface'], s); m.m.cycles.emission_sampling = 'NONE'; return m.m

def make(kind):
    m = Mat(kind); col = m.attr('col'); g = m.attr('g', 'Fac')
    if kind == 'grey': return m.done(m.pbr(Base_Color=(.23, .23, .235, 1), Roughness=.7))
    if kind == 'char':          # charcoal: matt soot with a faint dry sheen, crackle and dust
        n = m.noise(95, 6, .7); s = m.pbr(Base_Color=m.mixc(.75, col, m.mixc(n, (.25, .25, .25, 1), (1.6, 1.55, 1.5, 1)), 'MULTIPLY'), Roughness=m.math('MULTIPLY_ADD', n, .5, .38), Specular_IOR_Level=.45, Normal=m.bump(m.noise(160, 5, .7), .0022)); return m.done(m.adds(s, m.ember(g, 5)))
    if kind == 'skin':          # soft moist skin between the plates
        n = m.noise(70, 4); s = m.pbr(Base_Color=m.mixc(.6, col, m.mixc(n, (.35, .35, .35, 1), (1.5, 1.5, 1.5, 1)), 'MULTIPLY'), Roughness=.42, Subsurface_Weight=.25, Subsurface_Radius=(.03, .006, .005), Subsurface_Scale=1., Coat_Weight=.10, Coat_Roughness=.4, Normal=m.bump(m.noise(150, 6, .75), .003)); return m.done(m.adds(s, m.ember(g, 3.6)))
    if kind == 'flesh':         # petals: matt velvet, thin enough for light to leak through
        n = m.noise(120, 5, .65); c = m.mixc(.55, col, m.mixc(n, (.4, .4, .4, 1), (1.5, 1.45, 1.45, 1)), 'MULTIPLY'); s = m.pbr(Base_Color=c, Roughness=.55, Specular_IOR_Level=.35, Sheen_Weight=.25, Sheen_Roughness=.4, Normal=m.bump(m.noise(260, 4, .7), .0009)); t = m.n('ShaderNodeBsdfTranslucent'); m.put(t.inputs[0], m.mixc(1., c, (2.0, 1.4, 1.5, 1), 'MULTIPLY')); return m.done(m.adds(m.mixs(.16, s, t.outputs[0]), m.ember(g, 11)))
    if kind == 'fur':
        i = m.n('ShaderNodeHairInfo').outputs['Intercept']; c = m.mixc(i, m.mixc(1., col, (.35, .28, .28, 1), 'MULTIPLY'), m.mixc(1., col, (1.35, 1.32, 1.30, 1), 'MULTIPLY')); return m.done(m.pbr(Base_Color=c, Roughness=.6, Specular_IOR_Level=.25))
    if kind == 'ground': n = m.noise(38, 7, .7); return m.done(m.haze(m.pbr(Base_Color=m.mixc(.6, col, m.mixc(n, (.4, .4, .4, 1), (1.6, 1.6, 1.6, 1)), 'MULTIPLY'), Roughness=.92, Specular_IOR_Level=.2, Normal=m.bump(n, .02))))
    if kind == 'grass': return m.done(m.haze(m.pbr(Base_Color=col, Roughness=.8)))
    if kind == 'hill': return m.done(m.haze(m.pbr(Base_Color=(.03, .027, .03, 1), Roughness=1.), 16.))
    return m.done(m.adds(m.pbr(Base_Color=col, Roughness=.55), m.ember(g, 10)))

def wing_mat(name):
    """Burnt paper and petal at once: soot skin that lets the dusk through, glassy tepals in the window."""
    m = Mat(name); uv = m.attr('uvp', 'Vector'); a = m.n('ShaderNodeTexImage', image=bpy.data.images.load(f'{OUT}maps/{name}_col.png'), interpolation='Linear'); b = m.n('ShaderNodeTexImage', image=bpy.data.images.load(f'{OUT}maps/{name}_data.png')); b.image.colorspace_settings.name = 'Non-Color'; m.put(a.inputs[0], uv); m.put(b.inputs[0], uv)
    sp = m.n('ShaderNodeSeparateColor'); m.put(sp.inputs[0], b.outputs[0]); tr, gl, hh = sp.outputs[0], sp.outputs[1], sp.outputs[2]; c = a.outputs[0]; c = m.mixc(m.math('MULTIPLY', m.math('SMOOTHSTEP' if False else 'MULTIPLY_ADD', m.noise(9, 6, .7), 2.4, -.55, clamp=True), F('char', 0)), c, (.020, .017, .017, 1)) if 'char' in A else c; win = m.math('SMOOTH_MIN' if False else 'MULTIPLY', m.math('SUBTRACT', tr, .88, clamp=True), 10., clamp=True)
    nor = m.bump(hh, .008, .8); s = m.pbr(Base_Color=c, Roughness=.62, Specular_IOR_Level=.3, Sheen_Weight=.30, Sheen_Roughness=.35, Normal=nor); t = m.n('ShaderNodeBsdfTranslucent'); m.put(t.inputs[0], m.mixc(1., m.mixc(.35, c, (.20, .05, .055, 1)), (2.6, 2.1, 2.0, 1), 'MULTIPLY')); skin = m.mixs(m.math('MULTIPLY', tr, .72), s, t.outputs[0])
    gls = m.n('ShaderNodeBsdfGlossy'); gls.inputs['Roughness'].default_value = .22; m.put(gls.inputs['Normal'], nor); tp = m.n('ShaderNodeBsdfTransparent'); m.put(tp.inputs[0], m.mixc(.55, c, (1, .86, .87, 1))); fr = m.n('ShaderNodeFresnel').outputs[0]; pane = m.mixs(.22, m.mixs(m.math('MULTIPLY_ADD', fr, .45, .02, clamp=True), tp.outputs[0], gls.outputs[0]), t.outputs[0])
    g = m.math('MULTIPLY', gl, m.attr('g', 'Fac')); s = m.adds(m.mixs(win, skin, pane), m.ember(g, 3)); cut = m.n('ShaderNodeBsdfTransparent').outputs[0]; return m.done(m.mixs(m.math('GREATER_THAN', a.outputs[1], .5), cut, s))

def cloud(name, g, lo, hi, fire):
    at = S.atlas(g, f'{OUT}{name}.png'); V = np.array([[x, y, z] for x in (0, 1) for y in (0, 1) for z in (0, 1)], float) * (hi - lo) + lo; me = bpy.data.meshes.new(name); me.from_pydata(V.tolist(), [], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    m = Mat(name); p = m.n('ShaderNodeSeparateXYZ'); m.put(p.inputs[0], m.n('ShaderNodeNewGeometry').outputs['Position']); nx, ny, nz, c, r = (at[k] for k in ('nx', 'ny', 'nz', 'c', 'r')); u, v, k = [m.math('MULTIPLY', m.math('SUBTRACT', p.outputs[i], float(lo[i])), float(n / (hi[i] - lo[i]))) for i, n in ((0, nx), (2, nz), (1, ny))]
    u = m.math('MINIMUM', m.math('MAXIMUM', u, .5), nx - .5); v = m.math('MINIMUM', m.math('MAXIMUM', v, .5), nz - .5); k = m.math('MINIMUM', m.math('MAXIMUM', m.math('SUBTRACT', k, .5), 0.), ny - 1.001); k0 = m.math('FLOOR', k); fr = m.math('SUBTRACT', k, k0); img = bpy.data.images.load(at['path']); img.colorspace_settings.name = 'Non-Color'; val = []
    for d in (0., 1.):
        j = m.math('ADD', k0, d); row = m.math('FLOOR', m.math('DIVIDE', j, float(c))); cc = m.math('SUBTRACT', j, m.math('MULTIPLY', row, float(c))); xy = m.n('ShaderNodeCombineXYZ'); m.put(xy.inputs[0], m.math('DIVIDE', m.math('ADD', m.math('MULTIPLY', cc, float(nx)), u), float(nx * c))); m.put(xy.inputs[1], m.math('DIVIDE', m.math('ADD', m.math('MULTIPLY', row, float(nz)), v), float(nz * r))); im = m.n('ShaderNodeTexImage', image=img); m.put(im.inputs[0], xy.outputs[0]); val.append(im.outputs[0])
    f = m.n('ShaderNodeMix', data_type='FLOAT'); m.put(f.inputs[0], fr); m.put(f.inputs[2], val[0]); m.put(f.inputs[3], val[1]); d = f.outputs[0]
    if fire: e = m.n('ShaderNodeEmission'); m.put(e.inputs[0], m.mixc(m.math('MULTIPLY', d, 1.5, clamp=True), (1, .10, .20, 1), (1, .74, .76, 1))); m.put(e.inputs[1], m.math('MULTIPLY', m.math('POWER', d, 1.5), F('heat', 26))); o.data.materials.append(m.done(e.outputs[0], True))
    else:
        e = m.n('ShaderNodeVolumeScatter'); e.inputs[0].default_value = (.60, .56, .555, 1); e.inputs['Anisotropy'].default_value = .25; dn = m.math('MULTIPLY', d, F('thick', 9)); m.put(e.inputs['Density'], dn); ab = m.n('ShaderNodeVolumeAbsorption'); ab.inputs[0].default_value = (.45, .42, .43, 1); m.put(ab.inputs['Density'], m.math('MULTIPLY', dn, .40)); o.data.materials.append(m.done(m.adds(e.outputs[0], ab.outputs[0]), True))
    return o

# ------------------------------------------------------------------ geometry
MATS = {}
def mat(k): MATS[k] = MATS.get(k) or (Mat('flat') if False else make(k)); return MATS[k]
def mesh(name, V, Q, material, col=None, g=None, uv=None):
    n = Q.shape[1]; me = bpy.data.meshes.new(name); me.vertices.add(len(V)); me.vertices.foreach_set('co', V.astype(np.float32).ravel()); me.loops.add(Q.size); me.loops.foreach_set('vertex_index', Q.astype(np.int32).ravel()); me.polygons.add(len(Q)); me.polygons.foreach_set('loop_start', np.arange(0, Q.size, n, dtype=np.int32)); me.polygons.foreach_set('loop_total', np.full(len(Q), n, np.int32)); me.polygons.foreach_set('use_smooth', np.ones(len(Q), bool)); me.update(calc_edges=True)
    if col is not None: me.attributes.new('col', 'FLOAT_COLOR', 'POINT').data.foreach_set('color', np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    if g is not None: me.attributes.new('g', 'FLOAT', 'POINT').data.foreach_set('value', g.astype(np.float32))
    if uv is not None: me.attributes.new('uvp', 'FLOAT_VECTOR', 'POINT').data.foreach_set('vector', np.c_[uv, np.zeros(len(uv))].astype(np.float32).ravel())
    me.materials.append(material); o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); return o

import gc
Z = np.load(OUT + sys.argv[1] + '.npz'); parts = sorted({k.split('|')[0] for k in Z.files if '|' in k}); get = lambda k, a: Z[f'{k}|{a}'] if f'{k}|{a}' in Z.files else None
for k in parts:
    kind = str(get(k, 'mat'))
    if kind == 'fur':
        X, c = get(k, 'X'), get(k, 'col'); hc = bpy.data.hair_curves.new('fur'); hc.add_curves([X.shape[1]] * len(X)); hc.attributes['position'].data.foreach_set('vector', X.ravel()); z = np.linspace(1, .25, X.shape[1]); hc.attributes.new('radius', 'FLOAT', 'POINT').data.foreach_set('value', (get(k, 'rad')[:, None] * z).astype(np.float32).ravel()); hc.attributes.new('col', 'FLOAT_COLOR', 'CURVE').data.foreach_set('color', np.c_[c, np.ones(len(c))].astype(np.float32).ravel()); hc.materials.append(mat('fur')); sc.collection.objects.link(bpy.data.objects.new('fur', hc)); continue
    s, gg = get(k, 's'), get(k, 'glow'); hot = np.exp(-((s - pulse) / .13) ** 2) if kind in ('skin', 'char') else 0 * s
    lvl = glow * (F('mouth', 1.) if kind == 'flesh' else F('seam', 1.) if kind in ('skin', 'char') else 1); g = np.clip(gg * (.62 * lvl + 1.0 * hot * F('beat', 1.)) + (.10 * hot if kind == 'char' and k != 'claws' else 0), 0, 1.4) if kind != 'wing' else np.full(len(s), F('root', .45 * glow))
    mesh(k, get(k, 'V'), get(k, 'Q'), wing_mat(k.replace('wing_', '')) if kind == 'wing' else mat(kind), get(k, 'col'), g, get(k, 'uv'))
if not flat:
    V, Q, C = S.ground(); mesh('ground', V, Q, mat('ground'), C); V, Q, C, spots = S.stubble(); mesh('stubble', V, Q, mat('grass'), C); V, Q, C = S.ridges(); mesh('hills', V, Q, mat('hill'))
    if 'pull' in A or 'fire' in A: cloud('flames', *S.flames(spots[int(F('skip', 0)):], Z['mouths'], F('pull', 0), F('tail', 0)), True)
    if 'ash' in A: K = get('collar', 'V').mean(0); cloud('ash', *S.ash(K, F('ash', 1)), False)
if 'man' in A: V, Q = S.person(); a = 25 * np.pi / 180; V = V @ np.array([[np.cos(a), np.sin(a), 0], [-np.sin(a), np.cos(a), 0], [0, 0, 1]]); x, y = F('manx', 2.05), F('many', -.35); mesh('man', V + [x, y, 0 if flat else float(S.height(np.array([x]), np.array([y]))[0][0])], Q, mat('grey'))

if 'seamlight' in A:            # asleep: a banked ember inside the bud, leaking out through the crack between the wings
    K = get('collar', 'V').mean(0)
    for dz, e in ((.55, 1.), (1.0, .5), (-.45, .7)): L = bpy.data.lights.new('in', 'POINT'); L.energy = F('seamlight', 6) * e; L.color = (1, .06, .13); L.shadow_soft_size = .05; o = bpy.data.objects.new('in', L); sc.collection.objects.link(o); o.location = Vector(K) + Vector((0, -.12, dz))
# ------------------------------------------------------------------ camera, dusk light
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = lens; cam.clip_start = .02; a, e = np.radians(az), np.radians(el); d = Vector((np.cos(e) * np.cos(a), np.cos(e) * np.sin(a), np.sin(e))); t = Vector(tgt); co.location = t + d * dist; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler()
sc.render.engine = 'CYCLES'; c = sc.cycles; c.device = 'CPU'; c.samples = spp; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; sc.render.threads_mode = 'FIXED'; sc.render.threads = 1; sc.render.resolution_x, sc.render.resolution_y = w, h
c.max_bounces = 6; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.transmission_bounces = 3; c.transparent_max_bounces = 14; c.volume_bounces = 1; c.volume_step_rate = F('step', 1.); c.sample_clamp_indirect = 4; c.debug_use_compact_bvh = True; c.use_auto_tile = False; c.denoising_prefilter = 'FAST'; sc.render.use_persistent_data = False; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; nt = wd.node_tree; bg = nt.nodes['Background']
if flat:
    for m in bpy.data.materials: m.use_nodes = True; m.node_tree.links.clear(); b = m.node_tree.nodes.new('ShaderNodeEmission'); b.inputs[0].default_value = (0, 0, 0, 1); m.node_tree.links.new(b.outputs[0], [n for n in m.node_tree.nodes if n.type == 'OUTPUT_MATERIAL'][0].inputs[0])
    bg.inputs[0].default_value = (1, 1, 1, 1); c.samples = 8; c.use_denoising = False; sc.view_settings.view_transform = 'Standard'
else:
    # dusk sky painted by height: smoky rose at the horizon, slate violet above. No orange.
    tc = nt.nodes.new('ShaderNodeTexCoord'); sx = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'], sx.inputs[0]); mp = nt.nodes.new('ShaderNodeMath'); mp.operation = 'MULTIPLY_ADD'; mp.inputs[1].default_value = 1.; mp.inputs[2].default_value = .10; nt.links.new(sx.outputs[2], mp.inputs[0]); nt.links.new(mp.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], bg.inputs[0]); el_ = rp.color_ramp.elements
    el_[0].position, el_[0].color = .04, (.115, .085, .098, 1); el_[1].position, el_[1].color = 1, (.030, .036, .070, 1)
    for p, cc in ((.10, (.40, .235, .245, 1)), (.17, (.30, .20, .235, 1)), (.34, (.125, .115, .175, 1))): x = el_.new(p); x.color = cc
    bg.inputs[1].default_value = F('sky', .85)
    def lamp(pos, energy, size, col): L = bpy.data.lights.new('l', 'AREA'); L.energy = energy; L.size = size; L.color = col; o = bpy.data.objects.new('l', L); sc.collection.objects.link(o); v = Vector(pos); o.location = v; o.rotation_euler = (Vector((0, 0, 1.6)) - v).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = False
    k = F('light', 1.); lamp((-3.6, 5.2, 2.6), 620 * k, 1.6, (1, .78, .78)); lamp((4.2, 3.6, 4.2), 260 * k, 1.4, (.72, .78, 1)); lamp((-4.2, -5.4, 4.6), 300 * k, 2.6, (.86, .88, 1)); lamp((4.6, -4.2, 1.6), 70 * k, 3.0, (1, .86, .86))
    L = bpy.data.lights.new('sun', 'SUN'); L.energy = .55 * k; L.angle = .3; L.color = (.95, .84, .90); o = bpy.data.objects.new('sun', L); sc.collection.objects.link(o); o.rotation_euler = (1.05, 0, 2.6)          # last daylight, low behind the hills, so the far ground is not black
    sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = F('ev', .35)
gc.collect(); print('MB before render', __import__('resource').getrusage(0).ru_maxrss // 1024); sc.render.filepath = OUT + sys.argv[2]; bpy.ops.render.render(write_still=True); print('seconds', round(time.time() - T0), 'peak MB', __import__('resource').getrusage(0).ru_maxrss // 1024)
