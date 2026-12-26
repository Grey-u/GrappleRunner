"""
rigged.py  -  Halfsong on a skeleton: light enough for the game, and you can pose him
================================================================================
Base: a free red dragon model with a skeleton (credit and licence: see CREDITS below, still to be confirmed).
On top of it, all our own: gorilla arms and shoulders, six feathered wings, the horn halo, the trumpet neck with
its mouth, the extra eyes, and hair you can comb in Blender (short fur, mane, beard).
Run:  python3 rigged.py build        then   python3 rigged.py photo 1,140,205
Units are metres. He faces +y, his left is -x, up is z.
"""
CREDITS = "Base mesh and skeleton: 'Red Dragon' (RedDragon.fbx), artist and licence link still needed from Grey. Never put the base mesh in the public repo."
import bpy, bmesh, sys, os, pickle, numpy as np
from mathutils import Matrix, Vector as V, Quaternion
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]; OUT = "/mnt/user-data/outputs/Halfsong_rigged.blend"; A = np.array; rng = np.random.default_rng(5)

def material(name, col=None, rough=.6, attr=None, **k):
    m = bpy.data.materials.new(name); m.use_nodes = True; T = m.node_tree; p = T.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value = rough
    if col: p.inputs["Base Color"].default_value = (*col, 1)
    if attr: a = T.nodes.new("ShaderNodeVertexColor"); a.layer_name = attr; T.links.new(a.outputs[0], p.inputs["Base Color"])
    for q, v in k.items(): p.inputs[q.replace("_", " ")].default_value = v
    return m
def mesh(name, V_, F_, mat, weights, col=None):
    """A piece of the animal, tied to the skeleton. weights = {bone: strength for every point}."""
    m = bpy.data.meshes.new(name); m.from_pydata(np.asarray(V_, float).tolist(), [], [list(map(int, f)) for f in F_]); m.update(); b = bmesh.new(); b.from_mesh(m); 
    if name not in ("Feathers",): bmesh.ops.recalc_face_normals(b, faces=b.faces)
    b.to_mesh(m); b.free(); m.polygons.foreach_set("use_smooth", np.ones(len(m.polygons), bool)); m.materials.append(mat); o = bpy.data.objects.new(name, m); bpy.context.scene.collection.objects.link(o)
    if col is not None: a = m.color_attributes.new("Col", "FLOAT_COLOR", "POINT"); a.data.foreach_set("color", np.c_[col, np.ones(len(col))].astype(np.float32).ravel())
    n = len(V_)
    for bone, w in weights.items():
        g = o.vertex_groups.new(name=bone); w = np.broadcast_to(np.asarray(w, float), (n,)); lv = np.round(w * 50).astype(int)
        for q in np.unique(lv):
            if q > 0: g.add(np.flatnonzero(lv == q).tolist(), q / 50, "REPLACE")
    o.parent = RIG; md = o.modifiers.new("Skeleton", "ARMATURE"); md.object = RIG; return o
def join(P):
    o, VV, FF, C = 0, [], [], []
    for p in P: VV.append(p[0]); FF += (np.asarray(p[1]) + o).tolist() if len(np.shape(p[1])) == 2 else [[i + o for i in f] for f in p[1]]; o += len(p[0]); C.append(p[2] if len(p) > 2 else None)
    return np.concatenate(VV), FF, (np.concatenate(C) if C[0] is not None else None)
def table(P, names):
    """Join pieces that each follow one bone, and make the matching strength table."""
    w = {n: [] for n in set(names)}; [w[k].append(np.full(len(p[0]), float(k == n))) for p, n in zip(P, names) for k in w]; return {k: np.concatenate(v) for k, v in w.items()}

def build():
    global RIG
    bpy.ops.wm.open_mainfile(filepath="/tmp/red/red.blend"); RIG = next(o for o in bpy.data.objects if o.type == "ARMATURE"); RIG.animation_data_clear(); [bpy.data.actions.remove(a) for a in list(bpy.data.actions)]; body = bpy.data.objects["redDragon_mesh"]; RIG.name = "Halfsong_skeleton"
    for pb in RIG.pose.bones: pb.matrix_basis = Matrix()
    import sculpt as S, head2 as FACE, seraph as M; from sculpt_shared import march, melt, lump, limb
    G = 5.7                                                       # how much bigger the gorilla sculpt is made
    ARM = dict(S=(-1.12, 2.45, 3.80), E=(-1.86, 1.95, 2.25), W=(-1.70, 2.75, .95), K=(-1.66, 3.02, 0))
    # ---- skeleton: hands, feet and wing hands were loose; tie them on, move the arms to a gorilla's stance, add bones for the new parts
    bpy.context.view_layer.objects.active = RIG; bpy.ops.object.mode_set(mode="EDIT"); B = RIG.data.edit_bones
    for s, x in ((".L", 1), (".R", -1)):
        f = lambda p: V((p[0] * x, p[1], p[2])); gone = [b for b in B if b.name.endswith(s) and any(b.name.startswith(q) for q in ("pointer1", "pointer2", "thumb1", "thumb2", "middle1", "middle2", "ring1", "ring2", "pinky1", "pinky2", "elbow", "kneePoll", "wingPoll"))] + [b for b in B if b.name.startswith(("elbowPoll" + s, "kneePoll" + s, "wingPoll" + s, "forearm" + s + "_end"))]
        for b in set(gone): B.remove(b)
        for n, a, b, p in (("shoulder", (-.35, 2.3, 4.1), ARM["S"], "chest"), ("upperArm", ARM["S"], ARM["E"], "shoulder" + s), ("forearm", ARM["E"], ARM["W"], "upperArm" + s), ("hand", ARM["W"], ARM["K"], "forearm" + s)): e = B[n + s]; e.use_connect = False; e.head, e.tail = f(a), f(b); e.parent = B[p]
        B["foot" + s].parent = B["ankle" + s]; B["wingHand" + s].parent = B["lowerWing" + s]
        for n, a, b, p in (("wing2", (-.75, .55, 4.05), (-2.9, -.4, 4.25), "chest"), ("wing3", (-.70, -1.7, 3.35), (-2.1, -2.7, 3.25), "pelvis")): e = B.new(n + s); e.head, e.tail = f(a), f(b); e.parent = B[p]
    OX, OY, OZ, K = .30, 1.55, 3.95, 5.0; TRP = np.c_[OX + (M.horn.P[:, 1] - .05) * K, OY - (M.horn.P[:, 0] - .40) * K, OZ + (M.horn.P[:, 2] - .68) * K]; prev = B["chest"]; cuts = [.12, .30, .46, .62, 1.0]
    for i in range(4): e = B.new("trumpet%d" % (i + 1)); e.head, e.tail = V(TRP[int(cuts[i] * 1399)]), V(TRP[int(cuts[i + 1] * 1399)]); e.parent = prev; prev = e
    bpy.ops.object.mode_set(mode="OBJECT"); bones = {b.name: (A(b.head_local), A(b.tail_local)) for b in RIG.data.bones}
    # ---- the dragon's own skin: take the old arms off, thicken the legs, paint it
    me = body.data; n = len(me.vertices); P = np.empty(n * 3); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); N = np.empty(n * 3); me.vertices.foreach_get("normal", N); N = N.reshape(-1, 3); gi = {g.index: g.name for g in body.vertex_groups}; W = {g: np.zeros(n) for g in gi.values()}
    for v in me.vertices:
        for g in v.groups: W[gi[g.group]][v.index] = g.weight
    pick = lambda *q: sum([w for g, w in W.items() if g.startswith(q)] or [np.zeros(n)]); oldarm = pick("upperArm", "elbow", "forearm", "hand", "pointer1", "pointer2", "thumb1", "thumb2", "middle1", "middle2", "ring1", "ring2", "pinky1", "pinky2"); wing = pick("upperWing", "lowerWing", "wing"); headw = pick("head", "jaw", "lip", "jowl", "Eye", "eyelid", "horn", "tongue"); legw = pick("thigh", "lowerLeg", "Hip", "ankle"); trunk = pick("chest", "spine", "pelvis", "sternum", "shoulder")
    P2 = P + N * (.20 * np.clip(legw, 0, 1) * np.clip((P[:, 2] - .8) / .8, 0, 1) + .10 * np.clip(trunk, 0, 1) * (1 - np.clip(wing * 3, 0, 1)))[:, None]; me.vertices.foreach_set("co", P2.ravel()); dark = np.clip(headw * 1.2 + np.clip((.75 - P[:, 2]) / .4, 0, 1) * (P[:, 1] > -6) * (wing < .3), 0, 1); a = me.attributes.new("Dark", "FLOAT", "POINT"); a.data.foreach_set("value", dark.astype(np.float32))
    skin = material("Hide", rough=.6); T = skin.node_tree; p = T.nodes["Principled BSDF"]; tex = lambda f, c: (lambda t: (setattr(t, "image", bpy.data.images.load("/tmp/hr/" + f)), setattr(t.image.colorspace_settings, "name", c), t)[2])(T.nodes.new("ShaderNodeTexImage")); pale, drk, nor = tex("pale.jpg", "sRGB"), tex("dark.jpg", "sRGB"), tex("normal.png", "Non-Color"); mx = T.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; at = T.nodes.new("ShaderNodeAttribute"); at.attribute_name = "Dark"; T.links.new(at.outputs["Fac"], mx.inputs[0]); T.links.new(pale.outputs[0], mx.inputs[6]); T.links.new(drk.outputs[0], mx.inputs[7]); T.links.new(mx.outputs[2], p.inputs["Base Color"]); nm = T.nodes.new("ShaderNodeNormalMap"); nm.inputs[0].default_value = 1.2; T.links.new(nor.outputs[0], nm.inputs[1]); T.links.new(nm.outputs[0], p.inputs["Normal"])
    for o in [q for q in bpy.data.objects if q.type == "MESH"]:
        o.data.materials.clear(); o.data.materials.append(skin if o is body else material("Fangs", (.62, .55, .40), .25) if "teeth" in o.name else material("Eyes", (.45, .01, .008), .06, Emission_Color=(1, .02, .01, 1), Emission_Strength=.5)); o.data.polygons.foreach_set("use_smooth", np.ones(len(o.data.polygons), bool))
    grp = lambda name, w, o: (lambda g, lv: [g.add(np.flatnonzero(lv == q).tolist(), q / 20, "REPLACE") for q in np.unique(lv) if q > 0])(o.vertex_groups.new(name=name), np.round(np.clip(w, 0, 1) * 20).astype(int))
    neckw = pick("neck"); up = N[:, 2]; grp("fur_short", np.clip(1 - headw * 1.5, 0, 1) * (wing < .35) * np.clip((P[:, 2] - .75) / .4, 0, 1) * (P[:, 1] > -19), body); grp("fur_mane", np.clip(neckw * 1.2 + (headw > .5) * (P[:, 1] < 7.45) * (up > -.1) + (trunk > .4) * (P[:, 1] > 2.2) * (up > .1), 0, 1) * (up > -.45) * (pick("horn") < .1) * (pick("jaw") < .2), body); grp("fur_beard", (pick("jaw", "lipLower") > .35) * (up < -.25) * (P[:, 1] < 8.6) + (neckw > .3) * (P[:, 1] > 6.0) * (up < -.4), body)
    b = bmesh.new(); b.from_mesh(me); b.verts.ensure_lookup_table(); bmesh.ops.delete(b, geom=[v for v in b.verts if oldarm[v.index] > .55], context="VERTS"); ed = [e for e in b.edges if e.is_boundary and abs(e.verts[0].co.x) > .45 and 1. < e.verts[0].co.y < 4.6 and e.verts[0].co.z < 4.4]; bmesh.ops.holes_fill(b, edges=ed, sides=0); bmesh.ops.triangulate(b, faces=[f for f in b.faces if len(f.verts) > 4]); b.to_mesh(me); b.free()
    # ---- gorilla arms and shoulders, sculpted along the new arm bones
    mine = lambda p: A([-p[1], -p[0], p[2]]) / G; S.ARMS = {k_: [mine(ARM[k]) for k in "SEWK"] for k_ in (1, -1)}; q = lambda x, y, z: mine((x, y, z))
    def armshape(X):
        d = S.arm(X, 1); d = melt(d, lump(X, q(-.80, 2.15, 4.15), (.9, .3, -.25), A([1.15, .62, .52]) / G), .05); d = melt(d, lump(X, q(-.66, 2.75, 3.25), (.25, .75, .35), A([.85, .42, .62]) / G), .03); return melt(d, lump(X, q(-1.15, 1.55, 3.35), (1, -.1, -.35), A([1.05, .36, .66]) / G), .04)      # shoulder hump, chest plate, back muscle
    lo, hi = q(-.10, 4.1, 0) - (0, 0, .02), q(-3.0, .1, 5.1); v, f = march(lambda X: np.maximum(armshape(X) + .5 * S.folds(X), .001 - X[:, 2]), np.minimum(lo, hi), np.maximum(lo, hi), .0085); v = np.c_[-v[:, 1], -v[:, 0], v[:, 2]] * G
    def seg(p, a, b): t = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(p - a - t[:, None] * (b - a), axis=1)
    sg = {"upperArm": (ARM["S"], ARM["E"]), "forearm": (ARM["E"], ARM["W"]), "hand": (ARM["W"], ARM["K"]), "chest": ((-.3, 2.6, 3.9), (-.6, 1.2, 3.9))}; D = {k: np.exp(-(seg(v, A(a, float), A(b_, float)) / .42) ** 2) + 1e-6 for k, (a, b_) in sg.items()}; D["upperArm"] *= 1.6; D["chest"] *= np.clip((v[:, 2] - 2.9) / .6, 0, 1); tot = sum(D.values()); hd = np.clip((.95 - v[:, 2]) / .5, 0, 1); col = A([.055, .046, .048])[None] * hd[:, None] + A([.42, .39, .35])[None] * (1 - hd[:, None]); am = material("Gorilla hide", rough=.55, attr="Col"); Cw, cv = [], None
    hp = S.hard_parts()["Horn"][2:6]; claws = [(np.c_[-c[:, 1], -c[:, 0], c[:, 2]] * G, ff) for c, ff in hp]; ivory = material("Horn", rough=.4, attr="Col"); arms = []
    for s, x in ((".L", 1), (".R", -1)):
        mir = A([x, 1, 1]); o = mesh("Arm" + s, v * mir, f, am, {k if k == "chest" else k + s: w / tot for k, w in D.items()}, col); dm = o.modifiers.new("Lighter", "DECIMATE"); dm.ratio = .30; bpy.context.view_layer.objects.active = o; bpy.ops.object.modifier_move_to_index(modifier="Lighter", index=0); bpy.ops.object.modifier_apply(modifier="Lighter"); z = A([w_.co for w_ in o.data.vertices]); grp("fur_short", np.clip((z[:, 2] - .75) / .4, 0, 1), o); arms.append(o); cv = join([(c * mir, ff, np.tile([.10, .08, .06], (len(c), 1))) for c, ff in claws]); mesh("Claws" + s, cv[0], cv[1], ivory, {"hand" + s: 1.}, cv[2])
    # ---- six wings of feathers
    def feather(base, d, up_, L, w):
        n_, m_ = 8, 5; d = d / np.linalg.norm(d); sd = np.cross(up_, d); sd /= np.linalg.norm(sd); up_ = np.cross(d, sd); s = np.linspace(0, 1, n_)[:, None]; k = np.linspace(-1, 1, m_)[None]; ww = w * np.clip(np.sin(np.pi * np.clip(s, .03, .985) ** .8), 0, 1) ** .42 * np.where(k > 0, 1.12, .8); pts = base + d * (L * s)[..., None] + sd * (ww * k)[..., None] + up_ * (-.09 * L * s ** 2 - .16 * w * np.abs(k) ** 1.5 + .02 * np.sin(rng.random() * 6))[..., None]; i = np.arange(n_ * m_).reshape(n_, m_); c = (.62 + .20 * s + .10 * (1 - np.abs(k))) * rng.uniform(.90, 1.06); return pts.reshape(-1, 3), np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4), np.repeat((c * np.ones((n_, m_))).reshape(-1, 1), 3, 1) * A([1, .975, .93])
    from scipy.spatial import cKDTree; wi = np.flatnonzero((wing > .5) & (P[:, 0] < 0)); tree = cKDTree(P[wi][:, :2]); xs = -P[wi][:, 0]; F_, names = [], []; wn = [g for g in W if ".L" in g and g.startswith(("upperWing", "lowerWing", "wing"))]; WW = np.stack([W[g][wi] for g in wn], 1); fw = []
    for row, (b0, L0, wd, step, dz) in enumerate(((.40, 1.0, .40, .36, .03), (.20, .55, .36, .34, .10), (.06, .30, .30, .32, .16), (-.01, .17, .22, .28, .20))):
        for x in np.arange(1.1, 23.2, step):
            sl = P[wi][np.abs(xs - x) < .35, 1]
            if len(sl) < 3: continue
            y1, y0 = sl.max(), sl.min(); ch = max(y1 - y0, 1.2); u = np.clip((x - 9) / 14, 0, 1); an = np.radians(62) * u ** 1.4; d = A([-np.sin(an), -np.cos(an), 0]); L = (ch * (1 - b0) * 1.10 + .35) if row == 0 else (ch * L0 * 1.1 + .30); L = min(L / max(np.cos(an), .55), 6.8 * (1, .62, .38, .24)[row]) * rng.uniform(.95, 1.05)
            for side in (1, -1):
                near = P[wi][tree.query([-x, y1 - b0 * ch], 14)[1], 2]; z0 = near.max() if side > 0 else near.min(); p, ff, c = feather(A([-x, y1 - b0 * ch, z0 + side * (dz * .7 + .03)]), d + A([rng.normal(0, .03), 0, 0]), A([0, 0, float(side)]), L, wd * (1.25 if row == 0 else 1)); j = tree.query([-x, y1 - b0 * ch])[1]; F_.append((p, ff, c)); fw.append(WW[j] / max(WW[j].sum(), 1e-6))
    def fan(bone, a, b_, d0, d1, L, cnt):
        a, b_, d0, d1 = (A(t, float) for t in (a, b_, d0, d1)); out = []
        for r, (k, w) in enumerate(((1, .24), (.6, .21), (.34, .17), (.2, .13))):
            for u in np.linspace(.04, 1, cnt + 2 * r): d = d0 * (1 - u) + d1 * u; out.append(feather(a * (1 - u) + b_ * u + A([0, 0, .05 * r]), d + rng.normal(0, .03, 3), A([-.25, .1, 1.]), L * k * (.7 + .5 * np.sin(np.pi * min(.15 + u * .8, 1))), w * 1.35))
        return out, bone
    fm = material("Feathers", rough=.55, attr="Col"); f2 = [fan("wing2", (-.70, .75, 4.05), (-2.9, -.4, 4.25), (-.35, -1, -.12), (-1, -.42, .02), 2.9, 15), fan("wing3", (-.66, -1.55, 3.40), (-2.1, -2.7, 3.25), (-.25, -1, -.20), (-1, -.60, -.10), 2.1, 13)]
    for s, x in ((".L", 1), (".R", -1)):
        mir = A([x, 1, 1]); J = join([(p * mir, ff, c) for p, ff, c in F_] + [(p * mir, ff, c) for L_, _ in f2 for p, ff, c in L_]); na = len(F_) * 40; tt = {g.replace(".L", s): np.r_[np.repeat(np.stack(fw)[:, i], 40), np.zeros(len(J[0]) - na)] for i, g in enumerate(wn)}; k0 = na
        for L_, bn in f2: w = np.zeros(len(J[0])); w[k0:k0 + len(L_) * 40] = 1; tt[bn + s] = w; k0 += len(L_) * 40
        mesh("Feathers", J[0], J[1], fm, {k: w for k, w in tt.items() if w.max() > .01}, J[2])
    # ---- halo, trumpet, eyes
    import seraph; d = pickle.load(open("/tmp/hs/seraph.pkl", "rb")); map_ = lambda p: np.c_[OX + (p[:, 1] - .05) * K, OY - (p[:, 0] - .40) * K, OZ + (p[:, 2] - .68) * K]; bv, bf, bc = d["Body"]; ih = M.horn.local(bv)[0]; keep = ((M.horn.dist(bv) < .05) & (M.horn.t[ih] > .13)) | ((M.hole.dist(bv) < .02) & (bv[:, 0] < -.02)); keep &= bv[:, 1] > .06; bf = np.asarray(bf); fk = keep[bf].all(1); us = np.unique(bf[fk]); re_ = np.zeros(len(bv), int); re_[us] = np.arange(len(us)); t = M.horn.t[ih][us]; tw = {}; mid = A([.21, .38, .54, .81]); q_ = np.exp(-((t[:, None] - mid) / .11) ** 2) + 1e-9; q_ /= q_.sum(1, keepdims=True); deep = bv[us][:, 0] < -.03; q_[deep] = (0, 0, 0, 1); pale_ = np.clip((.42 - t) / .12, 0, 1)[:, None] * ~deep[:, None]; cc = bc[us][:, :3] * (1 - pale_) + A([.42, .39, .35]) * pale_
    to = mesh("Trumpet", map_(bv[us]), re_[bf[fk]], material("Trumpet", rough=.42, attr="Col"), {"trumpet%d" % (i + 1): q_[:, i] for i in range(4)}, cc); dm = to.modifiers.new("Lighter", "DECIMATE"); dm.ratio = .22; bpy.context.view_layer.objects.active = to; bpy.ops.object.modifier_move_to_index(modifier="Lighter", index=0); bpy.ops.object.modifier_apply(modifier="Lighter"); z = A([w_.co for w_ in to.data.vertices]); zz = A([w_.normal for w_ in to.data.vertices]); grp("fur_short", (z[:, 1] < 3.0) * 1., to); L = join([(map_(a_), b__) for a_, b__ in d["Lip"]]); mesh("Lips", L[0], L[1], material("Lips", (.17, .03, .034), .2), {"trumpet4": 1.}); tl = [(map_(a_), b__, np.tile([.58, .50, .36], (len(a_), 1))) for a_, b__ in d["Tooth"] if a_[:, 1].mean() > .08 and a_[:, 0].mean() < 0]; J = join(tl); mesh("Trumpet teeth", J[0], J[1], ivory, {"trumpet4": 1.}, J[2])
    H_ = []; c0, R0 = A([0, 6.55, 4.85]), 1.08
    for s in (1, -1):
        g = lambda a_, r: c0 + A([s * r * np.sin(a_), -.45 * np.sin(a_ / 2) - .35 * (r - R0), -r * np.cos(a_)]); H_.append((FACE.hornlet([g(a_, R0) for a_ in np.radians(np.linspace(22, 170, 9))], .125, 40, k=110, n=14, seed=s, tip=.004), 14))
        for a_, L in zip(np.radians([40, 62, 84, 106, 128, 150]), (.38, .55, .70, .80, .70, .48)): H_.append((FACE.hornlet([g(a_, R0), g(a_, R0 + L * .5), g(a_, R0 + L)], .055, 7, k=24, n=10, tip=.003), 10))
    J = join([(a_, b__, FACE.horn_colour(a_, n_)) for (a_, b__), n_ in H_]); mesh("Halo", J[0], J[1], ivory, {"head": 1.}, J[2]); al = np.arange(n); tr = cKDTree(P2); Ew, Ei, Ep, El, nm_ = [], [], [], [], []
    def ball(c, r, k=12): a_, b__ = np.meshgrid(np.linspace(0, np.pi, k), np.linspace(0, 2 * np.pi, 2 * k, endpoint=False), indexing="ij"); i = np.arange(2 * k * k).reshape(k, 2 * k); return np.stack([np.sin(a_) * np.cos(b__), np.cos(a_), np.sin(a_) * np.sin(b__)], -1).reshape(-1, 3) * r + c, np.stack([i[:-1], np.roll(i, -1, 1)[:-1], np.roll(i, -1, 1)[1:], i[1:]], -1).reshape(-1, 4)
    def eye(c, nr, r, bone): nr = nr / np.linalg.norm(nr); u = np.cross(nr, (0, .3, 1)); u /= np.linalg.norm(u); w = np.cross(nr, u); Ew.append(ball(c, r)); Ei.append(ball(c + nr * r * .50, r * .60)); Ep.append(ball(c + nr * r * .86, r * .30, 8)); El.append(FACE.hornlet([c + nr * r * .45 + (u * np.cos(q) + w * np.sin(q) * .75) * r * 1.02 for q in np.linspace(0, 2 * np.pi, 13)], r * .02, 1, tip=r * .26, n=8, k=30)); nm_.append(bone)
    for x in (1.9, 3.1, 5.2, 6.3, 8.9, 12.4):
        for s in (1, -1):
            sl = np.flatnonzero((wing > .5) & (np.abs(P[:, 0] + s * x) < .4)); y1 = P[sl, 1].max(); bn = max(wn, key=lambda g: W[g][wi][tree.query([-x, y1 - .1])[1]]).replace(".L", ".L" if s > 0 else ".R"); eye(A([-s * x, y1 - .30, 4.57 + .15]), A([0, .55, 1.]), .12 + .16 * abs(np.sin(x * 2.3)), bn); eye(A([-s * (x + .7), y1 - .28, 4.57 - .14]), A([0, .6, -1.]), .10 + .14 * abs(np.sin(x * 1.7)), bn)
    for (dx, dy, dz, r) in ((.10, -.42, .16, .065), (.02, .34, .03, .045)):
        for s in (1, -1): j = tr.query(bones["Eye.L"][0] * (s, 1, 1) + A([-s * dx, dy, dz]))[1]; eye(P2[j] + N[j] * r * .1, N[j] + A([-s * .3, .1, 0]), r, "head")
    for nme, L, m_ in (("Eye whites", Ew, material("Eye white", (.60, .50, .42), .08)), ("Irises", Ei, material("Iris", (.42, .01, .008), .06, Emission_Color=(1, .02, .01, 1), Emission_Strength=.25)), ("Pupils", Ep, material("Pupil", (.004,) * 3, .03)), ("Eyelids", El, material("Lid", (.36, .15, .13), .4))): J = join(L); mesh(nme, J[0], J[1], m_, table(L, nm_))
    # ---- hair: real Blender hair, so Grey can comb and cut it
    hm = bpy.data.materials.new("White fur"); hm.use_nodes = True; T = hm.node_tree; hb = T.nodes.new("ShaderNodeBsdfHairPrincipled"); hb.model = "CHIANG"; hb.parametrization = "COLOR"; hi_ = T.nodes.new("ShaderNodeHairInfo"); rp_ = T.nodes.new("ShaderNodeValToRGB"); rp_.color_ramp.elements[0].color = (.30, .27, .25, 1); rp_.color_ramp.elements[1].color = (.80, .77, .71, 1); rp_.color_ramp.elements[1].position = .55; T.links.new(hi_.outputs["Random"], rp_.inputs[0]); T.links.new(rp_.outputs[0], hb.inputs["Color"]); hb.inputs["Roughness"].default_value = .30; hb.inputs["Radial Roughness"].default_value = .45; T.links.new(hb.outputs[0], T.nodes["Material Output"].inputs[0])
    import fur
    ng = bpy.data.node_groups.new("Hair follows skin", "GeometryNodeTree"); ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry"); ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry"); gi_, go_, df = ng.nodes.new("NodeGroupInput"), ng.nodes.new("NodeGroupOutput"), ng.nodes.new("GeometryNodeDeformCurvesOnSurface"); ng.links.new(gi_.outputs[0], df.inputs[0]); ng.links.new(df.outputs[0], go_.inputs[0])
    def hair(name, o, group, count, length, flow, lift, droop, wave, k, clump, rad, spread=.35):
        """Grow count hairs where the vertex group says, each glued to its own spot so it moves with the skin."""
        m = o.data; m.calc_loop_triangles(); nt = len(m.loop_triangles); tv = np.empty(nt * 3, int); m.loop_triangles.foreach_get("vertices", tv); tv = tv.reshape(-1, 3); tl = np.empty(nt * 3, int); m.loop_triangles.foreach_get("loops", tl); tl = tl.reshape(-1, 3); co = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("co", co); co = co.reshape(-1, 3).astype(float); vn = np.empty(len(m.vertices) * 3, np.float32); m.vertices.foreach_get("normal", vn); vn = vn.reshape(-1, 3).astype(float)
        if "Attach" not in m.uv_layers:                            # a private map where every face has its own square, so no two spots share an address
            uv = m.uv_layers.new(name="Attach", do_init=False); np_ = len(m.polygons); gr = int(np.ceil(np_ ** .5)); U = np.empty((len(m.loops), 2), np.float32); sq = A([[.1, .1], [.9, .1], [.9, .9], [.1, .9]])
            for q in m.polygons: U[q.loop_start:q.loop_start + q.loop_total] = (A([q.index % gr, q.index // gr]) + sq[:q.loop_total]) / gr
            uv.data.foreach_set("uv", U.ravel())
        U = np.empty(len(m.loops) * 2, np.float32); m.uv_layers["Attach"].data.foreach_get("uv", U); U = U.reshape(-1, 2); gx = o.vertex_groups[group].index; w = np.zeros(len(co))
        for v_ in m.vertices:
            for g_ in v_.groups:
                if g_.group == gx: w[v_.index] = g_.weight
        a_, b_, c_ = (co[tv[:, q]] for q in range(3)); ar = np.linalg.norm(np.cross(b_ - a_, c_ - a_), axis=1) * w[tv].mean(1); i = rng.choice(nt, count, p=ar / ar.sum()); r1 = np.sqrt(rng.random((count, 1))); r2 = rng.random((count, 1)); bc = np.c_[1 - r1, r1 * (1 - r2), r1 * r2]; Pt = (co[tv[i]] * bc[:, :, None]).sum(1); Nn = (vn[tv[i]] * bc[:, :, None]).sum(1); Nn /= np.linalg.norm(Nn, axis=1, keepdims=True) + 1e-9; uvr = (U[tl[i]] * bc[:, :, None]).sum(1); ln = (length(Pt) if callable(length) else length) * rng.uniform(1 - spread, 1 + spread * .6, count); X = fur.strands(Pt, Nn, np.tile(A(flow, float), (count, 1)), ln, lift, droop, wave, k, clump)
        hc = bpy.data.hair_curves.new(name); hc.add_curves([k] * count); hc.position_data.foreach_set("vector", X.astype(np.float32).ravel()); R_ = hc.attributes.get("radius") or hc.attributes.new("radius", "FLOAT", "POINT"); R_.data.foreach_set("value", np.tile(rad * np.linspace(1, .15, k), count).astype(np.float32)); sa = hc.attributes.get("surface_uv_coordinate") or hc.attributes.new("surface_uv_coordinate", "FLOAT2", "CURVE"); sa.data.foreach_set("vector", uvr.astype(np.float32).ravel()); hc.surface = o; hc.surface_uv_map = "Attach"; hc.materials.append(hm); o.add_rest_position_attribute = True; h_ = bpy.data.objects.new(name, hc); bpy.context.scene.collection.objects.link(h_); h_.parent = o; md = h_.modifiers.new("Follow the skin", "NODES"); md.node_group = ng; return h_
    hair("Short fur body", body, "fur_short", 190000, lambda p: np.interp(p[:, 1], [-18, -8, -3, 2], [.10, .17, .22, .26]), (0, -1, -.55), .30, .18, .06, 5, 16000, .0032); hair("Short fur trumpet", to, "fur_short", 26000, .22, (0, -.5, -1), .30, .2, .06, 5, 2600, .0032)
    for o, nme in zip(arms, ("left arm", "right arm")): hair("Short fur " + nme, o, "fur_short", 80000, lambda p: np.interp(p[:, 2], [.6, 1.6, 3.5], [.16, .30, .27]), (0, -.35, -1), .30, .15, .06, 5, 7000, .0032)
    hair("Mane", body, "fur_mane", 62000, lambda p: np.interp(p[:, 1], [2.2, 3.6, 5.5, 7.2], [.80, 1.25, 1.10, .60]), (0, -1, -.12), .62, .50, .05, 11, 900, .0026); hair("Beard", body, "fur_beard", 26000, lambda p: np.interp(p[:, 1], [6.0, 7.0, 8.2], [.65, .95, 1.55]), (0, -.35, -1), .20, .35, .06, 11, 330, .0026)
    # ---- movement
    PB = RIG.pose.bones
    def turn(n_, rx=0, ry=0, rz=0):
        """Turn a bone by degrees around the world's side, front and up axes."""
        if n_ not in PB: return
        r = Matrix.Rotation(np.radians(rz), 3, "Z") @ Matrix.Rotation(np.radians(ry), 3, "Y") @ Matrix.Rotation(np.radians(rx), 3, "X"); m = RIG.data.bones[n_].matrix_local.to_3x3(); PB[n_].rotation_mode = "QUATERNION"; PB[n_].rotation_quaternion = (m.inverted() @ r @ m).to_quaternion()
    sm = lambda x: (lambda x: x * x * (3 - 2 * x))(np.clip(x, 0, 1)); sin = lambda x: float(np.sin(2 * np.pi * x)); END = 264
    for fr in range(1, END + 1, 3):
        t = (fr - 1) / 24; br = sin(t / 3); roar = sm((fr - 84) / 14) * sm((150 - fr) / 14); fly = sm((fr - 156) / 24) * sm((END - fr) / 26); fp = (fr - 156) / 24 / 1.0; flap = sin(fp); lag = sin(fp - .14); lag2 = sin(fp - .26); shake = roar * sin(t * 5) * 1.6
        turn("spine1", 1.2 * br + 4 * roar - 4 * fly * flap * .3); turn("chest", 1.5 * br + 3 * roar)
        for i, r in enumerate((20, 13, 2, -14, -18)): turn("neck%d" % (i + 1), r * (1 - .75 * fly) + 1.4 * sin(t / 3 - .1 * i) + (6, 6, 4, 2, 0)[i] * roar, 0, 3.2 * sin(t / 6 - .08 * i) * (1 - roar) + shake * .5)
        turn("head", -12 * (1 - .6 * fly) + 10 * roar + 1.5 * br, shake, 2.5 * sin(t / 6 - .4)); turn("jaw", -(5 + 2 * br) - 30 * roar); [turn("tongue%d" % i, 7 * roar * sin(t * 2 - i * .12) - 2 * roar) for i in range(1, 7)]
        for i in range(1, 5): turn("trumpet%d" % i, (2.4 * sin(t / 4 - .12 * i) + (-5 if i > 2 else 3) * (1 - roar) + 5 * roar) * .8, 2 * sin(t / 5 - .1 * i), 3 * sin(t / 5 - .1 * i) + shake * .4)
        for i in range(1, 15): turn("tail%d" % i, (1.6 if i > 5 else -1.0) * (1 - fly) + 1.4 * sin(t / 4 - .06 * i) + 2.2 * fly * sin(fp - .06 * i - .2), 0, 4.2 * sin(t / 5 - .07 * i) * (1 + .4 * roar) + 2.4)
        for s, x in ((".L", 1), (".R", -1)):
            st = 1 - fly; turn("upperWing" + s, 0, x * (st * (40 + 3 * br + 14 * roar) + fly * (6 + 34 * flap)), x * (st * 12)); turn("lowerWing" + s, 0, x * (st * (16 + 6 * roar) + fly * (2 + 16 * lag)), x * st * -16); turn("wingHand" + s, 0, x * (st * (-6 + 4 * br) + fly * 18 * lag2), x * (st * (34 - 16 * roar) + fly * 6))
            for g_ in ("wingPointer", "wingMiddle", "wingRing", "wingPinky"):
                for i in (2, 3, 4, 5): turn(g_ + str(i) + s, 0, x * (fly * 5 * sin(fp - .30 - .04 * i) + st * 1.2 * br), 0)
            turn("wing2" + s, 0, x * (st * (-22 + 4 * sin(t / 3 - .1) + 26 * roar) + fly * (4 + 26 * sin(fp - .10))), x * st * 24); turn("wing3" + s, 0, x * (st * (-34 + 4 * sin(t / 3 - .2) + 24 * roar) + fly * (2 + 22 * sin(fp - .20))), x * st * 26)
            turn("upperArm" + s, fly * -34, x * fly * 8); turn("forearm" + s, fly * 52); turn("hand" + s, fly * -46); turn("thigh" + s, fly * -26); turn("lowerLeg" + s, fly * -14); turn("ankle" + s, fly * -22); turn("foot" + s, fly * -30)
        o0 = PB["Origin"]; m = RIG.data.bones["Origin"].matrix_local.to_3x3(); o0.location = m.inverted() @ V((0, 0, fly * (4.2 - .45 * flap)))
        for b_ in PB:
            if b_.rotation_mode == "QUATERNION" and b_.rotation_quaternion.angle > 0 or b_.name in KEYED: KEYED.add(b_.name); b_.keyframe_insert("rotation_quaternion", frame=fr)
        o0.keyframe_insert("location", frame=fr)
    Sc = bpy.context.scene; Sc.frame_start, Sc.frame_end, Sc.render.fps = 1, END, 24; [Sc.timeline_markers.new(k, frame=f_) for k, f_ in (("Breathing", 1), ("Song", 84), ("Take off and fly", 156), ("Land", 240))]; print("bones", len(PB), "triangles", sum(len(p_.vertices) - 2 for o in bpy.data.objects if o.type == "MESH" for p_ in o.data.polygons), flush=True); [print('FAR', o.name, [round(q, 1) for q in o.location]) for o in bpy.data.objects if o.type == 'MESH' and o.parent is None]; stage()
KEYED = set()
def stage(far=1.):
    """Ground, person for scale, lights and camera."""
    S_ = bpy.context.scene; w = bpy.data.worlds.new("Night"); S_.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.030, .036, .050, 1); bpy.ops.mesh.primitive_plane_add(size=400); bpy.context.object.name = "Ground"; g = material("Ground", (.020, .021, .025), .55); bpy.context.object.data.materials.append(g)
    for at, e, z, c in (((9, 14, 15), 9000, 5, (1, .95, .88)), ((-14, -14, 16), 16000, 6, (.80, .88, 1)), ((-16, 8, 8), 5200, 6, (.75, .84, 1)), ((16, -6, 4), 2600, 8, (1, .86, .72)))[:3 if far > 1 else 4]: l = bpy.data.lights.new("Light", "AREA"); l.energy = e * .62; l.size = z; l.color = c; q = bpy.data.objects.new("Light", l); q.visible_camera = False; S_.collection.objects.link(q); at = tuple(k_ * far for k_ in at); l.energy *= far ** 2; l.size *= far; l.spread = 2.0 if far > 1 else np.pi; q.location = at; q.rotation_euler = (V((0, 1, 4)) - V(at)).to_track_quat("-Z", "Y").to_euler()
    m = material("Person 1.75 m", (.16, .22, .32), .7)
    for loc, sc in (((0, 0, 1.62), (.10, .11, .13)), ((0, 0, 1.18), (.19, .12, .34)), ((-.09, 0, .45), (.075, .085, .46)), ((.09, 0, .45), (.075, .085, .46)), ((-.25, 0, 1.08), (.05, .06, .36)), ((.25, 0, 1.08), (.05, .06, .36))): bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=14, location=(3.4 + loc[0], 5.4, loc[2])); o = bpy.context.object; o.scale = sc; o.name = "Person"; o.data.materials.append(m)
    c = bpy.data.cameras.new("Camera"); c.lens = 34; o = bpy.data.objects.new("Camera", c); S_.collection.objects.link(o); S_.camera = o; o.location = (13.5, 19.5, 2.6); o.rotation_euler = (V((-.6, 1.0, 5.0)) - o.location).to_track_quat("-Z", "Y").to_euler(); S_.render.engine = "CYCLES"; S_.cycles.device = "CPU"; S_.cycles.use_denoising = True; S_.cycles.samples = 48; S_.cycles.preview_samples = 16; S_.view_settings.view_transform = "AgX"; S_.view_settings.look = "AgX - Medium High Contrast"; S_.render.resolution_x, S_.render.resolution_y = 1600, 1200
    for sc in bpy.data.screens:
        for ar in sc.areas:
            if ar.type == "VIEW_3D": ar.spaces[0].shading.type = "MATERIAL"
    [bpy.data.images.remove(i) for i in list(bpy.data.images) if "redDragon" in i.name]; bpy.ops.file.pack_all(); S_.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True); print("SAVED", os.path.getsize(OUT) // 1000000, "MB", flush=True)
if __name__ == "__main__":
    if sys.argv[1] == "build": build()
    else:
        bpy.ops.wm.open_mainfile(filepath=OUT); S_ = bpy.context.scene; k, spp = float(sys.argv[3]), int(sys.argv[4]); S_.cycles.samples = spp; S_.render.resolution_percentage = int(100 * k)
        CAM = dict(w=((13.5, 19.5, 2.6), (-.4, 1.6, 4.9), 34), f=((6.4, 15.0, 4.4), (.45, 5.6, 4.9), 44), t=((3.2, 15.5, 6.6), (1.4, 5.0, 6.2), 62), s=((26, 2, 4.5), (0, -2, 4.5), 34))
        for q in sys.argv[2].split(","):
            c, fr = q[0], int(q[1:]); at, to_, ln = CAM[c]; o = S_.camera; o.location = at; o.data.lens = ln; o.rotation_euler = (V(to_) - V(at)).to_track_quat("-Z", "Y").to_euler(); S_.frame_set(fr); S_.render.filepath = "/tmp/hr/%s.png" % q; bpy.ops.render.render(write_still=True); print("photo", q, flush=True)
