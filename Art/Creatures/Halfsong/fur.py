"""
fur.py  -  Halfsong's coat: short fur on the gorilla parts, a thick fine mane, and a beard
================================================================================
Every hair is a real strand with its own length, bend and thickness. Short fur lies back along the body.
The mane grows from the back of the skull and the top of the neck. The beard hangs from the jaw and chin.
"""
import numpy as np, seraph as M; rng = np.random.default_rng(11); A = np.array
def roots(v, f, n, keep):
    """Scatter hair roots evenly over the skin, only where keep says yes."""
    t = np.asarray(f)[:, :3]; a, b, c = v[t[:, 0]], v[t[:, 1]], v[t[:, 2]]; N = np.cross(b - a, c - a); ar = np.linalg.norm(N, axis=1); N /= ar[:, None] + 1e-12; m = (a + b + c) / 3; w = ar * keep(m, N); i = rng.choice(len(t), n, p=w / w.sum()); r = np.sqrt(rng.random((n, 1))); s = rng.random((n, 1)); return a[i] * (1 - r) + b[i] * r * (1 - s) + c[i] * r * s, N[i]
def strands(P, N, flow, L, lift, droop, wave, k=7, clump=0, cs=.02):
    """Grow each hair: it leaves the skin, bends along the flow, then hangs."""
    n = len(P); d = flow - (flow * N).sum(1, keepdims=True) * N; d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; d += rng.normal(0, .10, d.shape); L = L[:, None, None]; s = np.linspace(0, 1, k)[None, :, None]; ph = rng.random((n, 1, 1)) * 6.28 if not clump else 0
    if clump:                                                     # neighbouring hairs share a wave, so the mane falls in locks
        c = P[rng.choice(n, clump, replace=False)]; from scipy.spatial import cKDTree; j = cKDTree(c).query(P)[1]; ph = (rng.random(clump) * 6.28)[j][:, None, None]; tip = (c[j] - P)[:, None]
    side = np.cross(N, d); X = P[:, None] + N[:, None] * lift * L * s * (1 - .45 * s) + d[:, None] * L * s + A([0, 0, -1.]) * droop * L * s ** 2.2 + side[:, None] * wave * L * np.sin(s * 5.5 + ph) * s
    return X + tip * (.75 if k > 5 else .60) * s ** 1.3 if clump else X
def coat(body, face):
    v, f = body; h = lambda p: (p - M.HC) @ M.S.HR / M.QH; near = lambda p: np.linalg.norm(p - M.HC, axis=1); out = []
    horn_t = lambda p: M.horn.t[M.horn.local(p)[0]]
    horn = lambda p: M.horn.dist(p) < .045
    trumpet = lambda p: horn(p) & (horn_t(p) > .38); hand = lambda p: np.clip((p[:, 2] - .11) / .09, 0, 1) * (1 - .97 * M.chest(p)) * ~((np.abs(p[:, 1]) > .31) & (p[:, 2] > .52))      # none on hands, chest plate or wing arms
    P, N = roots(v, f, 620000, lambda p, n: hand(p) * (~trumpet(p)) * (.35 + .65 * (p[:, 0] < 1.35))); big = np.interp(P[:, 0], [.2, .45, .8, 1.3, 2.2], [1.15, 1.0, .8, .6, .5]) * np.where(P[:, 2] < .42, .75, 1); out.append((strands(P, N, np.tile(A([.75, 0, -.75]), (len(P), 1)), (.034 * big * (1 + .22 * np.sin(P @ A([60, 45, 52.])) * np.sin(P @ A([-38, 66, 31.]))))[:] * rng.uniform(.6, 1.25, len(P)), .42, .22, .07, 5, 34000), (.00056)))
    # mane: the top and sides of the living neck, spilling over the shoulders
    def top(p, n): i, a, nn, bb = M.neck.local(p); return (M.neck.dist(p) < .012) * (np.abs(np.arctan2(bb, nn)) < 1.35) * 1.0
    P, N = roots(v, f, 78000, top); i = M.neck.local(P)[0]; t = M.neck.t[i]; out.append((strands(P, N, -M.neck.T[i] * .8 + A([.45, 0, -.30]), (.150 + .130 * np.sin(np.pi * np.clip(1.05 - t, 0, 1))) * rng.uniform(.55, 1.15, len(P)), .62, .52, .055, 10, 900), .00036))
    fv, ff = face[0], face[1]
    P, N = roots(fv, ff, 34000, lambda p, n: (lambda q: ((q[:, 0] < .035) & (q[:, 2] > -.02) & (n[:, 2] > -.25)) * 1.0)(h(p))); out.append((strands(P, N, np.tile(-M.F * .9 + A([.25, 0, .10]), (len(P), 1)), .150 * rng.uniform(.45, 1.15, len(P)), .70, .50, .055, 10, 520), .00034))
    # beard: under the jaw, longest at the chin; and a ruff on the cheeks
    def jaw(p, n): q = M.FACE.toj(M.FACE.WI(h(p))); return ((q[:, 2] < -.036) & (q[:, 0] > .0) & (h(p)[:, 2] < -.045)) * np.clip(-(n @ (M.S.HR @ A([.45, 0, 1.]))) + .15, 0, 1)
    P, N = roots(fv, ff, 34000, jaw); q = M.FACE.toj(M.FACE.WI(h(P))); out.append((strands(P, N, np.tile(A([.42, 0, -1.]), (len(P), 1)), np.interp(q[:, 0], [0, .12, .24, .30], [.070, .085, .150, .175]) * rng.uniform(.5, 1.15, len(P)), .30, .45, .06, 10, 420), .00034))
    P, N = roots(fv, ff, 16000, lambda p, n: (lambda q: ((q[:, 0] < .03) & (q[:, 2] <= -.01) & (np.abs(q[:, 1]) > .03)) * 1.0)(h(p))); out.append((strands(P, N, np.tile(-M.F + A([.1, 0, -.45]), (len(P), 1)), .095 * rng.uniform(.5, 1.15, len(P)), .55, .5, .05, 8, 240), .00034)); return out
