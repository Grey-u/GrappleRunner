"""
fit.py - puts every new part ON the EXIT SUIT, fitted to a real body.
=====================================================================

WHAT THIS IS
    Builds, as 3D meshes in the rig's own coordinates (mm, Z up, player faces -Y):
      * the HARNESS: padded belt, leg loops, crossed shoulder straps, plus the
        bolts and D-rings that tie it to the pelvis cradle and the spine;
      * the HAPTIC SKIN: leather panels over forearms, upper arms, chest,
        thighs and shins (like Willie's suit), with the sensors and tappers
        sitting in pockets on the inside;
      * the KNEE BRAKE MODULES on both knees (our CAD parts, lined up on the
        real knee joint);
      * the GLOVE units on the backs of the hands, HILT holsters on the belt,
        the leg electronics packs, and the RIG SENSORS (base rotation, lean,
        crouch) that let the game read how you move the suit.

HOW IT KNOWS WHERE THINGS GO
    body.py gives a 1.75 m body standing in the rig, with a point at every
    joint. Straps are slices round the body; skin panels are patches of the
    body's own surface, lifted 6 mm off it; pods sit on that surface,
    turned to face out.
"""
import numpy as np
import pyvista as pv
import cadquery as cq
import body as B

# Colours
WEBBING, WEBBING2, STEEL = "#2456a6", "#c8352b", "#b9bec6"
LEATHER, STITCH = "#d88a64", "#5a2d18"
POD, POD2, BOARD = "#f2a33a", "#4a8fd8", "#2f8a4b"

_body = None
BOLT_AT = {}


def get_body():
    global _body
    if _body is None:
        _body = B.load()
    return _body


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def cq_mesh(shape):
    sols = shape.solids().vals()
    s = sols[0] if len(sols) == 1 else cq.Compound.makeCompound(sols)
    vs, ts = s.tessellate(0.2, 0.3)
    pts = np.array([[v.x, v.y, v.z] for v in vs])
    return pv.PolyData(pts, np.hstack([[3, *t] for t in ts]).astype(np.int64))


def frame_matrix(origin, x, y, z):
    M = np.eye(4)
    M[:3, 0], M[:3, 1], M[:3, 2], M[:3, 3] = x, y, z, origin
    return M


def place(mesh, origin, x, y, z):
    return mesh.transform(frame_matrix(origin, x, y, z), inplace=False)


# ----------------------------------------------------------------------
# Body surface helpers
# ----------------------------------------------------------------------
def contour(z, pick=None, offset=6.0):
    """Closed loop round the body at height z (pick: 'l', 'r' or None)."""
    m, _ = get_body()
    sl = m.slice(normal="z", origin=(0, 0, z)).connectivity()
    loops = []
    for rid in np.unique(sl["RegionId"]):
        part = sl.extract_values(rid, scalars="RegionId").extract_surface(algorithm="dataset_surface")
        loops.append(np.asarray(part.points))
    if pick == "l":
        loops = [l for l in loops if l[:, 0].mean() > 30]
    elif pick == "r":
        loops = [l for l in loops if l[:, 0].mean() < -30]
    loop = max(loops, key=len)
    c = loop.mean(axis=0)
    ang = np.arctan2(loop[:, 1] - c[1], loop[:, 0] - c[0])
    loop = loop[np.argsort(ang)]
    # resample to 120 points, push outward
    out = []
    for a in np.linspace(-np.pi, np.pi, 121)[:-1]:
        d = np.array([np.cos(a), np.sin(a), 0])
        proj = (loop - c) @ d
        perp = np.linalg.norm((loop - c) - np.outer(proj, d), axis=1)
        k = np.argmin(perp + (proj < 0) * 1e6)
        r = proj[k]
        out.append(c + d * (r + offset))
    return np.array(out), c


def band(loop, width, thick=3.0, color=WEBBING):
    """A strap round a closed loop: width up/down, thickness outward."""
    n = len(loop)
    c = loop.mean(axis=0)
    pts, faces = [], []
    for i, p in enumerate(loop):
        out = unit((p - c) * [1, 1, 0])
        for dz in (-width / 2, width / 2):
            pts.append(p + [0, 0, dz])
            pts.append(p + [0, 0, dz] + out * thick)
    pts = np.array(pts)
    for i in range(n):
        j = (i + 1) % n
        a = 4 * i
        b = 4 * j
        # outer face, inner face, top, bottom
        faces += [4, a + 1, b + 1, b + 3, a + 3]
        faces += [4, a, a + 2, b + 2, b]
        faces += [4, a + 2, a + 3, b + 3, b + 2]
        faces += [4, a, b, b + 1, a + 1]
    return pv.PolyData(pts, np.array(faces, np.int64)).triangulate()


def surface_path(ctrl, offset=7.0, n=90):
    """A smooth path through control points, pressed onto the body surface."""
    m, _ = get_body()
    sp = pv.Spline(np.array(ctrl, float), n).points
    out, nor = [], []
    for p in sp:
        k = m.find_closest_point(p)
        q = m.points[k]
        nn = m.point_data["Normals"][k]
        out.append(q + nn * offset)
        nor.append(nn)
    out = np.array(out)
    # light smoothing so it doesn't follow every bump
    for _ in range(3):
        out[1:-1] = 0.25 * out[:-2] + 0.5 * out[1:-1] + 0.25 * out[2:]
    return out, np.array(nor)


def ribbon(path, normals, width=38.0, thick=3.0):
    pts, faces = [], []
    for i, p in enumerate(path):
        t = unit(path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)])
        w = unit(np.cross(normals[i], t))
        for s in (-1, 1):
            pts.append(p + w * s * width / 2)
            pts.append(p + w * s * width / 2 + normals[i] * thick)
    pts = np.array(pts)
    for i in range(len(path) - 1):
        a, b = 4 * i, 4 * (i + 1)
        faces += [4, a + 1, a + 3, b + 3, b + 1, 4, a, b, b + 2, a + 2,
                  4, a, a + 1, b + 1, b, 4, a + 2, b + 2, b + 3, a + 3]
    return pv.PolyData(pts, np.array(faces, np.int64)).triangulate()


def surface_patch(margin_fn, offset=6.0, thick=2.5):
    """A panel made from the body's own skin where margin_fn(points) > 0.
    margin_fn returns HOW FAR inside the panel each point is (mm), so the cut
    can fall between mesh points and the panel edge comes out smooth."""
    m, _ = get_body()
    work = m.copy()
    work.point_data["margin"] = margin_fn(m.points)
    work.point_data["nx"] = m.point_data["Normals"]
    sub = work.clip_scalar(scalars="margin", value=0.0, invert=False).extract_surface(algorithm="dataset_surface")
    nrm = np.asarray(sub.point_data["nx"])
    nrm = nrm / np.linalg.norm(nrm, axis=1)[:, None]
    outer = sub.copy()
    outer.points = sub.points + nrm * (offset + thick)
    edge = outer.extract_feature_edges(boundary_edges=True, feature_edges=False,
                                       manifold_edges=False, non_manifold_edges=False)
    return outer, edge


def seg_mask(a, b, t0, t1, rmax, extra=None):
    a, b = np.array(a), np.array(b)
    ab = b - a
    L2 = ab @ ab

    L = np.sqrt(L2)

    def f(P):
        t = ((P - a) @ ab) / L2
        d = np.linalg.norm(P - (a + np.outer(t, ab)), axis=1)
        m = np.minimum.reduce([(t - t0) * L, (t1 - t) * L, rmax - d])
        if extra is not None:
            m = np.minimum(m, extra(P))
        return m
    return f


def on_surface(target, toward):
    """Closest skin point to 'target', and the outward normal there."""
    m, _ = get_body()
    k = m.find_closest_point(np.array(target, float) + unit(toward) * 200)
    return m.points[k], m.point_data["Normals"][k]


def pod(size, color, at, normal, up, r=4.0, lift=9.0):
    sx, sy, sz = size
    shp = cq.Workplane("XY").box(sx, sy, sz).edges().fillet(min(r, min(size) / 2.2))
    mesh = cq_mesh(shp).translate((0, 0, sz / 2), inplace=False)
    z = unit(normal)
    y = unit(np.array(up) - z * (np.dot(up, z)))
    x = np.cross(y, z)
    return dict(mesh=place(mesh, np.array(at) + z * lift, x, y, z), color=color)


# ----------------------------------------------------------------------
# The kit
# ----------------------------------------------------------------------
def harness():
    m, J = get_body()
    items = []
    belt, _ = contour(J["pelvis"][2] - 40, None, 8)
    items.append(dict(mesh=band(belt, 75, 8), color=WEBBING, name="belt"))
    for side in "lr":
        hip, knee = J[f"{side}-upper-leg"], J[f"{side}-knee"]
        zl = hip[2] - 0.30 * (hip[2] - knee[2])
        loop, _ = contour(zl, side, 6)
        items.append(dict(mesh=band(loop, 45, 4), color=WEBBING, name=f"legloop_{side}"))
    # crossed shoulder straps: back anchor high on the spine -> over shoulder -> chest -> opposite hip
    for s in (1, -1):
        sh = J["l-shoulder" if s > 0 else "r-shoulder"]
        ctrl = [[s * 70, 140, 1640], [s * 120, 60, 1700], [s * 135, -40, 1660],
                [s * 95, -120, 1540], [0, -150, 1420], [-s * 95, -140, 1240], [-s * 150, -110, 1160]]
        path, nor = surface_path(ctrl, 9)
        items.append(dict(mesh=ribbon(path, nor, 40, 3), color=WEBBING2, name=f"shoulder_{s}"))
    # bolts + D-rings where the belt meets the pelvis cradle (two each side, at the back-side)
    bolts = []
    c = belt.mean(axis=0)
    import scene as _S
    rigpts = np.vstack([np.asarray(q["mesh"].points) for q in _S.rig_parts()])
    zb = belt[:, 2].mean()
    rigpts = rigpts[np.abs(rigpts[:, 2] - zb) < 45]
    for sx in (1, -1):
        side_pts = rigpts[rigpts[:, 0] * sx > 60]
        # the belt point closest to the cradle on this side = where it gets bolted
        dmin = [np.min(np.linalg.norm(side_pts[:, :2] - p[:2], axis=1)) for p in belt]
        k = int(np.argmin(np.where((belt[:, 0] * sx) > 40, dmin, 1e9)))
        o = unit((belt[k] - c) * [1, 1, 0])
        for dz in (-18, 18):
            at = belt[k] + o * 8 + [0, 0, dz]
            bolts.append(pv.Cylinder(center=at + o * 4, direction=o, radius=7.5, height=6, resolution=6))
            bolts.append(pv.Cylinder(center=at + o * 0.5, direction=o, radius=10, height=2, resolution=24))
        ring = pv.ParametricTorus(ringradius=14, crosssectionradius=2.8)
        side = unit(np.cross(o, [0, 0, 1]))
        M = frame_matrix(belt[k] + o * 12 + [0, 0, -58], side, [0, 0, 1], o)
        bolts.append(ring.transform(M, inplace=False))
        if sx == 1:
            BOLT_AT["l"] = belt[k] + o * 12
            BOLT_AT["ring_l"] = belt[k] + o * 12 + [0, 0, -58]
    items.append(dict(mesh=bolts[0].merge(bolts[1:]), color=STEEL, name="bolts"))
    return items


def skin():
    """Leather panels (Willie-style haptic skin) + what sits inside them."""
    m, J = get_body()
    panels = []
    for side in "lr":
        sh, el, ha = J[f"{side}-shoulder"], J[f"{side}-elbow"], J[f"{side}-hand"]
        hip, kn, an = J[f"{side}-upper-leg"], J[f"{side}-knee"], J[f"{side}-ankle"]
        panels.append(("forearm_" + side, seg_mask(el, ha, 0.12, 0.80, 60)))
        panels.append(("upperarm_" + side, seg_mask(sh, el, 0.25, 0.88, 65)))
        panels.append(("thigh_" + side, seg_mask(hip, kn, 0.42, 0.80, 95,
                                                  extra=lambda P, s=side: (P[:, 0] - 25) if s == "l" else (-25 - P[:, 0]))))
        panels.append(("shin_" + side, seg_mask(kn, an, 0.12, 0.78, 70)))
    chest = lambda P: np.minimum.reduce([P[:, 2] - 1330, 1600 - P[:, 2], 150 - np.abs(P[:, 0]), -20 - P[:, 1]])
    panels.append(("chest", chest))
    out = []
    for name, f in panels:
        surf, edge = surface_patch(f)
        out.append(dict(mesh=surf, edge=edge, color=LEATHER, name=name))
    return out


def sensors():
    """Pods on the skin: motion sensors, tappers, buzzers, muscle sensors."""
    m, J = get_body()
    P = []
    for side, sx in (("l", 1), ("r", -1)):
        hip, kn, an = J[f"{side}-upper-leg"], J[f"{side}-knee"], J[f"{side}-ankle"]
        el, ha, sh = J[f"{side}-elbow"], J[f"{side}-hand"], J[f"{side}-shoulder"]
        up_t, up_s, up_f = unit(hip - kn), unit(kn - an), unit(el - ha)
        # motion sensors (orange): thigh front-out, shin front, top of foot, forearm, upper arm
        # top of the foot: highest skin point over the middle of the foot
        fm = (J[f"{side}-foot-1"] + J[f"{side}-ankle"]) / 2
        cand = np.where((np.linalg.norm(m.points[:, :2] - fm[:2], axis=1) < 25) & (m.points[:, 2] < fm[2] + 60))[0]
        kf = cand[np.argmax(m.points[cand, 2])]
        P.append(dict(pod((26, 34, 11), POD, m.points[kf], m.point_data["Normals"][kf], (0, -1, 0)), name=f"imu_foot_{side}", kind="imu"))
        for tgt, toward, up, nm in [
                (kn + 0.55 * (hip - kn), (0.5 * sx, -1, 0), up_t, "imu_thigh"),
                (an + 0.55 * (kn - an), (0.2 * sx, -1, 0), up_s, "imu_shin"),
                (ha + 0.55 * (el - ha), (0, 0, 1), up_f, "imu_forearm"),
                (el + 0.5 * (sh - el), (sx, 0, 0.6), unit(sh - el), "imu_upperarm")]:
            p, n = on_surface(tgt, toward)
            P.append(dict(pod((26, 34, 11), POD, p, n, up), name=f"{nm}_{side}", kind="imu"))
        # tappers (red): shin front, thigh front
        for tgt, toward, up, nm in [(an + 0.72 * (kn - an), (0, -1, 0), up_s, "tap_shin"),
                                     (kn + 0.35 * (hip - kn), (0, -1, 0), up_t, "tap_thigh")]:
            p, n = on_surface(tgt, toward)
            P.append(dict(pod((26, 34, 24), "#d94a3d", p, n, up), name=f"{nm}_{side}", kind="tap"))
        # muscle sensor (green) on the forearm, inside
        p, n = on_surface(ha + 0.75 * (el - ha), (0, 0, -1))
        P.append(dict(pod((22, 40, 6), BOARD, p, n, up_f), name=f"emg_{side}", kind="emg"))
    # buzzers on the chest (4) and spine side of the ribs (2)
    for x, z in [(-60, 1540), (60, 1540), (-70, 1420), (70, 1420)]:
        p, n = on_surface((x, 0, z), (0, -1, 0))
        P.append(dict(pod((16, 16, 7), "#3b3f46", p, n, (0, 0, 1)), name="buzz", kind="lra"))
    return P


def knee_modules():
    """Our knee-brake CAD, lined up on each real knee."""
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import suit_parts as SP
    m, J = get_body()
    keep = ("thighbar", "shinbar", "pin", "magnet", "as5600", "cap", "hub", "brake", "bracket")
    out = []
    for side, sx in (("l", 1), ("r", -1)):
        hip, kn, an = J[f"{side}-upper-leg"], J[f"{side}-knee"], J[f"{side}-ankle"]
        zax = unit(unit(hip - kn) + unit(kn - an))
        out_dir = unit(np.array([sx, 0, 0]) - zax * zax[0] * sx)
        yax = unit(np.cross(zax, out_dir))
        if yax[1] > 0:
            yax = -yax                       # CAD +Y must be the front of the leg (-Y in the rig)
        xax = unit(np.cross(yax, zax))
        if np.dot(xax, out_dir) < 0:
            xax = -xax
        # how far the outside of the knee is from the joint
        loop, c = contour(kn[2], side, 0)
        r = np.max((loop - kn) @ out_dir)
        origin = kn + out_dir * (r + 6) + np.array([0, -10, 0])
        for p in SP.knee_parts():
            if p.key in keep:
                mesh = cq_mesh(p.shape)
                out.append(dict(mesh=place(mesh, origin, xax, yax, zax), color=p.color, name=f"knee_{p.key}_{side}"))
        # brace cuffs, fitted to this leg (dark plastic)
        for f, w in ((0.38, 60), (-0.40, 60)):
            seg = (hip - kn) if f > 0 else (kn - an)
            z = (kn + seg * f)[2] if f > 0 else (kn + seg * f)[2]
            lp, _ = contour(z, side, 10)
            out.append(dict(mesh=band(lp, w, 5), color="#3a3d42", name=f"cuff_{side}"))
    return out


def gloves_and_hilts():
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import suit_parts as SP
    m, J = get_body()
    out = []
    gparts = [p for p in SP.glove_parts() if p.key in ("gbase", "cover", "pod") or p.key.startswith(("servo", "spool"))]
    hparts = [p for p in SP.hilt_parts() if p.key in ("pommel", "shell_f", "shell_b", "head", "lid", "tracker")]
    for side, sx in (("l", 1), ("r", -1)):
        el, ha = J[f"{side}-elbow"], J[f"{side}-hand"]
        fing = J[f"{side}-hand-2"]
        hc = ha + (fing - ha) * 1.2
        pts = m.points[np.linalg.norm(m.points - hc, axis=1) < 38]
        c = pts.mean(axis=0)
        w, v = np.linalg.eigh(np.cov((pts - c).T))
        nrm = v[:, 0]
        if np.dot(nrm, [sx, 0, 1]) < 0:
            nrm = -nrm
        along = unit(fing - el)
        along = unit(along - nrm * np.dot(along, nrm))
        xg = unit(np.cross(along, nrm))
        k = m.find_closest_point(c + nrm * 80)
        base = m.points[k] + nrm * 3 - along * 8
        for p in gparts:
            if p.key == "pod":
                continue
            mesh = cq_mesh(p.shape).scale(0.85, inplace=False)
            out.append(dict(mesh=place(mesh, base, xg, along, nrm), color=p.color, name=f"glove_{p.key}_{side}"))
        # finger rings on the middle bone of each finger, strings back to the spools
        front = base + along * 40 + nrm * 14
        for fi in range(1, 6):
            jn = J.get(f"{side}-finger-{fi}-3") if fi > 1 else J.get(f"{side}-finger-1-3")
            if jn is None:
                continue
            kk = m.find_closest_point(jn + nrm * 60)
            rp = m.points[kk] + nrm * 3
            out.append(dict(mesh=pv.Sphere(radius=5, center=rp), color=POD, name=f"ring_{fi}_{side}"))
            sp = front + xg * (fi - 3) * 9
            out.append(dict(mesh=pv.Tube(pointa=sp, pointb=rp, radius=0.7), color="#111111", name="string"))
        # wrist pod on the forearm, just above the wrist
        wp, wn = on_surface(ha + 0.28 * (el - ha), nrm)
        out.append(dict(pod((44, 32, 14), POD2, wp, wn, unit(el - ha), lift=6), name=f"wristpod_{side}"))
        # hilt in a holster on the belt, pommel down, at the side of the hip
        hip = J[f"{side}-upper-leg"]
        hb = np.array([sx * 205, -60, hip[2] - 250])
        hold = pv.Cylinder(center=hb + [0, 0, 70], direction=(0, 0, 1), radius=24, height=150, resolution=32)
        out.append(dict(mesh=hold, color="#3a3d42", name=f"holster_{side}"))
        for p in hparts:
            mesh = cq_mesh(p.shape)
            mesh = mesh.rotate_z(90 * sx, inplace=False)
            out.append(dict(mesh=mesh.translate(hb + [0, 0, -40], inplace=False), color=p.color,
                            name=f"hilt_{p.key}_{side}"))
    return out


def packs_and_rig_sensors():
    m, J = get_body()
    out = []
    # leg electronics packs on the belt, one each side at the front
    for sx in (1, -1):
        p, n = on_surface((sx * 120, -60, J["pelvis"][2] - 40), (sx * 0.6, -1, 0))
        out.append(dict(pod((90, 70, 32), "#30343a", p, n, (0, 0, 1), r=8, lift=16), name="legpack"))
    # rig sensors: base rotation (on the bearing under the top disc), lean (on the pole top), crouch (on the pole)
    out.append(dict(mesh=pv.Cylinder(center=(0, 0, 905), direction=(0, 0, 1), radius=34, height=26), color=POD, name="rig_lean_imu"))
    out.append(dict(mesh=pv.Box(bounds=(32, 62, -15, 15, 600, 640)), color=POD, name="rig_crouch_sensor"))
    out.append(dict(mesh=pv.Cylinder(center=(0, 0, 278), direction=(0, 0, 1), radius=60, height=18), color=POD, name="rig_rotation_sensor"))
    return out
