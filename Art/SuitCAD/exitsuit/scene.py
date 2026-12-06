"""
scene.py - shared helpers: the rig in its real colours, the body, a camera.
"""
import numpy as np, pyvista as pv
import load_rig, body as B
pv.OFF_SCREEN = True
pv.global_theme.allow_empty_mesh = True

BIRCH, BLACK, ORANGE, SKIN = "#d9bf93", "#2b2c30", "#ff5a1f", "#b9bcc1"

def rig_parts():
    out = []
    for p in load_rig.load():
        c = np.array(p["center"]); s = np.array(p["size"])
        if np.hypot(c[0], c[1]) > 760:          # flat cut sheets laid out beside it
            continue
        if s[0] > 1800:                          # the 2 m floor circle is a drawing aid
            continue
        if c[2] < 300:
            col = BIRCH
        elif s[0] > 330 and s[2] < 40 and c[2] > 1250:
            col = ORANGE                         # vertebrae
        else:
            col = BLACK
        p["color"] = col
        out.append(p)
    return out

def plotter(size=(1400, 1600), bg="white"):
    p = pv.Plotter(off_screen=True, window_size=size)
    p.set_background(bg)
    p.enable_parallel_projection()
    p.enable_anti_aliasing("msaa")
    return p

def add_rig(p, parts, edge=True, opacity=1.0):
    for q in parts:
        p.add_mesh(q["mesh"], color=q["color"], smooth_shading=True, split_sharp_edges=True,
                   ambient=0.3, diffuse=0.75, specular=0.15, opacity=opacity)
        if edge:
            p.add_mesh(q["mesh"].extract_feature_edges(45, boundary_edges=False, non_manifold_edges=False),
                       color="black", line_width=1.0, opacity=opacity)

def camera(p, view, focus, scale):
    d = np.array(view, float); d /= np.linalg.norm(d)
    p.camera.focal_point = focus
    p.camera.position = np.array(focus) + d * 6000
    p.camera.up = (0, 0, 1)
    p.camera.parallel_scale = scale
    p.reset_camera_clipping_range()
