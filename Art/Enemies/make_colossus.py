"""
make_colossus.py  -  the Warden: a 14-metre broken stone statue that wakes up
==============================================================================
WHAT THIS IS
  Our first big enemy, and the giant for the "one signature moment per run": you swing round
  behind it and cut the glowing seam at the back of its neck. It follows the design bible's
  "broken giant statues" idea, so it belongs to the same world as the ruins. Our own design.

HOW IT IS MADE
  Each body part is carved like a real statue: start with a simple block, press shapes
  together, cut lines and chips out of it, then weather it. In maths terms every shape is a
  "distance field": a function that says how far any point is from the surface. Joining shapes
  = keep the smaller distance; carving = keep the larger. At the end the surface is turned
  into triangles.
  Every part is SOLID stone and hangs on ONE bone, so nothing stretches like rubber when it
  moves: stone grinds against stone.

WHAT COMES OUT
  colossus.blend / SK_GR_Warden.fbx   the model with skeleton and two animations (Wake, Idle)

HOW TO READ THIS (no coding experience needed)
  Lines starting with # are notes. Sizes are metres. x = its left/right, -y = the way it
  faces, z = up.
Run:  python3 make_colossus.py     (needs: pip install bpy numpy scipy scikit-image)
"""
import math, os, sys
import numpy as np
from scipy.ndimage import gaussian_filter, label, map_coordinates
from skimage.measure import marching_cubes
import bpy
from mathutils import Vector, Matrix, Euler
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("GR_OUT", HERE)
rng = np.random.default_rng(7)

# ---------------------------------------------------------------- 1. weather: 3D noise
_N = [gaussian_filter(np.random.default_rng(i).standard_normal((64, 64, 64)), .8, mode="wrap") for i in range(3)]
_N = [n / n.std() for n in _N]
def noise(p, size, seed=0, octaves=4):
    """Soft random bumps, 'size' metres across, with finer bumps on top."""
    out = 0; amp = 1; tot = 0
    for o in range(octaves):
        q = (p / size * 2 ** o * 2 + 17.3 * seed + 5.1 * o) % 64; out = out + amp * map_coordinates(_N[(seed + o) % 3], q.reshape(-1, 3).T, order=1, mode="grid-wrap").reshape(p.shape[:-1]); tot += amp; amp *= .5
    return out / tot

# ---------------------------------------------------------------- 2. carving tools
def rot(p, deg, axis):
    M = np.array(Matrix.Rotation(math.radians(deg), 3, axis)); return p @ M           # turns the space, so the shape turns the other way
def box(p, c, h, r=.05):
    q = np.abs(p - np.array(c)) - np.array(h) + r; return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
def ell(p, c, h):
    h = np.array(h); q = (p - np.array(c)); k0 = np.linalg.norm(q / h, axis=-1); k1 = np.linalg.norm(q / (h * h), axis=-1) + 1e-9; return k0 * (k0 - 1) / k1
def limb(p, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); d = b - a; t = np.clip(((p - a) @ d) / (d @ d), 0, 1); return np.linalg.norm(p - a - t[..., None] * d, axis=-1) - (ra + (rb - ra) * t)
def join(*ds, k=.12):
    """Press shapes together with a soft seam k wide."""
    r = ds[0]
    for d in ds[1:]:
        h = np.clip(.5 + .5 * (d - r) / k, 0, 1); r = d * (1 - h) + r * h - k * h * (1 - h)
    return r
def cut(a, b, k=.05): return -join(-a, b, k=k)
def groove(d, line, width=.05, depth=.06):
    """Carve a line: 'line' is the distance to a sheet; where it is near zero, sink the stone."""
    return d + depth * np.exp(-(line / width) ** 2)
def mirror(p): q = p.copy(); q[..., 0] = np.abs(q[..., 0]); return q

def chip(d, p, seed, n=9, size=.5, centre=(0, 0, 0), spread=(1, 1, 1)):
    """Knock flat-faced lumps off, as if hit: random planes that bite only where they touch the skin."""
    g = np.random.default_rng(seed)
    for _ in range(n):
        v = g.normal(size=3); v /= np.linalg.norm(v); c = np.array(centre) + v * np.array(spread); s = size * g.uniform(.5, 1.2)
        ball = np.linalg.norm((p - c) * g.uniform(.7, 1.4, 3), axis=-1) - s
        t = g.normal(size=3); t /= np.linalg.norm(t); ball = np.maximum(ball, np.abs((p - c) @ t) - s * .45)
        d = np.maximum(d, -ball)
    return d

def weather(d, p, seed, amount=1.0):
    d = d + amount * (.055 * noise(p, 1.5, seed, 5))                                                # worn hollows
    strata = p[..., 2] * 3.1 + .5 * noise(p, 2.5, seed + 1, 2); d = d + amount * .016 * np.sin(strata * 2 * math.pi)  # faint beds of rock
    c = noise(p, 2.1, seed + 2, 4); return d + amount * .085 * np.exp(-(c / .045) ** 2)            # long cracks

# ---------------------------------------------------------------- 3. the parts
# Each entry: name -> (function of points, box to carve inside, bone it hangs on)
HEAD, NECK = .84, np.array((0, 0, 10.55))                 # a small head on a big body is what makes a giant look giant
def head(p):
    p = (p - NECK) / HEAD + NECK; m = mirror(p); o = np.array((0, 0, 11.55)); q = p - o; mq = m - o
    d = join(ell(q, (0, .05, .35), (.98, 1.12, 1.22)), box(q, (0, -.35, -.35), (.60, .62, .72), .28), k=.35)       # skull and jaw
    d = join(d, box(mq, (.45, -.88, .32), (.52, .22, .13), .09), k=.12)                                             # heavy brow
    d = cut(d, ell(rot(mq - np.array((.40, -1.10, .02)), -10, "Y"), (0, 0, 0), (.36, .36, .17)), k=.06)             # eye hollows
    nose = np.maximum(box(rot(q - np.array((0, -1.08, -.08)), -12, "X"), (0, 0, 0), (.13, .16, .42), .05), -99); d = join(d, nose, k=.08)
    d = join(d, box(mq, (.50, -.70, -.30), (.24, .22, .26), .16), k=.2)                                              # cheeks
    d = groove(d, np.where((q[..., 1] < -.4) & (np.abs(q[..., 0]) < .46), q[..., 2] + .64 + .11 * (q[..., 0] / .46) ** 2, 9), .045, .13)   # stern closed mouth
    d = join(d, box(q, (0, -.88, -.92), (.30, .16, .16), .10), k=.12)                                                # chin
    # a carved helm: raised band round the brow, a centre ridge, and swept side plates
    shell = np.maximum(ell(q, (0, .05, .40), (1.12, 1.26, 1.32)), -(q[..., 2] - .52 - .16 * np.abs(q[..., 0]) - np.where(q[..., 1] > 0, -.9 * np.minimum(q[..., 1], 1), 0))); d = join(d, shell, k=.04)
    d = groove(d, np.abs(q[..., 2] - .74 - .16 * np.abs(q[..., 0])) if False else np.where(q[..., 1] < .2, q[..., 2] - .76 - .16 * np.abs(q[..., 0]), 9), .035, .05)
    crest = np.maximum(ell(q, (0, .25, .75), (.13, 1.45, 1.35)), -(q[..., 2] - .9)); d = join(d, crest, k=.05)
    d = join(d, np.maximum(box(rot(mq - np.array((1.10, .25, .55)), 18, "Y"), (0, 0, 0), (.09, .55, .62), .05), -99), k=.05)
    d = chip(d, q, 3, 6, .34, (0, .25, .8), (1.1, 1.1, 1.0))
    d = np.maximum(d, -np.maximum(box(rot(q, 24, "Y"), (1.25, -.1, 1.45), (.75, .9, .55), .05), -9))                  # one corner of the helm is gone
    return weather(d, p, 1, .38) * HEAD

def neck(p):
    d = join(limb(p, (0, .12, 9.6), (0, .02, 11.1), .66, .60), k=.1); return weather(d, p, 2, .8)

def chest(p):
    m = mirror(p)
    d = join(box(p, (0, .02, 8.85), (1.75, .95, .95), .55), ell(m, (1.75, .05, 9.25), (.95, .95, .75)), ell(m, (.78, -.72, 8.95), (.92, .52, .62)), k=.4)
    d = join(d, ell(m, (.95, .62, 9.15), (1.05, .60, .85)), k=.35)                                                    # shoulder blades
    collar = np.maximum(np.abs(np.linalg.norm((p - np.array((0, -.1, 10.0))) * np.array((.78, .9, .8)), axis=-1) - 1.12) - .20, box(p, (0, 0, 9.4), (2, 2, .95))); d = join(d, collar, k=.06)
    r = np.linalg.norm((p - np.array((0, -.1, 10.0))) * np.array((.78, .9, .8)), axis=-1)
    d = groove(d, np.where(p[..., 1] < 0, r - 1.52, 9), .04, .07); d = groove(d, np.where(p[..., 1] < 0, r - 1.68, 9), .03, .05)
    # a round emblem in the middle of the chest
    e = np.linalg.norm(p[..., [0, 2]] - np.array((0, 8.55)), axis=-1); f = p[..., 1] < -.6
    d = np.where(f, d - .07 * (1 / (1 + np.exp((e - .50) / .02))), d); d = groove(d, np.where(f, e - .36, 9), .035, .08); d = groove(d, np.where(f, e - .16, 9), .035, .08)
    d = groove(d, np.where(p[..., 1] < 0, p[..., 0], 9) + 9 * (p[..., 2] > 8.0), .03, .05)
    # the weak spot: a deep split across the back of the neck
    d = chip(d, p, 11, 13, .75, (0, 0, 8.9), (2.3, 1.2, 1.1)); return weather(d, p, 3)

def belly(p):
    d = join(limb(p, (0, .05, 6.6), (0, .0, 8.2), 1.12, 1.28), k=.1); d = join(d, ell(mirror(p), (.42, -.86, 7.35), (.50, .34, .95)), k=.2)
    for z in (6.95, 7.4, 7.85): d = groove(d, p[..., 2] - z - .10 * np.abs(p[..., 0]), .05, .10)
    return weather(d, p, 4)

def hips(p):
    m = mirror(p); d = join(box(p, (0, 0, 6.15), (1.35, .92, .55), .35), k=.1)
    d = join(d, box(p, (0, 0, 6.55), (1.42, 1.02, .16), .08), k=.04)                                                  # belt
    for i, (x, w) in enumerate(((0, .40), (.86, .36))):                                                               # stone skirt plates
        for s in (-1, 1): d = join(d, box(rot(m - np.array((x, s * (1.02 - .1 * i), 5.55)), s * 9, "X"), (0, 0, 0), (w, .11, .92 - .12 * i), .05), k=.03)
    d = join(d, box(rot(m - np.array((1.45, 0, 5.75)), -12, "Y"), (0, 0, 0), (.12, .70, .72), .05), k=.03)
    d = chip(d, p, 17, 8, .55, (0, 0, 5.4), (1.4, 1.1, .8)); return weather(d, p, 5, .8)

def upperarm(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(limb(q, (2.62, .05, 9.25), (3.0, .05, 7.35), .66, .52), ell(q, (2.72, .02, 9.35), (.86, .86, .78)), k=.25)
        cap = np.maximum(ell(q, (2.72, .02, 9.45), (1.05, 1.02, .98)), -(q[..., 2] - 9.15 + .3 * (q[..., 0] - 2.7))); d = join(d, cap, k=.04); d = groove(d, np.where(q[..., 2] > 9, q[..., 2] - 9.48 + .3 * (q[..., 0] - 2.7), 9), .04, .07)
        d = groove(d, q[..., 2] - 7.95, .05, .09); return weather(chip(d, q, 20 + s, 7, .5, (2.8, 0, 8.7), (.9, .9, 1.1)), p, 6 + s)
    return f
def forearm(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(limb(q, (3.02, .03, 7.1), (3.18, -.12, 5.2), .56, .46), ell(q, (3.02, .05, 6.55), (.66, .66, .85)), k=.2)
        d = join(d, np.maximum(limb(q, (3.05, 0, 6.9), (3.18, -.1, 5.3), .74, .60), np.abs(q[..., 2] - 6.05) - .62), k=.04)
        for z in (5.62, 6.48): d = groove(d, q[..., 2] - z, .045, .08)
        d = groove(d, np.abs(q[..., 2] - 6.05) + np.abs(q[..., 0] - 3.1) * .9 - .30, .04, .07); return weather(chip(d, q, 31 + s, 6, .42, (3.1, 0, 6), (.7, .7, .9)), p, 9 + s)
    return f
def hand(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(box(q, (3.20, -.14, 4.72), (.27, .46, .42), .16), k=.1)
        for i in range(4):                                                                                            # half-curled fingers
            y = -.50 + i * .245; L = (.92, 1, .97, .82)[i]; a = np.array((3.24, y, 4.40)); b = a + np.array((.02, 0, -.46 * L)); c = b + np.array((-.20, 0, -.34 * L)); e = c + np.array((-.24, 0, -.10 * L)); d = join(d, limb(q, a, b, .135, .125), k=.05); d = join(d, limb(q, b, c, .125, .115), k=.03); d = join(d, limb(q, c, e, .115, .09), k=.03)
        d = join(d, limb(q, (3.05, -.52, 4.85), (2.82, -.78, 4.42), .16, .14), k=.08); d = join(d, limb(q, (2.82, -.78, 4.42), (2.72, -.74, 4.08), .135, .11), k=.03); return weather(d, p, 12 + s, .45)
    return f
def thigh(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(limb(q, (.78, .05, 5.9), (.92, -.05, 3.7), .80, .60), ell(q, (.85, -.18, 5.0), (.74, .74, 1.05)), k=.25); d = groove(d, q[..., 2] - 4.25, .05, .08); return weather(chip(d, q, 41 + s, 5, .5, (.9, 0, 4.8), (.8, .8, 1)), p, 14 + s)
    return f
def shin(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(limb(q, (.93, 0, 3.5), (.98, .10, .85), .58, .44), ell(q, (.96, .25, 2.55), (.56, .56, .95)), k=.2)
        greave = np.maximum(join(limb(q, (.93, -.10, 3.55), (.98, -.02, .85), .70, .56), k=.1), np.maximum(q[..., 1] - .05, np.abs(q[..., 2] - 2.2) - 1.32)); d = join(d, greave, k=.04)
        d = join(d, ell(q, (.93, -.52, 3.55), (.46, .32, .46)), k=.08); d = groove(d, np.where(q[..., 1] < 0, q[..., 0] - .95, 9), .04, .08); d = groove(d, np.where(q[..., 1] < 0, q[..., 2] - 1.15, 9), .04, .07); return weather(chip(d, q, 51 + s, 6, .42, (.95, 0, 2.2), (.7, .7, 1.3)), p, 16 + s)
    return f
def foot(s):
    def f(p):
        q = p * np.array((s, 1, 1)); d = join(box(q, (1.0, -.35, .30), (.50, .98, .30), .18), ell(q, (.99, .10, .62), (.50, .60, .48)), k=.2); d = np.maximum(d, -(q[..., 2] - .02))
        for x in (.78, .98, 1.18): d = groove(d, np.where(q[..., 1] < -.95, q[..., 0] - x, 9), .04, .09)
        return weather(d, p, 18 + s, .6)
    return f

J = dict(hips=((0, 0, 6.2), (0, 0, 6.8)), belly=((0, 0, 6.8), (0, 0, 8.0)), chest=((0, 0, 8.0), (0, 0, 9.8)), neck=((0, .1, 9.8), (0, .05, 10.8)), head=((0, .05, 10.8), (0, 0, 12.8)))
PARENT = dict(hips=None, belly="hips", chest="belly", neck="chest", head="neck"); PARTS = dict(head=(head, (-1.6, -1.9, 9.9), (1.7, 2.0, 13.7)), neck=(neck, (-1.1, -1.1, 9.0), (1.1, 1.2, 11.8)), chest=(chest, (-3.0, -1.7, 7.4), (3.0, 1.8, 10.8)), belly=(belly, (-1.7, -1.7, 5.6), (1.7, 1.7, 9.0)), hips=(hips, (-2.1, -1.8, 4.1), (2.1, 1.8, 7.2)))
for s, n in ((1, "l"), (-1, "r")):
    X = lambda a, b: tuple(sorted((a * s, b * s)))
    for name, fn, x, y, z, jt, par in (("upperarm", upperarm, (1.5, 4.0), (-1.3, 1.4), (6.7, 10.8), ((2.62, .05, 9.25), (3.02, .03, 7.2)), "chest"), ("forearm", forearm, (2.1, 4.1), (-1.0, 1.0), (4.5, 7.9), ((3.02, .03, 7.2), (3.18, -.12, 5.15)), "upperarm_"),
        ("hand", hand, (2.3, 3.7), (-1.2, .6), (3.2, 5.4), ((3.18, -.12, 5.15), (3.2, -.12, 4.0)), "forearm_"), ("thigh", thigh, (-.2, 1.9), (-1.2, 1.1), (2.9, 6.9), ((.80, .05, 5.9), (.93, 0, 3.6)), "hips"), ("shin", shin, (.1, 1.8), (-1.1, 1.1), (.2, 4.3), ((.93, 0, 3.6), (.98, .1, .8)), "thigh_"), ("foot", foot, (.3, 1.7), (-1.5, .9), (-.15, 1.4), ((.98, .1, .8), (1.0, -1.0, .15)), "shin_")):
        a, b = X(*x); PARTS[f"{name}_{n}"] = (fn(s), (a, y[0], z[0]), (b, y[1], z[1])); J[f"{name}_{n}"] = tuple((q[0] * s, q[1], q[2]) for q in jt); PARENT[f"{name}_{n}"] = par + (n if par.endswith("_") else "")

def thicker(name):
    """Heavy limbs: grow the skin outwards by this many metres."""
    return next((v for k, v in dict(upperarm=.17, forearm=.21, hand=.09, thigh=.20, shin=.19, foot=.12, belly=.10, neck=.12).items() if name.startswith(k)), 0.0)

def carve(fn, lo, hi, cell):
    ax = [np.arange(a, b, cell) for a, b in zip(lo, hi)]; P = np.stack(np.meshgrid(*ax, indexing="ij"), -1); d = fn(P); d = np.pad(d, 1, constant_values=1.0)
    # nothing floats: keep only the biggest connected lump of stone
    lab, n = label(d < 0); big = np.argmax(np.bincount(lab.ravel())[1:]) + 1 if n > 1 else 1; d = np.where((d < 0) & (lab != big), .5 * cell, d)
    v, f, _, _ = marching_cubes(d, 0.0); return (v - 1) * cell + np.array(lo), f

# ---------------------------------------------------------------- 4. build it in Blender
def build(cell=.045):
    bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; S.render.fps = 24
    ad = bpy.data.armatures.new("Warden"); arm = bpy.data.objects.new("Warden", ad); S.collection.objects.link(arm); bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
    for n, (a, b) in J.items(): e = ad.edit_bones.new(n); e.head, e.tail = a, b
    for n, p in PARENT.items():
        if p: ad.edit_bones[n].parent = ad.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT"); mat = bpy.data.materials.new("M_Warden_Stone"); V, F, G, base = [], [], [], 0
    for n, (fn, lo, hi) in PARTS.items():
        g = thicker(n); v, f = carve(lambda p, fn=fn, g=g: fn(p) - g, np.array(lo) - g, np.array(hi) + g, cell * (.6 if n in ("head", "hand_l", "hand_r") else 1)); V.append(v); F.append(f + base); G.append((n, base, base + len(v))); base += len(v); print(n, len(f), flush=True)
    V, F = np.vstack(V), np.vstack(F); me = bpy.data.meshes.new("SK_GR_Warden"); me.from_pydata(V.tolist(), [], F.tolist()); me.materials.append(mat); me.shade_smooth(); body = bpy.data.objects.new("SK_GR_Warden", me); S.collection.objects.link(body)
    for n, a, b in G: body.vertex_groups.new(name=n).add(list(range(a, b)), 1.0, "REPLACE")
    # remember where each point was at rest, so the stone pattern stays stuck to the stone when it moves
    at = me.attributes.new("rest", "FLOAT_VECTOR", "POINT"); at.data.foreach_set("vector", V.astype(np.float32).ravel())
    d = body.modifiers.new("thin", "DECIMATE"); d.ratio = .30; bpy.context.view_layer.objects.active = body; bpy.ops.object.modifier_apply(modifier="thin")
    body.parent = arm; body.modifiers.new("rig", "ARMATURE").object = arm
    # the light inside: eyes, and the split at the back of the neck (red = danger, the only red in the game)
    glow = bpy.data.materials.new("M_Warden_Core"); glow.use_nodes = True; p = glow.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (.12, .004, .002, 1); p.inputs["Emission Color"].default_value = (1, .045, .012, 1); p.inputs["Emission Strength"].default_value = 9
    for n, loc, sc, bone in (("eye_l", (.336, -.655, 11.405), (.115, .07, .036), "head"), ("eye_r", (-.336, -.655, 11.405), (.115, .07, .036), "head"), ("nape", (0, .66, 10.15), (.44, .16, .20), "neck")):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, location=loc); o = bpy.context.active_object; o.name = n; o.scale = sc; bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.data.materials.append(glow); o.vertex_groups.new(name=bone).add(range(len(o.data.vertices)), 1, "REPLACE"); o.parent = arm; o.modifiers.new("rig", "ARMATURE").object = arm
    return arm, body

def pose(arm, f, angles, root=(0, 0, 0)):
    """Turn bones (degrees, in the statue's own left-right / front-back / up axes) and store the pose at frame f."""
    for n, a in angles.items():
        pb = arm.pose.bones[n]; pb.rotation_mode = "QUATERNION"; B = pb.bone.matrix_local.to_3x3(); R = Euler([math.radians(v) for v in a], "XYZ").to_matrix(); pb.rotation_quaternion = (B.inverted() @ R @ B).to_quaternion(); pb.keyframe_insert("rotation_quaternion", frame=f)
    h = arm.pose.bones["hips"]; h.location = h.bone.matrix_local.to_3x3().inverted() @ Vector(root); h.keyframe_insert("location", frame=f)

# Kneeling asleep, then waking. +x tilts forward/down for the spine; for limbs +x swings back.
SLEEP = dict(hips=(14, 0, 0), belly=(16, 0, 0), chest=(18, 0, 3), neck=(20, 0, 0), head=(18, 0, -4), upperarm_l=(-52, 0, 8), upperarm_r=(-40, 0, -8), forearm_l=(-38, 0, 0), forearm_r=(-55, 0, 0), hand_l=(-10, 0, 0), hand_r=(-10, 0, 0), thigh_l=(-104, 0, 0), thigh_r=(-14, 0, 0), shin_l=(92, 0, 0), shin_r=(88, 0, 0), foot_l=(0, 0, 0), foot_r=(30, 0, 0))
LIFT = dict(SLEEP, hips=(8, 0, 0), belly=(6, 0, 0), chest=(4, 0, -4), neck=(-4, 0, -6), head=(-16, 0, -10), upperarm_l=(-44, 0, 6), upperarm_r=(-24, -6, -8), forearm_r=(-50, 0, 0))
REACH = dict(LIFT, hips=(6, 0, 8), belly=(4, 0, 6), chest=(8, 0, 16), neck=(2, 0, -8), head=(-6, 0, -20), upperarm_r=(-96, -10, -6), forearm_r=(-30, 0, 0), hand_r=(16, 0, 0), upperarm_l=(-30, 8, 10))
DROP = (0, .2, -2.45)

if __name__ == "__main__":
    arm, body = build(float(os.environ.get("CELL", ".045")))
    act = bpy.data.actions.new("Wake"); arm.animation_data_create(); arm.animation_data.action = act
    pose(arm, 1, SLEEP, DROP); pose(arm, 20, SLEEP, DROP); pose(arm, 62, LIFT, (0, .1, -2.3)); pose(arm, 78, LIFT, (0, .1, -2.3)); pose(arm, 118, REACH, (0, -.2, -2.2))
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "colossus.blend")); print("saved", len(body.data.polygons))
