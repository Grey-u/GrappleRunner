"""
suit_diagrams.py - the labelled pictures of the kit ON the EXIT SUIT.
=====================================================================

Makes, in ../out/suit/:
  01_what_gets_added.png   the whole suit with every addition numbered
  02_how_it_fits.png       front, side and back
  03_fit_closeups.png      knee brake, harness bolts, glove, skin cut-away
  04_sensor_map.png        where every sensor and tapper sits, front and back
  05_getting_in.png        how a player gets in and plays, step by step
Run:  python3 suit_diagrams.py
"""
import os, math, textwrap
import numpy as np
import pyvista as pv
import vtk
from PIL import Image, ImageDraw, ImageFont
import render_suit as R
import fit as F
import scene as S

OUT = R.OUT
import sys as _sys
_sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import style as ST
BLUE = ST.INK


def font(sz, bold=False):
    return ST.body_b(sz) if bold else ST.body(sz)


def project(p, size, pt):
    c = vtk.vtkCoordinate()
    c.SetCoordinateSystemToWorld()
    c.SetValue(*[float(v) for v in pt])
    x, y = c.GetComputedDoubleDisplayValue(p.renderer)
    return x, size[1] - y


def render(size, anchors=None, **kw):
    p, img = R.scene(size=size, **kw)
    pts = {k: project(p, size, v) for k, v in (anchors or {}).items()}
    p.close()
    return Image.fromarray(img), pts


def item(name):
    L = R.layers()
    for k in ("harness", "skin", "sensors", "knee", "hands", "packs", "rigsens"):
        for it in L[k]:
            if it.get("name") == name:
                return np.array(it["mesh"].center)
    raise KeyError(name)


def vis_point(name, view, z=None, zwin=25, nth=0):
    """A point on part 'name' that faces the camera (so a label dot lands on it)."""
    L = R.layers()
    meshes = [it["mesh"] for k in ("harness", "skin", "sensors", "knee", "hands", "packs") for it in L[k]
              if it.get("name") == name]
    P = np.asarray(meshes[nth].points)
    if z is not None:
        sel = P[np.abs(P[:, 2] - z) < zwin]
        P = sel if len(sel) else P
    v = np.array(view, float); v /= np.linalg.norm(v)
    return P[np.argmax(P @ v)]


def num_badge(d, xy, n, r=17, fill=None):
    ST.number(d, xy, n, r=r)


def callouts(img, pts, labels, left_ids=None, right_ids=None, margin=520, title=None, subtitle=None):
    """Numbered labels down both sides, each with a leader line to its part.
    labels: {n: (anchor key, bold title, plain description)}. Sides are picked
    from where the part is on the picture, so lines don't cross the body."""
    W, H = img.size
    page = Image.new("RGB", (W + 2 * margin, H + 150), "white")
    page.paste(img, (margin, 150))
    d = ImageDraw.Draw(page)
    if title:
        ST.header(d, 40, 24, title, page.width - 80, size=34)
    if subtitle:
        d.text((40, 100), subtitle, font=ST.light(24), fill=ST.INK)
    ids = list(labels)
    L = [i for i in ids if pts[labels[i][0]][0] < W / 2]
    Rr = [i for i in ids if i not in L]
    for side, grp in (("L", L), ("R", Rr)):
        grp = sorted(grp, key=lambda i: pts[labels[i][0]][1])
        # put each label level with its part, then push apart so none overlap
        ys = [min(max(pts[labels[i][0]][1] + 150, 230), H + 100) for i in grp]
        gap = 86
        for j in range(1, len(ys)):
            ys[j] = max(ys[j], ys[j - 1] + gap)
        if ys and ys[-1] > H + 110:
            ys[-1] = H + 110
            for j in range(len(ys) - 2, -1, -1):
                ys[j] = min(ys[j], ys[j + 1] - gap)
        for y, i in zip(ys, grp):
            key, t, desc = labels[i]
            ax, ay = pts[key]
            ax += margin; ay += 150
            bx = margin - 40 if side == "L" else W + margin + 40
            y = float(y)
            d.line([(ax, ay), (bx, y)], fill=ST.INK, width=1)
            d.ellipse([ax - 4, ay - 4, ax + 4, ay + 4], fill=ST.INK)
            num_badge(d, (bx, y), i)
            lines = [(t, True)] + [(ln, False) for ln in textwrap.wrap(desc, 34)]
            yy = y - 16
            for j, (ln, b) in enumerate(lines):
                f = ST.body_b(25) if b else ST.body(22)
                if side == "L":
                    w = d.textlength(ln, font=f)
                    d.text((bx - 34 - w, yy + 28 * j), ln, font=f, fill=ST.INK)
                else:
                    d.text((bx + 34, yy + 28 * j), ln, font=f, fill=ST.INK)
    return page


# ----------------------------------------------------------------------
def what_gets_added():
    m, J = F.get_body()
    anchors = {
        "belt": item("belt") + [0, -170, 0],
        "legloop": item("legloop_l") + [40, -70, 0],
        "shoulder": item("shoulder_1"),
        "bolts": np.array([150, 75, 1150]),
        "skin": item("forearm_l") if False else item("thigh_l") + [40, -80, 0],
        "imu": item("imu_shin_l"),
        "tap": item("tap_shin_r"),
        "buzz": np.array([60, -170, 1540]),
        "emg": item("emg_r"),
        "glove": item("glove_cover_l"),
        "wrist": item("wristpod_r"),
        "knee": item("knee_brake_l"),
        "pack": item("legpack") if True else None,
        "hilt": item("hilt_head_r"),
        "rigrot": np.array([0, -60, 278]),
        "riglean": np.array([0, -30, 905]),
    }
    labels = {
        1: ("shoulder", "Shoulder straps", "Crossed; hold your chest against the spine"),
        2: ("belt", "Padded belt", "Carries your weight on the pelvis cradle"),
        3: ("legloop", "Leg loops", "Stop you sliding up out of the belt"),
        4: ("bolts", "Bolts + D-rings", "M8 bolts tie the harness to the frame"),
        5: ("skin", "Haptic skin", "Leather panels; sensors ride in pockets inside"),
        6: ("imu", "Motion sensors", "10 pods: every limb segment"),
        7: ("tap", "Impact tappers", "Solenoids: you feel kicks and hits land"),
        8: ("buzz", "Chest buzzers", "4 LRAs: hits and heartbeat"),
        9: ("emg", "Muscle sensors", "Inside each forearm sleeve"),
        10: ("glove", "Force-feedback gloves", "On the back of each hand"),
        11: ("wrist", "Wrist pods", "Each glove's board and battery"),
        12: ("knee", "Knee brake modules", "One on the outside of each knee"),
        13: ("pack", "Leg packs", "On the belt: boards + 12 V battery"),
        14: ("hilt", "Weighted hilts", "Holstered at the hips"),
        15: ("riglean", "Lean + crouch sensors", "On the pole: read how you move the rig"),
        16: ("rigrot", "Rotation sensor", "On the base bearing: which way you face"),
    }
    size = (1300, 1600)
    img, pts = render(size, anchors, view=(0.55, -1, 0.28), focus=(0, 0, 1120), scale=930)
    page = callouts(img, pts, labels, margin=560,
                    title="What gets added to your EXIT SUIT",
                    subtitle="Your rig from '3d model of rig.3dm' in grey line, with a 1.75 m figure. Everything drawn in black is new.")
    page.save(os.path.join(OUT, "01_what_gets_added.png"))


def how_it_fits():
    size = (900, 1500)
    ims = []
    for v in [(0.1, -1, 0.12), (1, 0.15, 0.1), (-0.25, 1, 0.15)]:
        im, _ = render(size, view=v, focus=(0, 30, 1120), scale=920)
        ims.append(im)
    page = Image.new("RGB", (2700, 1660), "white")
    d = ImageDraw.Draw(page)
    ST.header(d, 40, 24, "How it fits: front, side and back", page.width - 80, size=34)
    for i, (im, t) in enumerate(zip(ims, ["Front", "Side (left)", "Back: spine, harness bolts, belt"])):
        page.paste(im, (i * 900, 140))
        d.text((i * 900 + 40, 1610), t, font=ST.body_b(26), fill=ST.INK)
    page.save(os.path.join(OUT, "02_how_it_fits.png"))


def closeups():
    m, J = F.get_body()
    tiles = []
    size = (900, 900)
    # A: knee
    kn = J["l-knee"]
    anchors = {"brake": item("knee_brake_l"), "bracket": item("knee_bracket_l"), "hub": item("knee_hub_l"),
               "thighbar": vis_point("knee_thighbar_l", (1, -0.35, 0.15), kn[2] + 110), "cuff": vis_point("cuff_l", (1, -0.35, 0.15), None, nth=1), "tap": item("tap_shin_l"),
               "imu": item("imu_shin_l")}
    im, pts = render(size, anchors, view=(1, -0.35, 0.15), focus=tuple(kn + [60, 0, 20]), scale=200)
    tiles.append(("A  Knee brake module, outside of the left knee", im, pts,
                  [("brake", "Brake"), ("bracket", "Bracket"), ("hub", "Hub"), ("thighbar", "Brace bar"),
                   ("cuff", "Brace cuff"), ("tap", "Tapper"), ("imu", "Motion sensor")]))
    # B: harness to frame
    R.layers()
    ba = F.BOLT_AT["l"]
    anchors = {"bolt": ba + [0, 0, 18], "ring": F.BOLT_AT["ring_l"] + [0, 0, -12], "belt": ba + [-40, -90, 0],
               "cradle": ba + [10, 60, 60], "leg": item("legloop_l") + [60, 0, 0]}
    im, pts = render(size, anchors, view=(1, 0.55, 0.25), focus=tuple(ba + [0, 0, -40]), scale=200)
    tiles.append(("B  Harness to frame: belt bolted to the pelvis cradle", im, pts,
                  [("bolt", "M8 bolt + washer"), ("ring", "D-ring"), ("belt", "Padded belt"),
                   ("cradle", "Pelvis cradle"), ("leg", "Leg loop")]))
    # C: hand
    ha = J["r-hand"]
    anchors = {"glove": item("glove_cover_r"), "wrist": item("wristpod_r"), "ring": item("ring_3_r"),
               "imu": item("imu_forearm_r")}
    im, pts = render(size, anchors, view=(-0.6, -1, 0.8), focus=tuple(ha + [0, 0, 10]), scale=170)
    tiles.append(("C  Right hand: glove unit, strings, wrist pod", im, pts,
                  [("glove", "Glove unit (5 servos + spools)"), ("wrist", "Wrist pod"), ("ring", "Finger ring + string"),
                   ("imu", "Forearm sensor")]))
    # D: skin cut-away on the right shin/thigh
    kn = J["r-knee"]

    def cut(p):
        pass
    sk = [it for it in R.layers()["skin"] if it["name"] == "shin_r"][0]["mesh"].points
    sk = sk[np.abs(sk[:, 2] - (kn[2] - 260)) < 15]
    anchors = {"skin": sk[np.argmin(sk[:, 1] + 0.4 * sk[:, 0])], "tap": item("tap_shin_r"), "imu": item("imu_shin_r")}
    im, pts = render(size, anchors, view=(-0.4, -1, 0.2), focus=tuple(kn + [0, 0, -170]), scale=230, skin_opacity=0.35)
    tiles.append(("D  Skin see-through: pods sit in pockets on the inside", im, pts,
                  [("skin", "Leather panel"), ("tap", "Tapper pocket"), ("imu", "Sensor pocket")]))
    page = Image.new("RGB", (1840, 2000), "white")
    d = ImageDraw.Draw(page)
    ST.header(d, 40, 24, "Close-ups: how each part sits on the body", page.width - 80, size=34)
    for i, (t, im, pts, labs) in enumerate(tiles):
        ox, oy = 20 + (i % 2) * 910, 120 + (i // 2) * 940
        page.paste(im, (ox, oy + 30))
        d.text((ox + 10, oy), t, font=ST.body_b(24), fill=ST.INK)
        tw, th = 900, 900
        vis = [(k, lab) for k, lab in labs if 0 <= pts[k][0] <= tw and 0 <= pts[k][1] <= th]
        for side in ("L", "R"):
            grp = [(k, lab) for k, lab in vis if (pts[k][0] < tw / 2) == (side == "L")]
            grp.sort(key=lambda t: pts[t[0]][1])
            n = len(grp)
            prev = 40
            for j, (k, lab) in enumerate(grp):
                x, y = pts[k]
                ly = min(max(y - 12, prev + 52), th - 40 - (n - 1 - j) * 52)
                prev = ly
                f = font(22, True)
                w = d.textlength(lab, font=f)
                lx = 25 if side == "L" else tw - 25 - w
                X, Y = x + ox, y + oy + 30
                LX, LY = lx + ox, ly + oy + 30
                end = (LX + w + 6, LY + 12) if side == "L" else (LX - 6, LY + 12)
                d.line([(X, Y), end], fill=ST.INK, width=1)
                d.ellipse([X - 4, Y - 4, X + 4, Y + 4], fill=ST.INK)
                d.rectangle([LX - 4, LY - 2, LX + w + 4, LY + 26], fill="white")
                d.text((LX, LY), lab, font=f, fill=ST.INK)
    page.save(os.path.join(OUT, "03_fit_closeups.png"))


def sensor_map():
    """Front view, skin see-through, one callout per kind of sensor."""
    anchors = {"imu_t": item("imu_thigh_l"), "imu_s": item("imu_shin_l"), "imu_f": item("imu_foot_r"),
               "imu_a": item("imu_upperarm_r"), "imu_fa": item("imu_forearm_l"),
               "tap": item("tap_shin_r"), "tap2": item("tap_thigh_l"), "buzz": np.array([60, -170, 1540]),
               "emg": item("emg_r"), "wrist": item("wristpod_l"), "pack": item("legpack"),
               "knee": item("knee_brake_r"), "glove": item("glove_cover_r")}
    labels = {
        1: ("imu_a", "Motion sensor, upper arm", "ICM-45686 in a pocket, x2"),
        2: ("imu_fa", "Motion sensor, forearm", "x2"),
        3: ("imu_t", "Motion sensor, thigh", "x2"),
        4: ("imu_s", "Motion sensor, shin", "x2"),
        5: ("imu_f", "Motion sensor, foot", "On a shoe clip, x2"),
        6: ("tap2", "Tapper, thigh", "12 V solenoid behind foam, x2"),
        7: ("tap", "Tapper, shin", "x2"),
        8: ("buzz", "Buzzers, chest panel", "10 mm LRAs, x4"),
        9: ("emg", "Muscle sensor", "MyoWare 2.0, inside the forearm sleeve, x2"),
        10: ("wrist", "Wrist pod", "Glove board + battery, x2"),
        11: ("pack", "Leg pack", "Leg boards, MOSFETs, 12 V battery, x2"),
        12: ("knee", "Knee brake + angle sensor", "AS5600 inside the cap, x2"),
        13: ("glove", "Glove unit", "5 servos + 5 finger sensors, x2"),
    }
    size = (1200, 1600)
    img, pts = render(size, anchors, show=("body", "skin", "sensors", "knee", "hands", "packs"),
                      view=(0.15, -1, 0.08), focus=(0, 0, 1130), scale=900, skin_opacity=0.35)
    page = callouts(img, pts, labels, margin=520, title="Where the sensors go",
                    subtitle="Skin panels drawn see-through. 10 motion sensors, 4 tappers, 4 buzzers, 2 muscle sensors, plus the gloves and knee modules.")
    page.save(os.path.join(OUT, "04_sensor_map.png"))


def arc_arrow(d, center, r, a0, a1, color=ST.ACCENT, width=3):
    pts = [(center[0] + r * math.cos(math.radians(a)), center[1] + r * math.sin(math.radians(a)))
           for a in np.linspace(a0, a1, 30)]
    d.line(pts, fill=color, width=width)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    h = 18
    d.polygon([(x2 + h * math.cos(ang), y2 + h * math.sin(ang)),
               (x2 + h * 0.6 * math.cos(ang + 2.2), y2 + h * 0.6 * math.sin(ang + 2.2)),
               (x2 + h * 0.6 * math.cos(ang - 2.2), y2 + h * 0.6 * math.sin(ang - 2.2))], fill=color)


def straight_arrow(d, a, b, color=ST.ACCENT, width=3):
    d.line([a, b], fill=color, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    h = 18
    d.polygon([(b[0] + h * math.cos(ang), b[1] + h * math.sin(ang)),
               (b[0] + h * 0.6 * math.cos(ang + 2.2), b[1] + h * 0.6 * math.sin(ang + 2.2)),
               (b[0] + h * 0.6 * math.cos(ang - 2.2), b[1] + h * 0.6 * math.sin(ang - 2.2))], fill=color)


def getting_in():
    m, J = F.get_body()
    steps = [
        (("rig", "body"), "Step onto the disc", "Stand with your back to the spine, the pole between your legs. Lower the seat with the crouch lever so the cradle sits at your hips."),
        (("rig", "body", "harness"), "Harness on", "Step into the leg loops, close the belt, clip both shoulder straps across your chest. Pull each strap until you can hang your weight on it."),
        (("rig", "body", "harness", "skin", "sensors"), "Haptic skin on", "Velcro the sleeves and leg panels over your clothes, chest panel last. Each pod sits in its pocket; plug its lead into the nearest pack."),
        (("rig", "body", "harness", "skin", "sensors", "knee", "packs"), "Knee braces on", "Line the brake up with the side of each knee, strap the thigh cuff, then the shin cuff. Bend the knee: it should move freely."),
        (("rig", "body", "harness", "skin", "sensors", "knee", "packs", "hands"), "Gloves, hilts, headset", "Gloves and wrist pods on, hilts in the holsters, headset on. Switch on the packs: every pod's light turns green."),
        (("rig", "body", "harness", "skin", "sensors", "knee", "packs", "hands"), "Calibrate, then play", "Stand straight, arms out, for 3 seconds. Then: lean to run, turn to steer, crouch, slash, kick (red arrows)."),
    ]
    size = (700, 1050)
    tiles = []
    for i, (show, t, txt) in enumerate(steps):
        anchors = {"head": J["head-2"], "pole": np.array([0, 0, 900]), "base": np.array([0, -650, 270]),
                   "rhand": J["r-hand"], "lknee": J["l-knee"], "lfoot": J["l-ankle"], "pelvis": J["pelvis"],
                   "crouch": np.array([60, -40, 620])}
        prev = steps[i - 1][0] if i else ()
        emph = tuple(k for k in show if k not in prev) or show
        im, pts = render(size, anchors, show=show, emph=emph, view=(0.45, -1, 0.3), focus=(0, 0, 1100), scale=980)
        tiles.append((t, txt, im, pts))
    page = Image.new("RGB", (2160, 2560), "white")
    d = ImageDraw.Draw(page)
    ST.header(d, 40, 24, "How a player gets in and plays", page.width - 80, size=34)
    for i, (t, txt, im, pts) in enumerate(tiles):
        ox, oy = 20 + (i % 3) * 710, 120 + (i // 3) * 1220
        page.paste(im, (ox, oy + 80))
        dd = ImageDraw.Draw(page)
        num_badge(dd, (ox + 34, oy + 28), i + 1, r=26)
        dd.text((ox + 60, oy + 10), t, font=ST.body_b(30), fill=ST.INK)
        for j, ln in enumerate(ST.wrap(dd, txt, ST.body(22), 660)):
            dd.text((ox + 10, oy + 80 + 1050 + 6 + 28 * j), ln, font=ST.body(22), fill=ST.INK)
        P = {k: (x + ox, y + oy + 80) for k, (x, y) in pts.items()}
        if i == 0:
            px, py = P["pole"]
            straight_arrow(dd, (px + 30, py - 120), (px + 30, py - 10))
            dd.text((px + 50, py - 110), "lower the seat\n(crouch lever\non the pole)", font=font(20, True), fill=ST.ACCENT)
        if i == 5:
            # lean, turn, crouch, slash, kick
            hx, hy = P["head"]
            straight_arrow(dd, (hx + 40, hy + 60), (hx + 140, hy + 120))
            dd.text((hx + 150, hy + 90), "lean = run", font=font(22, True), fill=ST.ACCENT)
            bx, by = P["base"]
            arc_arrow(dd, (bx, by - 30), 90, 200, 340)
            dd.text((bx + 100, by - 40), "turn", font=font(22, True), fill=ST.ACCENT)
            rx, ry = P["rhand"]
            arc_arrow(dd, (rx + 40, ry - 40), 70, 180, 300)
            dd.text((rx - 60, ry - 150), "slash", font=font(22, True), fill=ST.ACCENT)
            kx, ky = P["lknee"]
            arc_arrow(dd, (kx - 10, ky + 40), 80, 90, -10)
            dd.text((kx + 60, ky + 70), "kick", font=font(22, True), fill=ST.ACCENT)
    page.save(os.path.join(OUT, "05_getting_in.png"))


if __name__ == "__main__":
    import sys
    which = sys.argv[1:] or ["added", "fits", "close", "map", "getin"]
    if "added" in which: what_gets_added()
    if "fits" in which: how_it_fits()
    if "close" in which: closeups()
    if "map" in which: sensor_map()
    if "getin" in which: getting_in()
    print("done")
