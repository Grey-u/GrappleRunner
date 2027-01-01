// test.mjs - opens the page like a browser would, with a pretend Quest headset, and takes pictures
import puppeteer from 'puppeteer-core'; import http from 'http'; import fs from 'fs'; import path from 'path';
const types = { '.html': 'text/html', '.js': 'text/javascript', '.jpg': 'image/jpeg', '.png': 'image/png', '.webp': 'image/webp', '.glb': 'model/gltf-binary', '.mp3': 'audio/mpeg' };
const srv = http.createServer((q, r) => { const f = path.join('site', decodeURIComponent(q.url.split('?')[0]).replace(/\/$/, '/index.html')); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(8099);
const mode = process.argv[2] || 'auto', url = (process.env.URL || 'http://localhost:8099/') + (mode === 'auto' ? '?auto=1' + (process.env.SEED ? '&seed=' + process.env.SEED : '') : '');
const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--mute-audio', '--autoplay-policy=no-user-gesture-required'] });
const p = await b.newPage(); await p.setViewport({ width: +(process.env.W || 1100), height: +(process.env.H || 700) }); const errs = []; p.on('console', m => { if (['error', 'warn'].includes(m.type())) errs.push(m.text().slice(0, 500)); }); p.on('pageerror', e => errs.push('PAGE ' + (e.stack || e.message).slice(0, 600)));
if (mode === 'vr') { await p.evaluateOnNewDocument(fs.readFileSync('node_modules/iwer/build/iwer.min.js', 'utf8') + ';window.__xr=new IWER.XRDevice(IWER.metaQuest2);__xr.installRuntime({forceInstall:true});__xr.stereoEnabled=true;__xr.ipd=.063;'); }
await p.goto(url); await p.waitForFunction('window.GR&&GR.ready', { timeout: 90000 }).catch(e => errs.push('not ready')); 
export { p, b, srv, errs, mode };
