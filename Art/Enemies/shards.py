"""
shards.py  -  the Shards: a flock of broken stone that saws at a taut rope.   (common swift + knapped flint + rattlesnake)
Each wing is one flint blade, chipped along both edges like a stone knife. The tail is a stack of loose stone rings, and that is the rattle you hear before they arrive.
How to beat them: one slash through the flock, or let go of the rope. Alone, one Shard is harmless.
Run: python3 shards.py <picture prefix> <size> <samples> [blend file]
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Creatures/Engine"))
from outdoors import *
def grid(n, m): i = np.arange(n * m).reshape(n, m); return np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4)
def flake(seed, mid, lead, trail, thick, n=190, m=64, pitch=.018):
    """A knapped blade. mid = middle line; lead, trail = how far each edge is from it; every chip is a scoop that starts at the edge and stops at a ridge.
    Returns points, faces and colours. x = along the blade, y = forwards, z = up."""
    g = np.random.default_rng(seed); s = np.linspace(0, 1, n); M = spline(mid, n); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(M, axis=0), axis=1))]; T = np.gradient(M, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.c_[-T[:, 1], T[:, 0], 0 * s]; ld, tr = np.interp(s, *lead), np.interp(s, *trail); k = int(L[-1] / pitch) + 1; out = []; V_ = []
    for e in (0, 1): c = np.linspace(0, L[-1], k) + g.normal(0, pitch * .22, k); r = pitch * g.uniform(.75, 1.5, k); out.append((c, r))
    nick = lambda e: (lambda d: 1 - .085 * np.clip(1 - d / .55, 0, 1) - .03 * g.random(n) * 0)(np.abs(L[:, None] - out[e][0][None]).min(1) / pitch); w = np.linspace(-1, 1, m); w = np.sign(w) * (1 - (1 - np.abs(w)) ** 1.25); a, b = ld * nick(0), tr * nick(1); y = np.where(w[None] > 0, w[None] * a[:, None], w[None] * b[:, None])
    X = np.repeat(L[:, None], m, 1); dl, dt = a[:, None] - y, y + b[:, None]
    for f_ in (0, 1):
        H = np.full((n, m), 9.)
        for e, dd in ((0, dl), (1, dt)):
            c, r = out[e]; j = g.permutation(k); reach = g.uniform(1.8, 4.2, k)
            for i in range(k): q = np.sqrt(((X - c[i]) / (r[i] * 1.15)) ** 2 + (dd / (r[i] * reach[i])) ** 2); h = q ** 1.7 * (.40 + .25 * g.random()) + .022 * np.sin(q * 17) * np.clip(q, 0, 1); H = np.minimum(H, h + .02)
        cap = .80 + .16 * noise(np.stack([X * 9, y * 9, 0 * X + seed], -1).reshape(-1, 3), .7, 5, 3).reshape(n, m); H = np.minimum(H, cap); edge = np.clip(np.minimum(dl, dt) / (np.minimum(a, b)[:, None] + 1e-6), 0, 1) ** .55; z = thick * np.interp(s, [0, .1, .6, 1], [1.1, 1, .6, .15])[:, None] * H * (.25 + .75 * edge) * np.minimum(edge * 9, 1); V_.append((M[:, None] + N[:, None] * y[..., None] + A([0, 0, 1.]) * (z if f_ == 0 else -z)[..., None], H))
    P = np.r_[V_[0][0].reshape(-1, 3), V_[1][0].reshape(-1, 3)]; F = np.r_[grid(n, m)[:, ::-1], grid(n, m) + n * m]; H = np.r_[V_[0][1].ravel(), V_[1][1].ravel()]; q = P * 6 + seed; ed = np.tile((np.minimum(dl, dt) / .016).ravel(), 2); c = mixc((.016, .014, .014), (.060, .051, .042), np.clip(.5 + .55 * noise(q, .5, 7), 0, 1)); band = np.sin(P[:, 0] * 60 + P[:, 1] * 95 + 2.4 * noise(q, .5, 9)); c = mixc(c, (.115, .095, .075), ss(.3, 1, band) * .45); c = mixc(c, (.10, .060, .032), ss(1., .0, ed) * .55); c = mixc(c, (.27, .255, .22), ss(.66, .85, H + .12 * noise(q, 1.6, 11)) * ss(.5, .05, np.tile(np.repeat(s, m), 2)) * .75); return P, F, c
def stones(seed=4):
    """Builds one Shard as three objects: body, left wing, right wing. Origin of each wing is its shoulder."""
    g = np.random.default_rng(seed); flint = mat("Flint", rough=.44, attr="Col", bump=.06, scale=300, sss=.10, coat=.04, spec=.40); rock = mat("ShardStone", rough=.88, attr="Col", bump=.45, scale=330, spec=.3); V_, F_, C_ = [], [], []; rv, rf, rc = [], [], []
    # body: a chipped teardrop
    D = g.normal(size=(46, 3)); D /= np.linalg.norm(D, axis=1, keepdims=True); K = g.uniform(.70, 1.0, 46); R = A([.040, .105, .038]); step = .0026; ax = [np.arange(-a, a, step) for a in (.056, .135, .056)]; G = np.stack(np.meshgrid(*ax, indexing="ij"), -1); P = G.reshape(-1, 3); q = P / (R * np.c_[1 - .35 * ss(0, -.1, P[:, 1]), np.ones(len(P)), 1 - .35 * ss(0, -.1, P[:, 1])]); d = np.maximum(np.linalg.norm(q, axis=1) - 1, (q @ D.T - K).max(1)) * .036 + .0022 * np.abs(noise(P * 9, .7, 3)) + .0008 * noise(P * 30, .7, 4); from skimage.measure import marching_cubes; v, f, _, _ = marching_cubes(d.reshape(G.shape[:3]), 0, spacing=(step,) * 3); v = v + A([a[0] for a in ax]); f = f[:, ::-1]; v = smooth(v, f, 1); c = mixc((.030, .028, .026), (.095, .088, .078), np.clip(.5 + .5 * noise(v * 9, .7, 5), 0, 1)); c = mixc(c, (.19, .18, .155), ss(.35, .8, noise(v * 9, .5, 8)) * .6); c = c * (1 + .3 * noise(v * 30, 1, 9))[:, None]; rv.append(v); rf.append(f); rc.append(c)
    # beak: two flakes that nip like pliers; a pale quartz pit on each side instead of an eye
    for up in (1, -1):
        p, f, c = flake(seed + 20 + up, [(0, 0, 0), (.032, .0, 0), (.066, 0, 0)], ([0, .3, 1], [.021, .017, .0015]), ([0, .3, 1], [.021, .017, .0015]), .0085, 60, 26, .008); rot = np.array(Matrix.Rotation(np.radians(90), 3, "Z")); p = p @ rot.T; p[:, 2] = p[:, 2] + up * .0065 - up * .10 * np.maximum(p[:, 1] - .02, 0); V_.append(p + A([0, .078, .002])); F_.append(f); C_.append(c)
    for sd in (-1, 1): bv, bf, th, ph = ball_mesh((sd * .0185, .074, .010), .0062, (sd, .35, .25), 20); rv.append(bv); rf.append(np.c_[bf[:, :3]]); rc.append(np.tile((.012, .010, .010), (len(bv), 1)));  rf[-1] = np.r_[bf[:, [0, 1, 2]], bf[:, [0, 2, 3]]]
    # tail fork and rattle
    for sd in (-1, 1): p, f, c = flake(seed + 30 + sd, [(0, 0, 0), (.045, .004, 0), (.100, .016, 0)], ([0, .3, 1], [.010, .012, .001]), ([0, .3, 1], [.010, .015, .001]), .0065, 90, 30, .010); rot = np.array(Matrix.Rotation(np.radians(-90 + sd * 22), 3, "Z")); V_.append(p * (1, 1, 1) @ rot.T + A([sd * .008, -.088, .004])); F_.append(f); C_.append(c)
    cord = tube([(0, -.09, -.004), (0, -.15, -.010), (0, -.215, -.022)], .0035, 7); rv.append(cord[0]); rf.append(np.r_[cord[1][:, [0, 1, 2]], cord[1][:, [0, 2, 3]]]); rc.append(np.tile((.045, .022, .018), (len(cord[0]), 1)))
    for i in range(7):
        t = i / 6; rr = .0165 * (1 - .45 * t); a = np.linspace(0, 2 * np.pi, 19)[:-1]; tv, tf = tube(np.c_[np.cos(a), 0 * a, np.sin(a)][list(range(18)) + [0]] * rr * .62, rr * .55, 10); tv = tv * (1, .62, 1); tv = tv * (1 + .10 * noise(tv * 60 + i, .8, 40 + i))[:, None]; tv = tv @ np.array(Matrix.Rotation(g.normal(0, .22), 3, "X") @ Matrix.Rotation(g.normal(0, .22), 3, "Z")).T + A([g.normal(0, .0012), -.112 - .0155 * i, -.007 - .013 * t ** 2]); rv.append(tv); rf.append(np.r_[tf[:, [0, 1, 2]], tf[:, [0, 2, 3]]]); rc.append(mixc((.07, .062, .055), (.19, .175, .15), g.random()) * (1 + .2 * noise(tv * 40, 1, 60 + i))[:, None])
    # dark sinew that holds the wings on, and four hooked toes for gripping a rope
    for sd in (-1, 1):
        for i in range(4): p, f = tube(spline([(sd * .016, .046 - .021 * i, .012 - .006 * (i % 2)), (sd * .034, .046 - .021 * i, .015), (sd * .056, .040 - .018 * i, .003)], 9), np.linspace(.0052, .0028, 9), 7); rv.append(p); rf.append(np.r_[f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); rc.append(np.tile((.050, .020, .018), (len(p), 1)))
        for i in (0, 1): p, f = tube(spline([(sd * .014, .012 - .020 * i, -.026), (sd * .019, .016 - .020 * i, -.044), (sd * .015, .024 - .020 * i, -.052), (sd * .010, .027 - .020 * i, -.046)], 10), np.linspace(.0045, .0008, 10), 7); rv.append(p); rf.append(np.r_[f[:, [0, 1, 2]], f[:, [0, 2, 3]]]); rc.append(np.tile((.060, .052, .047), (len(p), 1)))
    a = add("Shard stone", *join(list(zip(rv, rf))), rock, np.clip(np.concatenate(rc), 0, 1)); V_, F_ = join(list(zip(V_, F_))); b = add("Shard flakes", V_, F_, flint, np.concatenate(C_)); W = []
    for sd in (-1, 1):
        p, f, c = flake(seed + 40 + sd, [(0, 0, 0), (.070, .030, 0), (.170, .036, 0), (.280, -.002, 0), (.375, -.082, 0)], ([0, .12, .35, .7, 1], [.030, .032, .026, .018, .001]), ([0, .12, .35, .7, 1], [.040, .052, .046, .026, .001]), .0290, pitch=.021); p = p * (sd, 1, 1); f = f if sd > 0 else f[:, ::-1]; p[:, 2] += .030 * np.sin(np.clip(np.abs(p[:, 0]) / .375, 0, 1) * np.pi * .8) - .05 * (np.abs(p[:, 0]) / .375) ** 2 * .5; W.append(add("Shard wing " + "RL"[sd > 0], p, f, flint, c))
    return a, b, W
def flock(parts, rope, count=42, frames=120, seed=2):
    """They pour round the rope in a spiral, each at its own height, and every pass draws a wing across it."""
    a, b, W = parts; g = np.random.default_rng(seed); p0, p1 = A(rope[0]), A(rope[1]); ax = unit(p1 - p0); s1 = unit(np.cross(ax, (0, 0, 1))); s2 = np.cross(s1, ax); mid = p0 + (p1 - p0) * .52; out = []; S = bpy.context.scene; col = S.collection
    for i in range(count):
        e = bpy.data.objects.new("Shard %02d" % (i + 1), None); col.objects.link(e); e.empty_display_size = .1; sz = g.uniform(.80, 1.2); e.scale = (sz,) * 3
        for o in (a, b): c = bpy.data.objects.new(o.name, o.data); col.objects.link(c); c.parent = e
        ws = []
        for k, o in enumerate(W): c = bpy.data.objects.new(o.name, o.data); col.objects.link(c); c.parent = e; c.location = ((-1, 1)[k] * .034, .012, .006); ws.append(c)
        ph, sp, r0, h0, h1, hf = g.uniform(0, 2 * np.pi), g.choice((2, 2, 3)), .30 + 1.55 * g.random() ** 1.5, g.normal(0, .55), g.uniform(.15, .55), g.integers(1, 3); ph2 = g.uniform(0, 7)
        def pos(fr): t = 2 * np.pi * fr / frames; r = r0 * (1 + .30 * np.sin(t * hf + ph2)); an = ph + sp * t; return mid + ax * (h0 + h1 * np.sin(t * hf + ph)) + (s1 * np.cos(an) + s2 * np.sin(an)) * r
        e.rotation_mode = "QUATERNION"; last = None
        for fr in range(0, frames + 1, 3):
            p, v, ac = pos(fr), pos(fr + .5) - pos(fr - .5), pos(fr + 2) - 2 * pos(fr) + pos(fr - 2); fw = unit(v); up = unit(A([0, 0, 1.]) * .35 + unit(ac) * .9); rt = unit(np.cross(fw, up)); up = np.cross(rt, fw); q_ = Matrix(np.stack([rt, fw, up], 1).tolist()).to_quaternion()
            if last and last.dot(q_) < 0: q_.negate()
            last = q_.copy(); e.location = p; e.rotation_quaternion = q_; e.keyframe_insert("location", frame=fr + 1); e.keyframe_insert("rotation_quaternion", frame=fr + 1)
        off, per = g.integers(0, 10), g.choice((5, 6, 6, 8))
        for k, w in enumerate(ws):
            sd = (-1, 1)[k]
            for fr in range(0, frames + 1): t = 2 * np.pi * (fr + off) / per; glide = ss(-.2, .4, np.sin(2 * np.pi * fr / frames * 2 + ph)); w.rotation_euler = (.12 * np.cos(t) * glide, -sd * (.55 * np.sin(t) * glide + .10), sd * .10 * np.cos(t) * glide); w.keyframe_insert("rotation_euler", frame=fr + 1)
        out.append(e)
    for o in (a, b, *W): o.hide_render = True; o.hide_set(True)
    S.render.fps = 30; S.frame_start, S.frame_end = 1, frames; return out, mid
def rope(p0, p1, at=.52):
    """A taut three-strand rope, half sawn through: broken fibres stand out where the flock has been working."""
    g = np.random.default_rng(8); p0, p1 = A(p0), A(p1); ax = unit(p1 - p0); L = np.linalg.norm(p1 - p0); s1 = unit(np.cross(ax, (0, 0, 1))); s2 = np.cross(s1, ax); n = 900; t = np.linspace(0, 1, n); T_ = []; hurt = np.exp(-((t - at) / .012) ** 2)
    for k in range(3): an = 2 * np.pi * (k / 3 + t * L / .085); r = .0085 * (1 + .5 * hurt * (k == 1)); T_.append(tube(p0 + ax * (t * L)[:, None] + (s1 * np.cos(an)[:, None] + s2 * np.sin(an)[:, None]) * r[:, None] if False else p0 + ax * (t * L)[:, None] + s1 * (np.cos(an) * r)[:, None] + s2 * (np.sin(an) * r)[:, None], .0092 * (1 - (.72 if k == 1 else .35 if k == 2 else 0) * hurt), 9))
    v, f = join(T_); c = mixc((.20, .155, .100), (.34, .275, .185), np.clip(.5 + .5 * noise(v * 25, 1, 3), 0, 1)); add("Rope", v, f, mat("RopeFibre", rough=.9, attr="Col", bump=.6, scale=300), c); pl = Pelt(); k = 900; u = at + g.normal(0, .010, k); u[:250] = g.uniform(0, 1, 250); an = g.uniform(0, 7, k); d = s1 * np.cos(an)[:, None] + s2 * np.sin(an)[:, None]; ln = np.where(np.arange(k) < 250, .010, g.uniform(.02, .075, k)); pl.grow(p0 + ax * (u * L)[:, None] + d * .015, d, np.sign(g.normal(size=k))[:, None] * ax, ln, A([.34, .27, .18]), .0007, lift=.9, curl=.35, clump=.2, rng=g); pl.make(fur_mat(.5))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = len(sys.argv) > 4 and sys.argv[4] != "one"; bpy.ops.wm.read_factory_settings(use_empty=True); parts = stones(); R = ((-3.2, 2.2, .9), (3.4, -.4, 5.3)); rope(*R); fl, mid = flock(parts, R); set_outdoors(seed=12, sun=(48, 215), grass=15000, lite=lite); S = bpy.context.scene; S.frame_set(31); size = (int(1200 * z), int(900 * z))
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[4], compress=True); sys.exit()
    far = [o for o in bpy.data.objects if o.name.startswith(("FarLeaves", "FarTrunks"))]; [setattr(o, "hide_render", True) for o in far]; S.view_settings.exposure = .1
    if "one" not in sys.argv:
        photo(out + "_flock.png", (.5, -3.9, .95), tuple(mid + A([.05, 0, .10])), 46, size, spp, 4., tuple(mid))
    [setattr(o, "hide_render", False) for o in far]; S.view_settings.exposure = .85
    S.collection.objects; one = bpy.data.objects.new("One", None); S.collection.objects.link(one); one.location = (0, -7.0, 1.62); one.rotation_euler = (np.radians(-28), np.radians(26), np.radians(128))
    for o in parts[:2]: c = bpy.data.objects.new("x", o.data); S.collection.objects.link(c); c.parent = one
    for k, o in enumerate(parts[2]): c = bpy.data.objects.new("x", o.data); S.collection.objects.link(c); c.parent = one; c.location = ((-1, 1)[k] * .034, .012, .006); c.rotation_euler = (0, -(-1, 1)[k] * .22, 0)
    photo(out + "_one.png", (-.55, -8.0, 1.98), (.0, -7.0, 1.62), 50, size, spp, 5.6, (0, -7.05, 1.63))
