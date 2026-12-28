// The cat off the shelf, on the best evening of his life. There's a bottle with a light in it, and it runs away.
// He goes in front, sits down, and looks round to see what's keeping you. If you go the wrong way he comes back and says so with his foot.
import * as THREE from 'three';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
import { over } from './stage.js';
const { sin, cos, hypot, atan2, min, max, abs, PI, random, round, ceil } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), ray = new THREE.Ray();
export class Puss {
  // r: what he's after (see roll.js). He knows the way it ought to go
  constructor(G, r) {
    this.G = G; this.r = r; const c = this.c = G.make.cat('cat'); c.act = 'sit'; G.W.scene.add(c.root); this.p = c.root.position; this.yaw = 0; this.v = 0; this.vy = 0; this.mode = 'stay'; this.lead = 1.5; this.i = 0; this.off = 0; this.slow = 0; this.still = 0; this.far = 3.2; this.eye = v3(); this.pats = 0; this.side = -1; this.lat = 0; this.turn = 5; const line = new THREE.CatmullRomCurve3(r.way.map(q => v3(q[0], 0, q[1])), false, 'centripetal'), L = line.getLength(), n = ceil(L / .25);
    this.way = line.getSpacedPoints(n); this.each = L / n;
  }
  get last() { return this.way.length - 1; }
  floor(x, z, y = this.p.y) { return this.G.W.ground.drop(x, y + .5, z, 2.6)?.point.y ?? y; }
  put(x, z, yaw = 0, y) { this.p.set(x, y ?? this.floor(x, z, this.r.p.y), z); this.yaw = yaw; this.v = this.vy = 0; return this; }
  // how far down the road it's got. (He only looks near where it was last)
  along() { const { way, r } = this; let b = 1e9, j = this.i; for (let k = max(0, this.i - 10); k <= min(this.last, this.i + 26); k++) { const d = hypot(way[k].x - r.p.x, way[k].z - r.p.z); if (d < b) { b = d; j = k; } } this.off = b; if (j > (this.best || 0)) { this.best = j; this.slow = 0; } return this.i = j; }
  // one step nearer to there, and round the bottle rather than over it
  go(x, z, v, dt) {
    const { p, r } = this; let dx = x - p.x, dz = z - p.z; const d = hypot(dx, dz); if (d < .04) { this.v = damp(this.v, 0, 14, dt); return d; } dx /= d; dz /= d; const bx = p.x - r.p.x, bz = p.z - r.p.z, e = hypot(bx, bz); if (e < .62 && this.mode !== 'butt') { const k = (.62 - e) / .30, s = bx * dz - bz * dx > 0 ? 1 : -1; dx += (bx / e * .8 + bz / e * s * -.9) * k; dz += (bz / e * .8 - bx / e * s * -.9) * k; const l = hypot(dx, dz) || 1; dx /= l; dz /= l; }
    this.v = damp(this.v, min(v, .5 + d * 3.4), 9, dt); this.yaw = dampAng(this.yaw, atan2(dx, dz), 10, dt); const s = min(d, this.v * dt); p.x += dx * s; p.z += dz * s; return d;
  }
  // his foot, and which way he'd like it to go
  async pat(dx, dz, k = 2.3) {
    if (this.busy) return; this.busy = 1; const { c, r, G } = this, was = this.mode; this.mode = 'pat'; c.act = 'pat'; c.paw = 0; this.v = 0; await over(.22, k => { c.paw = -.25 * k; }); await over(.10, k => { c.paw = lerp(-.25, 1, k); }); const l = hypot(dx, dz) || 1; if (!r.held) { r.v.x += dx / l * k; r.v.z += dz / l * k; r.v.y = max(r.v.y, .7); r.air = .1; } G.sound.pat?.(.16); G.sound.tone('triangle', 1700, 1500, .25, .07); r.loud = 1; G.tamra.squash(1.4); G.goat.b.squash(1.3); this.pats++; this.onPat?.(this.pats); await over(.28, k => { c.paw = 1 - k; }); c.act = 'idle'; this.mode = was === 'fetch' ? 'lead' : was; this.slow = 0; this.busy = 0;
  }
  tick(dt) {
    const { c, r, p } = this, i = this.along(), sp = hypot(r.v.x, r.v.z), at = k => this.way[clamp(round(k), 0, this.last)]; this.slow += dt; let sit = 0;
    if (this.mode === 'lead') {
      const k = i + (this.lead + .45 * sp) / this.each, q = at(k), q2 = at(k + 2), q1 = at(k - 2), ax = q2.x - q1.x, az = q2.z - q1.z, al = hypot(ax, az) || 1, W = this.wide ?? .85; if ((this.turn -= dt) < 0) { this.turn = 5 + random() * 5; this.side *= -1; } let w = W; { const g = this.G.W.ground; ray.origin.set(q.x, r.p.y + .12, q.z); ray.direction.set(az / al * this.side, 0, -ax / al * this.side); const h = g.sight(ray, W + .3); if (h) w = min(W, h.distance - .25); if (w < .4 && this.turn < 4.5) { this.side *= -1; this.turn = 5; } } this.lat = damp(this.lat, this.side * max(0, w), 2.2, dt); const d = this.go(q.x + az / al * this.lat, q.z - ax / al * this.lat, 1.2 + sp * 1.5, dt); if (d < .22 && sp < .9) { this.still += dt; sit = this.still > .35; this.v = 0; } else this.still = 0; if ((this.off > this.far || this.slow > 7 && sp < .7) && i < this.last - 3 && !r.held && r.on) this.mode = 'fetch';
    } else if (this.mode === 'fetch') {
      const q = at(i + 2.2 / this.each); let dx = q.x - r.p.x, dz = q.z - r.p.z; const l = hypot(dx, dz) || 1; dx /= l; dz /= l; const d = this.go(r.p.x - dx * .40, r.p.z - dz * .40, 5.2, dt); if (d < .16) { this.yaw = atan2(dx, dz); this.pat(dx, dz); } else if (this.off < this.far * .5 && this.slow < 5) this.mode = 'lead';
    } else if (this.mode === 'to') { const d = this.go(this.to[0], this.to[1], this.to[2] || 3, dt); if (d < .10) { this.mode = 'stay'; this.v = 0; this.there?.(); this.there = null; } }
    else if (this.mode === 'stay') this.v = 0;
    if (!this.busy && this.mode !== 'stay') c.act = sit ? 'sit' : 'idle'; if (sit || this.mode === 'stay' && this.look !== false) { const a = atan2(r.p.x - p.x, r.p.z - p.z); this.yaw = dampAng(this.yaw, a, 5, dt); }
    c.lookAt = this.v < .3 && this.look !== false ? this.eye.set(r.p.x, r.p.y + .1, r.p.z) : null; const f = this.floor(p.x, p.z); if (p.y > f + .05) { this.vy -= 9 * dt; p.y = max(f, p.y + this.vy * dt); } else { this.vy = 0; p.y = damp(p.y, f, 16, dt); } c.air = p.y > f + .06 ? 1 : 0; c.vy = this.vy; c.speed = this.v; c.root.rotation.y = this.yaw; c.tick(dt);
    // (he's got no feet at all. He just arrives)
  }
  off_() { this.c.root.removeFromParent(); }
}
