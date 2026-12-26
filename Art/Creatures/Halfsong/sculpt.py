"""
sculpt.py  -  STAGE 2: the clay body of Halfsong, the floor 10 boss
================================================================================
Parents: western gorilla (weight on the knuckles, high shoulders, short back legs, a tall bony crest
on the skull) + Nile monitor lizard (long flat skull, thick neck, long side-flattened tail, hooked claws).
The one idea: it had TWO necks. One still sings. The other ended long ago and healed into a bell, and the
end of the old backbone hangs inside it as the clapper.

HOW IT WORKS: the animal is one lump of digital clay. Each muscle says "how far is this spot from my
surface?", and neighbours melt into each other, so there are no joins, tubes or balls. The computer then
finds the skin of that lump. 1 unit here = 6.5 metres in the game (SCALE).
x = backwards from the chest, z = up, y = to the side (y above 0 is the bell neck's side).
"""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "LanternPangolin"))
import numpy as np
from sculpt_shared import melt, carve, Loft, lump, limb, bone, march, relax

SCALE = 6.5
A = np.array
def fold(n, amp, start=0., end=1., sharp=.5):
    """Skin folds: n rings along a neck, deepest underneath, fading out at both ends."""
    return lambda t, a: amp * np.abs(np.sin(np.pi * n * t + .5 * np.sin(2 * a + 5 * t))) ** sharp * np.clip((t - start) / .08, 0, 1) * np.clip((end - t) / .08, 0, 1) * (.45 + .55 * (1 - np.cos(a)) / 2)

# ---------------------------------------------------------------- the long shapes: backbone, tail, necks
SPINE = A([ # x, y, z, up, down, half width, squareness
 (.170, 0, .470, .050, .070, .080, 2.2), (.225, 0, .490, .095, .125, .140, 2.2), (.300, 0, .505, .132, .175, .196, 2.35), (.390, 0, .495, .134, .195, .200, 2.35), (.500, 0, .455, .115, .188, .180, 2.25),
 (.610, 0, .412, .100, .172, .170, 2.2), (.710, 0, .372, .092, .140, .150, 2.2), (.800, 0, .338, .084, .112, .122, 2.2), (.900, .004, .298, .074, .088, .090, 2.1), (1.02, .020, .248, .066, .072, .066, 2.0),
 (1.17, .062, .188, .060, .058, .048, 1.9), (1.34, .128, .130, .054, .048, .036, 1.9), (1.52, .188, .086, .047, .040, .027, 1.9), (1.70, .200, .060, .037, .033, .020, 1.9), (1.87, .150, .044, .026, .025, .014, 1.9), (2.00, .060, .034, .014, .015, .009, 2), (2.06, .000, .030, .005, .006, .004, 2)])
def ridge(t, a):
    """The backbone pushes up a row of knuckly bumps under the skin, biggest over the shoulders."""
    k = 27; big = np.interp(t, [0, .10, .20, .45, .75, 1], [0, .30, 1.0, .85, .6, .15]); return .034 * big * np.exp(-(a / .17) ** 2) * (.18 + .75 * np.abs(np.sin(np.pi * k * t)) ** .8)
SPINE[:, 2] += np.interp(SPINE[:, 0], [.17, .39, .61, .85], [.045, .045, .012, -.012])
spine = Loft(SPINE[:, :3], SPINE[:, 3:], (0, 0, 1), 3000)

NECK = A([(.360, -.050, .530, .130, .140, .125, 2), (.270, -.080, .592, .110, .120, .104, 2), (.165, -.112, .640, .088, .100, .082, 2), (.050, -.130, .660, .074, .086, .069, 2), (-.060, -.128, .640, .066, .076, .062, 2), (-.150, -.110, .600, .060, .066, .058, 2), (-.215, -.095, .566, .054, .056, .054, 2)])
NECK[:, 2] += .045
neck = Loft(NECK[:, :3], NECK[:, 3:], (0, 0, 1), 1200)
BELL = A([(.400, .060, .530, .130, .120, .115, 2), (.330, .092, .640, .108, .108, .098, 2), (.282, .120, .755, .088, .092, .080, 2), (.244, .142, .860, .077, .080, .071, 2), (.186, .160, .945, .076, .080, .073, 2), (.105, .170, .990, .090, .098, .088, 2), (.020, .174, .990, .122, .134, .120, 2), (-.050, .174, .966, .172, .186, .166, 2), (-.082, .173, .950, .212, .226, .204, 2)])
BELL[:, 2] += .045
bell = Loft(BELL[:, :3], BELL[:, 3:], (.8, 0, .6), 1400)
HOLE = A([(.215, .152, .915, .012, .012, .012, 2), (.160, .164, .966, .040, .042, .040, 2), (.100, .170, .990, .062, .068, .060, 2), (.018, .174, .990, .098, .108, .096, 2), (-.052, .174, .965, .150, .162, .144, 2), (-.090, .173, .946, .200, .212, .192, 2), (-.150, .172, .915, .290, .300, .280, 2)])
HOLE[:, 2] += .045
hole = Loft(HOLE[:, :3], HOLE[:, 3:], (.8, 0, .6), 1200)
def scar(t, a):
    """The bell is a healed wound: thick cords of scar run along it and gather at the lip, which is torn and uneven."""
    lip = np.clip((t - .60) / .40, 0, 1); cords = np.abs(np.sin(5.5 * a + 1.3 * np.sin(3 * a) + 2.2 * t)) ** 2.2; return fold(13, .0055, .05, .66)(t, a) + np.clip((t - .42) / .5, 0, 1) ** 1.2 * (.021 * cords + .006 * np.sin(11 * a + 9 * t)) + .018 * np.exp(-((t - .975) / .026) ** 2) * (1 + .5 * np.sin(4 * a + 1))
def inner(t, a):
    """Inside: rings like the inside of a windpipe."""
    return .0045 * np.abs(np.sin(np.pi * 15 * t)) ** .7
CLAP = A([(.215, .152, .950), (.150, .163, .992), (.085, .168, .990), (.035, .172, .962), (.002, .174, .915), (-.016, .175, .860), (-.024, .175, .800), (-.026, .175, .742)])   # the old backbone, hanging out of the wound

def within(X, c, r):
    """Only do the hard sums for points close to a detailed part. Everything else gets a safe short answer."""
    d = np.linalg.norm(X - A(c), axis=1) - r; return d < .05, d

# ---------------------------------------------------------------- the living head, in its own space: h forward from the back of the skull, u up, s sideways
HC, FWD = A([-.205, -.097, .613]), A([-1.0, .10, -.20]); FWD = FWD / np.linalg.norm(FWD); SIDE = np.cross((0, 0, 1), FWD); SIDE /= np.linalg.norm(SIDE); TOP = np.cross(FWD, SIDE); HR = np.stack([FWD, SIDE, TOP], 1)
JAW = np.radians(24)                                            # how wide the mouth is open: it is singing
def to_jaw(p): q = p - A([.050, 0, -.022]); c, s = np.cos(JAW), np.sin(JAW); return np.stack([q[:, 0] * c - q[:, 2] * s, q[:, 1], q[:, 0] * s + q[:, 2] * c], 1)
def from_jaw(q): c, s = np.cos(JAW), np.sin(JAW); return np.stack([q[:, 0] * c + q[:, 2] * s, q[:, 1], -q[:, 0] * s + q[:, 2] * c], 1) + A([.050, 0, -.022])
def head_out(p): return p @ HR.T + HC
skull = Loft([(-.060, 0, .000), (.000, 0, .012), (.070, 0, .016), (.140, 0, .010), (.210, 0, .002), (.275, 0, -.004), (.318, 0, -.008), (.332, 0, -.010)], [(.040, .050, .050, 2.2), (.056, .040, .066, 2.4), (.052, .032, .072, 2.5), (.038, .026, .058, 2.5), (.030, .021, .046, 2.5), (.026, .018, .039, 2.4), (.017, .013, .026, 2.2), (.005, .005, .008, 2)], (0, 0, 1), 700)
jaw = Loft([(-.040, 0, .000), (.020, 0, -.004), (.090, 0, -.004), (.160, 0, .000), (.225, 0, .002), (.262, 0, .004), (.274, 0, .005)], [(.020, .030, .046, 2.4), (.020, .034, .062, 2.5), (.015, .026, .056, 2.5), (.012, .019, .045, 2.5), (.011, .015, .035, 2.4), (.008, .010, .022, 2.2), (.003, .003, .006, 2)], (0, 0, 1), 600)
crest = Loft([(-.085, 0, .052), (-.045, 0, .098), (.010, 0, .110), (.062, 0, .088), (.110, 0, .054)], [(.012, .030, .014, 2), (.030, .060, .013, 1.6), (.036, .070, .014, 1.6), (.024, .046, .014, 1.6), (.006, .016, .014, 2)], (0, 0, 1), 400)
tongue = Loft([(.030, 0, .012), (.100, 0, .022), (.170, 0, .024), (.225, .004, .036), (.262, .008, .060)], [(.010, .010, .030, 2), (.011, .010, .026, 2.2), (.009, .008, .018, 2.2), (.007, .006, .011, 2), (.003, .003, .004, 2)], (0, 0, 1), 300)
EYE = A([.112, .0530, .030])
def head(X):
    p = (X - HC) @ HR; p[:, 1:2] = p[:, 1:2]; m = p.copy(); m[:, 1] = np.abs(m[:, 1]); d = skull.dist(m)
    d = melt(d, crest.dist(m), .040)                                                                    # the gorilla's bony crest: huge biting muscles hang off it
    d = melt(d, lump(m, (.010, .050, .014), (.8, 0, -.7), (.070, .034, .044)), .012)                       # those muscles, at the temple
    d = melt(d, lump(m, (.112, .042, .055), (1, .30, -.10), (.066, .020, .017)), .017)                      # heavy brow, right over the eye
    d = melt(d, lump(m, (.215, .020, .027), (1, -.12, -.06), (.080, .009, .007)), .012)                    # two ridges down the snout
    d = melt(d, lump(m, (.150, .046, -.004), (1, -.22, -.08), (.090, .014, .012)), .010)                   # upper lip
    d = melt(d, lump(m, (.292, .022, .012), (1, -.3, -.2), (.024, .013, .013)), .008); d = carve(d, lump(m, (.302, .031, .013), (1, .2, -.4), (.013, .006, .006)), .003)   # nostril
    d = carve(d, lump(m, EYE + (0, .010, 0), (1, 0, 0), (.0175, .018, .0135)), .006)                       # eye socket
    for sg in (1, -1): d = melt(d, Loft([EYE + (.021 * c, .0035 - .006 * c * c, sg * .0125 * (1 - c * c)) for c in (-1, -.5, 0, .5, 1)], [(.0022, .0022, .0036, 2), (.0042, .0042, .0052, 2), (.0060, .0060, .0066, 2), (.0042, .0042, .0052, 2), (.0022, .0022, .0036, 2)], (0, 1, 0), 120).dist(m), .003)
    d = carve(d, lump(m, (.035, .078, -.004), (.2, 0, 1), (.016, .012, .010)), .006)                         # the lizard's open ear
    d = carve(d, lump(m, (.150, 0, -.036), (1, 0, -.06), (.150, .040, .022)), .010)                        # roof of the mouth
    q = to_jaw(m); j = jaw.dist(q); j = melt(j, lump(q, (.010, .046, .004), (1, 0, .1), (.055, .022, .034)), .02); j = carve(j, lump(q, (.135, 0, .020), (1, 0, .02), (.125, .040, .018)), .008)
    j = melt(j, lump(q, (.080, 0, -.036), (1, 0, .12), (.110, .040, .026)), .02); d = melt(d, j, .014)
    d = melt(d, lump(m, (.050, .050, -.030), (.5, -.1, -1), (.050, .010, .020), (0, 1, 0)), .010)            # skin stretched at the corner of the open mouth
    q2 = to_jaw(p); return melt(d, tongue.dist(q2), .006)

# ---------------------------------------------------------------- hands and feet
FINGERS = ((-.066, .0215, .006), (-.0225, .0250, -.012), (.0225, .0245, -.010), (.065, .0205, .008))      # side offset, thickness, how far forward
def hand(X, W, K):
    """A gorilla's hand: folded, so the middle bones of four fingers carry the weight. W = wrist, K = middle of the knuckle row."""
    d = bone(X, W, K + (.014, 0, .085), .052, .050); d = melt(d, lump(X, (W + K) / 2 + (-.004, 0, .042), (K + (0, 0, .07)) - W, (.078, .078, .038), (-1, 0, 0)), .022); g = None
    for dy, r, f in FINGERS:
        a = K + (f + .006, dy, .084); b = K + (f - .052, dy * 1.12, .050); c = K + (f - .034, dy * 1.14, r * .80); e = K + (f + .030, dy * 1.12, .022); q = limb(X, [a, b, c, e], [r * 1.12, r * 1.02, r * .95, r * .80], .006)
        q = melt(q, lump(X, a + (-.014, 0, .010), (0, .01, 1), (.030, r * 1.02, r * 1.15), (-1, 0, 0)), .008); q = melt(q, lump(X, b + (-.004, 0, .002), (0, .01, 1), (.023, r * 1.08, r * 1.10), (-1, 0, 0)), .006); g = q if g is None else melt(g, q, .0035)      # two hard knuckles on every finger
    s = np.sign(W[1]); d = melt(d, g, .010); return melt(d, limb(X, [W + (.020, -s * .044, -.020), K + (.020, -s * .094, .082), K + (-.022, -s * .108, .052)], [.032, .024, .016], .012), .012)
def foot(X, H, D, s):
    """Lizard foot on a gorilla's leg: a heavy heel and five long, spread toes. H = ankle, D = which way the toes point."""
    D = A(D, float); D /= np.linalg.norm(D); S = np.cross((0, 0, 1), D); base = A([H[0], H[1], 0]); d = lump(X, base - D * .030 + (0, 0, .034), D, (.060, .046, .036)); d = melt(d, bone(X, H, base + D * .055 + (0, 0, .038), .048, .040), .03)
    for k, (an, L, r) in enumerate(((-.62, .110, .0165), (-.28, .150, .0185), (.02, .162, .0190), (.32, .140, .0180), (.95, .085, .0170))):
        v = D * np.cos(an * s) + S * np.sin(an * s); a = base + D * .045 + S * np.sin(an * s) * .035 + (0, 0, .034); d = melt(d, limb(X, [a, a + v * L * .48 + (0, 0, .008), a + v * L + (0, 0, -.015)], [r * 1.35, r * 1.05, r * .92], .012), .014)
    return d
TOES = ((-.62, .110, .0165), (-.28, .150, .0185), (.02, .162, .0190), (.32, .140, .0180), (.95, .085, .0170))
#            shoulder            elbow                wrist                knuckles        (one arm swung forward, one back: it is walking)
ARMS = {1: [A([.330, .205, .545]), A([.430, .300, .320]), A([.372, .280, .150]), A([.345, .276, 0])], -1: [A([.300, -.205, .545]), A([.330, -.306, .314]), A([.180, -.278, .158]), A([.130, -.268, 0])]}
LEGS = {1: [A([.780, .110, .330]), A([.660, .182, .205]), A([.735, .176, .080]), (-1, .22, 0)], -1: [A([.785, -.110, .330]), A([.735, -.186, .195]), A([.850, -.180, .085]), (-1, -.22, 0)]}
def arm(X, s):
    S, E, W, K = ARMS[s]; y = A([0, s, 0]); d = limb(X, [S, E, W], [.100, .066, .054], .04); ax = E - S; fa = W - E; k = .016
    for at, a, r in ((S + y * .052 + (0, 0, .000), ax, (.142, .068, .062)), (S + y * .030 + (-.058, 0, -.006), ax * (1, 1, 1.1), (.132, .054, .056)), (S + y * .030 + (.062, 0, .000), ax, (.130, .052, .056)),      # the shoulder cap has three heads
                     (S * .42 + E * .58 + (.052, s * .018, .008), ax, (.128, .046, .048)), (S * .46 + E * .54 + (.046, -s * .034, .004), ax, (.110, .032, .038)),                                                      # triceps, two of them
                     (S * .40 + E * .60 + (-.056, s * .004, 0), ax, (.108, .044, .046))):                                                                                                                 # biceps
        d = melt(d, lump(X, at, a, r), k)
    for t, o, a, r in ((.30, (-.030, s * .034, .006), fa, (.105, .036, .040)), (.36, (.012, s * .046, 0), fa, (.110, .026, .034)), (.32, (.036, -s * .006, 0), fa, (.100, .034, .032)), (.34, (-.006, -s * .040, 0), fa, (.098, .030, .036))): d = melt(d, lump(X, E * (1 - t) + W * t + o, a, r), k)   # forearm: four long muscles that run down into tendons
    d = melt(d, lump(X, E + (.040, s * .004, .012), (.2, 0, 1), (.040, .022, .024)), .010)                  # point of the elbow
    for dy in (-.026, 0, .026): d = melt(d, limb(X, [W * .75 + E * .25 + (-.034, dy, 0), W + (-.040, dy * 1.1, 0), K + (.004, dy * 1.9, .082)], [.006, .0085, .0075], .01), .008)   # tendons over the wrist
    return melt(d, hand(X, W, K), .014)
def leg(X, s):
    H, N, F, D = LEGS[s]; d = limb(X, [H, N, F], [.100, .064, .042], .035); th = N - H; sh = F - N; k = .013
    for at, a, r in ((H * .5 + N * .5 + (-.034, s * .030, .012), th, (.120, .046, .050)), (H * .5 + N * .5 + (.030, s * .034, .000), th, (.115, .044, .046)), (H * .45 + N * .55 + (0, -s * .036, -.01), th, (.105, .040, .046)), (N * .66 + F * .34 + (.036, s * .012, 0), sh, (.074, .032, .032)), (N * .66 + F * .34 + (.030, -s * .022, 0), sh, (.070, .028, .030)), (N * .60 + F * .40 + (-.020, s * .020, 0), sh, (.076, .022, .024))): d = melt(d, lump(X, at, a, r), k)
    d = melt(d, lump(X, N + (-.034, s * .004, .004), (.1, 0, 1), (.036, .032, .022)), .010); d = melt(d, limb(X, [N * .4 + F * .6 + (.034, 0, 0), F + (.044, 0, -.012), F + (.040, 0, -.045)], [.012, .012, .020], .01), .010)   # kneecap, and the cord above the heel
    return melt(d, foot(X, F, D, s), .016)

def body(X):
    x = X.copy(); d = spine.dist(x, ridge); m = x.copy(); m[:, 1] = np.abs(m[:, 1]); near = (x[:, 0] < 1.0); q = m[near]; e = d[near]
    e = melt(e, lump(q, (.345, .100, .622), (.75, .22, -.16), (.150, .066, .040)), .022)                      # the slab of muscle over the shoulder blades
    e = melt(e, lump(q, (.232, .092, .492), (.22, .80, .42), (.120, .080, .034), (-1, 0, 0)), .026)             # chest: two broad plates it beats on
    e = melt(e, lump(q, (.500, .150, .452), (1, -.10, -.50), (.190, .042, .085)), .022)                      # broad back muscle
    e = melt(e, lump(q, (.560, .030, .305), (1, 0, -.12), (.170, .130, .062)), .05)                          # heavy gut
    e = melt(e, lump(q, (.330, .060, .640), (.8, 0, -.30), (.170, .085, .045)), .035)
    for i in range(6): e = melt(e, lump(q, (.430 + i * .044, .166 - i * .005, .412 - i * .013), (.30, .30, 1), (.058, .013, .016), (0, 1, 0)), .010)   # ribs
    e = melt(e, lump(q, (.800, .085, .360), (1, .1, -.38), (.120, .055, .055)), .022); d[near] = e              # rump
    for s in (1, -1):
        n, far = within(x, (.32, s * .23, .30), .46); d[n] = melt(d[n], arm(x[n], s), .020); n, far = within(x, (.72, s * .16, .20), .34); d[n] = melt(d[n], leg(x[n], s), .022)
    d = melt(d, neck.dist(x, lambda t, a: fold(17, .0065, .12, .95)(t, a) + .004 * np.exp(-(a / .2) ** 2)), .060)
    n, far = within(x, (.03, -.125, .580), .27); y = x[n]; w = np.arctan2(y[:, 1] + .125, -(y[:, 2] - .66)); d[n] = melt(d[n], lump(y, (.020, -.126, .572), (1, .05, .10), (.175, .098, .100)) - .0100 * np.abs(np.sin(w * 8 + 14 * (y[:, 0] - .02) ** 2)) ** .7 * np.clip((.67 - y[:, 2]) / .06, 0, 1), .030)   # the song sac: a pleated pouch under the living throat, blown full of air
    n, far = within(x, HC + FWD * .13, .27); d[n] = melt(d[n], head(x[n]), .022)
    b = bell.dist(x, scar); d = melt(d, b, .060); n, far = within(x, (.02, .17, 1.01), .42); y = x[n]; h = hole.dist(y, inner); d[n] = carve(d[n], h, .010)
    return d

def folds(X):
    """Loose, heavy hide: long wrinkles that wander, plus a fine crackle. Stronger on the elbows, knees, armpits and throat."""
    p = X; w = p + .034 * np.sin(p[:, [1, 2, 0]] * 13 + 1.7) + .020 * np.sin(p[:, [2, 0, 1]] * 29 + .6) + .008 * np.sin(p[:, [1, 2, 0]] * 71 + 2.2); S = lambda a, b, c, k: np.sin(w @ A([a, b, c], float) + k)
    patch = np.clip(.55 + .75 * S(11, 7, -9, .4) * S(-6, 13, 8, 1.9), .05, 1.3); long = (1 - np.abs(S(40, 9, 33, 0))) * patch; cross = (1 - np.abs(S(-31, 17, 74, 1.1))) * np.clip(1.25 - patch, 0, 1.2); fine = S(250, 40, 0, 0) * S(-60, 230, 30, 1) * S(20, -50, 240, 2); bend = np.zeros(len(X))
    for c, r in [(ARMS[s][k], q) for s in (1, -1) for k, q in ((0, .20), (1, .15), (2, .10))] + [(LEGS[s][k], q) for s in (1, -1) for k, q in ((0, .18), (1, .13), (2, .10))] + [((.27, 0, .50), .20)]: bend = np.maximum(bend, np.exp(-(np.linalg.norm(X - A(c), axis=1) / r) ** 2))
    calm = np.clip((np.linalg.norm(X - (HC + FWD * .12), axis=1) - .10) / .14, .34, 1) * np.clip((np.linalg.norm(X - A([-.04, .174, 1.01]), axis=1) - .12) / .22, .25, 1); return calm * ((.0030 + .0075 * bend) * long ** 4 + (.0020 + .0045 * bend) * cross ** 4 - .0010 * fine)

def whole(step=.005):
    return march(lambda X: np.maximum(body(X) + folds(X), .0005 - X[:, 2]), A([-.62, -.46, -.02]), A([2.10, .46, 1.30]), step)

# ---------------------------------------------------------------- hard parts: horn, tooth and wet eye are separate pieces
def horn(P, w, rings=0, step=.0026, flat=1.0):
    P = np.asarray(P, float); w = np.asarray(w, float); L = Loft(P, np.stack([w, w * flat, w * .88, 2.1 + w * 0], 1), (0, 0, 1), 500); bump = (lambda t, a: .0022 * np.abs(np.sin(np.pi * rings * t)) * (1 - t)) if rings else None; pad = w.max() + .012; return march(lambda X: L.dist(X, bump), P.min(0) - pad, P.max(0) + pad, step, .6, 8)
def backbone():
    """The clapper: what is left of the old neck's spine, bare bone on dried cords. Every vertebra has a body, two wings and a spike, and the last three have grown into one heavy lump."""
    L = Loft(CLAP, np.full((len(CLAP), 4), .01), (0, 1, 0), 900); at = np.r_[np.linspace(.10, .80, 10), .865, .915, .965]; out = []
    def one(X, t, big):
        i = int(t * 899); p, T, side, back = L.P[i], L.T[i], L.N[i], L.B[i]; back = back if back[0] > 0 else -back; c = lump(X, p, T, A([.0165, .021, .020]) * big, side); c = carve(c, np.linalg.norm(X - p - T * .0215 * big, axis=1) - .010 * big, .004)
        for q in (1, -1): c = melt(c, limb(X, [p, p + side * q * .026 * big + T * .004, p + side * q * .046 * big + T * .013 * big], [.0095 * big, .0070 * big, .0050 * big], .005), .007)
        return melt(c, limb(X, [p, p + back * .026 * big, p + back * .050 * big + T * .016 * big], [.0100 * big, .0078 * big, .0042 * big], .005), .007)
    for k, t in enumerate(at[:10]): p = L.P[int(t * 899)]; g = 1.0 + .035 * k; out.append(march(lambda X: one(X, t, g), p - .075 * g, p + .075 * g, .0026, .6, 8))
    p = L.P[int(.915 * 899)]
    def lumpy(X):
        d = one(X, at[10], 1.55)
        for t, g in ((at[11], 1.75), (at[12], 1.50)): d = melt(d, one(X, t, g), .014)
        return d - .0016 * np.sin(X[:, 0] * 210) * np.sin(X[:, 1] * 190 + 1) * np.sin(X[:, 2] * 200)
    out.append(march(lumpy, p - .15, p + .15, .0030, .6, 8)); rng = np.random.default_rng(3)
    for k in range(4): a = k * 1.6 + .4; Q = [L.P[int(t * 899)] + (L.N[int(t * 899)] * np.cos(a + 5 * t) + L.B[int(t * 899)] * np.sin(a + 5 * t)) * .019 for t in np.linspace(.0, .93, 9)]; out.append(march(lambda X: limb(X, Q, [.0042] * 9, .004), np.min(Q, 0) - .02, np.max(Q, 0) + .02, .0024, .5, 8))
    return out

def hard_parts():
    out = {"Horn": [], "Tooth": [], "Eye": [], "Bone": backbone()}
    for s in (1, -1):
        out["Horn"].append(horn(head_out(A([(.018, s * .052, .058), (-.040, s * .078, .092), (-.112, s * .098, .110), (-.182, s * .092, .098), (-.235, s * .066, .110)])), [.023, .021, .017, .011, .002], 17, .0028))       # long ringed horns, swept back
        out["Horn"].append(horn(head_out(A([(.000, s * .070, .010), (-.040, s * .100, .012), (-.082, s * .118, .026)])), [.014, .010, .0015], 7))                                                           # short cheek horns
        S, E, W, K = ARMS[s]
        for dy, _, f in FINGERS: b = K + (f + .034, dy * 1.12, .024); out["Horn"].append(horn([b, b + (.034, 0, .010), b + (.062, 0, -.004), b + (.076, 0, -.024)], [.0125, .0115, .0075, .0012]))   # the claws fold up behind the knuckles
        H, N, F, D = LEGS[s]; D = A(D, float); D /= np.linalg.norm(D); Sd = np.cross((0, 0, 1), D)
        for an, L, r in TOES: v = D * np.cos(an * s) + Sd * np.sin(an * s); a = A([F[0], F[1], 0]) + D * .045 + Sd * np.sin(an * s) * .035 + (0, 0, .034) + v * (L - .004) + (0, 0, -.012); out["Horn"].append(horn([a, a + v * .030 + (0, 0, .008), a + v * .056 + (0, 0, -.004), a + v * .070 + (0, 0, -.020)], [.0130, .0120, .0075, .0012]))
        rng = np.random.default_rng(5 + s)
        for i in range(13):                                         # uneven lizard teeth, plus a gorilla's four great fangs
            h = .300 - .0180 * i + rng.normal(0, .0016); fang = i == 2; L = .052 if fang else (.011 + .010 * np.exp(-((i - 6) / 3.0) ** 2)) * rng.uniform(.75, 1.25); r = .0098 if fang else .0050 * rng.uniform(.9, 1.15); w = np.interp(h, [.06, .14, .21, .275, .318], [.055, .049, .039, .032, .019]) - .002; p = A([h, s * w, -.016 - .010 * (h < .2)]); out["Tooth"].append(horn(head_out(A([p + (0, 0, .010), p + (.001, s * .003, -L * .5), p + (-L * .28, s * .001, -L)])), [r, r * .82, .0006], 0, .0016))
            if i < 12: h = .246 - .0185 * i + rng.normal(0, .0016); fang = i == 1; L = .040 if fang else L * .85 if L < .04 else .014; r = .0085 if fang else .0046; w = np.interp(h, [.02, .09, .16, .225, .262], [.050, .046, .037, .028, .016]); p = A([h, s * w, .008]); out["Tooth"].append(horn(head_out(from_jaw(A([p + (0, 0, -.010), p + (.002, s * .004, L * .5), p + (-L * .22, s * .004, L)]))), [r, r * .82, .0006], 0, .0016))
        c = EYE * (1, s, 1) + (0, -s * .004, 0); a, b = np.meshgrid(np.linspace(0, np.pi, 40), np.linspace(0, 2 * np.pi, 80, endpoint=False), indexing="ij"); v = np.stack([np.sin(a) * np.cos(b), np.cos(a), np.sin(a) * np.sin(b)], -1).reshape(-1, 3) * .0168 + c; ix = np.arange(3200).reshape(40, 80); out["Eye"].append((head_out(v), np.stack([ix[:-1], ix[1:], np.roll(ix, -1, 1)[1:], np.roll(ix, -1, 1)[:-1]], -1).reshape(-1, 4)))
    return out
