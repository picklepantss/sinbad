// Four legs that know where the ground is. A hoof comes down on a spot and stays on that spot while the rest of him goes past;
// then it is picked up and put down again, further on. Nothing here is told how fast he is going: it looks at how far he got.
// All sizes are for a goat; k makes it a cat.
import * as THREE from 'three';
const { sin, cos, PI, max, min, abs, hypot, atan2, sqrt, acos, asin, exp, floor } = Math, TAU = PI * 2, clamp = (x, a, b) => max(a, min(b, x)), ease = (a, b, k, dt) => a + (b - a) * (1 - exp(-k * dt)), wrap = a => a - floor(a), soft = u => u * u * (3 - 2 * u);
export const LEGS = ['BL', 'FL', 'BR', 'FR'];
// metres a second, strides a second, how much of a stride a hoof is down, how high it's picked up, up and down, rocking, and
// when the others come down after the left hind one: a walk is four beats, a trot is two, and after that he bounds
const GAITS = [[0, 1.0, .66, .05, .004, 0, .25, .5, .75], [1.2, 1.55, .60, .075, .012, 0, .25, .5, .75], [2.1, 2.1, .50, .10, .022, .01, .50, .5, 1], [4.0, 2.7, .39, .13, .034, .02, .50, .5, 1], [5.4, 2.6, .28, .16, .060, .13, .48, .14, .64], [8, 3.0, .22, .20, .085, .19, .50, .09, .60], [13, 4.0, .18, .20, .060, .17, .50, .09, .60]];
const pick = s => { let i = 0; while (i < GAITS.length - 2 && s > GAITS[i + 1][0]) i++; const a = GAITS[i], b = GAITS[i + 1], q = clamp((s - a[0]) / (b[0] - a[0]), 0, 1); return a.map((v, j) => v + (b[j] - v) * q); };
const M = new THREE.Matrix4(), N = new THREE.Matrix4(), K = new THREE.Matrix4(), P = new THREE.Vector3(), D = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler();
export class Gait {
  constructor(rig, k) {
    this.rig = rig; this.k = k; this.ph = Math.random(); this.vx = this.vz = this.w = this.s = this.by = this.bx = this.bz = this.gx = this.gy = this.acc = 0; this.off = [0, .25, .5, .75]; this.head = { y: 0, v: 0 }; this.ears = [0, 0, 0].map(() => ({ x: 0, v: 0 })); this.still = 9; this.tread = 0;
    const body = this.o = rig.b.body.at, mid = this.mid = rig.b.chest ? rig.b.chest.at.clone().sub(body) : null, sole = soles(rig); this.legs = LEGS.map((n, i) => { const up = rig.b['leg' + n].at, lo = rig.b['low' + n].at, f = sole[n], u = [lo.y - up.y, lo.z - up.z], l = [f.y - lo.y, f.z - lo.z]; return { n, i, fore: n[0] === 'F', hip: up.clone().sub(body), front: mid && n[0] === 'F' ? up.clone().sub(body).sub(mid) : null, rest: f.clone().setY(0), u, l, U: hypot(...u), L: hypot(...l), a0: (atan2(l[1], l[0]) - atan2(u[1], u[0]) + PI * 3) % TAU - PI, at: new THREE.Vector3(), from: new THREE.Vector3(), to: new THREE.Vector3(), down: true, t: 0, w: 0, x: 0, z: 0, k: 0, slide: 0, more: 0 }; });
  }
  // put him down somewhere: every hoof straight under its own corner
  reset() { const r = this.rig.root; r.updateMatrix(); this.par = r.parent; this.last = r.position.clone(); this.yaw = r.rotation.y; for (const l of this.legs) { this.floor(l.at.copy(l.rest).applyMatrix4(r.matrix), r.position.y); l.down = true; l.own = false; } this.still = 9; this.acc = this.w = 0; this.fresh = 1; }
  // how high the ground is there, if anybody has told us how to find out; a hoof doesn't feel about for the bottom of a well
  floor(p, y) { const f = this.rig.floor, h = f ? f(p.x, y, p.z) : null, k = this.k; p.y = h === null || abs(h - y) > .42 * k ? y : h; return p; }
  tick(dt, on, treadmill) {
    const { rig, k } = this, r = rig.root, p = r.position; if (dt <= 0) return; if (this.par !== r.parent || !this.last) this.reset(); r.updateMatrix(); const dx = p.x - this.last.x, dz = p.z - this.last.z, far = hypot(dx, dz), gone = far > max(.5, 26 * dt) || abs(p.y - this.last.y) > 1.6; this.last.copy(p); let dy = (r.rotation.y - this.yaw) % TAU; if (dy > PI) dy -= TAU; if (dy < -PI) dy += TAU; this.yaw = r.rotation.y; if (gone) { this.vx = this.vz = 0; return this.reset(); }
    let vx = dx / dt, vz = dz / dt; const S = sin(this.yaw), C = cos(this.yaw); this.tread = treadmill > .3 && hypot(vx, vz) < treadmill * .15 ? this.tread + dt : 0; if (this.tread > .1) { vx = S * treadmill; vz = C * treadmill; for (const l of this.legs) for (const q of l.down ? [l.at] : [l.at, l.from]) { q.x -= vx * dt; q.z -= vz * dt; } }      // going nowhere, on purpose
    const f0 = this.vx * S + this.vz * C; this.vx = ease(this.vx, vx, 22, dt); this.vz = ease(this.vz, vz, 22, dt); this.w = ease(this.w, dy / dt, 14, dt); const fw = this.vx * S + this.vz * C, v = hypot(this.vx, this.vz), s = v / sqrt(k), going = v > .14 * k || abs(this.w) > 1.1; this.acc = ease(this.acc, clamp((fw - f0) / dt, -40, 40), 9, dt); this.s = s; this.still = going ? 0 : this.still + dt;
    const g = this.g = pick(max(s, abs(this.w) * .22)), f = g[1] / sqrt(k), duty = g[2]; for (let i = 1; i < 4; i++) this.off[i] = ease(this.off[i], g[5 + i], 7, dt); if (going) this.ph = this.ph + f * dt; const ph = this.ph;
    if (!on) { for (const l of this.legs) { l.at.copy(l.rest).applyMatrix4(r.matrix); l.down = false; l.own = false; l.from.copy(l.at); l.t = .8; } }
    else {
      const busy = this.legs.some(l => l.own);
      for (const l of this.legs) {
        const q = wrap(ph - this.off[l.i]), under = P.copy(l.rest).applyMatrix4(r.matrix), away = hypot(l.at.x - under.x, l.at.z - under.z);
        if (l.down) { if (going ? q >= duty && q < .97 || away > .42 * k : away > (this.still > .12 ? .05 : .16) * k && !busy && !this.legs.some(o => !o.down)) { l.down = false; l.own = !going; l.t = 0; l.ask = 0; l.from.copy(l.at); l.up = max(g[3], .055) * k; l.q = q; } }
        if (!l.down) {
          let tau, lead; if (l.own && going) l.own = false; if (l.own) { l.t += dt / .17; tau = 0; lead = 0; } else if (going) { const left = q < duty * .5 && l.t > .3 ? 0 : 1 - q; l.t += (1 - l.t) * min(1, f * dt / max(left, .001)); if (left === 0) l.t = 1; tau = left / f; lead = duty / f * .5; } else { l.t += dt / .14; tau = lead = 0; }
          const a = this.w * tau, c = cos(a), n = sin(a), ux = under.x - p.x, uz = under.z - p.z, m = min(1, .33 * k / max(.001, v * lead)), brake = l.fore ? clamp(-this.acc * .006, 0, .10) * k : clamp(-this.acc * .004, 0, .10) * k; l.to.set(p.x + ux * c + uz * n + this.vx * (tau + lead * m) + S * brake, p.y, p.z + uz * c - ux * n + this.vz * (tau + lead * m) + C * brake); if (l.t >= (l.ask ? .62 : 0) && l.ask < 2 || !l.ask) { this.floor(l.to, p.y); l.y = l.to.y - p.y; l.ask = (l.ask || 0) + 1; } else l.to.y = p.y + l.y;
          const u = min(1, l.t), e = soft(min(1, u * 1.06)); l.at.lerpVectors(l.from, l.to, e); l.at.y = l.from.y + (l.to.y - l.from.y) * soft(min(1, u * 1.35)) + l.up * sin(PI * u ** .82) + max(0, l.to.y - l.from.y) * .35 * sin(PI * u);
          if (l.t >= .999) { l.down = true; l.own = false; l.at.copy(l.to); rig.onFoot && going && rig.onFoot(l, s); }
        }
      }
    }
    // what is under his front end and what is under his back end; and then everything on top of the legs
    N.copy(r.matrix).invert(); let fy = 0, by = 0, lr = 0; for (const l of this.legs) { const y = clamp(P.copy(l.down ? l.at : l.to.lengthSq() ? l.to : l.at).applyMatrix4(N).y, -.4 * k, .4 * k); l.fore ? fy += y / 2 : by += y / 2; lr += l.hip.x > 0 ? y / 2 : -y / 2; } if (!on) fy = by = lr = 0; const q0 = this.fresh ? 999 : 11; this.fresh = 0; this.gx = ease(this.gx, atan2(by - fy, .59 * k), q0, dt); this.gy = ease(this.gy, (fy + by) / 2 - abs(fy - by) * .16, q0, dt); this.gz = ease(this.gz || 0, clamp(atan2(lr, .23 * k), -.25, .25) * .5, q0, dt);
    const full = min(1, s / 1.2), run = clamp((s - 4.2) / 1.4, 0, 1), two = sin((ph * 2 + .02) * TAU), one = cos((ph - .40) * TAU); this.by = -(.012 + .032 * min(1, s / 3)) * k * full + (lerp(-cos((ph * 2 - .16) * TAU), one + .45 * cos((ph - .40) * 2 * TAU), run) * g[4]) * k * full; this.bx = -one * g[5] * run + two * .012 * full * (1 - run); const roll = full * (1 - run) * clamp(1.6 - s / 3, 0, 1); this.bz = -sin((ph + .1) * TAU) * .045 * roll;
    // his back: hollow when he's stretched out, round when his feet are all in one place, and round the corner before the rest of him
    this.turn = ease(this.turn || 0, clamp(this.w * .17, -.46, .46) * min(1, .35 + s / 3), 9, dt); this.cx = -one * .20 * run + .05 * run; this.by_ = -this.turn * .42 + sin((ph + .05) * TAU) * .050 * roll; this.cy = this.turn - sin((ph + .05) * TAU) * .085 * roll; this.bx += one * .05 * run;
    this.lunge = ease(this.lunge || 0, clamp(-this.acc * .011, -.15, .20), 10, dt); this.bank = ease(this.bank || 0, clamp(-fw * this.w * .016, -.20, .20), 8, dt);
  }
  // ears and tail: they get there after he does
  flop(dt, h) { const H = this.head; if (dt <= 0) return; const v = clamp((h - H.y) / dt, -9, 9); H.y = h; const a = clamp((v - H.v) / dt, -90, 90); H.v = v; for (let i = 0; i < 3; i++) { const e = this.ears[i], K = [210, 185, 130][i], c = [11, 10, 8][i]; for (let j = 0; j < 2; j++) { e.v += (-K * e.x - c * e.v - a * [.55, .62, .5][i]) * dt / 2; e.x = clamp(e.x + e.v * dt / 2, -.75, .75); } } }
  // hip, knee: which way they have to point for the hoof to be exactly there. by, bx, bz: where the barrel of him is just now
  solve(by, bx, yaw, bz, cx, cy) {
    N.copy(this.rig.root.matrix).invert(); Q.setFromEuler(E.set(bx, yaw, bz, 'XYZ')); const back = M.makeRotationFromQuaternion(Q).transpose(), k = this.k; Q.setFromEuler(E.set(cx, cy, 0, 'XYZ')); K.makeRotationFromQuaternion(Q).transpose();
    for (const l of this.legs) {
      const d = D.copy(l.at).applyMatrix4(N).sub(this.o); d.y -= by; d.applyMatrix4(back); if (l.front) d.sub(this.mid).applyMatrix4(K); const h = l.front || l.hip; let x = d.x - h.x, y = d.y - h.y, z = d.z - h.z; l.slide = clamp((z - l.u[1] - l.l[1]) * .22, -.06 * k, .06 * k); z -= l.slide; const full = (l.U + l.L) * .998; let len = hypot(x, y, z); l.more = clamp(len - full, 0, .05 * k); const U = l.U + l.more; len = min(len, (U + l.L) * .998);
      const c = clamp((len * len - U * U - l.L * l.L) / (2 * U * l.L), -.8, 1), g = l.fore ? acos(c) : -acos(c); l.k = g - l.a0; const kn = l.k, uy = l.u[0] * U / l.U, uz = l.u[1] * U / l.U, py = uy + l.l[0] * cos(kn) - l.l[1] * sin(kn), pz = uz + l.l[0] * sin(kn) + l.l[1] * cos(kn); l.z = clamp(asin(clamp(-x / py, -.9, .9)), -.6, .6); const yy = py * cos(l.z); l.x = atan2(z, y) - atan2(pz, yy); if (l.x > PI) l.x -= TAU; if (l.x < -PI) l.x += TAU;
    }
  }
}
const lerp = (a, b, t) => a + (b - a) * t;
// where the soles of his feet are, when he's standing the way he was made
function soles(rig) {
  const o = rig.meshes[0], K = o.skeleton, at = o.geometry.attributes, v = new THREE.Vector3(), out = {}; for (const n of LEGS) { const b = rig.b['low' + n], i = K.bones.indexOf(b.o), m = new THREE.Matrix4().multiplyMatrices(b.o.matrixWorld, K.boneInverses[i]), L = []; for (let j = 0; j < at.position.count; j++) { let w = 0; for (let q = 0; q < 4; q++) if (at.skinIndex.getComponent(j, q) === i) w += at.skinWeight.getComponent(j, q); if (w > .7) L.push(v.fromBufferAttribute(at.position, j).applyMatrix4(m).toArray()); } const lo = min(...L.map(q => q[1])), S = L.filter(q => q[1] < lo + .006); out[n] = S.length ? new THREE.Vector3(S.reduce((a, q) => a + q[0], 0) / S.length, lo, S.reduce((a, q) => a + q[2], 0) / S.length) : b.at.clone().setY(0); } return out;
}
