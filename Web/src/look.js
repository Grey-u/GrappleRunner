// look.js - how things are drawn: rock, mist, rope, comfort vignette. Made cheap enough for a Quest 2
//
// HOW TO READ IT (beginner notes)
// - The text inside backticks is GLSL: tiny programs the graphics chip runs for every corner and every dot on screen.
// - No lights are worked out while you play. Sun and shade are already painted into the rock pictures (see bake.py), which is why
//   a small headset can show it. The mist is worked out: far things fade into the air, low things sink into the clouds.
import * as THREE from 'three';
export const SUN = new THREE.Vector3(-.5, .67, -.55).normalize();
// One mist for everything: far things melt into the air, low things sink into the cloud sea
export const MIST = `
uniform vec3 uMist; uniform vec3 uMistSun; uniform vec3 uSun; uniform float uDense;
vec3 mist(vec3 c, vec3 world, vec3 eye){
  vec3 v = world - eye; float d = length(v); vec3 dir = v / max(d, .001);
  float f = 1. - exp(-pow(d * uDense, 1.5));
  float low = smoothstep(-30., -84., world.y) * smoothstep(8., 60., d); f *= .90;
  vec3 air = mix(uMist, uMistSun, pow(max(dot(dir, uSun), 0.), 6.));
  c = mix(c, air, f); return mix(c, vec3(.845, .860, .885), low);
}`;
export const mistU = { uMist: { value: new THREE.Color().setRGB(.700, .765, .850, THREE.LinearSRGBColorSpace) }, uMistSun: { value: new THREE.Color().setRGB(.96, .945, .925, THREE.LinearSRGBColorSpace) }, uSun: { value: SUN }, uDense: { value: .0040 } };
const grey = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); grey.needsUpdate = true;
export const detailU = { value: grey };
// Rock. Its own picture holds the big light and shade. On top goes a close-up picture of stone (cracks, layers, grain) that is laid
// over the rock from whichever side it faces, and lit live by the sun. Without it, rock turns to blur when you fly close.
export function rockMaterial(map, cave = 0) {
  return new THREE.ShaderMaterial({
    uniforms: { ...mistU, map: { value: map }, detail: detailU, uCave: { value: cave } },
    vertexShader: `varying vec2 vUv; varying vec3 vW; varying vec3 vN;
    void main(){ vUv = uv; vN = normal; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map; uniform sampler2D detail; uniform float uCave; varying vec2 vUv; varying vec3 vW; varying vec3 vN; ${MIST}
    void main(){
      vec3 c = texture2D(map, vUv).rgb; float far = distance(vW, cameraPosition);
      c = mix(c, sqrt(c) * vec3(.50, .56, .56), uCave * smoothstep(.34, .0, dot(c, vec3(.33))));          // no black holes inside caves: your eyes get used to the dark
      vec3 dx = dFdx(vW), dy = dFdy(vW);
      if (far < 95.) {
        vec3 n = normalize(vN), w = abs(n); vec3 T, B; vec2 q, gx, gy;
        if (w.y > .74) { T = vec3(1., 0., 0.); B = vec3(0., 0., 1.); q = vW.xz; gx = dx.xz; gy = dy.xz; }
        else if (w.x > w.z) { T = vec3(0., 0., 1.); B = vec3(0., 1., 0.); q = vW.zy; gx = dx.zy; gy = dy.zy; }
        else { T = vec3(1., 0., 0.); B = vec3(0., 1., 0.); q = vW.xy; gx = dx.xy; gy = dy.xy; }
        vec4 a = textureGrad(detail, q * .185, gx * .185, gy * .185), m = textureGrad(detail, q.yx * .047 + .37, gx.yx * .047, gy.yx * .047);
        float moss = smoothstep(.015, .07, c.g - c.r), near = smoothstep(95., 28., far);
        vec2 d = ((a.rg - .5) * mix(1.25, .6, moss) + (m.gr - .5) * mix(1.0, .6, moss)) * near; vec3 k = normalize(n + T * d.x + B * d.y);
        float lit = smoothstep(.20, .52, dot(c, vec3(.33))), sun = (max(dot(k, uSun), 0.) + .22) / (max(dot(n, uSun), 0.) + .22), sky = 1. + .75 * (k.y - n.y) + .3 * dot(k - n, vec3(.3, .2, .8));
        float shade = clamp(mix(sky, sun, lit * .85), .42, 1.75), depth = mix(1., a.a * 1.32 * (m.a * .5 + .62), near * mix(.55, .45, moss));
        c *= shade * depth * mix(1., .62 + .76 * a.b, near * mix(.6, 1.2, moss)); c = mix(c, c * vec3(1.08, 1.0, .90), (m.b - .5) * 1.6 * near);
      }
      gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
}
// Leaves and grass: see-through pictures on cards, swaying a little
export const timeU = { value: 0 };
export function leafMaterial(map, sway = .05) {
  return new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { ...mistU, map: { value: map }, uTime: timeU, uSway: { value: sway } }, vertexColors: true,
    vertexShader: `uniform float uTime; uniform float uSway; varying vec2 vUv; varying vec3 vW; varying vec3 vC;
    void main(){ vUv = uv; vC = color.rgb; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); float k = uSway * abs(position.y); w.x += sin(uTime * 1.7 + w.x * .35 + w.z * .2) * k; w.z += cos(uTime * 1.3 + w.z * .4) * k * .6; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying vec3 vW; varying vec3 vC; ${MIST}
    void main(){ vec4 t = texture2D(map, vUv); if (t.a < .45) discard; gl_FragColor = vec4(mist(t.rgb * vC, vW, cameraPosition), 1.); }` });
}
// Gas: a round cloud of drifting glowing seeds, drawn on one card that always faces you
export function puffMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.NormalBlending, uniforms: { uTime: timeU, uSize: { value: 2.6 }, uSeed: { value: 0 }, uFade: { value: 1 } },
    vertexShader: `uniform float uSize; varying vec2 vP; void main(){ vP = position.xy * 2.; vec4 c = viewMatrix * modelMatrix * vec4(0., 0., 0., 1.); c.xy += position.xy * uSize * 1.6; gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform float uTime, uSeed, uFade; varying vec2 vP; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1)) + uSeed) * 43758.5); }
    void main(){ float r = length(vP); if (r > 1.) discard; float a = 0.; vec3 c = vec3(0.);
      for (int l = 0; l < 2; l++) { float z = 3.5 + float(l) * 2.5; float t = uTime * (.25 + .12 * float(l)) + uSeed; vec2 q = mat2(cos(t), -sin(t), sin(t), cos(t)) * vP * z; vec2 i = floor(q), f = fract(q) - .5; vec2 o = vec2(h(i), h(i + 7.)) - .5; float d = length(f - o * .6); float s = smoothstep(.17, .02, d) * step(.35, h(i + 3.)); s *= .6 + .4 * sin(uTime * 3. + h(i) * 20.); a += s; }
      float core = pow(1. - r, 2.2) * .62; a = min(1., a * smoothstep(1., .55, r)); c = mix(vec3(1., .62, .16), vec3(1., .93, .62), min(1., a + core)); gl_FragColor = vec4(c, min(1., a * .95 + core) * uFade); }` });
}
export function skyMaterial(map) {
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, depthTest: true, uniforms: { ...mistU, map: { value: map }, uTime: timeU },
    vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `varying vec3 vD; uniform sampler2D map; ${MIST}
    void main(){ vec3 d = normalize(vD); float u = atan(d.z, d.x) / 6.2831853 + .5; float v = asin(clamp(d.y, -1., 1.)) / 3.14159265 + .5;
      vec3 c = textureGrad(map, vec2(u, v), vec2(0.), vec2(0.)).rgb; vec3 air = vec3(.835, .850, .880);
      c = mix(air, c, smoothstep(.0, d.y > 0. ? .07 : .03, abs(d.y))); gl_FragColor = vec4(c, 1.); }` });
}
// The rope: a tube that hangs a little when it is slack
export function ropeMesh() {
  const n = 20, s = 6, P = [], I = []; for (let i = 0; i <= n; i++) for (let j = 0; j < s; j++) P.push(i / n, j / s * Math.PI * 2, 0);
  for (let i = 0; i < n; i++) for (let j = 0; j < s; j++) { const a = i * s + j, b = i * s + (j + 1) % s; I.push(a, a + s, b, b, a + s, b + s); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I);
  const m = new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { ...mistU, a: { value: new THREE.Vector3() }, b: { value: new THREE.Vector3() }, sag: { value: 0 }, hum: { value: 0 }, uTime: timeU, thick: { value: .0065 } },
    vertexShader: `uniform vec3 a, b; uniform float sag, hum, thick, uTime; varying vec3 vW; varying vec3 vN; varying float vT; varying float vA;
    vec3 at(float t){ vec3 p = mix(a, b, t); float k = 4. * t * (1. - t); p.y -= sag * k; vec3 d = normalize(b - a); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); p += s * sin(uTime * 70. + t * 22.) * hum * k; return p; }
    void main(){ float t = position.x; vec3 p = at(t); vec3 d = normalize(at(t + .01) - at(t - .01)); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); vec3 u = cross(s, d); vec3 n = s * cos(position.y) + u * sin(position.y);
      float far = distance(p, cameraPosition); p += n * max(thick, far * .0009); vW = p; vN = n; vT = t * distance(a, b); vA = position.y; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`,
    fragmentShader: `varying vec3 vW; varying vec3 vN; varying float vT; varying float vA; ${MIST}
    void main(){ float fine = smoothstep(.30, .02, fwidth(vT * 34.)); float s1 = sin(vT * 210. + vA * 3.), s2 = sin(vT * 210. - vA * 3.); float weave = mix(.82, .58 + .42 * max(smoothstep(-.3, .6, s1), smoothstep(-.3, .6, s2) * .8), fine);
      float l = (.50 + .62 * max(dot(normalize(vN), uSun), 0.) + .15 * normalize(vN).y) * weave; vec3 c = mix(vec3(.80, .27, .03), vec3(1., .62, .14), clamp(l, 0., 1.)) * (l * 1.25 + .08); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
  const r = new THREE.Mesh(g, m); r.frustumCulled = false; r.visible = false; return r;
}
// Darkens the edge of your view when you go fast (this is what keeps people from feeling sick), and fades to mist when you fall
export function veilMesh() {
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute([-1, -1, 0, 3, -1, 0, -1, 3, 0], 3));
  const m = new THREE.ShaderMaterial({
    transparent: true, depthTest: false, depthWrite: false, uniforms: { amount: { value: 0 }, fade: { value: 0 }, tint: mistU.uMist },
    vertexShader: `varying vec2 vS; void main(){ vec4 c = vec4(position.xy, 0., 1.); vS = vec2((position.x + projectionMatrix[2][0]) / projectionMatrix[0][0], (position.y + projectionMatrix[2][1]) / projectionMatrix[1][1]); gl_Position = c; }`,
    fragmentShader: `uniform float amount, fade; uniform vec3 tint; varying vec2 vS;
    void main(){ float r = atan(length(vS)); float a = smoothstep(mix(1.1, .48, amount), mix(1.3, .86, amount), r) * min(1., amount * 3.) * .92; vec3 c = mix(vec3(.02, .025, .04), tint, fade); gl_FragColor = vec4(c, max(a, fade)); }` });
  const v = new THREE.Mesh(g, m); v.frustumCulled = false; v.renderOrder = 999; v.visible = false; return v;
}
// Little signs and the wrist panel: drawn with the 2D canvas
export function sign(w, h, metres, draw) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4;
  const m = new THREE.Mesh(new THREE.PlaneGeometry(metres, metres * h / w), new THREE.ShaderMaterial({ transparent: true, uniforms: { map: { value: t } }, vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'uniform sampler2D map; varying vec2 vUv; void main(){ gl_FragColor = texture2D(map, vUv); if (gl_FragColor.a < .02) discard; }' }));
  m.redraw = (...a) => { const x = c.getContext('2d'); x.clearRect(0, 0, w, h); draw(x, w, h, ...a); t.needsUpdate = true; }; return m;
}

// ---- life in the world ----
// A planet in daylight: only its sunlit side shows, and the blue of the sky lies over it
export function planetMaterial(map, ring) {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: ring ? THREE.DoubleSide : THREE.FrontSide, uniforms: { map: { value: map }, uSun: { value: SUN } },
    vertexShader: `varying vec2 vUv; varying vec3 vN; void main(){ vUv = uv; vN = normalize(mat3(modelMatrix) * normal); gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
    fragmentShader: `uniform sampler2D map; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN; void main(){ vec4 t = texture2D(map, vUv); ${ring ? 'float l = .85; float a = t.a * .55;' : 'float l = smoothstep(-.12, .75, dot(normalize(vN), uSun)); float a = smoothstep(-.02, .5, l) * .80;'} gl_FragColor = vec4(mix(vec3(.45, .58, .80), t.rgb * 1.1, .55) * (.35 + .85 * l), a); }` });
}
// Falling water: streaks that run down a ribbon and turn to mist at the end
export function waterMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { ...mistU, uTime: timeU },
    vertexShader: `uniform float uTime; varying vec2 vUv; varying vec3 vW; varying float vS; void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); float d = 1. - uv.y; vS = fract(instanceMatrix[3].x * .173); w.xz += vec2(sin(uTime * 1.1 + d * 5. + vS * 9.), cos(uTime * .9 + d * 4.)) * d * d * .5; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uTime; varying vec2 vUv; varying vec3 vW; varying float vS; ${MIST}
    float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + 1.), f.x), f.y); }
    void main(){ float d = 1. - vUv.y; float run = uTime * 1.5 + vS * 20.; float a = n(vec2(vUv.x * 11. + vS * 50., sqrt(d + .02) * 11. - run)); float b = n(vec2(vUv.x * 26. + 9., sqrt(d + .02) * 17. - run * 1.35)); float k = a * .62 + b * .48;
      float edge = smoothstep(0., .22 + .2 * d, vUv.x) * smoothstep(1., .78 - .2 * d, vUv.x); float al = smoothstep(.34, .78, k) * edge * smoothstep(0., .02, d) * smoothstep(1., .45, d); vec3 c = mix(vec3(.62, .76, .88), vec3(.98, 1., 1.), k * 1.15); gl_FragColor = vec4(mist(c, vW, cameraPosition), al * .92); }` });
}
// Soft shade under trees and bushes, so they stand on the ground instead of floating on it
export function shadeMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -4, vertexShader: `varying vec2 vUv; void main(){ vUv = uv * 2. - 1.; gl_Position = projectionMatrix * viewMatrix * modelMatrix * instanceMatrix * vec4(position, 1.); }`, fragmentShader: `varying vec2 vUv; void main(){ float r = length(vUv); gl_FragColor = vec4(.03, .05, .04, .62 * smoothstep(1., .1, r)); }` });
}
// Birds: the wings beat in the drawing itself
export function birdMaterial() {
  return new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { ...mistU, uTime: timeU }, vertexShader: `uniform float uTime; varying vec3 vW; varying float vL; void main(){ vec3 p = position; float ph = instanceMatrix[3].x * 2.3 + instanceMatrix[3].y * 1.7; float beat = sin(uTime * 9. + ph) * smoothstep(-.4, .5, sin(uTime * .9 + ph)); p.y += abs(p.z) * beat * .75; vec4 w = modelMatrix * instanceMatrix * vec4(p, 1.); vW = w.xyz; vL = .72 + .28 * beat * sign(p.z); gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `varying vec3 vW; varying float vL; ${MIST} void main(){ gl_FragColor = vec4(mist(vec3(.93, .92, .90) * vL, vW, cameraPosition), 1.); }` });
}
// Wind: thin pale streaks that rush past when you are fast
export function windMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { k: { value: 0 } }, vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * viewMatrix * instanceMatrix * vec4(position, 1.); }`, fragmentShader: `uniform float k; varying vec2 vUv; void main(){ float a = smoothstep(0., .35, vUv.x) * smoothstep(1., .5, vUv.x) * (1. - abs(vUv.y * 2. - 1.)); gl_FragColor = vec4(1., 1., 1., a * k * .5); }` });
}
