// Round things that nobody tied down. They roll, they bounce, they go down the stairs one at a time, they float, and they
// stop where they like. Walk into one and it goes; and there's a goat who can't see one without putting his head to it.
import * as THREE from 'three';
import { height } from './sea.js';
import { damp, clamp } from './body.js';
const { sin, cos, hypot, atan2, abs, max, min, sqrt, random, ceil } = Math, N = new THREE.Vector3(), X = new THREE.Vector3(), Q = new THREE.Quaternion(), HIT = {}, UP = new THREE.Vector3(0, 1, 0);
export class Loose {
  constructor(G) { this.G = G; this.list = []; this.t = 0; G.W.ground.steps = [[-7, -2, -25, -13, .5]]; }
  // g: what it looks like. r: how big. hop: how much of a bounce comes back. thump(speed): what it sounds like
  add(o) { const b = { r: .1, hop: .5, drag: .55, p: new THREE.Vector3(), v: new THREE.Vector3(), ground: this.G.W.ground, still: false, on: false, quiet: 0, kickT: 0, goat: 1, ...o }; if (o.at) b.p.set(...o.at); (b.parent || b.ground.group).add(b.g); this.list.push(b); this.show(b); return b; }
  drop(b) { const i = this.list.indexOf(b); if (i >= 0) this.list.splice(i, 1); b.g.parent?.remove(b.g); }
  show(b) { b.g.position.copy(b.p); }
  near(b, r = 30) { const e = this.G.W.eye; return e && hypot(b.p.x - e.x, b.p.z - e.z) < r; }
  kick(b, vx, vy, vz, who) { b.v.set(vx, vy, vz); b.still = false; b.quiet = 0; b.kickT = .28; b.last = who; b.onKick?.(who); }
  // against anything solid, and against the sand
  touch(b, h) {
    const { p, v, r } = b, q = b.ground.bvh.closestPointToPoint(p, HIT, 0, r); if (q && q.distance < r) { N.copy(p).sub(q.point); const d = N.length(); if (d > 1e-5) N.divideScalar(d); else N.copy(UP); if (N.y < -.2 && b.on) return; p.addScaledVector(N, r - d); this.meet(b, h); }
    const L = b.ground.land; if (L) { const y = L.at(p.x, p.z) + r; if (p.y < y && p.y > y - 1.2) { L.normal(p.x, p.z, .4, N); p.y = y; b.soft = 1; this.meet(b, h); } }
  }
  meet(b, h) { const v = b.v, n = v.dot(N); if (n < 0) { const back = -n > 1.1 ? b.soft ? b.hop * .35 : b.hop : 0; v.addScaledVector(N, -(1 + back) * n); if (-n > 1.1) b.thump?.(-n); } if (N.y > .45) { b.on = true; b.n ??= new THREE.Vector3(); b.n.copy(N); const s = v.length(), k = max(0, 1 - (b.drag * (b.soft ? 5 : 1) + (s > .01 ? .22 / s : 0)) * h); v.multiplyScalar(k); } b.soft = 0; }
  tick(dt) {
    this.t += dt; const { G } = this, P = G.player, g = G.goat, walk = G.mode === 'walk' && !G.in.at;
    for (const b of this.list) {
      if (b.held) continue; b.kickT = max(0, b.kickT - dt); const { p, v } = b;
      if (walk && !b.kickT && P.ground === b.ground && !P.locked) {
        const R = (P.ride ? .52 : .27) + b.r, x = p.x - P.pos.x, z = p.z - P.pos.z, d = hypot(x, z), y = p.y - P.pos.y; if (d < R && y > -.1 && y < 1.3 && (P.pace > .3 || !b.still)) { const a = P.pace > .5 ? P.yaw + clamp(atan2(sin(atan2(x, z) - P.yaw), cos(atan2(x, z) - P.yaw)), -.9, .9) * .55 : atan2(x, z), s = 1.1 + P.pace * (b.heavy ? .8 : 1.28); this.kick(b, sin(a) * s, b.heavy ? .5 : 1.0 + P.pace * .42, cos(a) * s, 'Tamra'); if (d > .01) { p.x = P.pos.x + x / d * R; p.z = P.pos.z + z / d * R; } this.show(b); }
      }
      if (walk && b.goat && !b.kickT && !P.ride && g.ground === b.ground && g.mode === 'follow') { const x = p.x - g.pos.x, z = p.z - g.pos.z, d = hypot(x, z), f = d > .01 ? (x * sin(g.yaw) + z * cos(g.yaw)) / d : 1; if (d < .85 && f > .6 && abs(p.y - g.pos.y) < .9) { const s = 4.2 + random() * 1.6; this.kick(b, x / d * s, 2.4 + random(), z / d * s, 'Fulful'); g.b.squash(.8); } }
      if (b.still) continue; const wet = (b.ground === G.W.ground ? height(p.x, p.z) : -99) + b.r * .25; b.on = false; const n = min(8, ceil(max(1, v.length() * dt / (b.r * .55)))), h = dt / n;
      for (let i = 0; i < n; i++) { if (p.y < wet && !(b.ground.land && b.ground.land.at(p.x, p.z) > wet - b.r)) { v.y += (clamp((wet - p.y) * 60, 0, 34) - 15) * h; v.multiplyScalar(1 - 1.9 * h); b.wet = 1; } else v.y -= 15 * h; p.addScaledVector(v, h); this.touch(b, h); }
      const st = b.ground.steps; if (st && b.on && v.y < -.4) for (const [x0, x1, z0, z1, tread] of st) if (p.x > x0 && p.x < x1 && p.z > z0 && p.z < z1) { const i = Math.floor(p.z / tread); if (i !== b.stepI) { if (b.stepI !== undefined) { v.y += 1.0 + .25 * hypot(v.x, v.z); b.on = false; b.thump?.(1.6); } b.stepI = i; } }      /* a ramp to walk on, but stairs to a ball */
      if (p.y < -30) { b.onLost?.(b); b.still = true; continue; } const s = hypot(v.x, v.z); if (b.on && v.lengthSq() < .012 && (b.n?.y ?? 1) > .985) { b.quiet += dt; if (b.quiet > .25) { b.still = true; v.set(0, 0, 0); b.onRest?.(b); } } else b.quiet = 0;
      if (s > .01) { X.set(v.z / s, 0, -v.x / s); Q.setFromAxisAngle(X, s * dt / b.r * (b.on ? 1 : .7)); b.g.quaternion.premultiply(Q); } this.show(b);
    }
  }
}
