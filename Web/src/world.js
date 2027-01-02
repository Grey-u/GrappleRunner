// world.js - the rocks: where they are, and everything that needs to touch them (hooks, your body, looking ahead)
//
// HOW TO READ IT (beginner notes)
// - A "Kind" is one sort of rock (crag, hanging rock, cave...). The World is the list of every rock that is out there right now.
// - Checking every triangle of every rock would be far too slow, so each Kind has a BVH: boxes inside boxes, so a laser can skip
//   almost everything and only test the few triangles it might really hit.
// - ray()     = shoot an invisible laser and say what it hits first. Used for aiming, dodging and standing.
// - clear()   = how much of the way between two points is open air, for something as wide as you.
// - closest() = the nearest bit of a rock. Used to push your body out of walls.
// - along() and pointOn() = where you are along the middle line of a cave.
import * as THREE from 'three';
import { MeshBVH } from 'three-mesh-bvh';
const ONE = [[0, 0]], FOUR = [[0, 0], [1, .6], [-1, .6], [0, -1]];        // looking with one ray, or with four round your body
const _m = new THREE.Matrix4(), _inv = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), _up = new THREE.Vector3(0, 1, 0);
const _ray = new THREE.Ray(), _p = new THREE.Vector3(), _t = { point: new THREE.Vector3(), distance: 0, faceIndex: 0 };
export class Kind {                                   // one kind of rock: its solid shape and its tunnel, if it has one
  constructor(name, colGeo, cave) {
    this.name = name; this.cave = cave; this.bvh = new MeshBVH(colGeo, { maxLeafTris: 6 }); this.geo = colGeo;
    colGeo.computeBoundingSphere(); this.centre = colGeo.boundingSphere.center.clone(); this.radius = colGeo.boundingSphere.radius; this.rocks = [];
  }
}
export class World {
  constructor() { this.rocks = []; this.near = []; }
  add(kind, pos, scale) {
    const r = { kind, pos: pos.clone(), scale, centre: kind.centre.clone().multiplyScalar(scale).add(pos), radius: kind.radius * scale, line: null };
    if (kind.cave) {                                  // the middle of the tunnel, carried on a little past both openings
      const L = kind.cave.map(p => p.clone().multiplyScalar(scale).add(pos)), more = 9 * scale;
      L.unshift(L[0].clone().add(L[0].clone().sub(L[1]).normalize().multiplyScalar(more))); L.push(L[L.length - 1].clone().add(L[L.length - 1].clone().sub(L[L.length - 2]).normalize().multiplyScalar(more)));
      r.line = L;
    }
    this.rocks.push(r); return r;
  }
  remove(r) { const i = this.rocks.indexOf(r); if (i >= 0) this.rocks.splice(i, 1); }
  gather(c, reach) { this.near = this.rocks.filter(r => r.centre.distanceTo(c) < r.radius + reach); }
  // an invisible laser: what does it hit first?
  ray(from, dir, far, list = this.rocks) {
    let best = null, bd = far;
    for (const r of list) {
      _p.copy(r.centre).sub(from); const along = _p.dot(dir); if (along < -r.radius || along - r.radius > bd) continue;
      if (_p.lengthSq() - along * along > r.radius * r.radius) continue;
      _ray.origin.copy(from).sub(r.pos).divideScalar(r.scale); _ray.direction.copy(dir);
      const h = r.kind.bvh.raycastFirst(_ray, THREE.DoubleSide, 0, bd / r.scale);
      if (h && h.distance * r.scale < bd) { bd = h.distance * r.scale; best = { dist: bd, rock: r, normal: h.face.normal.clone() }; if (best.normal.dot(dir) > 0) best.normal.negate(); }
    }
    if (best) best.point = from.clone().addScaledVector(dir, bd);
    return best;
  }
  // how much of the way from one point to another is open air, for something this wide? 1 = all of it
  clear(from, to, wide) {
    const d = to.clone().sub(from), L = d.length(); if (L < .01) return 1; d.divideScalar(L);
    const a = new THREE.Vector3().crossVectors(d, Math.abs(d.y) > .9 ? new THREE.Vector3(1, 0, 0) : _up).normalize(), b = new THREE.Vector3().crossVectors(d, a); let best = L; const o = new THREE.Vector3();
    for (const [x, y] of wide ? FOUR : ONE) { o.copy(from).addScaledVector(a, x * wide).addScaledVector(b, y * wide); const h = this.ray(o, d, best + wide, this.near); if (h) best = Math.max(0, Math.min(best, h.dist - wide)); }
    return best / L;
  }
  closest(r, p, far) {                                // the nearest bit of this rock
    _p.copy(p).sub(r.pos).divideScalar(r.scale); const h = r.kind.bvh.closestPointToPoint(_p, _t, 0, far / r.scale); if (!h) return null;
    return { point: h.point.clone().multiplyScalar(r.scale).add(r.pos), dist: h.distance * r.scale };
  }
}
export function along(line, p) {                      // how far along a row of points are you, and how far off it?
  let best = 1e9, at = 0, run = 0; const a = new THREE.Vector3(), b = new THREE.Vector3();
  for (let i = 0; i + 1 < line.length; i++) { a.copy(line[i + 1]).sub(line[i]); const L = a.length(); a.divideScalar(L); const t = Math.min(L, Math.max(0, b.copy(p).sub(line[i]).dot(a))); const d = b.copy(line[i]).addScaledVector(a, t).distanceTo(p); if (d < best) { best = d; at = run + t; } run += L; }
  return { at, away: best, long: run };
}
export function pointOn(line, s) {
  for (let i = 0; i + 1 < line.length; i++) { const L = line[i].distanceTo(line[i + 1]); if (s <= L || i + 2 === line.length) return line[i].clone().lerp(line[i + 1], Math.min(1, s / L)); s -= L; }
}
