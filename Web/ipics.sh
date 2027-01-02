#!/bin/bash
# ipics.sh [biomes...] -> pictures from inside the caves in /tmp/s.jpg
cd /home/claude/web; npx esbuild src/main.js --bundle --minify --format=esm --outfile=site/game.js --log-level=warning || exit 1; k=0; rm -f /tmp/z*.png
for g in "${@:-0}"; do REGION=$g timeout 200 node inside.mjs auto | cut -c1-500; for i in 0 1 2 3; do mv /tmp/i$i.png /tmp/z$(printf %02d $k).png; k=$((k+1)); done; done
python3 - <<'P'
import glob; from PIL import Image; f=sorted(glob.glob('/tmp/z*.png')); c=Image.new('RGB',(1800,573*((len(f)+1)//2)))
for i,x in enumerate(f): y=Image.open(x).convert('RGB'); c.paste(y.resize((900,int(900*y.height/y.width))),((i%2)*900,(i//2)*573))
c.save('/tmp/s.jpg',quality=90)
P
