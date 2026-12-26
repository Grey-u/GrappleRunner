"""
LADDERLIGHT  -  stage 2 clay sculpt (shape only: no colour, no textures)

WHAT IT IS
    A fungus from the Baka rainforest (Central Africa) that turns a dead,
    standing tree into a spiral ladder. The player climbs and hooks the rungs.

WHAT REAL THINGS IT COPIES
    * Bracket fungi (Fomes, Ganoderma): woody shelves that add one new fat-lipped
      layer under the old ones every season, so you can count their years.
    * Gilled brackets (Lenzites, Trametes gibbosa): forking gills underneath.
    * Bonnet mushrooms (Mycena): little ribbed bells on thin bent stalks.
    * A dead beech/spruce "snag": twisted grain, drying splits, beetle holes,
      bark falling off in plates, a storm-snapped top.

THE ONE IDEA
    Shelves and bonnets are ONE body. The shelf is the old, strong, woody part.
    Each season its rim and the damp crotch above it push out bonnets, and the
    gills under the shelf run together into the foot of each bonnet stalk. In a
    later stage the bonnets glow, insects come, and the insects walk the spores
    one step further round and up - so the rungs climb in a spiral, oldest and
    most battered at the bottom, newest at the top.

HOW TO RUN IT  (needs Python with bpy, numpy, scipy, scikit-image)
    python3 sculpt.py build 2      quick, rough version  (bigger number = rougher)
    python3 sculpt.py build 1      full detail
    python3 sculpt.py check 1      counts triangles and looks for holes
    python3 sculpt.py picture whole 2     take one picture (see SHOTS below)
    Everything it makes goes in /tmp/plants/Ladderlight/ .

THE OTHER FILES
    fields.py = smooth random numbers and melting shapes together
    trunk.py  = the dead tree     shelf.py  = one shelf
    bonnet.py = one bonnet        look.py   = clay material, lights, camera
"""
import sys, os, glob
import numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import trunk as tk, shelf as sf, bonnet as bn
from fields import noise, raw

OUT = '/tmp/plants/Ladderlight/'

# Every rung, bottom to top. Angle round the trunk (degrees), height, width,
# how far it sticks out, how tall it is, number of yearly layers, age (0-1),
# dome (low = hoof shaped, high = flat fan), then anything special about it.
RUNGS = [
    (-62, .80, .92, .54, .19, 9, 1.0, .78, dict(slump=.05, twig=((.12, .38, -.11), (.30, .50, -.20), .0075))),
    (-6, 1.06, .74, .44, .38, 8, .95, .40, dict(split=(.35, .30, .16))),
    (42, 1.22, .78, .46, .17, 8, .90, .85, dict(lean=.10)),
    (90, 1.52, .68, .40, .42, 10, .88, .38, dict()),
    (138, 1.72, .66, .40, .16, 8, .80, .90, dict(split=(-.5, .24, .20))),
    (-174, 2.06, .62, .37, .33, 7, .78, .48, dict(lean=-.08)),
    (-126, 2.24, .64, .39, .22, 7, .74, .62, dict(twig=((.12, .27, -.08), (.30, .43, -.20), .007))),
    (-76, 2.50, .60, .37, .13, 6, .66, .95, dict(slump=.07)),
    (-26, 2.86, .52, .32, .30, 7, .60, .42, dict()),
    (22, 3.06, .54, .33, .12, 6, .54, .95, dict(split=(.1, .28, .22))),
    (68, 3.34, .46, .29, .26, 6, .50, .45, dict(lean=.08)),
    (114, 3.52, .45, .29, .11, 5, .42, .90, dict()),
    (162, 3.78, .40, .26, .18, 6, .36, .55, dict()),
    (-150, 3.98, .38, .25, .09, 4, .30, .95, dict(slump=.05)),
    (-101, 4.22, .35, .23, .17, 5, .25, .48, dict()),
    (-54, 4.38, .31, .21, .070, 3, .18, .90, dict(lean=.1)),
    (-6, 4.56, .25, .17, .080, 3, .10, .65, dict()),
    (42, 4.72, .17, .115, .045, 2, .05, .80, dict()),
    # neighbours that came up beside an older shelf and grew into it
    (-104, .66, .42, .29, .23, 5, .75, .45, dict(lean=-.12)),
    (64, 1.40, .32, .22, .13, 5, .60, .55, dict()),
    (-100, 2.40, .28, .21, .10, 4, .45, .75, dict(lean=.1)),
    (0, 2.72, .24, .17, .09, 3, .30, .60, dict()),
]
FLAPS = [(-40, 1.55, .10, .46, .085, 3, 1), (-62, 3.52, .085, .40, .060, 5, -1), (16, .95, .11, .52, .080, 8, 1),
         (-92, 1.30, .075, .34, .050, 12, -1), (-14, 3.95, .08, .36, .060, 14, 1), (60, 2.55, .09, .42, .07, 17, 1)]


def seal(v, f):
    """Close any pinhole the surface-maker left: find its rim, fan it shut."""
    f = np.asarray(f, np.int64); n = len(v); e = np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]]
    k = np.minimum(e[:, 0], e[:, 1]) * n + np.maximum(e[:, 0], e[:, 1])
    _, i, c = np.unique(k, return_index=True, return_counts=True); rim = e[i[c == 1]]
    nxt = {int(b): int(a) for a, b in rim}; new = []
    while nxt:
        a, b = nxt.popitem(); loop = [a, b]
        while loop[-1] in nxt:
            loop.append(nxt.pop(loop[-1]))
        loop = loop[:-1] if loop[-1] == loop[0] else loop
        new += [[loop[0], loop[j], loop[j + 1]] for j in range(1, len(loop) - 1)]
    return np.r_[f, np.array(new)] if new else f


def save(folder, name, v, f, kind):
    if name.startswith('rung'):
        f = seal(v, f)
    np.savez(f'{folder}/{name}.npz', v=v.astype(np.float32), f=f.astype(np.int32), kind=kind)


def twig(p0, p1, r, rng):
    """A dead twig the shelf grew round. Twigs are not smooth curves: they run
    straight, then kink at each bud scar, with a snapped side shoot or two."""
    p0, p1 = np.array(p0, float), np.array(p1, float); d = p1 - p0; L = np.linalg.norm(d)
    kn = np.r_[-.35, np.sort(rng.uniform(-.15, .95, 5)), 1.1]
    pts = p0 + np.outer(kn, d) + rng.normal(0, .075, (7, 3)) * L * np.r_[0, 1, 1, 1, 1, 1, 1][:, None]
    parts = []

    def shoot(pts, ks, r):
        u = np.linspace(ks[0], ks[-1], 80); path = np.stack([np.interp(u, ks, pts[:, k]) for k in range(3)], -1)
        t = (u - ks[0]) / (ks[-1] - ks[0]); rad = r * (1.1 - .45 * t)
        for k in ks[1:-1]:
            rad = rad * (1 + .38 * np.exp(-((u - k) / .016) ** 2))
        fl = 1 + rng.normal(0, .045, (80, 14)); th = np.linspace(0, 2 * np.pi, 14, endpoint=False)
        fl += .07 * np.cos(4 * th + 3 * np.sin(u[:, None] * 5))
        end = r * .8 * rng.uniform(-1, 1, 14)                       # jagged snapped end
        v, f, _, _ = bn.tube(path, rad, 14, fl); ax = path[-1] - path[-2]; ax /= np.linalg.norm(ax)
        v[79 * 14:80 * 14] += np.outer(end, ax); parts.append((v, f))
    shoot(pts, kn, r)
    for k in rng.choice([3, 4, 5], 2, replace=False):
        q = pts[k + 0]; a = pts[k + 1] - q; a = a / np.linalg.norm(a) + rng.normal(0, .55, 3); a /= np.linalg.norm(a)
        l = L * rng.uniform(.10, .30); m = q + a * l * .5 + rng.normal(0, .05, 3) * l
        shoot(np.array([q - a * .002, m, q + a * l]), np.array([0, .5, 1.]), r * .55)
    o = 0; V, F = [], []
    for v, f in parts:
        V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)


def splinters(tr, tv, rng, n=70):
    """Loose slivers of wood still standing in the break."""
    V, F, o = [], [], 0
    up = tv[(tv[:, 2] > tk.CUT + .25)]
    for p in up[rng.integers(0, len(up), n)]:
        L = rng.uniform(.05, .20); w = rng.uniform(.0025, .007); a = np.arctan2(p[1], p[0])
        out_ = np.array([np.cos(a), np.sin(a), 0]); u = np.linspace(0, 1, 12)
        path = p - [0, 0, .045] + np.outer(u, [0, 0, L]) + np.outer(u ** 2.2, out_ * rng.normal(.15, .25) * L + rng.normal(0, .12, 3) * L)
        th = np.linspace(0, 2 * np.pi, 6, endpoint=False); q = rng.uniform(0, 6)
        fl = np.tile(.35 + .65 * np.abs(np.cos(th + q)), (12, 1)) * (1 + rng.normal(0, .10, (12, 6)))
        rad = w * (1 - u ** 1.6 * .93) * (1 + .3 * np.sin(u * 11 + q))
        v, f, _, _ = bn.tube(path, rad, 6, fl); V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)


def fray(tr, rng, n=420):
    """Slivers of sapwood lifting off along split edges and torn sheets. Each
    stays rooted at one end and springs away from the trunk at the other."""
    du = np.abs(np.gradient(tr.R, axis=1)); du[tr.bark > .3] = 0
    du[:120] = 0; du[int(tk.CUT / tk.HT * tk.NZ) - 60:] = 0
    zz, uu = np.nonzero(du > np.quantile(du, .985)); V, F, o = [], [], 0
    for i in rng.integers(0, len(zz), n):
        z = zz[i] / (tk.NZ - 1) * tk.HT; t0 = uu[i] / tk.NU * 2 * np.pi - np.pi
        L = rng.uniform(.03, .15); sgn = rng.choice([-1, 1], p=[.35, .65]); w = rng.uniform(.0016, .0052)
        u = np.linspace(0, 1, 16); z1 = z + sgn * L * u; t = t0 + .20 * sgn * L * u + rng.normal(0, .05) * L * u ** 2
        r = np.maximum(tr.look(np.full(16, t0), np.full(16, z)), tr.look(t, z1, True)) - .004 * (1 - u) + L * rng.uniform(.03, .30) * u ** 2.2
        ax, ay = tk.axis(z1); p = np.stack([ax + r * np.cos(t), ay + r * np.sin(t), z1], -1)
        th = np.linspace(0, 2 * np.pi, 6, endpoint=False); q = rng.uniform(0, 6)
        fl = np.tile(.30 + .70 * np.abs(np.cos(th + q)), (16, 1)) * (1 + rng.normal(0, .12, (16, 6)))
        v, f, _, _ = bn.tube(p, w * (1 - .9 * u ** 1.8), 6, fl); V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F)


def plan_under(S, rng):
    """Choose where bonnets come out from under the rim."""
    W = S.W; n = int(round(2 + 6 * W * rng.uniform(.6, 1.2))); spots = []
    for ph in rng.permutation(np.linspace(-1.25, 1.25, n + 2))[:n]:
        ph += rng.normal(0, .08); r = float(S.tab(S.R[-1], np.array([ph]))[0])
        e = S.band * rng.uniform(1.5, 2.6)
        D = rng.uniform(.040, .092) * (.45 + .6 * W ** .5)
        spots.append((np.sin(ph) * (r - e), np.cos(ph) * (r - e), D * .058, ph, e, D))
    return spots


def rooted(S, tree, nm, b, d0):
    """Make sure a stalk starts INSIDE the shelf. Normally its foot is 1 cm deep.
    Where the rim is chipped or very thin that would miss, so there we move the
    foot onto the nearest real surface and sink it only 2 mm."""
    d0 = np.asarray(d0, float); foot = b - d0 / np.linalg.norm(d0) * .010
    i = tree.query(foot)[1]
    if (foot - S.v[i]) @ nm[i] < -.0005:
        return b, None
    i = tree.query(b)[1]
    return S.v[i].astype(float), S.v[i] - nm[i] * .002


def rung_bonnets(S, spots, rng):
    out = []; W = S.W; fresh = 1 - S.age
    nm = sf.normals(S.v, S.F); tree = cKDTree(S.v)
    for (x, y, br, ph, e, D) in spots:
        b = np.array([x, y, S.zb_at(x, y)]); o = np.array([np.sin(ph), np.cos(ph), 0]); z = np.array([0, 0, 1.])
        if rng.random() < .62:                            # reaches out past the rim, then turns up
            tip = b + o * (e + D * rng.uniform(.65, 1.1)) + z * rng.uniform(-.4, 1.1) * D + rng.normal(0, .15, 3) * D
            L = np.linalg.norm(tip - b) * 1.25; d0 = o * .9 - z * rng.uniform(.5, .9)
        else:                                             # hangs below, hooked upward
            L = D * rng.uniform(1.8, 2.8); tip = b + o * L * rng.uniform(.1, .5) - z * L * rng.uniform(.50, .75) + rng.normal(0, .12, 3) * D
            d0 = o * .3 - z + rng.normal(0, .2, 3)
        b, root = rooted(S, tree, nm, b, d0)
        out.append(bn.bonnet(b, d0, D, L, rng.uniform(.25, 1.0), rng, tip=tip, lean=o * .18, root=root))
    # clusters in the damp crotch above the shelf
    w = S.world(S.v); ft = S.trunk.dist(w[:, 0], w[:, 1], w[:, 2], True)
    ok = np.nonzero((nm[:, 2] > .25) & (ft > .012) & (ft < .022 + .09 * W) & (S.v[:, 2] > S.Zm[-1].mean()))[0]
    if len(ok):
        for _ in range(int(round(1 + 2.2 * W + rng.uniform(0, .8)))):
            c = S.v[rng.choice(ok)]; near = ok[np.linalg.norm(S.v[ok] - c, axis=1) < .030 + .045 * W]
            for k in range(int(rng.integers(2, 6))):
                i = rng.choice(near); b = S.v[i]; D = rng.uniform(.026, .080) * (.5 + .6 * W ** .5)
                L = D * rng.uniform(1.4, 2.9); fan = (b - c) / (np.linalg.norm(b - c) + 1e-6)
                tip = b + [fan[0] * .45 * L, .22 * L + abs(fan[1]) * .35 * L, .85 * L] + rng.normal(0, .08, 3) * L
                b, root = rooted(S, tree, nm, b, nm[i] * .7 + [0, .3, .3])
                out.append(bn.bonnet(b, nm[i] * .7 + [0, .3, .3], D, L, np.clip(rng.beta(2, 1.6) + .15 * fresh, .05, 1), rng, tip=tip, lean=[0, .16, 0], root=root))
    V, F, o = [], [], 0
    for v, f in out:
        V.append(v); F.append(f + o); o += len(v)
    return np.concatenate(V), np.concatenate(F), len(out)


def build(q, only=None):
    d = f'{OUT}parts{q:g}'; os.makedirs(d, exist_ok=True)
    T = tk.Trunk(OUT + 'trunk.npz'); nb = 0
    if only is None or 'wood' in only:
        v, f = T.side_mesh(.0023 * q); save(d, 'wood_side', v, f, 0)
        v, f = tk.largest(*T.top_mesh(.0038 * q ** .6)); save(d, 'wood_top', v, f, 0)
        v, f = splinters(T, v, np.random.default_rng(3)); save(d, 'wood_splinters', v, f, 0)
        v, f = fray(T, np.random.default_rng(4)); save(d, 'wood_fray', v, f, 0)
        for k, (deg, kz, a, kind) in enumerate(tk.KNOTS):
            if kind == 'stub':
                v, f = tk.stub_mesh(T, deg, kz, a, .17 + .03 * k % .1, .45, k + 3); save(d, f'wood_stub{k}', v, f, 0)
        for k, a in enumerate(FLAPS):
            v, f = tk.flap_mesh(T, a[0], a[1], a[2], a[3], a[4], a[5], a[6]); save(d, f'wood_flap{k}', v, f, 0)
    for k, (deg, z, W, P, H, N, age, dome, extra) in enumerate(RUNGS):
        if only is not None and k not in only:
            continue
        rng = np.random.default_rng(100 + k)
        S = sf.Shelf(T, deg, z, W, P, H, N, 40 + k, age, dome=dome, twist=rng.uniform(-7, 7), **extra)
        S.under = plan_under(S, rng)
        full = S.under; S.under = [u[:3] for u in full]
        S.build(max(.0013, W / 280) * q)
        save(d, f'rung{k:02d}', S.world(S.v), S.F[:, ::-1], 1)
        v, f, n = rung_bonnets(S, full, rng); nb += n
        save(d, f'bonnet{k:02d}', S.world(v), f[:, ::-1], 1)
        if S.twig:
            v, f = twig(*S.twig, rng)
            nm = sf.normals(S.v, S.F); dd, i = cKDTree(S.v).query(v)      # must be gripped by the shelf
            if ((v - S.v[i]) * nm[i]).sum(1).min() > -S.twig[2]:
                j = int(np.argmin(dd)); v = v + (S.v[i[j]] - v[j]) - nm[i[j]] * S.twig[2] * 1.6
            save(d, f'wood_twig{k}', S.world(v), f[:, ::-1], 0)
        print('rung', k, len(S.F), 'bonnets', n, flush=True)


SHOTS = {
    # the four board pictures
    'shelf': ((1.10, -2.45, 1.72), (.31, -.62, .90), 56, 900, 600, -70, 32, (.02, 1.9)),
    'under': ((.56, -1.70, 1.62), (.20, -.62, 2.44), 47, 900, 600, -48, -6, (1.9, 4.6)),
    'wood': ((1.45, -2.15, 1.85), (.12, -.20, 1.86), 60, 600, 800, 42, 32, (.9, 3.0)),
    'top': ((.25, -3.0, 5.75), (.10, 0, 5.22), 66, 600, 800, -62, 32, (4.2, 9)),
    'A': ((1.55, -2.75, 1.75), (.05, -.45, .62), 40, 900, 600, -62, 40, (0.02, 2.2)),
    'B': ((-.95, -2.35, .02), (-.05, -.55, .55), 40, 900, 600, -50, 12, (0.02, 1.6)),
    'C': ((-.7, -2.6, 2.9), (-.02, -.2, 3.0), 40, 900, 600, -62, 34, (1.8, 4.3)),
    'D': ((.3, -3.2, 5.6), (0, 0, 4.9), 38, 900, 600, -58, 34, (3.6, 9)),
    'back': ((-1.2, 11.6, 2.4), (.06, 0, 2.86), 67, 540, 1080, -58, 36, (-1, 9)),
    'whole': ((1.2, -11.6, 2.4), (.09, 0, 2.86), 67, 540, 1080, -58, 36, (-1, 9)),
}


def picture(name, q, scale=1., spp=20, path=None):
    import look
    cam, at, lens, w, h, side, up, band = SHOTS[name]
    s = look.scene(int(w * scale), int(h * scale), spp)
    mats = [look.clay('wood', (.37, .35, .325)), look.clay('fungus', (.44, .42, .385))]; n = 0
    for p in sorted(glob.glob(f'{OUT}parts{q:g}/*.npz')):
        a = np.load(p); v, f = a['v'], a['f']; z = v[:, 2]
        if z.max() < band[0] or z.min() > band[1]:
            continue
        if 'side' in p:
            keep = (z[f[:, 0]] > band[0]) & (z[f[:, 0]] < band[1]); f = f[keep]
        # leave out skin that faces away from both camera and sun (saves memory)
        c = v[f].mean(1); fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
        fn /= np.linalg.norm(fn, axis=1, keepdims=True) + 1e-20; vd = np.array(cam) - c; vd /= np.linalg.norm(vd, axis=1, keepdims=True)
        # ... and anything well outside the picture, or on the far side of the tree
        fw = np.array(at, float) - cam; dist = np.linalg.norm(fw); fw /= dist
        rt = np.cross(fw, [0, 0, 1.]); rt /= np.linalg.norm(rt); uu = np.cross(rt, fw); rel = c - np.array(cam); dz = rel @ fw
        lim = 18. / lens * 1.12
        lx, ly = (lim, lim * h / w) if w >= h else (lim * w / h, lim)
        inn = (np.abs(rel @ rt) < lx * dz + .1) & (np.abs(rel @ uu) < ly * dz + .1) & (dz < dist + .75)
        f, fn, vd = f[inn], fn[inn], vd[inn]; del rel
        f = f[((fn * vd).sum(1) > -.15) | (fn @ look.sun_dir(cam, at, side, up) > .0)]; del c, fn, vd
        if not len(f):
            continue
        used = np.unique(f); re = np.zeros(len(v), np.int32); re[used] = np.arange(len(used)); v, f = v[used], re[f]
        n += len(f); look.add(os.path.basename(p), v, f, mats[int(a['kind'])])
    if band[0] < 0:
        look.floor()
    look.camera(cam, at, lens); look.key_from(cam, at, side, up)
    look.shoot(path or f'{OUT}v_{name}.png'); print(name, n, 'triangles')


def check(q):
    tv = tf = te = 0
    for p in sorted(glob.glob(f'{OUT}parts{q:g}/*.npz')):
        a = np.load(p); f = a['f'].astype(np.int64); n = len(a['v'])
        e = np.sort(np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]], 1); k = e[:, 0] * n + e[:, 1]
        _, c = np.unique(k, return_counts=True); bad = int((c == 1).sum())
        a_, b_, c_ = (a['v'][f[:, k]].astype(float) for k in range(3))
        if np.einsum('ij,ij->i', a_, np.cross(b_, c_)).sum() < 0:
            print('  inside out:', os.path.basename(p))
        tv += n; tf += len(f); te += bad
        if bad or not np.isfinite(a['v']).all():
            print('  open edges in', os.path.basename(p), bad)
    print('vertices', tv, 'triangles', tf, 'open edges', te)


if __name__ == '__main__':
    job = sys.argv[1] if len(sys.argv) > 1 else 'build'
    if job == 'build':
        only = [int(x) if x.isdigit() else x for x in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
        build(float(sys.argv[2]) if len(sys.argv) > 2 else 1., only)
    elif job == 'picture':
        picture(sys.argv[2], float(sys.argv[3]), *(float(sys.argv[4]),) if len(sys.argv) > 4 else ())
    elif job == 'check':
        check(float(sys.argv[2]))
