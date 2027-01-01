"""
axolotl_regent.py  -  Axolotl regent (floor 4): axolotl + sea slug, about 2.8 m long. Healing.
It never grows up, and it can grow back anything it loses. Look at its right front leg: that one is new, still pale and a little small.
Its six gills are a crown of soft fingers, like a sea slug's back. They change colour with the mood of the lake: violet when it is calm, blue when something is moving, rose when something is hurt.
From photos: a broad flat head, tiny lidless eyes, a wide mouth, folds down the ribs, a tall see-through tail fin; from the slug, the ringed horns, the ruffled skirt and the hollow fingers with a coloured core and pale tips.
WaveA and WaveB are the swim (see blindray.py). The mood is one colour in the material, so the game can set it.
Metres. y = forwards, z = up.   Run: python3 axolotl_regent.py <picture or blend> <size> <samples> [main|face|side|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../CenoteBlindray")); from blindray import *
LOOP = 240; MOODS = ((1, (.26, .07, .52)), (70, (.24, .07, .52)), (105, (.03, .25, .46)), (150, (.03, .25, .46)), (185, (.62, .07, .25)), (215, (.58, .07, .27)), (241, (.26, .07, .52)))
def body():
    """The whole animal as one piece of clay, then folds, skin and colour."""
    C = Clay(); C.ball("h", (0, .725, .005), (.235, .245, .112), melt=.06, mirror=0); C.ball("h", (0, .865, -.010), (.140, .205, .078), melt=.08, mirror=0); C.ball("h", (.145, .625, .0), (.14, .095, .092), melt=.07); C.pill("h", (0, .60, .010), (0, .42, .0), .135, .140, .08, (1, 0, 0), 1.12, mirror=0)
    t_ = np.linspace(0, .4, 800)[:, None]; P_ = A([0, .835, .02]) + unit((.86, .16, .40)) * t_; k_ = int(np.argmax(C.d(P_) > 0)); global EYE_; EYE_ = P_[k_]; C.ball("h", tuple(EYE_ - unit((.86, .16, .40)) * .010), (.040, .032, .030), melt=.030)   # the eye sits exactly on the skin, on a low swelling
    for (y0, r0), (y1, r1) in zip(((.42, .155), (.18, .195), (-.10, .200), (-.34, .158)), ((.18, .195), (-.10, .200), (-.34, .158), (-.58, .118))): C.pill("b", (0, y0, -.012), (0, y1, -.012), r0, r1, .05, (1, 0, 0), 1.06, mirror=0)
    for (y0, r0), (y1, r1) in zip(((-.58, .118), (-1.0, .080), (-1.4, .036)), ((-1.0, .080), (-1.4, .040), (-1.82, .006))): C.pill("t", (0, y0, .0), (0, y1, .012), r0, r1, .04, (1, 0, 0), .62, mirror=0)
    for sg in (-1, 1):
        new = sg > 0; k = .82 if new else 1.; S0 = A([sg * .125, .385, -.060]); E = S0 + A([sg * .155, -.105, -.090]) * k; W = E + A([sg * .050, -.155, -.085]) * k; C.pill("f", S0, E, .058 * k, .038 * k, .05, mirror=0); C.pill("f", E, W, .038 * k, .027 * k, .022, mirror=0)
        for i, a in enumerate((-.62, -.18, .24, .66)): d = unit(A([sg * (.28 + .75 * np.sin(a)), -np.cos(a), -.42])); m_ = W + d * .055 * k; C.pill("f", W, m_, .020 * k, .0125 * k, .010, mirror=0); C.pill("f", m_, m_ + unit(d + A([0, -.2, -.25])) * (.060 - .012 * abs(i - 1.5)) * k, .0125 * k, .0050, .006, mirror=0)
        S0 = A([sg * .090, -.375, -.050]); E = S0 + A([sg * .150, -.060, -.070]); W = E + A([sg * .040, -.170, -.070]); C.pill("f", S0, E, .062, .040, .05, mirror=0); C.pill("f", E, W, .040, .028, .022, mirror=0)
        for i, a in enumerate((-.78, -.38, .0, .38, .78)): d = unit(A([sg * (.22 + .75 * np.sin(a)), -np.cos(a), -.34])); m_ = W + d * .060; C.pill("f", W, m_, .020, .0125, .010, mirror=0); C.pill("f", m_, m_ + unit(d + A([0, -.2, -.2])) * (.066 - .010 * abs(i - 2)), .0125, .0050, .006, mirror=0)
    v, f = C.skin((-.52, -1.92, -.44), (.52, 1.12, .22), .0046); N = C.normal(v, .003); N = N if (N * (v - v.mean(0))).sum() > 0 else -N; f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; x, y, z = v.T; ax = np.abs(x); onleg = ss(.0, .05, np.hypot(ax, 0) - (.195 + .03 * ss(.5, .7, y))) * ss(.60, .52, y)
    rib = np.abs(np.sin((y + .30 * z) * 47)) ** .5; sidew = ss(.15, .6, np.abs(N[:, 0])) * ss(-.36, -.28, y) * ss(.40, .32, y) * (1 - onleg); fold = np.exp(-((y - .505 - .10 * np.abs(z + .03)) / .010) ** 2) * ss(.02, -.05, z) * ss(.60, .44, y)
    # the mouth: a long soft line round the front of the head, turned up a little at the corners
    mz = -.030 + .026 * ss(.08, .17, ax) + .10 * np.clip(.80 - y, 0, .2); mouth = np.exp(-((z - mz) / .0042) ** 2) * ss(.655, .70, y) * ss(.2, .6, N[:, 1] + np.abs(N[:, 0])); lip = np.exp(-((z - mz + .012) / .010) ** 2) * ss(.66, .72, y); eye_ = np.exp(-(((ax - EYE_[0]) / .026) ** 2 + ((y - EYE_[1]) / .026) ** 2 + ((z - EYE_[2]) / .026) ** 2)); nost = np.exp(-(((ax - .052) / .008) ** 2 + ((y - 1.015) / .012) ** 2 + ((z - .018) / .007) ** 2))
    n1, n2, n3 = noise(v, 1.5, 3, 4), noise(v, 6, 4, 4), noise(v, 22, 5, 3); wart = ss(.45, .75, noise(v, 13, 6, 2)); v2 = v + N * (-.0070 * (1 - rib) * sidew - .010 * fold - .0075 * mouth + .0030 * lip - .006 * nost - .0060 * eye_ + .0035 * n2 + .0009 * n3 + .0016 * wart)[:, None]
    top = ss(-.45, .55, N[:, 2]); c = mixc((.022, .030, .028), (.095, .100, .060), np.clip(.45 + .5 * n1 + .25 * n2, 0, 1)); c = mixc(c, (.030, .024, .050), ss(.0, .7, noise(v, 1.1, 8, 4)) * .55); under = mixc((.20, .165, .190), (.36, .30, .315), np.clip(.5 + .5 * n1 + .2 * n2, 0, 1)); c = mixc(under, c, top); c = mixc(c, c * .35, np.clip((1 - rib) * sidew * .55 + mouth * .95 + fold * .6 + nost, 0, 1)); pad = ss(.58, .75, noise(v * A([1, 1, 1.]), 9, 9, 3) + .25 * top); gold = ss(.47, .68, noise(v, 30, 10, 2) + .28 * noise(v, 3, 11, 3)) * (.25 + .75 * top); c = mixc(c, (.50, .375, .120), gold * .85); c = mixc(c, (.16, .15, .085), pad * .35 * top)
    young = (x > 0) * ss(.160, .200, ax) * ss(-.080, -.115, z) * ss(-.14, -.08, y) * ss(.50, .45, y); c = mixc(c, mixc((.50, .335, .345), (.66, .50, .48), np.clip(.5 + .5 * n2, 0, 1)), young * .92); return v2, f, np.clip(c, 0, 1), np.clip(.36 + .10 * n2 + .12 * wart + .30 * gold, .12, .8), N
def sheet(G, seed, kind):
    """A thin see-through fin: fine rays, a dark root, a pale edge. G = rows along the body, columns outwards."""
    n, m = G.shape[:2]; P = G.reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); a = np.tile(np.linspace(0, 1, m), n); u = np.repeat(np.arange(n), m).astype(float); n1, n2 = noise(P, 3, seed, 4), noise(P, 14, seed + 1, 3); q = u / 4.6 + 1.2 * a + .6 * n1; ray_ = np.exp(-((q - np.round(q)) / .18) ** 2) * ss(.02, .2, a); N = vnorm(P, F); P = P + N * (.0022 * ray_ + .002 * n2)[:, None]; base = mixc((.060, .060, .062), (.215, .185, .215), np.clip(.25 + .65 * a + .3 * n1, 0, 1)); c = mixc(base, (.34, .29, .33), ray_ * .45); spot = ss(.45, .62, noise(P, 7, seed + 2, 3)); c = mixc(c, (.025, .024, .034), spot * .7 * ss(1, .7, a)); c = mixc(c, (.44, .33, .11), ss(.55, .68, noise(P, 24, seed + 3, 2)) * .7); edge_ = ss(.90, .97, a); mood = np.clip(edge_ * .9 + ray_ * .30 * ss(.3, .9, a), 0, 1) * (1 if kind == "skirt" else .55); return P, F, np.clip(c, 0, 1), np.full(len(P), .24), mood
def fins():
    L = []; n = 560
    for top in (1, 0):
        u = np.linspace(0, 1, n); y = (.30 - 2.20 * u) if top else (-.47 - 1.43 * u); h = np.interp(u, [0, .12, .35, .62, .82, .95, 1], [.0, .035, .085, .185, .190, .090, .004]) if top else np.interp(u, [0, .15, .45, .75, .93, 1], [.0, .05, .125, .135, .065, .004]); z0 = np.interp(y, [-1.85, -1.4, -1., -.58, -.1, .3], [.012, .028, .045, .060, .105, .110]) if top else np.interp(y, [-1.9, -1.4, -1., -.47], [.0, -.018, -.045, -.080]); a = np.linspace(0, 1, 46); G = np.stack([(.012 * np.sin(u * 37)[:, None] * a ** 2 + .004 * np.sin(u * 90)[:, None] * a), y[:, None] - .10 * (h / .19)[:, None] * a ** 1.5, z0[:, None] + (1 if top else -1) * h[:, None] * a], -1); L.append(sheet(G, 20 + top, "fin"))
    for sg in (-1, 1):                                                                  # the sea slug's skirt, ruffled because its edge is longer than its root
        u = np.linspace(0, 1, 620); a = np.linspace(0, 1, 34); y = .50 - 1.12 * u; w = .115 * np.sin(np.pi * np.clip(u, 0, 1) ** .8) ** .55 + .004; x0 = np.interp(y, [-.62, -.34, -.10, .18, .42, .5], [.100, .150, .198, .192, .160, .150]); ruf = np.sin(u * 62 + .8 * np.sin(u * 9)) * (.6 + .4 * np.sin(u * 23)); G = np.stack([sg * (x0[:, None] + w[:, None] * a * .93), y[:, None] + .022 * np.cos(u * 62)[:, None] * a ** 1.6, -.045 - .035 * a[None] * np.ones((620, 1)) + .030 * ruf[:, None] * a ** 1.5], -1); L.append(sheet(G, 30 + sg, "skirt"))
    return L
STALKS = (((.125, .600, .070), (.42, -.30, 1.), .62, 0), ((.160, .585, .030), (.95, -.42, .55), .60, 1), ((.165, .570, -.015), (1., -.50, .02), .47, 2))
def crown():
    """Six plumes. Each finger is hollow: a pale skin with a coloured core that ends before the pale tip. Returns parts with (mood, how loose, which plume)."""
    L = []; g = np.random.default_rng(9)
    for sg in (-1, 1):
        for root, d, ln, k in STALKS:
            r0 = A(root) * (sg, 1, 1); d = unit(A(d) * (sg, 1, 1)); back_ = A([0, -1., -.10]); X = spline([r0 - d * .03, r0 + d * ln * .30, r0 + d * ln * .66 + back_ * ln * .10, r0 + d * ln * .93 + back_ * ln * .30], 240); s = np.linspace(0, 1, 240); v, f = tube(X, np.interp(s, [0, .08, .4, .9, 1], [.034, .030, .022, .008, .003]), 22); q = np.r_[np.repeat(s, 22), 0, 1]; n1 = noise(v, 9, k, 3); pid = k + (3 if sg > 0 else 0); L.append((v, f, mixc((.045, .030, .060), (.19, .11, .20), np.clip(.35 + .5 * n1 + .5 * q, 0, 1)), np.full(len(v), .28), .35 * ss(.1, .8, q), q ** 1.4, pid)); T = unit_(np.gradient(X, axis=0)); e1 = unit_(np.cross(T, back_)); e2 = np.cross(T, e1)
            for j in range(330):
                t = .07 + .92 * (j + g.random()) / 330; i = int(t * 239); side = (j % 2) * 2 - 1; an = g.normal(0, .55); o = e1[i] * side * np.cos(an) + e2[i] * np.sin(an); fl = .175 * np.sin(np.pi * (.10 + .84 * t)) ** .75 * g.uniform(.75, 1.15); p = X[i]; c1 = unit(o + T[i] * .55); c2 = unit(o * .55 + T[i] * .9 + back_ * .55 + g.normal(0, .15, 3)); F_ = spline([p, p + c1 * fl * .45, p + c1 * fl * .45 + c2 * fl * .6], 14); w = np.linspace(0, 1, 14); v, f = tube(F_, np.interp(w, [0, .15, .55, .85, 1], [.0034, .0042, .0050, .0036, .0008]) * (.75 + .5 * (fl / .175)), 8); q = np.r_[np.repeat(w, 8), 0, 1]; core = ss(.0, .18, q) * ss(.90, .70, q); c = mixc((.16, .13, .18), (.62, .56, .60), ss(.0, .55, q)) * g.uniform(.7, 1.25); c = mixc(c, (.86, .82, .86), ss(.70, .95, q)); L.append((v, f, c, np.full(len(v), .20), core * .95 + .05, np.clip(t ** 1.4 + .35 * q * fl / .175, 0, 1.4), pid))
    return L
def horns():
    L = []
    for sg in (-1, 1): X = spline([(sg * .070, .770, .095), (sg * .085, .765, .150), (sg * .115, .735, .205), (sg * .150, .690, .250)], 300); s = np.linspace(0, 1, 300); rg = ss(.28, .36, s) * ss(.97, .90, s); r = np.interp(s, [0, .1, .3, .6, .9, 1], [.022, .016, .013, .015, .008, .002]) * (1 + .42 * rg * (.5 + .5 * np.cos(s * 150))); v, f = tube(X, r, 26); q = np.r_[np.repeat(s, 26), 0, 1]; gr = np.r_[np.repeat(rg * (.5 + .5 * np.cos(s * 150)), 26), 0, 0]; c = mixc((.055, .050, .070), (.24, .18, .28), q); c = mixc(c, (.62, .54, .62), gr * .6); L.append((v, f, c, np.full(len(v), .25), gr * .55 * ss(.2, .6, q), 0 * q, 0))
    return L
def swim(v, loose=None, pid=None):
    """Two halves of one travelling bend: almost still at the head, wide at the tail. The plumes trail a little behind."""
    y = v[:, 1]; s = np.clip((.95 - y) / 2.8, 0, 1); am = .012 + .30 * s ** 2.1; out = []
    for q in (0, np.pi / 2):
        D = np.zeros_like(v); D[:, 0] = am * np.sin(y * 3.1 + q) - .012 * np.sin(.95 * 3.1 + q); D[:, 2] = .010 * np.sin(y * 1.2 + q)
        if loose is not None: ph = .55 * pid + 1.9 * loose; D[:, 1] += -.045 * loose * (1 + np.sin(ph + q)) * .8; D[:, 2] += .050 * loose * np.sin(ph + q + .6); D[:, 0] += np.sign(v[:, 0]) * .030 * loose * np.sin(ph + q + 1.2)
        out.append(D)
    return out
def wet(nm, mood=True, thin=False, bump=.16):
    """Wet skin. Where the Mood number is high, the colour of the lake's mood takes over and shines a little."""
    m = mat(nm, attr="Col", sss=.25, coat=.30, spec=.45); T = m.node_tree; L = T.links.new; b = T.nodes["Principled BSDF"]; I = b.inputs; I["Subsurface Radius"].default_value = (.030, .014, .018); at = lambda n_: (lambda q: (setattr(q, "attribute_name", n_), q)[1])(T.nodes.new("ShaderNodeAttribute")); L(at("Ro").outputs["Fac"], I["Roughness"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 130; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .002; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], I["Normal"])
    if mood:
        rgb = T.nodes.new("ShaderNodeRGB"); rgb.name = "MoodColour"; mx = T.nodes.new("ShaderNodeMixRGB"); src = I["Base Color"].links[0].from_socket; md = at("Mood"); L(md.outputs["Fac"], mx.inputs[0]); L(src, mx.inputs[1]); ml = T.nodes.new("ShaderNodeMixRGB"); ml.blend_type = "MULTIPLY"; ml.inputs[0].default_value = 1; gn = T.nodes.new("ShaderNodeMixRGB"); gn.blend_type = "MULTIPLY"; gn.inputs[0].default_value = 1; gn.inputs[2].default_value = (2.1, 2.1, 2.1, 1); L(src, gn.inputs[1]); L(gn.outputs[0], ml.inputs[1]); L(rgb.outputs[0], ml.inputs[2]); L(ml.outputs[0], mx.inputs[2]); L(mx.outputs[0], I["Base Color"]); L(rgb.outputs[0], I["Emission Color"]); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; mu.inputs[1].default_value = .07; L(md.outputs["Fac"], mu.inputs[0]); L(mu.outputs[0], I["Emission Strength"])
        for fr, c in MOODS: rgb.outputs[0].default_value = (*c, 1); rgb.outputs[0].keyframe_insert("default_value", frame=fr)
    return through(m, .42, (1.1, 1., 1.15)) if thin else m
def part(nm, L, m, plume=False):
    V_, F_, C_ = merge([q[:4] for q in L]); ro = np.concatenate([q[3] for q in L]); md = np.concatenate([q[4] for q in L]); lo_ = np.concatenate([q[5] for q in L]) if plume else None; pi_ = np.concatenate([np.full(len(q[0]), q[6]) for q in L]) if plume else None; o = add(nm, V_, F_, m, np.clip(C_, 0, 1), dict(Ro=ro, Mood=md, **(dict(Loose=lo_, Plume=pi_) if plume else {}))); o.shape_key_add(name="Rest")
    for k_, (n_, D) in enumerate(zip(("WaveA", "WaveB"), swim(V_, lo_, pi_))):
        k = o.shape_key_add(name=n_); k.slider_min = -1; k.data.foreach_set("co", (V_ + D).astype(np.float32).ravel())
        for fr in range(1, LOOP + 2, 5): w = (fr - 1) / LOOP * 2 * np.pi * 3; k.value = np.cos(w) if k_ == 0 else -np.sin(w); k.keyframe_insert("value", frame=fr)
    return o
def axolotl(S, z=.66):
    root = bpy.data.objects.new("AxolotlRegent", None); S.collection.objects.link(root); v, f, c, r, N = body(); O = [part("Body", [(v, np.c_[f, f[:, 2]] if f.shape[1] == 3 else f, c, r, 0 * r)], wet("RegentSkin", False))] if False else []; o = add("Body", v, f, wet("RegentSkin", False), c, dict(Ro=r)); o.shape_key_add(name="Rest")
    for k_, (n_, D) in enumerate(zip(("WaveA", "WaveB"), swim(v))):
        k = o.shape_key_add(name=n_); k.slider_min = -1; k.data.foreach_set("co", (v + D).astype(np.float32).ravel())
        for fr in range(1, LOOP + 2, 5): w = (fr - 1) / LOOP * 2 * np.pi * 3; k.value = np.cos(w) if k_ == 0 else -np.sin(w); k.keyframe_insert("value", frame=fr)
    O = [o, part("Fins", fins(), wet("RegentFin", True, True)), part("Crown", crown(), wet("RegentGill", True, False, .05), True), part("Horns", horns(), wet("RegentHorn", True))]; E = []
    for sg in (-1, 1): b, bf, th, _ = ball_mesh((sg * (EYE_[0] + .004), EYE_[1] + .001, EYE_[2] + .003), .0215, (sg * .80, .30, .40), 40, .10, .45); c = mixc((.004, .004, .005), (.52, .36, .10), ss(.42, .50, th) * ss(1.02, .86, th)); c = mixc(c, (.020, .018, .022), ss(.95, 1.1, th)); E.append((b, bf, c, np.full(len(b), .03), 0 * th))
    O.append(part("Eyes", E, wet("RegentEye", False, False, 0.)))
    for o in O: o.parent = root
    for fr in range(1, LOOP + 2, 12): t = (fr - 1) / LOOP * 2 * np.pi; root.location = (0, 0, z + .035 * np.sin(t)); root.rotation_euler = (.05 + .02 * np.sin(t + 1), .05 * np.sin(t), 0); [root.keyframe_insert(k, frame=fr) for k in ("location", "rotation_euler")]
    return root
def weed(seed=3):
    """Long ribbons of water grass, in clumps, so the animal has something to slip through."""
    g = np.random.default_rng(seed); L = []
    for _ in range(17):
        a = g.uniform(0, 7); d = g.uniform(1.7, 5.5); c0 = A([d * np.cos(a), d * np.sin(a), -.05])
        if c0[1] > .6 and c0[0] > -.5: continue
        for j in range(g.integers(9, 20)): p = c0 + A([*g.normal(0, .13, 2), 0]); H_2 = g.uniform(.5, 1.5); v, f, (u, w) = leaf(p, unit(A([*g.normal(0, .22, 2), 1.])), (*g.normal(0, 1, 2), 0), H_2, .020, .3, (.35, .6), .5, 50, 7, j, g.uniform(-.25, .25)); c = mixc((.030, .075, .018), (.110, .195, .045), np.clip(u + .3 * g.normal(), 0, 1)); L.append((v, f, mixc(c, (.20, .26, .10), np.exp(-(w / .2) ** 2) * .4), np.full(len(v), .4)))
    v, f, c = merge(L); return add("WaterGrass", v, f, through(mat("WaterGrass", rough=.4, attr="Col"), .35), np.clip(c, 0, 1))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; underwater(S, lite); cave(lite, lambda p: p[0] > 1.2 and abs(p[1]) < 2.2); weed(); axolotl(S); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.frame_set(9)
    for a_ in bpy.data.materials:                                                       # the water light was timed for a 50-frame loop: stretch it to this one
        ad = a_.node_tree.animation_data if a_.node_tree else None
        if ad and ad.action and a_.name.startswith(("PoolSand", "DrownedRock")): vo = [n for n in a_.node_tree.nodes if n.type == "TEX_VORONOI" and n.voronoi_dimensions == "4D"][0]; a_.node_tree.animation_data_clear(); [(setattr(vo.inputs["W"], "default_value", w), vo.inputs["W"].keyframe_insert("default_value", frame=fr)) for fr, w in ((1, 0), (121, 1.1), (241, 0))]
    if lite: S.view_settings.exposure = .5; ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.view_settings.exposure = .25; only = [q for q in ("main", "face", "side", "film") if q in sys.argv] or ["main", "face", "side"]
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (2.3, 2.0, 1.25), (0, -.3, .66), 34, size, spp, 8.)) for fr in (20, 60, 130, 200)]
    if "main" in only: photo(out, (1.95, 2.30, 1.35), (.05, -.06, .64), 41, size, spp, 7., (0, .5, .7))
    if "face" in only: photo(out.replace(".png", "_face.png"), (.62, 1.95, .92), (.0, .62, .74), 46, size, spp, 7., (0, .8, .7))
    if "side" in only: S.frame_set(130); photo(out.replace(".png", "_side.png"), (2.70, .40, 1.05), (.0, -.34, .62), 31, size, spp, 8., (.1, -.3, .7))
