"""
attacks.py  -  the 12 attacks Halfsong uses when he chases you in the endless run
================================================================================
HOW TO READ THIS FILE
  He is laid along a curved line, like a ribbon (see flight.py). Here the line is described by two angles at every point
  along him: YAW (turned to the side) and PITCH (turned up or down). Bend the front part and his neck moves, bend the back
  part and his tail moves. Because we only bend, he can never stretch.
  Every attack has the same three beats, so a player can learn them:
      TELL   he winds up, and you can see WHICH part is coming     (about 1 second)
      HIT    that part comes at you. Cut or shoot it NOW
      REST   he swings back into normal flying
  w = how far he is wound up (0..1), h = how far he has struck (0..1). side = +1 when you are on his right, -1 on his left.
  s = metres along him: +12 is his nose, 0 his shoulders, -39 the bell at the end of his tail.
Run:  python3 attacks.py <Halfsong_VR.blend> <output folder> [only,these,names]
Makes one FBX for each attack, attacks.json (where you are when each one lands) and pictures to check them by.
"""
import bpy, os, sys, json, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H]
from mathutils import Matrix, Vector as V
import flight as F
SRC, OUT = sys.argv[1], sys.argv[2].rstrip("/") + "/"; ONLY = sys.argv[3].split(",") if len(sys.argv) > 3 and sys.argv[3] else None
os.makedirs(OUT, exist_ok=True); A, sm, FPS, HIGH = np.array, F.sm, 24, 60.       # HIGH: worked out far above the ground, so flight.py doesn't think he is landing
GAP = 3.0                                                                              # metres, before the game makes him smaller
ramp = lambda s, a, b: sm((np.asarray(s, float) - a) / (b - a))                       # 0 before a, 1 after b, smooth in between
N1, N2 = (lambda s: ramp(s, 0, 7)), (lambda s: ramp(s, 6, 12))                         # lower neck, upper neck
T1, T2 = (lambda s: ramp(-np.asarray(s, float), 6, 26)), (lambda s: ramp(-np.asarray(s, float), 20, 39))      # first half of the tail, second half
REAR = lambda s: ramp(s, -16, -1)                                                       # the front of his body, for rearing up

class Line:
    """The curve he lies on at one moment. yaw and pit are functions of s, in degrees; off moves all of him."""
    def __init__(o, D, yaw, pit, roll, off):
        g = np.linspace(-60, 30, 1801); y, p, r = np.radians(yaw(g)), np.radians(pit(g)), np.radians(roll(g)); d = np.stack([np.sin(y) * np.cos(p), np.cos(y) * np.cos(p), np.sin(p)], 1)
        x = np.cumsum(d, 0) * (g[1] - g[0]); x -= x[1200]; x += A([0, D.CY, HIGH]) + A(off, float)
        side = np.stack([np.cos(y), -np.sin(y), 0 * y], 1); up = np.cross(side, d); up = up * np.cos(r)[:, None] + side * np.sin(r)[:, None]; o.g, o.x, o.u = g, x, up
    def where(o, s): s = np.atleast_1d(np.asarray(s, float)); return np.stack([np.interp(s, o.g, o.x[:, k]) for k in range(3)], 1)
    def up(o, s): s = np.atleast_1d(np.asarray(s, float)); return np.stack([np.interp(s, o.g, o.u[:, k]) for k in range(3)], 1)

def arm(D, sd, x=0, y=0, z=0, elbow=0, wrist=0, amount=1.):
    """Move one arm. x = swing forwards, y = lift out to the side, z = sweep it round forwards. sd = +1 his right arm."""
    n = ".R" if sd > 0 else ".L"; a = amount; D.turn("upperArm" + n, x * a, -sd * y * a, sd * z * a); D.turn("forearm" + n, elbow * a); D.turn("hand" + n, wrist * a)

# ------------------------------------------------------------------------------------------------ the twelve
# Each one returns: yaw, pitch, roll (functions of s), how far he moves (x, y, z), the dials for flight.py, and optional arms.
# hit = the part that strikes: its joint name. secs = (tell, strike, rest).
def bite_side(w, h, t, q):    # the neck draws back in an S, then the head snaps sideways
    return (lambda s: q * (w * (-62 * N1(s) + 100 * N2(s)) + h * (58 * N1(s) + 34 * N2(s)))), (lambda s: 10 * w * N1(s)), (lambda s: 0 * s - q * 14 * w), (-q * 1.5 * w + q * 1.5 * h, 0, 0), dict(jaw=3 + 34 * max(w, 0) + 30 * h * (1 - h) * 2), None
def bite_below(w, h, t, q):   # he sinks out of sight under you, then comes up like a shark
    return (lambda s: q * 12 * (w + h) * N1(s)), (lambda s: w * (-42 * N1(s) + 62 * N2(s)) + h * (62 * N1(s) + 16 * N2(s)) + 14 * h * REAR(s)), (lambda s: 0 * s), (0, 0, -5 * w + 1 * h), dict(jaw=3 + 36 * w + 20 * h * (1 - h) * 4, fold=.35 * w), None
def bite_above(w, h, t, q):   # the neck rises like a swan, then drops
    return (lambda s: q * 14 * (w + h) * N1(s)), (lambda s: w * (78 * N1(s) - 104 * N2(s) + 10 * REAR(s)) + h * (20 * REAR(s) - 34 * N1(s) - 48 * N2(s))), (lambda s: 0 * s), (0, 0, 1.5 * w + 2 * h), dict(jaw=3 + 34 * w + 18 * h * (1 - h) * 4), None
def claw_rake(w, h, t, q):    # leans away, one arm out wide and back, then rakes forwards
    return (lambda s: -q * 24 * w * N1(s) + q * 10 * h * N1(s)), (lambda s: 14 * w * REAR(s)), (lambda s: REAR(s) * q * (-34 * w + 24 * h)), (-q * 1.2 * w + q * 1.2 * h, 0, 0), dict(jaw=12 * w + 20 * h, lift=10 * w), lambda D: arm(D, q, 0, 92 * max(w, h), -62 * w + 66 * h, 22 * w + 6 * h, -30 * w + 38 * h)
def claw_slam(w, h, t, q):    # rears up with both arms over his head, then brings them down
    return (lambda s: 0 * s), (lambda s: 52 * w * REAR(s) - 46 * w * N2(s) - 12 * h * REAR(s) + 24 * h * N1(s)), (lambda s: 0 * s), (0, -1 * w + 2 * h, 1.5 * w), dict(jaw=10 * w + 26 * h, flap=.9 * w + .3, lift=16 * w), lambda D: [arm(D, k, 168 * w + 62 * h, 16 * w + 6 * h, 0, 34 * w + 8 * h, -46 * w + 34 * h) for k in (1, -1)]
def horn_scythe(w, h, t, q):  # head low and tipped over, then the horns sweep through like a scythe
    return (lambda s: q * (-58 * w + 76 * h) * (N1(s) * .7 + N2(s) * .5)), (lambda s: -24 * w * N1(s) + 16 * w * N2(s) + 12 * h * N1(s)), (lambda s: q * 26 * (h - w) * N1(s)), (-q * 1.0 * w + q * 1.5 * h, 0, 0), dict(jaw=2, nod=-44 * max(w, h), tilt=q * 46 * (h - .5 * w)), None
def tail_whip(w, h, t, q):    # flies ahead of you, curls his tail away, then it cracks round
    return (lambda s: q * (w * (46 * T1(s) + 62 * T2(s)) - h * (40 * T1(s) + 52 * T2(s)))), (lambda s: -8 * w * T1(s)), (lambda s: -q * 12 * w + q * 12 * h + 0 * s), (0, 0, 0), dict(jaw=6 * w, fast=.2), None
def bell_hammer(w, h, t, q):  # the tail rises over his own back like a scorpion's, and the bell comes down
    return (lambda s: q * 9 * (w + h) * T1(s)), (lambda s: -w * (96 * T1(s) + 34 * T2(s)) - h * (112 * T1(s) + 112 * T2(s))), (lambda s: 0 * s), (0, 0, -1.5 * w - 1.5 * h), dict(jaw=8 * w + 18 * h, fast=.1), None
def wing_slash(w, h, t, q):   # rolls one wing up high like an axe, then rolls it down through the air beside him
    return (lambda s: -q * 10 * w * N1(s)), (lambda s: 6 * w * REAR(s)), (lambda s: q * (-74 * w + 38 * h) * ramp(s, -34, -8)), (-q * 1.5 * w + q * 1.0 * h, 0, 0), dict(jaw=6 * w + 14 * h, flap=.1, lift=26 * w - 14 * h, tuck=.6 * (w + h), paddle=max(0., 1 - w - h)), None
def roar_blast(w, h, t, q):   # breathes in with his neck drawn back, then the half song comes out as one blast
    k = np.sin(t * 75) * h; return (lambda s: q * (-14 * w * N1(s) + 30 * w * N2(s) + 14 * h * N1(s) + 12 * h * N2(s) + 1.6 * k * N2(s))), (lambda s: w * (44 * N1(s) - 60 * N2(s)) + h * (6 * N1(s) + 1.3 * k * N2(s))), (lambda s: 0 * s), (0, -1.5 * w + 1.5 * h, 0), dict(jaw=5 * w + 39 * h, lift=22 * h, flap=.2, nod=5 * h), None
def coil_trap(w, h, t, q):    # his whole body swings round you in a ring, and the ring tightens
    K = q * (5.2 * w + 8.6 * h); return (lambda s: K * (np.clip(s, -40, 12) + 14)), (lambda s: -9 * (w + h) + 0 * s), (lambda s: q * 22 * (w + h) + 0 * s), (0, 0, 0), dict(jaw=6 * w + 24 * h, fold=.96 * min(1., 2.2 * (w + h)), tuck=.8 * (w + h), paddle=max(0., 1 - w - h)), None
def cork_drill(w, h, t, q):   # winds up like a spring, then spins straight past you, jaws first
    b = lambda s: np.asarray(s, float) * .30 - t * 7.5 * q; a = 30 * w + 16 * h; return (lambda s: a * np.sin(b(s)) * ramp(-np.asarray(s, float), -12, 2)), (lambda s: a * np.cos(b(s)) * ramp(-np.asarray(s, float), -12, 2)), (lambda s: -q * 360 * (sm(h * .5) + .0) + 0 * s), (0, -4 * w + 5 * h, 0), dict(jaw=4 + 30 * h, fold=.95 * (w + h), tuck=(w + h), paddle=max(0., 1 - w - h)), None
#        name          movement      side joint            tell strike rest   where you are, seen from the part that hits (metres: right, ahead, up)
ALL = [("SideBite",    bite_side,    1, "head",            (.95, .20, 1.0), (2.6, .6, 0)),
       ("RisingBite",  bite_below,  -1, "head",            (1.05, .24, 1.0), (-.6, 1.2, 2.6)),
       ("DropBite",    bite_above,   1, "head",            (1.05, .22, 1.0), (.6, 1.4, -2.4)),
       ("ClawRake",    claw_rake,   -1, "hand.L",          (.90, .24, .95), (-2.4, .6, -.4)),
       ("ClawSlam",    claw_slam,    1, "hand.R",          (1.10, .24, 1.1), (.4, 1.6, -2.2)),
       ("HornScythe",  horn_scythe, -1, "head",            (.95, .26, 1.0), (-2.6, .8, -.3)),
       ("TailWhip",    tail_whip,    1, "bell",            (1.05, .28, 1.1), (2.4, -1.4, 0)),
       ("BellHammer",  bell_hammer, -1, "bell",            (1.25, .30, 1.2), (-.8, 1.2, -2.6)),
       ("WingSlash",   wing_slash,   1, "wingThumb2.R",    (.95, .26, 1.0), (1.6, .2, -2.2)),
       ("RoarBlast",   roar_blast,  -1, "head",            (1.15, .30, 1.2), (-1.5, 5.5, 0)),
       ("CoilTrap",    coil_trap,    1, "bell",            (1.20, .45, 1.2), None),
       ("CorkDrill",   cork_drill,  -1, "head",            (1.10, .30, 1.1), (-3.2, 1.0, 0))]

def curves(f, secs):
    """w and h at this frame. The strike is fast at the start and stops hard; the rest is slow."""
    a, b, c = secs; t = f / FPS; w = sm(t / (a * .72)); k = np.clip((t - a) / b, 0, 1) ** 1.6; w = float(w * (1 - k)); h = float(k * (1 - sm((t - a - b - .16) / (c - .20)))); return w, h

def main():
    bpy.ops.wm.open_mainfile(filepath=SRC); S = bpy.context.scene; S.render.fps = FPS; rig, body = bpy.data.objects["Halfsong_skeleton"], bpy.data.objects["SK_Halfsong"]
    D = F.Dragon(rig); F.o_n = D.fs[-1]; facts = []
    for name, fn, q, joint, secs, you in ALL:
        if ONLY and name not in ONLY: continue
        n = int(round(sum(secs) * FPS)); hit = int(round((secs[0] + secs[1]) * FPS)); act = F.action(D, "A_Halfsong_" + name); D.T = 0.
        for fr in range(-18, n + 1):                                     # 18 warm-up frames, so whiskers and mane are already moving
            t = fr / FPS; w, h = curves(max(fr, 0), secs); yaw, pit, roll, off, dial, arms = fn(w, h, t, q); calm = 1 - .75 * max(w, h); k = 2 * np.pi
            # the same swimming wave as A_Halfsong_Swim, turned into angles, so the game can slide from one into the other
            sw = lambda s: np.degrees(1.5 * k / 22 * -np.cos(k * ((12 - s) / 22 - t * .6))) * np.interp(12 - s, [0, 10, 48], [.35, .8, 1.25]) * calm
            sv = lambda s: np.degrees(1.25 * k / 22 * -np.cos(k * ((12 - s) / 22 - t * .6) + 1.6)) * np.interp(12 - s, [0, 10, 48], [.3, .8, 1.1]) * calm
            L = Line(D, lambda s: yaw(s) + sw(s), lambda s: pit(s) + sv(s), roll, off); st = dict(paddle=1 - .6 * max(w, h), fold=0., flap=.55 * calm, wingrate=1., fast=1, jaw=.8, lead=.15); st.update(dial)
            D.pose(L.where, L.up, t, 1 / FPS, st)
            if arms and max(w, h) > .001:
                m = max(w, h); base = {b + s_: D.pb[b + s_].rotation_quaternion.copy() for b in ("upperArm", "forearm", "hand") for s_ in (".L", ".R")}; arms(D)
                for b, r in base.items(): D.pb[b].rotation_quaternion = r.slerp(D.pb[b].rotation_quaternion, min(1., m * 1.6))
            og = D.pb["Origin"]; og.location = og.location + D.Mi["Origin"] @ V((0, 0, 3.5 - HIGH))
            if fr >= 0: D.key(fr + 1)
        act.use_frame_range = True; act.frame_start, act.frame_end = 1, n + 1; S.frame_start, S.frame_end = 1, n + 1
        S.frame_set(hit + 1); bpy.context.view_layer.update(); at = lambda b: A(rig.matrix_world @ rig.pose.bones[b].tail)
        if you is None: pts = A([at("back%02d" % i) for i in range(1, 54)] + [at("neck%02d" % i) for i in range(1, 23)]); stand = pts.mean(0)
        else: stand = at(joint) + A(you)
        # VR comfort: no part of him may ever come nearer to your head than GAP. Step away from whatever is nearest until that is true.
        names = [x.name for x in rig.data.bones if x.name.startswith(("neck", "back", "head", "bell", "hand", "wing", "foot", "jaw"))]; film_ = []
        for f in range(1, n + 2): S.frame_set(f); film_.append([at(b) for b in names])
        film_ = A(film_)
        for _ in range(4000):
            d = np.linalg.norm(film_ - stand, axis=2); i = np.unravel_index(d.argmin(), d.shape)
            if d[i] >= GAP: break
            stand = stand + (stand - film_[i]) / (d[i] + 1e-6) * .03
        close = [(round(float(d[i]), 2), int(i[0]) + 1, names[i[1]])]; j = names.index(joint); S.frame_set(hit + 1); gap_hit = round(float(np.linalg.norm(A(rig.matrix_world @ rig.pose.bones[joint].head) - stand)), 2)      # from where that joint starts: the only thing Unreal can tell us
        facts.append(dict(name=name, side=q, joint=joint, tell=secs[0], hit=round(hit / FPS, 3), length=round(n / FPS, 3), stand=[round(float(x), 2) for x in stand], nearest=min(close), at_hit=gap_hit, frames=n + 1)); print("ATTACK", facts[-1], flush=True)
        if "nofbx" not in os.environ.get("HS", ""):
            nm, rig.name = rig.name, "Armature"; bpy.ops.object.select_all(action="DESELECT"); rig.select_set(True); bpy.context.view_layer.objects.active = rig
            bpy.ops.export_scene.fbx(filepath=OUT + "A_Halfsong_%s.fbx" % name, use_selection=True, object_types={"ARMATURE"}, add_leaf_bones=False, mesh_smooth_type="FACE", bake_anim=True, bake_anim_use_all_actions=False, bake_anim_use_nla_strips=False, bake_anim_force_startend_keying=True, bake_anim_step=1, bake_anim_simplify_factor=0, axis_forward="-Z", axis_up="Y", apply_unit_scale=True, use_armature_deform_only=False, path_mode="STRIP")      # the same settings as export_game.py; rig.name = nm
        if "nopic" not in os.environ.get("HS", ""): pictures(S, body, name, secs, hit, n, A(stand), q)
    json.dump(facts, open(OUT + "attacks%s.json" % ("_some" if ONLY else ""), "w"), indent=1)

def pictures(S, body, name, secs, hit, n, stand, q):
    """Four small pictures of each attack: halfway through the tell, wound up, the hit, and after it. The red ball is you."""
    if "Look" not in bpy.data.objects:
        for o in S.objects: o.hide_render = o.name not in (body.name,)
        w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.30, .42, .60, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .8
        l = bpy.data.lights.new("Sun2", "SUN"); l.energy = 3.5; o = bpy.data.objects.new("Sun2", l); S.collection.objects.link(o); o.rotation_euler = (.6, .35, .5); c = bpy.data.objects.new("Look", bpy.data.cameras.new("Look")); S.collection.objects.link(c); c.data.lens = 35; c.data.clip_end = 400
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.9); b = bpy.context.object; b.name = "You"; m = bpy.data.materials.new("You"); m.use_nodes = True; m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (.9, .05, .02, 1); b.data.materials.append(m)
        S.render.engine = "CYCLES"; S.cycles.samples = 6; S.cycles.use_denoising = True; S.cycles.max_bounces = 2; S.render.resolution_x, S.render.resolution_y, S.render.resolution_percentage = 480, 300, 100; S.render.use_compositing = S.render.use_sequencer = False
    S.camera = c = bpy.data.objects["Look"]; bpy.data.objects["You"].location = stand; a = A([q * 15., 15., 7.]); c.location = stand + a; c.rotation_euler = V(-a + A([0, -7, 0])).to_track_quat("-Z", "Y").to_euler()
    for i, f in enumerate((int(secs[0] * FPS * .45), int(secs[0] * FPS) - 1, hit, hit + int(secs[2] * FPS * .5))): S.frame_set(f + 1); S.render.filepath = OUT + "%s_%d.png" % (name, i); bpy.ops.render.render(write_still=True)
if __name__ == "__main__": main()
