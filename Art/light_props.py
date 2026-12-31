"""
light_props.py  -  light game versions of the props and the Honeyguard fig, read straight from the finished Blender files.
Run: python3 light_props.py <ring|bell|kettle|honeyguard> <folder with the .blend files> <folder for the results>
Pictures: T_<name>_Color, _Normal and _Mask. The Mask keeps three things in one picture: red = roughness, green = metal, blue = glow (hot embers).
Anything that swings is its own model, with its zero point where it hangs from, ready for AGRHookPoint.
"""
from light import *
def objs(*starts): return [o for o in bpy.data.objects if o.type == "MESH" and any(o.name == s or o.name.startswith(s + ".") for s in starts)]
def num(o, k):
    a = o.data.attributes.get(k)
    if a is None: return None
    x = np.empty(len(o.data.vertices), np.float32); a.data.foreach_get("value", x); return x
def piece(o, tris, rough, at=(0, 0, 0)):
    p = of(o, tris, rough); p.v = p.v - A(at); r, m, e = num(o, "Ro"), num(o, "Met"), num(o, "Ember"); n = len(p.v); p.rv = r if r is not None else np.full(n, rough); p.ex = np.c_[m if m is not None else np.zeros(n), e if e is not None else np.zeros(n)]; return p
def rows(p, n, m, ri, ci):
    """For round flat things (a lid, a cut log end): keep some of their own rings and spokes. Automatic simplifying eats their edges."""
    G = p.v[:n * m].reshape(n, m, 3)[ri][:, ci].reshape(-1, 3); a, b = len(ri), len(ci); i = np.arange(a * b).reshape(a, b); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); d, k = cKDTree(p.v).query(G); N = vnorm(p.v, p.f)[k]
    if (vnorm(G, F) * N).sum() < 0: F = F[:, ::-1]
    p.low = (G, F); return p
def lichen(k, at, size, keep=lambda P: np.ones(len(P), bool), seed=2):
    """The gold sign as small three-sided tufts with a glowing material of their own."""
    R_ = []
    for o in bpy.data.objects:
        if o.type == "CURVES" and o.data.materials and o.data.materials[0].name == "GoldLichen": X = np.empty(len(o.data.points) * 3, np.float32); o.data.attributes["position"].data.foreach_get("vector", X); X = X.reshape(len(o.data.curves), -1, 3); R_.append(np.stack([X[:, 0], X[:, -1]], 1))
    X = np.concatenate(R_); X = X[keep(X[:, 0])]; g = np.random.default_rng(seed); X = X[g.choice(len(X), min(k, len(X)), replace=False)]; V_, F_ = [], []
    for i, (a, b) in enumerate(X): d = unit(b - a); u = unit(np.cross(d, g.normal(size=3))); w = np.cross(d, u); s = size * g.uniform(.6, 1.3); t = g.uniform(0, 7); V_ += [a - A(at) + s * (u * np.cos(t + q) + w * np.sin(t + q)) - d * .002 for q in (0, 2.1, 4.2)] + [a - A(at) + d * s * .8]; F_ += [(4 * i, 4 * i + 1, 4 * i + 3), (4 * i + 1, 4 * i + 2, 4 * i + 3), (4 * i + 2, 4 * i, 4 * i + 3)]
    return np.array(V_), np.array(F_)
def clear(): [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]
def done(name, P, L, out, tex, folder):
    """Bake, add the lichen, write the FBX."""
    clear(); lo, _ = light(name, P, out + "/" + folder, tex); obs = [lo]
    if L is not None: v, f = L; obs.append(add("Lichen", v, f, bpy.data.materials.get("LichenGlow") or mat("LichenGlow", (.62, .40, .10), .6))); obs[1].data.uv_layers.new(name="UVMap"); print("  lichen", len(f), "triangles")
    fbx(out + "/%s/SM_%s.fbx" % (folder, name), obs)
def ring(src, out):
    bpy.ops.wm.open_mainfile(filepath=src + "/Mooring_ring.blend"); bpy.context.scene.frame_set(1); piv = A(bpy.data.objects["Ring"].matrix_world.translation); y0 = float(np.array(bpy.data.objects["Plate"].bound_box)[:, 1].max())
    fixed = [piece(o, 420, .8, piv) for o in objs("Plate")] + [piece(o, 44, .7, piv) for o in objs("Bolt")] + [piece(o, 420, .7, piv) for o in objs("Eye")]; move = [piece(o, 900, .7, piv) for o in objs("Ring")] + [piece(o, 1500, .85, piv) for o in objs("OldRope")] + [piece(o, 260, .85, piv) for o in objs("OldRopeTail")]
    L = lichen(420, piv, .0085, lambda P: (np.abs(P[:, 0]) < .27) & (np.abs(P[:, 2] - 1.95) < .24) & (np.abs(P[:, 1] - y0) < .05)); done("Mooring_ring_Fixed", fixed, L, out, 1024, "Mooring_ring"); done("Mooring_ring_Moving", move, None, out, 1024, "Mooring_ring")
def bell(src, out):
    bpy.ops.wm.open_mainfile(filepath=src + "/Bell_beam.blend"); bpy.context.scene.frame_set(1); bpy.context.view_layer.update(); piv = A(bpy.data.objects["BellSwing"].matrix_world.translation)
    fixed = [piece(o, 900 if o.name == "Beam" else 420, .85, piv) for o in objs("Beam", "Brace")] + [rows(piece(o, 0, .9, piv), 120, 540, [0, 30, 119], range(0, 540, 20)) for o in objs("BeamEnd")] + [piece(o, 300, .8, piv) for o in objs("Strap")]
    move = [piece(o, 2600, .5, piv) for o in objs("Bell")] + [piece(o, 240, .6, piv) for o in objs("Crown", "Link")] + [piece(o, 260, .7, piv) for o in objs("Clapper")] + [piece(o, 700, .85, piv) for o in objs("BellRope")]
    L = lichen(620, piv, .0095); done("Bell_beam_Fixed", fixed, L, out, 2048, "Bell_beam"); done("Bell_beam_Moving", move, None, out, 1024, "Bell_beam")
def flame_picture(path, n=512):
    """Four soft flames side by side. The alpha is how solid the flame is."""
    im = np.zeros((n, n, 4), np.float32); y, x = np.mgrid[0:n, 0:n]; v = 1 - y / (n - 1); h = n // 4
    for k in range(4):
        u = (x - k * h) / h - .5; P = np.c_[u.ravel() * 2, v.ravel() * 1.6 + k * 7, 0 * u.ravel()]; sway = .16 * v * np.sin(v * 6 + k * 1.9) + .05 * noise(P, 1.1, 5 + k, 3).reshape(n, n) * v; w = .47 * np.clip(v / .16, 0, 1) ** .5 * np.clip(1 - v / (.78 + .05 * k), 0, 1) ** .75; q = np.clip(1 - np.abs(u - sway) / (w + 1e-4), 0, 1); a = ss(0, 1., q) * ss(0, .10, v) * (.78 + .30 * noise(P * 2, 1.3, 9 + k, 3).reshape(n, n)); a = np.clip(a, 0, 1) * (np.abs(u) < .485); c = mixc(mixc((.02, .20, .85), (.03, .85, .60), ss(0, .45, v)), (.40, 1., .62), ss(.45, 1., v) * .45); on = (x >= k * h) & (x < (k + 1) * h); im[on, :3] = c[on]; im[on, 3] = a[on]
    s = lambda c: np.where(c <= .0031308, 12.92 * c, 1.055 * np.clip(c, 1e-6, 1) ** (1 / 2.4) - .055); im[..., :3] = s(im[..., :3]); cv2.imwrite(path, np.round(np.clip(im[..., [2, 1, 0, 3]], 0, 1) * 255).astype(np.uint8))
def kettle(src, out):
    bpy.ops.wm.open_mainfile(filepath=src + "/Camp_kettle.blend"); B = dict(Pot=(2400, .6), PotLeg=(90, .8), PotEar=(110, .6), Broth=(260, .12), InBroth=(14, .45), Ladle=(260, .7), Lid=(900, .6), LidHandle=(110, .6), HearthStone=(230, .9), Driftwood=(420, .9), LogEnd=(40, .8), Embers=(900, .9), Ash=(200, .95), WorkStone=(230, .9), BarkPage=(90, .6), RubberLump=(120, .22), KnifeBlade=(60, .5), KnifeHandle=(80, .7))
    ROW = dict(Lid=(420, 360, [3, 60, 130, 190, 206, 218, 232, 250, 300, 416], range(0, 360, 12)), Broth=(190, 700, [1, 60, 120, 189], range(0, 700, 25)), LogEnd=(50, 150, [0, 49], range(0, 150, 10))); P = [rows(piece(o, t, r), *ROW[k]) if k in ROW else piece(o, t, r) for k, (t, r) in B.items() for o in objs(k)]; done("Camp_kettle", P, None, out, 2048, "Camp_kettle"); flame_picture(out + "/Camp_kettle/T_Driftwood_flame.png"); g = np.random.default_rng(4); V_, F_, U_ = [], [], []
    for i in range(46): a = 2 * np.pi * i / 46 + g.normal(0, .12); R = .06 + .19 * g.random() ** .7; c = A([R * np.cos(a), R * np.sin(a), .035]); t = g.uniform(0, 7); w = A([np.cos(t), np.sin(t), 0]) * g.uniform(.045, .080); up = A([.05 * np.cos(a), .05 * np.sin(a), g.uniform(.13, .25)]); V_ += [c - w, c + w, c + w + up, c - w + up]; F_.append(tuple(4 * i + j for j in range(4))); k = g.integers(0, 4) / 4; U_ += [(k + .005, 0), (k + .245, 0), (k + .245, 1), (k + .005, 1)]
    clear(); o = add("Flames", np.array(V_), np.array(F_), mat("DriftwoodFlame")); li = np.zeros(len(o.data.loops), np.int32); o.data.loops.foreach_get("vertex_index", li); o.data.uv_layers.new(name="UVMap").data.foreach_set("uv", np.array(U_)[li].astype(np.float32).ravel()); fbx(out + "/Camp_kettle/SM_Camp_kettle_Flames.fbx", [o])
def honeyguard(src, out):
    import honeyguard as H; bpy.ops.wm.open_mainfile(filepath=src + "/Honeyguard_fig.blend"); bpy.context.scene.frame_set(1); tr = piece(objs("HoneyguardFig")[0], 21000, .78); tr.grain = (6.4, .30); wx = piece(objs("WaxDoors")[0], 3600, .42); hp = piece(objs("HoneyPots")[0], 0, .20); fg = piece(objs("Figs")[0], 2600, .45)
    # hundreds of pots become one lumpy column seen between the roots: each point sits on the outermost pot near it
    z, a = np.linspace(.62, 7.7, 64), np.linspace(0, 2 * np.pi, 41); r, th = np.hypot(hp.v[:, 0], hp.v[:, 1]), np.arctan2(hp.v[:, 1], hp.v[:, 0]) % (2 * np.pi); T = cKDTree(np.c_[np.r_[th, th + 2 * np.pi, th - 2 * np.pi] * .45, np.tile(hp.v[:, 2], 3)]); rr = np.r_[r, r, r]; Z, An = np.meshgrid(z, a, indexing="ij"); _, j = T.query(np.c_[An.ravel() * .45, Z.ravel()], 60); R = np.percentile(rr[j], 80, axis=1).reshape(Z.shape); R[:, -1] = R[:, 0]
    hp.low = (np.c_[(R * np.cos(An)).ravel(), (R * np.sin(An)).ravel(), Z.ravel()], G2(64, 41)); vb = piece(objs("Branches")[0], 0, .75); (_, _), tips = H.crown(17); sc = A([1.05, 1.05, .74]); tips = [(t * sc, d, l) for t, d, l in tips]
    bees = [(piece(o, 0, .35), A(o.parent.matrix_world.translation)) for o in objs("Bees")]; per = 0; clear(); lo, lv = whole_tree("Honeyguard_fig", out + "/Honeyguard_fig", [tr, wx, hp, fg], (vb.v, vb.f), vb.c, tips, "fig", 1.05, 4096, .80, margin=.0004, angle=80); fbx(out + "/Honeyguard_fig/SM_Honeyguard_fig.fbx", [lo, lv])
    # bees: two crossed wings and a six-sided body, coloured at the corners. All of them in one small model that the material moves
    g = np.random.default_rng(3); at = []
    for h, a_, R_ in H.DOORS: m = A([np.cos(a_), np.sin(a_), 0]) * 1.42 + A([0, 0, h + .32]); at += list(m + g.normal(0, .23, (14, 3)))
    t = g.uniform(0, 7, 36); at += list(np.c_[1.6 * np.cos(t), 1.6 * np.sin(t), g.uniform(.8, 6, 36)]); at = np.array(at); s_ = np.array([-.5, -.2, .15, .5]); w_ = [0, .20, .17, 0]; bv = [(0, -.5, 0)] + [(w_[i] * np.cos(q), s_[i], w_[i] * np.sin(q)) for i in (1, 2) for q in np.arange(6) * np.pi / 3] + [(0, .5, 0)] + [(0, .1, .16), (-.62, -.12, .30), (-.50, .22, .30), (.62, -.12, .30), (.50, .22, .30)]; bf = [(0, 1 + (q + 1) % 6, 1 + q) for q in range(6)] + [(1 + q, 1 + (q + 1) % 6, 7 + (q + 1) % 6) for q in range(6)] + [(1 + q, 7 + (q + 1) % 6, 7 + q) for q in range(6)] + [(7 + q, 7 + (q + 1) % 6, 13) for q in range(6)] + [(14, 15, 16), (14, 18, 17)]; bv, bf = np.array(bv, float), np.array(bf); bc = np.array([(.03, .02, .012)] + [(.30, .17, .03)] * 6 + [(.035, .022, .014)] * 6 + [(.05, .03, .02)] + [(.55, .52, .45)] * 5); b = scatter("Bees", bv, bf, bc, at, spin(len(at), g, .35), .031 * g.uniform(.8, 1.25, len(at)), np.ones((len(at), 3)), mat("Bees", attr="Col")); U = np.repeat(g.random((len(at), 2)), len(bv), 0); li = np.zeros(len(b.data.loops), np.int32); b.data.loops.foreach_get("vertex_index", li); b.data.uv_layers.new(name="UVMap").data.foreach_set("uv", U[li].astype(np.float32).ravel()); print("  bees", len(at), "with", len(at) * len(bf), "triangles"); fbx(out + "/Honeyguard_fig/SM_Honeyguard_bees.fbx", [b])
if __name__ == "__main__": globals()[sys.argv[1]](sys.argv[2].rstrip("/"), sys.argv[3].rstrip("/"))
