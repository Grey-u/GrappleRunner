#!/bin/bash
# ship.sh - builds the page and puts it online (branch gh-pages)
set -e; cd /home/claude/web; [ -n "$NOPAINT" ] || python3 paint.py >/dev/null; npx esbuild src/main.js --bundle --minify --format=esm --outfile=site/game.js --log-level=warning
v=$(date +%s); sed -E -i "s/game\.js(\?v=[0-9]+)?/game.js?v=$v/" site/index.html
find /home/claude/pages -mindepth 1 -maxdepth 1 ! -name .git -exec rm -rf {} +; cp -r site/. /home/claude/pages/; touch /home/claude/pages/.nojekyll; cd /home/claude/pages; git add -A; git -c user.name="$(git -C /home/claude/GrappleRunner log -1 --format=%an)" -c user.email="$(git -C /home/claude/GrappleRunner log -1 --format=%ae)" commit -qm "${1:-Playable VR test}" ; git push -q -f origin gh-pages && git log -1 --format='%h %s'
