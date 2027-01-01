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
uniform vec3 uMist; uniform vec3 uMistSun; uniform vec3 uLow; uniform vec3 uSun; uniform float uDense;
vec3 mist(vec3 c, vec3 world, vec3 eye){
  vec3 v = world - eye; float d = length(v); vec3 dir = v / max(d, .001);
  float f = 1. - exp(-pow(d * uDense, 1.5));
  float low = smoothstep(-30., -84., world.y) * smoothstep(8., 60., d); f *= .90;
  vec3 air = mix(uMist, uMistSun, pow(max(dot(dir, uSun), 0.), 6.));
  c = mix(c, air, f); return mix(c, uLow, low);
}`;
const lowU = { value: new THREE.Vector3(.80, .84, .89) };
export const mistU = { uLow: lowU,  uMist: { value: new THREE.Vector3(.60, .69, .81) }, uMistSun: { value: new THREE.Vector3(.86, .85, .84) }, uSun: { value: SUN }, uDense: { value: .0040 } };
// BIOMES. Each one has its own light, air, rock, ground and floor far below. The run goes through them in this order, one about every 500 m,
// and always changes inside a long cave.
// Grey's rule was: orange belongs to gas and hooks only. Lava and hot sand bend that rule because she asked for them, so gas turns
// pale blue in those two biomes, or you would never see it.
//   rock   colour the stone is pulled to, and how much of its own colour it keeps
//   cover  what lies on top of everything (sand, ash, snow) and how thick
//   lava   glowing cracks | hot: the air shivers | ice: shiny and see-through | bands: stripes of old seabed
//   cave   the light inside caves, and whether cave floors run with lava
//   lift   how light the shade inside caves is, and how much moss stays green
//   under  light thrown up from below
const C = (r, g, b) => new THREE.Vector3(r, g, b), R4 = (a, b, c, d) => new THREE.Vector4(a, b, c, d);
export const REGIONS = [
  { name: 'The Open Sky', lit: C(1, 1, 1), shade: C(.92, .96, 1.06), mist: C(.60, .69, .81), sun: C(.86, .85, .84), low: C(.80, .84, .89), sky: C(.96, .98, 1), pull: 0, leaf: C(1, 1, 1), stars: 0, glow: 0, light: 2.4, amb: 1.1, env: .55, dense: .0040, blaze: 0, sea: C(1, 0, 0), snow: 0, heat: 0,
    rock: [R4(1, 1, 1, 1), R4(.4, .4, .4, 0), R4(0, 0, 0, 0), R4(.25, .62, .60, 0), R4(.62, .70, .69, 1), R4(0, 0, 0, 0)], mote: null, gas: 0 },
  { name: 'The Burning Sands', lit: C(1.14, 1.02, .86), shade: C(1.02, .86, .74), mist: C(.84, .70, .52), sun: C(1.0, .90, .72), low: C(.86, .69, .47), sky: C(.98, .82, .58), pull: .70, leaf: C(1.05, .92, .66), stars: 0, glow: 0, light: 3.0, amb: 1.2, env: .62, dense: .0054, blaze: 1, sea: C(0, 0, 1), snow: 0, heat: 1,
    rock: [R4(1.30, .93, .62, .30), R4(.90, .68, .42, 1), R4(0, 1, 0, 1), R4(1.0, .44, .12, 0), R4(.98, .66, .38, 0), R4(.34, .21, .09, 0)], mote: { vel: C(8, .5, 2.2), col: R4(.96, .80, .55, .55), size: .055, long: 3.2 }, gas: 1 },
  { name: 'The Ember Reach', lit: C(.94, .86, .80), shade: C(.62, .58, .60), mist: C(.19, .10, .075), sun: C(.46, .22, .13), low: C(.36, .11, .045), sky: C(.33, .165, .115), pull: .94, leaf: C(.80, .74, .74), stars: 0, glow: 0, light: 1.3, amb: .7, env: .34, dense: .0050, blaze: 0, sea: C(0, 1, 0), snow: 0, heat: 1,
    rock: [R4(.58, .56, .61, .06), R4(.20, .19, .205, .75), R4(1, 1, 0, 0), R4(1.0, .20, .035, 1), R4(.42, .24, .20, 0), R4(.60, .125, .015, 0)], mote: { vel: C(.7, 2.0, .4), col: R4(1, .36, .07, 0), size: .042, long: 1 }, gas: 1 },
  { name: 'The Frost', lit: C(1.02, 1.04, 1.08), shade: C(.72, .84, 1.04), mist: C(.66, .76, .86), sun: C(.90, .92, .95), low: C(.78, .86, .94), sky: C(.80, .90, 1.0), pull: .50, leaf: C(.66, .84, .90), stars: 0, glow: .2, light: 2.1, amb: 1.25, env: .55, dense: .0058, blaze: 0, sea: C(1, 0, 0), snow: 1, heat: 0,
    rock: [R4(.78, .88, 1.02, .22), R4(.76, .82, .90, 1), R4(0, 0, 1, 0), R4(.30, .66, 1.0, 0), R4(.52, .74, .92, 0), R4(.05, .09, .13, 0)], mote: { vel: C(1.6, -1.7, .7), col: R4(1, 1, 1, .9), size: .05, long: 1 }, gas: 0 },
  { name: 'The Falls', lit: C(.88, .97, .90), shade: C(.62, .80, .79), mist: C(.45, .59, .60), sun: C(.70, .79, .75), low: C(.60, .71, .71), sky: C(.78, .89, .88), pull: .46, leaf: C(.80, .84, .74), stars: 0, glow: .3, light: 1.7, amb: 1.0, env: .42, dense: .0048, blaze: 0, sea: C(1, 0, 0), snow: 0, heat: 0,
    rock: [R4(.74, .84, .76, .7), R4(.17, .215, .09, .62), R4(0, 0, 0, 0), R4(.25, .72, .62, 0), R4(.56, .72, .64, 1), R4(0, 0, 0, 0)], mote: { vel: C(.6, -.35, .3), col: R4(.85, .95, .95, .35), size: .035, long: 1 }, gas: 0 },
  { name: 'The Glowing Night', lit: C(.44, .55, .80), shade: C(.22, .30, .50), mist: C(.075, .115, .20), sun: C(.20, .28, .42), low: C(.10, .15, .26), sky: C(.115, .17, .30), pull: .93, leaf: C(.34, .62, .66), stars: 1, glow: 1, light: .9, amb: .55, env: .22, dense: .0040, blaze: 0, sea: C(1, 0, 0), snow: 0, heat: 0,
    rock: [R4(1, 1, 1, .8), R4(.14, .34, .36, 0), R4(0, 0, 0, 0), R4(.25, .85, .90, 0), R4(.40, .60, .74, .3), R4(.02, .05, .07, 0)], mote: { vel: C(.25, .18, .2), col: R4(.35, .95, .85, 0), size: .05, long: 1 }, gas: 0 }];
export const regionU = { uLit: { value: C(1, 1, 1) }, uShade: { value: C(1, 1, 1) }, uLow: lowU, uSky: { value: C(1, 1, 1) }, uPull: { value: 0 }, uLeaf: { value: C(1, 1, 1) }, uStars: { value: 0 }, uGlow: { value: 0 }, uBlaze: { value: 0 }, uSea: { value: C(1, 0, 0) }, uSnow: { value: 0 }, uHeat: { value: 0 } };
export const timeU = { value: 0 };
// The stone itself does not change as you travel. Every rock belongs to the biome it stands in: A on this side of the border, B beyond it
const six = () => Array.from({ length: 6 }, () => R4(0, 0, 0, 0)); export const bioU = { uA: { value: six() }, uB: { value: six() }, uBorder: { value: 1e6 }, uTime: timeU };
export function setBorder(a, b, x) { for (let i = 0; i < 6; i++) { bioU.uA.value[i].copy(a.rock[i]); bioU.uB.value[i].copy(b.rock[i]); } bioU.uBorder.value = x; }
const now = {};
export function setAir(a, b, k) {                    // light, mist and sky: part way (k) from one biome to the next
  const L = (u, n) => { if (u.value.lerpVectors) u.value.lerpVectors(a[n], b[n], k); else u.value = a[n] + (b[n] - a[n]) * k; }; for (const [u, n] of [['uLit', 'lit'], ['uShade', 'shade'], ['uLow', 'low'], ['uSky', 'sky'], ['uPull', 'pull'], ['uLeaf', 'leaf'], ['uStars', 'stars'], ['uGlow', 'glow'], ['uBlaze', 'blaze'], ['uSea', 'sea'], ['uSnow', 'snow'], ['uHeat', 'heat']]) L(regionU[u], n);
  L(mistU.uMist, 'mist'); L(mistU.uMistSun, 'sun'); L(mistU.uDense, 'dense'); for (const n of ['light', 'amb', 'env']) now[n] = a[n] + (b[n] - a[n]) * k; return now;
}
// how hot stone glows: dull red, then orange, then nearly white
const HOT = `vec3 hot(float h){ return vec3(1.15, .20, .02) * smoothstep(.0, .55, h) + vec3(.35, .42, .05) * smoothstep(.45, .95, h) + vec3(.1, .35, .30) * smoothstep(.85, 1.25, h); }`;
// hot air: far things shiver
const SHIVER = `uniform float uHeat, uTime; vec3 shiver(vec3 w, vec3 eye){ float d = distance(w, eye); float k = uHeat * smoothstep(22., 130., d) * .30; w.x += sin(w.y * 1.15 + uTime * 4.3 + w.z * .2) * k; w.z += sin(w.y * 1.6 - uTime * 5.1 + w.x * .2) * k; return w; }`;
const grey = new THREE.DataTexture(new Uint8Array([128, 128, 128, 255]), 1, 1); grey.needsUpdate = true;
export const detailU = { value: grey }, groundU = { value: grey };
// Rock. Its own picture holds the big light and shade. On top goes a close-up picture of stone (cracks, layers, grain) that is laid
// over the rock from whichever side it faces, and lit live by the sun. Without it, rock turns to blur when you fly close.
export function rockMaterial(map, cave = 0) {
  return new THREE.ShaderMaterial({
    uniforms: { ...mistU, ...regionU, ...bioU, map: { value: map }, detail: detailU, ground: groundU, uCave: { value: cave } },
    vertexShader: `${SHIVER} varying vec2 vUv; varying vec3 vW; varying vec3 vN;
    void main(){ vUv = uv; vN = normal; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); w.xyz = shiver(w.xyz, cameraPosition); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map, detail, ground; uniform float uCave, uGlow, uTime, uBorder; uniform vec3 uLit, uShade; uniform vec4 uA[6], uB[6]; varying vec2 vUv; varying vec3 vW; varying vec3 vN; ${MIST} ${HOT}
    void main(){
      vec3 c = texture2D(map, vUv).rgb; float far = distance(vW, cameraPosition), L0 = dot(c, vec3(.33)); vec3 n = normalize(vN);
      float side = smoothstep(-14., 14., vW.x - uBorder + sin(vW.y * .7) * 3. + sin(vW.z * .5 + vW.y * .3) * 4.);          // which biome does this bit of stone stand in?
      vec4 R = mix(uA[0], uB[0], side), K = mix(uA[1], uB[1], side), F = mix(uA[2], uB[2], side), G = mix(uA[3], uB[3], side), D = mix(uA[4], uB[4], side), U = mix(uA[5], uB[5], side);
      float inside = uCave * smoothstep(.42, .10, L0), teal = uCave * smoothstep(.02, .14, min(c.g, c.b) - c.r), moss = smoothstep(.015, .07, c.g - max(c.r, c.b));
      c = mix(c, vec3(L0), teal * .9);
      vec3 stone = mix(vec3(L0), c, R.w) * R.rgb; c = mix(stone, mix(K.rgb * (.25 + 1.7 * L0), c, D.w), moss);                        // the stone's own colour; moss stays only where it can live
      c = mix(c, sqrt(max(c, 0.)) * D.rgb, inside * .82);                                                                           // no black holes inside caves: your eyes get used to the dark
      vec3 dx = dFdx(vW), dy = dFdy(vW); float cover = smoothstep(.42, .70, n.y) * K.w, crack = 0., wide = 0.;
      if (far < 130.) {
        vec3 w = abs(n); vec3 T, B; vec2 q, gx, gy;
        if (w.y > .74) { T = vec3(1., 0., 0.); B = vec3(0., 0., 1.); q = vW.xz; gx = dx.xz; gy = dy.xz; }
        else if (w.x > w.z) { T = vec3(0., 0., 1.); B = vec3(0., 1., 0.); q = vW.zy; gx = dx.zy; gy = dy.zy; }
        else { T = vec3(1., 0., 0.); B = vec3(0., 1., 0.); q = vW.xy; gx = dx.xy; gy = dy.xy; }
        vec4 a = textureGrad(detail, q * .185, gx * .185, gy * .185), m = textureGrad(detail, q.yx * .047 + .37, gx.yx * .047, gy.yx * .047);
        float near = smoothstep(130., 30., far), fine = smoothstep(60., 14., far);
        cover = smoothstep(.40, .66, n.y + (m.b - .5) * .7 + (a.a - .8) * .35) * K.w; float soft = max(moss * D.w, cover);
        float band = sin(vW.y * 1.7 + (m.r - .5) * 7.) * .6 + sin(vW.y * 5.3 + (m.g - .5) * 6.) * .4; c *= 1. + F.w * (1. - cover) * band * vec3(.13, .19, .24);
        float ripple = sin((vW.x * .8 + vW.z * .45) * 8.5 + (m.r - .5) * 11. + sin(vW.z * .7) * 2.);
        c = mix(c, K.rgb * (.34 + 1.35 * sqrt(L0)) * (1. + .10 * ripple * fine * F.w), cover);
        vec2 d = ((a.rg - .5) * mix(1.25, .45, soft) + (m.gr - .5) * mix(1.0, .5, soft)) * near; vec3 k = normalize(n + T * d.x + B * d.y);
        float lit = smoothstep(.20, .52, L0), sun = (max(dot(k, uSun), 0.) + .22) / (max(dot(n, uSun), 0.) + .22), sky = 1. + .75 * (k.y - n.y) + .3 * dot(k - n, vec3(.3, .2, .8));
        float shade = clamp(mix(sky, sun, lit * .85), .42, 1.75), depth = mix(1., a.a * 1.32 * (m.a * .5 + .62), near * mix(.55, .30, soft));
        c *= shade * depth * mix(1., .62 + .76 * a.b, near * mix(.6, mix(1.2, .35, cover), soft)); c = mix(c, c * vec3(1.08, 1.0, .90), (m.b - .5) * 1.6 * near * (1. - cover));
        wide = smoothstep(.74, .46, m.a) * smoothstep(.40, .58, m.b + .10 * sin(vW.y * .23 + vW.x * .1)); crack = smoothstep(.72, .42, a.a) * fine * smoothstep(.44, .60, m.b);
        // ice: a cold shine, and blue light coming through the edges
        if (F.z > .01) { vec3 v = normalize(cameraPosition - vW); float ice = F.z * (1. - cover) * smoothstep(.75, .1, n.y) * (.45 + .55 * smoothstep(.45, .65, m.b)); float rim = pow(1. - max(dot(v, k), 0.), 3.); c = mix(c, vec3(.36, .60, .80) * (.35 + 1.3 * L0), ice * .55); c += ice * (vec3(.45, .70, .90) * rim * .45 + vec3(1.) * pow(max(dot(reflect(-v, k), uSun), 0.), 40.) * .55); }
      }
      float day = smoothstep(.16, .50, dot(c, vec3(.33))); c *= mix(mix(uShade, uLit, day), vec3(1.), inside * .5);
      float beat = .82 + .18 * sin(uTime * .9 + vW.x * .13 + vW.y * .21);
      c += U.rgb * (.18 + .82 * smoothstep(.25, -.75, n.y)) * (.30 + 1.1 * L0) * (1. - .6 * inside);                                  // light thrown up from what lies below
      c += G.rgb * inside * (.05 + .30 * smoothstep(.2, -.8, n.y) + .55 * teal) * mix(1., beat, F.y) * mix(.6, 1.15, F.y + uGlow * .4);          // and from inside the cave
      float low = mix(.12, 1., smoothstep(20., -16., vW.y + 9. * sin(vW.x * .11 + vW.z * .07)) * .85 + .15 * inside); wide *= low; crack *= low * smoothstep(.25, .6, low + wide); c *= 1. - .35 * F.x * smoothstep(.0, .5, wide);
      c += hot(max(wide * .95, crack * .60)) * F.x * beat * (1. - cover * .5) * smoothstep(300., 60., far);
      if (G.w > .01 && uCave > .5) {                                                                                                // a cave floor that runs with lava: darker than the sea below, so you can see where the island ends
        float floorK = smoothstep(.50, .72, n.y) * smoothstep(.56, .34, dot(texture2D(map, vUv, 4.5).rgb, vec3(.33))) * G.w; if (floorK > .01) { vec2 p = vW.xz * .055; vec2 fl = vec2(uTime * .012, sin(uTime * .05) * .03); vec4 g1 = texture2D(ground, p + fl), g2 = texture2D(ground, p * 2.7 - fl * 1.7 + .3); float h = g1.r * .62 + g2.r * .30; c = mix(c, vec3(.15, .125, .12) * (.35 + g2.g) + hot(h * beat), floorK); } }
      c = mix(c, .72 + .30 * (1. - exp(-(c - .72) * 3.)), step(.72, c));                                                                // bright stone levels off softly instead of burning out to white
      gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
}
// Things that stand on the rock: columns, basalt, ice, mushrooms. Every corner knows its colour, how much it glows and how icy it is
export function propMaterial() {
  return new THREE.ShaderMaterial({ side: THREE.DoubleSide, vertexColors: true, uniforms: { ...mistU, ...regionU, ...bioU, detail: detailU },
    vertexShader: `${SHIVER} varying vec3 vC, vW, vN; varying vec2 vG; void main(){ vC = color.rgb; vG = uv; vN = normalize(mat3(instanceMatrix) * normal); vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); w.xyz = shiver(w.xyz, cameraPosition); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D detail; uniform vec3 uLit, uShade; uniform float uGlow, uTime, uBorder; uniform vec4 uA[6], uB[6]; varying vec3 vC, vW, vN; varying vec2 vG; ${MIST}
    void main(){ float gap = distance(vW, cameraPosition); if (gap < 2.2) { vec2 f = floor(mod(gl_FragCoord.xy, 4.)); float dot4 = fract(f.x * .25 + f.y * .4375 + .03); if (smoothstep(.7, 2.2, gap) < dot4) discard; }          // melts away when you brush past it
      vec3 n = normalize(vN); if (!gl_FrontFacing) n = -n; float side = step(uBorder, vW.x); vec4 K = mix(uA[1], uB[1], side), U = mix(uA[5], uB[5], side), F = mix(uA[2], uB[2], side); vec3 v = normalize(cameraPosition - vW); float far = distance(vW, cameraPosition), stone = (1. - vG.y) * (1. - smoothstep(.02, .1, vG.x));
      vec3 w = abs(n); vec2 q = w.y > .7 ? vW.xz : w.x > w.z ? vW.zy : vW.xy; vec4 a = texture2D(detail, q * .31); float near = smoothstep(90., 15., far) * stone; vec3 T = w.x > w.z ? vec3(0., 0., 1.) : vec3(1., 0., 0.); vec3 k = normalize(n + (T * (a.r - .5) + (w.y > .7 ? vec3(0., 0., 1.) : vec3(0., 1., 0.)) * (a.g - .5)) * 1.1 * near);
      float s = max(dot(k, uSun), 0.); vec3 c = vC * (uLit * s * 1.15 + uShade * (.42 + .22 * k.y)); c *= mix(1., (.55 + .9 * a.b) * (a.a * .7 + .42), near);
      float cov = smoothstep(.55, .80, n.y + (a.b - .5) * .6) * K.w * stone; c = mix(c, K.rgb * (uLit * s * .95 + uShade * .42), cov * .92); c += vC * U.rgb * (.5 - .5 * n.y) * 1.6;
      float rim = pow(1. - max(dot(v, n), 0.), 2.5), gl = pow(max(dot(reflect(-v, n), uSun), 0.), 36.); c += vG.y * (vec3(.5, .72, .92) * rim * .5 + uLit * gl * .9);
      c += vC * vG.x * mix(.35, 1.9, uGlow) * (.85 + .15 * sin(uTime * 1.3 + vW.x)); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
}
// Leaves and grass: see-through pictures on cards, swaying a little
export function leafMaterial(map, sway = .05, dye = null) {
  return new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, map: { value: map }, uTime: timeU, uSway: { value: sway }, uDye: { value: dye || new THREE.Vector4(1, 1, 1, 0) } }, vertexColors: true,
    vertexShader: `uniform float uTime; uniform float uSway; varying vec2 vUv; varying vec3 vW; varying vec3 vC;
    void main(){ vUv = uv; vC = color.rgb; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); float k = uSway * abs(position.y); w.x += sin(uTime * 1.7 + w.x * .35 + w.z * .2) * k; w.z += cos(uTime * 1.3 + w.z * .4) * k * .6; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map; varying vec2 vUv; varying vec3 vW; varying vec3 vC; ${MIST}
    uniform vec3 uLeaf, uLit, uShade; uniform vec4 uDye; uniform float uSnow;
    void main(){ vec4 t = texture2D(map, vUv); vec2 g = fwidth(vUv) * 1024.; float a = t.a * (1. + .22 * max(0., log2(max(g.x, g.y)))); if (a < .42) discard; vec3 c = t.rgb * vC * mix(uLeaf, vec3(1.), uDye.w) * uDye.rgb * 1.18; c = mix(c, vec3(.88, .94, 1.) * (.35 + 1.1 * vC.g), uSnow * smoothstep(.30, .62, vC.g) * step(.05, t.g - t.r)); c *= mix(uShade, uLit, smoothstep(.12, .42, c.g)); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
}
// Gas: a round cloud of drifting glowing seeds, drawn on one card that always faces you
export function puffMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.NormalBlending, uniforms: { uTime: timeU, uSize: { value: 2.6 }, uSeed: { value: 0 }, uFade: { value: 1 }, uCool: { value: 0 } },
    vertexShader: `uniform float uSize; varying vec2 vP; void main(){ vP = position.xy * 2.; vec4 c = viewMatrix * modelMatrix * vec4(0., 0., 0., 1.); c.xy += position.xy * uSize * 1.6; gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform float uTime, uSeed, uFade, uCool; varying vec2 vP; float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1)) + uSeed) * 43758.5); }
    void main(){ float r = length(vP); if (r > 1.) discard; float a = 0.; vec3 c = vec3(0.);
      for (int l = 0; l < 2; l++) { float z = 3.5 + float(l) * 2.5; float t = uTime * (.25 + .12 * float(l)) + uSeed; vec2 q = mat2(cos(t), -sin(t), sin(t), cos(t)) * vP * z; vec2 i = floor(q), f = fract(q) - .5; vec2 o = vec2(h(i), h(i + 7.)) - .5; float d = length(f - o * .6); float s = smoothstep(.17, .02, d) * step(.35, h(i + 3.)); s *= .6 + .4 * sin(uTime * 3. + h(i) * 20.); a += s; }
      float core = pow(1. - r, 2.2) * .62; a = min(1., a * smoothstep(1., .55, r)); c = mix(vec3(1., .62, .16), vec3(1., .93, .62), min(1., a + core)); c = mix(c, mix(vec3(.35, .72, 1.), vec3(.92, .98, 1.), min(1., a + core)), uCool); gl_FragColor = vec4(c, min(1., a * .95 + core * (1. + .35 * uCool)) * uFade); }` });
}
export function skyMaterial(map) {
  return new THREE.ShaderMaterial({
    side: THREE.BackSide, depthWrite: false, depthTest: true, uniforms: { ...mistU, ...regionU, map: { value: map }, ground: groundU, uTime: timeU },
    vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * mat4(mat3(viewMatrix)) * vec4(position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `varying vec3 vD; uniform sampler2D map; uniform vec3 uSky; uniform float uPull, uStars, uTime, uBlaze; uniform vec3 uSea; uniform sampler2D ground; ${MIST} ${HOT}
    float h3(vec3 p){ return fract(sin(dot(p, vec3(41.3, 289.1, 97.7))) * 43758.5); }
    void main(){ vec3 d = normalize(vD); float u = atan(d.z, d.x) / 6.2831853 + .5; float v = asin(clamp(d.y, -1., 1.)) / 3.14159265 + .5;
      vec3 c = textureGrad(map, vec2(u, v), vec2(0.), vec2(0.)).rgb; float lum = dot(c, vec3(.30, .55, .15)); float white = smoothstep(.45, .80, lum); c = mix(c, uSky * (.30 + .85 * lum), uPull); c = mix(c, c * c * (3. - 2. * c), .25); if (uStars > .01 && d.y > .02) { vec3 q = d * 210.; vec3 i = floor(q); float s = h3(i); vec3 f = fract(q) - .5; c += uStars * (1. - white) * smoothstep(.16, .0, length(f)) * step(.9965, s) * (.6 + .4 * sin(uTime * 2. + s * 900.)) * smoothstep(.02, .3, d.y); }
      if (d.y < 0.) { float k = smoothstep(0., -.35, d.y); c = mix(c, pow(c, vec3(1.9)) * vec3(.96, 1., 1.06), .75 * k); }
      c = mix(c, mix(vec3(1., .90, .70), vec3(.90, .74, .50), smoothstep(.0, .75, d.y)) * (.92 + .16 * lum), uBlaze * mix(.86, .62, smoothstep(.1, .8, d.y)) * step(0., d.y)); c += uSea.y * vec3(.62, .13, .02) * pow(1. - clamp(d.y, 0., 1.), 7.) * (.55 + .9 * lum) * step(0., d.y);
      float mu = max(dot(d, uSun), 0.); c += uBlaze * (vec3(.30, .20, .08) * pow(mu, 4.) + vec3(.7, .6, .42) * pow(mu, 40.) + vec3(2.) * pow(mu, 900.));
      if (d.y < -.012 && uSea.x < .99) {
        float t = (-118. - cameraPosition.y) / d.y; vec2 p = cameraPosition.xz + d.xz * t; float gone = 1. - exp(-pow(t * .0021, 1.6)); vec3 s = vec3(0.);
        if (uSea.y > .01) { vec2 fl = vec2(uTime * .0035, uTime * .002); vec4 g1 = texture2D(ground, p * .0052 + fl), g2 = texture2D(ground, p * .019 - fl * 1.6), g3 = texture2D(ground, p * .0011 + .2); float h = g1.r * 1.0 + g2.r * .42 * (.4 + g1.r) + g3.r * .30; s += uSea.y * (vec3(.085, .05, .045) * (.35 + g2.g) + hot(h * (.92 + .10 * sin(uTime * .7 + p.x * .02)))); }
        if (uSea.z > .01) { float g = texture2D(ground, p * .0026).b * .72 + texture2D(ground, p * .011 + .4).b * .28; s += uSea.z * mix(vec3(.60, .38, .22), vec3(1.0, .82, .56), g); }
        c = mix(c, mix(s / max(.001, uSea.y + uSea.z), uLow, gone), (uSea.y + uSea.z)); }
      vec3 air = mix(uMist, uLow, .6);
      c = mix(air, c, smoothstep(.0, d.y > 0. ? .07 : .03, abs(d.y))); gl_FragColor = vec4(c, 1.); }` });
}
// The rope: a tube that hangs a little when it is slack
export function ropeMesh() {
  const n = 20, s = 6, P = [], I = []; for (let i = 0; i <= n; i++) for (let j = 0; j < s; j++) P.push(i / n, j / s * Math.PI * 2, 0);
  for (let i = 0; i < n; i++) for (let j = 0; j < s; j++) { const a = i * s + j, b = i * s + (j + 1) % s; I.push(a, a + s, b, b, a + s, b + s); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I);
  const m = new THREE.ShaderMaterial({
    side: THREE.DoubleSide, uniforms: { ...mistU, uSea: regionU.uSea, a: { value: new THREE.Vector3() }, b: { value: new THREE.Vector3() }, sag: { value: 0 }, hum: { value: 0 }, uTime: timeU, thick: { value: .0065 } },
    vertexShader: `uniform vec3 a, b; uniform float sag, hum, thick, uTime; varying vec3 vW; varying vec3 vN; varying float vT; varying float vA;
    vec3 at(float t){ vec3 p = mix(a, b, t); float k = 4. * t * (1. - t); p.y -= sag * k; vec3 d = normalize(b - a); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); p += s * sin(uTime * 70. + t * 22.) * hum * k; return p; }
    void main(){ float t = position.x; vec3 p = at(t); vec3 d = normalize(at(t + .01) - at(t - .01)); vec3 s = normalize(cross(d, vec3(.13, 1., .07))); vec3 u = cross(s, d); vec3 n = s * cos(position.y) + u * sin(position.y);
      float far = distance(p, cameraPosition); p += n * max(thick, far * .0009); vW = p; vN = n; vT = t * distance(a, b); vA = position.y; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`,
    fragmentShader: `varying vec3 vW; varying vec3 vN; varying float vT; varying float vA; uniform vec3 uSea; ${MIST}
    void main(){ float fine = smoothstep(.30, .02, fwidth(vT * 34.)); float s1 = sin(vT * 210. + vA * 3.), s2 = sin(vT * 210. - vA * 3.); float weave = mix(.82, .58 + .42 * max(smoothstep(-.3, .6, s1), smoothstep(-.3, .6, s2) * .8), fine);
      float l = (.50 + .62 * max(dot(normalize(vN), uSun), 0.) + .15 * normalize(vN).y) * weave; vec3 c = mix(vec3(.80, .27, .03), vec3(1., .62, .14), clamp(l, 0., 1.)) * (l * 1.25 + .08); c = mix(c, vec3(.74, .90, 1.) * (l * .95 + .22), uSea.y); gl_FragColor = vec4(mist(c, vW, cameraPosition), 1.); }` });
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
    fragmentShader: `uniform sampler2D map; uniform vec3 uSun; varying vec2 vUv; varying vec3 vN; void main(){ vec4 t = texture2D(map, vUv); ${ring ? 'float l = .85; float a = t.a * .55;' : 'float l = smoothstep(-.12, .75, dot(normalize(vN), uSun)); float a = smoothstep(-.02, .5, l) * .80;'} vec3 k = mix(vec3(dot(t.rgb, vec3(.33))), t.rgb, .45); gl_FragColor = vec4(mix(vec3(.40, .53, .74), k * .92, .46) * (.45 + .62 * l), a * .86); }` });
}
// Falling water: streaks that run down a ribbon and turn to mist at the end
export function waterMaterial(kind = 0) {          // 0 water, 1 lava, 2 sand
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, uTime: timeU, uKind: { value: kind } },
    vertexShader: `uniform float uTime; varying vec2 vUv; varying vec3 vW; varying float vS; void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); float d = 1. - uv.y; vS = fract(instanceMatrix[3].x * .173); w.xz += vec2(sin(uTime * 1.1 + d * 5. + vS * 9.), cos(uTime * .9 + d * 4.)) * d * d * .5; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uTime, uKind; uniform vec3 uLit; varying vec2 vUv; varying vec3 vW; varying float vS; ${MIST} ${HOT}
    float h(vec2 p){ return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5); } float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h(i), h(i + vec2(1., 0.)), f.x), mix(h(i + vec2(0., 1.)), h(i + 1.), f.x), f.y); }
    void main(){ float d = 1. - vUv.y; float run = uTime * (uKind == 1. ? .28 : uKind == 2. ? 1.1 : 1.5) + vS * 20.; float a = n(vec2(vUv.x * 11. + vS * 50., sqrt(d + .02) * 11. - run)); float b = n(vec2(vUv.x * 26. + 9., sqrt(d + .02) * 17. - run * 1.35)); float k = a * .62 + b * .48;
      float edge = smoothstep(0., .22 + .2 * d, vUv.x) * smoothstep(1., .78 - .2 * d, vUv.x); float al = smoothstep(.34, .78, k) * edge * smoothstep(0., .02, d) * smoothstep(1., .45, d); vec3 c = mix(vec3(.62, .76, .88), vec3(.98, 1., 1.), k * 1.15) * (uLit * .8 + .2);
      if (uKind == 1.) { float h = smoothstep(.25, .85, k) + .25 - d * .25; c = mix(vec3(.10, .05, .04), hot(h), smoothstep(.1, .35, h)); al = edge * smoothstep(1., .82, d) * smoothstep(.16, .34, k); }
      if (uKind == 2.) { c = mix(vec3(.72, .50, .28), vec3(1., .84, .58), k * 1.2) * uLit; al *= .85; }
      gl_FragColor = vec4(mist(c, vW, cameraPosition), al * .92); }` });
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

// Things that glow by themselves: small lights in the grass and caves. Strongest at night
export function glowMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { uTime: timeU, uGlow: regionU.uGlow }, vertexShader: `uniform float uTime; varying vec2 vP; varying float vS; void main(){ vP = position.xy * 2.; vec4 c = modelMatrix * instanceMatrix * vec4(0., 0., 0., 1.); vS = fract(c.x * 1.37 + c.z * 2.11); c.y += .25 + .35 * sin(uTime * .7 + vS * 20.) + vS * .8; c.x += .4 * sin(uTime * .5 + vS * 31.); c = viewMatrix * c; c.xy += position.xy * (.34 + .55 * vS); gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform float uGlow, uTime; varying vec2 vP; varying float vS; void main(){ float r = length(vP); if (r > 1.) discard; float a = pow(1. - r, 3.) + smoothstep(.16, .05, r); vec3 c = mix(vec3(.25, .95, .85), vec3(.55, .60, 1.), step(.6, vS)); gl_FragColor = vec4(c * a * uGlow * 1.5 * (.65 + .35 * sin(uTime * 1.6 + vS * 40.)), 1.); }` });
}

// Specks in the air: blown sand, rising embers, snow, fireflies. They fill a box round your head and wrap, so there are always enough
export function moteMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.CustomBlending, blendEquation: THREE.AddEquation, blendSrc: THREE.OneFactor, blendDst: THREE.OneMinusSrcAlphaFactor, uniforms: { uTime: timeU, vel: { value: new THREE.Vector3() }, col: { value: new THREE.Vector4() }, size: { value: .05 }, streak: { value: 1 }, amount: { value: 0 } },
    vertexShader: `attribute vec4 seed; uniform float uTime, size, streak; uniform vec3 vel; varying vec2 vP; varying float vA; void main(){ vP = position.xy * 2.; vec3 b = vec3(34., 22., 34.); vec3 wob = vec3(sin(uTime * 1.3 + seed.w * 40.), sin(uTime * 1.1 + seed.w * 70.), cos(uTime * .9 + seed.w * 50.)) * .5; vec3 p = mod(seed.xyz * b + vel * (.6 + .8 * seed.w) * uTime + wob - cameraPosition, b) - b * .5 + cameraPosition; vec4 c = viewMatrix * vec4(p, 1.); float d = -c.z; vA = smoothstep(17., 9., length(p - cameraPosition)) * smoothstep(.4, 1.6, d); float s = size * (.5 + seed.w); c.xy += position.xy * vec2(s * streak, s); gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform vec4 col; uniform float amount; varying vec2 vP; varying float vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA * amount; gl_FragColor = vec4(col.rgb * a * mix(1.6, col.a, step(.01, col.a)), a * col.a); }` });
}
// Shafts of light falling into a cave through holes in its roof
export function shaftMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { uTime: timeU, uBlaze: regionU.uBlaze }, vertexShader: `varying vec2 vUv; varying vec3 vW; void main(){ vUv = uv; vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform float uTime, uBlaze; varying vec2 vUv; varying vec3 vW; void main(){ float x = abs(vUv.x * 2. - 1.); float a = pow(1. - x, 1.6) * smoothstep(0., .25, vUv.y) * smoothstep(1., .9, vUv.y) * (.8 + .2 * sin(uTime * .6 + vW.x)) * (.75 + .25 * sin(vUv.x * 30. + uTime * .2)); gl_FragColor = vec4(vec3(1., .74, .40) * a * .34 * uBlaze, 1.); }` });
}
