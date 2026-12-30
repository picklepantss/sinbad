// Who lives on him: seventy households, and you'd never know. Nobody here has raised their voice for nineteen years.
//   Soul    somebody who lives there           s.go(pts) walks, s.tail = {P, gap} follows, s.still 1: "furniture!"
//   Guard   somebody who listens for a living  g.hear(x, z) something went tok over there. Eyes shut: you hear better
//   Dust    a dust sheet with somebody in it   Socks    three of them, and a hoof
import * as THREE from 'three';
import { CAST } from './cast.js';
import { COL, PITCH } from './folk.js';
import { model, baked } from './world.js';
import { cel, ink } from './paint.js';
import { ACTS, damp, dampAng, clamp, smooth, lerp } from './body.js';
import { SQ, RING, at } from './giant.js';
const { PI, sin, cos, max, min, abs, hypot, atan2, random, floor } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), U = v3();
const Q1 = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), DOWN = new THREE.Quaternion().setFromAxisAngle(v3(0, 0, 1), -(PI / 2 - .06));
const arms = (T, lx, lz, el, rx = lx, rz = -lz, er = el) => { T.aLx = lx; T.aLz = lz; T.eL = el; T.aRx = rx; T.aRz = rz; T.eR = er; };
export const WHO = {
  nagham: ['Nagham', '#ff9fb4', 1.45, { h: 1.24, face: { iris: '#5a3a24', iris2: '#c08a4a', brow: '#33262c', eye: 1.12, lash: 1, gap: .385, mouthY: -.55, browW: .95, blushK: .5 } }],
  nadim: ['Nadim', '#a9d4f0', 1.18, { h: 1.06, paunch: .17, hang: .36, face: { iris: '#3a5a6a', iris2: '#8ab0c0', brow: '#5a3527', eye: 1.08, lash: 0, gap: .39, freckles: 1, mouthY: -.60, browW: .85, blushK: .8 } }],
  hams: ['Hams', '#9fe0c4', 1.85, { h: .80, face: { iris: '#3a2418', eye: 1.28, lash: 0, gap: .40, y: -.05, mouthY: -.56, browW: .65, blushK: .8 } }],
  watch: ['Sahir', '#aab6e6', .50, { h: 1.98, face: { brow: '#4a4250', eye: .72, tiny: 1, gap: .31, y: .06, lash: 0, mouthY: -.62, browW: 1.3, blushK: .3 } }],
  count: ['Hasib', '#c4c8ee', .74, { h: 1.40, paunch: .20, hang: .34, face: { brow: '#8d8a92', eye: .78, tiny: 1, gap: .35, y: .04, age: 1, lash: 0, mouthY: -.60, browW: 1.3, blushK: .7 } }],
  sakina: ['Sakina', '#d8b9f0', .92, { h: 1.24, face: { iris: '#4a3a5a', iris2: '#a088b8', brow: '#eceaf0', eye: .82, lash: 1, gap: .34, y: .03, age: 3, mouthY: -.57, browW: 1.0, blushK: .5 } }],
  rafiq: ['Rafiq', '#b9e0b4', .66, { h: 1.78, face: { iris: '#4a3326', brow: '#33262c', eye: .82, lash: 0, gap: .35, y: .03, mouthY: -.60, browW: 1.1, blushK: .4 } }],
  layali: ['Layali', '#f0b4c8', 1.06, { h: 1.58, face: { iris: '#4a3326', iris2: '#a07a50', brow: '#2b2229', eye: .98, lash: 2, gap: .37, mouthY: -.51, browW: .85, blushK: .5 } }],
  umar: ['Umar', '#f0e0b0', .60, { h: 1.50, paunch: .18, face: { iris: '#4a3a2a', brow: '#f0ece4', eye: .76, tiny: 1, gap: .35, y: .04, age: 2, lash: 0, mouthY: -.60, browW: 1.5, blushK: .6 } }],
  warda: ['Warda', '#ffb59a', .96, { h: 1.52, paunch: .24, hang: .34, face: { iris: '#5a2a2a', iris2: '#b07a5a', brow: '#2b2229', eye: .96, lash: 2, gap: .37, mouthY: -.51, browW: .9, blushK: .8 } }] };
let there = null; export const people = G => there ??= model('hushed').then(m => { for (const n in WHO) { const [name, c, p, cast] = WHO[n]; CAST[n] ??= cast; COL[name] = c; PITCH[name] = p; } G.make.more(m); return new Promise(r => setTimeout(r)); });
// ---------------------------------------------------------------- things people do here and nowhere else
Object.assign(ACTS, {
  // if you hold still, you're furniture
  lamp(T) { arms(T, -.12, 2.62, .75); T.hdX = -.10; T.hdY = T.hdZ = 0; T.lLz = -.02; T.lRz = .02; },
  chair(T) { T.hy = -.36 * this.b.hips.rest.y; T.hz = -.10; T.lLx = T.lRx = -1.15; T.kL = T.kR = 1.62; T.fL = T.fR = -.38; T.spX = .02; arms(T, -1.45, -.02, .06); T.hdX = -.05; T.hdY = T.hdZ = 0; },
  jug(T) { this.put(T, 'hip'); T.chX = -.12; T.hdX = -.22; T.hdY = T.hdZ = 0; T.lLz = -.03; T.lRz = .03; T.hy = .01; },
  // a horn to your ear
  horn(T, t) { T.hdZ = -.16 + sin(t * .5) * .05; T.hdX = .10; T.hdY = .30 * sin(t * .43); T.spY = .22 * sin(t * .43); T.aRx = -1.18; T.aRz = -.42; T.eR = 1.95; T.aLx = .12; T.aLz = -.12; T.eL = .35; },
  // the other end of it to the floor
  floorear(T, t) { const b = sin(t * .9) * .015; T.hy = -.50 * this.b.hips.rest.y; T.hz = -.12 * this.h; T.lLx = -.35; T.lRx = -.35; T.kL = T.kR = 1.95; T.fL = T.fR = .5; T.spX = .72 + b; T.chX = .36; T.spZ = .10; T.chZ = .16; T.hdZ = .95; T.hdX = -.10; T.hdY = .15; T.aLx = -1.30; T.aLz = -.10; T.eL = .05; T.aRx = -1.05; T.aRz = .02; T.eR = .55; },
  // hands together, on tiptoe, over somebody's bed
  tuck(T, t) { T.spX = .55; T.hdX = .10; arms(T, -1.0, -.35, .55 + .1 * sin(t * 2)); },
  hush(T, t) { T.aRx = -1.10; T.aRz = .42; T.eR = 2.05; T.aRy = .25; T.aLx = .05; T.aLz = -.25; T.eL = .5; T.hdX = .03; T.spX = .07; },
  beckon(T, t) { T.aRx = -1.05; T.aRz = -.25; T.eR = .9 + .5 * sin(t * 9); T.spX = .12; T.hdX = -.04; T.lLx = -.12; T.kL = .15; },
  haul(T, t) { const q = sin(t * 2.6) * .05; arms(T, -1.05 - q, -.12, .30); T.spX = -.26 + q; T.lLx = -.50; T.kL = .50; T.lRx = .25; T.kR = .30; T.hy = -.05 * this.h; T.hdX = .10; },
  heave(T, t) { const q = this.up ?? 0; T.hy = lerp(-.30, 0, q) * this.b.hips.rest.y; T.lLx = T.lRx = lerp(-.95, 0, q); T.kL = T.kR = lerp(1.5, .05, q); arms(T, lerp(-.75, -2.75, q), .16, lerp(.4, .18, q)); T.spX = lerp(.34, -.04, q); T.hdX = lerp(-.2, -.3, q) + sin(t * 23) * .012; },
  roar(T, t) { const q = this.roar ?? 1; arms(T, .55 * q, .75, .25); T.spX = lerp(-.26, .30, q); T.chX = lerp(-.18, .12, q); T.hdX = lerp(.05, -.34, q); T.hy = -.03 * q; T.lLx = -.25 * q; T.lRx = .25 * q; },
  // one hand and then the other
  drum_(T, t) { const q = this.beat || 0, l = (this.side_ ??= 1), k = q * q; if (q > .96 && !this.was_) { this.side_ = -l; this.was_ = 1; } if (q < .5) this.was_ = 0; arms(T, -1.25 - .75 * (l > 0 ? k : 0), .10, .75, -1.25 - .75 * (l < 0 ? k : 0), -.10, .75); T.spX = .10; T.hdX = -.05 + .06 * k; T.hy = -.02 * k; },
  horn_(T, t) { arms(T, -1.55, .28, 1.05); T.spX = -.12; T.hdX = -.16 + .05 * sin(t * 9); T.chX = -.08; T.hy = .012 * sin(t * 9); },
  // on a bench in a boat: at the top of your voice, or pulling
  bawl_(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = T.kR = 1.5; arms(T, -1.42, .34, 1.62); const q = .5 + .5 * sin(t * 2.6); T.spX = .10 + .10 * q; T.hdX = -.22 - .10 * q; },
  row_(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = T.kR = 1.2; const q = sin(this.pull ?? t * 2); arms(T, -1.0 + .15 * q, -.06, .62 + .42 * q); T.spX = .20 - .26 * q; T.hdX = -.06 + .10 * q; },
  lap_(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = T.kR = 1.5; arms(T, -.62, .22, .72); T.spX = .10; T.hdX = .10; },
  shush_(T, t) { ACTS.sitEdge.call(this, T, t); T.kL = T.kR = 1.5; T.aRx = -1.10; T.aRz = .42; T.eR = 2.05; T.aRy = .25; T.aLx = -.5; T.aLz = -.15; T.eL = .5; T.spX = .10; T.hdX = -.04; },
  whistle_(T, t) { T.aRx = -1.35; T.aRz = -.35; T.eR = 2.05; T.hdX = -.08; T.chX = -.08; },
  // both hands, and it still gets in
  deaf(T, t) { this.put(T, 'ears'); T.spX = .16; T.hdX = .16; T.hy = -.05 * this.h; T.kL = T.kR = .35; T.lLx = T.lRx = -.18; },
  listen_(T, t) { T.spX = .20; T.chX = .10; T.hdX = -.12; arms(T, -1.15, -.35, 1.75); T.aLy = -.5; T.aRy = .5; },
  teapot(T, t) { T.aLx = .10; T.aLz = -.72; T.eL = 1.62; T.aLy = -.9; T.aRx = -.22; T.aRz = -.62; T.eR = 1.25; T.wRx = -.9; T.hdZ = -.06; T.spZ = -.05; T.hdX = -.04; T.hdY = 0; T.lLz = -.03; T.lRz = .03; },
  hem(T, t) { T.aRx = -1.25; T.aRz = .22; T.eR = .30; } });
// the way everybody walks: up on the toes, hands out of the way
export const tiptoe = (T, p, k) => { if (k < .01 || p.speed < .15 || p.air > 0) return; k *= min(1, p.speed * 1.6); const c = p.phase, a = max(0, cos(c - .35)), b = max(0, -cos(c - .35)), h = p.h; T.lLx = lerp(T.lLx, .26 - 1.08 * a, k); T.lRx = lerp(T.lRx, .26 - 1.08 * b, k); T.kL = lerp(T.kL, .30 + 1.45 * a, k); T.kR = lerp(T.kR, .30 + 1.45 * b, k); T.fL = lerp(T.fL, .62 - .5 * a, k); T.fR = lerp(T.fR, .62 - .5 * b, k); T.hy = lerp(T.hy, (-.045 + .030 * abs(sin(c))) * h, k); T.spX = lerp(T.spX, .24, k); T.hdX = lerp(T.hdX, -.18, k); T.aLx = lerp(T.aLx, -.92 + .16 * sin(c), k); T.aRx = lerp(T.aRx, -.92 - .16 * sin(c), k); T.aLz = lerp(T.aLz, -.02, k); T.aRz = lerp(T.aRz, .02, k); T.eL = lerp(T.eL, 1.65, k); T.eR = lerp(T.eR, 1.65, k); T.wLx = lerp(T.wLx, .8, k); T.wRx = lerp(T.wRx, .8, k); T.hipZ += .05 * cos(c) * k; };
// ---------------------------------------------------------------- what's soft
// carpets lie end to end all the way round the ring street, but for the two that are at the washer's
export const GAP = 50, WASHED = [50, 248 - 360];
export function carpet(x, y, z) {
  const r = hypot(x, z); let a = atan2(x, z) * 180 / PI; if (y > 15.4 && y < 17 && r > 17.05 && r < 20.05) { const k = Math.round((86 - a) / 18), q = 86 - k * 18, m = abs(a - q) * PI / 180 * 18.55; return m < 2.72 && !WASHED.some(w => abs(((q - w + 540) % 360) - 180) < 4); }
  return abs(x) < .92 && (z > 10.4 && z < 16.9 && y > 15.8 || z < -20.2 && z > -26.3 && y > 14); }
export const grass = (x, y, z) => z < -30.6 && y < 17 || hypot(x, z) > 35;
const FURN = { nagham: 'lamp', nadim: 'chair', hams: 'jug', sakina: 'lamp', rafiq: 'chair', umar: 'chair', watch: 'lamp' };
// ----------------------------------------------------------------
export class Soul {
  constructor(G, him, n, o = {}) {
    this.G = G; this.him = him; this.n = n; this.name = o.name || WHO[n][0]; const p = this.p = G.make.person(n, { act: 'idle', townlit: false }); this.root = p.root; this.pos = p.root.position; this.yaw = 0; this.path = null; this.tail = null; this.v = 0; this.tip = .85; this.act = 'idle'; this.still = 0; this.mood = 'calm'; this.k = 1; him.g.add(p.root); G.guests[this.name] = p; if (o.name && !COL[o.name]) { COL[o.name] = WHO[n][1]; PITCH[o.name] = WHO[n][2]; } p.name = this.name; him.ground.posts.push(this.peg = { x: 0, z: 0, r: -1, top: 0 }); this.wide = CAST[n].paunch ? .22 : .15;
    p.over = (T, t) => { tiptoe(T, p, this.tip); this.more?.(T, t); }; this.phase = random() * 9;
  }
  put(x, z, yaw = this.yaw, act = 'idle', y) { this.pos.set(x, y ?? this.him.ground.drop(x, 40, z, 60)?.point.y ?? this.pos.y, z); this.yaw = yaw; this.turnTo = undefined; this.path = this.tail = null; this.act = act; this.p.act = act; this.v = 0; return this; }
  // by the clock: how far round, how far out
  at(deg, r, y, yaw = 0, act) { const [x, , z] = at(deg, r); return this.put(x, z, yaw, act, this.floor(x, z, y + 1)); }
  floor(x, z, from = this.pos.y + 1.1) { return this.him.ground.drop(x, from, z, 4)?.point.y ?? this.pos.y; }
  go(pts, o = {}) { this.path?.ok('cut'); this.tail = null; return new Promise(ok => { this.path = { pts: typeof pts[0] === 'number' ? [pts] : pts, i: 0, v: o.v || 1.7, yaw: o.yaw, act: o.act, ok, wait: o.wait || 0, with: o.with, from: [this.pos.x, this.pos.z] }; this.turnTo = undefined; }); }
  // how far along their own way somebody has got
  along(p) { const q = this.path; let s = 0, bd = 1e9, r = 0, a = q.from; for (const b of q.pts) { const x = b[0] - a[0], z = b[1] - a[1], l = hypot(x, z) || .001, k = clamp(((p.x - a[0]) * x + (p.z - a[1]) * z) / (l * l), 0, 1), d = hypot(p.x - a[0] - x * k, p.z - a[1] - z * k); if (d < bd - .01) { bd = d; r = s + l * k; } s += l; a = b; } return r; }
  look(q) { this.face = q; if (q) this.turnTo = undefined; return this; }                    // a place on him, or something that gives you one
  turn(a) { this.turnTo = a; this.face = null; return this; }
  freeze(on = 1) { this.still = on; return this; }
  get near() { const P = this.G.player.pos; return hypot(P.x - this.pos.x, P.z - this.pos.z) + abs(P.y - this.pos.y) * .5; }
  world(y = 0, o = v3()) { return o.copy(this.pos).setY(this.pos.y + y).applyMatrix4(this.him.g.matrixWorld); }
  tick(dt) {
    const { p, pos } = this; let tv = 0, tx = null, tz, end = false, beck = false; if (this.held) { p.speed = 0; p.act = this.act; p.tick(dt); return; }
    if (this.path && !this.still) { const q = this.path, f = this.G.player.pos, ahead = q.with ? this.along(f) - this.along(pos) : 0; if (q.wait > 0) q.wait -= dt; else if (q.with && this.near > q.with && ahead < 0) { this.yaw = dampAng(this.yaw, atan2(f.x - pos.x, f.z - pos.z), 5, dt); beck = this.near > q.with + 1.5; } else { const [x, z] = q.pts[q.i], d = hypot(x - pos.x, z - pos.z), last = q.i === q.pts.length - 1; if (d < (last ? .07 : .30)) { if (last) { this.path = null; if (q.yaw !== undefined) this.turnTo = q.yaw; if (q.act) this.act = q.act; q.ok('done'); } else q.i++; } else { tx = x; tz = z; end = last; tv = last ? min(q.v, .35 + d * 2.6) : q.v; if (ahead > 1.2) tv *= 1.9; } } }
    else if (this.to && !this.still) { const [x, z] = this.to(), d = hypot(x - pos.x, z - pos.z); if (d > .05) { tx = x; tz = z; end = true; tv = min(5, .2 + d * 6); } }
    else if (this.tail && !this.still) { const { P, gap, side } = this.tail, T = P.trail; let l = hypot(P.pos.x - pos.x, P.pos.z - pos.z); if (abs(P.pos.y - pos.y) > 6) { const c = T[0] || P.pos; pos.copy(c); } let s = 0, a = P.pos, q = null; for (let i = T.length - 1; i >= 0; i--) { const b = T[i], e = hypot(a.x - b.x, a.z - b.z); if (s + e >= gap) { const k = (gap - s) / max(e, .001); q = [a.x + (b.x - a.x) * k, a.z + (b.z - a.z) * k]; if (side && e > .05) { const x = q[0] + (a.z - b.z) / e * side, z = q[1] - (a.x - b.x) / e * side; if ((this.sT = (this.sT || 0) - dt) < 0) { this.sT = .22; const h = this.him.ground.drop(x, b.y + .9, z, 1.6); this.sOk = !!h && abs(h.point.y - b.y) < .3 && this.G.goat.clear(q[0], b.y, q[1], x, b.y, z) && !this.him.ground.posts.some(o => o.r > 0 && o !== this.peg && hypot(o.x - x, o.z - z) < o.r + .2); } if (this.sOk) q = [x, z]; } break; } s += e; a = b; } if (q && l > gap * .8) { const d = hypot(q[0] - pos.x, q[1] - pos.z); if (d > (this.v > .2 ? .10 : .45)) { tx = q[0]; tz = q[1]; end = true; tv = min(max(P.pace * 1.15, 1.6) + max(0, d - 1.2) * 1.5, .3 + d * 3.2, 7); } } }
    this.v = damp(this.v, tv, tx === null ? 12 : 8, dt); if (tx !== null) { const a = atan2(tx - pos.x, tz - pos.z), d = hypot(tx - pos.x, tz - pos.z), s = min(d, this.v * dt); this.yaw = dampAng(this.yaw, a, 9, dt); pos.x += sin(a) * s; pos.z += cos(a) * s; pos.y = damp(pos.y, this.floor(pos.x, pos.z), 18, dt); } else if (!this.still) { const f = typeof this.face === 'function' ? this.face() : this.face; if (this.turnTo !== undefined) this.yaw = dampAng(this.yaw, this.turnTo, 6, dt); else if (f) this.yaw = dampAng(this.yaw, atan2(f.x - pos.x, f.z - pos.z), 5, dt); }
    if (this.hopT > 0) this.hopT -= dt; p.speed = this.v > .12 && tx !== null ? this.v : 0; p.act = p.speed ? 'idle' : this.still ? FURN[this.n] || 'jug' : beck ? 'beckon' : this.act; p.snap = 0; if (this.still) p.speed = 0; p.yaw = this.yaw; this.root.rotation.y = this.yaw; p.tick(dt); this.dust?.tick(dt, p.speed); { const g = this.peg; g.x = pos.x; g.z = pos.z; g.top = pos.y + p.h * .8; g.r = this.tail || this.to || this.path || this.thin || !this.root.visible || /^(sleep|lie)/.test(p.act) || abs(this.G.player.pos.y - pos.y) > 2 ? -1 : this.wide; }
    if (this.n === 'hams') { const s = p.speed, w = sin(p.t * 1.7); this.curl = damp(this.curl || 0, clamp(s * .16, 0, .5), 4, dt); p.turn('curl0', this.curl * .4 + .04 * w, 0, .05 * w); p.turn('curl1', this.curl * .7 + .06 * w, 0, .10 * sin(p.t * 1.7 - .8)); p.turn('curl2', this.curl * .9 + .08 * w, 0, .16 * sin(p.t * 1.7 - 1.6)); }
  }
  wear(d) { this.dust?.off(); this.dust = d; this.root.children[0].visible = !d; if (d) d.on(this.root); return this; }
  off() { this.dust?.off(); this.root.removeFromParent(); this.him.ground.posts = this.him.ground.posts.filter(q => q !== this.peg); if (this.G.guests[this.name] === this.p) delete this.G.guests[this.name]; }
}
// ----------------------------------------------------------------
// He doesn't look. Looking's no use, you only see things. He listens, and he can tell a cat from a kettle at sixty paces
//   post: { x, z, yaw, act }    on.hark(where)  on.cat(n)  on.caught(n)  on.done()    g.off_: he's having his tea
export class Guard extends Soul {
  constructor(G, him, n, post, o = {}) { super(G, him, n, o); this.post = post; this.on = o.on || {}; this.tip = .7; this.st = 'post'; this.t = 0; this.cats = 0; this.hits = 0; this.put(post.x, post.z, post.yaw, post.act, post.y); const h0 = him.spare.horn.clone(), h = new THREE.Group(), k = CAST[n].h > 1.6 ? .158 : .176, H = this.tin = new THREE.Group(); h0.position.copy(him.spare.horn.userData.at); h.add(h0); H.add(h); h.rotation.y = -2.25; this.rest = h.quaternion.clone(); h.scale.setScalar(k / .158 * (o.horn || .82)); this.p.attach('head', H, -k * .98, k * .80, k * .02); this.p.face.set('sleep'); }
  // something went tok
  hear(x, z, loud = 1) { if (this.off_ || this.st === 'lead' || this.st === 'came' || this.st === 'go') return false; const d = hypot(x - this.pos.x, z - this.pos.z); if (d > this.ears * loud) return false; this.spot = { x, z }; if (this.st === 'hark') { this.t = min(this.t, .9); return true; } this.st = 'hark'; this.t = 0; this.act = 'horn'; this.path = null; this.on.hark?.(this.spot); return true; }
  get ears() { return 13; }
  get listening() { return this.st === 'hark' && this.t > 1.15; }
  tick(dt) {
    this.t += dt; const { G, pos, post } = this, P = G.player, moving = P.pace > .45 || !P.grounded; const s = this.st;
    if (s === 'hark') { this.look(this.spot); if (this.t > 1.15 && moving && this.near < this.ears) { this.st = 'came'; this.t = 0; this.hits++; this.come_(); } else if (this.t > 3.1) { this.cats++; this.st = 'post'; this.t = 0; this.face = null; this.on.cat?.(this.cats); this.back(); } }
    super.tick(dt); { const q = this.fl = damp(this.fl || 0, this.p.act === 'floorear' && !this.p.speed ? 1 : 0, 5, dt), h = this.tin.children[0]; if (q > .01) { this.tin.getWorldQuaternion(Q1).invert(); h.quaternion.copy(this.rest).slerp(Q2.copy(Q1).multiply(DOWN), q); } else h.quaternion.copy(this.rest); }
    if (!this.p.talking && this.p.face.mood !== (this.eyesOpen || 'sleep')) this.p.face.set(this.eyesOpen || 'sleep');
  }
  // to wherever that came from, and the horn on top of whatever's there
  async come_() { const { G } = this, P = G.player; const d = this.near, a = atan2(P.pos.x - this.pos.x, P.pos.z - this.pos.z), k = max(0, d - .95); this.on.coming?.(); this.act = 'horn'; if (k > .1) await this.go([this.pos.x + sin(a) * k, this.pos.z + cos(a) * k], { v: 3.4 }); this.look(P.pos); this.st = 'lead'; await this.on.caught?.(this.hits); this.back(); }
  back() { const q = this.post; this.face = null; if (this.off_) return; this.st = hypot(this.pos.x - q.x, this.pos.z - q.z) < .1 ? 'post' : 'go'; if (this.st === 'post') { this.turnTo = q.yaw; this.act = q.act; return; } this.go([q.x, q.z], { v: 1.5, yaw: q.yaw, act: q.act }).then(r => { if (r === 'done') this.st = 'post'; }); }
}
// ----------------------------------------------------------------
// The weather under his nose: a few white strokes, going the way it's going. from, to: him-places. want: -1 in .. 1 out
export class Gust {
  constructor(him, n = 22) { this.him = him; this.n = n; const g = this.g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(n * 18), 3)); g.setAttribute('a', new THREE.BufferAttribute(new Float32Array(n * 6), 1)); this.o = new THREE.Mesh(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, vertexShader: 'attribute float a; varying float v; void main(){ v = a; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'varying float v; void main(){ gl_FragColor = vec4(.93, .96, 1., v); }' })); this.o.frustumCulled = false; this.o.renderOrder = 6; him.g.add(this.o); this.p = Array.from({ length: n }, (_, i) => ({ k: i / n, x: 0, y: 0, s: 1, w: 0 })); this.k = 0; }
  // the way out of it, from his nostrils down over his lip and away over his beard
  way(k, p, o) { const z = -85 + 24 * k, x = p.x * (.8 + 3.6 * k), y = 20.6 + 1.3 * smooth(.12, .45, k) + (.6 + p.y * 2.2) * smooth(0, .5, k); return o.set(x + .35 * sin(k * 9 + p.w), y + .25 * sin(k * 7 + p.w * 2), z); }
  tick(dt, want) { this.k = damp(this.k, want, 4, dt); const P = this.g.attributes.position, A = this.g.attributes.a, q = abs(this.k); this.o.visible = q > .06; this.p.forEach((p, i) => { p.k += dt * this.k * .62 * p.s; if (p.k > 1 || p.k < 0) { p.k = p.k > 1 ? 0 : 1; p.x = (random() - .5) * 2; p.y = random(); p.s = .7 + random() * .6; p.w = random() * 9; } const l = .055 * p.s * sign_(this.k), a = this.way(clamp(p.k, 0, 1), p, V), b = this.way(clamp(p.k - l, 0, 1), p, U), e = .016 + .012 * p.y, c = min(1, 5 * p.k * (1 - p.k)) * q * .55; const S = i * 6, s = (j, v, up, al) => { P.setXYZ(S + j, v.x, v.y + up, v.z); A.setX(S + j, al); }; s(0, a, e, c); s(1, a, -e, c); s(2, b, 0, 0); s(3, a, e, c); s(4, a, -e, c); s(5, b, .004, 0); }); P.needsUpdate = A.needsUpdate = true; }
  off() { this.o.removeFromParent(); }
}
const sign_ = v => v < 0 ? -1 : 1;
// ----------------------------------------------------------------
// Put a dust sheet on anybody and they're a chair. Two slippers show, if you know where to look
const mats = {}; const sheet = () => mats.s ??= [cel({ side: THREE.DoubleSide, shadowSide: THREE.BackSide }), ink({ width: 1 })];
export const solid = o => { const g = baked(o), a_ = o.userData.at, [m, l] = sheet(), q = new THREE.Group(), a = new THREE.Mesh(g, m), b = new THREE.Mesh(g, l); if (a_) g.translate(a_.x, a_.y, a_.z); a.castShadow = a.receiveShadow = true; q.add(a, b); return q; };
export class Dust {
  constructor(him, n, feet = 1) { const g = this.g = new THREE.Group(); this.n = n; this.body = solid(him.spare[n]); g.add(this.body); this.feet = []; if (feet) for (const s of [-1, 1]) { const f = solid(him.spare.slip); f.position.set(s * .10, 0, .02); g.add(f); this.feet.push(f); } this.ph = 0; this.sq = this.sv = 0; this.lean = 0; }
  tick(dt, v = 0) { this.ph += dt * (v > .1 ? 2.2 + v * 3.2 : 0); const p = this.ph, k = min(1, v / 1.2); this.sv += (-this.sq * 160 - this.sv * 10) * min(dt, .04); this.sq += this.sv * min(dt, .04); this.lean = damp(this.lean, clamp(v * .05, 0, .14), 6, dt); const b = this.body; b.position.y = abs(sin(p)) * .045 * k; b.rotation.set(this.lean, sin(p) * .07 * k, sin(p) * .075 * k); b.scale.set(1 - this.sq * .5, 1 + this.sq, 1 - this.sq * .5); this.feet.forEach((f, i) => { const q = p + i * PI; f.position.z = .06 + sin(q) * .13 * k; f.position.y = max(0, cos(q)) * .07 * k; }); }
  poke(v = -1) { this.sv += v; }
  on(root) { root.add(this.g); return this; }
  off() { this.g.removeFromParent(); }
}
// ----------------------------------------------------------------
// Four striped socks for the gentleman. (He eats one.) And a pair of felt slippers for the lady
export class Socks {
  constructor(G, him) { const b = this.b = G.goat.b; this.s = {}; for (const n of ['FL', 'FR', 'BL', 'BR']) { const o = solid(him.spare.sock), B = b.b['low' + n]; o.scale.setScalar(1.12); this.s[n] = { o, h: b.attach('low' + n, o, 0, -B.at.y, 0) }; } }
  bare(n) { const q = this.s[n]; if (!q) return null; const o = q.o; q.h.removeFromParent(); delete this.s[n]; return o; }
  off() { for (const n in this.s) this.s[n].h.removeFromParent(); this.s = {}; }
}
export class Slippers {
  constructor(p, him, k = 1.16) { this.h = ['L', 'R'].map(s => { const o = solid(him.spare.slip), B = p.b['foot' + s]; o.scale.setScalar(k); return p.attach('foot' + s, o, 0, -B.at.y - .004, .012); }); }
  off() { this.h.forEach(h => h.removeFromParent()); }
}
// ----------------------------------------------------------------
// A sheet with somebody at every corner of it, and shortly somebody in the middle.  corners: four functions that say where a hand is
export class Net {
  constructor(him, corners) { const n = this.n = 14, g = new THREE.PlaneGeometry(1, 1, n, n), c = new Float32Array(g.attributes.position.count * 4), a = new THREE.Color('#f3ead8'), b = new THREE.Color('#5f7fa8'), u = g.attributes.uv; for (let i = 0; i < u.count; i++) { const v = u.getY(i), q = v > .82 && v < .93 || v > .07 && v < .18 ? b : a; c.set([q.r, q.g, q.b, 0], i * 4); } g.setAttribute('color', new THREE.BufferAttribute(c, 4)); this.uv = Float32Array.from(u.array); u.array.fill(0); this.g = g; this.o = new THREE.Group(); const [, l] = sheet(), A = new THREE.Mesh(g, mats.n ??= cel({ side: THREE.DoubleSide })), B = new THREE.Mesh(g, l); A.castShadow = A.receiveShadow = true; A.frustumCulled = B.frustumCulled = false; this.o.add(A, B); him.g.add(this.o); this.corners = corners; this.sag = .16; this.v = 0; this.want = .16; this.at = [.5, .5]; this.wide = .30; this.t = 0; }
  // where the middle of it is
  mid(o = v3()) { o.set(0, 0, 0); for (const f of this.corners) o.add(f()); return o.multiplyScalar(.25).setY(o.y - this.sag); }
  tick(dt) { this.t += dt; const h = min(dt, .04); for (let i = 0; i < 2; i++) { this.v += ((this.want - this.sag) * 130 - this.v * 7) * h / 2; this.sag += this.v * h / 2; } const [a, b, c, d] = this.corners.map(f => f()), P = this.g.attributes.position, [px, py] = this.at; for (let i = 0; i < P.count; i++) { const u = this.uv[i * 2], v = this.uv[i * 2 + 1], w = 1 - v, l = 1 - u, dd = hypot(u - px, v - py), e = 16 * u * l * v * w, s = this.sag * (e * .35 + .65 * Math.exp(-dd * dd / (2 * this.wide * this.wide)) * min(1, e * 3)); P.setXYZ(i, l * v * a.x + u * v * b.x + u * w * c.x + l * w * d.x, l * v * a.y + u * v * b.y + u * w * c.y + l * w * d.y - s + .018 * e * sin(this.t * 3 + u * 7 + v * 4), l * v * a.z + u * v * b.z + u * w * c.z + l * w * d.z); } P.needsUpdate = true; this.g.computeVertexNormals(); }
  off() { this.o.removeFromParent(); }
}

// ----------------------------------------------------------------
// A thing somebody knitted, and what's left of it. k: 0 a hat, 1 a very long piece of wool
const ROWS = 15, D = v3(), X = v3(), Y = v3();
export class Wool {
  constructor(o) { this.o = o; const g = o.geometry; g.computeBoundingBox(); const b = g.boundingBox; this.y0 = b.min.y - .02; this.h = b.max.y - b.min.y + .04; this.row = this.h / ROWS; this.u = o.material.uniforms.wool.value; this.u.set((b.min.x + b.max.x) / 2, (b.min.z + b.max.z) / 2, -99, this.row); this.R = (b.max.x - b.min.x) / 2; this.k = 0; const p = g.attributes.position, n = this.ring = new Float32Array(ROWS + 2); for (let i = 0; i < p.count; i++) { const r = hypot(p.getX(i) - this.u.x, p.getZ(i) - this.u.y), q = clamp((p.getY(i) - this.y0) / this.row, 0, ROWS + 1) | 0; n[q] = max(n[q], r); } for (let i = 1; i < n.length; i++) n[i] ||= n[i - 1]; this.set(0); }
  set(k) { this.k = k; const t = k * (ROWS + 1); this.u.z = k <= 0 ? -99 : this.y0 + (t - 1) * this.row; this.o.visible = k < 1; return this; }
  // where the end of it is, in the hat's own place
  end(o = v3()) { const t = this.k * (ROWS + 1), y = clamp(this.y0 + (t - 1) * this.row + this.row * (t % 1), this.y0, this.y0 + this.h), a = (t % 1 - .5) * 6.2831853, r = this.ring[clamp((y - this.y0) / this.row | 0, 0, ROWS)] || .1; return o.set(this.u.x + sin(a) * r, y, this.u.y + cos(a) * r).applyMatrix4(this.o.matrixWorld); }
}
// And the wool. It hangs between two places, or from one of them and streams out behind
export class Yarn {
  constructor(scene, col, len = 9, r = .045, n = 26) { this.n = n; this.r = r; this.len = len; const g = this.geo = new THREE.BufferGeometry(), N = n * 5, P = new Float32Array(N * 3), C = new Float32Array(N * 4), c = new THREE.Color(col), I = []; for (let i = 0; i < N; i++) C.set([c.r, c.g, c.b, 0], i * 4); for (let i = 0; i < n - 1; i++) for (let j = 0; j < 5; j++) { const a = i * 5 + j, b = i * 5 + (j + 1) % 5; I.push(a, b, a + 5, b, b + 5, a + 5); } g.setAttribute('position', new THREE.BufferAttribute(P, 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(N * 3), 3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('color', new THREE.BufferAttribute(C, 4)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(N * 2), 2)); g.setIndex(I); this.o = new THREE.Mesh(g, cel({ side: THREE.DoubleSide })); this.o.frustumCulled = false; scene.add(this.o); this.p = Array.from({ length: n }, () => v3()); this.t = random() * 9; this.a = v3(); this.b = null; this.on = 0; }
  // all of it here, to begin with
  at(p) { this.p.forEach(q => q.copy(p)); this.a.copy(p); this.on = 1; return this; }
  tick(dt) {
    const { p, n, a, b } = this, T = this.t += dt; this.o.visible = !!this.on; if (!this.on) return; p[0].copy(a);
    if (b) { const L = a.distanceTo(b), sag = min(1.6, L * .06) + max(0, this.len - L) * .25; for (let i = 1; i < n; i++) { const t = i / (n - 1), w = sin(t * PI); p[i].lerpVectors(a, b, t); p[i].y -= sag * w * (this.slack ?? 1); p[i].x += .12 * w * sin(T * 7 + t * 9); p[i].z += .12 * w * cos(T * 6 + t * 8); } }
    else { const d = this.len / (n - 1), fall = this.fall ?? 1.4; for (let i = 1; i < n; i++) { const q = p[i], o = p[i - 1], t = i / n; q.y -= fall * dt * t; q.x += (this.wx || 0) * dt * t + .9 * dt * t * sin(T * 5.2 - i * .55); q.z += (this.wz || 0) * dt * t + .5 * dt * t * cos(T * 4.4 - i * .6); q.y += 1.5 * dt * t * sin(T * 6.1 - i * .7); D.copy(q).sub(o); const l = D.length() || 1; if (l > d) q.copy(o).addScaledVector(D, d / l); } }
    const A = this.geo.attributes.position.array, B = this.geo.attributes.normal.array; for (let i = 0; i < n; i++) { D.copy(p[min(n - 1, i + 1)]).sub(p[max(0, i - 1)]).normalize(); if (D.lengthSq() < .5) D.set(1, 0, 0); X.set(0, 1, 0).cross(D); if (X.lengthSq() < 1e-4) X.set(1, 0, 0); X.normalize(); Y.copy(D).cross(X); const r = this.r * (i === n - 1 ? .4 : 1); for (let j = 0; j < 5; j++) { const q = j / 5 * 6.2831853, c = cos(q), s = sin(q), k = (i * 5 + j) * 3; for (let e = 0; e < 3; e++) { const w = X.getComponent(e) * c + Y.getComponent(e) * s; B[k + e] = w; A[k + e] = p[i].getComponent(e) + w * r; } } }
    this.geo.attributes.position.needsUpdate = this.geo.attributes.normal.needsUpdate = true;
  }
  off() { this.o.removeFromParent(); this.geo.dispose(); }
}
