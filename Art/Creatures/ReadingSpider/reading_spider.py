"""
reading_spider.py  -  the Reading spider (floors 3 and 5): baboon spider + leafcutter ant. A guide, about 1.9 m from toe to toe.
It lives in a burrow with leaves laid at the door. At night it cuts new leaves, carries them home upright like a sail, and moves the others around. People read the pattern.
Spider: eight thick velvet legs, dark foot pads, a cluster of small eyes, a soft furry body. Ant: the polished spiny back, the toothed jaws that cut sideways, the elbowed feelers.
The markings on its body are the veins of a leaf. The leaf pattern on the ground is made up for this game: it does not copy any real reading or its signs.
Metres. y = forwards, z = up.   Run: python3 reading_spider.py <picture or blend> <size> <samples>
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../CopalAnt")); from copal_ant import *
LEG = {"1": ((.105, .300, .300), (.265, .560, .590), (.385, .860, .165), (.420, 1.010, .030)), "2": ((.140, .215, .300), (.430, .350, .570), (.700, .470, .150), (.830, .520, .030)), "3": ((.140, .115, .300), (.420, .020, .550), (.680, -.130, .150), (.805, -.190, .030)), "4": ((.105, .035, .300), (.290, -.250, .610), (.430, -.640, .165), (.480, -.800, .030))}
PALP = ((.075, .375, .280), (.165, .530, .420), (.205, .660, .200), (.215, .735, .075))
FAWN, DARK, CREAM = A([.215, .128, .062]), A([.030, .020, .014]), A([.56, .42, .25])
def limb(pts, sg, k, seed):
    """One leg. Upper = the thigh. Lower = knee, shin, and the two foot joints, each a little sausage with a pale ring where it bends."""
    h, n_, a, t = (A(p) * (sg, 1, 1) for p in pts); d = unit(n_ - h); up = A([0, 0, 1.]); m = 48; out = []
    def part(X, s, r, base): v, f = tube(X, r, m); return v, f, np.r_[np.repeat(s, m), 0, 1], base
    s = np.linspace(0, 1, 120); X = h + (n_ - h) * s[:, None] + up * (.030 * np.sin(np.pi * s))[:, None] * k; U = [part(X, s, k * np.interp(s, [0, .04, .10, .16, .20, .30, .6, .9, .97, 1], [.030, .044, .046, .038, .042, .053, .055, .044, .035, .014]), "thigh")]
    kn = n_ + (a - n_) * .24 + unit(n_ - h) * .022 * k + up * .012; mt = a; L = []
    for p, q, r0, r1, nm in ((n_, kn, .041, .046, "knee"), (kn, mt, .046, .036, "shin"), (mt, mt + (t - mt) * .52, .031, .028, "foot"), (mt + (t - mt) * .52, t, .029, .033, "toe")):
        q_ = 110 if nm == "shin" else 60; s = np.linspace(0, 1, q_); bow = unit(np.cross(q - p, np.cross(up, q - p))); X = p - (q - p) * .05 + (q - p) * 1.06 * s[:, None] + bow * (.010 * np.sin(np.pi * s))[:, None] * k * (nm in ("shin", "knee")); L.append(part(X, s, k * np.interp(s, [0, .05, .16, .5, .84, .95, 1], [.012, r0 * .82, r0, (r0 + r1) / 2 * 1.06, r1, r1 * .86, .012 if nm != "toe" else .020]), nm))
    return U, L
def dress(v, f, s, nm, seed):
    """Skin under the fur: what colour each place is. Returns colour."""
    n1, n2 = noise(v, 3.5, seed, 4), noise(v, 14, seed + 1, 3); c = mixc(FAWN * .62, FAWN * 1.15, np.clip(.5 + .5 * n1 + .25 * n2, 0, 1)); N = vnorm(v, f)
    if nm in ("thigh", "knee", "shin"): c = mixc(c, DARK * 1.6, ss(.1, -.7, N[:, 2]) * .75); st = np.exp(-((np.abs(N @ unit(np.cross((v[-1] - v[-2]), (0, 0, 1.)))) - .30) / .07) ** 2) * ss(.1, .5, N[:, 2]) * ss(.08, .2, s) * ss(.95, .8, s); c = mixc(c, CREAM * .8, st * (.75 if nm != "thigh" else .35))      # two pale bare stripes, as on a real one
    if nm in ("foot", "toe"): c = mixc(c, DARK, (.35 + .65 * ss(.0, 1., s)) if nm == "toe" else .30)
    return np.clip(mixc(c, CREAM, np.exp(-((s - .955) / .030) ** 2) * (nm != "toe") * (.45 if nm == "thigh" else .85)), 0, 1)
def back():
    """The ant's half: polished red-brown armour with grooves running out from the middle like spokes, and paired spines."""
    C = Clay(); C.ball("b", (0, .17, .335), (.215, .170, .098), melt=.03, mirror=0); C.ball("b", (0, .315, .365), (.120, .112, .092), melt=.05, mirror=0); C.ball("b", (0, .395, .425), (.036, .046, .030), melt=.022, mirror=0); C.pill("b", (0, .15, .270), (0, .30, .270), .105, .085, .04, mirror=0)
    for p in [q[0] for q in LEG.values()] + [PALP[0]]: q = A(p); C.pill("b", q * (.55, 1, 1) + (0, 0, -.012), q + unit(q - (0, .17, .30)) * .012, .047, .043, .012)
    C.pill("b", (.052, .400, .322), (.060, .455, .305), .058, .046, .03)                # cheeks that hold the jaws
    for p, e, r in (((.085, .245, .425), (.120, .262, .530), .020), ((.120, .130, .408), (.172, .122, .512), .020), ((.080, .035, .395), (.118, -.018, .482), .017), ((.056, .345, .440), (.078, .352, .505), .013)): m_ = (A(p) + A(e)) / 2 + (0, .006, .004); C.pill("b", p, m_, r, r * .62, .020); C.pill("b", m_, e, r * .62, .0018, .006)
    v, f = C.skin((-.30, -.10, .17), (.30, .56, .57), .0036); N = C.normal(v, .002); N = N if (N * (v - (0, .2, .32))).sum() > 0 else -N; x, y = v[:, 0], v[:, 1] - .135; th = np.arctan2(np.abs(x), y); r = np.hypot(x, y); top = ss(.25, .6, N[:, 2]); sp = np.zeros(len(v))
    for a in (.44, .95, 1.50, 2.08, 2.66): sp = np.maximum(sp, np.exp(-((th - a - .10 * np.sin(r * 30)) * r / .0058) ** 2) * ss(.025, .05, r) * ss(.20, .15, r))
    pit = np.exp(-((x / .020) ** 2 + (y / .011) ** 2)); g = np.clip(sp + pit, 0, 1) * top; n1 = noise(v, 3.2, 5, 4); gr = np.clip(1 - np.abs(noise(v, 42, 6, 2)) * 3.2, 0, 1); v2, c, ro = shellpaint(v - N * (.0062 * g + .0011 * gr * top)[:, None], f, 41, .0, N)
    c = mixc((.028, .011, .006), (.150, .050, .018), np.clip(.45 + .45 * n1 + .35 * top, 0, 1)) * (1 - .22 * gr * top)[:, None]; c = mixc(c, (.020, .012, .009), ss(.30, .24, v[:, 2]) * .6 + .7 * ss(.465, .50, v[:, 2])); dust = ss(.25, .8, g); c = mixc(c, CREAM * .70, dust * .42); rim = top * 0 + ss(.16, .195, np.hypot(x / 1.0, (v[:, 1] - .17) * .80)) * ss(.0, .25, N[:, 2]) * ss(.42, .36, v[:, 1]); return v2, f, np.clip(c, 0, 1), np.clip(.20 + .08 * noise(v, 12, 7, 3) + .35 * dust, .14, .9), N, np.clip(rim + dust * .6, 0, 1)
def belly(n=300, m=340):
    """The soft half, with leaf veins on it: a pale midrib, side veins that curve forward, and a fine net between them."""
    t, a = np.meshgrid(np.linspace(0, np.pi, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing="ij"); y = np.cos(t); r = np.sin(t) * (1 - .16 * y); P = np.stack([.205 * r * np.sin(a), -.300 + .285 * y, .375 + .185 * r * np.cos(a) + .020 * (1 - y ** 2)], -1).reshape(-1, 3); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); N = vnorm(P, F); F = F if (N * (P - P.mean(0))).sum() > 0 else F[:, ::-1]; N = vnorm(P, F); P = P + N * (.008 * noise(P, 2.2, 51, 3))[:, None]
    ang = ((a.ravel() + np.pi) % (2 * np.pi)) - np.pi; w = np.abs(ang) * .17; u = P[:, 1]; top = ss(2.3, 1.7, np.abs(ang)); mid = np.exp(-(w / (.0095 + .010 * ss(-.5, -.1, u))) ** 2); q = (u - .62 * w + .9 * w ** 2 + .006 * noise(P, 5, 52, 3)) / .066; side = np.exp(-((q - np.round(q)) * .066 / .0062) ** 2) * ss(.33, .22, w); net = np.exp(-(noise(P, 11, 53, 2) / .10) ** 2) * .5; v_ = np.clip(np.maximum(mid, side) + net * .55, 0, 1) * top; n1 = noise(P, 2.6, 54, 4); base = mixc(DARK * 1.3, FAWN * .55, np.clip(.45 + .5 * n1, 0, 1)); c = mixc(base, CREAM * .85, v_ * .92); c = mixc(c, FAWN * .8, ss(1.9, 2.5, np.abs(ang)) * .8); return P, F, np.clip(c, 0, 1), np.full(len(P), .7), N
def coat(v, f, c, N, lay, k, ln, r, name, seed, lift=.45, long_=.0, clump=.25, pick=None, tip=1.25):
    """Fur. First the velvet, then a few long stiff hairs that catch the light."""
    g = np.random.default_rng(seed); f = np.asarray(f); ar = np.linalg.norm(np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]), axis=1); ar = ar * (pick[f[:, 0]] if pick is not None else 1); q = g.choice(len(f), k, p=ar / ar.sum()); w = g.random((k, 3)); w /= w.sum(1, keepdims=True); T = f[q][:, :3]; P = (v[T] * w[..., None]).sum(1); n = (N[T] * w[..., None]).sum(1); col = (c[T] * w[..., None]).sum(1); L = np.broadcast_to(lay, v.shape)[T[:, 0]]; p = Pelt(); p.grow(P - n * .001, n, L + g.normal(0, .22, (k, 3)), ln * g.uniform(.7, 1.2, k), np.clip(col * g.uniform(.75, tip + .25, (k, 1)), 0, 1), r, lift=lift, curl=.07, k=5, clump=clump, rng=g)
    if long_: z = g.choice(k, int(k * .020), replace=False); p.grow(P[z], n[z], L[z] + g.normal(0, .45, (len(z), 3)), ln * long_ * g.uniform(.6, 1.2, len(z)), np.clip(mixc(col[z], CREAM * 1.05, g.uniform(.05, .70, len(z))), 0, 1), r * 1.2, lift=.80, curl=.05, k=6, clump=0, rng=g)
    b4 = set(bpy.data.objects); p.make(bpy.data.materials.get("SpiderFur") or mat("SpiderFur", rough=.42, attr="Col", spec=.35)); new = list(set(bpy.data.objects) - b4)
    for o in new: o.name = name
    return new
def bitten(p, tip, face_, L, W, seed, bites=3, cup=.25, n=150, m=91):
    """A leaf with half-moon cuts in its edge: the leafcutter's work."""
    g = np.random.default_rng(seed); v, f, (u, w) = leaf(p, tip, face_, L, W, cup, (.80, .72), .03, n, m, seed, g.uniform(-.10, .18)); keep = np.ones(len(v), bool)
    for _ in range(bites): a, s, r = g.uniform(.20, .90), g.choice([-1, 1]), g.uniform(.16, .30); keep &= np.hypot((u - a) * L / W, (w - s * 1.02) * np.sin(np.pi * np.clip(a, .05, .95)) ** .8) > r
    f = f[keep[f].all(1)]; mid = np.exp(-(w / .045) ** 2); q = (u * 11 - np.abs(w) * 2.6); vein = np.exp(-((q - np.round(q)) / .075) ** 2) * ss(1., .8, np.abs(w)); N = vnorm(v, f); v = v + N * (.0035 * mid + .0012 * vein)[:, None]; n1, n2 = noise(v, 6, seed, 4), noise(v, 26, seed + 1, 3); return v, f, mid, vein, n1, n2
def leafpaint(kind, mid, vein, n1, n2):
    lo, hi = {"jade": ((.030, .085, .022), (.080, .185, .045)), "pale": ((.17, .22, .10), (.34, .38, .20)), "dry": ((.16, .095, .045), (.36, .24, .12)), "dark": ((.030, .030, .018), (.085, .070, .040))}[kind]; c = mixc(lo, hi, np.clip(.5 + .45 * n1 + .25 * n2, 0, 1)); return np.clip(mixc(c, A(hi) * 1.9 + .03, np.clip(mid * .8 + vein * .40, 0, 1)), 0, 1)
def spider(sh, eye, lf):
    O = {}; give = lambda b, L: O.setdefault(b, []).extend(L); v, f, c, r, N, dust = back(); give("body", put("Back", [(v, f, c, r)], sh)); give("body", coat(v, f, mixc(c * 0 + FAWN * .8, CREAM * .9, dust), N, v - (0, .15, .33), 26000, .018, .00042, "FurRim", 3, .6, 0., .2, np.clip(dust, 0, 1) ** 1.5 + .002)); give("body", hairs([(v, f, c, r)], 700, .040, np.random.default_rng(4), "HairBack"))
    for x, y, z, q in ((.013, .412, .452, .0118), (.033, .400, .446, .0092), (.015, .432, .436, .0088), (.030, .424, .432, .0080)):
        for sg in (-1, 1): b, bf, _, _ = ball_mesh((sg * x, y, z), q, (sg * .4, .7, .6), 26); give("body", put("Eye", [(b, bf, np.tile((.010, .007, .006), (len(b), 1)), np.full(len(b), .05))], eye))
    b, bf, bc, br, bn = belly(); give("bag", put("Belly", [(b, bf, bc, br)], sh)); lay = np.tile((0, -1., 0), (len(b), 1)) + bn * 0; give("bag", coat(b, bf, bc, bn, lay, 190000, .026, .00040, "FurBelly", 5, .42, 2.1, .30))
    for sg in (-1, 1):                                                                  # spinnerets: two soft fingers at the back that lay the silk
        X = spline([(sg * .025, -.560, .345), (sg * .034, -.620, .350), (sg * .050, -.680, .372)], 50); s_ = np.linspace(0, 1, 50); q, qf = tube(X, np.interp(s_, [0, .3, .36, .64, .70, 1], [.016, .0155, .012, .0125, .0095, .003]), 24); qc = np.tile(FAWN * .6, (len(q), 1)); give("bag", put("Silker", [(q, qf, qc, np.full(len(q), .6))], sh) + coat(q, qf, qc, vnorm(q, qf), np.tile((0, -1., .2), (len(q), 1)), 2600, .012, .0003, "FurSilker", 8))
    for sg, s in ((-1, "L"), (1, "R")):
        for nm, pts in list(LEG.items()) + [("P", PALP)]:
            k = {"1": 1., "2": .96, "3": .92, "4": 1., "P": .66}[nm]; U, L = limb(pts, sg, k, 1)
            for bone, Q in (("thigh_%s_%s" % (nm, s), U), ("shin_%s_%s" % (nm, s), L)):
                for i, (q, qf, t, kind) in enumerate(Q):
                    sd = 60 + i + 7 * ord(nm) + sg; qc = dress(q, qf, t, kind, sd); qn = vnorm(q, qf); ax = unit(q[-1] - q[-2]); give(bone, put("Leg", [(q, qf, qc, np.full(len(q), .6))], sh)); pad = kind in ("foot", "toe"); long_ = 0. if kind == "toe" else 2.6; give(bone, coat(q, qf, qc, qn, np.tile(ax, (len(q), 1)), int({"thigh": 15000, "knee": 6500, "shin": 14000, "foot": 7000, "toe": 9000}[kind] * (k if nm != "P" else .5)), .0155 if not pad else .0115, .00040, "FurLeg", sd, .50 if not pad else .75, long_, .20))
                    if kind == "toe":
                        for w in (-1, 1): e = unit(np.cross(ax, (0, 0, 1.))); z = q[-1]; give(bone, put("Claw", [(*tube(spline([z - ax * .012, z + ax * .010 + e * w * .008 + (0, 0, .004), z + ax * .022 + e * w * .010 - (0, 0, .010)], 16), np.linspace(.0042, .0006, 16) * k, 10), np.tile((.012, .009, .008), (162, 1)), np.full(162, .25))], sh))
    for sg, J in zip((-1, 1), jaws()): q, qf, qc, qr = J; q = (q - (0, .945, .535)) * (1.05, 1.15, 1.15) * (.72, 1, 1) + (0, .468, .298); qc = mixc(qc * 1.5, (.022, .013, .010), ss(.50, .62, q[:, 1]) * .7); give("jaw_L" if sg < 0 else "jaw_R", put("Jaw", [(q, qf, np.clip(qc, 0, 1), qr * .8)], sh))
    for sg, s in ((-1, "L"), (1, "R")):
        a, b_ = feeler(sg); mv = lambda Q: [((q - (sg * .062, .905, .655)) * .78 + (sg * .060, .392, .408), qf, np.clip(qc * 1.5, 0, 1), qr) for q, qf, qc, qr in Q]; a, b_ = mv(a), mv(b_); give("scape_" + s, put("Feeler", a, sh)); give("whip_" + s, put("Feeler", b_, sh) + hairs(b_, 260, .010, np.random.default_rng(6), "HairFeeler"))
    q, qf, *W_ = bitten((.0, .662, .270), (-.58, .30, .90), (.75, .62, .30), .64, .165, 12, 3, .40, 380, 211); give("jaw_L", put("CutLeaf", [(q, qf, leafpaint("jade", *W_), np.full(len(q), .34))], lf)); return O
def stand_(O, S):
    ar = bpy.data.objects.new("SpiderRig", bpy.data.armatures.new("SpiderRig")); S.collection.objects.link(ar); bpy.context.view_layer.objects.active = ar; bpy.ops.object.mode_set(mode="EDIT"); E = ar.data.edit_bones
    def bone(n, a, b, pa=None): e = E.new(n); e.head, e.tail = V(a), V(b); e.parent = E[pa] if pa else None
    bone("body", (0, .05, .33), (0, .36, .36)); bone("bag", (0, -.02, .34), (0, -.45, .37), "body"); mv = lambda p, sg: (A(p) - (.062, .905, .655)) * .78 * (sg, 1, 1) + (sg * .060, .392, .408)
    for sg, s in ((-1, "L"), (1, "R")):
        m = A([sg, 1, 1]); bone("jaw_" + s, A((.066, .46, .30)) * m, A((.070, .60, .28)) * m, "body"); bone("scape_" + s, mv((.062, .905, .655), sg), mv((.235, 1.045, .80), sg), "body"); bone("whip_" + s, mv((.235, 1.045, .80), sg), mv((.285, 1.29, .69), sg), "scape_" + s)
        for nm, (h, k, a, t) in list(LEG.items()) + [("P", PALP)]: bone("thigh_%s_%s" % (nm, s), A(h) * m, A(k) * m, "body"); bone("shin_%s_%s" % (nm, s), A(k) * m, A(a) * m, "thigh_%s_%s" % (nm, s))
    bpy.ops.object.mode_set(mode="OBJECT"); up = bpy.context.view_layer.update; up()
    for n, L in O.items():
        for o in L: M = o.matrix_world.copy(); o.parent = ar; o.parent_type = "BONE"; o.parent_bone = n; up(); o.matrix_world = M
    return ar
def creep(ar, S, beats=48):
    """Four feet down, four feet moving: 1 and 3 on one side with 2 and 4 on the other. The feelers and the two short arms tap the ground as if reading it."""
    P = ar.pose.bones
    for s, sg in (("L", -1), ("R", 1)):
        for i, (nm, pts) in enumerate(list(LEG.items()) + [("P", PALP)]):
            f = A(pts[2]) * (sg, 1, 1); e = bpy.data.objects.new("Step_%s_%s" % (nm, s), None); e.empty_display_size = .05; S.collection.objects.link(e); kn = bpy.data.objects.new("Knee_%s_%s" % (nm, s), None); S.collection.objects.link(kn); kn.empty_display_size = .04; kn.location = A(pts[1]) * (sg, 1, 1) + (0, 0, .7); kn.parent = ar; c = P["shin_%s_%s" % (nm, s)].constraints.new("IK"); c.target = e; c.chain_count = 2; st = .20; ph = (.5 * ((i + (sg > 0)) % 2) + .05 * i) % 1
            for fr in range(1, beats + 2):
                t = ((fr - 1) / beats + ph) % 1
                if nm == "P": y, z = .018 * np.sin(4 * np.pi * t), .050 * max(0, np.sin(6 * np.pi * t + sg)) ** 2
                elif t < .62: y, z = st * (.5 - t / .62), 0.
                else: q = (t - .62) / .38; y, z = st * (-.5 + q * q * (3 - 2 * q)), .105 * np.sin(np.pi * q) ** 1.2
                e.location = f + (0, y, z); e.keyframe_insert("location", frame=fr)
    for b in P: b.rotation_mode = "XYZ"
    for fr in range(1, beats + 2, 2):
        t = (fr - 1) / beats * 2 * np.pi; key = lambda n, r: (setattr(P[n], "rotation_euler", r), P[n].keyframe_insert("rotation_euler", frame=fr)); ar.location = (.006 * np.sin(t), 0, .007 * np.cos(2 * t)); ar.keyframe_insert("location", frame=fr); key("body", (.012 * np.sin(2 * t), 0, .016 * np.sin(t))); key("bag", (.030 * np.sin(2 * t - .9), 0, .040 * np.sin(t - .8))); key("jaw_L", (.020 * np.sin(2 * t), 0, .03 * np.sin(t))); key("jaw_R", (.020 * np.sin(2 * t), 0, .03 * np.sin(t)))
        for s, q in (("L", 1), ("R", -1)): key("scape_" + s, (.18 * np.sin(2 * t + q), .10 * np.sin(2 * t + 2 * q), .16 * np.sin(t + q))); key("whip_" + s, (.25 * np.sin(3 * t + q * 1.3), 0, .2 * np.sin(2 * t - q)))
    S.frame_start, S.frame_end = 1, beats; S.render.fps = 24; S.frame_set(1)
def door(at, lf, S, face_=(1., .55)):
    """The burrow: a low collar of soil and chewed leaf, bound with silk, a dark way down, and the leaves laid in rows in front of it."""
    g = np.random.default_rng(8); at = A(at, float); d = unit((*face_, 0)); n, m = 170, 420; t, a = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 2 * np.pi, m, endpoint=False), indexing="ij"); r = np.interp(t, [0, .10, .30, .48, .60, 1], [.155, .185, .235, .285, .37, .80]); z = np.interp(t, [0, .10, .30, .48, .60, 1], [-.02, .09, .185, .200, .145, -.02]); dirs = np.cos(a) * d[0] + np.sin(a) * d[1]; z = z * (1 - .28 * ss(.3, 1, dirs)); P = np.stack([r * np.cos(a), r * np.sin(a), z], -1).reshape(-1, 3); wob = np.c_[P[:, :2], P[:, 2] * 1.5]; n1, n2, n3 = noise(wob, 2.4, 71, 4), noise(wob, 9, 72, 4), noise(wob, 30, 73, 3); P = P + np.c_[0 * n1, 0 * n1, (.030 * n1 + .018 * n2 + .006 * n3) * ss(.02, .2, t.ravel())] + np.c_[np.cos(a).ravel(), np.sin(a).ravel(), 0 * n1] * (.022 * n1 + .010 * n2)[:, None]; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4); F = F if vnorm(P, F)[-3 * m:, 2].mean() > 0 else F[:, ::-1]; c = mixc((.055, .032, .018), (.150, .098, .058), np.clip(.5 + .5 * n1 + .4 * n2 + .2 * n3, 0, 1)); c = mixc(c, (.006, .004, .003), ss(.20, .04, t.ravel())); add("BurrowDoor", P + at, F, rough_mat(mat("BurrowSoil", attr="Col", bump=.8, scale=70)), np.clip(c, 0, 1), dict(Ro=np.full(len(P), .9)))
    k = 110; q = np.linspace(0, 2 * np.pi, k, endpoint=False); add("BurrowDark", np.r_[np.c_[.17 * np.cos(q), .17 * np.sin(q), 0 * q + .035], [[0, 0, .035]]] + at, np.array([(i, (i + 1) % k, k) for i in range(k)]), mat("Dark", (.0015, .001, .001), 1., spec=0.))
    N = vnorm(P, F); p = Pelt(); q = g.choice(np.nonzero((t.ravel() > .16) & (t.ravel() < .74))[0], 13000); T_ = np.c_[-np.sin(a.ravel()[q]), np.cos(a.ravel()[q]), 0 * q] * g.choice([-1, 1], (len(q), 1)) * g.uniform(.3, 1, (len(q), 1)) + np.c_[np.cos(a.ravel()[q]), np.sin(a.ravel()[q]), 0 * q] * g.normal(0, .55, (len(q), 1)); p.grow(P[q] + at + N[q] * .003, N[q], T_, g.uniform(.06, .26, len(q)), np.tile((.62, .60, .55), (len(q), 1)), .00034, lift=.035, curl=.06, droop=.16, k=12, clump=.0, rng=g); b4 = set(bpy.data.objects); p.make(mat("Silk", rough=.35, attr="Col", sss=.0, spec=.6))
    for o in set(bpy.data.objects) - b4: o.name = "Silk"
    si = np.cross(d, (0, 0, 1.)); L = []; kinds = ["jade", "pale", "dry", "dark"]                # three curved rows that open out from the door, one leaf turned across the rest
    for row, R in enumerate((.72, 1.02, 1.32)):
        cnt = (5, 7, 9)[row]
        for i in range(cnt):
            th = (i / (cnt - 1) - .5) * 1.9; c_ = at * (1, 1, 0) + (d * np.cos(th) + si * np.sin(th)) * R; out_ = unit(d * np.cos(th) + si * np.sin(th)); turn = (row == 1 and i == 4) or (row == 2 and i in (1, 6)); ax = unit(out_ * (.15 if turn else 1) + np.cross(out_, (0, 0, 1)) * (1. if turn else g.normal(0, .10))); ln = g.uniform(.24, .31); kd = "pale" if turn else kinds[(i + row) % 2 * 2 + (g.random() < .25)]; s = c_ - ax * ln / 2; s[2] = float(ground_z(c_[0], c_[1])) + .020; q_, qf, *W_ = bitten(s, ax + A([0, 0, .03]), (0, 0, 1.), ln, ln * .27, 200 + row * 20 + i, g.integers(0, 3), .28); L.append((q_, qf, leafpaint(kd, *W_), np.full(len(q_), .48)))
    for i, o in enumerate(put("LaidLeaf", L, lf)): pass
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=27, sun=(40, 70), grass=42000, litter=9000, radius=9., lite=lite); S = bpy.context.scene; sm = lambda nm, **k: rough_mat(mat(nm, attr="Col", **k)); sh, eye, lf = sm("SpiderShell", coat=.18, spec=.45, bump=.25, scale=230), sm("SpiderEye", coat=1.), through(sm("CutLeaf", coat=.10, bump=.07, scale=260), .30); O = spider(sh, eye, lf); ar = stand_(O, S); creep(ar, S); door((-2.05, -.40, 0), lf, S, (1., .50))
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.frame_set(9); photo(out, (1.70, 2.15, 1.32), (-.24, .08, .30), 45, size, spp, 5.6, (.1, .3, .4))
    if "film" in sys.argv:
        for fr in (1, 13, 25, 37): S.frame_set(fr); photo(out.replace(".png", "_f%02d.png" % fr), (2.2, 1.5, .55), (.0, .0, .34), 46, size, spp, 8., (.1, .2, .4))
        sys.exit()
    photo(out.replace(".png", "_face.png"), (.44, 1.40, .76), (-.02, .44, .40), 60, size, spp, 6.3, (.03, .44, .40))
    if spp > 9: photo(out.replace(".png", "_top.png"), (1.35, -.95, 1.75), (.0, -.02, .30), 50, size, spp, 6.3, (.0, .0, .42))
    if spp > 9: photo(out.replace(".png", "_door.png"), (-.25, .75, 1.70), (-1.62, -.18, .02), 32, size, spp, 6.3, (-1.6, -.2, .1))
