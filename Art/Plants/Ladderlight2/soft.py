"""
soft.py  -  builders for soft parts: tubes, ruffled sheets and flat webs.

Every part returned here is a dictionary:
    v = points, f = triangles, c = colour of each point,
    d = three numbers per point: thin (0 solid .. 1 see-through),
        glow (0..1), wet (0 dry .. 1 shiny)
All of them are closed solids, however thin they are.
"""
import numpy as np
from fields import raw, step

TAU = 2 * np.pi


def mix(a, b, t):
    t = np.asarray(t, float)[..., None]
    return np.asarray(a) * (1 - t) + np.asarray(b) * t


def unit(a):
    return a / (np.linalg.norm(a, axis=-1, keepdims=True) + 1e-12)


def part(v, f, c, thin=0., glow=0., wet=.4):
    n = len(v); d = np.stack([np.broadcast_to(np.asarray(q, np.float32), (n,)) for q in (thin, glow, wet)], -1)
    return dict(v=np.asarray(v, np.float32), f=np.asarray(f, np.int32),
                c=np.broadcast_to(np.asarray(c, np.float32), (n, 3)).astype(np.float32), d=d.astype(np.float32))


def join(ps):
    o = 0; F = []
    for p in ps:
        F.append(p['f'] + o); o += len(p['v'])
    return dict(v=np.concatenate([p['v'] for p in ps]), f=np.concatenate(F),
                c=np.concatenate([p['c'] for p in ps]), d=np.concatenate([p['d'] for p in ps]))


def loops(P):
    """Skin a stack of rings. P[i, j] = point j of ring i. Ends are fanned shut."""
    n, m = P.shape[:2]; I, J = np.meshgrid(np.arange(n - 1), np.arange(m), indexing='ij'); K = (J + 1) % m
    a, b, c, d = I * m + J, I * m + K, (I + 1) * m + K, (I + 1) * m + J
    F = np.r_[np.c_[a.ravel(), b.ravel(), c.ravel()], np.c_[a.ravel(), c.ravel(), d.ravel()]]
    j = np.arange(m); k = (j + 1) % m; q = n * m; e = (n - 1) * m
    F = np.r_[F, np.c_[np.full(m, q), k, j], np.c_[np.full(m, q + 1), e + j, e + k]]
    return np.concatenate([P.reshape(-1, 3), P[0].mean(0)[None], P[-1].mean(0)[None]]), F


def ends(a):
    """Give the two extra end points of loops() the values of their rings."""
    return np.concatenate([a.reshape((-1,) + a.shape[2:]), a[0].mean(0)[None], a[-1].mean(0)[None]])


def frames(path, up=(.13, 1, .07)):
    """Side directions that travel along a line without suddenly flipping."""
    T = unit(np.gradient(path, axis=0)); a = np.cross(T[0], up); a = a / np.linalg.norm(a); A = np.empty_like(path)
    for i, t in enumerate(T):
        a = a - t * (a @ t); a = a / (np.linalg.norm(a) + 1e-12); A[i] = a
    return T, A, np.cross(T, A)


def tube(path, rad, m=10, ridge=.12, seed=0, nr=4, twist=6.):
    """A living cord: ridged like twisted muscle, never a clean pipe."""
    n = len(path); T, A, B = frames(path); th = np.linspace(0, TAU, m, endpoint=False)
    u = np.linspace(0, 1, n)[:, None]; L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum()
    r = rad[:, None] * (1 + ridge * np.cos(nr * th + twist * u * 3 + seed) + ridge * .8 * raw(u * L * 9, np.cos(th) * .5 + seed, np.sin(th) * .5, seed % 5))
    P = path[:, None] + A[:, None] * (r * np.cos(th))[..., None] + B[:, None] * (r * np.sin(th))[..., None]
    v, f = loops(P); return v, f


def sheet(root, out, side, width, ruffle, half, nv=6):
    """A ruffled sheet hung from a line. root, out, side: [n,3]. width: [n].
    ruffle: [n, nv] sideways push at each depth. half: half thickness."""
    n = len(root); w = np.linspace(0, 1, nv); C = root[:, None] + out[:, None] * (width[:, None] * w)[..., None] + side[:, None] * ruffle[..., None]
    du = np.gradient(C, axis=0); dw = np.gradient(C, axis=1); N = unit(np.cross(du, dw))
    t = half * (1 - .72 * w)[None, :, None] * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1]) / 2 + .15)[:, None, None]
    P = np.concatenate([C + N * t, (C - N * t)[:, ::-1]], 1)
    v, f = loops(P); W = np.concatenate([w, w[::-1]]); U = np.linspace(0, 1, n)
    return v, f, ends(np.broadcast_to(W, (n, 2 * nv))), ends(np.broadcast_to(U[:, None], (n, 2 * nv)))


def slab(G, half):
    """Closed thin skin from a grid of points G[i, j]."""
    N = unit(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); h = np.broadcast_to(half, G.shape[:2])[..., None]
    v, f = loops(np.concatenate([G + N * h, (G - N * h)[:, ::-1]], 1)); return v, f


def grid_ring(P):
    """A disc: rings of points round a centre (used for the ground only)."""
    v, f = loops(P); return v[:-1], f[f.max(1) < len(v) - 1]
