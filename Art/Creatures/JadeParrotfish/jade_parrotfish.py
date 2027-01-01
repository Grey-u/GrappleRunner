"""
jade_parrotfish.py  -  Jade parrotfish (shallow sea): parrotfish + spotted eagle ray, 1.5 m long, wings 1.9 m across. Ambient.
It bites dead reef with a beak like polished jade, and it drops clean green sand as it swims. Every jade-coloured beach is its work.
From photos: the parrotfish's deep body, steep brow, fused beak, big overlapping scales, pink lines round the mouth and long fins; the eagle ray's pointed wings, black back with pale rings, white underside with fine scribbles, and whip tail.
WaveA and WaveB are the wing beat (see blindray.py). The sand falls in ten puffs that start again and again.
Metres. y = forwards, z = up.   Run: python3 jade_parrotfish.py <picture or blend> <size> <samples> [main|face|low|film]
"""
import sys, os; H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H_, "../CenoteBlindray")); from blindray import *
LOOP = 120; BEAT = 2; EYE_ = None; VENT = A([0, -.30, -.165])
INK, JADE, PALEJ, TURQ, PINK, BONE = (.005, .016, .020), (.022, .215, .120), (.34, .62, .44), (.012, .235, .270), (.50, .15, .17), (.66, .66, .58)
def prof(y): return np.interp(y, [-.66, -.52, -.34, -.12, .10, .28, .42, .52, .60], [.070, .092, .145, .190, .208, .196, .158, .108, .050])
def mid(y): return np.interp(y, [-.66, -.3, .1, .42, .60], [.010, .004, .0, -.012, -.040])
def half(y): return prof(y) * .56                                                           # half the thickness of the body
def scales(y, h, sy=.056, sh=.060, R=.98):
    """Big overlapping scales. Returns how far the point is from the free edge of the scale it is on, how far back on that scale, and a number of its own for every scale."""
    p, q = y / sy, h / sh; best = np.full(len(y), -1e9); ed, bk, idn = np.zeros(len(y)), np.zeros(len(y)), np.zeros(len(y))
    for dj in (2, 1, 0, -1):
        j = np.floor(p) + dj
        for di in (0, 1): o = (j % 2) * .5; i = np.floor(q - o) + di + o; d = np.hypot(p - j, (q - i) * 1.05); ok = (d < R) & (j > best); ed[ok], bk[ok], idn[ok] = (R - d)[ok], (j - p)[ok], (np.sin(j * 12.9 + i * 78.2)[ok] * 43758.5) % 1; best[ok] = j[ok]
    return ed, bk, idn
def spots(P, N, seed, gap, keep):
    """Where the eagle ray's pale rings sit: never closer than the gap."""
    g = np.random.default_rng(seed); i = np.nonzero(keep)[0]; i = g.choice(i, min(5000, len(i)), replace=False); out = []
    for k in i:
        if all(np.linalg.norm(P[k] - q) > gap * s for q, s in out): out.append((P[k], g.uniform(.55, 1.35)))
    return A([q for q, _ in out]), A([s for _, s in out])
def ring(P, S, sz, r):
    if not len(S): return np.zeros(len(P)), np.zeros(len(P))
    d, j = cKDTree(S).query(P); w = .20 * noise(P, 26, 77, 3); q = d / (r * sz[j]) + w; brk = np.clip(1.05 - 1.1 * ss(.05, .6, noise(P, 20, 78, 2)), 0, 1); return brk * np.exp(-((q - .80) / .26) ** 2), ss(.9, .3, q)
def body():
    global EYE_; C = Clay(); ys = [.56, .46, .34, .20, .04, -.14, -.32, -.48, -.64]
    for a, b in zip(ys[:-1], ys[1:]): C.pill("b", (0, a, float(mid(a))), (0, b, float(mid(b))), float(prof(a)), float(prof(b)), .05, (1, 0, 0), .56, mirror=0)
    C.pill("h", (0, .46, .075), (0, .28, .135), .060, .085, .06, (1, 0, 0), .62, mirror=0); C.pill("h", (0, .48, -.030), (0, .566, -.048), .070, .047, .04, (1, 0, 0), .84, mirror=0); C.ball("h", (.052, .40, -.055), (.045, .085, .070), melt=.05); C.ball("h", (.060, .445, .060), (.022, .040, .032), melt=.03)
    d = unit((.94, .16, .22)); t_ = np.linspace(0, .2, 1200)[:, None]; P_ = A([0, .455, .050]) + d * t_; EYE_ = P_[int(np.argmax(C.d(P_) > 0))]
    v, f = C.skin((-.17, -.76, -.25), (.17, .72, .27), .0034); N = C.normal(v, .002); N = N if (N * (v - v * (0, 1, 0))).sum() > 0 else -N; f = f if (vnorm(v, f) * N).sum() > 0 else f[:, ::-1]; x, y, z = v.T; ax = np.abs(x); zc = z - mid(y); r = prof(y); th = np.arctan2(zc, ax / .56); h = th * (.19 * .78) + .0005
    n1, n2, n3 = noise(v, 2.6, 3, 4), noise(v, 11, 4, 3), noise(v, 46, 5, 3); ed, bk, idn = scales(y + .006 * n2, h); on = ss(.36, .25, y + .10 * np.abs(th) * 0) * ss(-.70, -.60, y); rim = np.exp(-(ed / .085) ** 2) * on; face_ = ss(.26, .36, y)
    gill = np.exp(-((np.hypot((y - .36) * 1.05, zc * .62) - .135) / .0052) ** 2) * ss(.30, .24, y) * ss(.155, .10, np.abs(zc)); eye = np.exp(-(((v * np.c_[np.sign(x), 1 + 0 * x, 1 + 0 * x] - EYE_) / .030) ** 2).sum(1)); m_ = ss(.585, .605, y) * ss(.040, .028, np.hypot(ax, (z + .050)))
    lat = np.exp(-((zc - .055 * np.sin((y + .5) * 2.4)) / .0030) ** 2) * on; v2 = v + N * ((.0050 * ss(.0, .9, bk) - .0016) * on - .0052 * rim * 0 - .007 * gill - .010 * eye - .022 * m_ + .0012 * n2 * (1 - on * .6) + .0005 * n3)[:, None]
    top = ss(-.15, .75, np.sin(th) + .20 * n1 + .25 * ss(.0, -.5, y) * 0); sc = mixc(JADE, PALEJ, np.clip(.16 + .42 * idn + .25 * n1, 0, 1) * .75); sc = mixc(sc, TURQ, np.clip(ss(.1, .9, noise(v, 1.3, 8, 3)) * .55 + .2, 0, .8)); sc = mixc(sc, (.004, .040, .045), on * ss(.55, .05, bk) * .75); sc = mixc(sc, (.28, .66, .52), rim * .75); bellyc = mixc((.48, .60, .52), (.66, .68, .58), np.clip(.5 + .5 * n1, 0, 1)); c = mixc(sc, bellyc, ss(-.45, -.95, np.sin(th) + .15 * n2) * .75)
    c = mixc(c, mixc(INK, (.010, .050, .058), np.clip(rim * .9 + .25 * idn * on, 0, 1)), top * .96); S_, sz = spots(v, N, 5, .034, (top > .62) & (y < .50) & (y > -.62) & (x > 0)); S_ = np.r_[S_, S_ * (-1, 1, 1)]; sz = np.r_[sz, sz]; ri, dt = ring(v, S_, sz, .0108); c = mixc(c, (.44, .64, .48), ri * .85 * ss(.35, .6, top)); c = mixc(c, (.02, .10, .09), dt * .5 * (1 - ri) * top)
    # the face: jade skin with pink, wandering lines round the mouth, eye and cheek
    lines = np.exp(-(np.abs(noise(v * (1, 1, 1.3), 6.5, 12, 2)) / .07) ** 2); fc = mixc(mixc((.020, .185, .165), (.10, .42, .31), np.clip(.5 + .6 * n1 + .2 * n2, 0, 1)), PINK, lines * ss(.10, -.02, zc) * .80); mouthb = np.exp(-((np.hypot(ax, (z + .046) * .9) - .064) / .010) ** 2) * ss(.53, .58, y); fc = mixc(fc, PINK, np.clip(ss(.572, .596, y) * .70, 0, .9)); fc = mixc(fc, INK, ss(.05, .13, zc + .012 * n2) * .85); erng = np.exp(-((np.sqrt((((v * np.c_[np.sign(x), 1 + 0 * x, 1 + 0 * x]) - EYE_) ** 2).sum(1)) - .034) / .0055) ** 2); fc = mixc(fc, PINK, erng * .85); c = mixc(c, fc, face_); c = mixc(c, (.03, .012, .016), m_ * .9); c = mixc(c, (.01, .03, .03), gill * .85)
    return v2, f, np.clip(c, 0, 1), np.clip(.22 + .10 * n2 + .12 * (1 - bk) * on + .10 * top, .1, .6), N
def wing(sg):
    """An eagle ray's wing in place of the side fin. Closed all round, thick at the root so it grows out of the body."""
    n, m = 300, 240; u, a = np.meshgrid(np.linspace(0, 1, n) ** 1.15, np.linspace(0, 1, m, endpoint=False), indexing="ij"); le = .315 + .05 * u - .56 * u ** 2.3; te = np.interp(u, np.linspace(0, 1, 9), [-.245, -.165, -.110, -.082, -.080, -.098, -.130, -.168, -.205]); ch = np.maximum(le - te, .010); up = a < .5; c_ = np.where(up, a * 2, 2 - a * 2); t = .040 * (1 - u) ** 1.1 + .0055 + .052 * np.exp(-(u / .085) ** 1.6); sec = np.sin(np.pi * np.clip(c_, 0, 1) ** .62) ** .75; z = (np.where(up, 1, -.72) * t * sec) - .034 + .050 * u ** 1.5; y = le - c_ * ch; x = sg * (.050 + .90 * u); G = np.stack([x, y, z], -1); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); v = G.reshape(-1, 3); N = vnorm(v, F); q = np.repeat([1, 0], [m // 2, m - m // 2]); s_ = np.sign((N[:, 2] * np.tile(q * 2 - 1, n)).sum()); F = F if s_ > 0 else F[:, ::-1]; N = N * s_
    u, c_, up = u.ravel(), c_.ravel(), up.ravel(); n1, n2, n3 = noise(v, 2.6, 21, 4), noise(v, 12, 22, 3), noise(v, 50, 23, 2); fan = u * 30 + c_ * 5 * (1 - u) + .4 * n1; ray = np.exp(-((fan - np.round(fan)) / .20) ** 2) * ss(.25, .6, u) * ss(.1, .4, c_); v = v + N * (.0016 * ray * (1 - .6 * u) + .0016 * n2 * (1 - u) + .0005 * n3)[:, None]; tp = ss(-.05, .35, N[:, 2])
    dark = mixc(INK, (.012, .062, .070), np.clip(.35 + .5 * n1 + .3 * n2, 0, 1) * .8); dark = mixc(dark, (.016, .150, .140), ray * .35); S_, sz = spots(v, N, 31, .037, (N[:, 2] > .3) & (u > .10) & (u < .965) & (c_ > .05) & (c_ < .95)); ri, dt = ring(v, S_, sz, .0118); dark = mixc(dark, (.44, .64, .48), ri * .85); dark = mixc(dark, (.02, .10, .09), dt * .5 * (1 - ri)); scr = np.exp(-(np.abs(noise(v, 15, 33, 2)) / .11) ** 2) * ss(.42, .12, c_) * ss(.1, .35, u); pale = mixc((.50, .60, .53), (.72, .74, .66), np.clip(.5 + .5 * n1, 0, 1)); pale = mixc(pale, (.05, .14, .13), scr * .75); c = mixc(pale, dark, tp); c = mixc(c, (.03, .40, .36), np.exp(-(c_ / .018) ** 2) * .8 + np.exp(-((1 - c_) / .03) ** 2) * .6); return v, F, np.clip(c, 0, 1), np.clip(.26 + .1 * n2, .12, .5)
def beak():
    """Two fused plates of tiny teeth, polished like jade."""
    L = []
    for up in (1, 0):
        n, m = 180, 60; a, b = np.meshgrid(np.linspace(-1.42, 1.42, n), np.linspace(0, 1, m, endpoint=False), indexing="ij"); H = (.058 if up else .050) * (1 - .30 * (np.abs(a) / 1.42) ** 2 + (.26 if up else .05) * np.exp(-(a / .42) ** 2)); o = b < .5; q = np.where(o, b * 2, 2 - b * 2); th = .0105 * (1 - q ** 2.2 * .86); R = (.0510 if up else .0465) + .0070 * np.sin(np.pi * np.clip(q * .85 + .1, 0, 1)) - q * (.0010 if up else .0055); R = (R - np.where(o, 0, th)) * (1 - .30 * np.clip(1 - q / .30, 0, 1) ** 1.8); tooth = np.abs(np.sin(a * 12 + q * 2.5)) ** .5; row = np.abs(np.sin(q * 9 + .6 * np.sin(a * 24))) ** .5; R = R + np.where(o, .00035 * (tooth + row - 1), 0); edge_ = .0016 * np.abs(np.sin(a * 12)) * q ** 4; z0 = .010 if up else -.103; s = -1 if up else 1; z = z0 + s * (q * H - edge_ - .004); x = R * np.sin(a) * .96; y = .590 + R * np.cos(a) * 1.08; G = np.stack([x, y, z], -1); i = np.arange(n * m).reshape(n, m); j = np.roll(i, -1, 1); F = np.stack([i[:-1], j[:-1], j[1:], i[1:]], -1).reshape(-1, 4); v = G.reshape(-1, 3); N = vnorm(v, F); rad_ = np.c_[v[:, 0], v[:, 1] - .592, 0 * v[:, 0]]; F = F if ((N * rad_).sum(1) * np.where(o.ravel(), 1, -1)).sum() > 0 else F[:, ::-1]; q = q.ravel(); n1, n2 = noise(v, 18, 41 + up, 4), noise(v, 60, 43, 3); c = mixc((.014, .150, .078), (.085, .360, .205), np.clip(.40 + .7 * n1, 0, 1)); c = mixc(c, (.70, .78, .64), np.exp(-(np.abs(n1 + .3 * n2) / .05) ** 2) * .35 + ss(.66, .98, q) * .80); c = mixc(c, (.02, .11, .07), (1 - np.minimum(tooth, row).ravel()) * .30 * o.ravel()); c = mixc(c, (.10, .06, .06), ss(.10, .0, q) * .7); L.append((v, F, c, np.full(len(v), .07)))
    return L
def fin(G, seed, rays, c0, c1, cE, spine=0.):
    """A thin fin with rays. G = rows along the root, columns outwards."""
    n, m = G.shape[:2]; v = G.reshape(-1, 3); i = np.arange(n * m).reshape(n, m); F = np.stack([i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]], -1).reshape(-1, 4); u, a = np.repeat(np.linspace(0, 1, n), m), np.tile(np.linspace(0, 1, m), n); q = u * rays; d = np.abs(q - np.round(q)); ray = np.exp(-(d / .16) ** 2); br = np.exp(-(np.abs(d - .22 * ss(.35, .9, a)) / .06) ** 2) * ss(.35, .5, a); seg = .75 + .25 * np.cos(a * 90); ray = np.maximum(ray * ss(1, .5, a), br) * seg; N = vnorm(v, F); n1 = noise(v, 7, seed, 3); v = v + N * (.0016 * ray * (1 - .7 * a))[:, None]; c = mixc(c0, c1, np.clip(a + .25 * n1, 0, 1)); c = mixc(c, mixc(c1, (.5, .7, .55), .45 * np.ones(len(v))), ray * .55); c = mixc(c, cE, ss(.88, .96, a)); return v, F, np.clip(c, 0, 1), np.full(len(v), .28), np.clip(.70 + .3 * ray + .3 * ss(.3, 0, a) + .25 * ss(.88, .96, a), 0, 1)
def fins():
    L = []; top = lambda y: mid(y) + prof(y) * .985 + .062 * np.exp(-((y - .30) / .13) ** 2)
    n, m = 620, 34; u = np.linspace(0, 1, n); a = np.linspace(0, 1, m); y = .285 - .88 * u; h = .092 * ss(0, .05, u) ** .6 * (.80 + .35 * ss(.55, .92, u)) * ss(1.01, .965, u) ** .5; h = h * (1 + .07 * np.abs(np.sin(u * 9 * np.pi)) * ss(.55, .45, u)); G = np.stack([.010 * np.sin(u * 21)[:, None] * a ** 1.5, y[:, None] - .060 * a ** 1.3 * (1 + .6 * ss(.7, 1, u))[:, None], (top(y) - .012)[:, None] + h[:, None] * a], -1); L.append(fin(G, 51, 21, INK, (.018, .18, .16), (.05, .42, .60)))
    n = 360; u = np.linspace(0, 1, n); y = -.205 - .375 * u; h = .078 * ss(0, .10, u) ** .6 * ss(1.01, .95, u) ** .5 * (1 + .25 * ss(.6, .95, u)); G = np.stack([.008 * np.sin(u * 13)[:, None] * a ** 1.5, y[:, None] - .050 * a ** 1.3, (mid(y) - prof(y) * .975 + .012)[:, None] - h[:, None] * a], -1); L.append(fin(G, 52, 12, (.10, .34, .26), (.03, .24, .24), (.05, .42, .60)))
    n, m = 560, 60; t = np.linspace(-1, 1, n); a = np.linspace(0, 1, m); ang = t * 1.02; ln = .195 + .30 * np.abs(t) ** 3.4; G = np.stack([.016 * np.sin(t * 7)[:, None] * a ** 2, -.630 - (ln * np.cos(ang * .80))[:, None] * a, .010 + (.070 * t)[:, None] * (1 - a) + .070 * t[:, None] * a + (ln * np.sin(ang))[:, None] * a ** 1.05 * .88], -1); v, F, c, ro, al = fin(G, 53, 16, (.016, .17, .16), (.05, .40, .33), (.04, .36, .58)); tt, aa = np.repeat(np.abs(t), m), np.tile(a, n); c = mixc(c, PINK, np.exp(-((aa - .60) / .05) ** 2) * ss(.85, .4, tt) * .7); c = mixc(c, INK, ss(.72, .95, tt) * .75); L.append((v, F, c, ro, al))
    for sg in (-1, 1): v, F, (uu, w) = leaf((sg * .050, .205, -.170), (sg * .42, -.62, -.72), (sg * 1, 0, .2), .215, .056, .25, (.55, .75), .04, 90, 41, 3 + sg, .05); q = w * 4.5; ray = np.exp(-((q - np.round(q)) / .16) ** 2); N = vnorm(v, F); v = v + N * (.0012 * ray)[:, None]; c = mixc(mixc((.24, .48, .36), (.03, .28, .26), uu), (.5, .7, .55), ray * .35); c = mixc(c, (.05, .42, .60), ss(.84, .97, np.abs(w)) * .9 * ss(.05, .2, uu)); L.append((v, F, np.clip(c, 0, 1), np.full(len(v), .28), np.clip(.75 + .25 * ray, 0, 1)))
    X = spline([(0, -.60, .004), (0, -.80, .008), (0, -1.05, .020), (0, -1.35, .020), (0, -1.66, .050)], 420); s = np.linspace(0, 1, 420); v, F = tube(X, np.interp(s, [0, .1, .4, 1], [.018, .0125, .0070, .0012]), 20); q = np.r_[np.repeat(s, 20), 0, 1]; n1 = noise(v, 12, 55, 3); c = mixc(INK, (.02, .10, .10), np.clip(.4 + .6 * n1, 0, 1)); c = mixc(c, (.52, .70, .55), ss(.72, .86, np.sin(q * 130)) * ss(1, .2, q) * .7); L.append((v, F, c, np.full(len(v), .3), np.ones(len(v))))
    for k in range(2): v, F = tube(spline([(.004 * k, -.66 - .03 * k, .020), (.006 * k, -.74 - .03 * k, .034), (.010 * k, -.84 - .03 * k, .042)], 40), np.linspace(.0050, .0004, 40), 9, .6); L.append((v, F, np.tile((.62, .66, .55), (len(v), 1)), np.full(len(v), .25), np.ones(len(v))))
    return L
def eyes():
    L = []
    for sg in (-1, 1): e = EYE_ * (sg, 1, 1); fw = unit((sg * .94, .18, .16)); b, bf, t, _ = ball_mesh(e - fw * .0135, .0240, fw, 60, .10, .42); g_ = A([0, 0, 1.]); c = mixc((.003, .003, .004), (.30, .36, .10), ss(.44, .50, t)); an = np.arctan2((b - e) @ np.cross(fw, g_), (b - e) @ g_); c = mixc(c, PINK, ss(.2, .8, np.sin(an * 7)) * ss(.52, .60, t) * .6); c = mixc(c, (.03, .30, .25), ss(.72, .82, t)); c = mixc(c, (.012, .03, .03), ss(.98, 1.08, t)); L.append((b, bf, c, np.full(len(b), .03)))
    return L
def beatw(v, iswing):
    """The wing beat travels outwards and back along the wing; the body rides up and down a little, and the tail follows from side to side."""
    x, y = v[:, 0], v[:, 1]; u = np.clip((np.abs(x) - .05) / .90, 0, 1) * iswing; w = ss(.06, .30, u) * .25 + u; ph = -1.5 * u - .9 * (.30 - y) * ss(.1, .6, u); t = np.clip((.05 - y) / 1.2, 0, 1.4) * (1 - iswing); out = []
    for q in (0, np.pi / 2): D = np.zeros_like(v); D[:, 2] = .215 * w ** 1.35 * np.sin(ph + q) - .012 * np.sin(q); D[:, 0] = -np.sign(x) * .060 * u ** 1.6 * np.abs(np.sin(ph + q)) + .055 * t ** 1.7 * np.sin(q * 1. + y * 2.4); D[:, 1] = -.035 * u * np.cos(ph + q) * .6; out.append(D)
    return out
def skin(nm, alpha=False, film=380., bump=.12, coat=.45, sss=.15):
    m = mat(nm, attr="Col", sss=sss, coat=coat, spec=.5, alpha="Al" if alpha else None); T = m.node_tree; L = T.links.new; I = T.nodes["Principled BSDF"].inputs; I["Subsurface Radius"].default_value = (.010, .014, .010); q = T.nodes.new("ShaderNodeAttribute"); q.attribute_name = "Ro"; L(q.outputs["Fac"], I["Roughness"]); nz = T.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 190; bp = T.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = .001; L(nz.outputs[0], bp.inputs["Height"]); L(bp.outputs[0], I["Normal"])
    for k, x in (("Thin Film Thickness", film), ("Thin Film IOR", 1.42)):
        if film and k in I: I[k].default_value = x
    return m
def live(nm, v, f, c, ro, m, root, al=None, iswing=None):
    o = add(nm, v, f, m, np.clip(c, 0, 1), dict(Ro=np.broadcast_to(ro, (len(v),)).astype(float), **({"Al": al} if al is not None else {}))); o.parent = root; o.shape_key_add(name="Rest")
    for k_, D in enumerate(beatw(v, iswing if iswing is not None else np.zeros(len(v)))):
        k = o.shape_key_add(name="WaveA" if k_ == 0 else "WaveB"); k.slider_min = -1; k.data.foreach_set("co", (v + D).astype(np.float32).ravel())
        for fr in range(1, LOOP + 2, 3): w = (fr - 1) / LOOP * 2 * np.pi * BEAT; k.value = np.cos(w) if k_ == 0 else -np.sin(w); k.keyframe_insert("value", frame=fr)
    return o
def parrotfish(S, z=.92):
    root = bpy.data.objects.new("JadeParrotfish", None); S.collection.objects.link(root); sk = skin("JadeSkin"); v, f, c, r, N = body(); live("Body", v, f, c, r, sk, root)
    for sg in (-1, 1): v, f, c, r = wing(sg); live("Wing", v, f, c, r, sk, root, None, np.ones(len(v)))
    B = beak(); v, f, c = merge(B); live("Beak", v, f, c, .07, skin("JadeBeak", False, 0, .0, .9, .35), root); L = fins(); v, f, c = merge([q[:4] for q in L]); live("Fins", v, f, c, np.concatenate([q[3] for q in L]), skin("JadeFin", True), root, np.concatenate([q[4] for q in L])); E = eyes(); v, f, c = merge(E); live("Eyes", v, f, c, .03, skin("JadeEye", False, 0, .0), root)
    for fr in range(1, LOOP + 2, 10): t = (fr - 1) / LOOP * 2 * np.pi; root.location = (0, 0, z + .03 * np.sin(t)); root.rotation_euler = (-.13 + .02 * np.sin(t + 1), .05 * np.sin(t), 0); [root.keyframe_insert(k, frame=fr) for k in ("location", "rotation_euler")]
    return root
GREEN = ((.026, .165, .085), (.170, .400, .230))
def sand(S, z=.92):
    """The green sand: ten puffs of grains that fall from the vent, spread out and settle on a little heap."""
    g = np.random.default_rng(9); t = A([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]) / 1.7; tf = A([(0, 1, 2), (0, 3, 1), (0, 2, 3), (1, 3, 2)]); m = mat("JadeSand", rough=.45, attr="Col", spec=.6); p0 = A([0, VENT[1], z + VENT[2] + .05])
    for k in range(10):
        n = 1500; P = g.normal(0, 1, (n, 3)) * (.050, .070, .085); P[:, 1] -= .05 * P[:, 2]; r = g.uniform(.0022, .0056, n); V_ = (P[:, None] + t[None] * r[:, None, None]).reshape(-1, 3); F_ = (np.arange(n)[:, None, None] * 4 + tf[None]).reshape(-1, 3); c = np.repeat(mixc(*GREEN, g.random(n)), 4, 0); o = add("FallingSand", V_, F_, m, c); off = k * LOOP // 10
        for fr in range(1 - LOOP, 2 * LOOP + 2, 6): q = ((fr + off) % LOOP) / LOOP; o.location = p0 + A([.03 * np.sin(k * 2.), -.34 * q ** 1.2, -(p0[2] - .01) * q]); o.scale = (.12 + 1.05 * q ** .8,) * 3 if q > .02 else (.05,) * 3; o.rotation_euler = (0, 0, k * 2.1 + q); [o.keyframe_insert(c_, frame=fr) for c_ in ("location", "scale", "rotation_euler")]
def reef(S, lite):
    """A dead reef: bare branching coral and boulders, bitten white in places, standing in jade sand."""
    o = bpy.data.objects["PoolFloor"]; n = len(o.data.vertices); v = np.empty(n * 3, np.float32); o.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); a = o.data.attributes["Col"]; c = np.empty(n * 4, np.float32); a.data.foreach_get("color", c); c = c.reshape(-1, 4); n1, n2 = noise(v, .5, 61, 4), noise(v, 4, 62, 3); lum = np.clip(c[:, :3].mean(1) * 2.6, 0, 1); k = ss(-.55, .25, n1 + ss(3.5, .6, np.hypot(v[:, 0], v[:, 1] + .6)) * .8); c[:, :3] = mixc(c[:, :3], mixc(*GREEN, np.clip(lum + .2 * n2, 0, 1)), k * .9); a.data.foreach_set("color", c.ravel()); hp = .11 * np.exp(-((v[:, 0] / .34) ** 2 + ((v[:, 1] + .62) / .40) ** 2)); v[:, 2] += hp; o.data.vertices.foreach_set("co", v.ravel()); T = cKDTree(v[:, :2]); gz = lambda x, y: float(v[T.query([x, y])[1], 2]); g = np.random.default_rng(12); L = []; rk = bpy.data.materials["DrownedRock"]
    from camp_kettle import stone
    def grow(p, d, r, ln, dep):
        q = [p]; dd = d
        for _ in range(4): dd = unit(dd + g.normal(0, .16, 3) + A([0, 0, .10])); q.append(q[-1] + dd * ln / 4)
        v_, f_ = tube(spline(q, 22), np.linspace(r, r * (.72 if dep else .45), 22) * (1 + .06 * np.sin(np.arange(22) * 2.)), 12); N = vnorm(v_, f_); cup = ss(.25, .6, noise(v_, 42, int(g.integers(99)), 2)); v_ = v_ + N * (.0045 * cup + .002 * noise(v_, 14, 3, 3))[:, None]; cc = mixc((.26, .23, .17), (.52, .49, .40), np.clip(.4 + .5 * cup + .4 * noise(v_, 5, 7, 3), 0, 1)); cc = mixc(cc, (.10, .15, .08), ss(.0, .6, noise(v_, 3, 9, 3)) * .6 * (dep > 1)); L.append((v_, f_, cc, None))
        if dep:
            for _ in range(int(g.integers(2, 4))): grow(q[int(g.integers(2, 5))], unit(dd + g.normal(0, .75, 3) + A([0, 0, .25])), r * .72, ln * g.uniform(.65, .9), dep - 1)
    for x, y, s in ((-1.05, .55, 1.), (-1.5, -.5, 1.3), (-.75, 1.75, .9), (.30, 2.05, .8), (-2.1, .9, 1.4), (1.15, -1.9, 1.1), (-.9, -1.9, 1.2)):
        for k in range(5): grow(A([x + g.normal(0, .12) * s, y + g.normal(0, .12) * s, gz(x, y) - .05]), unit(A([g.normal(0, .5), g.normal(0, .5), 1.])), .042 * s, .24 * s, 2 if lite else 3)
    vv, ff, cc = merge(L); add("DeadCoral", vv, ff, rk, np.clip(cc, 0, 1))
    for k, (x, y, h) in enumerate(((-.42, 1.30, .48), (-1.9, 1.9, .6), (1.9, -1.3, .36))):
        v_, f_ = stone(g, 1., (h, h * .95, h * .85)); gr = np.abs(np.sin(noise(v_, 1.6 / h, k + 70, 2) * 9)) ** .6; N = vnorm(v_, f_); n1 = noise(v_, 3, k + 71, 4); b_ = np.zeros(len(v_))
        for _ in range(9 if k == 0 else 4): q = v_[g.integers(len(v_))]; d_ = np.linalg.norm(v_ - q, axis=1); b_ = np.maximum(b_, ss(.085, .055, d_ + .012 * n1))
        v_ = v_ - N * (.014 * (1 - gr) * (1 - b_) + .020 * b_)[:, None]; cc = mixc((.19, .175, .125), (.47, .44, .34), np.clip(gr * .8 + .3 * n1, 0, 1)); cc = mixc(cc, (.10, .15, .08), ss(.1, .7, n1) * .5); cc = mixc(cc, (.72, .71, .64), b_ * .85); add("BittenCoral", v_ + A([x, y, gz(x, y) + h * .25]), f_, rk, np.clip(cc, 0, 1))
if __name__ == "__main__":
    out, z, spp = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]); lite = out.endswith(".blend"); bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; underwater(S, lite); cave(lite, lambda p: np.hypot(p[0], p[1]) < 4.4 or (p[0] > 0 and p[1] > -1)); reef(S, lite); parrotfish(S); sand(S); S.frame_start, S.frame_end = 1, LOOP; S.render.fps = 30; S.frame_set(20)
    for a_ in bpy.data.materials:
        ad = a_.node_tree.animation_data if a_.node_tree else None
        if ad and ad.action and a_.name.startswith(("PoolSand", "DrownedRock")): vo = [n for n in a_.node_tree.nodes if n.type == "TEX_VORONOI" and n.voronoi_dimensions == "4D"][0]; a_.node_tree.animation_data_clear(); [(setattr(vo.inputs["W"], "default_value", w), vo.inputs["W"].keyframe_insert("default_value", frame=fr)) for fr, w in ((1, 0), (61, .6), (121, 0))]
    l = bpy.data.lights.new("OpenWater", "AREA"); l.energy = 70; l.size = 3.2; l.color = (.86, .98, 1.); o = bpy.data.objects.new("OpenWater", l); S.collection.objects.link(o); o.location = (2.6, 1.6, 2.9); o.rotation_euler = (V((0, .1, .9)) - V(o.location)).to_track_quat("-Z", "Y").to_euler()
    if lite: S.view_settings.exposure = .4; ready(); bpy.ops.wm.save_as_mainfile(filepath=out, compress=True); sys.exit()
    size = (int(1300 * z), int(950 * z)); S.view_settings.exposure = .2; S.render.use_persistent_data = False; only = [q for q in ("main", "face", "low", "film") if q in sys.argv] or ["main", "face", "low"]
    if "film" in only: [(S.frame_set(fr), photo(out.replace(".png", "_f%03d.png" % fr), (2.45, 1.75, 1.50), (-.02, -.14, .72), 39, size, spp, 9.)) for fr in (1, 16, 31, 46)]
    if "main" in only: photo(out, (2.45, 1.75, 1.50), (-.02, -.14, .72), 39, size, spp, 9., (0, .2, .9))
    if "face" in only: photo(out.replace(".png", "_face.png"), (1.02, 1.62, 1.02), (.06, .36, .88), 50, size, spp, 9., (0, .5, .9))
    if "low" in only: S.frame_set(52); photo(out.replace(".png", "_low.png"), (2.5, -.55, .55), (-.02, -.30, .66), 34, size, spp, 9., (0, -.2, .8))
