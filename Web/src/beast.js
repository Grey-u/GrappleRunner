// beast.js - Halfsong: a 46 metre dragon who hunts you through the run.
//
// HOW TO READ IT (beginner notes)
// - This is the same animal as in the PC game. The rules and the numbers come from GRChaser.cpp and GRDragonAnim.cpp, so if you change one here,
//   change it there too. (That game counts in centimetres, this one in metres.)
// - THE HUNT, like the monsters in Temple Run: he is there from the start. Swing cleanly and he drops back. Every stumble (you hit a rock, stand about,
//   or crawl along) brings him to your shoulder. Stumble again while he is there and he attacks.
// - HIS BRAIN has three moods: 'fly' (steer towards the spot he wants), 'leap' (jump on to a rock he has picked), 'run' (gallop along that rock).
// - AN ATTACK: he comes alongside (the controller on that side buzzes three times), a red ring shows which part is coming,
//   and when it turns white you have about half a second to slash towards it.
// - COMFORT: he never touches or turns you, and no joint of his comes nearer to your eyes than 2 metres.
//
// From top to bottom: how he is drawn -> loading -> small helpers -> the hunt -> his brain -> his body -> breath, feet, stones -> every frame
import * as THREE from 'three';
import { mistU, regionU, timeU } from './look.js';
import { AIR } from './skin.js';

const V3 = THREE.Vector3, Q4 = THREE.Quaternion, UP = new V3(0, 1, 0);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); }, any = (a, b) => a + Math.random() * (b - a);

/* ------------------------------------------------ the numbers you can play with */
export const HUNT = {
  closeGap: 3.8,        // his nose is this far behind you after a stumble
  slowGap: 9,           // when you crawl along ...
  fastGap: 42,          // ... and when you fly
  calm: 7,              // this many seconds of clean swinging shake him off
  first: 600,           // an attack you didn't earn: the first after 600 m ...
  every: 600,           // ... then about every 600 m, coming down to 350 m
  rest: 9,              // seconds of peace after you beat him off
  topSpeed: 42, strength: 42,       // how fast he is, and how hard he can turn. Less strength = heavier
  runFor: 2.6,          // how long he likes to stay on one rock
  rockLove: .85,        // 0 = only flies, 1 = goes for every rock he can reach
  closing: 2.2,         // how long he takes to come alongside
  openBefore: .5, openAfter: .18,   // when you can hit him: this long before the strike lands, until this long after
  keepAway: 2,          // the comfort rule, in metres
  gas: 30,              // gas you win for beating him off
};
// The twelve attacks. joint = the part that strikes, hit = when it lands, long = how long the whole movement is,
// you = where you are, seen from him (x right, y up, z behind him), atHit = how far that part is from your head when it lands.
const MOVES = [
  ['SideBite', 'head', 1.167, 2.167, [13.63, 3.28, -1.93], 4.03], ['RisingBite', 'head', 1.292, 2.292, [-.84, 17.59, -.96], 3.95], ['DropBite', 'head', 1.25, 2.25, [3.4, .33, -8.06], 4.24],
  ['ClawRake', 'handL', 1.125, 2.083, [-5.55, 1.45, .61], 3.38], ['ClawSlam', 'handR', 1.333, 2.458, [2.14, .33, -2.3], 3.8], ['HornScythe', 'head', 1.208, 2.208, [-12.23, 4.19, -3.83], 3.84],
  ['TailWhip', 'bell', 1.333, 2.417, [18.52, 3.73, 36.13], 4.42], ['BellHammer', 'bell', 1.542, 2.75, [-4.92, 13.66, 8.92], 3.08], ['WingSlash', 'wingHandR', 1.208, 2.208, [10, -3.6, 1.78], 4.47],
  ['RoarBlast', 'head', 1.458, 2.667, [-4.12, 4.81, -14.1], 6.5], ['CoilTrap', 'bell', 1.667, 2.833, [-1.6, 8.31, 11.52], 4.71], ['CorkDrill', 'head', 1.417, 2.5, [-3.61, 4.1, -13.62], 3.71],
].map(([name, joint, hit, long, you, atHit]) => ({ name, joint, hit, long, you: new V3(...you), atHit }));
const SHOULDERS = new V3(0, 3.5, 5.12), NOSE = 12.6, STEP = .35, SWIM = 5;          // his shoulders in his own space, from there to his nose, how finely his trail is written down, how long one swimming loop lasts

/* ------------------------------------------------ how he is drawn: one cheap sun, shade from the sky, bumps, mist, and a lamp on the part that strikes */
const lampU = { uLamp: { value: new V3() }, uLampC: { value: new V3() }, uFill: { value: 0 } };
function beastMaterial(c, n, w, hair) {
  return new THREE.ShaderMaterial({ defines: hair ? { HAIR: 1 } : {}, side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, ...lampU, uTime: timeU, map: c, nmap: n, wing: w },
    vertexShader: `${AIR}
    #include <skinning_pars_vertex>
    varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    #ifndef HAIR
      attribute vec4 _part;
    #endif
    void main(){ vUv = uv; vNew = 0.;
      #ifndef HAIR
        vNew = _part.x;
      #endif
      // each point is pulled by up to four joints. The joints already know where they are in the world
      mat4 B = skinWeight.x * getBoneMatrix(skinIndex.x) + skinWeight.y * getBoneMatrix(skinIndex.y) + skinWeight.z * getBoneMatrix(skinIndex.z) + skinWeight.w * getBoneMatrix(skinIndex.w);
      vec3 w = (B * vec4(position, 1.)).xyz; vW = w; vN = mat3(B) * normal; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `uniform sampler2D map, nmap, wing; uniform vec3 uLit, uShade, uSun, uMist, uLamp, uLampC; uniform float uGlow, uFill; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vNew;
    void main(){ vec3 N = normalize(vN), v = normalize(cameraPosition - vW), L;
      #ifdef HAIR
        vec4 t = texture2D(map, vUv); if (t.a < .38) discard; vec3 c = t.rgb * 1.12; float through = .35; if (dot(N, v) < 0.) N = -N;
      #else
        vec2 dx = dFdx(vUv), dy = dFdy(vUv); vec3 px = dFdx(vW), py = dFdy(vW); vec3 c; float through = 0.;
        if (vNew > .5) { c = texture2D(wing, vUv).rgb; through = vUv.y < .625 ? .85 : 0.; if (!gl_FrontFacing) N = -N; }
        else { c = texture2D(map, vUv).rgb; if (!gl_FrontFacing) N = -N; vec3 b = texture2D(nmap, vUv).xyz * 2. - 1.;          // the fine bumps: scales, creases, fur
          float d = dx.x * dy.y - dx.y * dy.x; if (abs(d) > 1e-12) { vec3 T = (px * dy.y - py * dx.y) / d, B = (py * dx.x - px * dy.x) / d; T = normalize(T - N * dot(N, T)); B = normalize(B - N * dot(N, B)); N = normalize(N * b.z + T * b.x + B * b.y); } }
      #endif
      float s = dot(N, uSun), lit = max(s, 0.) + through * max(-s, 0.) * .75;          // thin skin and hair let the sun through from behind
      L = uLit * (lit * 1.02 + .08) + uShade * (.52 + .24 * N.y) + uFill * vec3(.16, .18, .21) * max(dot(N, v), 0.);
      if (through > .5) c *= mix(vec3(1.), vec3(1.06, .90, .84), step(s, 0.) * .8);
      vec3 l = uLamp - vW; float far = length(l); L += uLampC * (.35 + .65 * max(dot(N, l / far), 0.)) * exp(-far * .42);
      c *= L; c += uLit * pow(1. - abs(dot(N, v)), 4.) * .14; c = mix(c, .74 + .26 * (1. - exp(-(c - .74) * 3.5)), step(.74, c));          // white fur levels off softly instead of burning out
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
  constructor(scene, sound) { Object.assign(this, { scene, sound, on: true, ready: false, state: 'waiting', gap: 999, safe: false, beaten: 0, caught: 0, nearest: 99, note: [], landings: 0, footfalls: 0 }); }

  async load(renderer, pix, model, gl) {
    const [c, n, w, h] = ['halfsong_c', 'halfsong_n', 'halfsong_w', 'halfsong_h'].map(x => pix(renderer, x)), [g] = await Promise.all([model(gl, 'halfsong'), c.ready, n.ready, w.ready, h.ready]);
    const root = this.root = g.scene; root.matrixAutoUpdate = false; this.bones = []; this.meshes = [];
    root.traverse(o => { if (o.isBone) this.bones.push(o); if (!o.isSkinnedMesh) return; o.frustumCulled = false; o.material = beastMaterial(o.name.includes('hair') ? h : c, n, w, o.name.includes('hair')); this.meshes.push(o); });
    this.skeleton = this.meshes[0].skeleton; for (const m of this.meshes) { m.skeleton = this.skeleton; m.bindMatrix.identity(); m.bindMatrixInverse.identity(); m.bindMode = 'detached'; } root.matrixWorldAutoUpdate = false;
    this.joint = {}; this.bones.forEach((b, i) => { b.index = i; this.joint[b.name] = b; }); const Z = new Map(); root.updateMatrixWorld(true); for (const b of this.bones) Z.set(b, new V3().setFromMatrixPosition(b.matrixWorld).z);
    // his long line: neck, back, head and bell, and how far each is from his shoulders (forwards is plus)
    this.info = this.bones.map(b => ({ b, up: b.parent?.isBone ? b.parent.index : -1, s: /^(neck|back|head|bell)/.test(b.name) ? SHOULDERS.z - Z.get(b) : null, base: new Q4(), turn: new Q4() }));
    this.hard = this.bones.filter(b => !/whisker|Origin/.test(b.name)); this.mixer = new THREE.AnimationMixer(root); this.clips = {}; for (const a of g.animations) this.clips[a.name] = this.mixer.clipAction(a);
    for (const m of MOVES) { const a = this.clips[m.name]; if (a) { a.setLoop(THREE.LoopOnce, 1); a.clampWhenFinished = true; } }          // an attack plays once and then holds still
    root.visible = false; this.scene.add(root); this.puffs = puffMesh(30); this.ring = ringMesh(); this.scene.add(this.puffs, this.ring); this.puff = Array.from({ length: 30 }, () => ({ at: new V3(), go: new V3(), withYou: new V3(), age: 9, life: 1 })); this.nextPuff = 0;
    const sg = new THREE.IcosahedronGeometry(1, 0), sm = new THREE.ShaderMaterial({ uniforms: { ...mistU, ...regionU }, vertexShader: `${AIR} uniform vec3 uLit, uShade; varying vec3 vC; varying vec4 vF; void main(){ vec3 n = normalize(mat3(instanceMatrix) * normal), w = (instanceMatrix * vec4(position, 1.)).xyz; vC = vec3(.46, .39, .33) * (uLit * max(dot(n, uSun), 0.) + uShade * .5); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`, fragmentShader: 'varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }' });
    this.stones = new THREE.InstancedMesh(sg, sm, 24); this.stones.frustumCulled = false; this.stones.count = 0; this.scene.add(this.stones); this.stone = Array.from({ length: 24 }, () => ({ at: new V3(), go: new V3(), spin: new V3(), size: new V3(), age: 9 })); this.nextStone = 0;
    Object.assign(this, { P: new V3(), V: new V3(), nose: new V3(1, 0, 0), top: UP.clone(), travel: new V3(1, 0, 0), eyes: new V3(), shove: new V3(), from: new V3(), fromTurn: new Q4(), stand: new V3(), aim: new V3(), aimTop: new V3(), aimV: new V3(), leapP: new V3(), leapV: new V3(), leapTop: new V3(), look: new V3(0, 0, -1), path: [], trail: Array.from({ length: 58 }, () => new V3(0, 0, -1)), pos: new V3(), turn: new Q4(), lastGoing: new V3(), feet: [0, 1, 2, 3].map(() => ({ last: 99, was: 99, wait: 0 })) });
    this.ready = true; this.reset();
  }
  // a new run: he waits until you have left the first island
  reset() { if (!this.ready) return; this.state = 'waiting'; this.clock = 0; this.root.visible = this.ring.visible = false; lampU.uLampC.value.setScalar(0); lampU.uFill.value = 0; this.pack = []; this.close = this.pounce = false; this.gap = 999; for (const x of this.puff) x.age = 9; for (const x of this.stone) x.age = 9; this.sound.song?.(0); this.travel.set(1, 0, 0); this.startX = null; }

  /* ------------------------------ small helpers */
  play(name, { fade = .3, speed = 1, at = 0 } = {}) { const a = this.clips[name]; if (!a) return; a.reset(); a.time = at; a.setEffectiveTimeScale(speed).setEffectiveWeight(1).play(); if (this.now && this.now !== a) this.now.crossFadeTo(a, fade, false); this.now = a; }
  at(name, out = new V3()) { return out.setFromMatrixPosition(this.joint[name].matrixWorld); }
  part() { return this.at(this.move.joint, this._part ||= new V3()); }
  until() { return this.state === 'attacking' ? this.move.hit - this.clock : 99; }
  open() { const u = this.until(); return u < HUNT.openBefore && u > -HUNT.openAfter; }
  get busy() { return this.state === 'closing' || this.state === 'attacking'; }
  free(a, b, wide = 0) {          // is the way from a to b open? One line, or three for something wide
    const d = b.clone().sub(a), L = d.length(); if (L < .1) return true; d.divideScalar(L); if (this.w.ray(a, d, L)) return false; if (!wide) return true;
    const s = new V3().crossVectors(d, Math.abs(d.y) > .9 ? new V3(1, 0, 0) : UP).normalize().multiplyScalar(wide); return !this.w.ray(a.clone().add(s), d, L) && !this.w.ray(a.clone().sub(s), d, L);
  }
  facing(nose, top, out) { const z = nose.clone().negate(), x = new V3().crossVectors(nose, top).normalize(), y = new V3().crossVectors(z, x); return out.setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, z)); }          // pointing this way, with this way up
  say(what, where, loud = 1, pitch = 1) { this.sound.from?.('hs_' + what, where, loud, pitch * any(.94, 1.06)); }

  /* ------------------------------ THE HUNT */
  stumble(why) {
    if (this.state !== 'hunting' || this.sinceStumble < 1.5) return; this.sinceStumble = 0; this.calm = 0; this.stumbles++; this.note.push(why);
    if (this.close && this.closeFor > 1.5 && this.rest <= 0) { this.pounce = true; return; }          // a second mistake with him right behind you
    if (!this.close) { this.close = true; this.closeFor = 0; } this.spot = 'behind'; this.spotFor = 0; this.say('snap', this.at('head'));
  }
  hunt(dt, far) {
    const r = this.rig, going = r.V, sp = going.length(); this.sinceStumble += dt; this.rest -= dt; this.yourSpeed += (going.x - this.yourSpeed) * Math.min(1, dt * .7);
    if (dt < .06 && this.lastGoing.length() > 13 && this.lastGoing.length() - sp > 7.5 && !r.hooks.some(h => h.on && h.vault)) this.stumble('you hit a rock'); this.lastGoing.copy(going);
    this.landed = r.grounded ? this.landed + dt : 0; if (this.landed > 1.2) { this.stumble('you stand about'); this.landed = -1.5; }
    this.slow = this.yourSpeed < 6.5 ? this.slow + dt : 0; if (this.slow > 2.5) { this.stumble('you are too slow'); this.slow = 0; }
    this.closeFor += dt; this.calm = this.yourSpeed > 9.5 && this.landed <= 0 ? this.calm + dt : 0; if (this.close && !this.pounce && this.calm > HUNT.calm) this.close = false;          // shaken off
    if (far > this.nextPounce && this.rest <= 0) this.pounce = true; if (!this.pounce) { this.patience = 0; return; }
    this.close = true; this.patience += dt; if (this.gap > 34 || (r.grounded && this.patience < 5) || r.caveAround(r.C)) return;          // he needs room: never inside a cave
    this.tryDraw -= dt; if (this.tryDraw > 0) return; this.tryDraw = .2; const m = this.draw(this.patience > 9); if (!m) return;
    this.pounce = false; this.move = this.lastMove = m; this.nextPounce = far + mix(HUNT.every, 350, clamp(far / 3000, 0, 1)) * any(.8, 1.2); this.go('closing');
  }
  way(out = new Q4()) { return this.facing(this.travel, UP, out); }
  // Would he be inside a rock? Look along his body, and along the way you will both fly while he attacks
  blocked(m) { const q = this.way(), o = m.you.clone().negate().add(SHOULDERS); let bad = 0; for (const a of [-11, 0, 17, 30]) { const p = o.clone(); p.z += a; p.applyQuaternion(q).add(this.eyes); if (!this.free(p, p.clone().addScaledVector(this.travel, this.rig.V.length() * 1.6))) bad++; } return bad / 4; }
  draw(anyway) {          // the next attack comes from a shuffled pack of twelve, so you meet them all
    if (this.forced) { const m = this.forced; if (!anyway && this.blocked(m) > .3) return null; this.forced = null; return m; }
    if (!this.pack.length) { this.pack = MOVES.filter(m => this.clips[m.name]); for (let i = this.pack.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [this.pack[i], this.pack[j]] = [this.pack[j], this.pack[i]]; } if (this.pack[0] === this.lastMove) this.pack.push(this.pack.shift()); }
    let best = -1, bad = anyway ? 2 : .3; for (let i = 0; i < this.pack.length; i++) { const b = this.blocked(this.pack[i]); if (b < bad) { bad = b; best = i; if (!b) break; } } return best < 0 ? null : this.pack.splice(best, 1)[0];
  }
  go(to) {
    this.state = to; this.clock = 0;
    if (to === 'closing') { const q = this.way().invert(); this.from.copy(this.pos).sub(this.eyes).applyQuaternion(q); this.fromTurn.copy(this.turn); this.stand.copy(this.move.you).negate(); this.shove.set(0, 0, 0); this.play('Swim', { fade: .4, at: (SWIM * 2 - HUNT.closing) % SWIM }); this.say('roar', this.at('head')); const hand = this.stand.x < 0 ? 0 : 1; for (let i = 0; i < 3; i++) setTimeout(() => this.rig.pulse(hand, .9), i * 190); }          // three buzzes in the hand on his side. Every attack starts like the first moment of his swimming, so the swim is timed to come round to it
    if (to === 'attacking') { this.play(this.move.name, { fade: .15 }); this.growled = false; }
  }
  // the blades ask this while they swing: did you hit the part that is coming?
  // It counts if the blade gets near it, OR if you slash towards it while the ring is white. (He covers the last 15 metres in half a second: too fast to wait for.)
  slash(a, b) {
    if (!this.ready || !this.open()) return false; const p = this.part(), d = b.clone().sub(a), t = clamp(p.clone().sub(a).dot(d) / Math.max(.001, d.lengthSq()), 0, 1), near = a.clone().addScaledVector(d, t).distanceTo(p) < Math.max(1.65, this.move.atHit - .55);
    const towards = b.clone().sub(this.eyes).normalize().dot(p.sub(this.eyes).normalize()) > .55; if (!near && !towards) return false; this.beat(); return true;
  }
  beat() {
    this.beaten++; this.rig.gas = Math.min(100, this.rig.gas + HUNT.gas); this.rig.pulse(2, 1); const away = this.P.clone().sub(this.eyes).normalize(); this.V.copy(this.rig.V).multiplyScalar(.45).addScaledVector(away, 11);          // he reels away from you
    this.say('roar', this.at('head'), .9, 1.25); this.say('snap', this.part(), 1, .8); for (let i = 0; i < 5; i++) this.addPuff(this.part(), new V3().randomDirection().multiplyScalar(5), .7, .5, 2.4, .6, [1, .97, .9], this.rig.V.clone().multiplyScalar(.7));
    this.mind = 'fly'; this.mindFor = 0; this.spot = 'behind'; this.spotFor = 0; this.close = this.pounce = false; this.rest = HUNT.rest; this.state = 'falling';
  }

  /* ------------------------------ HIS BRAIN */
  goal() {          // the spot he wants his shoulders to be
    const q = this.way(), want = this.close ? HUNT.closeGap : mix(HUNT.slowGap, HUNT.fastGap, clamp((this.yourSpeed - 7) / 16, 0, 1)), p = new V3();
    if (this.spot === 'left' || this.spot === 'right') p.set((this.spot === 'left' ? -1 : 1) * (19 + Math.abs(this.side)), this.high, -5 - this.high); else if (this.spot === 'above') p.set(this.side * .5, 17, -7); else p.set(this.side * (this.close ? .5 : 1), (this.close ? 2.6 : 5) + this.high, want + NOSE); return p.applyQuaternion(q).add(this.eyes);
  }
  think(dt) {
    this.spotFor += dt; const cave = this.rig.caveAround(this.rig.C);
    if (this.spotFor > this.spotTime || (cave && this.spot !== 'behind')) { this.spotFor = 0; const d = Math.random(); this.spot = this.close || cave || this.state !== 'hunting' || this.rest > 3 || d < .38 ? 'behind' : d < .63 ? 'left' : d < .88 ? 'right' : 'above'; this.spotTime = this.close ? any(1.4, 2.6) : this.spot === 'above' ? 3 : any(3.5, 6.5); this.side = any(-8, 8) * (cave ? .2 : 1); this.high = any(-2.5, 3.5) * (cave ? .2 : 1); }
    const goal = this.goal(); this.mindFor += dt;
    if (this.mind === 'fly') { this.fly(dt, goal); this.lookAgain -= dt; if (this.state === 'hunting' && this.mindFor > .5 && this.lookAgain <= 0) { this.lookAgain = .25; if (Math.random() < HUNT.rockLove) this.pickRock(goal); } }
    else if (this.mind === 'leap') {          // one smooth curve from where he is to the rock, decided once. It knows the start, the end, and the speed at both
      const t = Math.min(1, this.mindFor / this.leapTime), T = this.leapTime, was = this.P.clone(), t2 = t * t, t3 = t2 * t; this.P.set(0, 0, 0).addScaledVector(this.leapP, 2 * t3 - 3 * t2 + 1).addScaledVector(this.leapV, (t3 - 2 * t2 + t) * T).addScaledVector(this.aim, 3 * t2 - 2 * t3).addScaledVector(this.aimV, (t3 - t2) * T);
      if (dt > 1e-4) this.V.copy(this.P).sub(was).divideScalar(dt); this.top.copy(this.leapTop).lerp(this.aimTop, smooth(.25, .95, t)).normalize();
      if (t >= 1) { this.V.copy(this.aimV); this.top.copy(this.aimTop); this.mind = 'run'; this.mindFor = 0; this.landings++; this.thump(this.P.clone().addScaledVector(this.top, -SHOULDERS.y), this.top, 1); this.play('Gallop', { fade: .22, speed: .6 }); }          // eleven tonnes of dragon on one rock
    } else this.run(dt, goal);
    // Lost? If he is far off and you aren't looking, he picks up your trail again well behind you
    const off = this.P.distanceTo(this.eyes); this.hidden = off > 140 ? this.hidden + dt : 0; if (this.hidden > 1 && this.P.clone().sub(this.eyes).dot(this.rig.look) < 0) this.appear(70, 15, this.rig.V);
  }
  appear(back, high, speed) { this.P.copy(this.eyes).addScaledVector(this.travel, -back); this.P.y += high; this.V.copy(speed); this.nose.copy(this.travel); this.top.copy(UP); this.path.length = 0; this.mind = 'fly'; this.mindFor = this.hidden = 0; this.play('Swim', { fade: .05 }); }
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
    const pull = push.divideScalar(Math.max(1e-4, dt)), dir = this.V.clone().normalize(); pull.addScaledVector(dir, -pull.dot(dir)); this.top.lerp(new V3(pull.x / 38, 1, pull.z / 38).normalize(), Math.min(1, dt * 2.5)).normalize();          // and leans into the bend
  }
  pickRock(goal) {          // feel about for a rock one leap away, and take the one nearest to where he wants to be
    const q = this.way(), v = this.V.length(); let best = 1e9, T = 1;
    for (let k = 0; k < 9; k++) {
      const s = this.P.clone().addScaledVector(this.V, any(.35, 1.1)); s.y += 5; const a = any(-2.3, 2.3), feel = new V3(Math.sin(a), -Math.cos(a), -any(0, .9)).normalize().applyQuaternion(q), h = this.w.ray(s, feel, 38); if (!h || h.normal.y < -.35) continue;          // not hanging upside down
      const at = h.point.clone().addScaledVector(h.normal, SHOULDERS.y), go = at.clone().sub(this.P), d = go.length(); if (d < 9 || d > 52 || go.dot(this.V) < .25 * d * v || at.distanceTo(this.eyes) < 15) continue;          // too near, too far, behind him, or on to your head
      const t = clamp(d / Math.max(19, v * 1.05), .45, 1.7), cost = at.distanceTo(goal.clone().addScaledVector(this.rig.V, t)) + (h.normal.y < .4 ? 5 : 0); if (cost > 42 || cost >= best || !this.free(this.P, at.clone().addScaledVector(h.normal, .6))) continue;
      best = cost; T = t; this.aim.copy(at); this.aimTop.copy(h.normal); const f = this.rig.V.clone().normalize().add(this.travel); f.addScaledVector(h.normal, -f.dot(h.normal)).normalize(); this.aimV.copy(f).multiplyScalar(clamp(this.rig.V.length(), 11, 30));
    }
    if (best > 1e8) return; this.leapP.copy(this.P); this.leapV.copy(this.V); this.leapTop.copy(this.top); this.leapTime = T; this.mind = 'leap'; this.mindFor = 0; this.say('wingbeat', this.P, 1, .9);
  }
  run(dt, goal) {          // along the rock towards his spot, at about your speed. Behind? Faster. Ahead? Slower
    const to = goal.clone().addScaledVector(this.rig.V, .5).sub(this.P), flat = x => x.addScaledVector(this.top, -x.dot(this.top)), al = flat(to.clone().normalize().addScaledVector(this.travel, 1.2)).normalize(), fast = clamp(this.rig.V.length() + to.dot(this.travel) * .8, 10, HUNT.topSpeed * .9);
    this.V.add(al.multiplyScalar(fast).sub(this.V).clampLength(0, HUNT.strength * 1.3 * dt)); flat(this.V); const next = this.P.clone().addScaledVector(this.V, dt), down = this.top.clone().negate(), h = this.w.ray(next.clone().addScaledVector(this.top, 1.5), down, SHOULDERS.y + 5.7), wall = this.w.ray(this.P, this.V.clone().normalize(), 7);
    if (!h || wall || h.normal.dot(this.top) < .3 || this.mindFor > HUNT.runFor || this.state !== 'hunting') {          // the rock ends, or he has had enough of it: kick off
      this.thump(this.P.clone().addScaledVector(this.top, -SHOULDERS.y), this.top, .7); this.V.addScaledVector(this.top, wall ? 18 : 9).addScaledVector(this.travel, 2.5); this.mind = 'fly'; this.mindFor = 0; this.lookAgain = .1; this.play('Swim', { fade: .35, at: any(0, 4) }); this.say('wingbeat', this.P); this.wing = .9; return;
    }
    this.top.lerp(h.normal, Math.min(1, dt * 7)).normalize(); this.P.copy(next).lerp(h.point.clone().addScaledVector(this.top, SHOULDERS.y), Math.min(1, dt * 12)); this.now?.setEffectiveTimeScale(clamp(this.V.length() / 27, .45, 1.05));
  }

  /* ------------------------------ HIS BODY */
  put(dt) {
    if (this.state === 'hunting' || this.state === 'falling') { this.nose.lerp(this.V.clone().normalize(), Math.min(1, dt * 5)).normalize(); this.facing(this.nose, this.top, this.turn); this.pos.copy(SHOULDERS).applyQuaternion(this.turn).negate().add(this.P).add(this.shove); return; }
    // coming alongside and attacking: now he flies WITH you, so the fight is steady and fair
    const q = this.way(), here = this.stand.clone(); this.turn.copy(q);
    if (this.state === 'closing') { const t = smooth(0, 1, this.clock / HUNT.closing), side = Math.abs(this.stand.x) > .5 ? Math.sign(this.stand.x) : 1, out = Math.sin(t * Math.PI) * 11; here.copy(this.from).lerp(this.stand, t); here.x += side * out; if (this.stand.y < -4) here.y -= out * .4; this.turn.copy(this.fromTurn).slerp(q, smooth(0, .8, t)); }          // he swings OUT first and comes in beside you, never through you
    this.pos.copy(here).applyQuaternion(q).add(this.eyes).add(this.shove); const was = this.P.clone(); this.P.copy(SHOULDERS).applyQuaternion(this.turn).add(this.pos); if (dt > 1e-4) this.V.copy(this.P).sub(was).divideScalar(dt); this.nose.set(0, 0, -1).applyQuaternion(this.turn); this.top.copy(UP).applyQuaternion(this.turn);          // his brain hears where he is, so it can take over afterwards
  }
  pose(dt) {
    const P = this.path; if (!P.length) for (let i = 0; i < 124; i++) P.push(this.P.clone().addScaledVector(this.nose, -STEP * i)); let guard = 0; while (this.P.distanceTo(P[0]) > STEP && guard++ < 130) { const q = P.pop(); q.copy(this.P).sub(P[0]).normalize().multiplyScalar(STEP).add(P[0]); P.unshift(q); }          // his trail: a point every 35 cm, the newest first
    const free = this.state === 'hunting' || this.state === 'falling' || (this.state === 'closing' && this.clock < HUNT.closing * .45), toward = (a, b, r) => a + clamp(b - a, -r * dt, r * dt); this.trailOn = toward(this.trailOn, free ? 1 : 0, free ? .9 : 1.1); this.lookOn = toward(this.lookOn, this.state === 'hunting' && this.gap < 70 ? .8 : 0, 1.3);
    const inv = this.turn.clone().invert(); for (let i = 0; i < this.trail.length; i++) { const k = Math.min(i * 2, P.length - 5); this.trail[i].copy(P[Math.max(0, k - 2)]).sub(P[k + 3]).normalize().applyQuaternion(inv); }
    this.mixer.update(dt); const see = this.eyes.clone().sub(this.at('neck10')).normalize().applyQuaternion(inv); if (see.z > .17) { see.z = .17; see.normalize(); } this.look.lerp(see, Math.min(1, dt * 3.5)).normalize();          // he looks at you, but never further round than a neck can turn
    const F = this._f ||= new V3(0, 0, -1), lookQ = new Q4().setFromUnitVectors(F, this.look), ID = new Q4(), amount = smooth(0, 1, this.trailOn), d = new V3();
    for (const j of this.info) {          // parents come before their children. Each joint on his long line gets an extra turn, and everything hanging on it goes along
      const up = j.up >= 0 ? this.info[j.up] : null; j.base.copy(j.b.quaternion); if (up) j.base.premultiply(up.base); if (j.s === null) { if (up) j.turn.copy(up.turn); else j.turn.identity(); continue; }
      if (j.s >= 0) j.turn.copy(ID).slerp(lookQ, this.lookOn * smooth(0, 12.6, j.s)); else { const a = clamp(-j.s / .7, 0, this.trail.length - 1.001), k = Math.floor(a); d.copy(this.trail[k]).lerp(this.trail[k + 1], a - k).normalize(); j.turn.setFromUnitVectors(F, d); if (amount < .999) j.turn.slerp(ID, 1 - amount); }
      const full = up ? up.turn.clone().multiply(up.base) : new Q4(); j.b.quaternion.copy(full.invert().multiply(j.turn).multiply(j.base));
    }
    this.settle(); if (this.P.distanceTo(this.eyes) > 62) return;
    // THE COMFORT RULE: if any joint is too near your eyes, move ALL of him aside by what is missing. The shove fades slowly, so he never jumps back
    this.shove.multiplyScalar(Math.exp(-1.2 * dt)); const b = new V3(); for (let t = 0; t < 4; t++) { let near = 1e9, who = null; for (const j of this.hard) { b.setFromMatrixPosition(j.matrixWorld); const e = b.distanceTo(this.eyes); if (e < near) { near = e; who = b.clone(); } } if (near >= HUNT.keepAway || t === 3) { this.nearest = Math.min(this.nearest, near); break; } const a = who.sub(this.eyes); if (a.lengthSq() < 1e-4) a.copy(UP); a.normalize().multiplyScalar(HUNT.keepAway - near + .01); this.shove.add(a); this.pos.add(a); this.settle(); }
  }
  settle() { this.root.matrix.compose(this.pos, this.turn, this._one ||= new V3(1, 1, 1)); this.root.matrixWorld.copy(this.root.matrix); for (const c of this.root.children) c.updateMatrixWorld(true); }

  /* ------------------------------ BREATH, FEET AND STONES */
  addPuff(at, go, life, small, big, thick, tint, withYou) { const x = this.puff[this.nextPuff]; this.nextPuff = (this.nextPuff + 1) % this.puff.length; x.at.copy(at); x.go.copy(go); if (withYou) x.withYou.copy(withYou); else x.withYou.set(0, 0, 0); Object.assign(x, { age: 0, life, small, big, thick, tint, spin: Math.random() }); }
  addStones(at, up, n, push) { for (let i = 0; i < n; i++) { const x = this.stone[this.nextStone]; this.nextStone = (this.nextStone + 1) % this.stone.length; const s = any(.10, .42); x.size.set(s, s * any(.6, 1.1), s * any(.6, 1)); x.at.copy(at).add(new V3().randomDirection().multiplyScalar(1.4)); x.go.randomDirection().multiplyScalar(.9).add(up).normalize().multiplyScalar(push * any(.3, 1)); x.spin.randomDirection().multiplyScalar(any(1.5, 7)); x.age = 0; } }
  thump(at, up, big) {
    const off = at.distanceTo(this.eyes); this.say(big > .85 ? 'land' : 'stomp', at, .55 + .45 * big, big > .85 ? 1 : 1.1 - .2 * big); if (big > .85) this.say('rubble', at, .7); const felt = (1 - clamp(off / 45, 0, 1)) ** 2 * (.35 + .6 * big); if (felt > .05) this.rig.pulse(2, felt); if (off > 110) return;
    const a = new V3().crossVectors(up, new V3().randomDirection()).normalize(), n = big > .6 ? 6 : 2; for (let i = 0; i < n; i++) { const o = a.clone().applyAxisAngle(up, i * 2 * Math.PI / n); this.addPuff(at.clone().addScaledVector(o, .9).addScaledVector(up, .5), o.multiplyScalar(5.2 * big).addScaledVector(up, 1.3), 1.1 + .7 * big, 1.3 + 1.3 * big, 3 + 4.2 * big, .5, [.62, .53, .43]); } if (big > .6) this.addStones(at.clone().addScaledVector(up, .3), up, big > .85 ? 8 : 4, 9);
  }
  senses(dt) {
    const head = this.at('head'), out = head.clone().sub(this.at('neck20')).normalize(), mouth = head.clone().addScaledVector(out, 1.6);
    this.breath -= dt * (this.close ? 1.15 : .85); if (this.breath <= 0) { this.out = !this.out; this.breath = this.out ? 1.8 : 1.2; if (this.gap < 60) this.say(this.out ? 'breathout' : 'breathin', mouth, this.out ? 1 : .6, .95); if (this.out && this.gap < 13) this.rig.pulse(2, .28 * (1 - this.gap / 13) + .08); }
    this.puffWait -= dt; if (this.out && this.breath > .7 && this.puffWait <= 0 && this.gap < 50) { this.puffWait = .13; this.addPuff(mouth, out.multiplyScalar(11.5).add(new V3().randomDirection().multiplyScalar(1.9)), 1.6, .45, 2.3, .42, [1, 1, 1.02], this.rig.V.clone().multiplyScalar(.96)); }          // hot breath that rolls along with you, past your head
    this.wing -= dt; if (this.mind !== 'run' && this.wing <= 0) { this.wing = 1.05; if (this.gap < 90) this.say('wingbeat', this.at('neck05'), .8); }
    // FOOTFALLS. Not a timer: the sound comes when a foot really stops going down and starts going up again
    ['handL', 'handR', 'ankleL', 'ankleR'].forEach((n, i) => { const f = this.feet[i], p = this.at(n), h = p.clone().sub(this.P).dot(this.top) + SHOULDERS.y; f.wait -= dt; if (this.mind === 'run' && this.state === 'hunting' && f.wait <= 0 && f.was < f.last && h > f.was && f.was < 2.6) { f.wait = .3; this.footfalls++; this.thump(p.addScaledVector(this.top, -.8), this.top, i < 2 ? .5 : .4); } f.last = f.was; f.was = h; });
    this.sound.song?.(this.close ? .35 : .7, mouth);
  }
  drift(dt) {          // moves the clouds and the stones, and hands them to the graphics chip
    const A = this.puffs.geometry.attributes, at = A.at.array, ti = A.tint.array; let n = 0;
    for (const x of this.puff) { if (x.age >= x.life) continue; x.age += dt; x.go.multiplyScalar(Math.exp(-1.6 * dt)); x.at.addScaledVector(x.go, dt).addScaledVector(x.withYou, dt); const d = x.at.clone().sub(this.eyes), L = d.length(); if (L < 1.2) x.at.copy(this.eyes).addScaledVector(d.divideScalar(L || 1), 1.2); const t = clamp(x.age / x.life, 0, 1), fade = x.thick * smooth(0, .12, t) * (1 - t) * smooth(1, 3.6, L); at.set([x.at.x, x.at.y, x.at.z, mix(x.small, x.big, Math.sqrt(t))], n * 4); ti.set([...x.tint, Math.floor(x.spin * 50) + Math.min(.98, fade)], n * 4); n++; }
    this.puffs.geometry.instanceCount = n; this.puffs.visible = n > 0; A.at.needsUpdate = A.tint.needsUpdate = n > 0;
    let k = 0; const m = new THREE.Matrix4(), q = new Q4(), e = new THREE.Euler(); for (const x of this.stone) { if (x.age > 3) continue; x.age += dt; x.go.y -= 9.8 * dt; x.at.addScaledVector(x.go, dt); this.stones.setMatrixAt(k++, m.compose(x.at, q.setFromEuler(e.set(x.spin.x * x.age, x.spin.y * x.age, x.spin.z * x.age)), x.size)); } this.stones.count = k; this.stones.visible = k > 0; if (k) this.stones.instanceMatrix.needsUpdate = true;
  }

  /* ------------------------------ every frame */
  update(dt, { rig, world, eyes, running, lose }) {
    if (!this.ready || dt <= 0) return; this.rig = rig; this.w = world; this.eyes.copy(eyes); if (!this.on || !running) { if (this.state !== 'waiting' && !running && this.root.visible) { this.put(dt); this.pose(dt); } this.drift(dt); this.ring.visible = false; if (!this.on && this.root.visible) this.reset(); return; }
    if (this.startX === null) this.startX = eyes.x; const far = eyes.x - this.startX, going = rig.V, want = going.length() > 3 ? going.clone().normalize() : this.travel.clone(); want.y = clamp(want.y, -.25, .25); this.travel.lerp(want.normalize(), Math.min(1, dt * (this.state === 'attacking' ? .7 : 1.2))).normalize(); this.clock += dt;          // which way you are going, smoothed a lot, so one swing doesn't throw a 46 m dragon about
    if (this.state === 'waiting') {
      if (far > 7) { Object.assign(this, { close: true, closeFor: 0, calm: 0, sinceStumble: 0, slow: 0, landed: 0, rest: 6, yourSpeed: 15, nextPounce: HUNT.first, patience: 0, tryDraw: 0, stumbles: 0, spot: 'behind', spotFor: 0, spotTime: 3, side: 0, high: 0, trailOn: 1, lookOn: 0, lookAgain: .5, feel: 0, bend: null, hidden: 0, breath: .2, out: false, puffWait: 0, wing: 0, beatT: 0 }); this.shove.set(0, 0, 0); this.appear(42 + NOSE, 14, going.clone().addScaledVector(this.travel, 17)); this.state = 'hunting'; this.clock = 0; this.root.visible = true; this.say('roar', this.P); }          // THE START: your first leap off the island, and he bursts out behind you
      else { this.drift(dt); return; }
    }
    if (this.state === 'hunting') { this.think(dt); this.hunt(dt, far); }
    else if (this.state === 'closing') { if (this.clock >= HUNT.closing) this.go('attacking'); }
    else if (this.state === 'attacking') { if (!this.growled && this.until() < .75) { this.growled = true; this.say('strike', this.part()); } if (this.safe && this.until() < .15) this.beat(); else if (this.until() < -HUNT.openAfter) { this.caught++; this.say('snap', this.at('head')); rig.pulse(2, 1); this.state = 'won'; this.clock = 0; lose?.(this.move.name); } }
    else if (this.state === 'falling') { this.think(dt); if (this.clock >= this.move.long) { this.play('Swim', { fade: .4, at: this.move.long % SWIM }); this.state = 'hunting'; this.clock = 0; } }
    this.put(dt); this.pose(dt); this.gap = this.at('head').distanceTo(eyes); this.senses(dt); this.drift(dt);
    if (this.state === 'hunting' && this.gap < 20) { const k = 1 - this.gap / 20; this.beatT -= dt; if (this.beatT <= 0) { this.beatT = mix(1.1, .5, k); rig.pulse(2, .08 + .16 * k); } }          // your heartbeat: faster and stronger the nearer he is
    // THE LIGHTS: red on the part that is coming, white when it is time to slash it
    const hot = this.state === 'attacking' && this.until() > -HUNT.openAfter, R = this.ring; R.visible = hot; lampU.uFill.value = this.gap < 40 ? 1 : 0;
    if (hot) { const p = this.part(), o = this.open(), k = clamp(1 - (this.until() - HUNT.openBefore) / (this.move.hit - HUNT.openBefore), 0, 1); R.material.uniforms.uK.value = o ? 1 : k; R.material.uniforms.uOpen.value = o ? 1 : 0; R.material.uniforms.uC.value.set(1, o ? .95 : .10, o ? .88 : .04); R.position.copy(p).lerp(eyes, .12); R.scale.setScalar(5 + .06 * p.distanceTo(eyes)); lampU.uLamp.value.copy(p).add(eyes.clone().sub(p).normalize().multiplyScalar(1.5)); lampU.uLampC.value.set(...(o ? [1.1, 1.05, 1] : [1.5, .10, .04])).multiplyScalar(clamp(this.clock / .5, 0, 1)); } else lampU.uLampC.value.setScalar(0);
  }
  // just before drawing: turn the ring to your eyes, and don't draw him at all when he is behind you
  show(frustum, headQ) { if (!this.ready || !this.root.visible) return; this.ring.quaternion.copy(headQ); const s = this._s ||= new THREE.Sphere(); let seen = false; for (const n of ['head', 'root', 'back20', 'bell']) { this.at(n, s.center); s.radius = 14; if (frustum.intersectsSphere(s)) { seen = true; break; } } if (!seen) for (const n of ['wingMiddle7L', 'wingMiddle7R']) { this.at(n, s.center); s.radius = 10; if (frustum.intersectsSphere(s)) { seen = true; break; } } for (const m of this.meshes) m.visible = seen; }
  test(name) { this.forced = MOVES.find(m => m.name === name); this.pounce = true; this.patience = 10; this.nextPounce = 1e9; this.rest = 0; }          // for tests: come now, with this attack
  report() { return { state: this.state, mind: this.mind, gap: +this.gap.toFixed(1), close: this.close, stumbles: this.stumbles, beaten: this.beaten, caught: this.caught, landings: this.landings, footfalls: this.footfalls, nearest: +this.nearest.toFixed(2), last: this.note.slice(-4) }; }
}
