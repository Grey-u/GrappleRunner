"""
hit_areas.py  -  where Halfsong can be hit, and what each hit does
================================================================================
Each area is a capsule (a pill shape) stuck to one of his joints, so it follows him as he moves. The sizes are measured
from the finished model. Writes Halfsong_hit_areas.csv, which Unreal can read as a data table.
The rule of the fight: while a bone is sounding, he can't be hurt. In a pause, everything below is open.
Run:  python3 hit_areas.py          PROPOSAL, not tried in Unreal yet.
"""
import bpy, csv, os, numpy as np; H = os.path.dirname(os.path.abspath(__file__)); A = np.array
bpy.ops.wm.open_mainfile(filepath="/tmp/game/Halfsong_VR.blend"); rig, o = bpy.data.objects["Halfsong_skeleton"], bpy.data.objects["SK_Halfsong"]; B = rig.data.bones; co = A([v.co for v in o.data.vertices]); names = [g.name for g in o.vertex_groups]; top = A([names[max(v.groups, key=lambda g: g.weight).group] if v.groups else "" for v in o.data.vertices]); hair = np.zeros(len(co), bool)
for p in o.data.polygons:
    if p.material_index in (1, 3): hair[list(p.vertices)] = True                             # loose hair and wing skin don't count
rows = []
def pill(area, joint, joints, along, damage, guard, what):
    """Measure the points tied to these joints: how long and how thick is that part of him?"""
    p = co[np.isin(top, joints) & ~hair]; d = A([0, 1, 0]) if along == "y" else A([0, 0, 1]); lo, hi = np.quantile(p @ d, [.03, .97]); c = np.median(p, 0); c = c - (c @ d) * d + (lo + hi) / 2 * d; r = np.quantile(np.linalg.norm((p - c) - ((p - c) @ d)[:, None] * d, axis=1), .90); off = c - A(B[joint].head_local); rows.append(dict(Name=area + ("_" + joint if area == "SongBone" else ""), Area=area, Joint=joint, OffsetX=round(off[0], 2), OffsetY=round(off[1], 2), OffsetZ=round(off[2], 2), Axis=along.upper(), Radius_m=round(float(r), 2), HalfLength_m=round(float(max((hi - lo) / 2, r)), 2), Damage=damage, GuardDamage=guard, What=what))
n = lambda k, a, b: ["%s%02d" % (k, i) for i in range(a, b + 1)]
for i in range(38): pill("SongBone", "song%02d" % i, ["song%02d" % i], "z", .6, 1.5, "Crack it and that note is gone, so the pause after it is longer")
pill("Throat", "neck19", n("neck", 16, 22), "y", 2.5, 1.0, "Weak point once he is toppled: this is where the voice comes from")
pill("Head", "head", ["head"], "y", .8, 1.2, "Hard. Good for wearing down his guard")
pill("Bell", "bell", ["bell"], "y", 1.0, 3.0, "Hook it and hold it still: the song loses its beat and his guard drops fast")
for s in ".L", ".R": pill("Arm", "forearm" + s, ["forearm" + s, "upperArm" + s], "z", 1.0, 2.0, "Hit or hook it while he gallops to trip him"); pill("Leg", "lowerLeg" + s, ["lowerLeg" + s, "thigh" + s], "z", 1.0, 1.0, "Ordinary damage")
for a, b in ((1, 9), (10, 18), (19, 27), (28, 37), (38, 46), (47, 53)): pill("Body", "back%02d" % ((a + b) // 2), n("back", a, b), "y", 1.0, .8, "Ordinary damage")
for a, b in ((1, 7), (8, 15)): pill("Body", "neck%02d" % ((a + b) // 2), n("neck", a, b), "y", 1.0, .8, "Ordinary damage")
w = csv.DictWriter(open(os.path.join(H, "Halfsong_hit_areas.csv"), "w", newline=""), fieldnames=rows[0].keys()); w.writeheader(); seen = {}
for r in rows:
    seen[r["Name"]] = seen.get(r["Name"], 0) + 1
    if r["Area"] in ("Body", "Arm", "Leg"): r["Name"] = "%s_%s" % (r["Area"], r["Joint"].replace(".", "_"))
    w.writerow(r)
print(len(rows)); [print({k: r[k] for k in ("Name", "Radius_m", "HalfLength_m")}) for r in rows if r["Area"] != "SongBone" or r["Joint"] in ("song00", "song37")]
