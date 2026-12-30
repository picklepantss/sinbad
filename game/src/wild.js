// How to catch a goat. He isn't on rails: he looks at where you are and at where there's room, and goes there. He's a little faster
// than you for as long as he has breath, which isn't long, and just when you've got him he jumps sideways.
// And then what happens when you do get hold of him, because he's stronger than you as well.
import * as THREE from 'three';
import { until, wait } from './stage.js';
import { ACTS, damp, dampAng, clamp, lerp, smooth } from './body.js';
const { sin, cos, PI, hypot, atan2, max, min, abs, sqrt } = Math, V = new THREE.Vector3(), off = (a, b) => { a = (b - a) % (PI * 2); return a > PI ? a - PI * 2 : a < -PI ? a + PI * 2 : a; };
// ---------------------------------------------------------------- what she looks like doing it
// flat out through the air with both arms in front; and then flat out along the ground
ACTS.dive = function (T, t) { const k = this.flat ?? 1; T.hipX = 1.38 * k; T.hy = -this.b.hips.rest.y * .62 * smooth(.2, 1, k); T.spX = -.16 * k; T.hdX = -.62 * k; T.aLx = T.aRx = -2.75 * k; T.aLz = .20; T.aRz = -.20; T.eL = T.eR = .10; T.lLx = -.05 + sin(t * 17) * .22 * (this.kick || 0); T.lRx = .10 - sin(t * 17) * .22 * (this.kick || 0); T.kL = .30 + .5 * (this.kick || 0); T.kR = .18; T.fL = T.fR = .7 * k; };
// on her heels, behind something that isn't going to stop
ACTS.tow = function (T, t) { const k = this.pull ?? 1, b = this.b.hips.rest.y; T.hipX = -.38 * k; T.spX = .16; T.hz = -.10 * this.h * k; T.hy = -b * .17 - .02 * abs(sin(t * 23)); T.aLx = T.aRx = -1.62 + .05 * sin(t * 31); T.aLz = -.08; T.aRz = .08; T.eL = T.eR = .10; T.lLx = -.62 - .10 * k; T.lRx = -.40 - .10 * k; T.kL = .30; T.kR = .52; T.lLz = .16; T.lRz = -.16; T.fL = T.fR = -.55; T.hdX = -.10 + .05 * sin(t * 27); T.hdZ = .06 * sin(t * 19); };
// by the hands, from something
ACTS.dangle = function (T, t) { T.aLx = T.aRx = -2.95; T.aLz = .10; T.aRz = -.10; T.eL = T.eR = .06; T.hdX = -.32; T.spX = .05; const q = this.kick || 0; T.lLx = -.25 + sin(t * 6.1) * (.22 + .4 * q); T.lRx = -.12 - sin(t * 6.1) * (.22 + .4 * q); T.kL = .55 + .3 * sin(t * 6.1 + 1); T.kR = .42 - .3 * sin(t * 6.1 + 1); T.fL = T.fR = .5; };
// how that ends
ACTS.flop = function (T, t) { const h = this.b.hips.rest.y; T.hy = -h + .085 * this.h; T.lLx = -1.42; T.lRx = -1.50; T.lLz = .26; T.lRz = -.26; T.kL = .16; T.kR = .10; T.fL = T.fR = -.25; T.spX = .12; T.hdX = .10; T.hdZ = sin(t * 9) * .16; T.aLx = T.aRx = .30; T.aLz = .52; T.aRz = -.52; T.eL = T.eR = .12; };

export class Wild {
  // o.box: [x0, x1, z0, z1], how much of the world he has to run about in; y: what floor it's on
  constructor(G, o) { this.G = G; this.box = o.box; this.y = o.y; this.t = 0; this.age = 0; this.miss = 0; this.breath = 1.25; this.st = 'look'; this.stT = 0; this.jukeT = 1.2; this.way = 0; this.think = 0; this.busy = 0; this.on = true; this.laugh = 0; G.wild_ = this; G.goat.mode = 'wild'; G.goat.wild = this.to = { x: 0, z: 0, sp: 0, act: 'idle', face: null }; this.done = new Promise(ok => { this.ok = ok; }); until(dt => { if (!this.on) return true; this.tick(min(dt, .05)); return false; }); }
  far() { const P = this.G.player.pos, p = this.G.goat.pos; return hypot(P.x - p.x, P.z - p.z); }
  // nearest bit of him: he's longer than he is wide
  near(x, z) { const g = this.G.goat, fx = sin(g.yaw), fz = cos(g.yaw), dx = x - g.pos.x, dz = z - g.pos.z, t = clamp(dx * fx + dz * fz, -.5, .55); return hypot(dx - fx * t, dz - fz * t); }
  // how tired of this is he? Nobody has to chase a goat for ever
  get worn() { return clamp((this.t - 9) / 17 + this.miss * .20, 0, 1.15); }
  // which way is best: away from her, somewhere with room, and not back the way he came
  pick() {
    const { G } = this, g = G.goat, p = g.pos, P = G.player, [x0, x1, z0, z1] = this.box, px = P.pos.x + P.vel.x * .35, pz = P.pos.z + P.vel.z * .35, d0 = hypot(p.x - px, p.z - pz) || 1; let best = -99, way = this.way;
    for (let i = 0; i < 20; i++) { const a = i * PI / 10, s = sin(a), c = cos(a); let room = 4.4; for (const r of [1.1, 2.2, 3.3, 4.4]) { const x = p.x + s * r, z = p.z + c * r; if (x < x0 || x > x1 || z < z0 || z > z1) { room = r - 1.1; break; } const h = g.ground.drop(x, p.y + 1.2, z, 2.4); if (!h || abs(h.point.y - p.y) > .5) { room = r - 1.1; break; } } if (room > .5 && !g.clear(p.x, p.y, p.z, p.x + s * room, p.y, p.z + c * room, .2)) room *= .3;
      let q = room * .55 - (room < 1 ? 3 : 0); q += ((p.x - px) * s + (p.z - pz) * c) / d0 * lerp(2.6, 1.2, smooth(2, 6, d0)); q += cos(off(a, this.way)) * .75; q += (s * (p.z - pz) - c * (p.x - px)) / d0 * sin(this.age * 1.7 + this.miss * 2) * 1.5; const mx = (x0 + x1) / 2 - p.x; q += s * Math.sign(mx) * smooth(5, 14, abs(mx)) * .9; const nx = p.x + s * 2, nz = p.z + c * 2; q += min(2.4, hypot(nx - px, nz - pz)) * .5; for (const f of g.folk || []) { const fx = f.x - p.x, fz = f.z - p.z, al = fx * s + fz * c; if (al > 0 && al < 3 && abs(fx * c - fz * s) < .8) q -= 1.2; } if (q > best) { best = q; way = a; } }
    this.way = way; return best;
  }
  // out of breath: he can't jump out of the way, and he can't get away either. This is the time to do it
  get blown() { return this.breath < 0; }
  juke() {
    const { G } = this, g = G.goat, P = G.player, L = this.worn, a0 = atan2(g.pos.x - P.pos.x, g.pos.z - P.pos.z), s = off(P.pace > 1 && !P.frozen ? atan2(P.vel.x, P.vel.z) : P.yaw, a0) < 0 ? -1 : 1, [x0, x1, z0, z1] = this.box, ok = (q, w) => { const a = a0 + q * w, x = g.pos.x + sin(a) * 2, z = g.pos.z + cos(a) * 2, h = g.ground.drop(x, g.pos.y + 1.2, z, 2.4); return x > x0 && x < x1 && z > z0 && z < z1 && h && abs(h.point.y - g.pos.y) < .4 && g.clear(g.pos.x, g.pos.y, g.pos.z, x, g.pos.y, z, .2) ? a : null; }, a = ok(s, 1.35) ?? ok(-s, 1.35) ?? ok(s, 2.1) ?? ok(-s, 2.1) ?? ok(s, .6) ?? ok(-s, .6); if (a === null) return false;
    this.way = a; this.jukeT = 2.2 + L * 2; this.breath -= .22; this.set('juke'); g.up = { v: 3.8, sp: this.miss ? 6.4 : 7.6, t: 0 }; g.v = max(g.v, this.miss ? 4 : 6); g.yaw += clamp(off(g.yaw, a), -.7, .7); g.b.squash(2.6); G.sound.boing?.(); this.to.x = g.pos.x + sin(a) * 5; this.to.z = g.pos.z + cos(a) * 5; return true;
  }
  set(s, o = {}) { this.st = s; this.stT = 0; Object.assign(this, o); }
  tick(dt) {
    const { G } = this, g = G.goat, b = g.b, P = G.player, to = this.to, d = this.far(), L = this.worn; this.stT += dt; this.age += dt; if (g.mode !== 'wild' || this.busy > 1) return; if (G.in.at) { to.sp = 0; to.act = 'sniff'; return; } if (!G.in.at) this.t += P.pace > 1 ? dt : dt * .3; this.jukeT -= dt; const look = atan2(P.pos.x - g.pos.x, P.pos.z - g.pos.z), here = g.b.root.getWorldPosition(V).clone(); b.wary = 0; to.act = 'idle'; to.face = null; b.lookAt = null;
    if (this.st === 'look') {                                                            // standing there. He can see you perfectly well
      to.sp = 0; b.lookAt = this.eye ??= new THREE.Vector3(); this.eye.copy(P.wp).setY(P.wp.y + 1.0); this.breath = min(1, this.breath + dt * .45); if (this.stT > .5 && abs(off(g.yaw, look)) > 1.9) to.face = look + 1.4 * Math.sign(off(look, g.yaw)); b.wary = d < 6 ? 1 : 0; if (d > 8.5 && this.stT > 2) { to.act = 'sniff'; b.lookAt = null; }
      const near = P.pace > 2.6 ? lerp(4.1, 1.5, min(1, L)) : lerp(2.5, 1.0, min(1, L)); if (d < near && this.stT > (this.laugh > 0 ? .6 : .12)) { this.way = look + PI; this.think = 0; this.set('run'); b.squash(1.6); if (Math.random() < .5) G.sound.bleat(.10); } }
    else if (this.st === 'run') {
      this.think -= dt; if (this.think < 0) { this.think = .12; this.pick(); } const hurry = 1 - smooth(1.4, 4.0, d); if (this.age > 1.2) this.breath -= dt * lerp(.08, .30, hurry) * (this.miss ? 1.15 : 1); const blown = this.blown; let sp = lerp(2.6, 5.7, hurry); if (blown) sp = lerp(3.5, 2.9, min(1, L)); else sp = lerp(sp, min(sp, 4.3), min(1, L)); to.x = g.pos.x + sin(this.way) * 2.4; to.z = g.pos.z + cos(this.way) * 2.4; to.sp = sp; if (blown && !this.puff) { this.puff = 1; b.face.set('worry'); G.sound.bleat(.08); } if (blown) { b.pant = .3; if (Math.random() < dt * 5) G.W.puff(here.setY(here.y + .95).addScaledVector(V.set(sin(g.yaw), 0, cos(g.yaw)), .75), { n: 1, size: .16, up: .5, d: .5, k: .6, spread: .1, col: '#ffffff' }); } if (this.breath < -1.0 - L * .6) { this.breath = .5; this.puff = 0; b.face.set('sly'); }
      // got him! No: he goes up, sideways, and comes down somewhere else
      if (d < 1.75 && this.jukeT < 0 && !blown && L < .8 && P.pace > 2.5 && !this.busy) this.juke();
      if (d > 7.6) { this.set('look'); this.laugh = 0; } }
    else if (this.st === 'juke') { to.sp = 5.4; if (this.stT > .42 && !g.up) { this.think = 0; this.set('run'); } }
    else if (this.st === 'ha') { to.sp = 0; to.face = look; b.act = 'bleat'; to.act = this.stT % .5 < .3 ? 'bleat' : 'idle'; b.lookAt = null; if (this.stT > (this.busy ? 1.6 : .45)) { this.breath = max(this.breath, .35); this.way = look + PI; this.think = 0; b.face.set('sly'); b.squash(1.6); this.set('run'); } }
    // she ran right into him: hold on
    if (this.age > 1 && !this.busy && !P.locked && !P.swim && this.near(P.pos.x, P.pos.z) < (P.grounded ? .56 : .75) && abs(P.pos.y - g.pos.y) < 1) this.grab();
  }
  // close enough to jump for him? (What the button is there for)
  may() { const P = this.G.player; return this.on && !this.busy && !P.locked && !P.frozen && !P.swim && !P.climb && abs(P.pos.y - this.G.goat.pos.y) < 1.2 && this.far() < 2.8; }
  async dive() {
    if (!this.may()) return; const { G } = this, P = G.player, T = G.tamra, g = G.goat, W = G.W; this.busy = 1; const gv = g.v, tx = g.pos.x + sin(g.dir) * gv * .26 - P.pos.x, tz = g.pos.z + cos(g.dir) * gv * .26 - P.pos.z, a0 = atan2(tx, tz), reach = clamp(hypot(tx, tz) - .45, .5, 2.2); let a = a0, v = clamp(reach / .30, 4.6, 7.3), vy = 2.3, air = true, t = 0, end = null; const y0 = P.pos.y; P.frozen = true; P.grounded = true; P.jumped = false; P.airT = 0; P.vel.set(0, 0, 0); P.slip = null; T.lookAt = null; T.act = 'dive'; T.flat = .35; T.kick = 1; T.snap = 1; T.squash(1.8); T.face.set('sly'); G.sound.whoosh(.12); if (!this.blown && this.worn < .62 && this.st !== 'juke' && !g.up) this.juke();      // he saw that coming wait(.12).then(() => { T.snap = 0; });
    const wide = .34 + min(.42, this.miss * .10) + (this.worn > .5 ? .12 : 0);
    await until(dt => {
      dt = min(dt, .05); t += dt; if (!dt) return false; const p = P.pos; T.flat = min(1, .35 + t * 5); if (air) { const want = atan2(g.pos.x - p.x, g.pos.z - p.z), e = off(a, want); const h = this.st === 'juke' ? [.1, .3, .9, 1.8][min(3, this.miss)] : 2.6; if (abs(e) < 1) a += clamp(e, -h * dt, h * dt); vy -= 13.5 * dt; p.y += vy * dt; } else v = max(0, v - 21 * dt); const s = sin(a), c = cos(a), wall = !g.ground.bvh || !g.clear.call({ ground: P.ground }, p.x, p.y, p.z, p.x + s * .75, p.y, p.z + c * .75, 0); if (wall) v *= .2; p.x += s * v * dt; p.z += c * v * dt; const h = P.ground.drop(p.x, p.y + .7, p.z, 2.4); if (h && p.y <= h.point.y && (vy < 0 || !air)) { if (air) { air = false; T.kick = .2; T.squash(-2.2); G.sound.noise('lowpass', 420, 120, .16, .14); G.cam.shake = max(G.cam.shake, .16); this.puffs(5, .34); } p.y = h.point.y; } else if (!h) { end = 'edge'; return true; }
      P.yaw = a; if (!air && Math.random() < dt * 22) this.puffs(1, .24); if (air || v > 3 ? this.near(p.x + s * .72, p.z + c * .72) < (air ? wide : .36) || this.near(p.x + s * .3, p.z + c * .3) < .42 : 0) { if (abs(p.y - g.pos.y) < 1.1) { end = 'got'; return true; } } return !air && v <= .05 || t > 2;
    });
    if (end === 'got') return this.grab(1);
    // no
    this.miss++; T.kick = 0; T.face.set('ow'); if (this.st !== 'juke' || g.v < 9) { this.set('ha'); g.b.face.set('glad'); G.sound.bleat(.16); wait(.35).then(() => G.sound.bleat(.12)); } this.onMiss && this.onMiss(this.miss); if (end === 'edge') { P.frozen = false; T.act = 'idle'; T.flat = 1; this.busy = 0; return; }
    await wait(.26); let k = 0; await until(dt => { k += dt / .30; T.flat = 1 - smooth(0, 1, k); return k >= 1; }); T.act = 'idle'; T.flat = 1; P.frozen = false; P.vel.set(0, 0, 0); this.busy = 0; wait(.5).then(() => { if (T.face.mood === 'ow') T.face.set('calm'); });
  }
  puffs(n, size) { const { G } = this; G.W.puff(V.copy(G.player.wp).setY(G.player.wp.y + .08).clone(), { n, size, up: .35, d: .5, k: .6, spread: .45, col: '#ecdcb8' }); }
  grab() { if (this.busy > 1) return; this.busy = 2; this.on = false; const { G } = this, P = G.player; P.climb = null; P.frozen = true; P.vel.set(0, 0, 0); G.goat.b.wary = 0; G.goat.up = null; G.sound.pat?.(.2); G.sound.bleat(.22); G.goat.b.face.set('shock'); G.goat.b.squash(-3); G.cam.shake = max(G.cam.shake, .22); G.tamra.face.set('glad'); P.grounded = true; P.airT = 0; this.ok(); }
}
// She has him by the tail, and he has somewhere to be. pts: where he goes. She's on the end of a string, on her heels: what she
// weighs goes on going the way it was going, so she swings out on the corners. Lean on the stick and she swings further
export function tow(G, pts, o = {}) {
  const { player: P, goat: g, tamra: T, W, sound } = G, b = g.b; P.frozen = true; P.towed = 1.9; P.slip = null; T.act = 'tow'; T.pull = .4; T.kick = 0; T.flat = 1; T.lookAt = null; g.mode = 'stay'; g.act = 'idle'; const a0 = T.root.position.clone(), y0 = g.yaw;
  const c = new THREE.CatmullRomCurve3(pts.map(p => new THREE.Vector3(...p)), false, 'centripetal'), LEN = c.getLength(), ground = g.ground, ROPE = .58, vel = new THREE.Vector3(), p = P.pos, at = new THREE.Vector3(), tan = new THREE.Vector3(); let s = 0, v = 0, t = 0, vy = 0, dust = 0, hum = 0, lean = 0, hang = 0; g.mode = 'show'; b.act = 'idle'; b.lookAt = null; b.air = 0;
  { const fx = sin(g.yaw), fz = cos(g.yaw); P.slip = { d: a0.clone().sub(V.set(g.pos.x - fx * (.50 + ROPE), a0.y, g.pos.z - fz * (.50 + ROPE))), t: 0, T: .22, h: .05 }; p.x = g.pos.x - fx * (.50 + ROPE); p.z = g.pos.z - fz * (.50 + ROPE); }
  return until(dt => {
    dt = min(dt, .05); if (!dt) return false; t += dt; const I = G.input, left = LEN - s, pull = clamp(-I.my, 0, 1); v += clamp(min((o.sp || 7.6) * (1 - .22 * pull) * smooth(.0, .5, t - .12), sqrt(2 * 26 * max(0, left)) + .3) - v, -30 * dt, 15 * dt); s = min(LEN, s + v * dt); c.getPointAt(s / LEN, g.pos); c.getTangentAt(min(.999, s / LEN), tan); const h = ground.drop(g.pos.x, g.pos.y + .8, g.pos.z, 2.2); if (h) g.pos.y = h.point.y; g.yaw = g.dir = dampAng(g.yaw, atan2(tan.x, tan.z), t < .5 ? 9 : 16, dt); g.v = v; b.speed = v; g.sync();
    // the string
    at.set(g.pos.x - sin(g.yaw) * .50, 0, g.pos.z - cos(g.yaw) * .50); const cy = G.cam.yaw - ground.group.rotation.y, ix = -(I.mx * cos(cy) - I.my * sin(cy) * 0), sx = cos(cy) * ix, sz = -sin(cy) * ix; vel.x += (sx * 13 - vel.x * 1.1) * dt; vel.z += (sz * 13 - vel.z * 1.1) * dt; p.x += vel.x * dt; p.z += vel.z * dt; let dx = p.x - at.x, dz = p.z - at.z, d = hypot(dx, dz) || 1; if (d > ROPE) { const nx = dx / d, nz = dz / d; p.x = at.x + nx * ROPE; p.z = at.z + nz * ROPE; const gx = sin(g.yaw) * v, gz = cos(g.yaw) * v, out = (vel.x - gx) * nx + (vel.z - gz) * nz; if (out > 0) { vel.x -= nx * out; vel.z -= nz * out; } }
    const q = ground.drop(p.x, p.y + .8, p.z, 2.4), y = q ? q.point.y : g.pos.y; if (p.y > y + .03) { vy -= 15 * dt; p.y = max(y, p.y + vy * dt); hang += dt; } else { if (hang > .1) { T.squash(-2); sound.step(0); } hang = 0; vy = max(0, (y - p.y) / dt * .25); p.y = y; } const face = atan2(at.x - p.x, at.z - p.z); P.yaw = dampAng(P.yaw, face, 18, dt); const side = vel.x * cos(face) - vel.z * sin(face); lean = damp(lean, clamp(-side * .055, -.42, .42), 9, dt); P.lean = lean; T.pull = damp(T.pull, .55 + .45 * smooth(1, 6, v), 8, dt); P.pace = v;
    dust -= dt * v; if (dust < 0) { dust = .55; W.puff(V.copy(P.wp).setY(P.wp.y + .05).clone(), { n: 2, size: .30, up: .45, d: .6, k: .6, spread: .3, col: '#ecdcb8' }); } hum -= dt; if (hum < 0 && v > 2) { hum = .13; sound.noise('bandpass', 620 + v * 40, 380, .14, .022 + .004 * v, .9); } P.sync(); o.tick && o.tick(t, s / LEN); return s >= LEN - .02;
  }).then(() => { P.lean = 0; P.towed = 0; g.v = 0; b.speed = 0; return { vx: vel.x, vz: vel.z, v: hypot(vel.x, vel.z) }; });
}
// he has stopped. She hasn't
export async function spill(G, u, far = 1.5) {
  const { player: P, tamra: T, W, sound } = G, g = G.goat, p = P.pos, a = u.v > .5 ? atan2(u.vx, u.vz) : P.yaw; const y0 = p.y; let v = sqrt(2 * 9 * far), air = 0, vy = 2.4, down = 0; T.act = 'flop'; T.squash(1.6); sound.whoosh(.10); T.face.set('shock');
  await until(dt => { dt = min(dt, .05); if (!dt) return false; air += dt; if (!down) { vy -= 14 * dt; p.y += vy * dt; } else v = max(0, v - 9 * dt); const s = sin(a), c = cos(a), f = P.ground.drop(p.x + s * .4, y0 + 1, p.z + c * .4, 2.6); if (!f || f.point.y > y0 + .22 || !g.clear.call({ ground: P.ground }, p.x, p.y, p.z, p.x + s * .4, p.y, p.z + c * .4, 0)) v = 0; p.x += s * v * dt; p.z += c * v * dt; const h = P.ground.drop(p.x, p.y + .8, p.z, 2.6); if (h && p.y <= h.point.y + .001 && vy < 0) { p.y = h.point.y; if (!down) { down = 1; T.squash(-3.4); G.cam.shake = max(G.cam.shake, .22); sound.tone('sine', 130, 60, .16, .16); W.puff(V.copy(P.wp).clone(), { n: 7, size: .42, up: .5, d: .6, k: .6, spread: .9, col: '#ecdcb8' }); } } P.yaw = dampAng(P.yaw, a, 6, dt); P.sync(); return down && v <= .05 || air > 2; });
}
// Hanging on underneath, on the way to the next roof. to: where he takes you ([x, y, z] of his feet); then he hiccups, and you're there.
// You weigh something, so he goes down a bit when you get hold of him, bottom first; and you swing, and you can make it worse
export async function dangle(G, to, o = {}) {
  const { player: P, goat: g, tamra: T, sound } = G, b = g.b, REACH = T.h * 1.15, ax = { x: 0, vx: 0, z: 0, vz: 0 }, last = g.pos.clone(), one = new THREE.Vector3(), two = new THREE.Vector3(), hold = new THREE.Vector3(), hand = new THREE.Vector3(0, REACH, .05), EU = new THREE.Euler(0, 0, 0, 'YXZ'), space = P.ground.group, tot = o.secs || 2.6;
  P.frozen = true; P.towed = 1.3; P.climb = null; P.ride && P.unride(); ax.vx = clamp(-(P.pace || 0) * .5, -2.5, 0); P.vel.set(0, 0, 0); P.slip = null; T.lookAt = null; T.act = 'dangle'; T.kick = 1; T.snap = 1; wait(.15).then(() => { T.snap = 0; }); T.face.set('shock'); sound.pat?.(.16); sound.whoosh(.1);
  b.root.rotation.order = 'YXZ'; const from = T.root.position.clone(), c = new THREE.CatmullRomCurve3([g.pos.clone(), ...to.map(q => new THREE.Vector3(...q))], false, 'centripetal'); let t = 0, dip = 0, dv = -2.4, vx = 0, vz = 0, tip = 0;
  // his back feet, wherever they've got to; and her hands, wherever they are on the end of her arms
  const feet = () => { b.root.updateMatrixWorld(true); hold.set(0, 0, 0); for (const n of ['lowBL', 'lowBR']) hold.add(b.b[n].o.getWorldPosition(two)); hold.multiplyScalar(.5); space.worldToLocal(hold); hold.y -= .13; }, hands = k => { T.root.updateMatrixWorld(true); one.set(0, 0, 0); for (const n of ['handL', 'handR']) one.add(T.root.worldToLocal(T.b[n].o.getWorldPosition(two))); one.multiplyScalar(.5); if (one.y > REACH * .72) hand.lerp(one, k); };
  const put = () => { feet(); EU.set(ax.x, P.yaw, ax.z); P.sway = { x: ax.x, z: ax.z }; P.pos.copy(hold).sub(one.copy(hand).applyEuler(EU)); }; put(); P.slip = { d: from.sub(P.pos), t: 0, T: .22, h: .10 };
  await until(dt => {
    dt = min(dt, .04); if (!dt) return false; t += dt; P.airT = 0; const k = smooth(0, 1, t / tot), I = G.input; dv += (-dip * 38 - dv * 4.2) * dt; dip += dv * dt; c.getPoint(k, one); g.pos.set(one.x, one.y + dip * .55 + sin(t * 2.1) * .05, one.z); const nx = (g.pos.x - last.x) / dt, nz = (g.pos.z - last.z) / dt, axx = clamp((nx - vx) / dt, -14, 14), azz = clamp((nz - vz) / dt, -14, 14); vx = nx; vz = nz; last.copy(g.pos); if (hypot(nx, nz) > .3) g.yaw = g.dir = dampAng(g.yaw, atan2(nx, nz), 2.5, dt); g.sync(); tip = damp(tip, .30, 5, dt); b.root.rotation.z = sin(t * 2.6) * .07 + ax.z * .22; b.root.rotation.x = -tip + ax.x * .16; P.yaw = dampAng(P.yaw, g.yaw, 3, dt);
    const s = sin(P.yaw), q = cos(P.yaw), cy = G.cam.yaw - space.rotation.y, wx = sin(cy) * I.my - cos(cy) * I.mx, wz = cos(cy) * I.my + sin(cy) * I.mx, fa = axx * s + azz * q, sa = axx * q - azz * s, pf = wx * s + wz * q, ps = wx * q - wz * s, w = 14.4 / REACH; ax.vx += (-w * sin(ax.x) + fa / REACH * .8 - pf * 3.4 - ax.vx * 1.0) * dt; ax.vz += (-w * sin(ax.z) - sa / REACH * .8 + ps * 3.4 - ax.vz * 1.0) * dt; for (const [n, m] of [['x', .85], ['z', .7]]) { ax[n] += ax['v' + n] * dt; if (abs(ax[n]) > m) { ax[n] = clamp(ax[n], -m, m); ax['v' + n] *= .3; } } T.kick = damp(T.kick, .25 + .5 * min(1, hypot(I.mx, I.my)), 3, dt); hands(min(1, dt * 14)); put(); P.sync(); if (t > .5 && T.face.mood === 'shock') T.face.set('glad'); return t >= tot;
  });
  // hic
  const s = sin(P.yaw), q = cos(P.yaw); P.sway = null; P.towed = 0; b.root.rotation.x = 0; o.hic && o.hic(); T.act = 'idle'; T.kick = 0; P.frozen = false; P.grounded = false; P.jumped = true; P.vel.set(vx * .5 - s * ax.vx * .6 + q * ax.vz * .6, .6, vz * .5 - q * ax.vx * .6 - s * ax.vz * .6); P.airT = .1; P.sync();
}
