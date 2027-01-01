import { p, b, srv, errs } from './test.mjs';
const wait = ms => new Promise(r => setTimeout(r, ms));
console.log('button:', await p.$eval('#go', e => e.textContent), '|', await p.$eval('#say', e => e.textContent));
await p.click('#go'); await wait(6000);
const st = () => p.evaluate(() => ({ pres: GR.renderer.xr.isPresenting, C: GR.rig.C.toArray().map(x => +x.toFixed(2)), V: +GR.rig.V.length().toFixed(1), ground: GR.rig.grounded, hooks: GR.rig.hooks.map(h => h.on), src: GR.hands.map(h => !!h.src), trig: GR.hands.map(h => h.trig), dot: GR.hands.map(h => h.dot.visible), dolly: GR.dolly.position.toArray().map(x => +x.toFixed(2)), dist: +GR.S.dist.toFixed(1), fps: GR.S.fps, state: GR.S.state, fade: GR.S.fade }));
console.log('in VR', JSON.stringify(await st())); await p.screenshot({ path: '/tmp/v0.png' });
// point both controllers ahead and up, squeeze the right trigger
await p.evaluate(() => { const d = window.__xr; d.position.set(0, 1.65, 0); for (const [s, c] of Object.entries(d.controllers)) { c.position.set(s === 'left' ? -.25 : .25, 1.3, -.35); const a = .3; c.quaternion.set(Math.sin(a / 2), 0, 0, Math.cos(a / 2)); } }); await wait(1500);
console.log('aimed', JSON.stringify(await st())); await p.screenshot({ path: '/tmp/v1.png' });
await p.evaluate(() => __xr.controllers.right.updateButtonValue('trigger', 1)); await wait(2500); console.log('fired', JSON.stringify(await st())); await p.screenshot({ path: '/tmp/v2.png' });
await wait(1000); console.log("later", JSON.stringify(await st())); await p.evaluate(() => __xr.controllers.right.updateButtonValue('trigger', 0)); await wait(800); console.log('let go', JSON.stringify(await st()));
await p.evaluate(() => { __xr.controllers.right.updateButtonValue('a-button', 1); }); await wait(1500); console.log('boost', JSON.stringify(await st())); await p.screenshot({ path: '/tmp/v3.png' }); await p.evaluate(() => { __xr.controllers.right.updateButtonValue('a-button', 0); }); await wait(9000); console.log('fell?', JSON.stringify(await st()));
console.log(errs.filter(e => !/404|ReadPixels/.test(e)).slice(0, 8)); await b.close(); srv.close();
