"""
build_all.py - one command that makes everything for the suit CAD.
==================================================================

    python3 build_all.py

Makes, in out/:
    step/<build>_<part>.step   open these in Fusion 360, SolidWorks or FreeCAD
    stl/<build>_<part>.stl     printed parts only: drag into your slicer
    steps/*.png                LEGO-style build pictures (render_steps.py)
    drawings/*.png + .pdf      dimensioned drawings (drawings.py)
    bom.csv                    every part, how many, material and mass
"""
import os, csv
import cadquery as cq
import suit_parts as S
import render_steps
import drawings

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "out")
for sub in ("step", "stl"):
    os.makedirs(os.path.join(OUT, sub), exist_ok=True)

asms = dict(S.ASSEMBLIES)
asms["foot"] = S.foot_parts
rows = []
for asm, fn in asms.items():
    whole = []
    for p in fn():
        # Each part: STEP always (exact CAD); STL if you print it.
        cq.exporters.export(p.shape, os.path.join(OUT, "step", f"{asm}_{p.key}.step"))
        if p.printed and p.qty > 0:
            cq.exporters.export(p.shape, os.path.join(OUT, "stl", f"{asm}_{p.key}.stl"),
                                tolerance=0.02, angularTolerance=0.1)
        whole.append(p.shape.val())
        if p.qty > 0:
            vol = p.shape.val().Volume() / 1000
            rows.append([asm, p.key, p.name, p.qty, "print" if p.printed else "buy",
                         p.material, round(vol, 1), round(vol * p.density, 1) if p.density else ""])
    # The whole build as one STEP, every part in its built position.
    cq.exporters.export(cq.Compound.makeCompound(whole), os.path.join(OUT, "step", f"{asm}_ASSEMBLY.step"))

with open(os.path.join(OUT, "bom.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["build", "file", "part", "qty", "print/buy", "material", "volume_cm3", "mass_g_each"])
    w.writerows(rows)

render_steps.run()
drawings.run()
print("done ->", OUT)
