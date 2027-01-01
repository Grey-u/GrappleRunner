# contact_sheet.py - puts the newest body photos on a few sheets, to look at them together. Usage: contact_sheet.py <how many>
import glob, os, sys
from PIL import Image, ImageDraw
n = int(sys.argv[1]) if len(sys.argv) > 1 else 22
f = sorted(glob.glob("Saved/StagedBuilds/Windows/GrappleRunner/Saved/Screenshots/Windows/*.png"), key=os.path.getmtime)[-n:]
os.makedirs("Saved/_claude/shots", exist_ok=True)
for s in range(0, len(f), 6):
    sheet = Image.new("RGB", (1800, 1014))
    for k, x in enumerate(f[s:s + 6]):
        im = Image.open(x).convert("RGB").resize((600, 338)); ImageDraw.Draw(im).text((8, 6), str(s + k + 1), fill=(255, 0, 0))
        sheet.paste(im, (k % 3 * 600, k // 3 * 338))
    sheet.crop((0, 0, 1800, 676)).save("Saved/_claude/shots/sheet%d.jpg" % (s // 6), quality=88)
print(len(f), [os.path.basename(x) for x in f][:2])
