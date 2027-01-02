"""
frost.py  -  the Frost: a snowy ledge in cold light, so that everything from this biome is judged where it lives.
Deep wind-blown snow over dark slate, holes where something warm has melted it, boulders wearing snow, ice walls fading into pale blue mist, and snowflakes.
Use: set_frost(seed, melt=[(x, y, radius), ...]) then build the plant on slate_z(x, y).
"""
from outdoors import *
MIST = (.34, .48, .64)
def grid(n, m, closed=False):
    i = np.arange(n * m).reshape(n, m)
    if closed: j = np.roll(i, -1, 1); return np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def merge(L):
    V_, F_, n = [], [], 0
    for q in L: V_.append(q[0]); F_.append(np.asarray(q[1]) + n); n += len(q[0])
    return np.concatenate(V_), np.concatenate(F_), np.concatenate([q[2] for q in L])
class Nodes:
    """Short way to wire up node trees: N.m = maths, N.n = any node, numbers or sockets as inputs."""
    def __init__(o, T): o.T = T
    def n(o, kind, *a, out=0, **k):
        q = o.T.nodes.new(kind); [setattr(q, x, y) for x, y in k.items()]
        for i, x in enumerate(a):
            if x is None: continue
            if hasattr(x, "links"): o.T.links.new(x, q.inputs[i])
            else: q.inputs[i].default_value = x
        return q.outputs[out]
    def m(o, op, *a): return o.n("ShaderNodeMath", *a, operation=op)
def _p(x, y): x, y = np.broadcast_arrays(np.asarray(x, float), np.asarray(y, float)); return np.stack([x, y, 0 * x], -1).reshape(-1, 3), x.shape
def slate_z(x, y): P, s = _p(x, y); return (.05 * noise(P, .30, 61, 3) + .018 * noise(P, 2.1, 62, 4) * ss(0, .5, np.hypot(P[:, 0], P[:, 1]))).reshape(s)
def melted(x, y, melt):
    """0 where the ground is bare, 1 under full snow. The edge wanders."""
    P, s = _p(x, y); w = np.ones(len(P)); wob = 1 + .16 * noise(P, 1.1, 63, 3) + .05 * noise(P, 5, 64, 2)
    for a, b, r in melt: w = np.minimum(w, np.clip((np.hypot(P[:, 0] - a, P[:, 1] - b) * wob - r) / (.30 * r), 0, 1))
    return np.sqrt(1 - (1 - w) ** 2).reshape(s)                                        # a round lip, like real snow
def snow_z(x, y, melt, deep=.15):
    P, s = _p(x, y); w = melted(x, y, melt).ravel(); rip = np.sin(P[:, 0] * 9 + P[:, 1] * 2.5 + 2.2 * noise(P, .55, 65, 2)); h = deep * (1 + .30 * noise(P, .35, 66, 3)) + .30 * ss(1.2, 6, P[:, 1]) * (1 + .5 * noise(P, .16, 67, 3)) + .010 * rip * (.5 + .5 * noise(P, .5, 68, 2)) + .004 * noise(P, 7, 69, 3)
    return (slate_z(x, y).ravel() * (.4 + .6 * (1 - w)) + w * h - .05 * (w <= 0)).reshape(s)
def rock(seed, n=130):
    """A split slate boulder: layered, with broken steps. About 1 across."""
    g = np.random.default_rng(seed); v, f = ball_mesh((0, 0, 0), 1., (.2, .1, 1), n, 0, .4)[:2]; d = v.copy(); q = A([1., g.uniform(.6, .9), g.uniform(.5, .75)])
    for _ in range(9): a = unit(g.normal(0, 1, 3)); c = g.uniform(.55, .85); over = np.clip(v @ a - c, 0, None); v = v - a * (over * .92)[:, None]      # flat broken faces
    t = A([.25, .1, 1.]); t = t / np.linalg.norm(t); h = (v @ t) * 9 + 1.2 * noise(v, .5, seed, 3); step = np.floor(h) + ss(.0, .25, h % 1); v = v + d * ((.030 * np.sin(step * 2.3 + seed) + .05 * noise(d, .8, seed + 1, 5) + .012 * noise(d, 6, seed + 2, 3)))[:, None]; v = v * q
    a, b = noise(d, 1.1, seed + 3, 4), noise(d, 8, seed + 4, 3); c = mixc((.030, .036, .045), (.125, .135, .150), np.clip(.45 + .45 * a + .3 * b, 0, 1)); c = mixc(c, (.10, .082, .066), ss(.2, .8, noise(d, .7, seed + 5, 3)) * .5); c = mixc(c, (.20, .22, .17), ss(.45, .7, noise(d, 3.2, seed + 6, 4)) * .7); return v, f, c
def capped(v, f, thick=.10):
    """The snow lying on top of a shape: the faces that look up, lifted and rounded off at the rim."""
    N = vnorm(v, f); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; up = ss(.20, .75, N[:, 2] + .12 * noise(v, 1.6, 9, 3)); w = np.sqrt(up); return v + (A([0, 0, 1.]) * .7 + N * .4) * (thick * w * (1 + .25 * noise(v, 1.2, 10, 3)))[:, None] - N * (.06 * (1 - w))[:, None], f      # where it does not look up, the snow sinks into the rock, so its edge is soft
def snow_mat():
    m = mat("Snow", (.80, .86, .93), .62, sss=.35, spec=.35); T = m.node_tree; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.03, .045, .07); I["Subsurface Scale"].default_value = .6 if "Subsurface Scale" in I else 0; N = Nodes(T); tc = N.n("ShaderNodeTexCoord", out=3); a = N.n("ShaderNodeTexNoise", tc); a.node.inputs["Scale"].default_value = 260; a.node.inputs["Detail"].default_value = 3; b = N.n("ShaderNodeTexNoise", tc); b.node.inputs["Scale"].default_value = 28; b.node.inputs["Detail"].default_value = 5; u = T.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .35; u.inputs["Distance"].default_value = .006; T.links.new(N.m("ADD", N.m("MULTIPLY", a, .5), b), u.inputs["Height"]); T.links.new(u.outputs[0], I["Normal"])
    vo = N.n("ShaderNodeTexVoronoi", tc, out=1); vo.node.inputs["Scale"].default_value = 420; sp = T.nodes.new("ShaderNodeSeparateColor"); T.links.new(vo, sp.inputs[0]); T.links.new(N.m("SUBTRACT", .66, N.m("MULTIPLY", N.m("GREATER_THAN", sp.outputs[0], .965), .55)), I["Roughness"]); return m      # a few grains flash like glass
def haze(m, start=3., k=.055):
    """Distance turns everything into the mist colour."""
    if not m or m.get("mist") or not m.use_nodes: return
    T = m.node_tree; ou = T.nodes.get("Material Output")
    if not ou or not ou.inputs[0].links: return
    m["mist"] = 1; N = Nodes(T); src = ou.inputs[0].links[0].from_socket; d = N.n("ShaderNodeCameraData", out=2); f = N.m("SUBTRACT", 1., N.m("EXPONENT", N.m("MULTIPLY", N.m("MAXIMUM", N.m("SUBTRACT", d, start), 0.), -k))); e = N.n("ShaderNodeEmission", (*MIST, 1), 1.); x = N.n("ShaderNodeMixShader", f, src, e); T.links.new(x, ou.inputs[0])
def flakes(S, n, LOOP, seed=5):
    """Snow that drifts down and sideways for ever, in step with the film."""
    g = np.random.default_rng(seed); P = np.c_[g.uniform(-3, 3, n), g.uniform(-2.2, 5, n), g.uniform(0, 3, n)]; me = bpy.data.meshes.new("Flakes"); me.vertices.add(n); me.vertices.foreach_set("co", P.astype(np.float32).ravel()); me.attributes.new("Size", "FLOAT", "POINT").data.foreach_set("value", (g.uniform(.5, 1.6, n) ** 1.5).astype(np.float32)); o = bpy.data.objects.new("Flakes", me); S.collection.objects.link(o)
    v, f = ball_mesh((0, 0, 0), .0034, (1, 0, 0), 7, 0, .4)[:2]; fl = add("Flake", v * (1, .8, .55), f, mat("Flake", (.86, .91, .97), .6, glow=(.8, .9, 1., .25))); S.collection.objects.unlink(fl); T = bpy.data.node_groups.new("Flakes", "GeometryNodeTree"); [T.interface.new_socket("Geometry", in_out=q, socket_type="NodeSocketGeometry") for q in ("INPUT", "OUTPUT")]; N = Nodes(T); gi, go = T.nodes.new("NodeGroupInput"), T.nodes.new("NodeGroupOutput"); sx = T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(N.n("GeometryNodeInputPosition"), sx.inputs[0]); t = N.m("MULTIPLY", N.n("GeometryNodeInputSceneTime", out=1), 3. * 2 / LOOP); z = N.m("FLOORED_MODULO", N.m("SUBTRACT", sx.outputs[2], t), 3.); ph = N.m("MULTIPLY", sx.outputs[0], 40.); x = N.m("ADD", N.m("ADD", sx.outputs[0], N.m("MULTIPLY", z, -.22)), N.m("MULTIPLY", N.m("SINE", N.m("ADD", N.m("MULTIPLY", z, 5.), ph)), .05)); sp = N.n("GeometryNodeSetPosition"); T.links.new(gi.outputs[0], sp.node.inputs[0]); T.links.new(N.n("ShaderNodeCombineXYZ", x, sx.outputs[1], z), sp.node.inputs["Position"]); oi = T.nodes.new("GeometryNodeObjectInfo"); oi.inputs[0].default_value = fl; ip = T.nodes.new("GeometryNodeInstanceOnPoints"); at = N.n("GeometryNodeInputNamedAttribute", "Size", data_type="FLOAT"); T.links.new(sp, ip.inputs[0]); T.links.new(oi.outputs["Geometry"], ip.inputs["Instance"]); T.links.new(at, ip.inputs["Scale"]); T.links.new(ip.outputs[0], go.inputs[0]); o.modifiers.new("Flakes", "NODES").node_group = T; return o
def ice_wall(seed, x0, x1, y, H):
    """A frozen cliff far behind: pillars of old ice with blue hollows, snow on its shelves."""
    X, Z = np.meshgrid(np.linspace(x0, x1, 300), np.linspace(-1, 1, 180), indexing="ij"); P = np.stack([X, 0 * X, Z * H], -1).reshape(-1, 3); n1, n2, n3 = noise(P * (1, 1, .25), .22, seed, 4), noise(P * (1, 1, .07), .55, seed + 1, 3), noise(P, .30, seed + 2, 4); top = H * (.62 + .30 * noise(P * (1, 0, 0), .07, seed + 3, 3)); z = (Z.ravel() * .5 + .5) * top; shelf = np.sin(z * 1.9 + 2 * n3); dep = 1.6 * n1 + 1.3 * np.abs(n2) + .14 * shelf; v = np.stack([X.ravel(), y - dep * 1.0 + .12 * z, z - .6], 1); f = grid(300, 180); f = f if vnorm(v, f)[:, 1].mean() < 0 else f[:, ::-1]; up = ss(.25, .6, vnorm(v, f)[:, 2] + .12 * n3); c = mixc((.10, .25, .36), (.42, .60, .70), np.clip(.5 + .6 * n1 + .3 * n2, 0, 1)); c = mixc(c, (.060, .072, .088), ss(.15, .5, n1 + .3 * n2) * .85); return v, f, mixc(c, (.80, .87, .93), up)
def set_frost(seed=1, melt=(), sun=(16, 312), lite=False, LOOP=240, rocks=((-1.5, 1.5, .55), (1.75, 2.1, .8), (-2.9, 3.4, 1.2), (.5, 4.6, 1.0), (1.35, -.35, .16), (-1.15, -.5, .12)), n_flakes=900):
    S = bpy.context.scene; W = bpy.data.worlds.new("FrostSky"); S.world = W; W.use_nodes = True; T = W.node_tree; T.nodes.clear(); N = Nodes(T); ou, bg = T.nodes.new("ShaderNodeOutputWorld"), T.nodes.new("ShaderNodeBackground"); tc = T.nodes.new("ShaderNodeTexCoord"); sx = T.nodes.new("ShaderNodeSeparateXYZ"); T.links.new(tc.outputs["Generated"], sx.inputs[0]); mx = N.n("ShaderNodeMixRGB", N.n("ShaderNodeMapRange", sx.outputs[2], .0, .7, 0., 1.), (*MIST, 1), (.26, .44, .68, 1)); T.links.new(mx, bg.inputs[0]); bg.inputs[1].default_value = .85; T.links.new(bg.outputs[0], ou.inputs[0])
    l = bpy.data.lights.new("Sun", "SUN"); l.energy = 6.8; l.angle = np.radians(1.6); l.color = (1., .93, .84); q = bpy.data.objects.new("Sun", l); S.collection.objects.link(q); el, az = np.radians(sun[0]), np.radians(sun[1]); q.rotation_euler = V((np.cos(el) * np.sin(az), np.cos(el) * np.cos(az), np.sin(el))).to_track_quat("Z", "Y").to_euler()
    fl_ = bpy.data.lights.new("SnowBounce", "AREA"); fl_.energy = 16; fl_.size = 3.; fl_.color = (.80, .90, 1.); q = bpy.data.objects.new("SnowBounce", fl_); S.collection.objects.link(q); q.location = (1.4, -3.2, 1.7); q.rotation_euler = (V((0, 0, .3)) - q.location).to_track_quat("-Z", "Y").to_euler(); q.visible_camera = False      # light thrown back from the snow behind the camera
    n = 560 if not lite else 300; u = np.linspace(-1, 1, n); u = np.sign(u) * np.abs(u) ** 1.7 * 9; X, Y = np.meshgrid(u, u, indexing="ij"); sm = snow_mat(); zs = snow_z(X, Y, melt); v = np.stack([X, Y, zs], -1).reshape(-1, 3); add("Snow", v, grid(n, n), sm)
    for a, b, r in melt:                                                                  # wet slate, gravel and a little moss in the melted ring
        k = 260; u = np.linspace(-1, 1, k) * r * 1.7; X, Y = np.meshgrid(u + a, u + b, indexing="ij"); z = slate_z(X, Y); v = np.stack([X, Y, z], -1).reshape(-1, 3); n1, n2, n3 = noise(v, 1.4, 71, 4), noise(v, 9, 72, 3), noise(v, 30, 73, 2); v[:, 2] += .006 * n2 + .002 * n3; c = mixc((.016, .018, .021), (.070, .068, .066), np.clip(.45 + .4 * n1 + .35 * n2, 0, 1)); c = mixc(c, (.030, .048, .016), ss(.1, .5, n1 + .4 * n2) * .8); add("Slate", v, grid(k, k), mat("WetSlate", rough=.30, attr="Col", bump=.5, scale=70, coat=.35), c)
        rg = np.random.default_rng(seed + 5); pv, pf, pc = rock(3, 11); m = int(1400 * r / .6); rr = r * 1.25 * np.sqrt(rg.random(m)); an = rg.uniform(0, 7, m); at = np.c_[a + rr * np.cos(an), b + rr * np.sin(an), 0 * rr]; at[:, 2] = slate_z(at[:, 0], at[:, 1]); scatter("Gravel", pv, pf, np.ones((len(pv), 3)), at, spin(m, rg, .6), .004 + .020 * rg.random(m) ** 3, A([.075, .082, .092]) * rg.uniform(.4, 1.9, (m, 1)), mat("Gravel", rough=.38, attr="Col", bump=.3, scale=120, coat=.3))
    rm = mat("FrostRock", rough=.72, attr="Col", bump=.6, scale=34); g = np.random.default_rng(seed + 9); R_, C_ = [], []
    for i, (a, b, s) in enumerate(rocks): v, f, c = rock(seed * 10 + i, 130 if not lite else 70); M = np.array(Matrix.Rotation(g.uniform(0, 6), 3, "Z")); v = v @ M.T * s + A([a, b, float(snow_z(a, b, melt)) + s * .18]); R_.append((v, f, c)); cv, cf = capped(v, f, .17 * s ** .8); C_.append((cv, cf, 0 * cv))
    add("Rocks", *merge(R_)[:2], rm, merge(R_)[2]); add("RockSnow", *merge(C_)[:2], sm)
    for i, (y, H, a) in enumerate(((11, 7, -16), (19, 13, -24), (34, 22, -40))): v, f, c = ice_wall(seed + 20 + i, a, -a, y, H); w_ = add("IceWall%d" % i, v, f, mat("OldIce", rough=.72, attr="Col", spec=.25), c); w_.visible_shadow = False
    flakes(S, n_flakes if not lite else n_flakes // 2, LOOP)
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.use_denoising = True; S.cycles.max_bounces = 7; S.cycles.transparent_max_bounces = 20; S.cycles.sample_clamp_indirect = 4; S.render.use_persistent_data = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"; S.view_settings.exposure = -.28; S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30
    [haze(m) for m in bpy.data.materials]; return S
