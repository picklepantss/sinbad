// Qandil. It means a lantern. He's exactly as big as he feels, which is a nuisance in a bottle.
import * as THREE from 'three';
import { CAST } from './cast.js';
import { COL, PITCH } from './folk.js';
import { model } from './world.js';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
import { along } from './ways.js';
const { sin, cos, PI, abs, min, max, hypot, atan2 } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), Q = new THREE.Quaternion(), O = {};
let there = null;
export class Qandil {
  static async load(G) { CAST.qandil ??= { h: 1.50, paunch: .26, hang: .72, face: { iris: '#7a3f14', iris2: '#ffb63c', brow: '#fbf5ea', eye: 1.0, gap: .36, y: -.02, age: 1, browW: 1.7, mouthY: -.66, blushK: .5 } }; COL.Qandil = COL.Somebody = '#ffc56a'; await (there ??= model('qandil').then(m => { G.make.more(m); return new Promise(r => setTimeout(r)); })); return new Qandil(G); }
  constructor(G) {
    this.G = G; const p = this.p = G.make.person('qandil', { act: 'idle', townlit: false }); this.root = p.root; this.pos = p.root.position; this.root.rotation.order = 'YXZ'; this.yaw = 0; this.size = 1; this.sv = 0; this.want = 1; this.glow = this.glowK = .85; this.cx = this.cz = this.vx = this.vz = 0; this.last = v3(); this.vel = v3(); this.path = null; this.face = null; this.lift = this.liftK = 0; this.floor = null; this.mats = []; this.lines = []; p.meshes.forEach((m, i) => (i % 2 ? this.lines : this.mats).push(m.material)); G.guests.Qandil = G.guests.Somebody = p; p.name = 'Qandil';
    // on the ground he sits the way a bell does: nobody has ever seen his knees
    p.over = T => { const l = p.act === 'sitLamp'; if (!l && p.act !== 'listen') return; T.hy = -p.legLen * .5 - .04; T.hz = T.hipX = T.lLx = T.lRx = T.lLy = T.lRy = T.lLz = T.lRz = T.kL = T.kR = 0; T.spX = .03; T.aLx = T.aRx = l ? -.95 : -1.0; T.aLz = l ? -.62 : -.84; T.aRz = -T.aLz; T.eL = T.eR = l ? .80 : .94; T.aLy = l ? -.25 : -.44; T.aRy = -T.aLy; T.hdZ *= .5; };
  }
  // how he feels, in heads. One's ordinary
  feel(s, pop = 0) { const was = this.want; this.want = s; if (pop) this.sv += pop; if (abs(s - was) > .12) { const { sound } = this.G; s > was ? sound.tone('sine', 150, 90 + 170 / s, .34, .10) : sound.tone('sine', 420, 760, .20, .05); } return this; }
  act(a) { this.p.act = a; return this; }
  // walk there (inside whatever he's in)
  go(x, z, o = {}) { return new Promise(ok => { this.path = { x, z, v: o.v || 1.5, yaw: o.yaw, act: o.act, ok }; this.turnTo = undefined; this.p.act = 'idle'; }); }
  // the way everybody else goes: a path out of ways.js
  follow(P, v = 1.3) { return new Promise(ok => { this.trail = { P, v, s: 0, ok }; this.path = null; this.turnTo = undefined; this.p.act = 'idle'; }); }
  put(x, z, yaw = this.yaw, y) { this.pos.set(x, y ?? (this.floor ? this.floor(x, z) : this.pos.y), z); this.yaw = yaw; this.path = null; this.turnTo = undefined; this.last.copy(this.pos); return this; }
  // look: somebody's place in his own frame, or null
  look(q) { this.face = q; if (q) this.turnTo = undefined; return this; }
  tick(dt, ink = 1) {
    const { p, pos } = this, h = min(dt, .05); this.sv += ((this.want - this.size) * 120 - this.sv * 11) * h; this.size = max(.15, this.size + this.sv * h); this.glowK = damp(this.glowK, this.glow * (.8 + .2 * min(2, this.size)), 3, dt); let sp = 0;
    if (this.trail) { const t = this.trail; sp = min(t.v, .5 + t.s * 2, .45 + (t.P.L - t.s) * 2); t.s += sp * dt; along(t.P, t.s, O); pos.x = O.x; pos.z = O.z; pos.y = damp(pos.y, O.y, 16, dt); if (abs(O.dx) + abs(O.dz) > .01) this.yaw = dampAng(this.yaw, atan2(O.dx, O.dz), 8, dt); if (t.s >= t.P.L) { this.trail = null; t.ok(); } }
    else if (this.path) { const q = this.path, dx = q.x - pos.x, dz = q.z - pos.z, d = hypot(dx, dz); if (d < .07) { this.path = null; this.turnTo = q.yaw; if (q.act) p.act = q.act; q.ok(); } else { sp = min(q.v, .4 + d * 2.4); this.yaw = dampAng(this.yaw, atan2(dx, dz), 9, dt); pos.x += dx / d * min(d, sp * dt); pos.z += dz / d * min(d, sp * dt); } }
    else if (this.turnTo !== undefined) this.yaw = dampAng(this.yaw, this.turnTo, 6, dt);
    else if (this.face) { const f = typeof this.face === 'function' ? this.face() : this.face; if (f) this.yaw = dampAng(this.yaw, atan2(f.x - pos.x, f.z - pos.z), 4, dt); }
    this.liftK = damp(this.liftK, this.lift, 4, dt); if (this.floor) pos.y = damp(pos.y, this.floor(pos.x, pos.z) + this.liftK + (this.liftK > .05 ? .06 * sin(p.t * 2.1) : 0), 22, dt);
    p.speed = sp / max(.5, this.size); p.yaw = this.yaw; this.root.rotation.y = this.yaw; this.root.scale.setScalar(this.size * (this.k || 1)); p.tick(dt); for (const m of this.mats) if (m.uniforms.own) m.uniforms.own.value = this.glowK; for (const m of this.lines) if (m.uniforms.width) m.uniforms.width.value = ink;
    // a curl of smoke doesn't come when it's called: it finds out a little later which way he went
    this.vel.copy(pos).sub(this.last).divideScalar(max(h, .001)); this.last.copy(pos); const c = cos(this.yaw), s = sin(this.yaw), fw = clamp(this.vel.x * s + this.vel.z * c, -6, 6), sd = clamp(this.vel.x * c - this.vel.z * s, -6, 6), up = clamp(this.sv, -8, 8); this.vx += ((-fw * .20 + up * .07 - this.cx) * 46 - this.vx * 5) * h; this.vz += ((sd * .20 - this.cz) * 46 - this.vz * 5) * h; this.cx += this.vx * h; this.cz += this.vz * h; const w = sin(p.t * 1.3) * .10, w2 = sin(p.t * 1.9 + 1) * .12;
    p.turn('curl0', clamp(this.cx * .5, -.6, .6), 0, clamp(this.cz * .5 + w * .5, -.6, .6)); p.turn('curl1', clamp(this.cx * .9 + w2 * .5, -.9, .9), 0, clamp(this.cz * .9 + w, -.9, .9)); p.turn('curl2', clamp(this.cx * 1.2 + w2, -1.2, 1.2), w * 2, clamp(this.cz * 1.2 + w * 1.6, -1.2, 1.2));
    PITCH.Qandil = PITCH.Somebody = clamp(1.02 / this.size ** .85, .24, 1.9);                   // big man, deep voice
  }
  off() { const { G } = this; this.root.removeFromParent(); if (G.guests.Qandil === this.p) { delete G.guests.Qandil; delete G.guests.Somebody; } }
}
