#!/bin/bash
# pics.sh "region seed times" ... -> one sheet in /tmp/s.jpg
cd /home/claude/web; npx esbuild src/main.js --bundle --minify --format=esm --outfile=site/game.js --log-level=warning || exit 1
rm -f /tmp/s*.png /tmp/q*.png /tmp/s.jpg; k=0
for a in "$@"; do set -- $a; REGION=$1 SEED=$2 W=${W:-1100} H=${H:-700} timeout 150 node shots.mjs auto $3 2>&1 | cut -c1-700 | head -${L:-12}; for f in /tmp/s?.png; do [ -f $f ] && mv $f /tmp/q$(printf %02d $k).png && k=$((k+1)); done; done
python3 - "$k" <<'P'
import sys; from PIL import Image; n=int(sys.argv[1]); 
if n:
    c=2 if n>1 else 1; i=[Image.open(f'/tmp/q{k:02d}.png').convert('RGB') for k in range(n)]; w=900 if c==2 else 1400; h=int(w*i[0].height/i[0].width); s=Image.new('RGB',(w*c,h*((n+c-1)//c))); [s.paste(x.resize((w,h)),((k%c)*w,(k//c)*h)) for k,x in enumerate(i)]; s.save('/tmp/s.jpg',quality=90)
P
