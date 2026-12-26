"""
sculpt.py  -  STAGE 2: the clay body of the Lantern pangolin
================================================================================
Every number here was measured off a photo of a real giant pangolin (Natural History Museum
specimen, side view), then corrected for the camera's angle. Lengths are in metres.
u = how far back from the nose, z = height off the ground, y = out to the side.

HOW IT WORKS: the animal is one solid lump of digital clay. Each muscle is described as "how far is
this spot from the surface?", and neighbouring muscles melt into each other, so there are no joins,
no tubes and no balls. The computer then finds the skin of that lump.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.spatial import cKDTree

def melt(a, b, k):
    """Join two lumps with a soft fillet about k wide."""
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def carve(a, b, k):
    """Press lump b into lump a, with soft edges."""
    return -melt(-a, b, k)

# station: u, z, up, down, half-width, squareness (2 = oval, higher = boxier), flat belly
BODY = np.array([
 (.004, .281, .017, .016, .018, 2.4), (.016, .286, .030, .029, .029, 2.6), (.047, .309, .030, .031, .0295, 2.3), (.080, .340, .037, .045, .042, 2.3), (.115, .377, .044, .053, .053, 2.2),
 (.160, .414, .054, .058, .062, 2.1), (.215, .430, .076, .078, .088, 2.1), (.285, .417, .102, .108, .124, 2.15), (.355, .390, .122, .128, .148, 2.2), (.425, .350, .133, .134, .162, 2.2),
 (.490, .300, .139, .134, .170, 2.2), (.550, .240, .137, .126, .173, 2.25), (.602, .182, .122, .110, .170, 2.3), (.655, .132, .098, .092, .160, 2.4), (.715, .094, .074, .076, .147, 2.5),
 (.800, .066, .056, .058, .134, 2.6), (.920, .051, .045, .046, .118, 2.7), (1.05, .041, .037, .037, .099, 2.7), (1.18, .033, .029, .029, .077, 2.6), (1.30, .024, .020, .021, .050, 2.4), (1.375, .017, .011, .012, .024, 2.2), (1.395, .014, .004, .005, .009, 2.0)])

def lower_back(B):
    """Correction after laying the outline over the photo: how much (metres) the back stood too proud at each spot."""
    cut = np.interp(B[:, 0], [.285, .355, .425, .490, .550, .602, .655, .715, .800, .92], [0, .004, .020, .038, .056, .058, .046, .030, .012, 0]); T = np.gradient(B[:, :2], axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.c_[-T[:, 1], T[:, 0]]; B = B.copy(); B[:, :2] -= N * cut[:, None] / 2; B[:, 2] -= cut / 2; B[:, 3] -= cut / 2; return B
BODY = lower_back(BODY)

class Loft:
    """A long body part whose cross-section changes along its length."""
    def __init__(self, path, prof, up, n=2400):
        P = np.asarray(path, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, d[-1], n); self.P = CubicSpline(d, P, bc_type="natural")(t); self.Q = PchipInterpolator(d, np.asarray(prof, float))(t); self.t = t / d[-1]; self.L = d[-1]
        T = np.gradient(self.P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); N = np.zeros_like(T); u = np.asarray(up, float); N[0] = u - (u @ T[0]) * T[0]
        for i in range(1, n): N[i] = N[i - 1] / np.linalg.norm(N[i - 1]); N[i] -= (N[i] @ T[i]) * T[i]
        N /= np.linalg.norm(N, axis=1, keepdims=True); self.T, self.N, self.B = T, N, np.cross(T, N); self.tree = cKDTree(self.P)
    def local(self, X):
        _, i = self.tree.query(X, workers=2); d = X - self.P[i]; return i, (d * self.T[i]).sum(1), (d * self.N[i]).sum(1), (d * self.B[i]).sum(1)
    def dist(self, X, bump=None):
        i, a, n, b = self.local(X); up, dn, w, p = self.Q[i].T; r = np.where(n > 0, up, dn); q = (np.abs(n / r) ** p + np.abs(b / w) ** p) ** (1 / p); rho = np.hypot(n, b); size = np.where(q > 1e-6, rho / np.maximum(q, 1e-6), np.minimum(r, w)); d = rho - size; d = np.maximum(d * .85, 0) + np.minimum(d, 0); e = np.hypot(np.maximum(d, 0), a) + np.minimum(d, 0)
        return e if bump is None else e - bump(self.t[i], np.arctan2(b / w, n / r))

def lump(X, at, axis, r, up=(0, 0, 1)):
    """A muscle: a stretched egg. r = half-length along the axis, half-width, half-thickness."""
    a = np.asarray(axis, float); a /= np.linalg.norm(a); u = np.asarray(up, float); u = u - (u @ a) * a; u /= np.linalg.norm(u); s = np.cross(u, a); D = X - np.asarray(at, float); q = np.stack([D @ a / r[0], D @ s / r[1], D @ u / r[2]], 1); k = np.linalg.norm(q, axis=1); g = np.linalg.norm(q / np.asarray(r), axis=1); return k * (k - 1) / np.maximum(g, 1e-6)

def bone(X, a, b, ra, rb):
    """A straight piece of limb, thicker at one end. Limbs are several of these melted together, so elbows and knees never crease wrongly."""
    a, b = np.asarray(a, float), np.asarray(b, float); d = b - a; t = np.clip((X - a) @ d / (d @ d), 0, 1); t2 = t * t * (3 - 2 * t); return np.linalg.norm(X - a - t[:, None] * d, axis=1) - (ra + (rb - ra) * t2)

def limb(X, pts, rad, k=.02):
    d = bone(X, pts[0], pts[1], rad[0], rad[1])
    for i in range(1, len(pts) - 1): d = melt(d, bone(X, pts[i], pts[i + 1], rad[i], rad[i + 1]), k)
    return d

# ---------------------------------------------------------------- the animal, one half (y >= 0); the other half is a mirror
torso = Loft(np.c_[BODY[:, 0], BODY[:, 0] * 0, BODY[:, 1]], BODY[:, 2:], (0, 0, 1))
HIP, KNEE = np.array([.520, .098, .205]), np.array([.466, .140, .142])
SHO, ELB, WRI, KNU = np.array([.272, .098, .372]), np.array([.345, .138, .270]), np.array([.238, .128, .217]), np.array([.194, .122, .208])
CLAWS = [(-.026, .058, .0098), (.000, .080, .0122), (.026, .066, .0110)]          # side offset, length, thickness: the middle one is longest

EYE = np.array([.0790, .0385, .3580])

def body(X):
    x = X.copy(); x[:, 1] = np.abs(x[:, 1]); d = torso.dist(x)
    # ribcage, shoulder blade and rump push out from under the skin
    d = melt(d, lump(x, (.300, .092, .388), (.35, .1, -1), (.095, .052, .034), (0, 1, 0)), .045); d = melt(d, lump(x, (.520, .102, .200), (-.5, .15, -1), (.115, .080, .058), (0, 1, 0)), .055)
    d = melt(d, lump(x, (.625, .100, .098), (1, .12, -.45), (.110, .048, .046)), .05)                        # hip flowing into the tail root
    # hind leg: a short, heavy column, like an elephant's
    d = melt(d, limb(x, [HIP, KNEE, (.500, .148, .098), (.508, .150, .040)], [.080, .064, .050, .047], .03), .040)
    d = melt(d, lump(x, (.482, .158, .150), (-.25, .1, -1), (.075, .040, .056), (0, 1, 0)), .03)              # thigh muscle bulging over the knee
    d = melt(d, lump(x, (.530, .148, .080), (.15, 0, -1), (.060, .030, .022)), .02)                           # calf, running into the heel
    d = melt(d, lump(x, (.490, .152, .026), (-1, .05, -.10), (.066, .051, .031)), .024)                       # the broad pad of the foot
    for dy, L, w in ((-.037, -.006, .0125), (-.019, .008, .0135), (.001, .012, .0140), (.021, .006, .0130), (.039, -.010, .0115)): d = melt(d, lump(x, (.450 - L, .153 + dy, .019), (-1, dy * 3, -.10), (.026, w, .0165)), .0055)
    # front leg: shoulder, elbow back, thick forearm, small strong hand
    d = melt(d, limb(x, [SHO, ELB + (-.008, 0, .012)], [.062, .047]), .042)
    d = melt(d, limb(x, [ELB, (.295, .136, .240), WRI, KNU + (.012, 0, 0)], [.040, .047, .036, .030], .025), .022)
    d = melt(d, lump(x, (.312, .152, .258), (-1, -.05, -.42), (.070, .026, .034)), .02)                       # forearm muscle, for digging
    d = melt(d, lump(x, ELB + (.026, .002, .002), (.6, 0, .35), (.032, .023, .024)), .02)                     # point of the elbow
    d = melt(d, lump(x, KNU + (.022, 0, -.002), (-1, 0, -.25), (.050, .042, .024)), .018)                     # back of the hand
    for dy, L, r in CLAWS: d = melt(d, lump(x, KNU + (-.012, dy, -.005), (-1, dy * 3, -.42), (.034, r * 1.35, .0175)), .0055)
    for dy, u0 in ((-.043, .014), (.044, .016)): d = melt(d, lump(x, KNU + (u0, dy, -.012), (-1, dy * 5, -.5), (.023, .0098, .0115)), .005)
    # ---- head
    d = melt(d, lump(x, (.112, .030, .356), (1, .25, .55), (.046, .024, .030)), .020)                         # cheek and jaw muscle
    d = melt(d, lump(x, (.066, .000, .352), (1, 0, .95), (.060, .020, .016)), .016)                           # bridge of the nose
    d = melt(d, lump(x, (.021, .000, .2850), (1, 0, .75), (.030, .0350, .0315)), .012)                         # the fleshy, slightly swollen muzzle tip
    d = melt(d, lump(x, (.086, .031, .369), (1, .30, 1), (.024, .0095, .0125)), .008)                         # brow over the eye
    d = carve(d, lump(x, EYE + (0, .004, 0), (1, .2, .9), (.0098, .0095, .0070), (0, 1, 0)), .0025)          # eye socket
    lid = np.array([1, 0, 1.25]) / 1.6; across = np.array([-1.25, 0, 1]) / 1.6
    for sg, k in ((1, 1.0), (-1, .84)): P = [EYE + lid * c * .0118 + across * sg * h * .0112 * k + np.array([0, .0072 - .0058 * abs(c) ** 2, 0]) for c, h in ((-1, 0), (-.55, .80), (0, 1.0), (.55, .80), (1, 0))]; d = melt(d, Loft(P, [(.0024, .0024, .0030, 2), (.0040, .0040, .0044, 2), (.0046, .0046, .0050, 2), (.0040, .0040, .0044, 2), (.0024, .0024, .0030, 2)], (0, 1, 0), 120).dist(x), .0022)
    for sg, k in ((1, 1.0), (-1, .8)):                                                                        # the baggy fold round the lids
        P = [EYE + lid * c * .0175 + across * sg * h * .0175 * k + np.array([0, .0035 - .0085 * abs(c) ** 2, 0]) for c, h in ((-1, 0), (-.55, .80), (0, 1.0), (.55, .80), (1, 0))]; d = melt(d, Loft(P, [(.0014, .0014, .0030, 2), (.0022, .0022, .0042, 2), (.0026, .0026, .0046, 2), (.0022, .0022, .0042, 2), (.0014, .0014, .0030, 2)], (0, 1, 0), 120).dist(x), .0030)
    d = melt(d, lump(x, (.0030, .0190, .2900), (.3, .2, 1), (.0165, .0110, .0150)), .0050)                    # nostril wing
    d = carve(d, lump(x, (-.0035, .0225, .2870), (1, -.30, .25), (.0170, .0078, .0098)), .0022)                 # nostril
    m = Loft([(.006, 0, .2640), (.015, .017, .2655), (.033, .0270, .2760), (.050, .0320, .2900)], [(.0011, .0011, .0045, 2)] * 4, (0, 0, 1), 120).dist(x); d = carve(d, m, .0025)   # mouth line
    d = melt(d, lump(x, (.044, .000, .2740), (1, 0, .72), (.036, .0200, .0100)), .008)                        # small lower jaw
    ear = Loft([(.146, .0500, .428), (.151, .0555, .414), (.153, .0570, .398), (.150, .0540, .382), (.143, .0490, .372)], [(.0030, .0042, .0060, 2), (.0040, .0060, .0085, 2), (.0042, .0064, .0090, 2), (.0036, .0054, .0075, 2), (.0022, .0034, .0045, 2)], (-1, 0, .2), 160).dist(x); d = melt(d, ear, .0065)   # the ear is only a raised fold of skin ...
    d = carve(d, lump(x, (.1445, .0600, .4000), (.12, 0, 1), (.0210, .0062, .0030), (0, 1, 0)), .0032)          # ... with a slit in front of it
    return d

def skin_of(fn, lo, hi, step, soft=0):
    """March through a block of space and return the surface where fn = 0."""
    from skimage.measure import marching_cubes
    ax = [np.arange(a, b, step) for a, b in zip(lo, hi)]; D = np.empty([len(a) for a in ax], np.float32); yy, zz = np.meshgrid(ax[1], ax[2], indexing="ij")
    for i in range(0, len(ax[0]), 12): u = ax[0][i:i + 12]; D[i:i + 12] = fn(np.stack([np.repeat(u, yy.size), np.tile(yy.ravel(), len(u)), np.tile(zz.ravel(), len(u))], 1)).reshape(len(u), len(ax[1]), len(ax[2]))
    if soft: from scipy.ndimage import gaussian_filter; D = gaussian_filter(D, soft)
    v, f, _, _ = marching_cubes(D, 0, spacing=(step,) * 3); return v + lo, f

def relax(v, f, n=8):
    """Iron out the tiny steps the grid leaves behind, without shrinking the shape."""
    import scipy.sparse as sp
    e = np.unique(np.sort(np.r_[f[:, [0, 1]], f[:, [1, 2]], f[:, [2, 0]]], 1), axis=0); m = len(v); A = sp.coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), (m, m)).tocsr(); L = sp.diags(1 / np.maximum(np.asarray(A.sum(1)).ravel(), 1)) @ A
    for i in range(n): v = v + .50 * (L @ v - v); v = v - .53 * (L @ v - v)
    return v

def whole(step=.003):
    def fn(X):
        d = torso.dist(X); near = d < .24; out = np.where(near, 0, d).astype(np.float32); out[near] = body(X[near]); return np.maximum(out, .0005 - X[:, 2])
    v, f = skin_of(fn, (-.035, -.225, -.01), (1.42, .225, .55), step, 1.0); return relax(v, f), f

def hard_parts():
    """Claws, toenails and eyes: separate pieces, because horn and wet eye are different stuff from skin."""
    out = {"Claws": [], "Eyes": []}
    for sd in (1, -1):
        for dy, L, r in [(a, b, c) for a, b, c in CLAWS] + [(-.043, .034, .0068), (.044, .036, .0070)]:
            k = KNU + ((-.032, dy * 1.12, -.018) if L > .05 else (.000, dy * 1.15, -.024)); t = np.linspace(0, 1, 7); a = .95 + .95 * t; dv = np.stack([-np.cos(a), a * 0 + dy * 1.2 * (1 - t), -np.sin(a)], 1); P = k + np.r_[[[.012, 0, .004]], np.cumsum(dv * L / 6, 0)[:-1]]
            w = np.interp(t, [0, .25, .7, 1], [1, 1.02, .62, .10]) * r; p = Loft(P * (1, 1, 1), np.stack([w * 1.25, w * .95, w * .86, 2.25 + t * 0], 1), (0, 0, 1), 500); lo, hi = P.min(0) - .02, P.max(0) + .02; v, f = skin_of(lambda X: p.dist(X), lo, hi, .0011); v = relax(v, f, 4); v[:, 1] *= sd; out["Claws"].append((v, f if sd > 0 else f[:, ::-1]))
        for dy, L, w in ((-.037, -.006, .0125), (-.019, .008, .0135), (.001, .012, .0140), (.021, .006, .0130), (.039, -.010, .0115)):
            c = np.array([.429 - L, .153 + dy * 1.06, .0185]); fn = lambda X: np.maximum(np.maximum(lump(X, c, (-1, dy * 3, -.62), (.0215, w * .74, .0092)), .0012 - X[:, 2]), -lump(X, c + (-.004, 0, -.0125), (-1, dy * 3, -.62), (.024, w * .9, .0095))); v, f = skin_of(fn, c - .03, c + .03, .0011); v = relax(v, f, 4); v[:, 1] *= sd; out["Claws"].append((v, f if sd > 0 else f[:, ::-1]))
        e = EYE * (1, sd, 1) + (0, .0006 * sd, 0); v, f = skin_of(lambda X: np.linalg.norm(X - e, axis=1) - .0088, e - .012, e + .012, .0008); out["Eyes"].append((relax(v, f, 3), f))
    return out
