"""
chase_sounds.py  -  the sounds of a 46 metre dragon right behind you (1 Jan 2027)
================================================================================
Nothing here is recorded or borrowed: every sound is built from noise and sine waves.
HOW TO READ THIS FILE
  noise       = hiss, the raw material of breath, wind and breaking stone
  band(x,a,b) = keep only the part of a sound between a and b Hz (low numbers = deep). Big animals sound DEEP and SLOW.
  env         = the shape of the loudness over time: how fast it starts and how slowly it dies away
Run:  python3 chase_sounds.py <output folder>      (writes S_Halfsong_<Name>.wav, one channel, so the game can place it in space)
"""
import numpy as np, wave, sys
SR = 44100; R = np.random.default_rng(7); OUT = sys.argv[1].rstrip("/") + "/"
T = lambda s: np.arange(int(s * SR)) / SR
def band(x, a, b, soft=.25):
    f = np.fft.rfftfreq(len(x), 1 / SR); lf = np.log2(np.maximum(f, 1e-3)); up = 1 / (1 + np.exp(-(lf - np.log2(a)) / soft * 2)); dn = 1 / (1 + np.exp((lf - np.log2(b)) / soft * 2)); return np.fft.irfft(np.fft.rfft(x) * up * dn, len(x))
noise = lambda s: R.standard_normal(int(s * SR)); N = lambda x: x / (np.abs(x).max() + 1e-9)
def env(t, points): return np.interp(t, [p[0] for p in points], [p[1] for p in points]) ** 1.5
def save(name, x, peak=.9):
    x = np.tanh(N(x) * 1.25); x = N(x) * peak; k = int(.006 * SR); x[:k] *= np.linspace(0, 1, k); x[-k * 4:] *= np.linspace(1, 0, k * 4)
    w = wave.open(OUT + "S_Halfsong_%s.wav" % name, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes()); w.close(); print(name, "%.2f s" % (len(x) / SR))
def growl(t, hz):                                             # the throat: a deep buzz whose pitch wobbles a little
    ph = 2 * np.pi * np.cumsum(hz * (1 + .06 * band(R.standard_normal(len(t)), .8, 6) * 20)) / SR; return sum(np.sin(ph * k) / k ** .8 for k in range(1, 14))

t = T(1.9); e = env(t, [(0, 0), (.18, .8), (.5, 1), (1.1, .5), (1.9, 0)])                   # OUT: hot air from a throat you could stand in
rattle = .55 + .45 * np.clip(growl(t, 21.) / 3, -1, 1)
save("BreathOut", e * (N(band(noise(1.9), 90, 420)) * 1.0 * rattle + N(band(noise(1.9), 420, 1900)) * .38 + N(band(growl(t, 33.), 30, 260)) * .55))
t = T(1.2); e = env(t, [(0, 0), (.55, .75), (.95, 1), (1.2, 0)])                              # IN: thinner and rising
save("BreathIn", e * (N(band(noise(1.2), 260, 1100)) * .8 + N(band(noise(1.2), 900, 3000)) * .25 * (t / 1.2)), .6)
def stones(s, n, a, b, late):                                 # many little knocks, more at the start than at the end
    x = np.zeros(int(s * SR))
    for _ in range(n):
        p = int(min(.97, R.random() ** late) * s * SR); d = int(R.uniform(.012, .06) * SR); q = np.arange(d) / SR; f = np.exp(R.uniform(np.log(a), np.log(b))); k = (np.sin(2 * np.pi * f * q) + .9 * R.standard_normal(d)) * np.exp(-q / (.15 * d / SR)) * R.uniform(.2, 1) * (1 - p / len(x)) ** .6; m = min(d, len(x) - p); x[p:p + m] += k[:m]
    return N(x)
def thud(s, hz, drop, die): t = T(s); return np.sin(2 * np.pi * np.cumsum(hz * (1 + drop * np.exp(-t / .035))) / SR) * np.exp(-t / die)
t = T(1.0); save("Stomp", thud(1., 58, 1.6, .13) * .8 + N(band(noise(1.), 70, 700)) * np.exp(-t / .09) * 1.0 + N(band(noise(1.), 900, 5000)) * np.exp(-t / .018) * .3 + np.roll(stones(1., 40, 500, 2600, 1.6), int(.05 * SR)) * .22)
t = T(2.4); save("Land", thud(2.4, 46, 2.0, .34) * .75 + N(band(noise(2.4), 55, 600)) * np.exp(-t / .24) * 1.1 + N(band(noise(2.4), 700, 4500)) * np.exp(-t / .03) * .4 + np.roll(stones(2.4, 150, 260, 2600, 2.2), int(.07 * SR)) * .5)
t = T(1.1); save("Wingbeat", env(t, [(0, 0), (.22, 1), (.34, .6), (.7, .12), (1.1, 0)]) * (N(band(noise(1.1), 28, 170)) + .35 * N(band(noise(1.1), 170, 800)) * (.6 + .4 * np.sin(2 * np.pi * 23 * t))))
save("Rubble", stones(2.2, 120, 350, 3400, 1.3) + .35 * N(band(noise(2.2), 80, 500)) * np.exp(-T(2.2) / .7), .7)
t = T(.55); save("Snap", N(band(noise(.55), 1200, 6000)) * np.exp(-t / .008) + thud(.55, 120, .8, .05) * .9 + N(band(noise(.55), 250, 1200)) * np.exp(-t / .04) * .6)
