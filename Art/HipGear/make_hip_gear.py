"""
make_hip_gear.py  -  Grapple Runner's own hip gear (reels, launchers, blade sheaths, gas bottles)
================================================================================
WHY: the gear in the game was a downloaded Attack on Titan fan model with no licence on record.
This one is our own design. It is built like real machinery: two deep-sea-reel style cable drums,
a pair of dive-style gas bottles, braided hoses, and a leather pad against the back.

HOW TO READ THIS (no coding experience needed)
  Lines starting with # are notes. Each "def" builds one group of parts, in order, from the back
  of the hips round to the sides. Sizes are in METRES.
  ORIGIN = the hip bone.  -Y = the wearer's FORWARD,  +Z = up,  X = sideways.
  Parts at the hips are made once, for the +X side, and mirrored to the other hip.
RUN
  python3 make_hip_gear.py look  <folder>   quick preview pictures
  python3 make_hip_gear.py final <folder>   bake the skin into pictures and export the FBX
  (needs: pip install bpy numpy)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bpy
from mathutils import Vector as V, Matrix
import gearkit as K
from gearkit import *
import gearskin

bpy.ops.wm.read_factory_settings(use_empty=True)
M = gearskin.make()          # the materials: steel, black steel, brass, leather, enamel ...

BACK = 0.128                 # the small of the back is this far behind the hip bone
UP, X, Y = V((0, 0, 1)), V((1, 0, 0)), V((0, 1, 0))


def around_hips(off, a0, a1, n, z=0.0):
    """Points on a curve that hugs the hips. Angle 0 = straight back, 90 = the side of the hip."""
    rx, ry, out = .176 + off, BACK + off, []
    for i in range(n + 1):
        a = math.radians(a0 + (a1 - a0) * i / n); q = 2 / 2.5
        out.append(V((rx * math.copysign(abs(math.sin(a)) ** q, math.sin(a)), ry * math.copysign(abs(math.cos(a)) ** q, math.cos(a)), z)))
    return out


# ------------------------------------------------------------------ 1. pad and frame
def pad_and_frame():
    # Leather pad: thick, with rolled edges, so metal never touches the back.
    sec = superbox(.056, .0065, 4, 28)
    K.sweep("pad", around_hips(.008, -84, 84, 52, .034), [(y, x) for x, y in sec][::-1], M["leather"], up=(0, 0, 1), fixed_up=True, angle=60)
    for z in (-.012, .080):
        K.stitches(around_hips(.0152, -80, 80, 90, z), lambda p: V((p.x, p.y, 0)), M["thread"])
    # Two forged rails carry everything, wrapping from the back to both launchers.
    bar = fillet([(-.0035, -.0075), (.0035, -.0075), (.0035, .0075), (-.0035, .0075)], .0018, 2)
    for z in (.066, .002):
        K.sweep("rail", around_hips(.0205, -92, 92, 60, z), bar, M["black"], fixed_up=True, angle=40)
    # Riveted clips that hold the pad to the rails.
    for a in (-64, -40, 40, 64):
        p = around_hips(.025, a, a + 1, 1)[0]; F = frame((p.x, p.y, .034), (p.x / .176 ** 2, p.y / BACK ** 2, 0))
        K.plate("clip", F, fillet([(-.009, -.046), (.009, -.046), (.009, -.024), (.006, -.018), (.006, .018), (.009, .024), (.009, .046), (-.009, .046), (-.009, .024), (-.006, .018), (-.006, -.018), (-.009, -.024)], .003, 3), .003, M["steel"])
        for z in (-.034, .034): K.bolt(F @ Matrix.Translation((0, z, .003)), .0036, M["brass"])


# ------------------------------------------------------------------ 2. gearbox and reels
def gearbox():
    F = frame((0, BACK + .020, .042), (0, 1, 0))
    K.body("gearbox", F, [(0, .040, .054, 5), (.012, .043, .057, 5), (.040, .043, .057, 5), (.052, .040, .054, 5), (.058, .034, .048, 4.5)], M["black"], 40, .0012)
    # Brass cover: a turned plate with cooling fins cut as rings, and six bolts round the rim.
    C = F @ Matrix.Translation((0, 0, .057))
    K.lathe("cover", C, [(0, .033), (.004, .033), (.0055, .0315), (.0055, .0262), (.0035, .0255), (.0035, .0236), (.0062, .023), (.0062, .0205), (.0042, .0198), (.0042, .0180), (.0080, .0174), (.0080, .0105), (.0100, .0095), (.0140, .0095), (.0152, .0083), (.0152, .0042), (.0120, .004)], M["brass"], 48)
    for i in range(6):
        a = math.pi * (i + .5) / 3; K.bolt(C @ Matrix.Translation((.0289 * math.cos(a), .0289 * math.sin(a), .0055)), .0026, M["steel"])
    # Four casting lugs with through bolts.
    for sx in (-1, 1):
        for sy in (-1, 1):
            G = F @ Matrix.Translation((sx * .0350, sy * .0465, .010)); K.lathe("lug", G, [(0, .0085), (.038, .0085), (.040, .0075)], M["black"], 20, .0008); K.bolt(G @ Matrix.Translation((0, 0, .040)), .0044, M["steel"], "hex")
    # Pressure gauge on top, tipped back so a team-mate can read it.
    G = frame((0, BACK + .050, .104), (0, .55, .83)); K.lathe("gauge_neck", frame((0, BACK + .048, .094), (0, .1, 1)), [(0, .008), (.004, .008), (.005, .0062), (.012, .0062)], M["brass"], 6, .0006)
    G = G @ Matrix.Translation((0, 0, .004))
    K.lathe("gauge_case", G, [(0, .0135), (.002, .0170), (.0125, .0170)], M["steel"], 36, .0007)
    K.ring("gauge_bezel", G, [(.0095, .0168), (.0095, .0188), (.0145, .0188), (.0155, .0176), (.0155, .0152), (.0130, .0146), (.0118, .0146)], M["brass"], 40)
    K.lathe("gauge_face", G, [(.0118, .0150), (.0128, .0149)], M["ivory"], 36)
    for i in range(11):
        a = math.radians(-120 + 24 * i); R = G @ Matrix.Rotation(-a, 4, "Z"); w = .0005 if i % 5 else .0008
        K.plate("tick", R @ Matrix.Translation((0, .0116, .0127)), [(-w, -.0014), (w, -.0014), (w, .0016), (-w, .0016)], .0003, M["black"], bevel=0)
    K.plate("needle", G @ Matrix.Rotation(math.radians(-50), 4, "Z") @ Matrix.Translation((0, 0, .0134)), [(-.0011, -.0035), (.0011, -.0035), (.0003, .0112), (-.0003, .0112)], .0004, M["black"], bevel=0)
    K.lathe("needle_hub", G @ Matrix.Translation((0, 0, .0128)), [(0, .0019), (.0014, .0019), (.0018, .0013)], M["brass"], 14)


def reel(s):
    """One cable drum: two drilled flanges with the wound steel cable showing between them."""
    F = frame((s * .0455, BACK + .052, .042), (s, 0, 0)); R = .0535
    def flange(at, t, mat):
        holes = [K.circle(.034 * math.cos(math.pi * (i + .25) / 4), .034 * math.sin(math.pi * (i + .25) / 4), .0083 if i % 2 else .0050, 18) for i in range(8)]
        K.plate("flange", F @ Matrix.Translation((0, 0, at)), K.circle(0, 0, R, 64), t, mat, holes + [K.circle(0, 0, .0118, 24)], .0009)
    flange(.0, .0042, M["black"]); flange(.0520, .0048, M["steel"])
    wraps, w0, w1 = 11, .0046, .0516; prof = [(w0, .012)]; step = (w1 - w0) / wraps
    for i in range(wraps):
        for j in range(5): t = j / 4; prof.append((w0 + step * (i + .04 + .92 * t), .0438 + .0021 * math.sin(math.pi * t)))
    prof.append((w1, .012)); K.lathe("cable", F, prof, M["cable"], 44, angle=70)
    # Spokes of the outer hub, brake drum, and the turned brass knob.
    H = F @ Matrix.Translation((0, 0, .0566))
    K.lathe("hub", H, [(0, .0215), (.0035, .0215), (.0048, .0202), (.0048, .0168), (.0080, .0160), (.0115, .0160), (.0125, .0150), (.0125, .0098), (.0100, .0092)], M["black"], 44)
    K.lathe("hub_nut", H @ Matrix.Translation((0, 0, .0095)), [(0, .0080), (.0062, .0080), (.0072, .0070), (.0072, .0036), (.0055, .0034)], M["brass"], 6, .0007)
    for i in range(6):
        a = math.pi * i / 3; K.bolt(H @ Matrix.Translation((.0186 * math.cos(a), .0186 * math.sin(a), .0046)), .0019, M["brass"])
    # Ratchet teeth round the inner flange and the sprung pawl that stops the drum running back.
    n = 32; teeth = []
    for i in range(n): a = 2 * math.pi * i / n; teeth += [((R + .0010) * math.cos(a), (R + .0010) * math.sin(a)), ((R + .0046) * math.cos(a + .02), (R + .0046) * math.sin(a + .02))]
    K.plate("ratchet", F @ Matrix.Translation((0, 0, -.0042)), teeth, .0040, M["steel"], [K.circle(0, 0, .040, 32)], .0004, 1)
    # Cable guard: a bent bar cage over the drum, joined to the frame top and bottom.
    for at in (.0115, .0445):
        pts = [F @ V((.0655 * math.sin(math.radians(t)), .0655 * math.cos(math.radians(t)), at)) for t in range(0, 1)]
        arc = [V((s * (.0455 + at), BACK + .052 + .0665 * math.sin(math.radians(t)), .042 + .0665 * math.cos(math.radians(t)))) for t in range(-52, 196, 10)]
        K.sweep("guard", arc, fillet([(-.0022, -.0040), (.0022, -.0040), (.0022, .0040), (-.0022, .0040)], .0012, 2), M["black"], up=(1, 0, 0), angle=40)
    for t in (-38, 80, 186):
        c = V((s * (.0455 + .0115 - .004), BACK + .052 + .0665 * math.sin(math.radians(t)), .042 + .0665 * math.cos(math.radians(t))))
        K.lathe("guard_bar", frame(c, (s, 0, 0)), [(0, .0040), (.041, .0040)], M["steel"], 16, .0006)


# ------------------------------------------------------------------ 3. gas bottles
def bottles():
    def bottle(z, y, r, half, s):
        F = frame((-s * half, y, z), (s, 0, 0)); L = 2 * half; p = []
        for i in range(9): a = math.pi / 2 * i / 8; p.append((r * .62 * (1 - math.cos(a)) if False else r * .62 - r * .62 * math.cos(a), r * math.sin(a) if i else .0005))
        q = [(L - r * .72 + r * .72 * math.sin(math.pi / 2 * i / 8), .0128 + (r - .0128) * math.cos(math.pi / 2 * i / 8)) for i in range(9)]
        K.lathe("bottle", F, p + q + [(L + .006, .0128)], M["enamel"], 48, angle=50)
        # shoulder band and foot ring in bare steel, where paint always wears off first
        for d in (r * .75, L - r * .95): K.ring("bottle_band", F, [(d, r - .001), (d, r + .0013), (d + .006, r + .0013), (d + .006, r - .001)], M["steel"], 44)
        # valve: collar, body, side outlet, hand wheel
        G = F @ Matrix.Translation((0, 0, L + .005))
        K.lathe("valve_collar", G, [(0, .0148), (.006, .0148), (.007, .0138)], M["brass"], 8, .0008)
        K.lathe("valve_body", G, [(.006, .0100), (.010, .0108), (.018, .0108), (.022, .0085), (.026, .0085)], M["brass"], 28)
        n = 48; wheel = [((.0135 + .0011 * math.cos(8 * 2 * math.pi * i / n)) * math.cos(2 * math.pi * i / n), (.0135 + .0011 * math.cos(8 * 2 * math.pi * i / n)) * math.sin(2 * math.pi * i / n)) for i in range(n)]
        K.plate("valve_wheel", G @ Matrix.Translation((0, 0, .0245)), wheel, .0062, M["black"], bevel=.0011); K.bolt(G @ Matrix.Translation((0, 0, .0307)), .0032, M["steel"])
        return G @ V((0, 0, .014))
    a = bottle(-.050, BACK + .046, .0350, .118, 1); b = bottle(-.119, BACK + .036, .0300, .104, -1)
    # Two sprung clamps hold both bottles to the frame, each with an over-centre latch.
    for x in (-.062, .062):
        ca, cb, ra, rb = V((x, BACK + .046, -.050)), V((x, BACK + .036, -.119)), .0372, .0322; loop = []
        for t in range(-70, 98, 8): loop.append(ca + V((0, math.cos(math.radians(-t + 0)), math.sin(math.radians(-t + 0)))) * -ra if False else ca + V((0, ra * math.cos(math.radians(100 - (t + 70))), ra * math.sin(math.radians(100 - (t + 70))))))
        for t in range(0, 110, 8): loop.append(cb + V((0, rb * math.cos(math.radians(38 - t)), rb * math.sin(math.radians(38 - t)))))
        K.sweep("clamp", loop, fillet([(-.0013, -.0075), (.0013, -.0075), (.0013, .0075), (-.0013, .0075)], .0008, 2), M["black"], up=(1, 0, 0), angle=40)
        L = frame((x, BACK + .0835, -.052), (0, 1, 0))
        K.plate("latch_base", L, fillet([(-.0068, -.017), (.0068, -.017), (.0068, .017), (-.0068, .017)], .002), .0026, M["steel"])
        K.plate("latch_arm", L @ Matrix.Translation((0, 0, .0026)) @ Matrix.Rotation(math.radians(-5), 4, "X"), fillet([(-.0052, -.0145), (.0052, -.0145), (.0052, .008), (.0030, .0145), (-.0030, .0145), (-.0052, .008)], .0018), .0034, M["brass"], bevel=.0010)
        K.lathe("latch_pin", frame((x - .0085, BACK + .0885, -.064), (1, 0, 0)), [(0, .0022), (.017, .0022)], M["steel"], 14, .0005)
        # the hanger from the lower rail down behind the bottles
        H = frame((x, BACK + .0165, -.045), (0, 1, 0)); K.plate("hanger", H, fillet([(-.010, -.075), (.010, -.075), (.013, .055), (-.013, .055)], .004), .0045, M["black"], [K.slot(0, -.052, 0, -.014, .0045), K.slot(0, .004, 0, .026, .0045)])
    return a, b


# ------------------------------------------------------------------ 4. launcher (one hip)
LX, LZ = .216, .040
def launcher():
    F = frame((LX, .094, LZ), (0, -1, 0))                   # its Z runs forward, X is sideways, Y is up
    # Cast receiver: waisted in the middle, flared where the barrel screws in.
    K.body("receiver", F, [(0, .0165, .0205, 4), (.005, .0205, .0245, 5), (.030, .0215, .0260, 5.5), (.040, .0200, .0240, 5), (.082, .0200, .0240, 5), (.092, .0215, .0260, 5), (.112, .0215, .0260, 4), (.121, .0190, .0205, 2.6), (.125, .0180, .0185, 2)], M["black"], 40, .0010)
    # Barrel, with ring vents and a brass crown. The cable's grapnel sits folded in its mouth.
    K.ring("barrel", F, [(.123, .0110), (.123, .0172), (.127, .0184), (.133, .0184), (.135, .0166), (.140, .0166), (.142, .0152), (.146, .0152), (.148, .0166), (.153, .0166), (.155, .0152), (.159, .0152), (.161, .0166), (.166, .0166), (.168, .0152), (.180, .0152), (.180, .0110)], M["steel"], 40)
    K.ring("crown", F, [(.176, .0108), (.176, .0170), (.178, .0182), (.188, .0182), (.194, .0160), (.194, .0122), (.190, .0108)], M["brass"], 40)
    K.lathe("dart", F, [(.150, .0080), (.190, .0080), (.193, .0092), (.198, .0092), (.201, .0074), (.206, .0070), (.226, .0006)], M["steel"], 24, angle=25)
    for i in range(3):                                      # three folded flukes
        R = F @ Matrix.Rotation(2 * math.pi * i / 3 + .5, 4, "Z") @ Matrix.Translation((0, .0066, .203)) @ Matrix.Rotation(math.pi / 2, 4, "Y") @ Matrix.Rotation(math.pi / 2, 4, "Z") @ Matrix.Translation((0, 0, -.0013))
        K.plate("fluke", F @ Matrix.Rotation(2 * math.pi * i / 3 + .5, 4, "Z") @ Matrix(((0, 0, 1, -.0013), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), [(.0055, .200), (.0100, .1985), (.0128, .204), (.0112, .213), (.0050, .2215), (.0030, .2200)], .0026, M["black"], bevel=.0006)
    # Side cover with a lightening pocket, a brass inspection cap and four bolts.
    S = F @ Matrix(((0, 0, 1, .0198), (0, 1, 0, 0), (-1, 0, 0, .061), (0, 0, 0, 1)))   # faces outward; its X runs backward
    K.plate("side_cover", S, fillet([(-.026, -.0150), (.022, -.0150), (.028, -.0080), (.028, .0100), (.022, .0160), (-.018, .0160), (-.026, .0090)], .003), .0036, M["steel"], [K.slot(.004, .0070, .018, .0070, .0032), K.slot(.004, -.0060, .018, -.0060, .0032)])
    for x, y in ((-.0205, -.0100), (.0225, -.0090), (.0225, .0100), (-.0160, .0118)): K.bolt(S @ Matrix.Translation((x, y, .0036)), .0023, M["brass"])
    K.lathe("inspection_cap", S @ Matrix.Translation((-.0110, .0006, .0034)), [(0, .0082), (.0022, .0082), (.0032, .0072), (.0032, .0050), (.0018, .0046), (.0018, .0014)], M["brass"], 32)
    # Gas window on top: five glowing cells you can read by looking down at your hip.
    T = F @ Matrix(((1, 0, 0, 0), (0, 0, 1, .0232), (0, -1, 0, .061), (0, 0, 0, 1)))   # faces up; its Y runs backward
    K.plate("cell_bed", T, fillet([(-.0110, -.0290), (.0110, -.0290), (.0110, .0290), (-.0110, .0290)], .0035), .0022, M["black"])
    holes = [fillet([(-.0068, y - .0040), (.0068, y - .0040), (.0068, y + .0040), (-.0068, y + .0040)], .0014, 3) for y in (-.0204, -.0102, 0, .0102, .0204)]
    K.plate("cell_frame", T @ Matrix.Translation((0, 0, .0022)), fillet([(-.0098, -.0278), (.0098, -.0278), (.0098, .0278), (-.0098, .0278)], .003), .0024, M["steel"], holes, .0005)
    for y in (-.0204, -.0102, 0, .0102, .0204):
        K.body("cell", T @ Matrix.Translation((0, y, .0020)), [(0, .0066, .0038, 6), (.0014, .0066, .0038, 6), (.0021, .0056, .0030, 5)], M["cells"], 20)
    # Release lever and the hinge it turns on.
    K.plate("lever", F @ Matrix(((0, 0, 1, -.0245), (0, 1, 0, 0), (-1, 0, 0, .074), (0, 0, 0, 1))), [(-.0050, -.0040), (0, -.0062), (.0060, -.0040), (.0340, .0110), (.0400, .0170), (.0380, .0200), (.0320, .0170), (.0020, .0045), (-.0040, .0030)], .0036, M["brass"], bevel=.0010)
    K.lathe("lever_pin", frame((LX - .019, .020, LZ), (-1, 0, 0)), [(0, .0040), (.0068, .0040), (.0076, .0032)], M["steel"], 18)
    # Yoke: joins the launcher to both rails.
    for z in (.066, .002):
        K.lathe("yoke", frame((.180, .034, z), (LX - .180, 0, LZ + (.012 if z > .03 else -.012) - z)), [(0, .0072), (.006, .0072), (.008, .0056), (.022, .0056)], M["steel"], 20, .0006)
        K.bolt(frame((.1995, .012, z), (1, 0, 0)) @ Matrix.Translation((0, 0, -.004)), .0042, M["steel"], "hex")
    # Rear cap, where the cable and gas come in.
    K.lathe("rear_cap", F @ Matrix.Rotation(math.pi, 4, "X"), [(-.002, .0150), (.004, .0150), (.0055, .0138), (.0055, .0110), (.012, .0104), (.013, .0092)], M["steel"], 32)


# ------------------------------------------------------------------ 5. blade sheath (one hip)
def sheath():
    cx, cz, y0, L = LX - .002, -.052, -.110, .600
    F = Matrix(((1, 0, 0, cx), (0, 0, 1, cz), (0, 1, 0, 0), (0, 0, 0, 1)))        # placeholder, replaced below
    F = Matrix(((1, 0, 0, cx), (0, 0, 1, y0), (0, 1, 0, cz), (0, 0, 0, 1)))        # Z runs BACK, X sideways, Y up
    hh = lambda d: .0400 - .0085 * (d / L); drop = lambda d: -.030 * (d / L) ** 2   # tapers, and sweeps down a little
    def sec(d, w, extra=0, p=6): return (d, w, hh(d) + extra, p, 0, drop(d))
    K.body("sheath", F, [sec(.012, .0135), sec(.03, .0138), *[sec(.03 + .045 * i, .0138 - .0004 * i) for i in range(1, 12)], sec(.566, .0088)], M["black"], 40, angle=40)
    # Throat: a steel mouth with a rolled lip and three slots, spare blades standing in it.
    K.body("throat", F, [(0, .0162, .0430, 6, 0, 0), (.003, .0172, .0440, 6, 0, 0), (.008, .0172, .0440, 6, 0, 0), (.011, .0158, .0424, 6, 0, 0), (.026, .0158, .0424, 6, 0, 0), (.030, .0148, .0410, 6, 0, 0)], M["steel"], 40, .0008)
    for i in (-1, 0, 1):
        x = i * .0088
        K.plate("blade_slot", F @ Matrix.Translation((x, 0, -.0007)), fillet([(-.0032, -.033), (.0032, -.033), (.0032, .033), (-.0032, .033)], .0018), .0009, M["black"], bevel=.0003)
        K.plate("spare_blade", F @ Matrix(((0, 0, 1, x - .0017), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))), [(-.0265, .004), (.0265, .004), (.0265, -.0130), (.0230, -.0165), (-.0120, -.0165), (-.0120, -.0105), (-.0200, -.0105), (-.0200, -.0165), (-.0240, -.0165), (-.0265, -.0140)], .0034, M["steel"], [K.circle(.010, -.0085, .0032, 14)], .0005)
    # Overlapping armour scales down the outside, each a real bent plate standing off the shell.
    S = F @ Matrix(((0, 0, 1, 0), (0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 0, 1)))        # X runs back, Y up, Z outward
    for side in (1,):
        for i, (a, b) in enumerate(((.052, .192), (.216, .352), (.346, .474))):
            z = .0137 - .0004 * (a + b) / 2 / .045 + .0002; m = (a + b) / 2; h = hh(m) - .0055; d = drop(m); tilt = Matrix.Rotation(-.030 * 2 * m / L / L, 4, "Z")
            G = S @ Matrix.Translation((m, d, z)) @ tilt @ Matrix.Rotation(math.radians(1.0), 4, "Y"); w = (b - a) / 2
            K.plate("scale", G, fillet([(-w, -h), (w - .012, -h), (w + .008, 0), (w - .012, h), (-w, h)] if i != 2 else [(-w + .004, -h), (w - .012, -h), (w + .008, 0), (w - .012, h), (-w + .004, h), (-w + .012, 0)], .004), .0032, (M["enamel"], M["black"], M["black"])[i], [fillet([(-w * .66, -h * .48), (w * .52, -h * .48), (w * .74, 0), (w * .52, h * .48), (-w * .66, h * .48)], .006)] if i == 1 else (), .0009, 3)
            if i == 0:                    # pressed steel badge plate: a rising swallow-tail chevron, our own mark
                for k in range(3):
                    c = -.030 + k * .0170; K.plate("chevron", G @ Matrix.Translation((c, 0, .0030)), fillet([(-.0062, -.0205), (.0002, -.0205), (.0122, 0), (.0002, .0205), (-.0062, .0205), (.0058, 0)], .0012, 3), .0012, M["steel" if k else "brass"], bevel=.0004)
            if i == 1:                    # a leather window, stitched all the way round
                K.plate("window", G @ Matrix.Translation((0, 0, .0004)), fillet([(-w * .70, -h * .54), (w * .56, -h * .54), (w * .80, 0), (w * .56, h * .54), (-w * .70, h * .54)], .006), .0014, M["leather"], bevel=0)
                loop = [G @ V((x, y, .0019)) for x, y in fillet([(-w * .60, -h * .38), (w * .47, -h * .38), (w * .65, 0), (w * .47, h * .38), (-w * .60, h * .38)], .005)]; K.stitches(loop + [loop[0]], (1, 0, 0), M["thread"])
            if i == 2: K.plate("rib", G @ Matrix.Translation((0, 0, .0030)), K.slot(-w * .45, 0, w * .50, 0, .0042), .0016, M["steel"], bevel=.0007)
            for sy in (-1, 1):
                for sx in (-.86, .66): K.bolt(G @ Matrix.Translation((w * sx, sy * (h - .0058), .0032)), .0023, M["brass"])
    # Leather hand-guard strip along the top, where it rubs against coat and sleeve.
    top = [F @ V((0, hh(d) + drop(d) + .0006, d)) for d in [.040 + .0125 * i for i in range(33)]]
    K.sweep("top_strap", top, superbox(.0108, .0017, 4, 16), M["leather"], up=(0, 0, 1), fixed_up=True, angle=60)
    for sx in (-1, 1): K.stitches([p + V((sx * .0066, 0, .0015)) for p in top], (0, 0, 1), M["thread"])
    # Bands with a pinch bolt, and the arms up to the launcher.
    for d in (.040, .205):
        K.body("band", F, [(d - .007, .0168, hh(d) + .0030, 6, 0, drop(d)), (d + .007, .0168, hh(d) + .0030, 6, 0, drop(d))], M["black"], 40, .0009)
        if d < .1:                       # a forged foot bolted through the strap, straight up into the receiver
            q = .112; G = F @ Matrix.Translation((0, hh(q) + drop(q) + .001, q)) @ Matrix.Rotation(-math.pi / 2, 4, "X")
            K.plate("arm_foot", G, fillet([(-.0098, -.024), (.0098, -.024), (.0098, .024), (-.0098, .024)], .004), .0036, M["black"], bevel=.0008)
            for e in (-.0175, .0175): K.bolt(G @ Matrix.Translation((0, e, .0036)), .0034, M["brass"])
            K.body("hang_arm", G, [(.003, .0085, .0125, 4), (.007, .0066, .0098, 4), (.016, .0066, .0098, 4), (.024, .0100, .0140, 4), (.030, .0100, .0140, 4)], M["steel"], 28, .0008)
        else:
            p0 = F @ V((0, hh(d) + drop(d) + .002, d)); K.sweep("hang_strut", K.curve([p0, p0 + V((0, -.004, .016)), V((LX, .084, LZ - .024)), V((LX, .066, LZ - .018))], 8), superbox(.0062, .0045, 4, 16), M["steel"], up=(1, 0, 0), angle=40)
        K.bolt(frame((cx + .0166, y0 + d, cz + drop(d) + hh(d) - .012), (1, 0, 0)), .0032, M["steel"], "hex"); K.bolt(frame((cx + .0166, y0 + d, cz + drop(d) - hh(d) + .012), (1, 0, 0)), .0032, M["steel"], "hex")
    # Chape: the brass-tipped end that takes the knocks, with three drain holes.
    tip = lambda d, w, k, lift=0: (d, w, hh(d) * k, 6 - 2.5 * (1 - k), 0, drop(d) + lift)
    K.body("chape", F, [tip(.506, .0118, 1.03), tip(.516, .0112, 1.02), tip(.548, .0102, .99, .0008), tip(.574, .0090, .86, .0042), tip(.596, .0076, .62, .0095), tip(.612, .0058, .32, .0150), tip(.620, .0040, .10, .0180)], M["black"], 40, .0006)
    K.body("chape_rim", F, [tip(.496, .0128, 1.06), tip(.499, .0138, 1.09), tip(.507, .0138, 1.09), tip(.510, .0126, 1.05)], M["brass"], 40, .0004)
    keel = [F @ V((0, -hh(d) * k + drop(d) + l, d)) for d, k, l in ((.500, 1.03, 0), (.530, 1.0, 0), (.560, .93, .002), (.585, .74, .0065), (.600, .52, .0112), (.613, .26, .0154))]
    K.sweep("keel", K.curve(keel, 5), superbox(.0050, .0026, 4, 14), M["steel"], up=(1, 0, 0), angle=50, scale=lambda t: 1 - .45 * t)
    for i in (-1, 0, 1): K.ring("drain", frame((cx + .0098, y0 + .534 + .013 * (i + 1), cz + drop(.545) + .004 * (i + 1) - .004), (1, 0, 0)), [(-.001, .0026), (-.001, .0048), (.0016, .0048), (.0016, .0026)], M["brass"], 20, .0004)


# ------------------------------------------------------------------ 6. plumbing
def plumbing(va, vb):
    e, h = M["brass"], M["hose"]
    # bottle valves up to the gearbox
    K.hose("hose_a", [va + V((0, .012, .004)), va + V((.004, .030, .030)), (.112, BACK + .118, .020), (.050, BACK + .125, .000), (.026, BACK + .098, .006), (.024, BACK + .082, .014)], .0050, h, e)
    K.hose("hose_b", [vb + V((0, .012, .002)), vb + V((-.010, .034, .016)), (-.128, BACK + .112, -.052), (-.060, BACK + .124, -.012), (-.028, BACK + .100, .004), (-.024, BACK + .082, .014)], .0050, h, e)
    K.CURRENT["side"] = "side"
    # gas and cable from the gearbox round to each launcher
    K.hose("gas_line", [(.018, BACK + .040, .102), (.030, BACK + .036, .124), (.085, BACK + .040, .134), (.158, BACK + .022, .112), (.200, .128, .066), (LX - .004, .112, LZ + .008)], .0046, h, e)
    K.hose("cable_guide", [(.088, BACK + .000, .040), (.122, BACK + .012, .034), (.170, BACK + .004, .030), (.205, .125, .030), (LX + .003, .108, LZ - .006)], .0062, M["cable"], M["steel"], n=12, braid=True)


def build():
    K.CURRENT["side"] = "centre"; pad_and_frame(); gearbox(); va, vb = bottles()
    K.CURRENT["side"] = "side"; reel(1); launcher(); sheath()
    K.CURRENT["side"] = "centre"; plumbing(va, vb)

if __name__ == "__main__":
    mode, out = sys.argv[1], os.path.abspath(sys.argv[2]); os.makedirs(out, exist_ok=True)
    build(); import gearshop
    gearshop.run(mode, out, M)
