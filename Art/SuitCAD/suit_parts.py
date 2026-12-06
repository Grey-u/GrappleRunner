"""
suit_parts.py - the 3D CAD models for the haptic kit (hilt, glove, knee).
=========================================================================

WHAT THIS IS
    Every part of the three builds in the doc's "Build guide" tab, modelled
    in CadQuery (a free, code-based CAD program - like SolidWorks, but you
    type the shapes instead of clicking them). Run build_all.py to turn
    these into STEP files (open in Fusion/SolidWorks/FreeCAD), STL files
    (send to a 3D printer), LEGO-style step pictures and drawings.

HOW TO READ IT
    * All sizes are in MILLIMETRES.
    * Each part is a small function that returns a solid.
    * At the bottom, HILT / GLOVE / KNEE are lists of Part(...) entries.
      Each entry says: what the part is, how many, its colour, where it
      sits when the thing is fully built ("at"), which way it flies in
      the exploded step picture ("explode"), and which build step it
      belongs to ("step").
    * Parts you BUY (motor, battery, boards...) are drawn as simple
      envelopes at their real outside size, so you can check things fit.
      Parts you PRINT are modelled properly, with holes and bosses.

AXES
    Hilt:  Z runs up the grip (pommel at the bottom, head at the top),
           +Y is the front of the grip (where your index finger sits).
    Glove: Z points up off the back of the hand, +Y points to the fingers.
    Knee:  Z runs up the leg, the hinge is at the origin, +X is the
           outside of the knee, +Y is the front of the leg.
"""

import math
from dataclasses import dataclass, field
import cadquery as cq

W = cq.Workplane

# ----------------------------------------------------------------------
# Tiny shape helpers (so the part functions read like a description)
# ----------------------------------------------------------------------

def box(x, y, z, at=(0, 0, 0), r=0.0):
    """A block x*y*z, centred on 'at'. r = rounding on its vertical edges."""
    s = W("XY").box(x, y, z)
    if r:
        s = s.edges("|Z").fillet(r)
    return s.translate(at)


def cyl(d, h, at=(0, 0, 0), axis="Z"):
    """A cylinder of diameter d and length h. 'at' is the centre of the
    START face; it grows along +axis."""
    plane = {"Z": "XY", "X": "YZ", "Y": "XZ"}[axis]
    s = W(plane).circle(d / 2).extrude(h)
    if axis == "Y":          # XZ plane extrudes along -Y, flip it
        s = s.mirror("XZ")
    return s.translate(at)


def oval(w, d, h, z0=0.0):
    """An oval rod (the grip cross-section) w wide, d deep, from z0 up h."""
    return W("XY").ellipse(w / 2, d / 2).extrude(h).translate((0, 0, z0))


# ======================================================================
# 1. THE WEIGHTED HILT
# ======================================================================
# Key sizes, in one place so you can change them and re-run.
GRIP_W, GRIP_D = 32.0, 26.0     # outside of the oval grip
WALL = 2.5                       # shell wall thickness
SHELL_Z0, SHELL_Z1 = 36.0, 140.0 # grip shell runs from here to here (104 mm)
SLUG = (18.0, 12.0, 28.0)        # sliding weight x, y, z (tungsten)
SLUG_HOME_Z = 48.5               # slug's bottom face when "home"
ROD_X = 5.5                      # guide rods sit at x = +-5.5


def hilt_pommel():
    """Printed pommel: holds the N20 motor, takes the tracker screw."""
    body = (W("XY").circle(19).workplane(offset=42).circle(17).loft())
    body = body.faces("<Z").edges().fillet(3)
    # Pocket the grip shell slides into (0.2 mm clearance all round)
    body = body.cut(oval(GRIP_W + 0.4, GRIP_D + 0.4, 6.1, SHELL_Z0))
    # Motor pocket (N20 is 12 x 10 mm), open at the top
    body = body.cut(box(12.4, 10.4, 30, at=(0, 0, 8 + 15)))
    # 1/4-20 brass heat-set insert for the tracker, from underneath
    body = body.cut(cyl(8.0, 7, at=(0, 0, -0.01)))
    # Wire hole for the motor leads to run up the back of the grip
    body = body.cut(cyl(4, 20, at=(0, -8.5, 24)))
    return body


def n20_motor_with_screw():
    """BOUGHT: N20 gear motor with a built-in M3 x 100 lead screw."""
    m = box(12, 10, 24, at=(0, 0, 12 + 12))              # motor + gearbox
    m = m.union(cyl(3, 100, at=(0, 0, 36)))              # the M3 screw
    m = m.union(box(10, 3, 3, at=(0, -6.5, 14)))          # terminal tabs
    return m


def tracker_insert():
    """BOUGHT: 1/4-20 brass heat-set insert (8 mm wide, 6.4 mm long)."""
    return cyl(7.8, 6.4, at=(0, 0, 0.3)).cut(cyl(5.5, 7, at=(0, 0, 0)))


def hilt_rail_plate(z):
    """Printed plate that holds the two guide rods (one at each end)."""
    p = W("XY").ellipse((GRIP_W - 2 * WALL - 0.4) / 2,
                        (GRIP_D - 2 * WALL - 0.4) / 2).extrude(3).translate((0, 0, z))
    for x in (-ROD_X, ROD_X):
        p = p.cut(cyl(3.05, 4, at=(x, 0, z - 0.5)))      # press-fit rod holes
    p = p.cut(cyl(4.0, 4, at=(0, 0, z - 0.5)))           # lead screw passes
    p = p.cut(cyl(4.0, 4, at=(0, -8.0, z - 0.5)))        # wire pass
    return p


def guide_rod(x):
    """BOUGHT: 3 mm silver-steel rod, cut to 95 mm."""
    return cyl(3, 95, at=(x, 0, 42))


def limit_switch():
    """BOUGHT: 6 x 6 mm tactile switch used as the 'home' switch."""
    s = box(6, 6, 3.5, at=(0, -4.5, 45 + 1.75))
    return s.union(cyl(3.5, 1.5, at=(0, -4.5, 48.5)))


def slug():
    """BOUGHT then drilled: the sliding weight. Tungsten (about 115 g)."""
    x, y, z = SLUG
    s = box(x, y, z, at=(0, 0, z / 2), r=1.0)
    for rx in (-ROD_X, ROD_X):
        s = s.cut(cyl(3.3, z + 2, at=(rx, 0, -1)))       # slides on the rods
    s = s.cut(cyl(2.5, z + 2, at=(0, 0, -1)))            # tapped M3 for screw
    return s


def hilt_shell_half(front=True):
    """Printed grip shell, split front/back. Six M2 screws join the halves."""
    h = SHELL_Z1 - SHELL_Z0
    shell = oval(GRIP_W, GRIP_D, h, SHELL_Z0).cut(
        oval(GRIP_W - 2 * WALL, GRIP_D - 2 * WALL, h + 2, SHELL_Z0 - 1))
    # Screw bosses straddling the split line
    for x in (-11.6, 11.6):
        for z in (52, 92, 130):
            boss = cyl(4.8, 7, at=(x, 0, z), axis="Y")
            shell = shell.union(boss).union(cyl(4.8, 7, at=(x, -7, z), axis="Y"))
    # Keep only the front (y > 0) or the back (y < 0) half
    keep = box(60, 30, 200, at=(0, 15 if front else -15, 90))
    shell = shell.intersect(keep)
    # Screw holes through the bosses
    for x in (-11.6, 11.6):
        for z in (52, 92, 130):
            shell = shell.cut(cyl(1.9 if front else 2.4, 20, at=(x, -10, z), axis="Y"))
    if front:
        # Window for the trigger button under your index finger
        shell = shell.cut(box(6.6, 10, 6.6, at=(0, 12, 126)))
    return shell


def hilt_head_body():
    """Printed head block: holds the fixed weight, exciter, battery, boards."""
    b = box(44, 34, 56, at=(0, 0, 134 + 28), r=6)
    b = b.faces(">Z").edges().fillet(1.0)
    b = b.cut(oval(GRIP_W + 0.4, GRIP_D + 0.4, 6.0, 134 - 0.01))  # grip socket
    b = b.cut(box(39, 29, 50, at=(0, 0, 142 + 25)))                 # hollow
    b = b.cut(cyl(5, 4, at=(0, -9, 139)))                           # wire hole
    b = b.cut(box(6.6, 10, 6.6, at=(0, -16, 152)))                  # thumb button
    b = b.cut(box(10, 10, 4.0, at=(21, 0, 184.3)))                  # USB-C slot
    return b


def hilt_head_lid():
    """Printed lid. Two M2 screws go down into the tapped steel bars."""
    lid = box(44, 34, 3, at=(0, 0, 191.5), r=6).faces(">Z").edges().fillet(1.0)
    lid = lid.cut(box(34, 8, 1.6, at=(0, 0, 192.4)))   # blade-mount groove (looks)
    for x in (-16.5, 16.5):
        lid = lid.cut(cyl(2.3, 5, at=(x, 0, 189)))
    return lid


def steel_bar(x):
    """BOUGHT/CUT: fixed steel weight bar 6 x 26 x 28 mm, tapped M2 on top."""
    return box(6, 26, 28, at=(x, 0, 142 + 14)).cut(cyl(1.6, 6, at=(x, 0, 165)))


def exciter():
    """BOUGHT: 25 mm voice-coil exciter, glued to the head floor."""
    e = cyl(25, 7, at=(0, 0, 142))
    return e.union(cyl(30, 1.5, at=(0, 0, 142)))  # bonding ring


def battery():
    """BOUGHT: 1S LiPo, 702535 size (7 x 25 x 35 mm, about 500 mAh)."""
    return box(35, 25, 7, at=(0, 0, 171 + 3.5), r=1)


def carrier_board():
    """Perfboard carrying the XIAO ESP32-S3 on top, DRV8833 + PAM8302 under."""
    b = box(36, 26, 1.6, at=(0, 0, 181.8))
    b = b.union(box(21, 17.5, 3.5, at=(5, 0, 184.4)))                 # XIAO
    b = b.union(box(9, 7.5, 3.2, at=(19, 0, 184.2)))                  # its USB-C
    b = b.union(box(15, 12.5, 1.6, at=(-9, 6, 180.2)))                # DRV8833
    b = b.union(box(17, 11, 1.6, at=(8, -7, 180.2)))                  # PAM8302
    return b


def tact_button(at, axis_sign):
    """BOUGHT: 6 x 6 mm tactile button with a cap."""
    x, y, z = at
    b = box(6, 3.5, 6, at=(x, y, z))
    return b.union(cyl(4, 3, at=(x, y + axis_sign * 1.75, z), axis="Y").translate(
        (0, 0 if axis_sign > 0 else -3, 0)))


def tracker_puck():
    """BOUGHT: VR tracker (Vive-Tracker-sized envelope) on the 1/4-20 screw."""
    t = cyl(70, 28, at=(0, 0, -34))
    t = t.faces("<Z").edges().fillet(6)
    return t.union(cyl(6.3, 8, at=(0, 0, -6)))


# ======================================================================
# 2. THE FORCE-FEEDBACK GLOVE (back-of-hand unit)
# ======================================================================
FINGER_X = (-21.0, -7.0, 7.0, 21.0)
THUMB_POS, THUMB_ANG = (-39.0, -14.0), 38.0


def glove_base():
    """Printed base plate that straps to the back of the hand."""
    plate = box(70, 60, 3, at=(0, 6, 1.5), r=6)
    wing = box(30, 34, 3, at=(0, 0, 1.5), r=6).rotate((0, 0, 0), (0, 0, 1), THUMB_ANG)
    plate = plate.union(wing.translate((THUMB_POS[0] + 4, THUMB_POS[1] + 4, 0)))
    for x in (-30, 30):                                   # strap slots
        plate = plate.cut(box(3.2, 22, 5, at=(x, 2, 1.5)))
    # Locating ribs that the servos sit between
    for x in FINGER_X:
        for dx in (-6.6, 6.6):
            plate = plate.union(box(1.0, 20, 3, at=(x + dx, -2, 4.5)))
    for dx in (-6.6, 6.6):
        rib = box(1.0, 20, 3, at=(dx, -2, 4.5))
        plate = plate.union(rib.rotate((0, 0, 0), (0, 0, 1), THUMB_ANG)
                            .translate((THUMB_POS[0], THUMB_POS[1], 0)))
    # Holes for the cover screws
    for p in ((-32, 32), (32, 32), (32, -20), (-14, -22)):
        plate = plate.cut(cyl(2.2, 6, at=(p[0], p[1], -1)))
    return plate


def finger_unit_servo():
    """BOUGHT: MG90S metal-gear servo, body standing on the plate."""
    s = box(12.2, 22.8, 22.7, at=(0, -2, 3 + 11.35))
    s = s.union(box(12.2, 32.2, 2.5, at=(0, -2, 3 + 16.5)))    # mounting tabs
    s = s.union(cyl(5, 4, at=(0, 4, 25.7)))                     # output boss
    s = s.union(box(4, 15, 1.6, at=(0, 11, 30.5)))              # arm, points at spool
    return s


def finger_unit_spool():
    """Printed spool housing (LucidGloves style): spool on a 10 k pot, a
    recoil spring inside, and a ratchet ring the servo arm can block."""
    h = cyl(20, 9, at=(-4.5, 22, 14), axis="X")                 # housing
    h = h.union(box(9, 14, 3, at=(0, 22, 4.5)))                 # foot
    h = h.cut(cyl(4, 30, at=(0, 22, 14), axis="Y").translate((0, -15, 0)))  # string exit
    teeth = cyl(22, 1.6, at=(4.5, 22, 14), axis="X")            # ratchet ring
    return h.union(teeth)


def finger_ring():
    """Printed finger ring with a string anchor on top."""
    r = cyl(21, 8, at=(0, 0, -4), axis="Y").cut(cyl(17, 10, at=(0, -1, -4), axis="Y"))
    return r.union(box(5, 8, 3, at=(0, 4, 7)))


def glove_cover():
    """Printed cover: clips over all five units, holes let the strings out."""
    outer = box(74, 64, 34, at=(0, 6, 3 + 17), r=10).faces(">Z").edges().fillet(5)
    inner = box(70, 60, 32, at=(0, 6, 3 + 14), r=8)
    c = outer.cut(inner)
    for x in FINGER_X:
        c = c.cut(cyl(4, 10, at=(x, 34, 14), axis="Y"))
    return c


def wrist_pod():
    """Printed wrist pod: XIAO ESP32-S3 + 1S battery for the glove."""
    p = box(44, 32, 14, at=(0, 0, 7), r=5).faces(">Z").edges().fillet(3)
    p = p.cut(box(40, 28, 12, at=(0, 0, 8)))
    for y in (-11, 11):
        p = p.cut(box(50, 3, 4, at=(0, y, 2)))   # strap slots
    return p


def palm_pad():
    """Printed TPU palm pad with a pocket for the LRA buzzer (10 mm)."""
    p = box(46, 36, 4, at=(0, 0, 2), r=8)
    return p.cut(cyl(10.4, 3.2, at=(0, 0, 1)))


def lra():
    """BOUGHT: 10 mm LRA vibration motor."""
    return cyl(10, 3, at=(0, 0, 1))


# ======================================================================
# 3. THE KNEE BRAKE MODULE
# ======================================================================
BAR_W, BAR_T, BAR_L = 16.0, 3.0, 170.0


def brace_bar(upper=True):
    """BOUGHT brace side bar (aluminium) with its round hinge plate.
    Upper = thigh bar (fixed), lower = shin bar (turns with the knee)."""
    x0 = 0.0 if upper else BAR_T
    zc = BAR_L / 2 if upper else -BAR_L / 2
    bar = box(BAR_T, BAR_W, BAR_L, at=(x0 + BAR_T / 2, 0, zc))
    disc = cyl(38, BAR_T, at=(x0, 0, 0), axis="X")
    b = bar.union(disc).cut(cyl(6.2, 10, at=(-1, 0, 0), axis="X"))
    if upper:
        b = b.union(cyl(4, 4, at=(BAR_T, 13 * math.cos(math.radians(200)),
                                   13 * math.sin(math.radians(200))), axis="X"))  # stop pin
        for z in (35, 60):                                   # bracket bolt holes
            b = b.cut(cyl(4.2, 10, at=(-1, 0, z), axis="X"))
    else:
        # Arc slot the stop pin runs in: limits the knee to 0-130 degrees
        slot = W("YZ").workplane(offset=x0 - 0.5)
        for a in range(200, 331, 5):
            r = math.radians(a)
            b = b.cut(cyl(4.4, BAR_T + 1, at=(x0 - 0.5, 13 * math.cos(r), 13 * math.sin(r)), axis="X"))
        for z in (-14, -28):                                 # hub bolt holes
            b = b.cut(cyl(4.2, 10, at=(-1, 0, z), axis="X"))
    return b


def hinge_pin():
    """BOUGHT: 6 mm D-shaft pin, pressed into the shin side, turns with it."""
    return cyl(6, 26, at=(-6.5, 0, 0), axis="X")


def knee_hub():
    """Printed hub: bolts to the shin bar, grips the brake shaft (D-bore)."""
    h = cyl(30, 8, at=(2 * BAR_T, 0, 0), axis="X")
    h = h.union(box(8, 12, 30, at=(2 * BAR_T + 4, 0, -16)))
    h = h.cut(cyl(10.1, 20, at=(0, 0, 0), axis="X"))             # brake shaft
    h = h.union(box(8, 3, 3, at=(2 * BAR_T + 4, 4.0, 0)))        # D-flat key
    for z in (-14, -28):
        h = h.cut(cyl(4.2, 20, at=(0, 0, z), axis="X"))
    return h


def brake():
    """BOUGHT: small magnetic-particle brake, about 2 N.m (50 x 36 mm body)."""
    b = cyl(50, 36, at=(16, 0, 0), axis="X")
    b = b.union(cyl(10, 12, at=(4, 0, 0), axis="X"))             # shaft
    b = b.union(cyl(20, 3, at=(13, 0, 0), axis="X"))             # pilot
    return b


def brake_bracket():
    """Printed (or aluminium) bracket: holds the brake's back face to the
    thigh bar so the body can't spin."""
    back = box(4, 40, 40, at=(54, 0, 0), r=0)
    arm = box(4, 16, 75, at=(54, 0, 52))
    foot = box(52, 16, 4, at=(29, 0, 87.5))
    leg_ = box(4, 16, 40, at=(5, 0, 70))
    br = back.union(arm).union(foot).union(leg_)
    for z in (35, 60):
        br = br.cut(cyl(4.2, 10, at=(0, 0, z), axis="X"))
    for a in (90, 210, 330):
        r = math.radians(a)
        br = br.cut(cyl(3.4, 10, at=(50, 15 * math.cos(r), 15 * math.sin(r)), axis="X"))
    return br


def sensor_cap():
    """Printed cap on the inside of the knee: holds the AS5600 board
    1.5 mm from the magnet on the end of the hinge pin."""
    c = cyl(34, 9, at=(-12, 0, 0), axis="X")
    c = c.cut(cyl(30, 7, at=(-10, 0, 0), axis="X"))
    c = c.cut(box(4, 6, 40, at=(-11, 0, -20)))                   # cable slot
    return c


def as5600_board():
    """BOUGHT: AS5600 magnetic angle sensor board (23 x 23 mm)."""
    return box(1.6, 23, 23, at=(-8.3, 0, 0)).union(box(1, 5, 5, at=(-7.0, 0, 0)))


def magnet():
    """BOUGHT: 6 x 2.5 mm diametric magnet, glued on the pin end."""
    return cyl(6, 2.5, at=(-6.5 - 2.5, 0, 0), axis="X").translate((2.5 - 2.5, 0, 0))


def cuff(upper=True):
    """BOUGHT brace cuff (plastic), wraps the front of the thigh or shin."""
    R = 66.0
    z0 = 90 if upper else -150
    ring = cyl(2 * R + 6, 60, at=(-R, 0, z0)).cut(cyl(2 * R, 62, at=(-R, 0, z0 - 1)))
    keep = box(140, 150, 70, at=(-R + 40, 0, z0 + 30))
    return ring.intersect(keep)


def sensor_pod():
    """Printed pod for one ICM-45686 motion sensor board + strap loops."""
    p = box(34, 12, 26, at=(0, 6, 13), r=0).edges("|Y").fillet(4)
    p = p.cut(box(28, 9, 20, at=(0, 6.5, 13)))
    return p


def solenoid_pod():
    """Printed pod with a 12 V push-pull solenoid and a padded tip."""
    p = box(26, 34, 26, at=(0, 17, 0)).edges("|Y").fillet(5)
    sol = box(16, 30, 16, at=(0, 17, 0))
    tip = cyl(14, 6, at=(0, -4, 0), axis="Y").edges("<Y").fillet(3)
    return p.cut(sol.translate((0, 1, 0))).union(sol).union(tip)


def insole():
    """Foam insole with two FSR 406 pads (heel and ball of foot)."""
    pts = [(0, 0), (40, -10), (90, -12), (170, -16), (230, -12), (255, 0),
           (250, 30), (215, 48), (150, 42), (90, 38), (35, 42), (5, 30)]
    s = W("XY").spline(pts, includeCurrent=False, periodic=True).close().extrude(6)
    return s


def fsr():
    """BOUGHT: FSR 406 square force sensor with its tail."""
    return box(38, 38, 0.6, at=(0, 0, 0.3)).union(box(7, 40, 0.6, at=(0, 39, 0.3)))


# ======================================================================
# Assembly lists
# ======================================================================
@dataclass
class Part:
    key: str            # short id used for file names
    name: str           # what you call it in the shop
    shape: object       # the CadQuery solid
    color: str
    step: int           # build step it is added in
    explode: tuple = (0, 0, 0)   # how far it flies out in that step's picture
    qty: int = 1
    printed: bool = False
    material: str = ""
    density: float = 1.0         # g/cm3, for the mass table


STEEL, TUNG, PETG, ALU = 7.85, 19.0, 1.0, 2.7   # PETG ~1.0 effective at 40% infill
C_PRINT, C_PRINT2, C_BOUGHT = "#f2a33a", "#4a8fd8", "#7d8590"
C_STEEL, C_BOARD, C_RED = "#b8bec6", "#2f8a4b", "#d94a3d"


def hilt_parts():
    P = []
    P += [Part("pommel", "Pommel", hilt_pommel(), C_PRINT, 1, (0, 0, -40), 1, True, "PETG", PETG),
          Part("insert", "1/4-20 heat-set insert", tracker_insert(), "#c9a227", 1, (0, 0, -60), 1, density=8.5),
          Part("motor", "N20 motor with M3 x 100 lead screw", n20_motor_with_screw(), C_BOUGHT, 1, (0, 0, 70), 1, density=2.0)]
    P += [Part("railplate_lo", "Rail plate (bottom)", hilt_rail_plate(42), C_PRINT2, 2, (0, 0, 70), 1, True, "PETG", PETG),
          Part("switch", "6 mm tactile switch (home)", limit_switch(), C_RED, 2, (0, -25, 60), 1, density=2.0),
          Part("rod_l", "3 mm steel guide rod, 95 mm", guide_rod(-ROD_X), C_STEEL, 2, (0, 0, 130), 2, density=STEEL),
          Part("rod_r", "3 mm steel guide rod, 95 mm", guide_rod(ROD_X), C_STEEL, 2, (0, 0, 130), 0, density=STEEL)]
    P += [Part("slug", "Tungsten slug 18 x 12 x 28, drilled", slug().translate((0, 0, SLUG_HOME_Z)), "#5b5f66", 3, (0, 0, 120), 1, material="tungsten", density=TUNG),
          Part("railplate_hi", "Rail plate (top)", hilt_rail_plate(137), C_PRINT2, 3, (0, 0, 80), 1, True, "PETG", PETG)]
    P += [Part("shell_f", "Grip shell, front half", hilt_shell_half(True), C_PRINT, 4, (0, 60, 0), 1, True, "PETG", PETG),
          Part("shell_b", "Grip shell, back half", hilt_shell_half(False), C_PRINT, 4, (0, -60, 0), 1, True, "PETG", PETG),
          Part("trigger", "6 mm button (trigger)", tact_button((0, 10.5, 126), 1), C_RED, 4, (0, 100, 0), 1, density=2.0)]
    P += [Part("head", "Head block", hilt_head_body(), C_PRINT, 5, (0, 0, 55), 1, True, "PETG", PETG),
          Part("bar_l", "Steel weight bar 6 x 26 x 28, tapped M2", steel_bar(-16.5), C_STEEL, 5, (0, 0, 160), 2, material="steel", density=STEEL),
          Part("bar_r", "Steel weight bar", steel_bar(16.5), C_STEEL, 5, (0, 0, 160), 0, material="steel", density=STEEL),
          Part("exciter", "25 mm voice-coil exciter", exciter(), "#3b3f46", 5, (0, 0, 120), 1, density=3.0)]
    P += [Part("battery", "1S LiPo 702535 (~500 mAh)", battery(), "#3c6fb5", 6, (0, 0, 60), 1, density=2.2),
          Part("board", "Carrier: XIAO ESP32-S3, DRV8833, PAM8302", carrier_board(), C_BOARD, 6, (0, 0, 85), 1, density=1.8),
          Part("thumb", "6 mm button (thumb)", tact_button((0, -14.5, 152), -1), C_RED, 6, (0, -40, 0), 1, density=2.0)]
    P += [Part("lid", "Head lid", hilt_head_lid(), C_PRINT2, 7, (0, 0, 50), 1, True, "PETG", PETG)]
    P += [Part("tracker", "VR tracker", tracker_puck(), "#5a5f68", 8, (0, 0, -55), 1, density=0.0)]
    return P


def hilt_steps_offset(parts):
    """Step 5-7 build the head on its own, then it drops onto the grip."""
    return parts


def glove_parts():
    P = [Part("gbase", "Glove base plate", glove_base(), C_PRINT, 1, (0, 0, -30), 1, True, "PETG", PETG)]
    for i, x in enumerate(FINGER_X):
        P.append(Part(f"servo{i}", "MG90S metal-gear servo", finger_unit_servo().translate((x, 0, 0)),
                      "#30343a", 2, (0, 0, 55), 5 if i == 0 else 0, density=1.5))
    P.append(Part("servo4", "MG90S metal-gear servo", finger_unit_servo().rotate((0, 0, 0), (0, 0, 1), THUMB_ANG)
                  .translate((THUMB_POS[0], THUMB_POS[1], 0)), "#30343a", 2, (0, 0, 55), 0, density=1.5))
    for i, x in enumerate(FINGER_X):
        P.append(Part(f"spool{i}", "Spool unit (pot + spring + ratchet)", finger_unit_spool().translate((x, 0, 0)),
                      C_PRINT2, 3, (0, 0, 70), 5 if i == 0 else 0, True, "PETG", PETG))
    P.append(Part("spool4", "Spool unit", finger_unit_spool().rotate((0, 0, 0), (0, 0, 1), THUMB_ANG)
                  .translate((THUMB_POS[0], THUMB_POS[1], 0)), C_PRINT2, 3, (0, 0, 70), 0, True, "PETG", PETG))
    for i, x in enumerate(FINGER_X):
        P.append(Part(f"ring{i}", "Finger ring", finger_ring().translate((x, 75 + (8 if i in (1, 2) else 0), 10)),
                      C_PRINT, 4, (0, 25, 0), 5 if i == 0 else 0, True, "PETG", PETG))
    P.append(Part("ring4", "Finger ring", finger_ring().rotate((0, 0, 0), (0, 0, 1), THUMB_ANG)
                  .translate((-60, 18, 10)), C_PRINT, 4, (-15, 15, 0), 0, True, "PETG", PETG))
    P.append(Part("cover", "Glove cover", glove_cover(), C_PRINT, 5, (0, 0, 60), 1, True, "PETG", PETG))
    P.append(Part("pod", "Wrist pod (XIAO ESP32-S3 + battery)", wrist_pod().translate((0, -75, 0)), C_PRINT2, 6, (0, -30, 0), 1, True, "PETG", PETG))
    P.append(Part("pad", "Palm pad (TPU)", palm_pad().translate((0, 10, -45)), "#d9d4c7", 6, (0, 0, -25), 1, True, "TPU", 1.2))
    P.append(Part("lra", "10 mm LRA buzzer", lra().translate((0, 10, -45)), "#3b3f46", 6, (0, 0, -45), 1, density=3.0))
    return P


def hex_bolt(d, length, head_x, y, z, inward=-1):
    """BOUGHT: a hex bolt lying along X. Head's inner face at head_x; the
    shank goes towards -X (inward=-1) or +X."""
    af = {3: 5.5, 4: 7.0}[d]
    hh = 0.7 * d
    head = W("YZ").polygon(6, af / math.cos(math.radians(30))).extrude(hh)
    head = head.translate((head_x if inward < 0 else head_x - hh, y, z))
    shank = cyl(d, length, at=(head_x - length if inward < 0 else head_x, y, z), axis="X")
    return head.union(shank)


def nut(d, face_x, y, z):
    af = {3: 5.5, 4: 7.0}[d]
    n = W("YZ").polygon(6, af / math.cos(math.radians(30))).extrude(0.8 * d).translate((face_x - 0.8 * d, y, z))
    return n.cut(cyl(d, 10, at=(face_x - 5, y, z), axis="X"))


def knee_parts():
    """Build order is the step number. Explode = where it floats from in that step's picture."""
    P = [Part("thighbar", "Thigh bar (from the brace)", brace_bar(True), C_STEEL, 1, (0, 0, 40), 1, material="aluminium", density=ALU),
         Part("shinbar", "Shin bar (from the brace)", brace_bar(False), C_STEEL, 1, (0, 0, -40), 1, material="aluminium", density=ALU),
         Part("pin", "6 mm hinge pin, 26 mm long", hinge_pin(), "#5b5f66", 1, (-70, 0, 0), 1, density=STEEL)]
    P += [Part("magnet", "6 x 2.5 mm round magnet", magnet(), C_RED, 2, (-40, 0, 0), 1, density=7.5)]
    P += [Part("as5600", "AS5600 angle sensor board", as5600_board(), C_BOARD, 3, (-45, 0, 0), 1, density=1.8),
          Part("cap", "Sensor cap (printed)", sensor_cap(), C_PRINT2, 3, (-80, 0, 0), 1, True, "PETG", PETG)]
    P += [Part("hub", "Brake hub (printed)", knee_hub(), C_PRINT, 4, (50, 0, 0), 1, True, "PETG or nylon", PETG),
          Part("hubbolt1", "M4 x 20 bolt + nut", hex_bolt(4, 20, 14, 0, -14).union(nut(4, 0, 0, -14)), "#8a9099", 4, (75, 0, 0), 2, density=STEEL),
          Part("hubbolt2", "M4 x 20 bolt + nut", hex_bolt(4, 20, 14, 0, -28).union(nut(4, 0, 0, -28)), "#8a9099", 4, (75, 0, 0), 0, density=STEEL)]
    P += [Part("brake", "Magnetic-particle brake, ~2 N.m", brake(), "#30343a", 5, (70, 0, 0), 1, density=4.0)]
    P += [Part("bracket", "Brake bracket (printed)", brake_bracket(), C_PRINT2, 6, (60, 0, 0), 1, True, "PETG-CF or aluminium", PETG)]
    for i, a in enumerate((90, 210, 330)):
        r = math.radians(a)
        P.append(Part(f"brscrew{i}", "M3 x 10 screw", hex_bolt(3, 10, 56, 15 * math.cos(r), 15 * math.sin(r)),
                      "#8a9099", 6, (95, 0, 0), 3 if i == 0 else 0, density=STEEL))
    for i, z in enumerate((35, 60)):
        P.append(Part(f"brbolt{i}", "M4 x 16 bolt + nut", hex_bolt(4, 16, 7, 0, z).union(nut(4, 0, 0, z)),
                      "#8a9099", 6, (45, 0, 0), 2 if i == 0 else 0, density=STEEL))
    P += [Part("cuff_t", "Thigh cuff (from the brace)", cuff(True), "#d9d4c7", 7, (-40, 0, 30), 1, density=1.0),
          Part("cuff_s", "Shin cuff (from the brace)", cuff(False), "#d9d4c7", 7, (-40, 0, -30), 1, density=1.0),
          Part("pod_t", "Sensor pod (thigh)", sensor_pod().rotate((0, 0, 0), (0, 0, 1), -50).translate((-66 + 72 * math.cos(math.radians(50)), 72 * math.sin(math.radians(50)), 112)), C_PRINT, 7, (30, 40, 0), 2, True, "PETG", PETG),
          Part("pod_s", "Sensor pod (shin)", sensor_pod().rotate((0, 0, 0), (0, 0, 1), -50).translate((-66 + 72 * math.cos(math.radians(50)), 72 * math.sin(math.radians(50)), -128)), C_PRINT, 7, (30, 40, 0), 0, True, "PETG", PETG),
          Part("sol", "Solenoid pod (shin tap)", solenoid_pod().translate((-66, 72, -95)), C_RED, 7, (0, 50, 0), 1, True, "PETG", PETG)]
    return P


def foot_parts():
    P = [Part("insole", "Foam insole", insole(), "#d9d4c7", 1, (0, 0, -20), 1, density=0.2),
         Part("fsr_heel", "FSR 406 (heel)", fsr().translate((35, 16, 6)), C_BOARD, 1, (0, 0, 30), 2, density=1.2),
         Part("fsr_ball", "FSR 406 (ball of foot)", fsr().rotate((0, 0, 0), (0, 0, 1), 0).translate((185, 16, 6)), C_BOARD, 1, (0, 0, 30), 0, density=1.2)]
    return P


ASSEMBLIES = {"hilt": hilt_parts, "glove": glove_parts, "knee": knee_parts}
