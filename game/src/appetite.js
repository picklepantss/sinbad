// Fulful eats anything, and it shows. Two things do more than show:
//   a chilli  - he goes red, goes off like a rocket, runs on water and breathes fire
//   too much air (Halima's lightest loaf, a puffball) - he swells up and floats, with you on him
// Nothing here is counted, and nothing on the screen says how long it lasts: you look at the goat.
import * as THREE from 'three';
import { cel, ink, glow, light } from './paint.js';
import { damp, clamp, smooth } from './body.js';
import { drawing } from './album.js';
import { wait, until } from './stage.js';
const { sin, cos, PI, random, hypot, atan2, min, max, abs } = Math, V = new THREE.Vector3(), W3 = new THREE.Vector3(), F3 = new THREE.Vector3();
const NAMES = { orange: 'the orange', pepper: 'the red pepper', bread: 'the light loaf', fish: 'the fish', book: 'the book', fig: 'the fig', kite: 'the kite', slipper: 'the slipper', turban: 'the turban', lamp: 'the old lamp', bottle: 'the bottle', feather: 'the feather', puffball: 'the puffball', sign: 'the sign', eggshell: 'the eggshell', biscuit: 'the biscuit', elephant: 'the elephant', rose: 'the rose', thimble: 'the thimble', donkey: 'the donkey' };
export class Appetite {
  constructor(G) {
    this.G = G; G.goat.onPlace = () => { if (G.player.ride) G.player.unride(); }; this.list = []; this.live = cel({ side: THREE.DoubleSide }); this.pen = ink({ width: 1.2 }); this.sprites = []; this.pics = {}; this.busy = null; this.mouthful = null; const g = G.goat; g.hot = 0; g.float = 0; this.breath = glow('#ff9a3c', 1.5, 0); this.breath.visible = false; G.W.scene.add(this.breath); g.b.face.eaten = (G.save.get().eaten || []).slice(); this.t = 0;
  }
  piece(n) { const W = this.G.W, src = W.treats[n] || W.small[n === 'biscuit' ? 'bread' : n], g = new THREE.Group(), a = src.clone(), b = src.clone(); a.material = this.live; a.castShadow = true; b.material = this.pen; g.add(a, b); return g; }
  // o: { n, at: [x, y, z], parent, r, back: seconds until there is another, then(), say, look: false }
  put(o) { o = { r: 2.2, size: 1, ...o }; o.g = o.obj || this.piece(o.n); if (o.n === 'biscuit') o.size *= .5; o.par = o.parent || this.G.W.town; o.par.add(o.g); o.g.position.set(...o.at); o.g.rotation.set(o.pitch || 0, o.yaw || 0, o.roll || 0, 'YXZ'); o.g.scale.setScalar(o.size); o.gone = 0; this.list.push(o); return o; }
  drop(o) { o.g.parent?.remove(o.g); this.list = this.list.filter(q => q !== o); }
  clear(f = () => true) { for (const o of this.list.slice()) if (f(o)) this.drop(o); }
  world(o, v = V) { return o.g.getWorldPosition(v); }
  // the nearest thing the two of them could reach
  nearest(far = 0) { const P = this.G.player; let best = null, bd = 1e9; for (const o of this.list) { if (o.gone || o.mute || !o.g.visible) continue; const q = this.world(o), d = hypot(q.x - P.wp.x, q.z - P.wp.z), dy = q.y - P.wp.y; if (d < (o.r || 2.2) + (P.ride ? .9 : 0) + far && dy > -1.6 - far && dy < (o.up || (P.ride ? 2.9 : 2.4)) + far && d < bd) { bd = d; best = o; } } return best; }
  label(o) { return `Let him eat ${o.name || NAMES[o.n]}`; }
  mouth(v = W3) { const j = this.G.goat.b.b.jaw.o; j.getWorldPosition(v); const g = this.G.goat; F3.set(0, 0, 1).transformDirection(g.b.root.matrixWorld); const y = atan2(F3.x, F3.z); v.x += sin(y) * .24; v.z += cos(y) * .24; v.y -= .03; return v; }
  // a show of eating, where he stands
  nosh(o) { return this.feed(o, true); }
  async feed(o, still) {
    const { G } = this, g = G.goat, P = G.player; if (this.busy || o.gone) return; this.busy = o; o.gone = 1;
    if (!P.ride && !still) {                                                           // he goes to it. He does not need telling twice
      const q = this.world(o).clone(); g.ground.group.worldToLocal(q); const a = atan2(g.pos.x - q.x, g.pos.z - q.z); let was = g.mode; if (hypot(q.x - P.pos.x, q.z - P.pos.z) < 7 && (hypot(g.pos.x - P.pos.x, g.pos.z - P.pos.z) > 9 || abs(g.pos.y - P.pos.y) > 3)) { g.nip(P); was = 'follow'; } g.rush(q.x + sin(a) * .75, q.z + cos(a) * .75, q.y); let t = 0; await until(dt => (t += dt) > 1.6 || hypot(g.pos.x - q.x, g.pos.z - q.z) < 1.0); g.stay('eat', atan2(q.x - g.pos.x, q.z - g.pos.z)); this.was = was === 'stay' ? null : was;
    }
    g.b.eatT = 1.5; const bite = o.quick ? .085 : .17; const from = this.world(o).clone(), par = o.g.parent, m = o.g, s0 = o.size, up = g.mode === 'boat' ? .9 : max(.25, (from.y - g.pos.y) * .15), s1 = min(s0, 1.5); G.W.scene.attach(m); let t = 0, bites = 0; G.sound.whoosh(.05);
    await until(dt => { t += dt; const k = min(1, t / .30); this.mouth(); m.position.lerpVectors(from, W3, k); m.position.y += sin(k * PI) * up; m.scale.setScalar(s0 + (s1 - s0) * k); m.rotation.y += dt * 6; return k >= 1; }); t = 0;
    await until(dt => { t += dt; this.mouth(); m.position.copy(W3); const n = min(4, Math.floor(t / bite)); if (n !== bites) { bites = n; G.sound.chew(); m.scale.setScalar(max(.01, s1 * (1 - n / 4))); G.W.puff(W3, { n: 1, size: .12, col: o.crumb || '#ecd9a8', up: -.4, d: .5 }); } g.b.chew = .3; return n >= 4; });
    m.parent.remove(m); m.scale.setScalar(s0); par.add(m); m.position.set(...o.at); m.rotation.set(o.pitch || 0, o.yaw || 0, o.roll || 0, 'YXZ'); m.visible = false; g.b.chew = .5; if (o.back) o.gone = o.back; else this.drop(o);
    this.swallow(o.n, o); this.busy = null; if (!P.ride && !still && g.mode === 'stay') { wait(.7).then(() => { if (g.mode === 'stay' && this.was) g.follow(); }); }
  }
  swallow(n, o = {}) {                                                       // it arrives on his side, and it does what it does
    const { G } = this, g = G.goat, first = !g.b.face.eaten.includes(n); g.b.face.add(n); if (!G.quietAlbum) G.save.set({ eaten: g.b.face.eaten }); this.float_up(n); G.sound.sparkle(first ? 5 : 3, 79);
    if (n === 'pepper' || o.hot) this.ignite(o.secs); else if (n === 'bread' || n === 'puffball' || n === 'feather' && o.float) this.inflate(o.secs); else { g.b.face.set('bliss'); wait(1.1).then(() => { if (!(g.hot > 0) && !(g.float > 0)) g.b.face.set('dry'); }); } o.then && o.then(first);
  }
  float_up(n) { const { G } = this, tex = this.pics[n] ??= Object.assign(new THREE.CanvasTexture(drawing(n)), { colorSpace: THREE.SRGBColorSpace }), s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, depthTest: false })); s.renderOrder = 9; G.W.scene.add(s); s.position.copy(G.goat.b.root.getWorldPosition(V)); s.position.y += 1.2; this.sprites.push({ s, t: 0, boat: G.goat.mode === 'boat' }); }
  ignite(secs = 13) { const { G } = this, g = G.goat; g.float = 0; g.hot = secs; g.b.face.set('shock'); G.sound.sizzle(); g.b.act = 'shake'; if (this.show) return; if (g.mode === 'boat') { wait(.9).then(() => { if (g.mode === 'boat') g.b.act = 'boat'; }); return; } if (!G.player.ride && g.mode !== 'show') { g.stay('shake', g.yaw); wait(.9).then(() => { if (g.mode === 'stay') g.follow(); }); } else G.player.kick?.(); }
  inflate(secs = 13) { const { G } = this, g = G.goat; g.hot = 0; g.float = secs; g.b.face.set('shock'); G.sound.inflate(); const P = G.player; if (P.ride) { P.vel.y = max(P.vel.y, 3.4); P.grounded = false; P.jumped = true; } }
  tick(dt) {
    const { G } = this, g = G.goat, P = G.player, b = g.b, k = g.b.mat.uniforms; this.t += dt;
    for (const o of this.list) { if (o.gone > 0 && o !== this.busy && o.back) { o.gone = max(0, o.gone - dt); if (!o.gone && !this.nearest(9)) { o.g.visible = true; } else if (!o.gone) o.gone = 1; } if (o.spin && !o.gone) o.g.rotation.y += dt * o.spin; if (!o.gone && !o.obj && o !== this.busy) { const d = this.world(o).distanceTo(this.G.camera.position), k = o.size * max(.001, smooth(.8, 1.5, d)); if (abs(o.g.scale.x - k) > .001) o.g.scale.setScalar(k); } }      /* an orange right in front of the lens is all you'd see */
    if (G.mode === 'walk' && !P.ride && G.tame !== false && !this.busy && !G.scripted && !P.locked && g.mode === 'follow' && P.idle > 5) { this.peck = (this.peck || 0) + dt; if (this.peck > 3) { this.peck = -20; const o = this.nearest(1.5); if (o && !['pepper', 'bread', 'puffball'].includes(o.n)) this.feed(o); } } else this.peck = min(this.peck || 0, 0);
    this.sprites = this.sprites.filter(q => { q.t += dt; const a = q.t / 2.1, e = smooth(0, .16, a); if (q.boat) { b.root.getWorldPosition(V); q.s.position.x = V.x; q.s.position.z = V.z; } q.s.position.y += dt * (.95 - a * .5); q.s.scale.setScalar(.95 * e * (1 + .10 * sin(min(1, a * 5) * PI))); q.s.material.opacity = 1 - smooth(.68, 1, a); if (a >= 1) { q.s.parent.remove(q.s); q.s.material.dispose(); } return a < 1; });
    if (g.hot > 0) { g.hot -= dt; if (g.hot <= 0) { g.hot = 0; b.face.set('dry'); G.sound.sizzle(.5); this.mouth(); G.W.puff(W3, { n: 5, size: .5, up: 1.2, d: 1, k: .8 }); } } if (g.float > 0) { g.float -= dt; if (g.float <= 0) { g.float = 0; b.face.set('dry'); G.sound.raspberry(); if (P.ride) P.airT = 0; } }
    const h = g.hot > 0 ? smooth(0, 3.2, g.hot) : 0, f = g.float > 0 ? smooth(0, 2.6, g.float) * .55 + .45 : 0; k.heat.value = damp(k.heat.value, h, h > k.heat.value ? 5 : 2.5, dt); b.swell = damp(b.swell || 0, f, f ? 7 : 11, dt); this.breath.visible = k.heat.value > .05;
    if (this.breath.visible) { this.mouth(); const q = k.heat.value; this.breath.position.copy(W3); this.breath.scale.setScalar(1.5 + .5 * sin(this.t * 23)); this.breath.material.opacity = q * .55; this.sm = (this.sm || 0) - dt; if (this.sm < 0) { this.sm = .075; const wet = P.ride ? P.onSea : g.onSea, fast = (P.ride ? P.pace : g.v) > 4, y = g.yaw + g.ground.group.rotation.y; if (random() < .75) G.W.puff(W3, { n: 1, size: .34, up: .5, d: .42, k: .9, spread: .1, col: ['#ff8a2a', '#ffc24a', '#ff5a2a'][Math.floor(random() * 3)] }); b.root.getWorldPosition(V); V.y += .95; G.W.puff(V, { n: 1, size: .5, up: 1.3, d: .7, k: .55, spread: .25, col: '#f4efe6' }); if (fast) { V.y -= .85; V.x -= sin(y) * .5; V.z -= cos(y) * .5; G.W.puff(V, { n: 1, size: wet ? .7 : .45, up: wet ? 1.5 : .5, d: .6, k: .8, spread: .35, col: wet ? '#ffffff' : G.W.hour > 2 ? '#7f95ba' : '#ecdcb8' }); } } if (G.torches) for (const o of G.torches) if (!o.lit) { const p = o.at(); if (Math.hypot(W3.x - p.x, W3.z - p.z) < (o.r || 2.6) && Math.abs(W3.y - p.y) < 3) { o.lit = true; o.light(); } } }
  }
}
