"""
render_steps.py - draws LEGO-style build pictures from the CAD in suit_parts.py
================================================================================

WHAT THIS IS
    For each build (hilt, glove, knee, insole) it makes:
      * one picture per build step: parts already built in soft colours,
        the new parts in full colour floating where they come from, with
        arrows showing where they go, and a "parts for this step" box with
        a little picture and count of each new part (like LEGO);
      * a cover picture: the finished thing next to an exploded view.

HOW TO RUN
    python3 render_steps.py            (needs: pip install cadquery pyvista pillow)
    Pictures land in out/steps/.

HOW IT WORKS (short version)
    1. Every CadQuery part is turned into a triangle mesh (for the shading)
       plus its real CAD edges (for the black outlines LEGO books have).
    2. PyVista (a 3D viewer you can drive from code) renders each step
       with a flat "parallel" camera, so sizes don't shrink with distance.
    3. Pillow (an image library) adds the step number and the parts box.
"""

import os
import numpy as np
import pyvista as pv
from PIL import Image, ImageDraw, ImageFont
import suit_parts as S

pv.OFF_SCREEN = True
OUT = os.path.join(os.path.dirname(__file__), "out", "steps")
os.makedirs(OUT, exist_ok=True)

BG = (226, 236, 246)                      # pale blue page, like LEGO books
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

# Which way the camera looks from for each build (towards the origin).
VIEW = {"hilt": (1.0, 1.15, 0.55), "glove": (0.55, -1.0, 0.95),
        "knee": (1.0, 0.75, 0.32), "foot": (0.25, -0.6, 1.0)}

# Plain-English captions for every step (shown under the step number).
CAPTIONS = {
    "hilt": {1: "Press the brass insert into the pommel with a hot iron. Drop the motor in, screw up.",
             2: "Push the bottom rail plate down the screw. Press in both rods. Glue the home switch.",
             3: "Thread the slug onto the screw and rods. Cap the rods with the top plate.",
             4: "Close the two shell halves round the rail. 6 x M2 x 8 screws. Clip in the trigger.",
             5: "Seat the head on the grip. Glue in the two steel bars and the exciter (floor, centre).",
             6: "Battery on top of the bars, then the board. Fit the thumb button. Wire it up.",
             7: "Lid on: 2 x M2 x 6 screws go into the tapped steel bars.",
             8: "Screw the tracker onto the pommel. Done."},
    "glove": {1: "Thread the straps through the base plate slots.",
              2: "Screw the five servos between the ribs, arms pointing forward.",
              3: "Fit the five spool units in front of the servos, ratchets facing the arms.",
              4: "Tie each string to its finger ring; adjust so the spool is just tight with a flat hand.",
              5: "Clip the cover on; strings out through the front holes.",
              6: "Wrist pod (ESP32 + battery) on the wrist strap; buzzer in the palm pad."},
    "knee": {1: "Lay the thigh bar on the shin bar, holes lined up. Push the 6 mm pin through both. The small stop pin must sit in the curved slot.",
             2: "Inside of the knee: put a drop of superglue on the end of the pin and stick the magnet on, centred. Wait 5 minutes.",
             3: "Push the sensor board into the cap, chip facing the knee. Screw the cap to the thigh bar's round plate. The chip sits 1.5 mm from the magnet.",
             4: "Outside of the knee: hold the hub against the shin bar, holes lined up. Bolt it on with 2 x M4 x 20 bolts and nuts. Tighten firmly.",
             5: "Slide the brake's shaft into the hub. Turn it until the flat side of the shaft meets the flat inside the hub, then push it fully in.",
             6: "Screw the bracket to the back of the brake (3 x M3), then bolt it to the thigh bar (2 x M4). Now bend the knee by hand: it must move freely.",
             7: "Fit the cuffs back on the bars. Strap a sensor pod to each cuff and the solenoid pod to the front of the shin cuff."},
    "foot": {1: "Glue the two force pads into the insole (heel and ball of foot), tails out at the instep."},
}


# ----------------------------------------------------------------------
# CadQuery -> PyVista
# ----------------------------------------------------------------------
_mesh_cache = {}


def to_meshes(shape, key):
    """Triangle mesh + CAD edge lines for one part (cached by key)."""
    if key in _mesh_cache:
        return _mesh_cache[key]
    import cadquery as cq
    sols = shape.solids().vals()
    solid = sols[0] if len(sols) == 1 else cq.Compound.makeCompound(sols)
    verts, tris = solid.tessellate(0.08, 0.25)
    pts = np.array([[v.x, v.y, v.z] for v in verts])
    faces = np.hstack([[3, *t] for t in tris]).astype(np.int64)
    mesh = pv.PolyData(pts, faces)
    lines_pts, lines = [], []
    for e in shape.edges().vals():
        L = e.Length()
        n = max(2, min(80, int(L / 1.2)))
        ps = [e.positionAt(t) for t in np.linspace(0, 1, n)]
        i0 = len(lines_pts)
        lines_pts += [[p.x, p.y, p.z] for p in ps]
        lines.append([n] + list(range(i0, i0 + n)))
    edges = (pv.PolyData(np.array(lines_pts, float), lines=np.hstack(lines).astype(np.int64))
             if lines_pts else None)
    _mesh_cache[key] = (mesh, edges)
    return mesh, edges


import vtk
import style as ST

BG = ST.PAPER


def new_plotter(size):
    p = pv.Plotter(off_screen=True, window_size=size)
    p.set_background("white")
    p.enable_parallel_projection()
    p.enable_anti_aliasing("msaa")
    return p


def add_part(p, part, offset=(0, 0, 0), soft=False, edge_w=None):
    mesh, edges = to_meshes(part.shape, part.key)
    m = mesh.translate(offset, inplace=False)
    e = edges.translate(offset, inplace=False) if edges is not None else None
    kind = "old" if soft else ("tone" if part.color in ("#30343a", "#5b5f66", "#3b3f46", "#2b2d31", "#5a5f68") else "new")
    ST.add_line(p, m, kind, edges=e)


def frame_camera(p, view, bounds, zoom=1.0):
    """Point a parallel camera along 'view' and fit 'bounds' in the frame."""
    b = np.array(bounds).reshape(3, 2)
    c = b.mean(axis=1)
    d = np.array(view, float)
    d /= np.linalg.norm(d)
    size = np.linalg.norm(b[:, 1] - b[:, 0])
    p.camera.focal_point = c
    p.camera.position = c + d * size * 3
    p.camera.up = (0, 0, 1)
    p.reset_camera_clipping_range()
    p.camera.parallel_scale = size * 0.5 / zoom


def union_bounds(meshes):
    b = np.array([m.bounds for m in meshes])
    return [b[:, 0].min(), b[:, 1].max(), b[:, 2].min(), b[:, 3].max(), b[:, 4].min(), b[:, 5].max()]


def project(p, size, pt):
    c = vtk.vtkCoordinate()
    c.SetCoordinateSystemToWorld()
    c.SetValue(*[float(v) for v in pt])
    x, y = c.GetComputedDoubleDisplayValue(p.renderer)
    return x, size[1] - y


def centroid(part, offset=(0, 0, 0)):
    mesh, _ = to_meshes(part.shape, part.key)
    return np.array(mesh.center) + np.array(offset)


def thumb(part, view, px=230, zoom=1.15):
    """A small line drawing of one part on its own, for the parts list."""
    p = new_plotter((px, px))
    add_part(p, part)
    mesh, _ = to_meshes(part.shape, part.key)
    frame_camera(p, view, mesh.bounds, zoom=zoom)
    img = p.screenshot(return_img=True)
    p.close()
    return Image.fromarray(img)


def render_with_drops(parts_old, parts_new, view, size, bounds=None, exploded=True):
    """Draw old parts in grey line, new parts in black line, then dashed drop
    lines from where each new part floats to where it goes."""
    p = new_plotter(size)
    for q in parts_old:
        add_part(p, q, soft=True)
    for q in parts_new:
        add_part(p, q, offset=q.explode if exploded else (0, 0, 0))
    allm = [to_meshes(q.shape, q.key)[0] for q in parts_old] + \
           [to_meshes(q.shape, q.key)[0].translate(q.explode if exploded else (0, 0, 0), inplace=False) for q in parts_new]
    frame_camera(p, view, bounds or union_bounds(allm), zoom=1.08)
    img = Image.fromarray(p.screenshot(return_img=True))
    drops = []
    if exploded:
        for q in parts_new:
            if np.linalg.norm(q.explode) > 1:
                a = project(p, size, centroid(q, q.explode))
                b = project(p, size, centroid(q))
                drops.append((a, b))
    p.close()
    d = ImageDraw.Draw(img)
    for a, b in drops:
        ST.dashed(d, a, b, fill=ST.INK, width=1)
        ST.tick_arrow(d, (b[0] + (a[0] - b[0]) * 0.12, b[1] + (a[1] - b[1]) * 0.12), b, width=2, head=12)
    return img


def step_picture(asm, parts, k, view, size=(1360, 1180)):
    view = VIEW_STEP.get(asm, {}).get(k, view)
    old = [q for q in parts if q.step < k]
    new = [q for q in parts if q.step == k]
    bounds = None
    if asm in CLOSE and k in CLOSE[asm]:
        newm = [to_meshes(q.shape, q.key)[0].translate(q.explode, inplace=False) for q in new]
        bounds = union_bounds([pv.Box(bounds=CLOSE[asm][k])] + newm)
    img = render_with_drops(old, new, view, size, bounds)
    return compose(img, asm, k, new, view)


def compose(img, asm, k, new, view):
    W_, H_ = img.size
    COL = 440
    page = Image.new("RGB", (W_ + COL + 40, H_ + 60), "white")
    page.paste(img, (COL + 20, 40))
    d = ImageDraw.Draw(page)
    x0, w = 40, COL - 60
    ST.header(d, x0, 40, TITLES_SHORT[asm], w, size=26)
    y = 125
    d.text((x0, y), f"Step {k}", font=ST.body_b(34), fill=ST.INK)
    y += 50
    for ln in ST.wrap(d, CAPTIONS[asm][k], ST.body(23), w):
        d.text((x0, y), ln, font=ST.body(23), fill=ST.INK)
        y += 30
    y += 26
    d.line([(x0, y), (x0 + w, y)], fill=ST.INK, width=1)
    d.text((x0, y + 10), "PARTS", font=ST.body_b(18), fill=ST.GREY)
    y += 44
    tiles = [q for q in new if q.qty > 0]
    tsz = 150 if len(tiles) <= 3 else 120
    for q in tiles:
        t = thumb(q, view, px=tsz).convert("RGB")
        page.paste(t, (x0, y))
        d.text((x0 + tsz + 14, y + tsz / 2 - 30), f"{q.qty} \u00d7", font=ST.body_b(26), fill=ST.INK)
        for j, ln in enumerate(ST.wrap(d, q.name, ST.body(20), w - tsz - 20)[:3]):
            d.text((x0 + tsz + 14, y + tsz / 2 + 2 + 24 * j), ln, font=ST.body(20), fill=ST.INK)
        y += tsz + 8
        d.line([(x0, y), (x0 + w, y)], fill=ST.LIGHT, width=1)
        y += 8
    d.text((x0, H_ + 20), "Grey line: built in earlier steps.  Black line: new in this step.  Dashed: where it goes.",
           font=ST.light(17), fill=ST.GREY)
    return page


def cover_picture(asm, parts, view, title):
    size = (1000, 1150)
    a = render_with_drops([], parts, view, size, exploded=False)
    b = render_with_drops([], parts, view, size, exploded=True)
    page = Image.new("RGB", (2040, 1290), "white")
    d = ImageDraw.Draw(page)
    ST.header(d, 40, 30, title, 1960, size=32)
    page.paste(a, (20, 120)); page.paste(b, (1020, 120))
    d.text((60, 1240), "Assembled", font=ST.body_b(22), fill=ST.INK)
    d.text((1060, 1240), "Exploded: every part on its drop line", font=ST.body_b(22), fill=ST.INK)
    return page


VIEW_STEP = {"knee": {2: (-1, 0.75, 0.32), 3: (-1, 0.75, 0.32)}}   # inside of the knee

CLOSE = {"knee": {k: (-60, 60, -45, 45, -70, 95) for k in range(1, 7)}}

TITLES_SHORT = {"hilt": "Weighted hilt", "glove": "Force-feedback glove", "knee": "Knee brake module", "foot": "Insole"}

TITLES = {"hilt": "Weighted hilt",
          "glove": "Force-feedback glove",
          "knee": "Knee brake module",
          "foot": "Insole"}


def run(which=None):
    asms = dict(S.ASSEMBLIES)
    asms["foot"] = S.foot_parts
    done = []
    for asm, fn in asms.items():
        if which and asm not in which:
            continue
        parts = fn()
        view = VIEW[asm]
        path = os.path.join(OUT, f"{asm}_00_cover.png")
        cover_picture(asm, parts, view, TITLES[asm]).save(path)
        done.append(path)
        for k in sorted({q.step for q in parts}):
            path = os.path.join(OUT, f"{asm}_{k:02d}.png")
            step_picture(asm, parts, k, view).save(path)
            done.append(path)
    return done


if __name__ == "__main__":
    import sys
    for pth in run(sys.argv[1:] or None):
        print(pth)
