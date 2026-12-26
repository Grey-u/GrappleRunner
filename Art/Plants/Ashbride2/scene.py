"""
scene.py  -  things that are NOT the creature: burnt ground, the grey 1.75 m figure for scale,
the flames it eats and the ash it breathes out.

Smoke and fire are kept as low-resolution boxes of numbers ("how much is here?"). Blender's
file format for that is missing on this machine, so each box is cut into slices, the slices are
laid out on one picture, and the material looks up the right slice again.
"""
import os, numpy as np
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
from shapes import *
D = np.pi / 180

def person():
    """A plain standing figure, 1.75 m, made of blended rounded bones. Only here for scale."""
    h = .012; ax = [np.arange(-.36, .36, h), np.arange(-.22, .22, h), np.arange(-.02, 1.78, h)]; G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); d = np.full(G.shape[:3], 9.)
    def bone(a, b, ra, rb, k=.03, sq=1.):
        nonlocal d; a, b = np.array(a, float), np.array(b, float); ab = b - a; p = G - a; t = np.clip((p @ ab) / (ab @ ab), 0, 1); v = p - t[..., None] * ab; v[..., 1] /= sq; e = np.linalg.norm(v, axis=-1) - (ra + (rb - ra) * t); d = np.minimum(d, e) - np.maximum(k - np.abs(d - e), 0) ** 2 / (4 * k)
    bone([0, 0, .98], [0, 0, 1.14], .135, .115, .02, .72); bone([0, 0, 1.14], [0, 0, 1.36], .118, .150, .05, .68); bone([-.135, 0, 1.405], [.135, 0, 1.405], .052, .052, .07); bone([0, .0, 1.40], [0, -.005, 1.52], .055, .050, .04); bone([0, -.01, 1.605], [0, -.012, 1.665], .073, .083, .03, 1.12)
    for s in (-1, 1):
        bone([s * .085, 0, .95], [s * .095, -.01, .50], .086, .052, .04); bone([s * .095, -.005, .50], [s * .10, .02, .08], .054, .034, .02); bone([s * .10, .03, .035], [s * .118, -.13, .022], .036, .026, .02); bone([s * .178, 0, 1.395], [s * .235, .015, 1.11], .046, .036, .04); bone([s * .235, .015, 1.11], [s * .245, -.03, .87], .035, .025, .02); bone([s * .245, -.03, .87], [s * .235, -.045, .74], .030, .018, .02, 1.4)
    V, F, _, _ = marching_cubes(d, 0, spacing=(h,) * 3); V += [a[0] for a in ax]; V[:, 2] -= V[:, 2].min(); return V * [1, 1, 1.75 / V[:, 2].max()], F

def height(x, y):
    """The burnt ground: soft ash drifts over a crust that has cracked into plates near the creature."""
    from scipy.spatial import cKDTree
    rng = np.random.default_rng(5); c = np.stack(np.meshgrid(np.arange(-4, 4, .16), np.arange(-4, 4, .16)), -1).reshape(-1, 2) + rng.uniform(-.075, .075, (2500, 2)); q = p3(x, y); wx, wy = x + .03 * noise(q * 7, 1), y + .03 * noise(q * 7, 2); r = np.hypot(x + .2, y)
    d, i = cKDTree(c).query(np.stack([wx.ravel(), wy.ravel()], 1), k=2); e = ((d[:, 1] ** 2 - d[:, 0] ** 2) / (2 * np.linalg.norm(c[i[:, 0]] - c[i[:, 1]], axis=1))).reshape(np.shape(x)); crack = (1 - smooth(e, .002, .011)) * (1 - smooth(r + .5 * noise(q * 1.3, 3), 1.5, 3.2))
    return .05 * fbm(q * .55, 4, 3) + .022 * fbm(q * 2.6, 5, 3) + .006 * fbm(q * 13, 6, 3) - .030 * crack + .012 * np.exp(-e / .02) * (r < 3) * .6 + .05 * np.exp(-(r / .30) ** 2), crack

def ground():
    g = np.r_[-np.geomspace(3, 60, 46)[::-1], np.arange(-2.98, 2.99, .026), np.geomspace(3, 60, 46)]; x, y = np.meshgrid(g, g, indexing='ij'); z, cr = height(x, y); n = len(g); V = np.stack([x, y, z], -1); q = p3(x, y); a = smooth(fbm(q * 1.6, 7, 4), -.35, .4)[..., None]
    col = np.array([.034, .029, .028]) * (1 - a) + np.array([.125, .112, .108]) * a; col = col * (1 - .75 * cr[..., None]) * (1 + .35 * noise(q * 21, 8))[..., None]; return V.reshape(-1, 3), grid_quads(n, n), np.clip(col, .004, 1).reshape(-1, 3)

def stubble(seed=3):
    """Burnt grass: black tufts and a few curled dead blades. Returns the tufts' places too, because flames sit on some."""
    rng = np.random.default_rng(seed); V, Q, C, o, spots = [], [], [], 0, []
    for i in range(150):
        r = rng.uniform(.8, 7) if i > 26 else rng.uniform(.95, 2.0); a = rng.uniform(0, 6.283); x, y = -.2 + r * np.cos(a), r * np.sin(a)
        if i < 9: a = (-150 + 15 * i) * D; r = rng.uniform(.95, 1.45); x, y = -.1 + r * np.cos(a), r * np.sin(a); spots.append((x, y))
        z = float(height(np.array([x]), np.array([y]))[0][0]); s = rng.uniform(.6, 1.35)
        for j in range(26 if r < 3 else 12):
            b = rng.uniform(0, 6.283); q = .075 * s * np.sqrt(rng.random()); H = rng.uniform(.05, .20) * s * (1.9 if rng.random() < .10 else 1); ln = rng.uniform(.1, .7) + q * 3; f = np.linspace(0, 1, 8)[:, None]; u = np.array([np.cos(b), np.sin(b), 0]); P = np.array([x, y, z - .02]) + u * q + u * H * (ln * f + .5 * ln * f ** 2) + np.array([0, 0, 1.]) * H * (f - .35 * ln * f ** 3)
            v, k = strand(P, np.linspace(.0042, .0012, 8) * s, 6, ell=.4, up=(.1, .2, .9)); V.append(v); Q.append(k + o); o += len(v); C.append(np.zeros((len(v), 3)) + np.array([.020, .017, .016]) * (1 + 3 * rng.random() ** 3))
    return np.concatenate(V), np.concatenate(Q), np.concatenate(C), spots

def ridges():
    """Far hills, only shapes in the haze."""
    V, Q, C, o = [], [], [], 0
    for i, (d, h, c) in enumerate(((26, 1.1, .55), (38, 2.4, .75), (54, 4.2, .9))):
        a = np.linspace(-np.pi, np.pi, 700); x = d * np.cos(a); y = d * np.sin(a); z = h * (.55 + .6 * fbm(p3(x / 9, y / 9, i * 7.), 60 + i, 4)); v = np.concatenate([np.stack([x, y, 0 * z - 1], 1), np.stack([x, y, np.maximum(z, .05)], 1)]); j = np.arange(699); V.append(v); Q.append(np.stack([j, j + 1, j + 701, j + 700], 1) + o); o += len(v); C.append(np.full(len(v), c))
    return np.concatenate(V), np.concatenate(Q), np.concatenate(C)

# ---------------------------------------------------------------- fire and ash
def box_points(lo, hi, n): ax = [lo[c] + (np.arange(n[c]) + .5) * (hi[c] - lo[c]) / n[c] for c in range(3)]; return np.stack(np.meshgrid(*ax, indexing='ij'), -1)

def flames(spots, mouths, pull, seed=9, lo=(-1.7, -1.75, -.05), hi=(1.5, .35, 1.75), n=(288, 112, 176)):
    """Small flames on the burnt tufts. pull = 0: they stand up like any flame. pull = 1: each one is
    drawn out into a bent tongue that runs into the mouth of a trumpet."""
    rng = np.random.default_rng(seed); lo, hi = np.array(lo), np.array(hi); g = np.zeros(n, np.float32); st = (hi - lo) / n; k = 0
    M = mouths[np.argsort(mouths[:, 1])][:9]
    for i, (x, y) in enumerate(spots):
        z = float(height(np.array([x]), np.array([y]))[0][0]) + .03; p0 = np.array([x, y, z]); m = M[np.argmin(np.hypot(M[:, 0] - x, M[:, 1] - y) + .55 * rng.random(len(M)))]; end = m[:3] - m[3:6] * .05
        for t in range(4):
            b = p0 + np.r_[rng.normal(size=2) * .045, 0]; H = rng.uniform(.20, .38); free = b + np.array([0, 0, H]) + np.r_[rng.normal(size=2) * .06, 0]; pl = np.clip(pull * (1 if t < 2 else rng.uniform(.15, .45)), 0, 1); f = np.linspace(0, 1, 260)[:, None]
            # leaves the ground like any flame, swings out sideways, then is drawn up into the mouth
            tip = free * (1 - pl) + end * pl; out = np.array([x + .1, y, 0]); out = out / np.linalg.norm(out); sw = np.array([-out[1], out[0], 0]) * rng.choice([-1, 1]) * rng.uniform(.10, .30); c1 = b + np.array([0, 0, H * .9]) + (out * .16 + sw) * pl; c2 = free * (1 - pl) + (end - m[3:6] * -.34 + sw * .6) * pl; P = (1 - f) ** 3 * b + 3 * (1 - f) ** 2 * f * c1 + 3 * (1 - f) * f ** 2 * c2 + f ** 3 * tip
            env = np.sin(np.pi * np.clip(f, 0, 1) ** .8); P = P + env * np.stack([.085 * noise(p3(f[:, 0] * 3.2, i * 3.1 + t), seed + c) + .030 * noise(p3(f[:, 0] * 9, i * 3.1 + t), seed + 5 + c) for c in range(3)], 1)
            lick = .55 + .75 * noise(p3(f[:, 0] * 6.5, i * 2.3 + t), seed + 9); r = (.046 * smooth(f[:, 0], -.08, .10) * np.exp(-(f[:, 0] / (.26 + .5 * (1 - pl))) ** 1.6) + .0135 * pl * lick) * rng.uniform(.75, 1.2); I = (1 - pl) * (1 - f[:, 0]) ** .6 * .7 + pl * (.70 * np.exp(-(f[:, 0] / .30) ** 2) + np.clip(.10 + .75 * lick, 0, 1) * (.55 + .45 * f[:, 0])) * .85
            for c, rr, ii in zip(P[::2], r[::2], I[::2]):
                rr = max(rr, .008); j0 = np.maximum(((c - lo - 2.6 * rr) / st).astype(int), 0); j1 = np.minimum(((c - lo + 2.6 * rr) / st).astype(int) + 2, n)
                if (j1 <= j0).any(): continue
                gx = [lo[a] + (np.arange(j0[a], j1[a]) + .5) * st[a] - c[a] for a in range(3)]; e = (gx[0][:, None, None] ** 2 + gx[1][None, :, None] ** 2 + (gx[2][None, None, :] * .8) ** 2) / rr ** 2; s = np.s_[j0[0]:j1[0], j0[1]:j1[1], j0[2]:j1[2]]; g[s] = np.maximum(g[s], ii * np.exp(-e))
    return g, lo, hi

def ash(K, amount, seed=13, lo=(-2.7, -1.9, -.05), hi=(2.7, 2.1, 2.6), n=(144, 96, 80)):
    """A soft cloud that pours out from under the wings, rolls down and spreads along the ground."""
    lo, hi = np.array(lo), np.array(hi); G = box_points(lo, hi, n).astype(np.float32); x, y, z = G[..., 0] - K[0], G[..., 1] - K[1], G[..., 2]; big = np.stack([fbm(G * 1.5, seed + i, 2) for i in range(3)], -1); X, Y, Z = x + .34 * big[..., 0], y + .34 * big[..., 1] - .1, z + .26 * big[..., 2]
    d = np.zeros(n, np.float32)
    for s in (-1, 1):                                               # two streams, one under each pair of wings
        for t in np.linspace(0, 1, 15):
            c = np.array([s * (.28 + 1.22 * t ** .8), .12 - .34 * t, K[2] - .10 - 1.72 * t ** 1.45]); r = .17 + .44 * t; e = ((X - c[0]) ** 2 + (Y - c[1]) ** 2 + ((Z - c[2]) * 1.15) ** 2) / r ** 2; d = np.maximum(d, np.exp(-e * 1.4) * (1.15 - .35 * t))
    d = np.maximum(d, .75 * np.exp(-(np.hypot(X * .55, Y * .85) / .95) ** 4) * np.exp(-(np.maximum(Z, 0) / .42) ** 2)); puff = 1 - np.abs(noise(G * 3.4 + big * .9, seed + 5)) * 1.5; fine = 1 - np.abs(noise(G * 7.5 + big, seed + 6)) * 1.5
    d = smooth(d - .40 + .24 * puff + .13 * fine - .16, 0, .62) * amount; e = np.ones(n, np.float32)
    for a in range(3):                                              # fade to nothing at the walls of the box
        q = (np.arange(n[a]) + .5) / n[a]; w = smooth(q, 0, .10) * (1 - smooth(q, .90, 1)); w = w if a < 2 else 1 - smooth(q, .85, 1); e = e * w.reshape([-1 if b == a else 1 for b in range(3)])
    return (d * e).astype(np.float32), lo, hi

def atlas(g, path):
    """Lay the y-slices of a box side by side on one picture."""
    import cv2
    nx, ny, nz = g.shape; c = int(np.ceil(np.sqrt(ny * nz / nx))); r = int(np.ceil(ny / c)); A = np.zeros((r * nz, c * nx), np.uint8)
    for j in range(ny): a, b = divmod(j, c); A[a * nz:(a + 1) * nz, b * nx:(b + 1) * nx] = (np.clip(g[:, j].T, 0, 1) * 255).astype(np.uint8)
    cv2.imwrite(path, A[::-1]); return dict(path=path, nx=nx, ny=ny, nz=nz, c=c, r=r)
