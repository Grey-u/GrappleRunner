// sound.js - wind that grows with speed, and small made-up sounds for the gear (no sound files from anyone else)
export class Sound {
  async load(url) { try { this.raw = await (await fetch(url)).arrayBuffer(); } catch (e) { this.raw = null; } }
  async start() {
    if (this.c) { this.c.resume(); return; } const c = this.c = new (window.AudioContext || window.webkitAudioContext)(); this.out = c.createGain(); this.out.gain.value = .8; this.out.connect(c.destination);
    const n = c.createBuffer(1, c.sampleRate * 2, c.sampleRate), d = n.getChannelData(0); for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1; this.noise = n;
    const mk = (buf, type, f) => { const s = c.createBufferSource(); s.buffer = buf; s.loop = true; const b = c.createBiquadFilter(); b.type = type; b.frequency.value = f; const g = c.createGain(); g.gain.value = 0; s.connect(b).connect(g).connect(this.out); s.start(); return { s, b, g }; };
    this.gasS = mk(n, 'bandpass', 2600); let w = n; if (this.raw) try { w = await c.decodeAudioData(this.raw); } catch (e) { /* use plain noise */ } this.wind = mk(w, 'lowpass', 900);
  }
  air(speed, gas) { if (!this.wind) return; const t = this.c.currentTime, k = Math.min(1, speed / 32); this.wind.g.gain.setTargetAtTime(.1 + k * k * 1.1, t, .12); this.wind.b.frequency.setTargetAtTime(500 + k * 5200, t, .12); this.wind.s.playbackRate.setTargetAtTime(.85 + k * .5, t, .2); this.gasS.g.gain.setTargetAtTime(gas ? .22 : 0, t, .04); }
  burst(type, f0, f1, len, vol, q = 1) { if (!this.c) return; const c = this.c, t = c.currentTime, s = c.createBufferSource(); s.buffer = this.noise; const b = c.createBiquadFilter(); b.type = type; b.Q.value = q; b.frequency.setValueAtTime(f0, t); b.frequency.exponentialRampToValueAtTime(f1, t + len); const g = c.createGain(); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + len); s.connect(b).connect(g).connect(this.out); s.start(t, Math.random()); s.stop(t + len); }
  tone(f0, f1, len, vol, type = 'sine') { if (!this.c) return; const c = this.c, t = c.currentTime, o = c.createOscillator(), g = c.createGain(); o.type = type; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + len); g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(.001, t + len); o.connect(g).connect(this.out); o.start(t); o.stop(t + len); }
  fire() { this.burst('bandpass', 900, 4200, .22, .7, .8); this.tone(180, 60, .12, .5, 'triangle'); }
  bite() { this.tone(1900, 1500, .18, .16, 'square'); this.burst('highpass', 2500, 900, .1, .6); this.tone(120, 50, .16, .6); }
  miss() { this.tone(320, 200, .09, .18, 'triangle'); } fling() { this.burst('bandpass', 500, 2200, .4, .5, .6); } thud(v) { this.tone(95, 38, .25, v); this.burst('lowpass', 700, 120, .2, v * .8); }
  can() { this.tone(660, 1320, .16, .22); this.tone(990, 1980, .3, .14); this.burst('highpass', 5000, 1500, .4, .25); }
}
