"""
halfsong.py  -  Halfsong, following Grey's brief exactly (26 Dec 2026)
================================================================================
Gorilla + Nile monitor lizard. A long slim body like a Chinese dragon's, with
normal dragon wings and gorilla arms. White gorilla fur all
over, lying flat. A long silky mane and a long curly beard made of locks, not loose stiff hairs. The bell is the end of
the tail. His spine bones stand up out of his back like the bars of a xylophone (see spine.py); when he flies in a ring, body following
his head, they knock together and play half a song, and the bell joins in. Calm, white and old gold. NO feathers, NO extra eyes, NO halo, NO second neck.
Run:  python3 halfsong.py build     then     python3 halfsong.py photo w1,h1,s1 .6 16
Metres. He faces +y, his left is -x, up is z.  Base mesh: see CREDITS in rigged.py (licence link still needed).
"""
import bpy, bmesh, sys, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from mathutils import Matrix, Vector as V; from scipy.spatial import cKDTree; from scipy.interpolate import CubicSpline
import rigged as R; import spine as SP; from rigged import material, mesh, join, A; rng = np.random.default_rng(12); OUT = "/mnt/user-data/outputs/Halfsong.blend"; WHITE, GOLD = A([.70, .67, .61]), A([.30, .165, .050]); unit = lambda q: q / (np.linalg.norm(q, axis=-1, keepdims=True) + 1e-9)

def attach_map(o):
    """A private address book: every face gets its own little square, so each hair knows exactly where it is rooted."""
    m = o.data
    if "Attach" not in m.uv_layers:
        uv = m.uv_layers.new(name="Attach", do_init=False); n = len(m.polygons); g = int(np.ceil(n ** .5)); st = np.empty(n, int); tt = np.empty(n, int); m.polygons.foreach_get("loop_start", st); m.polygons.foreach_get("loop_total", tt); U = np.zeros((len(m.loops), 2), np.float32); sq = A([[.1, .1], [.9, .1], [.9, .9], [.1, .9]])
        for k in range(4): ok = tt > k; q = np.flatnonzero(ok); U[st[q] + k] = (np.c_[q % g, q // g] + sq[k]) / g
        uv.data.foreach_set("uv", U.ravel())
    m.calc_loop_triangles(); nt = len(m.loop_triangles); a = np.empty(nt * 3, int); b = np.empty(nt * 3, int); m.loop_triangles.foreach_get("vertices", a); m.loop_triangles.foreach_get("loops", b); U = np.empty(len(m.loops) * 2, np.float32); m.uv_layers["Attach"].data.foreach_get("uv", U); co = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", co); no = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("normal", no); return a.reshape(-1, 3), b.reshape(-1, 3), U.reshape(-1, 2), co.reshape(-1, 3).astype(float), no.reshape(-1, 3).astype(float)
def glue(name, o, X, uv, rad, mat):
    """Turn a stack of hairs into a Blender hair object that follows the skin of o."""
    n, k = X.shape[:2]; hc = bpy.data.hair_curves.new(name); hc.add_curves([k] * n); hc.position_data.foreach_set("vector", X.astype(np.float32).ravel()); r = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT"); r.data.foreach_set("value", np.tile(rad * np.r_[np.ones(k - k // 3), np.linspace(1, .12, k // 3)], n).astype(np.float32)); s = hc.attributes.get("surface_uv_coordinate") or hc.attributes.new("surface_uv_coordinate", "FLOAT2", "CURVE"); s.data.foreach_set("vector", np.asarray(uv, np.float32).ravel()); hc.surface = o; hc.surface_uv_map = "Attach"; hc.materials.append(mat); o.add_rest_position_attribute = True; h = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(h); h.parent = o; h.modifiers.new("Follow the skin", "NODES").node_group = NG; return h
def hollow(o, co, no):
    """0 on top of a muscle, 1 in the valley between two."""
    s = cKDTree(co); out = np.zeros(len(co))
    for rad_, k_ in ((.10, .5), (.24, .9)): idx = s.query(co, 40, distance_upper_bound=9)[1] if rad_ < .15 else s.query_ball_point(co, rad_, workers=2); mean = co[idx].mean(1) if rad_ < .15 else A([co[q].mean(0) for q in idx]); out += k_ * ((mean - co) * no).sum(1) / rad_
    return np.clip(out * 6.5 + .10, 0, 1)
def coat(name, o, w, count, length, flow, mat):
    """Short gorilla fur: every hair lies back along the body, and neighbours lean together into soft tufts."""
    tv, tl, U, co, no = attach_map(o); a, b, c = (co[tv[:, q]] for q in range(3)); ar = np.linalg.norm(np.cross(b - a, c - a), axis=1) * w[tv].mean(1); i = rng.choice(len(tv), count, p=ar / ar.sum()); r1 = np.sqrt(rng.random((count, 1))); r2 = rng.random((count, 1)); bc = np.c_[1 - r1, r1 * (1 - r2), r1 * r2]; P = (co[tv[i]] * bc[:, :, None]).sum(1); N = unit((no[tv[i]] * bc[:, :, None]).sum(1)); uv = (U[tl[i]] * bc[:, :, None]).sum(1); f = flow(P); d = unit(f - (f * N).sum(1, keepdims=True) * N); wob = np.sin(P @ A([2.1, 1.3, 1.7]) * 1.6) * .22 + np.sin(P @ A([-3.3, 2.2, 4.1])) * .14; d = unit(d + np.cross(N, d) * wob[:, None] + rng.normal(0, .045, d.shape)); L = (length(P) * rng.uniform(.75, 1.12, count))[:, None, None]; s = np.linspace(0, 1, 6)[None, :, None]; c0 = P[rng.choice(count, count // 14, replace=False)]; j = cKDTree(c0).query(P)[1]; X = P[:, None] + N[:, None] * L * (.16 * s - .05 * s ** 2 + .012) + d[:, None] * L * s + A([0, 0, -.10]) * L * s ** 2 + (c0[j] - P)[:, None] * .55 * s ** 1.6; h_ = glue(name, o, X, uv, .0030, mat); sh = h_.data.attributes.new("Shade", "FLOAT", "CURVE"); sh.data.foreach_set("value", hollow(o, co, no)[tv[i, 0]].astype(np.float32))
def lock(guide, R0, n, twist=.5, k=30, flat=.42):
    """One silky lock: hundreds of hairs lying side by side in a broad flat ribbon that narrows to a curled point, the way a brush paints it."""
    t = np.linspace(0, 1, k); C = CubicSpline(np.linspace(0, 1, len(guide)), guide); r = np.sqrt(rng.random((n, 1))); a = rng.random((n, 1)) * 6.283; ln = np.where(rng.random((n, 1)) < .86, rng.uniform(.90, 1., (n, 1)), rng.uniform(.6, .9, (n, 1))); T = t[None] * ln; P = C(T); D = unit(C(T, 1)); s1 = unit(np.cross(D, A([.12, .20, 1.]))); s2 = np.cross(D, s1); w = np.interp(T, [0, .10, .35, .65, .88, 1], [.55, .95, 1., .66, .24, .02]); an = twist * np.sin(T * 3.); u, v = r * np.cos(a) * w * R0, r * np.sin(a) * w * R0 * flat; return P + s1 * (u * np.cos(an) - v * np.sin(an))[..., None] + s2 * (u * np.sin(an) + v * np.cos(an))[..., None]


TZ, NOSE = 3.5, 6.9                                           # height of the resting body line, and where the neck meets the skull
# How he stands, as one line through the middle of him: (side, forwards, up). First the neck, then everything behind the shoulders.
FRONT = A([(0, 0, 3.5), (0, 1.6, 3.6), (.45, 3.1, 4.6), (.85, 3.95, 6.3), (.7, 4.05, 8.1), (.25, 4.7, 9.6), (0, 6.0, 10.3), (0, 7.4, 9.95)]); BACK = A([(0, 0, 3.5), (-.4, -2, 3.9), (-2.2, -3.8, 5.4), (-3.6, -5.8, 6.6), (-3.2, -8.2, 6.2), (-1.2, -10., 4.5), (-.1, -11.6, 3.75), (0, -13.2, 3.50), (.5, -15.2, 2.6), (2.6, -16.8, 1.5), (5.0, -16.0, 2.2), (6.0, -13.9, 4.2), (5.3, -12.6, 6.6), (5.2, -13.4, 8.6), (5.6, -15.0, 9.2), (5.9, -16.1, 8.3)]); HIP = 7
class Line:
    """The two halves joined into one curve measured in metres from the shoulders (+ towards the head, - towards the bell)."""
    def __init__(o):
        p = np.r_[BACK[::-1], FRONT[1:]]; t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]; c = CubicSpline(t, p); u = np.linspace(0, t[-1], 6000); x = c(u); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(x, axis=0), axis=1))]; o.x, o.s = x, s - np.interp(t[len(BACK) - 1], u, s); o.hip = np.interp(t[len(BACK) - 1 - HIP], u, o.s); o.lo, o.hi = o.s[0], o.s[-1]
    def __call__(o, s): return np.stack([np.interp(s, o.s, o.x[:, k]) for k in range(3)], -1)
LINE = Line(); CY = NOSE - LINE.hi; HY = CY + LINE.hip; TY = CY + LINE.lo                # shoulders, hips and tail tip on the resting (straight) body
def thick(y):
    """Half the width of him, all the way down."""
    return np.interp(y, [TY - .1, TY + 2, HY - 6, HY - 2, HY, HY + 2.2, CY - 4, CY - 1.2, CY + .3, CY + 1.8, CY + 4, NOSE - .5, NOSE + .1], [.17, .27, .46, .68, .84, .66, .68, .90, 1.02, .90, .70, .53, .47])
# The moustache: each whisker starts thick beside a nostril, arches up and out, then hangs in long loose S-curves.
NW = 7; WHISK = A([(.27, 8.62, 3.62), (.46, 9.00, 4.02), (.86, 9.42, 4.16), (1.30, 9.50, 3.55), (1.36, 9.22, 2.65), (1.04, 8.92, 1.75), (.98, 8.95, .80), (1.38, 9.10, -.15), (1.72, 8.88, -1.15), (1.50, 8.45, -2.10), (1.28, 8.30, -2.90)])
LEG = 1.19                                                    # the back legs are this much bigger than the ones I started from
def build():
    global NG
    bpy.ops.wm.open_mainfile(filepath="/tmp/red/red.blend"); RIG = R.RIG = next(o for o in bpy.data.objects if o.type == "ARMATURE"); RIG.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; body = bpy.data.objects["redDragon_mesh"]; body.name = "Body"; RIG.name = "Halfsong_skeleton"; [bpy.data.objects.remove(bpy.data.objects[n]) for n in ("redDragon_eyes", "redDragon_teeth")]
    for pb in RIG.pose.bones: pb.matrix_basis = Matrix()
    import sculpt as S, head4 as F; from sculpt_shared import march, melt, lump, Loft
    G = 5.7; ARM = dict(S=(-1.12, 2.45, 3.80), E=(-1.86, 1.95, 2.25), W=(-1.70, 2.75, .95), K=(-1.66, 3.02, 0)); BY, BZ = TY, TZ; SA, SH, SX, SZ = CY - 2.40, HY + 3.35, .26, TZ - 2.95
    bpy.context.view_layer.objects.active = RIG; bpy.ops.object.mode_set(mode="EDIT"); B = RIG.data.edit_bones
    for s, x in ((".L", 1), (".R", -1)):
        f = lambda p: V((p[0] * x, p[1], p[2]))
        for b in [b for b in B if s in b.name and b.name.startswith(("pointer1", "pointer2", "thumb1", "thumb2", "middle1", "middle2", "ring1", "ring2", "pinky1", "pinky2", "elbow", "kneePoll", "wingPoll", "forearm" + s + "_end", "eyeTar", "horn", "Eye", "eyelid", "lip", "jowl"))]: B.remove(b)
        B["foot" + s].parent = B["ankle" + s]; B["wingHand" + s].parent = B["lowerWing" + s]
    [B.remove(b) for b in [b for b in B if b.name.startswith("tongue")]]
    wl = CubicSpline(np.linspace(0, 1, len(WHISK)), WHISK)(np.linspace(0, 1, NW + 1))
    for s, tag in ((-1, ".L"), (1, ".R")):
        for k in range(NW): e = B.new("whisker%d%s" % (k + 1, tag)); e.head, e.tail = V(wl[k] * (s, 1, 1)), V(wl[k + 1] * (s, 1, 1)); e.parent = B["whisker%d%s" % (k, tag)] if k else B["head"]
    # throw away the red dragon's short back and give him a long one, made of links about 1.2 m long
    side = lambda b_: next((k for k, w_ in (("W", "ing"), ("L", "thigh"), ("L", "lowerLeg"), ("L", "ankle"), ("L", "foot"), ("L", "Toe"), ("L", "Hip")) if w_ in b_.name and "." in b_.name), None); keep = {b_.name: side(b_) for b_ in B}
    for b_ in B:                                                                       # children of a wing or a leg travel with it
        q3 = b_
        while q3 and not keep[q3.name]: q3 = q3.parent
        keep[b_.name] = keep[q3.name] if q3 else None
    moved = {b_.name: (b_.head.copy(), b_.tail.copy()) for b_ in B}
    for b_ in B: b_.use_connect = False
    for b_ in [b_ for b_ in B if not keep[b_.name] and b_.name not in ("Origin", "head", "jaw") and "whisker" not in b_.name]: B.remove(b_)
    for b_ in B:
        k = keep.get(b_.name)
        if k: a_, c_ = moved[b_.name]; sx = -1 if b_.name.count(".L") else 1; d_ = V((0, SA, 0)) if k == "W" else V((-SX * sx, SH, SZ)); big = (lambda q_: q_ + d_) if k == "W" else (lambda q_: V((0, HY, TZ)) + (q_ + d_ - V((0, HY, TZ))) * LEG); b_.head, b_.tail = big(a_), big(c_)
    FN = int(round(LINE.hi / .55)); TN = int(round(-LINE.lo / .70)); fy = np.linspace(CY, NOSE, FN + 1); ty = np.linspace(CY, TY, TN + 1); seg_y = {}
    e = B.new("root"); e.head, e.tail = V((0, CY, TZ)), V((0, CY, TZ + 1)); e.parent = B["Origin"]
    for nm, ys_ in (("neck", fy), ("back", ty)):
        for i in range(len(ys_) - 1): e = B.new("%s%02d" % (nm, i + 1)); e.head, e.tail = V((0, ys_[i], TZ)), V((0, ys_[i + 1], TZ)); e.parent = B["%s%02d" % (nm, i)] if i else B["root"]; seg_y[e.name] = (ys_[i] + ys_[i + 1]) / 2
    LAST, NECK = "back%02d" % TN, "neck%02d" % FN; B["head"].parent = B[NECK]; at_y = lambda y: min(seg_y, key=lambda k: abs(seg_y[k] - y)); HIPB = at_y(HY)
    for b_ in B:
        if keep.get(b_.name) and (not b_.parent or b_.parent.name == 'Origin'): b_.parent = B["root" if keep[b_.name] == "W" else HIPB]
    for s, x in ((".L", 1), (".R", -1)):
        f = lambda p: V(((p[0] + .02) * x, p[1] + SA, p[2]))
        for n, a, b, p in (("shoulder", (-.35, 2.3, 4.1), ARM["S"], "root"), ("upperArm", ARM["S"], ARM["E"], "shoulder" + s), ("forearm", ARM["E"], ARM["W"], "upperArm" + s), ("hand", ARM["W"], ARM["K"], "forearm" + s)): e = B.get(n + s) or B.new(n + s); e.use_connect = False; e.head, e.tail = f(a), f(b); e.parent = B[p]
    for n, a, b, p in (("bell", (0, BY, BZ), (0, BY - 1.9, BZ), LAST), ("clapper", (0, BY - .35, BZ), (0, BY - 1.9, BZ), "bell")): e = B.new(n); e.head, e.tail = V(a), V(b); e.parent = B[p]
    ky, kh = SP.rows(CY - .55, TY + 1.1); kz = TZ + thick(ky) * 1.00 - .16
    for i, (y, h_, z) in enumerate(zip(ky, kh, kz)): e = B.new("song%02d" % i); e.head, e.tail = V((0, y, z)), V((0, y, z + h_)); e.parent = B[at_y(y)]
    bpy.ops.object.mode_set(mode="OBJECT"); me = body.data; n = len(me.vertices); P = np.empty(n * 3); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); N = np.empty(n * 3); me.vertices.foreach_get("normal", N); N = N.reshape(-1, 3); gi = {g.index: g.name for g in body.vertex_groups}; W = {g: np.zeros(n) for g in gi.values()}
    for v in me.vertices:
        for g in v.groups: W[gi[g.group]][v.index] = g.weight
    pick = lambda *q: sum([w for g, w in W.items() if g.startswith(q)] or [np.zeros(n)]); oldarm = pick("upperArm", "elbow", "forearm", "hand", "pointer1", "pointer2", "thumb1", "thumb2", "middle1", "middle2", "ring1", "ring2", "pinky1", "pinky2"); wing = pick("upperWing", "lowerWing", "wing"); headw = pick("head", "jaw", "lip", "jowl", "Eye", "eyelid", "horn", "tongue"); legw = pick("thigh", "lowerLeg", "Hip", "ankle", "foot", "thumbToe", "pointerToe", "middleToe", "ringToe", "pinkyToe"); trunk = pick("chest", "spine", "pelvis", "sternum", "shoulder", "neck")
    a = me.attributes.new("Fur", "FLOAT", "POINT"); a.data.foreach_set("value", (np.clip(1 - wing * 1.6, 0, 1) * np.clip((P[:, 2] - .55) / .4, 0, 1)).astype(np.float32)); feet = body.copy(); feet.data = me.copy(); feet.name = "Back legs"; bpy.context.scene.collection.objects.link(feet)
    def keep_only(o, ok, shift, rest_bone):
        """Cut a part out of the red dragon, move it to its new place and hang whatever weight is left on one joint."""
        X = P + shift; X = X if rest_bone == "root" else A([0, HY, TZ]) + (X - A([0, HY, TZ])) * LEG; o.data.vertices.foreach_set("co", X.ravel()); live = {g.index for g in o.vertex_groups if g.name in RIG.data.bones}; g0 = o.vertex_groups.get(rest_bone) or o.vertex_groups.new(name=rest_bone)
        for v in o.data.vertices: w_ = sum(g.weight for g in v.groups if g.group in live); g0.add([v.index], max(0., 1 - w_), "ADD")
        b = bmesh.new(); b.from_mesh(o.data); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[v for v in b.verts if not ok[v.index]], context="VERTS"); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); b.to_mesh(o.data); b.free()
    me = body.data; body.name = "Wings"
    skin = material("Hide and wings", rough=.45); T = skin.node_tree; p = T.nodes["Principled BSDF"]
    for f_, c_, k in (("ivory.jpg", "sRGB", 0), ("normal.png", "Non-Color", 1)):
        t = T.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load("/tmp/hr/" + f_); t.image.colorspace_settings.name = c_
        if k: q = T.nodes.new("ShaderNodeNormalMap"); q.uv_map = "UVMap"; T.links.new(t.outputs[0], q.inputs[1]); T.links.new(q.outputs[0], p.inputs["Normal"])
        else: mx = T.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (.66, .57, .46, 1); at = T.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Fur"; T.links.new(at.outputs["Fac"], mx.inputs[0]); wh = T.nodes.new("ShaderNodeMix"); wh.data_type = "RGBA"; wh.inputs[0].default_value = .8; wh.inputs[7].default_value = (.80, .80, .79, 1); T.links.new(t.outputs[0], wh.inputs[6]); T.links.new(wh.outputs[2], mx.inputs[7]); T.links.new(mx.outputs[2], p.inputs["Base Color"])
        u = T.nodes.new("ShaderNodeUVMap"); u.uv_map = "UVMap"; T.links.new(u.outputs[0], t.inputs[0])
    p.inputs["Subsurface Weight"].default_value = .15; p.inputs["Subsurface Radius"].default_value = (.12, .07, .04); me.materials.clear(); me.materials.append(skin); me.polygons.foreach_set("use_smooth", np.ones(len(me.polygons), bool))
    fm_ = feet.data; fm_.materials.clear(); fm_.materials.append(skin); fm_.polygons.foreach_set("use_smooth", np.ones(len(fm_.polygons), bool)); keep_only(feet, (legw > .30) & (wing < .15), np.c_[-SX * np.sign(P[:, 0]) * np.clip(np.abs(P[:, 0]) / SX, 0, 1), np.full(n, SH), np.full(n, SZ)], HIPB); keep_only(body, wing > .22, np.tile([0, SA, 0], (n, 1)), "root"); wings = body
    # the long body: a smooth tube with a deep chest, shoulder and hip muscle, a groove along the spine and a soft belly
    R_, C_ = 1500, 88; yy = np.linspace(TY - .05, NOSE - .15, R_); an_ = np.linspace(0, 2 * np.pi, C_, endpoint=False); r_ = thick(yy)[:, None]; up_ = np.sin(an_)[None]; sd_ = np.cos(an_)[None]; bulge = lambda c, w_, a0, wa: np.exp(-((yy - c) / w_) ** 2)[:, None] * np.exp(-((np.abs(np.arctan2(up_, np.abs(sd_))) - a0) / wa) ** 2)
    # Muscle map. 'a' runs from the belly (-1.57) up to the spine (+1.57); 'Y' runs along him. Each band is a real muscle: a rounded top with a sharp valley beside it.
    a = np.arctan2(np.repeat(up_, R_, 0), np.abs(np.repeat(sd_, R_, 0))); Y = np.repeat(yy[:, None], C_, 1); G_ = lambda x, c, w_: np.exp(-((x - c) / w_) ** 2); on_ = lambda lo_, hi_, f_=.6: 1 / (1 + np.exp(-(Y - lo_) / f_ * 3)) / (1 + np.exp((Y - hi_) / f_ * 3)); vee = lambda x: 1 - np.abs(np.sin(x)) ** .55          # vee = thin sharp grooves
    neckz, ribz, tailz = on_(CY + 1.4, NOSE), on_(HY + 3.2, CY - 1.2), on_(TY, HY - 1.0); u = (Y - CY) / (NOSE - CY)
    M = .13 * G_(a, 1.05, .30) - .17 * G_(a, 1.57, .13) - .10 * G_(a, .42 + .10 * np.sin(Y * .7), .10)                    # two cords either side of the spine, and the long groove down his flank
    strap = lambda c, w_, k_: k_ * (G_(a, c, w_) - .55 * G_(a, c - 1.35 * w_, .35 * w_) - .55 * G_(a, c + 1.35 * w_, .35 * w_))
    M += neckz * (strap(1.05 - 1.75 * (1 - u), .30, .17) + strap(.30 - 1.60 * (1 - u) + .9, .24, .12) + strap(-1.25, .24, .13) - .035 * vee(Y * 5.5 + 1.2 * a) * np.clip(-a - .55, 0, 1))      # neck: two straps winding from jaw to shoulder, the windpipe with its rings
    M += .30 * G_(Y, CY + .9, 1.3) * G_(a, -1.30, .55) + .22 * G_(Y, CY + .1, 1.0) * G_(a, .15, .60) - .13 * G_(Y, CY - 1.05 - .45 * a, .22) * G_(a, .1, .9)                                   # breastbone, shoulder, and the crease behind it
    lat = (Y - (CY - 1.2)) * .42 + 1.15; M += .15 * on_(CY - 4.2, CY - .9) * G_(a, lat + .10, .34) - .09 * on_(CY - 4.2, CY - .9) * G_(a, lat - .42, .10)                                       # the fan of muscle from the arm up to the back
    M += ribz * (-.085 * vee((Y * 3.3 + 1.5 * a)) * G_(a, -.25, .62)) - .20 * G_(Y, HY + 3.0, 1.8) * G_(a, -1.35, .75) - .06 * G_(Y, HY + 2.6, 1.5) * G_(a, .0, .7)                            # ribs, then the waist tucks up
    M += .24 * G_(Y, HY + .15, .95) * G_(a, .25, .55) - .12 * G_(Y, HY + 1.25 + .4 * a, .18) * G_(a, .1, .8) + .16 * G_(Y, HY - 1.3, 1.0) * G_(a, -.15, .40)                                     # hip and rump
    M += tailz * (.12 * G_(a, -.15, .34) * np.clip((Y - (HY - 9)) / 8, 0, 1) - .055 * vee(Y * 2.9 + 2.6 * np.abs(a - .35)) * G_(a, .1, 1.0) + .06 * G_(a, -1.45, .35))                           # tail: one long pulling muscle and arrow-shaped bands
    shape = 1 + M
    bv = np.stack([r_ * shape * sd_ * .90, np.repeat(yy[:, None], C_, 1), TZ + r_ * shape * up_ * 1.10], -1).reshape(-1, 3); i_ = np.arange(R_ * C_).reshape(R_, C_); bf = np.stack([i_[:-1], np.roll(i_, -1, 1)[:-1], np.roll(i_, -1, 1)[1:], i_[1:]], -1).reshape(-1, 4); nm_ = sorted(seg_y, key=seg_y.get); mid = A([seg_y[k] for k in nm_]); g_ = np.clip(np.searchsorted(mid, bv[:, 1]) - 1, 0, len(mid) - 2); f_ = np.clip((bv[:, 1] - mid[g_]) / (mid[g_ + 1] - mid[g_]), 0, 1); f_ = f_ * f_ * (3 - 2 * f_); bw = {k: np.where(g_ == i, 1 - f_, 0) + np.where(g_ + 1 == i, f_, 0) for i, k in enumerate(nm_)}
    body = mesh("Body", bv, bf, material("Body skin", (.74, .73, .71), .5), bw); me = body.data
    # ---- gorilla arms
    mine = lambda p: A([-p[1], -p[0], p[2]]) / G; S.ARMS = {q: [mine(ARM[k]) for k in "SEWK"] for q in (1, -1)}; q = lambda x, y, z: mine((x, y, z))
    def armshape(X):
        d = S.arm(X, 1); d = melt(d, lump(X, q(-.80, 2.15, 4.15), (.9, .3, -.25), A([1.15, .62, .52]) / G), .05); d = melt(d, lump(X, q(-.66, 2.75, 3.25), (.25, .75, .35), A([.85, .42, .62]) / G), .03); return melt(d, lump(X, q(-1.15, 1.55, 3.35), (1, -.1, -.35), A([1.05, .36, .66]) / G), .04)
    lo, hi = q(-.10, 4.1, 0) - (0, 0, .02), q(-3.0, .1, 5.1); v, f = march(lambda X: np.maximum(armshape(X) + .5 * S.folds(X), .001 - X[:, 2]), np.minimum(lo, hi), np.maximum(lo, hi), .0080); v = np.c_[-v[:, 1], -v[:, 0], v[:, 2]] * G; AX = A([.02, SA, 0.]); fn_ = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); vn_ = np.zeros_like(v); [np.add.at(vn_, f[:, q9], fn_) for q9 in range(3)]; vn_ = unit(vn_); vn_ *= np.sign((vn_ * (v - v.mean(0))).sum()); heavy = v + vn_ * (.075 * np.clip((v[:, 2] - .9) / .8, 0, 1))[:, None]
    def seg(p, a, b): t = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(p - a - t[:, None] * (b - a), axis=1)
    D = {k: np.exp(-(seg(v, A(a, float), A(b_, float)) / .42) ** 2) + 1e-6 for k, (a, b_) in {"upperArm": (ARM["S"], ARM["E"]), "forearm": (ARM["E"], ARM["W"]), "hand": (ARM["W"], ARM["K"]), "chest": ((-.3, 2.6, 3.9), (-.6, 1.2, 3.9))}.items()}; D["upperArm"] *= 1.6; D["chest"] *= np.clip((v[:, 2] - 2.9) / .6, 0, 1); tot = sum(D.values()); hd = np.clip((.95 - v[:, 2]) / .4, 0, 1)[:, None]; col = A([.115, .098, .092]) * hd + WHITE * .7 * (1 - hd); am = material("Gorilla skin", rough=.5, attr="Col"); shine = material("Porcelain", rough=.28, attr="Col"); claws = [(np.c_[-c[:, 1], -c[:, 0], c[:, 2]] * G, ff) for c, ff in S.hard_parts()["Horn"][2:6]]; arms = []
    for s, x in ((".L", 1), (".R", -1)):
        o = mesh("Arm" + s, (heavy + AX) * (x, 1, 1), f, am, {"root" if k == "chest" else k + s: w / tot for k, w in D.items()}, col); dm = o.modifiers.new("Lighter", "DECIMATE"); dm.ratio = .35; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_move_to_index(modifier="Lighter", index=0); bpy.ops.object.modifier_apply(modifier="Lighter"); arms.append(o); c = join([((c + AX) * (x, 1, 1), ff, np.tile(GOLD * .8, (len(c), 1))) for c, ff in claws]); mesh("Claws" + s, c[0], c[1], shine, {"hand" + s: 1.}, c[2])
    # ---- the head
    K = 7.7; put = lambda p: np.c_[A(p)[:, 1] * K, 6.72 + A(p)[:, 0] * K, 3.50 + A(p)[:, 2] * K]; nk = Loft([(.02, 0, .0), (-.06, 0, -.004), (-.12, 0, -.006), (-.19, 0, -.008)], [(.062, .070, .062, 2), (.066, .076, .066, 2), (.066, .078, .066, 2), (.050, .060, .050, 2)], (0, 0, 1), 400); fv, ff, fc, fl, ns = F.build(lambda p: nk.dist(p), .0019); raw = F.WI(fv) * (1, 0, 1) + np.abs(F.WI(fv)) * (0, 1, 0); low = np.clip((F.UP.dist(raw) - F.LO.dist(F.toj(raw))) / .010 + .5, 0, 1) * np.clip((raw[:, 0] - .0) / .05, 0, 1); near = cKDTree(fv); jw = lambda p: low[near.query(p)[1]]
    nb = np.clip((-.045 - raw[:, 0]) / .07, 0, 1)
    fm = material("Face", rough=.30, attr="Col"); fm.node_tree.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = .08; face = mesh("Face", put(fv), ff, fm, {"head": (1 - low) * (1 - nb), "jaw": low * (1 - nb), NECK: nb}, fc); pl = F.plates(); J = join([(a_, b_, WHITE * (1 - np.exp(-(q_ / .22) ** 2))[:, None] + GOLD * np.exp(-(q_ / .22) ** 2)[:, None]) for a_, b_, q_ in pl]); wj = np.concatenate([np.full(len(a_), jw(a_[:1])[0]) for a_, *_ in pl]); mesh("Plates", put(J[0]), J[1], shine, {"head": 1 - wj, "jaw": wj}, J[2]); J = join([(a_, b_, (lambda t_: A([.055, .036, .024]) * (1 - t_) + A([.42, .30, .15]) * t_)(np.clip((np.linalg.norm(a_ - A([-.02, 0, .08]) * 1., axis=1) - .10) / .42, 0, 1)[:, None] ** 1.3)) for (a_, b_), n_ in zip(F.horns(), F.RINGS)]); mesh("Horns", put(J[0]), J[1], shine, {"head": 1.}, J[2]); te = F.teeth(); J = join([(a_, b_) for a_, b_ in te]); wj = np.concatenate([np.full(len(a_), jw(a_[:16].mean(0)[None])[0] > .5, float) for a_, _ in te]); mesh("Fangs", put(J[0]), J[1], material("Fang", (.66, .58, .42), .2), {"head": 1 - wj, "jaw": wj})
    def ball(c, r, k=18): a_, b_ = np.meshgrid(np.linspace(0, np.pi, k), np.linspace(0, 2 * np.pi, 2 * k, endpoint=False), indexing="ij"); i = np.arange(2 * k * k).reshape(k, 2 * k); return np.stack([np.sin(a_) * np.cos(b_), np.cos(a_), np.sin(a_) * np.sin(b_)], -1).reshape(-1, 3) * r + c, np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4)
    E = [[], [], []]
    for s in (1, -1): c = F.WF((.108, s * .0452, .0350)); d = unit(A([.25, s * 1., .16])); r = .0170; E[0].append(ball(c, r)); E[1].append(ball(c + d * r * .50, r * .62)); z = ball((0, 0, 0), 1.); E[2].append((z[0] * (r * .13, r * .13, r * .42) + c + d * r * 1.04, z[1]))
    for nme, L, m in (("Eyes", E[0], material("Pearl", (.62, .66, .66), .07)), ("Irises", E[1], material("Pale gold iris", (.42, .27, .09), .06)), ("Pupils", E[2], material("Pupil", (.006, .005, .004), .04))): J = join(L); mesh(nme, put(J[0]), J[1], m, {"head": 1.})
    for s, tag in ((-1, ".L"), (1, ".R")):
        g_ = CubicSpline(np.linspace(0, 1, len(WHISK)), WHISK * (s, 1, 1))(np.linspace(0, 1, 90)); v_, f_ = F.hornlet([tuple(p_) for p_ in g_[::3]] + [tuple(g_[-1])], .034, 1, .003, 12, 170); u_ = cKDTree(g_).query(v_)[1] / 89 * NW; w_ = {}
        for k in range(NW): w_["whisker%d%s" % (k + 1, tag)] = np.clip(1 - np.abs(u_ - k - .5), 0, 1) + (k == 0) * np.clip(.5 - u_, 0, .5) + (k == NW - 1) * np.clip(u_ - NW + .5, 0, .5)
        gd = np.clip(u_ / NW, 0, 1)[:, None] ** .8; mesh("Whisker" + tag, v_, f_, shine, w_, WHITE * (1 - gd) + (WHITE * .35 + GOLD * .9) * gd)
    # ---- the bell on the tail
    pr = A([(-.25, .10), (0, .16), (.10, .36), (.26, .50), (.55, .585), (1.0, .64), (1.45, .73), (1.85, .88), (2.12, 1.06), (2.24, 1.13), (2.30, 1.12), (2.27, 1.05), (2.10, .97), (1.85, .80), (1.45, .655), (1.0, .565), (.55, .505), (.30, .40), (.20, .10), (.19, .01)]); u = np.linspace(0, 1, 260); cs = CubicSpline(np.r_[0, np.cumsum(np.linalg.norm(np.diff(pr, axis=0), axis=1))] / np.linalg.norm(np.diff(pr, axis=0), axis=1).sum(), pr); q_ = cs(u); an = np.linspace(0, 2 * np.pi, 144, endpoint=False); outer = np.clip((.50 - u) / .05, 0, 1); ring = outer * (.016 * np.abs(np.sin(q_[:, 0] * 26)) ** 3 * (q_[:, 0] > .25) + .030 * sum(np.exp(-((q_[:, 0] - c) / .035) ** 2) for c in (.42, 1.22, 1.98))); rad = (np.maximum(q_[:, 1], .005) + ring)[:, None] * (1 + .018 * np.cos(12 * an)[None] * np.clip(q_[:, :1] / 2.3, 0, 1) ** 2); ax = q_[:, :1] + .05 * np.cos(12 * an)[None] * np.clip((q_[:, :1] - 1.9) / .4, 0, 1); v = np.stack([rad * np.cos(an), BY - ax, BZ + rad * np.sin(an)], -1).reshape(-1, 3); i = np.arange(260 * 144).reshape(260, 144); f = np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4); g = np.clip(sum(np.exp(-((q_[:, 0] - c) / .06) ** 2) for c in (.42, 1.22, 1.98, 2.27)) + .75 * (1 - outer), 0, 1); vein = np.clip(1 - np.abs(np.sin(an * 6 + .35 * np.sin(q_[:, :1] * 5))) * 16, 0, 1) * outer[:, None]; g = np.clip(g[:, None] + vein, 0, 1).reshape(-1, 1); mesh("Bell", v, f, shine, {"bell": 1.}, WHITE * (1 - g) + GOLD * g)
    L = [(lambda v_, f_, q2: (v_, f_, WHITE * (1 - np.exp(-(q2 / .22) ** 2))[:, None] + GOLD * np.exp(-(q2 / .22) ** 2)[:, None]))(*F.leaf((r0 * np.cos(a_), y0, BZ + r0 * np.sin(a_)), (np.cos(a_) * sp, -1, np.sin(a_) * sp), (np.cos(a_), .5, np.sin(a_)), ln, wd, .10)) for y0, r0, sp, ln, wd, c in ((BY + .55, .16, .32, 1.05, .17, 9), (BY + 1.05, .19, .16, .95, .16, 8), (BY + 1.6, .22, .10, .9, .16, 8)) for a_ in np.linspace(0, 2 * np.pi, c, endpoint=False) + y0]; J = join(L); mesh("Bell collar", J[0], J[1], shine, {LAST: 1.}, J[2])
    c = [F.hornlet([(0, BY - .15, BZ), (0, BY - .9, BZ), (0, BY - 1.75, BZ)], .05, 12, .04, 12, 40), ball(A([0, BY - 1.95, BZ]), .27), ball(A([0, BY - 2.25, BZ]), .17)]; J = join(c); mesh("Clapper", J[0], J[1], material("Old gold", GOLD.tolist(), .3, Metallic=.6), {"clapper": 1.})
    # ---- the song bones: three hand-shaped vertebrae, each one sized, leaned and mirrored a little differently
    bm = material("Song bone", rough=.42, attr="Col"); T = bm.node_tree; nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 26; nz.inputs["Detail"].default_value = 6; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .28; bp.inputs["Distance"].default_value = .02; T.links.new(nz.outputs[0], bp.inputs["Height"]); T.links.new(bp.outputs[0], T.nodes["Principled BSDF"].inputs["Normal"]); T.nodes["Principled BSDF"].inputs["Subsurface Weight"].default_value = .10; shapes = []
    for sd_ in (1, 2, 5): o = mesh("tmp", *SP.bone(sd_)[:2], bm, {}, SP.bone(sd_)[2]); dm = o.modifiers.new("Lighter", "DECIMATE"); dm.ratio = .16; o.modifiers.remove(o.modifiers["Skeleton"]); bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_apply(modifier="Lighter"); m_ = o.data; shapes.append((A([v.co for v in m_.vertices]), [list(p_.vertices) for p_ in m_.polygons], A([c_.color[:3] for c_ in m_.color_attributes["Col"].data]))); bpy.data.objects.remove(o)
    slope = np.gradient(kz, ky) * .8
    for i, (y, h_, z) in enumerate(zip(ky, kh, kz)):
        v, f, c = shapes[i % 3]; w = .50 + .32 * h_; a_ = np.arctan(slope[i]) * .8 + rng.normal(0, .02); g = np.clip((v[:, 2] - .15) / 1.45, 0, 1); q2 = np.c_[v[:, 0] * w * np.interp(np.abs(v[:, 0]), [.2, .6], [1, .55]) * (1 if i % 2 else -1), v[:, 1] * w * (1.10 + .34 * np.clip(v[:, 2] * 2.2, 0, 1)), np.minimum(v[:, 2], .15) * w + g * h_]; q2 = np.c_[q2[:, 0] + rng.normal(0, .03) * g, q2[:, 1] * np.cos(a_) - q2[:, 2] * np.sin(a_) * .5, q2[:, 1] * np.sin(a_) + q2[:, 2]]; mesh("Song bone %02d" % (i + 1), q2 + (0, y, z), f, bm, {"song%02d" % i: 1.}, c)
    # ---- hair
    NG = bpy.data.node_groups.new("Hair follows skin", "GeometryNodeTree"); NG.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); NG.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry"); a_, b_, c_ = NG.nodes.new("NodeGroupInput"), NG.nodes.new("NodeGroupOutput"), NG.nodes.new("GeometryNodeDeformCurvesOnSurface"); NG.links.new(a_.outputs[0], c_.inputs[0]); NG.links.new(c_.outputs[0], b_.inputs[0])
    def hairmat(name, lo_, hi_, rough):
        m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; h = T.nodes.new("ShaderNodeBsdfHairPrincipled"); h.model = "CHIANG"; h.parametrization = "COLOR"; h.inputs["Roughness"].default_value = rough; h.inputs["Radial Roughness"].default_value = .35; i_ = T.nodes.new("ShaderNodeHairInfo"); r_ = T.nodes.new("ShaderNodeValToRGB"); r_.color_ramp.elements[0].color = (*lo_, 1); r_.color_ramp.elements[1].color = (*hi_, 1); r_.color_ramp.elements[1].position = .6; T.links.new(i_.outputs["Random"], r_.inputs[0]); at = T.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Shade"; mx = T.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[7].default_value = (.20, .165, .13, 1); T.links.new(at.outputs["Fac"], mx.inputs[0]); T.links.new(r_.outputs[0], mx.inputs[6]); T.links.new(mx.outputs[2], h.inputs["Color"]); T.links.new(h.outputs[0], T.nodes["Material Output"].inputs[0]); return m
    fur, silk = hairmat("White gorilla fur", (.66, .65, .64), (.92, .92, .91), .34), hairmat("Silk", (.66, .62, .55), (.93, .92, .89), .20)
    bco = A([v.co for v in me.vertices]); coat("Fur body", body, np.ones(len(bco)), 300000, lambda p: np.interp(p[:, 1], [TY, TY + 3, HY - 3, HY, CY - 3, CY, NOSE], [.10, .13, .16, .18, .16, .19, .14]), lambda p: np.tile(A([0, -1., -.32]), (len(p), 1)), fur)
    z = A([v.co for v in feet.data.vertices]); coat("Fur back legs", feet, np.clip((z[:, 2] - SZ - .55) / .4, 0, 1), 70000, lambda p: np.interp(p[:, 2] - SZ, [.5, 1.2, 2.6], [.09, .17, .19]), lambda p: np.tile(A([0, -.40, -1.]), (len(p), 1)), fur)
    for o, nme in zip(arms, ("left arm", "right arm")): z = A([w.co for w in o.data.vertices]); coat("Fur " + nme, o, np.clip((z[:, 2] - .70) / .35, 0, 1), 95000, lambda p: np.interp(p[:, 2], [.7, 1.3, 2.2, 3.8], [.13, .24, .20, .19]), lambda p: np.tile(A([0, -.42, -1.]), (len(p), 1)), fur)
    def locks(name, o, roots, guides, R0, n_, mat, twist=.5, k=30, soft=0):
        tv, tl, U, co, no = attach_map(o); kd = cKDTree(co[tv].mean(1)); j = kd.query(roots)[1]; X, uv = [], []
        for r, g_, jj, w in zip(roots, guides, j, R0):
            X.append(lock(g_, w, n_, twist, k)); uv.append(np.tile(U[tl[jj]].mean(0), (n_, 1)))
            if soft: X.append(lock(g_ + A([0, 0, -.04]), w * soft, n_ // 2, .3, k)); uv.append(np.tile(U[tl[jj]].mean(0), (n_ // 2, 1)))
        glue(name, o, np.concatenate(X), np.concatenate(uv), .0019, mat)
    def sweep(p, L, side, up=.30, fall=.42, out=.30, amp=.125):
        """A long S-shaped line that lifts, streams back and curls up at the tip. Neighbours share the same wave, so they move as one mass."""
        t = np.linspace(0, 1, 16)[:, None]; ph = p[1] * .9 + side * .6 + rng.normal(0, .35); q = p + L * (A([0, -1, 0]) * t * .90 + A([0, 0, 1]) * (up * np.sin(np.pi * t * .85) - fall * t ** 2) + A([side, 0, 0]) * out * t ** 1.3); a_ = amp * L * (.35 + t) * np.clip(t * 4, 0, 1); q = q + a_ * (A([side * .9, 0, .15]) * np.sin(6.28 * 1.25 * t + ph) + A([0, .15, .8]) * np.sin(6.28 * 1.25 * t + ph + 1.4)); c = np.clip((t - .74) / .26, 0, 1); w_ = c * 4.4; return q + L * .062 * c * (A([side * .4, -1, 0]) * np.sin(w_) + A([0, 0, 1.2]) * (1 - np.cos(w_)))
    def spread(cand, gap_, most):
        out_ = []
        for p_ in cand[rng.permutation(len(cand))]:
            if all(np.linalg.norm(p_ - q2) > gap_ for q2 in out_): out_.append(p_)
            if len(out_) >= most: break
        return out_
    sidea = lambda p, s_=.12: np.sign(p[0] + rng.normal(0, s_)) or 1
    def top_of(y): c_ = np.flatnonzero(np.abs(bco[:, 1] - y) < .06); return bco[c_[np.argmax(bco[c_, 2] - 3 * np.abs(bco[c_, 0]))]]
    ss = np.linspace(LINE.lo, LINE.hi, 800); d_ = np.gradient(LINE(ss), axis=0); pit = np.unwrap(np.arctan2(d_[:, 2], np.hypot(d_[:, 0], d_[:, 1]))); cup = np.convolve(np.gradient(pit, ss), np.ones(41) / 41, "same")          # where his back curves inwards, long hair would stab into him, so it is kept shorter there
    ys = np.r_[np.arange(NOSE - .35, CY + .4, -.055), np.arange(CY + .4, TY + .5, -.068)]; pts, ln_ = [], np.interp(ys, [TY, TY + 6, HY, CY - 1, CY + 1, CY + 5, NOSE], [.85, 1.25, 1.80, 1.90, 1.9, 2.2, 2.6]) * rng.uniform(.72, 1.18, len(ys)); ln_ = np.minimum(ln_, .85 / np.maximum(np.interp(ys - CY, ss, cup), .05)); sg = np.where(np.arange(len(ys)) % 2, 1, -1)
    for y, s_ in zip(ys, sg): q3 = top_of(y); th_ = thick(y); wide = np.interp(y, [CY - .5, CY + 1.5], [.30, .16]) * th_ / .7; x_ = s_ * abs(rng.normal(wide, .05)); c_ = np.flatnonzero((np.abs(bco[:, 1] - y) < .08) & (bco[:, 2] > TZ)); pts.append(bco[c_[np.argmin(np.abs(bco[c_, 0] - x_))]])
    locks("Mane", body, A(pts), [sweep(p, l_, s_, up=np.interp(p[1], [CY, CY + 4], [.40, .42]), fall=np.interp(p[1], [CY, CY + 4], [.12, .08]), out=np.interp(p[1], [CY, CY + 4], [.38, .16]), amp=.10) for p, l_, s_ in zip(pts, ln_, sg)], np.interp(ys, [TY, HY, CY, NOSE], [.06, .10, .11, .115]) * rng.uniform(.8, 1.25, len(ys)), 150, silk, .5, 26, soft=1.5)
    fco = put(fv); crown = fco[(raw[:, 0] < -.01) & (raw[:, 0] > -.13) & (raw[:, 2] > .02) & (np.abs(raw[:, 1]) < .020)]; pts = spread(crown, .10, 18); locks("Mane crown", face, A(pts), [sweep(p, rng.uniform(1.8, 2.7), sidea(p, .08), up=.26, fall=.20, out=.12, amp=.09) for p in pts], rng.uniform(.07, .11, len(pts)), 260, silk)
    for o, nme, z0, z1 in ((arms[0], "left elbow", 1.5, 2.7), (arms[1], "right elbow", 1.5, 2.7), (feet, "heels", .75, 1.9)):
        z = A([v_.co for v_ in o.data.vertices]); m9 = A([v_.normal for v_ in o.data.vertices]); c_ = z[(z[:, 2] > z0) & (z[:, 2] < z1) & (m9[:, 1] < -.75)]; e_ = spread(c_, .15, 34); locks("Fringe " + nme, o, A(e_), [sweep(p, rng.uniform(.45, .85), sidea(p), up=.02, fall=.55, out=.05, amp=.07) for p in e_], rng.uniform(.035, .06, len(e_)), 120, silk, .4, 22)
    def beard(p, L):
        """One smooth lock: falls from the jaw, sweeps back in a single slow S and finishes in a fine curved point."""
        t = np.linspace(0, 1, 24)[:, None]; sx = np.clip(p[0] / .45, -1, 1); ph = .5 * p[1] + rng.normal(0, .18); q = p + L * (A([0, 0, -1]) * (.95 * t - .22 * t ** 2.4) + A([0, -1, 0]) * (.10 * t + .52 * t ** 2) + A([sx * .16 - p[0] * .5 / max(L, .1), 0, 0]) * t); return q + L * .075 * t * (A([.6, 0, 0]) * np.sin(6.28 * .95 * t + ph) + A([0, 1, .2]) * np.sin(6.28 * .95 * t + ph + 1.5))
    # a neat tuft on the chin, about half as long as his head, and a few short wisps along the jaw
    fn = A([v.normal for v in face.data.vertices]); jq = F.toj(raw); low_ = (jq[:, 2] < -.042) & (fn[:, 2] < -.25) & (jq[:, 0] < .262); chin = fco[low_ & (jq[:, 0] > .185)]; jaw_ = fco[low_ & (jq[:, 0] > .06) & (jq[:, 0] < .17) & (np.abs(raw[:, 1]) > .022)]; a_, b_ = spread(chin, .10, 18), spread(jaw_, .19, 12); pts = a_ + b_
    locks("Beard", face, A(pts), [beard(p, rng.uniform(.50, .85)) for p in a_] + [beard(p, rng.uniform(.28, .45)) for p in b_], np.r_[rng.uniform(.040, .062, len(a_)), rng.uniform(.028, .042, len(b_))], 200, silk, .3, 30, soft=0)
    pts = spread(bco[(bco[:, 1] < TY + 1.4) & (bco[:, 1] > TY + .5)], .16, 26); locks("Tail tuft", body, A(pts), [sweep(p, rng.uniform(1.1, 1.8), sidea(p), up=.05, fall=.12, out=.30, amp=.10) for p in pts], rng.uniform(.06, .11, len(pts)), 170, silk, soft=1.4)
    # ---- movement
    PB = RIG.pose.bones; keyed = set()
    def turn(n_, rx=0, ry=0, rz=0):
        if n_ not in PB: return
        r = Matrix.Rotation(np.radians(rz), 3, "Z") @ Matrix.Rotation(np.radians(ry), 3, "Y") @ Matrix.Rotation(np.radians(rx), 3, "X"); m = RIG.data.bones[n_].matrix_local.to_3x3(); PB[n_].rotation_mode = "QUATERNION"; PB[n_].rotation_quaternion = (m.inverted() @ r @ m).to_quaternion(); keyed.add(n_)
    sm = lambda x: (lambda x: x * x * (3 - 2 * x))(np.clip(x, 0, 1)); sin = lambda x: np.sin(2 * np.pi * x); END, UP, DOWN = 480, 140, 456
    # One line drives him. Standing, it is LINE. Flying, it is a ring that rises and dips. Every link of his back is laid along that line, so his body goes exactly where his head went.
    RAD, WAVE = 10.6, 1.7; speed = lambda f_: sm((f_ - UP - 4) / 50) * sm((DOWN - 2 - f_) / 50); dist = np.cumsum([speed(f_) for f_ in range(END + 1)]); ang = 2 * np.pi * dist / dist[-1]; hits, tolls = SP.score(UP + 30); last = {}
    sn = {"root": 0.}; sn.update({"neck%02d" % (i + 1): fy[i] - CY for i in range(FN)}); sn.update({"back%02d" % (i + 1): ty[i] - CY for i in range(TN)}); fs, bs = fy - CY, ty - CY
    face_to = lambda d, roll=0.: Matrix.Rotation(np.arctan2(-d[0], d[1]), 3, "Z") @ Matrix.Rotation(np.arcsin(np.clip(d[2] / np.linalg.norm(d), -1, 1)), 3, "X") @ Matrix.Rotation(np.radians(roll), 3, "Y"); rx_ = lambda a_: Matrix.Rotation(np.radians(a_), 3, "X"); ry_ = lambda a_: Matrix.Rotation(np.radians(a_), 3, "Y"); rz_ = lambda a_: Matrix.Rotation(np.radians(a_), 3, "Z")
    def follow(R0, d0, d1, roll=0.):
        """Bend from one link to the next without twisting, then ease the back upwards wherever he is lying level."""
        a_, b_ = V(d0).normalized(), V(d1).normalized(); R1 = a_.rotation_difference(b_).to_matrix() @ R0; w_ = .30 * float(np.clip(1 - abs(b_.z) / .75, 0, 1))
        if w_ > 0: up1, up2 = R1 @ V((0, 0, 1)), face_to(A(d1), roll) @ V((0, 0, 1)); tw = np.arctan2(b_.dot(up1.cross(up2)), up1.dot(up2)); R1 = Matrix.Rotation(tw * w_, 3, b_) @ R1
        return R1
    def rel(n_, r): m = RIG.data.bones[n_].matrix_local.to_3x3(); PB[n_].rotation_mode = "QUATERNION"; PB[n_].rotation_quaternion = (m.inverted() @ r @ m).to_quaternion(); keyed.add(n_)
    for fr in range(1, END + 1, 3):
        t = (fr - 1) / 24; br = sin(t / 3); song = sm((fr - 62) / 16) * sm((134 - fr) / 16); fly = sm((fr - UP + 4) / 40) * sm((END - fr) / 34); st = 1 - fly; fp = (fr - UP) / 54; toll = song * sin(t / 1.0); th = ang[fr]; wv = speed(fr); nxt = min(tolls, key=lambda f_: abs(fr - f_)); sw = wv * np.exp(-max(0, abs(fr - nxt) - 6) / 14)
        def where(s):
            s = np.asarray(s, float); a_ = LINE(s); far = np.clip((-s - 13.5) / 12, 0, 1)[:, None]; nk_ = np.clip((s - 1) / 5, 0, 1)[:, None]; a_ = a_ + far * (A([1, .3, 0]) * .45 * sin(t / 5 + s * .05)[:, None] + A([0, 0, 1]) * .22 * sin(t / 4 + s * .06)[:, None] + A([.7, 0, 0]) * toll) + nk_ * (A([1, 0, 0]) * .22 * sin(t / 6 + s * .05)[:, None] + A([0, .35, .45]) * song) + A([0, 0, 1]) * .05 * br * np.exp(-(s / 3) ** 2)[:, None]
            f_ = th + s / RAD; b_ = np.stack([-RAD + RAD * np.cos(f_), RAD * np.sin(f_), TZ + 5.6 + WAVE * np.sin(2 * f_)], -1); return a_ * st + b_ * fly
        pf, pb_ = where(fs), where(bs); roll = -14 * wv; tn = (where([.6]) - where([-.6]))[0]; Rr = face_to(tn, roll); rel("root", Rr); par, dp = Rr, tn
        for i in range(FN): dn = pf[i + 1] - pf[i]; r = follow(par, dp, dn, roll); rel("neck%02d" % (i + 1), par.inverted() @ r); par, dp = r, dn
        e_ = pf[-1] - pf[-2]; hd = rz_(np.degrees(np.arctan2(-e_[0], e_[1])) + 2.5 * sin(t / 6 - .4)) @ rx_(st * (-7 + br) + 9 * song + fly * (np.degrees(np.arcsin(e_[2] / np.linalg.norm(e_))) - 4)) @ ry_(2 * song * sin(t / 2) + roll * .3); rel("head", par.inverted() @ hd); turn("jaw", -1 - .6 * br - 15 * song - 5 * wv); par, dp = Rr, tn
        for i in range(TN): dn = pb_[i] - pb_[i + 1]; r = follow(par, dp, dn, roll); rel("back%02d" % (i + 1), par.inverted() @ r); par, dp = r, dn
        e_ = pb_[-2] - pb_[-1]; yw = np.degrees(np.arctan2(-e_[0], e_[1])) if fly > .02 else 30.; bl = rz_(yw) @ rx_(90 * st + 26 * fly + 5 * sin(t / 4 - 1) + 9 * sw * sin((fr - nxt) / 26)) @ ry_(0) @ rz_(24 * toll + 22 * sw * sin((fr - nxt) / 26 + .25)); rel("bell", par.inverted() @ bl); turn("clapper", 0, 0, -34 * song * sin(t / 1.0 - .16) - 32 * sw * sin((fr - nxt) / 26 + .25))
        for s, x in ((".L", 1), (".R", -1)):
            for k in range(1, NW + 1): turn("whisker%d%s" % (k, s), (2.4 * sin(t / 4 - .11 * k + .1 * x) + 1.5 * song) * st + fly * (-13 + 6 * sin(t / 2.5 - .13 * k + .1 * x)), (2.2 * sin(t / 5 - .10 * k) * st + fly * 4 * sin(t / 3 - .12 * k)), 0)
            turn("upperWing" + s, 0, x * (st * (46 + 3 * br + 8 * song) + fly * (16 + 22 * sin(fp))), x * st * 16); turn("lowerWing" + s, 0, x * (st * 10 + fly * (2 + 13 * sin(fp - .14))), x * (st * -26 - 8 * fly)); turn("wingHand" + s, 0, x * (st * (-4 + 3 * br) + fly * 15 * sin(fp - .26)), x * (st * (52 - 12 * song) + fly * 14))
            for g_, z in (("wingMiddle", 4), ("wingRing", 8), ("wingPinky", 10)): turn(g_ + "1" + s, 0, 0, x * st * z); [turn(g_ + str(i) + s, 0, x * (fly * 5 * sin(fp - .30 - .04 * i) + st * 1. * br), 0) for i in (2, 3, 4, 5)]
            turn("upperArm" + s, fly * -34, x * fly * 8); turn("forearm" + s, fly * 52); turn("hand" + s, fly * -46); turn("thigh" + s, fly * -26); turn("lowerLeg" + s, fly * -14); turn("ankle" + s, fly * -22); turn("foot" + s, fly * -30)
        o0 = PB["Origin"]; m = RIG.data.bones["Origin"].matrix_local.to_3x3(); o0.location = m.inverted() @ (V(where([0.])[0]) - V((0, CY, TZ))); o0.keyframe_insert("location", frame=fr)
        for q2 in keyed:
            z = PB[q2].rotation_quaternion.copy()
            if q2 in last and last[q2].dot(z) < 0: z.negate(); PB[q2].rotation_quaternion = z
            last[q2] = z; PB[q2].keyframe_insert("rotation_quaternion", frame=fr)
    # every note: the bone tips back and its neighbour tips forward until they knock, then both shiver to a stop
    gap = np.r_[-np.diff(ky), .5]; knock = {i: {} for i in range(len(ky))}
    for f_, k, g_ in hits:
        lean = np.degrees(np.arctan(max(gap[k] - (.50 + .32 * kh[k]) * .54, .05) / kh[k])) * .52
        for who, sgn in ((k, 1), (min(k + 1, len(ky) - 1), -1)):
            for df, amt in ((-4, 0), (-2, -.25), (0, 1.), (2, -.45), (4, .28), (6, -.14), (9, 0)): knock[who].setdefault(f_ + df, 0); knock[who][f_ + df] += sgn * amt * lean if abs(knock[who][f_ + df]) < 1e-6 else 0
    for i, d in knock.items():
        turn("song%02d" % i); PB["song%02d" % i].keyframe_insert("rotation_quaternion", frame=1)
        for f_, a_ in sorted(d.items()): turn("song%02d" % i, a_); PB["song%02d" % i].keyframe_insert("rotation_quaternion", frame=f_)
    # throw away any lock of hair that lost its grip on the skin (they stay behind when he flies)
    bpy.context.scene.frame_set(300); dg = bpy.context.evaluated_depsgraph_get()
    for o in [o for o in bpy.data.objects if o.type == "CURVES"]:
        k = o.data.curves[0].points_length; a_ = np.empty(len(o.data.points) * 3, np.float32); b_ = a_.copy(); o.data.position_data.foreach_get("vector", a_); o.evaluated_get(dg).data.position_data.foreach_get("vector", b_); a_, b_ = a_.reshape(-1, k, 3), b_.reshape(-1, k, 3); da, db = unit(a_[:, -1] - a_[:, 0]), unit(b_[:, -1] - b_[:, 0]); stuck = np.linalg.norm(a_[:, 0] - b_[:, 0], axis=1) < 1e-4
        near = cKDTree(b_[:, 0]).query(b_[:, 0][:, None].reshape(-1, 3), min(400, len(b_)))[1] if o.name in ("Mane", "Mane crown", "Beard") else None; odd = stuck.copy()
        if near is not None: odd |= (db * unit(np.median(db[near], axis=1))).sum(1) < -.15
        if odd.any(): o.data.remove_curves(indices=np.flatnonzero(odd).tolist())
        print("hair", o.name, len(odd), "removed", int(odd.sum()), flush=True)
    Sc = bpy.context.scene; Sc.frame_start, Sc.frame_end, Sc.render.fps = 1, END, 24; [Sc.timeline_markers.new(k, frame=f_) for k, f_ in (("Breathing", 1), ("Roar, bell tolls", 62), ("Take off", UP), ("Half a song, flying in a ring", UP + 30), ("Land", DOWN))]; print("bones", len(PB), "triangles", sum(len(p_.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p_ in o.data.polygons), flush=True); R.OUT = OUT; sun = bpy.data.lights.new("Moon", "SUN"); sun.energy = 1.1; sun.angle = .1; sun.color = (.85, .91, 1); o = bpy.data.objects.new("Moon", sun); Sc.collection.objects.link(o); o.rotation_euler = (.75, .35, .4); R.stage(1.9)
if __name__ == "__main__":
    if sys.argv[1] == "build": build()
    elif sys.argv[1] == "film":
        bpy.ops.wm.open_mainfile(filepath=OUT); S_ = bpy.context.scene; S_.cycles.samples = 6; S_.view_settings.exposure = -.70; S_.render.use_persistent_data = True; S_.render.resolution_x, S_.render.resolution_y, S_.render.resolution_percentage = 640, 400, 100; S_.world.node_tree.nodes["Background"].inputs[0].default_value = (.055, .062, .075, 1); o = S_.camera; o.data.lens = 21; S_.render.image_settings.file_format = "JPEG"; S_.render.image_settings.quality = 95; os.makedirs("/tmp/h4/film", exist_ok=True)
        for c_ in [o_ for o_ in bpy.data.objects if o_.type == "CURVES" and o_.name.startswith("Fur")]: n9 = len(c_.data.curves); c_.data.remove_curves(indices=[k for k in range(n9) if k % 5]); q9 = c_.data.attributes["radius"].data; z9 = np.empty(len(q9), np.float32); q9.foreach_get("value", z9); q9.foreach_set("value", z9 * 2.2)          # seen from 30 m up, a fifth of the fur, a little thicker, looks the same
        for fr in ([int(k) for k in sys.argv[2].split(",")] if len(sys.argv) > 2 else range(166, 471, 2)):
            if fr < 166: g_ = fr / 166; at = V((21 - 5 * g_, 19, 4.6 + 1.2 * g_)); o.data.lens = 29; o.location = at; o.rotation_euler = (V((.6, -4.4, 6.2 + 1.6 * max(0, g_ - .82) / .18)) - at).to_track_quat("-Z", "Y").to_euler()          # on the ground: a slow walk round the front of him
            else: u = (fr - 166) / 304; a_ = np.radians(35 + 270 * u); o.location = (-10.6 + 16 * np.cos(a_), 16 * np.sin(a_), 36 - 3 * np.sin(np.pi * u)); o.rotation_euler = (V((-10.6, 0, 7.5)) - o.location).to_track_quat("-Z", "Y").to_euler()
            S_.frame_set(fr); S_.render.filepath = "/tmp/h4/film/%04d.jpg" % fr; bpy.ops.render.render(write_still=True); print("photo", fr, flush=True)
    else:
        bpy.ops.wm.open_mainfile(filepath=OUT); S_ = bpy.context.scene; S_.cycles.samples = int(sys.argv[4]); S_.view_settings.exposure = -.70; S_.render.resolution_percentage = int(100 * float(sys.argv[3])); w = S_.world.node_tree; w.nodes["Background"].inputs[0].default_value = (.055, .062, .075, 1)
        CAM = dict(w=((24, 20, 5.2), (1.2, -4.6, 5.9), 33), h=((7.2, 14.6, 9.8), (.1, 6.9, 8.9), 38), f=((2, 24, 7), (.4, 0, 7), 34), s=((40, -5, 6.5), (0, -4.6, 6.6), 38), b=((14, -26, 9), (5.6, -14.6, 7.4), 40), p=((-17, -13, 11), (-1.4, -6.6, 5.4), 36), r=((6.5, 9, 37), (-10.6, -.4, 7.5), 25))
        for q in sys.argv[2].split(","): at, to_, ln = CAM[q[0]]; o = S_.camera; o.location = at; o.data.lens = ln; o.rotation_euler = (V(to_) - V(at)).to_track_quat("-Z", "Y").to_euler(); S_.frame_set(int(q[1:])); S_.render.filepath = "/tmp/h4/%s.png" % q; bpy.ops.render.render(write_still=True); print("photo", q, flush=True)
