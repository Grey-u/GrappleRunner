"""
snapjaw.py  -  the Snapjaw: a false hook rock that bites the hook and holds it.   (alligator snapping turtle + giant clam + grey cliff stone)
How a player can tell: no moss, no warm glow, and a crooked seam all the way round.   How to beat it: cut your own rope, or cut the pale hinge cords at the back.
On its tongue sits a lure shaped like a good hooking ledge, the way a snapping turtle's tongue looks like a worm.
Run: python3 snapjaw.py <picture prefix> <size> <samples> [blend file]
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../Creatures/Engine"))
from outdoors import *
from skimage.measure import marching_cubes
R = A([.86, .98, .60]); HINGE = A([0, -.80, .02])                                           # half width, half length, half height (metres); where the jaws turn
g0 = np.random.default_rng(12); D_ = g0.normal(size=(64, 3)); D_[:, 2] *= .80; D_ /= np.linalg.norm(D_, axis=1, keepdims=True); K_ = g0.uniform(.80, 1.0, 64)
def seam(P):
    """The crooked line where the jaws meet: interlocking points, like a badly healed crack."""
    a = np.arctan2(P[:, 0] / R[0], P[:, 1] / R[1]); r = np.clip(np.hypot(P[:, 0] / R[0], P[:, 1] / R[1]), 0, 1.3); f = a * 11 / np.pi + .35 * np.sin(a * 3); tri = np.abs((f % 1) - .5) * 4 - 1; return .015 + .035 * np.sin(a * 2 + .5) + .060 * tri * ss(.55, .95, r) * ss(-.72, -.30, P[:, 1]) + .10 * ss(.2, 1., P[:, 1] / R[1]) * .5
def outer(P):
    """Broken cliff stone: a lump cut by many flat breaks, with thin beds of harder rock standing out and a few straight cracks."""
    q = P / R; e = np.linalg.norm(q, axis=1) - 1; Q = P @ TILT.T; w = .05 * noise(P, .55, 25, 2); bed = Q[:, 2] + w; k = np.floor(bed / .115); step = (np.modf(np.sin(k * 12.9898) * 43758.5)[0]) * .030; edge = np.abs(bed / .115 - k - .5) * 2; bedd = -step * .55 + .016 * ss(.80, 1., edge)
    pl = (q @ D_.T - K_[None] + .020 * noise(P, .8, 26, 2)[:, None]).max(1); d = np.maximum(e, pl) * .62 + bedd; d = d + .012 * noise(P, 1.7, 21, 3) + .006 * np.abs(noise(P, 5, 22, 3))
    for n_, o_, dp in ((unit((.9, .25, .3)), .22, .030), (unit((-.5, .8, .15)), .18, .026), (unit((.75, -.6, .35)), -.30, .028)): d = d + dp * np.exp(-((P @ n_ - o_ + .035 * noise(P, 1.1, 28, 2)) / .011) ** 2)
    return d
TILT = np.array(Matrix.Rotation(np.radians(13), 3, "X") @ Matrix.Rotation(np.radians(-9), 3, "Y"))
def inner(P): q = (P - A([0, .04, .0])) / (R * A([.74, .76, .66])); return np.maximum((np.linalg.norm(q, axis=1) - 1) * .45 + .010 * noise(P, 1.5, 31, 2), outer(P) + .10)      # the mouth, always leaving a thick wall of stone
def rim(a, depth, z=0.):
    """A point inside the stone wall at angle a, this deep under the surface."""
    d = A([np.sin(a), np.cos(a), 0]); t_ = np.linspace(.2, 1.3, 400)[:, None]; P = d * t_; P[:, 2] = seam(P) + z; k = np.argmax(outer(P) > -depth); return P[k]
def shell(top, step):
    lo, hi = -R * 1.12, R * 1.12; ax = [np.arange(a, b, step) for a, b in zip(lo, hi)]; G = np.stack(np.meshgrid(*ax, indexing="ij"), -1); sh = G.shape[:3]; P = G.reshape(-1, 3); out = np.empty(len(P), np.float32)
    for i in range(0, len(P), 400000): Q = P[i:i + 400000]; s_ = Q[:, 2] - seam(Q); out[i:i + 400000] = np.maximum(np.maximum(outer(Q), -inner(Q)), (.006 - s_) if top else (s_ + .006))
    v, f, _, _ = marching_cubes(out.reshape(sh), 0, spacing=(step,) * 3); v = v + lo; return smooth(v, f[:, ::-1], 1), f[:, ::-1]
def tooth(g, base, d, L, w):
    """A stone tooth: chipped, slightly hooked, thicker at the root."""
    d = unit(d); s_ = unit(np.cross(d, (0, 0, 1.)) + 1e-4); t = np.linspace(0, 1, 11); c = A(base) - d * L * .22 + d[None] * (t * L * 1.22)[:, None] + A([0, -.16 * L, 0]) * (t ** 2)[:, None]; r = w * (1 - t) ** .72 * (1 + .10 * np.sin(t * 17 + g.uniform(0, 6))) + w * .03; v, f = tube(c, r, 9, g.uniform(.65, .9)); v = v + g.normal(0, w * .035, v.shape); return v, f
def build(step=.0125):
    g = np.random.default_rng(3); top, low = [], []; stone = mat("Stone", rough=.93, attr="Col", bump=1., scale=48, spec=.25); flesh = mat("Mouth", rough=.20, attr="Col", bump=.35, scale=40, sss=.35, coat=.7); toothm = mat("Tooth", rough=.45, attr="Col", bump=.6, scale=70)
    for is_top, L in ((True, top), (False, low)):
        v, f = shell(is_top, step); N = vnorm(v, f); ins = ss(.030, .008, np.abs(inner(v))) * ss(.0, .030, -outer(v) - .035); n1, n2, n3 = noise(v, .7, 41), noise(v, 2.6, 42), noise(v, 9, 43); c = mixc((.062, .058, .053), (.165, .155, .140), np.clip(.5 + .35 * n1 + .30 * n2 + .25 * n3, 0, 1)); bd = (v @ TILT.T)[:, 2] + .05 * noise(v, .55, 25, 2); lay = np.sin(np.floor(bd / .115) * 7.3) + .35 * np.sin(bd * 210); c = mixc(c, (.150, .110, .075), ss(.2, 1.1, lay + .4 * n2) * .50); c = mixc(c, (.030, .028, .026), ss(.25, .9, noise(v * (1, 1, .25), 2.2, 47)) * ss(.6, 0, N[:, 2]) * .5); c = c * (1 + .25 * noise(v, 26, 48, 2))[:, None]; lic = ss(.74, .84, noise(v, 2.6, 44, 3)) * (N[:, 2] > -.1); c = mixc(c, (.27, .28, .24), lic * .6); c = mixc(c, (.045, .040, .038), ss(.035, .0, np.abs(v[:, 2] - seam(v))) * .75)
        w = np.minimum(ins, 1); fold = .5 + .5 * np.sin(np.arctan2(v[:, 0], v[:, 1] + .5) * 26 + 2 * noise(v, 1.2, 45)); fl = mixc((.125, .030, .040), (.34, .105, .115), np.clip(fold * .7 + .3 * n2, 0, 1)); fl = mixc(fl, (.030, .008, .014), ss(-.1, -.75, v[:, 1])); isf = w > .5; ff = isf[f].all(1); v = v + N * (np.where(isf, (fold - .5) * .016, 0))[:, None]
        for sel, m, cc, nm in ((~ff, stone, c, "Rock"), (ff, flesh, fl, "Flesh")): fs = f[sel]; us = np.unique(fs); re = np.full(len(v), -1); re[us] = np.arange(len(us)); L.append(add(nm + (" top" if is_top else " bottom"), v[us], re[fs], m, cc[us]))
        T_ = []; Cc = []
        for row, (sc, Lg, n) in enumerate(((.050, .150, 23), (.125, .090, 19))):
            for k in range(n):
                a = np.pi * (-.80 + 1.60 * (k + (.5 if is_top else 0)) / n) + g.normal(0, .025); p = rim(a, sc, .010 if is_top else -.010); sz = Lg * g.uniform(.65, 1.25) * (1.35 if abs(a) < .55 and row == 0 else 1); d = A([-.10 * np.sin(a), -.12 * np.cos(a), -1. if is_top else 1.]); 
                for _ in range(14):                                                         # when the mouth is shut every tooth must be hidden inside the stone
                    if outer((p + unit(d) * sz * 1.06)[None])[0] < -.028: break
                    sz *= .90; d = d + A([-.07 * np.sin(a), -.07 * np.cos(a), 0])
                tv, tf = tooth(g, p, d, sz, max(sz, .07) * .25); T_.append((tv, tf)); h = np.r_[np.repeat(np.linspace(0, 1, 11), 9), 0, 1]; Cc.append(mixc(mixc((.050, .034, .024), (.235, .200, .155), ss(.05, .6, h)), (.40, .37, .31), ss(.7, 1, h)) * g.uniform(.75, 1.1))
        tv, tf = join(T_); L.append(add("Teeth " + ("top" if is_top else "bottom"), tv, tf, toothm, np.clip(np.concatenate(Cc) * (1 + .18 * noise(tv, 14, 51))[:, None], 0, 1)))
    # the tongue and its lure: a fake ledge with a hook-sized ring in it
    c = Clay(); c.pill("t", (0, -.38, -.22), (0, -.08, -.21), .11, .13, .05, (1, 0, 0), 1.35, mirror=0); c.pill("t", (0, -.08, -.21), (0, .40, -.17), .13, .085, .05, (1, 0, 0), 1.4, mirror=0); c.pill("t", (0, .18, -.16), (0, .20, -.03), .070, .050, .06, mirror=0); rg_ = np.linspace(0, 2 * np.pi, 15)
    for i in range(14): c.pill("t", (np.sin(rg_[i]) * .105, .20, .070 - np.cos(rg_[i]) * .085), (np.sin(rg_[i + 1]) * .105, .20, .070 - np.cos(rg_[i + 1]) * .085), .034, .034, .02, mirror=0)
    v, f = c.skin((-.45, -.95, -.62), (.45, .70, .30), .011); N = vnorm(v, f); N *= np.sign((N * c.normal(v)).sum(1).mean()); pit = noise(v, 6, 61, 2); v = v + N * (.007 * pit)[:, None]; lure = ss(-.10, -.02, v[:, 2]) * (np.abs(v[:, 1] - .20) < .12); cc = mixc((.20, .050, .060), (.42, .150, .150), np.clip(.5 + .5 * pit, 0, 1)); cc = mixc(cc, mixc((.20, .19, .175), (.33, .32, .29), np.clip(.5 + .5 * noise(v, 4, 62), 0, 1)), lure); low.append(add("Tongue and lure", v, f, flesh, cc))
    # eyes: two small wet slits high on the upper jaw, under stone lids
    for sd in (-1, 1):
        d = unit((sd * .62, .72, .36)); t_ = np.linspace(.3, 1.4, 400)[:, None]; e = (d * t_)[np.argmax(outer(d * t_) > -.012)]; fw = unit(d + A([0, .35, .05])); p, f, th, ph = ball_mesh(e, .043, fw); x, y = np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph); ir = mixc((.36, .33, .14), (.10, .09, .05), ss(.25, .8, th)) * (.7 + .3 * np.sin(ph * 31) * np.sin(ph * 11))[:, None]; ir = mixc(ir, (.003,) * 3, ss(.17, .13, np.hypot(x * 2.6, y * .55))); ir = mixc(ir, (.03, .02, .018), ss(.75, .85, th)); top.append(add("Eye", p, f, mat("Eye", rough=.12, attr="Col", coat=1.), ir)); s1 = unit(np.cross(fw, (0, 0, 1))); up = np.cross(s1, fw)
        for k, off in ((1, .030), (-1, -.030)):
            c = Clay(); a_, b_ = e - s1 * .070 + up * off * .55 + fw * .010, e + s1 * .070 + up * off * .55 + fw * .010; m_ = e + up * off * 1.15 + fw * .030; c.pill("l", a_, m_, .017, .025, .02, mirror=0); c.pill("l", m_, b_, .025, .017, .02, mirror=0); v, f = c.skin(e - .16, e + .16, .008); v = v + .006 * noise(v, 7, 71)[:, None]; top.append(add("Eye lid", v, f, stone, mixc((.055, .052, .048), (.150, .142, .128), np.clip(.5 + .5 * noise(v, 6, 72), 0, 1))))
    # hinge cords at the back: the weak point
    H = []
    for i in range(9): x = (i - 4) * .105 + g.normal(0, .012); H.append((x, g.uniform(.024, .038)))
    # stone-crusted feet gripping the ledge
    c = Clay()
    FT = ((.50, .52), (.56, -.40))
    for sx, sy in FT:
        c.pill("f", (sx * .7, sy * .8, -.36), (sx, sy, -.47), .16, .125, .05); c.pill("f", (sx, sy, -.47), (sx * 1.16, sy * 1.10, -.565), .120, .075, .04)
        for t in (-1, 0, 1): c.pill("f", (sx * 1.14, sy * 1.08 + t * .045, -.575), (sx * 1.14 + .085, sy * 1.08 + t * .095, -.605), .040, .028, .02)
    v, f = c.skin((-1.35, -1., -.72), (1.35, 1.05, -.08), .0125); N = vnorm(v, f); N *= np.sign((N * c.normal(v)).sum(1).mean()); pl = np.abs(noise(v, 2.4, 81, 2)); v = v + N * (.022 * ss(.0, .25, pl) + .006 * noise(v, 7, 82))[:, None]; cc = mixc((.028, .026, .024), (.115, .108, .098), ss(.02, .25, pl)); low.append(add("Feet", v, f, stone, cc)); cl = []
    for sx, sy in FT:
        for sd in (-1, 1):
            for t in (-1, 0, 1): b_ = A([sd * (sx * 1.14 + .085), sy * 1.08 + t * .095, -.600]); cl.append(tube(spline([b_, b_ + A([sd * .050, t * .015, .012]), b_ + A([sd * .095, t * .028, -.030])], 9), np.linspace(.022, .002, 9), 8))
    cv, cf = join(cl); low.append(add("Claws", cv, cf, toothm, mixc((.05, .045, .04), (.30, .27, .22), np.clip(.5 + .5 * noise(cv, 9, 83), 0, 1))))
    piv = bpy.data.objects.new("Upper jaw (turn X to open)", None); bpy.context.scene.collection.objects.link(piv); piv.location = HINGE; piv.empty_display_size = .3; body = bpy.data.objects.new("Snapjaw", None); bpy.context.scene.collection.objects.link(body); piv.parent = body
    for o in top: o.parent = piv; o.matrix_parent_inverse = Matrix.Translation(-V(HINGE))
    for o in low: o.parent = body
    # cords: each end hooked to one jaw, so they stretch when it opens
    sm = mat("Hinge cord", rough=.30, attr="Col", sss=.4, coat=.5); L = []
    for x, r in H: t = np.linspace(0, 1, 15); s_ = np.linspace(-1.4, 0, 500); fnd = lambda z: s_[np.argmax(outer(np.c_[0 * s_ + x, s_, 0 * s_ + z]) < -.02)]; y0_, y1_ = fnd(-.15), fnd(.19); L.append(tube(np.c_[x + .02 * np.sin(t * 5 + x * 9), y0_ + (y1_ - y0_) * t - .11 * np.sin(np.pi * t), -.15 + .34 * t], r * (1.35 - .55 * np.sin(np.pi * t)), 10))
    v, f = join(L); o = add("Hinge cords (cut here)", v, f, sm, mixc((.62, .50, .40), (.40, .17, .14), np.clip(.5 + .5 * noise(v * (1, 1, .15), 9, 91), 0, 1))); o.parent = body; a, b_ = o.vertex_groups.new(name="up"), None; w = ss(-.10, .12, v[:, 2])
    for q in np.unique(np.round(w, 2)): a.add(np.where(np.round(w, 2) == q)[0].tolist(), float(q), "REPLACE")
    m = o.modifiers.new("Stretch", "HOOK"); m.object = piv; m.vertex_group = "up"; m.matrix_inverse = Matrix.Translation(-V(HINGE)); return body, piv
def moves(body, piv):
    """1-40 waits, looking like rock.  41-60 breathes open a crack.  61-78 gapes and shows the lure.  120-123 snaps.  124-150 shakes the hook.  180 shut and still."""
    for fr, a in ((1, 0), (40, 0), (52, 3), (60, 2), (78, 40), (100, 37), (116, 42), (120, 0), (122, 4), (124, 0), (180, 0)): piv.rotation_euler = (np.radians(a), 0, 0); piv.keyframe_insert("rotation_euler", frame=fr)
    for fr in range(1, 181, 2): t = ss(122, 126, fr) * (1 - ss(146, 158, fr)); body.rotation_euler = (np.radians(2.0 * np.sin(fr * .9) * t), np.radians(3.5 * np.sin(fr * 1.5) * t), np.radians(5 * np.sin(fr * 1.15) * t)); body.keyframe_insert("rotation_euler", frame=fr)
    for fr, z_ in ((1, .20), (44, .20), (66, .60), (78, .62), (160, .62), (180, .20)): body.location = (0, 0, z_); body.keyframe_insert("location", frame=fr)                      # waits half buried, rises to bite
    S = bpy.context.scene; S.render.fps = 30; S.frame_start, S.frame_end = 1, 180
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); bpy.ops.wm.read_factory_settings(use_empty=True); body, piv = build(.0125 if z < .9 else .0095); moves(body, piv); lite = len(sys.argv) > 4; set_outdoors(seed=9, sun=(50, 35), grass=15000, litter=13000, lite=lite); size = (int(1200 * z), int(900 * z)); S = bpy.context.scene
    if lite: ready(); S.frame_set(78); bpy.ops.wm.save_as_mainfile(filepath=sys.argv[4], compress=True); sys.exit()
    S.frame_set(1); photo(out + "_shut.png", (2.9, 4.1, 1.5), (0, .05, .62), 50, size, spp, 2.8); S.frame_set(78); photo(out + "_open.png", (1.75, 4.4, 1.25), (0, .1, .80), 50, size, spp, 2.8, (.1, .8, .8)); photo(out + "_back.png", (2.3, -4.0, 1.5), (0, -.2, .75), 50, size, spp, 2.8, (0, -.8, .7))
