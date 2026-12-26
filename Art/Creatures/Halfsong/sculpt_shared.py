"""The clay tools (melt, carve, Loft, lump, limb...) were written for the Lantern pangolin. This borrows them, so there is one copy to fix."""
import importlib.util, os, sys
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "LanternPangolin", "sculpt.py"); _s = importlib.util.spec_from_file_location("clay_tools", _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
melt, carve, Loft, lump, limb, bone, relax = _m.melt, _m.carve, _m.Loft, _m.lump, _m.limb, _m.bone, _m.relax
import numpy as np

def march(fn, lo, hi, step, soft=.8, block=14):
    """Find the surface quickly: test big blocks first and only look closely at the ones the skin passes through."""
    from skimage.measure import marching_cubes
    from scipy.ndimage import gaussian_filter
    n = np.ceil((np.asarray(hi) - lo) / step / block).astype(int) * block; D = np.full(n, .05, np.float32); ax = [lo[i] + np.arange(n[i]) * step for i in range(3)]; g = np.stack(np.meshgrid(*[np.arange(0, k, block) for k in n], indexing="ij"), -1).reshape(-1, 3); c = np.asarray(lo) + (g + block / 2) * step; d = fn(c); r = block * step * .87 * 1.45; todo = g[np.abs(d) < r + .012]
    for q, v in zip(g, d):
        if abs(v) >= r + .012 and v < 0: D[q[0]:q[0] + block, q[1]:q[1] + block, q[2]:q[2] + block] = -.05
    o = np.stack(np.meshgrid(*[np.arange(block)] * 3, indexing="ij"), -1).reshape(-1, 3)
    for i in range(0, len(todo), 60):
        t = todo[i:i + 60]; p = (t[:, None] + o[None]).reshape(-1, 3) * step + lo; v = fn(p).reshape(len(t), block, block, block)
        for q, w in zip(t, v): D[q[0]:q[0] + block, q[1]:q[1] + block, q[2]:q[2] + block] = w
    v, f, _, _ = marching_cubes(gaussian_filter(D, soft), 0, spacing=(step,) * 3); v = v + lo; return relax(v, f, 6), f

_lump = lump
def lump(X, at, axis, r, up=(0, 0, 1)):
    """The same stretched egg, but if it points straight up, 'up' for it is swapped to 'forwards' so the sums still work."""
    a = np.asarray(axis, float); u = np.asarray(up, float); return _lump(X, at, axis, r, (-1, 0, 0) if np.linalg.norm(np.cross(a, u)) < 1e-6 * np.linalg.norm(a) else up)
