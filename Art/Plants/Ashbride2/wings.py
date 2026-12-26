"""
wings.py  -  the four veil-wings of the Ashbride

WHAT THIS IS
  Two jobs:
  1. wingmap()  paints one flat wing as pictures made purely from maths: colour, holes,
     vein height, how much light passes through. No photo is used as a texture.
  2. wing()     bends that flat wing in 3D. One number, w, moves it:
     w = 0 asleep (rolled and crumpled into the cocoon), w = 1 awake (spread and lifted).

THE REAL THING IT COPIES
  The outline, the vein layout and the place of the window were traced by hand from a photo of a
  Cameroon specimen of Bunaea alcinoe, the cabbage tree emperor moth (Wikimedia Commons).
  The numbers below are pixel positions in that photo, turned into metres by MM.
  The long ragged tail on the hindwing is invented.

HOW TO READ IT
  Metres everywhere. On the flat wing, x runs from the shoulder to the wing tip and y runs
  across the wing, from the front edge (minus) to the back edge (plus).
"""
import numpy as np, cv2, os
from scipy.interpolate import splprep, splev, RegularGridInterpolator
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation, Slerp
from scipy.ndimage import distance_transform_edt, gaussian_filter, label
from shapes import *

D = np.pi / 180
MM = .00278          # metres per photo pixel: makes the forewing 1.85 m long
PX = .0015           # metres per pixel of the painted maps

FORE = dict(base=(575, 490), ax=(-.836, -.550),
  edge=[(575, 478), (520, 420), (455, 330), (390, 250), (320, 180), (250, 130), (170, 102), (100, 95), (40, 98), (4, 122), (8, 160), (46, 196), (88, 255), (110, 320), (126, 400), (138, 460), (158, 520), (190, 575), (240, 590), (290, 566), (350, 556), (430, 556), (500, 556), (552, 548), (578, 515)],
  outer=(9, 19),     # which of those points are the outer, burnt margin
  veins=[([(570, 484), (455, 345), (320, 193), (200, 118)], 5.0), ([(568, 488), (470, 385), (385, 300), (318, 252)], 6.0), ([(318, 252), (255, 178), (150, 104)], 3.2), ([(318, 252), (190, 158), (58, 99)], 3.2),
         ([(318, 252), (160, 180), (12, 126)], 3.4), ([(262, 262), (170, 232), (48, 190)], 3.0), ([(252, 305), (180, 290), (90, 262)], 3.0), ([(268, 352), (200, 350), (116, 335)], 3.0), ([(312, 385), (215, 415), (130, 420)], 3.4),
         ([(566, 496), (480, 470), (395, 425), (312, 385)], 5.5), ([(395, 425), (285, 478), (160, 510)], 3.2), ([(564, 505), (440, 525), (330, 545), (225, 585)], 4.0), ([(318, 252), (285, 240), (262, 262), (246, 288), (252, 305), (256, 330), (268, 352), (285, 375), (312, 385)], 2.6)],
  eye=(305, 312), er=52)
HIND = dict(base=(565, 578), ax=(-.80, .60),
  edge=[(565, 566), (470, 556), (380, 550), (290, 548), (225, 585), (180, 628), (178, 672), (208, 732), (255, 790), (292, 850), (300, 930), (306, 1010), (330, 1075), (362, 1040), (384, 960), (410, 890), (440, 846), (466, 800), (500, 740), (532, 682), (560, 625), (572, 596)],
  outer=(4, 17),
  veins=[([(560, 570), (400, 562), (228, 586)], 4.0), ([(560, 574), (450, 588), (375, 598)], 5.0), ([(375, 598), (290, 598), (180, 630)], 3.0), ([(310, 628), (250, 660), (186, 690)], 3.0), ([(312, 690), (268, 712), (222, 752)], 3.0),
         ([(345, 716), (305, 760), (268, 808)], 3.0), ([(560, 584), (480, 640), (420, 690), (382, 716)], 5.0), ([(382, 716), (330, 820), (312, 940), (322, 1050)], 4.0), ([(420, 690), (380, 830), (358, 1000)], 3.6), ([(562, 590), (490, 700), (425, 860)], 3.4),
         ([(564, 596), (530, 660), (480, 770)], 3.0), ([(375, 598), (335, 606), (310, 628), (300, 660), (312, 690), (345, 716), (382, 716)], 2.4)],
  eye=(358, 660), er=50)

SOOT, ASH, BONE = np.array([.022, .018, .017]), np.array([.30, .275, .262]), np.array([.60, .52, .43])
BLOOD, WINE = np.array([.105, .011, .014]), np.array([.046, .0075, .0095])

def flat(kind):
    """Turn photo pixels into flat-wing metres."""
    W = FORE if kind == 'fore' else HIND; a = np.array(W['ax']); a = a / np.hypot(*a); b = np.array([a[1], -a[0]])
    f = lambda p: ((np.atleast_2d(np.asarray(p, float)) - W['base']) @ np.stack([a, b], 1)) * MM
    return W, f

def wingmap(kind, seed, folder):
    """Paint one wing. Saves two pictures and returns the numbers the 3D part needs."""
    W, f = flat(kind); rng = np.random.default_rng(seed)
    E = f(W['edge']); tck, u = splprep(np.r_[E, E[:1]].T, s=1e-4, per=1); P = np.stack(splev(np.linspace(0, 1, 1500), tck), 1)
    lo, hi = P.min(0) - .05, P.max(0) + .05; w, h = np.ceil((hi - lo) / PX).astype(int); w += -w % 4; h += -h % 4
    X, Y = np.meshgrid(lo[0] + (np.arange(w) + .5) * PX, lo[1] + (np.arange(h) + .5) * PX); q = p3(X, Y)
    pix = lambda p: np.round((np.asarray(p) - lo) / PX * 16).astype(np.int32)          # 1/16 pixel steps
    m = np.zeros((h, w), np.uint8); cv2.fillPoly(m, [pix(P)], 1, shift=4); inside = distance_transform_edt(m) * PX
    o = P[(np.linspace(0, 1, 1500) > u[W['outer'][0]]) & (np.linspace(0, 1, 1500) < u[W['outer'][1]])]
    dout, io = cKDTree(o).query(np.stack([X.ravel(), Y.ravel()], 1)); dout = dout.reshape(h, w); along = (io / len(o)).reshape(h, w)      # distance to the burnt margin, and where along it
    # ---- veins: distance to the nearest big vein, each one tapering as it goes out
    big = np.zeros((h, w), np.float32); core = np.zeros((h, w), np.uint8)
    for pts, r in W['veins']:
        p = f(pts); t, _ = splprep(p.T, s=0, k=min(3, len(p) - 1)); c = np.stack(splev(np.linspace(0, 1, 160), t), 1); c += .004 * np.stack([noise(p3(c[:, 0] * 14, c[:, 1] * 14), seed + 3), noise(p3(c[:, 0] * 14, c[:, 1] * 14), seed + 4)], 1)
        r = r * .00135 * np.linspace(1, .42, 160)
        for i in range(159):
            cv2.line(core, pix(c[i]), pix(c[i + 1]), 1, 1, shift=4)
        d, i = cKDTree(c).query(np.stack([X.ravel(), Y.ravel()], 1), distance_upper_bound=.03); i = np.minimum(i, 159); big = np.maximum(big, np.where(np.isfinite(d), np.exp(-(np.minimum(d, 9) / r[i]) ** 2), 0).reshape(h, w).astype(np.float32))
    dv = distance_transform_edt(1 - core) * PX
    # ---- fine net: petals have thin parallel veins with cross-links, so stretch a cell pattern along the wing
    R = np.hypot(X, Y); T = np.arctan2(Y, X); wob = .018 * fbm(q * 7, seed + 6, 3)
    U, V = np.log(R + .25) * 9 + 11 * wob, (T + wob) * 21
    g = np.stack(np.meshgrid(np.arange(-19, 14), np.arange(-60, 61), indexing='ij'), -1).reshape(-1, 2) + rng.uniform(-.48, .48, (33 * 121, 2)); dd, _ = cKDTree(g).query(np.stack([U.ravel(), V.ravel()], 1), k=2)
    cell = (dd[:, 1] - dd[:, 0]).reshape(h, w); net = np.exp(-(cell / .075) ** 2)
    # ---- the eye-spot: a scorch mark, not an emblem. Everything is decided scale by scale (a scale is
    # one little shingle, 5 x 3.5 mm here), so the rings have the ragged, stepped edge of real moth markings.
    ec = f(W['eye'])[0]; er = W['er'] * MM; row = np.floor((X - ec[0]) / .0052 + 1.1 * noise(q * 20, seed + 7)); col = np.floor((Y - ec[1]) / .0036 + .5 * (row % 2)); hsh = np.abs(np.sin(row * 12.99 + col * 78.23 + seed) * 43758.5) % 1; tip = ((X - ec[0]) / .0052 + 1.1 * noise(q * 20, seed + 7)) % 1
    ex, ey = (X - ec[0]) / 1.35, (Y - ec[1]) * 1.05; a = np.arctan2(ey, ex); r0 = np.hypot(ex, ey) / er; lop = rng.uniform(0, 6.28)          # lop = the side the mark leans to
    rr = r0 * (1 + .30 * noise(q * 5.5, seed + 8) + .12 * noise(q * 15, seed + 9)) - .10 * np.cos(a - lop) * r0 + .16 * (hsh - .5)
    r2 = r0 + .20 * np.cos(a - lop) + .42 * noise(q * 9, seed + 31) + .16 * noise(q * 27, seed + 32); pane_edge = .50; window = smooth(pane_edge - r2, 0, .05); hole = (r2 < .17 + .10 * noise(q * 13, seed + 33)) & (net < .75) & (big < .5)          # smoky membrane, burnt right through in the middle
    ribs = np.clip(np.exp(-(cell / .10) ** 2) + .6 * smooth(noise(q * 34, seed + 34), .15, .5), 0, 1)
    # ---- what the fire took. Bigger number = burnt away. The veins hold out longest, then the net, then the skin.
    burn = 1.25 * np.exp(-dout / .055) + .60 * np.exp(-dout / .24) + .70 * fbm(q * 6.5, seed + 10, 4, .6) + .28 * noise(p3(along * 9, .3), seed + 11) * np.exp(-dout / .25)
    for _ in range(5 if kind == 'fore' else 4):                            # long rips running in from the margin, between two veins
        k = rng.integers(60, len(o) - 60); s0 = o[k]; d0 = -s0 / np.hypot(*s0); L = rng.uniform(.16, .42) * (1 if kind == 'fore' else .8); n0 = np.array([-d0[1], d0[0]])
        s = (X - s0[0]) * d0[0] + (Y - s0[1]) * d0[1]; c = (X - s0[0]) * n0[0] + (Y - s0[1]) * n0[1] + .022 * noise(p3(s * 9, k), seed + 12) + .006 * noise(p3(s * 50, k), seed + 13)
        wide = rng.uniform(.010, .030) * np.clip(1 - s / L, 0, 1) ** .8; burn += 2.2 * smooth(wide - np.abs(c), -.002, .002) * (s > -.05) * (s < L)
    keep = 1 - .9 * np.exp(-((rr) / 1.25) ** 6); burn = burn * keep - 1.1 * np.exp(-R / .16)
    skin = burn - .30 * smooth(.35 - cell, 0, .35) < .80 + .10 * noise(q * 70, seed + 14); lace = (burn < 1.62 + .3 * noise(q * 12, seed + 15)) & (net > .30); bones = (burn < 2.15) & (big > .25)
    pin = (noise(q * 55, seed + 16) > .55) & (burn > .55) & (big < .2); alive = ((skin & ~pin) | lace | bones) & (m > 0) & ~hole
    l, _ = label(alive); c0 = np.clip(((np.array([.10, .02]) - lo) / PX).astype(int), 0, None); alive = l == np.argmax(np.bincount(l.ravel())[1:]) + 1       # no floating confetti
    de = distance_transform_edt(alive) * PX                                                                                             # distance to the nearest burnt edge
    # ---- colour, following the bands of the real moth: blood root, pale zigzag, sooty field, pale line, ashy border
    streak = noise(p3(np.log(R + .1) * 5, T * 60), seed + 20) * .5 + noise(p3(np.log(R + .1) * 14, T * 150), seed + 21) * .5
    n1 = fbm(q * 5, seed + 22, 4); C = np.zeros((h, w, 3)) + SOOT * 1.3; mix = lambda C, c, a: C * (1 - a[..., None]) + np.asarray(c) * a[..., None]
    C = mix(C, WINE * 1.5, smooth(n1 + .5 * streak, -.35, .45) * .85); L0 = 1.95 if kind == 'fore' else 1.15
    C = mix(C, BLOOD * 1.1, smooth(1 - R / (.36 * L0) + .25 * n1, 0, .45) * .9)
    z1 = R - (.33 * L0 + .045 * np.sin(T * 17 + 1.3 * np.sin(T * 9)) + .02 * n1); C = mix(C, BONE * .9, np.exp(-(z1 / .013) ** 2) * (.75 + .5 * streak)); C = mix(C, SOOT, .8 * np.exp(-((z1 - .028) / .016) ** 2))
    pm = dout - (.235 if kind == 'fore' else .20) - .012 * np.sin(along * 60) - .02 * n1; C = mix(C, SOOT, .9 * np.exp(-((pm - .016) / .013) ** 2)); C = mix(C, BONE * [.70, .69, .70], np.where(pm < 0, np.exp(pm / .045), np.exp(-(pm / .006) ** 2)) * np.clip(.80 + .7 * streak, 0, 1))
    term = smooth(-pm, .03, .12); C = mix(C, ASH * (.62 + .5 * n1[..., None] + .25 * streak[..., None]), term * np.clip(.75 + .5 * streak, 0, 1)); C = mix(C, WINE * 1.3, term * smooth(np.sin(along * 95 + 3 * n1), .5, 1) * .6)
    cost = smooth(-Y - .02 * n1 - (.055 + .20 * np.sin(np.clip(X / 1.9, 0, 1) * np.pi)) + .035, 0, .06) if kind == 'fore' else 0 * X; C = mix(C, ASH * 1.35, cost * np.clip(.6 + .8 * streak, 0, 1))
    # rings of the eyespot
    sc_ = (.62 + .55 * tip) * (.75 + .5 * hsh); side = .5 + .5 * np.cos(a - lop)                                              # each scale is darker at its root; the pale ring fades to nothing on one side
    C = mix(C, SOOT * .9, smooth(1.42 - rr, 0, .25) * .85); C = mix(C, BONE * [.80, .76, .76] * sc_[..., None], np.exp(-((rr - 1.02) / .13) ** 2) * smooth(side + .5 * noise(q * 8, seed + 29), .25, .75) * (hsh > .22)); C = mix(C, ASH * sc_[..., None], np.exp(-((rr - 1.26) / .07) ** 2) * (hsh > .55) * .6)
    C = mix(C, BLOOD * 1.7 * sc_[..., None], np.exp(-((rr - .76) / .12) ** 2) * (1 - .75 * side) * (hsh > .15)); C = mix(C, SOOT * .5, smooth(pane_edge + .16 - r2, 0, .10)); C = mix(C, np.array([.21, .155, .155]) * (1 - .75 * ribs[..., None]) * (1 + .5 * n1[..., None]), window)
    # scales: millions of tiny shingles read as a fine directional grain; veins dark; edges charred with a thin ash rim
    grain = noise(p3(np.log(R + .1) * 70, T * 420), seed + 24); C = C * (1 + .30 * grain + .22 * noise(q * 330, seed + 25))[..., None] * (1 - .25 * window[..., None])
    C = mix(C, WINE * .6, big * .8 * term); C = mix(C, ASH * .9 + BLOOD * .5, big * .75 * (1 - term) * smooth(R / L0, .15, .4)); C = mix(C, SOOT * .7, net * .32); C = mix(C, SOOT * .4, smooth(.030 + .02 * n1 - de, 0, .028)); C = mix(C, ASH * 1.75, np.exp(-((de - .0022) / .0022) ** 2) * smooth(noise(q * 24, seed + 26), -.35, .2) * .75)
    dust = smooth(fbm(q * 9, seed + 27, 4, .65), .05, .55) * smooth(R / L0, .02, .5); C = mix(C, ASH * 1.15, dust * .34)
    tr = np.clip(.30 + .42 * smooth(n1, -.5, .5) + .15 * streak, .08, .85) * (1 - .85 * big) * (1 - .45 * net) * smooth(R, .05, .40) * (1 - .55 * term); tr = np.where(de < .012, tr * .35, tr); tr = tr * (1 - window) + window * .98
    glow = .55 * big * np.exp(-R / (.20 * L0))
    H = .0042 * big + .0011 * net + .0006 * grain * (1 - window) - .0012 * window
    os.makedirs(folder, exist_ok=True); n = f'{folder}/{kind}{seed}'; s8 = lambda c: (np.clip(np.where(c < .0031308, 12.92 * c, 1.055 * np.maximum(c, 1e-6) ** (1 / 2.4) - .055), 0, 1) * 255).astype(np.uint8)
    fl = lambda a: a[::-1]                                          # Blender counts picture rows from the bottom
    cv2.imwrite(n + '_col.png', fl(np.dstack([s8(C[..., ::-1]), (gaussian_filter(alive.astype(float), .6) * 255).astype(np.uint8)])))
    cv2.imwrite(n + '_data.png', fl(np.dstack([np.clip(H / .006 * .8 + .2, 0, 1), np.clip(glow, 0, 1), np.clip(tr, 0, 1)]) * 255).astype(np.uint8))        # stored as B, G, R = height, glow, see-through
    np.savez_compressed(n + '.npz', lo=lo, w=w, h=h, alive=alive, H=H.astype(np.float32), dv=dv.astype(np.float32), de=de.astype(np.float32), window=window.astype(np.float32), dout=dout.astype(np.float32), costa=E[:W['outer'][0] + 1], anal=E[W['outer'][1]:])
    return n

def side_(): return TW
TW = 1.              # +1 or -1: set by wing() so that both mirrored wings twist the same way round the bud

def frames_of(kind, x, w, yc, ya, trim=0.):
    """The skeleton of one RIGHT wing (the left one is this, mirrored). For every distance x
    out from the shoulder: where the wing's ruling line is, which way it faces, how tightly it is rolled."""
    n = len(x); dx = np.gradient(x); f = np.clip(x / x[-1], 0, 1)
    # ---- awake: arched up and out, tip drooping and curling forward
    if kind == 'fore': lam = curve([0, .25, .6, 1], [44, 37, 27, 7])(f) * D; sig = curve([0, .4, 1], [16, 6, -20])(f) * D; k1 = curve([0, .4, 1], [.5, .25, .8])(f); hinge1 = np.array([.13, .07, .12])
    else: lam = curve([0, .3, 1], [-8, -26, -44])(f) * D; sig = curve([0, .5, 1], [34, 22, 8])(f) * D; k1 = curve([0, .5, 1], [.9, .3, -.5])(f); hinge1 = np.array([.13, .13, -.02])
    t = np.stack([np.cos(lam) * np.cos(sig), np.sin(sig), np.sin(lam)], 1); d = np.array([-.25, .06 if kind == 'fore' else .16, -1.]); e1 = unit(d - t * (t @ d)[:, None]); e2 = np.cross(t, e1)
    R1 = np.stack([t, e1, e2], 2); T1 = t
    # ---- asleep: rolled round the bud. fore = upward point, hind = downward wrap
    if kind == 'fore':
        r = curve([0, .12, .30, .5, .70, .88, 1], [.292, .330, .336, .292, .204, .098, .026])(f) + trim; tw = 1.15 * f ** 1.3
        ph = np.pi - .030 + .075 * np.sin(f * 9) - np.abs(np.minimum(yc, 0)) / r; ph = ph + tw * TW; z = -.24 + .97 * x; s = -1
    else:
        r = curve([0, .2, .5, .8, 1], [.290, .318, .262, .165, .095])(f) + trim; ph = np.clip(np.pi + .12 - np.maximum(ya, 0) / r, 78 * D, 125 * D); z = .06 - .95 * x; s = 1
    ph = gaussian_filter(ph, 3, mode='nearest'); rad = np.stack([np.sin(ph), np.cos(ph), 0 * ph], 1); zz = np.maximum(z, 0); lean = np.stack([side_() * (.105 * zz ** 2.2 + .040 * np.sin(zz * 3.4)), -.085 * zz ** 2.4, z], 1); C0 = r[:, None] * rad + lean      # the bud nods to one side
    e1 = s * np.stack([np.cos(ph), -np.sin(ph), 0 * ph], 1); e2 = -rad; t0 = np.cross(e1, e2); R0 = np.stack([t0, e1, e2], 2); T0 = np.gradient(C0, axis=0) / dx[:, None]
    # ---- in between: turn smoothly from one to the other; the tip follows a little later than the shoulder
    ww = smooth(w * 1.35 - .35 * f, 0, 1); Rm = np.zeros((n, 3, 3)); L = np.zeros((n, 3))
    l0, l1 = np.einsum('nij,ni->nj', R0, T0), np.einsum('nij,ni->nj', R1, T1)
    for i in range(n): Rm[i] = Slerp([0, 1], Rotation.from_matrix(np.stack([R0[i], R1[i]])))(ww[i]).as_matrix()
    L = l0 * (1 - ww[:, None]) + l1 * ww[:, None]; T = np.einsum('nij,nj->ni', Rm, L)
    C = (C0[0] * (1 - w) + hinge1 * w) + np.r_[np.zeros((1, 3)), np.cumsum((T[1:] + T[:-1]) / 2 * np.diff(x)[:, None], 0)]
    return C, Rm, (1 / r) * (1 - ww) + k1 * ww, ww

def wing(kind, side, w, mapfile, h=.0065, seed=0, trim=0.):
    """Bend one painted wing in space. side = +1 right, -1 left. Returns a closed thin solid."""
    global TW; TW = side
    M = np.load(mapfile + '.npz'); lo = M['lo']; W, H = int(M['w']), int(M['h']); st = max(int(round(h / PX)), 1); j, i = np.arange(st // 2, H, st), np.arange(st // 2, W, st)
    x, y = lo[0] + (i + .5) * PX, lo[1] + (j + .5) * PX; X, Y = np.meshgrid(x, y); S = lambda a: a[np.ix_(j, i)]
    big = cv2.dilate(M['alive'].astype(np.uint8), np.ones((st + 2, st + 2), np.uint8)) > 0; g = S(big); ok = g[:-1, :-1] & g[1:, :-1] & g[:-1, 1:] & g[1:, 1:]
    lab, _ = label(ok); ok = lab == np.argmax(np.bincount(lab.ravel())[1:]) + 1
    # skeleton sampled along x, then read off for every point
    xs = np.linspace(min(x[0], -.05), x[-1], 110); cE, aE = M['costa'], M['anal']; so = np.argsort(aE[:, 0]); yc = np.interp(xs, cE[:, 0], cE[:, 1]); ya = np.interp(xs, aE[so, 0], aE[so, 1])
    C, Rm, kap, ww = frames_of(kind, xs, w, yc, ya, trim); ip = lambda A: np.stack([np.interp(X.ravel(), xs, A[:, c]) for c in range(A.shape[1])], 1)
    c = ip(C); F = ip(Rm.reshape(-1, 9)).reshape(-1, 3, 3); k = np.interp(X.ravel(), xs, kap); wv = np.interp(X.ravel(), xs, ww); yy = Y.ravel(); q = p3(X, Y).reshape(-1, 3)
    dv, dout, de = S(M['dv']).ravel(), S(M['dout']).ravel(), S(M['de']).ravel(); slack = np.minimum(dv, .06) / .06
    # awake shape: the skin sags between its veins, billows, and the burnt margin curls
    off = -wv * (.020 * slack ** 1.3 + .052 * noise(q * [1.5, 2.6, 1], seed + 1) * smooth(np.hypot(X, Y).ravel(), .15, .7) + .030 * noise(q * [4.2, 4.2, 1], seed + 2) * smooth(np.hypot(X, Y).ravel(), .3, .9))
    off += wv * .055 * np.exp(-dout / .05) * (noise(q * 5.5, seed + 3) + .25)
    # asleep shape: like the wings of a moth just out of the cocoon, crumpled in hard folds between the veins
    fold, _, _ = facets(q[:, 0], q[:, 1], .075, seed + 40, 1.5); f2, _, _ = facets(q[:, 0], q[:, 1], .030, seed + 41, 1.6); sl = 1 - wv
    off += sl * (.0200 * fold + .0085 * f2 - .026 * slack + .018 * ridged(q * [2.2, 11, 1], seed + 5, 2)) + .0022 * fold * wv
    y2 = yy * (1 - .06 * sl); a = y2 * k; kk = np.where(np.abs(k) < 1e-4, 1e-4, k); u, v = np.sin(a) / kk, (1 - np.cos(a)) / kk; nx, ny = np.sin(a), -np.cos(a)
    v = v + off * -ny; u = u - off * nx * 0 + off * nx * -1. * -1
    P = c + F[:, :, 1] * u[:, None] + F[:, :, 2] * v[:, None]; P[:, 0] *= side
    Q = grid_quads(len(j), len(i))[ok.ravel()]; Q = Q if side < 0 else Q[:, ::-1]; P, Q, uv, hh, ed = split_pinches(P, Q, np.stack([(q[:, 0] - lo[0]) / (W * PX), (q[:, 1] - lo[1]) / (H * PX)], 1), S(M['H']).ravel(), de)
    N = normals(P, Q); th = .0011 + .0016 * smooth(ed, 0, .02)
    V, Qs = shell(Q, P + N * (hh + th / 2)[:, None], P - N * (hh * .6 + th / 2)[:, None]); return V, Qs, np.r_[uv, uv]

def place(kind, side, w, mapfile, x, y, trim=0.):
    """Where does the flat point (x, y) end up? Used to root the fur on the wings."""
    global TW; TW = side
    M = np.load(mapfile + '.npz'); xs = np.linspace(min(M['lo'][0], -.05), M['lo'][0] + float(M['w']) * PX, 110); cE, aE = M['costa'], M['anal']; so = np.argsort(aE[:, 0])
    C, Rm, kap, ww = frames_of(kind, xs, w, np.interp(xs, cE[:, 0], cE[:, 1]), np.interp(xs, aE[so, 0], aE[so, 1]), trim); ip = lambda A: np.stack([np.interp(x, xs, A[:, c]) for c in range(A.shape[1])], 1)
    c, F, k = ip(C), ip(Rm.reshape(-1, 9)).reshape(-1, 3, 3), np.interp(x, xs, kap); a = y * k; kk = np.where(np.abs(k) < 1e-4, 1e-4, k); P = c + F[:, :, 1] * (np.sin(a) / kk)[:, None] + F[:, :, 2] * ((1 - np.cos(a)) / kk)[:, None]
    n = F[:, :, 1] * np.sin(a)[:, None] - F[:, :, 2] * np.cos(a)[:, None]; t = F[:, :, 0]; m = np.array([side, 1, 1]); return P * m, n * m, t * m
