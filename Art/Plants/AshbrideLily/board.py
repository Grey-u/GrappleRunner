"""board.py - lays the real photos (left) beside the clay model (right). Run it after render.py."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
O = '/tmp/plants/AshbrideLily/'; R = O + 'ref/'; W, g = 900, 16
def fit(a, w, h, box=None):
    if box: x0, y0, x1, y1 = box; a = a[y0:y1, x0:x1]
    s = max(w / a.shape[1], h / a.shape[0]); a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC)
    y, x = (a.shape[0] - h) // 2, (a.shape[1] - w) // 2; return a[y:y + h, x:x + w]
def pair(a, b): return np.hstack([a, np.full((a.shape[0], 8, 3), 255, np.uint8), b])
im = lambda f: cv2.imread(R + f + '.jpg'); my = lambda f: cv2.imread(O + f + '.png')
rows = [('WHOLE CLUMP', pair(fit(im('contr_whole'), 446, 1000, (390, 0, 815, 953)), fit(im('cane'), 446, 1000, (470, 0, 895, 953))), fit(my('r_whole'), W, 1000)),
        ('OPEN FLOWER HEAD', fit(im('contr_umbel'), W, 820), my('r_head')),
        ('SINGLE TRUMPET', fit(im('contr_trumpet'), W, 700, (20, 330, 1051, 1132)), my('r_trumpet')),
        ('BULB NECK, PAPERY VEIL, STUBS', pair(fit(im('tunic'), 446, 640, (300, 0, 964, 953)), fit(im('burnt_ground'), 446, 640, (120, 60, 640, 806))), my('r_neck'))]
H = 90 + sum(a.shape[0] + g for _, a, _ in rows) + 60; B = np.full((H, 2 * W + 3 * g, 3), 255, np.uint8); y = 90; ys = []
for n, a, b in rows: B[y:y + a.shape[0], g:g + W] = a; B[y:y + b.shape[0], 2 * g + W:2 * g + 2 * W] = b; ys.append(y); y += a.shape[0] + g
P = Image.fromarray(B[..., ::-1]); d = ImageDraw.Draw(P); F = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', s)
d.text((g, 22), 'REAL FIRE LILY + ELEPHANT GRASS', font=F(34), fill=0); d.text((2 * g + W, 22), 'STAGE 2: CLAY FORM', font=F(34), fill=0)
for (n, _, _), y in zip(rows, ys): w = d.textlength(n, font=F(24)); d.rectangle((g, y, g + w + 22, y + 40), fill='white'); d.text((g + 10, y + 6), n, font=F(24), fill=0)
import sys
d.text((g, H - 46), sys.argv[1] + ' Photos: Wikimedia Commons, reference only.', font=F(22), fill=(60, 60, 60)); P.save(O + 'ashbridelily_stage2.png'); print(P.size)
