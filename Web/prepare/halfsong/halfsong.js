// halfsong.js  -  puts the Quest-size Halfsong into a three.js scene
// =====================================================================
// HOW TO USE IT
//   import { loadHalfsong } from './halfsong.js';
//   const dragon = await loadHalfsong(new GLTFLoader(), 'a/halfsong.glb');
//   scene.add(dragon.root);          // his nose points along -Z of root (checked in the pictures), up is +Y, sizes are metres
//   dragon.play('Swim');             // Swim and Gallop repeat. Roar and the 12 attacks play once
//   dragon.update(seconds);          // call every frame
//   dragon.joint('head')             // a joint, to ask where it is: .getWorldPosition(v)
import * as THREE from 'three';
export async function loadHalfsong(loader, url) {
  const g = await loader.loadAsync(url), root = g.scene, joints = {}, mixer = new THREE.AnimationMixer(root), clips = {}; let now = null;
  root.traverse(o => {
    if (o.isBone) joints[o.name] = o;                        // (three.js takes the dots out of names: "hand.L" becomes "handL")
    if (!o.isMesh) return;
    o.frustumCulled = false;                                 // he bends a long way out of his resting box, so never skip drawing him by mistake
    const old = o.material, hair = old.name === 'hair'; if (old.map) old.map.anisotropy = 4;
    // Cheap materials: a Quest spends most of its time on pixels. Lambert has no shine to work out.
    const m = o.material = new THREE.MeshLambertMaterial({ map: old.map, normalMap: hair ? null : old.normalMap, side: hair ? THREE.DoubleSide : THREE.FrontSide });
    if (hair) {
      m.alphaTest = .35; m.alphaToCoverage = true;           // soft edges for free, because the Quest already smooths edges
      // Soft edges would also make the canvas itself see-through there, so the white page shines round every strand. This keeps the canvas solid.
      Object.assign(m, { blending: THREE.CustomBlending, blendSrc: THREE.OneFactor, blendDst: THREE.ZeroFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor });
      // The back of a strand must be lit like its front, or half of his mane goes dark.
      m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', 'float faceDirection = 1.0; vec3 normal = normalize( vNormal ); vec3 nonPerturbedNormal = normal;'); };
    }
  });
  for (const c of g.animations) { const a = clips[c.name] = mixer.clipAction(c); if (c.name !== 'Swim' && c.name !== 'Gallop') { a.setLoop(THREE.LoopOnce); a.clampWhenFinished = true; } }
  return { root, joints, mixer, clips, joint: n => joints[n.replace('.', '')], update: t => mixer.update(t),
    play(name, blend = .25, speed = 1) { const a = clips[name]; if (!a) return; a.reset().setEffectiveTimeScale(speed).setEffectiveWeight(1).play(); if (now && now !== a) now.crossFadeTo(a, blend, false); now = a; return a; } };
}
