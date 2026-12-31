"""
Reads the results of Scripts/VR_Speed_Test.bat. Milliseconds per frame: lower is better.
90 pictures a second needs every frame under 11.1 ms; 72 a second needs 13.9 ms.
Run from the project folder:  python Scripts/read_vr.py          (the last test)
                              python Scripts/read_vr.py a.csv    (one recording)
"""
import csv, sys, glob, os, re
def load(p):
    r = [x for x in csv.reader(open(p, errors="ignore"))]; out = {}
    for i, k in enumerate(r[0]):
        v = []
        for x in r[1:]:
            try: v.append(float(x[i]))
            except (ValueError, IndexError): pass
        if len(v) > 20: v.sort(); out[k] = (v[len(v) // 2], v[int(len(v) * .95)])
    return out
def show(name, c, steps):
    g = lambda k: c.get(k, (0, 0))
    print("%-150s\n    frame %5.1f (worst 5%%: %5.1f) = %3.0f a second | GPU %5.1f | draw %5.1f | game %4.1f | triangles %4.1f million" % (name[:150], *g("FrameTime"), 1000 / max(.1, g("FrameTime")[0]), g("GPUTime")[0], g("RenderThreadTime")[0], g("GameThreadTime")[0], g("RHI/PrimitivesDrawn")[0] / 1e6))
    if steps: print("    graphics card, by step: " + ", ".join("%s %.1f" % (k[4:], v[0]) for k, v in sorted(((k, v) for k, v in c.items() if k.startswith("GPU/")), key=lambda q: -q[1][0])[:22]))
if len(sys.argv) > 1:
    for p in sys.argv[1:]: show(os.path.basename(p), load(p), True)
else:
    sec = lambda h, m, s: int(h) * 3600 + int(m) * 60 + int(s); t = []
    for l in open("Saved/Tests/vr_tests.log"):
        m = re.match(r"TEST +(\d+):(\d+):(\d+)\S* (.*)", l)
        if m: t.append((sec(*m.groups()[:3]), m.group(4).strip()))
    f = sorted(glob.glob("Saved/Profiling/CSV/Profile*.csv")); f = [(sec(*re.search(r"_(\d\d)(\d\d)(\d\d)", x).groups()), x) for x in f[-40:]]
    for i, (a, name) in enumerate(t):
        end = t[i + 1][0] if i + 1 < len(t) else a + 400; mine = [x for s, x in f if a <= s < end]
        if mine: show(name, load(mine[-1]), i in (0, len(t) - 1))
        else: print(name, "-> no recording")
