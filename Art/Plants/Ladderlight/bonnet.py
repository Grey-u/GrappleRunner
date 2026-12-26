"""
bonnet.py  -  the small glowing mushrooms (modelled on real Mycena bonnets).

Each one is grown from its own numbers: how old it is (closed egg, bell,
open umbrella, or old and turned up), how its stalk bent to stand upright,
how many gills it has, and where its edge is torn. Proportions judged by eye
from photos: cap height about 0.47 of its width, stalk about 0.11 of cap width.
The caps are bigger than real ones (2-5 cm) so they can be seen from a distance.
"""
import numpy as np

TAU = 2 * np.pi
UP = np.array([0, 0, 1.])


def grid_faces(nu, nv, wrap=True, off=0):
    I, J = np.meshgrid(np.arange(nu if wrap else nu - 1), np.arange(nv - 1)); I2 = (I + 1) % nu
    a, b, c, d = J * nu + I, J * nu + I2, (J + 1) * nu + I2, (J + 1) * nu + I
    q = np.stack([a, b, c, d], -1).reshape(-1, 4) + off
    return np.r_[q[:, [0, 1, 2]], q[:, [0, 2, 3]]]


def frame(t):
    t = t / np.linalg.norm(t); a = np.cross(t, [1, .13, .07]); a /= np.linalg.norm(a)
    return a, np.cross(t, a), t


def tube(path, rad, nu=14, flute=None):
    """A stalk: rings strung along a bent line, closed at both ends."""
    n = len(path); T = np.gradient(path, axis=0); a, b, _ = frame(T[0]); V = []
    th = np.linspace(0, TAU, nu, endpoint=False)
    for i in range(n):
        t = T[i] / np.linalg.norm(T[i]); a = a - t * (a @ t); a /= np.linalg.norm(a); b = np.cross(t, a)
        r = rad[i] * (flute[i] if flute is not None else 1)
        V.append(path[i] + np.outer(np.cos(th) * r, a) + np.outer(np.sin(th) * r, b))
    V = np.concatenate(V); F = grid_faces(nu, n); k = len(V)
    V = np.r_[V, [path[0]], [path[-1]]]; r0 = np.arange(nu); r1 = r0 + (n - 1) * nu
    F = np.r_[F, np.c_[np.full(nu, k), np.roll(r0, -1), r0], np.c_[np.full(nu, k + 1), r1, np.roll(r1, -1)]]
    return V, F, a, b


def bonnet(base, d0, D, length, stage, rng, lean=None, tip=None, root=None):
    """base: where it comes out. d0: direction it starts in. D: cap width."""
    d0 = np.asarray(d0, float); d0 /= np.linalg.norm(d0)
    bud = np.clip(1 - stage / .35, 0, 1); open_ = np.clip((stage - .3) / .7, 0, 1)
    up = UP + rng.normal(0, .16, 3) * [1, 1, .2] + (0 if lean is None else np.asarray(lean)); up /= np.linalg.norm(up)
    p0 = base - d0 * .010 if root is None else np.asarray(root, float); reach = length * rng.uniform(.35, .55)
    p1 = base + d0 * reach; p3 = base + d0 * reach * .75 + up * length * .72 + rng.normal(0, .06, 3) * length * [1, 1, 0]
    if tip is not None:
        p3 = np.asarray(tip, float)
    p2 = p3 - up * length * .38
    u = np.linspace(0, 1, 20)[:, None]
    path = (1 - u) ** 3 * p0 + 3 * u * (1 - u) ** 2 * p1 + 3 * u * u * (1 - u) * p2 + u ** 3 * p3
    path += np.outer(np.sin(u[:, 0] * rng.uniform(5, 9)) * u[:, 0] * (1 - u[:, 0]) * length * .10, rng.normal(0, 1, 3))
    rs = D * rng.uniform(.050, .066) * (1 + .5 * bud)
    v = u[:, 0]
    rad = rs * (1 + 2.0 * np.exp(-v / .055) + .5 * np.exp(-v / .20) - .22 * v + .06 * np.sin(v * 19 + rng.uniform(0, 6)))
    fl = 1 + .06 * np.cos(np.linspace(0, TAU, 14, endpoint=False) * 4 + v[:, None] * 5) + rng.normal(0, .025, (20, 14))
    V0, F0, a, b = tube(path, rad, 14, fl)
    c = path[-1]; ax = path[-1] - path[-3]; ax = .5 * ax / np.linalg.norm(ax) + .5 * up; ax /= np.linalg.norm(ax)
    a = a - ax * (a @ ax); a /= np.linalg.norm(a); b = np.cross(ax, a)

    # ---- cap: outside, edge, inside. One closed skin.
    R = D / 2 * (1 - .45 * bud); Hc = D * (.47 - .20 * open_ ** 2 * rng.uniform(.4, 1.3) + .16 * bud + rng.uniform(-.05, .05))
    ng = int(np.clip(rng.normal(30, 3), 22, 36)); nu = ng * 3
    th = np.linspace(0, TAU, nu, endpoint=False)
    s = np.r_[0.02, np.linspace(.10, 1, 9)]
    # profile: pointed bell with a small nipple; edge flares or tucks in
    pr = s ** (1.0 - .18 * open_) * (1 - .10 * bud * np.sin(np.pi * s))
    pz = -(.86 * s ** (1.70 - .40 * open_) + .14 * s ** 1.15)
    pz += .05 * np.exp(-(s / .17) ** 2)
    turn = (.10 * open_ - .16 * bud) * np.clip((s - .72) / .28, 0, 1) ** 2      # edge turn
    ribs = (.013 + .012 * open_) * np.clip((s - .18) / .6, 0, 1) ** 1.2
    k = rng.integers(2, 5); wav = (.02 + .10 * open_ * rng.uniform(.2, 1.4)) * np.cos(k * th + rng.uniform(0, 6)) \
        + .035 * np.cos((k + 2) * th + rng.uniform(0, 6))
    wob = 1 + .045 * np.cos(2 * th + rng.uniform(0, 6)) + .025 * np.cos(3 * th + rng.uniform(0, 6))
    ribv = np.repeat(rng.uniform(.5, 1.4, ng), 3)
    cosr = np.cos(ng * th) * ribv
    tear = np.zeros(nu)
    for _ in range(rng.poisson(.4 + 2.2 * open_)):
        dt = np.abs((th - rng.uniform(0, TAU) + np.pi) % TAU - np.pi)
        tear = np.maximum(tear, rng.uniform(.10, .42) * np.clip(1 - dt / rng.uniform(.05, .16), 0, 1))
    thick = D * (.030 + .02 * bud)

    def surf(sv, prv, pzv, tn, inner):
        cut = 1 - tear * np.clip((sv - .45) / .55, 0, 1) ** 2
        r = R * prv * wob * cut * (1 + .5 * ribs_at(sv) * cosr)
        z = Hc * (pzv + tn + wav * sv ** 3 * .8 + ribs_at(sv) * cosr * .9)
        if inner:
            t = thick * (1.25 - .9 * sv); z = z - t; r = r * (1 - .06 * (1 - sv)) - t * .25 * sv
        return c + np.outer(r * np.cos(th), a) + np.outer(r * np.sin(th), b) + np.outer(z + Hc * .58, ax)
    ribs_at = lambda sv: np.interp(sv, s, ribs)
    out = [surf(s[i], pr[i], pz[i], turn[i], False) for i in range(len(s))]
    inn = [surf(s[i], pr[i], pz[i], turn[i], True) for i in range(len(s) - 1, -1, -1)]
    rows = out + inn; V1 = np.concatenate(rows); n = len(rows); F1 = grid_faces(nu, n)
    kk = len(V1); V1 = np.r_[V1, [out[0].mean(0)], [inn[-1].mean(0)]]
    r0 = np.arange(nu); r1 = r0 + (n - 1) * nu
    F1 = np.r_[F1, np.c_[np.full(nu, kk), np.roll(r0, -1), r0], np.c_[np.full(nu, kk + 1), r1, np.roll(r1, -1)]]
    F1 = F1[:, ::-1]                                  # outside of the skin faces out

    # ---- gills: thin blades hung under the cap, long and short ones in turn
    Vs, Fs = [V0, V1], [F0, F1]; off = len(V0) + len(V1); inn = np.stack(inn[::-1])   # rows by s
    for g in range(ng * 2):
        if bud > .7:
            break
        j = int(g * 1.5) % nu
        start = .10 if g % 2 == 0 else (.42 if g % 4 == 1 else .64)
        start += rng.uniform(0, .05); end = .985 - rng.uniform(0, .02)
        sv = np.linspace(start, end, 6)
        line = np.stack([np.interp(sv, s, inn[:, j, q]) for q in range(3)], -1)
        x = (sv - start) / (end - start)
        dep = D * (.115 if g % 2 == 0 else .075) * (np.sin(np.pi * np.clip(x * .82 + .16, 0, 1)) ** .7) * rng.uniform(.85, 1.15)
        tang = np.cross(ax, line - c); tang /= np.linalg.norm(tang, axis=1, keepdims=True) + 1e-12
        w = D * .011
        bend = tang * (dep * rng.normal(0, .14))[:, None]
        top = line + ax * thick * .5; bot = line - ax * dep[:, None] + bend
        mid = line - ax * dep[:, None] * .45 + bend * .3
        ring = np.stack([top + tang * w, mid + tang * w * .7, bot, mid - tang * w * .7, top - tang * w], 1)  # 5 round
        Vs.append(ring.reshape(-1, 3))
        f = grid_faces(5, 6)
        caps = [[0, 2, 1], [0, 3, 2], [0, 4, 3]]; e = 25
        f = np.r_[f, caps, [[e + q[0], e + q[2], e + q[1]] for q in caps]]
        Fs.append(f[:, [0, 2, 1]] + off); off += 30
    F = np.concatenate([Fs[0], Fs[1] + len(V0)] + Fs[2:])
    return np.concatenate(Vs).astype(np.float32), F.astype(np.int32)
