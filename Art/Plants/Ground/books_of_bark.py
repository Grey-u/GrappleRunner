"""
books_of_bark.py  -  Books-of-bark tree (floor 5): amate fig + paper birch + bark beetles.
Its bark comes away in sheets that hang open like books. Beetles tunnel through them in rows that look like writing (they are tunnels, not letters of any real script).
A clean page is a bandage, once it's soaked in Night-milk.   Run: python3 books_of_bark.py <picture or blend> <size> <samples> [film]
"""
from rubberheart import *; import cv2
def tunnels(seed, n=640):
    """One page of beetle work, the way engraver beetles do it: a mother's tunnel, and her young eating outwards from it in a fan of ever wider paths. Set in uneven rows, so from a distance it reads as text."""
    g = np.random.default_rng(seed); im = np.zeros((n, n), np.float32); k = n / 1000; y = 60. * k
    while y < n - 70 * k:
        x = g.uniform(40, 90) * k; rowh = g.uniform(52, 84) * k
        while x < n - 60 * k:
            L = g.uniform(30, 120) * k * (.6 if g.random() < .4 else 1); wob = g.normal(0, .07, 3); path = lambda t: np.array([x + t * L, y + rowh * .5 + 9 * k * np.sin(t * 3 + wob[0] * 20) * wob[1] * 10 + wob[2] * L * t]); N = max(int(L / (6.2 * k)), 4); cv2.polylines(im, [np.round(np.array([path(t) for t in np.linspace(0, 1, 12)]) * 16).astype(np.int32)], False, 1., max(int(round(4 * k)), 1), cv2.LINE_AA, 4)
            for i in range(N):
                t = (i + .5) / N; env = np.sin(np.pi * (.12 + .80 * t)) ** .6 * rowh * .47
                for s in (-1, 1):
                    if g.random() < .06: continue
                    l = env * g.uniform(.65, 1.05); fan = (t - .5) * 1.5; p = path(t); u = np.linspace(0, 1, 7); c = np.c_[p[0] + l * u * np.sin(fan * u) + 1.4 * k * np.sin(u * 9 + i), p[1] + s * l * u * np.cos(fan * u)]
                    for j in range(6): cv2.line(im, tuple(np.round(c[j] * 16).astype(int)), tuple(np.round(c[j + 1] * 16).astype(int)), .82 + .03 * j, 1 if j < 2 else max(int(round(2 * k)), 1), cv2.LINE_AA, 4)
                    cv2.circle(im, tuple(np.round(c[-1]).astype(int)), max(int(round(1.8 * k)), 1), .95, -1, cv2.LINE_AA)
            x += L + g.uniform(18, 60) * k
        y += rowh + g.uniform(6, 20) * k
    return im
def dashes(seed, w=1600, h=1600, k=520):
    """The dark breathing-slits of birch bark, one picture for the whole trunk; it wraps round."""
    g = np.random.default_rng(seed); im = np.zeros((h, w), np.float32)
    for _ in range(k):
        x, y, l = g.uniform(0, w), g.uniform(0, h), g.uniform(18, 120) * g.random() ** .5; p = np.array([(x + t * l, y + 1.5 * np.sin(t * 9 + x) + g.normal(0, .5)) for t in np.linspace(0, 1, 9)])
        for o in (0, -w): cv2.polylines(im, [np.round((p + (o, 0)) * 16).astype(np.int32)], False, float(g.uniform(.6, 1)), int(g.integers(2, 5)), cv2.LINE_AA, 4)
        for t in np.arange(0, 1, .07): a = p[int(t * 8)]; cv2.line(im, (int(a[0]), int(a[1] - g.uniform(1, 5))), (int(a[0]), int(a[1] + g.uniform(1, 5))), .8, 1, cv2.LINE_AA)
    return im
def look(im, u, v):
    from scipy.ndimage import map_coordinates; h, w = im.shape; return map_coordinates(im, [np.clip(np.asarray(v, float), 0, 1).ravel() * (h - 1), np.asarray(u, float).ravel() % 1 * (w - 1)], order=1).reshape(np.shape(u))
BR = lambda z: .66 * (1 - .035 * np.clip(z, 0, None)) + .02 * np.sin(z * 1.3)
def bole(n=1150, m=1150):
    """Birch-skinned trunk, held at the foot by a fig's plaited roots."""
    z = (np.linspace(0, 1, n) ** 1.2) * 10.5 - .08; a = np.linspace(-np.pi, np.pi, m, endpoint=False); Z, T = np.meshgrid(z, a, indexing="ij"); zz, tt = Z.ravel(), T.ravel(); D = np.stack([np.cos(tt), np.sin(tt), 0 * tt], 1); U = np.c_[D[:, :2], zz * .6]; r = BR(zz) + .022 * noise(U, .8, 5, 3); root = np.zeros(len(zz)); g = np.random.default_rng(6)
    for k in range(15):                                                                 # roots start at different heights, cross each other, then run out over the ground
        top = g.uniform(1.5, 3.4); t0 = -np.pi + 2 * np.pi * k / 15 + g.normal(0, .1); sw = g.uniform(-.55, .55); th = t0 + sw * np.sin(zz * g.uniform(.7, 1.3) + k) * ss(0, .6, zz) + .06 * np.sin(zz * 5 + k * 2); w = (.050 + .055 * ss(top, 0, zz)) * g.uniform(.8, 1.25); d = wrap(tt - th) * BR(zz); p = np.sqrt(np.clip(1 - (d / w) ** 2, 0, 1)) * ss(top, top - .9, zz); flare = g.uniform(.6, 1.35) * np.exp(-np.clip(zz, 0, None) / .28) ** 1.5; r += p * (w * .95) + np.exp(-(d / (w * 1.5)) ** 2) * flare * ss(top, top - .5, zz); root = np.maximum(root, ss(.05, .45, p))
    da = look(dashes(2), (tt + np.pi) / (2 * np.pi), 1 - (zz % 5.25) / 5.25) * (1 - root); strips = noise(np.c_[D[:, :2] * .5, zz * 2.6], 1.3, 8, 3); edge = np.exp(-(strips / .035) ** 2) * (1 - root); r += .006 * ss(-.05, .05, strips) * (1 - root) - .006 * da - .010 * edge; rt = noise(np.c_[D[:, :2] * 5, zz * 1.3], 1.4, 31, 4); rk = ss(.12, .0, np.abs(noise(np.c_[D[:, :2] * 6, zz * 2.0], 1.2, 32, 3))) * root; r += .004 * noise(U, 6, 9, 3) * (1 + root) + root * .013 * rt - .012 * rk; P = np.c_[D[:, :2] * r[:, None] + centre(zz)[:, :2] * .5, zz]; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    q1, q2 = noise(U, 1., 11, 4), noise(U, 5, 12, 4); c = mixc((.27, .255, .215), (.53, .515, .455), np.clip(.5 + .5 * q1 + .25 * q2, 0, 1)); c = mixc(c, (.46, .285, .150), ss(.25, .55, strips + .3 * q1) * .75); c = mixc(c, (.23, .25, .18), ss(.1, .8, -q1 + .3 * q2) * .55); c = mixc(c, (.035, .028, .024), np.clip(da * 1.1, 0, 1) * .92); c = mixc(c, (.14, .095, .06), edge * .8); rc = mixc((.055, .043, .030), (.225, .190, .135), np.clip(.48 + .35 * q1 + .3 * q2 + .45 * rt, 0, 1)); rc = mixc(rc, (.020, .015, .011), rk * .85); rc = mixc(rc, (.30, .31, .25), ss(.45, .55, noise(U, 3.5, 33, 4)) * .5); c = mixc(c, rc, root); c = mixc(c, (.050, .080, .015), np.exp(-np.clip(zz, 0, None) / .5) * ss(-.3, .4, q1) * .75); return P, F, np.clip(c, 0, 1)
INK = {}
def book(seed, h0, th, tall, pages, open_, wind=0., nu=74, nv=92):
    """One book: thin sheets fixed along a spine. Early pages lie almost flat on the trunk, later ones stand out and curl back."""
    g = np.random.default_rng(seed); V_, F_, C_, n = [], [], [], 0; I_ = []; tilt = g.normal(0, .16); u, v = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv), indexing="ij"); u, v = u.ravel(), v.ravel(); cz = centre(A([h0]))[0][:2] * .5
    for k in range(pages):
        f = k / max(pages - 1, 1); sd = 1 if g.random() < .5 + .35 * (f > .5) else -1; sd = 1 if f > .46 else -1; ff = abs(f - .46) / .54; W = tall * g.uniform(.42, .92) * (1 - .12 * ff); ht = tall * g.uniform(.55, 1.15); rag = 1 + .15 * noise(np.c_[v * 2, 0 * v + k * 1.7, 0 * v + seed], .9, 3, 5) - .20 * np.exp(-((v - g.uniform(0, 1)) / .09) ** 2) * (g.random() < .5); up_ = g.normal(0, .12) * tall; ht_ = ht * (1 + .10 * noise(np.c_[u * 1.6 + (v > .5) * 3, 0 * u + k * 1.3, 0 * u + seed], 1.0, 4, 5)) * (1 - .22 * g.random() * u ** 1.5); lift = np.radians(6 + (74 * (1 - ff) ** 1.1) * open_ + g.normal(0, 4) + wind * 13 * np.sin(k * .9 + h0 * 2)); cur = (g.uniform(.5, 1.5) + 2.1 * (g.random() < .22)) * (.6 + .5 * open_) + wind * .5 * np.sin(k * 1.3 + 1); s = np.linspace(0, 1, 60); an = lift + cur * (s ** 2.2) * (.75) - (1 - s) * .10; px = np.r_[0, np.cumsum(np.cos(an[:-1]))] / 59; pz = np.r_[0, np.cumsum(np.sin(an[:-1]))] / 59; tw = .10 * np.sin(v * 3 + k) * u ** 2; X = sd * W * rag * np.interp(u, s, px); Y = W * rag * np.interp(u, s, pz) + .012 + W * tw * .35 + W * .035 * noise(np.c_[v * 2.2, u * .8 + k, 0 * u + seed], 1.1, 7, 3) * u ** 1.5; droop = -tall * u ** 2 * (.05 + .28 * g.random() ** 2 * (1 - ff)) + up_ + sd * tilt * W * u; Rz = BR(h0) + .05; a = th + X / Rz * .92 + tilt * (v - .5) * ht / Rz; rad = Rz + Y - 0 * X; zz = h0 + (v - .5) * ht_ + droop; P = np.c_[np.cos(a) * rad + cz[0], np.sin(a) * rad + cz[1], zz]; P2 = P + 0; F = grid(nu, nv); N = vnorm(P, F); rdir = np.c_[np.cos(a), np.sin(a), 0 * a]
        thick = .0035; wr = float(g.random() < .80); ink = 0 * u; I_ += [np.c_[(u * .92 + .04 + k % 3) / 3, v * W * 0 + v, wr * ss(.05, .12, u) * ss(.99, .92, u) * ss(.01, .06, v) * ss(.99, .94, v)], np.zeros((len(u), 3))]; q = noise(np.c_[u * 2.2, v * 3, 0 * u + k * .7], 1.2, 5, 4); inner = mixc((.40, .245, .125), (.66, .50, .32), np.clip(.5 + .55 * q, 0, 1)); inner = mixc(inner, (.74, .66, .50), ss(.1, .9, u) * .35); inner = mixc(inner, (.24, .13, .065), ss(.90, 1., u) * .6 + ss(.06, 0, v) * .4 + ss(.94, 1, v) * .4); outer_ = mixc((.40, .385, .34), (.62, .605, .55), np.clip(.5 + .5 * q, 0, 1)); da = ss(.60, .78, noise(np.c_[u * .55, v * 9, 0 * u + k], 1.7, 6, 3)); outer_ = mixc(outer_, (.05, .04, .034), da * .8)
        s_ = 1. if (N * rdir).sum() > 0 else -1.; V_ += [P + N * s_ * thick / 2 - N * s_ * .0016 * ink[:, None], P - N * s_ * thick / 2]; F_ += [F + n, F[:, ::-1] + n + nu * nv]; n += 2 * nu * nv; front = inner if True else outer_; C_ += [front, outer_]
    INK[seed] = np.concatenate(I_); return np.concatenate(V_), np.concatenate(F_), np.clip(np.concatenate(C_), 0, 1)
BOOKS = [(1.72, -1.72, .92, 17, 1.), (2.95, -2.35, .56, 10, .75), (2.72, -.95, .50, 9, .95), (3.75, -1.40, 1.05, 16, .85), (4.95, -2.30, .62, 11, 1.), (5.55, -1.15, .46, 8, .7), (1.7, .4, .7, 10, .8), (3.6, 1.6, .7, 10, .9), (6.4, -1.7, .58, 10, .9), (2.3, 2.7, .7, 10, .7)]
def leaves2(tips):
    lv, lf, lc, at, R, sz, ti = foliage(tips, 7, 3); L, Fl, (u, w) = leaf((0, 0, 0), (0, 1, 0), (0, 0, 1), 1., .27, .35, (.62, .72), .0, 7, 5, 1, -.12); k = 5; g = np.random.default_rng(4); at = np.repeat(at, k, 0) + g.normal(0, .14, (len(at) * k, 3)); return L, Fl, mixc((1, 1, 1), (1.8, 1.7, 1.4), np.exp(-(w / .10) ** 2)), at, spin(len(at), g, .7), g.uniform(.10, .19, len(at)), mixc((.030, .075, .020), (.115, .185, .045), g.random(len(at)))
def page_mat():
    """Thin bark that lets light through, with the beetle work laid on as a sharp picture (three pages side by side)."""
    im = 1 - np.concatenate([tunnels(40 + i, 1000) for i in range(3)], 1); im = cv2.GaussianBlur(im, (0, 0), .7); fn = "/tmp/sp/beetles.png"; cv2.imwrite(fn, np.round(im * 255).astype(np.uint8)); m = mat("BarkPage", rough=.58, attr="Col", bump=.10, scale=160); T = m.node_tree; b = T.nodes["Principled BSDF"]; t = T.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(fn); t.image.colorspace_settings.name = "Non-Color"; t.image.pack(); q = [T.nodes.new("ShaderNodeAttribute") for _ in range(3)]
    for n, k in zip(q, ("InkU", "InkV", "Ink")): n.attribute_name = k
    cb = T.nodes.new("ShaderNodeCombineXYZ"); T.links.new(q[0].outputs["Fac"], cb.inputs[0]); T.links.new(q[1].outputs["Fac"], cb.inputs[1]); T.links.new(cb.outputs[0], t.inputs[0]); iv = T.nodes.new("ShaderNodeMath"); iv.operation = "SUBTRACT"; iv.inputs[0].default_value = 1; T.links.new(t.outputs[0], iv.inputs[1]); mu = T.nodes.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; T.links.new(iv.outputs[0], mu.inputs[0]); T.links.new(q[2].outputs["Fac"], mu.inputs[1]); mx = T.nodes.new("ShaderNodeMixRGB"); old = b.inputs["Base Color"].links[0].from_socket; T.links.new(mu.outputs[0], mx.inputs[0]); T.links.new(old, mx.inputs[1]); mx.inputs[2].default_value = (.055, .028, .016, 1); T.links.new(mx.outputs[0], b.inputs["Base Color"]); return through(m, .34, (1.25, .95, .62))
def ink(i): q = INK[i]; return dict(InkU=q[:, 0], InkV=q[:, 1], Ink=q[:, 2])
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); film = "film" in sys.argv; bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=14, sun=(43, 212), grass=60000, litter=16000, radius=11., lite=lite); S = bpy.context.scene; q = (650, 650) if lite or film else (1350, 1200); tk = bole(*q); add("Trunk", tk[0], tk[1], mat("PaperBark", rough=.62, attr="Col", bump=.25, scale=90, sss=.03), tk[2]); pm = page_mat(); nn = dict(nu=48, nv=60) if lite else {}
    for i, (h, th, tall, pg, op) in enumerate(BOOKS):
        V_, F_, C_ = book(i + 1, h, th, tall, pg, op, **nn); o = add("Book", V_, F_, pm, C_, ink(i + 1))
        if lite or film:                                                                # wind turns a few pages: two shapes, swapped back and forth, each book at its own time
            o.shape_key_add(name="Still"); S.frame_start, S.frame_end = 1, 120; S.render.fps = 30
            for nm, w in (("Gust", 1.), ("Back", -.7)): k = o.shape_key_add(name=nm); k.data.foreach_set("co", book(i + 1, h, th, tall, pg, op, w, **nn)[0].astype(np.float32).ravel())
            K = o.data.shape_keys.key_blocks; ph = (i * 13) % 40
            for fr, a, b in ((1, 0, 0), (12 + ph, 0, 0), (22 + ph, 1, 0), (36 + ph, 0, .8), (48 + ph, .45, 0), (62 + ph, 0, .2), (76 + ph, 0, 0), (120, 0, 0)): K["Gust"].value, K["Back"].value = a, b; K["Gust"].keyframe_insert("value", frame=fr); K["Back"].keyframe_insert("value", frame=fr)
    (bv, bf), tips = crown(11); sc = A([1, 1, .80]); bv = bv * sc; tips = [(t * sc, d, l) for t, d, l in tips]; add("Branches", bv, bf, mat("Branch", rough=.7, attr="Col"), mixc((.22, .20, .165), (.42, .40, .35), np.clip(.5 + .5 * noise(bv, 2, 3, 3), 0, 1))); scatter("Leaves", *leaves2(tips), through(mat("FigLeaf", rough=.35, attr="Col"), .35))
    g = np.random.default_rng(5); V_, F_, C_, K_, n = [], [], [], [], 0                         # fallen pages round the foot
    for i in range(16): v, f, c = book(60 + i, 0., 0., .5, 1, .3, nu=30, nv=36); v = v - v.mean(0); M = np.array(Matrix.Rotation(g.uniform(0, 7), 3, "Z") @ Matrix.Rotation(g.normal(0, .15), 3, "X") @ Matrix.Rotation(np.radians(90), 3, "Y")); v = v @ M.T * g.uniform(.6, 1); a, r = g.uniform(0, 7), g.uniform(1.5, 3.6); p = A([r * np.cos(a), r * np.sin(a)]); v = v + A([p[0], p[1], float(ground_z(*p)) - v[:, 2].min() + .005]); V_.append(v); F_.append(f + n); C_.append(c); K_.append(INK[60 + i]); n += len(v)
    INK[0] = np.concatenate(K_); add("FallenPages", np.concatenate(V_), np.concatenate(F_), pm, np.concatenate(C_), ink(0))
    if lite: S.frame_set(1); ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    S.view_settings.exposure = .40; size = (int(900 * z), int(1200 * z))
    if film: [(S.frame_set(fr), photo(out.replace(".png", "_%02d.png" % fr), (-.9, -3.6, 2.3), (0, -.4, 2.5), 34, size, spp, 5.)) for fr in (1, 22, 36, 60)]; sys.exit()
    photo(out, (-.9, -6.6, 1.65), (.05, 0, 3.1), 28, size, spp, 4., (0, -.9, 2.4)); photo(out.replace(".png", "_page.png"), (-.42, -2.35, 1.85), (-.02, -.7, 1.72), 44, size, spp, 4., (0, -1.05, 1.75))
