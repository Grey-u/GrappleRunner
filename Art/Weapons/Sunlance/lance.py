"""lance.py  -  the Sunlance, third try: compact, blocky, believable. Two halves of a solid housing, cut apart by one bold Z of light"""
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "../../HipGear"))
import bpy, bmesh
import numpy as np
from mathutils import Vector as V, Matrix
bpy.ops.wm.read_factory_settings(use_empty=True)
import gearkit as K
from sunlance_skin import skins
M = skins(); X = (1, 0, 0)
AX = .088                                                        # height of the spine of light
def F(at, to, up=(0, 0, 1)): return K.frame(at, to, up)
def side(y=0.): return Matrix(((1, 0, 0, 0), (0, 0, -1, y), (0, 1, 0, 0), (0, 0, 0, 1)))      # drawing plane seen from the right: across = X, up = Z
def group(make): K.PARTS.clear(); make(); return list(K.PARTS)

def inset(P, d):
    """Shrink an outline by d, keeping its corners sharp."""
    n = len(P); area = sum(P[i][0] * P[(i + 1) % n][1] - P[(i + 1) % n][0] * P[i][1] for i in range(n)); s = 1 if area > 0 else -1; out = []
    for i in range(n):
        p, a, b = V(P[i]), V(P[i - 1]), V(P[(i + 1) % n]); u, v = (p - a).normalized(), (b - p).normalized(); n1, n2 = V((-u.y, u.x)) * s, V((-v.y, v.x)) * s; m = (n1 + n2)
        out.append(tuple(p + m * (d / max(.35, 1 + n1.dot(n2)))))
    return out
def slab(name, P, wide, mat, cut=.006, y=0., bevel=.0009, deep=None):
    """An armour block: an outline seen from the side, 'wide' across, with big cut-off edges on both flanks."""
    deep = cut if deep is None else deep; h = wide / 2; G = side(y); I = inset(P, cut)
    return K.loft(name, [[G @ V((a, b, z)) for a, b in q] for z, q in ((-h, I), (-h + deep, P), (h - deep, P), (h, I))], mat, bevel, 2, 20)
def skin(name, P, y, thick, mat, holes=(), bevel=.0007):
    """A thin plate on both flanks."""
    for s in (1, -1): K.plate(name, side(s * y + (thick if s > 0 else 0)), P, thick, mat, holes, bevel)
def box(x0, x1, z0, z1, k=0.): return [(x0 + k, z0), (x1 + k * 0, z0), (x1, z1), (x0, z1)]
def bolts(at, y, r=.0022, mat="steel"):
    for s in (1, -1):
        for x, z in at: K.bolt(F((x, s * y, z), (0, s, 0)), r, M[mat])

def cells(poly, y, r=.0060):
    """Six-sided solar cells inside an outline, on both flanks. Each remembers its own shade and how far a point is from its edge."""
    P = [V(p) for p in poly]; n = len(P); sg = 1 if sum(P[i].x * P[(i + 1) % n].y - P[(i + 1) % n].x * P[i].y for i in range(n)) > 0 else -1
    def room(c): return min(sg * (V((-(P[(i + 1) % n] - P[i]).normalized().y, (P[(i + 1) % n] - P[i]).normalized().x))).dot(c - P[i]) for i in range(n))
    g = np.random.default_rng(3); lo, hi = V((min(p.x for p in P), min(p.y for p in P))), V((max(p.x for p in P), max(p.y for p in P)))
    for s in (1, -1):
        bm = bmesh.new(); tone = bm.loops.layers.float_color.new("Cell"); j = 0; z = lo.y
        while z < hi.y:
            x = lo.x + (j % 2) * r * .866
            while x < hi.x:
                c = V((x, z))
                if room(c) > r * .93:
                    sh = float(g.random()); at = lambda f, h: [bm.verts.new((c.x + r * f * math.sin(math.pi / 3 * k), s * (y + h), c.y + r * f * math.cos(math.pi / 3 * k))) for k in range(6)]
                    R = [at(.93, -.0012), at(.93, .0006), at(.80, .0011), at(.40, .0015)]; top = bm.verts.new((c.x, s * (y + .0016), c.y)); D = (0, 0, .25, .65)
                    def face(vs, ds):
                        f = bm.faces.new(vs if s < 0 else vs[::-1])
                        for l, d in zip(f.loops, ds if s < 0 else ds[::-1]): l[tone] = (sh, d, (c.x - lo.x) / (hi.x - lo.x), 1)
                    for a in range(3):
                        for k in range(6): face([R[a][k], R[a][(k + 1) % 6], R[a + 1][(k + 1) % 6], R[a + 1][k]], [D[a], D[a], D[a + 1], D[a + 1]])
                    for k in range(6): face([R[3][k], R[3][(k + 1) % 6], top], [.65, .65, 1])
                    face(R[0][::-1], [0] * 6)
                x += r * 1.732
            z += r * 1.5; j += 1
        K.add("cells", bm, M["ink"], angle=35)

def grip(centre, lean, length, tilt=0):
    """A moulded black handle: swells for the palm, with rubber ribs and a steel foot."""
    c, up = V(centre), V(lean).normalized(); G = F(c, up, X); h = length / 2
    K.body("grip", G, [(-h, .0118, .0150, 3.2), (-h * .75, .0128, .0162, 3.0), (-h * .3, .0142, .0172, 2.7), (h * .1, .0140, .0166, 2.7), (h * .55, .0130, .0162, 2.9), (h, .0136, .0180, 3.4)], M["rubber"], 32, angle=50)
    for i in range(9):
        d = -h * .72 + i * h * .17; w = np.interp(d, [-h, -h * .3, h * .55, h], [.0123, .0142, .0130, .0136]); q = np.interp(d, [-h, -h * .3, h * .55, h], [.0155, .0172, .0162, .0180])
        K.body("rib", G @ Matrix.Translation((0, 0, d)), [(-.0016, w, q, 2.8), (-.0008, w + .0009, q + .0009, 2.8), (.0008, w + .0009, q + .0009, 2.8), (.0016, w, q, 2.8)], M["rubber"], 32, angle=50)
    K.body("foot", G, [(-h - .0090, .0100, .0130, 4), (-h - .0070, .0128, .0165, 4), (-h - .0005, .0136, .0172, 4), (-h + .0015, .0128, .0162, 4)], M["steel"], 32, .0005, angle=40)
    return G, h


import sunlance_shop as W

def cut(P, w, m="plate", c=.005, deep=None, b=.0011, y=0.): slab(m, P, w, M[m], c, y, b, deep)
def flank(P, y, t=.0010, m="inner", b=.0003): skin(m, P, y - t * .5, t, M[m], (), b)
def deckcells(x0, x1, hw, z0, z1, r=.0062):
    """Solar cells let into the top, where the sun is. z0 / z1 = height at the back and the front."""
    bm = bmesh.new(); tone = bm.loops.layers.float_color.new("Cell"); g = np.random.default_rng(3); j = 0; x = x0 + r
    while x < x1 - r * .9:
        y = -hw + r * .90 + (j % 2) * r * .866
        while y <= hw - r * .86:
            z = z0 + (z1 - z0) * (x - x0) / (x1 - x0); sh = float(g.random()); at = lambda f, h: [bm.verts.new((x + r * f * math.cos(math.pi / 3 * k), y + r * f * math.sin(math.pi / 3 * k), z + h)) for k in range(6)]
            R = [at(.94, -.0012), at(.94, .0005), at(.82, .0009), at(.40, .0012)]; top = bm.verts.new((x, y, z + .0013)); D = (0, 0, .25, .65)
            def face(vs, ds):
                f = bm.faces.new(vs)
                for l, d in zip(f.loops, ds): l[tone] = (sh, d, 0, 1)
            for a in range(3):
                for k in range(6): face([R[a][k], R[a][(k + 1) % 6], R[a + 1][(k + 1) % 6], R[a + 1][k]], [D[a], D[a], D[a + 1], D[a + 1]])
            for k in range(6): face([R[3][k], R[3][(k + 1) % 6], top], [.65, .65, 1])
            face(R[0][::-1], [0] * 6); y += r * 1.732
        x += r * 1.5; j += 1
    K.add("cells", bm, M["ink"], angle=35)
def deck(P, z0, z1, x0, x1, t, m, b=.0004, holes=()):
    """A flat plate lying on the sloping top."""
    a = math.atan2(z1 - z0, x1 - x0); G = Matrix.Translation((x0, 0, z0)) @ Matrix.Rotation(-a, 4, "Y"); K.plate(m, G, [(x - x0, y) for x, y in P], t, M[m], [[(x - x0, y) for x, y in h] for h in holes], b)

UP = [(.026, .1235), (.026, .150), (.050, .1660), (.300, .1610), (.398, .1510), (.416, .1380), (.416, .0845), (.2080, .0845), (.1540, .1235)]
LO = [(.0260, .1165), (.1505, .1165), (.2045, .0775), (.4060, .0775), (.3960, .0440), (.3600, .0320), (.1000, .0300), (.0620, .0400), (.0260, .0440)]
def body():
    # ---- the two halves, and the Z of light between them
    cut(UP, .066, c=.011, deep=.0125); cut(LO, .060, c=.008, deep=.010)
    cut([(.020, .060), (.020, .145), (.150, .145), (.400, .135), (.400, .050), (.120, .050)], .040, "inner", .002)
    slab("seam", [(.0300, .1186), (.1400, .1186), (.1560, .1120), (.1980, .0820), (.2120, .0796), (.4080, .0796), (.4080, .0824), (.2180, .0824), (.2060, .0870), (.1640, .1172), (.1500, .1214), (.0300, .1214)], .0490, M["glow"], .0008, bevel=.0003)
    # short dark bridges across the gap, like stitches holding it shut
    for P in ([(.0560, .1150), (.0720, .1150), (.0740, .1250), (.0580, .1250)], [(.0860, .1150), (.0920, .1150), (.0940, .1250), (.0880, .1250)], [(.2520, .0760), (.2840, .0760), (.2860, .0860), (.2540, .0860)], [(.3480, .0760), (.3540, .0760), (.3560, .0860), (.3500, .0860)]): cut(P, .0572, "inner", .0008, b=.0004)
    # ---- receiver, running back into the stock in one line
    cut([(-.262, .158), (-.262, .098), (-.196, .0900), (-.120, .0660), (-.030, .0480), (.034, .0440), (.034, .1480), (-.030, .1560), (-.120, .1540)], .046, c=.007, deep=.009)
    cut([(-.276, .1625), (-.276, .0180), (-.252, .0060), (-.226, .0100), (-.212, .0560), (-.188, .0920), (-.206, .1040), (-.246, .1120), (-.246, .1600)], .042, c=.006, deep=.008)
    cut([(-.274, .0040), (-.290, .0060), (-.290, .1680), (-.274, .1680)], .046, "rubber", .003)
    for z in (.034, .058, .082, .106, .130): cut([(-.2915, z), (-.2885, z), (-.2885, z + .012), (-.2915, z + .012)], .034, "inner", .0005, b=.0003)
    # the cheek rest: lighter, slightly raised
    cut([(-.240, .1520), (-.226, .1660), (-.090, .1645), (-.070, .1540)], .034, "light", .004, .005)
    # ---- grip: one clean form that grows out of the receiver
    G, h = handle_((0, 0, -.010), (.20, 0, 1), .100)
    cut([(-.046, .060), (-.028, .036), (.024, .036), (.052, .046), (.052, .060)], .034, "light", .004)
    K.sweep("guard", [V(p) for p in ((.030, 0, .040), (.064, 0, .036), (.072, 0, .014), (.058, 0, -.018), (.034, 0, -.030), (.008, 0, -.030))], [(-.0070, -.0020), (.0070, -.0020), (.0070, .0020), (-.0070, .0020)], M["plate"], up=(0, 1, 0), bevel=.0007)
    K.plate("trigger", side(.0032), K.fillet([(.030, .038), (.038, .038), (.0355, .020), (.0400, .004), (.0355, .002), (.0285, .018)], .002, 3), .0064, M["light"], bevel=.0008)
    # ---- front handle: inside a frame that protects the knuckles and carries the line of the housing down
    handle_((.235, 0, -.020), (-.10, 0, 1), .092)
    cut([(.196, .0340), (.214, .0160), (.254, .0160), (.276, .0340)], .034, "light", .004)
    cut([(.290, .0340), (.352, .0340), (.338, .0120), (.326, -.0560), (.300, -.0860), (.222, -.0840), (.222, -.0690), (.286, -.0680), (.302, -.0520), (.308, .0100)], .034, c=.005, deep=.007)
    # ---- set into the flanks: panel lines, slots, a window onto the charge
    flank([(.0600, .1400), (.0600, .1422), (.1780, .1422), (.1780, .1400)], .0332)
    skin("raised", [(.1900, .1180), (.2260, .0930), (.3500, .0930), (.3590, .1010), (.3590, .1420), (.3500, .1480), (.2040, .1500), (.1900, .1400)], .0328, .0024, M["plate"], (), .0009)
    for k in range(6): flank([(.1120 + k * .0120, .0620), (.1180 + k * .0120, .0620), (.1240 + k * .0120, .0700), (.1180 + k * .0120, .0700)], .0302, .0016)
    flank([(.3680, .0900), (.3680, .1500), (.3705, .1500), (.3705, .0900)], .0332); flank([(.3680, .0400), (.3680, .0745), (.3705, .0745), (.3705, .0400)], .0302)
    for k in range(4): flank([(.2560 + k * .0190, .1160), (.2650 + k * .0190, .1160), (.2770 + k * .0190, .1400), (.2680 + k * .0190, .1400)], .0353, .0012)
    flank([(.0900, .0480), (.0980, .0400), (.1820, .0400), (.1900, .0480), (.1820, .0560), (.0980, .0560)], .0302, .0012)
    skin("charge", [(.1000, .0455), (.1020, .0435), (.1780, .0435), (.1800, .0455), (.1780, .0475), (.1020, .0475)], .0304, .0008, M["glow"], (), .0002)
    flank([(-.196, .1080), (-.186, .1380), (-.100, .1380), (-.070, .1140), (-.076, .0800), (-.116, .0860)], .0232, .0010); skin("stockpanel", inset([(-.196, .1080), (-.186, .1380), (-.100, .1380), (-.070, .1140), (-.076, .0800), (-.116, .0860)], .0022), .0232, .0016, M["plate"], (), .0006)
    flank([(-.040, .1180), (-.040, .1400), (.0120, .1400), (.0120, .1180)], .0232, .0012); skin("button", [(-.034, .1235), (-.034, .1345), (-.012, .1345), (-.012, .1235)], .0236, .0022, M["light"], (), .0006); skin("lamp", [(-.004, .1265), (-.004, .1315), (.006, .1315), (.006, .1265)], .0236, .0010, M["glow"], (), .0003)
    bolts([(.040, .1400), (.394, .1400), (.394, .0950)], .0325, .0021, "inner"); bolts([(.040, .0560), (.384, .0640), (.220, .0400)], .0295, .0021, "inner"); bolts([(-.050, .0640), (.020, .0560), (-.232, .0300), (-.232, .0480)], .0215, .0021, "inner")
    # a small mark: half a sun on the horizon
    for s in (1, -1):
        for k in range(5):
            a = math.pi * (k + 1) / 6; c = V((.330, s * .0300, .0505)); d = V((math.cos(a), 0, math.sin(a))); K.sweep("mark", [c + d * .0052, c + d * (.0088 if k % 2 else .0105)], K.circle(0, 0, .0005, 5), M["light"])
        K.sweep("mark", [V((.317, s * .0300, .0505)), V((.343, s * .0300, .0505))], K.circle(0, 0, .0005, 5), M["light"])
    # ---- the top: solar cells in a frame, where the sun falls and where you see them
    fr = [(.072, -.0205), (.064, -.0130), (.064, .0130), (.072, .0205), (.284, .0205), (.292, .0130), (.292, -.0130), (.284, -.0205)]; z0, z1 = .1655, .1611
    deck(fr, z0 - .0006, z1 - .0006, .064, .292, .0022, "inner", .0005, [inset(fr, .0024)[::-1]]); deck(inset(fr, .0020), z0 - .0002, z1 - .0002, .064, .292, .0006, "inner"); deckcells(.068, .288, .0172, z0 + .0011, z1 + .0011)
    # ---- sight: a low open frame
    for s in (1, -1): cut([(.018, .1600), (.024, .1830), (.046, .1830), (.060, .1650)], .0040, "plate", .0008, b=.0005, y=s * .0140)
    cut([(.024, .1815), (.026, .1850), (.044, .1850), (.046, .1815)], .0320, "plate", .0008, b=.0005); cut([(.016, .1560), (.016, .1660), (.064, .1670), (.064, .1600)], .0320, "inner", .001)
    K.lathe("dot", F((.060, 0, .1700), (-1, 0, 0)), [(0, .0013), (.0010, .0010), (.0013, .0002)], M["glow"], 10)
    # ---- the mouth: a deep square throat with the light at the back of it
    Rm = F((0, 0, .0920), X); q = lambda a, b, d: [(-a, -b, d), (a, -b, d), (a, b, d), (-a, b, d)]
    K.loft("throat", [[Rm @ V(p) for p in r] for r in (q(.0240, .0360, .396), q(.0240, .0360, .4185), q(.0230, .0350, .4195), q(.0200, .0320, .4195), q(.0180, .0300, .418), q(.0160, .0260, .400), q(.0160, .0260, .396))], M["inner"], .0008, closed=True, angle=20)
    K.loft("fire", [[Rm @ V(p) for p in r] for r in (q(.0165, .0265, .398), q(.0165, .0265, .406), q(.0060, .0200, .410))], M["glow"], angle=20)

def proportion(objs):
    for o in objs:
        for v in o.data.vertices:
            x, z = v.co.x, v.co.z
            if x < -.05: v.co.x = -.05 + (x + .05) * .74; v.co.z = z if z > .10 else .10 + (z - .10) * (1 + .16 * min(1, (-.05 - x) / .15))
            k = min(1, max(0, (x + .03) / .08)); k = k * k * (3 - 2 * k)
            if z > .05: v.co.z = .05 + (z - .05) * (1 + .15 * k)
def handle_(centre, lean, length):
    """A plain, well-shaped grip: light grey, with a dark ribbed inlay where the palm sits."""
    c, up = V(centre), V(lean).normalized(); G = F(c, up, X); h = length / 2
    K.body("grip", G, [(-h - .004, .0120, .0150, 3.4), (-h, .0136, .0172, 3.4), (-h * .55, .0140, .0176, 3.0), (0, .0142, .0170, 2.8), (h * .6, .0134, .0164, 3.0), (h + .004, .0138, .0184, 3.6)], M["light"], 36, .0006, angle=50)
    for s in (1, -1):
        for k in range(8):
            d = -h * .66 + k * h * .19; K.body("rib", G @ Matrix.Translation((s * .0134, 0, d)), [(-.0019, .0016, .0100, 4), (.0019, .0016, .0100, 4)], M["rubber"], 16, .0004, angle=40)
    return G, h

def cap():
    """Half of the front cap. Two of them close the mouth; they part when a blast is gathering. Zero = the hinge line at the back, in the middle."""
    P = [(.0000, .0030), (.0000, .0600), (.0300, .0575), (.0420, .0470), (.0420, .0120), (.0340, .0030)]
    slab("cap", P, .0660, M["plate"], .0090, deep=.0110, bevel=.0010); slab("lip", [(.0030, .0006), (.0300, .0006), (.0360, .0050), (.0030, .0050)], .0440, M["glow"], .0006, bevel=.0002)
    slab("tooth", [(.0300, .0045), (.0432, .0130), (.0432, .0400), (.0400, .0440), (.0300, .0440)], .0300, M["inner"], .0015, bevel=.0004)
    for k in range(3): slab("bar", [(.0428, .0170 + k * .0085), (.0440, .0170 + k * .0085), (.0440, .0205 + k * .0085), (.0428, .0205 + k * .0085)], .0220, M["glow"], .0003, bevel=.0002)
    for s in (1, -1): K.bolt(F((.0110, s * .0325, .0300), (0, s, 0)), .0028, M["inner"])

# marker points the game needs (metres). Muzzle: where orbs appear. Jaw: the hinge line of the two front jaws
MARKS = {"Muzzle": (.476, 0, .0983), "Sight": (.035, 0, .1910), "GripR": (0, 0, -.010), "GripL": (.235, 0, -.020), "Heart": (.230, 0, .100), "Jaw": (.420, 0, .0983)}
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "final":
    import sunlance_shop as W
    b = group(body); proportion(b); W.go({"SM_Sunlance": b, "SM_Sunlance_Jaw": group(cap)}, MARKS, M, "final", HERE); sys.exit()
if __name__ == "__main__":
    import sunlance_shop as W
    from bpy import context
    b = group(body); proportion(b); c = group(cap); S = bpy.context.scene
    b = W.join(b, "body"); c = W.join(c, "cap"); op = float(os.environ.get("OPEN", 0))
    for s in (1, -1):
        o = c.copy(); S.collection.objects.link(o); o.matrix_world = Matrix.Translation((.4200 + op * .010, 0, .0983 + s * op * .0110)) @ Matrix.Diagonal((1, 1, s, 1)) @ Matrix.Rotation(-math.radians(7) * op, 4, "Y")
    c.hide_render = True
    if op > .6:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.019, location=(.470, 0, .0983), segments=32, ring_count=16); bpy.context.active_object.data.materials.append(M["glow"]); g = np.random.default_rng(8)
        for k in range(9):
            p = V((.470, 0, .0983)); d = V((.9, g.normal() * .8, g.normal() * .8)).normalized(); path = [p]
            for i in range(9): d = (d + V((.25, g.normal() * .55, g.normal() * .55))).normalized(); p = p + d * g.uniform(.012, .026); path.append(p)
            K.sweep("arc", path, K.circle(0, 0, .0011, 6), M["glow"], scale=lambda t: 1.1 - t)
    V_ = [("side", (.085, -1.15, .17), (.085, 0, .060), 48), ("front", (.86, -.62, .34), (.095, 0, .060), 48), ("back", (-.62, -.52, .42), (.08, 0, .060), 46), ("fire", (.98, -.52, .26), (.20, 0, .066), 44), ("held", (-.33, .13, .30), (.30, -.01, .03), 26)]; w = os.environ.get("VIEW")
    W.studio(os.path.join(HERE, "look"), "lance", [v for v in V_ if not w or v[0] in w.split(",")], (1200, 760), int(os.environ.get("SPP", 24)))
