// body.js - Halfsong's body. Nothing here is a saved animation: every picture, all 131 joints are worked out fresh, like a puppet with muscles.
//
// HOW TO READ IT (beginner notes)
// - beast.js decides WHAT he wants ("shoulders here, head there, tail over there, left claw on that spot"). This file works out HOW a body does that.
// - BACK AND TAIL: 50 joints on springs. The springs near his shoulders are stiff and the ones near the tip are soft, so a turn travels down him
//   like a whip and the tail arrives last. That lateness is what makes something look alive.
// - NECK: 20 joints with both ends fixed (shoulders and head). Spare length folds into an S, like a swan or a cobra, and shoots straight when he strikes.
//   The sum that keeps every joint the right distance from its neighbours is called FABRIK: pull the chain from one end, then from the other, a few times.
// - ARMS AND LEGS: "two-bone IK". You say where the hand should be, and the sum gives the only place the elbow can be.
//   When he runs, each foot is planted on the rock and STAYS there while his body passes over it. Then it swings forward to the next spot.
// - WINGS: shoulder, elbow, wrist, then four fingers of four joints. Each one follows a little later than the one before, and the tips bend with the air.
import * as THREE from 'three';
const V3 = THREE.Vector3, Q4 = THREE.Quaternion, UP = new V3(0, 1, 0), X = new V3(1, 0, 0), Y = new V3(0, 1, 0), Z = new V3(0, 0, 1);
const clamp = (x, a, b) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t, smooth = (a, b, x) => { const t = clamp((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
const NECK = 20, LAST = 70, LN = .6, LB = .7356, LONG = (LAST - NECK) * LB;          // joint 0 = back of the skull, 20 = shoulders, 70 = the bell. How long one piece of neck and of back is
const LEGS = [['L', -1, 0], ['R', 1, 0], ['L', -1, 1], ['R', 1, 1]];          // side, which way is out, 0 = arm or 1 = back leg

export class DragonBody {
  constructor(names, at) {
    const n = this.n = names.length; this.id = {}; names.forEach((k, i) => this.id[k] = i); this.rest = at.map(a => new V3(...a)); this.p = this.rest.map(v => v.clone()); this.q = this.rest.map(() => new Q4()); this.fat = new Float32Array(n).fill(1);
    this.data = new Float32Array(n * 12); this.tex = new THREE.DataTexture(this.data, 3, n, THREE.RGBAFormat, THREE.FloatType); this.tex.needsUpdate = true;          // three dots per joint: how it is turned and where it is. The graphics chip reads them
    this.y = []; this.v = []; this.was = []; for (let i = 0; i <= LAST; i++) { this.y.push(new V3()); this.v.push(new V3()); this.was.push(new V3()); } this.up = this.y.map(() => new V3(0, 1, 0)); this.f = this.y.map(() => new V3(0, 0, -1));
    this.head = new V3(); this.headV = new V3(); this.face = new V3(1, 0, 0); this.jaw = 0; this.roll = 0; this.phase = 0; this.beat = 0; this.gait = 0; this.breath = 0; this.effort = .5; this.fold = 0; this.raise = 0; this.slam = [0, 0]; this.fresh = true;
    this.leg = LEGS.map(() => ({ at: new V3(), v: new V3(), from: new V3(), to: new V3(), plant: false, t: 0, land: 0, grip: 0 }));
    this.whisk = ['L', 'R'].map(s => ({ id: [0, 1, 2, 3, 4].map(k => this.id['wh' + s + k]), y: [0, 1, 2, 3, 4].map(() => new V3()), v: [0, 1, 2, 3, 4].map(() => new V3()) }));
    // tools, made once so that nothing has to be thrown away while you play
    this.t = Array.from({ length: 24 }, () => new V3()); this.qt = Array.from({ length: 10 }, () => new Q4()); this.m4 = new THREE.Matrix4(); this.want = this.y.map(() => new V3());
  }
  // where a spot on his body is now: joint j carries it along
  spot(j, rest, out) { return out.copy(rest).sub(this.rest[j]).applyQuaternion(this.q[j]).add(this.p[j]); }
  face2q(f, up, out) { const [, , , , , , , , , , , , , , , , , , , , a, b, c] = this.t; c.copy(f).negate().normalize(); a.crossVectors(up, c); if (a.lengthSq() < 1e-6) a.crossVectors(X, c); a.normalize(); b.crossVectors(c, a); return out.setFromRotationMatrix(this.m4.makeBasis(a, b, c)); }          // pointing along f with this way up
  // turn a bone that rests along d0 (bending in the plane with normal n0) so that it lies along d1 (plane n1)
  bone(d0, n0, d1, n1, out) { const [a, b, c] = [this.t[17], this.t[18], this.t[19]], [q0, q1] = [this.qt[8], this.qt[9]]; const basis = (d, n, q) => { a.copy(d).normalize(); c.copy(n).addScaledVector(a, -n.dot(a)).normalize(); b.crossVectors(c, a); return q.setFromRotationMatrix(this.m4.makeBasis(a, b, c)); }; basis(d0, n0, q0); basis(d1, n1, q1); return out.copy(q1).multiply(q0.invert()); }

  /* d = what he wants:
     P, V, nose, top     shoulders: where, how fast, which way he points and which way is up
     path, trail         where his shoulders have been, and how much his back follows that (1 = like a train on rails)
     curl, bend          how far his body curls upwards and sideways towards the tail (radians)
     side, lift, rate    the wave that runs down his back: how far sideways, how far up and down, how fast
     headTo, look, snap  where the head goes, what he looks at, and how violently (1 = a strike)
     bite, roll, effort, fold, raise, slam     jaw open 0..1, twist of the head, how hard the wings work, folded 0..1, held up, slammed
     legs ('air' or 'run'), hand[2], ground(p, dir)   a claw that is going somewhere, and how to feel for rock
     tail                { p, w }: where the tip of the tail is going
     eyes, room          keep his back and neck at least this far from your eyes */
  update(dt, d) {
    dt = Math.min(dt, .05); const T = this.t, P = d.P, N = d.nose, U = d.top, R = T[0].crossVectors(N, U).normalize(), y = this.y, v = this.v, k12 = k => 1 - Math.exp(-k * dt);
    this.phase += dt * d.rate; this.breath += dt * 1.9; this.effort += (d.effort - this.effort) * k12(3.5); this.fold += (d.fold - this.fold) * k12(5); this.raise += (d.raise - this.raise) * k12(5); this.jaw += (d.bite - this.jaw) * k12(d.snap > .5 ? 40 : 9); this.roll = d.roll || 0;

    /* -------------------------------------------- back and tail */
    const a = T[1], b = T[2], c = T[3], kw = 2 * Math.PI / 19, want = this.want; a.set(0, 0, 0);
    for (let i = NECK + 1; i <= LAST; i++) {
      const s = (i - NECK) * LB, k = s / LONG, grow = smooth(0, 11, s) * (1 + .5 * k), w1 = Math.sin(this.phase - s * kw), w2 = Math.sin(this.phase * .5 - s * kw * .6 + 1.3), up = d.curl * k * 1.5 + d.lift * grow * w1, out = d.bend * k * 1.5 + d.side * grow * w2;
      b.copy(N).multiplyScalar(-Math.cos(up) * Math.cos(out)).addScaledVector(U, Math.sin(up)).addScaledVector(R, Math.sin(out)).normalize(); a.addScaledVector(b, LB); want[i].copy(a);
      if (d.trail > 0 && d.path.length > 8) { const at = Math.min(s / .35, d.path.length - 1.01), q = at | 0; c.copy(d.path[q]).lerp(d.path[q + 1], at - q).sub(P).addScaledVector(R, d.side * grow * w2 * 3.2).addScaledVector(U, d.lift * grow * w1 * 3.2); want[i].lerp(c, d.trail); }
    }
    if (d.tail && d.tail.w > 0) {          // the tail is going somewhere: a smooth curve from his hips to that place
      const h = NECK + 20, e = T[4].copy(d.tail.p).sub(P), g = T[5].copy(want[h]).sub(want[h - 3]).normalize().multiplyScalar(8).add(want[h]); for (let i = h + 1; i <= LAST; i++) { const t = (i - h) / (LAST - h); c.copy(want[h]).multiplyScalar((1 - t) * (1 - t)).addScaledVector(g, 2 * t * (1 - t)).addScaledVector(e, t * t); want[i].lerp(c, d.tail.w); }
    }
    if (this.fresh) for (let i = NECK + 1; i <= LAST; i++) { y[i].copy(want[i]); v[i].set(0, 0, 0); }
    const steps = Math.ceil(dt / .012), h = dt / steps; y[NECK].set(0, 0, 0);
    for (let z = 0; z < steps; z++) for (let i = NECK + 1; i <= LAST; i++) {          // springs, then every piece back to its own length, from the shoulders to the tip
      const k = (i - NECK) / (LAST - NECK), w = mix(17, 5.5, Math.sqrt(k)) * (1 + (d.tail ? d.tail.w * 1.6 * k : 0)), o = this.was[i].copy(y[i]); v[i].addScaledVector(a.copy(want[i]).sub(y[i]), w * w * h).multiplyScalar(Math.exp(-1.05 * w * h)); y[i].addScaledVector(v[i], h);
      b.copy(y[i]).sub(y[i - 1]); y[i].copy(y[i - 1]).addScaledVector(b, LB / Math.max(.01, b.length())); if (d.eyes) { b.copy(y[i]).add(P).sub(d.eyes); const L = b.length(); if (L < d.room) y[i].addScaledVector(b, (d.room - L) / Math.max(.05, L)); } v[i].copy(y[i]).sub(o).divideScalar(h).clampLength(0, 70);
    }
    for (let i = NECK; i <= LAST; i++) this.p[i].copy(y[i]).add(P);

    /* -------------------------------------------- head and neck */
    const goal = T[6].copy(d.headTo).sub(P).clampLength(2.5, 11.6), H = this.head, hv = this.headV; if (this.fresh) { H.copy(goal); hv.set(0, 0, 0); }
    { const w = mix(8.5, 46, d.snap), n = Math.ceil(dt / .008), q = dt / n; for (let i = 0; i < n; i++) { hv.addScaledVector(a.copy(goal).sub(H), w * w * q).multiplyScalar(Math.exp(-2 * mix(.62, .85, d.snap) * w * q)); H.addScaledVector(hv, q); } H.clampLength(1.5, 11.8); }
    const hw = T[7].copy(H).add(P), look = a.copy(d.look).sub(hw).normalize(); if (this.fresh) this.face.copy(look); this.face.lerp(look, k12(mix(7, 26, d.snap))).normalize();
    const chord = T[8].copy(H), L = chord.length(), spare = Math.sqrt(Math.max(0, 144 - L * L)) / 4, cu = T[9].copy(U).addScaledVector(chord, -U.dot(chord) / (L * L)).normalize(), loose = k12(mix(16, 60, d.snap));
    for (let i = 0; i < NECK; i++) {
      const t = 1 - i / NECK, q = y[i]; b.copy(chord).multiplyScalar(t).addScaledVector(cu, spare * (.78 * Math.sin(2 * Math.PI * t) + .55 * Math.sin(Math.PI * t))).addScaledVector(R, .35 * Math.sin(this.phase * .7 + t * 5) * Math.sin(Math.PI * t));
      const nearBody = Math.max(0, 1 - t * 4.5), nearHead = Math.max(0, (t - .76) / .24); b.lerp(c.copy(N).multiplyScalar(t * 12), nearBody * .75); b.lerp(c.copy(H).addScaledVector(this.face, -(1 - t) * 12), nearHead * .55); if (this.fresh) q.copy(b); else q.lerp(b, loose);
      if (d.eyes) { c.copy(q).add(P).sub(d.eyes); const l = c.length(), m = Math.min(d.room, 1.9 + i * .2); if (l < m) q.addScaledVector(c, (m - l) / Math.max(.05, l)); }
    }
    for (let r = 0; r < 4; r++) { y[0].copy(H); for (let i = 1; i < NECK; i++) { b.copy(y[i]).sub(y[i - 1]); y[i].copy(y[i - 1]).addScaledVector(b, LN / Math.max(.01, b.length())); } for (let i = NECK - 1; i >= 0; i--) { b.copy(y[i]).sub(y[i + 1]); y[i].copy(y[i + 1]).addScaledVector(b, LN / Math.max(.01, b.length())); } }          // FABRIK
    for (let i = 0; i < NECK; i++) this.p[i].copy(y[i]).add(P);

    /* -------------------------------------------- which way every back joint points, and which way is up for it */
    const f = this.f, u = this.up, p = this.p; for (let i = 0; i <= LAST; i++) { f[i].copy(p[Math.max(0, i - 1)]).sub(p[Math.min(LAST, i + 1)]).normalize(); } f[0].lerp(this.face, .5).normalize(); f[NECK].lerp(N, .5).normalize(); u[NECK].copy(U).addScaledVector(f[NECK], -U.dot(f[NECK])).normalize();
    for (let i = NECK - 1; i >= 0; i--) u[i].copy(u[i + 1]).addScaledVector(f[i], -u[i + 1].dot(f[i])).normalize(); for (let i = NECK + 1; i <= LAST; i++) u[i].copy(u[i - 1]).addScaledVector(UP, .012).addScaledVector(f[i], -u[i - 1].dot(f[i])).normalize();
    for (let i = 0; i <= LAST; i++) { this.face2q(f[i], u[i], this.q[i]); if (this.roll && i < NECK) this.q[i].premultiply(this.qt[0].setFromAxisAngle(f[i], this.roll * (1 - i / NECK))); this.fat[i] = 1 + (i > 15 && i < 34 ? .032 * Math.sin(this.breath) * Math.sin((i - 15) / 19 * Math.PI) : 0); }
    const I = this.id, hj = I.head, jj = I.jaw; p[hj].copy(p[0]); a.copy(u[0]).lerp(UP, .6).normalize(); this.face2q(this.face, a, this.q[hj]); if (this.roll) this.q[hj].premultiply(this.qt[0].setFromAxisAngle(this.face, this.roll)); this.spot(hj, this.rest[jj], p[jj]); this.q[jj].copy(this.q[hj]).multiply(this.qt[0].setFromAxisAngle(X, -this.jaw * .62));

    /* -------------------------------------------- whiskers: soft chains that trail in the wind */
    const wind = T[10].copy(d.V).multiplyScalar(-1), sp = wind.length(), drag = clamp(sp / 45, 0, .7); if (sp > .1) wind.divideScalar(sp); for (const W of this.whisk) {
      const r0 = this.rest[W.id[0]]; this.spot(hj, r0, p[W.id[0]]); let run = 0; W.y[0].set(0, 0, 0);
      for (let k = 1; k < 5; k++) { const rk = this.rest[W.id[k]], len = rk.distanceTo(this.rest[W.id[k - 1]]); run += len; a.copy(rk).sub(r0).applyQuaternion(this.q[hj]).lerp(b.copy(wind).multiplyScalar(run), drag); const w = 9 - k * 1.3; if (this.fresh) { W.y[k].copy(a); W.v[k].set(0, 0, 0); } const old = c.copy(W.y[k]); W.v[k].addScaledVector(a.sub(W.y[k]), w * w * dt).multiplyScalar(Math.exp(-.7 * w * dt)); W.y[k].addScaledVector(W.v[k], dt); b.copy(W.y[k]).sub(W.y[k - 1]); W.y[k].copy(W.y[k - 1]).addScaledVector(b, len / Math.max(.01, b.length())); W.v[k].copy(W.y[k]).sub(old).divideScalar(dt).clampLength(0, 40); p[W.id[k]].copy(W.y[k]).add(p[W.id[0]]); }
      for (let k = 0; k < 5; k++) { const j = W.id[k], n = W.id[Math.min(4, k + 1)], m = W.id[Math.min(3, k)]; a.copy(this.rest[W.id[Math.min(4, k + 1)]]).sub(this.rest[m]).normalize().applyQuaternion(this.q[hj]); b.copy(p[n]).sub(p[m]).normalize(); this.q[j].setFromUnitVectors(a, b).multiply(this.q[hj]); }
    }

    /* -------------------------------------------- arms and legs */
    const speed = d.V.length(), run = d.legs === 'run', cyc = clamp(9.5 / Math.max(8, speed), .34, .85), duty = .46; this.gait += dt / cyc;
    for (let k = 0; k < 4; k++) this.limb(k, dt, d, run, cyc, duty, R);

    /* -------------------------------------------- wings */
    const e = this.effort, amp = mix(.16, .86, e) * (1 - this.fold * .9), freq = mix(.5, 1.18, e); this.beat += dt * freq * 2 * Math.PI; const B = this.beat, wave = l => Math.sin(B - l) + .28 * Math.sin(2 * (B - l) + .7);          // the second part makes the downstroke quick and the upstroke slow
    for (const [s, g] of [['L', -1], ['R', 1]]) {
      const F = this.fold, sl = this.slam[g < 0 ? 0 : 1], up = Math.max(0, Math.cos(B - .5)) * amp * (1 - F), root = NECK, j = n => I[n + s], turn = (q, lift, back, twist = 0) => { q.multiply(this.qt[1].setFromAxisAngle(Z, g * lift)).multiply(this.qt[2].setFromAxisAngle(Y, -g * back)); if (twist) q.multiply(this.qt[3].setFromAxisAngle(X, twist)); return q; }, child = (n, m) => this.spot(j(m), this.rest[j(n)], p[j(n)]);
      this.spot(root, this.rest[j('up')], p[j('up')]); turn(this.q[j('up')].copy(this.q[root]), amp * wave(0) * .9 + .10 + this.raise * .95 - sl * 1.5 + F * .35, F * 1.05 - .16 * amp * Math.cos(B) - this.raise * .1, -.14 * amp * Math.cos(B)); child('lo', 'up'); turn(this.q[j('lo')].copy(this.q[j('up')]), amp * .42 * wave(.8) + this.raise * .15 - sl * .5 - F * .25, -F * 1.95 - up * .25); child('WH', 'lo'); turn(this.q[j('WH')].copy(this.q[j('lo')]), amp * .40 * wave(1.3) - sl * .35, F * 2.35 + up * .42);
      const spread = { m: 0, r: F * -.42 - up * .16, p: F * -1.05 - up * .30, q: F * .12 + up * .08 }; for (const [n, joints] of [['m', 4], ['r', 4], ['p', 4], ['q', 2]]) { let par = 'WH'; for (let i = 0; i < joints; i++) { const me = n + i; child(me, par); turn(this.q[j(me)].copy(this.q[j(par)]), amp * .17 * wave(1.9 + i * .42) - sl * .12 - F * .05, i ? .03 * F : spread[n]); par = me; } }
    }

    /* -------------------------------------------- hand it all to the graphics chip */
    const D = this.data; for (let j = 0; j < this.n; j++) {
      const q = this.q[j], r = this.rest[j], o = p[j], z = this.fat[j], x2 = q.x + q.x, y2 = q.y + q.y, z2 = q.z + q.z, xx = q.x * x2, xy = q.x * y2, xz = q.x * z2, yy = q.y * y2, yz = q.y * z2, zz = q.z * z2, wx = q.w * x2, wy = q.w * y2, wz = q.w * z2, i = j * 12;
      const m0 = (1 - yy - zz) * z, m1 = (xy - wz) * z, m2 = xz + wy, m4 = (xy + wz) * z, m5 = (1 - xx - zz) * z, m6 = yz - wx, m8 = (xz - wy) * z, m9 = (yz + wx) * z, m10 = 1 - xx - yy; D[i] = m0; D[i + 1] = m1; D[i + 2] = m2; D[i + 3] = o.x - P.x - m0 * r.x - m1 * r.y - m2 * r.z; D[i + 4] = m4; D[i + 5] = m5; D[i + 6] = m6; D[i + 7] = o.y - P.y - m4 * r.x - m5 * r.y - m6 * r.z; D[i + 8] = m8; D[i + 9] = m9; D[i + 10] = m10; D[i + 11] = o.z - P.z - m8 * r.x - m9 * r.y - m10 * r.z;
    }
    this.tex.needsUpdate = true; this.fresh = false;
  }

  limb(k, dt, d, run, cyc, duty, R) {
    const [s, g, hind] = LEGS[k], I = this.id, T = this.t, ja = I[(hind ? 'th' : 'ua') + s], jb = I[(hind ? 'sh' : 'fa') + s], jc = I[(hind ? 'ft' : 'ha') + s], A = this.rest[ja], Bq = this.rest[jb], C = this.rest[jc], node = hind ? 42 : NECK, p = this.p, L = this.leg[k], U = this.up[node], N = this.f[node];
    const top = this.spot(node, A, p[ja]), to = T[11], tall = hind ? 1.55 : .95, far = A.y - C.y + tall + (hind ? .25 : 0);          // far = how high his hip is above the ground when he stands
    const hand = !hind && d.hand ? d.hand[g < 0 ? 0 : 1] : null;
    if (run && !(hand && hand.w > .5)) {
      // where would this foot land if it came down now? Straight below the hip, a bit outwards
      const t = ((this.gait + [0, .13, .52, .66][k]) % 1 + 1) % 1, down = t < duty, home = T[12].copy(top).addScaledVector(U, -far).addScaledVector(R, g * .25);
      if (down && !L.plant) { L.plant = true; const h = d.ground(T[13].copy(home).addScaledVector(U, 2.2), T[14].copy(U).negate(), 5.5); L.to.copy(h || home); L.land = 1; }          // it lands, and stays exactly there
      if (!down && L.plant) { L.plant = false; L.from.copy(L.to); }
      if (L.plant) to.copy(L.to); else { const q = clamp((t - duty) / (1 - duty), 0, 1), e = q * q * (3 - 2 * q); to.copy(home).addScaledVector(d.V, cyc * duty * .5).lerp(L.from, 1 - e).addScaledVector(U, Math.sin(q * Math.PI) * (hind ? 1.3 : 1.05)); }
      to.addScaledVector(U, tall); if (hind) to.addScaledVector(N, -.76); L.v.set(0, 0, 0); L.at.copy(to).sub(d.P); L.grip += (1 - L.grip) * Math.min(1, dt * 14);
    } else {          // in the air: they hang, swing and paddle
      L.plant = false; L.grip += (0 - L.grip) * Math.min(1, dt * 6); const w = Math.sin(this.phase * .9 + k * 1.7), o = T[12].copy(C).sub(A); if (hind) o.set(g * .22, -.75 + w * .25, 2.35 + w * .3); else o.set(g * .42, -1.95 + w * .2, 1.15 - w * .45); o.applyQuaternion(this.q[node]).add(top).sub(d.P); if (this.fresh) { L.at.copy(o); L.v.set(0, 0, 0); }
      const q = hand ? hand.w : 0, om = mix(8, 34, q); if (q) o.lerp(T[13].copy(hand.p).sub(d.P), q); const n = Math.ceil(dt / .01), h = dt / n; for (let i = 0; i < n; i++) { L.v.addScaledVector(T[14].copy(o).sub(L.at), om * om * h).multiplyScalar(Math.exp(-2 * mix(.38, .8, q) * om * h)); L.at.addScaledVector(L.v, h); } to.copy(L.at).add(d.P);
    }
    // two-bone IK: the elbow is the corner of a triangle whose three sides are known
    const l1 = A.distanceTo(Bq), l2 = Bq.distanceTo(C), dir = T[13].copy(to).sub(top), dist = clamp(dir.length(), Math.abs(l1 - l2) + .15, l1 + l2 - .02); dir.normalize(); const pole = T[14]; if (hind) pole.copy(N).addScaledVector(R, g * .25).addScaledVector(U, .15); else pole.copy(N).multiplyScalar(-1).addScaledVector(R, g * .75).addScaledVector(U, -.1); pole.addScaledVector(dir, -pole.dot(dir)).normalize();
    const x = (l1 * l1 - l2 * l2 + dist * dist) / (2 * dist), yy = Math.sqrt(Math.max(.0001, l1 * l1 - x * x)), elbow = p[jb].copy(top).addScaledVector(dir, x).addScaledVector(pole, yy); p[jc].copy(top).addScaledVector(dir, dist);
    const n0 = this.n0 ||= {}, key = hind * 2 + (g > 0), nr = n0[key] ||= (() => { const a = Bq.clone().sub(A), b = C.clone().sub(Bq); return { n: a.clone().cross(b).normalize(), a, b }; })(), nn = T[15].copy(elbow).sub(top).cross(T[16].copy(p[jc]).sub(elbow)).normalize();
    this.bone(nr.a, nr.n, T[16].copy(elbow).sub(top), nn, this.q[ja]); this.bone(nr.b, nr.n, T[16].copy(p[jc]).sub(elbow), nn, this.q[jb]);
    // the paw: flat on the rock, or hanging loose, or reaching for you with its claws out
    const fw = T[16], flat = this.qt[4], hang = this.qt[5]; this.face2q(fw.copy(N), U, flat); if (hind) fw.copy(N).multiplyScalar(-.25).addScaledVector(U, -.9); else fw.copy(N).multiplyScalar(.45).addScaledVector(U, -.9); this.face2q(fw, T[15].copy(N), hang); this.q[jc].copy(hang).slerp(flat, L.grip); if (hand && hand.w > .01) { this.face2q(fw.copy(hand.dir), T[15].copy(hand.up), hang); this.q[jc].slerp(hang, hand.w); }
    if (hind) { const jt = I['to' + s]; this.spot(jc, this.rest[jt], p[jt]); this.q[jt].copy(this.q[jc]).multiply(hang.setFromAxisAngle(X, mix(.55, 0, L.grip))); }
  }
  landed(k) { const l = this.leg[k].land; this.leg[k].land = 0; return l; }          // did this foot just come down?
  at(name, out = new V3()) { return out.copy(this.p[this.id[name]]); }
}
