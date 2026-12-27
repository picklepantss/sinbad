// The beach past the end of the quay, where the town is building a ship. She gets a piece bigger with every lamp that comes
// home. Ask anybody who she's for and they'll tell you about the weather.
//   yard.stage(n)    how much of her there is, one to seven          yard.k     how high the timber on the rope has got
//   yard.mine        you're on the end of it                         work.t     the time everybody pulls in, in heaves
import * as THREE from 'three';
import { model } from './world.js';
import { wait, until } from './stage.js';
import { damp, dampAng, clamp, smooth, lerp, work } from './body.js';
import { PLACES, ROUNDS } from './days.js';
import { flame, light } from './paint.js';
const { sin, cos, PI, hypot, abs, min, max, random, floor, atan2 } = Math, V = new THREE.Vector3(), U = new THREE.Vector3(), HAND = [0, 1, 2, 3].map(() => new THREE.Vector3()), v3 = (x, y, z) => new THREE.Vector3(x, y, z), T = 'Tamra';
const SHOWN = [[], ['r1'], ['r1', 'r2'], ['r1', 'r2', 'r3'], ['r1', 'r2', 'r3', 'r4'], ['r1', 'r5'], ['r1', 'r5', 'r6', 'furled'], ['r1', 'r5', 'r6', 'sail', 'flags']], BEAT = 2.25, MIGHT = { porter: 1.1, sabir: 1, siraj: .8, ghali: .7, bahir: 1.2, anis: .7 };
// where the hammering is, from the middle of her: along, and how far out. A keel by itself you can get right up to
const PEGS = [[1.4, 1, .84], [3.4, 1, .84], [-.8, -1, .84]], OUT = n => n < 2 ? .84 : 2.62, HULL = n => n < 2 ? [[-4.6, .30], [-3.1, .30], [-1.55, .30], [0, .30], [1.55, .30], [3.1, .30], [4.6, .30]] : [[-4.9, .70], [-3.6, 1.10], [-2.0, 1.55], [-.4, 1.70], [1.2, 1.70], [2.7, 1.50], [4.1, 1.05], [5.2, .62]];
export class Yard {
  constructor(G) {
    this.G = G; this.W = G.W; const P = this.P = G.W.outside.P; this.at = P.rose; this.n = 0; this.k = 0; this.st = 'up'; this.t = 0; this.u = 0; this.used = 0; this.mine = 0; this.heaves = 0; const [x, y, z, r] = P.rose; this.g = new THREE.Group(); this.g.position.set(x, y, z); this.g.rotation.set(P.pitch, r, 0, 'YXZ'); G.W.town.add(this.g); this.parts = {}; this.posts = []; this.pegged = G.save.get().peg || 0;
    this.fire = flame(.44); this.fire.material.uniforms.k.value = .8; this.fire.position.set(...P.potfire.slice(0, 3)); this.fire.position.y -= .05; G.W.town.add(this.fire); this.gear();
    model('rose').then(m => { for (const o of [...m.scene.children]) { o.material = G.W.wood; o.castShadow = o.receiveShadow = true; o.visible = false; this.parts[o.name] = o; this.g.add(o); } this.marks = m.marks; this.stage(this.n); }).catch(e => console.warn(e));
    const me = this, pl = G.player; this.end = this.spot(8.45, -3.0); this.peg = () => { const [a, s] = PEGS[2], p = this.spot(-(OUT(this.n) + .02), -a); return p; };
    G.thing({ stay: 1, get label() { return me.mine ? 'Let go' : 'Pull'; }, near: () => me.mine ? pl.wp : V.set(this.end[0], pl.wp.y, this.end[1]).clone(), r: 1.9, y: 2, pri: 1.2, when: () => (me.mine ? me.mine > 1 : me.crew().length > 0 && me.st === 'up' && !pl.ride && !pl.seated) && G.street?.free(), go: () => me.mine ? me.letGo() : me.join() });
    G.thing({ stay: 1, label: 'Hammer', near: () => { const p = me.peg(); return V.set(p[0], pl.wp.y, p[1]).clone(); }, r: 1.35, y: 2, pri: .6, when: () => me.n > 0 && me.n < 5 && !me.hit_ && !pl.ride && !pl.seated && G.street?.free() && me.open, go: () => me.hit() });
  }
  // from the ship's own reckoning (to her side, and along her with the bow as minus) into the world
  spot(a, b, r = 0) { const [x, , z, q] = this.at, c = cos(q), s = sin(q); return [x + a * c - b * s, z - (a * s + b * c), r + q]; }
  // is there any light to work by, and anybody to work with?
  get open() { const h = this.G.life?.h ?? 12; return h > 6.5 && h < 18.4; }
  stage(n) {
    this.n = n; for (const k in this.parts) this.parts[k].visible = SHOWN[n]?.includes(k) || false; const G = this.W.ground; G.posts = G.posts.filter(p => !this.posts.includes(p)); this.posts = !n ? [] : HULL(n).map(([a, r]) => { const [x, z] = this.spot(0, a); return { x, z, r, top: this.at[1] + (n < 2 ? .5 : n < 4 ? 2.1 : 2.6), big: n > 1 }; }); G.posts.push(...this.posts);
    PLACES.yardH.splice(0, 9, ...PEGS.map(([a, s]) => { const [x, z, r] = this.spot(s * OUT(n), -a, -s * PI / 2); return [x, z, r, n > 4 ? 'paint' : 'hammer']; }));
  }
  // ---------------------------------------------------------------- what's lying about
  gear() {
    const { G, W } = this, L = G.life, g = this.rig = new THREE.Group(); W.town.add(g); const [sx, sy, sz] = this.P.sheer, [bx, by, bz] = this.P.block; this.top = v3(sx, sy, sz); this.block = v3(bx, by, bz); this.foot = v3(sx, W.ground.y(sx, sz, 5), sz); const cyl = new THREE.CylinderGeometry(1, 1, 1, 5).rotateX(PI / 2);
    this.rope = Array.from({ length: 8 }, () => { const m = L.solid(cyl.clone(), '#c9b184'); g.add(m); return m; }); const beam = () => { const m = L.solid(new THREE.BoxGeometry(.20, .24, 3.1), '#c79a66'); m.receiveShadow = true; g.add(m); return m; }; const q = this.at[3]; this.beams = [0, 1, 2, 3, 4].map(i => { const m = beam(), [x, z] = this.spot(2.75 + (i % 2) * .34 + (i > 2 ? .15 : 0), .2 + (i % 3) * .12); m.userData.home = v3(x, W.ground.y(x, z, 5) + .13 + (i < 2 ? 0 : i < 4 ? .25 : .5), z); m.userData.yaw = q + (random() - .5) * .10; return m; }); this.heap(); this.hook = this.foot.clone().setY(this.foot.y + 1.0);
    this.mallets = new Map(); this.brushes = new Map(); this.planeTool = L.solid(new THREE.BoxGeometry(.10, .11, .30), '#7a4a34'); const [px, pz] = this.spot(5.0, -5.45); this.bench = v3(px, W.ground.y(px, pz, .55) + .98, pz); this.planeTool.position.copy(this.bench); this.planeTool.rotation.y = q; g.add(this.planeTool);
  }
  heap() { this.used = 0; for (const b of this.beams) { b.visible = true; b.position.copy(b.userData.home); b.rotation.set(0, b.userData.yaw, 0); } }
  seg(i, a, b, r = .017) { const m = this.rope[i]; m.visible = true; m.position.lerpVectors(a, b, .5); m.lookAt(b); m.scale.set(r, r, a.distanceTo(b)); }
  mallet(q) { let m = this.mallets.get(q); if (!m) { const L = this.G.life; m = new THREE.Group(); const h = L.solid(new THREE.CylinderGeometry(.014, .018, .36, 6), '#8a6248'), b = L.solid(new THREE.CylinderGeometry(.058, .058, .17, 9).rotateZ(PI / 2), '#a8794e'); h.position.y = .13; b.position.y = .30; m.add(h, b); m.rotation.x = 1.0; q.p.attach('handR', m, 0, -.055 * q.p.h / 1.5, .03); this.mallets.set(q, m); } return m; }
  brush(q) { let m = this.brushes.get(q); if (!m) { const L = this.G.life; m = new THREE.Group(); const h = L.solid(new THREE.CylinderGeometry(.013, .017, .26, 6), '#8a6248'), b = L.solid(new THREE.CylinderGeometry(.034, .026, .10, 8), '#efe0c0'), t = L.solid(new THREE.CylinderGeometry(.030, .034, .05, 8), '#2f8f86'); h.position.y = .06; b.position.y = .23; t.position.y = .30; m.add(h, b, t); m.rotation.x = 1.0; q.p.attach('handR', m, 0, -.055 * q.p.h / 1.5, .03); this.brushes.set(q, m); } return m; }
  // whoever has got here, and is on the rope
  crew() { const L = this.G.folk.list, C = this.C ??= []; C.length = 0; for (const n in L) { const q = L[n], S = q.L; if (S && S.place === 'yard' && !S.legs.length && !S.in && !q.hidden && !S.held) C.push(q); } return C.sort((a, b) => hypot(a.x - this.block.x, a.z - this.block.z) - hypot(b.x - this.block.x, b.z - this.block.z)); }
  d() { const e = this.W.eye; return e ? hypot(e.x - this.at[0], e.z - this.at[2]) : 99; }
  // ---------------------------------------------------------------- one moment of work
  tick(dt) {
    const { G, W } = this, L = G.folk.list, d = this.d(), near = d < 70 && !G.in.at; this.t += dt; const was = work.t; work.t += dt / BEAT * (this.mine > 1 ? 1.12 : 1); this.fire.visible = this.open; if (this.open && near && random() < dt * 1.1) W.puff(V.set(this.P.pot[0], this.P.pot[1] + .1, this.P.pot[2]), { n: 1, col: '#c8bcb8', size: .3, up: .7, d: 2.2, k: .30, spread: .1 });
    this.g.visible = this.rig.visible = d < 420; if (d > 130) { this.hid = 0; return; } const C = this.crew(), me = this.mine > 1, u = work.t % 1, tick_ = (p, o = 0) => floor((was + o) * p) !== floor((work.t + o) * p);
    if (this.hide(L, near, dt)) { this.draw(C, false, this.beams[this.used], near); return; }
    // hammers. One, and then the other one
    let i = 0; for (const n in L) { const q = L[n], S = q.L, on = S && S.place === 'yardH' && !S.legs.length && !S.in && q.p.act === 'hammer'; if (on) { q.p.beat = (i++ % 2) * .5; this.mallet(q).visible = true; if (near && tick_(2, q.p.beat / 2)) this.tock(q); } else if (this.mallets.has(q)) this.mallets.get(q).visible = false; const dab = S && S.place === 'yardH' && !S.legs.length && !S.in && q.p.act === 'paint'; if (dab) this.brush(q).visible = true; else if (this.brushes.has(q)) this.brushes.get(q).visible = false; if (S?.place === 'yardP' && q.p.act === 'plane') this.planer = q; }
    if (this.planer) { const q = this.planer; if (q.L.place !== 'yardP' || q.p.act !== 'plane') this.planer = null; else { const k = q.p.shove || 0; this.planeTool.position.set(this.bench.x + sin(this.at[3]) * -.0, this.bench.y, this.bench.z).add(V.set(sin(q.yaw), 0, cos(q.yaw)).multiplyScalar(lerp(-.06, .16, k))); if (near && tick_(1, -.05)) { G.sound.from(q, 6, s => s.noise('bandpass', 2600, 1500, .42, .05, .9)); if (random() < .5) W.puff(this.planeTool.position, { n: 1, col: '#e8c890', size: .10, up: .5, d: .5, k: .6, spread: .1 }); } } }
    // ---- the rope
    const n = C.length + (me ? 1 : 0), might = C.reduce((s, q) => s + (MIGHT[q.n] || .8), 0) + (me ? 1.7 : 0), pull = smooth(.03, .10, u) * smooth(.36, .22, u), b = this.beams[this.used]; let rest = null; this.u += dt;
    if (this.st === 'up') {
      if (n && b && might > 1.5) { const v = pull * dt * (.35 + .55 * (might - 1)) * (this.k < .06 ? .6 : 1); this.k = min(1, this.k + v * .30); if (near && tick_(1)) this.heave(C, me); if (near && tick_(1, -.14)) G.sound.from(this.top, 9, s => s.rope(.035)); } else if (n) { rest = this.k > .02 ? 'haul' : 'hips'; if (this.k > 0) this.k = max(0, this.k - dt * .02); }
      if (this.k >= 1) { this.st = 'in'; this.u = 0; this.tip(C, me); }
    } else if (this.st === 'in') { rest = this.u < .5 ? 'gasp' : me ? 'plop' : 'wipe'; if (this.u > 3.2 && b?.visible) { b.visible = false; if (near) { G.sound.from(this.foot, 14, s => { s.noise('lowpass', 420, 90, .30, .30); s.tone('sine', 110, 52, .25, .2); }); W.puff(V.copy(this.foot).setY(this.at[1] + 2.2), { n: 4, col: '#e8d2a8', size: .7, up: .7, d: 1.0, spread: 1.6 }); } } if (this.u > 4.2) { this.st = 'rest'; this.u = 0; this.used++; } }
    else { rest = this.restful(C); this.k = 0; if (this.used >= this.beams.length && (d > 48 || G.life.unseen({ x: this.foot.x, y: this.foot.y, z: this.foot.z, L: { far: 0 }, p: { h: 1 } }, G.camera))) this.heap(); if (this.u > 7.5 && this.used < this.beams.length) { this.st = 'up'; this.u = 0; } }
    for (const q of C) if (!q.talk && q.p.act !== 'gasp' || rest) { const a = q.talk ? 'idle' : rest || 'haul'; if (q.p.act !== a) q.p.act = a; q.sits = false; }
    if (this.mine > 1 && !G.player.frozen) { const p = G.player, a = rest === 'plop' || rest === 'gasp' ? rest : this.st === 'rest' ? 'idle' : rest || 'haul'; if (G.tamra.act !== a) G.tamra.act = a; if (p.pace > .4 || !p.grounded) this.letGo(); }
    this.draw(C, me, b, near);
  }
  // Sitti comes past every morning, to see how they're getting on with whatever it is
  hide(L, near, dt) {
    const s = L.sitti, S = s?.L, by = S && S.place === 'yardV' && !S.in && !s.hidden && !S.held && hypot(s.x - this.at[0], s.z - this.at[2]) < 13 && this.n < 7; if (!by) { if (this.hid > 0) this.show(L); this.hid = 0; return false; } if (this.hid < 0) return false;      /* they can't keep it up for ever */
    if (!this.hid) { this.hid = .01; if (this.mine) this.letGo(); this.shy = Object.values(L).filter(q => /^yard/.test(q.L?.place || '') && q !== s && !q.L.in && !q.hidden && hypot(q.x - this.at[0], q.z - this.at[2]) < 14); if (near && this.d() < 24) this.cowshed(s, L); }
    this.hid += dt; for (const q of this.shy) if (!q.L.legs.length || q.L.legs[0].k === 'do') { q.with = s; if (!q.sits && q.p.act !== 'gaze') q.p.act = 'gaze'; } else q.with = null; if (this.hid > 15 && !this.G.chatting) { this.hid = -1; this.show(L); return false; } return true;
  }
  show(L) { for (const q of this.shy || []) { if (q.with === L.sitti) q.with = null; if (q.p.act === 'gaze' && !q.L.legs.length) q.p.act = q.base || 'idle'; } this.shy = null; }
  async cowshed(s, L) {
    const { G } = this, who = [L.ghali, L.porter, L.sabir, L.anis].filter(q => this.shy.includes(q)); await wait(.7); if (!who.length || !G.street?.free() || !this.hid) return; const a = who[0].name, b = (who[1] || who[0]).name, S = 'Sitti', day = G.life.days; if (this.told_ === day) return; this.told_ = day;
    await G.street.aside([[], [[a, 'Morning, Sitti! Don’t mind *us!*', 'worry'], [S, 'What’s *that,* then?', 'dry'], [b, '…*Cow-shed.*', 'proud'], [S, 'Hm.', 'dry']], [[S, 'It’s coming along, your cow-shed.', 'calm'], [a, 'That’s the *ribs.* They like a bit of *air,* cows.', 'worry']], [[S, 'Will it keep the *rain* off them?', 'dry'], [a, 'We thought, *underneath*—', 'worry'], [S, 'Very *sensible.*', 'dry']], [[S, 'What’s the *pointed* end for?', 'calm'], [b, 'That’s the front of the *cow.*', 'proud']], [[S, 'It’s *looking* at me.', 'dry'], [a, 'They *do,* cows.', 'worry']], [[S, 'That’s a tall pole, for a cow.', 'dry'], [b, 'It’s so she can find her way *home.*', 'worry'], [S, '…Is it.', 'calm']]][this.n], { aside: 1 });
    // (nobody who's busy looking innocent can see her face)
    s.p.face.set('happy'); await wait(3.5); s.p.face.set('calm');
  }
  // where everything hangs
  draw(C, me, b, near) {
    const k = this.k, up = this.foot.y + .45 + k * (this.at[1] + 3.35 - this.foot.y - .45), h = this.hook, inn = this.st === 'in' ? smooth(0, 1.9, this.u) : 0, low = this.st === 'in' ? smooth(1.8, 3.1, this.u) * 1.5 : 0, [ix, iz] = this.spot(.35, .2); const y = this.st === 'rest' ? lerp(this.at[1] + 2.4, this.foot.y + .45 + (b?.userData.home ? b.userData.home.y - this.foot.y - .13 : 0), smooth(.6, 5, this.u)) : up - low; const x = lerp(this.top.x, ix, inn), z = lerp(this.top.z, iz, inn); h.set(damp(h.x, x, 9, 1 / 60), y, damp(h.z, z, 9, 1 / 60));
    if (b && this.st !== 'rest') { const s = sin(this.t * 1.9) * .05 * smooth(0, .2, k); if (k > .004 || this.st === 'in') { b.position.set(h.x + s * .5, h.y - .32, h.z); b.rotation.set(sin(this.t * 1.3) * .03 * smooth(0, .2, k), this.at[3] + s * 2 + .35 * smooth(.05, .5, k) * (1 - inn), 0); V.set(sin(b.rotation.y), 0, cos(b.rotation.y)); this.seg(6, h, U.copy(b.position).addScaledVector(V, .85).setY(b.position.y + .06)); const e = U.clone(); this.seg(7, h, e.copy(b.position).addScaledVector(V, -.85).setY(b.position.y + .06)); } else { b.position.copy(b.userData.home); b.rotation.set(0, b.userData.yaw, 0); this.rope[6].visible = this.rope[7].visible = false; } } else this.rope[6].visible = this.rope[7].visible = false;
    this.seg(0, h, this.top); this.seg(1, this.top, this.block); let a = this.block, i = 2; const A = me ? [...C.slice(0, 3), { p: this.G.tamra }] : C.slice(0, 3), slack = this.st !== 'up'; if (!slack) for (const q of A) { const p = HAND[i - 2]; q.p.b.handL.o.getWorldPosition(p); q.p.b.handR.o.getWorldPosition(V); p.lerp(V, .5); this.seg(i, a, p); a = p; i++; }
    const [ex, ez] = this.end, e = U.set(ex + .5, this.W.ground.y(ex + .5, ez + .35, 4) + .03, ez + .35); this.seg(i++, a, e); for (; i < 6; i++) this.rope[i].visible = false;
  }
  tock(q) { const [x, , z] = [q.x, 0, q.z]; this.G.sound.from({ x, y: q.y + 1, z }, 11, s => { s.tone('triangle', 620 + 90 * (q.p.beat > 0), 300, .06, .10); s.noise('bandpass', 1700, 700, .04, .10, 1.6); }); }
  // one voice, and then everybody
  heave(C, me) { const G = this.G, i = this.heaves++ % 8, call = [62, 64, 65, 64, 62, 60, 62, 57][i], ans = [50, 50, 53, 50, 48, 48, 50, 50][i]; if (G.sound.on && this.d() < 46) G.sound.from({ x: this.block.x, y: 1.6, z: this.block.z }, 10, s => { s.choir(ans, .62, .085, 2 + C.length); s.choir(call, .52, .05, 1, BEAT * .52); }); if (me) G.player.jolt = 1; }
  restful(C) { const u = this.u; return u < 2.6 ? 'wipe' : u < 5.4 ? 'laugh' : 'hips'; }
  // over the side with it. If there was one more on the rope than they're used to, nobody is ready
  tip(C, me) { const { G } = this; if (!me) return; const s = G.sound; s.whoosh(.16); wait(.35).then(() => { s.pat(.16); G.tamra.squash?.(-3); this.W.puff(G.player.wp, { n: 5, col: '#e8d2a8', size: .5, up: .5, d: .8, spread: .8 }); G.tamra.face.set('shock'); }); wait(1.5).then(() => G.tamra.face.set('laugh')); this.done?.(C); }
  // ---------------------------------------------------------------- one more
  async join() {
    const { G } = this, P = G.player, [x, z, r] = this.end, C = this.crew(); if (!C.length || this.mine) return; this.mine = 1; G.input.eat?.(); P.frozen = true; await G.visits.glide(x, z, .6, r - PI / 2 - .1); P.vel.set(0, 0, 0); P.yaw = r - PI / 2 - .1; P.frozen = false; this.mine = 2; this.heaves = 0; const say = G.street, a = C[0], b = C[1] || C[0], lone = C.length < 2, first = !this.said;
    if (say?.free()) { this.said = 1; say.aside(first ? [[a.name, lone ? 'It wants *one* more.' : 'There’s always room for one *more.*', 'glad'], [T, 'What do I do?', 'calm'], [b.name, 'Lean *back,* and think about *lunch.*', 'proud']] : [[a.name, 'Here she is. Now it’ll *move.*', 'glad']], { aside: 1 }); }
    this.done = async D => { this.done = null; await wait(2.0); if (!G.street.free()) return; const [p, q] = [D[0], D[1] || D[0]]; await G.street.aside(first ? [[p.name, '…It’s *in.*', 'shock'], [q.name, 'It’s never gone in as fast as *that.*', 'laugh'], [T, 'Who’s she *for?*', 'think'], [p.name, '…Lovely *weather.*', 'worry'], [q.name, 'Isn’t it. *Very* blue.', 'worry']] : [[p.name, '*In!* Mind your *feet.*', 'glad']], { aside: 1 }); };
  }
  letGo() { this.mine = 0; const t = this.G.tamra; if (['haul', 'plop', 'gasp', 'hips'].includes(t.act)) t.act = 'idle'; t.face.set('calm'); }
  // a peg of your own
  async hit() {
    const { G } = this, P = G.player, t = G.tamra, [x, z, r] = this.peg(); this.hit_ = 1; P.frozen = true; await G.visits.glide(x, z, .45, r + PI / 2); P.yaw = r + PI / 2; P.vel.set(0, 0, 0); const m = this.mallet({ p: t, n: T }); m.visible = true; const q = this.crewH(); let n = 0; const w0 = work.t; t.act = 'hammer'; t.beat = .5; G.lead_ = 1;
    await until(() => { const u = floor(work.t * 2 + .5) - floor(w0 * 2 + .5); if (u > n) { n = u; if (n > 0) { this.tock({ x: P.wp.x, y: P.wp.y, z: P.wp.z, p: t }); G.cam.shake = max(G.cam.shake || 0, .10); this.W.puff(V.set(x + sin(P.yaw) * .55, P.wp.y + .95, z + cos(P.yaw) * .55), { n: 1, col: '#f0dcae', size: .16, up: .4, d: .4, spread: .1 }); } } return n >= 5; }); t.act = 'idle'; m.visible = false; P.frozen = false; this.hit_ = 0;
    if (!this.pegged) { this.pegged = 1; G.save.set({ peg: 1 }); t.face.set('proud'); if (G.street?.free()) await G.street.aside(q ? [[q.name, 'That one’s *yours.* When she floats, that’s the one that did it.', 'glad']] : [[T, '…That one’s *mine.*', 'proud']], { aside: 1 }); }
  }
  crewH() { const L = this.G.folk.list; return Object.values(L).filter(q => /^yard/.test(q.L?.place || '') && !q.L.legs.length && !q.hidden && this.G.street.free()).sort((a, b) => hypot(a.x - this.G.player.wp.x, a.z - this.G.player.wp.z) - hypot(b.x - this.G.player.wp.x, b.z - this.G.player.wp.z))[0]; }
}
