"""
light_axolotl.py  -  the Axolotl regent for the headset.
SK_Axolotl_regent has one still bone and two shapes, WaveA and WaveB (cos(t) and -sin(t) make it swim). The plumes trail by themselves, because their lag is inside the shapes.
The Mask picture: red = roughness, blue = how much of the mood colour each spot takes. The colour itself is one number in the material, MoodColour.
Run: python3 light_axolotl.py <Axolotl_regent.blend> <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/AxolotlRegent")); import axolotl_regent as X
src, out = sys.argv[1], sys.argv[2].rstrip("/"); OUT = out + "/Axolotl_regent"; os.makedirs(OUT, exist_ok=True)
bpy.ops.wm.open_mainfile(filepath=src); S = bpy.context.scene; ob = bpy.data.objects; r_ = ob["AxolotlRegent"]; r_.animation_data_clear(); r_.location = (0, 0, 0); r_.rotation_euler = (0, 0, 0)
for nm in ("Body", "Fins", "Crown", "Horns", "Eyes"): ob[nm].data.shape_keys.animation_data_clear(); [setattr(k, "value", 0) for k in ob[nm].data.shape_keys.key_blocks]
bpy.context.view_layer.update(); PC = []; MV = []                                         # pieces, and for each its two movements
def take(o, parts_, cells=None):
    """parts_ = (rows, sides, closed, caps, rows to keep, sides to keep). cells = all parts share a few small patches of the picture"""
    p = piece(o, 0, .3); m = num(o, "Mood"); p.ex = np.c_[0 * m, np.clip(m, 0, 1)]; lo_, pi_ = num(o, "Loose"), num(o, "Plume"); N = vnorm(p.v, p.f); V_, F_, U_, I_, o_, n = [], [], [], [], 0, 0
    for k, (r, s, closed, caps, ri, ci) in enumerate(parts_):
        ci = list(ci); I = (np.array(ri)[:, None] * s + np.array(ci)[None]).ravel() + o_; a, b = len(ri), len(ci); q = np.arange(a * b).reshape(a, b); F = np.stack([q[:-1], np.roll(q, -1, 1)[:-1], np.roll(q, -1, 1)[1:], q[1:]], -1).reshape(-1, 4) if closed else G2(a, b); F = F[:, ::-1] if (vnorm(p.v[I], F) * N[I]).sum() < 0 else F; V_.append(p.v[I]); F_.append(F + n); I_.append(I); n += len(I); o_ += r * s + caps
        if cells: c = k % cells; uu = np.stack(np.meshgrid(np.array(ri) / (r - 1), np.abs(np.linspace(-1, 1, b, endpoint=False)), indexing="ij"), -1).reshape(-1, 2); U_.append(np.c_[(c + .06 + .88 * uu[:, 1]) / cells, .01 + .97 * uu[:, 0]])
    assert o_ == len(p.v), (o.name, o_, len(p.v)); I = np.concatenate(I_); p.low = (np.concatenate(V_), np.concatenate(F_)) + ((np.concatenate(U_),) if cells else ()); PC.append(p); MV.append(X.swim(p.v[I].astype(float), *((lo_[I], pi_[I]) if lo_ is not None else ()))); return p
L = np.linspace; rd = lambda a, b, n: np.unique(L(a, b, n).astype(int)); cr = ob["Crown"]; stalk, finger = (240, 22, True, 2), (14, 8, True, 2)
take(cr, sum([[(*stalk, rd(0, 239, 9), range(0, 22, 4))] + [(*finger, [0, 6, 13], [0, 3, 6])] * 330 for _ in range(6)], []), 24)
take(ob["Fins"], [(560, 46, False, 0, rd(0, 559, 26), [0, 15, 30, 45])] * 2 + [(620, 34, False, 0, rd(0, 619, 74), [0, 16, 33])] * 2); take(ob["Horns"], [(300, 26, True, 2, np.unique(np.r_[0, 40, rd(84, 288, 34), 299]), range(0, 26, 4))] * 2); take(ob["Eyes"], [(40, 40, True, 0, [0, 4, 9, 14, 20, 27, 34, 39], range(0, 40, 4))] * 2)
bd = piece(ob["Body"], 9000, .36); bd.ex = np.zeros((len(bd.v), 2)); PC.append(bd); clear()
lo, _ = light("Axolotl_regent", PC, OUT, 4096, .0012, split=.16); v = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", v); v = v.reshape(-1, 3); n = sum(len(m[0]) for m in MV); W = [np.concatenate([m[k] for m in MV] + [X.swim(v[n:].astype(float))[k]]) for k in (0, 1)]; lo.shape_key_add(name="Basis")
for nm, D in zip(("WaveA", "WaveB"), W): q = lo.shape_key_add(name=nm); q.slider_min = -1; q.data.foreach_set("co", (v + D).astype(np.float32).ravel()); q.value = 0
ar = skeleton("RegentRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(v))); fbx(OUT + "/SK_Axolotl_regent.fbx", [ar, lo]); print("DONE")
