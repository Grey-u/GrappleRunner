"""
make_sound.py  -  TEMPORARY sound for "First Leap", made from filtered noise (no recordings, no licence)
========================================================================================================
Wind all through; footsteps as she runs; stone rumble as the Warden wakes; a zip as the cables fire;
one deep note under the title. Grey picks the real sounds: this only shows where they go.
Lines starting with # are notes. Times are in seconds.
Run:  python3 make_sound.py film.mp4 out.mp4
"""
import subprocess, sys, wave
import numpy as np
from scipy.signal import butter, sosfilt
R = 48000; g = np.random.default_rng(2); F = lambda f: f / 24
A, B, C, D, E, T = 0, F(56), F(94), F(150), F(180), F(222); END = F(270); n = int(END * R); t = np.arange(n) / R
def band(x, lo, hi): return sosfilt(butter(2, [lo, hi], "band", fs=R, output="sos"), x)
def env(*pts): return np.interp(t, *zip(*pts))
def slow(rate, s): r = np.random.default_rng(s); k = int(END * rate) + 3; return np.interp(t * rate, np.arange(k), r.uniform(0, 1, k))
out = np.zeros((n, 2))
for ch in (0, 1):                                                            # wind: low body plus a thin whistle that comes and goes, different in each ear
    w = np.random.default_rng(10 + ch).standard_normal(n); out[:, ch] += band(w, 90, 420) * (.35 + .5 * slow(1.3, 20 + ch)) * env((0, 0), (1, .55), (B, .6), (B + .3, .95), (C, .55), (E, .7), (E + .5, 1.5), (T, 1.3), (END, 0)) * .55
    out[:, ch] += band(w, 700, 1500) * slow(1.9, 30 + ch) ** 2 * env((0, .1), (B, .3), (C, .12), (E, .2), (E + .6, .7), (END, 0)) * .30
def hit(at, sig, pan=0.0):
    i = int(at * R); m = min(len(sig), n - i)
    if m > 0: out[i:i + m, 0] += sig[:m] * (1 - pan) ** .5; out[i:i + m, 1] += sig[:m] * (1 + pan) ** .5
u = np.arange(int(.16 * R)) / R; step = 21 / 30 / 1.05 / 2                   # half a run cycle of the motion capture = one footfall
for k, at in enumerate(np.arange(B + .1, C - .05, step)): hit(at, (band(g.standard_normal(len(u)), 60, 260) * 1.6 + band(g.standard_normal(len(u)), 1500, 5000) * .28) * np.exp(-u * 34) * .5, .15 * (-1) ** k)
low = band(g.standard_normal(n), 24, 95); grit = band(g.standard_normal(n), 250, 900) * (slow(17, 5) ** 4)                   # stone grinding
gate = env((0, 0), (C + .35, 0), (C + 1.2, 1), (D, .8), (D + .5, 1), (E - .05, .7), (E + .2, 0), (END, 0)); out += ((low * 1.5 + grit * 1.0) * gate * .55)[:, None]
v = np.arange(int(1.2 * R)) / R; hit(D + F(10), np.sin(2 * np.pi * (52 * v + 8 * np.exp(-v * 6))) * np.exp(-v * 3) * .55)     # the eyes light
z = np.arange(int(.55 * R)) / R; ph = np.cumsum(500 + 2600 * np.minimum(1, z / .4)) / R; fire = band(g.standard_normal(len(z)), 1200, 6000) * np.exp(-z * 7) * .5 + np.sin(2 * np.pi * ph) * np.exp(-z * 9) * .05 + band(g.standard_normal(len(z)), 80, 300) * np.exp(-z * 30) * 1.4
hit(E + F(16), fire, -.3); hit(E + F(17.5), fire * .9, .3)
d = np.arange(int((END - T) * R)) / R; hit(T, sum(np.sin(2 * np.pi * f * d) * a for f, a in ((55, .5), (82.4, .25), (110, .16), (164.8, .07))) * np.minimum(1, d * 5) * np.exp(-d * 1.1) * .5)
out = np.tanh(out * 1.1); out *= .82 / np.abs(out).max(); out[-int(.3 * R):] *= np.linspace(1, 0, int(.3 * R))[:, None]
with wave.open("/tmp/first_leap.wav", "wb") as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(R); f.writeframes((out * 32767).astype("<i2").tobytes())
if len(sys.argv) > 2: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", sys.argv[1], "-i", "/tmp/first_leap.wav", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", sys.argv[2]], check=True)
print("sound", round(END, 2), "s, loudest", round(float(np.abs(out).max()), 2))
