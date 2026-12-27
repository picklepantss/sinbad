// Every other afternoon, while Shukri has his nap, four of his tea trays go out. They're back on the shelf by supper, and he
// has never found out who polishes them.
//   trays.A      whoever is out there, and what they're up to            trays.mine   Karim's tray is on your back
//   trays.dared  he has been down                                        trays.two    …and this is him, going
import * as THREE from 'three';
import { light, glow } from './paint.js';
import { damp, dampAng, clamp, smooth } from './body.js';
import { wait, until } from './stage.js';
import { SLED } from './outside.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random, floor } = Math, N = new THREE.Vector3(), M = new THREE.Vector3(), V = new THREE.Vector3(), T = 'Tamra', TAU = PI * 2;
const off = a => { a %= TAU; return a > PI ? a - TAU : a < -PI ? a + TAU : a; }, one = L => L[floor(random() * L.length)], TOP = [-101.5, -47.4], LINE = -23;
// off the end of the quay and along the beach; and then up the low end of the ridge, where the sand is hard
const ROAD = [[-37, -10.4], [-41.5, -17.5], [-46.5, -24.5], [-56, -28.4], [-66, -27.4], [-76, -28], [-84, -35], [-88.5, -39.6]], RIDGE = [[-92.4, -41.3], [-95, -43.4], [-97.4, -46.2]], ROUND = [[-93, -21], [-88.6, -29], [-88.2, -37], ...RIDGE];
const BRASS = '#c98f2f', OUT = 13.2, SUN = 17.72, IN = 18.32;
// how fast each of them runs, how well their tray does, and how they carry it
const KIT = { zuzu: { run: 3.4, mu: .122, how: 'back', v: 1.06 }, karim: { run: 3.1, mu: .114, how: 'front', v: .98 }, mimi: { run: 3.2, mu: .132, how: 'front', v: 1.2 }, sami: { run: 2.9, mu: .137, how: 'side', v: 1.14 }, bahir: { run: 1.75, mu: .108, how: 'front', v: .5 } }, WHO = Object.keys(KIT);
const SHOUT = { zuzu: ['*Pirates* don’t *braaaake!*', '*Boarders awaaaay!*', 'Out of the *waaaaay!*'], mimi: ['*Wheeeeee!*', '*Faster!* Faster faster *faster!*'], sami: ['I’m *steering!* …I’m *not* steering!', 'I’m going round the *bump—*'], karim: ['Look at me! *LOOK* at me!', 'I’m not even holding *on!* …I’m holding on.', '*AGAAAIN!*'], bahir: ['*Oh!* Oh my. Oh my. Oh *MY!*', 'Is there a *brake?* There isn’t a *BRAAAKE!*'] };
// he's very busy up there
const BUSY = ['I’m going in a *minute.*', 'I’m *guarding* the top.', 'It’s the *wind.* I’m waiting for the wind.', 'Somebody has to *count.*', 'It’s got a *bend* in it.', 'After *you.*'], EASY = ['No, no. You *keep* it.', 'I like it up here. It’s *flat.*', 'You go. I’ll *watch.*'];
const LOST = [['zuzu', 'I had *sand* in my eye!', 'cross'], ['zuzu', 'Your coat’s *bigger.* It’s a *sail.*', 'cross'], ['mimi', 'You got the *slippy* side!', 'cross'], ['sami', '…I was looking at a *bird.*', 'calm'], ['karim', 'I was *nearly* next to you!', 'glad'], ['bahir', '*Second!* I’ve never been *second!*', 'glad']];
const WON = [['zuzu', '*Pirates win!*', 'glad'], ['zuzu', 'You *steered.* Never *steer.*', 'sly'], ['mimi', 'I *won!* Did you see? *I* won!', 'glad'], ['sami', 'I went *straight.* It’s the *shortest.*', 'proud'], ['karim', 'I *beat* you! I beat *somebody!*', 'glad'], ['bahir', 'Did I *win?* …Does one get *anything?*', 'wonder']];
// what they say to each other when it's nearly gone
const DUSK = [
  [['karim', 'Where does it *go?*', 'wonder'], ['mimi', '*Bed.*', 'calm'], ['sami', 'It goes round the *other* side. They’ve only just got *up.*', 'proud'], ['karim', '…Do they know we’ve *finished* with it?', 'worry']],
  [['zuzu', '*I* could swim to it.', 'proud'], ['sami', 'It’s *hot.*', 'calm'], ['zuzu', 'It’s in the *water!*', 'cross'], ['sami', '…Then it’s *soup.*', 'think']],
  [['mimi', 'It’s going.', 'calm'], ['mimi', 'It’s *going.*', 'calm'], ['mimi', '…*Gone.*', 'happy'], ['karim', '…Can we have it *again?*', 'happy']],
];

export class Trays {
  constructor(G) {
    this.G = G; this.life = G.life; this.L = G.W.land; const s = G.save.get().town?.trays || {}; this.dared = s.dared || 0; this.told = s.told || 0; this.dusk = s.dusk || 0; this.given = s.given ?? -1; this.A = []; this.kit = {}; this.nth = {}; this.me = 0; this.mine = 0; this.runs = 0; this.two = null; this.race = null; this.t = this.lookT = this.sayT = this.goneT = 0; this.h = this.life.h; this.day = -1;
    this.slot = [0, 1, 2, 3, 4].map(i => { const x = -99.4 - i * 1.6; let z = -52, y = -9; for (let q = -54; q < -40; q += .2) { const h = this.L.at(x, q); if (h > y) { y = h; z = q; } } while (this.L.at(x, z + .2) > y - .42) z += .2; return [x, z]; });
    const me = this, P = G.player, k = () => this.a('karim'), busy = () => this.two || P.sled || P.seated || P.ride || !G.street.free();
    G.thing({ stay: 1, near: () => { const a = k(); return a ? V.set(a.q.x, a.q.y, a.q.z) : V.set(0, -99, 0); }, r: 2.3, y: 2.6, pri: 3.4, get label() { return me.want()?.[0] || ''; }, when: () => !busy() && !!this.want(), go: () => this.want()?.[1]() });
    G.thing({ stay: 1, label: 'Go', near: () => P.wp, r: 9, y: 9, pri: 9, when: () => this.two?.st === 'sit' && this.two.t > .4, go: () => this.push() });
  }
  state() { return { trays: { dared: this.dared, told: this.told, dusk: this.dusk, given: this.given } }; }
  a(n) { return this.A.find(a => a.q.n === n); }
  get today() { return this.life.on && !!this.life.dune && this.life.days % 2 === 1; }
  // is she with them? Then the afternoon can wait
  get here() { const p = this.G.player.wp; return this.A.length > 1 && hypot(p.x - TOP[0], p.z + 34) < 34; }
  get on() { return this.A.length > 0; }
  turn(o, n) { const L = o[n], k = this.nth[n + L[0]] = (this.nth[n + L[0]] ?? floor(random() * L.length)) + 1; return L[k % L.length]; }
  free() { const { G } = this; return !G.scripted && !G.in.at && G.mode === 'walk' && !G.visits.busy && (!G.chatting || G.street.over || this.mine_ === G.chatting || G.bird?.light); }
  // [who, what, mood]. Nobody else talks over them, and they don't talk over anybody
  async say(...L) { const { G } = this; G.bird?.yield(); if (G.chatting && G.chatting === this.mine_) G.chatting = null; if (G.scripted || G.in.at || G.chatting && !G.street.over) return; this.mine_ = L = L.filter(Boolean).map(([n, t, m]) => [n === T ? T : G.folk.list[n].name, t, m]); this.sayT = 3 + L.length * 1.7; await G.street.aside(L, { aside: 1 }); }
  d(a) { const e = this.G.W.eye; return hypot(e.x - a.q.x, e.z - a.q.z); }

  // ---------------------------------------------------------------- four trays
  // a plain round one, beaten out of brass, with a lip to hold on to. The Sultan has brought his own
  tray(r, c) { const g = new THREE.Group(), L = this.life; g.add(L.lathe([[.001, .010], [r * .84, .012], [r * .93, .032], [r, .052], [r * 1.03, .048], [r * .97, .014], [r * .86, -.006], [.001, -.006]], c, 22), L.lathe([[r * .60, .0145], [r * .66, .0145]], '#8a5a1e', 22)); return g; }
  own(q) {
    if (this.kit[q.n]) return this.kit[q.n]; const h = KIT[q.n].how, c = q.n === 'bahir' ? '#cfd3cf' : BRASS, r = q.n === 'bahir' ? .40 : .31, k = this.kit[q.n] = { how: '', [h]: this.tray(r, c), under: this.tray(r, c), spare: q.n === 'karim' ? this.tray(r, c) : null }, o = k[h]; if (h === 'back') { q.p.attach('chest', o, 0, .0, -.15); o.rotation.x = -PI / 2; } else if (h === 'front') { q.p.attach('chest', o, 0, -.06, .275); o.rotation.x = PI / 2 - .10; } else { q.p.attach('hips', o, .23, .12, 0); o.rotation.z = -PI / 2 + .1; } q.p.root.add(k.under); k.under.position.y = .015; if (k.spare) { q.p.attach('chest', k.spare, 0, .02, -.17); k.spare.rotation.x = -PI / 2; k.spare.visible = false; }
    this.show(q, ''); return k;
  }
  show(q, how) { const k = this.own(q); k.how = how; for (const n of ['back', 'front', 'side', 'under']) if (k[n]) k[n].visible = n === how; }
  // what your arms do about it
  gait(q) { const h = this.own(q).how; return h === 'front' ? 'hold' : 'idle'; }
  carry(a) { this.show(a.q, a.q.n === 'karim' && this.mine ? '' : a.K.how); }
  // and one on your back, like a tortoise
  back(on) { const b = this.G.tamra; if (!this.hers) { if (!on) return; this.hers = [this.tray(.33, BRASS), this.tray(.33, BRASS)]; b.attach('chest', this.hers[0], 0, .02, -.185); this.hers[0].rotation.x = -PI / 2 + .08; b.root.add(this.hers[1]); this.hers[1].position.y = .012; } this.hers[0].visible = on === 1; this.hers[1].visible = on === 2; }

  // ---------------------------------------------------------------- who has come
  gather() {
    const L = this.G.folk.list, cam = this.G.camera.position; for (const n of WHO) {
      const q = L[n], S = q?.L; if (!S || S.held || S.called || S.in || q.hidden || q.talk || S.place !== 'dune' || S.legs.length || this.a(n)) continue; const i = WHO.indexOf(n), a = { q, i, K: KIT[n], st: 'road', t: 0, v: 0, path: null, s: 0, side: (i % 3 - 1) * .55, wait: 0, k: 0, r: 0, sl: null, mood: '' };
      S.held = 'tray'; S.far = 170; S.legs = []; q.sits = false; q.keep = true; q.away = true; q.p.root.rotation.order = 'YXZ'; this.carry(a); if (n === 'karim' && this.dared && this.given !== this.life.days && !this.mine) this.own(q).spare.visible = true; this.A.push(a); this.go(a, [...ROAD, ...RIDGE, this.slot[i]]);
      if (hypot(cam.x - q.x, cam.z - q.z) > 62 && hypot(cam.x - TOP[0], cam.z + 34) > 62 || this.jumped) { a.s = a.path.L * (.86 + .03 * i); this.along(a, 0); }      // nobody saw them come, so they've been here for ages
    }
    if (this.A.length && this.G.caravan) { const c = this.G.caravan; if (c.k === 0 && !c.going) c.going = 1; }                                                       // and nobody else is using the ridge
  }
  let(a) { const { q } = a, S = q.L; this.out_ = 1; this.A.splice(this.A.indexOf(a), 1); if (S.held === 'tray') S.held = 0; S.v = 0; S.far = 0; q.stare = null; q.keep = false; q.mien = null; q.p.over = null; q.p.act = 'idle'; q.p.speed = 0; q.p.steer = q.p.up = 0; q.p.root.rotation.set(0, q.yaw, 0); if (this.two?.a === a) { this.two = null; this.G.player.frozen = false; } }
  stop() { for (const a of [...this.A]) { this.let(a); this.show(a.q, ''); a.q.L.gait = null; } this.slow(0); this.race = null; this.me = 0; }
  // an afternoon like this one goes on for ever. Then it's over
  slow(k) { if (k && !this.slowed) this.slowed = 1; if (this.slowed) { if (!this.G.street.sat && !this.G.in.at) this.life.rate = k || 1; if (!k) this.slowed = 0; } }

  // ---------------------------------------------------------------- getting about on sand
  y(x, z, y) { return x > -42 ? this.G.W.ground.drop(x, y + .9, z, 2.6)?.point.y ?? y : this.L.at(x, z); }
  go(a, pts) { const { q } = a, P = [[q.x, q.z], ...pts]; let L = 0; const S = [0]; for (let i = 1; i < P.length; i++) S.push(L += hypot(P[i][0] - P[i - 1][0], P[i][1] - P[i - 1][1])); a.path = { P, S, L }; a.s = 0; }
  along(a, v, dt = 0) {
    const { q, path: { P, S, L } } = a, W = this.G.player; a.v = damp(a.v, v, 5, dt); a.s = min(L, a.s + a.v * dt); const at = s => { let i = 1; while (i < P.length - 1 && S[i] < s) i++; const k = clamp((s - S[i - 1]) / max(.01, S[i] - S[i - 1])); return [P[i - 1][0] + (P[i][0] - P[i - 1][0]) * k, P[i - 1][1] + (P[i][1] - P[i - 1][1]) * k]; };
    const [x, z] = at(a.s), b = at(min(L, a.s + 1.4)), c = at(max(0, a.s - .6)), h = atan2(b[0] - c[0], b[1] - c[1]); let o = a.side * smooth(0, 2, a.s) * smooth(0, 2.5, L - a.s); const dx = W.wp.x - q.x, dz = W.wp.z - q.z, f = dx * sin(h) + dz * cos(h), g = dx * cos(h) - dz * sin(h); a.dodge = damp(a.dodge || 0, abs(W.wp.y - q.y) < 1.4 && f > -.4 && f < 1.9 && abs(g) < .9 ? (g > 0 ? -.9 : .9) : 0, 5, dt); o += a.dodge;
    q.x = x + cos(h) * o; q.z = z - sin(h) * o; const y = this.y(q.x, q.z, q.y); q.y = dt ? damp(q.y, y, 18, dt) : y; if (abs(q.y - y) > .7) q.y = y; if (L - a.s > .3) q.yaw = dt ? dampAng(q.yaw, h, 9, dt) : h; q.p.speed = a.v > .15 ? a.v : 0; return a.s >= L - .04;
  }
  tilt(a, k, r, dt) { a.k = damp(a.k, k, 9, dt); a.r = damp(a.r, r, 9, dt); a.q.p.root.rotation.x = a.k; a.q.p.root.rotation.z = a.r; }
  // the same sand, and the same sums, as when it's you
  push_(a, v = 2.4, h = a.q.yaw) { a.sl = { h, v, t: 0, len: 0, groove: 0, lean: (random() - .5) * .16 }; a.st = 'down'; a.t = 0; a.q.p.act = 'sled'; a.q.p.speed = 0; a.q.yaw = h; this.show(a.q, 'under'); }
  down(a, dt) {
    /* damp sand is slow */ const { q, sl: s } = a, L = this.L, n = L.normal(q.x, q.z, .9, N), sl = hypot(n.x, n.z) / n.y, st = smooth(.05, .28, sl); s.t += dt; s.h += clamp(off(atan2(n.x, n.z) + s.lean - s.h), -1, 1) * 2.3 * st * smooth(0, 3, s.v) * dt; s.v = max(0, s.v + (14.5 * n.y * (n.x * sin(s.h) + n.z * cos(s.h)) - 14.5 * (a.K.mu + .17 * smooth(1.3, .45, q.y)) * n.y - .021 * s.v * s.v) * dt); q.x += sin(s.h) * s.v * dt; q.z += cos(s.h) * s.v * dt; s.len += s.v * dt; q.yaw = s.h; q.y = L.at(q.x, q.z);
    const m = L.normal(q.x, q.z, .5, M); this.tilt(a, atan2(m.x * sin(s.h) + m.z * cos(s.h), m.y), -atan2(m.x * cos(s.h) - m.z * sin(s.h), m.y) * .8, dt); q.p.steer = damp(q.p.steer || 0, clamp(off(atan2(n.x, n.z) - s.h) * 2, -1, 1), 4, dt); const near = this.d(a); if (near < 60) { s.groove += s.v * dt; while (s.groove > .45) { s.groove -= .45; this.G.W.outside.prints.put(L, q.x - sin(s.h) * .3, q.z - cos(s.h) * .3, s.h, .42, .80, SLED); } if (s.v > 3 && near < 40 && (s.dust = (s.dust || 0) - dt) < 0) { s.dust = .09; this.G.W.puff(V.set(q.x - sin(s.h) * .4, q.y + .06, q.z - cos(s.h) * .4), { n: 1, size: .2 + s.v * .02, up: .5 + s.v * .05, d: .5, k: .5, spread: .3, col: this.G.wander.sand }); } }
    return s.t > .8 && s.v < 1.4;
  }

  // polished brass, in the sun. From the end of the quay it's all you can see of them: a wink, and then another one
  wink(dt) {
    let w = this.winks; if (!w) { const g = new THREE.BufferGeometry(), v = [], ix = []; v.push(0, 0, 0); for (let i = 0; i < 8; i++) { const r = i % 2 ? .15 : i % 4 ? .60 : 1; v.push(sin(i * PI / 4) * r, cos(i * PI / 4) * r, 0); ix.push(0, i + 1, (i + 1) % 8 + 1); } g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(ix); const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ color: '#fff2c4', transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, side: THREE.DoubleSide })); m.add(glow('#ffdf94', 1.9, .75)); m.visible = false; m.frustumCulled = false; this.G.W.scene.add(m); w = this.winks = { m, t: 1, of: null }; }
    const { m } = w, eye = this.G.camera.position; w.t += dt; if (w.t > (w.gap ?? 1)) { const L = this.sun || light.sunP_ < .12 || this.G.in.at ? [] : this.A.filter(a => ['down', 'up', 'road', 'end'].includes(a.st) && a.q.x < -50 && this.d(a) > 24), D = L.filter(a => a.st === 'down'); w.of = L.length ? one(D.length ? D : L) : null; w.t = 0; w.gap = D.length ? .55 + random() * .5 : 1.4 + random() * 2.4; w.big = .7 + random() * .6; w.roll = random() * .5; }
    const a = w.of, k = a && w.t < .42 ? sin(PI * w.t / .42) : 0; m.visible = k > .02 && this.A.includes(a); if (!m.visible) return; m.position.set(a.q.x, a.q.y + (a.st === 'down' ? .25 : .75), a.q.z); const d = m.position.distanceTo(eye); m.position.lerp(eye, .5 / d); m.quaternion.copy(this.G.camera.quaternion); m.rotateZ(w.roll); m.scale.setScalar(.026 * d * w.big * k * min(1, d / 40));
  }

  // ---------------------------------------------------------------- one moment of it
  tick(dt) {
    const { G, life } = this, P = G.player, h = life.h, L = G.folk.list; this.t += dt; this.sayT -= dt; dt = min(dt, .05); if (this.day !== life.days || abs(h - this.h) > .35) { this.day = life.days; for (const a of [...this.A]) this.let(a); this.race = null; if (this.mine && !this.today) { this.mine = 0; this.back(0); } this.jumped = 1; this.lookT = 0; } this.h = h; const today = this.today;
    // they've got them on their heads from their own front door
    if (today || this.out_) { this.out_ = 0; for (const n of WHO) { const q = L[n], S = q?.L; if (!S || this.a(n)) continue; const up = !q.hidden && !S.in && (S.place === 'dune' || S.place === 'home' && h > IN - .1 && h < 19.6 && this.kit[n]); if (up) { this.out_ = 1; const how = n === 'karim' && this.mine ? '' : KIT[n].how; if (this.own(q).how !== how) this.show(q, how); S.gait = S.legs[0]?.k === 'walk' ? this.gait(q) : null; } else if (this.kit[n]?.how) { this.show(q, ''); S.gait = null; } } }
    if ((this.lookT -= dt) < 0) { this.lookT = .4; if (today && h > OUT - .4 && h < IN) this.gather(); this.jumped = 0; } this.shell(); if (!this.A.length) { this.slow(0); if (this.winks) this.winks.m.visible = false; return; }
    for (const a of [...this.A]) { const S = a.q.L; if (S.held !== 'tray' || a.q.hidden || S.in) this.let(a); } if (!today) return this.stop();
    const here = this.here; this.sun = h > SUN; this.her(dt, here); for (const a of [...this.A]) this.think(a, dt); this.wink(dt); this.both(dt); this.finish(); if (h > IN) this.supper(); this.slow(here && this.me && !this.home_ ? this.sun ? .5 : this.runs || this.mine ? .35 : .7 : 0);
  }
  mood(a, m) { if (a.mood !== m) { a.mood = m; a.q.p.face.set(m); } }
  think(a, dt) {
    const { q, K } = a, n = q.n, P = this.G.player; a.t += dt; const gait = this.gait(q);
    if (this.two?.a === a) return;
    if (a.st === 'home') { q.p.act = gait; this.tilt(a, 0, 0, dt); this.mood(a, 'happy'); q.stare = null; const far = this.d(a) > 90 && hypot(P.wp.x + 34, P.wp.z + 10) > 60; if (far && !this.G.life.easy) a.s = max(a.s, a.path.L - .1); if (this.along(a, K.run, dt)) { this.let(a); this.life.early(q); } return; }
    if (a.st === 'road' || a.st === 'up') {
      q.p.act = gait; this.tilt(a, 0, 0, dt); this.mood(a, n === 'karim' && !this.dared ? a.path.L - a.s < 9 ? 'worry' : 'happy' : 'glad'); q.stare = null; const slope = this.L.normal(q.x, q.z, 1, N), up = -(slope.x * sin(q.yaw) + slope.z * cos(q.yaw)); if (this.two && ['step', 'sit'].includes(this.two.st) && a.path.L - a.s < 13 && a.path.L - a.s > hypot(this.slot[a.i][0] + 97.4, this.slot[a.i][1] + 46.2) - .3) { q.p.speed = a.v = 0; q.yaw = dampAng(q.yaw, atan2(this.two.a.q.x - q.x, this.two.a.q.z - q.z), 5, dt); this.mood(a, 'wonder'); q.stare = this.eye(a, this.two.a.q.x, 0, this.two.a.q.z); return; } if (this.along(a, K.run * (a.st === 'up' ? .74 : 1) * (1 - .5 * smooth(.05, .5, up)), dt)) { a.st = 'top'; a.t = 0; a.wait = .5 + random() * 1.4; } if (abs(a.v) > 1 && random() < dt * .10) this.G.sound.from?.(q, 14, s => s.giggle(.045, K.v)); return;
    }
    if (a.st === 'top') {                                                      // at the edge. It looks further from up here
      q.p.speed = 0; q.p.act = gait; this.tilt(a, 0, 0, dt); q.yaw = dampAng(q.yaw, .05, 6, dt); if (this.sun) { a.st = 'sun'; a.t = 0; return; } if (n === 'karim' && !this.dared) { a.st = 'not'; a.t = 0; a.wait = 2; return; } if (a.t < a.wait) return; a.st = 'sit'; a.t = 0; a.wait = 1.2 + random() * 2.2; this.show(q, 'under'); return;
    }
    if (a.st === 'sit') {
      q.p.act = 'sled'; q.p.speed = 0; q.p.steer = damp(q.p.steer || 0, sin(this.t * 1.3 + a.i * 2) * .3, 3, dt); q.yaw = dampAng(q.yaw, .05, 6, dt); this.mood(a, 'glad'); if (this.sun) { a.st = 'sun'; a.t = 0; return; }
      if (this.two && ['step', 'sit'].includes(this.two.st) || this.two?.st === 'down' && this.two.t < .8 + a.i * .35) { this.mood(a, this.two.t > 6 || this.two.st === 'down' ? 'shock' : 'wonder'); q.p.steer = 0; q.stare = this.eye(a, this.two.a.q.x, .8, this.two.a.q.z); a.t = min(a.t, a.wait); return; }      /* nobody moves */ const her = this.here && !P.sled && !P.seated && hypot(P.wp.x - q.x, P.wp.z - q.z) < 8 && abs(P.wp.y - q.y) < 3, hold = her && a.i !== this.gone_ ? 11 : 0; q.stare = her ? null : this.eye(a, q.x + 1, .3, q.z + 9); if (a.go !== undefined ? (a.go -= dt) < 0 : a.t > a.wait + hold && this.t - this.goneT > 1.5) { a.go = undefined; this.goneT = this.t; this.gone_ = a.i; this.push_(a, 2.3 + random() * .5, .05); const d = this.d(a); if (d < 26) { this.G.sound.from?.(q, 26, s => s.whoosh(.05)); this.G.sound.from?.(q, 26, s => s.giggle(.05, K.v)); } if (d < 24 && this.sayT < 0 && this.free() && !this.race && random() < .6) this.say([n, this.turn(SHOUT, n), 'glad']); } return;
    }
    if (a.st === 'down') { this.mood(a, a.sl.v > 6 ? 'glad' : 'happy'); if (this.down(a, dt)) { a.st = 'end'; a.t = 0; q.p.act = 'cheer'; if (a.alone) { a.alone = 0; this.brave(a); this.say(['karim', '…', 'shock'], ['karim', '…I did that on my *own.*', 'wonder'], ['karim', '*AGAIN!*', 'glad']).then(() => this.news()); } } return; }
    if (a.st === 'end') { this.tilt(a, 0, 0, dt); q.p.speed = 0; if (a.t > .35) { this.carry(a); q.p.act = a.t < 1.3 ? 'hop' : gait; } if (a.t > 1.5) { a.st = 'up'; this.go(a, [[q.x + 3, min(-19, q.z - .5)], ...ROUND, this.slot[a.i]]); } return; }
    // Karim, who is only looking. He gets as far as the edge every time
    if (a.st === 'not') {
      const [x, z] = this.slot[a.i], lent = this.mine, c = a.t % 11, f = lent ? -1.5 : c < 3 ? -1.2 : c < 5.4 ? -1.2 + 1.35 * smooth(3, 5.4, c) : c < 7.6 ? .15 : .15 - 1.35 * smooth(7.6, 8.5, c); if (this.sun) { a.st = 'sun'; a.t = 0; return; } const oz = q.z; q.z = damp(q.z, z + f, 5, dt); q.x = damp(q.x, x, 4, dt); q.y = this.y(q.x, q.z, q.y); q.p.speed = 0; const v = abs(q.z - oz) / dt; q.p.speed = v > .12 ? v * 1.3 : 0; q.yaw = dampAng(q.yaw, .05, 5, dt); q.p.act = lent && v < .1 ? 'sitKnees' : lent ? 'idle' : 'hold'; this.mood(a, lent ? 'happy' : c > 5 && c < 7.6 ? 'shock' : 'worry'); q.stare = !lent && c > 4.4 && c < 7.6 ? this.eye(a, q.x, -2, q.z + 6) : null; return;
    }
    if (a.st === 'sun') { const [x, z] = this.slot[a.i]; q.x = damp(q.x, x, 4, dt); q.z = damp(q.z, z - .1, 4, dt); q.y = this.y(q.x, q.z, q.y); q.p.speed = 0; this.tilt(a, 0, 0, dt); q.yaw = dampAng(q.yaw, -1.12 + .07 * sin(a.i * 2.3), 4, dt); q.p.act = 'sitKnees'; this.show(q, q.n === 'karim' && this.mine ? '' : 'under'); this.mood(a, 'calm'); q.stare = this.eye(a, q.x - 40, 0, q.z + 18); }
  }
  eye(a, x, y, z) { return (a.eye ??= new THREE.Vector3()).set(x, a.q.y + y, z); }

  // ---------------------------------------------------------------- and you
  her(dt, here) {
    const { G } = this, P = G.player; if (!here) { if (this.me && (this.farT = (this.farT || 0) + dt) > 6) { this.me = 0; this.runs = 0; } return; } this.farT = 0; const z = this.a('zuzu'), c = this.a('karim'), m = this.a('mimi');
    if (!this.me && this.free() && z && P.ground === G.W.ground && ['top', 'sit', 'down', 'end', 'up', 'sun'].includes(z.st) && this.sayT < 0) { this.me = 1; if (this.sun) return; if (!this.told && m) { this.told = 1; this.say(['zuzu', '*Tamra!* Come *up!*', 'glad'], [T, 'Aren’t those *Shukri’s?*', 'think'], ['zuzu', '*No.*', 'sly'], ['mimi', '*Yes.*', 'happy']); } else this.say(['zuzu', one(['*Tamra!* Last one down’s a *camel!*', 'It’s *Tamra!* Get in the *line!*']), 'glad']); return; }
    if (!this.free() || this.sayT > 0 || P.sled || this.two) return;
    if (this.sun && !this.dusked && light.sunP_ < .045 && hypot(P.wp.x - TOP[0], P.wp.z - TOP[1]) < 14 && this.A.filter(a => a.st === 'sun').length > 3) { this.dusked = 1; this.say(...DUSK[this.dusk++ % DUSK.length]); return; } if (!this.sun) this.dusked = 0;
    if (c?.st === 'not' && (this.busyT = (this.busyT || 0) - dt) < 0 && hypot(P.wp.x - c.q.x, P.wp.z - c.q.z) < 3.2) { this.busyT = 13; this.say(['karim', this.turn(this.mine ? { karim: EASY } : { karim: BUSY }, 'karim'), this.mine ? 'happy' : 'worry']); }
    const g = this.G.wander.gs; if (g && g.free && !this.goated && this.a('sami')) { this.goated = 1; wait(1.2).then(() => this.say(['sami', 'The goat hasn’t even got a *tray.*', 'wonder'])); }
  }
  // there's always room at the end
  row(p) { return this.sun && !this.home_ && this.A.length > 1 && !this.G.player.sled && p.x < -94 && p.x > -107 && abs(p.z - TOP[1]) < 7 && p.y > 5.5 && this.A.some(a => a.st === 'sun'); }
  sat(me) { if (this.mine) this.back(2); until(() => this.G.street.sat !== me).then(() => { if (this.mine) this.back(1); }); }
  get home_() { return this.home === this.life.days; }
  // what can be done about Karim
  want() {
    const c = this.a('karim'); if (!c || this.sun) return null; if (this.dared) return !this.mine && this.kit.karim?.spare.visible && ['top', 'sit', 'up'].includes(c.st) ? ['Take the tray', () => this.gift()] : null; if (c.st !== 'not') return null; return !this.mine ? ['Borrow his tray', () => this.borrow()] : this.runs ? ['Hold out your hand', () => this.hand(c)] : null;
  }
  async borrow() { const { G } = this; this.busyT = 16; this.mine = 1; this.runs = 0; this.back(1); this.show(this.a('karim').q, ''); G.sound.tok(.08); G.tamra.face.set('happy'); await this.say([T, 'Are you *using* that?', 'happy'], ['karim', '*No!* No. *You* have it. For as *long* as you like.', 'glad']); }
  async gift() { this.mine = 1; this.given = this.life.days; this.kit.karim.spare.visible = false; this.back(1); this.G.sound.tok(.08); this.G.visits.save(); await this.say(['karim', 'I brought you *one.*', 'happy'], [T, '…Does Shukri know he’s *five* short?', 'sly'], ['karim', 'He can’t count past *four.*', 'glad']); }

  // She holds out her hand. You can still walk off; he'd understand
  async hand(a) {
    const { G } = this, P = G.player, b = G.tamra, { q } = a; if (G.street.over) G.street.hush(); const two = this.two = { a, st: 'ask', t: 0, k: 0 }; q.p.speed = 0; q.p.act = 'idle'; const live = () => this.two === two && !P.sled && !P.ride && hypot(P.wp.x - q.x, P.wp.z - q.z) < 3.4, was = b.over; b.over = (Q, t, dt) => { was?.(Q, t, dt); two.k = damp(two.k, two.st === 'ask' && P.pace < .5 ? 1 : 0, 7, dt || 1 / 60); const k = two.k; Q.aRx += (-1.15 - Q.aRx) * k; Q.aRz += (-.12 - Q.aRz) * k; Q.eR += (.12 - Q.eR) * k; };
    /* and his comes out to meet it, and goes back, and comes out */ two.j = two.i = 0; q.p.over = (Q, t, dt) => { two.j = damp(two.j, two.st === 'ask' ? two.i : 0, 3.2, dt || 1 / 60); const k = two.j; Q.aRx += (-1.02 - Q.aRx) * k; Q.aRz += (.10 - Q.aRz) * k; Q.eR += (.16 - Q.eR) * k; Q.hdX += .12 * k; }; const his = q.p.over; two.end = () => { if (b.over !== was) b.over = was; if (q.p.over === his) q.p.over = null; }; P.yaw = atan2(q.x - P.wp.x, q.z - P.wp.z); this.mood(a, 'worry');
    const bits = [['karim', '…Is it *fast?*', 'worry'], [T, '*Really* fast.', 'glad'], ['karim', '…Can I shut my *eyes?*', 'worry'], [T, '*I* did.', 'calm']]; for (const [i, l] of bits.entries()) { if (!live()) break; two.i = [.35, .12, .62, 1][i]; await this.say(l); } if (live()) await wait(.35);
    if (!live()) { two.end(); if (this.two === two) { this.two = null; a.st = 'not'; a.t = 0; this.say(['karim', '…Maybe *tomorrow.*', 'happy']); } return; }
    // to the edge, and sit. He goes behind, where you can't see how far down it is
    two.st = 'step'; P.frozen = true; P.vel.set(0, 0, 0); const [x, z] = this.slot[a.i], gx = x + .9; if (['follow', 'come', 'walk', 'rush'].includes(G.goat.mode) && hypot(G.goat.pos.x - P.pos.x, G.goat.pos.z - P.pos.z) < 12) G.goat.goTo(gx + 2.3, z - 1.5, 'sit', .4); await G.visits.glide(gx, z + .05, 2.2, .05); if (this.two !== two) { two.end(); P.frozen = false; return; } two.end(); P.vel.set(0, 0, 0); P.yaw = .05; b.act = 'sled'; b.steer = 0; b.up = 0; b.lookAt = null; this.back(2); G.cam.free(); two.y0 = G.cam.yaw; two.from = [q.x, q.z]; two.st = 'sit'; two.t = 0; two.n = 0; two.push = 0; two.hold = hypot(G.input.mx || 0, G.input.my || 0) > .3; G.sound.tok(.06);
  }
  // three is a long way off, when it's Karim counting
  both(dt) {
    const w = this.two; if (!w || w.st === 'ask' || w.st === 'step') { if (w?.st === 'ask') { const { q } = w.a, P = this.G.player.wp; q.yaw = dampAng(q.yaw, atan2(P.x - q.x, P.z - q.z), 5, dt); q.stare = null; } return; } const { G } = this, P = G.player, { a } = w, { q } = a; w.t += dt;
    if (w.st === 'sit') {
      const k = smooth(.1, .9, w.t); this.behind(q, k, w); if (w.n < 6) this.mood(a, w.t < 1.2 || w.n === 4 && w.t < 8.2 ? 'worry' : 'ow'); G.tamra.face.set(w.n === 4 ? 'dry' : w.n === 6 ? 'sly' : 'happy'); const e = off(P.yaw - G.cam.yaw); if (w.t < 1.6) G.cam.yaw += e * min(1, dt * 3); if (w.t > 1.75 && !w.cut) { w.cut = 1; this.from_below(q); }
      const C = [[.7, 'On *three.*', 'worry'], [2.5, '*One…*', 'ow'], [4.3, '*Two…*', 'ow'], [6.6, '…Two and a *half…*', 'worry'], [9.4, '…*Three.*', 'ow'], [12, '…You *waited.*', 'wonder'], [17, '…I *said* three.', 'worry']][w.n]; if (C && w.t > C[0]) { w.n++; if (w.n === 5) w.three = 1; if (w.n > 5) this.mood(a, 'wonder'); this.say(['karim', C[1], C[2]]); }
      const mx = G.input.mx || 0, my = G.input.my || 0, m = hypot(mx, my); if (m < .2) w.hold = false; if (!w.hold && m > .5 && w.t > .9) { const o = abs(off(atan2(-mx, my) + G.cam.yaw - P.yaw)); w.push += dt; if (w.push > .12) { if (o < 1.5 || w.cut) this.push(); else if (o > 2.1 && w.push > .4) this.not(); } } else w.push = 0; return;
    }
    if (w.st === 'down') { if (P.sled) { this.behind(q, 1, w); q.p.steer = P.sled.st; if (P.pace > 6.5 && w.t > (w.three ? .4 : 2.1) && !w.wheee) { w.wheee = 1; this.mood(a, 'ow'); this.say(['karim', '*AAAAAAaaaa—*ha—haha—*HAAAAA!*', 'ow']); } if (w.wheee && P.pace > 8) this.mood(a, 'glad'); } }
  }
  // his face, over her shoulder. Then you go, and there's no time to look at anybody's face
  from_below(q) {
    const { G } = this, p = G.player.wp, L = this.L, at = (x, y, z) => new THREE.Vector3(p.x + x, max(p.y + y, L.at(p.x + x, p.z + z) + .32), p.z + z), t = new THREE.Vector3(p.x - .04, p.y + .60, p.z - .12); G.cam.cut(at(-1.25, .30, 2.55), t, at(-.98, .36, 2.0), t.clone().add(V.set(-.03, .05, 0)), 9, 36);
  }
  behind(q, k, w) { const P = this.G.player, h = P.yaw, s = P.sled, f = -.40, g = w.g = damp(w.g ?? .2, w.st === 'sit' ? .2 : .06, 3, 1 / 40), p = P.wp, x = p.x + sin(h) * f - cos(h) * g, z = p.z + cos(h) * f + sin(h) * g; q.x = w.from[0] + (x - w.from[0]) * k; q.z = w.from[1] + (z - w.from[1]) * k; const y = this.L.at(q.x, q.z); q.y = s && !P.grounded ? p.y : max(y, p.y - .35); q.yaw = k < 1 ? dampAng(q.yaw, h, 9, 1 / 40) : h; q.p.speed = k > .02 && k < .85 ? 1.2 : 0; q.p.act = k > .6 ? 'sled' : 'idle'; q.p.root.rotation.x = s ? s.k : 0; q.p.root.rotation.z = s ? s.roll : 0; q.p.up = s && !P.grounded ? 1 : 0; q.p.over = k > .6 ? Q => { Q.aLx = -1.25; Q.aRx = -1.25; Q.aLz = -.22; Q.aRz = .22; Q.eL = Q.eR = .45; Q.hdX = .10; Q.spZ += w.g * .7; Q.hdZ -= w.g * .8; } : null; q.stare = null; }
  not() { const w = this.two, { a } = w, P = this.G.player; this.two = null; P.frozen = false; if (w.cut) this.G.cam.back(); this.G.tamra.act = 'idle'; this.back(1); a.q.p.over = null; a.st = 'not'; a.t = 0; this.say(['karim', '…Oh, *good.*', 'happy']); }
  push() { const w = this.two; if (w?.st !== 'sit') return; const { G } = this, P = G.player; P.frozen = false; w.st = 'down'; w.t = 0; if (w.cut) { G.cam.yaw = P.yaw; G.cam.pitch = .34; G.cam.back(); } G.goat.follow(); G.wander.dir = .05; G.wander.slide(); P.sled && (P.sled.wet = .30); this.mood(w.a, 'shock'); G.sound.whoosh(.07); if (!w.three && w.n > 0) this.say(['karim', 'THAT WASN’T *THREEEE!*', 'shock']); }

  // ---------------------------------------------------------------- when you go, they go
  // up here "Slide" means the way everybody else goes, unless you're looking down the back
  brink(dir) {
    const { G } = this, P = G.player, p = P.wp; if (!this.A.length || p.x > -97.2 || p.x < -107.5 || abs(p.z - TOP[1]) > 5 || off(dir) > 1.35 || off(dir) < -2.3) return null; let y = -9, z = p.z; for (let q = -54; q < -40; q += .2) { const h = this.L.at(p.x, q); if (h > y) { y = h; z = q; } } while (z < -40 && this.L.at(p.x, z + .2) > y - .42) z += .2; if (p.z > z - .15) return null;
    return (async () => { P.frozen = true; P.vel.set(0, 0, 0); await G.visits.glide(p.x, z, 3.2, .05); P.frozen = false; return !P.sled && !G.scripted; })();
  }
  // called the moment you sit down on the sand, wherever that is
  off(s) {
    if (this.mine) { s.mu = .094; s.cd = .0165; this.back(2); if (this.G.tamra.act !== 'sled') this.G.tamra.act = 'sled'; } const p = this.G.player.wp; this.race = null; if (!this.A.length || hypot(p.x - TOP[0] + 1, p.z - TOP[1]) > 9 || p.z > LINE - 8) return; const L = this.two ? [] : this.A.filter(a => a.st === 'sit' || a.st === 'top' && (a.q.n !== 'karim' || this.dared)); this.race = { t: 0, her: 0, L, at: {}, two: !!this.two }; L.forEach((a, i) => { if (a.st === 'top') { a.st = 'sit'; this.show(a.q, 'under'); } a.go = .10 + i * .24 + random() * .12; }); if (L.length && this.free()) this.say([L[0].q.n, one(['*RAAACE!*', '*Wait* for us!', '*GO!* Go go *go!*']), 'glad']);
  }
  finish() { const R = this.race; if (!R || R.done) return; const P = this.G.player; R.t = this.t; if (!R.her && P.wp.z > LINE) R.her = this.t; for (const a of R.L) if (!R.at[a.q.n] && a.q.z > LINE) R.at[a.q.n] = this.t; }
  // and this when you stop. True if somebody else has something to say about it
  ends(why, s) {
    if (why === 'off' || why === 'land') return false; if (this.mine) { this.back(1); this.runs++; } const w = this.two, R = this.race; this.race = null; if (w) { this.done(w, why, s); return true; } if (!R || !R.L.length || s.len < 12) return false; if (why === 'jump') { if (random() < .5) this.say([R.L[0].q.n, 'You can’t get *off!*', 'shock']); return true; }
    const astray = !R.her && this.G.player.wp.z < LINE - 6; wait(.9).then(() => { if (this.sayT > 1.5 && this.G.chatting || !this.here) return; if (astray) return this.say([R.L[0].q.n, 'That’s the wrong *way!*', 'shock']); const F = Object.entries(R.at).sort((a, b) => a[1] - b[1])[0], her = R.her || 1e9, win = !F || her < F[1] - .12, tie = F && abs(her - F[1]) <= .12, k = tie || win ? F?.[0] || R.L[0].q.n : F[0], pool = (win ? LOST : WON).filter(l => l[0] === k), n = this.nth['r' + k] = (this.nth['r' + k] || 0) + 1; tie ? this.say([k, 'Same *time!*', 'shock'], [T, '…*Again?*', 'sly']) : this.say(pool[n % pool.length]); }); return true;
  }
  brave(a) { this.dared = 1; this.mine = 0; this.runs = 0; this.back(0); this.carry(a); this.given = this.life.days; this.G.visits.save(); }
  news() { wait(1.2).then(() => { if (this.free() && this.here && this.a('zuzu') && this.a('sami')) this.say(['zuzu', 'Karim *WENT!*', 'shock'], ['sami', '*When?* I was looking at a *bird!*', 'worry']); }); }
  async done(w, why) {
    const { a } = w, { q } = a, P = this.G.player, h = P.yaw; this.two = null; q.p.over = null; q.p.up = 0; if (why === 'jump') { a.alone = 1; this.push_(a, max(3, P.pace), h); this.say(['karim', '*TAMRA!* You got *OOOOFF!*', 'shock']); return; }
    // he doesn't get up straight away
    a.st = 'sat'; a.t = 0; this.tilt(a, 0, 0, 1); q.p.act = 'sled'; q.y = this.L.at(q.x, q.z); this.mood(a, 'wonder'); this.back(0); this.show(q, 'under'); const early = !w.three; await wait(.7); await this.say(...early ? [['karim', '…That wasn’t *three.*', 'wonder'], [T, 'No.', 'sly'], ['karim', '…', 'wonder']] : [['karim', '…Is that all of it?', 'wonder'], [T, 'You can *look* now.', 'happy'], ['karim', '…I *was.*', 'wonder']]); if (a.q.L.held !== 'tray') return;
    a.st = 'end'; a.t = .4; q.p.act = 'hop'; this.brave(a); this.mood(a, 'glad'); this.G.sound.sparkle?.(4, 74); this.say(['karim', '*AGAIN!*', 'glad']).then(() => this.news());
  }

  // ---------------------------------------------------------------- it's a long way to supper
  supper() {
    if (this.home === this.life.days) return; this.home = this.life.days; const { G } = this, near = this.here && this.free() && !this.two; if (this.two) this.not(); const go = () => { for (const a of [...this.A]) { if (a.st === 'home') continue; this.carry(a); a.q.p.root.rotation.set(0, a.q.yaw, 0); a.q.p.over = null; a.sl = null; a.st = 'home'; a.t = 0; a.v = 0; const up = a.q.z < -39; this.go(a, up ? [...RIDGE.slice().reverse(), ...ROAD.slice().reverse(), [-33.4, -9.6]] : [...ROAD.slice(0, 4).reverse().filter(p => p[0] > a.q.x), [-33.4, -9.6]]); } };
    if (!near) return go(); this.say(['mimi', 'I can smell *supper.*', 'happy'], ['sami', 'You *can’t.* It’s *miles.*', 'dry'], ['mimi', '…It’s *lentils.*', 'calm']).then(() => { go(); if (this.mine && !this.dared && this.a('karim')) this.say(['karim', 'You can bring it back *tomorrow.*', 'happy'], ['karim', '…Or the day *after.*', 'sly']); });
  }
  // Shukri, on finding one
  shell() {
    if (this.mine !== 1 || !this.G.street.free() || this.G.chatting) return; const { G } = this, q = G.folk.list.shukri; if (q.hidden || q.L?.in || q.L?.held || q.talk || G.folk.near(q) > 3.6) return; this.mine = 2; G.street.run({ id: 'shell', src: 'shukri wonder: Tamra? Is that my *tray?*\nT calm: …I’m a *tortoise.*\nshukri think: Ah.\nshukri dry: Then would the *tortoise* like to take table three their tea?', who: [] }, q, { over: 1, pass: 1 }).then(() => { this.mine = 0; this.back(0); G.sound.tok(.07); });
  }
}
