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
  float low = smoothstep(-28., -78., world.y) * smoothstep(8., 60., d);
  vec3 air = mix(uMist, uMistSun, pow(max(dot(dir, uSun), 0.), 6.));
  return mix(c, air, clamp(max(f, low), 0., 1.));
}`;
export const mistU = { uMist: { value: new THREE.Color().setRGB(.835, .845, .875, THREE.LinearSRGBColorSpace) }, uMistSun: { value: new THREE.Color().setRGB(.96, .945, .925, THREE.LinearSRGBColorSpace) }, uSun: { value: SUN }, uDense: { value: .0046 } };
const grey = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); grey.needsUpdate = true;
export const detailU = { value: grey };
// Rock: its picture already holds the sunlight and shade; a fine grain on top keeps it sharp when you are close
export function rockMaterial(map, grain = 9) {
  return new THREE.ShaderMaterial({
    uniforms: { ...mistU, map: { value: map }, detail: detailU, uGrain: { value: grain } },
    vertexShader: `varying vec2 vUv; varying vec3 vW;
    void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map; uniform sampler2D detail; uniform float uGrain; varying vec2 vUv; varying vec3 vW; ${MIST}
    void main(){ vec3 c = texture2D(map, vUv).rgb; float g = texture2D(detail, vUv * uGrain).r; c *= .45 + 1.1 * g; gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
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
      vec3 c = textureGrad(map, vec2(u, v), vec2(0.), vec2(0.)).rgb; vec3 air = mix(uMist, uMistSun, pow(max(dot(d, uSun), 0.), 6.));
      c = mix(air, c, smoothstep(.0, d.y > 0. ? .07 : .03, abs(d.y))); gl_FragColor = vec4(c, 1.); }` });
}
// The rope: a tube that hangs a little when it is slack
export function ropeMesh() {
  const n = 20, s = 6, P = [], I = []; for (let i = 0; i <= n; i++) for (let j = 0; j < s; j++) P.push(i / n, j / s * Math.PI * 2, 0);
  for (let i = 0; i < n; i++) for (let j = 0; j < s; j++) { const a = i * s + j, b = i * s + (j + 1) % s; I.push(a, a + s, b, b, a + s, b + s); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I);
  const m = new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { ...mistU, a: { value: new THREE.Vector3() }, b: { value: new THREE.Vector3() }, sag: { value: 0 }, hum: { value: 0 }, uTime: timeU, thick: { value: .018 } },
    vertexShader: `uniform vec3 a, b; uniform float sag, hum, thick, uTime; varying vec3 vW; varying vec3 vN; varying float vT;
    vec3 at(float t){ vec3 p = mix(a, b, t); float k = 4. * t * (1. - t); p.y -= sag * k; vec3 d = normalize(b - a); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); p += s * sin(uTime * 70. + t * 22.) * hum * k; return p; }
    void main(){ float t = position.x; vec3 p = at(t); vec3 d = normalize(at(t + .01) - at(t - .01)); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); vec3 u = cross(s, d); vec3 n = s * cos(position.y) + u * sin(position.y);
      float far = distance(p, cameraPosition); p += n * max(thick, far * .0011); vW = p; vN = n; vT = t; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`,
    fragmentShader: `varying vec3 vW; varying vec3 vN; varying float vT; ${MIST}
    void main(){ float l = .62 + .5 * max(dot(normalize(vN), uSun), 0.); vec3 c = mix(vec3(1., .42, .04), vec3(1., .74, .16), l - .5) * l * 1.15; gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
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
