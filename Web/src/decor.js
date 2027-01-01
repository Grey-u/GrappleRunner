// decor.js - everything that is not bare rock: trees, grass, flowers and vines on the rocks, gas to collect, and the blades in your hands.
// How to read it: load() fetches the models. spots() finds good places on each kind of rock once. dress() picks some of those places
// whenever a new rock appears. frame() then sends the headset only the plants that are close to you and in front of you.
import * as THREE from 'three';
import { leafMaterial, puffMaterial } from './look.js';
import { rng } from './level.js';
const V3 = THREE.Vector3, UP = new V3(0, 1, 0);
// how many of each plant can be on screen at once, how far away you still see it, and its size (smallest, biggest)
const PLANTS = { treeB: [5, 34, .42, .75], treeC: [8, 30, .5, 1.05], treeB_far: [12, 170, 1, 1], treeC_far: [30, 170, 1, 1], bush: [40, 75, .5, 1.1], grass: [150, 42, .9, 1.7], tall: [90, 42, .8, 1.5], pink: [40, 40, .9, 1.5], white: [40, 40, .9, 1.5], blue: [40, 40, .9, 1.5], vine: [70, 95, .6, 1.5] };
export class Decor {
  constructor(scene, gl, tex) { Object.assign(this, { scene, gl, tex, puffs: new Map(), rocks: new Map(), sets: {}, r: rng(99), again: 0, bursts: [], quality: 1 }); }
  async load() {
    const [plants, far, blade, leaf, c, n, o] = await Promise.all([this.gl.loadAsync('a/plants.glb'), this.gl.loadAsync('a/far.glb'), this.gl.loadAsync('a/blade.glb'), this.tex('a/leaf.webp'), this.tex('a/blade_c.jpg'), this.tex('a/blade_n.jpg'), this.tex('a/blade_r.jpg')]);
    const geo = g => { g.scene.updateMatrixWorld(true); const r = {}; g.scene.traverse(m => { if (m.isMesh) r[m.name] = m.geometry.clone().applyMatrix4(m.matrixWorld); }); return r; };
    const P = geo(plants), leafM = leafMaterial(leaf, .012), vineM = leafMaterial(leaf, -.03); this.far = geo(far);
    for (const [k, [max]] of Object.entries(PLANTS)) { const g = P[k] || P[k + '_near']; const m = new THREE.InstancedMesh(g, k === 'vine' ? vineM : leafM, max); m.frustumCulled = false; m.count = 0; this.scene.add(m); this.sets[k] = { mesh: m, n: 0, tris: g.index.count / 3 }; }
    c.colorSpace = THREE.SRGBColorSpace; this.steel = new THREE.MeshStandardMaterial({ map: c, normalMap: n, roughnessMap: o, metalnessMap: o, metalness: 1, roughness: 1, envMapIntensity: 1.25 }); this.bladeGeo = Object.values(geo(blade))[0];
    this.puffM = puffMaterial(); this.puffG = new THREE.PlaneGeometry(1, 1);
  }
  // the sky, as the blades reflect it
  reflect(renderer, sky) { const w = 512, c = document.createElement('canvas'); c.width = w; c.height = w / 2; c.getContext('2d').drawImage(sky.image, 0, 0, w, w / 2); const t = new THREE.CanvasTexture(c); t.mapping = THREE.EquirectangularReflectionMapping; t.colorSpace = THREE.SRGBColorSpace; const g = new THREE.PMREMGenerator(renderer); this.steel.envMap = g.fromEquirectangular(t).texture; g.dispose(); }
  // the blade sits in your fist: it points away from you, with the sharp side forward
  gear() { const g = new THREE.Group(), b = new THREE.Mesh(this.bladeGeo, this.steel); b.matrixAutoUpdate = false; b.matrix.makeBasis(new V3(0, -1, 0), new V3(1, 0, 0), new V3(0, 0, 1)).setPosition(0, 0, -.03); g.add(b); return g; }
  // good places on a kind of rock: flat tops for plants, steep sides and cave roofs for vines
  spots(kind) {
    if (kind.spots) return kind.spots; const g = kind.geo, p = g.attributes.position, ix = g.index, top = [], side = [], a = new V3(), b = new V3(), c = new V3(), n = new V3(), r = this.r, box = new THREE.Box3().setFromBufferAttribute(p), H = box.max.y - box.min.y; const areas = []; let sum = 0;
    for (let i = 0; i < ix.count; i += 3) { a.fromBufferAttribute(p, ix.getX(i)); b.fromBufferAttribute(p, ix.getX(i + 1)); c.fromBufferAttribute(p, ix.getX(i + 2)); n.copy(b).sub(a).cross(c.clone().sub(a)); sum += n.length(); areas.push(sum); }
    for (let t = 0; t < 1400; t++) { const q = r() * sum; let lo = 0, hi = areas.length - 1; while (lo < hi) { const m = lo + hi >> 1; if (areas[m] < q) lo = m + 1; else hi = m; } const i = lo * 3; a.fromBufferAttribute(p, ix.getX(i)); b.fromBufferAttribute(p, ix.getX(i + 1)); c.fromBufferAttribute(p, ix.getX(i + 2)); n.copy(b).sub(a).cross(c.clone().sub(a)).normalize(); let u = r(), v = r(); if (u + v > 1) { u = 1 - u; v = 1 - v; } const s = a.clone().addScaledVector(b.sub(a), u).addScaledVector(c.sub(a), v), h = (s.y - box.min.y) / H;
      if (n.y > .8) top.push({ p: s, n: n.clone(), h }); else if (kind.cave ? (n.y < -.55 || (h > .7 && Math.abs(n.y) < .5)) : (h > .5 && n.y < .35)) side.push({ p: s.addScaledVector(n, .1), n: n.clone(), h }); }
    return kind.spots = { top, side };
  }
  dress(r) {
    if (r.scenery) return; const { top, side } = this.spots(r.kind), R = this.r, out = [], s = r.scale, q = new THREE.Quaternion(), m = new THREE.Matrix4(), turn = new THREE.Quaternion(), pick = a => a[R() * a.length | 0], put = (k, at, tilt, size) => { const [, , lo, hi] = PLANTS[k], z = (lo + R() * (hi - lo)) * size; turn.setFromAxisAngle(UP, R() * 6.28); q.setFromUnitVectors(UP, UP.clone().lerp(at.n, tilt).normalize()).multiply(turn); const p = at.p.clone().multiplyScalar(s).add(r.pos); out.push({ k, p, m: new Float32Array(m.compose(p, q, new V3(z, z, z)).elements), size: z * 3 }); };
    const high = top.filter(t => t.h > .45), roomy = high.length / (r.kind.cave ? 3 : 1), home = r.pos.x < 5 && r.pos.x > -5;
    if (roomy > 25) { const trees = home ? 0 : Math.min(3, Math.round(roomy / 90 + R() * 1.1)); for (let i = 0; i < trees; i++) { const t = pick(high); if (t.n.y > .86 && !(r.kind.cave && t.h < .8)) put(R() < .3 ? 'treeB' : 'treeC', t, .15, Math.min(1, s / 1.5)); } for (let i = 0; i < 2 + R() * 3; i++) { const t = pick(high); if (!(r.kind.cave && t.h < .8)) put('bush', t, .5, home ? .6 : 1); } }
    if (high.length) { const many = Math.min(46, high.length * .35 * s); for (let i = 0; i < many; i++) put(R() < .62 ? 'grass' : 'tall', pick(high), .8, 1); const f = pick(['pink', 'white', 'blue']); for (let i = 0; i < many * .3; i++) put(f, pick(high), .8, 1); }
    if (side.length) for (let i = 0; i < (r.kind.cave ? 26 : 2 + R() * 5); i++) { const t = pick(side); put('vine', { p: t.p, n: UP }, 0, r.kind.cave ? 1.1 : .8); }
    this.rocks.set(r, out);
  }
  undress(r) { this.rocks.delete(r); }
  clear() { for (const m of this.puffs.values()) this.scene.remove(m); this.puffs.clear(); this.rocks.clear(); for (const b of this.bursts) this.scene.remove(b.m); this.bursts.length = 0; }
  /* gas: a small cloud of glowing seeds you fly straight through */
  can(c) { const g = new THREE.Mesh(this.puffG, this.puffM.clone()); g.material.uniforms.uSeed.value = c.phase; g.position.copy(c.pos); g.renderOrder = 55; this.scene.add(g); this.puffs.set(c, g); }
  canGone(c) { const m = this.puffs.get(c); if (m) this.scene.remove(m); this.puffs.delete(c); }
  canTaken(c) { const m = this.puffs.get(c); if (!m) return; this.puffs.delete(c); this.bursts.push({ m, t: 0 }); }
  frame(dt, fr, eye, rig, lookDir) {
    for (const [c, m] of this.puffs) { m.visible = c.pos.distanceTo(eye) < 170; m.position.y = c.pos.y + Math.sin(performance.now() / 900 + c.phase) * .3; m.material.uniforms.uSize.value = 2.6; }
    for (const b of [...this.bursts]) { b.t += dt * 1.6; b.m.material.uniforms.uSize.value = 2.6 + b.t * 6; b.m.material.uniforms.uFade.value = Math.max(0, 1 - b.t); if (b.t > 1) { this.scene.remove(b.m); this.bursts.splice(this.bursts.indexOf(b), 1); } }
    this.again -= dt; if (this.again > 0) return; this.again = .07;                    // choosing plants about 14 times a second is plenty
    const Q = this.quality; for (const s of Object.values(this.sets)) s.n = 0; const near = [...this.rocks.keys()].map(r => [r.centre.distanceTo(eye) - r.radius, r]).filter(x => x[0] < 150).sort((a, b) => a[0] - b[0]), v = new V3();
    for (const [d, r] of near) for (const o of this.rocks.get(r)) { v.copy(o.p).sub(eye); const L = v.length(); let k = o.k; if (PLANTS[k + '_far'] && (L > PLANTS[k][1] * Q || this.sets[k].n >= PLANTS[k][0])) k += '_far'; const s = this.sets[k], P = PLANTS[k]; if (s.n >= P[0]) continue; if (L > P[1] * (k.startsWith('tree') ? 1 : Q) || (L > 9 && v.dot(lookDir) < L * .15 - o.size * 2)) continue; s.mesh.instanceMatrix.array.set(o.m, s.n++ * 16); }
    this.tris = 0; for (const s of Object.values(this.sets)) { s.mesh.count = s.n; s.mesh.visible = s.n > 0; s.mesh.instanceMatrix.needsUpdate = true; this.tris += s.n * s.tris; }
  }
}
