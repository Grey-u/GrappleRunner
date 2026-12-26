"""board.py  -  lays the clay pictures out beside the two real animals. python3 board.py -> /tmp/hs/halfsong_clay.png"""
from PIL import Image, ImageDraw, ImageFont
W, G, D = 1848, 12, "/tmp/hs/"; F = lambda n: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", n)
def tile(n, w, h, label, cy=.5):
    im = Image.open(D + n).convert("RGB"); k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, int((im.height - h) * cy); im = im.crop((x, y, x + w, y + h)); d = ImageDraw.Draw(im); b = d.textbbox((0, 0), label, font=F(24)); d.rectangle((0, 0, b[2] + 32, 48), fill="white"); d.text((16, 9), label, font=F(24), fill=(30, 30, 30)); return im
h2 = (W - G) // 2; t = (W - 2 * G) // 3
rows = [[("hero.png", W, 1120, "HALFSONG  clay shape", .3)], [("side.png", W, 860, "SIDE", .5)], [("front.png", 830, 960, "FRONT", .4), ("bell.png", W - G - 830, 960, "THE OLD NECK, HEALED INTO A BELL", .5)], [("head.png", h2, 720, "THE NECK THAT STILL SINGS", .5), ("hand.png", h2, 720, "KNUCKLES", .5)], [("ref_gorilla.jpg", t, 560, "REAL: gorilla", .3), ("ref_monitor.jpg", t, 560, "REAL: Nile monitor", .5), ("ref_head.jpg", t, 560, "REAL: Nile monitor", .5)]]
H = sum(r[0][2] for r in rows) + G * (len(rows) - 1) + 40; B = Image.new("RGB", (W, H), "white"); y = 0
for r in rows:
    x = 0
    for n, w, h, l, c in r: B.paste(tile(n, w, h, l, c), (x, y)); x += w + G
    y += r[0][2] + G
ImageDraw.Draw(B).text((4, H - 34), "Reference photos: Wikimedia Commons. Used to check proportions only.", font=F(18), fill=(90, 90, 90)); B.save(D + "halfsong_clay.png"); print(B.size)
