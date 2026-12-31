"""
Turns the recordings from Scripts/perf_test.py into a table: milliseconds per frame, lower is better.
VR needs the WHOLE frame under 11.1 ms (90 a second). game / draw / GPU work side by side, so the slowest one is the limit.
Run:  python Tools/read_perf.py      (from the project folder)
"""
import csv, os, gzip
from statistics import median
for line in open("Saved/Tests/perf.txt"):
    if "RESULT" not in line: continue
    name, f = line.strip().split("RESULT ")[1].split(" | "); p = os.path.join("Saved/Profiling/CSV", f)
    op = gzip.open if p.endswith("gz") else open
    r = [x for x in csv.reader(op(p, "rt", errors="ignore"))]; h = r[0]; col = {}
    for i, k in enumerate(h):
        v = []
        for x in r[1:]:
            try: v.append(float(x[i]))
            except (ValueError, IndexError): pass
        if len(v) > 20: col[k] = median(v)
    g = lambda *ks: next((col[k] for k in ks if k in col), -1)
    print("%-26s frame %5.1f | game %5.1f | draw %5.1f | RHI %5.1f | GPU %5.1f" % (name, g("FrameTime"), g("GameThreadTime"), g("RenderThreadTime"), g("RHIThreadTime"), g("GPUTime")))
