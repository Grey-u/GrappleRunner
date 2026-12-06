"""
drawings.py - engineering drawings (dimensioned 3-view sheets) of every
printed part, straight from the CAD in suit_parts.py.
========================================================================

WHAT THIS IS
    A "drawing" is how engineers hand a part to someone else: flat views
    from the front, side and top, with sizes marked. These are made the
    same way SolidWorks does it: the CAD solid is projected onto a flat
    plane and the hidden edges are worked out (solid lines = edges you can
    see, dashed = edges hidden behind something).

HOW TO RUN
    python3 drawings.py      ->  out/drawings/<part>.png and one PDF of all

LAYOUT (third-angle projection, the UK/US standard)
    top view above the front view, right-side view to its right,
    a 3D picture top right, notes and a title block bottom right.
"""

import os
import datetime
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as _fm
for _f in ("/usr/share/fonts/opentype/inter/Inter-Regular.otf", "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",
           "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreschola-regular.otf"):
    _fm.fontManager.addfont(_f)
plt.rcParams["font.family"] = "Inter"
from matplotlib.backends.backend_pdf import PdfPages
import cadquery as cq
from OCP.HLRBRep import HLRBRep_Algo, HLRBRep_HLRToShape
from OCP.HLRAlgo import HLRAlgo_Projector
from OCP.gp import gp_Ax2, gp_Pnt, gp_Dir
from PIL import Image

import suit_parts as S
import render_steps as R

OUT = os.path.join(os.path.dirname(__file__), "out", "drawings")
os.makedirs(OUT, exist_ok=True)

# (direction the viewer looks FROM, which world axis points right on paper)
VIEWS = {"front": ((0, 1, 0), (-1, 0, 0)),
         "right": ((1, 0, 0), (0, 1, 0)),
         "top": ((0, 0, 1), (1, 0, 0))}


def project(shape, view):
    """Hidden-line projection of a solid. Returns (visible, hidden) lists of
    2D polylines in millimetres."""
    n, x = VIEWS[view]
    algo = HLRBRep_Algo()
    algo.Add(shape.val().wrapped if hasattr(shape, "val") else shape.wrapped)
    algo.Projector(HLRAlgo_Projector(gp_Ax2(gp_Pnt(0, 0, 0), gp_Dir(*n), gp_Dir(*x))))
    algo.Update()
    algo.Hide()
    h = HLRBRep_HLRToShape(algo)

    def lines(comp):
        out = []
        if comp is None or comp.IsNull():
            return out
        for e in cq.Shape.cast(comp).Edges():
            L = e.Length()
            k = max(2, min(120, int(L / 0.5)))
            pts = [e.positionAt(t) for t in np.linspace(0, 1, k)]
            out.append(np.array([[p.x, p.y] for p in pts]))
        return out

    vis = lines(h.VCompound()) + lines(h.OutLineVCompound())
    hid = lines(h.HCompound()) + lines(h.OutLineHCompound())
    return vis, hid


def bbox(polys):
    a = np.vstack(polys)
    return a.min(axis=0), a.max(axis=0)


def dim(ax, p1, p2, offset, text, horizontal=True):
    """A dimension: two extension lines, a double arrow, and the size."""
    (x1, y1), (x2, y2) = p1, p2
    kw = dict(color="#111111", lw=0.7)
    if horizontal:
        y = offset
        ax.plot([x1, x1], [y1, y], **kw)
        ax.plot([x2, x2], [y2, y], **kw)
        ax.annotate("", (x1, y), (x2, y), arrowprops=dict(arrowstyle="<|-|>", color="#111111", lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=7))
        ax.text((x1 + x2) / 2, y + (2.2 if y > y1 else -2.2), text, ha="center",
                va="bottom" if y > y1 else "top", fontsize=7.5, color="#111111")
    else:
        x = offset
        ax.plot([x1, x], [y1, y1], **kw)
        ax.plot([x2, x], [y2, y2], **kw)
        ax.annotate("", (x, y1), (x, y2), arrowprops=dict(arrowstyle="<|-|>", color="#111111", lw=0.8, shrinkA=0, shrinkB=0, mutation_scale=7))
        ax.text(x - 2.2, (y1 + y2) / 2, text, ha="right", va="center", rotation=90,
                fontsize=7.5, color="#111111")


def fmt(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


# Notes per part: the features a maker needs that the outline sizes don't show.
NOTES = {
    "pommel": ["Socket for grip shell: oval 32.4 x 26.4, 6 deep",
               "Motor pocket 12.4 x 10.4 x 30 (N20)",
               "Underside: 8 mm hole, 7 deep, for 1/4-20 heat-set insert",
               "4 mm wire hole, 8.5 mm behind centre"],
    "shell_f": ["Wall 2.5. Oval 32 x 26 outside, 104 long",
                "Bosses 4.8 dia at x = +-11.6, z = 52 / 92 / 130 (from pommel base)",
                "Front half: 1.9 pilot holes (M2 self-tapping); back half: 2.4 clearance",
                "Trigger window 6.6 x 6.6, centre 126 up"],
    "head": ["Grip socket: oval 32.4 x 26.4, 6 deep", "Inside 39 x 29, floor 2 thick",
             "Thumb button window 6.6 x 6.6 (rear), USB-C slot 10 x 4 (right side)",
             "5 mm wire hole in the floor, 9 mm behind centre"],
    "lid": ["2 x 2.3 holes at x = +-16.5 (M2 into the tapped steel bars)",
            "Cosmetic groove 34 x 8 x 1.6 on top"],
    "railplate_lo": ["2 x 3.05 holes at x = +-5.5 (press-fit 3 mm rods)",
                     "4.0 centre hole (lead screw), 4.0 wire hole 8 mm back",
                     "Print 2 (top and bottom plates are the same part)"],
    "gbase": ["3 thick. 2 strap slots 3.2 x 22 (one each side)",
              "Servo ribs 1 x 20 x 3, 13.2 apart (MG90S is 12.2 wide)",
              "4 x 2.2 holes for cover screws", "Thumb wing turned 38 deg"],
    "spool0": ["Housing 20 dia x 9; ratchet ring 22 dia x 1.6",
               "Inside: 10 k pot + clock spring (LucidGloves Prototype 4 parts)",
               "4 mm string exit, facing the fingers"],
    "cover": ["Shell 2 thick, open underneath", "4 x 4 mm string holes on the front face"],
    "ring0": ["17 inside dia (resize per finger: 15-20)", "String anchor block on top"],
    "hub": ["10.1 D-bore for the brake shaft (key 3 x 3)",
            "2 x 4.2 holes 14 mm apart for M4 bolts to the shin bar",
            "Print in nylon or PETG-CF, 100% infill"],
    "bracket": ["4 thick. 3 x 3.4 holes on a 30 dia circle (brake back face)",
                "2 x 4.2 holes at 35 / 60 up the thigh bar",
                "Print in PETG-CF or cut from 4 mm aluminium"],
    "cap": ["34 dia x 9, 2 walls, holds AS5600 board 1.5 mm from the magnet",
            "Cable slot 4 x 6"],
    "pod_t": ["Pocket 28 x 9 x 20 for the ICM-45686 board", "Print 3 (thigh, shin, foot)"],
    "sol": ["Pocket 16 x 30 x 16 for a JF-0730B type solenoid",
            "Pad the 14 mm tip with 3 mm foam"],
}


def sheet(part, iso_view, scale_note=""):
    shp = part.shape
    # Move the part so its own bounding box starts at 0 (drawings use part coords)
    bb = shp.val().BoundingBox()
    shp = shp.translate((-bb.xmin, -bb.ymin, -bb.zmin))
    proj = {v: project(shp, v) for v in VIEWS}
    boxes = {v: bbox(proj[v][0] + proj[v][1]) for v in VIEWS}
    size = {v: boxes[v][1] - boxes[v][0] for v in VIEWS}
    gap = 28
    fw, fh = size["front"]
    rw, rh = size["right"]
    tw, th = size["top"]
    origin = {"front": np.array([0.0, 0.0]),
              "right": np.array([fw + gap, 0.0]),
              "top": np.array([0.0, fh + gap])}

    fig = plt.figure(figsize=(11.69, 8.27))          # A4 landscape
    ax = fig.add_axes([0.04, 0.2, 0.62, 0.72])
    ax.set_aspect("equal")
    ax.axis("off")
    for v in VIEWS:
        mn = boxes[v][0]
        for pl in proj[v][1]:
            q = pl - mn + origin[v]
            ax.plot(q[:, 0], q[:, 1], color="#888", lw=0.6, ls=(0, (3, 2)))
        for pl in proj[v][0]:
            q = pl - mn + origin[v]
            ax.plot(q[:, 0], q[:, 1], color="black", lw=1.1)
        o = origin[v]
        w, h = size[v]
        dim(ax, o, o + [w, 0], o[1] - 9, fmt(w), True)
        dim(ax, o, o + [0, h], o[0] - 9, fmt(h), False)
        ax.text(o[0] + w / 2, o[1] + h + 6, v.upper() + " VIEW", ha="center", fontsize=7, color="#555")
    allx = [origin["right"][0] + rw, tw]
    ax.set_xlim(-30, max(allx) + 15)
    ax.set_ylim(-28, fh + gap + th + 16)

    # 3D picture, top right
    t = R.thumb(part, iso_view, px=420, zoom=0.95).convert("RGB")
    arr = np.array(t)
    mask = (np.abs(arr.astype(int) - np.array(R.BG)).sum(axis=2) < 12)
    arr[mask] = 255
    axi = fig.add_axes([0.68, 0.5, 0.3, 0.42])
    axi.imshow(arr)
    axi.axis("off")

    # Notes
    notes = NOTES.get(part.key, [])
    y = 0.47
    fig.text(0.68, y, "NOTES", fontsize=9, weight="bold")
    for i, n in enumerate(notes):
        fig.text(0.68, y - 0.035 * (i + 1), f"{i + 1}. {n}", fontsize=7.6, wrap=True)
    fig.text(0.68, y - 0.035 * (len(notes) + 1), f"{len(notes) + 1}. All sizes in mm. Untoleranced: +-0.2 (printed).",
             fontsize=7.6)

    # Title block
    tb = fig.add_axes([0.6, 0.03, 0.38, 0.13])
    tb.set_xlim(0, 1)
    tb.set_ylim(0, 1)
    tb.axis("off")
    tb.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, lw=1.2))
    for yy in (0.5,):
        tb.plot([0, 1], [yy, yy], color="black", lw=0.8)
    tb.plot([0.6, 0.6], [0, 0.5], color="black", lw=0.8)
    vol = part.shape.val().Volume() / 1000.0
    tb.text(0.02, 0.72, part.name.upper(), fontsize=11, family="TeX Gyre Schola", va="center")
    tb.text(0.02, 0.25, f"Material: {part.material or 'see BOM'}   Qty per build: {max(part.qty, 1)}\n"
                        f"Volume {vol:.1f} cm3  (~{vol * part.density:.0f} g)", fontsize=7.5, va="center")
    tb.text(0.62, 0.25, f"Arcadium / Grapple Runner suit\nDrawn {datetime.date(2026, 12, 5):%d %b %Y}  Units: mm\n"
                        f"File: {part.key}.step", fontsize=7, va="center")
    fig.text(0.04, 0.95, "Third-angle projection.  Solid = visible edge, dashed = hidden edge.",
             fontsize=8, color="#555")
    return fig


def run():
    picks = {"hilt": ["pommel", "shell_f", "head", "lid", "railplate_lo"],
             "glove": ["gbase", "spool0", "cover", "ring0"],
             "knee": ["hub", "bracket", "cap", "pod_t", "sol"]}
    paths = []
    pdf = PdfPages(os.path.join(OUT, "suit_drawings.pdf"))
    for asm, keys in picks.items():
        parts = {p.key: p for p in S.ASSEMBLIES[asm]()}
        for k in keys:
            p = parts[k]
            if k == "pod_t":   # draw the pod un-rotated, in its own axes
                p = S.Part("pod_t", "Sensor pod", S.sensor_pod(), p.color, p.step, qty=3,
                           printed=True, material="PETG", density=1.0)
            if k == "sol":
                p = S.Part("sol", "Solenoid pod (shown with solenoid)", S.solenoid_pod(), p.color, p.step, qty=2,
                           printed=True, material="PETG", density=1.0)
            fig = sheet(p, R.VIEW[asm])
            path = os.path.join(OUT, f"{asm}_{k}.png")
            fig.savefig(path, dpi=150)
            pdf.savefig(fig)
            plt.close(fig)
            paths.append(path)
    pdf.close()
    return paths


if __name__ == "__main__":
    for p in run():
        print(p)
