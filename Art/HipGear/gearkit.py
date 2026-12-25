"""
gearkit.py  -  the workshop tools used by make_hip_gear.py
================================================================================
HOW TO READ THIS (no coding experience needed)
  Lines starting with # are notes. "def name(...)" is a reusable recipe: make a turned metal
  part, cut a plate, bend a hose, and so on. Sizes are in METRES (0.001 = 1 millimetre).
  A "frame" says where a part sits and which way it points: its own Z axis is its long axis.
"""
import math
import bpy, bmesh
from mathutils import Vector, Matrix

V = Vector
PARTS = []                    # every part made so far
CURRENT = {"side": "centre"}  # "centre" = one of a kind, "side" = made once, then mirrored to the other hip


def frame(at, toward, up=(0, 0, 1)):
    """A frame at the point 'at' whose Z axis points along 'toward' and whose Y leans to 'up'."""
    z = V(toward).normalized(); u = V(up)
    if abs(z.dot(u.normalized())) > .98: u = V((0, 1, 0))
    x = u.cross(z).normalized(); y = z.cross(x)
    return Matrix.Translation(V(at)) @ Matrix((x, y, z)).transposed().to_4x4()


def add(name, bm, mat, bevel=0.0, seg=2, angle=30):
    """Finish a part: weld, face outward, smooth it, and round its hard edges so they catch light."""
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(angle))
    if bevel:
        b = o.modifiers.new("bevel", "BEVEL"); b.width = bevel; b.segments = seg
        b.limit_method = "ANGLE"; b.angle_limit = math.radians(angle); b.harden_normals = True
    o["side"] = CURRENT["side"]; PARTS.append(o); return o


def loft(name, rings, mat, bevel=0.0, seg=2, angle=30, closed=False, caps=True):
    """Skin a surface through a row of rings (each ring has the same number of points)."""
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]; k = len(R[0])
    for a, b in zip(R, R[1:] + ([R[0]] if closed else [])):
        for i in range(k): bm.faces.new((a[i], a[(i + 1) % k], b[(i + 1) % k], b[i]))
    if caps and not closed: bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])
    return add(name, bm, mat, bevel, seg, angle)


def lathe(name, F, profile, mat, n=32, bevel=0.0, seg=2, angle=30):
    """Turn a part on a lathe. profile = [(distance along, radius), ...]"""
    return loft(name, [[F @ V((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), d)) for i in range(n)] for d, r in profile], mat, bevel, seg, angle)


def ring(name, F, profile, mat, n=40, bevel=0.0):
    """A hollow turned part (a tube, a bezel). profile is a closed loop of (distance along, radius)."""
    return loft(name, [[F @ V((r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), d)) for i in range(n)] for d, r in profile], mat, bevel, closed=True)


def superbox(rx, ry, power=5.0, n=32, cx=0.0, cy=0.0):
    """An outline between an oval (power 2) and a box (power 10)."""
    out = []
    for i in range(n):
        a = 2 * math.pi * (i + .5) / n; c, s = math.cos(a), math.sin(a)
        out.append((cx + rx * math.copysign(abs(c) ** (2 / power), c), cy + ry * math.copysign(abs(s) ** (2 / power), s)))
    return out


def body(name, F, sections, mat, n=32, bevel=0.0, seg=2, angle=30):
    """A cast body: sections = [(distance along, half width, half height, power, cx, cy), ...]"""
    rings = []
    for s in sections:
        d, rx, ry, p = s[:4]; cx, cy = (s[4], s[5]) if len(s) > 4 else (0, 0)
        rings.append([F @ V((x, y, d)) for x, y in superbox(rx, ry, p, n, cx, cy)])
    return loft(name, rings, mat, bevel, seg, angle)


def circle(cx, cy, r, n=16):
    return [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def slot(x0, y0, x1, y1, r, n=6):
    """A round-ended slot from one point to another."""
    a = math.atan2(y1 - y0, x1 - x0); out = []
    for (cx, cy, start) in ((x1, y1, a - math.pi / 2), (x0, y0, a + math.pi / 2)):
        for i in range(n + 1): t = start + math.pi * i / n; out.append((cx + r * math.cos(t), cy + r * math.sin(t)))
    return out


def fillet(pts, r, n=4):
    """Round the corners of an outline, the way a milled plate has rounded corners."""
    out = []; k = len(pts)
    for i in range(k):
        p, a, b = V((*pts[i], 0)), V((*pts[i - 1], 0)), V((*pts[(i + 1) % k], 0))
        da, db = (a - p), (b - p); q = min(r, da.length * .45, db.length * .45)
        s, e = p + da.normalized() * q, p + db.normalized() * q
        for j in range(n + 1):
            t = j / n; w = s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t * t; out.append((w.x, w.y))
    return out


def plate(name, F, outline, thick, mat, holes=(), bevel=.0008, seg=2):
    """Cut a plate from sheet metal, with holes right through it."""
    bm = bmesh.new(); edges = []; loops = []
    for loop in [outline, *holes]:
        vs = [bm.verts.new((x, y, 0)) for x, y in loop]; loops.append(vs)
        edges += [bm.edges.new((vs[i], vs[(i + 1) % len(vs)])) for i in range(len(vs))]
    if holes: bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=edges)
    else: bm.faces.new(loops[0])
    top = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces))
    bmesh.ops.translate(bm, vec=(0, 0, thick), verts=[g for g in top["geom"] if isinstance(g, bmesh.types.BMVert)])
    bmesh.ops.transform(bm, matrix=F, verts=bm.verts)
    return add(name, bm, mat, bevel, seg)


def curve(pts, n=10):
    """A flowing curve through the given points."""
    P = [V(p) for p in ([pts[0]] + list(pts) + [pts[-1]])]; out = []
    for i in range(1, len(P) - 2):
        a, b, c, d = P[i - 1:i + 3]
        for j in range(n):
            t = j / n; out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [P[-1]]


def frames_along(path, up=(0, 0, 1)):
    """One frame for each point of a path, turning smoothly so nothing twists."""
    out = []; ref = V(up)
    for i, p in enumerate(path):
        t = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        x = ref.cross(t)
        x = x.normalized() if x.length > 1e-4 else V((1, 0, 0)); y = t.cross(x); ref = y
        out.append(Matrix.Translation(p) @ Matrix((x, y, t)).transposed().to_4x4())
    return out


def sweep(name, path, section, mat, up=(0, 0, 1), bevel=0.0, fixed_up=False, angle=30, scale=None):
    """Push an outline along a path (a rail, a strap)."""
    if fixed_up:
        fr = []
        for i, p in enumerate(path):
            t = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized(); x = V(up).cross(t).normalized(); y = t.cross(x)
            fr.append(Matrix.Translation(p) @ Matrix((x, y, t)).transposed().to_4x4())
    else: fr = frames_along(path, up)
    rings = []
    for i, F in enumerate(fr):
        k = scale(i / (len(fr) - 1)) if scale else 1
        rings.append([F @ V((x * k, y * k, 0)) for x, y in section])
    return loft(name, rings, mat, bevel, angle=angle)


def hose(name, pts, r, mat, end, n=10, braid=True, res=10):
    """A braided hose with a crimped collar and a hex nut on both ends."""
    path = curve(pts, res); L = [0]
    for a, b in zip(path, path[1:]): L.append(L[-1] + (b - a).length)
    # even spacing, so the braid's ripple is regular
    step = r * .55 if braid else r * 1.6; m = max(6, int(L[-1] / step)); even = []; j = 0
    for i in range(m + 1):
        d = L[-1] * i / m
        while j < len(L) - 2 and L[j + 1] < d: j += 1
        even.append(path[j].lerp(path[j + 1], (d - L[j]) / max(1e-9, L[j + 1] - L[j])))
    fr = frames_along(even); rings = []
    for i, F in enumerate(fr):
        q = r * (1.0 + (.07 if braid and i % 2 else 0)); rings.append([F @ V((q * math.cos(2 * math.pi * k / n), q * math.sin(2 * math.pi * k / n), 0)) for k in range(n)])
    loft(name, rings, mat, angle=80)
    for F, s in ((fr[0], 1), (fr[-1], -1)):
        G = F if s > 0 else F @ Matrix.Rotation(math.pi, 4, "X")
        lathe(name + "_crimp", G, [(-.001, r * 1.05), (0, r * 1.32), (r * .7, r * 1.32), (r * .9, r * 1.2), (r * 1.4, r * 1.2), (r * 1.6, r * 1.32), (r * 2.3, r * 1.32), (r * 2.5, r * 1.05)], end, 16, angle=35)
        lathe(name + "_nut", G, [(-r * 1.5, r * 1.62), (-.0005, r * 1.62)], end, 6, bevel=r * .13)


def bolt(F, r, mat, kind="cap"):
    """A bolt head sitting on a surface. cap = round head with a hex socket, hex = six-sided."""
    if kind == "hex":
        lathe("washer", F, [(0, r * 1.45), (r * .22, r * 1.45), (r * .30, r * 1.35)], mat, 16)
        return lathe("bolt", F, [(r * .25, r), (r * 1.05, r)], mat, 6, bevel=r * .16)
    n = 12; prof = [(0, r), (r * .8, r), (r * 1.0, r * .82), (r * 1.0, r * .52), (r * .45, r * .48)]
    return lathe("bolt", F, prof, mat, n, angle=40)


def stitches(path, up, mat, out=.0004, length=.0042, gap=.0024, r=.00055):
    """A line of thread: short slim beads, slightly proud of the leather."""
    L = 0; D = [0]
    for a, b in zip(path, path[1:]): D.append(D[-1] + (b - a).length)
    bm = bmesh.new(); d = gap; j = 0
    while d + length < D[-1]:
        pts = []
        for e in (0, length * .5, length):
            q = d + e; k = max(i for i in range(len(D) - 1) if D[i] <= q); pts.append(path[k].lerp(path[k + 1], (q - D[k]) / max(1e-9, D[k + 1] - D[k])))
        t = (pts[2] - pts[0]).normalized(); u = V(up(pts[1]) if callable(up) else up).normalized(); s = t.cross(u).normalized(); prev = None
        for p, k, h in ((pts[0], .45, -.3), (pts[1], 1, .9), (pts[2], .45, -.3)):
            c = p + u * (out * h); now = [bm.verts.new(c + s * r * k), bm.verts.new(c + u * r * k), bm.verts.new(c - s * r * k), bm.verts.new(c - u * r * k)]
            if prev:
                for i in range(4): bm.faces.new((prev[i], prev[(i + 1) % 4], now[(i + 1) % 4], now[i]))
            else: bm.faces.new(now[::-1])
            prev = now
        bm.faces.new(prev); d += length + gap
    return add("stitches", bm, mat, angle=80)
