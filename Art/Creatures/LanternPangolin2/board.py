"""Puts the finished pictures together on one white board, 1848 pixels wide.
Run it after photos.py:  python3 board.py  ->  /tmp/lp2/lantern_pangolin_fantasy.png"""
from PIL import Image, ImageDraw, ImageFont
W, GAP, D = 1848, 12, "/tmp/lp2/"
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 24)

def tile(name, w, h, label=None):
    """Open one picture, cut it to the shape we need, and write a small label in the corner."""
    im = Image.open(D + name + ".png").convert("RGB"); k = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, (im.height - h) // 2; im = im.crop((x, y, x + w, y + h))
    if label: ImageDraw.Draw(im).text((20, 16), label, font=font, fill=(235, 238, 240))
    return im

half, third, quarter = (W - GAP) // 2, (W - 2 * GAP) // 3, (W - 3 * GAP) // 4
rows = [[("awake", W, 1240, "AWAKE")],
        [("asleep", half, 690, "ASLEEP"), ("awake2", half, 690, "AWAKE")],
        [("act1", quarter, 560, "WHAT IT DOES  1 hook"), ("act2", quarter, 560, "2 lift"), ("act3", quarter, 560, "3 carry"), ("ball", quarter, 560, "4 drop")],
        [("close", half, 690, "CLOSE UP"), ("tail", half, 690, "CLOSE UP")]]
H = sum(r[0][2] for r in rows) + GAP * (len(rows) - 1); board = Image.new("RGB", (W, H), "white"); y = 0
for r in rows:
    x = 0
    for name, w, h, label in r: board.paste(tile(name, w, h, label), (x, y)); x += w + GAP
    y += r[0][2] + GAP
board.save(D + "lantern_pangolin_fantasy.png"); print(board.size)
