"""
light_anole.py  -  the Candle anole for the headset.
SK_Candle_anole: one still bone and four shapes: Fan (0 folded, 1 open), Bob (the nod), Cases (the wing cases lift) and Breath.
The Mask picture: red = roughness, green = how solid (the clear wings are thin), blue = where it glows. Blue times one number, Pulse, is the flashing; a blue-tinted copy of the material is the one that answers.
Run: python3 light_anole.py <folder for the results>
"""
from light_props import *; sys.path.insert(0, os.path.join(ROOT, "Creatures/CandleAnole")); import candle_anole as X
out = sys.argv[1].rstrip("/"); OUT = out + "/Candle_anole"; os.makedirs(OUT, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); PC = []
def put(v, f, c, ro, tris, low=None, solid=1., glow=0.):
    p = Piece(v, f, c, tris, .3, bone=len(PC), low=low); n = len(v); p.rv = np.broadcast_to(ro, (n,)).astype(float); p.ex = np.c_[np.broadcast_to(solid, (n,)), np.clip(np.broadcast_to(glow, (n,)), 0, 1)]; PC.append(p); return len(PC) - 1
def net(v, f, n, m, ri, ci):
    """Keep some rows and some columns of a shape that was made as a grid."""
    ri, ci = np.array(ri), np.array(ci); I = (ri[:, None] * m + ci[None]).ravel(); F = G2(len(ri), len(ci)); g = v[I]; N = vnorm(v, np.asarray(f))[I]; return g, (F[:, ::-1] if (vnorm(g, F) * N).sum() < 0 else F)
rd = lambda n, k: np.unique(np.linspace(0, n - 1, k).astype(int))
def cones(v, per, rows, seg, rk, sk):
    """Crest teeth and claws: every one keeps a few of its own points and ends in its tip."""
    V_, F_, n = [], [], 0; a, b = len(rk), len(sk)
    for i in range(0, len(v), per): g = v[i:i + rows * seg].reshape(rows, seg, 3)[rk][:, sk]; q = np.r_[g.reshape(-1, 3), v[i + per - 1][None]]; e = np.arange(a * b).reshape(a, b); j = np.roll(e, -1, 1); F = np.stack([e[:-1], j[:-1], j[1:], e[1:]], -1).reshape(-1, 4); F = np.r_[F[:, :3], F[:, [0, 2, 3]], np.stack([e[-1], j[-1], np.full(b, a * b)], 1)]; O = q - q.mean(0); F = F if (vnorm(q, F) * O).sum() > 0 else F[:, ::-1]; V_.append(q); F_.append(F + n); n += len(q)
    return np.concatenate(V_), np.concatenate(F_)
v, f, N, c, ro, gl, W = X.body(); iB = put(v, f, c, ro, 15000, None, 1., gl); br = np.exp(-((v[:, 1] - .13) / .055) ** 2) * ss(.03, .05, v[:, 2]) * (1 - W["limb"]); DB = N * (br * .0030)[:, None]
cv, cf, cc = X.crest(); put(cv, cf, cc, .4, 0, cones(cv, 7 * 8 + 2, 7, 8, [0], [0, 2, 4, 6])); cv, cf, cc = X.claws(); put(cv, cf, cc, .25, 0, cones(cv, 9 * 8 + 2, 9, 8, [0, 5], [0, 3, 5])); ev, ef, ec = X.eyes(); mid_ = ev.mean(0)
for s_ in (-1, 1): k = ((ev - mid_) @ X.HS) * s_ > 0; ix = np.full(len(ev), -1); ix[k] = np.arange(k.sum()); ff = ix[ef[k[ef].all(1)]]; put(ev[k] + X.EYD(s_) * .0006, ff, ec[k], .06, 260)
v, f, c, gl, fo, _ = X.fan(); iF = put(v, f, c, .42, 0, net(v, f, 300, 210, rd(300, 15), [0, 30, 65, 105, 145, 180, 209]), 1., gl); DF = fo - v; DC = {}
for P, F, c, al, O, w in X.cases(): i = put(P, F, c, .15 if w else .26, 0, net(P, F, 150, 54, [0, 12, 40, 75, 110, 135, 149], [0, 13, 26, 40, 53]), al); DC[i] = O - P
lo, tg = light("Candle_anole", PC, OUT, 4096, .0015, angle=72); q = np.empty(len(lo.data.vertices) * 3, np.float32); lo.data.vertices.foreach_get("co", q); q = q.reshape(-1, 3).astype(float); near = lambda i: cKDTree(PC[i].v).query(q[tg == i])[1]; Dfan, Dcase, Dbr = np.zeros_like(q), np.zeros_like(q), np.zeros_like(q); jf = near(iF); q[tg == iF] += DF[jf]; Dfan[tg == iF] = -DF[jf]; Dbr[tg == iB] = DB[near(iB)]
for i, D in DC.items(): Dcase[tg == i] = D[near(i)]
lo.data.vertices.foreach_set("co", q.astype(np.float32).ravel()); lo.data.update(); lo.shape_key_add(name="Basis")
for nm, D in (("Fan", Dfan), ("Bob", X.bob(q)), ("Cases", Dcase), ("Breath", Dbr)): k = lo.shape_key_add(name=nm); k.data.foreach_set("co", (q + D).astype(np.float32).ravel()); k.value = 0
ar = skeleton("AnoleRig", [("root", (0, 0, 0), None)], lo, np.zeros(len(q))); fbx(OUT + "/SK_Candle_anole.fbx", [ar, lo]); import json
json.dump(dict(note="metres; the bark is a cylinder of radius %.3f along y with its top at z = 0. Frames at 30 a second" % X.RB, fan_light=np.round(v.mean(0), 3).tolist(), tail_light=np.round(X.TAIL[138], 3).tolist(), pulse_call=X.PULK, fan_call=X.FANK, pulse_answer=X.PULK2, fan_answer=X.FANK2), open(OUT + "/flashes.json", "w"), indent=0); print("DONE")
