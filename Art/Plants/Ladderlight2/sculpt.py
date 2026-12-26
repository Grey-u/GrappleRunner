"""
LADDERLIGHT, SECOND DESIGN  -  a living ladder: bracket fungus + jellyfish

WHAT IT IS
    A dead tree has snapped into six pieces. They do not fall, because a
    creature that is half bracket fungus and half jellyfish has grown through
    all of them. Its tendons hold the pieces one above another in the air, and
    ten great bells climb round them in a spiral.

WHAT REAL THINGS IT COPIES
    * Bracket fungi (Fomes, Ganoderma): woody crown, one ring per season.
    * Jellyfish: Chrysaora (scalloped rim, dark V stripes, frilly mouth-arms
      longer than the threads, 4 arms, about 32 lappets), Phyllorhiza (net of fine canals, pale
      warts), Cassiopea (pale bars on the bell).
    * Swimming: a published jellyfish model narrows the bell from 20 cm to 10 cm
      when it squeezes, and muscle works only about 1/5 of each beat; the springy
      jelly does the rest. Our "squeeze" also ends at about half width.

THE ONE IDEA
    The crown is strong enough to land on. Your landing stretches the bell, the
    muscle rings snap shut, and the pulse throws you up to the next bell - which
    has already lit up. Spores ride up with you. That is how it climbs, too.

THE NUMBERS THAT MOVE IT (all 0 to 1)
    wake            0 asleep .. 1 awake : gaps between pieces, bells unfolding,
                    tendons going from slack to tight, strands streaming
    press[bell]     somebody has landed on this bell
    squeeze[bell]   this bell's muscle rings are closing
    glow[bell]      how bright this bell's canals and gills are
    The number of points never changes with these, so each can become a morph
    target (blend shape) in Unreal later.

HOW TO RUN IT
    python3 sculpt.py build awake 2.2      sculpt one state (bigger = rougher)
    python3 sculpt.py picture hero         take one picture (see SHOTS)
    python3 sculpt.py check awake 1        triangles, holes, loose parts
    Work files go in /tmp/plants/Ladderlight2/ .

OTHER FILES  trunk.py wood | bell.py bells | strands.py arms, threads, tendons |
             soft.py sheets and tubes | look.py materials, light, camera | fields.py noise
"""
import sys, os, glob, time
import numpy as np
from scipy.ndimage import gaussian_filter1d
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trunk as tk
from soft import *
from bell import Bell
import strands as st
from fields import step, noise

OUT = '/tmp/plants/Ladderlight2/'
GAP_AWAKE = (1.55, 1.45, 1.60, 1.40, 1.15); GAP_ASLEEP = (.26, .26, .30, .26, .20)
# how each piece hangs when awake: sideways shift (x, y), lean about x and y, turn
HANG = [(0, 0, 0, 0, 0), (.34, -.10, 5, 9, 9), (-.30, .10, -7, -11, -7), (.22, .16, 5, 8, 12), (-.32, -.08, -8, -10, -10), (.18, .04, 5, 14, 14)]
# (kind, piece or gap, direction round the trunk, height on the trunk map, size, tilt)
BELLS = [('side', 0, -42, .98, 1.22, 9), ('side', 1, 200, 2.10, 1.55, 11), ('gap', 1, 318, .52, 1.28, 13),
         ('side', 2, 58, 3.15, 1.45, 10), ('side', 3, 172, 3.92, 1.20, 13), ('side', 3, 288, 4.62, 1.62, 9),
         ('gap', 3, 35, .54, 1.18, 14), ('side', 4, 165, 5.48, 1.15, 12), ('side', 5, 295, 6.18, .82, 10), ('side', 5, 95, 6.42, .52, 16)]
# no two bells beat together: each is caught at its own moment of a slow pulse
BEAT = [.08, .0, .20, .05, .0, .02, .24, .10, .18, .10]
STREAM = np.array([.55, .10, 0.])                     # the slow drift every strand follows

STATES = {      # wake, {bell: (press, squeeze)}
    'awake': (1., {}), 'asleep': (0., {}),
    'land': (1., {3: (1., 0.)}), 'pump': (1., {3: (0., 1.)}), 'next': (1., {3: (0., .25)})}


def rot(ax, ay, az):
    cx, sx, cy, sy, cz, sz = [f(np.radians(q)) for q in (ax, ay, az) for f in (np.cos, np.sin)]
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])


class Body:
    """Where everything is for a given amount of 'wake'."""
    def __init__(self, T, wake, moves=()):
        self.T, self.wake, self.moves = T, wake, dict(moves); self.up = [0.]
        for a, b in zip(GAP_AWAKE, GAP_ASLEEP):
            self.up.append(self.up[-1] + b + (a - b) * wake)
        self.M = []
        for k, (x, y, lx, ly, t) in enumerate(HANG):
            w = .12 + .88 * wake; zm = (tk.BREAKS[k][0] if k else 0) * .5 + tk.BREAKS[k + 1][0] * .5
            ax, ay = tk.axis(zm); self.M.append((rot(lx * w, ly * w, t * w), np.array([ax, ay, zm]), np.array([x * w, y * w, self.up[k]])))
        self.bells = [None] * len(BELLS)

    def put(self, k, p):
        """Trunk map position -> where it is in the world, on piece k."""
        R, c, o = self.M[k]; return (np.asarray(p) - c) @ R.T + c + o

    def wood_line(self, k, th0, z0, z1, seed, lift, n=16, spread=0.):
        """A line creeping over the wood of piece k, wandering like a root."""
        rg = np.random.default_rng(seed); u = np.linspace(0, 1, n); z = z0 + (z1 - z0) * u
        th = th0 + spread * (1 - u) + .10 * (np.sin(u * rg.uniform(4, 8) + rg.uniform(0, 6)) - 0) * (1 - u) ; z = np.clip(z, .02, tk.HT - .3)
        r = self.T.look(th, z, True) + lift; ax, ay = tk.axis(z)
        return self.put(k, np.stack([ax + r * np.cos(th), ay + r * np.sin(th), z], -1))

    def beat(self, i):
        return self.moves.get(i, (0., BEAT[i] * self.wake))

    def bell_frame(self, i):
        kind, k, deg, h, R, tilt = BELLS[i]; w = self.wake
        if kind == 'side':
            a = np.radians(deg); rt = float(self.T.look(np.array([a]), np.array([h]), True)[0]); D = rt + R * (.10 + .54 * w) + .03 * (1 - w)
            ax, ay = tk.axis(h); c = self.put(k, np.array([ax + D * np.cos(a), ay + D * np.sin(a), h + .10]))
            Rk = self.M[k][0]; ex = Rk @ np.array([np.cos(a), np.sin(a), 0])
        else:
            zb = tk.BREAKS[k + 1][0]; ax, ay = tk.axis(zb); lo = self.put(k, np.array([ax, ay, zb])); hi = self.put(k + 1, np.array([ax, ay, zb]))
            a = np.radians(deg); off = R * .40 * w; c = lo + (hi - lo) * h + [np.cos(a) * off, np.sin(a) * off, .10 * (1 - w)]; ex = np.array([np.cos(a), np.sin(a), 0])
        if i == 0:
            c = c + [0, 0, .42 * (1 - w)]                       # folded, the lowest bell hitches itself off the soil
        ex = unit(ex * [1, 1, 0]); ey = np.cross([0, 0, 1.], ex); t = np.radians(tilt * w); ez = np.array([0, 0, 1.]) * np.cos(t) + ex * np.sin(t)
        press, sq = self.beat(i); c = c + np.array([0, 0, -.16 * press + .20 * sq]) * R
        return c, np.stack([np.cross(ey, ez), ey, ez], 1)

    def bell(self, i, ns, nph):
        kind, k, deg, h, R, tilt = BELLS[i]; reach = None; core = .10
        if kind == 'side':
            rt = float(self.T.look(np.radians([deg]), np.array([h]), True)[0]); D = rt + R * .64

            def reach(ph, rt=rt, D=D):
                c, s = -np.cos(ph), np.sin(ph); q = rt * rt - D * D * s * s
                return np.where((c > 0) & (q > 0), D * c - np.sqrt(np.clip(q, 0, None)), 9.)
        else:
            core = (float(self.T.look(np.zeros(1), np.array([tk.BREAKS[k + 1][0] - .4]), True)[0]) + .10) / (R * 1.1)
        b = Bell(R, 11 + i * 7, nlap=int(18 + 7 * R) // 2 * 2, kind=kind, core=core, reach=reach)
        b.pose(ns, nph, self.wake, *self.beat(i)); b.c, b.M = self.bell_frame(i); b.skins(); self.bells[i] = b; return b

    def keep_clear(self, p, own, gap=.05):
        """Push a hanging line out of the wood."""
        p = p.copy(); root = p[0].copy()
        for k in range(6):
            lo = tk.BREAKS[k][0] if k else 0; hi = tk.BREAKS[k + 1][0]; R, c, o = self.M[k]; q = (p - o - c) @ R + c
            m = (q[:, 2] > lo - .25) & (q[:, 2] < hi + .25); ax, ay = tk.axis(q[:, 2]); dx, dy = q[:, 0] - ax, q[:, 1] - ay; r = np.hypot(dx, dy) + 1e-6
            need = self.T.look(np.arctan2(dy, dx), np.clip(q[:, 2], lo + .02, hi - .02), True) + gap; f = np.where(m & (r < need), need / r, 1.)
            q[:, 0] = ax + dx * f; q[:, 1] = ay + dy * f; p = (q - c) @ R.T + c + o
        s = gaussian_filter1d(p, 2.0, axis=0, mode='nearest'); return s + (root - s[0]) * np.exp(-np.arange(len(s)) / 4.)[:, None]     # the foot never leaves its bell

    def free_length(self, p, own):
        """How much of the line is clear before it meets a lower bell or the ground."""
        ok = p[:, 2] > .04
        for j, b in enumerate(self.bells):
            if j == own or b is None or b.c[2] > p[0, 2] - .05:
                continue
            q = (p - b.c) @ b.M; rho = np.hypot(q[:, 0], q[:, 1]); prof = b.C.mean(1); rr = np.hypot(b.C[..., 0], b.C[..., 1]).max(1)
            top = np.interp(rho, rr, prof[:, 2], right=-99); ok &= ~(q[:, 2] < top + .07) | (rho > rr[-1])
        bad = np.nonzero(~ok)[0]; return 1. if not len(bad) else max(.12, bad[0] / len(p) * .94)


def world(b, p):
    return dict(p, v=(p['v'] @ b.M.T + b.c).astype(np.float32))


def build(name, q=2.2, only=None):
    t0 = time.time(); wake, moves = STATES[name]; d = f'{OUT}{name}_{q:g}'; os.makedirs(d, exist_ok=True)
    T = tk.Trunk(OUT + 'trunk.npz'); B = Body(T, wake, moves); A = Body(T, 1., {})       # A = awake, for true cord lengths

    def save(n, p, bell=-1):
        np.savez(f'{d}/{n}.npz', **p, bell=bell)
    h = {True: .0065, False: .0145}[q < 1.5]
    for k in range(6):
        f = f'{OUT}piece{k}_{h:g}.npz'
        if not os.path.exists(f):
            v, F, c = T.piece(k, h); np.savez(f, v=v, f=F, c=c)
        z = np.load(f); save(f'piece{k}', part(B.put(k, z['v']), z['f'], z['c'], 0, 0, .12))
    for j, (deg, kz, a, kind) in enumerate(tk.KNOTS):
        if kind == 'stub':
            k = [i for i in range(6) if (tk.BREAKS[i][0] if i else 0) <= kz < tk.BREAKS[i + 1][0]][0]
            v, F = tk.stub_mesh(T, deg, kz, a, .24, .5, j + 3, .005 if q < 1.5 else .008); n = noise(v[:, 0], v[:, 1], v[:, 2], .05, 2)
            save(f'stub{j}', part(B.put(k, v), F, mix((.10, .08, .065), (.30, .26, .22), step(-.5, .6, n)), 0, 0, .1))
    for i, (kind, k, deg, hh, R, tilt) in enumerate(BELLS):
        b = B.bell(i, max(70, int(R * 1.1 / (.0072 * q))), max(300, int(TAU * R / (.0105 * q)) // 4 * 4)); A.bell(i, 60, 240)
        if only is None or i in only:
            save(f'bell{i:02d}_body', world(b, b.body()), i); save(f'bell{i:02d}_gills', world(b, b.gills(wake, 0, q)), i)
    for i, (kind, k, deg, hh, R, tilt) in enumerate(BELLS):
        if only is not None and i not in only:
            continue
        b, a = B.bells[i], A.bells[i]; rg = np.random.default_rng(300 + i); ps = []
        P = lambda g, M, s, ph: g.at(M, s, ph) @ g.M.T + g.c
        # ---- mouth-arms
        for j in range(5 if R > 1.2 else 4):
            ph = rg.uniform(-.3, .3) + (j - 2) * .75 if kind == 'gap' else rg.uniform(-.25, .25) + (j - 1.5) * .72
            s = (.60 / (R * 1.1) + rg.uniform(0, .06)) if kind == 'gap' else rg.uniform(.14, .34); s = min(s, .5)
            p0 = P(b, b.B, s, ph); n0 = b.at(b.N, s, ph) @ b.M.T; p0 = p0 + n0 * .03; L = R * rg.uniform(1.7, 3.9); sd = int(rg.integers(1e6))
            go = lambda L: B.keep_clear(st.trail(p0, -n0 + .25 * (b.M @ [np.cos(ph), np.sin(ph), 0]), L, wake, np.random.default_rng(sd), int((320 if q < 1.5 else 130) / q ** .4), STREAM * rg_s, .07), i, .10)
            rg_s = rg.uniform(.4, .9); path = go(L); path = go(L * B.free_length(path, i)); ps.append(st.arm(path, R * rg.uniform(.15, .25), np.random.default_rng(sd + 1), wake, q))
        # ---- threads from the notches of the rim
        for j in range(b.nlap):
            if rg.random() < .38:
                continue
            ph = TAU * j / b.nlap + rg.normal(0, .02); L = R * np.clip(rg.lognormal(.65, .50), .7, 4.2); sd = int(rg.integers(1e6)); rs = rg.uniform(.7, 1.3)
            if b.reach is not None and b.reach(np.array([ph]))[0] < R:
                continue
            p0 = P(b, b.C, .925, ph); n0 = b.at(b.N, .925, ph) @ b.M.T
            go = lambda L: B.keep_clear(st.trail(p0, -n0, L, wake, np.random.default_rng(sd), int((190 if q < 1.5 else 70) / q ** .3), STREAM * rs, .09), i)
            path = go(L); path = go(L * B.free_length(path, i)); ps.append(st.thread(path, (.0070 + .0036 * R) * (1. if q < 1.5 else 1.25), np.random.default_rng(sd + 1), 9 if q < 1.5 else 5))
        save(f'bell{i:02d}_strands', join(ps), i); ps = []
        # ---- tendons and skin webs
        def tie(X, g, th, s0, s1, ph, k_, z0, z1, seed, top, r0):
            wood = X.wood_line(k_, th, z0, z1, seed, r0 * .35, 16); s = np.linspace(s0, s1, 9); m = g.T if top else g.B
            foot = g.at(m, s, ph + .12 * np.sin(np.linspace(0, 3, 9))) + (1 if top else -1) * g.at(g.N, s, ph) * r0 * .25
            return wood, foot @ g.M.T + g.c

        def bundle(rows, top):
            paths = []
            for (th, s0, s1, ph, k_, z0, z1, r0) in rows:
                sd = int(rg.integers(1e6)); w, f = tie(B, b, th, s0, s1, ph, k_, z0, z1, sd, top, r0); wA, fA = tie(A, a, th, s0, s1, ph, k_, z0, z1, sd, top, r0)
                rest = np.linalg.norm(wA[-1] - fA[0]); out = unit((w[-1] - B.put(k_, np.r_[tk.axis(z1), z1])) * [1, 1, 0])
                p, path, (i0, i1) = st.cord(w, f, r0, np.random.default_rng(sd), wake, rest, out, sd % 7); ps.append(p); paths.append((path, i0, i1, th))
                for e in range(2):                       # side roots creeping off over the wood
                    z = z0 + (z1 - z0) * rg.uniform(.35, .75); dz = (z0 - z1) * rg.uniform(.5, .9); line = B.wood_line(k_, th, z + dz, z, sd + e, r0 * .12, 26, rg.choice([-1, 1]) * rg.uniform(.25, .7))
                    u = np.linspace(0, 1, 26); v, F = tube(line, r0 * .42 * u ** .7 + .0015, 7, .15, e); U = ends(np.broadcast_to(u[:, None], (26, 7))); ps.append(part(v, F, mix((.20, .12, .12), (.50, .38, .39), U), 0, .10 * U, .5))
            for (p1, a0, a1, t1), (p2, b0, b1, t2) in zip(paths, paths[1:]):
                if abs(tk.wrap(t1 - t2)) > 1.0 or rg.random() < .25:
                    continue
                n = a1 - a0
                ps.append(st.web(p1, p2, a0 - 4, a0 + n * rg.uniform(.28, .58), rg, i + len(ps)))
                if rg.random() < .6:
                    ps.append(st.web(p1, p2, a1 + 3, a1 - n * rg.uniform(.35, .65), rg, i + len(ps)))
        turn = np.radians(HANG[k][4] * (.12 + .88 * wake))
        if kind == 'gap':
            n = 9; ths = (np.arange(n + 1) + .2) / n * TAU; ths = ths + rg.normal(0, .07, n + 1); ths[-1] = ths[0] + TAU
            for up in (True, False):
                rows = []
                for th in ths:
                    kk = k + 1 if up else k; e = tk.Trunk.break_z(k + 1, np.array([tk.wrap(th)]))[0] + (.20 if up else -.02); z0 = e + (1 if up else -1) * rg.uniform(.30, .60)
                    ph = th + np.radians(HANG[kk][4]) - np.radians(deg); r0 = rg.uniform(.016, .034) * (.75 + .25 * R)
                    rows.append((tk.wrap(th), *((.10, .34) if up else (.14, .07)), ph, kk, z0, e, r0))
                bundle(rows, up)
        else:
            th = np.radians(deg)
            bundle([(th + o * .62, .30 + .16 * abs(o), .52 + .10 * rg.random(), np.pi - o * 1.0 * np.sign(1), k, hh - rg.uniform(.65, 1.0), hh - .30 - .08 * rg.random(), rg.uniform(.026, .044) * (.6 + .4 * R)) for o in np.linspace(-1, 1, 6)], False)
            bundle([(th + o * .50, .16, .42, np.pi - o * .95, k, hh + rg.uniform(.55, .9), hh + .30 + .08 * rg.random(), rg.uniform(.018, .030) * (.6 + .4 * R)) for o in np.linspace(-1, 1, 5)], True)
        save(f'bell{i:02d}_cords', join(ps), i)
    # ---- gaps with no bell: tendons run straight from piece to piece, twisted
    # like a wrung cloth so the bundle has a waist, with skin webs at both ends
    for g in range(5):
        if only is not None or any(x[0] == 'gap' and x[1] == g for x in BELLS):
            continue
        ps, paths = [], []; rg = np.random.default_rng(77 + g); n = 11; tw = rg.choice([-1, 1]) * rg.uniform(.9, 1.3); jj = g + 1
        for j in range(n + 1):
            th = tk.wrap(j / n * TAU + rg.normal(0, .07)) if j < n else paths[0][3]; r0 = rg.uniform(.020, .046) * (1 - .06 * g); sd = 900 + 40 * g + j

            def two(X):
                e1 = tk.Trunk.break_z(jj, np.array([th]))[0]; t2 = tk.wrap(th + tw); e2 = tk.Trunk.break_z(jj, np.array([t2]))[0]
                return X.wood_line(jj, th, e1 + .62, e1 + .17, sd, r0 * .35), X.wood_line(g, t2, e2 - .60, e2 - .02, sd + 20, r0 * .35)[::-1]
            w, f = two(B); wA, fA = two(A); out = unit((w[-1] - B.put(jj, np.r_[tk.axis(tk.BREAKS[jj][0]), tk.BREAKS[jj][0]])) * [1, 1, 0])
            p, path, (i0, i1) = st.cord(w, f, r0, np.random.default_rng(sd), wake, np.linalg.norm(wA[-1] - fA[0]), out, j)
            if j < n:
                ps.append(p)
            paths.append((path, i0, i1, th))
            for kk, t_, z0, dz in ((jj, th, tk.BREAKS[jj][0] + .35, .5), (g, tk.wrap(th + tw), tk.BREAKS[jj][0] - .35, -.55)):
                line = B.wood_line(kk, t_, z0 + dz * rg.uniform(.6, 1.2), z0, sd + kk, r0 * .12, 26, rg.choice([-1, 1]) * rg.uniform(.25, .7)); u = np.linspace(0, 1, 26); v, F = tube(line, r0 * .40 * u ** .7 + .0015, 7, .15, 1)
                U = ends(np.broadcast_to(u[:, None], (26, 7))); ps.append(part(v, F, mix((.20, .12, .12), (.50, .38, .39), U), 0, .06 * U, .5))
        for (p1, a0, a1, _), (p2, *_x) in zip(paths, paths[1:]):
            ln = a1 - a0
            if rg.random() < .85:
                ps.append(st.web(p1, p2, a0 - 5, a0 + ln * rg.uniform(.18, .40), rg, 3))
            if rg.random() < .85:
                ps.append(st.web(p1, p2, a1 + 5, a1 - ln * rg.uniform(.18, .36), rg, 5))
        save(f'gap{g}_cords', join(ps), 4 if g == 2 else 1)
    print(name, q, 'built in', round(time.time() - t0), 's', flush=True)


def check(name, q):
    tv = tf = te = 0
    for p in sorted(glob.glob(f'{OUT}{name}_{q:g}/*.npz')):
        a = np.load(p); f = a['f'].astype(np.int64); n = len(a['v'])
        e = np.sort(np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]], 1); _, c = np.unique(e[:, 0] * n + e[:, 1], return_counts=True); bad = int((c == 1).sum())
        tv += n; tf += len(f); te += bad
        if bad or not np.isfinite(a['v']).all() or np.abs(a['v']).max() > 20:
            print('  problem in', os.path.basename(p), 'open edges', bad, 'finite', np.isfinite(a['v']).all(), np.abs(a['v']).max())
    print(name, q, 'vertices', tv, 'triangles', tf, 'open edges', te)


if __name__ == '__main__':
    job = sys.argv[1]
    if job == 'build':
        build(sys.argv[2], float(sys.argv[3]), [int(x) for x in sys.argv[4].split(',')] if len(sys.argv) > 4 else None)
    elif job == 'check':
        check(sys.argv[2], float(sys.argv[3]))
    elif job == 'picture':
        import look; look.picture(sys.argv[2], *[float(x) for x in sys.argv[3:]])
