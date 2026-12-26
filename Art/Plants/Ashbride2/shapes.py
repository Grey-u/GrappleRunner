"""
shapes.py  -  the small toolbox used by sculpt.py (the Ashbride lily)

WHAT THIS IS
  A box of helpers. Nothing in here knows about lilies. It knows how to:
    * make natural-looking randomness ("noise")
    * bend a line through space and carry a set of arrows along it ("frames")
    * turn a grid of points into a thin solid skin with real thickness ("shell")
    * crumple a sheet of paper by simulating it as a net of tiny springs

HOW TO READ IT
  Every length in here is in MILLIMETRES (petals are small, so mm is comfy).
  sculpt.py divides by 1000 at the very end, because Blender works in metres.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy import sparse

# ---------------------------------------------------------------- randomness
# "Perlin noise" = smooth bumps. Same place in, same bump out, every time,
# so the plant looks random but is identical on every run.
_r = np.random.default_rng(7)
_PERM = _r.permutation(256)
_G = _r.normal(size=(256, 3)); _G /= np.linalg.norm(_G, axis=1)[:, None]

def noise(p, seed=0):
    """Smooth noise, about -1..1. p is an array of points (..., 3)."""
    p = np.asarray(p, float) + seed * np.array([17.31, 5.77, 11.13])
    i = np.floor(p).astype(np.int64); f = p - i
    u = f * f * f * (f * (f * 6 - 15) + 10)
    out = 0.0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                h = _PERM[(_PERM[(_PERM[(i[..., 0] + dx) & 255] + i[..., 1] + dy) & 255] + i[..., 2] + dz) & 255]
                g = _G[h]
                d = g[..., 0] * (f[..., 0] - dx) + g[..., 1] * (f[..., 1] - dy) + g[..., 2] * (f[..., 2] - dz)
                w = (u[..., 0] if dx else 1 - u[..., 0]) * (u[..., 1] if dy else 1 - u[..., 1]) * (u[..., 2] if dz else 1 - u[..., 2])
                out = out + w * d
    return out * 1.6

def fbm(p, seed=0, n=4, rough=.5):
    """Several sizes of noise added together: big lumps + small lumps."""
    p = np.asarray(p, float); s = 0; a = 1; t = 0
    for k in range(n):
        s = s + a * noise(p * 2.03 ** k, seed + k); t += a; a *= rough
    return s / t

def ridged(p, seed=0, n=3):
    """Noise with sharp creases, like folds in crumpled paper."""
    p = np.asarray(p, float); s = 0; a = 1; t = 0
    for k in range(n):
        s = s + a * (1 - 2 * np.abs(noise(p * 2.1 ** k, seed + k))); t += a; a *= .5
    return s / t

def p3(a, b, c=0.):
    """Pack up to three arrays into points, so noise can read them."""
    a, b, c = np.broadcast_arrays(a, b, c)
    return np.stack([a, b, c], -1).astype(float)

def curve(xs, ys):
    """A smooth curve through control points (never overshoots them)."""
    f = PchipInterpolator(xs, ys, extrapolate=True)
    return lambda x: f(np.clip(x, xs[0], xs[-1]))

def smooth(x, a, b):
    """0 before a, 1 after b, a soft S in between."""
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def unit(v):
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)

# ---------------------------------------------------------------- frames
def frames(P, up):
    """Walk along the line P and carry an arrow N sideways without letting it
    twist (so a stem does not wring like a towel). Returns T (forward), N, B."""
    T = unit(np.gradient(P, axis=0)); N = np.zeros_like(P)
    n = up - T[0] * np.dot(up, T[0]); N[0] = unit(n)
    for i in range(1, len(P)):
        n = N[i - 1] - T[i] * np.dot(N[i - 1], T[i]); N[i] = unit(n)
    return T, N, np.cross(T, N)

def resample(P, s_new):
    """Re-space points along a line by true distance."""
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]
    return np.stack([np.interp(s_new * s[-1], s, P[:, k]) for k in range(3)], 1)

# ---------------------------------------------------------------- meshes
def grid_quads(m, n, wrap=False):
    """The list of little four-sided tiles joining an m-by-n grid of points."""
    i, j = np.meshgrid(np.arange(m - 1), np.arange(n if wrap else n - 1), indexing='ij')
    j2 = (j + 1) % n
    return np.stack([i * n + j, i * n + j2, (i + 1) * n + j2, (i + 1) * n + j], -1).reshape(-1, 4)

def normals(V, Q):
    """Which way does each point of the surface face?"""
    a = V[Q[:, 2]] - V[Q[:, 0]]; b = V[Q[:, 3]] - V[Q[:, 1]]
    fn = np.cross(a, b); N = np.zeros_like(V)
    for k in range(4):
        for c in range(3):
            N[:, c] += np.bincount(Q[:, k], fn[:, c], len(V))
    return unit(N)

def open_edges(Q):
    """Edges that belong to only one tile = the rim of the sheet."""
    e = np.concatenate([Q[:, [0, 1]], Q[:, [1, 2]], Q[:, [2, 3]], Q[:, [3, 0]]])
    k = np.sort(e, 1); key = k[:, 0].astype(np.int64) * (Q.max() + 1) + k[:, 1]
    u, first, cnt = np.unique(key, return_index=True, return_counts=True)
    return e[first[cnt == 1]]

def shell(Q, outer, inner):
    """Join an outer skin and an inner skin all the way round their rim, so a
    petal is a real solid with thickness and no open edges."""
    n = len(outer); e = open_edges(Q)
    side = np.stack([e[:, 1], e[:, 0], e[:, 0] + n, e[:, 1] + n], 1)
    return np.concatenate([outer, inner]), np.concatenate([Q, Q[:, ::-1] + n, side])

def join(parts):
    V, Q, o = [], [], 0
    for v, q in parts:
        V.append(v); Q.append(q + o); o += len(v)
    return np.concatenate(V), np.concatenate(Q)

def clean(V, Q):
    """Drop points that no tile uses."""
    used = np.unique(Q); m = np.full(len(V), -1); m[used] = np.arange(len(used))
    return used, m[Q]

# ---------------------------------------------------------------- subdivision
def subdivide(Q, n):
    """Catmull-Clark: cut every tile in four and round the result. Returns the
    new tiles and a matrix S, so that new_points = S @ old_points. (The same S
    also carries the 'where am I on the sheet' numbers across.)"""
    e = np.concatenate([Q[:, [0, 1]], Q[:, [1, 2]], Q[:, [2, 3]], Q[:, [3, 0]]])
    k = np.sort(e, 1); m = len(Q)
    uq, inv, cnt = np.unique(k[:, 0].astype(np.int64) * n + k[:, 1], return_inverse=True, return_counts=True)
    E = np.stack([uq // n, uq % n], 1); ne = len(E)
    F = sparse.csr_matrix((np.full(4 * m, .25), (np.repeat(np.arange(m), 4), Q.ravel())), (m, n))
    M = sparse.csr_matrix((np.full(2 * ne, .5), (np.repeat(np.arange(ne), 2), E.ravel())), (ne, n))
    fi = np.tile(np.arange(m), 4); bnd = cnt == 1
    EF = sparse.csr_matrix((np.ones(4 * m), (inv, fi)), (ne, m))
    EP = sparse.diags(np.where(bnd, 1., .5)) @ M + sparse.diags(np.where(bnd, 0, .25)) @ EF @ F
    val = np.bincount(Q.ravel(), minlength=n).astype(float)
    VF = sparse.csr_matrix((np.ones(4 * m), (Q.ravel(), np.repeat(np.arange(m), 4))), (n, m))
    VE = sparse.csr_matrix((np.ones(2 * ne), (E.ravel(), np.repeat(np.arange(ne), 2))), (n, ne))
    vb = np.zeros(n, bool); vb[E[bnd].ravel()] = True; v = np.maximum(val, 1)
    inner = sparse.diags(1 / v ** 2) @ VF @ F + sparse.diags(2 / v ** 2) @ VE @ M + sparse.diags((v - 3) / v)
    VEb = VE @ sparse.diags(bnd.astype(float)); nb = np.maximum(np.asarray(VEb.sum(1)).ravel(), 1)
    border = sparse.diags(.5 / nb) @ VEb @ M + sparse.diags(np.full(n, .5))
    VP = sparse.diags((~vb).astype(float)) @ inner + sparse.diags(vb.astype(float)) @ border
    S = sparse.vstack([VP, EP, F]).tocsr()
    ei = inv.reshape(4, m) + n; ff = np.arange(m) + n + ne
    q = [np.stack([Q[:, i], ei[i], ff, ei[(i - 1) % 4]], 1) for i in range(4)]
    return np.concatenate(q), S

# ---------------------------------------------------------------- paper
def crumple(X, ok, rest_u, rest_v, steps=160, inner=5, pin=None, collide=None,
            gravity=(0, 0, -.02), bend=.12, damp=.93, follow=0., iron=0):
    """Crumple a sheet of dry skin.
      X       grid of points (rows along the fibres, columns across)
      ok      True where a tile of paper exists (False = torn away)
      rest_u  how long the paper WANTS to be between columns; if that is more
              than the room it has, the sheet buckles into real folds
      rest_v  the same between rows
      pin     True where the skin is still attached and may not move
      collide function that pushes points out of the stem / bulb
    Method: "position based dynamics", the same trick games use for cloth."""
    m, n = X.shape[:2]; X = X.astype(float).copy(); X0 = X.copy(); V = np.zeros_like(X)
    w = np.ones((m, n)) if pin is None else 1. - pin.astype(float)
    t = np.zeros((m + 1, n + 1), bool); t[1:-1, 1:-1] = ok
    hasu = t[:-1, 1:-1] | t[1:, 1:-1]          # is the thread between columns whole?
    hasv = t[1:-1, :-1] | t[1:-1, 1:]          # and the thread between rows?
    C = []
    ix = np.arange(m * n).reshape(m, n)
    def add(a, b, L, k, mask, par):
        for c in (0, 1):
            s = mask & (par % 2 == c)
            if s.any(): C.append((a[s], b[s], L[s], k))
    I, J = np.meshgrid(np.arange(m), np.arange(n), indexing='ij')
    add(ix[:, :-1], ix[:, 1:], rest_u, .9, hasu, J[:, :-1])
    add(ix[:-1], ix[1:], rest_v, .95, hasv, I[:-1])
    ru = .5 * (rest_u[:-1] + rest_u[1:]); rv = .5 * (rest_v[:, :-1] + rest_v[:, 1:])
    d = np.sqrt(ru ** 2 + rv ** 2)
    add(ix[:-1, :-1], ix[1:, 1:], d, .35, ok, I[:-1, :-1]); add(ix[:-1, 1:], ix[1:, :-1], d, .35, ok, I[:-1, :-1])
    # stiffness: remember the distance to the neighbour-but-one in the start shape
    f = X.reshape(-1, 3); W = w.ravel()
    du = np.linalg.norm(X[:, 2:] - X[:, :-2], axis=-1); dv = np.linalg.norm(X[2:] - X[:-2], axis=-1)
    add(ix[:, :-2], ix[:, 2:], du, bend, hasu[:, :-1] & hasu[:, 1:], J[:, :-2] // 2)
    add(ix[:-2], ix[2:], dv, bend, hasv[:-1] & hasv[1:], I[:-2] // 2)
    g = np.asarray(gravity, float); pinned = W == 0; hold = np.broadcast_to(follow, (m, n)).ravel()[:, None]
    for s in range(steps):
        old = f.copy(); f += V.reshape(-1, 3) * damp + g * W[:, None]
        for _ in range(inner):
            for a, b, L, k in C:
                D = f[b] - f[a]; l = np.linalg.norm(D, axis=1) + 1e-9
                ws = np.maximum(W[a] + W[b], 1e-9)
                c = (k * (l - L) / (l * ws))[:, None] * D
                f[a] += c * W[a][:, None]; f[b] -= c * W[b][:, None]
        f += hold * (X0.reshape(-1, 3) - f) * W[:, None]          # dry skin remembers its shape
        if collide is not None: f[:] = collide(f)
        f[pinned] = X0.reshape(-1, 3)[pinned]
        V = (f - old); sp = np.linalg.norm(V, axis=1, keepdims=True); V *= np.minimum(1, 1.5 / (sp + 1e-9))
    X = f.reshape(m, n, 3)
    # iron out the zigzag of the net itself: fibres are stiff along their length
    for k in range(5 + iron * 2):                    # iron: extra passes, for skin so stiff that it only bends in big flat sheets
        if k < 4 or (k - 5) % 2:
            A = np.zeros_like(X); c = np.zeros((m, n, 1)); h = hasv[..., None]; A[:-1] += X[1:] * h; A[1:] += X[:-1] * h; c[:-1] += h; c[1:] += h; X = np.where(c > 1, .5 * X + .5 * A / np.maximum(c, 1), X)
        else:
            A = np.zeros_like(X); c = np.zeros((m, n, 1)); h = hasu[..., None]; A[:, :-1] += X[:, 1:] * h; A[:, 1:] += X[:, :-1] * h; c[:, :-1] += h; c[:, 1:] += h; X = np.where(c > 1, .6 * X + .4 * A / np.maximum(c, 1), X)
    return X

def facets(u, v, size, seed, stretch=1.35):
    """Flat angular facets, like a sheet of paper that was scrunched and opened.
    Scatter points over the flat sheet, join them into triangles, give every point
    a random height: each triangle is then a FLAT plate and each join a SHARP crease.
    Returns the height, which triangle each place is in, and how near its edge it is."""
    from scipy.spatial import Delaunay
    rng = np.random.default_rng(seed); q = np.stack([u, v / stretch], 1); lo, hi = q.min(0) - 2 * size, q.max(0) + 2 * size
    g = np.stack(np.meshgrid(np.arange(lo[0], hi[0] + size, size), np.arange(lo[1], hi[1] + size, size), indexing='ij'), -1).reshape(-1, 2)
    g = g + rng.uniform(-.46, .46, g.shape) * size; t = Delaunay(g); k = np.maximum(t.find_simplex(q), 0); M = t.transform[k]
    b = np.einsum('nij,nj->ni', M[:, :2], q - M[:, 2]); b = np.c_[b, 1 - b.sum(1)]; H = np.clip(rng.normal(size=len(g)), -1.8, 1.8)
    return np.sum(b * H[t.simplices[k]], 1), k, b.min(1)

def split_pinches(V, Q, *more):
    """Where two scraps touch at a single point, give each its own copy of that
    point, so the finished skin is a clean solid. Also drops loose confetti."""
    from scipy.sparse.csgraph import connected_components as cc
    n, m = Q.shape[1], len(Q); a = Q.ravel(); c2 = np.roll(np.arange(n * m).reshape(m, n), -1, 1).ravel(); b = a[c2]     # edge = corner i -> next corner
    key = np.minimum(a, b).astype(np.int64) * len(V) + np.maximum(a, b); o = np.argsort(key, kind='stable'); same = key[o][1:] == key[o][:-1]; i, j = o[:-1][same], o[1:][same]
    flip = a[i] != a[j]; i2, j2 = c2[i], c2[j]; p = np.r_[i, i2]; q = np.r_[np.where(flip, j2, j), np.where(flip, j, j2)]
    k, lab = cc(sparse.coo_matrix((np.ones(len(p)), (p, q)), (n * m, n * m)), False)
    f = np.repeat(np.arange(m), n); kf, fl = cc(sparse.coo_matrix((np.ones(len(i)), (f[i], f[j])), (m, m)), False); big = np.argmax(np.bincount(fl)); keep = fl == big
    src = np.zeros(k, int); src[lab] = a; Q = lab.reshape(m, n)[keep]; used, Q = clean(src, Q); src = src[used]
    return (V[src], Q) + tuple(x[src] for x in more)

def paper(X, ok, uv, thick=.35, sub=1, fibre=1.4, relief=.18, seed=0, fray=.6, wrinkle=.35, crease=(), flake=(0, 0), burns=(), guard=12., curl=0.):
    """Turn a crumpled grid into a finished scrap of brittle burnt skin.
      crease  list of (plate size, height): big flat plates first, then smaller ones
      flake   (reach, chance): plates this close to a torn edge may have snapped off
      burns   list of (u, v, radius): holes the embers ate through
      guard   leave the first few mm, where the skin is still attached, whole"""
    m, n = X.shape[:2]; Q = grid_quads(m, n)[ok.ravel()]
    used, Q = clean(X.reshape(-1, 3), Q); V = X.reshape(-1, 3)[used]; U = uv.reshape(-1, 2)[used]
    for _ in range(sub):
        Q, S = subdivide(Q, len(V)); V = S @ V; U = S @ U
    from scipy.spatial import cKDTree
    c, uf = V[Q].mean(1), U[Q].mean(1); d = cKDTree(V[np.unique(open_edges(Q))]).query(c)[0]; gone = np.zeros(len(Q), bool); rng = np.random.default_rng(seed + 77)
    near = .12 + .88 * smooth(uf[:, 1], guard, guard + 55 * min(1, flake[0] / 9))      # next to the seat the skin is young and tough
    if flake[0]:
        for size, reach, chance in ((flake[0] * 1.3, flake[0], flake[1]), (4.2, flake[0] * .4, flake[1] * .9)):
            _, k, edge = facets(uf[:, 0], uf[:, 1], size, seed + 50, 1.6); nk = k.max() + 1; md = np.bincount(k, d, nk) / np.maximum(np.bincount(k, minlength=nk), 1)
            gone |= (md[k] < reach * near) & (rng.random(nk) < chance)[k]                                       # whole angular plates snapped off
            gone |= (edge * size < .34) & (d < reach * 1.7 * near) & (rng.random(nk) < .12)[k]                  # hair cracks running in along the creases
        gone |= d < 1.1 * near * noise(p3(uf[:, 0] / 1.3, uf[:, 1] / 1.7), seed + 60)                             # crumbled edge
    for bu, bv, br in burns:
        du, dv = uf[:, 0] - bu, (uf[:, 1] - bv) / 1.25; an = np.arctan2(dv, du)
        gone |= np.hypot(du, dv) < br * (1 + .55 * noise(p3(np.cos(an) * 1.7, np.sin(an) * 1.7, bu), seed + 61) + .40 * noise(p3(uf[:, 0] / 1.7, uf[:, 1] / 1.7), seed + 62))
    was = len(Q); V, Q, U = split_pinches(V, Q[~(gone & (uf[:, 1] > guard))], U)
    print('    skin left after the fire: %d%%' % (100 * len(Q) / was))
    e = open_edges(Q)                                               # take the tile-staircase off the torn edges, but leave them jagged
    for _ in range(2):
        for M in (V, U):
            A = np.zeros_like(M); c = np.zeros(len(M))
            for a, b in ((0, 1), (1, 0)): np.add.at(A, e[:, a], M[e[:, b]]); np.add.at(c, e[:, a], 1)
            k = c == 2; M[k] = .5 * M[k] + .25 * A[k]
    N = normals(V, Q); u, v = U[:, 0], U[:, 1]                       # both in mm on the flat sheet
    # veins: faint, unevenly spaced, some missing, strong only in patches (as on the Hippeastrum bulb)
    q = (u + 3.2 * fbm(p3(u / 11, v / 60), seed + 3, 3)) / fibre; i = np.round(q).astype(int); w = np.random.default_rng(seed + 4).random(997)[i % 997]
    f = np.exp(-((q - i) / (.12 + .12 * w)) ** 2) * w ** 1.5 * (.25 + 1.3 * smooth(noise(p3(u / 24, v / 34), seed + 5), -.05, .45))
    h = relief * 1.5 * f + wrinkle * .5 * (ridged(p3(u / 4, v / 7), seed + 9, 3) ** 3 - .4) + .05 * fbm(p3(u / .9, v / 1.4), seed + 12, 2)
    rim = np.unique(open_edges(Q)); d = cKDTree(V[rim]).query(V)[0]
    for i, (size, amp) in enumerate(crease): h = h + amp * facets(u, v, size, seed + 30 + i)[0] * smooth(v, guard * .3, guard * 1.6)
    h = h + curl * np.exp(-d / 3.2) * (.35 + 1.5 * noise(p3(u / 13, v / 13), seed + 14))                  # dry edges lift and curl
    V = V + N * h[:, None]
    V[rim] += fray * np.stack([noise(p3(u[rim] / .55, v[rim] / 1.1), seed + 21 + i) for i in range(3)], 1)
    N = normals(V, Q); t = thick * (.35 + .65 * smooth(d, 0, 1.6)) * (.85 + .3 * fbm(p3(u / 6, v / 6), seed + 30))     # thins to almost nothing at the edge
    c = V[Q].mean(1); A = np.zeros_like(V); w = np.bincount(Q.ravel(), minlength=len(V))[:, None]
    for i in range(4): np.add.at(A, Q[:, i], c)
    paper.rim = V[rim], unit(V[rim] - (A / np.maximum(w, 1))[rim]), v[rim]                                  # so loose fibres can start from the real torn edge
    return shell(Q, V + N * t[:, None] / 2, V - N * t[:, None] / 2)

# ---------------------------------------------------------------- strands
def strand(P, r, n=8, ell=1., up=(0, 0, 1.), lump=0., seed=0, groove=0.):
    """A thin thread (stamen, fibre, root) that follows P. r may change along
    the way. Both ends close to a point, so there is no hole."""
    P = np.asarray(P, float); m = len(P); r = np.broadcast_to(r, m).copy(); r[0] *= .05; r[-1] *= .05
    T, N, B = frames(P, np.asarray(up, float) + np.array([.013, .007, 0])); a = np.arange(n) * 2 * np.pi / n
    R = r[:, None] * np.ones(n)
    if groove: R = R * (1 - groove * np.exp(-(np.sin((a - .3) / 2) / .22) ** 2))   # pollen-sac furrow
    if lump: R = R * (1 + lump * noise(p3(np.arange(m)[:, None] * .7, np.cos(a) * 1.3, np.sin(a) * 1.3), seed))
    V = P[:, None] + R[..., None] * (np.cos(a)[None, :, None] * N[:, None] + ell * np.sin(a)[None, :, None] * B[:, None])
    Q = grid_quads(m, n, True); k = np.arange(1, n // 2)
    cap = lambda o: np.stack([o + k - 1, o + k, o + n - k - 1, o + n - k], 1)
    Q = np.concatenate([Q, cap(0)[:, ::-1], cap((m - 1) * n)])
    return V.reshape(-1, 3), Q
