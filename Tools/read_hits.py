"""
Lists every time you touched rock in a recording: when, where, which model, how fast before and after.
Run:  python Tools/read_hits.py recording.csv
"""
import csv, sys
for name in sys.argv[1:]:
    print("==", name.split("/")[-1])
    r = list(csv.DictReader(l for l in open(name) if not l.startswith("#"))); f = lambda x, k: float(x[k]); last = -9; ev = []
    for i, x in enumerate(r):
        if x["last_hit"] != "none" and x["grounded"] == "0":           # touching something while in the air
            t = f(x, "time_s")
            if t - last > .3: ev.append([t, 0, x["last_hit"], x, r[max(0, i - 3)]])   # a new touch, not the same one carrying on
            last = t; ev[-1][1] = t - ev[-1][0]
    for t, d, n, x, p in ev: print("%6.1f s  for %.2f s  %-46s at (%4.0f,%4.0f,%4.0f) m  %4.1f -> %4.1f m/s  up/down %5.1f  ropes %s%s" % (t, d, n, f(x, "x_cm") / 100, f(x, "y_cm") / 100, f(x, "z_cm") / 100, f(p, "speed_cms") / 100, f(x, "speed_cms") / 100, f(p, "vz") / 100, x["hookL"], x["hookR"]))
