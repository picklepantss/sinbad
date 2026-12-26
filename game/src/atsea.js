// Between the harbour and the island: a small boat that likes to jump, and a sea with somebody's shopping in it.
// Fulful points at whatever is nearest and edible. Where nothing is, he points at the light.
import * as THREE from 'three';
import { light } from './paint.js';
import { sea, height } from './sea.js';
import { damp, clamp, smooth, lerp } from './body.js';
import { wait, until } from './stage.js';
const { sin, cos, PI, hypot, atan2, random, min, max, abs } = Math, V = new THREE.Vector3(), M = new THREE.Vector3(), wrap = a => { a = (a + PI) % (2 * PI); return a < 0 ? a + PI : a - PI; };
export class AtSea {
  // at(f, s): the point f of the way to the island and s metres to the right of the straight line
  constructor(G, at) { this.G = G; this.at = at; this.n = 0; this.want = null; this.shade = 0; this.B = G.W.boat; const B = this.B; B.hot = 0; B.light = 0; B.air = false; this.cool = 0; this.kids = [];
    B.onHop = () => { G.sound.whoosh(.09); G.sound.boing(); if (random() < .4) G.sound.bleat(.06); }; B.onLand = v => { G.sound.splash(min(.3, .08 + v * .02)); const s = sin(B.h), c = cos(B.h); for (const q of [-1, 1]) G.W.puff(M.set(B.x + c * q * 1.2 + s, .2, B.z - s * q * 1.2 + c), { n: 3 + Math.floor(min(5, v)), size: .5 + v * .05, up: 1.2 + v * .22, d: .8, spread: .8 }); G.cam.shake = max(G.cam.shake || 0, min(.25, v * .03)); this.hops = (this.hops || 0) + 1; };
  }
  put(n, f, s, o = {}) { const p = this.at(f, s), q = this.G.appetite.put({ n, sea: 1, at: [p.x, .1, p.z], parent: this.G.W.scene, mute: true, size: 2.4, r: 3.4, yaw: random() * 6, ...o }); q.bob = [p.x, p.z, o.dip ?? -.05]; q.f = f; return q; }
  // a trail: [[f, s], …]
  trail(n, L, o) { return L.map(([f, s]) => this.put(n, f, s, o)); }
  get heading() { return this.B.h; }
  // what he is pointing at, if it is food: the nearest thing roughly ahead
  tick(dt, I) {
    const { G, B } = this, A = G.appetite, g = G.goat; if (I && I.jump && !this.G.landing) B.hop(); B.hot = g.hot > 0 ? 1 : 0; B.light = damp(B.light, g.float > 0 ? 1 : 0, 3, dt); this.cool -= dt; let best = null, bd = 1e9;
    A.mouth(M); for (const o of A.list) { if (!o.sea || o.gone) continue; if (o.bob) { const [x, z, y] = o.bob; o.g.position.set(x, height(x, z) + y, z); o.g.rotation.y += dt * .4; o.g.rotation.z = (o.roll || 0) + sin(G.time * 1.1 + x) * .16; } o.g.getWorldPosition(V); const dx = V.x - B.x, dz = V.z - B.z, d = hypot(dx, dz), a = wrap(atan2(dx, dz) - B.h); if (!o.shy && d < 62 && abs(a) < 1.35 && d < bd) { bd = d; best = o; } if (!A.busy && !this.still && this.cool <= 0 && hypot(V.x - M.x, V.z - M.z) < (o.r || 3.4) && abs(V.y - M.y) < 3.4) { this.cool = .1; this.n++; o.quick ??= true; A.nosh(o); } if (o.once !== undefined && d > 90 && a * a > 4) o.gone = 1e9; }
    this.want = best; if (B.hot && random() < dt * 40) { const s = sin(B.h), c = cos(B.h), q = random() < .5 ? -1 : 1; G.W.puff(V.set(B.x + c * q * 1.1 - s * random() * 2, .25, B.z - s * q * 1.1 - c * random() * 2), { n: 1, size: 1.0, up: 1.6, d: .8, k: .8, spread: .3 }); }
    if (this.bird) { const b = this.bird; b.t += dt; const k = b.t / b.d; b.go(k, b); sea.bird.value.set(b.x, b.z, b.h, b.size); sea.flap.value = sin(b.t * 1.9) * .5 + .5; const dx = B.x - b.x, dz = B.z - b.z, u = (dx * sin(b.h) + dz * cos(b.h)) / b.size, w = abs(dx * cos(b.h) - dz * sin(b.h)) / b.size; this.shade = damp(this.shade, smooth(1.1, .8, w) * smooth(.5, .25, abs(u)), 7, dt); if (k >= 1) { this.bird = null; sea.bird.value.w = 0; } } else this.shade = damp(this.shade, 0, 4, dt);
  }
  angle() { if (this.still) return -1.5; const o = this.want, B = this.B; return o ? wrap(atan2(o.g.position.x - B.x, o.g.position.z - B.z) - B.h) : null; }
  // the shadow of something with a wingspan comes up from behind, slides over the boat, and goes on ahead
  overhead(d = 5.5, size = 17) { const B = this.B; let x0 = 0, z0 = 0; this.bird = { t: 0, d, size, x: 0, z: 0, h: B.h + .12, go: (k, b) => { const s = lerp(-72, 112, k); b.x = B.x + sin(b.h) * s; b.z = B.z + cos(b.h) * s; } }; }
  // one feather, coming down like a leaf, always a little ahead until it lands
  feather() { const { G, B } = this, A = G.appetite, o = A.put({ n: 'feather', sea: 1, mute: true, at: [B.x, 34, B.z], parent: G.W.scene, size: 2.1, r: 4.2, quick: false, crumb: '#7fc4c8' }); o.pitch = 0; let t = 0, x = B.x, z = B.z; const h = B.h; until(dt => { if (o.gone) return true; t += dt; const k = min(1, t / 5.6), lead = 17, sw = sin(t * 1.5); if (k < .8) { x = damp(x, B.x + sin(B.h) * lead, 3, dt); z = damp(z, B.z + cos(B.h) * lead, 3, dt); } const y = lerp(22, height(x, z) + .15, 1 - (1 - k) * (1 - k * .3)); o.g.position.set(x + cos(h) * sw * 3.2 * (1 - k), y, z - sin(h) * sw * 3.2 * (1 - k)); o.g.rotation.set(PI / 2 - .3 * sw * (1 - k), t * .8, sw * .5 * (1 - k), 'YXZ'); if (k >= 1) { o.bob = [x, z, .15]; o.pitch = PI / 2; o.landed = true; return true; } return false; }); return o; }
  // fish: up in arcs across the bow, close enough to snap at
  school(n = 5) { const { G, B } = this, A = G.appetite; for (let i = 0; i < n; i++) wait(i * .34).then(() => { const h = B.h + (i % 2 ? 1 : -1) * 1.2, s = i % 2 ? -1 : 1, lead = 9 + B.v * .55, x0 = B.x + sin(B.h) * lead + cos(B.h) * s * 5, z0 = B.z + cos(B.h) * lead - sin(B.h) * s * 5, o = A.put({ n: 'fish', sea: 1, mute: true, shy: 1, at: [x0, 0, z0], parent: G.W.scene, size: 1.7, r: 2.6, crumb: '#bcd7e2' }); let t = 0; until(dt => { t += dt; if (o.gone) return true; const x = x0 + sin(h) * 6.4 * t, z = z0 + cos(h) * 6.4 * t, y = 6.6 * t - 5.2 * t * t; o.g.position.set(x, y, z); o.g.rotation.set(-atan2(6.6 - 10.4 * t, 6.4), h, 0, 'YXZ'); if (t > .1 && y < -.3) { G.W.puff(V.set(x, .1, z), { n: 2, size: .35, up: 1.2, d: .5 }); A.drop(o); return true; } return false; }); G.W.puff(V.set(x0, .1, z0), { n: 2, size: .35, up: 1.4, d: .5 }); }); }
  end() { const { G } = this; G.appetite.clear(o => o.sea); sea.bird.value.w = 0; this.B.hot = 0; this.B.light = 0; G.goat.hot = G.goat.float = 0; }
}
