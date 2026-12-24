"""
make_odm_blade_v3.py  -  the finished twin blade (one model, used in both hands)
================================================================================
WHAT THIS MAKES (into Art/Weapons/v3/)
  SM_ODMSword.fbx            the model, with the Tip / Base / Edge marker points the game reads
  T_ODMSword_*.png           its "skin": colour, roughness+metal and bumps, baked into pictures
  blade_v3_*.png             preview renders

WHY A VERSION 3: version 2's handle was plain boxes, its triggers floated in the air, and its
bright orange broke our colour rule (only gas canisters may be orange). This one has a
leather-wrapped grip, a knuckle bow that joins guard to pommel, triggers on a real pivot, and
steel with a groove ("fuller") ground down its length.

HOW TO READ THIS (no coding experience needed)
  Lines starting with # are notes. "def name(...)" is a reusable recipe. Sizes are in metres.
  ORIGIN = middle of the grip, blade points along +Y, sharp edge faces +X (same as v1 and v2,
  so the game code needs no change).
Run:  python3 make_odm_blade_v3.py          (needs: pip install bpy numpy)
      add "quick" to skip the picture baking and only render previews
"""
import math, os, sys
import bpy, bmesh
import numpy as np
from mathutils import Vector, Matrix

HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "v3"); os.makedirs(OUT, exist_ok=True)
QUICK = "quick" in sys.argv
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene

# ------------------------------------------------------------------ measurements
Y0, LEN = 0.112, 0.86                 # where the steel leaves the clamp; how long it is
W0, W1 = 0.054, 0.044                 # width at the clamp and at the tip
TIP = 0.075                           # the tip is cut at a slant this long
CURVE = 0.010                         # the blade bends back by 1 cm: a drawing cut, not a plank
HALF = 0.0021                         # half the thickness of the steel
GRIP, TILT = 0.118, math.radians(12)  # grip length, and its pistol-like tilt


# ------------------------------------------------------------------ 1. surfaces
def surface(name, colour, metal, rough, wear=None, grain=None, bump=0.0, streak=(1, 1, 1), spread=0.08):
    """One material. grain = size of the fine texture; wear = colour of rubbed corners."""
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; N = n.nodes; L = n.links
    p = N["Principled BSDF"]; p.inputs["Metallic"].default_value = metal
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = streak
    L.new(tc.outputs["Object"], mp.inputs[0])
    def noise(scale, detail, src):
        q = N.new("ShaderNodeTexNoise"); q.inputs["Scale"].default_value = scale; q.inputs["Detail"].default_value = detail; L.new(src, q.inputs["Vector"]); return q.outputs[0]
    fine = noise(grain or 300, 6, mp.outputs[0]); broad = noise(28, 5, tc.outputs["Object"])
    # roughness: fine grain plus big soft smudges, so highlights break up like handled metal
    mix = N.new("ShaderNodeMath"); mix.operation = "MULTIPLY_ADD"; L.new(fine, mix.inputs[0]); mix.inputs[1].default_value = .5
    half = N.new("ShaderNodeMath"); half.operation = "MULTIPLY"; L.new(broad, half.inputs[0]); half.inputs[1].default_value = .5; L.new(half.outputs[0], mix.inputs[2])
    r = N.new("ShaderNodeMapRange"); L.new(mix.outputs[0], r.inputs[0]); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7
    r.inputs[3].default_value = rough - spread; r.inputs[4].default_value = rough + spread; L.new(r.outputs[0], p.inputs["Roughness"])
    # colour: slightly mottled, with corners rubbed bright
    c = N.new("ShaderNodeMix"); c.data_type = "RGBA"; L.new(broad, c.inputs[0])
    c.inputs[6].default_value = (*[v * .72 for v in colour], 1); c.inputs[7].default_value = (*[min(1, v * 1.25) for v in colour], 1); col = c.outputs[2]
    if wear:
        bv = N.new("ShaderNodeBevel"); bv.inputs["Radius"].default_value = .0011; bv.samples = 6
        g = N.new("ShaderNodeNewGeometry"); d = N.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; L.new(bv.outputs[0], d.inputs[0]); L.new(g.outputs["Normal"], d.inputs[1])
        e = N.new("ShaderNodeMapRange"); L.new(d.outputs["Value"], e.inputs[0]); e.inputs[1].default_value = .995; e.inputs[2].default_value = .90; e.inputs[3].default_value = 0; e.inputs[4].default_value = 1
        k = N.new("ShaderNodeMath"); k.operation = "MULTIPLY"; L.new(e.outputs[0], k.inputs[0])
        ns = N.new("ShaderNodeMapRange"); L.new(noise(90, 4, tc.outputs["Object"]), ns.inputs[0]); ns.inputs[1].default_value = .42; ns.inputs[2].default_value = .6; L.new(ns.outputs[0], k.inputs[1])
        w = N.new("ShaderNodeMix"); w.data_type = "RGBA"; L.new(k.outputs[0], w.inputs[0]); L.new(col, w.inputs[6]); w.inputs[7].default_value = (*wear, 1); col = w.outputs[2]
    L.new(col, p.inputs["Base Color"])
    if bump:
        b = N.new("ShaderNodeBump"); b.inputs["Strength"].default_value = bump; b.inputs["Distance"].default_value = .0004; L.new(fine, b.inputs["Height"]); L.new(b.outputs[0], p.inputs["Normal"])
    return m

STEEL = surface("steel", (.50, .52, .55), 1, .27, grain=70, bump=.05, streak=(26, .8, 26), spread=.045)
EDGE = surface("edge", (.80, .82, .85), 1, .13, grain=90, streak=(30, 1, 30), spread=.03)
DARK = surface("dark", (.075, .08, .088), 1, .40, wear=(.42, .42, .43), grain=500, bump=.10, spread=.10)
LEATHER = surface("leather", (.060, .034, .021), 0, .56, wear=(.17, .10, .06), grain=700, bump=.45, spread=.12)
BRASS = surface("brass", (.60, .43, .21), 1, .30, wear=(.85, .68, .38), grain=300, bump=.04)


# ------------------------------------------------------------------ 2. shape tools
def add(name, bm, mat, angle=32):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o)
    for m in (mat if isinstance(mat, (list, tuple)) else [mat]): me.materials.append(m)
    me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(angle)); return o

def loft(name, rings, mat, closed=False, angle=32):
    """Skin a tube through rings of points (every ring has the same number of points)."""
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]; k = len(R[0])
    for a, b in zip(R, R[1:] + ([R[0]] if closed else [])):
        for i in range(k): bm.faces.new((a[i], a[(i + 1) % k], b[(i + 1) % k], b[i]))
    if not closed: bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])
    return add(name, bm, mat, angle)

def rounded(cx, cy, rx, rz, y, power=4.0, n=40):
    """A ring that sits between an oval (power 2) and a box (power 8), across the blade line."""
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n; c, s = math.cos(a), math.sin(a)
        out.append(Vector((cx + rx * math.copysign(abs(c) ** (2 / power), c), y, cy + rz * math.copysign(abs(s) ** (2 / power), s))))
    return out

def lathe(name, profile, mat, frame, n=40):
    """Turn a profile [(distance along, radius)...] on a lathe, then place it with 'frame'."""
    return loft(name, [[frame @ Vector((r * math.cos(2 * math.pi * i / n), d, r * math.sin(2 * math.pi * i / n))) for i in range(n)] for d, r in profile], mat)

def bevel(o, w, seg=3):
    m = o.modifiers.new("b", "BEVEL"); m.width = w; m.segments = seg; m.limit_method = "ANGLE"; m.harden_normals = True; return o

def plate(name, outline, half, mat, centre_z=0.0, bev=.0008):
    """Cut a shape out of sheet metal: outline in the blade's plane, given half-thickness."""
    bm = bmesh.new(); a = [bm.verts.new((x, y, centre_z - half)) for x, y in outline]; b = [bm.verts.new((x, y, centre_z + half)) for x, y in outline]; k = len(a)
    bm.faces.new(a[::-1]); bm.faces.new(b)
    for i in range(k): bm.faces.new((a[i], a[(i + 1) % k], b[(i + 1) % k], b[i]))
    return bevel(add(name, bm, mat), bev)

def smooth_path(pts, n):
    """A flowing curve through the given points (Catmull-Rom)."""
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        for j in range(n):
            t = j / n; a, b, c, d = map(Vector, P[i - 1:i + 3])
            out.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [Vector(pts[-1])]


# ------------------------------------------------------------------ 3. the steel
def blade():
    # Columns run across the width: (how far across 0..1, half-thickness as a share of HALF).
    cols = [(0, .55), (.022, 1), (.13, 1), (.165, .62), (.205, .50), (.27, .50), (.31, .62), (.345, 1), (.56, 1), (.935, .20), (1.0, .035)]
    # Rows run along the length, all parallel to the slanted tip. Every 8.5 cm there is a
    # snap line: three rows close together, the middle one sunk into the steel.
    rows = [(0.0, 0)] + [(v, 0) for v in np.linspace(.012, .988, 46)] + [(1.0, 0)]
    for k in range(1, 10):
        c = k * .0975; rows = [r for r in rows if abs(r[0] - c) > .004]; rows += [(c - .0011, 0), (c, 1), (c + .0011, 0)]
    rows.sort(); bm = bmesh.new(); G = []
    for t, cut in rows:
        w = W0 + (W1 - W0) * t; line = []
        for c, th in cols:
            fuller_end = np.clip((.90 - t) / .03, 0, 1) if .13 < c < .345 else 1        # the groove fades out before the tip
            h = HALF * (1 - (1 - th) * (fuller_end if .13 < c < .345 else 1)); h *= 1 - .16 * t
            if cut and c < .60: h *= .74
            y = Y0 - .006 + (LEN + .006) * t - TIP * c * min(1, t / .16)      # square at the clamp, slanted from there on
            x = w * c - CURVE * max(0, t) ** 2 * 1.0
            line.append((bm.verts.new((x, y, h)), bm.verts.new((x, y, -h))))
        G.append(line)
    n = len(cols)
    for a, b in zip(G, G[1:]):
        for c in range(n - 1):
            for s in (0, 1):
                f = bm.faces.new((a[c][s], a[c + 1][s], b[c + 1][s], b[c][s])); f.material_index = 1 if c == n - 2 else 0
        bm.faces.new((a[0][0], a[0][1], b[0][1], b[0][0])); f = bm.faces.new((a[-1][0], a[-1][1], b[-1][1], b[-1][0])); f.material_index = 1
    for r in (G[0], G[-1]):
        for c in range(n - 1): bm.faces.new((r[c][0], r[c + 1][0], r[c + 1][1], r[c][1]))
    return [add("blade", bm, [STEEL, EDGE], 14)]


# ------------------------------------------------------------------ 4. the handle
def handle():
    P = []; R = Matrix.Rotation(TILT, 4, "Z"); top = GRIP / 2
    # The grip: an oval core with a leather strap wound round it. Each turn overlaps the last,
    # which gives the stepped edge; a slow swell fills the palm.
    turns, n, rows, rings = 9.0, 72, 190, []
    for j in range(rows + 1):
        t = j / rows; y = -top + GRIP * t; swell = .0022 * math.sin(math.pi * t) + .0010 * math.sin(3 * math.pi * t) ** 2; ring = []
        for i in range(n):
            a = 2 * math.pi * i / n; ph = (t * turns + i / n) % 1.0
            step = .0011 * (ph ** .8) * min(1, (1 - ph) / .10); ends = min(1, t / .02, (1 - t) / .02)
            rx, rz = .0157 + swell + step * ends, .0119 + swell * .8 + step * ends
            q = 2 / 2.35; c, s = math.cos(a), math.sin(a)
            ring.append(R @ Vector((rx * math.copysign(abs(c) ** q, c), y, rz * math.copysign(abs(s) ** q, s))))
        rings.append(ring)
    P.append(loft("grip", rings, LEATHER, angle=50))
    # Turned metal collars top and bottom, pommel, brass swivel and the armoured gas hose.
    P.append(lathe("collar", [(top - .004, .0150), (top - .004, .0178), (top - .002, .0186), (top + .003, .0186), (top + .005, .0172), (top + .012, .0165)], DARK, R))
    P.append(lathe("pommel", [(-top + .004, .0140), (-top + .004, .0172), (-top + .001, .0182), (-top - .005, .0182), (-top - .0065, .0168), (-top - .009, .0168), (-top - .0105, .0184),
                              (-top - .016, .0184), (-top - .020, .0160), (-top - .021, .0110)], DARK, R))
    P.append(lathe("swivel", [(-top - .020, .0070), (-top - .020, .0096), (-top - .0215, .0102), (-top - .026, .0102), (-top - .0275, .0088), (-top - .031, .0088), (-top - .0325, .0098), (-top - .036, .0098), (-top - .037, .006)], BRASS, R))
    hose = []
    for j in range(61): hose.append((-top - .036 - j * .0007, .0056 + .0007 * (j % 4 in (1, 2))))
    P.append(lathe("hose", hose, DARK, R, 24))
    # The body that holds the steel: narrow at the grip, flaring to the blade mouth, waisted between.
    P.append(bevel(loft("body", [rounded(.006, 0, .0190, .0148, top + .006, 3), rounded(.010, 0, .0225, .0158, top + .013, 4), rounded(.017, 0, .0270, .0142, top + .022, 5),
                         rounded(.0235, 0, .0300, .0118, top + .034, 6), rounded(.0255, 0, .0310, .0102, top + .050, 7), rounded(.0258, 0, .0312, .0096, Y0 + .010, 7)], DARK, angle=24), .0009))
    # The clamp jaws round the blade mouth, each held by two brass hex bolts with washers.
    for s in (1, -1):
        jaw = [(-.0085, Y0 - .012), (-.0085, Y0 + .012), (-.004, Y0 + .018), (.020, Y0 + .018), (.028, Y0 + .012), (.054, Y0 + .012), (.0600, Y0 + .006), (.0600, Y0 - .012), (.054, Y0 - .017), (-.003, Y0 - .017)]
        P.append(plate("jaw", jaw, .0022, DARK, s * .0104, .0010))
        for bx in (.0045, .0465):
            F = Matrix.Translation((bx, Y0 - .003, s * .0124)) @ (Matrix.Rotation(math.pi / 2, 4, "X") if s > 0 else Matrix.Rotation(-math.pi / 2, 4, "X"))
            P.append(lathe("washer", [(-.0002, .0053), (.0009, .0053), (.0011, .0050), (.0011, .003)], DARK, F, 28))
            P.append(bevel(lathe("bolt", [(0, .0038), (.0034, .0038)], BRASS, F, 6), .0005, 2))
        # three cooling slots cut in the side plate, shown as sunk dark bars with a rim
        for k in range(3):
            y = top + .024 + k * .0066; o = [(.004, y), (.030, y + .006), (.030, y + .0092), (.004, y + .0032)]
            P.append(plate("rib", o, .0011, DARK, s * (.0139 - k * .0011), .0006))
    # Knuckle bow: one flat strap from the body, round the fingers, back to the pommel.
    path = smooth_path([(.040, top + .024, 0), (.0560, top + .008, 0), (.0640, .026, 0), (.0640, -.012, 0), (.0540, -.046, 0), (.0370, -.0640, 0), (.0225, -.0675, 0), (.0130, -.0675, 0)], 9); rings = []
    for i, p in enumerate(path):
        d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized(); out = Vector((d.y, -d.x, 0)); t = i / (len(path) - 1); hw = .0052 + .0026 * math.sin(math.pi * t); ht = .0017
        rings.append([p + out * (ht * a) + Vector((0, 0, hw * b)) for a, b in ((1, -.75), (1, .75), (.45, 1), (-.45, 1), (-1, .75), (-1, -.75), (-.45, -1), (.45, -1))])
    P.append(loft("bow", rings, DARK, angle=25))
    # Two finger triggers, curved for the fingertip, on a cross pin through the body.
    for k, (dy, mat) in enumerate(((0.0, BRASS), (-.0215, DARK))):
        o = [(.018, .052), (.030, .055), (.0375, .0525), (.0405, .0460), (.0395, .0385), (.0425, .0325), (.0395, .0315), (.0350, .0375), (.0335, .0440), (.0290, .0465), (.0150, .0440)]
        P.append(plate("trigger", [(x - k * .003, y + dy + .002) for x, y in o], .0036 - k * .0003, mat, 0, .0012))
    P.append(plate("trigger_rail", [(.008, .072), (.030, .070), (.0285, .060), (.0240, .022), (.0150, .020), (.0100, .040)], .0058, DARK, 0, .0014))
    for s in (1, -1): P.append(bevel(lathe("pin", [(0, .0024), (.0014, .0024)], BRASS, Matrix.Translation((.024, .052, s * .0052)) @ Matrix.Rotation(s * math.pi / 2, 4, "X"), 20), .0004, 2))
    return P


parts = blade() + handle(); bpy.ops.object.select_all(action="DESELECT")
for o in parts:
    o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); sword = bpy.context.active_object; sword.name = sword.data.name = "SM_ODMSword"
sword.data.calc_loop_triangles(); print("TRIANGLES", len(sword.data.loop_triangles))
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=.004); bpy.ops.uv.pack_islands(margin=.004); bpy.ops.object.mode_set(mode="OBJECT")

# ------------------------------------------------------------------ 5. bake the skin into pictures
def bake(size=2048):
    """Turn the materials above into picture files, so Unreal shows the same surface."""
    S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 12; S.render.bake.margin = 8
    mats = [m for m in sword.data.materials]; got = {}
    for what in ("colour", "rough", "metal", "normal"):
        img = bpy.data.images.new("b_" + what, size, size, alpha=False, float_buffer=False); img.colorspace_settings.name = "sRGB" if what == "colour" else "Non-Color"; undo = []
        for m in mats:
            n = m.node_tree; t = n.nodes.new("ShaderNodeTexImage"); t.image = img; n.nodes.active = t; p = n.nodes["Principled BSDF"]; o = n.nodes["Material Output"]; undo.append((n, t, p, o, None))
            if what != "normal":
                e = n.nodes.new("ShaderNodeEmission"); inp = p.inputs[{"colour": "Base Color", "rough": "Roughness", "metal": "Metallic"}[what]]
                if inp.is_linked: n.links.new(inp.links[0].from_socket, e.inputs[0])
                else: e.inputs[0].default_value = (inp.default_value,) * 3 + (1,)
                n.links.new(e.outputs[0], o.inputs[0]); undo[-1] = (n, t, p, o, e)
        bpy.ops.object.bake(type="NORMAL" if what == "normal" else "EMIT"); a = np.empty(size * size * 4, np.float32); img.pixels.foreach_get(a); got[what] = a.reshape(size, size, 4)
        for n, t, p, o, e in undo:
            n.links.new(p.outputs[0], o.inputs[0]); n.nodes.remove(t)
            if e: n.nodes.remove(e)
    def save(name, a):
        i = bpy.data.images.new(name, size, size, alpha=False); i.colorspace_settings.name = "Non-Color"; i.pixels.foreach_set(a.astype(np.float32).ravel()); i.filepath_raw = os.path.join(OUT, name + ".png"); i.file_format = "PNG"; i.save()
    save("T_ODMSword_Colour", got["colour"])
    orm = got["rough"].copy(); orm[..., 0] = 1; orm[..., 1] = got["rough"][..., 0]; orm[..., 2] = got["metal"][..., 0]; save("T_ODMSword_ORM", orm)   # Red: spare, Green: roughness, Blue: metal
    nrm = got["normal"].copy(); nrm[..., 1] = 1 - nrm[..., 1]; save("T_ODMSword_Normal", nrm)                                                      # Unreal wants green flipped

if not QUICK: bake()

# ------------------------------------------------------------------ 6. marker points and export
marks = []
for name, loc in (("SOCKET_Tip", (-CURVE, Y0 + LEN, 0)), ("SOCKET_Base", (0, Y0, 0)), ("SOCKET_Edge", ((W0 + W1) / 2, Y0 + LEN / 2, 0))):
    e = bpy.data.objects.new(name, None); S.collection.objects.link(e); e.location = loc; e.parent = sword; marks.append(e)
real = list(sword.data.materials); idx = [p.material_index for p in sword.data.polygons]
if not QUICK:                                                       # one single material slot in the game
    one = bpy.data.materials.new("M_GR_ODMSwordV3"); sword.data.materials.clear(); sword.data.materials.append(one)
bpy.ops.object.select_all(action="DESELECT")
for o in [sword] + marks: o.select_set(True)
bpy.context.view_layer.objects.active = sword
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, "SM_ODMSword.fbx"), use_selection=True, apply_scale_options="FBX_SCALE_ALL", mesh_smooth_type="FACE", add_leaf_bones=False, bake_space_transform=True, axis_forward="-Z", axis_up="Y")
sword.data.materials.clear()
for m in real: sword.data.materials.append(m)
sword.data.polygons.foreach_set("material_index", idx)
bpy.ops.wm.save_as_mainfile(filepath="/tmp/blade_v3.blend")

# ------------------------------------------------------------------ 7. previews
def aim(o, at): o.rotation_euler = (Vector(at) - o.location).to_track_quat("-Z", "Y").to_euler()
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.055, .065, .08, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .6
for loc, sx, sy, e, col in (((-.7, .1, .8), 1.4, .12, 26, (1, .93, .84)), ((.9, .4, .5), .9, .25, 11, (.75, .87, 1)), ((.1, -.9, .5), .7, .5, 7, (1, 1, 1)), ((.2, 1.5, .5), .5, .5, 14, (.8, .9, 1))):
    l = bpy.data.lights.new("a", "AREA"); l.shape = "RECTANGLE"; l.size = sx; l.size_y = sy; l.energy = e; l.color = col; o = bpy.data.objects.new("a", l); S.collection.objects.link(o); o.location = loc; aim(o, (0, .25, 0))
bpy.ops.mesh.primitive_plane_add(size=8, location=(0, 0, -.16)); f = bpy.context.active_object; fm = surface("floor", (.045, .047, .05), 0, .55, grain=20, bump=.0); f.data.materials.append(fm)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); S.collection.objects.link(cam); S.camera = cam
S.render.engine = "CYCLES"; S.cycles.device = "CPU"; S.cycles.samples = 48; S.cycles.use_denoising = True; S.view_settings.view_transform = "AgX"; S.view_settings.look = "AgX - Medium High Contrast"
def shoot(name, loc, at, lens, rx, ry, rot=(0, 0, 0)):
    sword.rotation_euler = rot; cam.location = loc; aim(cam, at); cam.data.lens = lens; S.render.resolution_x, S.render.resolution_y = rx, ry; S.render.filepath = os.path.join(OUT, name); bpy.ops.render.render(write_still=True)
shoot("blade_v3_handle.png", (.30, -.13, .20), (.018, .03, 0), 62, 1400, 1000, (0, math.radians(-12), 0))
shoot("blade_v3_side.png", (.45, 0, 1.25), (.45, 0, 0), 38, 1800, 700, (math.radians(10), 0, math.radians(-90)))
print("done")
