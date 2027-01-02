// films the game from the player's eyes while the clumsy player plays. node film.mjs auto <start second> <seconds> <pictures per second> [attack]
// -> /tmp/film/*.jpg, one sheet /tmp/film.jpg and a film /tmp/film.mp4.  REGION, SEED, FIGHT=1 (start at a fight), GOOD=1 (the good player)
import { p, b, srv, errs } from './test.mjs'; import fs from 'fs'; import { execSync } from 'child_process';
const [, , , from = 0, secs = 8, fps = 6] = process.argv; fs.rmSync('/tmp/film', { recursive: true, force: true }); fs.mkdirSync('/tmp/film');
await p.addStyleTag({ content: '#ui{display:none!important}' }); await p.waitForFunction(() => GR.beast.ready && GR.pix.waiting === 0, { timeout: 110000 }).catch(() => console.log('small pictures'));
await p.evaluate(([from, good, fight, nodragon]) => { GR.renderer.setAnimationLoop(null); GR.bot.clumsy = good ? 0 : 1; GR.S.hold = 1; GR.beast.on = !nodragon; GR.newRun(); for (let i = 0; i < from * 72; i++) GR.sim(1 / 72); if (fight) { let n = 0; GR.beast.fightNow?.(); while (!GR.beast.busy && n++ < 72 * 90) GR.sim(1 / 72); } }, [+from, !!process.env.GOOD, !!process.env.FIGHT, process.env.DRAGON === "0"]);
const N = Math.round(secs * fps), sub = Math.max(1, Math.round(72 / fps)); for (let i = 0; i < N; i++) { await p.evaluate(sub => { for (let k = 0; k < sub - 1; k++) GR.sim(1 / 72); GR.decor.again = 0; GR.step(1 / 72); }, sub); await p.screenshot({ path: `/tmp/film/${String(i).padStart(4, '0')}.jpg`, type: 'jpeg', quality: 82 }); if (i % Math.round(fps) === 0) console.log(i / fps, JSON.stringify(await p.evaluate(() => ({ s: GR.beast.state, m: GR.beast.move?.name, gap: +GR.beast.gap.toFixed(0), run: GR.S.state, hp: GR.S.health, v: Math.round(GR.rig.V.length()) })))); }
console.log(errs.filter(e => !/404|ReadPixels|astc/.test(e)).slice(0, 3)); await b.close(); srv.close();
execSync(`python3 - <<'P'
import glob; from PIL import Image
f=sorted(glob.glob('/tmp/film/*.jpg')); n=len(f); c=5; k=max(1,n//30+(n%30>0)); f=f[::k]; i=Image.open(f[0]); w=380; h=int(w*i.height/i.width); s=Image.new('RGB',(w*c,h*((len(f)+c-1)//c)))
for a,x in enumerate(f): s.paste(Image.open(x).resize((w,h)),((a%c)*w,(a//c)*h))
s.save('/tmp/film.jpg',quality=88)
P
ffmpeg -v error -y -framerate ${fps} -i /tmp/film/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 23 /tmp/film.mp4`);
