// every strike from your eyes, six pictures each: wind-up, just before, landing, after.   node attack.mjs auto   -> /tmp/strikes.jpg
import { p, b, srv, errs } from './test.mjs'; import { execSync } from 'child_process'; import fs from 'fs'; fs.rmSync('/tmp/film', { recursive: true, force: true }); fs.mkdirSync('/tmp/film');
await p.addStyleTag({ content: '#ui,#hud{display:none!important}' }); await p.waitForFunction(() => GR.beast.ready && GR.pix.waiting === 0, { timeout: 110000 }).catch(() => console.log('small pictures')); await p.evaluate(() => { GR.renderer.setAnimationLoop(null); GR.newRun(); GR.sim(4); });
const names = (process.argv[3] || 'Bite from the left|Bite from above|Bite from below|Corkscrew bite|Claw, left to right|Claw, right to left|Tail, left to right|Tail, right to left|Roar').split('|'), at = [-.7, -.25, -.08, .02, .2, .42]; let row = 0;
for (const n of names) { const ok = await p.evaluate(n => { const B = GR.beast; GR.S.health = 100; B.test(n); let k = 0; while (!(B.state === 'striking' && B.move.name === n) && k++ < 72 * 80) { if (B.state === 'hunting' && !B.forced) B.test(n); GR.sim(1 / 72); B.willBeat = false; } B.willBeat = false; return B.state + ' ' + B.move?.name; }, n); const out = []; for (let i = 0; i < at.length; i++) { const r = await p.evaluate(u => { const B = GR.beast; let k = 0; while (B.state === 'striking' && B.clock - B.wind < u - .02 && k++ < 400) { B.willBeat = false; GR.sim(1 / 72); } GR.decor.again = 0; GR.S.red = 0; GR.step(1 / 72); return B.state === 'striking' ? (B.clock - B.wind).toFixed(2) + ' s ' + B.part.distanceTo(B.eyes).toFixed(1) + ' m' : B.state; }, at[i]); out.push(r); await p.screenshot({ path: `/tmp/film/${row}_${i}.jpg`, type: 'jpeg', quality: 85 }); } console.log(ok, '|', out.join(' | ')); row++; }
console.log(errs.filter(e => !/404|ReadPixels|astc/.test(e)).slice(0, 3)); await b.close(); srv.close();
execSync(`python3 - <<'P'
import glob; from PIL import Image
f=sorted(glob.glob('/tmp/film/*.jpg')); i=Image.open(f[0]); w=330; h=int(w*i.height/i.width); s=Image.new('RGB',(w*6,h*(len(f)//6)))
for a,x in enumerate(f): s.paste(Image.open(x).resize((w,h)),((a%6)*w,(a//6)*h))
s.save('/tmp/strikes.jpg',quality=90)
P`);
