// presses the picker on the page and then Y in the pretend headset: does the biome change?
import { p, b, srv, errs } from './test.mjs';
const wait = ms => new Promise(r => setTimeout(r, ms)), where = () => p.evaluate(() => GR.S.region + ' first ' + GR.S.first + ' ' + GR.S.state);
await wait(1500); await p.screenshot({ path: '/tmp/y0.png' }); console.log('page:', await p.$$eval('#pick button', e => e.map(x => x.textContent + (x.getAttribute('aria-pressed') === 'true' ? '*' : '')).join(' | ')), '->', await where());
await p.evaluate(() => document.querySelectorAll('#pick button')[2].click()); await wait(3000); console.log('picked Ember:', await where()); await p.screenshot({ path: '/tmp/y1.png' });
await p.click('#go'); await wait(7000); console.log('in VR:', await where(), await p.evaluate(() => GR.renderer.xr.isPresenting)); await p.screenshot({ path: '/tmp/y2.png' });
for (let i = 0; i < 2; i++) { await p.evaluate(() => __xr.controllers.left.updateButtonValue('y-button', 1)); await wait(1500); await p.evaluate(() => __xr.controllers.left.updateButtonValue('y-button', 0)); await wait(6000); console.log('pressed Y:', await where()); await p.screenshot({ path: `/tmp/y${3 + i}.png` }); }
console.log(errs.filter(e => !/404|ReadPixels/.test(e)).slice(0, 5)); await b.close(); srv.close();
