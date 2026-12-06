"""
render_suit.py - pictures of the whole kit on the EXIT SUIT.
Run: python3 render_suit.py   ->  ../out/suit/*.png
"""
import os, numpy as np, pyvista as pv
import scene as S, fit as F

OUT = os.path.join(os.path.dirname(__file__), "..", "out", "suit")
os.makedirs(OUT, exist_ok=True)
_cache = {}

def layers():
    if not _cache:
        _cache["rig"] = S.rig_parts()
        _cache["body"] = F.get_body()[0]
        _cache["harness"] = F.harness()
        _cache["skin"] = F.skin()
        _cache["sensors"] = F.sensors()
        _cache["knee"] = F.knee_modules()
        _cache["hands"] = F.gloves_and_hilts()
        pk = F.packs_and_rig_sensors()
        _cache["packs"] = [i for i in pk if not i["name"].startswith("rig_")]
        _cache["rigsens"] = [i for i in pk if i["name"].startswith("rig_")]
    return _cache

import sys as _sys, os as _os
_sys.path.insert(0, _os.path.join(_os.path.dirname(__file__), ".."))
import style as ST

KIT = ("harness", "skin", "sensors", "knee", "hands", "packs", "rigsens")
_mann = {}


def kind_for(layer, it, emph):
    if layer not in emph:
        return "old"
    if layer == "skin":
        return "tone"
    if layer == "harness" and it.get("name") != "bolts":
        return "dark"
    if it.get("color") in ("#30343a", "#3a3d42", "#2b2d31", "#5a5f68", "#3b3f46"):
        return "dark"
    return "new"


def add_items(p, layer, items, emph, opacity=1.0):
    for it in items:
        k = kind_for(layer, it, emph)
        if opacity < 1 and layer == "skin":
            p.add_mesh(it["mesh"], color=(0.9, 0.9, 0.9), opacity=opacity, smooth_shading=True,
                       ambient=0.8, diffuse=0.2)
            if "edge" in it and it["edge"].n_points:
                p.add_mesh(it["edge"], color=(0.1, 0.1, 0.1), line_width=1.6)
            continue
        e = it.get("edge")
        if layer == "skin" and e is not None:
            ST.add_line(p, it["mesh"], k, edges=e)
        else:
            ST.add_line(p, it["mesh"], k)


def scene(show=("rig", "body") + KIT, emph=KIT, view=(0.6, -1, 0.3), focus=(0, 0, 1130), scale=1000,
          size=(1400, 1700), skin_opacity=1.0, path=None, extra=None, **_):
    L = layers()
    p = S.plotter(size)
    if "rig" in show:
        for q in L["rig"]:
            ST.add_line(p, q["mesh"], "old" if "rig" not in emph else "new")
    if "body" in show:
        if "m" not in _mann:
            _mann["m"] = ST.mannequin(L["body"])
        ST.add_line(p, _mann["m"], "figure")      # outline added afterwards, from the picture
    for k in KIT:
        if k in show:
            add_items(p, k, L[k], emph, skin_opacity if k == "skin" else 1.0)
    if extra:
        extra(p)
    S.camera(p, view, focus, scale)
    img = p.screenshot(None, return_img=True)
    if "body" in show:
        img = figure_outline(img, view, focus, scale, size)
    if path:
        from PIL import Image as _I
        _I.fromarray(img).save(path)
    return p, img


def figure_outline(img, view, focus, scale, size):
    """Draw the figure's outer outline only (no face or body detail): render
    the figure alone, take the edge of its shape, and draw that edge wherever
    the figure is the thing you can see."""
    import numpy as np
    from scipy import ndimage
    q = S.plotter(size)
    q.add_mesh(_mann["m"], color="white", ambient=1.0, diffuse=0.0, specular=0.0)
    S.camera(q, view, focus, scale)
    q.set_background((0, 0, 0))
    alone = q.screenshot(None, return_img=True)
    q.close()
    mask = alone.mean(axis=2) > 128
    edge = mask & ~ndimage.binary_erosion(mask, iterations=3)
    # draw it only where the figure itself is what you see (its warm-white fill)
    I = img.astype(int)
    warm = ((I[:, :, 0] - I[:, :, 2]) > 4) & (I[:, :, 0] > 170)
    draw = edge & ndimage.binary_dilation(warm, iterations=2)
    out = img.copy()
    out[draw] = (90, 90, 90)
    return out


if __name__ == "__main__":
    p, _ = scene(path=os.path.join(OUT, "test_front.png")); p.close()
    p, _ = scene(view=(1, 0.3, 0.2), path=os.path.join(OUT, "test_side.png")); p.close()
