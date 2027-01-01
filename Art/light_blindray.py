"""
light_blindray.py  -  the Cenote blindray for the headset.
SK_Cenote_blindray has one still bone and two shapes, WaveA and WaveB. To swim, the game turns a dial: WaveA = cos(t), WaveB = -sin(t).
The Mask picture: red = roughness, green = nothing, blue = how strongly each spot glows when the heart beats. The game sets the brightness, so the beat can follow the player's own heart.
Run: python3 light_blindray.py <Cenote_blindray.blend> <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/CenoteBlindray")); import blindray as B
src, out = sys.argv[1], sys.argv[2].rstrip("/"); OUT = out + "/Cenote_blindray"; os.makedirs(OUT, exist_ok=True)
def gridparts(p, sizes, pick):
    """A piece made of many grids one after another: keep a few rows and sides of each. sizes = (rows, sides, closed round, number of end caps)"""
    V_, F_, o, n = [], [], 0, 0; N = vnorm(p.v, p.f)
    for r, m, closed, caps in sizes:
        ri, ci = pick(r, m); ci = list(ci); I = (np.array(ri)[:, None] * m + np.array(ci)[None]).ravel() + o; a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); F = F[:, ::-1] if (vnorm(p.v[I], F) * N[I]).sum() < 0 else F; V_.append(p.v[I]); F_.append(F + n); n += len(I); o += r * m + caps
    assert o == len(p.v), (o, len(p.v)); p.low = (np.concatenate(V_), np.concatenate(F_)); return p
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; r_ = ob["Blindray"]; r_.animation_data_clear(); r_.location = (0, 0, 0); r_.rotation_euler = (0, 0, 0)
for nm in ("Disc", "Tail", "Fringe"): ob[nm].data.shape_keys.animation_data_clear(); [setattr(k, "value", 0) for k in ob[nm].data.shape_keys.key_blocks]
bpy.context.view_layer.update(); d, t, fr = piece(ob["Disc"], 0, .3), piece(ob["Tail"], 0, .3), piece(ob["Fringe"], 0, .3); h = num(ob["Disc"], "Heart"); d.ex = np.c_[0 * h, np.clip(h / 1.3, 0, 1)]
# the disc: rings and spokes of its own grid, closer together over the body and at the edge. Seen from above and below, each side gets its own round patch in the picture
n, m = 360, 1700; ri = np.unique(np.r_[0, 22, 48, 76, 104, 132, 160, 190, 222, 255, 288, 318, 342, 359]); ci = np.arange(0, m, 34); k = n * m; I = (ri[:, None] * m + ci[None]).ravel(); a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); e = np.roll(q, -1, 1); F = np.stack([q[:-1], q[1:], e[1:], e[:-1]], -1).reshape(-1, 4); top, bot = d.v[I], d.v[I + k]; F = F if vnorm(top, F)[:, 2].mean() > 0 else F[:, ::-1]; l = q[-1]; c = a * b
rim = np.stack([l, l + c, np.roll(l, -1) + c, np.roll(l, -1)], -1); V_ = np.r_[top, bot]; rim = rim if (vnorm(V_, rim)[l] * V_[l] * (1, 1, 0)).sum() > 0 else rim[:, ::-1]; uv = np.r_[.335 + top[:, :2] * .325, np.c_[.835, .17] + bot[:, :2] * .155]
V2 = np.r_[V_, V_[l], V_[l + c]]; r2 = np.where(rim < c, rim - l[0] + 2 * c, rim - l[0] - c + 2 * c + b); u2 = np.r_[uv[l], uv[l] + .004 * (top[l, :2] / np.linalg.norm(top[l, :2], axis=1, keepdims=True))]; d.low = (V2, np.r_[F, F[:, ::-1] + c, r2], np.r_[uv, u2])
t = gridparts(t, [(700, 48, True, 2)] + [(16, 12, True, 2)] * 17 + [(160, 12, False, 0)] * 2 + [(260, 18, True, 0)], lambda r, m: {700: (np.r_[0, 70, 140, 210, 290, 370, 450, 530, 610, 699], range(0, 48, 6)), 16: ([0, 7, 15], range(0, 12, 3)), 160: (np.linspace(0, 159, 9).astype(int), [0, 11]), 260: (np.linspace(0, 259, 27).astype(int), [0, 4, 9, 13])}[r])
fr = gridparts(fr, [(90, 51, False, 0)] * 2 + [(50, 10, True, 2)] * 74, lambda r, m: {90: ([0, 10, 25, 45, 65, 80, 89], [0, 12, 25, 38, 50]), 50: ([0, 18, 34, 49], [0, 3, 7])}[r])
clear(); lo, _ = light("Cenote_blindray", [d, t, fr], OUT, 4096, .003, split=.67); v = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); lo.shape_key_add(name="Basis")
for nm, D in zip(("WaveA", "WaveB"), B.wave(v.astype(float))): q = lo.shape_key_add(name=nm); q.slider_min = -1; q.data.foreach_set("co", (v + D).astype(np.float32).ravel()); q.value = 0
ar = skeleton("BlindrayRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(v))); fbx(OUT + "/SK_Cenote_blindray.fbx", [ar, lo]); print("DONE")
