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

def add_items(p, items, edges=True, opacity=1.0):
    for it in items:
        p.add_mesh(it["mesh"], color=it["color"], smooth_shading=True, split_sharp_edges=True,
                   ambient=0.3, diffuse=0.75, specular=0.2, opacity=opacity)
        if edges and it["mesh"].n_cells < 60000:
            fe = it["mesh"].extract_feature_edges(50, boundary_edges=True, non_manifold_edges=False)
            if fe.n_points:
                p.add_mesh(fe, color="black", line_width=1.2, opacity=opacity)
        if "edge" in it and it["edge"].n_points:
            p.add_mesh(it["edge"], color=F.STITCH, line_width=2.5)

def scene(show=("rig", "body", "harness", "skin", "sensors", "knee", "hands", "packs", "rigsens"),
          view=(0.6, -1, 0.3), focus=(0, 0, 1130), scale=1000, size=(1400, 1700), body_color=S.SKIN,
          skin_opacity=1.0, path=None, extra=None):
    L = layers()
    p = S.plotter(size)
    p.add_light(pv.Light(position=(2000, -3000, 4000), light_type="scene light", intensity=0.5))
    if "rig" in show:
        S.add_rig(p, L["rig"])
    if "body" in show:
        p.add_mesh(L["body"], color=body_color, smooth_shading=True, ambient=0.25, diffuse=0.8, specular=0.05)
    for k in ("harness", "knee", "hands", "packs", "rigsens", "sensors"):
        if k in show:
            add_items(p, L[k])
    if "skin" in show:
        add_items(p, L["skin"], edges=False, opacity=skin_opacity)
    if extra:
        extra(p)
    S.camera(p, view, focus, scale)
    img = p.screenshot(path, return_img=True)
    cam = p.camera
    def project(pt):
        import vtk
        c = vtk.vtkCoordinate(); c.SetCoordinateSystemToWorld(); c.SetValue(*pt)
        x, y = c.GetComputedDoubleDisplayValue(p.renderer)
        return x, size[1] - y
    pts = {}
    p._project = project
    return p, img

if __name__ == "__main__":
    p, _ = scene(path=os.path.join(OUT, "test_front.png")); p.close()
    p, _ = scene(view=(1, 0.3, 0.2), path=os.path.join(OUT, "test_side.png")); p.close()
