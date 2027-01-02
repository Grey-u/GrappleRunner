// level.js - lays out the endless run ahead of you and takes it away behind you
//
// HOW TO READ IT (beginner notes)
// - path(x) is an invisible winding line through the sky. Rocks are placed around it, never on it, so there is always a way through.
// - grow() adds one gap at a time: a rock to hook overhead on one side, often one to land on lower down on the other side,
//   a gas cloud every second gap, and a cave every tenth (so there are about 200 metres of open sky between caves, enough for a whole fight). trim() removes what is behind you, so the game never fills up.
// - rng(seed) makes random numbers that come out the same every time for the same seed: that is how a route can be tested again.
import * as THREE from 'three';
const V3 = THREE.Vector3;
export function rng(a) { return () => { a |= 0; a = a + 0x6D2B79F5 | 0; let t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
export class Level {
  constructor(world, kinds, seed = 7, first = 0) { this.first = first; this.borders = []; this.w = world; this.k = kinds; this.r = rng(seed); this.x = 0; this.n = 0; this.cans = []; this.onAdd = () => {}; this.onRemove = () => {}; this.far = []; this.start(); }
  path(x) { const e = Math.min(1, Math.max(0, x - 20) / 120); return new V3(x, (Math.sin(x * .0115) * 9 + Math.sin(x * .031 + 1) * 4) * e, (Math.sin(x * .0092 + .6) * 24 + Math.sin(x * .023) * 8) * e); }
  put(name, pos, scale, extra = {}) { const r = this.w.add(this.k[name], pos, scale); if (extra.scenery) r.line = null; Object.assign(r, extra, { name }); this.onAdd(r); return r; }
  start() { this.home = this.put('hangB0', new V3(0, -1.2, 0), 1.7, { island: true }); this.put('cragA0', new V3(-17, 3, -16), 1.5); this.put('cragB1', new V3(-14, 4, 19), 1.4); this.x = 26; }
  // which biome is this far along? Each long cave is a border between two of them
  biome(x) { let i = 0; while (i < this.borders.length && x > this.borders[i]) i++; return this.first + i; }
  pick(a) { return a[Math.floor(this.r() * a.length)]; }
  grow(upTo) {
    while (this.x < upTo) {
      const r = this.r, p = this.path(this.x); this.n++;
      if (this.n % 10 === 6) {                         // a cave to fly through: a short one in the middle of a biome, a long one at its end
        const name = (this.n / 10 | 0) % 2 ? 'twist0' : 'arch0', s = name === 'arch0' ? 1.75 : 1.7, half = (name === 'arch0' ? 18 : 36) * s, at = this.path(this.x + half + 14); if (name === 'twist0') this.borders.push(at.x); const cave = this.put(name, at, s); for (let i = 0; i < 3; i++) this.can(at.clone().add(new V3((i - 1) * half * .45, name === 'twist0' ? (i - 1) * 4 : 0, 0))); this.x += half * 2 + 34;
        // never leave a cave into nothing: one rock hangs just past the way out, and a second leads back to the path
        const out = cave.line[cave.line.length - 1], next = this.path(this.x + 8), q = next.z > out.z ? 1 : -1;
        this.put(this.pick(['hangA0', 'hangB0', 'hangC0']), out.clone().add(new V3(10 + r() * 4, 13 + r() * 3, q * 5)), 1.35);
        this.put(this.pick(['hangB1', 'hangA0', 'cragB0']), out.clone().lerp(next, .6).add(new V3(8, 11 + r() * 4, q * 8)), 1.3);
        this.put(this.pick(['hangB0', 'hangB1']), out.clone().lerp(next, .5).add(new V3(4, -13 - r() * 3, 0)), 1.5, { island: true }); continue;
      }
      const side = this.n % 2 ? 1 : -1, big = 1.1 + r() * .75;
      // one rock overhead to one side: this is the one to hook
      this.put(this.pick(['hangA0', 'hangB0', 'hangB1', 'hangC0', 'cragA0', 'cragB0']), p.clone().add(new V3(r() * 6, 9 + r() * 6, side * (7 + r() * 5))), big);
      // one lower on the other side, which you can also land on
      if (r() < .75) this.put(this.pick(['hangB0', 'hangA0', 'hangB1', 'cragA1']), p.clone().add(new V3(8 + r() * 8, -9 - r() * 5, -side * (8 + r() * 8))), 1.2 + r() * .9, { island: r() < .6 });
      if (r() < .45) this.put(this.pick(['cragA1', 'cragB1', 'cragA0', 'cragB0']), p.clone().add(new V3(12 + r() * 8, 2 + r() * 10, -side * (17 + r() * 12))), 1.3 + r() * .9);
      // one giant Drowned ahuehuete now and then, floating on its raft of roots: a landmark you can land on and hook
      if (this.n % 9 === 6 && this.k.ahue && this.biome(this.x) % 6 === 4) this.put('ahue', p.clone().add(new V3(14, -13, -side * 27)), .74);
      if (this.n % 2 === 0) this.can(p.clone().add(new V3(10, 1 + r() * 3, side * (1 + r() * 2))));
      // GIANTS: pillars and arches as big as hills, a long way off. They make the world feel huge, and there is always one ahead
      if (this.n % 6 === 1) { const q = (this.n / 6 | 0) % 2 ? 1 : -1, arch = r() < .3; (this.giant(arch ? 'arch0' : this.pick(['cragA0', 'cragB1', 'cragA1', 'hangB0']), p.clone().add(new V3(190, -40 + r() * 45, q * (arch ? 190 + r() * 60 : 150 + r() * 110))), arch ? 4.4 + r() * 1.6 : 9 + r() * 6)); }
      // far away ones, only to look at
      for (const q of [1, -1]) if (r() < .8) this.scenery(p, q, r);
      this.x += 21 + r() * 7;
    }
  }
  // rocks out to the sides. They look like scenery, but they are as solid and as hookable as the rest
  scenery(p, q, r) { const name = this.pick(['cragA0', 'cragB0', 'hangB0', 'cragA1', 'hangA0', 'cragB1']), pos = p.clone().add(new V3(r() * 40, -35 + r() * 75, q * (55 + r() * 130))); return this.put(name, pos, 2 + r() * 3.5, { scenery: true }); }
  giant(name, pos, scale) { return this.put(name, pos, scale, { scenery: true, giant: true }); }
  can(pos) { const c = { pos, got: false, phase: this.r() * 6 }; this.cans.push(c); this.onCan && this.onCan(c); }
  trim(x) { for (const r of this.w.rocks.filter(r => r !== this.home && !r.kind.prop && r.centre.x + r.radius < x - (r.giant ? 120 : 45))) { this.w.remove(r); this.onRemove(r); } for (const c of this.cans.filter(c => c.pos.x < x - 20)) { this.cans.splice(this.cans.indexOf(c), 1); this.onCanGone && this.onCanGone(c); } }
}
