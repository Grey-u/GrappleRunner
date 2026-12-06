"""
style.py - one drawing style for every picture of the suit.
==========================================================

WHAT THIS IS
    The look of Grey's Bartlett project book: white page, black line
    axonometrics, the old/background parts in light grey line, exploded parts
    hanging on dashed drop lines, small condensed annotations, and headings
    in a serif (TeX Gyre Schola, a free Century Schoolbook) in small capitals
    over a thin rule. One accent colour only, used sparingly.

HOW TO USE
    fonts:   head(size), body(size), body_b(size), mono(size)
    3D:      add_line(p, mesh, kind)  kind = "new", "old", "ghost" or "accent"
    2D:      header(d, x, y, text, width), dashed(d, a, b), tick_arrow(d, a, b)
"""
import math
import numpy as np
from PIL import ImageFont, ImageDraw

INK = (17, 17, 17)
GREY = (150, 150, 150)
LIGHT = (205, 205, 205)
PAPER = (255, 255, 255)
ACCENT = (214, 69, 38)          # used only for the odd highlight, like the red lines in the book

SERIF = "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreschola-regular.otf"
SERIF_B = "/usr/share/texmf/fonts/opentype/public/tex-gyre/texgyreschola-bold.otf"
ROBOTO = "/usr/share/fonts/truetype/google-fonts/ofl/roboto/Roboto[wdth,wght].ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"


def _roboto(size, style):
    f = ImageFont.truetype(ROBOTO, size)
    f.set_variation_by_name(style)
    return f


def head(size):
    return ImageFont.truetype(SERIF, size)


def head_b(size):
    return ImageFont.truetype(SERIF_B, size)


def body(size):
    return _roboto(size, "Condensed Regular")


def body_b(size):
    return _roboto(size, "Condensed Bold")


def light(size):
    return _roboto(size, "Condensed Light")


def mono(size):
    return ImageFont.truetype(MONO, size)


def smallcaps(d, xy, text, size, fill=INK, bold=False):
    """Draw text in small capitals (capital letters, lower case set smaller)."""
    x, y = xy
    big = head_b(size) if bold else head(size)
    small = head_b(int(size * 0.78)) if bold else head(int(size * 0.78))
    for ch in text:
        if ch.islower():
            d.text((x, y + size * 0.16), ch.upper(), font=small, fill=fill)
            x += d.textlength(ch.upper(), font=small) + size * 0.06
        else:
            d.text((x, y), ch, font=big, fill=fill)
            x += d.textlength(ch, font=big) + size * 0.06
    return x


def header(d, x, y, text, width, size=30):
    """Book-style heading: thick rule, small-caps title, thin rule."""
    d.line([(x, y), (x + width, y)], fill=INK, width=3)
    smallcaps(d, (x, y + 14), text, size)
    d.line([(x, y + size + 30), (x + width, y + size + 30)], fill=INK, width=1)


def dashed(d, a, b, fill=INK, width=1, dash=9, gap=6):
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b - a)
    if L < 1:
        return
    u = (b - a) / L
    t = 0.0
    while t < L:
        s = a + u * t
        e = a + u * min(t + dash, L)
        d.line([tuple(s), tuple(e)], fill=fill, width=width)
        t += dash + gap


def tick_arrow(d, a, b, fill=INK, width=2, head=13):
    """Thin line with a small open arrowhead, like a hand-drafted one."""
    d.line([a, b], fill=fill, width=width)
    ang = math.atan2(b[1] - a[1], b[0] - a[0])
    for s in (2.6, -2.6):
        d.line([b, (b[0] + head * math.cos(ang + s), b[1] + head * math.sin(ang + s))], fill=fill, width=width)


def number(d, xy, n, r=15, fill=INK):
    """Step / callout number: a small outlined circle."""
    x, y = xy
    d.ellipse([x - r, y - r, x + r, y + r], outline=fill, width=2, fill=PAPER)
    f = body_b(int(r * 1.2))
    w = d.textlength(str(n), font=f)
    d.text((x - w / 2, y - r * 0.72), str(n), font=f, fill=fill)


def wrap(d, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


# ----------------------------------------------------------------------
# 3D line rendering with PyVista
# ----------------------------------------------------------------------
KINDS = {
    #          fill colour       line colour   line w  silhouette w  ambient diffuse
    "new":    ((1.0, 1.0, 1.0), (0.05, 0.05, 0.05), 2.4, 4.2, 0.80, 0.26),
    "old":    ((1.0, 1.0, 1.0), (0.60, 0.60, 0.60), 1.5, 2.6, 0.88, 0.14),
    "ghost":  ((1.0, 1.0, 1.0), (0.70, 0.70, 0.70), 0.0, 2.4, 0.95, 0.07),
    "accent": ((0.98, 0.86, 0.80), (0.05, 0.05, 0.05), 2.4, 4.2, 0.75, 0.30),
    "dark":   ((0.32, 0.32, 0.32), (0.05, 0.05, 0.05), 2.0, 4.0, 0.70, 0.35),
    "figure": ((1.0, 0.975, 0.945), (0.70, 0.70, 0.70), 0.0, 0.0, 0.93, 0.10),
    "tone":   ((0.86, 0.86, 0.86), (0.05, 0.05, 0.05), 2.2, 4.0, 0.80, 0.25),
}


import vtk as _vtk
# push filled surfaces slightly back so the lines on them always draw on top
_vtk.vtkMapper.SetResolveCoincidentTopologyToPolygonOffset()
_vtk.vtkMapper.SetResolveCoincidentTopologyPolygonOffsetParameters(2.0, 6.0)


def add_line(p, mesh, kind="new", edges=None, feature_angle=40):
    """White-card shading + black edges + a heavier outline, like a line axo."""
    fill, line, lw, sw, amb, dif = KINDS[kind]
    p.add_mesh(mesh, color=fill, smooth_shading=True, split_sharp_edges=True, ambient=amb,
               diffuse=dif, specular=0.0,
               silhouette=dict(color=line, line_width=sw) if sw else None)
    if lw:
        e = edges if edges is not None else mesh.extract_feature_edges(
            feature_angle, boundary_edges=True, non_manifold_edges=False, manifold_edges=False)
        if e is not None and e.n_points:
            p.add_mesh(e, color=line, line_width=lw)


def mannequin(mesh, iters=260):
    """Smooth a body into an architectural scale figure (no face detail)."""
    import numpy as _np
    # close the eye and mouth openings (they'd draw as outlines)
    m = mesh.extract_surface(algorithm="dataset_surface").fill_holes(120).clean()
    m = m.smooth_taubin(n_iter=iters, pass_band=0.02)
    # the face and chest get an extra plain smoothing so no features read
    lap = m.smooth(n_iter=150, relaxation_factor=0.1)
    z = _np.asarray(m.points)[:, 2]
    zmax = z.max()
    w = _np.clip((z - (zmax - 520)) / 80.0, 0, 1)[:, None]      # head + chest band
    m.points = _np.asarray(m.points) * (1 - w) + _np.asarray(lap.points) * w
    return m.compute_normals(auto_orient_normals=True)
