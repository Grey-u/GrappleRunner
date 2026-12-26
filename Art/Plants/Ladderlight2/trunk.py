"""
trunk.py  -  the dead tree, now snapped into six pieces.

The bark, grain, knots, splits and beetle holes are the approved ones from the
first Ladderlight: one big map that says how far the surface is from the middle
for every angle and height. New here: the map is 7.6 m tall and is cut at five
storm breaks. Both sides of a break use the SAME torn fibres, so the pieces
lock together when the organism sleeps and pull apart when it wakes.
"""
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from fields import raw, noise, fbm, smin, smax, step

TAU = 2 * np.pi
HT = 7.6                 # height of the map, metres
CUT = 7.5                # above this the broken top is built as a solid block
NU, NZ = 1100, 3200      # map size: about 2.6 mm per cell
RREF = 0.40              # "typical" radius, turns angles into metres

# knots: where branches used to be. angle (degrees), height, size, kind
KNOTS = [(-70, 1.00, .070, 'hole'), (-20, 2.05, .075, 'shut'), (-118, 2.30, .060, 'hole'),
         (70, 1.95, .070, 'stub'), (-60, 3.12, .065, 'hole'), (160, 3.00, .070, 'shut'),
         (-112, 4.62, .070, 'stub'), (10, 4.35, .060, 'hole'), (120, 4.20, .060, 'shut'),
         (-50, 5.45, .055, 'hole'), (-130, 6.20, .045, 'stub'), (40, 6.40, .045, 'shut')]
HOLLOW = (-80, 4.25, .105, .22)             # angle, height, half width, half height
SPLITS = [(-108, .3, 1.45, .018, .12), (-35, .4, 1.5, .014, .10), (60, .2, 1.4, .016, .10),
          (-95, 1.6, 2.65, .017, .12), (-20, 1.7, 2.4, .012, .09), (130, 1.6, 2.6, .015, .10),
          (-65, 2.75, 3.55, .015, .10), (30, 2.8, 3.4, .013, .09), (-120, 3.7, 4.95, .018, .12),
          (-40, 3.8, 4.7, .013, .09), (90, 3.7, 4.9, .016, .10), (-80, 5.05, 5.8, .014, .09),
          (0, 5.1, 5.7, .012, .08), (-105, 6.0, 7.1, .013, .08), (150, 5.95, 7.0, .013, .08)]
# the storm breaks: height on the map, then the tall slivers left standing
# (angle, extra height, how wide)
BREAKS = [None,
          (1.55, ((-100, .42, .45), (60, .25, .35))),
          (2.70, ((-40, .34, .40), (150, .30, .40))),
          (3.60, ((-125, .38, .38), (20, .24, .30))),
          (5.00, ((-60, .36, .36), (110, .30, .40))),
          (5.90, ((-150, .30, .40), (-10, .26, .30))),
          (6.55, ((-95, .55, .34), (35, .28, .26), (140, .20, .30)))]


def axis(z):
    """The trunk leans and bends a little; this is its middle line."""
    z = np.asarray(z)
    return (0.050 * np.sin(z * 0.66 + .3) + 0.020 * np.sin(z * 1.9),
            0.045 * np.sin(z * 0.50 + 2.0) + .014 * np.sin(z * 2.4 + 1))


def wrap(a):
    return (a + np.pi) % TAU - np.pi


class Trunk:
    def __init__(self, cache=None):
        import os
        if cache and os.path.exists(cache):              # already sculpted: just load it
            d = np.load(cache); self.R, self.soft, self.bark = d['R'], d['soft'], d['bark']
            return
        th = np.linspace(-np.pi, np.pi, NU, endpoint=False).astype(np.float32)
        z = np.linspace(0, HT, NZ).astype(np.float32)
        T, Z = np.meshgrid(th, z)                    # rows = height
        X, Y = RREF * np.cos(T), RREF * np.sin(T)
        rng = np.random.default_rng(5)

        # ---- 1. grain lines. Wood fibre runs up the trunk with a slow twist and
        # flows round each knot the way a stream flows round a stone.
        psi = T - 0.20 * Z + 0.10 * noise(X, Y, Z * .45, .55, 1) + .025 * noise(X, Y, Z * .5, .16, 2)
        knot_mask = np.zeros_like(T)
        for deg, kz, a, kind in KNOTS:
            dx = wrap(T - np.radians(deg)) * RREF
            dz = (Z - kz) * .62                       # the eye shape is taller than wide
            r2 = dx * dx + dz * dz + (a * .55) ** 2
            psi -= (a * 1.15) ** 2 * dx / r2 / RREF * np.exp(-r2 / (a * 5) ** 2)
        hdeg, hz, hw, hh = HOLLOW
        dx = wrap(T - np.radians(hdeg)) * RREF; dz = (Z - hz) * hw / hh
        r2 = dx * dx + dz * dz + (hw * .7) ** 2
        psi -= (hw * 1.05) ** 2 * dx / r2 / RREF * np.exp(-r2 / (hw * 4) ** 2)
        psi = psi.astype(np.float32)

        def grain(k, length, seed):
            """Streaks along the fibre. k*16 streaks round the trunk, each about
            `length` metres long. No streak is ever repeated."""
            nu = int(round(k * 16)) * 6; nz = int(HT / length * 6) + 6
            g = np.random.default_rng(seed + 900).normal(size=(nz, nu)).astype(np.float32)
            g = gaussian_filter(g, 1.9, mode='wrap'); g /= g.std() * 2
            co = np.stack([(Z / length * 6).ravel(), ((psi / TAU) % 1 * nu).ravel()])
            return map_coordinates(g, co, order=3, prefilter=False, mode='grid-wrap',
                                   output=np.float32).reshape(T.shape)

        cords0 = lambda g: np.minimum(np.abs(g) * 2.6, 1.0) - .72
        # ---- 2. the living shape: taper, root flare with buttress lobes, flutes
        R = .50 - .026 * Z
        lobes = np.clip(.5 + .9 * np.cos(T * 3 + 1.1 + .5 * np.sin(T)) + .35 * np.cos(T * 5 - .6), 0, 2)
        R = R + (.030 + .170 * lobes) * np.exp(-Z / (.25 + .16 * lobes))
        R *= 1 + .035 * np.cos(2 * T + .8 - .25 * Z)
        R += .030 * grain(.5, 1.3, 3) + .016 * grain(1, .8, 4) + .024 * noise(X, Y, Z, .55, 7)

        # ---- 3. knots: a raised collar of healed wood, then a hole, scar or stub
        for deg, kz, a, kind in KNOTS:
            dx = wrap(T - np.radians(deg)) * RREF
            dz = (Z - kz) * .80
            r = np.sqrt(dx * dx + dz * dz) + .010 * noise(X, Y, Z, .035, 11)
            R += a * .62 * np.exp(-(r / (a * 1.9)) ** 2)
            R += a * .30 * np.exp(-((r - a * .95) / (a * .30)) ** 2)     # rolled lip
            if kind == 'hole':
                R -= a * 1.9 * step(a * .85, a * .45, r)
            elif kind == 'shut':
                R -= a * .55 * step(a * .8, a * .1, r)
                R += .004 * np.sin(r / .0045) * step(a * .9, a * .5, r)   # ring wrinkles
            knot_mask = np.maximum(knot_mask, step(a * 2.4, a * 1.3, r))

        # ---- 4. the hollow, with a lip of callus wood rolling into it
        dx = wrap(T - np.radians(hdeg)) * RREF; dz = Z - hz
        dx = dx + .030 * np.sin(dz * 8 + 1) + .030 * noise(X, Y, Z, .13, 12) + .008 * grain(8, .10, 18)
        up = 1 + .25 * np.sign(dz)
        e = np.abs(dx / hw) ** 1.5 + np.abs(dz / (hh * up)) ** 1.35      # pointed like a cat's eye
        e = e ** .72 + .10 * noise(X, Y, Z, .06, 19)
        lip = np.exp(-((e - 1.20) / .20) ** 2)
        R += .040 * lip * np.clip(1 + 1.7 * noise(X, Y, Z, .20, 13), .05, 1.9) - .010 * lip * step(.10, 0, np.abs(grain(5, .12, 20)))
        bowl = np.sqrt(np.clip(1 - (e / 1.05) ** 2, 0, 1))
        R -= bowl * (.225 + .06 * noise(X, Y, Z * .4, .07, 14) + .050 * grain(3.5, .30, 15)
                     + .034 * cords0(grain(7, .16, 16)) + .016 * cords0(grain(15, .10, 13)) + .014 * noise(X, Y, Z, .024, 17))
        no_bark = np.maximum(knot_mask, step(1.55, 1.3, e))

        # ---- 5. bark: still on in plates, mostly on one side, gone elsewhere
        b = (.62 * np.cos(T - np.radians(-28) - .22 * Z) + .55 * noise(X, Y, Z * .7, .42, 21)
             + .20 * grain(2, .35, 22) + .16 * noise(X, Y, Z, .07, 23) - .10 + .30 * np.exp(-Z / .5))
        b -= 1.2 * no_bark + .25 * step(4.8, 7.2, Z)
        bark = step(.10, .135, b)
        self.bark = bark
        # wood that lost its bark long ago has also lost sheets of sapwood
        s1 = noise(X, Y, Z * .30, .22, 31) + .42 * grain(3, .28, 32) + .22 * grain(9, .16, 33)
        s2 = noise(X, Y, Z * .30, .17, 34) + .42 * grain(3, .22, 35) + .22 * grain(9, .12, 36)
        lost = .016 * step(.12, .17, s1) + .013 * step(.30, .34, s2) + .014 * step(.62, .66, s1)
        wood = -lost

        # ---- 6. fibre ridges: flat-topped cords with sharp V cuts between them,
        # from finger-wide down to a couple of millimetres
        def cords(g, sharp=2.6):
            return np.minimum(np.abs(g) * sharp, 1.0) - .72
        wood += .0055 * grain(3, .60, 41) + .0042 * cords(grain(5, .55, 42)) + .0030 * cords(grain(11, .34, 43))
        wood += .0021 * cords(grain(22, .22, 44)) + .0009 * grain(20, .06, 40)
        gate = step(-.1, .5, noise(X, Y, Z, .20, 47))
        # drying checks: long, thin, dark slits
        ch = np.abs(grain(6, .75, 45)) + .10 * np.abs(noise(X, Y, Z, .04, 49))
        ch2 = np.abs(grain(15, .30, 46))
        wood -= .017 * step(.050, .008, ch) * step(-.05, .35, grain(4, .40, 48))
        wood -= .007 * step(.075, .01, ch2) * gate

        # ---- 7. brown rot: the wood shrinks and cracks into little cubes
        rot = step(.10, .42, noise(X, Y, Z * .7, .33, 51) + .45 * np.exp(-Z / .5)
                   + .40 * np.exp(-((e - 1.0) / .5) ** 2) - .24)
        cu, cz = psi * RREF / .026 + .10 * noise(X, Y, Z, .02, 52), Z / .050 + .10 * noise(X, Y, Z, .02, 53)
        F1, F2, cid = self._cells(cu, cz, TAU * RREF / .026, HT / .050, 61, .40)
        wood -= rot * (.013 * step(.085, .01, F2 - F1) + .010 * (cid - .5))

        # ---- 8. bark surface: long plates split by deep furrows, flaking in sheets
        wu = T * RREF + .012 * noise(X, Y, Z * .6, .07, 71) - .06 * Z + .004 * noise(X, Y, Z, .018, 77)
        wz = Z + .045 * noise(X, Y, Z, .10, 72) + .006 * noise(X, Y, Z, .02, 78)
        F1, F2, cid = self._cells(wu / .040, wz / .170, TAU * RREF / .040, HT / .170, 62, .48)
        edge = F2 - F1
        f1, f2, cid2 = self._cells(wu / .019, wz / .070, TAU * RREF / .019, HT / .070, 63, .48)
        flakes = (cid * 1.1 + .55 * cid2 + noise(X, Y, Z * .6, .05, 74) * .8
                  + .30 * noise(X, Y, Z * .5, .014, 73))
        flakes = np.floor(flakes * 4) / 4 + .30 * step(.7, 1, flakes * 4 % 1) / 4   # torn sheets
        furrow = step(.03, .13, edge + .05 * noise(X, Y, Z, .02, 79))
        barkh = (.008 + .017 * furrow + .0060 * flakes - .0022 * step(.07, 0, f2 - f1)
                 + .0016 * fbm(X, Y, Z, .010, 2, 75))
        # thin worn bark near its broken edge, in steps
        barkh *= .55 + .45 * step(.10, .45, b + .1 * noise(X, Y, Z, .04, 76))
        # wood right beside a bark edge is freshly bared and dusty: slightly sunk
        R += np.where(bark > 0, wood * (1 - bark) + barkh * bark, wood)

        # ---- 9. deep splits from drying: they follow the fibre
        for deg, z0, z1, w, dep in SPLITS:
            c = np.radians(deg) - .20 * (z0 + z1) / 2
            d = wrap(psi - c) * RREF + .006 * noise(X, Y, Z, .05, 81)
            t = np.clip((Z - z0) / (z1 - z0), 0, 1)
            open_ = np.clip(np.sin(np.pi * t), 0, 1) ** .55 * w * (1 + .45 * noise(X, Y, Z, .30, 82)) + 1e-5
            q = np.clip(1 - np.abs(d) / open_, 0, 1)
            R -= dep * q ** .7 * (t > 0) * (t < 1) * (.55 + .45 * np.sin(np.pi * t))
            R += .006 * np.exp(-((np.abs(d) - open_) / .010) ** 2) * (t > 0) * (t < 1)  # curled edge

        # soften by less than one map cell, so slanting edges are not stair-stepped
        self.R = gaussian_filter(R.astype(np.float32), .85, mode=('nearest', 'wrap'))
        self._insects(rng, T, Z, no_bark, e)
        self.soft = gaussian_filter(self.R, 2.2, mode=('nearest', 'wrap'))
        if cache:
            np.savez(cache, R=self.R, soft=self.soft, bark=self.bark.astype(np.float16))

    # -- helpers ------------------------------------------------------------
    @staticmethod
    def _cells(cu, cz, nu, nz, seed, jit):
        """Random cracked-mud cells. Gives distance to nearest and second
        nearest cell centre, and a random number per cell."""
        nu = max(3, int(round(nu))); nz = int(nz) + 3
        rng = np.random.default_rng(seed)
        gu, gz = np.meshgrid(np.arange(-3, nu + 3), np.arange(-2, nz))
        ju = rng.uniform(-jit, jit, (nz + 2, nu)); jz = rng.uniform(-jit, jit, (nz + 2, nu))
        rid = rng.uniform(0, 1, (nz + 2, nu)).astype(np.float32)
        gi = gu % nu
        row = gz + 2
        pu = gu + ju[row, gi] + .5 * (gz % 2); pz = gz + jz[row, gi]
        tree = cKDTree(np.c_[pu.ravel(), pz.ravel()])
        q = np.c_[(cu % nu).ravel(), cz.ravel()].astype(np.float32)
        d, i = tree.query(q, k=2)
        return (d[:, 0].reshape(cu.shape).astype(np.float32),
                d[:, 1].reshape(cu.shape).astype(np.float32),
                rid[row, gi].ravel()[i[:, 0]].reshape(cu.shape))

    def _stamp(self, th, z, rad):
        """Small window of the map round one spot (wraps round the back)."""
        iu = int((th + np.pi) / TAU * NU); iz = int(z / HT * (NZ - 1))
        hu = int(rad / (TAU * RREF) * NU) + 2; hz = int(rad / HT * NZ) + 2
        zi = np.arange(max(0, iz - hz), min(NZ, iz + hz + 1))
        ui = np.arange(iu - hu, iu + hu + 1)
        du = (ui - iu) * TAU * RREF / NU; dz = (zi - iz) * HT / (NZ - 1)
        DU, DZ = np.meshgrid(du, dz)
        return np.ix_(zi, ui % NU), DU, DZ

    def _insects(self, rng, T, Z, no_bark, e):
        """Beetle exit holes in swarms, woodpecker pits, and the tunnels that
        bark beetles chew between bark and wood."""
        centres = [(rng.uniform(-np.pi, np.pi), rng.uniform(.3, 7.3)) for _ in range(90)]
        for ct, cz in centres:
            for _ in range(rng.integers(6, 34)):
                th = wrap(ct + rng.normal(0, .16)); z = np.clip(cz + rng.normal(0, .13), .05, 7.5)
                a = rng.choice([.0022, .0030, .0042, .0055], p=[.15, .40, .30, .15])
                ix, U, V = self._stamp(th, z, a * 3)
                r = np.hypot(U, V * rng.uniform(.8, 1))
                self.R[ix] -= .016 * step(a * 1.25, a * .75, r)
        for _ in range(70):
            th = rng.uniform(-np.pi, np.pi); z = rng.uniform(.5, 7.2); a = rng.uniform(.009, .026)
            ix, U, V = self._stamp(th, z, a * 4.5)
            sh = noise(U * 1., V, 0 * U + z, a * 1.4, 91)
            r = np.hypot(U, V / rng.uniform(1.3, 2.6)) * (1 + .45 * sh)
            self.R[ix] -= a * rng.uniform(1.2, 2.2) * step(a * 1.1, a * .55, r)
            self.R[ix] -= .006 * step(a * 1.9, a * 1.2, r) * (sh > -.1)
        for _ in range(46):                            # galleries
            th = rng.uniform(-np.pi, np.pi); z = rng.uniform(.4, 7.2)
            iu = int((th + np.pi) / TAU * NU) % NU; iz = int(z / HT * NZ)
            if self.bark[iz, iu] > .2 or no_bark[iz, iu] > .2:
                continue
            L = rng.uniform(.05, .11)
            pts = []
            for s in np.linspace(-L, L, 50):
                pts.append((.006 * np.sin(s * 30), s, .0030))
            for s in np.arange(-L, L, .0065):
                for side in (-1, 1):
                    ln = rng.uniform(.018, .055); a0 = rng.normal(0, .5)
                    for q in np.linspace(0, 1, 14):
                        pts.append((side * ln * q, s + ln * q * a0 + .003 * np.sin(q * 9 + s * 99),
                                    .0011 + .0012 * q))
            ix, U, V = self._stamp(th, z, L + .06)
            P = np.array(pts); tr = cKDTree(P[:, :2])
            d, i = tr.query(np.c_[U.ravel(), V.ravel()], distance_upper_bound=.012)
            w = np.append(P[:, 2], 1)[i]
            g = np.where(np.isfinite(d), step(w * 1.7, w * .6, np.minimum(d, 1)), 0).reshape(U.shape)
            self.R[ix] -= .0032 * g * (1 - self.bark[ix])

    def look(self, th, z, soft=False):
        """Radius of the surface at any angle and height."""
        c = np.stack([np.clip(np.asarray(z, np.float32), 0, HT).ravel() / HT * (NZ - 1),
                      ((np.asarray(th, np.float32).ravel() + np.pi) % TAU) / TAU * NU])
        return map_coordinates(self.soft if soft else self.R, c, order=1,
                               mode='grid-wrap', output=np.float32).reshape(np.shape(th))

    def dist(self, x, y, z, soft=False):
        """How far a point is outside (+) or inside (-) the trunk."""
        ax, ay = axis(z)
        dx, dy = x - ax, y - ay
        return np.hypot(dx, dy) - self.look(np.arctan2(dy, dx), z, soft)

    def point(self, deg, z, soft=True):
        th = np.radians(deg); r = self.look(np.array([th]), np.array([z]), soft)[0]
        ax, ay = axis(z)
        return np.array([ax + r * np.cos(th), ay + r * np.sin(th), z])

    def side_mesh(self, du=.0035, z0=0., z1=CUT, t0=-180, t1=180):
        """Skin of the trunk side. Full circle = closed solid with end caps."""
        full = (t1 - t0) >= 360
        nu = int(np.radians(t1 - t0) * RREF / du); nz = int((z1 - z0) / du) + 1
        th = np.radians(np.linspace(t0, t1, nu, endpoint=not full)); z = np.linspace(z0, z1, nz)
        T, Z = np.meshgrid(th, z); r = self.look(T, Z); ax, ay = axis(Z)
        r = r - .007 * step(CUT - .055, CUT, Z + self.ragged(T))      # tuck under the broken top
        V = np.stack([ax + r * np.cos(T), ay + r * np.sin(T), Z], -1).reshape(-1, 3)
        i = np.arange(nu if full else nu - 1); j = np.arange(nz - 1); I, J = np.meshgrid(i, j)
        I2 = (I + 1) % nu
        q = np.stack([J * nu + I, J * nu + I2, (J + 1) * nu + I2, (J + 1) * nu + I], -1).reshape(-1, 4)
        F = np.r_[q[:, [0, 1, 2]], q[:, [0, 2, 3]]]
        if full:
            n = len(V); ends = []
            for k, zz in ((0, z0), (nz - 1, z1)):
                a = axis(zz); V = np.r_[V, [[a[0], a[1], zz]]]
                ring = k * nu + np.arange(nu); nxt = k * nu + (np.arange(nu) + 1) % nu
                c = np.full(nu, len(V) - 1)
                ends.append(np.c_[c, nxt, ring] if k == 0 else np.c_[c, ring, nxt])
            F = np.r_[F, ends[0], ends[1]]
        return V.astype(np.float32), F.astype(np.int32)

    # -- the six pieces ------------------------------------------------------
    @staticmethod
    def break_z(k, th):
        """Height of break k at each angle (without the fine splinters)."""
        z, spires = BREAKS[k]
        for deg, h, w in spires:
            z = z + h * np.exp(-(wrap(th - np.radians(deg)) / w) ** 2)
        return z - .10

    def piece(self, k, h=.008):
        """Piece k (0 = rooted stump ... 5 = top) as one closed solid. Fibre
        bundles snap at different heights and taper to points at both ends."""
        lo = 0 if k == 0 else BREAKS[k][0] - .55; hi = BREAKS[k + 1][0] + 1.0
        hi = min(hi, HT + .08); m = 1.06 if k == 0 else .62
        zs = np.arange(lo - 2 * h, hi, h, np.float32); xs = np.arange(-m, m, h, np.float32)
        X, Y = np.meshgrid(xs, xs, indexing='ij')
        out = np.empty((len(zs), len(xs), len(xs)), np.float32)

        def bundles(j):
            rng = np.random.default_rng(70 + j); s_ = []
            for size, n in ((.095, 230), (.040, 1200), (.018, 5200)):
                s_.append((cKDTree(rng.uniform(-.62, .62, (n, 2))), rng.normal(0, 1, n), size))
            return s_

        def torn(j, r, th, dx, dy, R):
            """Height of the torn surface over the cross-section at break j."""
            H = self.break_z(j, th) - .25 * np.clip((R - r) / .20, 0, 3); e2 = None
            wob = .010 * noise(dx, dy, 0 * dx + j, .07, 101)
            p = np.c_[(dx + wob).ravel(), (dy + wob).ravel()].astype(np.float32)
            for (tree, hh, size), amp, sl in zip(B[j], (.17, .065, .022), (.9, 1.5, 1.6)):
                d, i = tree.query(p, k=2); e = (d[:, 1] - d[:, 0]).reshape(r.shape)
                H = H + amp * hh[i[:, 0]].reshape(r.shape) + sl * (np.minimum(e, size) - size * .5)
                if size < .05:
                    e2 = e if e2 is None else np.minimum(e2, e * 1.4)
            return H, e2
        ends = [j for j in (k, k + 1) if j > 0]; B = {j: bundles(j) for j in ends}
        cache = {}
        for a, z in enumerate(zs):
            ax, ay = axis(z); dx, dy = X - ax, Y - ay
            r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
            R = self.look(th, np.full_like(th, np.clip(z, 0, HT)), True); f = r - R
            for j in ends:
                if abs(z - BREAKS[j][0]) > .95:
                    continue
                key = (j, int(z / .05))                         # torn shape hardly changes in 5 cm
                if key not in cache:
                    cache = {q: v for q, v in cache.items() if q[0] != j}; cache[key] = torn(j, r, th, dx, dy, R)
                H, e2 = cache[key]; sgn = 1 if j == k + 1 else -1
                f = np.maximum(f, sgn * (z - H) / 2.6)
                f = np.maximum(f, -.0030 - e2 * .5 + .008 * step(.34, .0, sgn * (H - z)))
                # rotted heart: a cup that eats into the broken end
                cup = r - (R - .13 - .03 * noise(dx, dy, 0 * dx + z * .5, .2, 102))
                deep = sgn * ((BREAKS[j][0] - sgn * .30 + .06 * noise(dx, dy, 0 * dx, .09, 104)) - z)
                f = smax(f, -np.maximum(cup, deep), .02)
            f = np.maximum(f, lo - z) if k == 0 else f
            out[a] = f
        out[[0, -1]] = 1; out[:, [0, -1]] = 1; out[:, :, [0, -1]] = 1
        v, F, _, _ = marching_cubes(out, 0, spacing=(h, h, h)); del out
        v = np.c_[v[:, 1] + xs[0], v[:, 2] + xs[0], v[:, 0] + zs[0]].astype(np.float32)
        v, F = largest(v, F)
        ax, ay = axis(v[:, 2]); dx, dy = v[:, 0] - ax, v[:, 1] - ay
        r = np.hypot(dx, dy); th = np.arctan2(dy, dx); zc = np.clip(v[:, 2], 0, HT); Rs = self.look(th, zc, True)
        on = np.abs(r - Rs) < h * .6; Rf = self.look(th, zc)
        rn = np.where(on, Rf, r); v[:, 0] = ax + rn * np.cos(th); v[:, 1] = ay + rn * np.sin(th)
        # colour: bark dark and mossy, bare wood silver, torn wood paler tan
        cav = np.clip((Rf - Rs) / .006, -1, 1) * on; bk = self.sample(self.bark, th, zc) * on
        n1 = noise(v[:, 0], v[:, 1], v[:, 2] * .5, .30, 3); n2 = noise(v[:, 0], v[:, 1], v[:, 2] * .3, .05, 4)
        mix = lambda a, b, t: np.asarray(a) * (1 - t[:, None]) + np.asarray(b) * t[:, None]
        wood = mix((.30, .275, .245), (.52, .485, .44), step(-.6, .7, n1 + .6 * n2 + .5 * cav))
        torn_ = mix((.19, .125, .095), (.56, .43, .33), step(-.5, .7, n2 + .4 * n1))
        bark = mix((.070, .056, .047), (.24, .20, .165), step(-.7, .8, cav + .5 * n2))
        bark = mix(bark, (.055, .075, .040), step(.15, .75, n1 + .3 * n2 + .25 * cav) * .75)
        c = np.where(on[:, None], mix(wood, bark, bk), torn_); c = c * (1 + .55 * np.clip(cav, -1, 0))[:, None]
        c = mix(c, (.05, .042, .034), .75 * step(.9, 0., v[:, 2] + .3 * n1))   # soil-dark foot
        return v, F.astype(np.int32), c.astype(np.float32)

    def sample(self, M, th, z):
        c = np.stack([np.asarray(z, np.float32).ravel() / HT * (NZ - 1), ((np.asarray(th, np.float32).ravel() + np.pi) % TAU) / TAU * NU])
        return map_coordinates(np.asarray(M, np.float32), c, order=1, mode='grid-wrap', output=np.float32).reshape(np.shape(th))


def stub_mesh(tr, deg, kz, a, length, up, seed, h=.0032):
    """A snapped branch: swells out of the trunk and ends in torn fibres."""
    rng = np.random.default_rng(seed); o = tr.point(deg, kz); th = np.radians(deg)
    n = np.array([np.cos(th), np.sin(th), 0]); t = np.array([-np.sin(th), np.cos(th), 0]); k = np.array([0, 0, 1.])
    ax = n * np.cos(up) + k * np.sin(up); v = np.cross(t, ax)
    S = np.arange(-.09, length + .11, h, np.float32); Q = np.arange(-a * 2.4, a * 2.4, h, np.float32)
    s, p, q = np.meshgrid(S, Q, Q, indexing='ij')
    b = .10 * np.clip(s, 0, 1) * np.sin(s * 11 + seed)                          # slight crook
    r = np.hypot(p - b, q); an = np.arctan2(q, p - b)
    rad = a * (.80 - .9 * s) * (1 + .10 * np.cos(2 * an + 1) + .06 * np.cos(5 * an + s * 8))
    rad = rad + .0045 * raw(an / TAU * 16, s / .12, 0 * s + seed, 1) + .0022 * raw(an / TAU * 48, s / .07, 0 * s + seed, 2)
    f = r - rad
    pts = rng.uniform(-a, a, (160, 2)); d, i = cKDTree(pts).query(np.c_[(p - b).ravel(), q.ravel()], k=2)
    edge = (d[:, 1] - d[:, 0]).reshape(s.shape)
    H = length * (.72 + .55 * (q / a) * .5) + .036 * rng.normal(size=160)[i[:, 0]].reshape(s.shape) + 3.2 * (np.minimum(edge, .012) - .006)
    f = np.maximum(f, (s - H) / 3.3)
    w = o + s[..., None] * ax + p[..., None] * t + q[..., None] * v
    ft = tr.dist(w[..., 0], w[..., 1], w[..., 2], True)
    far = f - .035 - .02 * noise(w[..., 0], w[..., 1], w[..., 2], .04, 3)
    f = smin(f, ft + .004 + .3 * np.maximum(f - .012, 0), .05)
    f = np.maximum(np.maximum(f, far), -.04 - ft)
    f[[0, -1]] = 1; f[:, [0, -1]] = 1; f[:, :, [0, -1]] = 1
    V, F, _, _ = marching_cubes(f.astype(np.float32), 0, spacing=(h, h, h))
    W = o + (V[:, :1] + S[0]) * ax + (V[:, 1:2] + Q[0]) * t + (V[:, 2:] + Q[0]) * v
    det = np.linalg.det(np.stack([ax, t, v]))
    return largest(W.astype(np.float32), F if det > 0 else F[:, ::-1])


def largest(v, F, keep=1, minfrac=.0):
    """Drop loose crumbs: nothing may float in the air."""
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    n = len(v); e = np.r_[F[:, [0, 1]], F[:, [1, 2]]]
    _, lab = connected_components(coo_matrix((np.ones(len(e), np.int8), (e[:, 0], e[:, 1])), shape=(n, n)), directed=False)
    cnt = np.bincount(lab); big = np.argmax(cnt)
    ok = lab == big
    idx = np.cumsum(ok) - 1
    return v[ok], idx[F[ok[F[:, 0]]]].astype(np.int32)
