// beast.js - Halfsong: a 46 metre dragon who hunts you through the run, and fights you face to face.
//
// HOW TO READ IT (beginner notes)
// - THE HUNT (the same rules as GRChaser.cpp in the PC game): he is there from the start. Swing cleanly and he drops back. Every stumble (you hit a rock,
//   stand about, or crawl along) brings him to your shoulder. Stumble again while he is there and he comes for you.
// - HIS BRAIN has three moods: 'fly' (steer towards the spot he wants), 'leap' (jump on to a rock he has picked), 'run' (gallop along that rock).
// - A FIGHT: he rushes past you, turns round in front of you, and strikes three or four times. Every strike has a wind-up with a red ring on the part that
//   is coming. When the ring turns white, slash: he is knocked aside and hangs there dazed, and every slash until he wakes up hurts him.
//   Too late, and the strike really lands: you lose health.
// - His body is in body.js. This file only says where his shoulders, head, claws and tail should go.
//
// From top to bottom: numbers -> how he is drawn -> loading -> helpers -> the hunt -> his brain -> THE FIGHT -> breath, feet, stones -> every frame
import * as THREE from 'three';
import { mistU, regionU, timeU } from './look.js';
import { AIR } from './skin.js';
import { DragonBody } from './body.js';

const V3 = THREE.Vector3, Q4 = THREE.Quaternion, UP = new V3(0, 1, 0);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }, any = (a, b) => a + Math.random() * (b - a);

/* ------------------------------------------------ the numbers you can play with */
export const HUNT = {
  closeGap: 3.8,        // his nose is this far behind you after a stumble
  slowGap: 9,           // when you crawl along ...
  fastGap: 42,          // ... and when you fly
  calm: 7,              // this many seconds of clean swinging shake him off
  first: 16,            // seconds before the first fight
  every: [17, 28],      // seconds of peace between two fights
  topSpeed: 42, strength: 42,       // how fast he is, and how hard he can turn. Less strength = heavier
  runFor: 2.6,          // how long he likes to stay on one rock
  rockLove: .85,        // 0 = only flies, 1 = goes for every rock he can reach
  strikes: 3,           // how often he strikes in one fight
  open: .62,            // the ring is white this long before the strike lands ...
  late: .14,            // ... and this long after
  dazed: 1.7,           // how long he hangs there after you beat a strike
  life: 12,             // slashes it takes to drive him off for a long time
  room: 2.3,            // the comfort rule: his neck and back stay this far from your eyes, in metres
};
// THE STRIKES, drawn like cards from a shuffled pack. from = where the part starts, seen from you: how far ahead, to your right, and up.
// wind = how long the wind-up lasts, hurt = the health it costs you
const STRIKES = [
  { name: 'Bite from the left', kind: 'bite', from: [9.0, -4.2, 1.6], wind: 1.15, hurt: 20 }, { name: 'Bite from the right', kind: 'bite', from: [9.0, 4.2, 1.6], wind: 1.15, hurt: 20 },
  { name: 'Bite from above', kind: 'bite', from: [9.0, .8, 4.0], wind: 1.2, hurt: 18 }, { name: 'Bite from below', kind: 'bite', from: [8.5, -.8, -3.6], wind: 1.2, hurt: 18 },
  { name: 'Corkscrew bite', kind: 'bite', spin: 1, from: [10.5, .5, 2.0], wind: 1.25, hurt: 22 },
  { name: 'Claw, left to right', kind: 'claw', side: -1, wind: 1.25, hurt: 16 }, { name: 'Claw, right to left', kind: 'claw', side: 1, wind: 1.25, hurt: 16 },
  { name: 'Tail, left to right', kind: 'tail', side: -1, wind: 1.7, hurt: 18 }, { name: 'Tail, right to left', kind: 'tail', side: 1, wind: 1.7, hurt: 18 },
  { name: 'Roar', kind: 'roar', from: [5.6, 0, .9], wind: 1.4, hurt: 10 } ];
const SHOULDERS = 3.5, NOSE = 12.6, STEP = .35;          // how high his shoulders are when he stands, how far his nose is ahead of them, how finely his trail is written down

/* ------------------------------------------------ how he is drawn: one cheap sun, shade from the sky, bumps, mist, and a lamp on the part that strikes */
const lampU = { uLamp: { value: new V3() }, uLampC: { value: new V3() }, uFill: { value: 0 }, uWind: { value: new V3() }, uPain: { value: 0 }, uAt: { value: new V3() }, bones: { value: null } };
function beastMaterial(c, n, w, hair) {
  return new THREE.ShaderMaterial({ defines: hair ? { HAIR: 1 } : {}, side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, ...lampU, uTime: timeU, map: c, nmap: n, wing: w },
    vertexShader: `${AIR} uniform highp sampler2D bones; uniform vec3 uWind, uAt; uniform float uTime; attribute vec4 skinIndex, skinWeight;
    mat4 bone(float j){ int k = int(j + .5); vec4 a = texelFetch(bones, ivec2(0, k), 0), b = texelFetch(bones, ivec2(1, k), 0), c = texelFetch(bones, ivec2(2, k), 0); return mat4(a.x, b.x, c.x, 0., a.y, b.y, c.y, 0., a.z, b.z, c.z, 0., a.w, b.w, c.w, 1.); }
    varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    #ifndef HAIR
      attribute vec4 _part;
    #endif
    void main(){ vUv = uv; vNew = 0.;
      #ifndef HAIR
        vNew = _part.x;
      #endif
      // each point is pulled by up to four joints. The joints already know where they are in the world
      mat4 B = skinWeight.x * bone(skinIndex.x) + skinWeight.y * bone(skinIndex.y); if (skinWeight.z > 0.) B += skinWeight.z * bone(skinIndex.z) + skinWeight.w * bone(skinIndex.w);
      vec3 w = (B * vec4(position, 1.)).xyz / max(.5, skinWeight.x + skinWeight.y + skinWeight.z + skinWeight.w) + uAt;          // (measured from his shoulders, so it stays exact however far you have come)
      #ifdef HAIR
        float tip = uv.y * uv.y; vec3 n0 = mat3(B) * normal; w += (uWind * .55 + n0 * sin(uTime * 9. + position.z * 2.1 + position.x * 9.) * .05 * (1. + length(uWind))) * tip;          // the mane streams back and flutters, the tips most
      #endif
      vW = w; vN = mat3(B) * normal; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `uniform sampler2D map, nmap, wing; uniform vec3 uLit, uShade, uSun, uMist, uLamp, uLampC; uniform float uGlow, uFill, uPain; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    void main(){ vec3 N = normalize(vN), v = normalize(cameraPosition - vW), L;
      #ifdef HAIR
        vec4 t = texture2D(map, vUv); if (t.a < .38) discard; vec3 c = t.rgb * 1.12; float through = .35; if (dot(N, v) < 0.) N = -N;
      #else
        vec2 dx = dFdx(vUv), dy = dFdy(vUv); vec3 px = dFdx(vW), py = dFdy(vW); vec3 c; float through = 0.;
        if (vNew > .5) { c = texture2D(wing, vUv).rgb; through = vUv.y < .625 ? .85 : 0.; if (!gl_FrontFacing) N = -N; }
        else { c = texture2D(map, vUv).rgb; if (!gl_FrontFacing) N = -N; vec3 b = texture2D(nmap, vUv).xyz * 2. - 1.; b.xy *= 1.7;          // the fine bumps: scales, creases, fur
          float d = dx.x * dy.y - dx.y * dy.x; if (abs(d) > 1e-12) { vec3 T = (px * dy.y - py * dx.y) / d, B = (py * dx.x - px * dy.x) / d; T = normalize(T - N * dot(N, T)); B = normalize(B - N * dot(N, B)); N = normalize(N * b.z + T * b.x + B * b.y); } }
      #endif
      float s = dot(N, uSun), lit = max(s, 0.) + through * max(-s, 0.) * .75;          // thin skin and hair let the sun through from behind
      c = c * c * (1.55 - .55 * c); L = uLit * (lit * .96 + .04) + uShade * (.36 + .24 * N.y) + uFill * vec3(.13, .15, .18) * max(dot(N, v), 0.);          // (darker creases and a softer white, so you can see his muscles)
      if (through > .5) c *= mix(vec3(1.), vec3(1.06, .90, .84), step(s, 0.) * .8);
      vec3 l = uLamp - vW; float far = length(l); L += uLampC * (.35 + .65 * max(dot(N, l / far), 0.)) * exp(-far * .42);
      c *= L; c += uLit * pow(1. - abs(dot(N, v)), 4.) * .12; c = mix(c, c * vec3(1.25, .55, .50), uPain * .7); c = mix(c, .74 + .26 * (1. - exp(-(c - .74) * 3.5)), step(.74, c));          // white fur levels off softly instead of burning out
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }` });
}
// breath and dust: soft round clouds that always face you
function puffMesh(n) {
  const g = new THREE.InstancedBufferGeometry().copy(new THREE.PlaneGeometry(1, 1)); const at = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4), tint = new THREE.InstancedBufferAttribute(new Float32Array(n * 4), 4); g.setAttribute('at', at); g.setAttribute('tint', tint); g.instanceCount = 0;
  const m = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...mistU, ...regionU },
    vertexShader: `${AIR} attribute vec4 at, tint; varying vec2 q; varying vec4 vT, vF; varying float vS; uniform vec3 uLit, uShade; void main(){ q = uv * 2. - 1.; vS = fract(tint.a * 7.3); float a = vS * 6.28 + tint.a; vec2 o = mat2(cos(a), sin(a), -sin(a), cos(a)) * position.xy * at.w; vec3 r = vec3(viewMatrix[0][0], viewMatrix[1][0], viewMatrix[2][0]), u = vec3(viewMatrix[0][1], viewMatrix[1][1], viewMatrix[2][1]); vec3 w = at.xyz + r * o.x + u * o.y; vF = air(w, cameraPosition); vT = vec4(tint.rgb * (uLit * .55 + uShade * .6), fract(tint.a)); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `varying vec2 q; varying vec4 vT, vF; varying float vS; void main(){ float r = length(q); float lump = sin(q.x * 5. + vS * 20.) * sin(q.y * 6. + vS * 9.) * .13 + sin(q.x * 11. - q.y * 9. + vS * 5.) * .05; float a = smoothstep(1., .15, r + lump) * vT.a; if (a < .01) discard; gl_FragColor = vec4(vT.rgb * vF.a + vF.rgb, a); }` }));
  m.frustumCulled = false; m.renderOrder = 54; return m;
}
// the ring that shows what is coming. Red = get ready, white = slash now. It closes in on the part as the moment comes
function ringMesh() {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.ShaderMaterial({ transparent: true, depthWrite: false, depthTest: false, blending: THREE.AdditiveBlending, uniforms: { uC: { value: new V3(1, .1, .05) }, uK: { value: 0 }, uOpen: { value: 0 } },
    vertexShader: 'varying vec2 q; void main(){ q = uv * 2. - 1.; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
    fragmentShader: 'varying vec2 q; uniform vec3 uC; uniform float uK, uOpen; void main(){ float r = length(q), at = mix(.94, .34, uK), w = fwidth(r) * 1.5; float ring = smoothstep(.035 + w, .035 - w, abs(r - at)), still = smoothstep(.022 + w, .022 - w, abs(r - .34)), glow = exp(-r * r * 9.) * mix(.16, .22, uOpen); gl_FragColor = vec4(uC * (ring * (1. - uOpen) + still + glow), 1.); }' }));
  m.visible = false; m.renderOrder = 61; m.frustumCulled = false; return m;
}

/* ------------------------------------------------ Halfsong */
export class Halfsong {
  constructor(scene, sound) { Object.assign(this, { scene, sound, on: true, ready: false, state: 'waiting', gap: 999, skill: null, beaten: 0, caught: 0, cuts: 0, fights: 0, nearest: 99, note: [], landings: 0, footfalls: 0 }); }

  async load(renderer, pix, model, gl) {
    const [c, n, w, h] = ['halfsong_c', 'halfsong_n', 'halfsong_w', 'halfsong_h'].map(x => pix(renderer, x)), [g] = await Promise.all([model(gl, 'halfsong'), c.ready, n.ready, w.ready, h.ready]);
    this.body = new DragonBody(g.scene.userData.joints, g.scene.userData.at); lampU.bones.value = this.body.tex; this.meshes = [];
    g.scene.traverse(o => { if (!o.isMesh) return; const hair = o.name.includes('hair'); o.material = beastMaterial(hair ? h : c, n, w, hair); o.frustumCulled = false; o.matrixAutoUpdate = false; this.meshes.push(o); }); for (const m of this.meshes) { m.visible = false; this.scene.add(m); }
    this.puffs = puffMesh(36); this.ring = ringMesh(); this.scene.add(this.puffs, this.ring); this.puff = Array.from({ length: 36 }, () => ({ at: new V3(), go: new V3(), withYou: new V3(), age: 9, life: 1 })); this.nextPuff = 0;
    const sg = new THREE.IcosahedronGeometry(1, 0), sm = new THREE.ShaderMaterial({ uniforms: { ...mistU, ...regionU }, vertexShader: `${AIR} uniform vec3 uLit, uShade; varying vec3 vC; varying vec4 vF; void main(){ vec3 n = normalize(mat3(instanceMatrix) * normal), w = (instanceMatrix * vec4(position, 1.)).xyz; vC = vec3(.46, .39, .33) * (uLit * max(dot(n, uSun), 0.) + uShade * .5); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`, fragmentShader: 'varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }' });
    this.stones = new THREE.InstancedMesh(sg, sm, 30); this.stones.frustumCulled = false; this.stones.count = 0; this.scene.add(this.stones); this.stone = Array.from({ length: 30 }, () => ({ at: new V3(), go: new V3(), spin: new V3(), size: new V3(), age: 9 })); this.nextStone = 0;
    const v = () => new V3(); Object.assign(this, { P: v(), V: v(), nose: new V3(1, 0, 0), top: UP.clone(), travel: new V3(1, 0, 0), eyes: v(), aim: v(), aimTop: v(), aimV: v(), leapP: v(), leapV: v(), leapTop: v(), path: [], lastGoing: v(), A: v(), F: new V3(1, 0, 0), R: new V3(0, 0, 1), rel: v(), relV: v(), hit: v(), part: v(), was: [v(), v(), v(), v()], smash: 0 });
    // the message to his body, filled in anew for every picture
    this.D = { P: this.P, V: this.V, nose: this.nose, top: this.top, path: this.path, trail: 1, curl: 0, bend: 0, side: .2, lift: .16, rate: 3, headTo: v(), look: v(), snap: 0, bite: 0, roll: 0, effort: .5, fold: 0, raise: 0, legs: 'air', hand: [{ p: v(), w: 0, dir: v(), up: v() }, { p: v(), w: 0, dir: v(), up: v() }], tail: { p: v(), w: 0 }, eyes: this.eyes, room: HUNT.room, ground: (p, dir, far) => this.w.ray(p, dir, far)?.point };
    this.life = HUNT.life; this.ready = true; this.reset();
  }
  // a new run: he waits until you have left the first island
  reset() { if (!this.ready) return; this.state = 'waiting'; this.clock = 0; this.hide(); this.pack = []; this.close = this.pounce = false; this.gap = 999; for (const x of this.puff) x.age = 9; for (const x of this.stone) x.age = 9; this.sound.song?.(0); this.travel.set(1, 0, 0); this.startX = null; this.life = HUNT.life; this.fightsNow = 0; }
  hide() { for (const m of this.meshes) m.visible = false; this.shown = false; this.ring.visible = false; lampU.uLampC.value.setScalar(0); lampU.uFill.value = 0; lampU.uPain.value = 0; }

  /* ------------------------------ small helpers */
  at(name, out = new V3()) { return this.body.at(name, out); }
  get busy() { return this.state === 'arriving' || this.state === 'facing' || this.state === 'striking' || this.state === 'dazed'; }
  until() { return this.state === 'striking' ? this.wind - this.clock : 99; }
  open() { const u = this.until(); return (u < HUNT.open && u > -HUNT.late && !this.landedHit) || this.state === 'dazed'; }
  place(f, r, u, out = new V3()) { return out.copy(this.A).addScaledVector(this.F, f).addScaledVector(this.R, r).addScaledVector(UP, u); }          // a spot seen from you: ahead, to your right, up
  free(a, b, wide = 0) {          // is the way from a to b open? One line, or three for something wide
    const d = b.clone().sub(a), L = d.length(); if (L < .1) return true; d.divideScalar(L); if (this.w.ray(a, d, L)) return false; if (!wide) return true;
    const s = new V3().crossVectors(d, Math.abs(d.y) > .9 ? new V3(1, 0, 0) : UP).normalize().multiplyScalar(wide); return !this.w.ray(a.clone().add(s), d, L) && !this.w.ray(a.clone().sub(s), d, L);
  }
  way(out = new Q4()) { const z = this.travel.clone().negate(), x = new V3().crossVectors(this.travel, UP).normalize(), y = new V3().crossVectors(z, x); return out.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); }
  say(what, where, loud = 1, pitch = 1) { this.sound.from?.('hs_' + what, where, loud, pitch * any(.94, 1.06)); }
  caveSoon(ahead) { const x = this.rig.C.x; if (this.rig.caveAround(this.rig.C)) return true; for (const r of this.w.rocks) if (r.line && r.line[0].x - x < ahead && r.line[r.line.length - 1].x > x) return true; return false; }

  /* ------------------------------ THE HUNT */
  stumble(why) {
    if (this.state !== 'hunting' || this.sinceStumble < 1.5) return; this.sinceStumble = 0; this.calm = 0; this.stumbles++; this.note.push(why);
    if (this.close && this.closeFor > 1.5 && this.rest < HUNT.every[0] - 8) { this.pounce = true; return; }          // a second mistake with him right behind you (but he gives you nine seconds to breathe after a fight)
    if (!this.close) { this.close = true; this.closeFor = 0; } this.spot = 'behind'; this.spotFor = 0; this.say('snap', this.at('head'));
  }
  hunt(dt) {
    const r = this.rig, going = r.V, sp = going.length(); this.sinceStumble += dt; this.rest -= dt; this.yourSpeed += (going.x - this.yourSpeed) * Math.min(1, dt * .7);
    if (dt < .06 && this.lastGoing.length() > 13 && this.lastGoing.length() - sp > 7.5 && !r.hooks.some(h => h.on && h.vault)) this.stumble('you hit a rock'); this.lastGoing.copy(going);
    this.landed = r.grounded ? this.landed + dt : 0; if (this.landed > 1.2) { this.stumble('you stand about'); this.landed = -1.5; }
    this.slow = this.yourSpeed < 6.5 ? this.slow + dt : 0; if (this.slow > 2.5) { this.stumble('you are too slow'); this.slow = 0; }
    this.closeFor += dt; this.calm = this.yourSpeed > 9.5 && this.landed <= 0 ? this.calm + dt : 0; if (this.close && !this.pounce && this.calm > HUNT.calm) this.close = false;          // shaken off
    if (this.rest <= 0) this.pounce = true; if (this.pounce && !this.caveSoon(75) && !(r.grounded && this.landed < 1)) this.fight();          // he needs room: never just before a cave
  }

  /* ------------------------------ HIS BRAIN */
  goal() {          // the spot he wants his shoulders to be
    const q = this.way(), want = this.close ? HUNT.closeGap : mix(HUNT.slowGap, HUNT.fastGap, clamp((this.yourSpeed - 7) / 16, 0, 1)), p = new V3(), s = this.spot;
    if (s === 'left' || s === 'right') p.set((s === 'left' ? -1 : 1) * (19 + Math.abs(this.side)), this.high, -9 - this.high); else if (s === 'above') p.set(this.side * .5, 17, -10); else if (s === 'ahead') p.set(this.side * 1.6, 7 + this.high, -46); else p.set(this.side * (this.close ? .5 : 1), (this.close ? 2.6 : 5) + this.high, want + NOSE); return p.applyQuaternion(q).add(this.eyes);
  }
  think(dt) {
    this.spotFor += dt; const cave = this.rig.caveAround(this.rig.C);
    if (this.spotFor > this.spotTime || (cave && this.spot !== 'behind')) {          // a new idea every few seconds. He likes to be where you can see him: ahead, going from rock to rock
      this.spotFor = 0; const d = Math.random(); this.spot = this.close || cave ? 'behind' : d < .46 ? 'ahead' : d < .66 ? 'left' : d < .86 ? 'right' : d < .93 ? 'above' : 'behind'; this.spotTime = this.close ? any(1.4, 2.6) : this.spot === 'above' ? 3 : any(4, 7); this.side = any(-8, 8) * (cave ? .2 : 1); this.high = any(-2.5, 3.5) * (cave ? .2 : 1); }
    const goal = this.goal(); this.mindFor += dt;
    if (this.mind === 'fly') { this.fly(dt, goal); this.lookAgain -= dt; if (this.mindFor > .5 && this.lookAgain <= 0) { this.lookAgain = .2; if (Math.random() < HUNT.rockLove) this.pickRock(goal); } }
    else if (this.mind === 'leap') {          // one smooth curve from where he is to the rock, decided once. It knows the start, the end, and the speed at both
      const t = Math.min(1, this.mindFor / this.leapTime), T = this.leapTime, was = this.P.clone(), t2 = t * t, t3 = t2 * t; this.P.set(0, 0, 0).addScaledVector(this.leapP, 2 * t3 - 3 * t2 + 1).addScaledVector(this.leapV, (t3 - 2 * t2 + t) * T).addScaledVector(this.aim, 3 * t2 - 2 * t3).addScaledVector(this.aimV, (t3 - t2) * T);
      if (dt > 1e-4) this.V.copy(this.P).sub(was).divideScalar(dt); this.top.copy(this.leapTop).lerp(this.aimTop, smooth(.25, .95, t)).normalize();
      if (t >= 1) { this.V.copy(this.aimV); this.top.copy(this.aimTop); this.mind = 'run'; this.mindFor = 0; this.landings++; this.thump(this.P.clone().addScaledVector(this.top, -SHOULDERS), this.top, 1); }          // eleven tonnes of dragon on one rock
    } else this.run(dt, goal);
    this.nose.lerp(this.V.clone().normalize(), Math.min(1, dt * 5)).normalize();
    // Lost? If he is far off and you aren't looking, he picks up your trail again well behind you
    const off = this.P.distanceTo(this.eyes); this.hidden = off > 150 ? this.hidden + dt : 0; if (this.hidden > 1 && this.P.clone().sub(this.eyes).dot(this.rig.look) < 0) this.appear(70, 15, this.rig.V);
  }
  appear(back, high, speed) { this.P.copy(this.eyes).addScaledVector(this.travel, -back); this.P.y += high; this.V.copy(speed); this.nose.copy(this.travel); this.top.copy(UP); this.path.length = 0; this.mind = 'fly'; this.mindFor = this.hidden = 0; this.body.fresh = true; }
  fly(dt, goal) {
    const r = this.rig, v = r.V.length(), want = r.V.clone().multiplyScalar(.85).addScaledVector(goal.clone().sub(this.P), this.close ? 1.5 : .95); want.clampLength(0, Math.max(HUNT.topSpeed, v + 15)); const ahead = want.dot(this.travel); if (ahead < 5) want.addScaledVector(this.travel, 5 - ahead);          // a body this long never stops dead
    // ROCK AHEAD? Feel along the way he wants to go (20 times a second). If it is blocked, try ways round and keep the one that bends his course least
    this.feel -= dt; if (this.feel <= 0) {
      this.feel = .05; const way = want.clone().normalize(), reach = Math.max(15, this.V.length() * .9) + NOSE * .5; this.bend = null;
      if (!this.free(this.P, this.P.clone().addScaledVector(way, reach), 2.6)) {
        const right = new V3().crossVectors(way, UP).normalize(), up = new V3().crossVectors(right, way), old = this.V.clone().normalize(); let best = 1e9; this.bend = way.clone().addScaledVector(up, 1.5).normalize();
        for (const b of [.35, .8, 1.6]) { for (let k = 0; k < 8; k++) { const a = k * Math.PI / 4, t = way.clone().addScaledVector(right, Math.cos(a) * b).addScaledVector(up, Math.sin(a) * b).normalize(), cost = b - .6 * t.dot(old) - .15 * t.y; if (cost < best && this.free(this.P, this.P.clone().addScaledVector(t, reach))) { best = cost; this.bend.copy(t); } } if (best < 1e8) break; }
      }
    }
    if (this.bend) want.copy(this.bend).multiplyScalar(Math.max(8, want.length()));
    const push = want.sub(this.V).clampLength(0, HUNT.strength * dt); this.V.add(push); this.P.addScaledVector(this.V, dt);          // he is heavy: his speed can only change so fast, so he swings wide
    const pull = push.divideScalar(Math.max(1e-4, dt)), dir = this.V.clone().normalize(); this.work = pull.length(); pull.addScaledVector(dir, -pull.dot(dir)); this.top.lerp(new V3(pull.x / 30, 1, pull.z / 30).normalize(), Math.min(1, dt * 2.5)).normalize();          // and leans into the bend
  }
  pickRock(goal) {          // feel about for a rock one leap away, and take the one nearest to where he wants to be
    const q = this.way(), v = this.V.length(); let best = 1e9, T = 1;
    for (let k = 0; k < 9; k++) {
      const s = this.P.clone().addScaledVector(this.V, any(.35, 1.1)); s.y += 5; const a = any(-2.3, 2.3), feel = new V3(Math.sin(a), -Math.cos(a), -any(0, .9)).normalize().applyQuaternion(q), h = this.w.ray(s, feel, 38); if (!h || h.normal.y < -.35) continue;          // not hanging upside down
      const at = h.point.clone().addScaledVector(h.normal, SHOULDERS), go = at.clone().sub(this.P), d = go.length(); if (d < 9 || d > 52 || go.dot(this.V) < .25 * d * v || at.distanceTo(this.eyes) < 15) continue;          // too near, too far, behind him, or on to your head
      const t = clamp(d / Math.max(19, v * 1.05), .5, 1.7), cost = at.distanceTo(goal.clone().addScaledVector(this.rig.V, t)) + (h.normal.y < .4 ? 5 : 0); if (cost > 42 || cost >= best || !this.free(this.P, at.clone().addScaledVector(h.normal, .6))) continue;
      best = cost; T = t; this.aim.copy(at); this.aimTop.copy(h.normal); const f = this.rig.V.clone().normalize().add(this.travel); f.addScaledVector(h.normal, -f.dot(h.normal)).normalize(); this.aimV.copy(f).multiplyScalar(clamp(this.rig.V.length(), 11, 30));
    }
    if (best > 1e8) return; this.leapP.copy(this.P); this.leapV.copy(this.V); this.leapTop.copy(this.top); this.leapTime = T; this.mind = 'leap'; this.mindFor = 0; this.say('wingbeat', this.P, 1, .9);
  }
  run(dt, goal) {          // along the rock towards his spot, at about your speed. Behind? Faster. Ahead? Slower
    const to = goal.clone().addScaledVector(this.rig.V, .5).sub(this.P), flat = x => x.addScaledVector(this.top, -x.dot(this.top)), al = flat(to.clone().normalize().addScaledVector(this.travel, 1.2)).normalize(), fast = clamp(this.rig.V.length() + to.dot(this.travel) * .8, 10, HUNT.topSpeed * .9);
    this.V.add(al.multiplyScalar(fast).sub(this.V).clampLength(0, HUNT.strength * 1.3 * dt)); flat(this.V); const next = this.P.clone().addScaledVector(this.V, dt), down = this.top.clone().negate(), h = this.w.ray(next.clone().addScaledVector(this.top, 1.5), down, SHOULDERS + 5.7), wall = this.w.ray(this.P, this.V.clone().normalize(), 7);
    if (!h || wall || h.normal.dot(this.top) < .3 || this.mindFor > HUNT.runFor) { this.kick(wall ? 18 : 9); return; }          // the rock ends, or he has had enough of it
    this.top.lerp(h.normal, Math.min(1, dt * 7)).normalize(); this.P.copy(next).lerp(h.point.clone().addScaledVector(this.top, SHOULDERS), Math.min(1, dt * 12));
  }
  kick(up) { this.thump(this.P.clone().addScaledVector(this.top, -SHOULDERS), this.top, .7); this.V.addScaledVector(this.top, up).addScaledVector(this.travel, 2.5); this.mind = 'fly'; this.mindFor = 0; this.lookAgain = .1; this.say('wingbeat', this.P); this.wing = .9; }

  /* ------------------------------ THE FIGHT. Everything is measured from you: A = where you are (smoothed), F = ahead of you, R = to your right */
  fight() {
    if (this.P.distanceTo(this.eyes) > 75) this.appear(46, 10, this.rig.V); if (this.mind === 'run') this.kick(9);
    this.state = 'arriving'; this.clock = 0; this.fights++; this.fightsNow++; this.close = this.pounce = false; this.left = HUNT.strikes + Math.min(2, this.fightsNow >> 2); this.won = 0; this.A.copy(this.eyes); this.F.copy(this.travel).setY(0).normalize(); this.R.crossVectors(this.F, UP).normalize();
    const d = this.P.clone().sub(this.A); this.sideOn = d.dot(this.R) < 0 ? -1 : 1; this.rel.copy(d); this.relV.copy(this.V).sub(this.rig.V); this.turnNow = 0; this.turnV = 0; this.say('roar', this.at('head')); const hand = this.sideOn < 0 ? 0 : 1; for (let i = 0; i < 3; i++) setTimeout(() => this.rig.pulse(hand, .9), i * 190);          // three buzzes in the hand on the side he comes past
  }
  fightNow() { this.rest = 0; }
  next() {          // draw the next card
    if (!this.pack.length) { this.pack = [...STRIKES]; for (let i = this.pack.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [this.pack[i], this.pack[j]] = [this.pack[j], this.pack[i]]; } if (this.fights < 2) { const b = this.pack.findIndex(m => m.kind === 'bite' && !m.spin); this.pack.push(...this.pack.splice(b, 1)); } }          // your very first strike is always a plain bite
    this.move = this.forced || this.pack.pop(); this.forced = null; this.state = 'striking'; this.clock = 0; this.landedHit = false; this.growled = false; this.wind = this.move.wind * (this.fightsNow === 1 ? 1.35 : this.fightsNow === 2 ? 1.15 : 1); this.willBeat = this.skill === null ? false : Math.random() < this.skill; this.left--;          // the first two fights are slower, so you can learn them
  }
  // the blades ask this while they swing. It counts if you slash TOWARDS the part that is coming while the ring is white
  slash(a, b) {
    if (!this.ready || !this.open()) return false; const p = this.target(), d = b.clone().sub(a), t = clamp(p.clone().sub(a).dot(d) / Math.max(.001, d.lengthSq()), 0, 1), near = a.clone().addScaledVector(d, t).distanceTo(p) < 2.4, towards = b.clone().sub(this.eyes).normalize().dot(p.sub(this.eyes).normalize()) > .5; if (!near && !towards) return false;
    if (this.state === 'dazed') { if (this.clock - (this.lastCut || 0) < .22) return false; this.cut(); } else this.beat(); return true;
  }
  target() { return this.part; }
  beat() {          // you were in time: he is knocked aside and hangs there, open
    this.beaten++; this.won++; this.knock = this.move.side ? -this.move.side : this.body.head.dot(this.R) > 0 ? 1 : -1; this.state = 'dazed'; this.clock = 0; this.lastCut = -1; this.cutsNow = 0; this.rig.pulse(2, 1); this.say('strike', this.part, 1, 1.25); this.say('snap', this.part); lampU.uPain.value = 1; this.body.headV.addScaledVector(this.R, this.knock * 26).addScaledVector(this.F, 14); this.burst(this.part, 7); this.relV.addScaledVector(this.F, 9); this.heal?.(4);
  }
  cut() {          // a slash while he is dazed
    this.lastCut = this.clock; this.cuts++; this.cutsNow++; this.life--; lampU.uPain.value = 1; this.rig.pulse(2, 1); this.rig.gas = Math.min(100, this.rig.gas + 6); this.say('snap', this.part, 1, .8); this.say('strike', this.part, .7, any(1.2, 1.45)); this.burst(this.part, 5); this.body.headV.add(new V3().randomDirection().multiplyScalar(11)).addScaledVector(this.F, 5);
    if (this.life <= 0) { this.life = HUNT.life + 4; this.away = 55; this.leave(); this.win?.(); }          // he has had enough: he is gone for almost a minute
  }
  burst(at, n) { for (let i = 0; i < n; i++) this.addPuff(at, new V3().randomDirection().multiplyScalar(6), .6, .35, 1.9, .55, [1, .97, .9], this.rig.V.clone().multiplyScalar(.8)); }
  leave() { this.state = 'leaving'; this.clock = 0; this.rest = this.away || (this.left > 1 && !this.won ? 7 : any(...HUNT.every));          // a cave cut the fight short? Then he comes back soon
    this.ring.visible = false; this.say('roar', this.at('head'), .8, this.won ? 1.2 : .95); }

  // one picture of the fight: where do his shoulders, head, claws and tail want to be?
  battle(dt) {
    const D = this.D, t = this.clock, M = this.move, going = this.rig.V, A = this.A; A.addScaledVector(going, dt).lerp(this.eyes, 1 - Math.exp(-6 * dt));          // he keeps up with you, a little late, so he has weight of his own
    const look = this.rig.look.clone().setY(0).normalize(), f = this.travel.clone().setY(0).normalize(); if (look.dot(f) > .2) f.lerp(look, .55).normalize(); this.F.lerp(f, 1 - Math.exp(-1.6 * dt)).normalize(); this.R.crossVectors(this.F, UP).normalize();
    const s = this.sideOn, S = this._S ||= new V3(), T = Math.sin(timeU.value * 1.7), T2 = Math.sin(timeU.value * 2.3 + 1); let face = Math.PI, pitch = -.06, w = 3.6, e = .9, raise = .15, curl = .55, bend = s * .5 + .25 * T; D.trail = 0; D.snap = 0; D.roll = 0; D.tail.w = Math.max(0, D.tail.w - dt * 2.2); for (const h of D.hand) h.w = Math.max(0, h.w - dt * 4); D.legs = 'air'; D.fold += (0 - D.fold) * .2; D.side = .30; D.lift = .15; D.rate = 3.8; D.bite = .12; D.look.copy(this.eyes);
    if (this.state === 'arriving') {          // past you, close enough to feel, and then round to face you
      const k = smooth(.1, 1.35, t); this.place(mix(-4, 15, k), s * mix(13, 10, k), mix(2, 4.5, k), S); if (t > 1.35) this.place(14, s * 3, 3.6, S); face = t < 1.15 ? 0 : Math.PI; w = t < 1.35 ? 3.4 : 2.9; D.trail = 1 - smooth(1.0, 1.6, t); D.headTo.copy(this.P).addScaledVector(this.nose, 10).addScaledVector(UP, .8 + T); D.headTo.lerp(this.place(8.5, s * 1.5, 1), smooth(1.5, 2.3, t)); curl *= smooth(1.2, 2.2, t); bend = -s * .9 * smooth(.9, 1.5, t) * (1 - smooth(1.9, 2.6, t)) + bend * smooth(2, 2.6, t); if (t > 2.35) { this.state = 'facing'; this.clock = 0; this.pause = .35; }
    } else if (this.state === 'facing') { this.place(13.5 + T2 * .8, s * 2.5 + T * 2.2, 3.4 + T2 * 1.1, S); this.place(7.8 + .4 * T2, T * 1.7, .7 + .5 * T2, D.headTo); if (t > this.pause) { if (this.left > 0) this.next(); else this.leave(); }
    } else if (this.state === 'dazed') {          // his head hangs in front of you. Slash!
      const k = this.knock; this.place(10.5, k * 3, 3.1, S); this.place(3.9 + .2 * T2, k * .9 * Math.cos(t * 3.1) * Math.exp(-t * .5), -.15 + .22 * Math.sin(t * 5), D.headTo); D.look.copy(this.place(1, k * 5 * Math.exp(-t), -1.6)); D.roll = k * .55 * Math.cos(t * 4) * Math.exp(-t * .6); D.bite = .42; e = .75; w = 3; this.part.copy(this.at('head')); if (this.willBeat && t > .3 && this.cutsNow < 2 && t - (this.lastCut || 0) > .4) this.cut(); if (this.state === 'dazed' && t > HUNT.dazed) { this.state = 'facing'; this.clock = 0; this.pause = .55; }
    } else if (this.state === 'striking') {
      const W = this.wind, u = t - W, go = smooth(-.25, 0, u), over = smooth(.10, .5, u), end = W + (M.kind === 'tail' ? .6 : .42); if (!this.growled && u > -.72) { this.growled = true; this.say('strike', this.part); }
      if (M.kind === 'bite') {
        const [bf, br, bu] = M.from, back = smooth(0, W - .3, t); this.place(bf + 5.2 - 3.4 * go * (1 - over), br * .85, bu < 0 ? bu - .6 : bu * .8 + 2.5, S); w = mix(4.5, 8, go); this.place(bf + back * 1.3, br * (1 + .12 * back), bu * (1 + .1 * back) + .35 * Math.sin(t * 9) * (1 - go), D.headTo);
        const dir = this._d ||= new V3(); dir.copy(this.F).addScaledVector(this.R, br * .055).addScaledVector(UP, bu * .055 - .03).normalize(); this.hit.copy(this.eyes).addScaledVector(dir, 2.75); D.headTo.lerp(this.hit, go * (1 - over)); D.snap = u > -.25 && u < .2 ? 1 : .15; D.bite = u < -.02 ? mix(.2, 1, smooth(W * .25, W - .15, t)) : u < .3 ? 0 : .12; raise = .55 * back * (1 - go); D.roll = M.spin ? go * Math.PI * 2 * (1 - over) : .12 * br * .2 * back; this.part.copy(this.at('head')); curl = bu > 3 ? 1.0 : bu < 0 ? -.3 : .55;
      } else if (M.kind === 'claw') {          // his whole chest comes at you, one arm pulled back
        const m = M.side, near = smooth(.05, W - .45, t) * (1 - smooth(.15, .6, u)), h = D.hand[m > 0 ? 0 : 1], sw = smooth(-.26, .22, u); this.place(mix(13, 5.2, near), m * mix(2.5, 2.3, near), mix(3.4, .9, near), S); w = 5.5; pitch = .30 * near; raise = .8 * near; this.place(mix(7.8, 6.6, near), -m * 2.4, mix(.7, 3.1, near), D.headTo); D.bite = .55 * near;
        const p = h.p; if (u < 0) { this.place(4.0, m * 3.7, 2.1, p); p.lerp(this.hit.copy(this.eyes).addScaledVector(this.F, 1.9).addScaledVector(this.R, m * .2), smooth(-.24, 0, u)); } else p.copy(this.eyes).addScaledVector(this.F, 1.9 + 1.2 * sw).addScaledVector(this.R, m * .2).lerp(this.place(2.6, -m * 3.6, -2.2), smooth(0, .24, u)); h.w = smooth(.15, .55, t) * (1 - smooth(.3, .42, u)); h.dir.copy(this.F).multiplyScalar(-.5).addScaledVector(UP, -.55).addScaledVector(this.R, -m * .55).normalize(); h.up.copy(this.R).multiplyScalar(m).addScaledVector(this.F, .4).normalize(); this.part.copy(this.at(m > 0 ? 'haL' : 'haR'));
      } else if (M.kind === 'tail') {          // he swings round, and the tail comes after him like a whip
        const m = M.side; face = u < .25 ? 0 : Math.PI; this.place(25, -m * 5, 5, S); w = 3.4; D.tail.w = smooth(.25, .95, t) * (1 - smooth(.25, .6, u)); const p = D.tail.p; if (u < 0) { this.place(9.5, m * 12, 4.5, p); p.lerp(this.hit.copy(this.eyes).addScaledVector(this.F, 2.5), smooth(-.36, 0, u)); } else p.copy(this.eyes).addScaledVector(this.F, 2.5).lerp(this.place(7, -m * 11, -2), smooth(0, .34, u)); this.place(21, -m * 1, 8.5, D.headTo); curl = .1; bend = m * .7 * (1 - go); this.part.copy(this.at('s70')); D.bite = .4;
      } else {          // the roar: you can see it coming out of his mouth
        const [bf, br, bu] = M.from; this.place(bf + 5.5, s * 1.5, bu + 3, S); this.place(bf + 1.8 * smooth(0, W - .35, t) * (1 - go), br, bu + 1.4 * smooth(0, W - .35, t) * (1 - go), D.headTo); D.bite = u > -.3 && u < .5 ? 1 : .25; raise = 1; e = .5; this.part.copy(this.at('head')); if (u > -.18 && u < .32) { this.puffWait -= dt; if (this.puffWait <= 0) { this.puffWait = .035; const o = this.body.face.clone(); this.addPuff(this.part.clone().addScaledVector(o, 2), o.multiplyScalar(16).add(new V3().randomDirection().multiplyScalar(5)), .8, .7, 4.2, .5, [1, 1, 1.03], going.clone()); } D.roll = .05 * Math.sin(t * 60); }
      }
      if (this.willBeat && u > -.3 && u < 0 && !this.landedHit) { this.beat(); }
      else if (u > HUNT.late && !this.landedHit) { this.landedHit = true; this.caught++; this.say('land', this.part, .9, 1.3); this.say('snap', this.part); this.hurt?.(Math.round(M.hurt * (1 + .10 * Math.max(0, this.fightsNow - 2))), this.part, M.name); this.burst(this.part, 4); }          // too late: it lands
      if (this.state === 'striking' && t > end) { this.state = 'facing'; this.clock = 0; this.pause = M.kind === 'tail' ? 1.1 : .6; }
    } else if (this.state === 'leaving') { face = 0; this.place(mix(14, 34, smooth(0, 1.4, t)), s * mix(4, 22, smooth(0, 1.4, t)), mix(4, 16, smooth(0, 1.4, t)), S); w = 2.6; D.headTo.copy(this.P).addScaledVector(this.nose, 10.5).addScaledVector(UP, 1); D.look.copy(this.P).addScaledVector(this.nose, 40); curl = 0; e = 1; if (t > 1.5) { this.state = 'hunting'; this.mind = 'fly'; this.mindFor = 0; this.spot = 'ahead'; this.spotFor = 0; this.spotTime = 5; this.path.length = 0; this.away = 0; } }
    if (this.state !== 'leaving' && this.caveSoon(this.state === 'striking' || this.state === 'dazed' ? 3 : 24)) this.leave();          // a cave: he breaks off and waits for you outside
    // his shoulders are on a soft spring, and he turns with a swing, not like a compass needle
    const n = Math.ceil(dt / .012), h = dt / n, r = this.rel, rv = this.relV, want = S.sub(A); for (let i = 0; i < n; i++) { rv.addScaledVector(this._w ||= new V3(), 0); rv.x += (want.x - r.x) * w * w * h; rv.y += (want.y - r.y) * w * w * h; rv.z += (want.z - r.z) * w * w * h; rv.multiplyScalar(Math.exp(-1.5 * w * h)); r.addScaledVector(rv, h); this.turnV += ((face - .4 * (face ? 1 : 0)) * s - this.turnNow) * 22 * h; this.turnV *= Math.exp(-7.2 * h); this.turnNow += this.turnV * h; }
    const bob = Math.cos(this.body.beat) * .45 * this.body.effort; this.P.copy(A).add(r); this.P.y += bob; this.V.copy(going).add(rv); const c = Math.cos(this.turnNow), z = Math.sin(this.turnNow); this.nose.copy(this.F).multiplyScalar(c).addScaledVector(this.R, z); this.nose.y = pitch + clamp(rv.y * .02, -.3, .3); this.nose.normalize();
    const lean = new V3().copy(rv).addScaledVector(this.nose, -rv.dot(this.nose)); this.top.lerp(lean.multiplyScalar(.035).add(UP).normalize(), 1 - Math.exp(-5 * dt)).normalize(); D.effort = e; D.raise = raise; D.curl = curl; D.bend = bend;
  }

  // one picture of the hunt: the body simply goes where his brain goes
  roam(dt) {
    const D = this.D, sp = this.V.length(), run = this.mind === 'run', leap = this.mind === 'leap', T = Math.sin(timeU.value * 1.1); D.trail = Math.min(1, D.trail + dt * 1.4); D.snap = 0; D.roll = 0; D.tail.w = Math.max(0, D.tail.w - dt * 2); for (const h of D.hand) h.w = Math.max(0, h.w - dt * 4); D.curl = D.bend = 0; D.raise = 0;
    D.legs = run ? 'run' : 'air'; D.fold = run ? .92 : leap ? .45 : 0; D.effort = run ? .1 : leap ? .3 : clamp(.22 + (this.work || 0) / 46 + Math.max(0, this.V.y) * .03, .22, 1); D.side = run ? .10 : .21; D.lift = run ? .17 : .18; D.rate = run ? 2 * Math.PI / clamp(9.5 / Math.max(8, sp), .34, .85) : 2.2 + sp * .05;
    const to = this.eyes.clone().sub(this.P), d = to.length(); D.headTo.copy(this.P).addScaledVector(this.nose, 10.6).addScaledVector(this.top, 1.1 + .5 * T + (run ? .35 * Math.sin(this.body.gait * 2 * Math.PI) : 0)); if (d < 85) { to.addScaledVector(this.nose, -to.dot(this.nose)); D.headTo.addScaledVector(to, Math.min(1, 3.6 / Math.max(.1, to.length()))); D.look.copy(this.eyes); if (this.eyes.clone().sub(D.headTo).dot(this.nose) < -6) D.look.copy(this.P).addScaledVector(this.nose, 30).addScaledVector(to, .8); } else D.look.copy(this.P).addScaledVector(this.nose, 60);
    if (leap) { const k = this.mindFor / this.leapTime; for (const i of [0, 1]) { const h = D.hand[i]; h.w = smooth(.55, .8, k) * .8; h.p.copy(this.aim).addScaledVector(this.aimTop, -2.3).addScaledVector(this.nose, 1).addScaledVector(new V3().crossVectors(this.nose, this.top), i ? 1.5 : -1.5); h.dir.copy(this.nose).addScaledVector(this.top, -.5).normalize(); h.up.copy(this.top); } }          // he reaches for the rock before he lands
    D.bite = this.out ? .30 : .05;
  }

  /* ------------------------------ BREATH, FEET AND STONES */
  addPuff(at, go, life, small, big, thick, tint, withYou) { const x = this.puff[this.nextPuff]; this.nextPuff = (this.nextPuff + 1) % this.puff.length; x.at.copy(at); x.go.copy(go); if (withYou) x.withYou.copy(withYou); else x.withYou.set(0, 0, 0); Object.assign(x, { age: 0, life, small, big, thick, tint, spin: Math.random() }); }
  addStones(at, up, n, push) { for (let i = 0; i < n; i++) { const x = this.stone[this.nextStone]; this.nextStone = (this.nextStone + 1) % this.stone.length; const s = any(.10, .42); x.size.set(s, s * any(.6, 1.1), s * any(.6, 1)); x.at.copy(at).add(new V3().randomDirection().multiplyScalar(1.4)); x.go.randomDirection().multiplyScalar(.9).add(up).normalize().multiplyScalar(push * any(.3, 1)); x.spin.randomDirection().multiplyScalar(any(1.5, 7)); x.age = 0; } }
  thump(at, up, big) {
    const off = at.distanceTo(this.eyes); this.say(big > .85 ? 'land' : 'stomp', at, .55 + .45 * big, big > .85 ? 1 : 1.1 - .2 * big); if (big > .85) this.say('rubble', at, .7); const felt = (1 - clamp(off / 45, 0, 1)) ** 2 * (.35 + .6 * big); if (felt > .05) this.rig.pulse(2, felt); if (off > 110) return;
    const a = new V3().crossVectors(up, new V3().randomDirection()).normalize(), n = big > .6 ? 6 : 2; for (let i = 0; i < n; i++) { const o = a.clone().applyAxisAngle(up, i * 2 * Math.PI / n); this.addPuff(at.clone().addScaledVector(o, .9).addScaledVector(up, .5), o.multiplyScalar(5.2 * big).addScaledVector(up, 1.3), 1.1 + .7 * big, 1.3 + 1.3 * big, 3 + 4.2 * big, .5, [.62, .53, .43]); } if (big > .6) this.addStones(at.clone().addScaledVector(up, .3), up, big > .85 ? 8 : 4, 9);
  }
  senses(dt) {
    const head = this.at('head'), out = this.body.face.clone(), mouth = head.clone().addScaledVector(out, 1.6), fighting = this.busy;
    this.breath -= dt * (this.close || fighting ? 1.15 : .85); if (this.breath <= 0) { this.out = !this.out; this.breath = this.out ? 1.8 : 1.2; if (this.gap < 60) this.say(this.out ? 'breathout' : 'breathin', mouth, this.out ? 1 : .6, .95); if (this.out && this.gap < 13) this.rig.pulse(2, .28 * (1 - this.gap / 13) + .08); }
    if (this.state !== 'striking') { this.puffWait -= dt; if (this.out && this.breath > .7 && this.puffWait <= 0 && this.gap < 50) { this.puffWait = .13; this.addPuff(mouth, out.multiplyScalar(fighting ? 5 : 11.5).add(new V3().randomDirection().multiplyScalar(1.9)), 1.3, .4, 1.9, .38, [1, 1, 1.02], this.rig.V.clone().multiplyScalar(.96)); } }          // hot breath that rolls along with you
    const beat = Math.floor(this.body.beat / (2 * Math.PI) + .25); if (beat !== this.lastBeat) { this.lastBeat = beat; if (this.body.fold < .5 && this.body.effort > .3 && this.gap < 90) this.say('wingbeat', this.at('s22'), .45 + .5 * this.body.effort); }          // the sound comes exactly with the downstroke
    for (let k = 0; k < 4; k++) if (this.body.landed(k) && this.state === 'hunting') { this.footfalls++; this.thump(this.at(['haL', 'haR', 'toL', 'toR'][k]).addScaledVector(this.top, -.3), this.top, k < 2 ? .5 : .4); }          // and the footfall with the foot
    // does he crash through a rock? Then you see and hear it
    this.smash -= dt; ['head', 's20', 's42', 's60'].forEach((n, i) => { const p = this.at(n), o = this.was[i], d = p.clone().sub(o), L = d.length(); if (this.smash <= 0 && L > .05 && L < 9 && this.gap < 70) { const h = this.w.ray(o, d.divideScalar(L), L); if (h && !h.rock.kind.cave) { this.smash = .28; this.say('rubble', h.point, .8); this.addStones(h.point, h.normal, 5, 10); for (let k = 0; k < 3; k++) this.addPuff(h.point, h.normal.clone().multiplyScalar(4).add(new V3().randomDirection().multiplyScalar(3)), 1.1, 1, 4, .5, [.62, .53, .43]); } } o.copy(p); });
    this.sound.song?.(this.close || fighting ? .35 : .7, mouth);
  }
  drift(dt) {          // moves the clouds and the stones, and hands them to the graphics chip
    const A = this.puffs.geometry.attributes, at = A.at.array, ti = A.tint.array; let n = 0;
    for (const x of this.puff) { if (x.age >= x.life) continue; x.age += dt; x.go.multiplyScalar(Math.exp(-1.6 * dt)); x.at.addScaledVector(x.go, dt).addScaledVector(x.withYou, dt); const d = x.at.clone().sub(this.eyes), L = d.length(); if (L < 1.2) x.at.copy(this.eyes).addScaledVector(d.divideScalar(L || 1), 1.2); const t = clamp(x.age / x.life, 0, 1), fade = x.thick * smooth(0, .12, t) * (1 - t) * smooth(1.2, 4.5, L); at.set([x.at.x, x.at.y, x.at.z, mix(x.small, x.big, Math.sqrt(t))], n * 4); ti.set([...x.tint, Math.floor(x.spin * 50) + Math.min(.98, fade)], n * 4); n++; }
    this.puffs.geometry.instanceCount = n; this.puffs.visible = n > 0; A.at.needsUpdate = A.tint.needsUpdate = n > 0;
    let k = 0; const m = new THREE.Matrix4(), q = new Q4(), e = new THREE.Euler(); for (const x of this.stone) { if (x.age > 3) continue; x.age += dt; x.go.y -= 9.8 * dt; x.at.addScaledVector(x.go, dt); this.stones.setMatrixAt(k++, m.compose(x.at, q.setFromEuler(e.set(x.spin.x * x.age, x.spin.y * x.age, x.spin.z * x.age)), x.size)); } this.stones.count = k; this.stones.visible = k > 0; if (k) this.stones.instanceMatrix.needsUpdate = true;
  }

  /* ------------------------------ every frame */
  update(dt, { rig, world, eyes, running, hurt, win, heal }) {
    if (!this.ready || dt <= 0) return; this.rig = rig; this.w = world; this.hurt = hurt; this.win = win; this.heal = heal; this.eyes.copy(eyes); if (!this.on || !running) { this.drift(dt); this.ring.visible = false; if (!this.on && this.shown) this.reset(); return; }
    if (this.startX === null) this.startX = eyes.x; const far = eyes.x - this.startX, going = rig.V, want = going.length() > 3 ? going.clone().normalize() : this.travel.clone(); want.y = clamp(want.y, -.25, .25); if (want.x < .2) want.set(1, 0, 0); this.travel.lerp(want.normalize(), Math.min(1, dt * 1.2)).normalize(); this.clock += dt;          // which way you are going, smoothed a lot, so one swing doesn't throw a 46 m dragon about
    if (this.state === 'waiting') {
      if (far > 7) { Object.assign(this, { close: true, closeFor: 0, calm: 0, sinceStumble: 0, slow: 0, landed: 0, rest: HUNT.first, yourSpeed: 15, stumbles: 0, spot: 'behind', spotFor: 0, spotTime: 3, side: 0, high: 0, lookAgain: .5, feel: 0, bend: null, hidden: 0, breath: .2, out: false, puffWait: 0, beatT: 0, work: 0, away: 0 }); this.appear(42 + NOSE, 14, going.clone().addScaledVector(this.travel, 17)); this.state = 'hunting'; this.clock = 0; this.shown = true; this.say('roar', this.P); }          // THE START: your first leap off the island, and he bursts out behind you
      else { this.drift(dt); return; }
    }
    if (this.state === 'hunting') { this.think(dt); this.hunt(dt); } if (this.state === 'hunting') this.roam(dt); else this.battle(dt);
    const p = this.path; if (!p.length) for (let i = 0; i < 112; i++) p.push(this.P.clone().addScaledVector(this.nose, -STEP * i)); let guard = 0; while (this.P.distanceTo(p[0]) > STEP && guard++ < 130) { const q = p.pop(); q.copy(this.P).sub(p[0]).normalize().multiplyScalar(STEP).add(p[0]); p.unshift(q); }          // his trail: a point every 35 cm, the newest first
    this.body.update(dt, this.D); lampU.uAt.value.copy(this.P); this.gap = this.at('head').distanceTo(eyes); this.nearest = Math.min(this.nearest, this.gap); this.senses(dt); this.drift(dt); lampU.uWind.value.copy(going).sub(this.V).multiplyScalar(.01).addScaledVector(this.V, -.022).clampLength(0, 1.1); lampU.uPain.value *= Math.exp(-11 * dt);
    if (this.state === 'hunting' && this.gap < 20) { const k = 1 - this.gap / 20; this.beatT -= dt; if (this.beatT <= 0) { this.beatT = mix(1.1, .5, k); rig.pulse(2, .08 + .16 * k); } }          // your heartbeat: faster and stronger the nearer he is
    // THE RING: red while he winds up, white when it is time to slash, and white all the while he is dazed
    const dazed = this.state === 'dazed', hot = (this.state === 'striking' && !this.landedHit && this.until() > -HUNT.late) || dazed, R = this.ring; R.visible = hot; lampU.uFill.value = this.gap < 45 ? 1 : 0;
    if (hot) { const q = this.part, o = this.open(), U = R.material.uniforms, k = dazed ? 1 : clamp(this.clock / Math.max(.1, this.wind - HUNT.open), 0, 1); U.uK.value = k; U.uOpen.value = o ? 1 : 0; U.uC.value.set(1, o ? .95 : .10, o ? .88 : .04); R.position.copy(q).lerp(eyes, .12); R.scale.setScalar((3.6 + .10 * q.distanceTo(eyes)) * (dazed ? 1 + .08 * Math.sin(this.clock * 14) : 1)); lampU.uLamp.value.copy(q).add(eyes.clone().sub(q).normalize().multiplyScalar(1.5)); lampU.uLampC.value.set(...(o ? [.34, .33, .31] : [1.1, .08, .03])).multiplyScalar(clamp(this.clock / .4, 0, 1)); } else lampU.uLampC.value.setScalar(0);
  }
  // just before drawing: turn the ring to your eyes, and don't draw him at all when he is behind you
  show(frustum, headQ) { if (!this.ready) return; if (!this.shown) { for (const m of this.meshes) m.visible = false; return; } this.ring.quaternion.copy(headQ); const s = this._s ||= new THREE.Sphere(); let seen = false; for (const [n, r] of [['head', 5], ['s20', 9], ['s34', 11], ['s52', 11], ['s68', 8], ['m2L', 10], ['m2R', 10]]) { this.at(n, s.center); s.radius = r; if (frustum.intersectsSphere(s)) { seen = true; break; } } for (const m of this.meshes) m.visible = seen; }
  test(name) { this.forced = STRIKES.find(m => m.name === name || m.kind === name); this.rest = 0; }          // for tests: come now, with this strike
  report() { return { state: this.state, mind: this.mind, gap: +this.gap.toFixed(1), stumbles: this.stumbles, fights: this.fights, beaten: this.beaten, cuts: this.cuts, caught: this.caught, landings: this.landings, footfalls: this.footfalls, nearest: +this.nearest.toFixed(2), last: this.note.slice(-4) }; }
}
