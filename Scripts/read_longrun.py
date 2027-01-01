# Reads Saved/Tests/longrun.log (made by Tools/0d_Long_Run_Test.bat) and prints one line per run.
# "min step" is the shortest distance covered in any 30 seconds: near 0 means it got stuck.
import re
text = open("Saved/Tests/longrun.log").read()
for run in re.split(r"RUN ", text)[1:]:
    rows = re.findall(r"SOAK.*?memory (\d+) MB.*?distance (-?\d+) m, falls (\d+), rescues (\d+)", run)
    moved = re.findall(r"(\d+) rock\(s\)", run)
    if rows:
        d = [int(r[1]) for r in rows]
        steps = [b - a for a, b in zip(d, d[1:])] or [0]
        print("run", run[:12].split("\n")[0], "|", len(rows) * .5, "min,", d[-1], "m, falls", rows[-1][2], ", rescues", rows[-1][3],
              ", memory", rows[0][0], "->", rows[-1][0], "MB, caves", len(moved), ", rocks moved", sum(map(int, moved)),
              ", min step", min(steps), ", slow half-minutes", sum(1 for s in steps if 0 <= s < 60))
    for line in re.findall(r"RESCUE.*|Fatal.*", run)[:12]:
        print("    ", line)
