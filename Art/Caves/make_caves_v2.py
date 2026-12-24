# =====================================================================================
#  make_caves_v2.py  -  five different SOLID caves, built from scratch, with markers
#  Run: python3 make_caves_v2.py [names...]   (needs make_solid_rocks.py next to it)
# =====================================================================================
#  WHY (Grey, 20 Dec 2026): caves must not feel repetitive, some should fork, and they
#  need waterfalls, lakes, moss and vines. Every cave here is a different SHAPE:
#    GR_Cave_SBend    a tunnel that snakes left-right, with one skylight
#    GR_Cave_Fork     one way in, TWO ways out (a safe wide branch and a tight fast one)
#    GR_Cave_Cavern   a huge hall: skylight holes (light shafts + waterfalls) and a lake
#    GR_Cave_Arch     a short natural arch / rock bridge you swing under
#    GR_Cave_Twist    a long tunnel that rises and twists, with a side window
#  HOW: same method as make_solid_rocks.py (rock = solid first, then the skin, so it is
#  always watertight). The rock mass is fractured chunks laid along the cave's path(s),
#  melted with a thick envelope so the walls are never thin; the void is a tube along the
#  same path(s) (plus a big hall for the cavern), carved out of it.
#  MARKERS ("sockets" in Unreal): empty points named SOCKET_<what>_<n> exported with the
#  mesh. The game reads them to place things: SOCKET_Water (lake surface), SOCKET_Fall
#  (waterfall pouring down from here), SOCKET_Vine (vine hangs from here), SOCKET_Mouth
#  (cave entrance: sometimes a waterfall curtain), SOCKET_Exit (where each way out is).
#  WEIGHT MAPS: R = moss (up-facing, and thicker near openings and water, where light and
#  wet are), G = cracks, B = wet (near waterfalls and the lake).
# =====================================================================================
import os, sys, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv_saved = list(sys.argv)
sys.argv = [sys.argv[0], "--no-build"]
src = open(os.path.join(HERE, "make_solid_rocks.py")).read()
src = src[: src.index("# ---------------------------------------------------------------- build everything")]
exec(src)                                    # reuse noise, chunks, meshing, material, export
sys.argv = sys.argv_saved
import bpy, bmesh
from mathutils import Vector

def path_dist(X, Y, Z, pts):
    """Distance from every grid point to a path (a chain of straight pieces), and how far
    along the path (0..1) the nearest point is."""
    best = np.full(X.shape, 1e9, np.float32)
    along = np.zeros(X.shape, np.float32)
    total = sum(np.linalg.norm(np.subtract(pts[i + 1], pts[i])) for i in range(len(pts) - 1))
    run = 0.0
    for i in range(len(pts) - 1):
        a, b = np.array(pts[i], np.float32), np.array(pts[i + 1], np.float32)
        ba = b - a
        L = float(np.linalg.norm(ba))
        h = np.clip(((X - a[0]) * ba[0] + (Y - a[1]) * ba[1] + (Z - a[2]) * ba[2]) / max(L * L, 1e-6), 0, 1)
        d = np.sqrt((X - a[0] - ba[0] * h) ** 2 + (Y - a[1] - ba[1] * h) ** 2 + (Z - a[2] - ba[2] * h) ** 2)
        m = d < best
        best = np.where(m, d, best)
        along = np.where(m, (run + h * L) / total, along)
        run += L
    return best, along

def extend(p, by):
    """The same path, pushed out past both ends (so the tunnel opens cleanly at the mouths)."""
    p = [np.array(q, float) for q in p]
    a = p[0] + (p[0] - p[1]) / (np.linalg.norm(p[0] - p[1]) + 1e-6) * by
    b = p[-1] + (p[-1] - p[-2]) / (np.linalg.norm(p[-1] - p[-2]) + 1e-6) * by
    return [tuple(a)] + [tuple(q) for q in p] + [tuple(b)]

def chunks_along(X, Y, Z, p, outer, r, rock):
    for i in range(len(p) - 1):
        a, b = np.array(p[i], float), np.array(p[i + 1], float)
        for k in range(max(3, int(np.linalg.norm(b - a) / 3.5))):
            c = a + (b - a) * r.random()
            ang = r.uniform(0, 2 * math.pi)
            perp = np.cross(b - a, [0, 0, 1.0]); perp = perp / (np.linalg.norm(perp) + 1e-6)
            off = perp * math.cos(ang) * outer * 0.75 + np.array([0, 0, 1.0]) * math.sin(ang) * outer * 0.75
            rock = smin(rock, chunk(X, Y, Z, c + off, r.uniform(outer * 0.4, outer * 0.7), r, planes=14, squash=(1.3, 1.3, 1.0)), 1.0)
    return rock

def path_height(X, Y, Z, pts):
    """The height of the nearest point on the path (for a floor that follows the tunnel)."""
    best = np.full(X.shape, 1e9, np.float32)
    hz = np.zeros(X.shape, np.float32)
    for i in range(len(pts) - 1):
        a, b = np.array(pts[i], np.float32), np.array(pts[i + 1], np.float32)
        ba = b - a
        h = np.clip(((X - a[0]) * ba[0] + (Y - a[1]) * ba[1] + (Z - a[2]) * ba[2]) / max(float(ba @ ba), 1e-6), 0, 1)
        d = (X - a[0] - ba[0] * h) ** 2 + (Y - a[1] - ba[1] * h) ** 2 + (Z - a[2] - ba[2] * h) ** 2
        m = d < best
        best = np.where(m, d, best)
        hz = np.where(m, a[2] + ba[2] * h, hz)
    return hz

def smax(a, b, k):
    """Smooth 'both': the opposite of smin (rounds the corner where two shapes meet)."""
    return -smin(-a, -b, k)

def ends_of(paths):
    """Every way in or out: (point, direction pointing outwards). A path that starts in the
    middle of another one (the fork) has no opening there."""
    out = []
    for p in paths:
        for at, nxt in ((p[0], p[1]), (p[-1], p[-2])):
            at_, nx_ = np.array(at, float), np.array(nxt, float)
            inside = any(np.linalg.norm(at_ - np.array(q, float)) < 0.1 for o in paths if o is not p for q in o[1:-1])
            if not inside:
                v = at_ - nx_
                out.append((at_, v / np.linalg.norm(v)))
    return out

def cave(seed, paths, inner, outer, size, step, extra_void=None, rock_paths=(), masses=()):
    """paths: the ways through (rock round them AND a tunnel inside). rock_paths: rock only
    (pillars, legs). masses: (centre, radius) blobs of fractured rock (round a big hall)."""
    r = np.random.default_rng(seed)
    X, Y, Z, axes = grid(size, step)
    n1 = fbm(X.shape, 4, 3, seed + 1)
    n2 = fbm(X.shape, 3, 7, seed + 2)
    rock, void = None, None
    for p in list(paths) + list(rock_paths):
        d, _ = path_dist(X, Y, Z, p)
        e = d - outer * (0.85 + 0.2 * n1)
        rock = e if rock is None else smin(rock, e, 1.5)
    for c, rad in masses:
        e = np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + ((Z - c[2]) / 0.8) ** 2) - rad * (1 + 0.15 * n1)
        rock = smin(rock, e, 2.0)
        for k in range(18):                                # fractured stones over the blob
            v = r.standard_normal(3); v /= np.linalg.norm(v); v[2] *= 0.8
            rock = smin(rock, chunk(X, Y, Z, np.array(c) + v * rad * 0.9, r.uniform(rad * 0.3, rad * 0.5), r, planes=14), 1.2)
    for p in list(paths) + list(rock_paths):
        rock = chunks_along(X, Y, Z, p, outer, r, rock)
    # RAGGED MOUTHS (23 Dec 2026). The openings used to be a neat round hole in a round collar,
    # like the end of a pipe. Real cave mouths are where rock has broken away: so big broken
    # stones are piled all round each opening, at different depths, before the hole is cut...
    mouths = ends_of(paths)
    for at, outw in mouths:
        side = np.cross(outw, [0, 0, 1.0]); side /= np.linalg.norm(side)
        up = np.cross(side, outw)
        for k in range(15):
            ang = 2 * math.pi * (k + r.uniform(-0.35, 0.35)) / 15
            far = outer * r.uniform(0.80, 1.08)
            size_ = outer * r.uniform(0.30, 0.52)
            c = at + side * math.cos(ang) * far + up * math.sin(ang) * far + outw * r.uniform(-1.5, 4.5)
            rock = smin(rock, chunk(X, Y, Z, c, size_, r, planes=12, squash=(1.0, 1.0, 1.25)), 0.6)
    for p in paths:
        ep = extend(p, outer + 8)
        d, _ = path_dist(X, Y, Z, ep)
        # ...the hole itself is lumpier near the openings, and flares out wide there: easier to
        # swing into at speed, and it eats away the smooth collar so the broken stones are the edge...
        near_end = np.zeros(X.shape, np.float32)
        for at, _o in mouths:
            dd = np.sqrt((X - at[0]) ** 2 + (Y - at[1]) ** 2 + (Z - at[2]) ** 2)
            near_end = np.maximum(near_end, np.clip(1.9 - dd / (inner * 1.35), 0, 1))
        # (outside the opening the hole keeps getting wider, so no lip is left standing)
        beyond = np.zeros(X.shape, np.float32)
        for at, outw in mouths:
            past = (X - at[0]) * outw[0] + (Y - at[1]) * outw[1] + (Z - at[2]) * outw[2]
            beyond = np.maximum(beyond, np.where(np.sqrt((X - at[0]) ** 2 + (Y - at[1]) ** 2 + (Z - at[2]) ** 2) < outer * 2.2, np.clip(past / (inner * 1.2), 0, 1), 0))
        hole = d - inner * (1 + 0.38 * near_end + 0.55 * beyond + (0.25 + 0.30 * near_end) * n1 + (0.1 + 0.14 * near_end) * n2)
        # ...and it has a rough FLOOR instead of being a round tube: the bottom third is filled
        # in, so the opening reads as an arch and there's ground inside to land and plant on.
        floor = path_height(X, Y, Z, ep) - inner * (0.66 + 0.55 * beyond + 0.20 * n1 + 0.10 * n2)
        hole = smax(hole, floor - Z, 0.8)
        void = hole if void is None else smin(void, hole, 1.5)
    if extra_void is not None:
        void = smin(void, extra_void(X, Y, Z, n1), 2.0)
    d = np.maximum(rock, -void)
    # Last, a few stones that stick INTO the opening: jagged teeth along the top, fallen blocks
    # at the foot. They only take up the outer third, so the way through stays wide open.
    for at, outw in mouths:
        side = np.cross(outw, [0, 0, 1.0]); side /= np.linalg.norm(side)
        up = np.cross(side, outw)
        for ang in (62, 84, 104, 125, 205, 232, 308, 336):
            ang = math.radians(ang + r.uniform(-9, 9))
            size_ = inner * r.uniform(0.22, 0.40)
            far = inner * r.uniform(1.30, 1.48) if math.sin(ang) > 0 else inner * r.uniform(1.0, 1.2)
            c = at + side * math.cos(ang) * far + up * math.sin(ang) * far * (1.0 if math.sin(ang) > 0 else 0.75) + outw * r.uniform(-2.5, 2.0)
            d = smin(d, chunk(X, Y, Z, c, size_, r, planes=11, squash=(0.8, 0.8, 1.5)), 0.35)
    # Proof the way through is open: the distance from the path to the nearest rock, all along it.
    clear = []
    for p in paths:
        for i in range(len(p) - 1):
            for t in np.linspace(0, 1, 9):
                q = np.array(p[i], float) * (1 - t) + np.array(p[i + 1], float) * t
                ix = [int(np.argmin(np.abs(ax - q[k]))) for k, ax in enumerate(axes)]
                clear.append(float(d[ix[0], ix[1], ix[2]]))
    print("CLEARANCE: tightest %.1f m, typical %.1f m (x2-3 in the game)" % (min(clear), float(np.median(clear))), flush=True)
    return only_attached(finish(d, X, Y, Z, seed, 0.12, 0.12)), axes

def only_attached(d):
    """Nothing may float: find every separate lump of rock and keep only the biggest one (the
    cave itself). Any stone that isn't joined to it is removed."""
    lab, count = ndimage.label(d < 0)
    if count > 1:
        sizes = np.bincount(lab.ravel()); sizes[0] = 0
        keep = int(sizes.argmax())
        loose = (lab > 0) & (lab != keep)
        print("FLOATING: removed %d loose lumps" % (count - 1), flush=True)
        # push the removed lumps (and the thin skin round them) clear of the surface
        halo = ndimage.binary_dilation(loose, iterations=2) & (lab != keep)
        d = np.where(halo, np.maximum(np.abs(d), 0.05), d)
    return d

def ball(c, rad):
    return lambda X, Y, Z, n: np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + ((Z - c[2]) / 0.7) ** 2) - rad * (1 + 0.2 * n)

def tube(a, b, rad):
    def f(X, Y, Z, n):
        d, _ = path_dist(X, Y, Z, [a, b])
        return d - rad * (1 + 0.2 * n)
    return f

def union(*fs):
    def f(X, Y, Z, n):
        out = None
        for g in fs:
            v = g(X, Y, Z, n)
            out = v if out is None else smin(out, v, 1.5)
        return out
    return f

# ---------------------------------------------------------------- the five caves
# (lengths in metres at scale 1; the game scales caves up ~3x so the inside is 35-40 m wide)
CAVES = {
    "GR_Cave_SBend": dict(
        seed=21, inner=6.0, outer=11.0, size=(60, 46, 34), step=0.27,
        paths=[[(-21, 0, 0), (-10, 6, 0.5), (0, -5, 1.5), (10, 6, 0.5), (21, 0, 0)]],
        extra_void=tube((0, -5, 1.5), (0, -6, 16), 2.2),          # one skylight
        sockets={"Mouth": [(-21, 0, 0)], "Exit": [(21, 0, 0)], "Fall": [(0, -5.5, 8)],
                 "Vine": [(-10, 6, 6), (-4, 0, 6.5), (6, 1, 6.5), (12, 5, 6)], "Water": []}),
    "GR_Cave_Fork": dict(
        seed=22, inner=6.0, outer=11.0, size=(64, 62, 34), step=0.29,
        paths=[[(-23, 0, 0), (-6, 0, 0.5), (4, 10, 1.0), (23, 19, 2.0)],      # wide safe branch
               [(-6, 0, 0.5), (6, -8, 0.0), (23, -18, -1.0)]],               # second branch
        sockets={"Mouth": [(-23, 0, 0)], "Exit": [(23, 19, 2.0), (23, -18, -1.0)], "Fall": [],
                 "Vine": [(-14, 0, 6), (-4, 1, 6.5), (8, 12, 6.5), (8, -10, 6), (16, -14, 5.5)], "Water": []}),
    "GR_Cave_Cavern": dict(
        seed=23, inner=6.5, outer=12.0, size=(76, 62, 54), step=0.32,
        paths=[[(-28, 0, 0), (-14, 0, 0), (14, 0, 0), (28, 0, 0)]],
        extra_void=union(ball((0, 0, 1), 17.0),                               # the hall
                         tube((-6, -6, 10), (-8, -8, 24), 2.8),               # skylight 1
                         tube((7, 5, 10), (9, 7, 24), 2.3),                   # skylight 2
                         ball((0, 0, -10), 9.0)),                             # lake basin
        masses=[((0, 0, 1), 21.0)],                                          # fractured rock round the hall
        sockets={"Mouth": [(-28, 0, 0)], "Exit": [(28, 0, 0)], "Fall": [(-6.5, -6.5, 13), (7.5, 5.5, 13)],
                 "Water": [(0, 0, -9.0)], "Vine": [(-10, 4, 12), (-2, 8, 13), (4, -6, 13), (10, -2, 12), (0, 0, 14)]}),
    "GR_Cave_Arch": dict(
        seed=24, inner=7.0, outer=11.0, size=(36, 48, 44), step=0.24,
        paths=[[(-9, 0, 0), (9, 0, 0)]],
        rock_paths=[[(0, -9, 0), (-1, -12, -8), (0, -13, -15)], [(0, 9, 0), (1, 12, -8), (0, 13, -15)]],   # two stone legs
        sockets={"Mouth": [(-9, 0, 0)], "Exit": [(9, 0, 0)], "Fall": [(0, 9, 9)], "Vine": [(-3, 0, 7.5), (3, 2, 7.5)], "Water": []}),
    "GR_Cave_Twist": dict(
        seed=25, inner=5.5, outer=10.0, size=(70, 42, 42), step=0.27,
        paths=[[(-26, 0, -3), (-14, -4, -1), (-3, 3, 2), (8, -3, 4), (18, 3, 5), (26, 0, 6)]],
        extra_void=tube((-3, 3, 2), (-3, 16, 3), 2.6),                       # side window
        sockets={"Mouth": [(-26, 0, -3)], "Exit": [(26, 0, 6)], "Fall": [], "Vine": [(-14, -4, 4), (-3, 3, 7), (8, -3, 9), (18, 3, 10)], "Water": []}),
}

def add_sockets(ob, sockets):
    for kind, pts in sockets.items():
        for i, p in enumerate(pts):
            e = bpy.data.objects.new("SOCKET_%s_%d" % (kind, i), None)
            bpy.context.scene.collection.objects.link(e)
            e.location = p
            e.parent = ob

def weight_maps_cave(ob, seed, sockets):
    """Moss thicker near openings and water; wet near falls and the lake (on top of the
    usual up-facing moss and cracks)."""
    weight_maps(ob, seed, 0.6)
    me = ob.data
    attr = me.color_attributes["Weights"]
    co = np.array([v.co for v in me.vertices])
    lit = [np.array(p) for k in ("Mouth", "Exit", "Fall") for p in sockets.get(k, [])]
    wet = [np.array(p) for k in ("Fall", "Water") for p in sockets.get(k, [])]
    def near(pts, rad):
        if not pts:
            return np.zeros(len(co))
        d = np.min([np.linalg.norm(co - p, axis=1) for p in pts], axis=0)
        return np.clip(1 - d / rad, 0, 1)
    nl, nw = near(lit, 12.0), near(wet, 10.0)
    for i in range(len(co)):
        c = attr.data[i].color
        attr.data[i].color = (min(1.0, c[0] + 0.7 * nl[i] + 0.4 * nw[i]), c[1], min(1.0, c[2] + 0.8 * nw[i]), 1.0)

def export_with_sockets(ob, name):
    bpy.ops.object.select_all(action="DESELECT")
    ob.select_set(True)
    for ch in ob.children:
        ch.select_set(True)
    bpy.context.view_layer.objects.active = ob
    bpy.ops.export_scene.fbx(filepath=os.path.join(HERE, "SM_%s.fbx" % name), use_selection=True,
                             apply_scale_options="FBX_SCALE_UNITS", mesh_smooth_type="FACE",
                             colors_type="LINEAR", path_mode="STRIP", object_types={"MESH", "EMPTY"})

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 4
only = [a for a in sys.argv[1:] if not a.startswith("--")]
report = []
for i, (name, spec) in enumerate(CAVES.items()):
    if only and name not in only:
        continue
    for o in list(sc.objects):
        bpy.data.objects.remove(o)
    sockets = spec.pop("sockets")
    d, axes = cave(**spec)
    ob = to_mesh(name, d, axes, 250000)        # high detail: Unreal's Nanite draws it cheaply
    open_e = check_closed(ob)
    weight_maps_cave(ob, 40 + i, sockets)
    unwrap(ob)
    add_sockets(ob, sockets)
    export_with_sockets(ob, name)
    for ch in list(ob.children):
        bpy.data.objects.remove(ch)
    preview(ob, rock_material(name + "_mat", (0.47, 0.44, 0.40)), name)
    line = "%-16s faces=%7d open_edges=%d size_m=%s sockets=%s" % (name, len(ob.data.polygons), open_e,
            tuple(round(x, 1) for x in ob.dimensions), {k: len(v) for k, v in sockets.items()})
    report.append(line); print("CAVE:", line, flush=True)
open(os.path.join(HERE, "caves_v2_report.txt"), "a").write("\n".join(report) + "\n")
