"""
scales.py  -  STAGE 3: the armour of the Lantern pangolin
================================================================================
WHAT WAS MEASURED OFF THE PHOTOS
  - 17 rows of scales run unbroken from the crown to the hips, so a scale's size follows the body's
    girth: about 1 cm on the forehead, 8 cm on the back, 3 cm on the forearm.
  - Every other row is shifted by half a scale, like roof tiles.
  - Each scale is a thin, broad shield: narrow root, wide free edge, one small hooked point (not always
    in the middle), and chips where it has knocked into things. Old big scales are blunter and more chipped.
HOW IT WORKS
  1. Walk along the animal laying rings of scale positions, on the body, then down each limb.
  2. For each one, feel how the body curves underneath and bend the scale to match.
  3. Tilt it just enough to clear the scales it lies on. Nothing is copied: every scale is drawn fresh.
"""
import numpy as np
import sculpt as S
rng = np.random.default_rng(11)

def hit(origin, ray, start):
    """Come in from outside along a ray until we touch the skin."""
    t = np.full(len(origin), start, float)
    for _ in range(60): d = S.body(origin + ray * t[:, None]); t = np.maximum(t - d * .8, 0)
    return origin + ray * t[:, None]

def normal(P, e=.004):
    g = np.stack([S.body(P + np.eye(3)[i] * e) - S.body(P - np.eye(3)[i] * e) for i in range(3)], 1); return g / np.linalg.norm(g, axis=1, keepdims=True)

T_ = S.torso; ARC = T_.t * T_.L
def section(i, n=241):
    """Distances around one slice of the body, measured from the middle of the back."""
    th = np.linspace(0, np.pi, n); up, dn, w, p = T_.Q[i]; c, s = np.cos(th), np.sin(th); r = (np.abs(c / np.where(c > 0, up, dn)) ** p + np.abs(s / w) ** p) ** (-1 / p); x, y = r * c, r * s; return th, np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]

U = lambda *v: np.array(v, float)
u_of = T_.P[:, 0]; KU = U(.040, .080, .115, .160, .205, .285, .360, .450, .550, .650, .800, .920, 1.05, 1.18, 1.30, 1.375, 1.40)
GAP = U(.0062, .0078, .0100, .0145, .0205, .0290, .0345, .0385, .0410, .0440, .0470, .0445, .0385, .0300, .0205, .0120, .010)           # distance between neighbouring rows
REACH = U(.019, .031, .044, .100, .172, .262, .296, .306, .315, .262, .190, .165, .138, .106, .070, .038, .02)                               # how far down the side the scales go

def body_spots():
    out = []; a, k = np.interp(.036, u_of, ARC), 0
    while a < ARC[-1] - .012:
        i = int(np.searchsorted(ARC, a)); u = u_of[i]; g, R = np.interp(u, KU, GAP), np.interp(u, KU, REACH); th, arc = section(i); J = int(R / g + .35)
        for j in range(-J, J + 1):
            if (j + k) % 2: continue
            q = abs(j) * g * (1 + rng.normal(0, .018)); an = np.interp(q, arc, th) * np.sign(j) if j else rng.normal(0, .01); edge = abs(j) / max(J, 1); out.append((i, an, g * (1 - .16 * edge ** 3 * (u < .62)), 0, edge, u))
        a += .725 * g * (1 + rng.normal(0, .02)); k += 1
    # the flat underside of the tail is armoured too
    a, k = np.interp(.70, u_of, ARC), 0
    while a < ARC[-1] - .03:
        i = int(np.searchsorted(ARC, a)); u = u_of[i]; g = np.interp(u, KU, GAP) * .92; th, arc = section(i); half = arc[-1] - np.interp(u, KU, REACH) - g * 1.25
        for j in range(-6, 7):
            if (j + k) % 2 or abs(j) * g > half: continue
            out.append((i, np.interp(arc[-1] - abs(j) * g, arc, th) * (np.sign(j) or 1), g, 1, 0, u))
        a += .725 * g; k += 1
    I = np.array([o[0] for o in out]); an = U(*[o[1] for o in out]); ray = np.cos(an)[:, None] * T_.N[I] + np.sin(an)[:, None] * T_.B[I]; P = hit(T_.P[I], ray, .30); skin = T_.dist(P); ok = skin < .046
    al = T_.T[I]; return dict(P=P[ok], along=al[ok], g=U(*[o[2] for o in out])[ok], edge=U(*[o[4] for o in out])[ok], u=U(*[o[5] for o in out])[ok], part=np.where(U(*[o[3] for o in out])[ok] > 0, 3, np.where(U(*[o[5] for o in out])[ok] > .70, 2, np.where(U(*[o[5] for o in out])[ok] < .17, 1, 0))))

def limb_spots(path, gaps, rads, cover, outward, part, t0):
    """Rings of scales down a limb. path = joints, gaps = row distance at each joint, cover = share of the way round."""
    L = S.Loft(path, [(r, r, r, 2) for r in rads], outward, 400); arc = L.t * L.L; ks = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.asarray(path, float), axis=0), axis=1))]; ks /= ks[-1]; out = []; a, k = t0 * L.L, 0
    while a < L.L:
        i = min(int(np.searchsorted(arc, a)), 399); g, r = np.interp(L.t[i], ks, gaps), np.interp(L.t[i], ks, rads); c = np.interp(L.t[i], ks, cover); J = int(np.pi * r * c / g + .3)
        for j in range(-J, J + 1):
            if (j + k) % 2 == 0: out.append((i, j * g / r * (1 + rng.normal(0, .02)), g, r))
        a += .74 * g * (1 + rng.normal(0, .02)); k += 1
    I = np.array([o[0] for o in out]); an = U(*[o[1] for o in out]); r = U(*[o[3] for o in out]); ray = np.cos(an)[:, None] * L.N[I] + np.sin(an)[:, None] * L.B[I]; P = hit(L.P[I], ray, .14); far = np.linalg.norm(P - L.P[I], axis=1); ok = (far < r * 1.9) & (P[:, 1] > .02); g = U(*[o[2] for o in out]); n = ok.sum()
    return dict(P=P[ok], along=L.T[I][ok], g=g[ok], edge=np.abs(an[ok]) / np.pi, u=L.t[I][ok], part=np.full(n, part))

def spots():
    A = limb_spots([S.SHO + (.004, .0, .012), S.ELB, (.295, .136, .240), S.WRI, S.KNU + (-.034, 0, -.010)], [.0240, .0210, .0190, .0135, .0084], [.068, .050, .048, .037, .033], [.86, .84, .84, .78, .62], (.25, 1, .1), 4, .02)
    H = limb_spots([S.HIP + (0, .01, .02), S.KNEE, (.500, .149, .098), (.505, .150, .055), (.480, .152, .044), (.432, .153, .030)], [.0290, .0225, .0170, .0145, .0125, .0095], [.080, .066, .051, .048, .044, .040], [.55, .74, .84, .80, .50, .45], (.1, 1, 0), 5, .10)
    B = body_spots(); D = [B]
    for q in (A, H): m = {k: v.copy() for k, v in q.items()}; m["P"][:, 1] *= -1; m["along"][:, 1] *= -1; D += [q, m]
    return patch({k: np.concatenate([d[k] for d in D]) for k in B})

def patch(D, limit=400):
    """Look for bare spots inside the armour and grow a scale there, sized and turned like its neighbours. Belly, throat and inner legs stay bare, as on the real animal."""
    from scipy.spatial import cKDTree
    n = 26000; q = np.random.default_rng(5); i = q.integers(int(np.searchsorted(u_of, .20)), int(np.searchsorted(u_of, .72)), n); an = q.uniform(-2.6, 2.6, n); X = hit(T_.P[i], np.cos(an)[:, None] * T_.N[i] + np.sin(an)[:, None] * T_.B[i], .30)
    for a, b, r in ((S.SHO, S.ELB, .15), (S.ELB, S.WRI, .12), (S.WRI, S.KNU + (-.03, 0, -.01), .10), (S.HIP, S.KNEE, .16), (S.KNEE, np.array([.505, .15, .05]), .12)):       # feel round the limbs too
        m = 5000; c = a + (b - a) * q.random((m, 1)); v = q.normal(size=(m, 3)); d = (b - a) / np.linalg.norm(b - a); v -= (v @ d)[:, None] * d; v /= np.linalg.norm(v, axis=1, keepdims=True); Y = hit(c, v, r); X = np.r_[X, Y, Y * (1, -1, 1)]
    X = X[np.abs(S.body(X)) < .002]; N = normal(X); out = N[:, 1] * np.sign(X[:, 1]); front = X[:, 0] < .40; good = np.where(front, (N[:, 2] > -.55) & (out > -.05), (N[:, 2] > -.35) & (out > .05)) & (np.abs(X[:, 1]) > .03) & ~((X[:, 0] < .235) & (X[:, 2] < .40) & (X[:, 2] > .285)); X, N = X[good], N[good]; add = 0
    def middle(D): t = D["along"] - (D["along"] * D["n"]).sum(1, keepdims=True) * D["n"]; return D["P"] + t / np.linalg.norm(t, axis=1, keepdims=True) * D["g"][:, None] * 1.55
    D["n"] = normal(D["P"]); keep = np.ones(len(D["P"]), bool); C = middle(D); big = np.argsort(-D["g"]); tree = cKDTree(C)
    for i in big:                                               # where two sets of scales meet, drop the ones that would be nearly buried
        if keep[i]:
            for j in tree.query_ball_point(C[i], .86 * D["g"][i]):
                if j != i and D["g"][j] <= D["g"][i]: keep[j] = False
    keep &= np.linalg.norm(C * (1, 0, 1) - (.146, 0, .395), axis=1) + np.abs(np.abs(C[:, 1]) - .055) > .024      # leave the ear clear
    D = {k: v[keep] for k, v in D.items()}
    while add < limit:
        C = middle(D); d, j = cKDTree(C).query(X, k=4); g = D["g"][j]; bare = (d / g).min(1); w = int(np.argmax(bare))
        if bare[w] < 1.36: break
        near = j[w]; wt = 1 / d[w]; wt /= wt.sum(); al = (D["along"][near] * wt[:, None]).sum(0); al -= (al @ N[w]) * N[w]; al /= np.linalg.norm(al) + 1e-9; gg = float((D["g"][near] * wt).sum()); root = X[w] - al * gg * 1.55; root = root - N[w] * 0; rn = normal(root[None])[0]; root = root - rn * S.body(root[None])[0]
        for k, v in dict(P=root, along=al, g=gg * .97, edge=.6, u=D["u"][near[0]], part=D["part"][near[0]], n=rn).items(): D[k] = np.concatenate([D[k], np.asarray(v)[None]])
        add += 1
    print("bare spots filled:", add); return D

NX, NY = 19, 17
def plates(D, nx=NX, ny=NY):
    """Draw every scale. Returns points, faces and, for each point: across (-1..1), along (0..1), and a random number per scale."""
    P, g, part = D["P"], D["g"], D["part"]; n = len(P); N = normal(P); T = D["along"] - (D["along"] * N).sum(1, keepdims=True) * N; T /= np.linalg.norm(T, axis=1, keepdims=True)
    yaw = rng.normal(0, .045, n); B = np.cross(N, T); T = T * np.cos(yaw)[:, None] + B * np.sin(yaw)[:, None]; B = np.cross(N, T)
    limbs = part >= 4; head = part == 1; W = g * 1.17 * (1 + rng.normal(0, .035, n)) * np.where(limbs, .98, 1); L = g * np.where(head, 2.12, np.where(limbs, 2.45, 2.62)) * (1 + rng.normal(0, .045, n)); old = np.clip(rng.beta(2, 2.4, n) + .15 * (g > .03) - .25 * head, 0, 1)
    # feel the body's bend under each scale: sample a 5x5 patch and fit a smooth bowl through it
    ga, gb = np.meshgrid(np.linspace(-.95, .95, 5), np.linspace(0, 1, 5)); ga, gb = ga.ravel(), gb.ravel(); X = ga[None] * W[:, None]; Y = gb[None] * L[:, None]; Q = P[:, None] + X[..., None] * B[:, None] + Y[..., None] * T[:, None]; z = np.zeros_like(X)
    for _ in range(12): z -= .7 * S.body((Q + z[..., None] * N[:, None]).reshape(-1, 3)).reshape(z.shape)
    z = np.clip(z, -.5 * L[:, None], .35 * L[:, None]); co = np.empty((n, 6))
    for i in range(n): A = np.stack([X[i] * 0 + 1, X[i], Y[i], X[i] ** 2, X[i] * Y[i], Y[i] ** 2], 1); q = np.linalg.lstsq(np.r_[A, np.diag([0, 0, 0, .5, .5, .5]) * L[i] ** 2], np.r_[z[i], np.zeros(6)], rcond=None)[0]; q[2] = np.clip(q[2], -.55, .22); q[1] = np.clip(q[1], -.45, .45); co[i] = q; co[i, 0] = np.clip(q[0], -.004, .004)
    a = np.linspace(-1, 1, nx); b = np.linspace(0, 1, ny) ** .9; AA, BB = np.meshgrid(a, b); V, F, at = [], [], []; top = nx * ny; idx = np.arange(top).reshape(ny, nx)
    f1 = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); rim = np.r_[idx[0], idx[1:, -1], idx[-1, -2::-1], idx[-2:0:-1, 0]]; f2 = f1[:, ::-1] + top; f3 = np.stack([rim, np.roll(rim, -1), np.roll(rim, -1) + top, rim + top], 1)[:, ::-1]; face = np.r_[f1, f2, f3]
    for i in range(n):
        o = old[i]; sk = rng.normal(0, .10); lean = rng.normal(0, .07); root = rng.uniform(.46, .60); wid = root + (1 - root) * np.sin(np.clip(BB / .56, 0, 1) * np.pi / 2) ** .9 - .10 * np.clip((BB - .62) / .38, 0, 1) ** 2
        # the free edge: a broad curve, one hooked point, wear and chips
        c = rng.uniform(.20, .34); cusp = np.clip(rng.normal(.085, .035), .01, .17) * (1 - .75 * o); cw = rng.uniform(.10, .20); tip = sk; d = np.abs(a - tip) / (1 + np.sign(a - tip) * -tip); cusp *= .35 if head[i] else 1; e = 1 - c * d ** rng.uniform(1.9, 2.7) + cusp * np.exp(-(np.abs(a - tip) / cw) ** 1.4)
        for _ in range(0 if head[i] else rng.poisson(.4 + 2.2 * o)): m, w, h = rng.uniform(-.8, .8), rng.uniform(.05, .20), rng.uniform(.02, .10) * (.4 + o); e -= h * np.clip(1 - np.abs(a - m) / w, 0, 1) ** rng.uniform(.5, 1.2)
        wob = np.interp(a, np.linspace(-1, 1, 12), rng.normal(0, .005 if head[i] else .008 + .010 * o, 12)); e += wob
        x = (AA * wid + lean * BB ** 2) * W[i]; y = BB * (1 + (e[None] - 1) * BB ** 1.6) * L[i]; h = co[i] @ np.stack([x * 0 + 1, x, y, x ** 2, x * y, y ** 2]).reshape(6, -1); h = h.reshape(x.shape)
        size = W[i] / 1.17; th = (.125 * size + .0005) * (1 - .35 * np.abs(AA) ** 4) * (1 - .30 * BB ** 6); rise = size * (.03 + .375 * BB * (.92 + .16 * o)) ; soft = np.clip(1 - (np.maximum(np.abs(AA) - .80, 0) / .20) ** 2, 0, 1) * np.clip(1 - (np.maximum(BB - .90, 0) / .10) ** 2, 0, 1); puff = .34 if head[i] else rng.uniform(.13, .22); dome = size * .05 * (soft - 1) + size * puff * (1 - np.abs(AA) ** 2.2) * np.sin(np.clip(BB * 1.05, 0, 1) * np.pi * .62); curl = size * .035 * np.clip(BB - .75, 0, 1) / .25 * rng.normal(0, .8); warp = size * .030 * (rng.normal() * AA * BB + rng.normal() * np.sin(AA * 3 + rng.uniform(0, 6)) * BB)
        dip = max(0, co[i, 5]) * L[i] ** 2 * 1.15 + max(0, co[i, 3]) * W[i] ** 2 * .5; rise = rise + dip * BB ** 1.3          # where the body dips, lift the tip so it still stands clear
        z1 = h + rise + dome + curl + warp; pt = P[i] + x[..., None] * B[i] + y[..., None] * T[i] + z1[..., None] * N[i]; pb = pt - th[..., None] * N[i]; V.append(np.r_[pt.reshape(-1, 3), pb.reshape(-1, 3)]); F.append(face + i * 2 * top); q = np.stack([AA.ravel(), BB.ravel(), np.full(top, i / n), np.full(top, o), np.full(top, size)], 1); at.append(np.r_[q, q])
    return np.concatenate(V), np.concatenate(F), np.concatenate(at), old
if __name__ == "__main__":
    D = spots(); print("scales", len(D["P"]), {k: int((D["part"] == k).sum()) for k in range(6)}); V, F, A, _ = plates(D); print("points", len(V), "triangles", 2 * len(F))
