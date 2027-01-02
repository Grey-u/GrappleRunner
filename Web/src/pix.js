// pix.js - loads pictures. The Quest's graphics chip can read squashed pictures (ASTC) directly: 16 times less memory, and much faster.
//
// HOW TO READ IT (beginner notes)
// - pix(name) gives you a small picture straight away and swaps in the sharp one when it has arrived, so the game starts sooner.
// - .gtx is our own little file made by prepare/squash.py. If a browser can't read it, or it comes out wrong, the .webp copy is used instead.
import * as THREE from 'three';
const KIND = { 8: THREE.RGBA_ASTC_8x8_Format, 6: THREE.RGBA_ASTC_6x6_Format, 4: THREE.RGBA_ASTC_4x4_Format }; let astc = null; export const pixInfo = { kind: '?', waiting: 0, bytes: 0 };
function setup(t) { t.colorSpace = THREE.NoColorSpace; t.flipY = false; t.anisotropy = 2; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; return t; }
function read(buf) {
  const d = new DataView(buf); if (d.getUint32(0) !== 0x47545831) throw new Error('not a GTX file'); const w = d.getUint16(4, true), h = d.getUint16(6, true), n = d.getUint8(8), b = d.getUint8(9), mid = [12, 13, 14, 15].map(i => d.getUint8(i)), mips = []; let at = 16;
  for (let i = 0; i < n; i++) { const L = d.getUint32(at, true); mips.push({ data: new Uint8Array(buf, at + 4, L), width: Math.max(1, w >> i), height: Math.max(1, h >> i) }); at += 4 + L; }
  const t = new THREE.CompressedTexture(mips, w, h, KIND[b], THREE.UnsignedByteType); setup(t); t.minFilter = THREE.LinearMipmapLinearFilter; t.magFilter = THREE.LinearFilter; t.generateMipmaps = false; t.userData.mid = mid; return t;
}
// draw the smallest size of the picture on one dot and look at the colour: did it arrive the way it was packed?
function honest(renderer, t) {
  const xr = renderer.xr.enabled; renderer.xr.enabled = false; const rt = new THREE.WebGLRenderTarget(1, 1), s = new THREE.Scene(), c = new THREE.Camera(), m = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({ uniforms: { t: { value: t } }, vertexShader: 'void main(){ gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: 'uniform sampler2D t; void main(){ gl_FragColor = textureLod(t, vec2(.5), 20.); }', depthTest: false })); m.frustumCulled = false; s.add(m);
  const was = renderer.getRenderTarget(); renderer.setRenderTarget(rt); renderer.render(s, c); const px = new Uint8Array(4); renderer.readRenderTargetPixels(rt, 0, 0, 1, 1, px); renderer.setRenderTarget(was); renderer.xr.enabled = xr; rt.dispose(); m.geometry.dispose(); m.material.dispose(); return t.userData.mid.every((v, i) => Math.abs(v - px[i]) < 40);
}
const get = async url => { const r = await fetch(url); if (!r.ok) throw new Error(url + ' ' + r.status); return r.arrayBuffer(); };
const webp = url => new Promise((ok, no) => new THREE.ImageBitmapLoader().setOptions({ premultiplyAlpha: 'none', colorSpaceConversion: 'none' }).load(url, b => ok(setup(new THREE.Texture(b))), undefined, no));
const line = []; let busy = false;
async function pump(renderer) { if (busy) return; busy = true; while (line.length) { const j = line.shift(); try { await j(); } catch (e) { console.warn('picture: ' + e.message); } await new Promise(r => setTimeout(r, 30)); pixInfo.waiting = line.length; } busy = false; }
// returns { value } that a material can use directly. small: a tiny copy comes first (await u.ready) and the sharp one follows later through pumpPix()
let checked = false;
// before anything else: can this headset really read squashed pictures? Try a tiny one of a known colour
export async function probe(renderer) { astc = !!renderer.extensions.get('WEBGL_compressed_texture_astc'); pixInfo.kind = astc ? 'ASTC' : 'webp'; if (astc) try { const t = read(await get('a/probe.gtx')); renderer.initTexture(t); if (!honest(renderer, t)) throw new Error('came out wrong'); checked = true; t.dispose(); } catch (e) { astc = false; pixInfo.kind = 'webp (' + e.message + ')'; } }
// models are zipped for the journey
export async function model(loader, name) { const r = await fetch(`a/${name}.glb.gz`); if (!r.ok) throw new Error(name + ' ' + r.status); let b = await r.arrayBuffer(); if (new Uint8Array(b, 0, 2)[0] === 0x1f) b = await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); return new Promise((ok, no) => loader.parse(b, '', ok, no)); }
export function pix(renderer, name, { small = false } = {}) {
  const u = { value: null }; if (astc === null) { astc = !!renderer.extensions.get('WEBGL_compressed_texture_astc'); pixInfo.kind = astc ? 'ASTC' : 'webp'; }
  const sharp = async () => {
    if (astc) { try { const buf = await get(`a/${name}.gtx`), t = read(buf); renderer.initTexture(t); if (!checked) { if (!honest(renderer, t)) throw new Error('came out wrong'); checked = true; } u.value = t; pixInfo.bytes += buf.byteLength; return; } catch (e) { astc = false; pixInfo.kind = 'webp (' + e.message + ')'; } }
    const t = await webp(`a/${name}.webp`); renderer.initTexture(t); u.value = t;
  };
  if (!small) u.ready = sharp(); else { u.ready = webp(`a/${name}s.webp`).then(t => { u.value ||= t; }); sharp.rank = /^bible/.test(name) ? 0 : /^(arms|blade)/.test(name) ? 1 : /^(crag|hang).*_c/.test(name) ? 2 : /^arch/.test(name) ? 3 : /^twist/.test(name) ? 4 : 5; line.push(sharp); line.sort((a, b) => a.rank - b.rank); pixInfo.waiting = line.length; } return u;
}
export const pumpPix = renderer => pump(renderer);
