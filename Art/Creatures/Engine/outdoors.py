"""
outdoors.py  -  a patch of forest floor in real sunlight, so things are judged where they will live and not in an empty grey room.
Sky and sun, bumpy soil, fallen leaves, twigs, pebbles, moss tufts, and trees far behind, out of focus like in a photo.
"""
from studio import *
def ground_z(x, y, amp=1.):
    P = np.stack([np.asarray(x, float), np.asarray(y, float), 0 * np.asarray(x, float)], -1).reshape(-1, 3); z = .030 * noise(P, .22, 31, 3) + .010 * noise(P, 1.3, 32, 4); r = np.hypot(P[:, 0], P[:, 1]); return (z * amp * ss(.0, 2.2, r)).reshape(np.shape(x))      # flat in the middle, so feet stand properly
def scatter(name, V_, F_, C_, at, rot, size, tint, m):
    """Many copies of one small thing as a single light mesh."""
    n, k = len(at), len(V_); W = np.einsum("nij,kj->nki", rot, V_) * np.asarray(size)[:, None, None] + at[:, None]; F = (F_[None] + (np.arange(n) * k)[:, None, None]).reshape(-1, F_.shape[1]); c = np.clip(C_[None] * tint[:, None], 0, 1); return add(name, W.reshape(-1, 3), F, m, c.reshape(-1, 3))
def spin(n, rg, tilt=.35):
    a = rg.uniform(0, 2 * np.pi, n); t = rg.normal(0, tilt, (n, 2)); out = np.empty((n, 3, 3))
    for i in range(n): out[i] = np.array(Matrix.Rotation(t[i, 0], 3, "X") @ Matrix.Rotation(t[i, 1], 3, "Y") @ Matrix.Rotation(a[i], 3, "Z"))
    return out
def set_outdoors(seed=1, radius=9., sun=(47, 318), strength=1., litter=15000, grass=60000, amp=1., lite=False, ash=False):
    """lite = a small version for Blender files: same light and ground, fewer leaves, no far forest."""
    if lite: litter, grass = 2600, min(grass, 14000)
    S = bpy.context.scene; rg = np.random.default_rng(seed); w = bpy.data.worlds.new("Sky"); S.world = w; w.use_nodes = True; T = w.node_tree; bg = T.nodes["Background"]; sk = T.nodes.new("ShaderNodeTexSky")
    try: sk.sky_type = "MULTIPLE_SCATTERING"
    except Exception: sk.sky_type = "NISHITA"
    sk.sun_disc = False; sk.sun_elevation = np.radians(sun[0]); sk.sun_rotation = np.radians(sun[1]); T.links.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .20 * strength
    l = bpy.data.lights.new("Sun", "SUN"); l.energy = 5.2 * strength; l.angle = np.radians(1.2); l.color = (1, .92, .80); q = bpy.data.objects.new("Sun", l); S.collection.objects.link(q); el, az = np.radians(sun[0]), np.radians(sun[1]); d = V((np.cos(el) * np.sin(az), np.cos(el) * np.cos(az), np.sin(el))); q.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    # soil
    n = 420; u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.6 * radius; X, Y = np.meshgrid(u, u, indexing="ij"); Z = ground_z(X, Y, amp); P = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(n * n).reshape(n, n); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); a, b, c = noise(P, .5, 41), noise(P, 3, 42), noise(P, 14, 43); col = mixc((.050, .030, .017), (.115, .075, .045), np.clip(.5 + .4 * a + .3 * b + .2 * c, 0, 1)); moss = ss(.15, .55, a + .4 * b); col = mixc(col, (.045, .070, .016), moss * .75); col = mixc(col, mixc((.045, .043, .042), (.150, .146, .140), np.clip(.5 + .5 * a + .35 * b + .25 * c, 0, 1)), ss(-.9, -.3, a + .3 * b)) if ash else col; litter, grass = (litter // 4, 0) if ash else (litter, grass)          # ash = a floor under grey volcanic ash
    m = mat("Soil", rough=.92, attr="Col", bump=1., scale=26, spec=.25); add("Soil", P, F, m, col)
    # fallen leaves: curled, brown to straw, a few still green
    L, Fl, (uu, vv) = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), 1., .28, .7, (.8, .75), .10, 12, 7, 3, .25); lc = mixc((1, 1, 1), (.55, .5, .45), np.exp(-(vv / .10) ** 2)); r = radius * rg.random(litter) ** .62; a = rg.uniform(0, 2 * np.pi, litter); at = np.c_[r * np.cos(a), r * np.sin(a), np.zeros(litter)]; at[:, 2] = ground_z(at[:, 0], at[:, 1], amp) + .004; pal = A([(.20, .105, .045), (.13, .062, .028), (.30, .19, .085), (.085, .048, .028), (.15, .16, .045)]); ti = pal[rg.choice(5, litter, p=(.33, .27, .17, .17, .06))] * rg.uniform(.6, 1.25, (litter, 1)); ti = ti * (.30 if ash else 1); lm = mat("DeadLeaf", rough=.75, attr="Col", sss=0.); scatter("Litter", L, Fl, lc, at, spin(litter, rg), rg.uniform(.035, .105, litter), ti, lm)
    # twigs and pebbles
    k = 260; tw, tf = tube(spline([(0, -.5, 0), (.03, -.1, .02), (-.02, .2, .01), (.02, .5, .03)], 9), np.linspace(.018, .008, 9), 6); r = radius * rg.random(k) ** .6; a = rg.uniform(0, 7, k); at = np.c_[r * np.cos(a), r * np.sin(a), 0 * r]; at[:, 2] = ground_z(at[:, 0], at[:, 1], amp) + .006; scatter("Twigs", tw, tf, np.ones((len(tw), 3)), at, spin(k, rg, .08), rg.uniform(.10, .42, k), A([.085, .055, .035]) * rg.uniform(.6, 1.4, (k, 1)), mat("Twig", rough=.85, attr="Col"))
    c = Clay(); c.ball("b", (0, 0, 0), (.9, .7, .5), mirror=0); pv, pf = c.skin((-1.2,) * 3, (1.2,) * 3, .16); pv = pv * (1 + .16 * noise(pv, .5, 77)[:, None]); k = 420; r = radius * rg.random(k) ** .6; a = rg.uniform(0, 7, k); at = np.c_[r * np.cos(a), r * np.sin(a), 0 * r]; at[:, 2] = ground_z(at[:, 0], at[:, 1], amp); scatter("Pebbles", pv, pf, np.ones((len(pv), 3)), at, spin(k, rg, .5), .006 + .022 * rg.random(k) ** 3, A([.15, .14, .125]) * rg.uniform(.5, 1.4, (k, 1)), mat("Pebble", rough=.8, attr="Col", bump=.5, scale=90))
    # short grass and moss tufts, in patches
    if grass:
        p = Pelt(); k = grass; ce = rg.normal(0, radius * .42, (190, 2)); ce = ce[np.hypot(*ce.T) > .55]; j = rg.integers(0, len(ce), k); xy = ce[j] + rg.normal(0, .10, (k, 2)) * rg.uniform(.4, 2.2, (len(ce), 1))[j]; at = np.c_[xy, ground_z(xy[:, 0], xy[:, 1], amp)]; N = np.tile((0, 0, 1.), (k, 1)); p.grow(at, N, rg.normal(0, 1, (k, 3)), rg.uniform(.03, .13, len(ce))[j], mixc((.050, .090, .016), (.17, .19, .055), rg.random(k)), .0016, lift=1.3, curl=.14, droop=.45, clump=0, rng=rg); p.make(mat("Blade", rough=.55, attr="Col"))
    # the forest behind: soft tall shapes with gaps of sky, meant to be out of focus
    if not lite:
        k = 90; a = rg.uniform(0, 2 * np.pi, k); r = rg.uniform(13, 24, k); T_ = []
        for i in range(k): h = rg.uniform(7, 13); T_.append(tube(spline([(r[i] * np.cos(a[i]) + o_ * rg.normal(0, .25), r[i] * np.sin(a[i]) + o_ * rg.normal(0, .25), h * o_ - .3) for o_ in (0, .3, .65, 1)], 12), np.linspace(rg.uniform(.14, .45), .10, 12), 9))
        add("FarTrunks", *join(T_), mat("Bark", (.055, .042, .030), .9)); L, Fl, _ = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), 1., .26, .5, (.8, .75), 0, 6, 3, 3, .3); k = 170000; a = rg.uniform(0, 2 * np.pi, k); r = rg.uniform(12.5, 30, k); z = np.where(rg.random(k) < .45, rg.random(k) ** 1.6 * 4.0, rg.uniform(2.5, 15, k)); at = np.c_[r * np.cos(a), r * np.sin(a), z]; scatter("FarLeaves", L, Fl, np.ones((len(L), 3)), at, spin(k, rg, 1.), rg.uniform(.18, .55, k), mixc(mixc((.030, .062, .014), (.125, .175, .035), rg.random(k) ** 1.5), (.20, .25, .21), np.clip((r - 12) / 24, 0, 1) * .75), mat("FarLeaf", rough=.5, attr="Col")); far = mat("Under", (.020, .024, .012), 1.); fv, ff = A([(-60, -60, -.35), (60, -60, -.35), (60, 60, -.35), (-60, 60, -.35)]), A([[0, 1, 2, 3]]); add("Under", fv, ff, far)
    for nm in ("DeadLeaf", "FarLeaf", "Blade"):
        for M in [x for x in bpy.data.materials if x.name.startswith(nm)]: through(M, .35)
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.cycles.max_bounces = 6; S.cycles.transparent_max_bounces = 16; S.cycles.sample_clamp_indirect = 4; S.render.use_persistent_data = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = .05 if lite else .85
def through(M, amount=.4, tint=(1.3, 1.5, .55)):
    """Lets sunlight shine through thin things such as leaves."""
    T = M.node_tree; b = T.nodes["Principled BSDF"]; t = T.nodes.new("ShaderNodeBsdfTranslucent"); mx = T.nodes.new("ShaderNodeMixShader"); mx.inputs[0].default_value = amount; g = T.nodes.new("ShaderNodeMixRGB"); g.blend_type = "MULTIPLY"; g.inputs[0].default_value = 1; g.inputs[2].default_value = (*tint, 1); L = b.inputs["Base Color"].links
    if L: T.links.new(L[0].from_socket, g.inputs[1])
    else: g.inputs[1].default_value = b.inputs["Base Color"].default_value
    T.links.new(g.outputs[0], t.inputs[0]); o = T.nodes["Material Output"]; s = o.inputs[0].links[0].from_socket; T.links.new(s, mx.inputs[1]); T.links.new(t.outputs[0], mx.inputs[2]); T.links.new(mx.outputs[0], o.inputs[0]); return M
def photo(path, at, to, lens=70, size=(1200, 900), spp=32, fstop=4., focus=None, take=True):
    """Puts the camera in place and takes the picture. take=False only puts the camera there, for the Blender file."""
    S = bpy.context.scene; cam = bpy.data.objects.get("Cam") or bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    if cam.name not in S.collection.objects: S.collection.objects.link(cam)
    S.camera = cam; cam.location = at; c = cam.data; c.lens = lens; c.clip_end = 300; cam.rotation_euler = (V(to) - V(at)).to_track_quat("-Z", "Y").to_euler(); c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = (V(focus if focus is not None else to) - V(at)).length; S.cycles.samples = spp; S.render.resolution_x, S.render.resolution_y = size; S.render.resolution_percentage = 100
    if take: S.render.filepath = path; bpy.ops.render.render(write_still=True); print("photo", path, flush=True)
def ready():
    """The file opens painted and lit, looking through the camera's side, with no clutter."""
    for s in bpy.data.screens:
        for a in s.areas:
            if a.type == "VIEW_3D": a.spaces[0].region_3d.view_perspective = "CAMERA" if bpy.context.scene.camera else "PERSP"; sh = a.spaces[0].shading; sh.type = "MATERIAL"; sh.use_scene_lights = sh.use_scene_world = True; a.spaces[0].overlay.show_overlays = False
