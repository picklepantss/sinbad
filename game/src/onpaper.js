// Getting about in the garden behind the door. You can only stand where there's shade; the light is on a goat's horns; and the goat
// has eaten his own shadow, so he weighs nothing and can stand anywhere he likes. When he moves, the ground does.
//   Q / the goat's button: whose legs the stick is      She keeps her place in a shadow: move the light and she goes along with it
import * as THREE from 'three';
import { UP } from './garden.js';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
import { wait } from './stage.js';
const { sin, cos, PI, abs, min, max, hypot, atan2, random, sign } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), U = v3(), B = v3(), FLY = .13, GOAT = 5.4;
export class OnPaper {
  constructor(G, garden) {
    Object.assign(this, { G, g: garden, who: 'her', may: 0, lamp: 'stand', low: 1.35, ly: 1.35, vx: 0, vz: 0, gy: 0, vy: 0, wig: 0, k: null, ok: v3(), safe: null, falls: 0, falling: 0, swept: 0, tee: 0, on: 1, t: 0, dist: 0 }); const { player: P, goat } = G, me = this;
    this.solids = [[0, 32, 1.35], ...garden.cyp.map(([x, z, , s]) => [x, z, .85 * s]), [0, 142, 1.9]]; this.walls = [[-1.75, 1.75, -.55, .55, 4.2], [-26.5, 26.5, 54.4, 55.6, 6.0]];
    garden.ground.bound = (p, v, who) => this.bound(p, v, who); this.first = dt => this.before(dt); this.eyes = (dt, cam, I) => this.look(dt, cam, I); G.hey = () => this.swap(); G.heyLabel = () => this.may && this.on && !this.falling && !P.locked ? this.who === 'her' ? 'Fulful' : 'Tamra' : ''; goat.mode = 'show'; goat.b.lookAt = null; this.limbs = G.tamra.over = (T, t) => this.arms(T, t);
  }
  off() { const { G, g } = this; this.on = 0; g.ground.bound = null; if (G.hey) G.hey = null; G.heyLabel = null; if (G.eyes === this.eyes) G.eyes = null; if (G.tamra.over === this.limbs) G.tamra.over = null; G.player.frozen = false; }
  // whose turn is it
  swap(to = this.who === 'her' ? 'goat' : 'her') {
    const { G } = this, { player: P, sound } = G; if (!this.may || !this.on || this.falling || !P.grounded || to === this.who) return; this.who = to; if (to === 'goat') { P.frozen = true; P.vel.set(0, 0, 0); sound.bleat(.08); G.goat.b.squash(2); this.dist = 0; } else { P.frozen = false; this.vx = this.vz = 0; sound.pop(1.2, .06); G.cam.hold = 1.2; } this.swaps = (this.swaps || 0) + 1; this.onswap?.(to);
  }
  // he goes there by himself
  send(pts, v = 3.6) { this.path?.ok(false); return new Promise(ok => { this.path = { pts: typeof pts[0] === 'number' ? [pts] : pts, i: 0, v, ok }; }); }
  put(x, z, yaw) { const { goat } = this.G; goat.place(this.g.ground, x, z, yaw, 0); goat.mode = 'show'; this.gy = this.vx = this.vz = this.vy = 0; this.path?.ok(false); this.path = null; }
  hop(v = 5.2) { if (this.gy > .02) return; this.vy = v; this.gy = .021; this.G.sound.whoosh(.07); this.G.goat.b.squash(2); }
  // where the light is, if he's got it
  horns(o, x = this.G.goat.pos.x, z = this.G.goat.pos.z, a = this.G.goat.yaw) { return o.set(x + sin(a) * .52, this.ly + this.gy, z + cos(a) * .52); }
  free(x, z) { for (const [a, b, r] of this.solids) { const dx = x - a, dz = z - b, d = hypot(dx, dz); if (d < r) return this.gy > 5.2 ? null : [a + dx / (d || 1) * r, b + dz / (d || 1) * r]; } for (const [x0, x1, z0, z1, h] of this.walls) if (this.gy < h && x > x0 && x < x1 && z > z0 && z < z1) { const q = [x - x0, x1 - x, z - z0, z1 - z], i = q.indexOf(min(...q)); this.wall = 1; return i === 0 ? [x0, z] : i === 1 ? [x1, z] : i === 2 ? [x, z0] : [x, z1]; } return null; }
  before(dt) {
    if (!this.on) return; const { G, g } = this, { player: P, goat, input: I } = G, p = P.pos, gp = goat.pos; this.t += dt; this.swept = damp(this.swept, 0, 5, dt); this.tee = max(0, this.tee - dt);
    // where in whose shadow she is, before anything moves
    const held = P.grounded && !this.falling && !P.climb; this.k = held ? g.grip(p.x, p.z, this.k) : null; if (this.k && held) this.last = this.k;
    // him
    let wx = 0, wz = 0, top = GOAT; const mine = this.who === 'goat' && !P.locked && this.may && !this.falling;
    if (mine) { const m = min(1, hypot(I.mx, I.my)); if (m > .1) { const a = atan2(-I.mx, I.my) + G.cam.yaw; wx = sin(a) * top * m; wz = cos(a) * top * m; } if (I.jump) this.hop(); this.push = m > .5 && this.wall ? (this.push || 0) + dt : 0; if (this.push > .35) { this.push = 0; this.hop(this.high || 7.4); } }
    else if (this.path) { const q = this.path, [x, z] = q.pts[q.i], dx = x - gp.x, dz = z - gp.z, d = hypot(dx, dz), end = q.i === q.pts.length - 1; if (d < (end ? .10 : .5)) { if (end) { this.path = null; q.ok(true); } else q.i++; } else { const v = end ? min(q.v, .5 + d * 2.6) : q.v; wx = dx / d * v; wz = dz / d * v; } }
    else if (this.wish) { const w = this.wish(dt); if (w) { const dx = w[0] - gp.x, dz = w[1] - gp.z, d = hypot(dx, dz), v = min(w[2] || 3.4, d * 2.2); if (d > .05) { wx = dx / d * v; wz = dz / d * v; } } }
    this.vx = damp(this.vx, wx, 5, dt); this.vz = damp(this.vz, wz, 5, dt); this.wall = 0; if (this.gy > .02 || this.vy > 0) { this.vy -= (this.vy > 0 ? 5.0 : 3.6) * dt; this.gy = max(0, this.gy + this.vy * dt); if (!this.gy) { this.vy = 0; goat.b.squash(-3); } }
    const sp = hypot(this.vx, this.vz), turn = this.face !== undefined && sp < .4 ? this.face : sp > .25 ? atan2(this.vx, this.vz) : null, yaw1 = turn === null ? goat.yaw : dampAng(goat.yaw, turn, 7, dt), x0 = gp.x, z0 = gp.z, yaw0 = goat.yaw; this.ly = damp(this.ly, this.low, 4, dt);
    // one step for him may be a very long way for her: he's not allowed to go faster than she can hold on
    let f = 1; for (let i = 0; i < 3; i++) { let nx = x0 + this.vx * dt * f, nz = z0 + this.vz * dt * f; const o = this.free(nx, nz); if (o) [nx, nz] = o; if (this.keep) [nx, nz] = this.keep(nx, nz); nx = clamp(nx, -25.5, 25.5); nz = clamp(nz, -7, 151); gp.set(nx, 0, nz); goat.yaw = yaw0 + (yaw1 - yaw0) * f; if (this.lamp === 'goat') this.horns(g.lamp); g.turn(); if (!this.k?.c || !this.k.c.on) break; g.place(this.k, V); const d = hypot(V.x - p.x, V.z - p.z), lim = (this.most || 8.5) * dt; if (d <= lim || i === 2) break; f *= clamp(lim / d * .92, .04, 1); }
    if (typeof this.lamp !== 'string') { g.lamp.copy(this.lamp); g.turn(); }
    // and her, with it
    if (this.k?.c && this.k.c.on) { g.place(this.k, V); const dx = V.x - p.x, dz = V.z - p.z, d = hypot(dx, dz), l = min(d, 11 * dt); if (d > .0004) { p.x += dx / d * l; p.z += dz / d * l; for (const [a, b, r] of this.solids) { const ex = p.x - a, ez = p.z - b, e = hypot(ex, ez), q = r * .72; if (e < q) { p.x = a + ex / (e || 1) * q; p.z = b + ez / (e || 1) * q; } } this.swept = max(this.swept, min(1, d / dt / 5)); this.way = atan2(dx, dz); } }
    this.ok.copy(p); if (P.frozen && this.who === 'goat') { const a = this.swept > .25 ? this.way : atan2(gp.x - p.x, gp.z - p.z); P.yaw = dampAng(P.yaw, a, this.swept > .25 ? 4 : 2, dt); }
    // what he looks like while he's doing it
    const b = goat.b; b.speed = damp(b.speed || 0, sp > .2 ? sp : 0, 10, dt); if (b.speed < .1) b.speed = 0; b.act = b.speed ? 'idle' : this.act || 'idle'; b.air = this.gy > .15 ? 1 : 0; b.vy = this.vy; b.lookAt = b.speed || this.act ? null : U.copy(P.wp).setY(P.wp.y + 1); const fl = this.weigh ? 0 : FLY + .05 * sin(this.t * 1.9); b.root.position.set(gp.x, gp.y + this.gy + fl, gp.z); b.root.rotation.set(this.weigh ? 0 : .05 * sin(this.t * 1.3), goat.yaw, this.weigh ? 0 : .06 * sin(this.t * 1.7 + 1)); gp.y = 0;
    const F = g.U.foot.value, h = max(0, p.y); F.set(p.x, p.z, .34 + h * .16, this.falling ? 0 : clamp(1 - h * .16, .35, 1)); g.eye.set(lerp(p.x, gp.x, .3), 0, lerp(p.z, gp.z, .3));
  }
  // is there anywhere to put a foot that way? How far off is it
  over(p, a, from = .9, to = 3.7) { const { g } = this; for (let q = from; q <= to; q += .15) if (g.dark(p.x + sin(a) * q, p.z + cos(a) * q) > .62 && g.dark(p.x + sin(a) * (q + .3), p.z + cos(a) * (q + .3)) > .5) return q + .22; return 0; }
  near(p, r) { const { g } = this; for (let q = .15; q <= r; q += .15) for (let i = 0; i < 12; i++) { const a = i * PI / 6; if (g.dark(p.x + sin(a) * q, p.z + cos(a) * q) > .62) return [p.x + sin(a) * (q + .05), p.z + cos(a) * (q + .05)]; } return null; }
  bound(p, v, P) {
    const { G, g } = this; if (!this.on || this.falling) return; if (p !== P.pos) { if (g.dark(p.x, p.z) < .4) p.x += .001; return; } if (P.frozen || p.y > .4 || !P.grounded) { this.was = P.grounded && !P.frozen; if (!P.grounded && p.y < -.5) this.rip(); return; }
    if (g.dark(p.x, p.z) > .42) { this.was = 1; this.ok.copy(p); return; }
    if (!this.was) { const q = this.near(p, .85); this.was = 1; if (q) { p.x = q[0]; p.z = q[1]; this.ok.copy(p); return; } if (g.dark(this.ok.x, this.ok.z) > .42 && hypot(p.x - this.ok.x, p.z - this.ok.z) < .3) { p.x = this.ok.x; p.z = this.ok.z; return; } return this.rip(); }
    // off the edge, on her own two feet. Is it a crack, a jump, or the end of the world?
    const o = this.ok, s = hypot(v.x, v.z); if (g.dark(o.x, o.z) < .38) { const q = this.near(p, 1.1); if (q) { p.x = q[0]; p.z = q[1]; o.copy(p); return; } return this.rip(); } if (s > .4) { const a = atan2(v.x, v.z); for (const q of [.25, .5, .75]) if (g.dark(p.x + sin(a) * q, p.z + cos(a) * q) > .6) return; if (s > 2.6) for (const e of [0, .22, -.22, .45, -.45]) { const q = this.over(p, a + e); if (!q) continue; const t = clamp(q / 5.6, .40, .66); v.set(sin(a + e) * q / t, 14.5 * t / 2, cos(a + e) * q / t); P.grounded = false; P.coyote = 0; P.jumped = true; P.leap = 0; this.was = 0; this.fly = { x: v.x, z: v.z }; P.onJump?.(); this.hops = (this.hops || 0) + 1; return; } }
    const x = p.x, z = p.z; if (g.dark(x, o.z) > .42) { p.z = o.z; v.z = 0; } else if (g.dark(o.x, z) > .42) { p.x = o.x; v.x = 0; } else { p.x = o.x; p.z = o.z; if (s > 1.2) this.tee = .5; v.x *= .2; v.z *= .2; }
  }
  // through the bottom of the page, and in again at the top
  async rip() {
    const { G, g } = this, { player: P, sound, tamra } = G, p = P.pos, H = g.U.hole.value, x = p.x, z = p.z; if (this.falling) return; this.falling = 1; this.falls++; const gen = this.gen = (this.gen || 0) + 1, live = () => this.on && this.gen === gen; P.frozen = true; P.vel.set(0, 0, 0); G.hush?.(); sound.noise('highpass', 3200, 900, .22, .30); sound.noise('bandpass', 1900, 500, .30, .22); G.cam.shake = .15; g.under.position.set(x, -5, z); g.under.visible = true; H.set(x, z, 0, 0); this.eyeAt = P.wp.clone(); tamra.face.set('shock'); this.onrip?.(this.falls);
    let t = 0; while (t < 1.05) { const dt = 1 / 60; t += dt; H.z = .82 * smooth(0, .10, t) * smooth(1.05, .92, t); p.y = t < .22 ? -.10 : -.10 - 9 * (t - .22) ** 2; tamra.act = t < .22 ? 'gasp' : 'waveBig'; P.sync(); await wait(1 / 60); if (!live()) { H.z = 0; return; } }
    H.z = 0; g.under.visible = false; const to = this.home?.() || (this.last?.c?.on ? (q => g.dark(q.x, q.z) > .5 ? [q.x, q.z] : null)(g.place(this.last, V)) : null) || this.den(x, z); p.set(to[0], 6.5, to[1]); P.vel.set(0, -1, 0); P.frozen = false; P.grounded = false; P.airT = .3; this.falling = 0; this.was = 0; this.eyeAt = null; this.ok.set(to[0], 0, to[1]); this.drop = to; tamra.act = 'idle'; if (this.who === 'goat') this.who = 'her'; sound.whistle?.(); this.onback?.(this.falls); await wait(1.0); if (live()) tamra.face.set('calm');
  }
  den(x, z) { let b = null, bd = 1e9; for (const d of this.g.dens) { if (d.k < .5 || d.no) continue; const e = hypot(d.x - x, d.z - z) + (d.z > z + 3 ? 8 : 0); if (e < bd) { bd = e; b = d; } } return b ? [b.x, b.z] : [this.ok.x, this.ok.z]; }
  arms(T, t) { const k = this.tee > 0 ? min(1, this.tee * 4) : 0, s = this.swept > .15 ? this.swept : 0; if (k) { T.aLx = lerp(T.aLx, sin(t * 19) * 1.5, k); T.aRx = lerp(T.aRx, sin(t * 19 + 2) * 1.5, k); T.aLz = -1.1 * k; T.aRz = 1.1 * k; T.spX += -.14 * k + sin(t * 9) * .10 * k; } else if (s && this.G.player.frozen) { T.aLz = lerp(T.aLz, -1.15 + .12 * sin(t * 7), s); T.aRz = lerp(T.aRz, 1.15 + .12 * sin(t * 7 + 1), s); T.aLx *= 1 - s; T.aRx *= 1 - s; T.kL += .34 * s; T.kR += .34 * s; T.lLx -= .22 * s; T.lRx -= .22 * s; T.lLz = .16 * s; T.lRz = -.16 * s; T.hy -= .035 * s; T.spZ += sin(t * 5) * .10 * s; } }
  // when it's him you're steering you look past him, at her: the stick goes round her, and to her, and away
  look(dt, cam, I) {
    const { G, g } = this, { player: P, goat, cam: C } = G; if (this.falling && this.eyeAt) { C.T.lerp(this.eyeAt, 1 - Math.exp(-6 * dt)); C.apply(dt, 52); return; } if (this.who !== 'goat') { C.follow(V.copy(P.wp).setY(max(UP, P.wp.y) + 1.12), dt, I, { heading: P.yaw, auto: 1.0, moving: hypot(I.mx, I.my) > .1, rest: this.rest ?? .34, dist: this.far ?? 5.6, ground: g.ground }); return; }
    const w = this.aim ? this.aim(B) : B.copy(P.wp), gx = goat.pos.x, gz = goat.pos.z, dx = w.x - gx, dz = w.z - gz, sep = hypot(dx, dz), k = this.mid ?? .42, tall = cam.aspect < 1; this.dist = damp(this.dist || 7, clamp(5.6 + sep * .42, 6, 15), 2.5, dt); C.follow(V.set(gx + dx * k, UP + .9 + this.gy * .5, gz + dz * k), dt, I, { heading: sep > 1.2 ? atan2(dx, dz) + (this.skew ?? .22) : null, auto: 1.7, moving: true, dist: this.dist * (tall ? 1.12 : 1), rest: this.tilt ?? .52, ground: g.ground });
  }
}
