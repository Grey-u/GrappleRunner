"""board.py  -  lays the finished pictures out on one white sheet, 1848 px wide. Run it last."""
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
O = '/tmp/plants/Ashbride2/'; W, g = 1848, 12
def fit(f, w, h):
    a = cv2.imread(O + f); s = max(w / a.shape[1], h / a.shape[0]); a = cv2.resize(a, None, fx=s, fy=s, interpolation=cv2.INTER_AREA if s < 1 else cv2.INTER_LANCZOS4); y, x = (a.shape[0] - h) // 2, (a.shape[1] - w) // 2; return a[y:y + h, x:x + w]
full = W - 2 * g; half = (full - g) // 2; third = (full - 2 * g) // 3
rows = [[('f_hero.png', full, 1216, 'AWAKE')], [('f_asleep.png', half, 906, 'ASLEEP'), ('f_awake.png', half, 906, 'AWAKE')], [('f_act1.png', third, 700, 'WHAT IT DOES'), ('f_act2.png', third, 700, ''), ('f_act3.png', third, 700, '')], [('f_throat.png', half, 705, 'CLOSE UP'), ('f_collar.png', half, 705, '')]]
H = g + sum(r[0][2] + g for r in rows); B = np.full((H, W, 3), 255, np.uint8); y = g; lab = []
for r in rows:
    x = g
    for f, w, h, t in r: B[y:y + h, x:x + w] = fit(f, w, h); lab.append((x, y, t)); x += w + g
    y += r[0][2] + g
P = Image.fromarray(B[..., ::-1]); d = ImageDraw.Draw(P); F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf', 22)
for x, y, t in lab:
    if t: d.text((x + 18, y + 14), t, font=F, fill=(236, 226, 226))
P.save(O + 'ashbride_fantasy.png'); print(P.size)
