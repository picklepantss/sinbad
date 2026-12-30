// The Chickpea: seventeen metres of ship, a hundred metres from the sea, with six people aboard and one of them not told.
//   Ship    ship.mode: 'rest' in the sand, 'tow' behind a goat, 'poise' on top of a dune, 'run' down the other side of it and out over the water
//   Chain   what an anchor hangs on       Iron   anything a compass would point at
//   crew(G) brings the people. They're the same sort of people as in the whispering city (see Soul in hush.js), but they walk on their heels
import * as THREE from 'three';
import { CAST } from './cast.js';
import { COL, PITCH } from './folk.js';
import { WHO, Soul, solid } from './hush.js';
import { model, baked } from './world.js';
import { painted } from './paint.js';
import { Ground } from './player.js';
import { height, sea } from './sea.js';
import { ACTS, damp, dampAng, clamp, smooth, lerp } from './body.js';
const { PI, sin, cos, max, min, abs, hypot, atan2, random, sqrt, floor, sign } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), U = v3(), D = v3(), M4 = new THREE.Matrix4(), Q1 = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), ONE = v3(1, 1, 1), FWD = v3(0, 0, 1);
const arms = (T, lx, lz, el, rx = lx, rz = -lz, er = el) => { T.aLx = lx; T.aLz = lz; T.eL = el; T.aRx = rx; T.aRz = rz; T.eR = er; };
const CREW = {
  dalil: ['Dalil', '#9cc8ee', .56, { h: 2.02, face: { iris: '#2f4f6a', iris2: '#86aec8', brow: '#e9e4dc', eye: .82, tiny: 1, gap: .32, y: .05, age: 2, lash: 0, mouthY: -.62, browW: 1.5, blushK: .4 } }],
  marsa: ['Marsa', '#ffb48c', .90, { h: 1.74, paunch: .20, hang: .40, face: { iris: '#4a2f22', iris2: '#a8754a', brow: '#2b2229', eye: .94, lash: 1, gap: .37, mouthY: -.53, browW: 1.2, blushK: .6 } }],
  shimal: ['Shimal', '#dcdc8c', 1.12, { h: 1.98, face: { iris: '#4a3a2a', brow: '#5a4038', eye: .80, tiny: 1, gap: .32, y: .05, lash: 0, mouthY: -.61, browW: 1.1, blushK: .4 } }],
  janub: ['Janub', '#c4e09a', .70, { h: 1.28, paunch: .24, hang: .32, face: { iris: '#4a3a2a', brow: '#5a4038', eye: .86, tiny: 1, gap: .37, y: .02, lash: 0, mouthY: -.60, browW: 1.1, blushK: .8 } }],
  adas: ['Adas', '#ffcf86', .62, { h: 1.54, paunch: .26, hang: .32, face: { iris: '#4a2f22', brow: '#3a2a2c', eye: .84, tiny: 1, gap: .36, y: .03, age: 1, lash: 0, mouthY: -.60, browW: 1.4, blushK: .8 } }],
  mawja: ['Mawja', '#ffeeb8', 1.72, { h: 1.10, face: { iris: '#3a2418', iris2: '#a8754a', brow: '#33241f', eye: 1.24, lash: 0, gap: .40, y: -.04, mouthY: -.56, browW: .8, blushK: .8 } }] };
let there = null; export const crew = G => there ??= model('crew').then(m => { Object.assign(WHO, CREW); for (const n in CREW) { const [name, c, p, cast] = CREW[n]; CAST[n] ??= cast; COL[name] = c; PITCH[name] = p; } G.make.more(m); return new Promise(r => setTimeout(r)); });
Object.assign(ACTS, {
  // on the end of a lever, the other end of which is under a ship
  lever(T, t) { const q = this.bear ?? 0; arms(T, lerp(-1.75, -.62, q), .10, lerp(.35, .55, q)); T.hy = lerp(0, -.26, q) * this.b.hips.rest.y; T.lLx = T.lRx = lerp(-.05, -.85, q); T.kL = T.kR = lerp(.05, 1.35, q); T.spX = lerp(-.05, .42, q); T.hdX = lerp(.0, -.30, q); },
  // something on a stick, up where a window would see it
  fly_(T, t) { T.aRx = -2.35 + .10 * sin(t * 2.6); T.aRz = -.10; T.eR = .35 + .12 * sin(t * 2.6); T.aLx = -1.9; T.aLz = -.2; T.eL = 1.1; T.hdX = -.26; T.spZ = .06 * sin(t * 1.3); },
  // a round thing, held level, or not
  sieve(T, t) { const q = this.tip_ ?? 0; arms(T, -.86 - q * .10, .10, .92, -.86 + q * .10, -.10, .92); T.spX = .10; T.spZ = -q * .16; T.chZ = -q * .12; T.hdX = .22; T.hdZ = q * .12; T.lLz = -.03; T.lRz = .03; },
  // whatever's nearest, with both arms
  cling(T, t) { arms(T, -1.42, .30, .80); T.spX = .18; T.hdX = -.14; T.hy = -.14 * this.b.hips.rest.y; T.lLx = T.lRx = -.52; T.kL = T.kR = .95; T.lLz = -.10; T.lRz = .10; T.hdY = .12 * sin(t * 2.1); },
  // behind a very large object
  shove(T, t) { const q = sin(t * 3.1) * .06; arms(T, -1.48, .12, .30 + q); T.spX = .46 + q * .5; T.hdX = -.34; T.lLx = -.62; T.kL = .72; T.lRx = .46; T.kR = .12; T.hy = -.10 * this.b.hips.rest.y; },
  // forty years of practice
  captain(T, t) { T.aLx = .28; T.aRx = .28; T.aLz = -.14; T.aRz = .14; T.eL = T.eR = .95; T.aLy = -.7; T.aRy = .7; T.chX = -.10; T.spX = -.03; T.hdX = -.06; T.hdY = .10 * sin(t * .31); },
  offer(T, t) { arms(T, -1.05, .02, .38); T.spX = .14; T.hdX = .06; } });
// ---------------------------------------------------------------- the people
// from the deck to the sand and the other way about. Whatever they stand on, they're standing on it from now on
export function shift(q, him) { const a = q.him; if (a === him) return q; a.g.updateMatrixWorld(true); him.g.updateMatrixWorld(true); q.world(0, V); him.g.worldToLocal(V); const turn = a.g.rotation.y - him.g.rotation.y; q.yaw += turn; if (q.turnTo !== undefined) q.turnTo += turn; a.ground.posts = a.ground.posts.filter(p => p !== q.peg); him.ground.posts.push(q.peg); him.g.add(q.root); q.him = him; q.pos.copy(V); q.root.rotation.set(0, q.yaw, 0); return q; }
export function sailor(G, him, n) { const q = new Soul(G, him, n); q.tip = 0; q.wide = CAST[n].paunch ? .30 : .20; return q; }
// ---------------------------------------------------------------- a chain
export class Chain {
  constructor(scene, link, mat, n = 34, d = .30) { Object.assign(this, { n, d, a: null, b: null, on: 0 }); this.o = new THREE.InstancedMesh(link, mat, n); this.o.castShadow = this.o.receiveShadow = true; this.o.frustumCulled = false; this.o.visible = false; scene.add(this.o); this.p = Array.from({ length: n + 1 }, () => v3()); this.q = this.p.map(() => v3()); }
  // from here to there, lying on whatever's between
  lay(a, b, at) { this.p.forEach((p, i) => { p.lerpVectors(a, b, i / this.n); if (at) p.y = lerp(p.y, at(p.x, p.z) + .05, sin(PI * i / this.n) ** .3); this.q[i].copy(p); }); this.on = 1; return this; }
  tick(dt, at) {
    const { p, q, n, d } = this; this.o.visible = !!this.on && !this.quiet; if (!this.on) return; dt = min(dt, .033); const g = 15 * dt * dt; for (let i = 0; i <= n; i++) { V.copy(p[i]).sub(q[i]).multiplyScalar(.965); const l = V.length(); if (l > .5) V.multiplyScalar(.5 / l); q[i].copy(p[i]); p[i].add(V); p[i].y -= g; }
    for (let k = 0; k < 14; k++) { if (this.a) p[0].copy(this.a()); if (this.b) p[n].copy(this.b()); for (let j = 0; j < n; j++) { const i = k & 1 ? n - 1 - j : j, a = p[i], b = p[i + 1]; D.copy(b).sub(a); const l = D.length() || .001, s = (l - d) / l; if (l < d * .8) continue; const wa = i === 0 && this.a ? 0 : 1, wb = i === n - 1 && this.b ? 0 : 1, w = wa + wb || 1; a.addScaledVector(D, s * wa / w); b.addScaledVector(D, -s * wb / w); } if (at && (k & 3) === 1) for (let i = 1; i < n; i++) { const y = at(p[i].x, p[i].z) + .05; if (p[i].y < y) { p[i].y = y; p[i].x = lerp(p[i].x, q[i].x, .25); p[i].z = lerp(p[i].z, q[i].z, .25); } } }
    for (let i = 0; i < n; i++) { D.copy(p[i + 1]).sub(p[i]); const l = D.length(); if (l > .001) D.divideScalar(l); Q1.setFromUnitVectors(FWD, D); Q2.setFromAxisAngle(FWD, i & 1 ? PI / 2 : 0); this.o.setMatrixAt(i, M4.compose(V.copy(p[i]).add(p[i + 1]).multiplyScalar(.5), Q1.multiply(Q2), ONE)); } this.o.instanceMatrix.needsUpdate = true;
  }
  get long() { return this.n * this.d; }
  off() { this.o.removeFromParent(); this.o.dispose(); }
}
// ---------------------------------------------------------------- the ship
// how wide she is, from the back of her to the front: at the rail, and at the height of somebody standing next to her
const RAIL = [4.8, 4.75, 4.5, 4.2, 3.9, 3.6, 3.35, 3.1, 3.05, 3.05, 3.05, 3.0, 2.95, 2.8, 2.7, 2.6, 2.35, 1.7, .7], KEEL = [1.6, 2.4, 3.1, 3.3, 3.35, 3.2, 3.1, 3.0, 2.95, 2.95, 2.95, 2.9, 2.8, 2.7, 2.4, 2.0, 1.4, .7, .3], on = (L, z) => { const q = clamp(z + 9, 0, 17.99), i = floor(q); return lerp(L[i], L[i + 1], q - i); }, HALF = z => on(RAIL, z), DRAFT = .82;
export class Ship {
  constructor(G, m) {
    const { W } = G, g = this.g = new THREE.Group(), h = this.h_ = m.marks, peek = this.peek = { value: v3() }, mat = this.mat = painted({ sway: 0, defines: { PEEK: '.85' }, peek }), cloth = painted({ sway: 0, defines: { PEEK: '1.0' }, peek }); Object.assign(this, { G, x: 0, y: 0, z: 0, h: 0, v: 0, pitch: 0, roll: 0, vr: 0, vp: 0, vy: 0, t: 0, mode: 'rest', steer: 0, bank: 0, air: 0, wet: 0, wind: 0, drive: 0, nod: 0, swing: 0, heel: .25, open: 0, gang: 1, wake: [], wakeT: 0, own: null }); g.rotation.order = 'YXZ'; W.scene.add(g); this.src = {}; this.part = {};
    for (const o of [...m.scene.children]) { if (o.name.startsWith('x_')) { this.src[o.name.slice(2)] = o; continue; } if (/^cabin/.test(o.name)) { this[o.name] = o; continue; } const c = this.part[o.name] = o.clone(); c.material = o.name === 'sail' ? cloth : mat; c.castShadow = c.receiveShadow = true; g.add(c); }
    const P = this.part, pivot = (o, at) => { const q = new THREE.Group(); q.position.fromArray(at.slice(0, 3)); g.add(q); q.add(o); return q; }; this.sail = pivot(P.sail, h.sail); P.sail.updateMatrix(); this.own_ = P.sail.matrix.clone(); P.sail.matrixAutoUpdate = false; this.furl = this.furled = 0; this.flag = pivot(P.flag, h.flag); this.tiller = pivot(P.tiller, h.tiller); this.leaf = [pivot(P.door0, h.hinge0), pivot(P.door1, h.hinge1)]; this.plank = pivot(P.gangway, h.gang); this.plank_ = pivot(P.gangway_solid, h.gang); this.sill = 0;
    this.ground = new Ground(g, P.hull_solid); this.ground.lay('gang', P.gangway_solid); this.doorway(0); this.ground.posts = []; this.ground.tread = () => 1; this.ground.hoof = () => { G.sound.step(1); G.sound.tok(.05); }; const L = W.land, me = this;
    // round about her there's still sand, and anybody who's on their way up or down has to be able to stand on it
    this.ground.land = { at: (x, z) => { V.set(x, 0, z).applyMatrix4(g.matrixWorld); return max(L.at(V.x, V.z), -9) - V.y; }, bare: (x, z) => this.ground.land.at(x, z), normal: (x, z, e, out = v3()) => out.set(0, 1, 0), trodden: () => 1, ray: (o, d, far) => { let t = 0; while (t < far) { t += .5; if (o.y + d.y * t < this.ground.land.at(o.x + d.x * t, o.z + d.z * t)) return t; } return null; }, hit(x, y, z, far) { const q = this.at(x, z); return q > y + .02 || y - q >= far ? null : { point: v3(x, q, z), distance: max(0, y - q), land: true, face: { normal: v3(0, 1, 0) } }; } };
    // from outside, she's a row of round things that go where she goes
    this.posts = [-8.2, -7, -5.6, -4.2, -2.8, -1.4, 0, 1.4, 2.8, 4.2, 5.4, 6.5, 7.5, 8.2].map(d => ({ get x() { return me.x + sin(me.h) * d; }, get z() { return me.z + cos(me.h) * d; }, r: on(KEEL, d) - .05, get top() { return me.y + 1.25; }, big: abs(d) < 5 ? 1 : 0 })).concat([3.4, 4.2].map(a => ({ get x() { return me.x + cos(me.h) * a + sin(me.h) * .08; }, get z() { return me.z - sin(me.h) * a + cos(me.h) * .08; }, get r() { return me.gang > .5 ? .30 : -1; }, get top() { return me.y + me.slope(a) - .15; } }))); W.ground.posts.push(...this.posts);
    this.him = { g, ground: this.ground }; this.sand = { g: W.ground.group, ground: W.ground };
  }
  piece(n) { return solid(this.src[n]); }
  // a place on her, in the world
  at(p, o = v3()) { const q = typeof p === 'string' ? this.h_[p] : p; this.g.updateMatrixWorld(); return this.g.localToWorld(o.set(q[0], q[1], q[2])); }
  put(x, z, h, y) { const L = this.G.W.land; Object.assign(this, { x, z, h, y: y ?? L.at(x, z) - .10, y0: y ?? L.at(x, z) - .10, v: 0, pitch: 0, roll: 0, vr: 0, vp: 0, vy: 0, air: 0, bank: 0, steer: 0 }); this.pose(); this.g.visible = true; return this; }
  slope(x) { return 1.55 * clamp((6.4 - x) / 4.1, 0, 1) + this.sill * clamp(x - 2.55, 0, 4); }
  // is that on her, or beside her?
  over(p, more = 0) { return abs(p.x) < HALF(p.z) + more && p.z > -8.9 - more && p.z < 8.7 + more; }
  // Whoever's on the deck goes where the deck goes. Whoever isn't, doesn't
  board(dt) {
    const { G } = this, P = G.player, W = G.W; if (G.mode !== 'walk' || P.climb || P.ground !== W.ground && P.ground !== this.ground) return; const on = P.ground === this.ground, p = this.g.worldToLocal(V.copy(P.wp)), deck = this.over(p, on ? .30 : 0) && (on || p.y > 1.1), plank = this.gang > .5 && p.x > 2 && p.x < (on ? 6.55 : 6.2) && abs(p.z - .08) < (on ? .85 : .66) && p.y > this.slope(p.x) - .5;
    if ((deck || plank) !== on) G.moor(on ? W.ground : this.ground);
    // planks are narrow, and nobody should have to aim
    if (this.gang > .5 && p.x > 2.5 && p.x < 7.6 && abs(p.z - .08) < 1.25 && P.pace > .5 && P.grounded && p.y < 1.75) { const k = (.08 - p.z) * min(1, 5 * dt); if (P.ground === this.ground) P.pos.z += k; else { P.pos.x += sin(this.h) * k; P.pos.z += cos(this.h) * k; } P.sync(); }
  }
  doorway(open) { if (!this.shut) { const g = new THREE.BoxGeometry(1.7, 2.1, .12).translate(0, 2.6, -2.95); this.shut = new THREE.Mesh(g); this.g.add(this.shut); } if (open) this.ground.lift('door'); else this.ground.lay('door', this.shut); }
  gangway(on) { this.gang = on ? 1 : 0; if (on) { this.plank_.rotation.z = this.sill; this.g.updateMatrixWorld(true); this.ground.lay('gang', this.part.gangway_solid); this.ground.lift('gate'); } else { this.ground.lift('gang'); if (!this.gate) { this.gate = new THREE.Mesh(new THREE.BoxGeometry(.14, 1.6, 1.9).translate(2.85, 2.3, .1)); this.g.add(this.gate); } this.ground.lay('gate', this.gate); } }
  pose() { const g = this.g; g.position.set(this.x, this.y, this.z); g.rotation.set(this.pitch, this.h, this.roll); g.updateMatrixWorld(true); }
  // before anybody else has moved. Whoever's aboard is carried, and so is whoever's watching them
  tick(dt) {
    dt = min(dt, .05); this.t += dt; const { G, g } = this, C = G.cam, P = G.player, aboard = P.ground === this.ground, w0 = aboard && this.g.localToWorld(U.copy(P.pos)).clone(), h0 = this.h; this[this.mode](dt); this.pose(); if (aboard && G.mode === 'walk') { const dh = this.h - h0; C.yaw += dh; C.at.add(this.g.localToWorld(U.copy(P.pos)).sub(w0)); P.sync(); } this.fit(dt); this.board(dt); if (aboard && !C.shot && !P.frozen) { this.peek.value.copy(P.wp); this.peek.value.y += .8; } else this.peek.value.copy(G.camera.position);      /* nobody wants to look at a sail */
  }
  fit(dt) {
    /* hauled up to her yard, which runs from low down in front to high up behind, or let go. f: how far up */
    const t = this.t, w = this.wind, f = this.furl = damp(this.furl, this.furled, this.furled ? 2.6 : 5, dt), M = this.part.sail.matrix; M.set(1 - .35 * f, 0, 0, 0, 0, 1 - f, f * -.773, f * 6.845, 0, 0, 1, 0, 0, 0, 0, 1).multiply(this.own_); this.sail.rotation.y = damp(this.sail.rotation.y, .10 + .62 * w - this.bank * .5 + .04 * sin(t * .9), 2, dt); this.sail.scale.set(damp(this.sail.scale.x, .30 + .85 * w + (.05 + .05 * w) * sin(t * 2.3), 2, dt), 1, 1); this.sail.rotation.z = -this.roll * .25; this.flag.rotation.y = damp(this.flag.rotation.y, .4 * sin(t * 1.3) + .3 * sin(t * 2.9) - this.bank * .6, 3, dt); this.flag.rotation.z = (1 - min(1, .25 + w)) * -.35 + .05 * sin(t * 4.1); this.tiller.rotation.y = damp(this.tiller.rotation.y, this.steer * .42, 6, dt);
    this.leaf[0].rotation.y = -this.open * 1.75; this.leaf[1].rotation.y = this.open * 1.75; this.plank.rotation.z = damp(this.plank.rotation.z, this.gang > .5 ? this.sill - this.roll * .8 : 1.35, 4, dt); this.plank.visible = this.gang > .5 || this.plank.rotation.z < 1.25;
  }
  // ---- a ship that isn't going anywhere can still roll: she's round underneath
  rest(dt) {
    const P = this.G.player, on = P.ground === this.ground, k = 2.45, x = on ? clamp(P.pos.x, -2.8, 2.8) : 0, z = on ? clamp(P.pos.z, -8, 8) : 0; for (let i = 0, d = dt / 2; i < 2; i++) { this.vr += (-k * k * this.roll - this.heel * this.vr - this.swing * x + this.drive) * d; this.roll = clamp(this.roll + this.vr * d, -.36, .36); this.vp += (-3.2 * this.pitch - .9 * this.vp + this.nod + .010 * z) * d; this.pitch += this.vp * d; } this.y = this.y0 + abs(this.roll) * .55; this.v = 0;
  }
  // ---- on the end of a goat
  tow(dt) {
    const L = this.G.W.land, s = sin(this.h), c = cos(this.h), H = (a, b) => L.at(this.x + s * a + c * b, this.z + c * a - s * b), f = H(6, 0), k = H(-6, 0), p = H(0, 2), q = H(0, -2), m = H(0, 0), up = (f - k) / 12; this.up = up; let pull = 0; const T = this.pull?.();
    if (T) { const b = this.at('hawse', D), dx = T.x - b.x, dz = T.z - b.z, d = hypot(dx, dz); this.taut = smooth(this.reach - 1.4, this.reach, d); pull = this.taut; const e = atan2(sin(atan2(dx, dz) - this.h), cos(atan2(dx, dz) - this.h)); this.turnv = damp(this.turnv || 0, clamp(e * 1.4, -.62, .62) * pull * (this.stuck ? 0 : 1), 3, dt); pull *= max(0, cos(e)); }
    else this.turnv = damp(this.turnv || 0, 0, 3, dt); const top = this.stuck ? 0 : pull * clamp((this.top ?? 3.5) - 4.6 * max(0, up), .55, 3.8), back = pull < .15 && up > .20 && !this.holds ? -1.0 : 0;      /* (four people behind her, by then) */ this.v = damp(this.v, top || back, top > this.v ? 1.3 : 2.2, dt); this.h += this.turnv * dt; this.x += s * this.v * dt; this.z += c * this.v * dt; this.lie(dt, f, k, p, q, m, 6);
  }
  lie(dt, f, k, p, q, m, l) { const y = max((f + k) / 2, (f + k + p + q + m * 2) / 6) - .10; this.y = damp(this.y, y, 9, dt); this.pitch = damp(this.pitch, -atan2(f - k, 2 * l), 5, dt); this.roll = damp(this.roll, atan2(p - q, 4) * .75 + .03 * sin(this.t * 2.2) * min(1, abs(this.v)), 4, dt); this.y0 = this.y; this.vr = this.vp = 0; }
  // ---- on top of something, and in two minds. load: who's how far forward of the middle, and how heavy
  poise(dt) { const w = this.load?.() ?? 0, d = dt / 2; for (let i = 0; i < 2; i++) { const e = this.pitch - this.level; this.vp += (w * .055 - 1.15 * e - .75 * this.vp + .012 * sin(this.t * .9)) * d; this.pitch += this.vp * d; if (this.pitch < this.lo) { this.pitch = this.lo; if (this.vp < -.12) this.onKnock?.(-this.vp); this.vp *= -.28; } if (this.pitch > this.hi) { this.pitch = this.hi; if (this.vp > .12) this.onKnock?.(this.vp); this.vp *= -.25; } } this.roll = damp(this.roll, .02 * sin(this.t * 1.1), 3, dt); this.v = 0; }
  // ---- and then: whatever's under her, sand or sea, she goes down it
  under(x, z) { const l = this.G.W.land.at(x, z), w = height(x, z) - DRAFT; return w > l ? w : l; }
  run(dt) {
    const s = sin(this.h), c = cos(this.h), H = (a, b) => this.under(this.x + s * a + c * b, this.z + c * a - s * b), f = H(5, 0), k = H(-5, 0), p = H(0, 2), q = H(0, -2), m = H(0, 0), ty = max((f + k + p + q) / 4, m, (f + k) / 2) - .06, L = this.G.W.land, wet = height(this.x, this.z) - DRAFT > L.at(this.x, this.z) ? 1 : 0; this.wet = damp(this.wet, wet, 3, dt); const [st, want] = this.hand ? this.hand(dt) : [0, 8];
    this.steer = damp(this.steer, st, 4, dt); const rate = wet ? .58 : .62; if (!this.air) this.h -= this.steer * rate * smooth(0, 3, abs(this.v)) * dt; else this.h -= this.steer * .25 * dt; const fall = (k - f) / 10;
    if (this.air) { this.vy -= (this.g_ ?? 9) * dt; this.y += this.vy * dt; this.flown = (this.flown || 0) + dt; if (this.y <= ty && this.vy < 0) { this.air = 0; this.y = ty; this.onLand?.(-this.vy, wet); this.dip = clamp(this.vy * .07, -.9, 0); this.up_ = 0; } }
    else { const y1 = damp(this.y, ty + (this.dip || 0), wet ? 6 : 16, dt), u = (y1 - this.y) / max(dt, .001); if (!wet && this.v > (this.leap ?? 8) && (this.up_ || 0) > .8 && u < (this.up_ || 0) - (this.loft ?? 1.2)) { this.air = 1; this.flown = 0; this.vy = (this.up_ || 0) + (this.kick ?? 1.5); this.y += this.vy * dt; this.onLeap?.(); } else { this.y = y1; this.up_ = damp(this.up_ || 0, u, 12, dt); } } this.dip = damp(this.dip || 0, 0, 3, dt);
    if (!this.air) { if (wet) this.v = damp(this.v, want, this.v > want ? .55 : .5, dt); else this.v = max(0, this.v + (10.5 * clamp(fall, -.6, .8) * (fall < 0 ? .30 : 1) - .8 - .013 * this.v * this.v) * dt); if (!wet && this.v < (this.least ?? 3.2)) this.v = damp(this.v, this.least ?? 3.2, 1.5, dt); }
    this.x += s * this.v * dt; this.z += c * this.v * dt; this.bank = damp(this.bank, this.steer * min(1, abs(this.v) / 8), 4, dt); this.pitch = damp(this.pitch, this.air ? clamp(-this.vy * .045, -.30, .34) : -atan2(f - k, 10) * (wet ? .8 : 1) - (wet ? min(.05, this.v * .005) : 0), this.air ? 2.2 : wet ? 3.4 : 7, dt); this.roll = damp(this.roll, atan2(p - q, 4) * .7 + this.bank * (wet ? .10 : .20) + (wet ? .035 * sin(this.t * 1.15) : 0), wet ? 2.6 : 5, dt); this.trail(dt);
  }
  // lying off the quay
  moored(dt) { const s = sin(this.h), c = cos(this.h), H = (a, b) => height(this.x + s * a + c * b, this.z + c * a - s * b), f = H(6, 0), k = H(-6, 0), p = H(0, 2.4), q = H(0, -2.4); this.y = damp(this.y, (f + k + p + q) / 4 - DRAFT, 5, dt); this.pitch = -atan2(f - k, 12) + .010 * sin(this.t * .8); this.roll = atan2(p - q, 4.8) * .7 + .025 * sin(this.t * .62); }
  trail(dt) { const s = sin(this.h), c = cos(this.h); this.wakeT -= dt; if (this.wakeT < 0) { this.wakeT = .24; this.wake.unshift([this.x - s * 8, this.z - c * 8, this.wet > .5 && this.v > .8 && !this.air ? 1 : 0]); this.wake.length = min(14, this.wake.length); } for (let i = 0; i < 14; i++) { const w = this.wake[i]; sea.wake.value[i].set(w ? w[0] : 0, w ? w[1] : 0, w ? w[2] : 0, clamp((i + 1 - this.wakeT / .24) / 13)); } sea.boat.value.set(this.x, this.z, this.h, this.air || this.wet < .4 ? 0 : 1); }
  // sand off both bows, or spray
  dust(dt, k = 1) { if ((this.dT = (this.dT || 0) - dt) > 0 || this.air || abs(this.v) < .3) return; const { W } = this.G, wet = this.wet > .5; this.dT = wet ? .06 : .05 + .25 / (1 + abs(this.v)); const a = sign(random() - .5), f = wet ? 5 + random() * 2 : -5 + random() * 11; this.at([a * (HALF(f) - .1), wet ? DRAFT + .1 : .15, f], U); W.puff(U, { n: 1, size: (wet ? .8 : .7) + .09 * abs(this.v) * k, up: wet ? 1.3 + .1 * this.v : .5 + .11 * abs(this.v), d: wet ? .7 : 1.1, k: wet ? .7 : .55, spread: .7, col: wet ? '#f2fbff' : '#ecdcb8' }); }
  show(v) { this.g.visible = v; return this; }
  off() { const { W } = this.G; W.ground.posts = W.ground.posts.filter(p => !this.posts.includes(p)); this.g.removeFromParent(); sea.boat.value.w = 0; }
}
// ---------------------------------------------------------------- iron
// where it all ends up: along his flanks, over his rump, and the kettle on a horn
export const SLOTS = [['body', .20, .10, .10, 0, .4, 0], ['body', -.21, .06, -.05, 0, -.3, .3], ['neck', 0, .16, .13, .2, 0, 0], ['body', .19, .02, -.22, .3, .2, 0], ['body', -.19, .12, .18, -.2, 0, .2], ['body', 0, .20, -.30, -.4, 0, 0], ['head', .09, .19, -.02, 0, .5, -.3], ['body', .17, -.06, .0, .5, 0, 0], ['body', -.17, -.05, -.24, .2, .5, 0], ['neck', .12, .02, .07, 0, .8, 0], ['neck', -.13, .05, .05, 0, -.7, .2], ['body', 0, .02, -.40, -1.2, 0, 0],
  /* and the anchors: one down each side of him, and one over the stern */ ['body', .34, -.42, .10, 0, PI / 2, .10], ['body', -.34, -.42, -.02, 0, PI / 2, -.10], ['body', 0, .20, -.40, -1.32, 0, 0]];
export class Iron {
  // o: the thing itself, already hanging where it hangs
  constructor(G, o, slot, k = 1) { Object.assign(this, { G, o, slot, k, st: 0, t: 0, a: v3(), qa: new THREE.Quaternion(), w: v3() }); }
  shiver(dt, d) { const s = smooth(3.4, 1.2, d); if (this.st || s < .02) return s; this.o.children[0].rotation.z = .16 * s * sin(this.G.time * 41 + this.slot); if (this.o.children[1]) this.o.children[1].rotation.z = this.o.children[0].rotation.z; return s; }
  go(after = 0) { if (this.st) return this; this.st = 1; this.t = -after; return this; }
  slotAt(o = v3()) { const [n, x, y, z] = SLOTS[this.slot % SLOTS.length], b = this.G.goat.b, h = b.b[n]; h.o.updateWorldMatrix(true, false); Q1.copy(h.w).invert(); return o.set(x, y, z).applyQuaternion(Q1).applyMatrix4(h.o.matrixWorld); }
  tick(dt) {
    const { G, o } = this, S = G.W.scene; if (this.st !== 1) return; const t0 = this.t; this.t += dt; if (this.t < 0) return; if (t0 <= 0) { o.updateWorldMatrix(true, true); o.getWorldPosition(this.a); S.attach(o); this.d = this.a.distanceTo(this.slotAt(U)); this.T = clamp(.30 + this.d * .055, .35, 1.5); G.sound.whoosh(.05); }
    const k = min(1, this.t / this.T), e = k * k * (1.6 - .6 * k); this.slotAt(U); o.position.lerpVectors(this.a, U, e); o.position.y += sin(e * PI) * min(2.4, .3 + this.d * .10); o.rotation.x += dt * 9 * (1 - k); o.rotation.z += dt * 7 * (1 - k); if (k >= 1) this.stick();
  }
  stick(quiet) { const { G, o } = this, [n, x, y, z, rx, ry, rz] = SLOTS[this.slot % SLOTS.length], b = G.goat.b; this.st = 2; o.removeFromParent(); o.position.set(0, 0, 0); o.rotation.set(rx, ry, rz); o.scale.setScalar(this.k); this.h = b.attach(n, o, x, y, z); if (quiet) return this; b.squash(-1.8 - random()); G.sound.clank ? G.sound.clank(.16) : (G.sound.tink(.10), G.sound.tok(.10)); this.onStick?.(); return this; }
  // hic
  drop(at) { if (this.st !== 2) return; const { G, o } = this; this.st = 3; o.updateWorldMatrix(true, true); G.W.scene.attach(o); this.vy = 2.4 + random() * 1.4; this.vx = (random() - .5) * 3; this.vz = (random() - .5) * 3; this.fl = at; }
  fall(dt) { if (this.st !== 3) return; const { o, G } = this; this.vy -= 15 * dt; o.position.x += this.vx * dt; o.position.z += this.vz * dt; o.position.y += this.vy * dt; o.rotation.x += 6 * dt; const y = this.fl(o.position.x, o.position.z) + .06; if (o.position.y < y) { o.position.y = y; if (this.vy < -1.6) { G.sound.tink(.08); this.vy *= -.35; this.vx *= .5; this.vz *= .5; } else this.st = 4; } }
  off() { this.o.removeFromParent(); this.h?.removeFromParent(); }
}
// ---------------------------------------------------------------- the sea
// Four handfuls of chickpeas in a sieve. a: which way it's tipped; heard: how much sea that is
export class Sieve {
  constructor(G, ship) {
    const o = this.o = ship.piece('sieve'), n = this.n = 46, R = this.R = .185, g = new THREE.SphereGeometry(.0165, 7, 6), c = new THREE.Color('#e2b868'), a = new Float32Array(g.attributes.position.count * 4); for (let i = 0; i < a.length; i += 4) a.set([c.r, c.g, c.b, 0], i); g.setAttribute('color', new THREE.BufferAttribute(a, 4)); Object.assign(this, { G, a: 0, b: 0, vb: 0, heard: 0, hits: 0, p: Array.from({ length: n }, () => { const r = R * sqrt(random()), q = random() * TAU; return { x: cos(q) * r, z: sin(q) * r, vx: 0, k: .7 + random() * .6 }; }) }); this.peas = new THREE.InstancedMesh(g, ship.mat, n); this.peas.castShadow = false; this.peas.frustumCulled = false; this.lid = new THREE.Group(); this.lid.add(o, this.peas); this.tick(0);
  }
  tick(dt) {
    const s = -sin(this.a); let m = 0, v = 0; for (const p of this.p) { p.vx += (s * 3.4 * p.k - p.vx * 2.6) * dt; p.x += p.vx * dt; const l = sqrt(max(0, this.R ** 2 - p.z ** 2)); if (abs(p.x) > l) { if (abs(p.vx) > .10) this.hits += abs(p.vx); p.x = clamp(p.x, -l, l); p.vx *= -.18; } m += p.x; v += abs(p.vx); } m /= this.n; v /= this.n; this.vb = v; this.b = m; this.heard = damp(this.heard, clamp(v * 5.5), v * 5.5 > this.heard ? 9 : 2.2, dt); this.p.forEach((p, i) => { p.y = .042 + .012 * ((i * 7) % 3); this.peas.setMatrixAt(i, M4.makeTranslation(p.x, p.y, p.z)); }); this.peas.instanceMatrix.needsUpdate = true; this.lid.rotation.z = this.a;
  }
}
