#!/bin/bash
cd /home/claude/web; npx esbuild src/main.js --bundle --minify --format=esm --outfile=site/game.js --log-level=warning || exit 1; rm -f /tmp/q*.png; timeout 280 node attack.mjs auto "$1" | cut -c1-600
python3 - <<'P'
import glob; from PIL import Image; f=sorted(glob.glob('/tmp/q0?.png')); c=Image.new('RGB',(1800,573*((len(f)+1)//2)))
for i,x in enumerate(f): y=Image.open(x).convert('RGB'); c.paste(y.resize((900,int(900*y.height/y.width))),((i%2)*900,(i//2)*573))
c.save('/tmp/s.jpg',quality=90)
P
