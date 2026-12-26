"""
fields.py  -  small maths tools used by the Ladderlight sculpt.

"Noise" here means smooth random numbers: like a cloudy sky, near points get
near values. Nature is never perfectly even, so we use noise to push shapes
about. "SDF" (signed distance field) means: for every point in space, how far
is it from the surface? Negative = inside, positive = outside. Shapes written
that way can be melted together, which is how the fungus grows out of the wood
with no seam.
"""
import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates

N = 96                                       # size of the block of noise
_vol = {}


def _volume(seed):
    """A block of smooth random numbers that repeats with no visible join."""
    if seed not in _vol:
        if len(_vol) > 6:
            _vol.clear()
        a = np.random.default_rng(seed).normal(size=(N, N, N)).astype(np.float32)
        a = gaussian_filter(a, 2.0, mode='wrap')
        _vol[seed] = (a / a.std() * 0.5).astype(np.float32)
    return _vol[seed]


def raw(a, b, c, seed=0):
    """Look numbers up in the block. 1 unit of a, b or c = one lump of noise."""
    s = 6.0
    a, b, c = np.broadcast_arrays(a, b, c)
    co = np.stack([np.asarray(a, np.float32).ravel() * s,
                   np.asarray(b, np.float32).ravel() * s,
                   np.asarray(c, np.float32).ravel() * s])
    return map_coordinates(_volume(seed), co, order=1, mode='grid-wrap',
                           output=np.float32).reshape(a.shape)


def noise(x, y, z, size, seed=0):
    """Smooth noise in metres: `size` is how big one lump is."""
    o = (seed * 7.31) % 16
    return raw(x / size + o, y / size + o * 1.7, z / size + o * 2.3, seed % 5)


def fbm(x, y, z, size, octaves=3, seed=0, gain=0.5):
    """Big lumps + smaller lumps on top + smaller still, like real surfaces."""
    t, amp = 0, 1.0
    for i in range(octaves):
        t = t + amp * noise(x, y, z, size / 2.03 ** i, seed + i * 3)
        amp *= gain
    return t


def smin(a, b, k):
    """Melt two solids together; k is how wide the melted join is (metres)."""
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * h * k / 6.0


def smax(a, b, k):
    return -smin(-a, -b, k)


def step(e0, e1, x):
    """0 below e0, 1 above e1, a soft slope between."""
    t = np.clip((x - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)
