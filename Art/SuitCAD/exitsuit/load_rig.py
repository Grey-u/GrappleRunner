"""
load_rig.py - reads Grey's EXIT SUIT Rhino model ("3d model of rig.3dm") and
turns every solid into a triangle mesh we can render next to our new parts.
Rhino saves a display mesh inside the file for each solid, so we use that.
"""
import numpy as np, pyvista as pv, rhino3dm as r

RIG = "/mnt/user-data/uploads/Documents/exit suit/3d model of rig.3dm"

def load(path=RIG, keep_box=((-1500, 1500), (-1500, 1500), (-100, 2300))):
    m = r.File3dm.Read(path)
    out = []
    for i, o in enumerate(m.Objects):
        g = o.Geometry
        if not isinstance(g, r.Brep):
            continue
        bb = g.GetBoundingBox()
        c = [(bb.Min.X + bb.Max.X) / 2, (bb.Min.Y + bb.Max.Y) / 2, (bb.Min.Z + bb.Max.Z) / 2]
        if not all(lo <= v <= hi for v, (lo, hi) in zip(c, keep_box)):
            continue
        pts, faces = [], []
        for f in g.Faces:
            me = f.GetMesh(r.MeshType.Any)
            if me is None:
                continue
            base = len(pts)
            pts += [(v.X, v.Y, v.Z) for v in me.Vertices]
            for fc in me.Faces:
                a, b, c2, d = fc
                faces += [3, base + a, base + b, base + c2]
                if d != c2:
                    faces += [3, base + a, base + c2, base + d]
        if pts:
            mesh = pv.PolyData(np.array(pts, float), np.array(faces, np.int64))
            size = [bb.Max.X - bb.Min.X, bb.Max.Y - bb.Min.Y, bb.Max.Z - bb.Min.Z]
            out.append(dict(i=i, name=o.Attributes.Name or "", mesh=mesh, center=c, size=size))
    return out
