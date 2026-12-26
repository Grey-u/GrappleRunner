"""headboard.py  -  the head from three sides, beside the references Grey sent"""
from PIL import Image, ImageDraw, ImageFont
W, G = 1848, 12; F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 24)
def t(p, w, h, l, box=None, cy=.5):
    im = Image.open(p).convert("RGB"); im = im.crop(box) if box else im; k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS); x, y = (im.width - w) // 2, int((im.height - h) * cy); im = im.crop((x, y, x + w, y + h)); d = ImageDraw.Draw(im); d.text((18, 14), l, font=F, fill=(235, 235, 230), stroke_width=2, stroke_fill=(20, 20, 20)); return im
D, U = "/tmp/hs/h_", "/mnt/user-data/uploads/"; h = (W - G) // 2; r = (W - 2 * G) // 3
R = [[(D + "three.png", W, 1300, "HALFSONG  head")], [(D + "side.png", h, 780, "SIDE"), (D + "front.png", h, 780, "FRONT")], [(U + "56a24092-image.jpg", r, 700, "your reference", (0, 141, 1170, 1800)), (U + "b76e2717-image.jpg", r, 700, "your reference", (480, 480, 1170, 1050)), (U + "2c0bb63b-image.jpg", r, 700, "your reference", (0, 141, 1170, 1500))]]
B = Image.new("RGB", (W, sum(q[0][2] for q in R) + 2 * G), "white"); y = 0
for q in R:
    x = 0
    for a in q: B.paste(t(*a), (x, y)); x += a[1] + G
    y += q[0][2] + G
B.save("/tmp/hs/halfsong_head.png")
