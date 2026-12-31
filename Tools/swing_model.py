"""
Grapple Runner: does the swing feel good? A quick model, so ideas are tested before they go in the game.

HOW TO READ THIS (no coding experience needed)
- It builds the same kind of route as the endless run: islands with grapple rocks between them.
- A pretend player flies it. They aim a bit wrong and react a bit late, like a person with a mouse.
- It counts how often they hit rock, how fast they travel and how often they fall.
- "old" = the game up to 28 December. "new" = the swing and the route written on 31 December.
- Rocks are balls and islands are squashed balls here, so the game itself will be rougher than this.
Run:  python Tools/swing_model.py
"""
import math, sys, numpy as np, numba as nb
nj = nb.njit(cache=False, fastmath=True)
def route(rng, new, n=40):
    """Islands and rocks: x, y, z, radius, squash (z radius = radius * squash)."""
    B, lane = [], []; X = Y = Z = 0.0; W = 3000.0; B.append((0, 0, -.55 * W / 2, W / 2, .55)); lane.append((0, 0, 0))
    for _ in range(n):
        gap = rng.uniform(4500, 7000); w = rng.uniform(1800, 4000); X2 = X + W / 2 + gap + w / 2; Y2 = Y + rng.uniform(-2500, 2500); Z2 = Z + rng.uniform(-600, 900); span = X2 - X
        if not new:
            t = rng.uniform(320, 650)
            while t < span - 600:
                f = t / span; at = np.array([X + t, Y + (Y2 - Y) * f + rng.uniform(-500, 500), Z + (Z2 - Z) * f + rng.uniform(1100, 2100)]); B.append((*at, rng.uniform(250, 425), 1))
                if rng.random() < .85: B.append((at[0] + rng.uniform(-200, 200), at[1] + rng.choice((-1, 1)) * rng.uniform(900, 1400), at[2] + rng.uniform(-300, 300), rng.uniform(212, 361), 1))
                if rng.random() < .4: B.append((at[0] + rng.uniform(-300, 300), at[1] + rng.uniform(-700, 700), at[2] + rng.uniform(700, 1100), rng.uniform(200, 340), 1))
                t += rng.uniform(320, 650)
        else:                                                     # NEW: an open lane, rocks beside it and high over it, taking turns
            t = rng.uniform(500, 900); side = rng.choice((-1, 1)); k = 0
            while t < span - 500:
                f = t / span; ly, lz = Y + (Y2 - Y) * f, Z + (Z2 - Z) * f
                r = rng.uniform(250, 425)
                if k % 3 == 2: B.append((X + t, ly + rng.uniform(-350, 350), lz + rng.uniform(2500, 3000), r, 1))
                else: B.append((X + t, ly + side * (r + rng.uniform(420, 800)), lz + rng.uniform(1500, 2200), r, 1)); side = -side
                if rng.random() < .5: B.append((X + t + rng.uniform(-200, 200), ly - side * rng.uniform(1500, 2100), lz + rng.uniform(1300, 2400), rng.uniform(212, 361), 1))
                k += 1; t += rng.uniform(650, 1000)
        X, Y, Z, W = X2, Y2, Z2, w; B.append((X, Y, Z - .55 * W / 2, W / 2, .55)); lane.append((X, Y, Z))
    return np.array(B, float), np.array(lane, float)
@nj
def sdf(B, x, y, z):
    """Distance to the nearest surface, and which way it faces."""
    best = 1e9; bi = 0
    for i in range(len(B)):
        dx = x - B[i, 0]
        if abs(dx) > 5200: continue
        dy = y - B[i, 1]; dz = (z - B[i, 2]) / B[i, 4]; q = math.sqrt(dx * dx + dy * dy + dz * dz); d = (q - B[i, 3]) * (1.0 if B[i, 4] == 1 else .7)
        if d < best: best = d; bi = i
    dx, dy, dz = x - B[bi, 0], y - B[bi, 1], (z - B[bi, 2]) / B[bi, 4] ** 2; n = math.sqrt(dx * dx + dy * dy + dz * dz) + 1e-9; return best, dx / n, dy / n, dz / n
@nj
def ray(B, o, d, far):
    t = 0.0
    while t < far:
        q = sdf(B, o[0] + d[0] * t, o[1] + d[1] * t, o[2] + d[2] * t)[0]
        if q < 3: return t
        t += max(q, 3.0)
    return -1.0
@nj
def clear(B, a, b, r):
    """Can a body this wide fly straight from a to b? (0 = blocked at once, 1 = all clear)"""
    d = b - a; L = math.sqrt((d * d).sum()) + 1e-9; d = d / L; t = 0.0
    while t < L:
        q = sdf(B, a[0] + d[0] * t, a[1] + d[1] * t, a[2] + d[2] * t)[0] - r
        if q < 0 and t > 60: return t / L
        t += max(q, 30.0)
    return 1.0
@nj
def unit(v): return v / (math.sqrt((v * v).sum()) + 1e-9)
@nj
def pick_pass(B, c, a, v, lead):
    """NEW: where should this swing carry you? Tries under and round both sides of the hook, and takes the clearest."""
    f = a - c; f[2] = 0; flat = math.sqrt((f * f).sum()); f = unit(f); s = np.array([-f[1], f[0], 0.0]); dist = math.sqrt(((a - c) ** 2).sum()); best = -1e9; out = a.copy(); up = np.array([0, 0, 1.0]); sv = (v * s).sum()
    for drop in (450.0, 700.0, 1000.0, 1350.0):
        for side in (0.0, 300.0, -300.0, 600.0, -600.0, 900.0, -900.0):
            p = a - up * drop + s * side + f * 120.0; go = p + f * 1500.0 + up * 350.0; k = clear(B, c, p, 110.0); m = clear(B, p, go, 110.0)
            q = k * 6 + m * 4 - abs(side) / 700.0 - abs(drop - min(1000.0, max(450.0, .3 * dist))) / 900.0 + (.4 if side * sv > 0 else 0.0)
            if q > best: best = q; out = p
    return out
@nj
def fly(B, lane, new, seed, secs, P, clumsy, Gs):
    """P: the feel settings. Returns hits, hooks, hooks that hit, distance, falls, slow time, the sum of the g-force peaks."""
    np.random.seed(seed); dt = 1 / 120.0; c = np.array([1200.0, 0.0, 300.0]); v = np.array([450.0, 0.0, 520.0]); hook = False; a = c.copy(); L = 0.0; ps = c.copy(); held = 0.0; wait = .35; hold = 0.0; passed = False
    hits = hooks = bad = falls = 0; cool = 0.0; thishit = False; dist = 0.0; slow = 0.0; maxg = 0.0; gsum = 0.0; late = -1.0; ground = False; arcs = 0
    for step in range(int(secs / dt)):
        v0 = v.copy(); i = 0
        while i < len(lane) - 2 and lane[i + 1, 0] < c[0]: i += 1
        w = (c[0] - lane[i, 0]) / (lane[i + 1, 0] - lane[i, 0]); ly = lane[i, 1] + (lane[i + 1, 1] - lane[i, 1]) * w; lz = lane[i, 2] + (lane[i + 1, 2] - lane[i, 2]) * w; look = unit(np.array([2500.0, lane[i, 1] + (lane[i + 1, 1] - lane[i, 1]) * min(1.0, w + .3) - c[1], 0.0]))
        if not hook:                                              # the pretend player picks a rock and shoots, a little off target
            wait -= dt
            if wait <= 0:
                bs = 1e9; bj = -1
                for j in range(len(B)):
                    d = B[j, :3] - c
                    if B[j, 4] != 1 or d[0] < 700 or d[0] > 4500: continue
                    n = math.sqrt((d * d).sum()); u = d / n; off = math.acos(max(-1.0, min(1.0, u[0] * look[0] + u[1] * look[1]))) ; pit = math.asin(u[2])
                    sc = off * 1.4 + abs(pit - .45) + abs(n - 2300) / 3500 + np.random.random() * .35
                    if sc < bs: bs = sc; bj = j
                if bj >= 0:
                    d = B[bj, :3] + B[bj, 3] * .6 * np.random.normal(0, 1.0 if clumsy else .6, 3) - c; d = unit(d); t = ray(B, c, d, 6000.0)
                    if t > 150:
                        a = c + d * t; hook = True; hooks += 1; held = 0.0; thishit = False; passed = False; L = max(250.0, t * .9 if not new else t); hold = np.random.uniform(2.0, 4.0) if clumsy else np.random.uniform(1.3, 2.6); late = -1.0
                        if new: ps = pick_pass(B, c, a, v, 0.0)
                wait = .2
        else:
            held += dt; past = (a - c)[0] < 100 and not clumsy                    # a person lets go shortly after passing the hook, or when they've had enough
            if late < 0 and (past or held > hold): late = np.random.uniform(.12, .35)
            if late >= 0: late -= dt
            go = late < 0 and (past or held > hold)
            if new and passed:
                u = unit(a - c); fwd = unit(np.array([v[0], v[1], 0.0]))
                if (u * fwd).sum() < -P[5] and v[2] > 0: go = True    # NEW: lets go by itself at the top of a good arc
            if go:
                hook = False; wait = np.random.uniform(.2, .5); bad += thishit
                if new and passed: arcs += 1; v = v * P[6]; v[2] += P[7]
        if ground and not hook: v[2] = 520.0; v[:2] = look[:2] * 450; ground = False
        v[2] -= 980 * dt; v -= v * .06 * dt; v += look * 300 * dt
        if hook:
            d = c - a; D = math.sqrt((d * d).sum()); n = d / D
            if not new:
                if D >= L - 5: v += (np.array([0, 0, -343.0]) - n * (-343.0 * n[2])) * dt
                L = max(250.0, L - 900 * dt); L = max(L, D - 20); v -= n * 1400 * dt
            else:
                Lp = math.sqrt(((ps - a) ** 2).sum()); tp = ps - c; far = math.sqrt((tp * tp).sum())
                fl = a - c; fl[2] = 0
                if not passed and (far < 260 or (tp * v).sum() < 0 and far < 900): passed = True
                if not passed:
                    u = tp / far; along = (v * u).sum(); side = v - u * along
                    want = max(along, min(P[0], 700 + far * .9)); v += u * min((want - along) * 3.0, P[1]) * dt; v -= side * min(1.0, P[2] * dt); v[2] += 980 * P[3] * dt      # pulled at the way past, not at the rock
                    L = min(L, max(D, Lp)); L = max(L - 300 * dt, max(Lp, D - 20))
                else:
                    L = max(Lp, 500.0); t = v - n * (v * n).sum(); sp = math.sqrt((t * t).sum())
                    if sp < P[4]: v += unit(t) * 700 * dt
            st = D - L
            if st > 0 and (not new or passed or D > L):
                o = (v * n).sum(); pull = 110 * (1 + (st / 100) ** 2) * st + 2 * .65 * math.sqrt(110) * o
                if new: pull = min(pull, 5200.0)
                if pull > 0: v -= n * pull * dt
        if new:                                                    # NEW: nothing the game does may pull harder than this
            e = v - v0; e[2] += 980 * dt; m = math.sqrt((e * e).sum()) / dt
            if m > P[10]: v = v0 + e * (P[10] / m); v[2] -= 980 * dt
        sp = math.sqrt((v * v).sum())
        if new and sp > 300:                                       # NEW: feel the rock coming and lean round it
            u = v / sp; look_t = min(1500.0, max(350.0, sp * P[8])); t = 0.0
            while t < look_t:
                q, nx, ny, nz = sdf(B, c[0] + u[0] * t, c[1] + u[1] * t, c[2] + u[2] * t)
                if q < 120:
                    N = np.array([nx, ny, nz])
                    if nz < .65:                                   # not the top of something: you're allowed to land
                        into = -(v * N).sum()
                        if into > 0:
                            k = min(1.0, P[9] * dt * (1.3 - t / look_t)); v2 = v + N * into * k * 1.15; m = math.sqrt((v2 * v2).sum()) + 1e-9; v2 = v2 / m * (sp * .999); e = v2 - v; m = math.sqrt((e * e).sum()) / dt; lim = P[10] * (1.0 if t > 250 else 1.8); v = v + e * min(1.0, lim / (m + 1e-9))
                    break
                t += max(q - 90, 40.0)
        sp = math.sqrt((v * v).sum())
        if sp > 4500: v *= 4500 / sp
        nc = c + v * dt; q, nx, ny, nz = sdf(B, nc[0], nc[1], nc[2]); r = 30 + 55 * abs(nz); cool -= dt
        if q < r:
            N = np.array([nx, ny, nz]); vn = (v * N).sum(); nc += N * (r - q)
            if vn < 0:
                v -= N * vn
                if nz > .65: ground = True
                else:
                    if vn < -200 and cool <= 0: hits += 1; cool = .3; thishit = thishit or hook
                    if not new and vn < -500: v -= N * vn * .35
                    if new:                                        # NEW: slide along rock and keep most of your speed
                        m = math.sqrt((v * v).sum()) + 1e-9; v = v / m * max(m, sp * .8); v += N * 120
        g = v - v0; g[2] += 980 * dt; G = math.sqrt((g * g).sum()) / dt / 980
        if hook and step % 4 == 0: Gs[min(len(Gs) - 1, int(G * 4))] += 1
        dist += nc[0] - c[0]; c = nc; slow += dt * (math.sqrt((v * v).sum()) < 300)
        if c[2] < lz - 7000 or c[0] < lane[i, 0] - 6000:
            falls += 1; c = lane[i] + np.array([0, 0, 300.0]); v = np.array([450.0, 0, 520.0]); hook = False; wait = .35
        if c[0] > lane[-3, 0]: c = np.array([1200.0, 0.0, 300.0]); hook = False
    return hits, hooks, bad, dist, falls, slow, maxg, arcs
#         top   push  steer lift  keep   let-go  fling up   look-ahead lean
FEEL = [2300., 1700., 2.6, .55, 1500., .45, 1.06, 260., .75, 7., 4200.]
def test(name, newswing, newroute, P=FEEL, runs=30, secs=120, clumsy=0):
    T = np.zeros(8); Gs = np.zeros(400)
    for s in range(runs): B, lane = route(np.random.default_rng(s), newroute); r = np.array(fly(B, lane, newswing, s, float(secs), np.array(P, float), clumsy, Gs), float); T[:6] += r[:6]; T[6] += r[6]; T[7] += r[7]
    m = runs * secs / 60; print("%-26s hits/min %5.1f | hooks that hit rock %3.0f%% | speed %4.1f m/s | falls/min %.2f | stuck %3.0f%% | pull: 99%% of the time under %.1f g | full arcs %2.0f%%" % (name, T[0] / m, 100 * T[2] / max(1, T[1]), T[3] / 100 / m / 60, T[4] / m, 100 * T[5] / m / 60, np.searchsorted(np.cumsum(Gs) / Gs.sum(), .99) / 4 + .25, 100 * T[7] / max(1, T[1]))); return T
if __name__ == "__main__":
    for who, c in (("NEAT PLAYER", 0), ("CLUMSY PLAYER (hangs on for 2 to 4 s)", 1)):
        print(who); test("old swing, old route", 0, 0, clumsy=c); test("old swing, new route", 0, 1, clumsy=c); test("new swing, old route", 1, 0, clumsy=c); test("new swing, new route", 1, 1, clumsy=c)
