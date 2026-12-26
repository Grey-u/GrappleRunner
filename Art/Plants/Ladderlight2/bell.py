"""
bell.py  -  one great bell: bracket fungus on top, jellyfish at the rim.

HOW IT MOVES. Think of a line drawn from the crown down to the rim. All we do
to pose a bell is change how steeply that line slopes at each step. The line
never gets longer or shorter, so the bell folds, spreads and squeezes the way a
real jellyfish does (its skin barely stretches; it pleats instead).

    wake     0 = folded shut like an umbrella ... 1 = spread wide
    press    0..1  somebody landed: crown pushed in, rim thrown out and up
    squeeze  0..1  the muscle rings close: tall and narrow (a real bell's
             width roughly halves; see the notes in sculpt.py)

FROM CROWN TO RIM: ringed cracked wood -> leathery skin -> clear veined film.
UNDER IT: hub, frilled gills, then bands of muscle, then the clear rim.
"""
import numpy as np
from scipy.ndimage import map_coordinates, gaussian_filter1d
from scipy.spatial import cKDTree
from fields import noise, raw, fbm, step
from soft import *

WOOD_D, WOOD_M, WOOD_L = (.045, .034, .030), (.20, .165, .14), (.46, .40, .335)
SKIN, PLUM, PEARL = (.42, .20, .27), (.13, .020, .058), (.66, .53, .60)


class Bell:
    def __init__(self, R, seed, nlap=24, kind='side', core=.10, reach=None):
        """R: radius when spread. kind 'gap' = threaded on the cords between two
        trunk pieces, 'side' = grown out of the trunk. reach(phi): how far it may
        go in each direction before it meets the trunk."""
        self.__dict__.update(locals()); self.rng = np.random.default_rng(seed)
        r = self.rng; self.ph5 = r.uniform(0, TAU, 12)
        self.edges = np.r_[0, np.cumsum(np.exp(r.normal(0, .45, 13)) * np.linspace(1.5, .7, 13))]; self.edges *= .66 / self.edges[-1]
        self.nc = nlap // 2

    # ---- the pose --------------------------------------------------------
    def slope(self, S, P, wake, press, squeeze):
        p = self.ph5; d = np.radians
        wave = (np.sin(3 * P + p[0]) + .8 * np.sin(5 * P + p[1]) + .55 * np.sin(8 * P + p[2])) / 1.6
        big = np.sin(P + p[3]) + .7 * np.sin(2 * P + p[4])
        awake = 6 + 52 * S ** 1.4 - 36 * step(.80, 1, S) + 26 * step(.55, .95, S) * wave + 6 * S * big
        c = self.core; asleep = 10 + 74 * step(c * .55, c * 1.35, S) + 7 * step(.75, 1, S) + 2.5 * S * wave
        pressed = 3 - 25 * np.exp(-((S - .22) / .13) ** 2) + 30 * np.exp(-((S - .62) / .16) ** 2) - 34 * step(.74, 1, S) + 13 * step(.6, 1, S) * wave
        tight = 7 + 80 * step(.04, .60, S) - 34 * step(.88, 1, S) + 4 * S * wave
        a = asleep * (1 - wake) + awake * wake
        a = a * (1 - press) + pressed * press
        return d(a * (1 - squeeze) + tight * squeeze)

    def pose(self, ns, nph, wake=1., press=0., squeeze=0.):
        s = np.linspace(.012, 1, ns); ph = np.linspace(0, TAU, nph, endpoint=False); S, P = np.meshgrid(s, ph, indexing='ij')
        self.S, self.P, self.ns, self.nph = S, P, ns, nph; p = self.ph5
        wob = 1 + .06 * np.sin(2 * ph + p[5]) + .05 * np.sin(3 * ph + p[6]) + .025 * np.sin(7 * ph + p[7])
        L = self.R * 1.10 * wob
        if self.reach is not None:                      # stop where the trunk is
            lim = self.reach(ph) * 1.06 + .05; L = np.minimum(L, lim)
            L = gaussian_filter1d(L, nph / 60, mode='wrap')
        notch = np.abs(np.sin(self.nlap / 2 * ph)) ** .55     # scalloped edge: lappets
        cut = .085 * (1 - notch) * (1 + .5 * np.sin(5 * ph + p[8]))
        torn = np.zeros(nph)                            # old tears in the film
        for _ in range(3):
            q = np.abs((ph - self.rng_c(_, 0) * TAU + np.pi) % TAU - np.pi); torn = np.maximum(torn, .20 * self.rng_c(_, 1) * np.clip(1 - q / .06, 0, 1))
        sp = S * (1 - (cut + torn) * step(.74, 1, S)); self.L = L
        A = self.slope(S, P, wake, press, squeeze)
        ds = np.diff(np.concatenate([np.zeros((1, nph)), sp]), axis=0) * L
        r = np.cumsum(np.cos(A) * ds, 0); z = -np.cumsum(np.sin(A) * ds, 0)
        # skin that no longer fits round the smaller ring folds into pleats
        ex = np.clip((sp * L * .90) / (np.abs(r) + .02), 1, 4.5); lam = TAU * r / self.nc
        amp = np.minimum(lam / np.pi * np.sqrt(np.clip(ex - 1.06, 0, 4)), .34 * r) * step(.24, .5, S)
        fold = .5 + .5 * np.cos(self.nc * P + .5 * np.sin(2 * P + p[9])); fold = fold ** .8
        rr = r + amp * (fold if self.kind == 'gap' else fold - .4)
        C = np.stack([rr * np.cos(P), rr * np.sin(P), z], -1)
        # fine frill right at the edge
        N = self.normal(C); fr = step(.84, 1, S) * self.R * .020 * (np.sin(P * self.nlap * 2.5 + 3 * np.sin(4 * P)) + .7 * np.sin(P * self.nlap * 3 + p[1])) * (.4 + .6 * wake)
        self.C = C + N * fr[..., None]; self.N = self.normal(self.C)
        W = 1 - step(.0, .60, S)
        self.t = self.R * (.105 * W ** .8 * (1 - .25 * step(.12, 0, S)) + .018 * (1 - step(.35, .9, S))) + .0045
        return self

    def rng_c(self, i, j):
        return np.random.default_rng(self.seed * 31 + i * 7 + j).uniform()

    @staticmethod
    def normal(C):
        ds = np.gradient(C, axis=0); dp = np.roll(C, -1, 1) - np.roll(C, 1, 1)
        return unit(np.cross(ds, dp))

    # ---- patterns that ride on the skin ------------------------------------
    def veins(self, S, P):
        """Radial canals: 1 trunk line per sector that forks three times, plus a
        fine net between, plus the ring canal just inside the rim."""
        x, y = S * np.cos(P), S * np.sin(P); q = self.seed * 1.7
        u = (P / TAU * self.nc + .22 * noise(x, y, 0 * x + q, .35, 1) * step(.2, .8, S)) % 1 - .5
        o = [.25 * step(.40, .58, S), .125 * step(.58, .74, S), .062 * step(.74, .90, S)]
        d = np.full(S.shape, 9.)
        for a in (-1, 1):
            for b in (-1, 1):
                for c in (-1, 1):
                    d = np.minimum(d, np.abs(u - a * o[0] - b * o[1] - c * o[2]))
        d = d * TAU / self.nc * S * self.R; w = self.R * (.0085 - .0065 * S) + .0010
        v = np.exp(-(d / w) ** 2) * step(.10, .34, S)
        net = np.exp(-(noise(x, y, 0 * x + q, .085, 2) / .075) ** 2) * .50 * step(.46, .66, S)
        ring = np.exp(-((S - .905 - .01 * np.sin(self.nc * P)) / .0075) ** 2)
        return np.maximum(np.maximum(v, net), ring * .9), v

    def skins(self):
        """Top and underside points with colour and glow."""
        S, P, R = self.S, self.P, self.R; X, Y = S * np.cos(P) * R, S * np.sin(P) * R; q = self.seed * 2.3; Q = 0 * X + q
        n1, n2, n3 = noise(X, Y, Q, .55 * R, 1), noise(X, Y, Q, .16 * R, 2), noise(X, Y, Q, .045, 3)
        wood = 1 - step(.40, .66, S + .11 * n1 + .05 * n2); veil, main = self.veins(S, P)
        sr = np.clip(S + .035 * n1 + .014 * n2 + .006 * n3, 0, 1)
        g = np.interp(sr, self.edges, np.arange(len(self.edges))); x = g % 1; idx = np.floor(g).astype(int) % 13
        hard = np.random.default_rng(self.seed + 5).uniform(.5, 1.3, 13)[idx]
        lip = x ** .55 * (1 - step(.84, 1, x)) + .10 * np.sin(x * 19)
        crack = np.exp(-(raw(P * 7 / TAU * 6 + .5 * n2, S * 2.2, Q, 4) / .045) ** 2) * step(-.1, .4, noise(X, Y, Q, .22 * R, 6)) * step(.05, .15, S)
        crust = fbm(X, Y, Q, .045, 3, 11); scab = step(.28, .36, noise(X, Y, Q, .11, 12) + .4 * n3)
        pits = np.exp(-((raw(X / .05, Y / .05, Q, 3) - .95) / .22) ** 2)
        up = wood * (R * .026 * lip * hard + .010 * R * n2 + .0045 * crust - .013 * crack - .005 * scab - .008 * pits)
        up += (1 - wood) * (.0030 * R * veil + .0045 * R * main + .004 * n2) + .0016 * n3
        # pale warts over the canals, like a spotted jellyfish
        rg = np.random.default_rng(self.seed + 9); m = 330; a = np.sqrt(rg.uniform(.22, .92, m)) ; b = rg.uniform(0, TAU, m)
        dd, i = cKDTree(np.c_[a * np.cos(b), a * np.sin(b)] * R).query(np.c_[X.ravel(), Y.ravel()])
        wr = rg.uniform(.007, .017, m)[i] * R ** .5; wart = np.clip(1 - (dd / wr) ** 2, 0, 1).reshape(S.shape) * (1 - wood)
        up += .010 * R ** .5 * wart ** .6
        # colours
        band = np.random.default_rng(self.seed + 3).uniform(0, 1, 13)[idx]
        cw = mix(WOOD_D, WOOD_M, step(-.5, .7, .9 * band + .7 * n2 + .5 * crust - .3)); cw = mix(cw, WOOD_L, step(.52, .82, x) * (.35 + .5 * band))
        cw = mix(cw, (.052, .070, .046), step(.1, .7, n1 + .4 * n3) * .55); cw = cw * (1 - .75 * np.clip(crack + .4 * (x > .93) + .3 * pits, 0, 1))[..., None]
        sect = np.abs((P / TAU * self.nc + .5) % 1 - .5) * 2          # dark V marks between canals
        vm = step(.30, .72, sect + .25 * n2 - .45 * np.abs(S - .72) / .3) * step(.42, .60, S)
        cs = mix(SKIN, PEARL, step(.45, .85, S) * .8 + .2 * n2); cs = mix(cs, PLUM, vm * .88); cs = mix(cs, PLUM, .75 * step(.93, .985, S))
        cs = mix(cs, (.70, .66, .66), wart); ctop = mix(cs, cw, wood)
        thin = (1 - wood) * step(.44, .80, S); pulse = .30 + .70 * step(-.45, .55, noise(X, Y, Q, .20 * R, 15)); glow = (.62 * main * pulse * (1 - .45 * step(.7, 1, S)) + .13 * veil) * (1 - wood) + .10 * wart * (1 - wood) + .30 * wood * np.exp(-((x - .97) / .03) ** 2) * step(.25, .5, S)
        T = self.C + self.N * (self.t * .5 + up)[..., None]
        # underside: hub, gill floor, muscle rings, film
        musc = step(.60, .68, S) * (1 - step(.88, .93, S)); mr = np.sin((S + .004 * n2) * 330) * .5 + .5
        dn = .0045 * R * musc * mr ** .7 + .0035 * R * main * step(.5, .7, S) + .003 * n3 * (1 - thin)
        B = self.C - self.N * (self.t * .5 + dn)[..., None]
        cb = mix((.20, .055, .095), (.42, .24, .30), step(-.4, .6, n2)); cb = mix(cb, (.50, .30, .36), musc * mr * .7); cb = mix(cb, cs, step(.80, .92, S))
        self.B = B; self.T = T
        gb = (.5 * main + .15 * veil) * step(.62, .74, S) + .12 * musc * (1 - mr) + .22 * step(.62, .5, S) * step(.1, .3, S)
        return T, B, ctop, cb, thin, glow, gb, wood

    def body(self):
        T, B, ct, cb, thin, glow, gb, wood = self.skins()
        ring = np.concatenate([T, B[::-1]]); v, f = loops(ring); f = f[:, ::-1]
        wet = np.concatenate([.15 + .75 * (1 - wood), np.full(S_(B), .85)])
        p = part(v, f, ends(np.concatenate([ct, cb[::-1]])), ends(np.concatenate([thin, thin[::-1]])[..., None])[:, 0],
                 ends(np.concatenate([glow, gb[::-1]])[..., None])[:, 0], ends(wet[..., None])[:, 0])
        return p

    def at(self, M, s, ph):
        """Read a grid (points or normals) at any spot on the bell."""
        i = (np.asarray(s, float) - .012) / .988 * (self.ns - 1); j = (np.asarray(ph, float) % TAU) / TAU * self.nph
        i, j = np.broadcast_arrays(i, j); co = [np.clip(i, 0, self.ns - 1).ravel(), j.ravel()]
        pad = np.concatenate([M, M[:, :1]], 1)
        return np.stack([map_coordinates(pad[..., k], co, order=1, mode='nearest') for k in range(3)], -1).reshape(i.shape + (3,))

    def gills(self, wake, squeeze, q=1.):
        """Deep frilled blades: long, half and quarter length in turn."""
        rg = np.random.default_rng(self.seed + 21); n = int(64 + 26 * self.R); out = []
        na = int(46 / q ** .5); nv = 5 if q < 1.5 else 4
        for g in range(n):
            ph = (g + rg.uniform(-.25, .25)) / n * TAU; kind = (0, 2, 1, 2)[g % 4]
            s0 = (.13, .28, .42)[kind] + rg.uniform(-.02, .03); s1 = rg.uniform(.60, .68)
            if self.reach is not None and self.reach(np.array([ph]))[0] < self.R * .62:
                continue
            s = np.linspace(s0, s1, na); u = np.linspace(0, 1, na); P = ph + .05 * np.sin(u * 5 + g) * (1 - .5 * u)
            root = self.at(self.B, s, P); N = self.at(self.N, s, P); root = root + N * .010 * self.R
            dep = self.R * (.155, .115, .080)[kind] * np.sin(np.pi * np.clip(u * .90 + .07, 0, 1)) ** .6 * rg.uniform(.8, 1.15) * (.75 + .25 * wake)
            side = unit(np.cross(N, np.gradient(root, axis=0))); w = np.linspace(0, 1, nv)
            k = rg.uniform(5, 8); a = rg.uniform(0, TAU, 3)
            ruf = dep[:, None] * w ** 1.5 * (.26 * np.sin(k * TAU * u + a[0]) + .16 * np.sin(k * 2.3 * TAU * u + a[1]) + .20 * np.sin(4 * u + a[2]))[:, None]
            v, f, W, U = sheet(root, -N, side, dep, ruf, .0035 + .0035 * self.R, nv)
            c = mix(mix((.16, .035, .07), (.42, .22, .29), W), (.62, .52, .55), step(.75, 1, W) * .7)
            out.append(part(v, f, c, .55 * W, .03 + .42 * step(.80, 1, W) * (.4 + .6 * step(-.3, .5, raw(U * 6 + g, W, 0 * U, 2))), .8))
        return join(out)


def S_(B):
    return B.shape[:2]
