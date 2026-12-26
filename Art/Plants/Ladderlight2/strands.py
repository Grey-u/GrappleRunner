"""
strands.py  -  everything long and trailing.
    arm()    thick frilly mouth-arm (the ones a player hooks)
    thread() fine stinging-thread from a notch in the rim
    cord()   tendon that holds two things together, rooted at both ends
    web()    sheet of skin stretched between two neighbouring tendons
"""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from soft import *
from fields import step, raw


def trail(p0, d0, L, wake, rng, n, stream, wiggle=.10):
    """The line a strand follows: leaves in direction d0, sinks, and is drawn
    sideways by a slow current when awake. Asleep it is pulled in, hanging straight."""
    u = np.linspace(0, 1, n)[:, None]; L = L * (.42 + .58 * wake); d0 = unit(np.asarray(d0, float))
    a = rng.uniform(0, TAU, 4); amp = rng.normal(1, .3, 2) * wiggle * (.25 + .75 * wake)
    down = np.array([0, 0, -1.])
    p = p0 + d0 * L * .16 * (1 - np.exp(-u * 6)) + down * L * (u - .10 * u * wake) + np.asarray(stream) * L * wake * (.10 * u + .34 * u ** 2.2)
    k1, k2 = rng.uniform(.8, 1.5, 2)
    p = p + L * amp[0] * u * np.c_[np.sin(TAU * k1 * u + a[0]) - np.sin(a[0]), np.sin(TAU * k2 * u + a[1]) - np.sin(a[1]), 0 * u]
    p = p + L * .022 * wake * u * np.c_[np.sin(TAU * 3.7 * u + a[2]), np.cos(TAU * 3.1 * u + a[3]), 0 * u]
    return p


def arm(path, width, rng, wake, q=1.):
    """A fleshy rib with three ruffled curtains winding round it."""
    n = len(path); T, A, B = frames(path); u = np.linspace(0, 1, n); L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum()
    prof = np.clip(u / .10, 0, 1) ** .7 * (1 - u) ** .55 * (1 + .30 * np.sin(u * 17 + rng.uniform(0, 6)) + .18 * np.sin(u * 41))
    rib = width * .17 * (1.25 - u) ** 1.1 * (1 + .10 * np.sin(u * 60)) + .003
    v, f = tube(path, rib, 9, .10, int(rng.integers(9)))
    U9 = ends(np.broadcast_to(u[:, None], (n, 9))); ps = [part(v, f, mix((.50, .36, .41), (.62, .54, .56), U9), .15, .10 * (1 - U9) + .02, .85)]
    nv = 6 if q < 1.5 else 5; w = np.linspace(0, 1, nv); tw = rng.uniform(1.2, 2.6) * rng.choice([-1, 1])
    for j in range(3):
        an = j * TAU / 3 + rng.normal(0, .25) + tw * u * TAU * .5 + .5 * np.sin(u * 7 + j)
        o = A * np.cos(an)[:, None] + B * np.sin(an)[:, None]; sd = np.cross(T, o); W = width * prof * rng.uniform(.65, 1.15) * (.62 + .38 * wake)
        k = L / width * rng.uniform(.62, .90); a = rng.uniform(0, TAU, 3)
        wave = .42 * np.sin(k * TAU * u + a[0] + 1.5 * np.sin(u * 9)) + .24 * np.sin(k * 2.2 * TAU * u + a[1]) + .05 * np.sin(k * 4.1 * TAU * u + a[2])
        W = W * (1 + .16 * np.sin(k * 1.7 * TAU * u + a[2]) + .22 * raw(u * L / width * 3.2, 0 * u + j, 0 * u, 1))
        ruf = (W[:, None] * w ** 1.35) * wave[:, None]
        v, f, V, _ = sheet(path, o, sd, W, ruf, .004 + width * .012, nv)
        c = mix((.40, .22, .28), (.66, .57, .60), step(.1, .9, V)); c = mix(c, (.12, .03, .06), step(.88, 1, V) * .75)
        ps.append(part(v, f, c, .35 + .45 * V, .02 + .45 * step(.78, .95, V) * (1 - step(.95, 1, V)), .85))
    return join(ps)


def thread(path, r0, rng, m=7):
    n = len(path); u = np.linspace(0, 1, n); L = np.linalg.norm(np.diff(path, axis=0), axis=1).sum(); q0 = rng.uniform(0, 9)
    r = r0 * ((1 - u) ** .8 * .62 + .36 + .9 * np.exp(-u / .03)) * (1 + .10 * np.sin(u * rng.uniform(30, 60)))
    r = r * (.22 + .78 * step(0, .035, u)) * (1 + .30 * np.clip(raw(u * L * 11 + q0, 0 * u, 0 * u, 1), -.6, 1.2) + .16 * raw(u * L * 34 + q0, 0 * u, 0 * u, 2))        # knobbly with stinging buds
    v, f = tube(path, r, m, .20, int(rng.integers(9)), nr=2, twist=9); U = ends(np.broadcast_to(u[:, None], (n, m)))
    c = mix(mix((.17, .035, .07), (.52, .38, .45), step(.0, .55, U)), (.66, .58, .62), step(.2, .7, raw(U * L * 11 + q0, 0 * U, 0 * U, 1)) * .6); bead = step(.80, .99, np.sin(U * 60 + 5 * np.sin(U * 9) + rng.uniform(0, 6)))
    return part(v, f, c, .25, .05 * (1 - U) ** 1.5 + .05 * bead * (1 - U), .45)


def cord(a, b, r0, rng, wake, rest, out, hue=0.):
    """a: root line on the first thing (tip -> edge), b: on the second (edge -> tip).
    rest: its true length across the gap. When the gap is shorter than that the
    cord has slack and bows outward and down; when longer it is stretched thin."""
    p, q = a[-1], b[0]; d = np.linalg.norm(q - p); m = 26; u = np.linspace(0, 1, m)[1:-1, None]
    slack = np.sqrt(max(rest ** 2 - d ** 2, 0) * .375); slack = min(slack, .30)
    mid = p + (q - p) * u + np.sin(np.pi * u) * slack * (np.asarray(out) * .75 + [0, 0, -.55])
    mid = mid + np.sin(np.pi * u) * rng.normal(0, .022, 3)
    path = np.concatenate([a, mid, b]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    N = 74; t = np.linspace(0, s[-1], N); path = np.stack([np.interp(t, s, path[:, k]) for k in range(3)], -1)
    path[1:-1] = gaussian_filter1d(path, 1.1, axis=0, mode='nearest')[1:-1]
    fa, fb = s[len(a) - 1] / s[-1], s[len(a) + m - 3] / s[-1]; t = t / s[-1]
    stretch = np.clip(np.sqrt(rest / max(d, .05)), .8, 1.35) if wake < 1 else 1.
    r = r0 * (.62 * stretch + .62 * np.exp(-((t - fa) / .07) ** 2) + .62 * np.exp(-((t - fb) / .07) ** 2))
    r = r * np.minimum(1, np.minimum(t / max(fa, .02), (1 - t) / max(1 - fb, .02)) ** .7 + .06)
    v, f = tube(path, r, 10, .15, int(rng.integers(9)), nr=3, twist=rng.uniform(3, 7))
    U = ends(np.broadcast_to(t[:, None], (N, 10))); mids = step(fa - .03, fa + .12, U) * (1 - step(fb - .12, fb + .03, U))
    n_ = raw(U * 14, 0 * U + hue * 9, 0 * U, 2); c = mix((.30, .20, .20), (.60, .47, .49), step(-.5, .6, n_ + .5 * mids)); c = mix(c, (.20, .055, .09), step(.1, .6, -n_) * .7)
    return part(v, f, c, .20 * mids, .03 + .22 * mids * step(.2, .6, n_), .6), path, (int(fa * N), int(fb * N))


def web(c1, c2, i0, i1, rng, seed):
    """Skin between two tendons. Its free edge is a deep curve, as in a bat's
    wing or a duck's foot, because it is pulled hardest along the tendons."""
    nj, ni = 15, 16; v = np.linspace(0, 1, nj); w = np.linspace(0, 1, ni); k = rng.uniform(.08, .30); sk = rng.uniform(-.12, .12)
    dep = k + (1 - k) * np.abs(2 * np.clip(v + sk * v * (1 - v) * 4, 0, 1) - 1) ** 1.9
    J = i0 + (i1 - i0) * w[:, None] * dep; idx = np.arange(len(c1))
    P1 = np.stack([np.interp(J, idx, c1[:, a]) for a in range(3)], -1); P2 = np.stack([np.interp(J, idx, c2[:, a]) for a in range(3)], -1)
    G = P1 * (1 - v)[None, :, None] + P2 * v[None, :, None]
    N = unit(np.cross(np.gradient(G, axis=0), np.gradient(G, axis=1))); G = G + N * (.020 * raw(w[:, None] * 3 + seed, v * 4, 0 * J, 1) * np.sin(np.pi * v))[..., None]
    V, F = slab(G, .0032 + .004 * (np.abs(2 * v - 1) ** 3)[None])
    W2 = np.broadcast_to(w[:, None], (ni, nj)); Wq = ends(np.concatenate([W2, W2[:, ::-1]], 1)); vv = np.broadcast_to(v, (ni, nj)); Vq = ends(np.concatenate([vv, vv[:, ::-1]], 1))
    vein = np.exp(-(raw(Vq * 7 + seed, Wq * 2.2, 0 * Vq, 3) / .07) ** 2)
    c = mix((.46, .30, .35), (.62, .52, .55), Wq); c = mix(c, (.14, .035, .065), .7 * step(.90, 1, Wq))
    return part(V, F, c, .75, .35 * vein, .8)
