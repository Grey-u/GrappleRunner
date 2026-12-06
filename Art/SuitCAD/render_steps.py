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


def soften(hexcol, amt=0.55):
    """Blend a colour towards white (for parts already built)."""
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return tuple(int(c + (255 - c) * amt) / 255 for c in (r, g, b))


def new_plotter(size):
    p = pv.Plotter(off_screen=True, window_size=size)
    p.set_background([c / 255 for c in BG])
    p.enable_parallel_projection()
    return p


def add_part(p, part, offset=(0, 0, 0), soft=False, edge_w=2.2):
    mesh, edges = to_meshes(part.shape, part.key)
    m = mesh.translate(offset, inplace=False)
    col = soften(part.color) if soft else part.color
    p.add_mesh(m, color=col, smooth_shading=True, split_sharp_edges=True,
               feature_angle=35, ambient=0.38, diffuse=0.72, specular=0.08,
               show_edges=False)
    if edges is not None:
        e = edges.translate(offset, inplace=False)
        p.add_mesh(e, color=(0.35, 0.37, 0.4) if soft else "black",
                   line_width=edge_w * (0.7 if soft else 1.0), render_lines_as_tubes=False)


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


def arrow(p, start, end):
    """Dark arrow from start to end (tube + cone head)."""
    start, end = np.array(start, float), np.array(end, float)
    v = end - start
    L = np.linalg.norm(v)
    if L < 1:
        return
    u = v / L
    head = min(12.0, L * 0.35)
    shaft_end = end - u * head
    p.add_mesh(pv.Tube(pointa=start, pointb=shaft_end, radius=1.3), color="#1d4f91",
               ambient=0.6, diffuse=0.4)
    p.add_mesh(pv.Cone(center=shaft_end + u * head / 2, direction=u, height=head,
                       radius=4.0, resolution=24), color="#1d4f91", ambient=0.6, diffuse=0.4)


def smart_arrow(p, q, view):
    """Arrow from where a part floats to where it goes. If the part is too
    close to its home for an arrow to fit in the gap, run it alongside."""
    mesh, _ = to_meshes(q.shape, q.key)
    b = np.array(mesh.bounds).reshape(3, 2)
    size = b[:, 1] - b[:, 0]
    final_c = b.mean(axis=1)
    expl_c = final_c + np.array(q.explode, float)
    v = final_c - expl_c
    L = np.linalg.norm(v)
    u = v / L
    h = 0.5 * np.abs(u) @ size
    gap = L - 2 * h - 12
    if gap > 22:
        arrow(p, expl_c + u * (h + 6), final_c - u * (h + 6))
    else:
        vd = np.array(view, float) / np.linalg.norm(view)
        side = np.cross(u, vd)
        side /= np.linalg.norm(side)
        w = 0.5 * np.abs(side) @ size + 14
        a = expl_c + side * w - u * 10
        arrow(p, a, a + u * max(L, 45))


def centroid(part, offset=(0, 0, 0)):
    mesh, _ = to_meshes(part.shape, part.key)
    return np.array(mesh.center) + np.array(offset)


# ----------------------------------------------------------------------
# Pictures
# ----------------------------------------------------------------------
def thumb(part, view, px=230, zoom=1.15):
    """A small picture of one part on its own, for the parts box."""
    p = new_plotter((px, px))
    add_part(p, part, edge_w=1.6)
    mesh, _ = to_meshes(part.shape, part.key)
    frame_camera(p, view, mesh.bounds, zoom=zoom)
    img = p.screenshot(return_img=True)
    p.close()
    return Image.fromarray(img)


def step_picture(asm, parts, k, view, size=(1500, 1150)):
    view = VIEW_STEP.get(asm, {}).get(k, view)       # some steps are seen from the other side
    old = [q for q in parts if q.step < k]
    new = [q for q in parts if q.step == k]
    p = new_plotter(size)
    for q in old:
        add_part(p, q, soft=True)
    for q in new:
        add_part(p, q, offset=q.explode)
        if np.linalg.norm(q.explode) > 1:
            smart_arrow(p, q, view)
    allm = [to_meshes(q.shape, q.key)[0].translate(q.explode if q.step == k else (0, 0, 0), inplace=False)
            for q in old + new]
    bounds = union_bounds(allm)
    if asm in CLOSE and k in CLOSE[asm]:
        # zoom on the area being worked on (the long bars run out of frame)
        newm = [to_meshes(q.shape, q.key)[0].translate(q.explode, inplace=False) for q in new]
        bounds = union_bounds([pv.Box(bounds=CLOSE[asm][k])] + newm)
    frame_camera(p, view, bounds, zoom=1.05)
    img = Image.fromarray(p.screenshot(return_img=True))
    p.close()
    return compose(img, asm, k, new, view)


def compose(img, asm, k, new, view):
    W_, H_ = img.size
    COL = 330                                   # width of the parts column
    page = Image.new("RGB", (W_ + COL, H_ + 120), BG)
    page.paste(img, (COL, 120))
    d = ImageDraw.Draw(page)
    fb = ImageFont.truetype(FONT_B, 92)
    f = ImageFont.truetype(FONT, 30)
    fs = ImageFont.truetype(FONT, 22)
    fq = ImageFont.truetype(FONT_B, 30)
    d.text((40, 18), str(k), font=fb, fill=(20, 20, 20))
    import textwrap as _tw
    cap = _tw.wrap(CAPTIONS[asm][k], 88)
    for i, ln in enumerate(cap[:3]):
        d.text((150, 22 + 36 * i if len(cap) > 1 else 44), ln, font=f, fill=(30, 30, 30))
    # Parts box: one tile per kind of new part, stacked down the left
    tiles = [q for q in new if q.qty > 0]
    th = 270
    bx, by = 30, 150
    if tiles:
        d.rounded_rectangle([bx, by, bx + COL - 50, by + len(tiles) * th + 20], radius=18,
                            fill=(255, 255, 255), outline=(150, 170, 195), width=3)
    import textwrap
    for i, q in enumerate(tiles):
        cx, cy = bx + 10, by + 10 + i * th
        t = thumb(q, view, px=190).convert("RGB")
        arr = np.array(t)
        mask = (np.abs(arr.astype(int) - np.array(BG)).sum(axis=2) < 12)
        arr[mask] = 255
        page.paste(Image.fromarray(arr), (cx + 45, cy))
        d.text((cx + 8, cy + 190), f"{q.qty}x", font=fq, fill=(20, 20, 20))
        lines = textwrap.wrap(q.name, 18)[:3]
        for j, ln in enumerate(lines):
            d.text((cx + 66, cy + 188 + 24 * j), ln, font=fs, fill=(60, 60, 60))
    return page


def cover_picture(asm, parts, view, title):
    """Finished build on the left, everything exploded on the right."""
    size = (1000, 1150)
    imgs = []
    for exploded in (False, True):
        p = new_plotter(size)
        meshes = []
        for q in parts:
            off = np.array(q.explode) * (1.0 if exploded else 0.0)
            add_part(p, q, offset=tuple(off))
            meshes.append(to_meshes(q.shape, q.key)[0].translate(off, inplace=False))
        frame_camera(p, view, union_bounds(meshes), zoom=1.05)
        imgs.append(Image.fromarray(p.screenshot(return_img=True)))
        p.close()
    page = Image.new("RGB", (2000, 1270), BG)
    page.paste(imgs[0], (0, 120))
    page.paste(imgs[1], (1000, 120))
    d = ImageDraw.Draw(page)
    d.text((40, 30), title, font=ImageFont.truetype(FONT_B, 54), fill=(20, 20, 20))
    f = ImageFont.truetype(FONT, 30)
    d.text((40, 1215), "Built", font=f, fill=(60, 60, 60))
    d.text((1040, 1215), "Exploded (every part, where it comes from)", font=f, fill=(60, 60, 60))
    return page


VIEW_STEP = {"knee": {2: (-1, 0.75, 0.32), 3: (-1, 0.75, 0.32)}}   # inside of the knee

CLOSE = {"knee": {k: (-60, 60, -45, 45, -70, 95) for k in range(1, 7)}}

TITLES = {"hilt": "Weighted hilt: what you are building",
          "glove": "Force-feedback glove: what you are building",
          "knee": "Knee brake module: what you are building",
          "foot": "Insole: what you are building"}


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
