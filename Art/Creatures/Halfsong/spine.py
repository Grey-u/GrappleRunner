"""
spine.py  -  Halfsong's song bones
================================================================================
Real-looking vertebrae that stand up out of his back. They are graded like the bars of a xylophone: the tallest (lowest
note) sits behind the shoulders, the shortest (highest note) sits by the bell. Each one has its own joint, so it can be
knocked against its neighbour. This file holds the bone shape, where the bones sit, and the tune.
"""
import numpy as np
from sculpt_shared import march
A = np.asarray; Z = 6.0                                  # the clay tools like small things, so we sculpt at 1/6 size
NKEY = 38
def rows(y0, y1):
    """(y position, height) of every bone, from the shoulders (y0) to the bell (y1). Gaps shrink as the bones do."""
    h = np.linspace(2.15, .62, NKEY); gap = .34 + .40 * h; y = np.r_[0, np.cumsum(gap[:-1])]; return y0 - y * (y0 - y1) / y[-1], h
def _stick(p, a, b, ra, rb, flat=1.):
    a, b = A(a, float), A(b, float); q = p * (flat, 1, 1); a, b = a * (flat, 1, 1), b * (flat, 1, 1); t = np.clip(((q - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1); return (np.linalg.norm(q - a - t[:, None] * (b - a), axis=1) - ra - (rb - ra) * t) / flat ** .5
def _egg(p, c, r): q = (p - A(c)) / A(r); k = np.linalg.norm(q, axis=1); return (k - 1) * min(r)
def _join(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)
def _noise(p, f, s): r = np.random.default_rng(s); return sum(np.sin(p @ (f * (1.6 ** i) * (lambda d: d / np.linalg.norm(d))(r.normal(size=3))) + r.random() * 6.28) / 1.3 ** i for i in range(6)) / 3.2
def bone(seed):
    """One vertebra, about 1.6 tall. x = side to side, y = forwards, z = up."""
    r = np.random.default_rng(seed); j = lambda a: r.normal(0, a); lean = -.26 + j(.03)
    def clay(X):
        p = X * Z; m = np.c_[np.abs(p[:, 0]), p[:, 1:]]                                   # both sides at once
        d = _egg(p, (0, 0, .02), (.27, .34, .22)); d = _join(d, _stick(m, (.10, 0, .08), (.60, -.20, .10), .125, .070), .10); d = _join(d, _egg(m, (.63, -.21, .11), (.10, .13, .085)), .07)
        d = _join(d, _stick(m, (.13, .16, .12), (.20, .46, .27), .095, .055), .08); d = _join(d, _stick(m, (.10, -.16, .16), (.15, -.44, .27), .090, .055), .08)
        L = [(0, .03, .12, .27), (0, .02 + lean * .10, .45, .190), (0, lean * .38, .85, .150), (0, lean * .85, 1.25, .150), (0, lean * 1.25, 1.50, .165)]
        for a, b in zip(L[:-1], L[1:]): d = _join(d, _stick(p, a[:3], b[:3], a[3], b[3], 3.1), .10)
        d = _join(d, _egg(p, (0, lean * 1.28, 1.545), (.095, .215, .085)), .15)                # the fat rounded top that gets struck
        d = _join(d, _stick(m, (.050, lean * .1 + .05, .40), (.028, lean * .9 + .03, 1.38), .034, .020), .035)   # a raised edge where muscle used to hold on
        d = d + .012 * _noise(p, 7, seed) + .0035 * _noise(p, 34, seed + 5) + .0070 * np.abs(np.sin(p[:, 1] * 42 + 5 * _noise(p, 5, seed + 1))) * np.clip((p[:, 2] - .2) * 3, 0, 1) * np.clip((1.38 - p[:, 2]) * 6, 0, 1)   # wobble, and long fine grain
        c = r0.normal(size=(1, 3)) * 0; q = p * 9; k = np.linalg.norm(q - np.round(q) - .22 * np.sin(np.round(q) @ A([[12.9, 78.2, 37.7], [39.3, 11.1, 83.1], [73.1, 52.2, 9.1]])), axis=1); pit = np.clip(1 - k / .20, 0, 1) * (np.sin(np.round(q) @ A([127.1, 311.7, 74.7])) > .35) * np.clip(np.abs(p[:, 2] - .8) * 2.2 - .7, 0, 1); return (d + .014 * pit) / Z
    r0 = r; v, f = march(clay, A([-.80, -.75, -.30]) / Z, A([.80, .62, 1.75]) / Z, .0095 / Z); v = v * Z
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components; g = coo_matrix((np.ones(2 * len(f)), (f[:, :2].T.ravel(), f[:, 1:].T.ravel())), (len(v),) * 2); lab = connected_components(g, directed=False)[1]; ok = lab == np.bincount(lab).argmax(); ix = np.cumsum(ok) - 1; f = ix[f[ok[f].all(1)]]; v = v[ok]      # keep the bone, drop any crumbs
    fn = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]); nn = np.zeros_like(v); [np.add.at(nn, f[:, q], fn) for q in range(3)]; nn /= np.linalg.norm(nn, axis=1, keepdims=True) + 1e-12; nn *= np.sign((nn[v[:, 2] > 1.5] * A([0, 0, 1])).sum())
    e = np.r_[f[:, :2], f[:, 1:], f[:, ::2]]; n = len(v); s = np.zeros((n, 3)); c = np.zeros(n); np.add.at(s, e[:, 0], v[e[:, 1]]); np.add.at(s, e[:, 1], v[e[:, 0]]); np.add.at(c, e.ravel(), 1); hollow = ((s / c[:, None] - v) * nn).sum(1)
    for _ in range(4): q = np.zeros(n); np.add.at(q, e[:, 0], hollow[e[:, 1]]); np.add.at(q, e[:, 1], hollow[e[:, 0]]); hollow = q / c
    hollow = np.clip(hollow / (np.percentile(hollow, 97) + 1e-9), 0, 1)
    seeds = r.uniform([-.6, -.6, -.2], [.6, .5, 1.7], (26, 3)); from scipy.spatial import cKDTree; w = v + .05 * np.c_[_noise(v, 11, 3), _noise(v, 11, 4), _noise(v, 11, 5)]; dd = cKDTree(seeds).query(w, 2)[0]; crack = np.exp(-((dd[:, 1] - dd[:, 0]) / .013) ** 2) * (_noise(v, 3, seed + 9) > -.05)
    ivory = A([.66, .57, .41]); deep = A([.24, .15, .075]); base = np.clip(.75 - v[:, 2] * 1.1, 0, 1) * .45; stain = np.clip(.85 * hollow + base + .20 * _noise(v, 5, seed + 2) + .10 * _noise(v, 26, seed + 3), 0, 1)[:, None]; col = ivory * (1 - stain) + deep * stain; top = np.clip((v[:, 2] - 1.40) / .14, 0, 1)[:, None] * .45; col = col * (1 - top) + A([.80, .75, .64]) * top; k = crack[:, None]; return v, f, col * (1 - k) + A([.36, .20, .055]) * k
# ---- the tune: half a song. Numbers are bones counted from the shoulders (0 = lowest). It stops on a note that wants an answer.
BEAT = 7                                                    # film frames in half a beat (24 frames a second)
TUNE = [(5, 2), (8, 1), (7, 1), (8, 2), (10, 2),  (9, 1), (8, 1), (7, 2), (6, 2), (5, 1), (6, 1),  (7, 2), (8, 1), (10, 1), (12, 2), (11, 2),  (10, 1), (9, 1), (8, 2), (9, 4)]
LOW = [(0, 0), (4, 3), (8, 1), (12, 2), (16, 2), (20, 4), (24, 0), (28, 3)]        # (when, which low bone)
SEVEN = [0, 2, 3, 4, 6]; bar = lambda k: k // 5 * 7 + SEVEN[k % 5]        # the tune uses five of the seven notes
def score(start):
    """Every knock as (frame, bone, loudness), and every toll of the bell as a frame."""
    out = [(start + round(i * .9), i, .40 + .008 * i) for i in range(NKEY)]; t0 = start + 38; t = 0      # first a ripple runs down his whole back
    for k, l in TUNE: out.append((t0 + t * BEAT, bar(k), .95)); t += l
    out += [(t0 + w * BEAT, bar(k), .60) for w, k in LOW]; return sorted(out), [t0 + b * 8 * BEAT for b in range(4)] + [t0 + 32 * BEAT]
def voice(secs, rate, seed=2, low=58., high=96.):
    """His own voice: a deep call that slides up and sinks again, like a whale heard through a stone hall, with breath round it."""
    from scipy.signal import butter, sosfilt; n = int(secs * rate); t = np.arange(n) / rate; u = t / secs; r = np.random.default_rng(seed); f = low + (high - low) * np.sin(np.pi * np.clip(u * 1.15, 0, 1)) ** 1.4 - 10 * u; f = f * (1 + .012 * np.sin(6.2832 * 5.2 * t) * np.clip(u * 3, 0, 1)); ph = 6.2832 * np.cumsum(f) / rate; s = np.zeros(n)
    for h in range(1, 26): fr = f * h; s += np.sin(ph * h + .4 * np.sin(ph * .5) * (h < 6) + r.random() * 6.28) / h ** .85 * (.30 + 1.3 * np.exp(-((fr - 330) / 120) ** 2) + .9 * np.exp(-((fr - 820) / 190) ** 2) + .35 * np.exp(-((fr - 1500) / 300) ** 2))
    air = sosfilt(butter(2, [260, 1500], "bandpass", fs=rate, output="sos"), r.normal(0, 1, n)) * (.55 + .45 * np.sin(ph * .5)); hum = np.sin(ph * 1.5) * .35 + np.sin(ph * 3.007) * .22; env = np.clip(u / .10, 0, 1) ** 1.5 * np.clip((1 - u) / .30, 0, 1) ** 1.3; o = np.tanh((s * .42 + air * .55 + hum) * 1.1) * env; return o / np.abs(o).max()
def sound(path, first, last, start, rate=44100, calls=()):
    """Plays the score: struck bone bars, a deep bell, and the echo of a very large room."""
    from scipy.io import wavfile; from scipy.signal import fftconvolve; hits, tolls = score(start) if start < 10 ** 5 else ([], []); n = int((last - first) / 24 * rate) + 5 * rate; o = np.zeros((n, 2)); r = np.random.default_rng(4); step = [0, 2, 3, 5, 7, 9, 10]
    def put(s, fr, pan): i = int((fr - first) / 24 * rate); m = min(len(s), n - i); o[i:i + m, 0] += s[:m] * (1 - pan) ** .5; o[i:i + m, 1] += s[:m] * pan ** .5
    for fr, k, g in hits:
        f0 = 146.83 * 2 ** ((12 * (k // 7) + step[k % 7]) / 12); t = np.arange(int(1.6 * rate)) / rate; dec = 2.6 + f0 / 260; s = sum(a * np.sin(6.2832 * f0 * m * t) * np.exp(-t * dec * d) for m, a, d in ((1, 1, 1), (3.98, .32, 2.6), (9.3, .13, 6), (1.004, .35, .9)) if f0 * m < 18000); click = r.normal(0, 1, len(t)) * np.exp(-t * 420) * .30; hollow = np.sin(6.2832 * min(f0 * .5, 420) * t) * np.exp(-t * 32) * .35; put((s + click + hollow) * g * .30 * np.minimum(1, t / .0008), fr, .25 + .5 * k / NKEY)
    for fr in tolls: t = np.arange(int(5 * rate)) / rate; f0 = 146.83; s = sum(a * np.sin(6.2832 * f0 * m * t + i) * np.exp(-t * d) for i, (m, a, d) in enumerate(((.5, .7, .5), (1, 1, .8), (1.19, .5, 1.1), (1.503, .35, 1.5), (2, .55, 1.6), (2.51, .22, 2.6), (3.01, .2, 3.2), (4.1, .12, 5)))); put(s * .20 * np.minimum(1, t / .004), fr, .72)
    for f0, f1, g, lo, hi, sd in calls: put(voice((f1 - f0) / 24, rate, sd, lo, hi) * g, f0, .56)
    t = np.arange(int(3.2 * rate)) / rate; ir = r.normal(0, 1, (len(t), 2)) * np.exp(-t * 1.9)[:, None]; ir = np.stack([np.convolve(ir[:, c], np.ones(9) / 9, "same") for c in (0, 1)], 1); ir /= np.sqrt((ir ** 2).sum(0)); w = np.stack([fftconvolve(o[:, c], ir[:, c])[:n] for c in (0, 1)], 1); o = o + .42 * w; o = o / np.abs(o).max() * .89; wavfile.write(path, rate, (o * 32767).astype(np.int16)); return n / rate
if __name__ == "__main__":
    import bpy, sys, time; sys.path.insert(0, "."); import rigged; from rigged import mesh, material; bpy.ops.wm.read_factory_settings(use_empty=True); rigged.RIG = None; t = time.time(); m = material("Song bone", rough=.38, attr="Col"); v, f, c = bone(1); print(len(v), len(f), round(time.time() - t), "s"); S = bpy.context.scene
    y, h = rows(-1, -30); print(np.round(y[[0, 1, 2, -2, -1]], 2), h[[0, -1]])
    for i in range(3): mesh("b%d" % i, v * (1, 1, 1) + (0, -i * .72, 0), f, m, {}, c)
    mesh("side", v[:, [1, 0, 2]] * (-1, 1, 1) + (1.6, .3, 0), f, m, {}, c)
    S.render.engine = "CYCLES"; S.cycles.samples = 20; S.cycles.use_denoising = True; S.world = bpy.data.worlds.new("w"); S.world.use_nodes = True; S.world.node_tree.nodes["Background"].inputs[0].default_value = (.06, .07, .09, 1); from mathutils import Vector as V
    for at, e in (((3, 3, 4), 260), ((-4, 1, 3), 140), ((0, -5, 3), 160)): l = bpy.data.lights.new("l", "AREA"); l.energy = e; l.size = 1.5; q = bpy.data.objects.new("l", l); S.collection.objects.link(q); q.location = at; q.rotation_euler = (V((0, 0, .7)) - V(at)).to_track_quat("-Z", "Y").to_euler()
    cd = bpy.data.cameras.new("c"); cd.lens = 50; q = bpy.data.objects.new("c", cd); S.collection.objects.link(q); q.location = (3.2, 4.2, 1.9); q.rotation_euler = (V((.45, -.45, .70)) - q.location).to_track_quat("-Z", "Y").to_euler(); S.camera = q; S.render.resolution_x, S.render.resolution_y = 1100, 800; S.view_settings.look = "AgX - Medium High Contrast"; S.render.filepath = "/tmp/h4/bone.png"; bpy.ops.render.render(write_still=True)
