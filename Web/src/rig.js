// rig.js - the grapple itself. The same rules as GrappleRig.cpp in the real game, in metres instead of centimetres.
//
// HOW TO READ IT (beginner notes)
// - C is where your body is, V is which way and how fast you are moving. Everything below only ever changes V; then V moves C.
// - T holds every number you might want to change (rope range, speed, gravity...). Change one, run ship.sh, feel the difference.
//   Three are gentler than in the Unreal game, so a first go is easier: gasHook (1 instead of 2), gasReel (1.2 instead of 2.5),
//   and gas comes back while you stand on a rock.
// - fire()    = the trigger was pulled: find a rock, spend gas, then choose() the way past it.
// - choose()  = looks for open air under or beside the hook, and the rope carries you through THAT, not into the rock.
// - aimCave() = inside a cave it follows the middle of the tunnel instead.
// - step()    = one tiny moment (1/120 of a second): gravity, boost, rope, dodging, then bump() keeps you out of the rock.
// - "passed" means you have gone by the hook and are swinging up the other side: that is when letting go flings you.
import * as THREE from 'three';
import { along, pointOn } from './world.js';
const V3 = THREE.Vector3, clamp = THREE.MathUtils.clamp, lerp = THREE.MathUtils.lerp, UP = new V3(0, 1, 0);
export const T = { range: 60, assist: 13, minRope: 2.5, topSpeed: 36, pull: 40, steer: 3.2, lift: .22, keep: 15, letGoAt: .45, fling: 1.10, flingUp: 4.2, dodgeSeconds: .75, dodge: 9, maxAccel: 85, gravity: 14, drag: .04, max: 58, gasUse: 30, boost: 16, gasReel: 1.2, emptyPull: .5, gasHook: 1, stiff: 110, damp: .65, progressive: 1, stall: .2, caveSpeed: 26, walk: 4.5, jump: 5.2, kick: 9.5, kickUp: 6.5, climb: 3.8, mass: 70 };
const clampLen = (v, m) => { const l = v.length(); if (l > m) v.multiplyScalar(m / l); return v; };
export class Rig {
  constructor(world) {
    this.w = world; this.C = new V3(); this.V = new V3(); this.look = new V3(1, 0, 0); this.move = new V3(); this.gas = 100; this.grounded = false; this.boost = false; this.climbing = false; this.wallTime = -9; this.wallN = new V3(); this.time = 0; this.lead = 0;
    this.hooks = [0, 1].map(() => ({ on: false, anchor: new V3(), len: 0, pass: new V3(), passed: false, over: false, vault: null, line: null, detour: false, again: 0, stalled: 0, born: 0, rock: null }));
    this.reel = [true, true]; this.pulse = () => {}; this.event = () => {}; this.safe = new V3(); this.tension = [0, 0]; this.wantUp = false; this.load = 1; this.eyeUp = .78; this.posts = [];
  }
  // what would this hand's hook hit? Straight ahead first; if that misses, the rock nearest to where you point
  aim(from, dir) {
    const h = this.w.ray(from, dir, T.range); if (h) return h;
    let best = Math.cos(T.assist * Math.PI / 180), out = null; const to = new V3();
    for (const r of this.w.rocks) {          // (never help you aim at a cave you are inside: on the way out that pulled you back in)
      to.copy(r.centre).sub(from); const d = to.length(); if (d < r.radius * .9 || d > T.range + r.radius) continue; to.divideScalar(d); const c = to.dot(dir);
      // big rocks: aim at the side of them nearest to where you point, not only at the middle
      const ang = Math.acos(clamp(c, -1, 1)), size = Math.asin(Math.min(1, r.radius * .55 / d)), c2 = Math.cos(Math.max(0, ang - size)); if (c2 <= best) continue;
      const side = dir.clone().multiplyScalar(d).sub(to.clone().multiplyScalar(d)); clampLen(side, r.radius * .45);
      for (const k of [1, .5, 0]) { const p = r.centre.clone().addScaledVector(side, k).sub(from).normalize(), g = this.w.ray(from, p, T.range); if (g) { best = c2; out = g; break; } }
    }
    return out;
  }
  fire(i, from, dir) {
    const h = this.aim(from, dir); if (!h) { this.pulse(i, .15); this.event('miss', i); return false; }
    if (this.gas < T.gasHook) { this.pulse(i, .1); return false; }
    this.gas -= T.gasHook; const H = this.hooks[i], C = this.C;
    Object.assign(H, { on: true, was: null, anchor: h.point, len: Math.max(T.minRope, C.distanceTo(h.point)), passed: false, over: false, vault: null, line: null, detour: false, again: 0, stalled: 0, tries: 0, born: this.time, rock: h.rock, from: 0 });
    if (h.point.y < C.y - 1.5) {                      // hooked something lower: land on top of it
      const t = this.w.ray(h.point.clone().addScaledVector(UP, 15), new V3(0, -1, 0), 15.6); if (t && t.normal.y > .6 && t.point.y > h.point.y - .2) { const top = t.point.clone().addScaledVector(UP, 1.25); if (this.w.clear(C, top, .4) > .9) H.vault = top; }          // only if nothing is in the way
    }
    this.pulse(i, .7); this.event('hook', i);
    if (!H.vault) { this.choose(i, h.rock); H.from = H.pass.distanceTo(C); if (this.grounded) { this.V.y = Math.max(this.V.y, 5.5); this.grounded = false; } }
    this.lead = i; return true;
  }
  caveAround(C) { for (const r of this.w.rocks) if (r.line && r.centre.distanceTo(C) < r.radius && along(r.line, C).away < 7.5 * r.scale) return r; return null; }
  aimCave(H, C) {
    const a = along(H.line, C), out = a.at > .75 * a.long;
    for (let s = Math.min(a.at + 18, a.long); s >= (out ? a.at + 1.5 : a.at + 1); s -= 2.5) { const p = pointOn(H.line, s); if (this.w.clear(C, p, 1.1) > .97) { H.pass.copy(p); H.detour = false; return true; } }
    if (H.detour && H.pass.distanceTo(C) > 3) return true;
    const beside = a.at > .3 * a.long, end = H.line[H.line.length - 1], toEnd = C.distanceTo(end), st = new V3(); let best = 1e9;
    for (const far of [5, 10, 20, 32]) {
      if (far < 6 && !out) continue;
      for (let t = 0; t < 10; t++) for (const up of [-25, 10, 45]) {
        const y = t * .628, e = up * .01745; st.set(Math.cos(y) * Math.cos(e), Math.sin(e), Math.sin(y) * Math.cos(e)).multiplyScalar(far).add(C);
        if (out && st.distanceTo(end) > toEnd + 2) continue; if (this.w.clear(C, st, 1.1) < .97) continue;
        const low = 3 * Math.max(0, H.line[0].y - 25 - st.y); let cost = (beside ? 0 : 300) + far * .35 + st.distanceTo(end) + low;
        if (cost < best) { best = cost; H.pass.copy(st); H.detour = true; } if (beside) continue;
        for (let k = 0; k < 5; k++) { const s = clamp(a.at + 15 - k * 10, 0, a.long), p = pointOn(H.line, s), round = far + st.distanceTo(p) - s * .6 + low; if (round >= best || this.w.clear(st, p, 1.1) < .97) continue; best = round; H.pass.copy(st); H.detour = true; break; }
      }
    }
    return best < 1e8;
  }
  // the arc: looks for open air under or beside the hook, and the rope carries you through THAT
  choose(i, bitten) {
    const H = this.hooks[i], C = this.C, F = H.anchor.clone().sub(C), far = F.length(); F.y = 0;
    if (F.lengthSq() < 1) F.set(this.V.x, 0, this.V.z); if (F.lengthSq() < 1) F.set(this.look.x, 0, this.look.z); F.normalize();
    const side = new V3(-F.z, 0, F.x), going = this.V.clone().addScaledVector(this.move, 6).dot(side), bestDrop = clamp(.3 * far, 4.5, 10);
    H.passed = false; H.over = H.anchor.y < C.y - 1; H.line = null; H.stalled = 0;
    const cave = bitten && bitten.line ? bitten : this.caveAround(C);
    if (cave) { const a = along(cave.line, C); H.line = cave.line; H.detour = false; H.again = 0; if (a.long - a.at > 6 && this.aimCave(H, C)) return; H.line = null; }
    // 28 possible ways past the hook: a quick look at each first, then a careful look at the best few (so the headset never stutters)
    const P = new V3(), O = new V3(), ways = []; let best = -1e9;
    for (const drop of [4.5, 7, 10, 13.5]) for (const aside of [0, 3, -3, 6, -6, 9, -9]) {
      const p = H.anchor.clone().addScaledVector(UP, H.over ? drop * .7 : -drop).addScaledVector(side, aside).addScaledVector(F, 1.2), taste = -Math.abs(aside) / 7 - Math.abs(drop - bestDrop) / 9 + (aside * going > 0 ? .4 : 0);
      O.copy(p).addScaledVector(F, 15).addScaledVector(UP, 3.5); ways.push({ p, taste, s: this.w.clear(C, p, 0) * 6 + this.w.clear(p, O, 0) * 4 + taste });
    }
    ways.sort((a, b) => b.s - a.s);
    for (const w of ways.slice(0, 8)) { O.copy(w.p).addScaledVector(F, 15).addScaledVector(UP, 3.5); const s = this.w.clear(C, w.p, 1.1) * 6 + this.w.clear(w.p, O, 1.1) * 4 + w.taste; if (s > best) { best = s; H.pass.copy(w.p); } if (s > 9.6 + w.taste) break; }
  }
  letGo(i) { const H = this.hooks[i]; if (H.on && H.passed && !H.vault && this.V.y > -2) { this.V.multiplyScalar(T.fling); this.V.y += T.flingUp; this.pulse(i, .35); this.event('fling', i); } this.release(i); }
  release(i) { const H = this.hooks[i]; if (H.on) this.event('off', i); H.on = false; H.vault = null; H.passed = false; }
  step(dt) {
    this.time += dt; const { V, C, hooks } = this, any = hooks[0].on || hooks[1].on; this.tension[0] = this.tension[1] = 0; const done = [false, false];
    if (this.grounded && !any) { const k = Math.min(1, 10 * dt); V.x += (this.move.x * T.walk - V.x) * k; V.z += (this.move.z * T.walk - V.z) * k; V.y = Math.max(V.y, 0); this.gas = Math.min(100, this.gas + 35 * dt); }
    else { V.y -= T.gravity * dt; V.multiplyScalar(1 - T.drag * dt); V.addScaledVector(this.move, 3 * dt); }
    let burn = this.boost; const onWall = !this.grounded && this.time - this.wallTime < .25;
    if (onWall && this.boost && !any) { if (!this.climbing) this.pulse(2, .35); this.climbing = true; const n = this.wallN, up = UP.clone().addScaledVector(n, -n.y).normalize(); V.copy(up).multiplyScalar(T.climb).addScaledVector(n, -.6); burn = false; }
    else if (this.climbing) { this.climbing = false; const n = this.wallN; if (!this.boost) { const l = new V3(this.look.x, 0, this.look.z).normalize(); if (l.dot(n) < -.2) l.set(0, 0, 0); V.copy(n).addScaledVector(l, .8).normalize().multiplyScalar(T.kick); V.y += T.kickUp; this.pulse(2, .7); } else { V.copy(n).multiplyScalar(-3.8); V.y += 3.2; } }
    const before = V.clone();
    if (burn && this.gas > 0 && !this.grounded) { V.addScaledVector(this.look, T.boost * dt); V.y += T.gravity * .35 * dt; this.gas = Math.max(0, this.gas - T.gasUse * dt); }
    const power = this.gas > 0 ? 1 : T.emptyPull; if ((hooks[0].on && this.reel[0]) || (hooks[1].on && this.reel[1])) this.gas = Math.max(0, this.gas - T.gasReel * dt);
    for (let i = 0; i < 2; i++) {
      const H = hooks[i]; if (!H.on || !this.reel[i]) continue;
      if (H.vault) { const to = H.vault.clone().sub(C), d = to.length(); H.stalled = V.lengthSq() < 6 ? H.stalled + dt : 0; if (H.stalled > .45) { done[i] = true; continue; } H.len = Math.max(H.len, H.vault.distanceTo(H.anchor)); const want = to.normalize().multiplyScalar(clamp(d * 2.2, 5, 18)); if (H.vault.y > C.y) want.y += 2.5; V.lerp(want.multiplyScalar(power), Math.min(1, 4.5 * dt)); V.y += T.gravity * dt; if (d < 1.1) done[i] = true; continue; }
      const D = C.clone().sub(H.anchor), dist = D.length(); if (i !== this.lead && hooks[this.lead].on) { H.len = Math.max(H.len, dist); continue; }
      if (H.line) {
        H.again -= dt; if (H.again <= 0) { H.again = .07; this.aimCave(H, C); }
        const U = H.pass.clone().sub(C), close = U.length() < 6; U.normalize(); const a = V.dot(U), want = Math.max(7, T.caveSpeed * (close ? .6 : 1) * lerp(.6, 1, power));
        V.addScaledVector(U, clamp((want - a) * 2, -9, T.pull * power) * dt); const b = V.dot(U); V.addScaledVector(V.clone().addScaledVector(U, -b), -Math.min(1, T.steer * 1.6 * dt)); V.y += T.gravity * dt; H.len = Math.max(T.minRope, dist); this.tension[i] += .4;
        H.stalled = V.lengthSq() < 4 ? H.stalled + dt : 0; if (H.stalled > .7) { H.stalled = 0; H.line = null; done[i] = true; continue; }        // pressed against the rock: let go rather than hang there
        if (C.distanceTo(H.line[H.line.length - 1]) < 5) { H.passed = true; done[i] = true; } else if (D.clone().divideScalar(Math.max(dist, .01)).dot(U) > .7) done[i] = true; continue;
      }
      const passLen = Math.max(5, H.pass.distanceTo(H.anchor)), to = H.pass.clone().sub(C), far = to.length();
      if (!H.passed && (far < 2.6 || (far < 9 && to.dot(V) < 0))) { H.passed = true; H.since = this.time; }
      H.stalled = V.lengthSq() < 9 ? H.stalled + dt : 0; if (H.stalled > .5) { H.stalled = 0; if (++H.tries > 2) { done[i] = true; continue; } const t = H.tries; this.choose(i, null); H.tries = t; }
      if (!H.passed) {
        const U = to.divideScalar(Math.max(far, .01)), a = V.dot(U), full = Math.max(6, H.from), down = 1 - Math.min(1, far / full), want = Math.max(a * .985, T.topSpeed * lerp(.6, 1, power) * lerp(.50, 1, down * down * (3 - 2 * down)));
        // (want = slow at the top of the swing, fastest at the bottom: that is what weight feels like)
        V.addScaledVector(U, Math.min((want - a) * 4.5, T.pull * power) * dt);
        const b = V.dot(U); V.addScaledVector(V.clone().addScaledVector(U, -b), -Math.min(1, T.steer * dt)); V.y += T.gravity * T.lift * dt; H.len = Math.min(H.len, Math.max(dist, passLen)); H.len = Math.max(H.len - 3 * dt, Math.max(passLen, dist - T.stall)); this.tension[i] += .4;
      } else {
        H.len = passLen; const N = D.clone().divideScalar(Math.max(dist, .01)), al = V.clone().addScaledVector(N, -V.dot(N)); if (al.length() < T.keep) V.addScaledVector(al.normalize(), 12 * dt);
        const fl = new V3(V.x, 0, V.z).normalize(); if (H.over || (N.dot(fl) > T.letGoAt && V.y > 0)) done[i] = true;
        // whirling round the hook instead of swinging past it? Let go as soon as you are heading where you look
        else if (this.time - H.since > 1.1) { const l = new V3(this.look.x, 0, this.look.z).normalize(); if (fl.dot(l) > .8 && V.y > -3) done[i] = true; }
        // three quarters of the way round one hook is a whirl, not a swing: let go (the PC game has the same rule)
        { const d = C.clone().sub(H.anchor).normalize(); if (H.was) { H.turn.add(H.was.clone().cross(d)); H.was.copy(d); } else { H.was = d; H.turn = new V3(); } if (H.turn.length() > 4.4) done[i] = true; }
      }
    }
    const om = Math.sqrt(T.stiff), dm = 2 * T.damp * om;     // the rope gives a little, like a spring, so it never jolts
    for (let i = 0; i < 2; i++) { const H = hooks[i]; if (!H.on) continue; const D = C.clone().sub(H.anchor), dist = D.length(), st = dist - H.len; if (st > 0 && dist > .001) { D.divideScalar(dist); let p = T.stiff * (1 + (st / T.progressive) ** 2) * st + dm * V.dot(D); if (!H.vault) p = Math.min(p, 52); if (p > 0) { V.addScaledVector(D, -p * dt); this.tension[i] += p / 60; } } }
    if (any) { const push = V.clone().sub(before); clampLen(push, T.maxAccel * dt); V.copy(before).add(push); }
    // how hard the rope pulls on you, in g. Standing still on the ground is 1; the bottom of a fast swing is 3 or more.
    let g = this.grounded ? 1 : 0; for (const H of hooks) if (H.on && !H.vault) { const D = H.anchor.clone().sub(C), L = Math.max(3, D.length()); D.divideScalar(L); const al = V.dot(D), round = Math.max(0, V.lengthSq() - al * al) / L; g = Math.max(g, (round + Math.max(0, D.y) * T.gravity + V.clone().sub(before).length() / dt * .35) / 9.8); }
    this.load += (Math.min(g, 6) - this.load) * Math.min(1, dt * 11);
    this.dodge(dt); clampLen(V, T.max); const N = C.clone().addScaledVector(V, dt);
    for (const H of hooks) { if (!H.on) continue; const D = N.clone().sub(H.anchor), dist = D.length(), lim = H.len + 4; if (dist > lim) { D.divideScalar(dist); N.copy(H.anchor).addScaledVector(D, lim); const o = V.dot(D); if (o > 0) V.addScaledVector(D, -o); } }
    for (let i = 0; i < 2; i++) if (done[i]) { if (hooks[i].vault) { this.release(i); V.multiplyScalar(.25); } else this.letGo(i); }
    if (this.grounded && any && V.y > .3) this.grounded = false; this.bump(N);
  }
  dodge(dt) {                                         // look a moment ahead and lean round rock: a turn, not a brake
    const V = this.V, sp = V.length(), L = this.hooks[this.lead]; if (this.grounded || this.climbing || sp < 3 || this.hooks[0].vault && this.hooks[0].on || this.hooks[1].vault && this.hooks[1].on || (L.on && L.line)) return;
    const g = V.clone().divideScalar(sp), look = clamp(sp * T.dodgeSeconds, 3.5, 24); this._dt = (this._dt || 0) - dt; if (this._dt <= 0) { this._dt = .03; let h = this.w.ray(this.C, g, look, this.w.near); if (!h) { const f = this.C.clone(); f.y -= .7; h = this.w.ray(f, g, look, this.w.near); } this._hit = h; } const h = this._hit; if (!h) return; const n = h.normal; if (n.y > .65 || V.dot(n) >= 0) return; if (this.boost && this.look.dot(n) < -.8) return;
    const wish = L.on && !L.passed ? L.pass.clone().sub(this.C).normalize() : this.look, side = g.clone().addScaledVector(wish, .6); side.addScaledVector(n, -side.dot(n)); if (side.lengthSq() < .02) side.copy(UP).addScaledVector(n, -n.y);
    const turned = side.normalize().addScaledVector(n, .25).normalize().multiplyScalar(sp).sub(V), near = 1.3 - h.dist / look; turned.multiplyScalar(Math.min(1, T.dodge * dt * near)); clampLen(turned, T.maxAccel * (h.dist > 2.5 ? 1 : 1.8) * dt); V.add(turned).normalize().multiplyScalar(sp);
  }
  bump(to) {                                          // move the body without passing through rock
    const C = this.C, V = this.V, R = .36, d = to.clone().sub(C), L = d.length(); if (L > .0001) { d.divideScalar(L); const h = this.w.ray(C, d, L + R, this.w.near); if (h) to.copy(C).addScaledVector(d, Math.max(0, h.dist - R)); }
    let ground = false; const s = new V3(), n = new V3();
    for (let it = 0; it < 3; it++) { let hit = false; for (const oy of [-.49, 0, .5, this.eyeUp]) for (const r of this.w.near) { s.copy(to); s.y += oy; if (s.distanceTo(r.centre) > r.radius + R) continue; const c = this.w.closest(r, s, R); if (!c || c.dist >= R || c.dist < 1e-5) continue; n.copy(s).sub(c.point).divideScalar(c.dist); to.addScaledVector(n, R - c.dist + .002); hit = true; const into = V.dot(n); if (n.y > .65) { ground = true; if (V.y < 0) { if (V.y < -6) this.event('land', -V.y); V.y = 0; } } else { this.wallTime = this.time; this.wallN.copy(n); if (into < 0) { V.addScaledVector(n, -into * (into < -6 ? 1.35 : 1)); if (into < -6) { this.pulse(2, .5); this.event('bump', -into); } } } } if (!hit) break; }
    for (const t of this.posts) { s.copy(to).sub(t.p); const dy = Math.max(-.7, Math.min(.8, -s.y)); s.y += dy; const d2 = s.length(), lim = t.r + R * .8; if (d2 >= lim || d2 < 1e-4) continue; s.y *= .3; s.normalize(); to.addScaledVector(s, lim - d2); const into = V.dot(s); if (into < 0) { V.addScaledVector(s, -into * 1.15); if (into < -6) { this.pulse(2, .6); this.event('bump', -into); } } }          // tree trunks and cactus
    if (!ground && this.grounded && V.y <= 0) { const f = to.clone(), h = this.w.ray(f, new V3(0, -1, 0), 1.15, this.w.near); if (h && h.normal.y > .6) { to.y = h.point.y + .85; ground = true; } }
    if (ground) { if (V.y <= .1) { if (!this.grounded) V.multiplyScalar(.6); this.grounded = true; this.safe.copy(to); } } else this.grounded = false; C.copy(to);
  }
}
