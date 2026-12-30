// Being carried through the air by something that has agreed to it: first a carpet, later a bird.
// Push up to rise, down to swoop, left and right to turn. Swooping is quicker. Nothing can go wrong:
// walls lean away from you, the sea is a cushion and so is the sand, and past the edge of the map it turns for home.
import * as THREE from 'three';
import { height } from './sea.js';
import { damp, clamp, smooth } from './body.js';
const { sin, cos, PI, hypot, atan2, max, min, abs, sqrt } = Math, V = new THREE.Vector3(), L = new THREE.Vector3(), HIT = {}, M = new THREE.Matrix4(), wrap = a => { a = (a + PI) % (2 * PI); return a < 0 ? a + PI : a - PI; };
export class Flight {
  // o: { g, v, turn, climb, size, low, top, home: [x, z, r], dist, seat(G), step(dt), land: label, done() }
  constructor(G, o) { this.G = G; Object.assign(this, { v: 8, turn: 1.5, climb: 5, size: .8, low: 1.0, top: 26, home: [0, 10, 100], dist: 6, rise: 1.5 }, o); this.p = o.g.position.clone(); this.h = o.g.rotation.y; this.vy = 0; this.bank = 0; this.sp = this.v * .4; this.tip = 0; this.t = 0; this.boost = 0; this.vel = new THREE.Vector3(); }
  step(dt, ix, iy, I, C) {
    const { G } = this; this.t += dt; if (this.hover) return this.stay(dt, ix, iy, I, C); if (this.auto) [ix, iy] = this.auto(dt, ix, iy); const [hx, hz, hr] = this.home, away = hypot(this.p.x - hx, this.p.z - hz) - hr; if (away > 0) { const d = wrap(atan2(hx - this.p.x, hz - this.p.z) - this.h), k = smooth(0, 30, away); ix = ix * (1 - k) + clamp(-d * 2, -1, 1) * k; }
    if (I.jump && this.flap) { this.boost = 1; this.flap(); } this.boost = max(0, this.boost - dt * .7); this.bank = damp(this.bank, ix, 2.6, dt); this.h -= this.bank * this.turn * dt; const want = iy * this.climb + this.boost * this.climb * .7; this.vy = damp(this.vy, want, this.rise, dt); this.sp = damp(this.sp, this.v * (1 - clamp(this.vy / this.climb, -1, 1) * .38 + this.boost * .35), .9, dt);
    this.vel.set(sin(this.h) * this.sp, this.vy, cos(this.h) * this.sp); this.p.addScaledVector(this.vel, dt); const sea = height(this.p.x, this.p.z) + this.low, land = G.W.land, sand = land ? max(land.at(this.p.x, this.p.z), land.at(this.p.x + this.vel.x * .5, this.p.z + this.vel.z * .5) - 1) + this.low * .8 : -9, low = max(sea, sand); if (this.p.y < low) { this.p.y = damp(this.p.y, low, 9, dt); this.vy = max(this.vy, 0); } this.skim = sea > sand && this.p.y < sea + (this.p.y < sea ? .01 : 1.2); if (this.p.y > this.top) { this.p.y = damp(this.p.y, this.top, 2, dt); this.vy = min(this.vy, 0); }
    for (const q of this.solids || [G.W.ground]) { q.group.updateWorldMatrix(true, false); M.copy(q.group.matrixWorld).invert(); L.copy(this.p).applyMatrix4(M); const e = q.bvh.closestPointToPoint(L, HIT, 0, this.size); if (e && e.distance < this.size) { V.copy(L).sub(e.point); const d = V.length() || 1; V.multiplyScalar((this.size - d) / d); L.add(V); V.transformDirection(q.group.matrixWorld); this.p.copy(L.applyMatrix4(q.group.matrixWorld)); if (V.y > .5) this.vy = max(this.vy, .6); else { const a = atan2(V.x, V.z), k = wrap(a - this.h); if (abs(k) > PI / 2) this.h += clamp(wrap((k > 0 ? a - PI / 2 : a + PI / 2) - this.h), -1, 1) * dt * 5; } } }
    this.tip = damp(this.tip, clamp(-this.vy / this.climb, -1, 1) * .42, 4, dt); this.g.position.copy(this.p); this.g.rotation.set(this.tip, this.h, this.bank * .55, 'YXZ'); this.stepped && this.stepped(dt); G.tamra.steer = this.bank;
    V.copy(this.p); V.y += this.look ?? 1.1; C.follow(V, dt, I, { heading: this.h, moving: true, auto: 1.9, dist: this.dist * (C.cam.aspect < 1 ? 1.25 : 1), rest: .20 + clamp(this.vy / this.climb, -1, 1) * -.10, ground: this.sight, floor: .5, fov: 56 + 9 * smooth(this.v * .9, this.v * 1.5, this.sp) });
    if (I.act && this.t > 1 && (!this.may || this.may())) this.off(); return V;
  }
  // stopped in the air, where hover puts it
  stay(dt, ix, iy, I, C) { this.hover(dt, ix, iy); this.g.position.copy(this.p); this.g.rotation.set(this.tip, this.h, this.bank * .55, 'YXZ'); this.G.tamra.steer = this.bank; const [s, f, u, d] = this.view || [0, 0, 1.1, 6], c = cos(this.h), n = sin(this.h); V.copy(this.p); V.x += n * f - c * s; V.z += c * f + n * s; V.y += u; C.follow(V, dt, I, { heading: this.h, moving: true, auto: 2.4, dist: d, rest: .20, floor: .5, fov: C.cam.aspect < 1 ? 66 : 52 }); return V; }
  off() { const { G } = this; if (this.gone) return; this.gone = true; this.done && this.done(); }
}
