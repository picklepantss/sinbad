// Bodies: takes a Blender rig and lets hand-written acting bend it. All angles are in the figure's own
// axes (x to its left, y up, z forward), so acting reads like stage directions.
import * as THREE from 'three';
import { clone } from '../lib/addons.js';
import { cel, ink } from './paint.js';
import { Gait } from './gait.js';
const { sin, cos, PI, max, min, abs } = Math, TAU = PI * 2;
export const damp = (a, b, k, dt) => a + (b - a) * (1 - Math.exp(-k * dt));
export const dampAng = (a, b, k, dt) => { let d = (b - a) % TAU; if (d > PI) d -= TAU; if (d < -PI) d += TAU; return a + d * (1 - Math.exp(-k * dt)); };
export const lerp = (a, b, t) => a + (b - a) * t, clamp = (x, a = 0, b = 1) => max(a, min(b, x)), smooth = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
const E = new THREE.Euler(), Q = new THREE.Quaternion(), AX = new THREE.Vector3(), ARM = 42 * PI / 180;

export class Rig {
  constructor(src, face, opt = {}) {
    this.root = new THREE.Group(); const g = clone(src); g.position.set(0, 0, 0); g.traverse(o => { if (o.isMesh) o.visible = true; }); this.root.add(g); this.face = face; this.b = {}; this.p = {}; this.v = {};
    g.updateMatrixWorld(true); const inv = new THREE.Quaternion(); g.traverse(o => { if (o.isBone) { const n = o.userData.name || o.name; this.b[n] = { o, w: o.getWorldQuaternion(new THREE.Quaternion()), at: o.getWorldPosition(new THREE.Vector3()), rest: o.position.clone(), n }; } }); for (const k in this.b) { const b = this.b[k], p = Object.values(this.b).find(q => q.o === b.o.parent); b.a = p ? p.w.clone().invert() : o_inv(b.o.parent); b.local = b.o.position.clone(); b.pw = p ? p.w : null; }
    function o_inv(o) { return o.getWorldQuaternion(new THREE.Quaternion()).invert(); }
    this.meshes = []; this.few = []; const list = []; g.traverse(o => o.isSkinnedMesh && list.push(o)); list.sort((a, b) => a.name.endsWith('_lo') - b.name.endsWith('_lo')); for (const o of list) { const lo = o.name.endsWith('_lo'), defines = o.geometry.attributes._shade ? { DRAWN: 1 } : {}; o.material = lo ? this.mat : cel({ defines, face: face && face.tex, townlit: opt.townlit, front: opt.front, flanks: opt.goat, side: THREE.DoubleSide, shadowSide: THREE.BackSide, inside: true /* cloth has one, and somebody sitting down shows a bit of it */ }); o.castShadow = true; o.receiveShadow = true; o.frustumCulled = false; const h = new THREE.SkinnedMesh(o.geometry, lo ? this.meshes[1].material : ink({ width: opt.ink ?? 1, defines })); h.bind(o.skeleton, o.bindMatrix); h.frustumCulled = false; h.position.copy(o.position); h.quaternion.copy(o.quaternion); h.scale.copy(o.scale); o.parent.add(h); if (lo) { o.visible = h.visible = false; this.few.push(o, h); } else { this.meshes.push(o, h); this.mat = o.material; } }
    this.hipY = this.b.hips ? this.b.hips.local.clone() : null; this.hold = {}; this.sv = this.sq = this.up_ = 0;
    { const k = this.meshes[0]?.skeleton, i = k && this.b.head ? k.bones.indexOf(this.b.head.o) : -1; if (i >= 0) this.skull = new THREE.Matrix4().multiplyMatrices(this.b.head.o.matrixWorld, k.boneInverses[i]); }                 // from the way the head is stored to where it is
  }
  // a little rubber in everybody: they stretch on the way up and squash when they land, and the rest of the time you'd never know
  squash(v) { this.sv = clamp((this.sv || 0) + v, -5.5, 5.5); }
  still_() { this.sv = this.sq = 0; this.root.children[0].scale.set(1, 1, 1); }
  rubber(dt) { const up = this.air > 0 ? min(.075, abs(this.vy || 0) * .0105) : 0; if (!this.sv && !this.sq && !up) return; for (let i = 0; i < 2; i++) { this.sv += (-(this.sq || 0) * 300 - this.sv * 15) * dt / 2; this.sq = (this.sq || 0) + this.sv * dt / 2; } this.up_ = damp(this.up_ || 0, up, 14, dt); if (abs(this.sq) + abs(this.sv) * .05 + this.up_ < .001) this.sq = this.sv = this.up_ = 0; const s = clamp(this.sq + this.up_, -.20, .14); this.root.children[0].scale.set(1 - s * .55, 1 + s, 1 - s * .55); }
  // from across the square nobody can count your fingers
  near(v) { if (!this.few.length || v === !this.afar) return; this.afar = !v; for (const o of this.meshes) o.visible = v; for (const o of this.few) o.visible = !v; }
  turn(n, x = 0, y = 0, z = 0, order = 'XYZ') { const b = this.b[n]; if (!b) return; Q.setFromEuler(E.set(x, y, z, order)); b.o.quaternion.copy(b.a).multiply(Q).multiply(b.w); }
  hinge(n, axis, a) { const b = this.b[n]; if (!b) return; Q.setFromAxisAngle(axis, a); b.o.quaternion.copy(b.a).multiply(Q).multiply(b.w); }
  shift(n, x, y, z) { const b = this.b[n]; if (!b) return; AX.set(x, y, z).applyQuaternion(b.a); b.o.position.copy(b.local).add(AX); }
  attach(n, obj, x = 0, y = 0, z = 0) { const b = this.b[n]; if (obj.parent) obj.parent.remove(obj); const holder = new THREE.Group(); holder.quaternion.copy(b.w).invert(); AX.set(x, y, z).applyQuaternion(holder.quaternion); holder.position.copy(AX); holder.add(obj); b.o.add(holder); return holder; }
}

// ---------------------------------------------------------------- people
const KEYS = ['hy', 'hx', 'hz', 'hipX', 'hipY', 'hipZ', 'spX', 'spY', 'spZ', 'chX', 'chY', 'chZ', 'nkX', 'hdX', 'hdY', 'hdZ', 'aLx', 'aLy', 'aLz', 'aRx', 'aRy', 'aRz', 'eL', 'eR', 'wLx', 'wRx', 'wLz', 'wRz', 'lLx', 'lLz', 'lRx', 'lRz', 'kL', 'kR', 'fL', 'fR', 'lLy', 'lRy'];
const zero = () => Object.fromEntries(KEYS.map(k => [k, 0]));
export const work = { t: 0 };                                                  // one for everybody who is lifting the same thing
export class Person extends Rig {
  constructor(src, face, opt = {}) { super(src, face, opt); this.h = opt.h || 1.6; this.T = zero(); this.P = zero(); this.phase = Math.random() * 6; this.t = Math.random() * 20; this.act = opt.act || 'idle'; this.speed = 0; this.lookAt = null; this.yaw = 0; this.air = 0; this.talking = false; this.sw = [0, 0, 0, 0].map(() => ({ x: 0, z: 0, vx: 0, vz: 0 })); this.legLen = this.b.hips.rest.length(); this.hang = opt.hang ?? .56; this.paunch = opt.paunch || .1; this.gown = opt.gown || 1; }
  tick(dt) {
    dt = min(dt, .05); this.t += dt; const T = this.T, t = this.t, s = this.speed, h = this.h; for (const k of KEYS) T[k] = 0; this.sup = this.brisk = 0;
    // standing about: weight on one foot, breath in the chest
    const br = sin(t * 1.7), sway = sin(t * .53) * .5 + sin(t * .31 + 1) * .5; T.aLz = -this.hang; T.aRz = this.hang; T.aLx = .05 + br * .02; T.aRx = .05 - br * .015; T.eL = .28; T.eR = .28; T.chX = br * .018; T.spZ = sway * .03; T.hipZ = -sway * .035; T.hx = sway * .012 * h; T.hdZ = -sway * .03; T.hdY = sin(t * .37) * .10; T.lLz = .04 + sway * .035; T.lRz = -.04 + sway * .035; T.fL = 0;
    if (s > .05) {                                                                               // walking into running, one cycle per two steps
      const run = smooth(2.2, 4.4, s), st = lerp(.58, 1.18, run) * h / 1.36 * 1.12; this.phase += dt * s / st * PI * lerp(1.12, .92, run); const p = this.phase, k = min(1, s / 1.1), amp = lerp(.52, .86, run) * k; T.lLx = -sin(p) * amp - .10 * run; T.lRx = sin(p) * amp - .10 * run; T.kL = max(0, cos(p - .35)) * lerp(.85, 1.55, run) * k + .10 + run * .12; T.kR = max(0, -cos(p - .35)) * lerp(.85, 1.55, run) * k + .10 + run * .12; T.fL = sin(p + .4) * .25 * k; T.fR = -sin(p + .4) * .25 * k; if (this.gown < 1) { T.kL = .08 + (T.kL - .08) * this.gown; T.kR = .08 + (T.kR - .08) * this.gown; }
      const sg = lerp(.42, .95, run) * k; T.aLx = sin(p) * sg + .1; T.aRx = -sin(p) * sg + .1; T.eL = lerp(.35, 1.45, run); T.eR = T.eL; T.aLz += .10 * run; T.aRz -= .10 * run; T.spX = lerp(.04, .20, run) * k; T.chY = sin(p) * .16 * k; T.hipY = -sin(p) * .13 * k; T.hipZ = cos(p) * .05 * k; T.spZ = -cos(p) * .05 * k; T.hy = (abs(cos(p)) * lerp(.018, .05, run) - lerp(.012, .03, run)) * h * k * 1.2; T.hdX = -.10 * run - .02; T.hdY = -T.chY * .7; T.hdZ = 0; T.hx = 0; T.lLz = .02; T.lRz = -.02; if (this.limp) { T.kR = .06; T.fR = 0; T.lRz = -.02 - .10 * max(0, sin(p + .6)); T.hipZ += .10 * max(0, sin(p + .6)) * k; T.spZ -= .13 * max(0, -sin(p + .4)) * k; T.hy -= .02 * max(0, -sin(p)) * h; }
    }
    if (this.air > 0) { const u = this.vy > 0 ? 1 : 0; T.lLx = u ? -1.0 : -.45; T.kL = u ? 1.3 : .6; T.lRx = u ? .25 : .1; T.kR = u ? .7 : .35; T.aLz = u ? .5 : .85; T.aRz = -T.aLz; T.aLx = T.aRx = -.35; T.eL = T.eR = .5; T.spX = u ? .12 : -.02; T.hdX = u ? -.1 : .18; }
    if (this.skid > 0) { T.spX = -.34; T.chX = -.10; T.hdX = .16; T.lLx = -.72; T.lRx = -.30; T.kL = .22; T.kR = .55; T.fL = T.fR = -.35; T.hz = -.05 * h; T.hy = -.045 * h; T.aLz = 1.05; T.aRz = -1.05; T.aLx = T.aRx = .35; T.eL = T.eR = .3; T.hipY = T.chY = 0; }      // heels first
    const free = !(this.air > 0) && !(this.skid > 0), l0 = T.aLx, l1 = T.eL, r0 = T.aRx, r1 = T.eR, f = ACTS[this.act]; if (f && s < .3 && !(this.air > 0)) f.call(this, T, t, dt, this); if (this.over) this.over(T, t, dt);
    if (free) this.ease(T, t, dt, T.aLx === l0 && T.eL === l1 && !T.aLy, T.aRx === r0 && T.eR === r1 && !T.aRy);
    if (this.heart > 0) { const q = smooth(0, .35, this.heart) ; this.heart -= dt; this.put(T, 0, 'heart', q); T.hdX += .20 * q; T.spX += .06 * q; }      // good morning
    if (this.hang < .3) { const g = (.42 - this.hang) * .8; T.aLz += g * max(0, cos(T.aLx)); T.aRz -= g * max(0, cos(T.aRx)); }                 // arms go round a big belly, not through it
    if (this.talking && !this.still) { const q = t * 5.2; T.hdX += sin(q) * .055; T.hdZ += sin(q * .61) * .05; T.chX += sin(q * .5) * .02; }
    if (this.lookAt) { this.root.updateWorldMatrix(true, false); const v = AX.copy(this.lookAt).applyMatrix4(M4.copy(this.root.matrixWorld).invert()); let y = Math.atan2(v.x, v.z), d = Math.hypot(v.x, v.z), x = -Math.atan2(v.y - this.h * .86, d); const back = abs(y) > 2.1; y = back ? 0 : clamp(y, -1.15, 1.15) * (1 - .85 * this.sup); x = back ? 0 : clamp(x, -.55, .5); T.hdY = y * .62 + (T.hdY - 0) * .2; T.hdX = x * .8 + T.hdX * .5; T.chY += y * .22; if (this.face) { this.face.look[0] = clamp(y * .7, -1, 1); this.face.look[1] = clamp(-x * 1.4, -1, 1); } } else if (this.face && !this.eyes) { this.face.look[0] = clamp(sin(t * .37) * .5, -1, 1); this.face.look[1] = 0; }
    const P = this.P, kk = this.snap ? 40 : this.air > 0 ? 16 : s > .3 ? 22 : this.brisk || 9; for (const k of KEYS) P[k] = damp(P[k], T[k], kk, dt); this.pose(dt); this.rubber(dt); if (this.face) this.face.tick(dt, this.talking);
  }
  // Nobody stands on both feet. One of them has the weight, the other knee has gone soft, the hips go one way and the shoulders
  // the other, and after a while it's the other foot's turn. And arms with nothing to do hang with the thumbs in front
  ease(T, t, dt, l, r) {
    const s = this.speed, h = this.h, still = s < .3 && (!ACTS[this.act] || EASY.has(this.act)), q = this.easy = damp(this.easy || 0, still ? 1 : 0, 7, dt), turn = .62 - .25 * smooth(2, 4.2, s); if (l) T.aLy = -turn; if (r) T.aRy = turn; if (q < .01) return;
    const w = Math.tanh(4 * sin(t * .42 / Math.sqrt(h) + (this.foot ??= h * 40))) * q * (1 - 3.4 * clamp(this.paunch - .1, 0, .2)), a = max(0, w), b = max(0, -w), tilt = .085 * w, hx = .024 * h * w; T.hx += hx; T.hipZ += tilt; T.spZ -= tilt * 1.65; T.hdZ += tilt * .45; T.hipY += .10 * w; T.chY -= .08 * w; T.hdY -= .02 * w;
    T.lLz -= tilt + hx / this.legLen; T.lRz -= tilt + hx / this.legLen; T.lLy -= .10 * w - .30 * b; T.lRy -= .10 * w + .30 * a; T.lRx -= .22 * a; T.kR += .36 * a; T.fR -= .13 * a; T.lRz -= .05 * a; T.lLx -= .22 * b; T.kL += .36 * b; T.fL -= .13 * b; T.lLz += .05 * b;
    if (l) { T.aLx += .05 * a - .14 * b; T.eL += .20 * b; } if (r) { T.aRx += .05 * b - .14 * a; T.eR += .20 * a; }
  }
  // How to bring what is in your right hand to your own mouth. Arms, heads and shoulders come in all sizes, so everybody
  // works it out once, the first time: the four angles that end nearest to your lips, without lifting the elbow for nothing
  get lips() {
    if (this.lips_) return this.lips_; const { armR, foreR, handR, neck, head } = this.b, V = () => new THREE.Vector3(), o = this.meshes[0].geometry.attributes, down = .5 - (this.face?.o.mouthY ?? -.55) / 2, a = V(), up = [-9], dn = [9]; let hi = null, lo = null;
    for (let i = 0; i < o.position.count; i++) { const u = o.uv.getX(i), v = o.uv.getY(i); if (u < .02 || abs(u - .5) > .09) continue; if (v <= down && v > up[0]) { up[0] = v; hi = i; } if (v >= down && v < dn[0]) { dn[0] = v; lo = i; } } if (hi === null) hi = lo; if (lo === null) lo = hi;
    const lips = V().fromBufferAttribute(o.position, hi).lerp(a.fromBufferAttribute(o.position, lo), hi === lo ? 0 : (down - up[0]) / (dn[0] - up[0])).applyMatrix4(this.skull); lips.x = 0; for (const [b, k] of [[head, -.07], [neck, -.03]]) lips.sub(b.at).applyAxisAngle(AX.set(1, 0, 0), k).add(b.at); lips.z += .012;
    this.mouth = lips; const arm = foreR.at.clone().sub(armR.at), fore = handR.at.clone().sub(foreR.at).add(a.set(0, -.065 * this.h / 1.5, .035 + .060)), hinge = V().set(cos(ARM), -sin(ARM), 0), g = this.hang < .3 ? (.42 - this.hang) * .8 : 0, c = V(), s0 = [-.95, .4, .5, 2.1], far = s => { c.copy(fore).applyAxisAngle(hinge, -s[3]).add(arm).applyEuler(E.set(s[0], s[1], s[2] - g * max(0, cos(s[0])), 'XYZ')).add(armR.at); return c.distanceToSquared(lips) + .0012 * ((s[0] - s0[0]) ** 2 + (s[1] - s0[1]) ** 2 + (s[2] - s0[2]) ** 2 + (s[3] - s0[3]) ** 2); };
    let s = s0, d = far(s); for (let k = .24; k > .004;) { let best = null; for (let i = 0; i < 8; i++) { const n = [...s]; n[i >> 1] += i & 1 ? k : -k; n[3] = min(2.5, n[3]); const e = far(n); if (e < d) { d = e; best = n; } } if (best) s = best; else k /= 2; }
    return this.lips_ = s;
  }
  // q: 0 with the glass in front of you, 1 at your lips
  drink(T, q, x, y, z, e) { const L = this.lips; T.aRx = lerp(x, L[0], q); T.aRy = lerp(y, L[1], q); T.aRz = lerp(z, L[2], q); T.eR = lerp(e, L[3], q); this.sup = q; }
  // where your own front, side and back are, this far up
  girth(y) {
    const v = new THREE.Vector3(); if (!this.trunk) { const o = this.meshes[0], g = o.geometry.attributes, limb = o.skeleton.bones.map(b => /^(arm|fore|hand|head|neck|braid)/.test(b.userData.name || b.name)), l = this.trunk = []; for (let i = 0; i < g.position.count; i++) { let w = 0; for (let k = 0; k < 4; k++) if (limb[g.skinIndex.getComponent(i, k)]) w += g.skinWeight.getComponent(i, k); if (w < .3) { v.fromBufferAttribute(g.position, i).applyMatrix4(this.skull); l.push([v.y, abs(v.x), v.z]); } } }
    const g = { side: 0, front: 0, back: 0 }; for (const [b, x, z] of this.trunk) if (abs(b - y) < .035 * this.h) { g.side = max(g.side, x); g.front = max(g.front, z); g.back = min(g.back, z); } return g;
  }
  // The four angles that put the palm of your left hand there, on you and nobody else (your right hand is the same thing in
  // a mirror). Worked out once and kept
  fit(n) {
    const kept = (this.grips ??= {})[n]; if (kept) return kept; const [x, y, z, on, ex, ey, ez] = GRIPS[n], h = this.h, V = () => new THREE.Vector3(), { armL, foreL, handL } = this.b, sh = armL.at, up = u => sh.y + (u - .77) * h, g = this.girth(up(y)), at = V().set(x * h, up(y), sh.z + z * h), el = V().set(ex * h, up(ey), sh.z + ez * h); el.x = max(el.x, this.girth(el.y).side + .05 * h);
    if (on === 'side') at.x += g.side; else if (on === 'back') { at.z = g.back - z * h; at.x = max(at.x, g.side - .10 * h); } else if (on === 'front') { at.z = g.front + z * h; at.x = max(at.x, (g.front - .16 * h) * .6); } else if (on === 'chin') { this.lips; at.y = this.mouth.y + y * h; at.z = this.mouth.z + z * h; } else if (on !== 'head') at.z = max(at.z, g.front + .05 * h);
    const arm = foreL.at.clone().sub(sh), fore = handL.at.clone().sub(foreL.at); fore.setLength(fore.length() + .045 * h); const hinge = V().set(cos(ARM), sin(ARM), 0), out = this.hang < .3 ? (.42 - this.hang) * .8 : 0, c = V(), e = V(), far = s => { E.set(s[0], s[1], s[2] + out * max(0, cos(s[0])), 'XYZ'); e.copy(arm).applyEuler(E).add(sh); c.copy(fore).applyAxisAngle(hinge, -s[3]).add(arm).applyEuler(E).add(sh); return c.distanceToSquared(at) + .07 * e.distanceToSquared(el) + .00012 * (s[0] ** 2 + s[1] ** 2 + s[2] ** 2); };
    let best = null, low = 9; for (const s0 of [[-.5, -.8, -.6, 1.5], [.5, -1, -.3, 1.4], [.5, .9, 0, 1.2], [-.9, -.3, -.5, 1.4]]) { let s = s0, d = far(s); for (let k = .3; k > .004;) { let to = null; for (let i = 0; i < 8; i++) { const n = [...s]; n[i >> 1] += i & 1 ? k : -k; n[3] = clamp(n[3], 0, 2.4); const f = far(n); if (f < d) { d = f; to = n; } } if (to) s = to; else k /= 2; } if (d < low) { low = d; best = s; } }
    return this.grips[n] = best;
  }
  // one hand or both, to where they belong
  put(T, l, r = l, q = 1) { if (l) { const a = this.fit(l); T.aLx = lerp(T.aLx, a[0], q); T.aLy = lerp(T.aLy, a[1], q); T.aLz = lerp(T.aLz, a[2], q); T.eL = lerp(T.eL, a[3], q); } if (r) { const a = this.fit(r); T.aRx = lerp(T.aRx, a[0], q); T.aRy = lerp(T.aRy, -a[1], q); T.aRz = lerp(T.aRz, -a[2], q); T.eR = lerp(T.eR, a[3], q); } }
  pose(dt) {
    const P = this.P; this.shift('hips', P.hx, P.hy, P.hz); this.turn('hips', P.hipX, P.hipY, P.hipZ); this.turn('spine', P.spX, P.spY, P.spZ); this.turn('chest', P.chX, P.chY, P.chZ); this.turn('neck', P.nkX + P.hdX * .3, P.hdY * .3, P.hdZ * .3); this.turn('head', P.hdX * .7, P.hdY * .7, P.hdZ * .7);
    this.turn('armL', P.aLx, P.aLy, P.aLz); this.turn('armR', P.aRx, P.aRy, P.aRz); this.hinge('foreL', AX.set(cos(ARM), sin(ARM), 0), -P.eL); this.hinge('foreR', AX.set(cos(ARM), -sin(ARM), 0), -P.eR); this.turn('handL', P.wLx, 0, P.wLz); this.turn('handR', P.wRx, 0, P.wRz);
    this.turn('thighL', P.lLx, P.lLy, P.lLz); this.turn('thighR', P.lRx, P.lRy, P.lRz); this.turn('shinL', P.kL); this.turn('shinR', P.kR); this.turn('footL', P.fL); this.turn('footR', P.fR);
    if (this.b.braid0) {                                                                         // the braid swings behind the movement; the bell on it rings when it swings hard
      const yawV = clamp(((this.yaw - (this.lastYaw ?? this.yaw)) % TAU) / max(dt, .001), -9, 9); this.lastYaw = this.yaw; const push = this.speed * .13 + (this.air > 0 ? -this.vy * .10 : 0) + sin(this.phase * 2) * min(1, this.speed * .3) * .16; let hit = 0; this.sw.forEach((q, i) => { const tx = clamp(push * (.5 + i * .16), -.75, .85) - P.hdX * .7 * (i === 0), tz = clamp(yawV * .07 * (1 + i * .3), -.6, .6) + sin(this.t * 1.3 - i * .7) * .02; q.vx += (tx - q.x) * 90 * dt; q.vz += (tz - q.z) * 70 * dt; q.vx *= Math.exp(-7 * dt); q.vz *= Math.exp(-6 * dt); q.x += q.vx * dt; q.z += q.vz * dt; if (i === 3) hit = Math.hypot(q.vx, q.vz); this.turn('braid' + i, q.x, 0, q.z); }); this.jingle = hit;
    }
  }
}
const M4 = new THREE.Matrix4();
// ---- stage directions. T is the target pose; everything is smoothed afterwards.
const EASY = new Set(['idle', 'hips', 'folded', 'sip', 'wave', 'point', 'shrug', 'think', 'laugh', 'show', 'lantern', 'hold', 'tray', 'stand', 'gaze', 'far', 'sell', 'sing', 'teach', 'tellStand', 'gasp', 'wipe', 'cast']);
const mix = (a, b, k) => a.map((v, i) => lerp(v, b[i], k)), round = p => smooth(.12, .21, p.paunch);
// what you do with your hands when you aren't doing anything with them: in your lap, folded, on your knees. With a belly
// there isn't much of a lap, and they go on top of that
const REST = [[-.22, -.50, .95, -.95], [-.26, -.42, 1.12, -1.15], [-.40, -.50, .55, -.30]], LAP = [[-.28, .02, .95, -1.2], [-.34, .02, 1.05, -1.25], [-.40, -.50, .55, -.30]];
const rest = (p, T, i) => { const [x, z, e, y] = p.lap ??= mix(REST[i % 3], LAP[i % 3], round(p)); arms(T, x, z, e); T.aLy = y; T.aRy = -y; };
// Where hands go: [out from the middle, up, forward], in parts of your own height (shoulders are at .77), measured from your
// side, your back, your front or your lips, or else from your shoulders; and where the elbow is meanwhile
const GRIPS = {
  hip: [.0, .57, .015, 'side', .20, .67, -.05], back: [.02, .53, .012, 'back', .20, .62, -.07], heart: [-.015, .715, .012, 'front', .19, .64, .05], chin: [.012, -.055, .004, 'chin', .13, .64, .13], tum: [.045, .61, .01, 'front', .20, .64, .0], under: [-.05, .665, .015, 'front', .18, .66, .04], fold: [-.075, .69, .012, 'front', .17, .66, .05], over: [-.06, .715, .035, 'front', .17, .67, .06],
  dough: [.055, .60, .21, '', .20, .64, .06], cloth: [.06, .55, .22, '', .20, .62, .10], page: [.075, .655, .20, '', .19, .62, .06], pen: [.035, .70, .20, '', .18, .64, .07], thread: [.045, .65, .17, '', .19, .62, .05], rail: [.08, .64, .19, '', .22, .66, .03], shin: [.028, .575, .245, '', .20, .62, .10], helm: [.215, .585, .125, '', .235, .65, -.02], clap: [.006, .73, .20, '', .18, .64, .07], ears: [.150, .905, -.03, 'head', .27, .80, .02], part: [.105, .73, .19, '', .21, .65, .05],
};
const arms = (T, lx, lz, el, rx = lx, rz = -lz, er = el) => { T.aLx = lx; T.aLz = lz; T.eL = el; T.aRx = rx; T.aRz = rz; T.eR = er; };
export const ACTS = {
  idle() {},
  hips(T, t) { this.put(T, 'hip'); T.chX = -.05; T.hdZ = sin(t * .5) * .05; },
  folded(T, t) { this.put(T, 'fold', 'over'); T.chX = -.03 + sin(t * 1.7) * .015; },
  // something in one hand, and the hand goes up
  sip(T, t) { const q = smooth(-.3, .5, sin(t * 3.4)); this.drink(T, q, -.70, .12, .46, .95); T.hdX = lerp(.10, -.10, q); T.spX = .04; },
  wave(T, t) { T.aRz = -1.75; T.aRx = -.1; T.eR = .7 + sin(t * 9) * .35; T.hdZ = -.1; T.chZ = .05; },
  waveBig(T, t) { T.aRz = -1.95 + sin(t * 8) * .3; T.eR = .15; T.aLz = 1.4 + sin(t * 8) * .3; T.eL = .2; T.hy = abs(sin(t * 8)) * .03; },
  point(T) { T.aRx = -1.35; T.aRz = .35; T.eR = .1; T.chY = .12; this.put(T, 'hip', 0); },
  shrug(T, t) { const k = .5 + .5 * sin(t * 2.2); arms(T, -.35, -.2 + .15 * k, 1.35); T.aLy = .7; T.aRy = -.7; T.hdZ = .14; T.hy = .01; },
  // somebody's hand, or whatever it is they've got. pump: up and down
  grip(T, t) { const q = this.pump ? sin(t * 15) : 0; this.put(T, 'hip', 0); T.aRx = -1.12 - .22 * q; T.aRy = .05; T.aRz = .12; T.eR = .42 + .18 * q; T.spX = .07; T.chY = .16; T.hdX = .05 * q; T.hy = -.012 * this.h * (1 + q); },
  // the same, behind your own back, without looking
  behind(T, t) { const q = this.pump ? sin(t * 15) : 0; this.put(T, 'hip', 0); T.aRx = .92 + .10 * q; T.aRz = .22; T.eR = .06 + .06 * q; T.chY = -.14; T.spX = .05; T.hdX = -.04; },
  // one hand each, and neither of them letting go
  between(T, t) { const q = sin(t * 2.7); T.aLz = .62 + .06 * q; T.aRz = -.62 + .06 * q; T.aLx = T.aRx = -.10; T.eL = T.eR = .06; T.spZ = .07 * q; T.hipZ = -.05 * q; T.hdZ = -.06 * q; T.hdY = .5 * sin(t * 1.35); },
  // at the end of a rope with something at the other end of it. pull: how hard
  heave(T, t) { const k = this.pull || 0; arms(T, lerp(-.95, -1.30, k), -.16, lerp(.75, .12, k), lerp(-1.05, -1.38, k), .10, lerp(.95, .28, k)); T.spX = lerp(.02, -.34, k); T.chX = -.06 * k; T.hz = -.16 * k * this.h; T.hy = -(.03 + .07 * k) * this.h; T.lLx = lerp(-.20, -.85, k); T.kL = lerp(.25, .18, k); T.lRx = lerp(.10, -.42, k); T.kR = lerp(.2, .62, k); T.fL = T.fR = -.3 * k; T.hdX = .16 * k + .03 * sin(t * 40) * k; },
  think(T, t) { this.put(T, 'under', 'chin'); T.hdZ = .12; T.hdX = .05 + sin(t * .8) * .04; },
  laugh(T, t) { const q = abs(sin(t * 7)); this.put(T, 'tum'); T.spX = .10 - q * .10; T.hdX = -.28 + q * .16; T.hy = -.02 * q; },
  gasp(T, t) { arms(T, -.95, -.55, 2.1); T.spX = -.12; T.hdX = -.08; T.hz = -.03; T.chX = -.06 + sin(t * 22) * .004; },
  despair(T, t) { arms(T, -1.9, .1, 2.0); T.aLy = -.4; T.aRy = .4; T.hdX = .22; T.spX = .12; T.hdZ = sin(t * 3) * .06; },
  show(T, t) { arms(T, -.75, -.2, .75); T.aLy = .35; T.aRy = -.35; T.chX = -.03; T.hdX = sin(t * 1.2) * .03; },
  lantern(T) { T.aRx = -1.0; T.aRz = .40; T.eR = .55; T.chY = .06; },
  hold(T) { arms(T, -.72, -.62, 1.0); },
  tray(T, t) { T.aRx = -.55; T.aRz = .40; T.eR = 1.35; T.wRx = -.6; T.aLx = .45; T.aLz = -.15; T.eL = 1.5; T.hdZ = sin(t * .9) * .05; },
  carry(T) { arms(T, -.6, 1.70, 1.0); T.chX = -.04; T.hdX = 0; T.hdY = 0; T.hdZ = 0; },
  sit(T, t) { T.hy = -this.b.hips.rest.y + (this.legLen * .22); T.lLx = -1.35; T.lRx = -1.35; T.lLz = .42; T.lRz = -.42; T.lLy = .62; T.lRy = -.62; T.kL = 2.15; T.kR = 2.15; T.spX = .10; T.hipX = -.12; arms(T, -.55, -.50, .85); if (this.act === 'sit' || this.act === 'listen') rest(this, T, Math.floor(this.h * 97)); T.hz = -.02; T.hdX = -.04 + sin(t * .7) * .03; },
  sitLamp(T, t) { ACTS.sit.call(this, T, t); arms(T, -.78, -.30, 1.05); T.hdX = .20 + sin(t * .8) * .03; T.chX = .05; },
  sitTea(T, t) { ACTS.sit.call(this, T, t); if (!this.cupG?.visible) return rest(this, T, 0); const q = smooth(.6, 1, sin(t * .6)); T.aLx = -.30; T.aLy = -.70; T.aLz = -.50; T.eL = .70; this.drink(T, q, -.50, .10, .56, 1.15); T.hdX = lerp(.04, -.10, q); },
  // up on the seat with a lap, and far enough forward for the knees to clear the edge, however short the legs
  sitEdge(T, t) { const th = this.b.shinL.rest.length(); T.hy = -this.b.hips.rest.y * .92 + (this.gown < 1 ? .062 : .030) * this.h / 1.6; T.hz = clamp((this.edge ?? 0) + .05 - th, 0, .34); T.lLx = -1.45; T.lRx = -1.45; T.kL = 1.35 + sin(t * 1.9) * .16; T.kR = 1.35 - sin(t * 1.9) * .16; T.lLz = .08; T.lRz = -.08; arms(T, .30, -.30, .1); T.spX = .10; },
  doze(T, t) { ACTS.sitEdge.call(this, T, t); T.spX = .24 + sin(t * .9) * .03; T.hdX = .42 + sin(t * .9 + .4) * .05; T.kL = 1.35; T.kR = 1.3; arms(T, -.7, -.62, .9); },
  sail(T, t) { T.hy = -this.b.hips.rest.y + this.legLen * .36; T.lLx = -1.45; T.lRx = -1.30; T.lLz = .24; T.lRz = -.2; T.kL = 1.45; T.kR = 1.15; T.aRx = .35 + (this.steer || 0) * .5; T.aRz = .25; T.eR = .7; T.aLx = -1.05; T.aLz = -.1; T.eL = .75; T.spX = -.10; T.chY = -.10; T.hdX = -.05; T.hdZ = -(this.steer || 0) * .16; T.spZ = -(this.steer || 0) * .14; },
  spice(T, t) { const k = (t * .55) % 7; if (k > 5.4 && k < 6.5) { const q = smooth(5.4, 6.3, k); T.hdX = -.45 * q; T.spX = -.22 * q; arms(T, -.9 * q, -.5, 1.2 + .6 * q); this.face.set('sneeze'); } else if (k >= 6.5 && k < 6.9) { T.hdX = .65; T.spX = .55; arms(T, .5, -.3, .4); this.face.set('ow'); if (!this.snz) { this.snz = 1; this.onSneeze && this.onSneeze(); } } else { this.snz = 0; if (!this.busy) this.face.set('calm'); T.aRx = -.75 + sin(t * 2.4) * .14; T.aRz = .3 + cos(t * 2.4) * .14; T.eR = .75; T.aLx = -.6; T.aLz = -.3; T.eL = .8; T.hdX = .18; } },
  bread(T, t) { const k = (t * .7) % 1, q = sin(k * PI); arms(T, -1.0 - .5 * q, -.45, 1.15 - .5 * q); T.hdX = -.05 - .28 * q; T.spX = .06 - .08 * q; this.toss = q; },
  stargaze(T, t) { T.spX = .42; T.hdX = -.05; T.nkX = -.1; T.hz = -.06; arms(T, -1.15, -.42, 1.25, -1.0, .38, 1.4); T.kL = .2; T.kR = .2; T.lLx = -.12; T.lRx = -.12; T.hdZ = .10 + sin(t * .4) * .06; },
  sell(T, t) { const k = sin(t * .8); T.aRx = -.95; T.aRz = .1 - .55 * k; T.eR = .45; this.put(T, 'hip', 0); T.chY = k * .22; T.hdY = k * .3; T.hdZ = .05; },
  polish(T, t) { this.put(T, 'thread', 'pen'); T.aRx += sin(t * 7) * .07; T.aRz += cos(t * 7) * .06; T.hdX = .26; T.hdZ = .08; },
  lie(T, t) { T.hy = -this.b.hips.rest.y + .10 * this.h; T.hipX = -1.45; T.lLx = .0; T.lRx = -.35; T.kL = .1; T.kR = .8; arms(T, -2.4, .3, 1.7); T.hdX = .3; T.chX = sin(t) * .03; },
  // in bed, with your legs still in it: a stretch first, and then nothing much
  sitBed(T, t) { const q = smooth(.05, .45, t) * smooth(1.7, 1.1, t); T.hy = -this.b.hips.rest.y + .10 * this.h; T.hipX = -.10; T.lLx = -1.48; T.lRx = -1.44; T.lLz = .07; T.lRz = -.10; T.kL = .10; T.kR = .16; arms(T, -.50, -.12, .62); T.aLy = -.4; T.aRy = .4; T.spX = .16; T.chX = .06; T.hdX = -.04 + sin(t * .7) * .03; T.hdZ = .10 * smooth(1.2, 2.4, t); T.aLx = lerp(T.aLx, -2.75, q); T.aRx = lerp(T.aRx, -2.6, q); T.aLz = lerp(T.aLz, .42, q); T.aRz = lerp(T.aRz, -.30, q); T.eL = lerp(T.eL, .35, q); T.eR = lerp(T.eR, .9, q); T.spX = lerp(T.spX, -.10, q); T.hdX = lerp(T.hdX, -.30, q); },
  // both hands on a tiller, and your feet well apart
  helm(T, t) { const s = this.steer || 0; this.put(T, 'hip', 'helm'); T.aRz -= s * .22; T.lLz = .18; T.lRz = -.18; T.kL = .14; T.kR = .14; T.lLx = T.lRx = -.08; T.hy = -.015 + sin(t * 1.5) * .008; T.spX = .04; T.spZ = -s * .16; T.chY = -s * .20 - .12; T.hdX = -.08; T.hdZ = -s * .08; T.hdY = .10 - s * .1; },
  // on your bottom, going down a dune: heels up, arms out, and lean the way you want to go
  // hand over hand; steer is how far along the pull she is
  shimmy(T) { const s = sin(this.steer || 0); arms(T, -2.35 - .55 * s, .06, .55 - .42 * s, -2.35 + .55 * s, -.06, .55 + .42 * s); T.lLx = -.80 - .42 * s; T.kL = 1.30 + .40 * s; T.lRx = -.80 + .42 * s; T.kR = 1.30 - .40 * s; T.lLz = .15; T.lRz = -.15; T.spX = .12; T.spZ = .07 * s; T.chY = .10 * s; T.hdX = -.42; T.fL = T.fR = .25; },
  sled(T, t) { const s = this.steer || 0, u = this.fl = damp(this.fl || 0, this.up || 0, 10, 1 / 60); T.hy = -this.b.hips.rest.y + .085 * this.h; T.hipX = -.20; T.lLx = -1.42 + .10 * sin(t * 11) - .3 * u; T.lRx = -1.36 + .10 * sin(t * 11 + 2) - .2 * u; T.lLz = .16; T.lRz = -.20; T.kL = .26 + .3 * u; T.kR = .34 + .4 * u; T.fL = T.fR = -.3; arms(T, .30 - 1.1 * u, .95 + .22 * sin(t * 3.1) + s * .35 + 1.0 * u, .32, .30 - 1.1 * u, -.95 + .22 * sin(t * 2.7) + s * .35 - 1.0 * u, .32); T.spX = -.02; T.spZ = -s * .26; T.chX = .06; T.hdX = -.04; T.hdZ = -s * .12; },
  // on the ground with your arms round your knees, looking at something a long way off
  sitKnees(T, t) { T.hy = -this.b.hips.rest.y + .085 * this.h; T.hipX = .02; T.lLx = -2.30; T.lRx = -2.36; T.lLz = .07; T.lRz = -.07; T.kL = 1.95; T.kR = 2.02; T.fL = T.fR = .32; this.put(T, 'shin'); T.spX = .20; T.chX = .06 + sin(t * 1.1) * .012; T.hdX = -.22 + sin(t * .23) * .05; T.hdY = sin(t * .13) * .16; },
  sitLie(T, t) { ACTS.lie.call(this, T, t); },
  reach(T) { arms(T, -1.75, -.25, .15); T.hdX = -.25; T.spX = -.08; T.hy = .02; },
  hug(T) { arms(T, -1.05, -.55, .85); T.hdZ = .12; T.spX = .12; },
  // down for something, and up again
  pick(T, t) { T.spX = .78; T.chX = .26; T.hdX = -.10; T.lLx = -.92; T.lRx = -.62; T.kL = 1.15; T.kR = 1.05; T.hy = -.17 * this.h; T.hz = -.05 * this.h; T.aRx = -1.05; T.aRz = .10; T.eR = .12; T.aLx = .25; T.aLz = -.45; T.eL = .5; },
  // ---- heavy work, which goes better to a tune
  // reach along the rope, and lean on it
  haul(T) { const u = work.t % 1, q = smooth(.02, .26, u) * (1 - smooth(.56, .94, u)), h = this.h; this.brisk = 15; arms(T, lerp(-1.22, -.52, q), lerp(-.02, -.20, q), lerp(.14, 1.12, q), lerp(-1.02, -.20, q), lerp(-.02, .20, q), lerp(.30, 1.34, q)); T.spX = lerp(.30, -.32, q); T.chY = lerp(-.12, .06, q); T.hz = lerp(.05, -.15, q) * h; T.hy = -.055 * h; T.lLx = lerp(-.42, -.62, q); T.kL = lerp(.62, .12, q); T.fL = lerp(.0, -.30, q); T.lRx = lerp(.12, -.12, q); T.kR = lerp(.18, .72, q); T.lLz = .10; T.lRz = -.14; T.hdX = lerp(-.24, .10, q); },
  // one of two, on the same peg. `beat` says which
  hammer(T) { const u = (work.t * 2 + (this.beat || 0)) % 1, up = smooth(.12, .66, u) * (1 - smooth(.87, .97, u)); this.brisk = 26; arms(T, -.80, .04, .30, lerp(-.74, -2.55, up), lerp(-.06, .34, up), lerp(.18, 1.25, up)); T.spX = lerp(.26, -.06, up); T.chY = lerp(-.12, .30, up); T.hdX = lerp(.10, .02, up); T.lLx = -.24; T.lRx = .16; T.kL = .22; T.kR = .10; T.hy = -.02 * this.h; },
  paint(T, t) { const q = sin(t * 2.1), r = sin(t * .43); arms(T, -.62, .10, 1.30, lerp(-1.62, -.98, .5 + .5 * q), .06 + .10 * r, lerp(.55, .32, .5 + .5 * q)); T.spX = .08 - .05 * q; T.chY = .10 * r; T.hdX = -.06 + .10 * q; T.hdZ = .06; T.lLx = -.10; T.kL = .10; },
  plane(T) { const u = work.t % 1, q = smooth(.05, .48, u) * (1 - smooth(.55, .96, u)); this.brisk = 14; arms(T, lerp(-.72, -1.12, q), -.10, lerp(1.10, .34, q), lerp(-.62, -1.05, q), .12, lerp(1.30, .46, q)); T.spX = lerp(.26, .52, q); T.hz = lerp(-.06, .08, q) * this.h; T.lLx = -.46; T.kL = lerp(.30, .62, q); T.lRx = .34; T.kR = .16; T.hy = -.05 * this.h; T.hdX = .12; this.shove = q; },
  // that's that
  wipe(T, t) { const q = sin(t * 1.9); T.aRx = -1.62; T.aRz = .52 + .16 * q; T.eR = 2.02; this.put(T, 'hip', 0); T.chX = -.08; T.hdX = -.08; T.hdZ = .06 * q; T.spX = -.05; },
  // the rope went slack
  plop(T, t) { const q = abs(sin(t * 6.4)) * smooth(.9, 1.6, t); T.hy = -this.b.hips.rest.y + .092 * this.h; T.hipX = -.16; T.lLx = -1.40; T.lRx = -1.32; T.lLz = .24; T.lRz = -.28; T.kL = .30; T.kR = .46; T.fL = T.fR = -.2; arms(T, .72, -.34, .16); T.spX = -.10 - .06 * q; T.hdX = -.10 - .18 * q; T.chX = .05 * q; },
  hop(T, t) { const q = abs(sin(t * 6)); T.hy = q * .10; arms(T, -.3, .9 + q * .5, .7); T.kL = T.kR = .5 * (1 - q); T.lLx = T.lRx = -.28 * (1 - q); },
  // astride a goat: knees out, a fistful of neckerchief, and a bounce for every stride
  ride(T, t) { const r = this.rs || 0, p = this.rp || 0, u = this.ru || 0; T.lLx = T.lRx = -.80 - .15 * r; T.lLz = .66; T.lRz = -.66; T.kL = T.kR = 1.15 + .25 * r; T.fL = T.fR = -.2; arms(T, -.80 - .15 * r, -.10, .62); const y = this.rb || 0, q = this.rt || 0; T.spX = .06 + .30 * r + .12 * u - q * .75 - y * 1.6; T.hdX = -.05 - .22 * r + y * 2.2; T.hy = y; T.hipX = q; T.lLx -= y * 2.4; T.lRx -= y * 2.4; T.eL = T.eR = .62 + y * 3; T.chX = 0; if (u > .5) { T.aLz = .35; T.aRz = -.35; T.aLx = T.aRx = -1.0; T.hdX = -.25; } if (this.rf) { arms(T, -1.0, .75 + sin(t * 3) * .1, .5); T.lLx = T.lRx = -.55; T.hdX = -.2; } },
  swim(T, t) { const v = smooth(.3, 1.8, this.stroke || 0), p = t * lerp(2.2, 5.2, v); T.hipX = lerp(.35, 1.12, v); T.spX = -.18 * v; T.hdX = -lerp(.2, .95, v); T.hy = lerp(.0, -.06, v) + sin(t * 2.1) * .02; T.lLx = sin(p * 1.6) * .35; T.lRx = -sin(p * 1.6) * .35; T.kL = .35 + .25 * sin(p * 1.6 + 1); T.kR = .35 - .25 * sin(p * 1.6 + 1); T.aLx = lerp(-.9, -1.9, v) + cos(p) * lerp(.25, .75, v); T.aRx = T.aLx; T.aLz = lerp(.3, .55, v) + sin(p) * .55; T.aRz = -T.aLz; T.eL = T.eR = .35; },
  fly(T, t) { T.hy = -this.b.hips.rest.y + this.legLen * .30; T.lLx = T.lRx = -1.25; T.lLz = .5; T.lRz = -.5; T.kL = T.kR = 1.9; arms(T, -.9, .1, .5); T.spX = .18; T.hdX = -.22 + sin(t * .9) * .05; T.spZ = -(this.steer || 0) * .22; T.hdZ = -(this.steer || 0) * .15; },
  cast(T, t) { T.aRx = -.95 + sin(t * .7) * .05; T.aRz = .3; T.eR = .35; },
  // what people do behind walls
  cradle(T, t) { const q = sin(t * 1.5); arms(T, -.15, -.35, 1.35, -.17, .35, 1.32); T.aLy = -.9; T.aRy = .9; T.hdX = .30; T.hdY = .22; T.hdZ = .12; T.spZ = q * .07; T.hipY = q * .06; T.chX = -.04; T.hy = -.008 * abs(q); },
  // in time with the drums over the wall: one step to a beat
  dance(T, t) { const q = sin(t * 5.44), c = abs(q), l = Math.max(0, q), r = Math.max(0, -q); arms(T, -2.15 - .25 * q, -.30, .85 + .35 * c, -2.15 + .25 * q, .30, .85 + .35 * c); T.hipY = q * .20; T.hipZ = q * .09; T.spZ = -q * .12; T.hdZ = q * .15; T.hdX = -.10; T.lLx = -.45 * l; T.kL = .85 * l; T.lRx = -.45 * r; T.kR = .85 * r; },
  clap(T, t) { const c = abs(sin(t * 5.44)); this.put(T, 'clap'); this.put(T, 'part', 'part', this.soft ? .5 + .3 * c : c); T.hdZ = sin(t * 2.72) * .10; T.spZ = sin(t * 2.72) * .05; T.hy = -.015 * (1 - c); },
  // a hand goes out over the board, thinks better of it, and comes back
  sitDrum(T, t) { ACTS.sit.call(this, T, t); const k = this.soft ? .22 : 1, h = max(0, sin(t * 5.44)) ** 3 * k, q = max(0, -sin(t * 10.88 + 1)) ** 3 * k; arms(T, -.98 + .30 * h, -.42, .92 + .34 * h, -.98 + .30 * q, .42, .92 + .34 * q); T.aLy = -.35; T.aRy = .35; T.hdX = .10 + .10 * h; T.hdZ = sin(t * 2.72) * .12 * (.4 + .6 * k); T.spZ = sin(t * 2.72) * .06 * (.4 + .6 * k); },
  // clapping, when there's a baby about, is done without the last bit
  sitClap(T, t) { ACTS.sit.call(this, T, t); const c = abs(sin(t * 5.44)); this.put(T, 'clap'); this.put(T, 'part', 'part', this.soft ? .5 + .3 * c : c); T.hdZ = sin(t * 2.72) * .12; T.spZ = sin(t * 2.72) * .08; T.hdX = -.06; },
  chess(T, t) { ACTS.sit.call(this, T, t); const k = (t * .13 + (this.seed || 0)) % 1, out = smooth(.30, .42, k) * smooth(.68, .54, k), up = smooth(.74, .80, k) * smooth(.97, .90, k); arms(T, -.80, -.58, 2.05, lerp(-.38, -1.02, out), lerp(.34, -.02, out), lerp(1.05, .42, out) + .05 * sin(t * 3) * out); T.aLy = -.25; T.hdX = .30 - .42 * up; T.hdZ = -.10 + .16 * up; T.spX = .14 + .12 * out; },
  lean(T, t) { this.put(T, 'rail'); T.spX = .22; T.hdX = -.06 + sin(t * .9) * .03; T.hz = -.03; T.hipZ = .05; },
  tug(T, t) { const q = sin(t * 5); arms(T, -1.15 - .30 * q, -.18, .75 + .5 * q, -1.15 + .30 * q, .18, .75 - .5 * q); T.spX = -.05 + .06 * q; T.chY = .10 * q; T.hdX = -.05; },
  write(T, t) { this.put(T, 'page', 'pen'); T.aRx += sin(t * 9) * .02; T.aRz += sin(t * 2.3) * .05; T.eR += sin(t * 11) * .03; T.hdX = .32; T.hdY = sin(t * 2.3) * .06; T.spX = .06; },
  shh(T, t) { T.aRx = -1.02; T.aRz = .50; T.eR = 2.0; T.aRy = .25; T.aLx = -.30; T.aLz = .35; T.eL = .9; T.spX = .08; T.hdX = .04 + sin(t * 3) * .02; },
  push(T, t) { const q = sin(t * 1.6); arms(T, -1.25, -.05, .55 + .25 * q); T.spX = .20 + .10 * q; T.lLx = -.35; T.kL = .4; T.lRx = .30; T.kR = .1; T.hy = -.03; T.hdX = -.08; },
  // ---- a whole day of it
  stand(T, t) { arms(T, .06, -.30 - this.hang * .4, .22); T.hdY = sin(t * .3) * .06; T.hdZ = 0; },
  gaze(T, t) { this.put(T, 'back'); T.chX = -.05; T.hdX = -.06 + sin(t * .4) * .03; T.hdY = sin(t * .17) * .25; },
  far(T, t) { T.aRx = -1.35; T.aRz = .62; T.eR = 1.95; this.put(T, 'hip', 0); T.hdY = sin(t * 1.1) * .7; T.chY = sin(t * 1.1) * .25; },
  knock(T, t) { const q = max(0, sin(t * 13)); T.aRx = -1.32; T.aRz = .12; T.eR = .75 + .34 * q; T.hdX = -.02; T.hdZ = .08; },
  stir(T, t) { T.aRx = -.86 + sin(t * 2.6) * .10; T.aRz = .22 + cos(t * 2.6) * .12; T.eR = .80; this.put(T, 'hip', 0); T.hdX = .20; T.spX = .06; T.spZ = sin(t * 2.6) * .02; },
  // from as high up as he can reach, because that's how you show off with tea
  pour(T, t) { const q = smooth(-.2, .8, sin(t * .9)); T.aRx = lerp(-.95, -1.95, q); T.aRz = .28; T.eR = lerp(1.0, .55, q); T.aLx = -.62; T.aLz = -.42; T.eL = 1.0; T.hdX = .16 + .06 * q; T.chX = -.04 * q; },
  wash(T, t) { const q = smooth(-.1, .7, sin(t * 1.5)); T.spX = .42 - .22 * q; T.hz = -.04; arms(T, lerp(-.95, -1.25, q), -.42, lerp(.55, 2.05, q)); T.hdX = .12 + .14 * q; T.kL = T.kR = .25; T.lLx = T.lRx = -.16; },
  scrub(T, t) { const q = sin(t * 5.2); T.spX = .52; T.hdX = .02; T.hz = -.05; this.put(T, 'cloth'); T.aLx += .18 * q; T.eL -= .20 * q; T.aRx -= .18 * q; T.eR += .20 * q; T.kL = T.kR = .28; T.lLx = T.lRx = -.18; },
  // hand over hand, and the bucket is always heavier than it was yesterday
  draw(T, t) { const q = sin(t * 2.5); arms(T, -1.45 - .62 * q, -.16, .95 + .5 * q, -1.45 + .62 * q, .16, .95 - .5 * q); T.spX = .10 + .05 * abs(q); T.hdX = .10; T.chY = .12 * q; T.kL = T.kR = .14; },
  knead(T, t) { const q = sin(t * 4.2); this.put(T, 'dough'); T.aLx -= .12 * q; T.aRx -= .12 * q; T.eL -= .22 * q; T.eR -= .22 * q; T.spX = .20 + .06 * q; T.hdX = .18; T.hz = .02 * q; },
  sweep(T, t) { const q = sin(t * 2.3); arms(T, -.75, -.38 + .22 * q, .9, -.95, .42 + .22 * q, .55); T.chY = q * .30; T.spX = .16; T.hdX = .22; },
  teach(T, t) { const q = smooth(.2, .7, sin(t * .55)); T.aLx = -.66; T.aLz = -.42; T.eL = 1.25; T.aRx = lerp(-.5, -1.45, q); T.aRz = lerp(.3, .05, q); T.eR = lerp(1.25, .25, q) + .08 * sin(t * 4) * q; T.hdX = lerp(.18, -.04, q); T.hdY = sin(t * .47) * .4; },
  belly(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = 1.42; T.kR = 1.38; const q = sin(t * 1.1); T.spX = .06 + q * .012; arms(T, -.62 - q * .02, -.76, .56); },
  stool(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = 1.42; T.kR = 1.38; T.spX = .12; arms(T, -.62, -.34, 1.0); if (!this.cupG?.visible) return; const q = smooth(.55, 1, sin(t * .5)); this.drink(T, q, -.62, .10, .56, 1.0); T.hdX = .05 - .15 * q; },
  // a very large man on a very small stool
  squat(T, t) { T.hy = -this.b.hips.rest.y * .90; T.lLx = T.lRx = -1.95; T.lLz = .22; T.lRz = -.22; T.kL = T.kR = 2.15; T.spX = .30; arms(T, -1.05, -.30, 1.0); T.hdX = -.16 + sin(t * .8) * .03; T.hdZ = sin(t * .37) * .08; },
  listen(T, t) { ACTS.sit.call(this, T, t); const k = sin(t * .11 + this.h * 9), chin = smooth(.25, .6, k), fwd = smooth(-.2, -.6, k); this.put(T, 0, 'chin', chin); T.spX = .10 + .14 * chin + .08 * fwd; T.hdZ = .10 * chin; T.hdX = -.06 + .03 * sin(t * .9) - .06 * fwd; },
  tell(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = 1.40; T.kR = 1.36; const a = sin(t * 1.25), b = sin(t * .83 + 1), w = smooth(.2, .8, sin(t * .37)); T.spX = .08 + .10 * b * (1 - w); arms(T, lerp(-.75, -1.55, w) + .20 * a, lerp(-.25, .30, w) + .12 * b, lerp(1.1, .55, w), lerp(-.75, -1.55, w) - .20 * a, lerp(.25, -.30, w) + .12 * b, lerp(1.1, .55, w)); T.hdY = sin(t * .45) * .45; T.hdX = -.05 * w + .05 * a; },
  eat(T, t) { ACTS.sit.call(this, T, t); const q = smooth(.1, .7, sin(t * 1.3)); T.spX = .20 - .10 * q; this.drink(T, q, -.80, .12, .25, .45); T.hdX = .16 - .22 * q; T.hdZ = .02 * sin(t * 6) * (1 - q); },
  sitMend(T, t) { ACTS.sit.call(this, T, t); const q = smooth(.4, .9, sin(t * 1.4)); this.put(T, 'thread'); T.aRx -= .28 * q; T.aRz -= .30 * q; T.eR -= .35 * q; T.hdX = .26 - .10 * q; T.spX = .16; },
  sitRead(T, t) { ACTS.sit.call(this, T, t); this.put(T, 'page'); T.hdX = .24; T.hdY = sin(t * .55) * .16; T.spX = .12; },
  sleep(T, t) { const b = sin(t * 1.05), wall = this.root.position.x > 0; T.hy = -this.b.hips.rest.y + .072 * this.h; T.hipX = -1.50; T.lLx = .02; T.lRx = -.10; T.kL = .10; T.kR = .28; arms(T, wall ? -.10 : .12, wall ? -.25 : -.04, wall ? 1.75 : 1.5 + .06 * b, -.10, .30, .35); T.aLy = wall ? -1.5 : 1.25;      // one arm over the side, or, if that's where the wall is, across the chest
    T.chX = .04 * b; T.hdX = .10; T.hdY = .35; T.hdZ = .06; T.hx = 0; T.spZ = T.hipZ = 0; T.lLz = .10; T.lRz = -.14; },
  // ---- at home, when nobody's looking
  // a big man, lighter than you'd think (somebody else turns him round)
  twirl(T, t) { const q = sin(t * 5.4), c = abs(q); arms(T, -.25, 2.15 + .25 * q, .55, -.35, -1.15 - .25 * q, .75); T.hy = .035 + .03 * c; T.spZ = q * .10; T.hipZ = -q * .08; T.hdZ = q * .16; T.hdX = -.16; T.lLx = -.42 * max(0, q); T.kL = .9 * max(0, q); T.lRx = -.42 * max(0, -q); T.kR = .9 * max(0, -q); T.fL = T.fR = .35; },
  rock(T, t) { const q = sin(t * 1.7); T.spX = .30; T.hdX = .20; T.hdZ = .10; T.aRx = -.86 + .10 * q; T.aRz = .16; T.eR = .30; T.aLx = -.25; T.aLz = -.55; T.eL = 1.6; T.spZ = q * .02; },
  cheer(T, t) { const q = abs(sin(t * 5)); T.hy = -this.b.hips.rest.y * .46; T.lLx = -1.35; T.lRx = -.35; T.kL = 1.55; T.kR = 1.75; T.fR = .5; T.spX = .34 - .12 * q; T.hdX = -.02; arms(T, -1.30 - .55 * q, -.10, 1.5 - .7 * q, -1.0, .30, 1.2); T.hdZ = sin(t * 2.4) * .08; },
  // an ear to the wall
  listen2(T, t) { T.spZ = -.16; T.hdZ = -.24; T.hdY = -.25; T.spX = .10; T.aRx = -1.30; T.aRz = .30; T.eR = 2.1; T.aLx = -1.25; T.aLz = -.10; T.eL = .35; T.hx = -.02; T.chX = .02 * sin(t * 1.7); T.kL = .1; },
  // an ear to something on a shelf, on the other side, with a hand on the shelf
  ear(T, t) { T.spZ = .17; T.hdZ = .20; T.hdY = .22; T.spX = .06; T.aLx = -.30; T.aLz = .20; T.eL = .5; T.aRx = -1.28; T.aRz = -.02; T.eR = .55; T.hx = .02; T.chX = .02 * sin(t * 1.7); T.kR = .12; T.lRx = -.05; },
  sniff(T, t) { const q = smooth(-.2, .8, sin(t * 1.1)); T.spX = .44 - .10 * q; T.hdX = -.02 - .18 * q; T.chX = -.08 * q; T.hz = -.05; this.put(T, 'back'); },
  // getting the tangles out of something that would rather be left alone
  fuss(T, t) { const q = sin(t * 3.4); T.spX = .38; T.hdX = .10; T.hdZ = .10 * sin(t * .8); T.hz = -.04; T.aRx = -.95 + .16 * q; T.aRz = .20 + .14 * q; T.eR = .70 - .25 * q; T.aLx = -.80; T.aLz = -.25; T.eL = .60; T.kL = T.kR = .18; T.lLx = T.lRx = -.12; },
  readEdge(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = 1.42; T.kR = 1.38; this.put(T, 'page'); T.hdX = .26; T.hdY = sin(t * .55) * .16; T.spX = .12; },
  weave(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = T.kR = 1.4; const q = sin(t * 2.2); arms(T, -1.15 - .22 * q, -.05, .85 + .3 * q, -1.15 + .22 * q, .05, .85 - .3 * q); T.hdX = .06; T.hdY = .12 * q; T.spX = .10; },
  tellStand(T, t) { const a = sin(t * 1.25), b = sin(t * .83 + 1), w = smooth(.1, .7, sin(t * .47)); T.spX = .10 * b * (1 - w); arms(T, lerp(-.75, -1.65, w) + .20 * a, lerp(-.35, .45, w) + .12 * b, lerp(1.1, .45, w), lerp(-.75, -1.65, w) - .20 * a, lerp(.35, -.45, w) + .12 * b, lerp(1.1, .45, w)); T.hdY = sin(t * .45) * .5; T.hdX = -.05 * w; T.chY = .1 * a; },
  sitPour(T, t) { ACTS.sit.call(this, T, t); const q = smooth(-.4, .5, sin((this.pourT = (this.pourT || 0) + .033) * 2.2 - 1.2)); T.aRx = lerp(-.95, -1.75, q); T.aRz = .16; T.eR = lerp(1.0, .45, q); T.aLx = -.70; T.aLz = -.30; T.eL = .9; T.hdX = .16 + .04 * q; },
  // pulling a blanket up over somebody, without waking them
  tuck(T, t) { const q = smooth(0, 1, min(1, t * 1.1)); T.spX = .52 - .16 * q; T.chX = .22; T.hipX = .10; T.hdX = .10; arms(T, -1.05 - .25 * q, -.12, .25 + .55 * q); T.lLx = -.30; T.lRx = .16; T.kL = .30; T.kR = .22; T.hy = -.035; },
  // one hand on the heart, for the high notes
  sing(T, t) { arms(T, -.72, -.30, 1.95, -.30, .55, .7); T.aLy = -.6; T.hdX = -.20 + sin(t * 1.9) * .06; T.hdZ = sin(t * .95) * .14; T.spZ = sin(t * .95) * .07; T.hipZ = -sin(t * .95) * .06; T.chX = -.06; },
  blow(T, t) { const u = sin(min(1, (t * .9) % 1.3) * PI); T.spX = .34; T.chX = .20; T.hdX = -.10 + u * .10; arms(T, .30, -.16, .5); T.lLx = -.10; T.lRx = .08; T.kL = T.kR = .16; T.hy = -.02; },
  // sitting on your heels with your hands open
  sitPray(T, t) { const r = this.b.hips.rest.y, L = this.legLen; T.hy = -r + L * .36; T.lLx = T.lRx = -1.42; T.kL = T.kR = 2.55; T.fL = T.fR = .75; const A = this.cup ??= mix(PRAY.open, PRAY.wide, round(this)); arms(T, A[0], A[2], A[3]); T.aLy = A[1]; T.aRy = -A[1]; T.hdX = .24 + .02 * sin(t * .8); T.spX = .05; T.hdY = T.hdZ = T.spZ = T.hipZ = T.hx = 0; },
  // in your socks, on somebody's very expensive floor
  slide(T, t) { const w = sin(t * 9) * .20, v = sin(t * 5.3 + 1) * .16; arms(T, -.22 + v, 1.30 + w, .22, -.30 - v, -1.24 + w, .30); T.lLx = -.62; T.lRx = .34; T.kL = .52; T.kR = .62; T.fL = .10; T.fR = .20; T.hy = -.075; T.spX = -.12; T.spZ = w * .5; T.hipZ = -w * .3; T.hdX = -.04; T.hipY = .30; T.chY = -.15; },
  // standing, bowing, kneeling. Everybody in the row keeps the same time; `when` is set from outside
  pray(T, t) {
    const u = (this.when ?? t) % 34, k = (a, b, c, d) => smooth(a, b, u) * (1 - smooth(c, d, u)), bow = k(11, 12.4, 15, 16.2), down = k(18.4, 20, 23, 24) + k(26.6, 27.8, 30.4, 31.4), kneel = clamp(k(17.4, 18.6, 31.6, 33.2));
    let A = this.fold ??= mix(mix(PRAY.stand, PRAY.round, round(this)), PRAY.stout, smooth(.24, .27, this.paunch)); const to = (b, k) => mix(A, b, k); T.hdX = .26; T.hdY = T.hdZ = T.spZ = T.hipZ = T.hx = 0;
    if (bow > 0) { T.spX = .92 * bow; T.chX = .42 * bow; T.hdX = lerp(.26, .02, bow); T.hz = -.15 * bow; A = to(PRAY.bow, bow); }
    if (kneel > 0) { const r = this.b.hips.rest.y, L = this.legLen; T.hy = lerp(0, -r + L * .36, kneel); T.lLx = T.lRx = -1.42 * kneel; T.kL = T.kR = 2.55 * kneel; T.fL = T.fR = .75 * kneel; T.spX = .05; A = to(PRAY.kneel, kneel);
      if (down > 0) { T.hy = lerp(T.hy, -r + L * .74, down); T.hipX = 1.42 * down; T.spX = lerp(.05, .42, down); T.lLx = T.lRx = lerp(-1.42, -1.62, down); T.kL = T.kR = lerp(2.55, 1.68, down); T.hdX = lerp(.26, -.12, down); T.hz = .02 * down; A = to(PRAY.down, down); } }
    arms(T, A[0], A[2], A[3]); T.aLy = A[1]; T.aRy = -A[1]; },
};
// where the hands go: folded (resting on your belly, if you have one); on the knees; on the thighs; flat on the floor beside your face
const PRAY = { stand: [-.15, -.9, -.68, 1.75], round: [-.40, -1, -.35, 1.6], stout: [-.50, -.8, -.35, 1.5], bow: [-.80, 0, -.72, .12], kneel: [-.42, -.3, -.66, .55], down: [-1.65, .1, .35, 1.9], open: [-.42, -.55, -.62, 1.75], wide: [-.70, -.60, -.60, 1.4] };

// ---------------------------------------------------------------- four legs, not in use
// A camel. He looks at you, finds he has seen enough, and shuts his eyes about it.
export class Camel extends Rig {
  constructor(src, face, opt = {}) { super(src, face, { ...opt, front: 0 }); this.t = Math.random() * 20; this.act = 'idle'; this.P = {}; this.pff = 0; this.bored = 0; this.seen = 0; this.lookAt = null; }
  tick(dt) {
    dt = min(dt, .05); this.t += dt; const t = this.t, T = { ny: sin(t * .21) * .35, n2: sin(t * .33 + 1) * .12, hy: sin(t * .29 + 2) * .15, hx: -.02, hz: 0, jx: -.05, jz: 0, nx: sin(t * .9) * .012, eL: 0, eR: 0, tz: sin(t * .8) * .12 };
    const m = (t * .055) % 1, ch = smooth(.02, .06, m) * smooth(.80, .74, m), c = t * 5.2; T.jx += (.07 + .07 * sin(c)) * ch; T.jz = cos(c) * .13 * ch; T.hz = cos(c) * .02 * ch; if (m > .82 && m < .90) T.nx += sin((m - .82) / .08 * PI) * .06;      // round and round, then down
    if (((t * .27) % 1) < .05) T.eL = .7; if (((t * .19 + .4) % 1) < .05) T.eR = .7; if (((t * .11) % 1) < .06) T.tz = sin(t * 14) * .6;
    let shut = false; this.bored -= dt; if (this.lookAt) {
      this.root.updateWorldMatrix(true, false); const v = AX.copy(this.lookAt).applyMatrix4(M4.copy(this.root.matrixWorld).invert()), y = clamp(Math.atan2(v.x, v.z - .9), -1.9, 1.9), x = clamp(-Math.atan2(v.y - 1.9, Math.hypot(v.x, v.z - 1.2)), -.25, .55); this.seen += dt; if (this.seen > 4.2 && !this.busy && !this.stern) { this.seen = 0; this.bored = 3.4; }
      if (this.bored > 0 && !this.busy) { shut = true; T.ny = y * .18; T.n2 = -Math.sign(y || 1) * .30; T.hy = -Math.sign(y || 1) * .35; T.hx = -.30; } else { T.ny = y * .38; T.n2 = y * .26; T.hy = y * .34; T.hx = x * .8; }
    } else this.seen = 0;
    if (this.pff > 0) { this.pff -= dt; T.jx = .10 + .10 * sin(t * 62); T.jz = sin(t * 41) * .10; T.hz = sin(t * 34) * .09; T.hx -= .16; shut = true; }
    const P = this.P; for (const n in T) P[n] = damp(P[n] ?? T[n], T[n], this.pff > 0 || n[0] === 'j' ? 30 : n[0] === 'e' || n[0] === 't' ? 9 : 2.6, dt); this.turn('neck', P.nx, P.ny, 0); this.turn('neck2', 0, P.n2, 0); this.turn('head', P.hx, P.hy, P.hz); this.turn('jaw', P.jx, 0, P.jz); this.turn('tail', 0, 0, P.tz); this.turn('earL', 0, 0, -P.eL); this.turn('earR', 0, 0, P.eR); this.face.shut = shut; this.face.tick(dt);
  }
}
// ---------------------------------------------------------------- four legs
export class Beast extends Rig {
  constructor(src, face, opt = {}) { super(src, face, { ...opt, front: 0 }); this.goat = !!opt.goat; this.k = opt.goat ? 1 : .42; this.t = Math.random() * 9; this.phase = 0; this.speed = 0; this.act = 'idle'; this.P = {}; this.point = 0; this.chew = 0; this.gait = new Gait(this, this.k); }
  tick(dt) {
    dt = min(dt, .05); this.t += dt; const t = this.t, k = this.k, G = this.gait, T = { by: 0, bx: 0, bz: 0, nx: 0, ny: sin(t * .4) * .2, hx: 0, hy: sin(t * .53 + 1) * .15, hz: 0, jaw: 0, tx: sin(t * 2.1) * .1, tz: sin(t * 3.1) * .18, eL: 0, eR: 0, FLx: 0, FRx: 0, BLx: 0, BRx: 0, FLk: 0, FRk: 0, BLk: 0, BRk: 0, tail2: 0, roll: 0 };
    if (((t * .31) % 1) < .06) T.eL = .5; if (((t * .23 + .5) % 1) < .05) T.eR = .5; const air = this.air > 0, puff = this.swell || 0, on = !air && puff < .5 && this.act !== 'paddle'; G.tick(dt, on, this.speed); const s = G.s, run = smooth(4.2, 6.5, s), go = min(1, s / 1.2); this.phase = G.ph * TAU;
    if (go > .05) { T.nx = lerp(.06 + sin((G.ph * 2 + .1) * TAU) * .055 * (1 - run), .26, run) * go; T.hx = -.20 * run; T.ny = clamp(G.w * .13, -.5, .5) + T.ny * (1 - go); T.hy = clamp(G.w * .10, -.4, .4) + T.hy * (1 - go); T.tx = lerp(-.12, -.55, run); T.tz *= 1 + run; }
    else { const q = sin(t * .47 + 2) * .7 + sin(t * .29) * .3; T.bz = q * .035; T.by = -.004 + sin(t * 1.9) * .003; T.bx = sin(t * .61) * .010; }      // the weight goes from one side to the other, and nobody's feet move
    T.nx += clamp(-G.lunge * .9, -.16, .22); if (this.wary) { T.nx = -.10; T.hx = -.04; T.tx = -.7; }
    if (air) { const u = smooth(-2.5, 2.5, this.vy); T.FLx = T.FRx = lerp(-.80, -1.15, u); T.FLk = T.FRk = lerp(.20, 1.35, u); T.FRx += .22; T.BLx = T.BRx = lerp(-.10, .95, u); T.BLk = T.BRk = lerp(-.55, .05, u); T.BRx -= .18; T.bx = lerp(.12, -.24, u); T.by = .03; T.nx = lerp(.16, -.10, u); T.tx = -.6; }
    const f = BACTS[this.act], held = !air && go < .5; if (f && (held || this.act === 'paddle' || air)) f.call(this, T, t, dt); if (puff > .01) { const q = puff; T.FLx = lerp(T.FLx, -.5 + sin(t * 5) * .2, q); T.FRx = lerp(T.FRx, -.5 - sin(t * 5) * .2, q); T.BLx = lerp(T.BLx, .5 - sin(t * 5 + 1) * .2, q); T.BRx = lerp(T.BRx, .5 + sin(t * 5 + 1) * .2, q); T.FLk = T.FRk = T.BLk = T.BRk = 0; T.nx *= 1 - q; T.roll += sin(t * 1.9) * .10 * q; T.bx += sin(t * 1.3) * .07 * q; } if (this.chew > 0) { this.chew -= dt; T.jaw += .10 + .20 * abs(sin(t * 9)); T.hz += sin(t * 9) * .09; }
    if (this.lookAt) { this.root.updateWorldMatrix(true, false); const v = AX.copy(this.lookAt).applyMatrix4(M4.copy(this.root.matrixWorld).invert()); const y = clamp(Math.atan2(v.x, v.z), -1.4, 1.4), x = clamp(-Math.atan2(v.y - .95 * k, Math.hypot(v.x, v.z)), -.5, .5); T.ny = y * .5; T.hy = y * .55; T.hx += x * .7; }
    if (this.pant > 0) { this.pant -= dt; const q = sin(t * 15); T.jaw = max(T.jaw, .20 + .10 * q); T.nx += .16 + .035 * q; T.by -= .012 * (1 + q); T.tx = .25; T.eL += .12; T.eR += .12; }      // out of breath: head down, mouth open, the whole barrel going
    if (this.more) this.more(T, t, dt); const P = this.P; for (const n in T) P[n] = damp(P[n] ?? T[n], T[n], air || s > .3 ? 18 : 9, dt);
    const up = this.up = P.by + (on ? G.by + G.gy : 0), tip = P.bx + (on ? G.bx + G.gx + G.lunge : 0), bank = P.roll + P.bz + (on ? G.bz + G.bank + G.gz : 0); const yaw = on ? G.by_ : 0, cx = damp(this.cx || 0, on ? G.cx : this.air > 0 ? clamp(this.vy * -.03, -.14, .16) : 0, 20, dt), cy = this.cy = damp(this.cy || 0, (on ? G.cy : 0) + (go < .3 && on ? clamp(P.ny + P.hy, -1, 1) * .16 : 0), 16, dt); this.cx = cx; this.shift('body', 0, up, 0); this.turn('body', tip, yaw, bank); this.turn('chest', cx, cy, 0); this.tipped = tip; if (on) G.solve(up, tip, yaw, bank, cx, cy);
    for (let i = 0; i < 4; i++) { const l = G.legs[i], q = l.n, own = on && T[q + 'x'] === 0 && T[q + 'k'] === 0; l.w = damp(l.w, own ? 1 : 0, own ? 16 : 13, dt); if (l.w > .985 && own) l.w = 1; const w = l.w; if (own && w < .05) l.at.copy(l.rest).applyMatrix4(this.root.matrix); this.shift('leg' + q, 0, 0, l.slide * w); this.shift('low' + q, 0, -l.more * w, 0); this.turn('leg' + q, lerp(P[q + 'x'], l.x, w), 0, l.z * w); this.turn('low' + q, lerp(P[q + 'k'], l.k, w)); }
    G.flop(dt, this.root.position.y + up - sin(tip) * .6 * k); const [a, b, c] = G.ears, back = .55 * run + .25 * air; this.turn('neck', P.nx - (tip + cx) * .62, P.ny, -bank * .4); this.turn('head', P.hx + (on ? -G.bx * .3 : 0), P.hy, P.hz - bank * .3); this.turn('jaw', P.jaw); this.turn('tail', P.tx + c.x * .7, 0, P.tz); this.turn('tail2', P.tail2 + c.x * .9, 0, P.tz * 1.5); this.turn('earL', 0, back, P.eL + a.x); this.turn('earR', 0, -back, -P.eR - b.x); if (this.face) this.face.tick(dt);
    // full of air: the barrel of him grows, the ends of him stay as they were
    if (this.goat) { const q = 1 + puff * .78 * (1 + .025 * sin(t * 6)); if (abs(q - (this.sz || 1)) > .001) { this.sz = q; this.b.body.o.scale.setScalar(q); for (const n of ['neck', 'tail', 'legFL', 'legFR', 'legBL', 'legBR']) this.b[n].o.scale.setScalar(1 / q); } }
    this.rubber(dt);
  }
}
export const BACTS = {
  idle() {},
  point(T, t) { T.nx = .62; T.ny = 0; T.hx = -.45; T.hy = 0; T.FLx = -1.05; T.FLk = 1.35; T.tx = -.7; T.tz = 0; T.by = .01; T.bx = -.05 + sin(t * 2) * .01; },                  // like a hunting dog, but a goat
  lie(T, t) { T.by = -.42 * this.k; T.FLx = -1.35; T.FRx = -1.35; T.FLk = 2.5; T.FRk = 2.5; T.BLx = -1.2; T.BRx = -1.2; T.BLk = 2.2; T.BRk = 2.2; T.nx = .1 + sin(t * .9) * .03; T.ny = .25; },
  curl(T, t) { T.by = -.145; T.FLx = T.FRx = -1.5; T.FLk = T.FRk = 2.4; T.BLx = T.BRx = -1.3; T.BLk = T.BRk = 2.3; T.nx = .7; T.ny = .9; T.hx = .4; T.hy = .5; T.tz = 1.1; T.tail2 = .8; T.tx = .4; T.bx = sin(t * 1.2) * .02; },
  sit(T, t) { T.bx = -.62; T.by = -.045 * (this.goat ? 3 : 1); if (this.goat) T.by = -.25; else { T.FLx = T.FRx = .60; T.BLx = T.BRx = -.95; T.BLk = T.BRk = 1.7; } T.nx = .35; T.hx = .25; T.tz = sin(t * 1.4) * .5; T.tx = .5; T.tail2 = -.6; },
  sniff(T, t) { T.nx = .95; T.hx = .45 + sin(t * 6) * .06; T.ny = sin(t * .7) * .3; },
  stalk(T, t) { const w = sin(t * 17) * (sin(t * 2.3) > -.2 ? 1 : 0); T.bx = .20; T.by = -.10 * this.k; T.FLx = T.FRx = -1.15; T.FLk = T.FRk = 1.75; T.BLx = T.BRx = -.45; T.BLk = T.BRk = .85; T.nx = .05; T.hx = -.12; T.bz = w * .07; T.tz = w * .5; T.tx = -.5; T.eL = T.eR = -.1; },      // the bottom goes first
  pat(T, t) { const k = this.paw || 0; T.bx = -.06; T.FRx = -.75 - .75 * k; T.FRk = 1.5 - 1.45 * k; T.nx = .55; T.hx = .10; T.ny = T.hy = -.12; T.tz = sin(t * 5) * .5; T.tx = -.5; },
  eat(T, t) { T.nx = .1; T.hx = -.10; T.jaw = .16 + .22 * abs(sin(t * 10)); T.hz = sin(t * 10) * .12; },
  boat(T, t) { T.nx = .42; T.hx = -.32; T.ny = this.point * .55; T.hy = this.point * .6; T.tz = sin(t * 7) * .3 * (abs(this.point) < .2); T.tx = -.4; T.FLx = -.12; T.FRx = -.12; T.BLx = .1; T.BRx = .1; },
  bleat(T, t) { T.nx = -.15; T.hx = -.35; T.jaw = .5; T.bx = -.04; },
  paddle(T, t) { const q = t * 7; T.FLx = -.7 + sin(q) * .6; T.FRx = -.7 - sin(q) * .6; T.BLx = .3 - sin(q) * .5; T.BRx = .3 + sin(q) * .5; T.FLk = .9; T.FRk = .9; T.nx = -.25; T.hx = -.12; T.bx = -.10; T.by = sin(t * 2.2) * .02; },
  perch(T, t) { T.bx = -.55; T.by = .10; T.FLx = T.FRx = -.55; T.FLk = T.FRk = .5; T.BLx = T.BRx = .5; T.BLk = T.BRk = -.35; T.nx = .75; T.hx = .1; T.tz = sin(t * 8) * .4; },
  shake(T, t) { T.roll = sin(t * 26) * .16; T.hz = sin(t * 26 + 1) * .4; },
};
