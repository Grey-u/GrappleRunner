// skin.js - how rock, plants, grass, falling water and steel are drawn. Everything here is made to be cheap enough for a Quest 2.
//
// HOW TO READ IT (beginner notes)
// - Each block between backticks is GLSL: a tiny program for the graphics chip. "vertexShader" runs once per corner, "fragmentShader" once per dot.
//   There are a hundred times more dots than corners, so anything that can be worked out per corner is (mist, leaf light).
// - Rock: every rock has its own two pictures (made by prepare/bake3.py). _c is the colour with sun and shade in it. _n says which way each bit
//   faces, so wet or icy or sunlit stone can glint as you move your head. That glint is what makes it look solid in a headset.
// - Close up, a second picture of broken stone (made by prepare/stone.py) is laid on top. It jumps to a new spot every few metres, so it never repeats.
//   uClose is how near you must be to see it. The game lowers it when the headset is struggling.
import * as THREE from 'three';
import { mistU, regionU, bioU, timeU, groundU, stoneU, closeU, REGIONS, HOT, SHIVER } from './look.js';
const V4 = (a, b, c, d) => new THREE.Vector4(a, b, c, d);
// mist, worked out per corner: rgb = air to add, a = how much of the thing itself is left
export const AIR = `uniform vec3 uMist, uMistSun, uLow, uSun; uniform float uDense;
vec4 air(vec3 w, vec3 eye){ vec3 v = w - eye; float d = length(v); float f = (1. - exp(-pow(d * uDense, 1.5))) * .9; float low = smoothstep(-30., -84., w.y) * smoothstep(8., 60., d); vec3 a = mix(uMist, uMistSun, pow(max(dot(v / max(d, .001), uSun), 0.), 6.)); return vec4(a * f * (1. - low) + uLow * low, (1. - f) * (1. - low)); }`;
/* ------------------------------------------------ rock. bio = which biome (caves can stand in two at once: then the border is drawn through them) */
export function rockMaterial(c, n, bio, { far = false, cave = false } = {}) {
  const defines = {}; if (far) defines.FAR = 1; if (cave) defines.CAVE = 1; defines.NEAR = cave ? '1.' : '.62';
  return new THREE.ShaderMaterial({ defines, uniforms: { ...mistU, ...regionU, uTime: timeU, map: c, nmap: n, chips: stoneU, uClose: closeU, ground: groundU, ...(cave ? { uA: bioU.uA, uB: bioU.uB, uBorder: bioU.uBorder } : { uR: { value: REGIONS[bio].rock } }) },
    vertexShader: `${SHIVER} ${AIR} varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig;
    void main(){ vUv = uv; vN = normal; vBig = clamp(length(instanceMatrix[0].xyz), 1., 4.); vec4 w = modelMatrix * instanceMatrix * vec4(position, 1.); if (uHeat > 0.) w.xyz = shiver(w.xyz, cameraPosition); vW = w.xyz; vF = air(vW, cameraPosition); gl_Position = projectionMatrix * viewMatrix * w; }`,
    fragmentShader: `uniform sampler2D map, nmap, chips, ground; uniform float uGlow, uTime, uClose; uniform vec3 uLit, uShade, uSun, uMist; varying vec2 vUv; varying vec3 vW, vN; varying vec4 vF; varying float vBig; ${HOT}
    #ifdef CAVE
      uniform vec4 uA[6], uB[6]; uniform float uBorder;
    #else
      uniform vec4 uR[6];
    #endif
    void main(){
      vec4 A = texture2D(map, vUv); vec3 c = A.rgb; float L0 = dot(c, vec3(.33));
      #ifdef FAR
        vec3 k = normalize(vN); float hi = .6;
      #else
        vec4 B = texture2D(nmap, vUv); vec3 k = normalize(B.rgb * 2. - 1.); float hi = B.a;
      #endif
      vec3 eye = cameraPosition - vW; float far = length(eye); vec3 v = eye / far;
      vec3 Wx = dFdx(vW), Wy = dFdy(vW);
      #ifdef CAVE
        float side = smoothstep(-14., 14., vW.x - uBorder + sin(vW.y * .7) * 3. + sin(vW.z * .5 + vW.y * .3) * 4.);          // which biome does this bit of stone stand in?
        vec4 R = mix(uA[0], uB[0], side), K = mix(uA[1], uB[1], side), F = mix(uA[2], uB[2], side), G = mix(uA[3], uB[3], side), D = mix(uA[4], uB[4], side), U = mix(uA[5], uB[5], side);
        float inside = smoothstep(.42, .10, L0), teal = smoothstep(.02, .14, min(c.g, c.b) - c.r); c = mix(c, vec3(L0), teal * .9);
      #else
        vec4 R = uR[0], K = uR[1], F = uR[2], G = uR[3], D = uR[4], U = uR[5]; const float inside = 0., teal = 0.;
      #endif
      float moss = smoothstep(.02, .09, c.g - max(c.r, c.b)); vec3 stone = mix(vec3(L0), c, R.w) * R.rgb; c = mix(stone, mix(K.rgb * (.25 + 1.7 * L0), c, D.w), moss);          // the stone's own colour; moss stays only where it can live
      #ifdef FAR
        float near = vBig > 1.3 ? 300. : 0.;          // far away only the giants need it
      #else
        float near = uClose * NEAR * vBig;
      #endif
        if (far < near) {          // close up: broken stone laid over the sculpted shape, from whichever side faces it best
          vec3 a = abs(vN); a.x += (hi - .5) * .14; vec2 q, qx, qy; vec3 T = vec3(1., 0., 0.), U2 = vec3(0., 1., 0.); if (a.y > max(a.x, a.z)) { q = vW.xz; qx = Wx.xz; qy = Wy.xz; U2 = vec3(0., 0., 1.); } else if (a.x > a.z) { q = vW.zy; qx = Wx.zy; qy = Wy.zy; T = vec3(0., 0., 1.); } else { q = vW.xy; qx = Wx.xy; qy = Wy.xy; }
          float fit = .112 / vBig; q *= fit; qx *= fit; qy *= fit; vec3 o = vW / vBig; float t = 9. + 1.9 * (sin(o.x * .31 + o.z * .17) + sin(o.y * .37 - o.z * .29 + 1.3) + sin(o.z * .23 + o.x * .13 + 4.)), i = floor(t), fr = t - i; vec2 o0 = fract(i * vec2(.731, .427)), o1 = fract((i + 1.) * vec2(.731, .427));          // the picture jumps to another spot every few metres, so it never repeats
          vec4 s; if (fr < .32) s = textureGrad(chips, q + o0, qx, qy); else if (fr > .68) s = textureGrad(chips, q + o1, qx, qy); else { vec4 s0 = textureGrad(chips, q + o0, qx, qy), s1 = textureGrad(chips, q + o1, qx, qy); s = mix(s0, s1, smoothstep(.40, .60, fr + (s1.a - s0.a) * .22)); }
          float worn = sin(o.x * .83 + sin(o.y * .61) * 2.) * sin(o.z * .71 + sin(o.x * .47) * 2.) * sin(o.y * .93 + 1.) + (s.b - .53) * 1.6, m = smoothstep(near, near * .5, far) * mix(.34, 1., smoothstep(-.28, .22, worn)); vec3 k0 = k;          // some of it is broken, some of it is worn smooth
          k = normalize(k + (T * (s.r - .5) + U2 * (s.g - .5)) * 2.1 * m);
          c *= mix(1., (.40 + 1.1 * s.a) * (.70 + .56 * s.b), m * .9); c *= clamp((.60 + .75 * max(dot(k, uSun), 0.) + .12 * k.y) / (.60 + .75 * max(dot(k0, uSun), 0.) + .12 * k0.y), .55, 1.6); hi = mix(hi, hi * .6 + s.a * .4, m); }
      #ifdef CAVE
        c = mix(c, sqrt(max(c, 0.)) * D.rgb, inside * .74); float relief = .50 + .62 * max(dot(k, v), 0.) + .22 * k.y; c *= mix(1., relief * mix(.62, 1.22, smoothstep(.25, .75, hi)) * (1. - .45 * A.a), inside);          // no black holes inside caves: your eyes get used to the dark. Bumps catch the light from where you look
      #endif
      float cover = smoothstep(.38, .70, k.y + (.55 - hi) * .55) * K.w;          // sand, ash and snow gather on ledges and in hollows
      if (F.w > .01) c *= 1. + F.w * (1. - cover) * (sin(vW.y * 1.7 + L0 * 5.) * .6 + sin(vW.y * 5.3 + hi * 4.) * .4) * vec3(.10, .15, .19);
      c = mix(c, K.rgb * (.34 + 1.35 * sqrt(L0)), cover);
      float day = smoothstep(.16, .50, dot(c, vec3(.33))), lit = smoothstep(.20, .50, L0); c *= mix(mix(uShade, uLit, day), vec3(1.), inside * .5);
      // the glint: sun off the edges, sky off the slopes that turn away from you
      float gl = pow(max(dot(normalize(v + uSun), k), 0.), mix(14., 46., F.z)) * lit * mix(.20, .55, F.z), rim = pow(1. - max(dot(v, k), 0.), 4.); c += uLit * gl * (1. - .5 * cover) + uMist * rim * (.05 + .22 * L0) * (1. - .7 * inside);
      if (F.z > .01) { float ice = F.z * (1. - cover) * smoothstep(.75, .1, k.y); c = mix(c, vec3(.36, .60, .80) * (.35 + 1.3 * L0), ice * .45) + ice * vec3(.45, .70, .90) * rim * .6; }
      float beat = .82 + .18 * sin(uTime * .9 + vW.x * .13 + vW.y * .21); c += U.rgb * (.18 + .82 * smoothstep(.25, -.75, k.y)) * (.30 + 1.1 * L0) * (1. - .6 * inside);          // light thrown up from what lies below
      #ifdef CAVE
        c += G.rgb * inside * (.03 + .22 * smoothstep(.2, -.8, k.y) * mix(.5, 1.3, hi) + .45 * teal) * mix(1., beat, F.y) * mix(.6, 1.15, F.y + uGlow * .4);
      #endif
      if (F.x > .01) {          // lava shows in the deepest cracks, most of it low down
        float low = mix(.10, 1., smoothstep(22., -16., vW.y + 9. * sin(vW.x * .11 + vW.z * .07)) * .85 + .15 * inside), h = smoothstep(.22, .9, A.a) * low + smoothstep(.42, .12, hi) * low * .5;
        c *= 1. - .35 * F.x * smoothstep(.0, .5, h); c += hot(h) * F.x * beat * (1. - cover * .4) * smoothstep(300., 60., far); }
      #ifdef CAVE
      if (G.w > .01) { float floorK = smoothstep(.50, .72, vN.y) * smoothstep(.56, .34, dot(texture2D(map, vUv, 4.5).rgb, vec3(.33))) * G.w;          // a cave floor that runs with lava: darker than the sea below, so you can see where the island ends
        if (floorK > .01) { vec2 p = vW.xz * .055; vec2 fl = vec2(uTime * .012, sin(uTime * .05) * .03); vec4 g1 = texture2D(ground, p + fl), g2 = texture2D(ground, p * 2.7 - fl * 1.7 + .3); float h = g1.r * .62 + g2.r * .30; c = mix(c, vec3(.15, .125, .12) * (.35 + g2.g) + hot(h * beat), floorK); } }
      #endif
      c = mix(c, .72 + .30 * (1. - exp(-(c - .72) * 3.)), step(.72, c));          // bright stone levels off softly instead of burning out to white
      gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }` });
}
/* ------------------------------------------------ plants. leaf = the picture has holes in it. Light is worked out per corner, so a crown has a bright side, a dark side and a dark heart */
// Two numbers ride along inside each plant's matrix: element 3 = how far away you can still see it, element 7 = which biome it stands in.
export function plantMaterial(map, { leaf = false, sway = 1, card = false } = {}) {
  const defines = {}; if (leaf) defines.LEAF = 1; if (card) defines.CARD = 1;
  return new THREE.ShaderMaterial({ defines, side: THREE.DoubleSide, vertexColors: true, uniforms: { ...mistU, ...regionU, uTime: timeU, map, uSway: { value: sway }, uDark: { value: REGIONS.map(r => r.rock[5]) } },
    vertexShader: `${SHIVER} ${AIR} uniform float uSway, uGlow; uniform vec3 uLit, uShade; uniform vec4 uDark[6]; varying vec2 vUv; varying vec3 vL, vG; varying vec4 vF;
    #ifdef HOLES
      attribute vec4 holeA; attribute vec3 holeB;
    #endif
    void main(){ vUv = uv; float seen = instanceMatrix[0][3]; int b = int(instanceMatrix[1][3] + .5); mat3 M = mat3(instanceMatrix); vec3 o = instanceMatrix[3].xyz, toO = o - cameraPosition; float d0 = length(toO);
      vec3 p = M * position * (1. - smoothstep(seen * .86, seen, d0)), N = normalize(M * normal);          // it grows as you come closer, instead of popping up
      float h = max(p.y, 0.); p.x += sin(uTime * 1.1 + o.x * .3 + o.z * .2) * .0022 * h * h * uSway; p.z += cos(uTime * .8 + o.z * .3) * .0016 * h * h * uSway;
      #ifdef LEAF
        p += vec3(sin(uTime * 4.3 + p.x * 2. + o.z), sin(uTime * 3.7 + p.z * 2.), cos(uTime * 4. + p.y * 2.)) * .018 * uSway;
      #endif
      vec3 w = o + p; if (uHeat > 0.) w = shiver(w, cameraPosition);
      #ifdef LEAF
        float s = dot(N, uSun) * .5 + .5; vec3 L = uLit * (s * s * 1.45 + .25 * pow(max(dot(normalize(w - cameraPosition), uSun), 0.), 4.)) + uShade * (.50 + .14 * N.y); vL = mix(color.rgb, vec3(1.), .26) * L * 1.35;
      #else
        vec3 L = uLit * max(dot(N, uSun), 0.) * 1.15 + uShade * (.52 + .20 * N.y); vL = mix(color.rgb, vec3(1.), .18) * (L + uDark[b].rgb * max(-N.y + .15, 0.) * .9) * 1.15;
      #endif
      #ifdef CARD
        vL = uLit * 1.15 + uShade * .70;
      #endif
      vG = color.a * (.10 + 1.7 * uGlow) * vec3(.34, .72, 1.) * (.85 + .15 * sin(uTime * 1.2 + o.x)); vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.);
      #ifdef HOLES
        if (holeA.w > 0.) { vec3 ab = holeB - holeA.xyz; float t = clamp(dot(w - holeA.xyz, ab) / max(dot(ab, ab), .0001), 0., 1.); if (distance(w, holeA.xyz + ab * t) < holeA.w) gl_Position = vec4(0. / 0.); }          // the hole you tore through the crown
      #endif
    }`,
    fragmentShader: `uniform sampler2D map; uniform float uGlow; varying vec2 vUv; varying vec3 vL, vG; varying vec4 vF;
    void main(){ vec4 t = texture2D(map, vUv);
      #ifdef LEAF
        if (t.a < .36) discard;
      #endif
      vec3 c = t.rgb * vL + vG * (.25 + dot(t.rgb, vec3(.45)));
      #ifdef CARD
        float pale = smoothstep(.30, .80, dot(t.rgb, vec3(.33))); c *= mix(1.25, .46, pale);          // far trees: leaves a little lighter, pale bark much darker, so they match the near ones
      #endif
      c = mix(c, .66 + .30 * (1. - exp(-(c - .66) * 3.)), step(.66, c)); gl_FragColor = vec4(c * vF.a + vF.rgb, 1.); }` });
}
/* ------------------------------------------------ grass: real blades, no see-through pictures. One colour set per biome: root, tip, seed heads */
const GRASS = [[V4(.13, .19, .06, 1), V4(.52, .60, .22, 1), V4(.78, .50, .56, 1)], [V4(.34, .25, .13, 1), V4(.86, .70, .40, 1), V4(.98, .88, .66, 1)], [V4(.10, .09, .09, 1), V4(.30, .24, .22, 1), V4(.6, .2, .1, 1)], [V4(.5, .55, .6, 1), V4(.8, .88, .95, 1), V4(1, 1, 1, 1)], [V4(.06, .13, .05, 1), V4(.30, .50, .17, 1), V4(.62, .72, .36, 1)], [V4(.03, .07, .09, 1), V4(.13, .34, .36, 1), V4(.30, .75, .80, 1)]];
export function grassGeometry(blades, wide, tall, plume, seed) {          // a round patch of bent blades, each 3 triangles
  const P = [], H = [], I = []; let s = seed; const r = () => (s = (s * 16807) % 2147483647) / 2147483647;
  for (let i = 0; i < blades; i++) { const a = r() * 6.283, q = Math.sqrt(r()) * .62, x = Math.cos(a) * q, z = Math.sin(a) * q, f = r() * 6.283, h = tall * (.55 + r() * .6) * (1 - q * .35), w = wide * (.7 + r() * .6), bend = .25 + r() * .5, dx = Math.cos(f), dz = Math.sin(f), n = P.length / 3, pl = r() < plume ? 1 : 0;
    for (const [t, ww] of [[0, 1], [.5, pl ? .35 : .8]]) { const b = bend * t * t * h; P.push(x + dx * b - dz * w * ww, h * t, z + dz * b + dx * w * ww, x + dx * b + dz * w * ww, h * t, z + dz * b - dx * w * ww); H.push(t, pl, t, pl); } P.push(x + dx * bend * h, h * .96, z + dz * bend * h); H.push(1, pl); I.push(n, n + 1, n + 2, n + 1, n + 3, n + 2, n + 2, n + 3, n + 4);
    if (pl) { const m = P.length / 3, bx = x + dx * bend * h * .8, bz = z + dz * bend * h * .8; P.push(bx - dz * w * .95, h * .92, bz + dx * w * .95, bx + dz * w * .95, h * .92, bz - dx * w * .95, bx + dx * .10, h * 1.28, bz + dz * .10, bx, h * .66, bz); H.push(1, 2, 1, 2, 1, 2, 1, 2); I.push(m, m + 1, m + 2, m, m + 3, m + 1); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('blade', new THREE.Float32BufferAttribute(H, 2)); g.setIndex(I); return g;
}
export function grassMaterial() {
  return new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, uTime: timeU, uC: { value: GRASS.flat() }, uYou: { value: new THREE.Vector3() } },
    vertexShader: `${AIR} uniform float uTime, uGlow; uniform vec3 uLit, uShade, uYou; uniform vec4 uC[18]; attribute vec2 blade; varying vec3 vC; varying vec4 vF;
    void main(){ float seen = instanceMatrix[0][3]; int b = int(instanceMatrix[1][3] + .5) * 3; vec3 o = instanceMatrix[3].xyz; float d0 = distance(o, cameraPosition); vec3 p = mat3(instanceMatrix) * position * (1. - smoothstep(seen * .8, seen, d0)), w = o + p; float t = blade.x, k = t * t;
      float gust = sin(uTime * 1.5 + w.x * .22 + w.z * .13) * .5 + sin(uTime * 2.7 + w.x * .6) * .25 + .35; w.x += gust * .16 * k; w.z += cos(uTime * 1.9 + w.z * .5) * .06 * k;
      vec3 away = w - uYou; float near = smoothstep(1.6, .2, length(away)); w.xz += normalize(away.xz + .001) * near * .5 * k; w.y -= near * .25 * k;          // it bends out of your way
      float v = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5); vec3 c = mix(uC[b].rgb, uC[b + 1].rgb, t * (.75 + .5 * v)); c = mix(c, uC[b + 2].rgb, step(1.5, blade.y) * (.6 + .4 * v)); c *= mix(vec3(1.08, 1., .86), vec3(.90, 1.02, 1.05), v);
      vC = c * (uLit * (.50 + .35 * t) + uShade * (.30 + .12 * t)) * (.82 + .36 * gust * t) + c * uGlow * step(1.5, blade.y) * .9; vF = air(w, cameraPosition); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `varying vec3 vC; varying vec4 vF; void main(){ gl_FragColor = vec4(vC * vF.a + vF.rgb, 1.); }` });
}
/* ------------------------------------------------ things that pour. kind: 0 water, 1 lava, 2 sand */
// The sheet leaves the edge sideways and bends down, like real water. Every drop is timed: T is how many seconds it has been falling.
export function fallGeometry(layers) {
  const P = [], U = [], I = [], X = 6, Y = 20; for (let l = 0; l < layers; l++) for (let j = 0; j <= Y; j++) for (let i = 0; i <= X; i++) { P.push(i / X - .5, -Math.pow(j / Y, 1.5), l); U.push(i / X, Math.pow(j / Y, 1.5)); if (i < X && j < Y) { const a = l * (X + 1) * (Y + 1) + j * (X + 1) + i; I.push(a, a + X + 1, a + 1, a + 1, a + X + 1, a + X + 2); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); return g;
}
export function fallMaterial(map, kind) {
  return new THREE.ShaderMaterial({ defines: { KIND: kind }, transparent: true, depthWrite: kind === 1, side: THREE.DoubleSide, uniforms: { ...mistU, ...regionU, uTime: timeU, map },
    vertexShader: `${AIR} uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay, vEdge, vNear; void main(){ vec3 sx = instanceMatrix[0].xyz, sy = instanceMatrix[1].xyz, sz = instanceMatrix[2].xyz, o = instanceMatrix[3].xyz; float W = length(sx), L = length(sy), l = position.z, d = uv.y * L, seed = fract(sin(dot(o.xz, vec2(12.9, 78.2))) * 437.5);
      #if KIND == 1
        float out_ = .35 * sqrt(d) * smoothstep(0., 3., d) + .55 * cos((uv.x - .5) * 3.14159) * (1. - .35 * uv.y), fan = 1. - .30 * smoothstep(0., .5, uv.y) + .09 * sin(d * .35 + uTime * .4 + seed * 9.) + .05 * sin(d * .9); float T = d * .11;
      #else
        float out_ = (.62 - .14 * l) * sqrt(d) + l * .18, fan = (1. + .022 * d) * (1. - .22 * l); float T = sqrt(d * .22);
      #endif
      vec3 w = o + sx * position.x * fan + sy / L * (-d) + sz / max(length(sz), .001) * out_; w += sx / W * sin(d * .25 + seed * 20. + l * 2.) * .03 * d * .3; vUv = vec2(uv.x * W * .24 + seed * 7. + l * .37, T); vS = vec3(uv.x, uv.y, d); vLay = l; vF = air(w, cameraPosition); vNear = smoothstep(2., 9., distance(w, cameraPosition)); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`,
    fragmentShader: `uniform sampler2D map; uniform vec3 uLit, uShade; uniform float uTime; varying vec2 vUv; varying vec4 vF; varying vec3 vS; varying float vLay, vNear; ${HOT}
    void main(){ if (vNear < .02) discard; float ex = min(vS.x, 1. - vS.x) * 2.;
      #if KIND == 0
        float t = vUv.y - uTime * .46, sw = sin(t * 4. + vS.x * 3.) * .015; vec4 a = texture2D(map, vec2(vUv.x * 1.1 + sw, t * 2.2)), f = texture2D(map, vec2(vUv.x * .9 + .13 + sw, t * .55 + .5)), b = texture2D(map, vec2(vUv.x * 2.1 + .31, t * .95 + .2));
        float body = f.g * .46 + b.g * .26 + a.r * .28, tear = f.b * .6 + b.b * .4, e = smoothstep(.0, .46, ex + (tear - .5) * .6), thin = mix(.22, .60, vS.y), al = e * smoothstep(thin - .22, thin + .20, body * .75 + tear * .30) * (1. - smoothstep(.70, 1., vS.y)) * mix(.45, .94, smoothstep(0., 3., vS.z));
        vec3 w = mix(vec3(.66, .78, .82), vec3(1.), smoothstep(.34, .60, body)), L = uLit * .80 + uShade * .26; L = mix(vec3(dot(L, vec3(.33))), L, .55); gl_FragColor = vec4(w * L * vF.a + vF.rgb, al * (1. - .25 * vLay) * vNear);
      #elif KIND == 1
        float t = vUv.y - uTime * .085; vec4 a = texture2D(map, vec2(vUv.x * .7 + sin(t * 5.) * .02, t * .34)), b = texture2D(map, vec2(vUv.x * 1.6 + .4, t * .62 + .3)); float crust = smoothstep(.47, .30, a.g * .6 + b.g * .4) * .9 + .5 * smoothstep(.30, .0, ex), h = (.66 + .50 * smoothstep(.1, 1., ex)) * (1. - .72 * min(crust, 1.)) + (b.r - .5) * .35;
        vec3 c = mix(vec3(.13, .07, .06), hot(clamp(h, 0., 1.25)), smoothstep(.08, .40, h)); gl_FragColor = vec4(c * max(vF.a, .55) + vF.rgb * .6, 1.);
      #else
        float t = vUv.y - uTime * .5; vec4 a = texture2D(map, vec2(vUv.x * 1.6, t)), b = texture2D(map, vec2(vUv.x * 3.7 + .31, t * 1.7 + .2)); float body = a.r * .5 + b.r * .5, e = smoothstep(.0, .5, ex + (a.b - .5) * .5); gl_FragColor = vec4(mix(vec3(.70, .48, .27), vec3(1., .86, .60), body) * uLit * vF.a + vF.rgb, e * smoothstep(.30, .72, body + a.b * .25) * (1. - smoothstep(.6, 1., vS.y)) * .78 * vNear);
      #endif
    }` });
}
// soft cards that always face you: spray where water leaves the edge and where it lands, and the glow round lava
export function sprayMaterial() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...mistU, ...regionU, uTime: timeU }, vertexShader: `${AIR} uniform float uTime; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ vec3 o = instanceMatrix[3].xyz; float s = length(instanceMatrix[0].xyz), t = fract(uTime * .16 + fract(o.x * .37 + o.z * .71)); vK = instanceMatrix[1][3]; vP = position.xy * 2.; vec4 c = viewMatrix * vec4(o + vec3(0., (vK > .5 ? 0. : -t * s * .5), 0.), 1.); c.xy += position.xy * s * (vK > .5 ? 1. : .6 + t * .8); vA = vK > .5 ? .30 : sin(t * 3.14) * .34; vF = air(o, cameraPosition); gl_Position = projectionMatrix * c; }`,
    fragmentShader: `uniform vec3 uLit; varying vec2 vP; varying vec4 vF; varying float vK, vA; void main(){ float r = dot(vP, vP); if (r > 1.) discard; float a = (1. - r) * (1. - r) * vA; vec3 c = vK > .5 ? vec3(1., .33, .05) : vec3(.95, .98, 1.) * uLit; gl_FragColor = vec4(c * vF.a + vF.rgb * (vK > .5 ? .2 : 1.), a); }` });
}
/* ------------------------------------------------ steel, leather and gloves: a = colour + roughness, b = bumps (xy), metal, shade */
export function gearMaterial(a, b) {
  return new THREE.ShaderMaterial({ uniforms: { ...mistU, ...regionU, a, b }, vertexShader: `varying vec2 vUv; varying vec3 vN, vW; void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vN = normalize(mat3(modelMatrix) * normal) * sign(determinant(mat3(modelMatrix))); gl_Position = projectionMatrix * viewMatrix * w; }`,
    side: THREE.DoubleSide, fragmentShader: `uniform sampler2D a, b; uniform vec3 uLit, uShade, uSky, uLow, uSun, uMist, uSea; varying vec2 vUv; varying vec3 vN, vW;
    void main(){ vec4 A = texture2D(a, vUv), B = texture2D(b, vUv); vec3 v = normalize(cameraPosition - vW), n = normalize(vN); if (dot(n, v) < 0.) n = -n; vec3 q0 = dFdx(vW), q1 = dFdy(vW); vec2 s0 = dFdx(vUv), s1 = dFdy(vUv); vec3 c1 = cross(q1, n), c0 = cross(n, q0), T = c1 * s0.x + c0 * s1.x, Bt = c1 * s0.y + c0 * s1.y; float d = max(dot(T, T), dot(Bt, Bt)), sc = d == 0. ? 0. : inversesqrt(d); vec2 m = B.xy * 2. - 1.; n = normalize(T * sc * m.x + Bt * sc * m.y + n * .9);
      float rough = A.a, metal = B.b, ao = B.a, sun = max(dot(n, uSun), 0.), nh = max(dot(normalize(v + uSun), n), 0.), p = mix(220., 6., rough); vec3 R = reflect(-v, n), up = mix(uMist, uSky, smoothstep(.0, .6, R.y)), env = mix(mix(uLow, vec3(dot(uLow, vec3(.33))), .6 * uSea.y) * (.6 + .5 * uSea.y), mix(up, vec3(dot(up, vec3(.33))) * 1.5, .6 * uSea.y), smoothstep(-.12, .10, R.y)) * mix(.62, 1.15, smoothstep(.0, .18, abs(R.y - .05))); vec3 f0 = mix(vec3(.05), A.rgb * 1.5, metal);
      float fr = pow(1. - max(dot(n, v), 0.), 5.); vec3 c = A.rgb * (1. - metal * .9) * (uLit * sun * .95 + uShade * (.42 + .20 * n.y)) + (f0 + fr * .35 * (1. - rough)) * env * mix(1., .45, rough) + f0 * uLit * pow(nh, p) * (p + 8.) * .018 * sun; gl_FragColor = vec4(c * ao, 1.); }` });
}
