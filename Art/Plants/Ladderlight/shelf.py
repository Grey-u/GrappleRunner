"""
shelf.py  -  one "rung": a woody bracket fungus that grows out of the trunk.

A real bracket adds one new layer every growing season: each layer comes out
below the last one and a bit further out, with a fat rounded lip. So we build
a shelf the same way, layer by layer, and melt the layers together. An old
shelf has 14 or so layers, a new one only 2 or 3. That is why no two match.

Underneath, instead of plain pores, the flesh is folded into gills that fork
and join (real cousins, Lenzites and Trametes gibbosa, do this). The gills
bend toward the foot of every bonnet, because shelf and bonnets are one body.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
from fields import noise, raw, fbm, smin, smax, step

TAU = 2 * np.pi


def ring(phi, rng, amps, sharp=0):
    """A wobbly closed curve: waves of different lengths added together."""
    o = np.zeros_like(phi)
    for k, a in amps:
        o += a * rng.normal() * np.cos(k * phi + rng.uniform(0, TAU))
    return o


def gills(ang, maze, spacing, h, rng, rounds=26):
    """Grow a gill pattern. Start with random dots; again and again stretch
    them along the gill direction and push neighbours apart. Lines appear that
    fork and join by themselves, like real gills and like fingerprints."""
    ny, nx = ang.shape
    im = rng.normal(size=(ny, nx)).astype(np.float32)
    J, I = np.mgrid[0:ny, 0:nx].astype(np.float32)
    c, s = np.cos(ang).astype(np.float32), np.sin(ang).astype(np.float32)
    sp = spacing / h
    taps = np.linspace(-1.5, 1.5, 9) * sp
    for it in range(rounds):
        ac = 0
        for t in taps:
            ac = ac + map_coordinates(im, [J + s * t, I + c * t], order=1, mode='nearest')
        b = (ac / len(taps)) * (1 - maze) + im * maze
        b = gaussian_filter(b, sp * .17) - gaussian_filter(b, sp * .40)
        im = np.tanh(b / (b.std() + 1e-9) * 1.6)
    return gaussian_filter(im, sp * .07)


class Shelf:
    def __init__(self, trunk, deg, z, W, P, H, N, seed, age, twist=0., buds=(), under=(), twig=None,
                 slump=0., lean=0., lobe=1., drips=2, chips=None, split=None, dome=.6):
        self.__dict__.update(locals())
        self.o = trunk.point(deg, z); a = np.radians(deg + twist)
        self.n = np.array([np.cos(a), np.sin(a), 0]); self.t = np.array([-np.sin(a), np.cos(a), 0])
        rng = self.rng = np.random.default_rng(seed)
        M = 1440
        ph = self.ph = np.linspace(-np.pi, np.pi, M, endpoint=False)
        # outline seen from above: fan in front, rounded ears that wrap the trunk
        m = rng.uniform(2.0, 2.7); front = np.where(np.cos(ph) > 0, P, W * .30)
        base = (np.abs(np.sin(ph) / (W * .5)) ** m + np.abs(np.cos(ph) / front) ** m) ** (-1 / m)
        base *= 1 + lobe * ring(ph, rng, [(1, .06), (2, .05), (3, .030), (5, .014), (8, .008)])
        if split:                                   # a deep notch: two fans grown together
            pc, dep, wd = split
            base *= 1 - dep * np.exp(-((ph - pc) / wd) ** 2)
        self.R, self.Zm, self.h = [], [], []
        q = .26 + .74 * np.linspace(0, 1, N) ** dome if N > 1 else np.array([1.])
        q = np.maximum.accumulate(q + rng.normal(0, .022, N) * (np.arange(N) < N - 1)); q /= q[-1]
        gaps = np.exp(rng.normal(0, .85, N)) * np.linspace(1.4, .8, N); lev = np.cumsum(gaps); lev = lev / lev[-1]
        wave = W * (.022 * ring(ph, rng, [(1, .6), (2, .8), (3, .6), (4, .4)]) * lobe)
        for i in range(N):
            wob = ring(ph, rng, [(1, .020), (2, .018), (4, .016), (7, .010), (13, .006), (23, .003)])
            r = base * q[i] * (1 + wob)
            zc = -H * (lev[i] - lev[0]) - W * slump * q[i] ** 2
            g = H * gaps[i] / gaps.sum() if N > 1 else H
            hh = np.clip(g * rng.uniform(.55, .80), .012 * W + .003, .11 * W + .008)
            hh = hh * np.clip(1 + .34 * ring(ph, rng, [(1, .6), (2, .4), (3, .5), (6, .3)]), .45, 1.7)
            zz = zc + wave * q[i] ** 1.5 + .0072 * W ** .5 * ring(ph, rng, [(1, .7), (2, .7), (3, .5), (5, .4), (9, .3), (16, .18)])
            zz = zz + lean * np.sin(ph) * r
            self.R.append(r); self.Zm.append(zz); self.h.append(np.maximum(hh, .004))
        self.sig = []; self.cap = []
        for i in range(N):                         # slope of each layer's roof
            if i == 0:
                self.sig.append(np.full(M, .55)); self.cap.append(np.full(M, .5 * H + .02 * W, np.float32)); continue
            dr = np.maximum(self.R[i] - self.R[i - 1], .004)
            rise = self.Zm[i - 1] - .30 * self.h[i - 1] - self.Zm[i] - self.h[i]
            s = np.clip(rise / dr, .02, 1.2)
            self.cap.append(np.maximum(self.Zm[i - 1] - self.Zm[i] - self.h[i], 0).astype(np.float32))
            self.sig.append(gaussian_filter(s, 6, mode='wrap'))
        for L in (self.R, self.Zm, self.h, self.sig):
            for i in range(N):
                L[i] = L[i].astype(np.float32)
        self.gap = .0065 + .0075 * W                          # gill spacing
        self.band = .010 + .028 * W                            # bare rim under the edge

    # ---- lookups ----------------------------------------------------------
    def tab(self, a, phi):
        c = (phi + np.pi) / TAU * len(self.ph)
        return map_coordinates(a, [np.asarray(c, np.float32).ravel()], order=1, mode='grid-wrap',
                               output=np.float32).reshape(np.shape(phi))

    def layer(self, i, rho, phi):
        """2-D facts about layer i at a spot: distance in from rim, etc."""
        r = self.tab(self.R[i], phi)
        return (r - rho, self.tab(self.Zm[i], phi), self.tab(self.h[i], phi), self.tab(self.sig[i], phi),
                self.tab(self.cap[i], phi))

    @staticmethod
    def plate(e, zm, h, sg, cap, z):
        """Distance to one layer: flat below, sloping roof, fat round lip."""
        dz = z - zm; hm = np.maximum(e - h, 0)
        up = dz - h - np.minimum(sg * hm, cap); dn = -dz - h * (1 + 0 * hm)
        inner = np.maximum(up / np.sqrt(1 + sg * sg), dn)
        rim = np.sqrt(np.maximum(h - e, 0) ** 2 + dz * dz) - h
        return np.where(e > h, inner, rim)

    def world(self, p):
        return self.o + p[:, :1] * self.t + p[:, 1:2] * self.n + p[:, 2:] * np.array([0, 0, 1.])

    def local(self, w):
        d = w - self.o
        return np.stack([d @ self.t, d @ self.n, d[:, 2]], -1)

    # ---- build ------------------------------------------------------------
    def build(self, vox=None):
        W, P, H, N, rng, age = self.W, self.P, self.H, self.N, self.rng, self.age
        h = vox or max(.0011, W / 330)
        rx = max(self.R[-1].max(), W * .5) + .035
        zlo = min(z.min() for z in self.Zm) - self.h[-1].max() - .05 - .12 * W
        zhi = self.Zm[0].max() + self.h[0].max() + .30 * W * .55 + .05
        xs = np.arange(-rx, rx, h, np.float32); ys = np.arange(-max(.10, .34 * W), P * 1.22 + .035, h, np.float32)
        zs = np.arange(zlo, zhi, h, np.float32)
        X, Y = np.meshgrid(xs, ys, indexing='ij'); rho = np.hypot(X, Y); phi = np.arctan2(X, Y)
        # warp the plan a little so no edge is a clean curve
        rho = rho + .010 * W * noise(X, Y, 0 * X + self.seed, .14 * W, 3) + .004 * W * noise(X, Y, 0 * X + self.seed, .045 * W, 4)
        L = [self.layer(i, rho, phi) for i in range(N)]

        # ---- underside map: gills
        e, zm, hh, _, _ = L[-1]
        hg = max(h, self.gap / 7)
        gx = np.arange(-rx, rx, hg, np.float32); gy = np.arange(ys[0], ys[-1], hg, np.float32)
        GX, GY = np.meshgrid(gx, gy)                    # rows = y
        ang = np.arctan2(GY + .12 * W, GX) + .35 * noise(GX, GY, 0 * GX + self.seed, .30 * W, 7) \
            + .22 * noise(GX, GY, 0 * GX + self.seed, .10 * W, 8)
        c2, s2 = np.cos(2 * ang), np.sin(2 * ang)
        for (bx, by, br) in self.under:
            d2 = (GX - bx) ** 2 + (GY - by) ** 2; a = np.arctan2(GY - by, GX - bx)
            w = 2.2 * np.exp(-d2 / (.055 + .06 * W) ** 2)
            c2 = c2 + w * np.cos(2 * a); s2 = s2 + w * np.sin(2 * a)
        ang = .5 * np.arctan2(s2, c2)
        rr = np.hypot(GX, GY) / (W * .5)
        maze = np.clip(1.05 - 1.7 * rr + .5 * noise(GX, GY, 0 * GX + self.seed, .16 * W, 9), 0, .92) * (.35 + .65 * age)
        G = gills(ang, maze.astype(np.float32), self.gap, hg, rng)
        g = map_coordinates(G, [(Y - gy[0]) / hg, (X - gx[0]) / hg], order=1, mode='nearest')
        gate = step(self.band * .8, self.band * 1.5, e + .25 * self.band * noise(X, Y, 0 * X, .05 * W + .01, 10))
        dep = self.gap * (.62 + .25 * noise(X, Y, 0 * X + 5, .12 * W, 12))
        hollow = (.030 * W) * step(0, .30 * W, e)                         # slightly cupped
        zb = zm - hh + hollow - gate * dep * (g * .5 + .1) + .012 * W * noise(X, Y, 0 * X, .16 * W, 13)
        # a newer sheet of gill tissue covers part of the old one, torn edge
        if age > .35:
            t = noise(X, Y, 0 * X + self.seed, .24 * W, 14) + .45 * noise(X, Y, 0 * X + self.seed, .06 * W, 15)
            zb = zb - .0085 * (.4 + W) * step(.02, .07, t) * gate
        self._zb = (xs, ys, zb)

        chips = self.chips if self.chips is not None else int(age * 5)
        cut = []
        for k in range(chips):
            old = rng.random() < .55
            j = rng.integers(max(1, N // 3), max(2, N - 1)) if old else N - 1
            p = rng.uniform(-1.35, 1.35); r = self.tab(self.R[j], np.array([p]))[0]
            r = r + W * rng.uniform(.0, .035)                 # bite from outside, so chips stay shallow
            cut.append((j, np.sin(p) * r, np.cos(p) * r,
                        self.tab(self.Zm[j], np.array([p]))[0] + rng.uniform(-.2, 1) * self.h[j].mean(),
                        W * rng.uniform(.035, .085), rng.uniform(.6, 2.2)))
        # drips: flesh that flowed down the wood below the shoulders
        dr = []
        for k in range(self.drips):
            side = rng.choice([-1, 1]) if k > 1 else (-1) ** k
            x = side * W * rng.uniform(.20, .46); d = rng.uniform(.10, .30) * W + .012
            dr.append((x, self.Zm[-1].mean() - rng.uniform(.0, .06) * W, d, rng.uniform(.030, .060) * W + .006))
        top0 = self.Zm[0].mean() + self.h[0].mean()
        nod = [(rng.normal(0, .07) * W, top0 + k * .055 * W + .02 * W, (.050 - .010 * k) * W * rng.uniform(.8, 1.3) + .004)
               for k in range(rng.integers(1, 4))]            # beads climbing the wood

        out = np.empty((len(zs), len(xs), len(ys)), np.float32)
        wx = self.o[0] + X * self.t[0] + Y * self.n[0]; wy = self.o[1] + X * self.t[1] + Y * self.n[1]
        B = 20
        for a in range(0, len(zs), B):
            z = zs[a:a + B][:, None, None]; Xb, Yb = X[None], Y[None]
            shp = (z.shape[0],) + X.shape
            ZZ = np.broadcast_to(z, shp)
            lump = .0060 * W ** .5 * noise(Xb, Yb, ZZ + self.seed, .13 * W, 21) + .0011 * W ** .4 * noise(Xb, Yb, ZZ, .035 * W, 22)
            f = None
            for i in range(N):
                d = self.plate(*[q[None] for q in L[i]], z)
                f = d if f is None else smin(f, d, float(.14 * self.h[i].mean() + .001))
                for (j, cx, cy, cz, cr, sq) in cut:
                    if j == i:
                        q = np.sqrt((Xb - cx) ** 2 + (Yb - cy) ** 2 + ((ZZ - cz) * sq) ** 2)
                        rough = .55 * noise(Xb, Yb, ZZ, cr * .9, 23) + .13 * noise(Xb, Yb, ZZ * 2.5, cr * .22, 24)
                        f = np.maximum(f, cr * (1 + rough) - q)
            f = f + lump
            f = smax(f, (zb[None] - z), .0035)
            ft = self.trunk.dist(wx[None] + 0 * ZZ, wy[None] + 0 * ZZ, self.o[2] + ZZ, True)
            for (x, zt, d, r) in dr:                         # hug the wood
                t = np.clip((zt - ZZ) / d, 0, 1)
                q = np.sqrt((Xb - x - .012 * np.sin(ZZ * 60)) ** 2 + ((ft + .2 * r) * 1.15) ** 2 + (ZZ - (zt - t * d)) ** 2)
                f = smin(f, q - r * (1.05 - .55 * t + .30 * np.exp(-((t - .92) / .12) ** 2)), .045 * W + .006)
            for (x, zt, r) in nod:
                q = np.sqrt((Xb - x) ** 2 + (ft * 1.1) ** 2 + ((ZZ - zt) * .85) ** 2)
                f = smin(f, q - r * (1 + .3 * noise(Xb, Yb, ZZ, r, 25)), .03 * W + .004)
            for (bx, by, br) in self.under:                   # swelling where a stalk starts
                bz = float(self.zb_at(bx, by))
                t = np.clip((bz + .5 * br - ZZ) / (br * 5), 0, 1)
                q = np.hypot(Xb - bx, Yb - by) - br * (3.2 - 2.3 * t ** .5)
                q = np.maximum(q, bz - br * 4.5 - ZZ)
                q = np.maximum(q, ZZ - bz - .02)
                f = smin(f, q, .012)
            if self.twig is not None:
                (p0, p1, tr) = self.twig; p0 = np.array(p0); v = np.array(p1) - p0; ln = v @ v
                t = np.clip(((Xb - p0[0]) * v[0] + (Yb - p0[1]) * v[1] + (ZZ - p0[2]) * v[2]) / ln, 0, 1)
                q = np.sqrt((Xb - p0[0] - t * v[0]) ** 2 + (Yb - p0[1] - t * v[1]) ** 2 + (ZZ - p0[2] - t * v[2]) ** 2)
                f = smin(f, np.maximum(q - tr * 1.45, f - .012 - .012 * noise(Xb, Yb, ZZ, .03, 26)), .018)
            k = .030 + .050 * W
            far = f - (.045 + .035 * W) * (1 + .7 * noise(Xb, Yb, ZZ, .05, 27))
            # melt into the wood: flesh creeps out over the trunk and fades away
            f = smin(f, ft + .004 + .0045 * noise(Xb, Yb, ZZ, .03, 28) + .30 * np.maximum(f - .35 * k, 0), k)
            f = np.maximum(f, far)
            f = np.maximum(f, -.045 - ft)                      # stop 4.5 cm inside the wood
            out[a:a + B] = f
        out[[0, -1]] = 1; out[:, [0, -1]] = 1; out[:, :, [0, -1]] = 1
        v, F, _, _ = marching_cubes(out, 0, spacing=(h, h, h)); del out
        v = np.c_[v[:, 1] + xs[0], v[:, 2] + ys[0], v[:, 0] + zs[0]].astype(np.float32)
        from trunk import largest
        v, F = largest(v, F)
        v = self.skin(v, F, h)
        self.v, self.F = v, F.astype(np.int32)
        return self

    def zb_at(self, x, y):
        xs, ys, zb = self._zb
        i = np.clip(np.searchsorted(xs, x), 0, len(xs) - 1); j = np.clip(np.searchsorted(ys, y), 0, len(ys) - 1)
        return zb[i, j]

    def skin(self, v, F, h):
        """Fine crust: thin growth lines, wrinkles, cracks that run outward,
        pits and beetle holes. Pushes points a little along their normals."""
        W, age, rng = self.W, self.age, self.rng
        n = normals(v, F); x, y, z = v.T
        rho = np.hypot(x, y); phi = np.arctan2(x, y)
        best = np.full(len(v), 9., np.float32); E = np.zeros(len(v), np.float32); own = np.zeros(len(v), np.float32)
        for i in range(self.N):
            q = self.layer(i, rho, phi); e, zm = q[0], q[1]; d = np.abs(self.plate(*q, z))
            m = d < best; best[m] = d[m]; own[m] = i
            E[m] = (e + .9 * (zm - z))[m]                     # runs over the lip, top to bottom
        w = self.world(v); ft = self.trunk.dist(w[:, 0], w[:, 1], w[:, 2], True)
        out_ = step(.002, .012, ft); top = out_ * step(-.55, .05, n[:, 2])
        s = W ** .5
        arc = phi * W * .5
        d = .0013 * s * raw(arc / (.09 * W), E / (.011 * s) + own * 3.7, own * 1.3, 1) * top
        d += .0010 * s * raw(arc / (.05 * W), E / (.0052 * s) + own * 1.7, own * 2.3, 2) * top
        d += .0008 * s * fbm(x, y, z, .014 * s, 3, 31, .6) * top
        d -= (.0034 + .006 * age) * s * step(.050, 0, np.abs(raw(arc / (.075 * W) + .25 * noise(x, y, z, .03, 5), E / (.25 * W), own * .37, 3))) \
            * step(-.15, .35, noise(x, y, z, .12 * W, 32)) * top * (.25 + .75 * age)       # radial cracks
        # flaked crust: old skin gone in patches
        fl = noise(x, y, z, .085 * W, 33) + .5 * noise(x, y, z, .025 * W, 34)
        d -= .0022 * s * step(.42, .47, fl) * top * age
        idx = np.nonzero(top > .8)[0]
        if len(idx):
            c = v[rng.choice(idx, int(4 + 20 * age))]; r = rng.uniform(.0018, .0042, len(c)) * (.5 + s)
            dd, i = cKDTree(c).query(v, distance_upper_bound=.012)
            ok = np.isfinite(dd); q = np.zeros(len(v)); q[ok] = step(r[i[ok]] * 1.3, r[i[ok]] * .7, dd[ok])
            d -= .007 * (.4 + s) * q * age
        d *= 1 - .55 * step(self.N - 2.6, self.N - 1.2, own)             # the newest lip is still smooth
        # under side: slight unevenness only
        d += .0006 * s * noise(x, y, z, .02 * W, 35) * out_
        return (v + n * d[:, None]).astype(np.float32)


def normals(v, F):
    a, b, c = v[F[:, 0]], v[F[:, 1]], v[F[:, 2]]
    fn = np.cross(b - a, c - a); n = np.zeros((len(v), 3), np.float64)
    for k in range(3):
        for j in range(3):
            n[:, j] += np.bincount(F[:, k], fn[:, j], len(v))
    return (n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-20)).astype(np.float32)
