"""
body.py - a real-proportioned human body standing in the EXIT SUIT.
===================================================================

WHAT THIS IS
    Loads the MakeHuman base body (released CC0, so free to use) and stands it
    in the rig the way a player stands in the suit: feet on the top disc, back
    against the spine, facing forward (-Y in the rig's model).

    MakeHuman also stores helper points at every joint (hips, knees, elbows...)
    so we know exactly where to put the knee brakes, gloves, sensor pods.

UNITS
    Everything is converted to millimetres in the rig's axes:
    Z up, -Y = the way the player faces, +X = the player's LEFT.
"""
import os
import numpy as np
import pyvista as pv

MH_OBJ = os.environ.get("MH_OBJ", "/tmp/mh/base.obj")
HEIGHT_MM = 1750.0          # a typical adult; change to the real player's height
FLOOR_Z = 260.0             # top of the EXIT SUIT's top disc (from the model)
BACK_Y = 98.0               # front face of the vertebra plates (from the model)


def _read_obj(path):
    verts, groups, cur = [], {}, None
    for line in open(path):
        if line.startswith("v "):
            verts.append([float(t) for t in line.split()[1:4]])
        elif line.startswith("g "):
            cur = line.split()[1]
            groups.setdefault(cur, [])
        elif line.startswith("f ") and cur is not None:
            idx = [int(t.split("/")[0]) - 1 for t in line.split()[1:]]
            groups[cur].append(idx)
    return np.array(verts), groups


def load():
    v, g = _read_obj(MH_OBJ)
    # MakeHuman: Y up, faces +Z, units decimetres  ->  rig: Z up, faces -Y, mm
    R = np.array([[1, 0, 0], [0, 0, -1], [0, 1, 0]], float)
    v = v @ R.T
    body_faces = g["body"]
    used = sorted({i for f in body_faces for i in f})
    zmin, zmax = v[used, 2].min(), v[used, 2].max()
    s = HEIGHT_MM / (zmax - zmin)
    v = v * s
    v[:, 2] += FLOOR_Z - v[used, 2].min()
    # joints: the centre of each helper group
    joints = {}
    for name, faces in g.items():
        if name.startswith("joint-"):
            ids = sorted({i for f in faces for i in f})
            joints[name[6:]] = v[ids].mean(axis=0)
    # stand the back against the spine plates (measured at chest height)
    chest_z = joints["spine-3"][2] if "spine-3" in joints else FLOOR_Z + 0.72 * HEIGHT_MM
    band = [i for i in used if abs(v[i, 2] - chest_z) < 40]
    back = v[band, 1].max()
    dy = BACK_Y - back
    v[:, 1] += dy
    for k in joints:
        joints[k] = joints[k] + np.array([0, dy, 0])
    # centre left/right on the pole
    dx = -np.mean([joints["l-upperleg"][0], joints["r-upperleg"][0]]) if "l-upperleg" in joints else 0
    v[:, 0] += dx
    for k in joints:
        joints[k] = joints[k] + np.array([dx, 0, 0])
    faces = []
    for f in body_faces:
        if len(f) == 4:
            faces += [3, f[0], f[1], f[2], 3, f[0], f[2], f[3]]
        else:
            faces += [3, *f[:3]]
    mesh = pv.PolyData(v, np.array(faces, np.int64)).clean()
    mesh = mesh.subdivide(1, "loop")          # finer mesh: smoother panel edges
    mesh = mesh.compute_normals(auto_orient_normals=True)
    return mesh, joints


if __name__ == "__main__":
    m, j = load()
    print(m.bounds)
    for k in sorted(j):
        if not any(t in k for t in ("toe", "finger", "eye", "tongue", "jaw", "ear", "teeth", "f-")):
            print(k, np.round(j[k]))
