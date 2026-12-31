"""
hook_points.py  -  things earlier runners left behind that a hook can hold.
ring:  an iron mooring ring set into the cliff. A chiselled seat, rust running down the rock, a cut rope still tied to it, and a scratch for everyone who made it this far.
The gold lichen is the sign for "you can hook this" everywhere in the game.
bell:  a bronze bell on an old beam. Hook the beam and the bell rings: runners used it to tell the others somebody had made it across.
Run: python3 hook_points.py ring|bell <picture or blend> <size> <samples>
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Plants", "Gas")); from hangwell import *
def metal_mat(name):
    """Iron or bronze: how shiny and how metallic each spot is comes from the paint (Met, Ro)."""
    m = mat(name, attr="Col", bump=.25, scale=420, spec=.5); T = m.node_tree; I = T.nodes["Principled BSDF"].inputs
    for at, k in (("Met", "Metallic"), ("Ro", "Roughness")): q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = at; T.links.new(q.outputs["Fac"], I[k])
    return m
def box(half, r, n=70):
    """A block with rounded edges, as one closed skin."""
    h = A(half); s = np.linspace(-1, 1, n); U, W = np.meshgrid(s, s, indexing="ij"); V_, F_, k = [], [], 0; g_ = grid(n, n)
    for ax in range(3):
        for sg in (-1, 1): p = np.empty((n * n, 3)); p[:, ax] = sg; p[:, (ax + 1) % 3] = U.ravel(); p[:, (ax + 2) % 3] = W.ravel(); V_.append(p); F_.append((g_ if sg > 0 else g_[:, ::-1]) + k); k += n * n
    p = np.concatenate(V_) * h; q = np.clip(p, -(h - r), h - r); d = p - q; v = q + r * d / (np.linalg.norm(d, axis=1, keepdims=True) + 1e-12); u, inv = np.unique(np.round(v, 6), axis=0, return_inverse=True); f = inv.ravel()[np.concatenate(F_)]
    N = vnorm(u, f); return (u, f) if (N * u).sum() > 0 else (u, f[:, ::-1])
def iron(v, f, seed, wear=0., size=1., grime=0.):
    """Hammered, pitted, rusted; bare steel where it rubs. Returns points, paint, metal, roughness."""
    N = vnorm(v, f); P = v / size; q = np.random.default_rng(seed).uniform(-50, 50, 3); lo, md, hi = noise(P + q, 5, seed, 3), noise(P + q, 26, seed + 1, 4), noise(P + q, 95, seed + 2, 3); pit = ss(.10, .55, md + .35 * hi); w = np.clip(np.asarray(wear) * np.ones(len(v)), 0, 1); w = np.clip(w * 1.5 - .45 * (.5 + .5 * md) - .25 * pit, 0, 1)
    d = size * (.0032 * lo + .0015 * md * (1 - w) + .0005 * hi * (1 - w) - .0026 * pit * (1 - w)); flake = ss(.12, .20, noise(P + q, 11, seed + 3, 4)) * (1 - w); d += size * .0011 * flake
    c = mixc((.036, .022, .017), (.125, .052, .024), np.clip(.5 + .6 * md + .3 * lo, 0, 1)); c = mixc(c, (.205, .098, .044), ss(.15, .7, hi * .6 + lo) * .6); c = mixc(c, (.040, .032, .030), flake * .65); c = mixc(c, (.026, .015, .012), pit * .75); c = mixc(c, (.33, .315, .30), w); c = mixc(c, (.075, .066, .052), np.asarray(grime) * .7); return v + N * d[:, None], np.clip(c, 0, 1), np.clip(.15 + .30 * flake + .85 * w, 0, 1), np.clip(.86 - .22 * flake - .52 * w + .08 * hi, .2, 1)
def rope(X, r, seed=1, n=None, twist=None, old=1.):
    """Three strands laid round each other, each made of twisted yarns, with loose fibres. X = the middle line."""
    g = np.random.default_rng(seed); L = np.linalg.norm(np.diff(X, axis=0), axis=1).sum(); n = n or int(max(60, L / r * 5)); X = spline(X, n) if len(X) != n else X; T = np.gradient(X, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); a = unit(np.cross(T[0], (.3, .2, .9))); U = [a]
    for t in T[1:]: a = unit(a - (a @ t) * t); U.append(a)
    U = A(U); W = np.cross(T, U); s = np.linspace(0, L, n); tw = twist or 2 * np.pi / (r * 7.2); parts_, cols = [], []
    for k in range(3):
        an = s * tw + 2 * np.pi * k / 3; mid = X + (U * np.cos(an)[:, None] + W * np.sin(an)[:, None]) * r * .52; v, f = tube(mid, r * .56, 26); N = vnorm(v, f); m = len(v) - 2; ang = np.tile(np.linspace(0, 2 * np.pi, 26, endpoint=False), n); u = np.repeat(s, 26); yarn = np.cos(ang * 9 - u * tw * 2.1); yarn = np.r_[yarn, 0, 0]; q = noise(v / r, .35, seed + k, 3); v = v + N * (r * (.050 * yarn + .05 * q))[:, None]
        c = mixc((.105, .080, .050), (.300, .245, .160), np.clip(.55 + .30 * yarn + .45 * q, 0, 1)); c = mixc(c, (.215, .205, .180), old * ss(-.1, .6, noise(v / r, .12, seed + 9, 3)) * .6); c = mixc(c, (.06, .05, .035), ss(.25, .7, noise(v / r, .09, seed + 5, 3)) * .5); parts_.append((v, f)); cols.append(c)
    v, f = join(parts_); return v, f, np.concatenate(cols), X, T
def fuzz(v, f, k, g, L=.014, col=(.36, .30, .20)):
    p = Pelt(); i = g.choice(len(v), k); N = vnorm(v, f)[i]; p.grow(v[i], N, g.normal(0, 1, (k, 3)), g.uniform(.3, 1., k) * L, A(col) * g.uniform(.6, 1.2, (k, 1)), .00022, lift=.8, curl=.55, k=5, clump=.1, rng=g); return p
def fray(end, d, r, g, col=(.36, .30, .20), k=420, L=.13):
    """A cut end: the yarns let go of each other."""
    p = Pelt(); a = g.uniform(0, 2 * np.pi, k); rr = r * np.sqrt(g.random(k)); u = unit(np.cross(d, (.3, .9, .1))); w = np.cross(d, u); o = u * np.cos(a)[:, None] + w * np.sin(a)[:, None]; N = d + o * (g.uniform(.05, .75, k) ** 1.5)[:, None]; N /= np.linalg.norm(N, axis=1, keepdims=True); p.grow(end + o * rr[:, None], N, o + g.normal(0, .4, (k, 3)), g.uniform(.45, 1., k) * L, A(col) * g.uniform(.55, 1.2, (k, 1)), .0006, lift=1., curl=.20, droop=.35, k=9, clump=.55, rng=g); return p
def wall(z0, seat, seed=3, half=(1.0, 1.1), res=(1300, 1430), tally=(-.62, .02), clear=None):
    """The cliff, with a fine patch round (0, z0): a flat seat cut by a chisel, and the scratches runners leave. clear = (x, z, radius) where the rock is worn back so nothing sticks into the ring."""
    V_, F, c, N, mo = cliff(seed); n = 760; x, z = V_.reshape(n, n, 3)[:, 0, 0], V_.reshape(n, n, 3)[0, :, 2]; i0, i1 = np.searchsorted(x, -half[0]), np.searchsorted(x, half[0]); j0, j1 = np.searchsorted(z, z0 - half[1]), np.searchsorted(z, z0 + half[1]); keep = np.ones((n - 1, n - 1), bool); keep[i0 + 1:i1 - 1, j0 + 1:j1 - 1] = False; F1 = F[keep.ravel()]; a, b = res
    v2, f2, cc, _, m2 = cliff(seed, (x[i0], x[i1], z[j0], z[j1]), res); X, Z, y = v2[:, 0], v2[:, 2], v2[:, 1].copy(); P3 = np.c_[X, Z, 0 * X]; g = np.random.default_rng(7); rim = ss(0, .10, np.minimum(np.minimum(X - x[i0], x[i1] - X), np.minimum(Z - z[j0], z[j1] - Z)))
    y -= rim * (.004 * noise(P3, 24, 41, 4) + .0016 * noise(P3, 90, 42, 3)); near = (np.abs(X) < seat[0]) & (np.abs(Z - z0) < seat[1]); y0 = np.percentile(y[near], 30); wob = noise(P3, 3.5, 43, 3)
    if clear: q = ss(clear[2] * 1.35, clear[2] * .95, np.hypot(X - clear[0], Z - clear[1]) + .05 * wob); lim = y0 + .006 + .012 * noise(P3, 5, 48, 4); k = .02; y = y + q * (np.logaddexp(y / k, lim / k) * k - y)
    fl = ss(1.22, .98, np.maximum(np.abs(X) / seat[0], np.abs(Z - z0) / seat[1]) + .10 * wob); tool = np.abs(((X * .62 + Z * .78) / .021 + 1.4 * noise(P3, 6, 44, 2)) % 1 - .5) * 2; y = y * (1 - fl) + fl * (y0 + .0035 * tool + .003 * noise(P3, 30, 45, 3)); cc = mixc(cc, (.30, .285, .255), np.clip(fl * (.35 + .3 * noise(P3, 7, 46, 3)), 0, 1) * .55); cc = cc * (1 - .30 * fl * (1 - tool))[:, None]
    if tally:                                                                            # fours with a stroke through them, all by different hands
        tx, tz = tally; tz += z0; w_ = ss(.36, .24, np.maximum(np.abs(X - tx - .02), np.abs(Z - tz)) + .05 * wob); ys = np.median(y[w_ > .5]); y = y + w_ * .85 * (ys + .010 * noise(P3, 5, 49, 4) - y); cc = mixc(cc, (.21, .20, .18), w_ * .45); m2 = m2 * (1 - w_)
        for r_ in range(4):
            xx = tx - .20 + g.uniform(-.03, .03)
            for k in range(3 if r_ < 3 else 2):
                zc = tz + .20 - r_ * .135 + g.normal(0, .008); h = g.uniform(.034, .046); st = [((xx + m * .024 + g.normal(0, .002), zc + h * g.uniform(.8, 1.1)), (xx + m * .024 + g.normal(0, .004), zc - h * g.uniform(.8, 1.1))) for m in range(4 if not (r_ == 3 and k == 1) else 2)]; st += [((xx - .016, zc - h * .5), (xx + .088, zc + h * .6))] if len(st) == 4 else []; old = g.uniform(.2, .9)
                for (ax_, az), (bx, bz) in st: d = A([bx - ax_, bz - az]); t = np.clip(((X - ax_) * d[0] + (Z - az) * d[1]) / (d @ d), 0, 1); r2 = np.hypot(X - ax_ - t * d[0], Z - az - t * d[1]) + .0010 * noise(P3, 60, 47, 2); w = .0034 * (.5 + .9 * np.sin(np.pi * np.clip(t * .8 + .1, 0, 1))); s = np.exp(-(r2 / w) ** 2); y += .0065 * s; cc = mixc(cc, mixc((.52, .50, .46), (.24, .22, .19), old), s * .9)
                xx += .145 + g.uniform(-.01, .02)
    v2 = np.c_[X, y - .0015 * rim, Z]; O = V_; return (V_, F1, c, N, np.where((np.abs(O[:, 0]) < half[0]) & (np.abs(O[:, 2] - z0) < half[1]), 0, mo)), (v2, f2, np.clip(cc, 0, 1), np.clip(m2 * (1 - fl), 0, None)), y0
def lichen(v, f, w, k, g, L=.011):
    """The gold sign: tiny lobes, thick in the corners, glowing a little."""
    i = g.choice(len(v), k, p=w / w.sum()); N = vnorm(v, f)[i]; p = Pelt(); p.grow(v[i], N, g.normal(0, 1, (k, 3)), g.uniform(.35, 1., k) * L, A([.62, .40, .10]) * g.uniform(.7, 1.15, (k, 1)), .0013, lift=1., curl=.35, k=4, clump=.5, rng=g); p.make(bpy.data.materials.get("GoldLichen") or mat("GoldLichen", rough=.6, attr="Col", glow=(1., .62, .18, .55)))
def ring(g, y0, z0, fe, hemp):
    R, tr, er = .37, .040, .034; out_ = lambda name, v, f, seed, wear=0., par=None, **k: (lambda q: (add(name, q[0], f, fe, q[1], dict(Met=q[2], Ro=q[3])), q[0]))(iron(v, f, seed, wear, **k))
    v, f = box((.205, .017, .165), .010, 150); v = v * A([1, 1, 1]) + A([0, y0 - .010, z0]); v[:, 0] += .006 * noise(v, 6, 61, 2); v[:, 2] += .006 * noise(v, 6, 62, 2); plate = (out_("Plate", v, f, 11, .55 * ss(.17, .205, np.abs(v[:, 0])) * (noise(v, 9, 63, 3) > 0))[1], f)
    for k, (sx, sz) in enumerate(((-1, -1), (-1, 1), (1, -1), (1, 1))):                       # square hand-made bolts, one of them lost
        c = A([sx * .155, y0 - .036, z0 + sz * .118])
        if k == 2: continue
        v, f = box((.022, .013, .022), .006, 40); M = np.array(Matrix.Rotation(g.uniform(0, 1.5), 3, "Y")); v = v * (1 - .25 * ss(.0, -.013, v[:, 1]))[:, None] @ M.T + c; out_("Bolt", v, f, 20 + k, .4)
    t = np.linspace(0, 1, 90); a = np.pi * t; path = np.r_[[(0, y0 + .02, z0 + .088)], np.c_[0 * a, y0 - .105 - .088 * np.sin(a), z0 + .088 * np.cos(a)], [(0, y0 + .02, z0 - .088)]]; X = spline(path, 130); s = np.linspace(0, 1, 130); v, f = tube(X, er * (1 + .22 * np.exp(-((s - .0) / .12) ** 2) + .22 * np.exp(-((s - 1) / .12) ** 2)), 48, up=(1, 0, 0)); eye = (out_("Eye", v, f, 31, .95 * np.exp(-(((v[:, 2] - z0 + .055) / .03) ** 2 + ((v[:, 1] - y0 + .125) / .05) ** 2)))[1], f)
    # the ring itself: hangs on the eye, leans on the rock. Bright where ropes have run
    piv = A([0, y0 - .125, z0 - .088 + er + tr * .92]); a = np.linspace(0, 2 * np.pi, 300, endpoint=False); n = 56; b = np.linspace(0, 2 * np.pi, n, endpoint=False); aa, bb = np.repeat(a, n), np.tile(b, 300); wr = np.exp(-(((aa - np.pi) + .16) / .42) ** 2); top = np.exp(-(np.minimum(aa, 2 * np.pi - aa) / .17) ** 2); inner = np.clip(-np.cos(bb), 0, 1); r_ = tr * (1 - .20 * wr * inner ** 2 - .16 * top * inner ** 2) * (1 + .035 * np.sin(aa * 5 + 1)); rad = R * (1 + .018 * np.cos(2 * aa + .6)) + r_ * np.cos(bb); P = np.stack([rad * np.sin(aa), r_ * np.sin(bb), rad * np.cos(aa) - R], 1); i = np.arange(300 * n).reshape(300, n); j, k = np.roll(i, -1, 0), np.roll(i, -1, 1); F = np.stack([i, j, np.roll(j, -1, 1), k], -1).reshape(-1, 4); F = F if (vnorm(P, F) * np.stack([np.cos(bb) * np.sin(aa), np.sin(bb), np.cos(bb) * np.cos(aa)], 1)).sum() > 0 else F[:, ::-1]
    P2, c, me, ro = iron(P, F, 41, np.clip(1.05 * wr * (.35 + .75 * inner) + .9 * top * inner, 0, 1)); o = add("Ring", P2, F, fe, c, dict(Met=me, Ro=ro)); lean = np.radians(5.2); o.location = piv; o.rotation_euler = (lean, 0, 0)
    # what is left of somebody's rope: three turns, a hitch, a cut tail
    r = .017; at = np.pi - .52; cR = lambda th: A([R * np.sin(th), 0, R * np.cos(th) - R]); H = []
    for u in np.linspace(0, 3.35, 90): th = at + (u - 1.6) * .105; e = A([np.sin(th), 0, np.cos(th)]); b_ = -2 * np.pi * u + .4; H.append(cR(th) + (e * np.cos(b_) + A([0, 1, 0]) * np.sin(b_)) * (tr + r * .93))
    last = H[-1]; dv = unit(H[-1] - H[-2]); H = np.r_[H, [last + dv * .05 + A([.004, -.012, -.035]), last + A([.012, -.020, -.17]), last + A([-.022, -.004, -.38]), last + A([.018, .004, -.60]), last + A([-.004, .0, -.74])]]; v, f, c, X, T = rope(spline(H, 620), r, 5, 620); q = add("OldRope", v, f, hemp, np.clip(c, 0, 1)); q.parent = o; hs = [fuzz(v, f, 5200, g), fray(X[-1], T[-1], r * .9, g)]
    tail = A([H[0], H[0] + unit(H[0] - H[1]) * .04 + A([0, -.012, -.01]), H[0] + A([.030, -.03, -.09]), H[0] + A([.036, -.018, -.17])]); v, f, c, X, T = rope(tail, r, 8); q = add("OldRopeTail", v, f, hemp, np.clip(c, 0, 1)); q.parent = o; hs += [fuzz(v, f, 1500, g), fray(X[-1], T[-1], r * .9, g, L=.09)]
    hm = mat("Fibre", rough=.75, attr="Col")
    for h_ in hs:
        b4 = set(bpy.data.objects); h_.make(hm)
        for z_ in set(bpy.data.objects) - b4: z_.parent = o
    # it swings when a hook lands: a small push, dying away
    S = bpy.context.scene; S.frame_start, S.frame_end = 1, 120; S.render.fps = 24
    for fr in range(1, 121, 3): u = (fr - 6) / 24; k = 0 if u < 0 else np.exp(-u * 1.1) * np.sin(u * 7.2); o.rotation_euler = (lean + .20 * abs(k), .30 * k, 0); o.keyframe_insert("rotation_euler", frame=fr)
    S.frame_set(1); return plate, eye
def beam(p0, d, L, half, seed, worn=(), n=1000, m=540):
    """An old squared timber: axe marks, corners rounded off, long drying cracks, rings and splits on the cut end. worn = places along it where ropes have run."""
    g = np.random.default_rng(seed); p0, d = A(p0), unit(A(d)); u = unit(np.cross(d, (0, 0, 1.))); w = np.cross(u, d); s = np.linspace(0, 1, n); a = np.linspace(0, 2 * np.pi, m, endpoint=False); S_, An = np.repeat(s * L, m), np.tile(a, n); ca, sa = np.cos(An), np.sin(An); e = 5.5; k = (np.abs(ca) ** e + np.abs(sa) ** e) ** (-1 / e); Q = np.c_[k * ca * half[0], k * sa * half[1]]; P3 = np.c_[S_ * .55, Q * 5.]
    big = noise(np.c_[S_, 0 * S_, 0 * S_], .35, seed, 2); bend = np.c_[.010 * big, .008 * noise(np.c_[S_, 0 * S_, 0 * S_], .3, seed + 1, 2)]; adze = np.abs(((S_ / .21 + 1.7 * noise(np.c_[S_ * .5, Q * 3], 1.3, seed + 2, 2)) % 1) - .5) * 2; grain = noise(np.c_[S_ * .9, Q * 60], 1., seed + 3, 4); q2 = noise(P3, 1.4, seed + 4, 3); fib = noise(np.c_[S_ * 1.6, Q * 130], 1., seed + 7, 3); h = -.0032 * adze ** 6 + .0014 * grain + .0011 * fib + .003 * q2; cr = np.zeros(len(S_)); r_ = np.hypot(*Q.T)
    for c_ in range(15):                                                                 # drying cracks: they wander, start and stop, and open widest in the middle
        a0 = g.choice([0, .5, 1, 1.5]) * np.pi + g.normal(0, .33); s0 = L if c_ < 6 else g.uniform(.1, .95) * L; ln = g.uniform(.35, 1.3) * (1. if c_ < 6 else .7); t = (S_ - s0) / ln; mid = a0 + .07 * noise(np.c_[S_, 0 * S_ + c_, 0 * S_], 1.3, seed + 20 + c_, 3) + .03 * (S_ - s0); da = (An - mid + np.pi) % (2 * np.pi) - np.pi; wd = g.uniform(.0025, .0065) * np.sqrt(np.clip(1 - t ** 2, 0, 1)); x = np.abs(da * r_) / (wd + 1e-5); cr = np.maximum(cr, np.exp(-x ** 2) * (wd > 3e-4))
    h -= .022 * cr; rub = np.zeros(len(S_))
    for ws in worn: rub = np.maximum(rub, np.exp(-((S_ - ws) / .034) ** 2) * ss(-.4, .5, sa))
    h -= .017 * rub * (.6 + .4 * np.abs(ca)); nd = np.c_[np.abs(ca) ** (e - 1) * np.sign(ca), np.abs(sa) ** (e - 1) * np.sign(sa)]; nd /= np.linalg.norm(nd, axis=1, keepdims=True); endr = ss(L - .03, L, S_); Q2 = Q + nd * h[:, None]; Q2 *= (1 - .05 * endr ** 2)[:, None]; P = p0 + d * S_[:, None] + u * (Q2[:, :1] + bend[:, :1]) + w * (Q2[:, 1:] + bend[:, 1:])
    c = mixc((.155, .145, .130), (.300, .285, .255), np.clip(.5 + .32 * grain + .38 * fib + .3 * q2, 0, 1)); c = mixc(c, (.135, .095, .062), ss(.0, .7, q2 + .4 * noise(P3, .5, seed + 5, 2)) * .65); c = mixc(c, (.060, .075, .030), ss(.35, .8, noise(P3, 2.4, seed + 6, 3) + .35 * sa) * .55); c = c * (1 - .12 * adze ** 6)[:, None]; c = mixc(c, (.022, .016, .011), np.clip(cr * 1.2, 0, 1)); c = mixc(c, (.215, .125, .060), np.clip(rub * 1.1 - .2 * np.clip(grain, 0, 1), 0, 1) * .9)
    i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); ro = np.clip(.88 - .42 * rub, .3, 1)
    if (vnorm(P, F) * (u * nd[:, :1] + w * nd[:, 1:])).sum() < 0: F = F[:, ::-1]
    # the cut end: rings round a heart that is not in the middle, and splits running out from it
    k_ = 120; rr = np.linspace(1, 0, k_); rim = Q2[-m:]; heart = A([.22 * half[0], -.18 * half[1]]); E = (rim[None] * rr[:, None, None] + heart * (1 - rr)[:, None, None]).reshape(-1, 2); dst = np.hypot(*(E - heart).T); an = np.arctan2(*(E - heart).T); rn = (dst + .010 * np.sin(dst * 90) * .35) / .0062 + .9 * noise(np.c_[E * 4, 0 * E[:, :1]], 1., seed + 8, 2); rg = (rn % 1) ** 2; sp = np.zeros(len(E))
    for q in range(6): a0 = g.uniform(-np.pi, np.pi); da = (an - a0 - .10 * noise(np.c_[dst * 20, 0 * dst, 0 * dst], 1., 90 + q, 2) + np.pi) % (2 * np.pi) - np.pi; wd = g.uniform(.0010, .0032) * ss(.0, .05, dst) * ss(g.uniform(.10, .30), .02, dst * (q > 3)); sp = np.maximum(sp, np.exp(-(da * dst / (wd + 1e-5)) ** 2) * (wd > 2e-4))
    rough_ = noise(np.c_[E * 55, 0 * E[:, :1]], 1., seed + 12, 3); dep = .0007 * rg + .0011 * rough_ - .014 * sp + .004 * noise(np.c_[E * 14, 0 * E[:, :1]], 1., seed + 9, 3) - .012 * ss(.80, 1., np.repeat(rr, m)) ** 2 + .012; dep[:m] = 0; X = p0 + d * (L + dep)[:, None] + u * (E[:, :1] + bend[-1, 0]) + w * (E[:, 1:] + bend[-1, 1]); ce = mixc((.070, .052, .036), (.250, .215, .165), np.clip(.45 + .32 * (rg - .4) + .25 * rough_ + .3 * noise(np.c_[E * 7, 0 * E[:, :1]], 1., seed + 10, 3), 0, 1)); ce = mixc(ce, (.015, .011, .008), np.clip(sp * 1.2, 0, 1)); i = np.arange(k_ * m).reshape(k_, m); j = np.roll(i, -1, 1); F2 = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4)
    if (vnorm(X, F2) @ d).mean() < 0: F2 = F2[:, ::-1]
    return (P, F, np.clip(c, 0, 1), dict(Ro=ro, Met=0 * ro)), (X, F2, np.clip(ce, 0, 1), dict(Ro=0 * dst + .9, Met=0 * dst)), (u, w, d), rub
def torus(R, r, squash=1., n=200, k=36):
    t = np.linspace(0, 2 * np.pi, n, endpoint=False); b = np.linspace(0, 2 * np.pi, k, endpoint=False); tt, bb = np.repeat(t, k), np.tile(b, n); q = R + r * np.cos(bb); P = np.stack([q * np.cos(tt), r * np.sin(bb), q * np.sin(tt) + np.sign(np.sin(tt)) * R * (squash - 1)], 1); i = np.arange(n * k).reshape(n, k); j, l = np.roll(i, -1, 0), np.roll(i, -1, 1); F = np.stack([i, j, np.roll(j, -1, 1), l], -1).reshape(-1, 4); O = np.stack([np.cos(bb) * np.cos(tt), np.sin(bb), np.cos(bb) * np.sin(tt)], 1); return P, (F if (vnorm(P, F) * O).sum() > 0 else F[:, ::-1])
def bell(H, seed=1):
    """A plain cast bronze bell, no writing on it: a shape of our own, waisted, with a thick lip that has been struck for a very long time. Origin = top of the crown."""
    o = np.array([(0, 0), (.10, -.002), (.20, -.020), (.262, -.062), (.285, -.12), (.292, -.20), (.300, -.34), (.318, -.50), (.350, -.66), (.392, -.80), (.430, -.90), (.446, -.955), (.440, -.985), (.418, -1.)]); q = np.array([(.392, -.985), (.372, -.93), (.335, -.80), (.292, -.62), (.262, -.42), (.248, -.20), (.215, -.10), (.0, -.075)]); pr = np.r_[spline(np.c_[o, 0 * o[:, :1]], 520)[:, :2], spline(np.c_[np.r_[o[-1:], q], np.zeros((9, 1))], 260)[1:, :2]]; n, m = len(pr), 420; z = pr[:, 1].copy(); r = np.clip(pr[:, 0].copy(), 0, None); out = np.arange(n) < 520
    for z0, h, wd in ((-.125, .010, .007), (-.150, .006, .005), (-.60, .007, .006), (-.625, .011, .008), (-.65, .007, .006), (-.885, .008, .008)): r += out * h * np.exp(-((z - z0) / wd) ** 2)
    t = np.linspace(0, 2 * np.pi, m, endpoint=False); tt = np.tile(t, n); R, Z = np.repeat(r, m), np.repeat(z, m); O = np.repeat(out, m); bump = np.zeros(n * m)
    kk = 14; ph = (tt * kk / (2 * np.pi)) % 1 - .5; zz = (Z + .40) / .20; petal = np.exp(-((np.abs(ph) - .30 * np.sqrt(np.clip(1 - np.abs(zz) ** 1.6, 0, 1))) / .035) ** 2) * (np.abs(zz) < 1); rib = np.exp(-(ph / .028) ** 2) * ss(1., .55, np.abs(zz)); bump = O * .0075 * np.maximum(petal, .8 * rib)      # a ring of plain leaf shapes round the waist
    R = R + bump; P = np.stack([R * np.cos(tt), R * np.sin(tt), Z], 1) * H; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4); N = vnorm(P, F); mid = O & (np.abs(Z + .4) < .2)
    if (N[mid] * np.stack([np.cos(tt), np.sin(tt), 0 * tt], 1)[mid]).sum() < 0: F = F[:, ::-1]; N = -N
    U = P / H; n1, n2, n3 = noise(U, 1.6, seed, 4), noise(U, 9, seed + 1, 4), noise(U, 40, seed + 2, 3); run = noise(np.c_[np.cos(tt) * 1.5 + .10 * n1, np.sin(tt) * 1.5, Z * .55 + .10 * n2], 1.5, seed + 3, 5) + .25 * n1; relief = np.clip(bump / .0075, 0, 1); band = np.zeros(n)
    for z0 in (-.1375, -.612, -.638, -.66, -.59): band += np.exp(-((z - z0) / .006) ** 2)
    ver = np.clip(ss(-.10, .55, run + .35 * n2) * .9 + O * np.repeat(np.clip(band, 0, 1), m) * .5, 0, 1) * (1 - .6 * relief); struck = O * np.exp(-((Z + .945) / .035) ** 2) * (.35 + .65 * np.maximum(np.exp(-(((tt - 4.1 + np.pi) % (2 * np.pi) - np.pi) / .5) ** 2), np.exp(-(((tt - .96 + np.pi) % (2 * np.pi) - np.pi) / .5) ** 2))); polish = np.clip(struck * 1.2 + .45 * relief * ss(-.4, .5, n1) - .25 * np.clip(n2, 0, 1), 0, 1)
    c = mixc((.045, .032, .020), (.120, .078, .040), np.clip(.5 + .5 * n2 + .3 * n3, 0, 1)); c = mixc(c, mixc((.085, .190, .150), (.215, .350, .285), np.clip(.5 + .6 * n3 + .3 * n2, 0, 1)), ver * .80); c = mixc(c, (.52, .355, .155), polish * .85); c = mixc(c, (.030, .026, .020), (~O) * .75); P = P + N * (H * (.0022 * n2 + .0009 * n3 + .0014 * ver * n3 - .0045 * np.exp(-((n1 - .75) / .12) ** 2) * O))[:, None]
    return P, F, np.clip(c, 0, 1), dict(Met=np.clip(.80 - .75 * ver + .2 * polish, 0, 1) * np.where(O, 1, .5), Ro=np.clip(.52 + .36 * ver - .26 * polish + .08 * n3, .2, 1))
def bell_beam(g, y0, z0, fe, hemp, wd, rk):
    d = unit(A([-.30, -1., .05])); L = 3.65; root = A([.02, y0 + .55, z0]) - d * .90; W = (.115, .125); body, end, (u, w, d), rub = beam(root, d, L, W, 3, worn=(L - .16, L - .235, L - .33)); add("Beam", *body[:2], wd, body[2], body[3]); add("BeamEnd", *end[:2], wd, end[2], end[3]); top = root + d * 2.45 - w * .11; foot = root + d * 1.35 + A([0, 0, -1.02]); foot = foot - unit(top - foot) * .75; b2, e2, _, _ = beam(foot, top - foot, np.linalg.norm(top - foot), (.075, .070), 8, n=600, m=260); add("Brace", *b2[:2], wd, b2[2], b2[3])
    # an iron strap over the beam carries the bell; wooden pegs hold the brace
    hs = L - .62; sec = body[0].reshape(1000, 540, 3)[int(hs / L * 999)]; c0 = (sec @ np.stack([u, d, w], 1)); lo_, hi_ = c0.min(0), c0.max(0); mid = (lo_ + hi_) / 2; W = ((hi_[0] - lo_[0]) / 2 - .006, (hi_[2] - lo_[2]) / 2 - .006); M = np.stack([u, d, w], 1); c0 = M @ mid; a = np.linspace(0, 2 * np.pi, 400, endpoint=False); e = 5.5; k = (np.abs(np.cos(a)) ** e + np.abs(np.sin(a)) ** e) ** (-1 / e); ringp = np.stack([k * np.cos(a) * (W[0] + .010), 0 * a, k * np.sin(a) * (W[1] + .010)], 1); prof = np.linspace(-1, 1, 24); V_ = []
    for s_, o_ in [(q, 0) for q in np.linspace(-1, 1, 18)] + [(q, 1) for q in np.linspace(1, -1, 18)]: V_.append(ringp * (1 + (.030 if o_ == 0 else -.03)) + A([0, .030 * s_, 0]))
    V_ = np.stack(V_, 1); nn = V_.shape[1]; i = np.arange(400 * nn).reshape(400, nn); j, l = np.roll(i, -1, 0), np.roll(i, -1, 1); F = np.stack([i, j, np.roll(j, -1, 1), l], -1).reshape(-1, 4); P = V_.reshape(-1, 3); O = np.tile(np.r_[np.ones(18), -np.ones(18)], 400); F = F if (vnorm(P, F) * P * O[:, None]).sum() > 0 else F[:, ::-1]; q = iron(P @ M.T + c0, F, 51, 0.); add("Strap", q[0], F, fe, q[1], dict(Met=q[2], Ro=q[3]))
    down = A([0, 0, -1.]); y = c0 - w * (W[1] + .018); links = []; r1 = .034; pos = y + down * .030; turn = np.arctan2(d[1], d[0])
    for k_ in range(3): v, f = torus(r1, .0095, 1.45); Rz = np.array(Matrix.Rotation(turn + (np.pi / 2 if k_ % 2 else 0), 3, "Z")); links.append((v @ Rz.T, f, pos.copy())); pos = pos + down * .0755
    piv = links[0][2] + A([0, 0, .03]); em = bpy.data.objects.new("BellSwing", None); bpy.context.scene.collection.objects.link(em); em.location = piv; kids = []
    for k_, (v, f, p) in enumerate(links): q = iron(v + p - piv, f, 60 + k_, .35, size=.4); kids.append(add("Link", q[0], f, fe, q[1], dict(Met=q[2], Ro=q[3])))
    H = .56; crown = links[-1][2] + down * (.0492 + .052); v, f = torus(.040, .0165, 1.15); Rz = np.array(Matrix.Rotation(turn + np.pi / 2, 3, "Z")); bz = mat("Bronze"); bpy.data.materials.remove(bz); bz = metal_mat("Bronze"); P, F, c, ex = bell(H); v = v @ Rz.T + crown - piv + A([0, 0, .012]); nz = noise(v, 40, 5, 3); kids.append(add("Crown", v, f, bz, mixc((.06, .042, .026), (.13, .20, .16), np.clip(.4 + .6 * nz, 0, 1)), dict(Met=np.clip(.6 - .4 * nz, 0, 1), Ro=0 * nz + .6))); kids.append(add("Bell", P + crown - piv + A([0, 0, -.036]), F, bz, c, ex))
    v, f = tube(spline([(0, 0, -.10 * H), (.002, 0, -.5 * H), (0, 0, -.86 * H)], 40), .011, 20); b_, bf = box((.030, .030, .036), .029, 40); vv, ff = join([(v, f), (b_ + A([0, 0, -.90 * H]), bf)]); q = iron(vv, ff, 71, .2, size=.5); cl = add("Clapper", q[0], ff, fe, q[1], dict(Met=q[2], Ro=q[3])); cl.location = crown - piv + A([0, 0, -.036]); X0 = A([0, 0, -.96 * H]); ropep = [X0 + A([0, 0, .02]), X0 + A([.004, 0, -.12]), X0 + A([-.012, .006, -.34]), X0 + A([.006, -.004, -.58]), X0 + A([.0, 0, -.80])]; v, f, c, X, T = rope(ropep, .0105, 4); rp = add("BellRope", v, f, hemp, np.clip(c, 0, 1)); rp.parent = cl; hm = mat("Fibre", rough=.75, attr="Col")
    for h_ in (fuzz(v, f, 3000, g, .009), fray(X[-1], T[-1], .010, g, L=.10)):
        b4 = set(bpy.data.objects); h_.make(hm)
        for z_ in set(bpy.data.objects) - b4: z_.parent = cl
    for q in kids + [cl]: q.parent = em
    S = bpy.context.scene; S.frame_start, S.frame_end = 1, 144; S.render.fps = 24; ax = V(u) if False else V((d[1], -d[0], 0))
    for fr in range(1, 145, 3):                                                          # a rope snaps tight on the beam: the bell swings and the clapper lags behind it
        t = (fr - 6) / 24; k = 0 if t < 0 else np.exp(-t * .55) * np.sin(t * 5.2); k2 = 0 if t < .05 else np.exp(-t * .55) * np.sin(t * 5.2 - 1.1)
        em.rotation_mode = cl.rotation_mode = "AXIS_ANGLE"; em.rotation_axis_angle = (.26 * k, *ax); cl.rotation_axis_angle = (.24 * (k2 - k), *ax); em.keyframe_insert("rotation_axis_angle", frame=fr); cl.keyframe_insert("rotation_axis_angle", frame=fr)
    S.frame_set(1); return body, end, c0
if __name__ == "__main__":
    what, out, z, spp = sys.argv[1], sys.argv[2], float(sys.argv[3]), int(sys.argv[4]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); g = np.random.default_rng(5); set_outdoors(seed=12, sun=(44, 215), grass=0, litter=10, lite=lite); S = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.name.split(".")[0] in ("Soil", "Litter", "Twigs", "Pebbles", "Under"): bpy.data.objects.remove(o)
    if what == "bell":
        z0 = 2.75; (V_, F, c, N, mo), (v2, f2, c2, m2), y0 = wall(z0, (.21, .22), tally=None); fe, hemp, rk, wd = metal_mat("Iron"), mat("Hemp", rough=.85, attr="Col", bump=.3, scale=900), mat("Cliff", rough=.88, attr="Col", bump=.6, scale=120), metal_mat("OldTimber"); add("Cliff", V_, F, rk, c); add("CliffFine", v2, f2, rk, c2)
        for v, w, k in ((V_, mo, 80000 if not lite else 14000), (v2, m2, 26000 if not lite else 8000)): i = g.choice(len(v), k, p=w / w.sum()); nn = N[i] if v is V_ else vnorm(v2, f2)[i]; p = Pelt(); p.grow(v[i], nn, g.normal(0, 1, (k, 3)), g.uniform(.010, .030, k), mixc((.045, .085, .010), (.16, .20, .030), g.random(k)), .0011, lift=1.4, curl=.3, k=4, clump=.4, rng=g); p.make(bpy.data.materials.get("Moss") or mat("Moss", rough=.7, attr="Col"))
        body, end, c0 = bell_beam(g, y0, z0, fe, hemp, wd, rk); bv, bf = body[:2]; sL = np.repeat(np.linspace(-.90, 2.75, 1000), 540); nn = vnorm(bv, bf); w = ss(2.20, 2.45, sL) * ss(2.735, 2.70, sL) * ss(-.6, .3, nn[:, 2]) * ss(.02, .22, noise(bv, 3.6, 81, 2)) * ss(-.1, .3, noise(bv, 26, 82, 2)) + 1e-12; lichen(bv, bf, w, 9000, g); w = ss(1.9, .5, sL) * ss(.35, .9, nn[:, 2]) * ss(-.1, .4, noise(bv, 2.5, 83, 3)) + 1e-12; i = g.choice(len(bv), 16000, p=w / w.sum()); p = Pelt(); p.grow(bv[i], nn[i], g.normal(0, 1, (16000, 3)), g.uniform(.010, .026, 16000), mixc((.045, .085, .010), (.16, .20, .030), g.random(16000)), .0010, lift=1.4, curl=.3, k=4, clump=.4, rng=g); p.make(bpy.data.materials["Moss"])
        if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
        size = (int(1000 * z), int(1200 * z)); tip = c0 + A([0, 0, -.25]); photo(out, (-2.75, -2.75, 1.72), tuple(tip + A([.30, .42, -.02])), 46, size, spp, 4., tuple(tip))
        if spp > 10: photo(out.replace(".png", "_close.png"), (-1.75, -2.10, 2.62), tuple(tip + A([0, 0, .06])), 62, size, spp, 5.6, tuple(tip + A([0, 0, .1])))
        sys.exit()
    z0 = 1.95; (V_, F, c, N, mo), (v2, f2, c2, m2), y0 = wall(z0, (.27, .23), clear=(0, z0 - .44, .50)); fe, hemp, rk = metal_mat("Iron"), mat("Hemp", rough=.85, attr="Col", bump=.3, scale=900), mat("Cliff", rough=.88, attr="Col", bump=.6, scale=120)
    # rust runs down from the plate; the ring's swing has scoured an arc in the rock
    X, Z = v2[:, 0], v2[:, 2]; P3 = np.c_[X * 14, Z * 1.1, 0 * X]; st = ss(-.05, .55, noise(P3, 1., 51, 3) + .15) * ss(.24, .12, np.abs(X + .02 * noise(np.c_[Z, 0 * Z, 0 * Z], 3, 52, 2))) * ss(z0 - .12, z0 - .20, Z) * ss(z0 - 1.05, z0 - .25, Z); c2 = mixc(c2, (.150, .062, .026), np.clip(st, 0, 1) * .72); r = np.hypot(X, Z - (z0 - .02)); sc = np.exp(-((r - .755) / .022) ** 2) * ss(z0 - .50, z0 - .66, Z) * (.5 + .5 * noise(np.c_[X, Z, 0 * X], 16, 53, 3)); c2 = mixc(c2, (.34, .325, .295), np.clip(sc, 0, 1) * .7)
    add("Cliff", V_, F, rk, c); add("CliffFine", v2, f2, rk, np.clip(c2, 0, 1))
    for v, w, k in ((V_, mo, 80000 if not lite else 14000), (v2, m2, 26000 if not lite else 8000)): i = g.choice(len(v), k, p=w / w.sum()); nn = N[i] if v is V_ else vnorm(v2, f2)[i]; p = Pelt(); p.grow(v[i], nn, g.normal(0, 1, (k, 3)), g.uniform(.010, .030, k), mixc((.045, .085, .010), (.16, .20, .030), g.random(k)), .0011, lift=1.4, curl=.3, k=4, clump=.4, rng=g); p.make(bpy.data.materials.get("Moss") or mat("Moss", rough=.7, attr="Col"))
    plate, eye = ring(g, y0, z0, fe, hemp); pv, pf = plate; e = ss(.13, .20, np.abs(pv[:, 0])) + ss(.10, .16, np.abs(pv[:, 2] - z0)); w = np.clip(e, 0, 1) * ss(.12, .30, noise(pv, 3.2, 71, 2)) * ss(-.1, .3, noise(pv, 22, 73, 2)) + 1e-9; lichen(pv, pf, w, 2600, g); d = np.maximum(np.abs(X) - .205, np.abs(Z - z0) - .165); w = ss(.20, .0, d) ** 2 * (d > -.01) * ss(.08, .26, noise(v2, 3.4, 72, 2)) * ss(-.15, .35, noise(v2, 26, 74, 3)) + 1e-12; lichen(v2, f2, w, 6500, g)
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1000 * z), int(1200 * z)); photo(out, (-.95, -1.95, 1.72), (-.06, y0, z0 - .25), 47, size, spp, 4., (0, y0 - .1, z0 - .2))
    if spp > 10: photo(out.replace(".png", "_close.png"), (-.55, -.42, 1.98), (.03, y0, z0 - .10), 50, size, spp, 5.6, (0, y0 - .1, z0 - .06))
