"""
loomstalk.py  -  Loomstalk: abaca banana + lotus, a clump about 5 m tall. Material for rope.
Snap a stalk and it does not let go: hundreds of silk threads stretch across the break. Gather them and you have rope. Leave it alone and the silk slowly pulls the stalk shut again, and it heals.
From photos: the abaca's clump of plum-black stalks wrapped in leaf sheaths, its long torn leaves, its pale silky fibre; the lotus's prickly stems with a ring of air channels inside, fine threads in the break, pink flower and seed head.
One stalk carries the shapes Snap1, Snap2, Snap3 (blend them in turn: closed, loose, leaning, caught on its neighbour). SwayA and SwayB are the wind.
Metres. Run: python3 loomstalk.py <picture or blend> <size> <samples> [main|break|flower|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../../Props")); from hook_points import *
unit_ = lambda a: a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-9); UP = A([0, 0, 1.]); LOOP = 240
MAIN = A([.05, .32, 0]); CUT = 1.62; FALL = unit((.86, -.51, 0)); RCUT = .098
def snap(v, q):
    """Where the top half goes when the stalk is snapped. q: 0 = whole, 1 = its crown has caught on the neighbour and its foot has kicked out."""
    c = MAIN + A([0, 0, CUT]); a = np.radians(27) * q; ax = np.cross(UP, FALL); r = v - c; co, si = np.cos(a), np.sin(a); return c + r * co + np.cross(ax, r) * si + np.outer(r @ ax, ax) * (1 - co) - FALL * .66 * q ** 1.2 + UP * (.10 * q + .12 * np.sin(np.pi * q))
class Lot:
    """Pieces that share one skin. top = belongs to the half that falls. wind = how far each point moves in the wind."""
    def __init__(o): o.P = []
    def put(o, v, f, c, ro, wind=0., top=False, poses=None):
        f = np.asarray(f); f = f if f.shape[1] == 4 else np.c_[f, f[:, 2]]; n = len(v); o.P.append([v, f, np.clip(c, 0, 1), np.broadcast_to(ro, (n,)).astype(float), np.broadcast_to(wind, (n,)).astype(float), top, poses])
    def poses(o):
        """Rest, three steps of the snap, and the two halves of the wind."""
        K = [np.concatenate([(p[6][i] if p[6] is not None else (snap(p[0], q) if p[5] else p[0])) for p in o.P]) for i, q in enumerate((0, 1 / 3, 2 / 3, 1.))]; w = np.concatenate([p[4] for p in o.P]); v = K[0]; W = []
        for q in (0, np.pi / 2): ph = v[:, 0] * 1.3 + v[:, 1] * 1.9 + v[:, 2] * .8; W.append(v + np.stack([w * np.sin(ph + q), w * .55 * np.sin(ph * 1.3 + q + 1), -w * .35 * np.sin(ph * .9 + q + 2)], -1))
        return K, W
    def mesh(o):
        F, n = [], 0
        for p in o.P: F.append(p[1] + n); n += len(p[0])
        return np.concatenate(F), np.concatenate([p[2] for p in o.P]), np.concatenate([p[3] for p in o.P])
    def make(o, nm, m, moving=True):
        K, W = o.poses(); f, c, r = o.mesh(); ob = add(nm, K[0], f, m, c, dict(Ro=r))
        if not moving: return ob
        ob.shape_key_add(name="Whole"); snaps = any(p[5] or p[6] is not None for p in o.P)
        for nm_, V_ in ([("Snap1", K[1]), ("Snap2", K[2]), ("Snap3", K[3])] if snaps else []) + [("SwayA", W[0]), ("SwayB", W[1])]: k = ob.shape_key_add(name=nm_); k.slider_min = -1; k.data.foreach_set("co", V_.astype(np.float32).ravel())
        KB = ob.data.shape_keys.key_blocks
        for fr in range(1, LOOP + 2, 2):
            x = snapped(fr) * 3
            for i in range(3):
                if snaps: KB["Snap%d" % (i + 1)].value = max(0., 1 - abs(x - (i + 1))) if i < 2 else max(0., min(1.1, x - 2)); KB["Snap%d" % (i + 1)].keyframe_insert("value", frame=fr)
            w = (fr - 1) / LOOP * 2 * np.pi * 3; KB["SwayA"].value = np.cos(w); KB["SwayB"].value = -np.sin(w); [KB[k].keyframe_insert("value", frame=fr) for k in ("SwayA", "SwayB")]
        return ob
def snapped(fr):
    """How far open the break is at each frame: a quick snap, a bounce, a long wait, then the silk pulls it shut."""
    return float(np.interp(fr, [1, 40, 48, 56, 62, 68, 74, 80, 165, 200, 222, 232, 241], [0, 0, .30, .80, 1.03, .97, 1.01, 1., 1., .62, .18, .0, 0]))
def grid(G, closed=False):
    n, m = G.shape[:2]; i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], i[1:], j[1:], j[:-1]], -1).reshape(-1, 4) if closed else np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); return G.reshape(-1, 3), F
def bark(v, seed, young, up):
    """Skin of a stalk: plum-black below, olive and wine above, streaked along its length, with pale bloom and scars."""
    st = v * A([1, 1, .10]); n1, n2, n3 = noise(v * A([1, 1, .5]), 1.6, seed, 4), noise(st, 22, seed + 1, 4), noise(st, 60, seed + 2, 3); c = mixc((.022, .008, .014), (.125, .032, .052), np.clip(.45 + .5 * n1 + .35 * n2, 0, 1)); g_ = mixc((.050, .085, .022), (.150, .190, .058), np.clip(.5 + .4 * n2 + .3 * n3, 0, 1)); c = mixc(c, g_, np.clip(young + .45 * n1 + .35 * up, 0, 1)); c = mixc(c, (.20, .145, .095), ss(.55, .95, n2 + .35 * n3) * .40); return mixc(c, (.26, .25, .24), ss(.25, .8, noise(v, 3.2, seed + 3, 3)) * .25), n2, n3
def leafset(L, D, base, H, R, k, n, g, lean, cut=None, seed=0):
    """One leaf: a sheath that wraps the stalk, then a channelled leaf stalk, then a long blade torn by the wind."""
    t = k / max(n - 1, 1); phi = k * 2.62 + seed; seed = int(seed * 10); zs = -.12 + H * .46 * max(0, (k - 2) / max(n - 3, 1)); zd = H * (.70 + .30 * t) if k else H * .30; dry = k == 0; dead = k == 1; rl = lambda z: R * (1 - .34 * z / H) * (1 - .10 * t) * (1 + .30 * np.exp(-np.maximum(z, 0) / .13)) * 1. + .0052 * (n - k); m = 46; rows = 90; z = np.linspace(zs, zd, rows); om = np.interp(np.linspace(0, 1, rows), [0, .55, .85, 1], [3.05, 2.5, 1.15, .78]); a = np.linspace(-1, 1, m)[None] * om[:, None]; ax = lambda z: base + np.outer(z, UP) + np.outer((z / H) ** 2, lean); dr = A([np.cos(phi), np.sin(phi), 0]); sd = A([-np.sin(phi), np.cos(phi), 0]); edge = ss(.86, 1., np.abs(np.linspace(-1, 1, m)))[None]; r = rl(z)[:, None] - .010 * edge + .004 * np.sin(z * 9 + k)[:, None]; G = ax(z)[:, None] + (dr * np.cos(a)[..., None] + sd * np.sin(a)[..., None]) * r[..., None]
    if dry: G = G + (dr * np.cos(a)[..., None] + sd * np.sin(a)[..., None]) * (.030 * edge * np.clip(noise(np.c_[z * 3, 0 * z, 0 * z + k], 1.5, seed + 9, 3), 0, 1)[:, None])[..., None]
    def skin_(v, rows_):
        c, n2, n3 = bark(v, seed * 7 + k, -.10 + .95 * t, np.repeat(ss(.5, 1.0, rows_ / H), m)); N = vnorm(v, grid(v.reshape(-1, m, 3))[1]); e_ = np.tile(edge[0], len(rows_)); c = mixc(c, (.255, .185, .115), np.clip(e_ * .75 + (.95 if dry else 0) * np.clip(.35 + .9 * n2 + .6 * n3, 0, 1), 0, 1)); return v + N * (.0016 * n2 + .0007 * n3)[:, None], c
    if cut is None: v, F = grid(G); v, c = skin_(v, z); L.put(v, F, c, .42 if not dry else .8, 0.)
    else:
        i = int(np.searchsorted(z, cut)); jag = .020 * np.abs(noise(np.c_[np.arange(m) * .7, 0 * np.arange(m), 0 * np.arange(m) + k], 1.3, 5, 3))
        for lo in (True, False):
            g_ = G[:i + 1] if lo else G[max(i - 1, 0):]
            if len(g_) < 3: continue
            g_ = g_.copy(); z_ = z[:i + 1] if lo else z[max(i - 1, 0):]
            if i not in (0, rows): e = -1 if lo else 0; g_[e, :, 2] = base[2] + cut + (jag if lo else -jag * .6)
            v, F = grid(g_); v, c = skin_(v, z_); L.put(v, F, c, .42 if not dry else .8, 0., top=not lo)
    top = cut is not None and zd > cut
    if dry and k == 0: return                                                            # the oldest sheath has lost its leaf
    # the leaf stalk carries on from the top of the sheath
    p0 = ax(A([zd]))[0]; el = np.radians((np.interp(t, [0, .5, 1], [34, 58, 80]) if not dead else -62) + g.normal(0, 5)); pl = .34 + .12 * g.random(); d0 = unit(UP * .96 + dr * .28); d1 = unit(UP * np.sin(el) + dr * np.cos(el)); r0 = float(rl(zd)); s = np.linspace(0, 1, 40); P = spline([p0 + dr * (r0 - .030), p0 + dr * (r0 - .022) + d0 * pl * .5, p0 + dr * (r0 - .01) + d0 * pl * .5 + d1 * pl * .6], 40); bl = g.uniform(1.55, 2.05) * (1 - .22 * abs(t - .55)) * (.62 if k == n - 1 else 1) * min(1, H / 2.6); dp = g.uniform(.25, .60) * (1.25 - t) + .05; M = [P[-1]]; d = d1
    for q in range(26): d = unit(d + (-UP * dp * (.5 + q / 20) + sd * g.normal(0, .03)) * .085); M.append(M[-1] + d * bl / 26)
    M = spline(M, 160); C = np.r_[P, M[1:]]; T = unit_(np.gradient(C, axis=0)); S_ = unit_(np.cross(T, UP + dr * 1e-3)); S_ = S_ * np.sign(S_ @ sd)[:, None]; N_ = np.cross(S_, T); N_ = N_ * np.sign(N_[:, 2] + 1e-6)[:, None]; u = np.r_[np.linspace(0, .2, 40), .2 + .8 * np.linspace(0, 1, 160)[1:]]; wd = np.r_[np.linspace(.030, .0185, 40), np.linspace(.0185, .0022, 160)[1:]]; am = np.linspace(-1, 1, 15); th = am * np.interp(u, [0, .2, 1], [1.3, 2.0, 2.2])[:, None]; Gm = C[:, None] + S_[:, None] * (np.sin(th) * wd[:, None])[..., None] - N_[:, None] * (np.cos(th) * wd[:, None])[..., None]; v, F = grid(Gm); st = noise(v, 30, seed + k, 3); q = np.repeat(u, 15); c = mixc(mixc((.085, .030, .040), (.16, .21, .065), ss(.0, .30, q)), (.24, .29, .12), np.clip(.4 + .5 * st, 0, 1) * .5); w = .010 + .11 * np.repeat(np.clip((u - .1) / .9, 0, 1), 15) ** 1.7; L.put(v, F, c, .4, w, top)
    lk = 160; tt = np.linspace(0, 1, lk); hw = np.interp(tt, [0, .05, .16, .45, .78, .93, 1], [.0, .085, .165, .190, .150, .075, .004]) * g.uniform(.9, 1.1) * (.55 if k == n - 1 else 1) * min(1, H / 2.4); fold = np.radians(np.interp(t, [0, 1], [6, 34])); old = (1 - t) ** 1.6 * g.uniform(.3, 1.) if not dead else 1.25
    for sg in (-1, 1):
        cuts = np.sort(np.r_[0, g.choice(np.arange(8, 152), int(g.integers(2, 7) + 5 * old), replace=False), 159]).astype(int)
        for a_, b_ in zip(cuts[:-1], cuts[1:]):
            if b_ - a_ < 3: continue
            i = np.arange(a_, b_ + 1); nr = len(i); al = np.linspace(0, 1, 13); dro = (fold if not dead else -.9) - np.radians(g.uniform(0, 26) * (1 - .55 * t) + 18 * old * g.random()); cu = g.uniform(.25, .75) * (1.2 - t); sk = .26; Mi, Si, Ni, Ti, wi = M[i], S_[39:][i], N_[39:][i], T[39:][i], hw[i]; tear = .035 * np.abs(np.linspace(-1, 1, nr)) ** 6 * (1 if b_ - a_ > 6 else 0); ang = dro - cu * al[None] ** 1.5; x = np.cumsum(np.cos(ang), 1) / 13; y = np.cumsum(np.sin(ang), 1) / 13; wv = .010 * np.sin(np.arange(nr) * .55 + k)[:, None] * al[None] ** 2
            G_ = Mi[:, None] + Si[:, None] * (sg * (x * wi[:, None] + .006))[..., None] + Ni[:, None] * (y * wi[:, None] + wv + .004)[..., None] + Ti[:, None] * (sk * al[None] * wi[:, None] - tear[:, None] * al[None])[..., None]; v, F = grid(G_); F = F if sg > 0 else F[:, ::-1]; Nn = vnorm(v, F); ia, aa = np.repeat(i, 13), np.tile(al, nr); vein = np.cos(ia * 1.55) ** 2; n1 = noise(v, 1.7, seed + k * 3, 4); n2 = noise(v, 9, seed + k, 3); v = v + Nn * (.0016 * vein * ss(0, .15, aa))[:, None]; c = mixc((.018, .070, .012), (.060, .165, .026), np.clip(.45 + .4 * n1 + .25 * vein, 0, 1)); c = mixc(c, (.20, .28, .075), np.exp(-(aa / .06) ** 2) * .6 + .12 * vein); c = mixc(c, (.055, .020, .030), ss(.25, .7, n1 + .3 * n2) * .45 * (1 - t) + np.exp(-((1 - aa) / .035) ** 2) * .55); br = np.clip(ss(.72, 1.0, aa + .22 * n2 + .30 * old) * old * 1.3 + ss(.5, .8, n2) * old * .5, 0, 1); c = mixc(c, mixc((.11, .062, .030), (.30, .205, .105), np.clip(.5 + .6 * n2, 0, 1)), br if not dead else np.clip(br + .9, 0, 1)); q = ia / 159; L.put(v, F, c, np.clip(.32 + .35 * br, 0, 1), .020 + .12 * q ** 1.5 + .035 * aa ** 1.5, top); D["blade"] = D.get("blade", 0) + 1
SPIKE = A([(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)])                         # four sides with real corners: a triangle passed off as a square would be thrown away
def prickles(L, base, H, R, g, lean, cut=None, z0=.05, z1=None, seed=0, since=0):
    """Tiny pale thorns, as on a lotus stem."""
    k = int(900 * (H / 3) ** 1); z = g.uniform(z0, z1 or H * .96, k); a = g.uniform(0, 2 * np.pi, k); o = np.stack([np.cos(a), np.sin(a), 0 * a], -1); mid = lambda z: base + np.outer(z, UP) + np.outer((z / H) ** 2, lean)
    Q = np.concatenate([q[0] for q in L.P[since:] if len(q[0]) % 46 == 0]); zq = Q[:, 2] - base[2]; q_ = Q - mid(zq); rq = np.hypot(q_[:, 0], q_[:, 1]); aq = np.arctan2(q_[:, 1], q_[:, 0]) % (2 * np.pi); ok = rq < R * 2.2; T = cKDTree(np.c_[aq[ok] * R, zq[ok] * .5]); d, near = T.query(np.c_[a * R, z * .5], 8); rr = np.where(d < .03, rq[ok][near], 0).max(1); w_ = rr > R * .4; z, a, o, rr = z[w_], a[w_], o[w_], rr[w_]; k = len(z)                # measured: how far out the outermost sheath really is at each spot
    p = mid(z) + o * (rr[:, None] - .001); s = np.cross(o, UP); h = g.uniform(.005, .012, k)[:, None]; w = h * .42; e = .10; q = p + o * h + UP * h * .35; V_ = np.stack([p + s * w, p + UP * w * 1.2, p - s * w, p - UP * w * 1.2, q + s * w * e, q + UP * w * e, q - s * w * e, q - UP * w * e], 1)
    for lo in (True, False):
        i = np.ones(k, bool) if cut is None else ((z < cut - .01) if lo else (z > cut + .01))
        if cut is None and not lo: break
        v = V_[i].reshape(-1, 3); b = np.arange(i.sum())[:, None, None] * 8; F = (b + SPIKE[None]).reshape(-1, 4).astype(int); L.put(v, F, np.tile(A([(.34, .26, .18)] * 4 + [(.62, .55, .40)] * 4), (i.sum(), 1)), .5, 0., cut is not None and not lo)
def disc(c, n, r, seed, hs):
    """The broken face: pale flesh with a ring of air channels, like a cut lotus stem."""
    u, a = np.meshgrid(np.linspace(0, 1, 80), np.linspace(0, 2 * np.pi, 260, endpoint=False), indexing="ij"); e1 = unit(np.cross(n, (.3, 1, .2))); e2 = np.cross(n, e1); x, y = u * np.cos(a), u * np.sin(a); hole = np.zeros_like(u)
    for hx, hy, hr in hs: hole = np.maximum(hole, ss(1.10, .86, np.hypot(x - hx, y - hy) / hr))
    P2 = np.stack([x, y, 0 * x], -1).reshape(-1, 3); n1, n2 = noise(P2, 2.2, seed, 4), noise(P2, 11, seed + 1, 3); H = (.014 * n1 + .006 * n2).reshape(u.shape) * (1 - hole) - .060 * hole + .020 * ss(.82, 1, u) * np.abs(noise(P2, 5, seed + 2, 3)).reshape(u.shape); G = c + (e1 * x[..., None] + e2 * y[..., None]) * r + n * H[..., None]; v, F = grid(G, True); N = vnorm(v, F); F = F if (N @ n).sum() > 0 else F[:, ::-1]; h = hole.ravel(); col = mixc((.52, .46, .32), (.74, .70, .55), np.clip(.5 + .6 * n1 + .3 * n2, 0, 1)); col = mixc(col, (.34, .13, .16), ss(.80, .97, u.ravel()) * .8); col = mixc(col, (.13, .060, .050), ss(.35, .95, h)); return v, F, col, (e1, e2)
HOLES = [(.56 * np.cos(a), .56 * np.sin(a), .185) for a in np.linspace(0, 2 * np.pi, 8)[:-1]] + [(0, .0, .15)] + [(.83 * np.cos(a + .45), .83 * np.sin(a + .45), .060) for a in np.linspace(0, 2 * np.pi, 8)[:-1]]
SILK = ((.30, .225, .13), (.66, .59, .45))
def threads(L, g, n=1500):
    """The silk across the break. Each thread stays fixed to both faces while they move apart; some sag, some cross, some have let go and hang."""
    c = MAIN + A([0, 0, CUT]); e1 = unit(np.cross(UP, (.3, 1, .2))); e2 = np.cross(UP, e1); k = 30; t = np.linspace(0, 1, k); V_ = [[], [], [], []]; F_, C_ = [], []; m = 0
    for i in range(n):
        a, r = g.uniform(0, 2 * np.pi), RCUT * np.sqrt(g.uniform(.02, .95)); o = e1 * np.cos(a) * r + e2 * np.sin(a) * r; o2 = o + (e1 * g.normal(0, .02) + e2 * g.normal(0, .02)) * (g.random() < .4); p = c + o; sag = abs(g.normal(.045, .075)) + (g.uniform(.12, .42) if g.random() < .10 else 0); free = g.random() < .17; lnf = g.uniform(.15, .75); wob = g.normal(0, .022, 3); r_ = g.uniform(.00032, .00072) * (2.4 if g.random() < .05 else 1); ph = g.uniform(0, 6); foot = g.random() < .6
        for j, q in enumerate((0, 1 / 3, 2 / 3, 1.)):
            b = snap((c + o2)[None], q)[0]
            if free: s = p if foot else b; X = s + (np.outer(t, (b - p) * .25 * (1 if foot else -1)) + np.outer(t ** 1.3, -UP * lnf) + np.outer(np.sin(t * 7 + ph) * t, wob * 2)) * ss(0, .5, q) * 1.
            else: X = p + np.outer(t, b - p) - np.outer(4 * t * (1 - t), UP * sag * q) + np.outer(np.sin(t * np.pi * 3 + ph) * np.sin(np.pi * t), wob * q)
            X = X + UP * .0005 * t[:, None]; v, f = tube(X, np.full(k, r_ * (.35 + .65 * min(1, q * 3))), 4); V_[j].append(v)
        F_.append(np.asarray(f) + m); m += len(v); C_.append(np.tile(mixc(SILK[0], SILK[1], A([g.random()])), (len(v), 1)))
    K = [np.concatenate(v) for v in V_]; w = np.tile(np.r_[np.repeat(np.sin(np.pi * t) * .016, 4), 0, 0], n); L.put(K[0], np.concatenate(F_), np.concatenate(C_), .28, w, poses=K)
def hank(L, g, p0, ln, r=.068, n=900):
    """An old break whose silk has dried: it hangs in a hank and has twisted itself into cord, with a loose curl on the ground."""
    k = 110; t = np.linspace(0, 1, k); V_, F_, C_, W_ = [], [], [], []; m = 0; tw = ss(.30, .62, t) * .93; X0 = p0 + np.outer(t, -UP * ln) + np.outer(np.sin(t * 2.2) * .05, (1, .4, 0))
    for i in range(n):
        s = i % 3; a = g.uniform(0, 2 * np.pi); rr = np.sqrt(g.random()); loose = r * rr * (1 + .9 * np.sin(np.pi * np.clip(t / .5, 0, 1))) ; th = t * 46; cs = A([np.cos(th + s * 2.094), np.sin(th + s * 2.094), 0 * th]).T * .0125; sub = A([np.cos(a + th * -1.6), np.sin(a + th * -1.6), 0 * th]).T * .0115 * rr; op = A([np.cos(a), np.sin(a), 0 * a]); fr = ss(.93, 1., t); stray = g.random() < .22; wv = (np.sin(t * g.uniform(6, 22) + a)[:, None] * g.normal(0, .010, 3) + np.sin(t * g.uniform(20, 50))[:, None] * g.normal(0, .004, 3)) * (1 - .75 * tw)[:, None] * (2.2 if stray else 1); X = X0 + wv + op * (loose * (1 - tw))[:, None] + (cs + sub) * (tw * (1 - fr) + .5 * fr)[:, None] + op * (fr * .055 * g.random())[:, None]; e = 1 if g.random() < .62 else g.uniform(.20, .75); q = max(int(k * e), 12); v, f = tube(X[:q], np.full(q, g.uniform(.0004, .0009)), 4); V_.append(v); F_.append(np.asarray(f) + m); m += len(v); C_.append(np.tile(mixc(SILK[0], SILK[1], A([g.random()])) * (.85, .80, .72), (len(v), 1))); W_.append(np.r_[np.repeat(t[:q] ** 1.5 * .055, 4), 0, 0])
    L.put(np.concatenate(V_), np.concatenate(F_), np.concatenate(C_), .35, np.concatenate(W_))
def bloom(L, p, ax, size, seed, open_=1.):
    """A lotus: cupped petals in rows, pink at the tips, round a flat-topped seed head with a collar of gold stamens."""
    g = np.random.default_rng(seed); ax = unit(ax); e1 = unit(np.cross(ax, (.2, 1, .3))); e2 = np.cross(ax, e1)
    for row, (m, el, l) in enumerate(((6, 8, 1.), (7, 30, 1.02), (7, 50, .94), (6, 66, .80))):
        for j in range(m): a = 2 * np.pi * (j + .5 * (row % 2)) / m + g.normal(0, .07); o = e1 * np.cos(a) + e2 * np.sin(a); e = np.radians(el * (1.25 - .25 * open_) + g.normal(0, 4)); d = o * np.cos(e) + ax * np.sin(e); v, f, (u, w) = leaf(p + o * size * .10 + ax * size * .03, d, ax * np.cos(e) - o * np.sin(e), size * l, size * .30, .85, (.62, .78), .03, 46, 25, seed + row * 9 + j, .16); n1 = noise(v, 10, j, 3); vein = np.cos(w * 26 + u * 2) ** 6; c = mixc((.74, .66, .58), (.70, .20, .30), np.clip(ss(.25, 1.05, u + .12 * n1), 0, 1) * (1 - .18 * row)); c = mixc(c, (.58, .12, .22), vein * .50 * u); c = mixc(c, (.62, .62, .30), ss(.16, .0, u) * .6); L.put(v, f, c, .42, .07)
    seedhead(L, p + ax * size * .02, ax, size * .22, seed, True)
    for k in range(150): a = g.uniform(0, 7); o = e1 * np.cos(a) + e2 * np.sin(a); q = p + ax * size * .06 + o * size * .15; h = size * g.uniform(.16, .26); X = spline([q, q + o * h * .5 + ax * h * .5, q + o * h * g.uniform(.5, .9) + ax * h], 8); v, f = tube(X, np.interp(np.linspace(0, 1, 8), [0, .6, .75, 1], [.0011, .0011, .0026, .0016]), 5); L.put(v, f, mixc((.70, .64, .34), (.62, .42, .07), np.r_[np.repeat(np.linspace(0, 1, 8), 5), 0, 1]), .5, .07)
def seedhead(L, p, ax, r, seed, fresh=False):
    """The lotus's flat-topped cone with a seed in every hole."""
    e1 = unit(np.cross(ax, (.2, 1, .3))); e2 = np.cross(ax, e1); pr = A([(0, .25), (.25, .42), (.55, .74), (.85, .98), (.97, 1.02), (1., .97), (1., .0)]); u = np.r_[np.linspace(0, .999, 60), np.linspace(.999, 1, 50)]; rr = np.interp(np.linspace(0, 1, 110), np.linspace(0, 1, 7) * 1., pr[:, 1]); h = np.interp(np.linspace(0, 1, 110), np.linspace(0, 1, 7), pr[:, 0]) * 1.15; a = np.linspace(0, 2 * np.pi, 160, endpoint=False); G = p + (e1 * np.cos(a)[None, :, None] + e2 * np.sin(a)[None, :, None]) * (rr * r)[:, None, None] * (1 + .03 * np.sin(a * 9))[None, :, None] + ax * (h * r)[:, None, None]; v, F = grid(G, True); N = vnorm(v, F); F = F if (N * (v - p - ax * r * .6)).sum() > 0 else F[:, ::-1]; n1 = noise(v, 14, seed, 3); top = ss(.96, 1., np.repeat(np.linspace(0, 1, 110), 160) / .834); q = v - p; x, y = q @ e1 / r, q @ e2 / r; hol = np.zeros(len(v)); S_ = []
    for k in range(15): b = k * 2.4; rd = .78 * np.sqrt((k + .5) / 15); S_.append((rd * np.cos(b), rd * np.sin(b))); hol = np.maximum(hol, ss(.155, .11, np.hypot(x - S_[-1][0], y - S_[-1][1])) * (np.repeat(np.linspace(0, 1, 110), 160) > .835))
    v = v - ax * (hol * r * .10)[:, None]; c = mixc((.16, .24, .06), (.34, .38, .12), np.clip(.5 + .6 * n1, 0, 1)) if fresh else mixc((.10, .060, .035), (.26, .17, .10), np.clip(.5 + .6 * n1, 0, 1)); c = mixc(c, c * .25, hol); L.put(v, F, c, .55, .07)
    for x_, y_ in S_: b, bf, _, _ = ball_mesh(p + e1 * x_ * r + e2 * y_ * r + ax * r * 1.10, r * .085, e1, 14, 0, .4); L.put(b, bf, np.tile((.30, .36, .10) if fresh else (.045, .025, .018), (len(b), 1)), .3, .07)
def flowerstalk(L, p, d, ln, seed):
    g = np.random.default_rng(seed); d = unit(d); X = spline([p, p + UP * ln * .35 + d * ln * .05, p + UP * ln * .75 + d * ln * .22, p + UP * ln * .95 + d * ln * .45], 140); v, f = tube(X, np.linspace(.020, .0125, 140), 18); c, n2, n3 = bark(v, seed, .75, 0 * v[:, 0]); t = np.r_[np.repeat(np.linspace(0, 1, 140), 18), 0, 1]; L.put(v, f, c, .45, .07 * t ** 1.5); T = unit_(np.gradient(X, axis=0)); i = g.integers(4, 136, 200); o = unit_(np.cross(T[i], g.normal(0, 1, (200, 3)))); r = np.linspace(.020, .0125, 140)[i][:, None]
    q = X[i] + o * r; s = np.cross(o, T[i]); h = g.uniform(.004, .009, 200)[:, None]; V_ = np.stack([q + s * h * .4, q + T[i] * h * .5, q - s * h * .4, q - T[i] * h * .5, q + o * h + s * h * .04, q + o * h + T[i] * h * .04, q + o * h - s * h * .04, q + o * h - T[i] * h * .04], 1).reshape(-1, 3); b = np.arange(200)[:, None, None] * 8; L.put(V_, (b + SPIKE[None]).reshape(-1, 4).astype(int), np.tile((.62, .56, .42), (1600, 1)), .5, np.repeat(.07 * (i / 140) ** 1.5, 8)); return X[-1], T[-1]
CLUMP = (((.66, -.20, 0), 3.05, .150, 8, (.16, -.06, 0)), ((-.62, -.16, 0), 2.65, .140, 8, (-.22, .02, 0)), ((.02, -.66, 0), 3.35, .155, 8, (.02, -.14, 0)), ((-1.02, .10, 0), 1.15, .070, 4, (-.10, .05, 0)))
def plant():
    """Everything, sorted by skin: the whole stalks, the one that snaps, the silk, the flowers."""
    g = np.random.default_rng(21); D = {}; L, M, Z, B = Lot(), Lot(), Lot(), Lot()
    for i, (b, H, R, n, lean) in enumerate(CLUMP):
        since = len(L.P)
        for k in range(n): leafset(L, D, A(b, float), H, R, k, n, g, A(lean), None, i * 1.7 + 1)
        prickles(L, A(b, float), H, R * .98, g, A(lean), seed=i, since=since)
    for k in range(8): leafset(M, D, MAIN, 2.85, .145, k, 8, g, A([0, 0, 0.]), CUT, 9.3)
    prickles(M, MAIN, 2.85, .142, g, A([0, 0, 0.]), CUT)
    for lo in (True, False): v, F, c, _ = disc(MAIN + A([0, 0, CUT - (.004 if lo else -.004)]), UP if lo else -UP, RCUT, 3 if lo else 5, HOLES); M.put(v, F, c, .42, 0., not lo)
    # the old stump with its hank of dry silk
    b = A([1.02, .44, 0]); H = 1.74
    since = len(L.P)
    for k in range(5):
        keep = len(L.P); leafset(L, {}, b, 2.9, .135, k, 7, g, A([.10, .08, 0]), H, 4.4); new = L.P[keep:]; L.P = L.P[:keep] + [p for p in new if not p[5] and p[0][:, 2].max() < H + .2]
    prickles(L, b, 2.9, .132, g, A([.10, .08, 0]), None, .05, H - .05, since=since); ct = b + A([.10, .08, 0]) * (H / 2.9) ** 2 + UP * H; v, F, c, _ = disc(ct, unit((-.05, .12, 1)), .092, 8, HOLES); L.put(v, F, c * (.62, .52, .42), .6)
    fe = ct + A([.16, .20, -.02]); hp = Lot(); hank(Z, g, ct + A([.085, .125, -.05]), H - .22)
    for i in range(320): a = g.uniform(0, 7); r = .085 * np.sqrt(g.random()); p = ct + A([r * np.cos(a), r * np.sin(a), .0]); q = ct + A([.085, .125, -.07]) + A([*(g.normal(0, .018, 2)), 0]); v, f = tube(spline([p, (p + q) / 2 + UP * .035, q], 12), np.full(12, g.uniform(.0004, .0009)), 4); Z.put(v, f, np.tile(mixc(SILK[0], SILK[1], A([g.random()])) * (.85, .80, .72), (len(v), 1)), .35)
    threads(Z, g)
    for (i, off, d, ln, kind) in ((2, (.02, -.80, 3.30), (.75, .75, 0), 1.25, 1), (1, (-.84, -.14, 2.60), (-.55, .8, 0), 1.05, 1), (0, (.82, -.26, 3.0), (.9, .3, 0), .95, 0)): p, t = flowerstalk(B, A(off), A(d), ln, 70 + i); bloom(B, p, unit(t + UP * .7), .20, 80 + i) if kind else seedhead(B, p, unit(t + UP * .4), .085, 90)
    print("blades", D.get("blade")); return L, M, Z, B
def ro_mat(nm, **k): m = mat(nm, attr="Col", **k); T = m.node_tree; q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; T.links.new(q.outputs["Fac"], T.nodes["Principled BSDF"].inputs["Roughness"]); return m
def build():
    L, M, Z, B = plant(); g_ = through(ro_mat("LoomLeaf", coat=.10, sss=.04, bump=.10, scale=90), .26); sk = ro_mat("LoomSilk", sss=.15, spec=.5); T = sk.node_tree.nodes["Principled BSDF"].inputs; T["Anisotropic"].default_value = .7; T["Sheen Weight"].default_value = .5; L.make("LoomClump", g_); M.make("LoomSnapStalk", g_); Z.make("LoomSilk", sk); B.make("LoomFlowers", through(ro_mat("LoomFlower", sss=.25), .30, (1.25, 1., .95)))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); set_outdoors(seed=29, sun=(50, 40), grass=90000, litter=17000, radius=11., lite=lite); S = bpy.context.scene; build(); 
    for at, a, k in (((-2.9, -4.6, 0), 2.1, 1.05), ((2.6, -6.4, 0), 4.0, 1.2), ((-6.2, -5.4, 0), .7, .95), ((.2, -9.0, 0), 5.2, 1.25), ((5.6, -4.2, 0), 1.2, 1.0), ((-4.6, -1.4, 0), 3.3, .80)):      # more clumps further back: the same one, turned
        for nm in ("LoomClump", "LoomFlowers"): o = bpy.data.objects.new(nm + "Behind", bpy.data.objects[nm].data); S.collection.objects.link(o); o.location = at; o.rotation_euler = (0, 0, a); o.scale = (k,) * 3
    S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 24; S.frame_set(100); S.render.use_persistent_data = False
    for m in bpy.data.materials:                                                        # a darker forest behind, so the silk stands out
        if m.name.startswith(("FarLeaf", "Bark")):
            T = m.node_tree; I = T.nodes["Principled BSDF"].inputs["Base Color"]; mx = T.nodes.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.; mx.inputs[2].default_value = (.26, .32, .30, 1)
            if I.links: T.links.new(I.links[0].from_socket, mx.inputs[1])
            else: mx.inputs[1].default_value = I.default_value
            T.links.new(mx.outputs[0], I)
            for n in T.nodes:
                if n.type == "MIX_SHADER": n.inputs[0].default_value = .08
    if lite: ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(950 * z), int(1250 * z)); only = [q for q in ("main", "break", "flower", "film") if q in sys.argv] or ["main", "break", "flower"]
    if "main" in only: photo(out, (3.9, 6.2, 1.75), (.02, .0, 2.35), 41, size, spp, 1.9, (0, .3, 1.9))
    if "break" in only: photo(out.replace(".png", "_break.png"), (1.15, 2.35, 1.95), (-.22, .42, 1.55), 40, size, spp, 2.8, (-.15, .45, 1.65))
    if "flower" in only: photo(out.replace(".png", "_flower.png"), (1.6, 1.3, 4.45), (.50, -.28, 4.35), 55, size, spp, 3.2, (.55, -.25, 4.4))
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (3.9, 6.2, 1.75), (.02, .0, 2.35), 41, size, spp, 1.9, (0, .3, 1.9))) for fr in (20, 54, 100, 205)]
