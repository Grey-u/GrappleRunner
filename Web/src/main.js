// main.js - puts it all together: loads the rocks, reads your controllers, runs the rope rules, draws the world
//
// HOW TO READ IT (beginner notes)
// - load()      fetches the models and pictures.      newRun()  starts again from the first island.
// - readHands() turns triggers and sticks into "fire", "let go", "boost", "walk" and "turn".
// - update()    is one moment of the game.            frame()   does an update, then draws it. The headset asks for 72 of these a second.
// - drawRocks() sends the headset only what is in front of you, and light copies of anything far away. That keeps it smooth.
// - autopilot() is the computer playing. It runs behind the title page, and it is how we test that a route can be crossed.
import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { World, Kind, along, pointOn } from './world.js';
import { Rig, T } from './rig.js';
import { Level } from './level.js';
import { skyMaterial, ropeMesh, veilMesh, sign, mistU, timeU, detailU, stoneU, closeU, groundU, SUN, REGIONS, setAir, setBorder, regionU } from './look.js';
import { Halfsong } from './beast.js';
import { Sound } from './sound.js';
import { Decor } from './decor.js';
import { rockMaterial } from './skin.js';
import { pix, pumpPix, pixInfo, probe, model } from './pix.js';

const V3 = THREE.Vector3, Q = new URLSearchParams(location.search), AUTO = Q.has('auto'), $ = id => document.getElementById(id), clamp = THREE.MathUtils.clamp;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: Q.has('auto'), powerPreference: 'high-performance' });
renderer.setPixelRatio(Math.min(2, devicePixelRatio)); renderer.setSize(innerWidth, innerHeight); renderer.xr.enabled = true; renderer.xr.setReferenceSpaceType('local-floor'); let sharp = 1; try { sharp = +localStorage.getItem('gr_sharp') || 1; } catch (e) { /* fine */ } renderer.xr.setFramebufferScaleFactor(+(Q.get('res') || sharp));          // how many dots each eye gets. It learns: a smooth run earns a sharper picture next time, a slow one a softer picture
renderer.setClearColor(0xd5d8df);;
document.body.prepend(renderer.domElement);
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(75, innerWidth / innerHeight, .05, 900), dolly = new THREE.Group(); dolly.add(camera); scene.add(dolly); dolly.rotation.y = -Math.PI / 2; camera.position.y = 1.6;
addEventListener('resize', () => { if (renderer.xr.isPresenting) return; camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix(); renderer.setSize(innerWidth, innerHeight); });

/* ------------------------------------------------ loading */
const NAMES = ['cragA0', 'cragB0', 'cragA1', 'cragB1', 'hangA0', 'hangB0', 'hangB1', 'hangC0', 'arch0', 'twist0'];
// the middle line of each tunnel, in the cave's own metres (from make_caves_v2.py; left-right is mirrored for the web's axes)
// the best way through each cave, as far from the walls as it gets (found by lines.mjs)
const LINES = { arch0: [[-11, 0, 0.9], [-7.4, 0, 0.9], [-3.8, 0, 0.9], [-0.2, 0, 0.9], [3.4, 0, 0.9], [7, 0, 0.9], [10.6, 0, 0.9]], twist0: [[-28.3, 1.1, -1.7], [-24.7, 0.4, -1.7], [-21.1, -0.8, -1.3], [-17.5, -1.9, -0.4], [-13.9, -2.4, 0.1], [-10.3, -1.8, 0.1], [-7.6, -0.5, 0.7], [-4, 0.2, 2], [-0.4, 0.2, 2.8], [3.2, -0.4, 3.5], [6.8, -0.6, 3.9], [10.4, -0.6, 4.9], [14, -0.5, 5.6], [17.6, 0.1, 6.4], [21.2, 0.3, 7.2], [24.8, 0.2, 7.3], [28.4, -0.9, 7.3]] };
const gl = new GLTFLoader(), tl = new THREE.TextureLoader(), kinds = {}, drawn = {}; let level, world, rig, decor, skyTex; const sound = new Sound(), beast = new Halfsong(scene, sound);
const tex = (url, o = {}) => new Promise(ok => tl.load(url, t => { t.colorSpace = THREE.NoColorSpace; t.flipY = false; t.anisotropy = 4; Object.assign(t, o); ok(t); }, undefined, () => ok(null)));
let doneBits = 0; const bit = p => p.then(r => { doneBits++; $('bar').style.width = Math.min(100, doneBits / 26 * 100) + '%'; return r; });
const MAX = 72, plain = new THREE.DataTexture(new Uint8Array([104, 90, 70, 255]), 1, 1); plain.needsUpdate = true;
async function load() {
  await probe(renderer);
  await Promise.all([...NAMES.map(async n => {
    const c = pix(renderer, n + '_c', { small: true }), b = pix(renderer, n + '_n', { small: true }), [g] = await Promise.all([bit(model(gl, n)), bit(c.ready), b.ready]); g.scene.updateMatrixWorld(true); let vis, col;
    g.scene.traverse(o => { if (!o.isMesh) return; const ge = o.geometry.clone().applyMatrix4(o.matrixWorld); if (o.name.includes('_col') || o.parent?.name.includes('_col')) col = ge; else vis = ge; });
    for (const k of Object.keys(col.attributes)) if (k !== 'position') col.deleteAttribute(k); 
    kinds[n] = new Kind(n, col, LINES[n]?.map(([x, y, z]) => new V3(x, z, -y)));
    kinds[n].vis = vis; drawn[n] = { geo: vis, c, b, cave: !!LINES[n], list: [], slots: {}, tris: vis.index.count / 3 };
  }), bit(tex('a/sky.jpg', { wrapS: THREE.RepeatWrapping, flipY: true })).then(t => { if (!t) return; skyTex = t; const s = new THREE.Mesh(new THREE.SphereGeometry(400, 32, 20), skyMaterial(t)); s.frustumCulled = false; s.renderOrder = 50; scene.add(s); }),
  bit(tex('a/ground.webp', { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping })).then(t => { if (t) groundU.value = t; }),
  bit(tex('a/rock.webp', { wrapS: THREE.RepeatWrapping, wrapT: THREE.RepeatWrapping })).then(t => { if (t) detailU.value = t; }), sound.load('a/wind.mp3')]);
  const st = pix(renderer, 'stone'); st.ready.then(() => { stoneU.value = st.value; }).catch(e => console.warn('close-up stone: ' + e.message));          // the close-up rock may arrive a moment late: nobody has to wait for it
  const far = await bit(model(gl, 'far')); far.scene.updateMatrixWorld(true); far.scene.traverse(o => { if (!o.isMesh) return; const d = drawn[o.name.replace('_far', '')]; if (d) { d.farGeo = o.geometry.clone().applyMatrix4(o.matrixWorld); d.farTris = d.farGeo.index.count / 3; } });
  decor = new Decor(scene, gl, tex); await bit(decor.load(renderer, pix)); const bare = g => { const b = g.clone(); for (const k of Object.keys(b.attributes)) if (k !== 'position') b.deleteAttribute(k); return b; };
  for (const [k, g] of Object.entries(decor.solidGeo)) { kinds[k] = new Kind(k, bare(g)); kinds[k].prop = k !== 'ahue'; }          // ruins, basalt and the giant tree: solid and hookable
  for (const k of Object.values(kinds)) if (!k.prop && k.name !== 'ahue') { decor.spots(k); await new Promise(r => setTimeout(r, 0)); }          // look for planting places now, not while you are flying
}
// one drawing list per kind of rock, near or far, and biome. Made the first time it is needed
function slot(d, bio, far) { const k = (d.cave ? 9 : bio) + (far ? 'f' : ''); if (d.slots[k]) return d.slots[k]; const max = d.cave ? 9 : far ? 40 : 20, m = new THREE.InstancedMesh(far && d.farGeo || d.geo, rockMaterial(d.c, d.b, bio, { far, cave: d.cave }), max); m.frustumCulled = false; m.count = 0; scene.add(m); return d.slots[k] = { m, max, tris: far && d.farTris || d.tris, n: 0 }; }

/* ------------------------------------------------ things you carry */
const env = new THREE.Scene(); scene.environmentIntensity = 1.1;
const sunLight = new THREE.DirectionalLight(0xfff0dc, 2.6); sunLight.position.copy(SUN).multiplyScalar(50); const hemi = new THREE.HemisphereLight(0xbcd2ff, 0x8d8a88, 1.1), hemiG = new THREE.Color(0x8d8a88), lavaG = new THREE.Color(1.6, .34, .08); scene.add(sunLight, hemi);
const hands = [0, 1].map(i => ({ i, ray: new THREE.Group(), grip: new THREE.Group(), src: null, trig: 0, was: false, tried: 0, grab: false, A: false, B: false, x: 0, y: 0, rope: ropeMesh(), from: new V3(), dir: new V3(1, 0, 0), target: null, tip: 1 }));
const dotGeo = new THREE.RingGeometry(.55, 1, 28), dotIn = new THREE.CircleGeometry(.28, 16);
for (const h of hands) {
  scene.add(h.rope); const mk = g => new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: h.i ? 0xffa21f : 0x35d6ff, transparent: true, opacity: .95, depthTest: false, toneMapped: false })); h.dot = new THREE.Group(); h.dot.add(mk(dotGeo), mk(dotIn)); h.dot.visible = false; h.dot.renderOrder = 60; scene.add(h.dot);
  h.claw = new THREE.Mesh(new THREE.ConeGeometry(.07, .26, 6), new THREE.MeshStandardMaterial({ color: 0x8b9098, metalness: .9, roughness: .35 })); h.claw.visible = false; scene.add(h.claw); dolly.add(h.grip);
}
for (const n of [0, 1]) {                               // the headset tells us which controller is the left and which the right
  const ray = renderer.xr.getController(n), grip = renderer.xr.getControllerGrip(n); dolly.add(ray, grip);
  ray.addEventListener('connected', e => { const s = e.data; if (!s.gamepad || s.hand) return; const h = hands[s.handedness === 'left' ? 0 : 1]; h.src = s; h.ray = ray; if (h.gear) grip.add(h.gear); h.xr = grip; });
  ray.addEventListener('disconnected', e => { for (const h of hands) if (h.src === e.data) { h.src = null; h.trig = 0; rig?.release(h.i); } });
}
const fmt = n => Math.round(n).toLocaleString('en-GB');
const panel = sign(512, 224, .17, (x, w, h, d) => {     // the wrist panel: same look as in the game
  x.fillStyle = 'rgba(6,9,14,.86)'; x.beginPath(); x.roundRect(4, 4, w - 8, h - 8, 26); x.fill(); x.strokeStyle = 'rgba(255,255,255,.14)'; x.lineWidth = 3; x.stroke(); x.fillStyle = '#9fb0c4'; x.font = '600 26px system-ui'; x.fillText('GAS  HEALTH', 30, 48); x.textAlign = 'center'; x.fillStyle = '#35d6ff'; x.fillText(d.region.replace('The ', '').toUpperCase(), w * .62, 48); x.fillStyle = '#9fb0c4'; x.textAlign = 'right'; x.fillText(Math.round(d.health) + '%', w - 30, 48); x.textAlign = 'left';
  const bar = (y, k, col) => { x.fillStyle = 'rgba(255,255,255,.14)'; x.fillRect(30, y, w - 60, 16); x.fillStyle = col; x.fillRect(30, y, (w - 60) * k / 100, 16); }; bar(60, d.gas, d.gas < 25 ? '#ff5a3c' : '#ffa21f'); bar(82, d.health, d.health < 35 ? '#ff3030' : '#7ee07a'); x.fillStyle = '#fff'; x.font = '700 64px system-ui'; x.fillText(fmt(d.dist) + ' m', 30, 160); x.textAlign = 'right'; x.font = '600 34px system-ui'; x.fillText(Math.round(d.speed * 3.6) + ' km/h', w - 30, 152); x.textAlign = 'left'; x.fillStyle = '#9fb0c4'; x.font = '600 24px system-ui'; x.fillText('BEST ' + fmt(d.best) + ' m', 30, 196); x.textAlign = 'right'; x.fillStyle = d.fps < 68 ? '#ff5a3c' : '#7ee0a0'; x.font = '800 40px system-ui'; x.fillText(d.fps + ' fps', w - 30, 200); x.textAlign = 'left';
});
const help = sign(1024, 716, 2.3, (x, w, h, d) => {
  x.fillStyle = 'rgba(6,9,14,.84)'; x.beginPath(); x.roundRect(6, 6, w - 12, h - 12, 44); x.fill(); x.fillStyle = '#ffa21f'; x.font = '800 54px system-ui'; x.fillText(d.title, 60, 96); x.fillStyle = '#fff'; x.font = '600 38px system-ui';
  d.lines.forEach((l, i) => { const y = 176 + i * 73; if (Array.isArray(l)) { x.fillStyle = '#35d6ff'; x.fillText(l[0], 60, y); x.fillStyle = '#fff'; x.fillText(l[1], 330, y); } else { x.fillStyle = '#c9d4e2'; x.fillText(l, 60, y); } });
}); scene.add(help); help.visible = false;
const HOW = [['Trigger', 'point at a rock and hold: rope'], ['Let go', 'on the way up, to fling'], ['A or X', 'gas boost where you look'], ['Grip', 'rope stops pulling, just swing'], ['Sticks', 'left walks, right turns'], ['Y', 'jump to the next biome'], ['Halfsong', 'White ring? Slash! Then keep slashing']];
const veil = veilMesh(); camera.add(veil);

/* ------------------------------------------------ the run */
const S = { first: Q.has('region') ? +Q.get('region') % REGIONS.length : 0, best: 0, dist: 0, state: 'ready', fade: 0, fps: 0, startX: 0 }; try { S.best = +localStorage.getItem('gr_best') || 0; } catch (e) { /* private window: no saved best */ }
const head = new V3(), headQ = new THREE.Quaternion(), look = new V3(), lastHead = new V3(); let headKnown = false, runs = 0;
function newRun() {
  for (const d of Object.values(drawn)) d.list.length = 0; decor.clear(); world = new World(); rig = new Rig(world);
  rig.pulse = (i, s) => { for (const h of hands) if (i === 2 || h.i === i) h.src?.gamepad?.hapticActuators?.[0]?.pulse?.(s, s > .5 ? 70 : 35); }; rig.event = onEvent;
  level = new Level(world, kinds, Q.get('seed') ? +Q.get('seed') : 7 + runs, S.first); decor.biomeAt = x => level.biome(x) % REGIONS.length; runs++; rig.posts = decor.posts; decor.addSolid = (k, p, z) => world.add(kinds[k], p, z); decor.dropSolid = e => world.remove(e);
  level.onAdd = r => { drawn[r.name]?.list.push(r); decor.later(r); }; level.onRemove = r => { const l = drawn[r.name]?.list; if (l) l.splice(l.indexOf(r), 1); decor.undress(r); }; level.onCan = c => decor.can(c); level.onCanGone = c => decor.canGone(c);
  for (const r of [...world.rocks]) level.onAdd(r); level.grow(330); decor.finish();
  const g = world.ray(new V3(1.5, 30, 0), new V3(0, -1, 0), 60); rig.C.set(1.5, g.point.y + .9, 0); rig.safe.copy(rig.C); S.startX = 1.5; S.dist = 0; S.state = 'run'; S.fade = 1; S.ending = 0; bot.next = 1.2; bot.held = [0, 0];
  help.redraw({ title: S.why ? `${S.why}   ·   ${fmt(S.last)} m` : runs > 1 ? `${fmt(S.last)} m   ·   best ${fmt(S.best)} m` : 'HOOK, SWING, LET GO', lines: HOW }); help.visible = true; help.position.set(4.6, rig.C.y + .75, -2.7); help.rotation.y = -Math.PI / 2 + .5; for (const h of hands) { h.rope.visible = h.claw.visible = false; h.was = false; h.tip0 = null; }
  S.why = ''; S.health = 100; S.red = S.sore = 0; S.falls = 0; beast.reset(); place();
}
function onEvent(e, i) { const h = hands[i]; if (e === 'hook') { h.tip = 0; h.shot = h.from.clone(); sound.fire(); setTimeout(() => sound.bite(), 60); } else if (e === 'miss') sound.miss(); else if (e === 'fling') sound.fling(); else if (e === 'land') sound.thud(.5); else if (e === 'bump') sound.thud(.8); }
// Your body is where your head is; the play space moves with it
function readHead() {
  const c = renderer.xr.isPresenting ? renderer.xr.getCamera() : camera; camera.updateMatrixWorld(); const m = renderer.xr.isPresenting ? camera.matrix : camera.matrix; head.setFromMatrixPosition(m).applyAxisAngle(new V3(0, 1, 0), dolly.rotation.y); headQ.setFromRotationMatrix(m).premultiply(dolly.quaternion); look.set(0, 0, -1).applyQuaternion(headQ);
  if (headKnown) { rig.C.x += clamp(head.x - lastHead.x, -.3, .3); rig.C.z += clamp(head.z - lastHead.z, -.3, .3); } lastHead.copy(head); headKnown = true;
}
function place() { dolly.position.set(rig.C.x - lastHead.x, rig.C.y - .85 + (S.dip || 0), rig.C.z - lastHead.z); dolly.updateMatrixWorld(true); }
function turn(a) { dolly.rotation.y += a; readHeadOnly(); place(); }
function readHeadOnly() { head.setFromMatrixPosition(camera.matrix).applyAxisAngle(new V3(0, 1, 0), dolly.rotation.y); lastHead.copy(head); }

/* ------------------------------------------------ input: controllers, or a mouse for testing, or nobody (the computer plays) */
const mouse = { yaw: 0, pitch: 0, keys: {}, b: [0, 0] }, bot = { next: 1, held: [0, 0], hand: 0 }; let playing = false;
renderer.domElement.addEventListener('mousedown', e => { if (!playing) return; if (document.pointerLockElement !== renderer.domElement) renderer.domElement.requestPointerLock?.(); mouse.b[e.button === 2 ? 1 : 0] = 1; }); addEventListener('mouseup', e => mouse.b[e.button === 2 ? 1 : 0] = 0); addEventListener('contextmenu', e => e.preventDefault());
addEventListener('mousemove', e => { if (document.pointerLockElement) { mouse.yaw -= e.movementX * .0022; mouse.pitch = clamp(mouse.pitch - e.movementY * .0022, -1.4, 1.4); } }); addEventListener('keydown', e => mouse.keys[e.code] = 1); addEventListener('keyup', e => mouse.keys[e.code] = 0);
function readHands(dt) {
  const xr = renderer.xr.isPresenting; rig.look.copy(look); rig.move.set(0, 0, 0); rig.eyeUp = xr ? clamp(lastHead.y - .85, .3, 1.05) : .78; let boost = false; const wasA = hands.some(h => h.A);
  if (xr && !AUTO) for (const h of hands) {
    const g = h.src?.gamepad; if (!g) { h.trig = 0; continue; } h.ray.updateMatrixWorld(); h.from.setFromMatrixPosition(h.ray.matrixWorld); h.dir.set(0, 0, -1).transformDirection(h.ray.matrixWorld);
    h.trig = g.buttons[0]?.value || 0; h.grab = !!g.buttons[1]?.pressed; h.A = !!g.buttons[4]?.pressed; const B = !!g.buttons[5]?.pressed; if (B && !h.B && h.i === 1 && S.state === 'run' && S.dist > 5) end(); if (B && !h.B && h.i === 0 && S.state === 'run') { S.first = (S.region + 1) % REGIONS.length; end(); S.ending = .1; } h.B = B; h.x = g.axes[2] || 0; h.y = g.axes[3] || 0;
  } else for (const h of hands) {                       // no headset: both hands point where you look
    const s = h.i ? 1 : -1, side = new V3(-look.z, 0, look.x).normalize(); h.from.copy(rig.C).addScaledVector(side, s * .25).add(new V3(0, .35, 0)).addScaledVector(look, .3); const p = rig.C.clone().add(new V3(0, .75, 0)).addScaledVector(look, 40); h.dir.copy(p).sub(h.from).normalize();
    h.trig = mouse.b[h.i]; h.grab = !!mouse.keys.ControlLeft; h.A = h.i === 1 && !!mouse.keys.Space; h.x = h.y = 0; if (h.i === 0) { h.x = (mouse.keys.KeyD || 0) - (mouse.keys.KeyA || 0); h.y = (mouse.keys.KeyS || 0) - (mouse.keys.KeyW || 0); }
  }
  if (AUTO || !playing) autopilot(dt);
  const L = hands[0], f = new V3(look.x, 0, look.z).normalize(); if (Math.hypot(L.x, L.y) > .18) rig.move.addScaledVector(f, -L.y).addScaledVector(new V3(-f.z, 0, f.x), L.x); if (rig.move.length() > 1) rig.move.normalize();
  const R = hands[1]; if (Math.abs(R.x) > .7 && !R.turned) { R.turned = true; turn(-Math.sign(R.x) * Math.PI / 6); } else if (Math.abs(R.x) < .3) R.turned = false;
  for (const h of hands) {
    boost ||= h.A; rig.reel[h.i] = !h.grab; const on = h.was ? h.trig > .35 : h.trig > .6;
    if (on && !h.was) h.tried = .35; if (on && h.tried > 0 && !rig.hooks[h.i].on) { h.tried -= dt; h.target = rig.aim(h.from, h.dir); if (h.target) { rig.fire(h.i, h.from, h.dir); h.tried = 0; } else if (h.tried <= 0) { rig.pulse(h.i, .15); sound.miss(); } }
    if (!on && h.was) { h.tried = 0; rig.letGo(h.i); } h.was = on;
  }
  if (boost && !wasA && rig.grounded) { rig.V.y = T.jump; rig.grounded = false; sound.fling(); } rig.boost = boost && !(rig.grounded); S.boosting = boost && rig.gas > 0 && !rig.grounded;
}
// A CLUMSY player, for testing: about as good as somebody on their second or third go. Slow to react, aims a little wrong, misses, lets go too early or too late,
// and never cheats. If this one can't get past a place, real people can't either
function clumsy(dt) {
  const C = rig.C, V = rig.V, b = bot, R = Math.random, ahead = level.path(C.x + 35), to = ahead.sub(C).normalize(), yaw = Math.atan2(-to.x, -to.z) + Math.PI / 2, p = Math.asin(clamp(to.y * .6 + .05, -1, 1)); mouse.yaw += (yaw - mouse.yaw) * Math.min(1, dt * 1.6); mouse.pitch += (p - mouse.pitch) * Math.min(1, dt * 1.6);
  for (const h of hands) { h.trig = 0; h.A = false; } hands[0].y = rig.grounded ? -1 : 0; b.wait = (b.wait ?? 1) - dt; b.hold = (b.hold ?? 0) - dt;
  const held = rig.hooks.findIndex(h => h.on); if (held >= 0) { b.had = true; if (b.hold > 0) hands[held].trig = 1; else b.wait = .15 + R() * .45; return; } if (b.had) { b.had = false; b.wait = .12 + R() * .4; }
  b.idle = V.lengthSq() < 4 ? (b.idle || 0) + dt : 0; if (b.idle > 1.5) { hands[1].A = true; if (b.idle > 2.6) b.idle = 0; }          // stood still too long: jump with gas
  b.panic = V.y < -9 ? (b.panic || 0) + dt : 0; if (b.panic > .5 && rig.gas > 5) hands[1].A = true; if (b.wait > 0) return;          // notices that it is falling half a second late, then uses gas
  let best = -1e9, pick = null; const fw = new V3(to.x, 0, to.z).normalize(), P = new V3(); for (const r of world.rocks) { const d = r.centre.distanceTo(C) - r.radius; if (d > 48 || r === level.home) continue; for (const u of [0, .4, .8]) { P.copy(r.centre); P.y += u * r.radius * .6; const q = P.clone().sub(C).normalize(); if (q.dot(fw) < .35) continue; const g = world.ray(C, q, T.range); if (!g || g.dist < 6) continue; const s = -Math.abs(g.point.x - C.x - 26) / 20 + clamp((g.point.y - C.y) / 12, -1.5, 1) - Math.abs(g.point.z - level.path(g.point.x).z) / 30 + R() * .5; if (s > best) { best = s; pick = q; } } }
  const cave = rig.caveAround(C); if (cave) { const a = along(cave.line, C); if (a.long - a.at > 14) { const q = pointOn(cave.line, Math.min(a.at + 20, a.long)).sub(C).normalize(); q.y += .35 + R() * .5; pick = q.normalize(); } }
  if (!pick || R() < .12) { b.wait = .35; return; } const e = .07; pick.add(new V3((R() - .5) * e, (R() - .5) * e, (R() - .5) * e)).normalize(); b.hand = (b.hand || 0) ^ 1; const h = hands[b.hand]; h.from.copy(C); h.dir.copy(pick); h.was = false; h.trig = 1; b.hold = .7 + R() * 1.7; b.wait = .3;
}
// The computer plays: used on the title page, and to test that every stretch can be crossed
function autopilot(dt) {
  if (bot.clumsy) return clumsy(dt);
  const C = rig.C, V = rig.V, ahead = level.path(C.x + 30), to = ahead.sub(C).normalize(); if (!renderer.xr.isPresenting) { const yaw = Math.atan2(-to.x, -to.z) + Math.PI / 2, p = Math.asin(clamp(to.y * .5 + .06, -1, 1)); mouse.yaw += (yaw - mouse.yaw) * Math.min(1, dt * 1.5); mouse.pitch += (p - mouse.pitch) * Math.min(1, dt * 1.5); }
  for (const h of hands) { h.trig = 0; h.A = false; } hands[0].y = rig.grounded ? -1 : 0; bot.next -= dt; const held = rig.hooks.findIndex(h => h.on); const lowP = level.path(C.x).y - 8;
  // not got anywhere for 3 seconds? Let go, turn up and back, and jump with gas
  bot.at ||= C.clone(); if (bot.at.distanceTo(C) > 4) { bot.at.copy(C); bot.stuck = 0; } else bot.stuck = (bot.stuck || 0) + dt; if (bot.stuck > 3) { bot.stuck = 0; bot.at.copy(C); rig.release(0); rig.release(1); bot.hops = bot.last && bot.last.distanceTo(C) < 15 ? bot.hops + 1 : 0; bot.last = C.clone(); V.set(-to.x * 7, T.jump + 7, Math.sign(level.path(C.x).z - C.z || 1) * (bot.hops % 2 ? -1 : 1) * (6 + 5 * Math.min(bot.hops, 4))); rig.grounded = false; bot.next = .9; return; }
  if (held >= 0) { hands[held].trig = 1; return; } if (C.y < lowP && V.y < -6) hands[1].A = true;
  if (bot.next > 0) return; bot.next = .06; if (!rig.grounded && V.y > 1.5 && C.y > lowP && Math.abs(C.z - level.path(C.x).z) < 20) return;
  let best = -1e9, pick = null; const fw = new V3(to.x, 0, to.z).normalize(), sd = new V3(-fw.z, 0, fw.x), P = new V3(); const inCave = rig.caveAround(C);
  if (inCave) { const a = along(inCave.line, C); if (a.long - a.at > 8) for (const up of [.55, .35, .8, .15, 1.2]) for (const s of [22, 14, 30]) { const q = pointOn(inCave.line, Math.min(a.at + s, a.long)).sub(C).normalize(); q.y += up; q.normalize(); const g = world.ray(C, q, T.range); if (!g || g.point.distanceTo(C) < 5) continue; const score = -Math.abs(g.dist - 20) / 20 - Math.abs(up - .5) + (g.point.clone().sub(C).dot(fw) > 4 ? 1 : -2); if (score > best) { best = score; pick = q.clone(); } } }
  if (!pick)
  for (const r of world.rocks) { const d = r.centre.distanceTo(C) - r.radius; if (d > 50 || r.centre.x + r.radius * .5 < C.x + 8 || r === level.home || r.scenery) continue;
    for (const [k, u] of [[0, 0], [0, .5], [.5, .2], [-.5, .2], [0, -.4], [0, .9]]) { P.copy(r.centre).addScaledVector(sd, k * r.radius * .6).addScaledVector(fw, -r.radius * .2); P.y += u * r.radius * .6; const q = P.sub(C).normalize(); if (q.dot(fw) < .25) continue; const g = world.ray(C, q, T.range); if (!g || g.dist < 5) continue;
      const gx = g.point.x - C.x, hi = g.point.y - C.y, want = level.path(g.point.x).y + 10; let s = -Math.abs(gx - 30) / 20 - Math.abs(g.point.y - want) / 14 - Math.abs(g.point.z - level.path(g.point.x).z) / 20; if (hi < 1) s -= 2.5; if (gx < 9) s -= 3; if (r.line) s += 1.2; if (s > best) { best = s; pick = q.clone(); } } }
  if (pick) { bot.hand ^= 1; const h = hands[bot.hand]; h.from.copy(C); h.dir.copy(pick); h.was = false; h.trig = 1; bot.next = .2; } else if (!rig.grounded && V.y < -5) hands[1].A = true;
}
function end() { if (S.state !== 'run') return; S.state = 'over'; S.last = S.dist; if (S.dist > S.best && !AUTO && playing) { S.best = S.dist; try { localStorage.setItem('gr_best', Math.round(S.best)); } catch (e) { /* fine */ } } S.ending = .7; rig.release(0); rig.release(1); }

/* ------------------------------------------------ every frame */
scene.add(panel); const tmp = new V3(), clock = new THREE.Timer(); let left = 0, panelT = 0, frames = 0, fpsT = 0; const fr = new THREE.Frustum(), pm = new THREE.Matrix4(), sph = new THREE.Sphere(), mat = new THREE.Matrix4(), one = new THREE.Quaternion(), sc = new V3(), eye = new V3(), hip = new V3();
function update(dt) {
  timeU.value += dt; if (!renderer.xr.isPresenting) camera.rotation.set(mouse.pitch, mouse.yaw, 0, 'YXZ'); camera.updateMatrix(); readHead(); world.gather(rig.C, 62); readHands(dt);
  left += dt; let n = 0; while (left >= 1 / 120 && n++ < 7) { left -= 1 / 120; if (S.state === 'run') rig.step(1 / 120); else { rig.V.y -= 9.8 / 120; rig.C.addScaledVector(rig.V, 1 / 120); } } if (left > .05) left = 0;
  if (S.state === 'run' && rig.grounded && REGIONS[level.biome(rig.C.x) % REGIONS.length].rock[3].w > .5 && rig.caveAround(rig.C)) { const c = rig.caveAround(rig.C), a = along(c.line, rig.C), to = pointOn(c.line, Math.min(a.at + 16, a.long)).sub(rig.C).normalize(); rig.V.copy(to).multiplyScalar(13); rig.V.y = Math.max(rig.V.y, 10); rig.grounded = false; hurt(6); sound.burn(); }          // lava floor: too hot to stand on. It throws you up and FORWARDS, and costs a little health
  // WEIGHT. rig.load is how hard the rope pulls, in g. Your body sinks a little under it, like knees giving way, and the hand on the rope shakes.
  { const want = -clamp((rig.load - 1) * .009, -.006, .038); S.dipV = (S.dipV || 0) + ((want - (S.dip || 0)) * 90 - (S.dipV || 0) * 13) * dt; S.dip = (S.dip || 0) + S.dipV * dt; S.shake = (S.shake || 0) - dt;
    if (S.shake <= 0) { S.shake = .045; const k = clamp((rig.load - 1.15) / 4.2, 0, 1); if (k > .03) for (const h of hands) { const on = rig.hooks[h.i].on && rig.lead === h.i, a = (on ? .15 + .85 * k : .35 * k * k); if (a > .04) h.src?.gamepad?.hapticActuators?.[0]?.pulse?.(a, 60); } } }
  place(); hunted(dt); S.dist = Math.max(S.dist, rig.C.x - S.startX); level.grow(rig.C.x + 330); level.trim(rig.C.x);
  for (const c of level.cans) if (!c.got && c.pos.distanceTo(rig.C) < 2.6) { c.got = true; rig.gas = Math.min(100, rig.gas + 40); heal(5); rig.pulse(2, .6); sound.can(); decor.canTaken(c); }
  if (S.state === 'run' && rig.C.y < level.path(rig.C.x).y - 46) rescue(); S.sore = (S.sore || 0) + dt; if (S.sore > 7) heal(dt * 1.1); S.red = Math.max(0, (S.red || 0) - dt * 1.7); if (S.state === 'over') { S.ending -= dt; S.fade = Math.min(1, S.fade + dt * 2.2); if (S.ending <= 0 && S.fade >= 1) newRun(); } else S.fade = Math.max(0, S.fade - dt * 1.4);
  if (help.visible && rig.C.distanceTo(help.position) > 45) help.visible = false;
}
// HEALTH. Strikes, falls and lava cost some. At zero the run is over. It grows back slowly when nothing has hurt you for a while, and with every gas cloud
function hurt(n, from, why) { if (S.state !== 'run') return; S.health = Math.max(0, S.health - n); S.sore = 0; S.red = 1; rig.pulse(2, 1); setTimeout(() => rig.pulse(2, .8), 120); sound.thud(1); if (S.health <= 0) { S.why = why ? 'HALFSONG WINS' : 'OUT OF HEALTH'; end(); } }
function heal(n) { S.health = Math.min(100, S.health + n); }
// Fell too deep? A quick blink, and you stand on the nearest island again. It costs health, not the whole run
function rescue() {
  hurt(20); if (S.state !== 'run') return; S.fade = 1; rig.release(0); rig.release(1); let best = 1e9, spot = null; const C = rig.C;
  for (const r of world.rocks) { if (r.line || r.scenery || r.kind.prop || r.centre.x < C.x - 30 || r.centre.x > C.x + 45) continue; const top = r.centre.clone(); top.y += r.radius + 2; const g = world.ray(top, new V3(0, -1, 0), r.radius * 2 + 4); if (!g || g.normal.y < .6) continue; const cost = Math.abs(g.point.x - C.x - 8) + Math.abs(g.point.z - level.path(g.point.x).z) * .6 + Math.abs(g.point.y - level.path(g.point.x).y) * .5; if (cost < best) { best = cost; spot = g.point; } }
  if (!spot) { spot = level.path(C.x + 5); } C.copy(spot); C.y += 1; rig.V.set(0, 0, 0); rig.safe.copy(C); rig.gas = Math.max(rig.gas, 70); rig.grounded = false; S.falls = (S.falls || 0) + 1; beast.calm = 0;
}
// Halfsong: tell him where you are, and tell him when a blade swings at him
const eyes = new V3(), tipA = new V3(), tipB = new V3(), tipL = new V3();
function hunted(dt) {
  eyes.copy(rig.C); eyes.y += rig.eyeUp; beast.skill = S.noSkill ? null : bot.clumsy ? .4 : AUTO || !playing ? .8 : null; beast.update(dt, { rig, world, eyes, running: S.state === 'run', hurt, heal, win: () => { heal(35); rig.gas = 100; S.note = 'HE FLED'; S.noteT = 4; } });
  for (const h of hands) { if (!h.gear || !decor.blade) continue; h.gear.updateWorldMatrix(true, false); tipA.setFromMatrixPosition(h.gear.matrixWorld); tipB.copy(decor.blade).applyMatrix4(h.gear.matrixWorld); dolly.worldToLocal(tipL.copy(tipB)); const fast = h.tip0 ? tipL.distanceTo(h.tip0) / Math.max(dt, .001) : 0; (h.tip0 ||= new V3()).copy(tipL); if ((fast > 2.6 || (!renderer.xr.isPresenting && mouse.keys.KeyE)) && beast.slash(tipA, tipB)) sound.snap(1); }          // a real swing, not just holding the blade there. (Without a headset: the E key)
}
function frame(t, headset, fixed) {
  clock.update(t); const raw = fixed || clock.getDelta(), dt = Math.min(.05, raw); frames++; fpsT += raw; if (fpsT > 1) { S.fps = Math.round(frames / fpsT); if (renderer.xr.isPresenting) { S.secs = (S.secs || 0) + 1; if (S.secs > 8) { S.allT = (S.allT || 0) + fpsT; S.allN = (S.allN || 0) + frames; } } frames = fpsT = 0; if (decor && renderer.xr.isPresenting && !window.__xr) { const aim = renderer.xr.getSession()?.frameRate || 72; if (S.fps < aim - 4) { if (S.fov < 1) { S.fov = Math.min(1, S.fov + .25); renderer.xr.setFoveation(S.fov); } else decor.quality = Math.max(.3, decor.quality - .15); } else if (S.fps > aim - 2) decor.quality = Math.min(1, decor.quality + .03); closeU.value = 30 * decor.quality; } } if (!level) return; update(dt);
  // BIOMES: the stone changes exactly at the border (the middle of a long cave); light and air change little by little as you fly through it
  { const B = level.borders, x = rig.C.x, N = REGIONS.length, R = i => REGIONS[(level.first + i) % N]; let i = 0; while (i < B.length && B[i] < x - 130) i++; setBorder(R(i), R(i + 1), B[i] ?? 1e6);
    let j = 0; while (j < B.length && B[j] + 42 < x) j++; let k = B[j] === undefined ? 0 : clamp((x - B[j] + 42) / 84, 0, 1); k = k * k * (3 - 2 * k); const n = setAir(R(j), R(j + 1), k), me = k > .5 ? j + 1 : j; S.region = (level.first + me) % N; decor.air(S.region, Math.abs(2 * k - 1)); sound.place(regionU.uHeat.value, regionU.uSea.value.y);
    sunLight.intensity = n.light; hemi.intensity = n.amb; sunLight.color.setRGB(...regionU.uLit.value.toArray().map(v => Math.min(1.2, v))); hemi.groundColor.copy(hemiG).lerp(lavaG, regionU.uSea.value.y); }
  const sp = rig.V.length(), v = veil.material.uniforms, want = renderer.xr.isPresenting ? clamp((sp - 18) / 34, 0, .7) : 0; v.amount.value += (want - v.amount.value) * Math.min(1, dt * 5); v.fade.value = S.fade; v.red.value = Math.max(S.red || 0, S.health < 25 ? .28 + .14 * Math.sin(timeU.value * 6) : 0); veil.visible = v.amount.value > .03 || S.fade > .005 || v.red.value > .01;
  for (const h of hands) drawHand(h, dt); sound.air(sp, S.boosting, rig.load); panelT -= dt; if (panelT <= 0) { panelT = .2; panel.redraw({ gas: rig.gas, health: S.health, dist: S.dist, speed: sp, best: S.best, fps: S.fps, region: REGIONS[S.region || 0].name }); if (!renderer.xr.isPresenting) $('hud').textContent = playing || AUTO ? `${fmt(S.dist)} m   ${Math.round(sp * 3.6)} km/h   gas ${Math.round(rig.gas)}%   health ${Math.round(S.health)}%` : ''; }
  if (!renderer.xr.isPresenting) for (const h of hands) { if (!h.gear) continue; if (h.gear.parent !== camera) { camera.add(h.gear); } const k = h.i ? 1 : -1; h.gear.position.set(k * .34, -.34, -.45); h.gear.rotation.set(.75, k * .22, 0); }
  else for (const h of hands) if (h.gear && h.xr && h.gear.parent !== h.xr) { h.xr.add(h.gear); h.gear.position.set(0, 0, 0); h.gear.rotation.set(0, 0, 0); }
  { const h = hands[0]; h.gear.updateWorldMatrix(true, false); tmp.setFromMatrixPosition(h.gear.matrixWorld); panel.position.copy(tmp); tmp.sub(eye).normalize(); panel.position.addScaledVector(tmp, -.07); panel.position.y -= .10; panel.lookAt(eye); panel.visible = renderer.xr.isPresenting; }
  decor.arms(hands, headQ, eye, dt, renderer.xr.isPresenting); drawRocks(); sound.ear(eye, headQ); beast.show(fr, headQ); if (S.state === 'run') decor.brush(rig, dt, v => { sound.snap(v); rig.pulse(2, .25 + v * .5); }); decor.frame(dt, fr, eye, rig, look); S.all = S.tris + (decor.tris || 0); renderer.render(scene, camera);
}
function drawHand(h, dt) {
  const H = rig.hooks[h.i], aimOn = !H.on && S.state === 'run' && (playing || AUTO); h.aimT = (h.aimT || 0) - dt; if (aimOn && h.aimT <= 0) { h.aimT = .04; h.target = rig.aim(h.from, h.dir); }
  h.dot.visible = aimOn && !!h.target && playing; if (h.dot.visible) { const d = h.target.point.distanceTo(eye); h.dot.position.copy(h.target.point).addScaledVector(h.target.normal, .05); h.dot.quaternion.copy(headQ); h.dot.scale.setScalar(d * .014 + .03); }
  if (H.on) { h.tip = Math.min(1, h.tip + dt * 150 / Math.max(5, H.anchor.distanceTo(rig.C))); const f = new V3(look.x, 0, look.z).normalize(); hip.copy(rig.C).addScaledVector(new V3(-f.z, 0, f.x), h.i ? .2 : -.2); hip.y += .08; const u = h.rope.material.uniforms; u.a.value.copy(hip); u.b.value.copy(hip).lerp(H.anchor, h.tip); const slack = Math.max(0, H.len - H.anchor.distanceTo(rig.C)); u.sag.value = h.tip < 1 ? .3 : Math.min(5, .12 + Math.sqrt(slack) * .8) * (rig.lead === h.i ? .35 : 1); u.hum.value = h.tip < 1 ? .02 : Math.min(.006, rig.tension[h.i] * .004); h.rope.visible = true; h.claw.visible = true; h.claw.position.copy(u.b.value); h.claw.quaternion.setFromUnitVectors(new V3(0, 1, 0), H.anchor.clone().sub(hip).normalize()); }
  else if (h.rope.visible) { h.tip -= dt * 5; if (h.tip <= 0) { h.rope.visible = h.claw.visible = false; } else { const u = h.rope.material.uniforms; u.a.value.copy(rig.C); u.b.value.lerp(rig.C, Math.min(1, dt * 14)); u.sag.value = 1.2; h.claw.position.copy(u.b.value); } }
}
function drawRocks() {                                  // only send the headset what is in front of you, nearest first
  const c = renderer.xr.isPresenting ? renderer.xr.getCamera() : camera; camera.updateMatrixWorld(true); eye.setFromMatrixPosition(camera.matrixWorld); const P = renderer.xr.isPresenting && c.projectionMatrix.elements[0] ? c.projectionMatrix : camera.projectionMatrix; pm.copy(camera.matrixWorld).invert().premultiply(P); fr.setFromProjectionMatrix(pm); S.tris = 0;
  for (const [n, d] of Object.entries(drawn)) { const k = kinds[n]; for (const t of Object.values(d.slots)) t.n = 0;
    for (const r of d.list) { const s = r.scale; sph.set(r.centre, k.radius * s * 1.05 + 1.5); r.d = r.centre.distanceTo(eye); r.v = fr.intersectsSphere(sph) && r.d < (r.giant ? 620 : 420); if (r.bio === undefined) r.bio = decor.biomeAt(r.centre.x); } d.list.sort((a, b) => a.d - b.d);
    for (const r of d.list) { if (!r.v) continue; const near = r.d - k.radius * r.scale < (r.giant ? 70 : d.cave ? 60 : r.scenery ? 14 : 26) * (.5 + .5 * decor.quality), t = slot(d, r.bio, !near); if (t.n >= t.max) continue; t.m.setMatrixAt(t.n++, mat.compose(r.pos, one, sc.setScalar(r.scale))); }
    for (const t of Object.values(d.slots)) { t.m.count = t.n; t.m.visible = t.n > 0; if (t.n) t.m.instanceMatrix.needsUpdate = true; S.tris += t.n * t.tris; } }
}

/* ------------------------------------------------ start */
const say = t => $('say').textContent = t;
// after a run: was it smooth? Then give each eye more dots next time. Was it slow? Then fewer
function learn(aim) {
  if (!S.allT || S.allT < 15) return; const avg = S.allN / S.allT, was = sharp; if (avg > aim - 2 && decor.quality > .9 && S.fov < .6) sharp = Math.min(1.3, sharp + .1); else if (avg < aim - 6) sharp = Math.max(.7, sharp - .12);
  try { localStorage.setItem('gr_sharp', sharp.toFixed(2)); } catch (e) { /* fine */ } setTimeout(() => { try { renderer.xr.setFramebufferScaleFactor(+(Q.get('res') || sharp)); } catch (e) { /* next time */ } }, 400); say(`Last run: ${Math.round(avg)} pictures a second at ${Math.round(was * 100)}% sharpness. Next run: ${Math.round(sharp * 100)}%.`);
}
const DRAGON = ['roar', 'strike', 'snap', 'breathout', 'breathin', 'stomp', 'land', 'rubble', 'wingbeat', 'song'].map(n => 'hs_' + n);
async function enter() {
  try {
    sound.start().then(() => sound.ready(DRAGON)); const s = await navigator.xr.requestSession('immersive-vr', { requiredFeatures: ['local-floor'], optionalFeatures: ['bounded-floor'] }); mouse.yaw = mouse.pitch = 0; playing = true; await renderer.xr.setSession(s); S.fov = .35; renderer.xr.setFoveation(S.fov); S.secs = S.allT = S.allN = 0; try { const r = s.supportedFrameRates; if (r && s.updateTargetFrameRate) await s.updateTargetFrameRate([...r].includes(72) ? 72 : r[0]); } catch (e) { /* keep the headset's own rate */ }
    document.body.classList.add('in'); headKnown = false; runs = 0; newRun(); s.addEventListener('end', () => { learn(s.frameRate || 72); playing = false; headKnown = false; camera.position.set(0, 1.6, 0); document.body.classList.remove('in'); newRun(); });
  } catch (e) { say('The headset said no: ' + e.message); }
}
(async () => {
  const ok = navigator.xr && await navigator.xr.isSessionSupported('immersive-vr').catch(() => false);
  try { await load(); } catch (e) { say('Something did not load: ' + e.message); throw e; }
  hands.forEach(h => { h.gear = decor.gear(h.i); if (h.xr) h.xr.add(h.gear); });
  newRun(); renderer.setAnimationLoop(frame); $('load').remove(); pumpPix(renderer);
  // Halfsong is big, so he loads last and joins in when he is ready. You can switch him off on the page
  try { beast.on = Q.get('dragon') !== '0' && localStorage.getItem('gr_dragon') !== '0'; } catch (e) { /* fine */ } const db = $('dragon'), tell = () => { db.textContent = `Halfsong hunts you: ${beast.on ? 'yes' : 'no'}`; db.setAttribute('aria-pressed', beast.on); }; tell(); db.hidden = false; db.onclick = () => { beast.on = !beast.on; try { localStorage.setItem('gr_dragon', beast.on ? '1' : '0'); } catch (e) { /* fine */ } tell(); beast.reset(); };
  beast.load(renderer, pix, model, gl).catch(e => console.warn('Halfsong did not load: ' + e.message)); const b = $('go'); b.hidden = false;
  if (ok) { b.textContent = 'Enter VR'; b.onclick = enter; say('Put both controllers in your hands first.'); }
  else { b.textContent = 'Play with a mouse'; b.onclick = () => { playing = true; sound.start().then(() => sound.ready(DRAGON)); mouse.yaw = mouse.pitch = 0; document.body.classList.add('in'); runs = 0; newRun(); }; say('To play in VR, open this same page in the Browser app on your Quest.'); }
  document.querySelectorAll('#pick button').forEach((e, i) => { e.textContent = REGIONS[i].name.replace('The ', ''); const on = () => document.querySelectorAll('#pick button').forEach((x, j) => x.setAttribute('aria-pressed', j === S.first)); on(); e.onclick = () => { S.first = i; on(); runs = 0; newRun(); }; }); $('pick').hidden = false;
  window.GR = { S, beast, pix: pixInfo, stone: stoneU, close: closeU, drawn, get rig() { return rig; }, get level() { return level; }, get world() { return world; }, renderer, hands, newRun, scene, mouse, camera, dolly, decor, ready: true, draw: () => frame(performance.now()), kinds, Box3: THREE.Box3, oldLines: Object.fromEntries(Object.entries(LINES).map(([k, l]) => [k, kinds[k].cave])), step: dt => frame(performance.now(), null, dt), bot,
    // play a stretch without drawing it: proof that it can be crossed, and how long the thinking takes
    sim(secs, draw) { const out = { runs: [], gas: [], worst: 0, slow: 0 }; let x = 0, airT = 0, hooks = 0, was = 0, top = 0, sum = 0; const n = secs * 72; for (let i = 0; i < n; i++) { const a = performance.now(); camera.rotation.set(mouse.pitch, mouse.yaw, 0, 'YXZ'); update(1 / 72); const ms = performance.now() - a; sum += ms; out.worst = Math.max(out.worst, ms); if (ms > 4) out.slow++; top = Math.max(top, rig.V.length()); const on = rig.hooks.some(h => h.on); if (on && !was) hooks++; was = on; if (S.state === 'over' && x >= 0) { out.runs.push(Math.round(S.dist) + 'm@' + Math.round(i / 72) + 's ' + [rig.C.x, rig.C.y, rig.C.z].map(Math.round)); x = -1; } if (S.state === 'run') x = S.dist; if (i % 720 === 0) out.gas.push(Math.round(rig.gas)); } out.now = Math.round(S.dist); out.hooks = hooks; out.top = Math.round(top); out.mean = +(sum / n).toFixed(2); out.worst = Math.round(out.worst); return out; } };
})();
