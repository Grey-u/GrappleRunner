// decor.js - everything that is not bare rock: trees, grass, flowers and vines on the rocks, gas to collect, and the blades in your hands.
// How to read it: load() fetches the models. spots() finds good places on each kind of rock once. dress() picks some of those places
// whenever a new rock appears. frame() then sends the headset only the plants that are close to you and in front of you.
import * as THREE from 'three';
import { leafMaterial, puffMaterial, planetMaterial, waterMaterial, shadeMaterial, birdMaterial, windMaterial, glowMaterial } from './look.js';
import { rng } from './level.js';
import HAND from './hand.json';
const V3 = THREE.Vector3, UP = new V3(0, 1, 0);
// how many of each plant can be on screen at once, how far away you still see it, and its size (smallest, biggest)
const PLANTS = { treeB: [10, 46, .62, 1.15], treeC: [14, 42, .7, 1.3], treeB_far: [26, 260, 1, 1], treeC_far: [34, 260, 1, 1], bush: [60, 90, .7, 1.5], glow: [120, 80, 1, 1], grass: [90, 32, .8, 1.5], tall: [220, 44, .45, .95], pink: [24, 34, .9, 1.5], white: [24, 34, .9, 1.5], blue: [24, 34, .9, 1.5], vine: [64, 90, .6, 1.7], shade: [70, 90, 1, 1], water: [10, 260, 1, 1] };
export class Decor {
  constructor(scene, gl, tex) { Object.assign(this, { scene, gl, tex, puffs: new Map(), rocks: new Map(), sets: {}, r: rng(99), again: 0, bursts: [], quality: 1 }); }
  async load() {
    const [pines, pineT, plants, far, blade, leaf, c, n, o] = await Promise.all([this.gl.loadAsync('a/pines.glb'), this.tex('a/pine.webp'), this.gl.loadAsync('a/plants.glb'), this.gl.loadAsync('a/far.glb'), this.gl.loadAsync('a/blade.glb'), this.tex('a/leaf.webp'), this.tex('a/blade_c.jpg'), this.tex('a/blade_n.jpg'), this.tex('a/blade_r.jpg')]);
    const geo = g => { g.scene.updateMatrixWorld(true); const r = {}; g.scene.traverse(m => { if (m.isMesh) r[m.name] = m.geometry.clone().applyMatrix4(m.matrixWorld); }); return r; };
    const P = geo(plants), leafM = leafMaterial(leaf, .012), vineM = leafMaterial(leaf, -.03); Object.assign(P, geo(pines)); const pineM = leafMaterial(pineT, .006); this.far = geo(far); P.glow = new THREE.PlaneGeometry(1, 1); P.shade = new THREE.PlaneGeometry(2, 2).rotateX(-Math.PI / 2); P.water = new THREE.PlaneGeometry(1, 1, 3, 14).translate(0, -.5, 0);
    await this.life();
    for (const [k, [max]] of Object.entries(PLANTS)) { const g = P[k] || P[k + '_near']; const m = new THREE.InstancedMesh(g, k === 'vine' ? vineM : k === 'shade' ? shadeMaterial() : k === 'water' ? waterMaterial() : k === 'glow' ? glowMaterial() : /tree|bush/.test(k) ? pineM : leafM, max); if (k === 'glow') m.renderOrder = 57; if (k === 'shade') m.renderOrder = 5; if (k === 'water') m.renderOrder = 56; m.frustumCulled = false; m.count = 0; this.scene.add(m); this.sets[k] = { mesh: m, n: 0, tris: g.index.count / 3 }; }
    c.colorSpace = THREE.SRGBColorSpace; this.steel = new THREE.MeshStandardMaterial({ map: c, normalMap: n, roughnessMap: o, metalnessMap: o, metalness: 1, roughness: 1, envMapIntensity: .8 }); this.bladeGeo = Object.values(geo(blade))[0];
    await this.loadArms(); this.puffM = puffMaterial(); this.puffG = new THREE.PlaneGeometry(1, 1);
  }
  // planets, birds and wind: things that belong to the whole sky, not to one rock
  async life() {
    const [v, ring, lun, isk] = await Promise.all(['vael', 'vael_ring', 'lun', 'iskra'].map(n => this.tex(`a/planet_${n}.webp`))); this.sky = new THREE.Group(); this.scene.add(this.sky); const ball = new THREE.SphereGeometry(1, 40, 24), put = (map, x, y, z, r) => { const m = new THREE.Mesh(ball, planetMaterial(map)); m.position.set(x, y, z).normalize().multiplyScalar(390); m.scale.setScalar(r); m.renderOrder = 51; m.frustumCulled = false; this.sky.add(m); return m; };
    const V = put(v, .80, .52, .42, 46); V.rotation.set(.3, .4, .38); const rg = new THREE.Mesh(new THREE.PlaneGeometry(4.6, 4.6), planetMaterial(ring, true)); rg.rotation.x = -1.28; rg.renderOrder = 52; rg.frustumCulled = false; V.add(rg); put(lun, .70, .62, -.52, 13); put(isk, .30, .55, .88, 9);
    const B = new THREE.BufferGeometry(); B.setAttribute('position', new THREE.Float32BufferAttribute([.25, 0, 0, -.25, 0, .05, -.25, 0, -.05, .10, .01, .04, -.10, .01, .04, -.02, .05, .40, -.02, .05, .40, -.10, .01, .04, -.16, .02, .74, .10, .01, .04, -.02, .05, .40, .06, .05, .40, .06, .05, .40, -.02, .05, .40, -.16, .02, .74, .10, .01, -.04, -.10, .01, -.04, -.02, .05, -.40, -.02, .05, -.40, -.10, .01, -.04, -.16, .02, -.74, .10, .01, -.04, -.02, .05, -.40, .06, .05, -.40, .06, .05, -.40, -.02, .05, -.40, -.16, .02, -.74], 3));
    this.birds = new THREE.InstancedMesh(B, birdMaterial(), 42); this.birds.frustumCulled = false; this.scene.add(this.birds); this.flock = []; for (let f = 0; f < 3; f++) for (let i = 0; i < 14; i++) this.flock.push({ f, a: i / 14 * 1.5 + this.r() * .3, r: 16 + this.r() * 9, y: this.r() * 6, s: 1.1 + this.r() * .7 });
    this.home = [new V3(70, 26, -30), new V3(150, 8, 45), new V3(230, 30, 10)]; this.wind = new THREE.InstancedMesh(new THREE.PlaneGeometry(1, 1), windMaterial(), 46); this.wind.frustumCulled = false; this.wind.renderOrder = 58; this.scene.add(this.wind); this.gust = Array.from({ length: 46 }, () => ({ p: new V3(1e6, 0, 0), l: 2 + this.r() * 4 }));
  }
  living(dt, eye, rig, t) {
    this.sky.position.copy(eye); const m = new THREE.Matrix4(), q = new THREE.Quaternion(), e = new THREE.Euler(), p = new V3(), z = new V3(1, 1, 1), sp = rig.V.length();
    for (const h of this.home) if (h.x < eye.x - 40) { h.x += 260 + this.r() * 60; h.y = eye.y + (this.r() - .3) * 40; h.z = eye.z + (this.r() - .5) * 110; }
    this.flock.forEach((b, i) => { const c = this.home[b.f], a = b.a + t * (b.f % 2 ? -.42 : .42), d = b.f % 2 ? -1 : 1; p.set(c.x + Math.cos(a) * b.r, c.y + b.y + Math.sin(t * .5 + i) * 1.2, c.z + Math.sin(a) * b.r); e.set(.35 * d, -a - Math.PI / 2 * d, 0, 'YXZ'); this.birds.setMatrixAt(i, m.compose(p, q.setFromEuler(e), z.setScalar(b.s))); }); this.birds.instanceMatrix.needsUpdate = true;
    const k = Math.min(1, Math.max(0, (sp - 15) / 18)); this.wind.material.uniforms.k.value = k; this.wind.visible = k > .01; if (!this.wind.visible) return; const f = rig.V.clone().divideScalar(sp), s = new V3().crossVectors(f, UP).normalize(), u = new V3().crossVectors(s, f), x = new V3(), y = new V3();
    this.gust.forEach((g, i) => { p.copy(g.p).sub(eye); if (p.dot(f) < -6 || p.lengthSq() > 2600) { const a = this.r() * 6.28, r = 2.2 + this.r() * 8; g.p.copy(eye).addScaledVector(f, 10 + this.r() * 32).addScaledVector(s, Math.cos(a) * r).addScaledVector(u, Math.sin(a) * r); } p.copy(g.p).sub(eye); x.copy(f); y.crossVectors(x, p).normalize().cross(x).normalize(); y.crossVectors(x, p).normalize(); m.makeBasis(x.clone().multiplyScalar(g.l), y.clone().multiplyScalar(.018), new V3().crossVectors(x, y)).setPosition(g.p); this.wind.setMatrixAt(i, m); }); this.wind.instanceMatrix.needsUpdate = true;
  }
  // the sky, as the blades reflect it
  reflect(renderer, sky) { const w = 512, c = document.createElement('canvas'); c.width = w; c.height = w / 2; const x = c.getContext('2d'); x.drawImage(sky.image, 0, 0, w, w / 2); x.globalCompositeOperation = 'multiply'; x.drawImage(c, 0, 0); const g0 = x.createLinearGradient(0, 0, 0, w / 2); for (const [a, b] of [[0, '#8fa6cc'], [.36, '#ffffff'], [.47, '#ffffff'], [.50, '#20242c'], [.62, '#3a3f49'], [.80, '#6e7684'], [1, '#2a2e36']]) g0.addColorStop(a, b); x.fillStyle = g0; x.fillRect(0, 0, w, w / 2); x.globalCompositeOperation = 'source-over'; const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; const g = new THREE.PMREMGenerator(renderer); const E = g.fromEquirectangular(t).texture; this.steel.envMap = E; if (this.armM) this.armM.envMap = E; g.dispose(); }
  // the blade sits in your fist: it points away from you, with the sharp side forward
  // Your arms. The hand is where the controller is; the shoulder hangs under your head; the elbow is worked out so both bones reach.
  async loadArms() {
    try {
      const [g, c, n, r] = await Promise.all([this.gl.loadAsync('a/arms.glb'), this.tex('a/arms_c.jpg'), this.tex('a/arms_n.jpg'), this.tex('a/arms_r.jpg')]); c.colorSpace = THREE.SRGBColorSpace;
      this.armM = new THREE.MeshStandardMaterial({ map: c, normalMap: n, aoMap: r, roughnessMap: r, metalnessMap: r, metalness: 1, roughness: 1, envMapIntensity: .9 }); this.armG = {}; g.scene.traverse(m => { if (m.isMesh) this.armG[m.name] = m.geometry; });
    } catch (e) { this.armG = null; }
  }
  arms(hands, headQ, eye, dt, vr) {
    if (!this.armG) return; const T = this.T ||= { f: new V3(), sh: new V3(), w: new V3(), d: new V3(), e: new V3(), x: new V3(), y: new V3(), z: new V3(), q: new THREE.Quaternion(), m: new THREE.Matrix4(), yaw: null }, A = .262, B = .275;
    T.f.set(0, 0, -1).applyQuaternion(headQ); let yaw = Math.atan2(-T.f.x, -T.f.z); if (Math.abs(T.f.y) > .93 && T.yaw !== null) yaw = T.yaw; if (T.yaw === null) T.yaw = yaw; let dy = yaw - T.yaw; dy = Math.atan2(Math.sin(dy), Math.cos(dy)); T.yaw += dy * Math.min(1, dt * 7);
    const fx = -Math.sin(T.yaw), fz = -Math.cos(T.yaw), rx = -fz, rz = fx;            // which way your chest faces, and its right-hand side
    for (const h of hands) {
      if (!h.gear) continue; const s = h.i ? 1 : -1; if (!h.fist) { const mk = k => { const m = new THREE.Mesh(this.armG[k], this.armM); m.frustumCulled = false; return m; }; h.fist = mk('fist'); h.fist.scale.x = h.i ? -1 : 1; h.gear.add(h.fist); h.fore = mk('forearm'); h.up = mk('upper'); this.scene.add(h.fore, h.up); h.fore.matrixAutoUpdate = h.up.matrixAutoUpdate = false; }
      h.gear.updateWorldMatrix(true, false); const M = h.gear.matrixWorld, W = HAND; T.w.set(h.i ? -W.wrist[0] : W.wrist[0], W.wrist[1], W.wrist[2]); T.w.applyMatrix4(M);
      T.sh.set(eye.x + rx * s * .185 - fx * .05, eye.y - .235, eye.z + rz * s * .185 - fz * .05); T.d.copy(T.sh).sub(T.w); let L = T.d.length(); if (L > A + B - .01) { T.sh.copy(T.w).addScaledVector(T.d, (A + B - .01) / L); T.d.copy(T.sh).sub(T.w); L = A + B - .01; } L = Math.max(L, .08); T.d.divideScalar(L);
      const a = (L * L + A * A - B * B) / (2 * L), hgt = Math.sqrt(Math.max(0, A * A - a * a)); T.e.set(rx * s * .55 - fx * .25, -1, rz * s * .55 - fz * .25); T.e.addScaledVector(T.d, -T.e.dot(T.d)).normalize().multiplyScalar(hgt).addScaledVector(T.d, a).add(T.w);
      const bone = (mesh, from, to, back) => { T.z.copy(to).sub(from).normalize(); T.y.copy(back).addScaledVector(T.z, -back.dot(T.z)); if (T.y.lengthSq() < .01) T.y.set(0, 1, 0).addScaledVector(T.z, -T.z.y); T.y.normalize(); T.x.crossVectors(T.y, T.z); mesh.matrix.makeBasis(T.x, T.y, T.z); if (h.i) { mesh.matrix.elements[0] *= -1; mesh.matrix.elements[1] *= -1; mesh.matrix.elements[2] *= -1; } mesh.matrix.setPosition(from); mesh.matrixWorldNeedsUpdate = true; };
      const back = (T.bk ||= new V3()).set(h.i ? -W.back[0] : W.back[0], W.back[1], W.back[2]).transformDirection(M); bone(h.fore, T.w, T.e, back); bone(h.up, T.e, T.sh, back); h.fore.visible = h.up.visible = vr || !!h.demo;
    }
  }
  gear() { const g = new THREE.Group(), b = new THREE.Mesh(this.bladeGeo, this.steel); b.matrixAutoUpdate = false; b.matrix.makeBasis(new V3(0, -1, 0), new V3(1, 0, 0), new V3(0, 0, 1)).setPosition(0, 0, -.03); g.add(b); return g; }
  // good places on a kind of rock: flat tops for plants, steep sides and cave roofs for vines
  spots(kind) {
    if (kind.spots) return kind.spots; const g = kind.geo, p = g.attributes.position, ix = g.index, top = [], side = [], a = new V3(), b = new V3(), c = new V3(), n = new V3(), r = this.r, box = new THREE.Box3().setFromBufferAttribute(p), H = box.max.y - box.min.y; const areas = []; let sum = 0;
    for (let i = 0; i < ix.count; i += 3) { a.fromBufferAttribute(p, ix.getX(i)); b.fromBufferAttribute(p, ix.getX(i + 1)); c.fromBufferAttribute(p, ix.getX(i + 2)); n.copy(b).sub(a).cross(c.clone().sub(a)); sum += n.length(); areas.push(sum); }
    for (let t = 0; t < 1400; t++) { const q = r() * sum; let lo = 0, hi = areas.length - 1; while (lo < hi) { const m = lo + hi >> 1; if (areas[m] < q) lo = m + 1; else hi = m; } const i = lo * 3; a.fromBufferAttribute(p, ix.getX(i)); b.fromBufferAttribute(p, ix.getX(i + 1)); c.fromBufferAttribute(p, ix.getX(i + 2)); n.copy(b).sub(a).cross(c.clone().sub(a)).normalize(); let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const s = a.clone().addScaledVector(b.sub(a), u).addScaledVector(c.sub(a), v), h = (s.y - box.min.y) / H;
      if (n.y > .8) top.push({ p: s, n: n.clone(), h }); else if (kind.cave ? (n.y < -.55 || (h > .7 && Math.abs(n.y) < .5)) : (h > .5 && n.y < .35)) side.push({ p: s.addScaledVector(n, .1), n: n.clone(), h }); }
    const up = new THREE.Ray(new V3(), UP), open = t => { up.origin.copy(t.p).addScaledVector(t.n, .15); return !kind.bvh.raycastFirst(up, THREE.DoubleSide); }, down = new THREE.Ray(new V3(), new V3(0, -1, 0));
    const level = (t, R) => { let ok = 0; for (let k = 0; k < 6; k++) { const a = k * 1.047; down.origin.set(t.p.x + Math.cos(a) * R, t.p.y + 1.2, t.p.z + Math.sin(a) * R); const h = kind.bvh.raycastFirst(down, THREE.DoubleSide); if (h && Math.abs(h.distance - 1.2) < .7) ok++; } return ok; };
    const flat = [], edge = []; for (const t of top) { if (t.h < .5 || t.n.y < .84 || !open(t)) continue; const k = level(t, .9); if (k >= 5) flat.push(t); else if (k >= 2 && k <= 4) edge.push(t); }
    return kind.spots = { top, side, flat, edge };
  }
  dress(r) {
    if (r.scenery) return; const { top, side } = this.spots(r.kind), R = this.r, m4 = new THREE.Matrix4(), out = [], s = r.scale, q = new THREE.Quaternion(), m = new THREE.Matrix4(), turn = new THREE.Quaternion(), pick = a => a[R() * a.length | 0], put = (k, at, tilt, size) => { const [, , lo, hi] = PLANTS[k], z = (lo + R() * (hi - lo)) * size; turn.setFromAxisAngle(UP, R() * 6.28); q.setFromUnitVectors(UP, UP.clone().lerp(at.n, tilt).normalize()).multiply(turn); const p = at.p.clone().multiplyScalar(s).add(r.pos); out.push({ k, p, m: new Float32Array(m.compose(p, q, new V3(z, z, z)).elements), size: z * 3 }); };
    const high = top.filter(t => t.h > .45), home = r.pos.x < 5 && r.pos.x > -5, shade = (t, size) => put('shade', { p: t.p.clone().addScaledVector(t.n, .05 / s), n: t.n }, 1, size), { flat, edge } = this.spots(r.kind);
    if (!home) { const n = Math.min(4, Math.round(flat.length / 34 + R())); for (let i = 0; i < n && flat.length; i++) { const t = pick(flat); put('treeB', t, .12, Math.min(1.15, .55 + s * .32)); shade(t, 2.4); }
      const m = edge.length ? Math.round(R() * 2.6) : 0; for (let i = 0; i < m; i++) { const t = pick(edge), at = t.p.clone().multiplyScalar(s).add(r.pos), z = (.7 + R() * .6) * Math.min(1.1, .5 + s * .35), o = Math.atan2(-(t.p.z - r.kind.centre.z), t.p.x - r.kind.centre.x); q.setFromUnitVectors(UP, UP.clone().lerp(t.n, .2).normalize()).multiply(turn.setFromAxisAngle(UP, o + (R() - .5) * .7)); out.push({ k: 'treeC', p: at, m: new Float32Array(m4.compose(at, q, new V3(z, z, z)).elements), size: z * 4 }); shade(t, 1.5); } }
    for (let i = 0; i < 2 + R() * 5 && high.length; i++) { const t = pick(high); if (!(r.kind.cave && t.h < .8)) { put('bush', t, .5, home ? .6 : 1); shade(t, .8); } }
    for (let i = 0; i < (r.kind.cave ? 22 : 9) && top.length; i++) put('glow', pick(top), 0, 1);
    if (high.length) { const many = Math.min(120, high.length * .8 * s); for (let i = 0; i < many; i++) put(R() < .40 ? 'grass' : 'tall', pick(high), .8, 1); const f = pick(['pink', 'white', 'blue']); for (let i = 0; i < many * .22; i++) put(f, pick(high), .8, 1); }
    if (side.length) for (let i = 0; i < (r.kind.cave ? 26 : 2 + R() * 5); i++) { const t = pick(side); put('vine', { p: t.p, n: UP }, 0, r.kind.cave ? 1.1 : .8); }
    if (!home && !r.kind.cave && R() < (this.falls || .28)) { const rim = side.filter(t => t.h > .78 && Math.abs(t.n.y) < .3); if (rim.length) { const t = pick(rim), w = 1.5 + R() * 2.2, L = 20 + R() * 22, p = t.p.clone().multiplyScalar(s).add(r.pos).addScaledVector(t.n, .35); q.setFromAxisAngle(UP, Math.atan2(t.n.x, t.n.z)); out.push({ k: 'water', p: p.clone().add(new V3(0, -L / 2, 0)), m: new Float32Array(m.compose(p, q, new V3(w, L, 1)).elements), size: L }); } }
    this.rocks.set(r, out);
  }
  undress(r) { this.rocks.delete(r); }
  clear() { for (const m of this.puffs.values()) this.scene.remove(m); this.puffs.clear(); this.rocks.clear(); for (const b of this.bursts) this.scene.remove(b.m); this.bursts.length = 0; }
  /* gas: a small cloud of glowing seeds you fly straight through */
  can(c) { const g = new THREE.Mesh(this.puffG, this.puffM.clone()); g.material.uniforms.uSeed.value = c.phase; g.position.copy(c.pos); g.renderOrder = 55; this.scene.add(g); this.puffs.set(c, g); }
  canGone(c) { const m = this.puffs.get(c); if (m) this.scene.remove(m); this.puffs.delete(c); }
  canTaken(c) { const m = this.puffs.get(c); if (!m) return; this.puffs.delete(c); this.bursts.push({ m, t: 0 }); }
  frame(dt, fr, eye, rig, lookDir) {
    this.living(dt, eye, rig, performance.now() / 1000);
    for (const [c, m] of this.puffs) { m.visible = c.pos.distanceTo(eye) < 170; m.position.y = c.pos.y + Math.sin(performance.now() / 900 + c.phase) * .3; m.material.uniforms.uSize.value = 2.6; }
    for (const b of [...this.bursts]) { b.t += dt * 1.6; b.m.material.uniforms.uSize.value = 2.6 + b.t * 6; b.m.material.uniforms.uFade.value = Math.max(0, 1 - b.t); if (b.t > 1) { this.scene.remove(b.m); this.bursts.splice(this.bursts.indexOf(b), 1); } }
    this.again -= dt; if (this.again > 0) return; this.again = .07;                    // choosing plants about 14 times a second is plenty
    const Q = this.quality; for (const s of Object.values(this.sets)) s.n = 0; const near = [...this.rocks.keys()].map(r => [r.centre.distanceTo(eye) - r.radius, r]).filter(x => x[0] < 260).sort((a, b) => a[0] - b[0]), v = new V3();
    for (const [d, r] of near) for (const o of this.rocks.get(r)) { v.copy(o.p).sub(eye); const L = v.length(); let k = o.k; if (PLANTS[k + '_far'] && (L > PLANTS[k][1] * Q || this.sets[k].n >= PLANTS[k][0])) k += '_far'; const s = this.sets[k], P = PLANTS[k]; if (s.n >= P[0]) continue; if (L > P[1] * (k.startsWith('tree') ? 1 : Q) || (L > 9 && v.dot(lookDir) < L * .15 - o.size * 2)) continue; s.mesh.instanceMatrix.array.set(o.m, s.n++ * 16); }
    this.tris = 0; for (const s of Object.values(this.sets)) { s.mesh.count = s.n; s.mesh.visible = s.n > 0; s.mesh.instanceMatrix.needsUpdate = true; this.tris += s.n * s.tris; }
  }
}
