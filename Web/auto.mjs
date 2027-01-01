import { p, b, srv, errs } from './test.mjs';
// run the game's own clock fast, without drawing, to see how far the computer gets
const r = await p.evaluate(async secs => { const out = []; GR.renderer.setAnimationLoop(null); GR.fast && 0; return GR.sim(secs); }, +(process.argv[3] || 120)); console.log(JSON.stringify(r)); console.log(errs.slice(0, 5)); await b.close(); srv.close();
