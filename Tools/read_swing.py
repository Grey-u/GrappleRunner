"""
Reads recordings from Saved/Tests and says how the swinging went.
Run:  python Tools/read_swing.py recording.csv [another.csv ...]
A "hit" = touching rock in the air. "Hooks that hit" = you hit rock while still on that rope.
"""
import csv, sys
from statistics import median
for f in sys.argv[1:]:
    rows = [r for r in csv.DictReader(l for l in open(f) if not l.startswith("#"))]; cur, hk, last, hits, slow, falls, gs = {}, [], -9.0, 0, 0, 0, []
    for k, r in enumerate(rows):
        t, h, air, v = float(r["time_s"]), r["last_hit"] != "none", r["grounded"] == "0", float(r["speed_cms"]); d = float(r["frame_ms"]) / 1000
        if h and air:
            if t - last > .3: hits += 1
            last = t
        slow += d * (v < 300)
        if k:
            p = rows[k - 1]; falls += abs(float(r["z_cm"]) - float(p["z_cm"])) > 1500 or abs(float(r["x_cm"]) - float(p["x_cm"])) > 1500
            if d > 0 and (r["hookL"] == "1" or r["hookR"] == "1") and not h: gs.append((sum((float(r[c]) - float(p[c]) + (980 * d if c == "vz" else 0)) ** 2 for c in ("vx", "vy", "vz")) ** .5) / d / 980)
        for s in "LR":
            on = r["hook" + s] == "1"
            if on and s not in cur: cur[s] = [t, False]
            if on and h and air: cur[s][1] = True
            if not on and s in cur: c = cur.pop(s); hk.append((t - c[0], c[1]))
    T = float(rows[-1]["time_s"]); gs.sort(); xs = [float(r["x_cm"]) for r in rows]
    print("%s: %3.0f s | %3d hooks | hit rock on %3.0f%% of them | %4.1f rock hits a minute | nearly stopped %2.0f%% of the time | speed %4.1f m/s | falls %d | on the rope %.1f s | hardest pull (99%%) %.1f g" % (f.split("/")[-1], T, len(hk), 100 * sum(c[1] for c in hk) / max(1, len(hk)), hits / T * 60, 100 * slow / T, sum(float(r["speed_cms"]) for r in rows) / len(rows) / 100, falls, median(c[0] for c in hk) if hk else 0, gs[int(len(gs) * .99)] if gs else 0))
