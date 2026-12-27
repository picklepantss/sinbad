// Four children and a fountain, every afternoon, as soon as the shadows are long enough to run through. Nobody ever finishes it.
// They only get called in for their supper, and whoever is It when that happens is It until tomorrow.
//   tag.it     who's It: 'tamra', or one of WHO          tag.me     0 only walking through, 1 they've noticed her, 2 she's playing
//   tag.still  she went off while she was It. They haven't forgotten
import { damp, dampAng, clamp, smooth } from './body.js';
import { wait } from './stage.js';
const { sin, cos, hypot, atan2, abs, min, max, random, floor, round, sign } = Math, wrap = a => atan2(sin(a), cos(a)), lerp = (a, b, k) => a + (b - a) * k, one = L => L[floor(random() * L.length)];
const T = 'tamra', WHO = ['zuzu', 'karim', 'mimi', 'sami', 'bahir'], MID = { x: 2.2, z: -32.2 }, BOX = [-8.4, 14.2, -38.2, -26.6], OPEN = 15.8, CALL = 18.34;
// how fast each of them runs, and how near they let you get first. Zuzu thinks it's brave, Karim thinks it's mad
const KIT = { zuzu: { run: 3.8, see: 2.6, v: 1.06 }, karim: { run: 3.7, see: 5.0, v: .98 }, mimi: { run: 3.3, see: 3.1, v: 1.2 }, sami: { run: 3.55, see: 4.0, v: 1.14 }, bahir: { run: 2.35, see: 3.0, v: .5 } };
const TURN = [0, .35, -.35, .7, -.7, 1.1, -1.1, 1.55, -1.55, 2.1, -2.1, 2.8], AHEAD = [[.5, 8], [1.0, 1.2], [1.7, .4]];
const NEW = { zuzu: ['*Tamra’s* playing!', 'glad'], karim: ['*Tamra’s* playing! …*Are* you?', 'glad'], mimi: ['Get *Tamra!*', 'glad'], sami: ['There’s Tamra! Get *her!*', 'glad'], bahir: ['Tamra! I’m *It!* Are you *playing?*', 'glad'] };
const YOU = { zuzu: ['You’re *It!*', 'Got you! *It!*', '*IT!* Pirates *win!*'], karim: ['You’re It. *Sorry.*', '…I *got* you! I got *somebody!*'], mimi: ['*It!* It it it *IT!*', 'Got your *sleeve!* That *counts!*'], sami: ['You’re It. I cut the *corner.*', 'You’re *It!* You were *thinking!*'], bahir: ['I *caught* somebody! …Did you *let* me?'] };
const ME = { zuzu: ['I was *letting* you!', 'That was my *sleeve!* …Does that *count?*', 'A pirate’s never It. …*Fine.*'], karim: ['I wasn’t *ready!*', '…I’m *always* It.', 'I’d *stopped!*'], mimi: ['Your legs are *longer!*', '*Again!*', 'I had a *stone* in my shoe!'], sami: ['That was a *tactic.*', 'I saw you coming. I just didn’t *move.*', '…I was looking at a *bird.*'], bahir: ['Oh, *well* caught!', 'That’s *four* times today! *Marvellous!*'] };
const COUNT = { zuzu: 'One, *THREE!*', karim: 'One… two… *three.* …Two *more?*', mimi: 'One, two, *TEN!*', sami: 'One and a half, two and a half…', bahir: 'I’m *It!* …What do I *do?*' };
const SLOW = { zuzu: ['You’re not even *trying!*', 'glad'], karim: ['…Is she all *right?*', 'worry'], mimi: ['She’s *thinking.*', 'calm'], sami: ['It’s a *trick.* …*Is* it a trick?', 'worry'], bahir: ['Is she *resting?* Are we *allowed?*', 'wonder'] };

export class Tag {
  constructor(G) { this.G = G; this.life = G.life; this.on = false; this.A = []; this.B = []; this.me = 0; this.it = null; this.t = 0; this.lookT = 0; this.sayT = 0; this.noT = 0; this.got = 0; this.nth = {}; const s = G.save.get().town?.tag || {}; this.still = s.still || 0; this.last = s.last || null; this.day = s.day ?? -1; this.old_ = s.old || 0; this.told = s.told || 0; }
  state() { return { tag: { still: this.still, last: this.last, day: this.day, old: this.old_, told: this.told } }; }
  a(n) { return this.A.find(a => a.q.n === n); }
  at(n) { return n === T ? this.G.player.wp : this.G.folk.list[n]; }
  name(n) { return this.G.folk.list[n].name; }
  // a place to put a foot, on the floor of the square
  cell(x, z, y) { const w = this.life.ways, L = w.at.get(round((x - w.P.x) / w.c) * 1000 + round((z - w.P.z) / w.c)); if (L) for (const m of L) if (abs(w.Y[m] - y) < .3) return m; return -1; }
  // nobody else talks while they're at it, and they don't talk over anybody
  async say(...L) { const { G } = this; G.bird?.yield(); if (G.chatting && G.chatting === this.mine) G.chatting = null; if (G.scripted || G.chatting && !G.street.over) return; this.mine = L = L.filter(Boolean); this.sayT = 3 + L.length * 1.6; await G.street.aside(L, { aside: 1 }); }
  turn(o, n) { const L = o[n], k = this.nth[n + L[0]] = (this.nth[n + L[0]] ?? floor(random() * L.length)) + 1; return L[k % L.length]; }
  // could she run after somebody, just now?
  free() { const { G } = this, P = G.player; return P.ground === G.W.ground && !P.frozen && !P.locked && !P.seated && !P.swim && !G.scripted && !G.street.sat && !G.circle.view && !G.circle.big?.on && !G.visits.busy && !G.visits.call && (!G.chatting || G.street.over || this.mine === G.chatting || G.bird?.light); }

  // ---------------------------------------------------------------- who's playing
  gather() {
    const { G, life } = this, L = G.folk.list, may = WHO.map(n => L[n]).filter(q => { const S = q?.L; return S && !S.held && !S.called && !S.in && !q.hidden && !q.talk && /^tag/.test(S.place) && !(q.n === 'bahir' && life.h > 18.0) && q.x > BOX[0] && q.x < BOX[1] && q.z > BOX[2] && q.z < BOX[3]; }); if (this.A.length + may.length > 1) for (const q of may) {
      const S = q.L; S.held = 'tag'; S.legs = []; S.v = 0; q.sits = false; q.mien = 'glad'; const a = { q, vx: 0, vz: 0, side: random() < .5 ? 1 : -1, stop: 0, act: 'idle', actT: 0, out: 0, up: 0, near: 9, run: 0, dodge: 0, dT: 0, look: q.yaw, over: q.p.over }; q.p.over = (P, t, dt) => { a.over?.(P, t, dt); this.arms(a, P, t, dt); }; this.A.push(a);
    }
    const H = this.H ??= { x: 0, z: 0 }; this.B = this.A.map(a => a.q); for (const n in L) { const q = L[n]; if (n !== 'camel' && !q.hidden && !q.L?.in && !this.a(n) && q.x > BOX[0] - 2 && q.x < BOX[1] + 2 && q.z > BOX[2] - 2 && q.z < BOX[3] + 2) this.B.push(q); } this.B.push(H);
  }
  let(a) { const { q } = a, S = q.L; this.A.splice(this.A.indexOf(a), 1); if (S.held === 'tag') S.held = 0; S.v = 0; q.stare = null; q.mien = null; q.p.over = a.over; q.p.act = 'idle'; q.p.speed = 0; if (this.prey === q.n) this.prey = null; }
  start() { this.on = true; this.me = 0; this.prey = null; this.hunt = 0; this.from = null; this.itT = 0; this.outT = 0; this.gather(); if (!this.A.length) { this.on = false; return; } const k = this.last && this.last !== T && this.a(this.last); this.it = (k || one(this.A)).q.n; }
  stop() { const { life } = this; for (const a of [...this.A]) { this.let(a); const { q } = a; if (!q.L.in && !q.hidden && /^tag/.test(q.L.place)) life.go(q, q.L.place); } this.slow(0); if (this.me === 2 && this.it === T) { this.still = 1; this.day = life.days; } this.me = 0; this.on = false; this.ending = 0; this.bare(); this.last = this.it; }
  // an afternoon like this one goes on for ever. Then it's over
  slow(on) { if (on && !this.slowed) { this.slowed = 1; } if (this.slowed) { if (!this.G.street.sat && !this.G.in.at) this.life.rate = on ? .3 : 1; if (!on) this.slowed = 0; } }
  bare() { const b = this.G.tamra; if (b.lookAt && b.lookAt === this.eyeB) b.lookAt = null; if (this.reach && b.over === this.reach) b.over = null; }

  // ---------------------------------------------------------------- you can tell who it is by how they run
  arms(a, P, t, dt) {
    const me = this.it === a.q.n, sp = a.q.p.speed; a.out = damp(a.out, me && sp > 1.4 ? 1 : 0, 8, dt); a.up = damp(a.up, !me && sp > 1.4 && a.near < 2.3 ? 1 : 0, 9, dt);
    if (a.out > .02) { const k = a.out, w = .10 * sin(t * 11); P.aLx = lerp(P.aLx, -1.38 + w, k); P.aRx = lerp(P.aRx, -1.38 - w, k); P.aLz = lerp(P.aLz, -.06, k); P.aRz = lerp(P.aRz, .06, k); P.eL = lerp(P.eL, .12, k); P.eR = lerp(P.eR, .12, k); }
    if (a.up > .02) { const k = a.up, w = .28 * sin(t * 15); P.aLz = lerp(P.aLz, 2.15 + w, k); P.aRz = lerp(P.aRz, -2.15 + w, k); P.aLx = lerp(P.aLx, -.1, k); P.aRx = lerp(P.aRx, -.1, k); P.eL = lerp(P.eL, .35, k); P.eR = lerp(P.eR, .35, k); }
  }

  // ---------------------------------------------------------------- one moment of it
  tick(dt) {
    const { G, life } = this, P = G.player, h = life.h, p = P.wp, d0 = hypot(p.x - MID.x, p.z - MID.z), up = life.on && (this.ending ? h < CALL + .6 : h > OPEN && h < CALL + .1 && this.over !== life.days) && !G.in.at && !G.circle.view && !G.circle.big?.on && P.ground === G.W.ground && d0 < (this.on ? 44 : 36);
    this.noT -= dt; this.sayT -= dt; if (!up) { if (this.on) this.stop(); return; } if ((this.lookT -= dt) < 0) { this.lookT = .4; if (!this.on) { if (h < CALL) this.start(); } else if (!this.ending) this.gather(); } if (!this.on) return; dt = min(dt, .05); this.t += dt; this.H.x = p.x; this.H.z = p.z;
    for (const a of [...this.A]) if (a.q.L.held !== 'tag' || a.q.hidden || a.q.L.in) this.let(a); else if (a.q.n === 'bahir' && h > 18.06 && !this.ending) this.pray(a); if (this.A.length < 2 && !this.ending) return this.stop();
    if (!this.ending) { this.her(dt, p, d0); if (h > CALL) this.supper(d0); if (!this.on || !this.A.length) return; if (this.it !== T && !this.a(this.it)) this.it = one(this.A).q.n; } this.slow(this.me === 2 && !this.ending ? 1 : 0); this.itT += dt; this.hunt += dt; this.fromT = (this.fromT || 0) - dt; for (const a of [...this.A]) this.think(a, dt); this.hands(dt);
  }
  // is she playing? She is if she's here
  her(dt, p, d0) {
    const { G } = this, P = G.player, here = d0 < 15.5 && p.y > 4.6 && p.y < 9, free = this.free(); if (this.me) { this.outT = here && !G.street.sat ? 0 : this.outT + dt; if (this.outT > 1.4) return this.gone(d0); if (this.me === 1 && (this.meT += dt) > 15 && this.prey !== T) { this.me = 0; this.noT = 45; return; } }
    if (!this.me && here && free && this.noT < 0 && d0 < 11.5 && this.sayT < 0) { const a = this.nearest(p); if (this.still) { this.still = 0; this.me = 2; this.it = T; this.itT = 0; const b = this.other(a), was = this.day !== this.life.days, news = this.news && !was; this.news = 0; this.say([a.q.name, news ? '*JIDDO* got her!' : was ? 'It’s *Tamra!* She’s still *It!*' : 'She’s *back!* And she’s still *It!*', news ? 'shock' : 'glad'], [b.q.name, news ? 'Jiddo’s *PLAYING?!*' : '*RUN!*', news ? 'shock' : 'glad']); } else { this.me = 1; this.meT = 0; this.prey = this.it !== T ? T : null; this.hunt = 0; this.say([a.q.name, ...NEW[a.q.n]]); } return; }
    if (this.me !== 2) return; if (P.ride && free && this.sayT < 0 && this.legs !== this.life.days) { const s = this.a('sami') || this.nearest(p), z = this.other(s); this.legs = this.life.days; this.wayT = this.t + 8; if (this.prey === T) this.prey = null; this.say([s.q.name, 'That’s *six legs!*', 'worry'], z && [z.q.name, 'Is that *allowed?*', 'wonder'], [s.q.name, '…There isn’t a *rule.*', 'calm']); }
    if (this.it !== T) return;
    this.idle = P.pace < .7 ? (this.idle || 0) + dt : 0; if (this.idle > 4 && this.sayT < 0 && free && (this.askT = (this.askT || 0) - dt) < 0) { this.askT = 10; this.asked = (this.asked || 0) + 1; const a = this.nearest(p, this.bold); this.bold = a; if (this.asked < 4) this.say([a.q.name, ...SLOW[a.q.n]]); else { const b = this.other(a); this.asked = 0; this.me = 0; this.noT = 40; this.still = 1; this.day = this.life.days; this.it = b.q.n; this.itT = 0; this.bold = null; this.say([a.q.name, `She’s playing *statues.* …*${b.q.name}’s* It!`, 'calm'], [b.q.name, 'Why *me?*', 'worry'], [a.q.name, 'You’re *nearest.*', 'happy']); return; } } if (this.idle === 0) { this.bold = null; this.asked = 0; } if (this.itT < .7 || !free) return;
    const R = P.ride ? 1.15 : .85; for (const a of this.A) if (hypot(a.q.x - p.x, a.q.z - p.z) < R && abs(a.q.y - p.y) < 1.1 && a.q.n !== (this.fromT > 0 ? this.from : 0)) return this.tag(a.q.n, T);
  }
  // she's gone off in the middle
  gone(d0) { const { G } = this; if (this.me === 2 && this.it === T) { this.still = 1; this.day = this.life.days; if (d0 < 26 && !G.street.sat) { const a = this.nearest(this.at(T)); this.say([a.q.name, 'You’re still *It,* you know!', 'glad']); } this.it = one(this.A).q.n; this.itT = 0; G.visits.save(); } this.me = 0; this.noT = 30; this.prey = null; this.bold = null; }
  nearest(p, not) { let b = null, bd = 1e9; for (const a of this.A) { const d = hypot(a.q.x - p.x, a.q.z - p.z); if (a !== not && d < bd) { bd = d; b = a; } } return b; }
  other(a) { return this.nearest(a.q, a); }
  // whoever's nearest, but not whoever just got you. And not the Sultan, he's too easy
  choose(a) { let b = null, bd = 1e9; const try_ = (n, k = 1) => { if (n === a.q.n || n === this.from && this.fromT > 0) return; const p = this.at(n), d = hypot(p.x - a.q.x, p.z - a.q.z) * k; if (d < bd) { bd = d; b = n; } }; for (const o of this.A) try_(o.q.n, o.q.n === 'bahir' ? 1.9 : 1); if (this.me && this.free() && abs(this.at(T).y - a.q.y) < 1.2 && !(this.wayT > this.t)) try_(T, this.me === 1 ? .5 : .75); return b; }

  tag(n, by) {
    const { G } = this, p = this.at(T), q = this.at(n), first = !this.got; this.it = n; this.from = by; this.fromT = 4.5; this.prey = null; this.hunt = 0; this.itT = 0; this.idle = 0; this.bold = null; for (const a of this.A) { a.stop = 0; a.run = a.q.n === n ? 0 : 1; } G.sound.from?.(q, 16, s => s.pat(.16)); G.sound.from?.(q, 14, s => s.giggle(.05, KIT[by]?.v || 1));
    if (n === T) { this.me = 2; this.still = 0; G.tamra.face.set('shock'); const b = this.a(by); if (b) { b.stop = .5; b.act = 'hop'; b.run = 0; } this.say([this.name(by), this.turn(YOU, by), 'glad'], by === 'bahir' ? ['Tamra', '…*No.*', 'calm'] : !this.told ? ['Tamra', '…Oh, it’s like *that,* is it.', 'sly'] : null); this.told = 1; return; }
    const a = this.a(n); a.stop = n === 'bahir' ? 2.6 : 1.5; a.act = 'gasp'; a.run = 0; if (by === T) { this.got++; this.still = 0; G.tamra.face.set('glad'); this.say(first || random() < .3 ? ['Tamra', '*Got* you!', 'glad'] : null, [a.q.name, this.turn(ME, n), n === 'karim' ? 'worry' : n === 'zuzu' ? 'proud' : 'happy']); }
    else if (this.sayT < 0 && hypot(p.x - q.x, p.z - q.z) < 11 && random() < (n === 'bahir' ? 1 : .5)) this.say([a.q.name, COUNT[n], 'glad'], n === 'bahir' && this.a('zuzu') ? ['Zuzu', 'You *chase* people!', 'glad'] : null);
  }

  // ---------------------------------------------------------------- what goes on in one of them
  think(a, dt) {
    const { q } = a, K = KIT[q.n], I = this.at(this.it), me = this.it === q.n, i = me ? null : hypot(I.x - q.x, I.z - q.z); a.near = i ?? 9; a.actT -= dt; a.dT -= dt; q.stare = null;
    if (this.ending) { a.act = 'idle'; a.look = atan2(this.call_.x - q.x, this.call_.z - q.z); return this.step(a, null, 0, dt); }
    if (a.stop > 0) { a.stop -= dt; const o = me ? this.nearest(q, a)?.q || I : I; a.look = atan2(o.x - q.x, o.z - q.z); return this.step(a, null, 0, dt); }
    if (me) {
      let n = this.prey; if (!n || n !== T && !this.a(n) || n === T && !(this.me && this.free()) || this.hunt > (n === T ? 8 : 10)) { if (n === T && this.hunt > 8 && this.free() && this.sayT < 0 && q.n !== 'bahir') { this.wayT = this.t + 12; this.say([q.name, 'You’re too *fast!*', 'worry']); } n = this.prey = this.choose(a); this.hunt = 0; if (!n) return this.step(a, null, 0, dt); }
      const p = this.at(n), dx = p.x - q.x, dz = p.z - q.z, d = hypot(dx, dz), y = p.y - q.y; this.eye(q, n); if (d < (n === T ? .82 : .72) && abs(y) < 1.1) return this.tag(n, q.n);
      if (n === T && y > .9) { if ((this.highT = (this.highT || 0) + dt) > 2.6 && this.sayT < 0) { this.highT = 0; this.wayT = this.t + 14; this.prey = null; this.say([q.name, 'That’s not *fair!* Come *down!*', 'cross']); } } else this.highT = 0;
      if (q.n === 'bahir' && this.hunt > 6.5 && !this.kind) { const m = this.a('mimi') || this.nearest(q, a); if (m) { this.kind = m; this.prey = m.q.n; this.hunt = -9; m.stop = 9; m.act = 'idle'; this.say([q.name, 'Would somebody mind standing *still?*', 'worry']); } } else if (this.kind && this.it !== 'bahir') this.kind = null;
      const b = n === T ? this.G.player.vel : this.a(n), lead = min(.35, d * .08), vx = n === T ? b.x : b.vx, vz = n === T ? b.z : b.vz; return this.step(a, atan2(dx + vx * lead, dz + vz * lead), q.n === 'bahir' ? 2.6 : n === T ? min(K.run + .5, 4.25) : max(K.run + .3, KIT[n].run + .62), dt);
    }
    // everybody else: near enough to be rude, far enough to get away with it
    this.eye(q, this.it); const hers = this.it === T, tired = hers ? 1 - .24 * smooth(9, 26, this.itT) : this.prey === q.n ? 1 - .22 * smooth(2.5, 6.5, this.hunt) : 1; if (hers && !this.me) { a.run = 0; } else if (i < K.see * (hers ? 1 : .9) && !(this.bold === a && i > 1.25)) a.run = 1; else if (i > K.see + 2.5) a.run = 0;
    if (q.n === 'bahir' && a.run && !this.hid && this.sayT < 0 && this.G.folk.near(q) < 13) { const y = this.G.folk.list.yasin; if (y.L.place === 'step' && !y.L.in && !y.L.legs.length && hypot(y.x - q.x, y.z - q.z) < 3.6) { this.hid = 1; this.say([q.name, 'Hide me! They’re *coming!*', 'worry'], [y.name, 'Get behind the *cat.*', 'calm']); } }
    if (a.run) { if (hers && a.dT < 0 && i < 1.75 && this.itT < 15) { a.dT = 1.6 + random() * 1.8; a.dodge = (random() < .5 ? 1 : -1) * (1 + random() * .5); a.dodgeT = .42; } a.dodgeT = (a.dodgeT || 0) - dt; if (!(a.dodgeT > 0)) a.dodge = 0; if (i < 2.6 && random() < dt * .55) this.G.sound.from?.(q, 11, s => s.giggle(.045, K.v)); a.look = q.yaw; return this.step(a, this.away(a, I) + a.dodge, (K.run + (a.dodgeT > 0 ? .7 : 0)) * tired, dt); }
    a.look = atan2(I.x - q.x, I.z - q.z); if (this.bold === a && i > 1.7) return this.step(a, a.look, 1.9, dt);
    if (a.actT < 0) { a.actT = 1.1 + random() * 1.6; a.act = q.n === 'bahir' ? one(['laugh', 'idle', 'wave']) : one(['hop', 'waveBig', 'laugh', 'idle', 'hop']); a.go = random() < .5 ? [lerp(BOX[0] + 1, BOX[1] - 1, random()), lerp(BOX[2] + 1, BOX[3] - 1, random())] : null; } if (a.go && i > K.see + 1) { const dx = a.go[0] - q.x, dz = a.go[1] - q.z; if (hypot(dx, dz) > .6) return this.step(a, atan2(dx, dz), 1.6, dt); a.go = null; } this.step(a, null, 0, dt);
  }
  eye(q, n) { const p = this.at(n); (q.eyeAt ??= p.clone ? p.clone() : this.G.player.wp.clone()).set(p.x, p.y + (n === T ? 1.15 : p.p.h * .85), p.z); q.stare = q.eyeAt; }
  // away from that. Round the pool if there's a pool to go round, and never into a corner
  away(a, I) {
    const { q } = a, dx = q.x - I.x, dz = q.z - I.z, d = hypot(dx, dz) || .01, rx = q.x - MID.x, rz = q.z - MID.z, r = hypot(rx, rz); let vx = dx / d, vz = dz / d; if (r < 6.4) { const t = atan2(rx, rz), g = wrap(t - atan2(I.x - MID.x, I.z - MID.z)), s = abs(g) > 2.6 ? a.way ||= sign(g) : a.way = sign(g) || 1, k = smooth(6.4, 4.4, r) * .85; vx = lerp(vx, s * cos(t), k) + sin(t) * clamp((3.9 - r) * .5, -.4, .8) * k; vz = lerp(vz, -s * sin(t), k) + cos(t) * clamp((3.9 - r) * .5, -.4, .8) * k; }
    vx += (max(0, BOX[0] + 2.4 - q.x) - max(0, q.x - BOX[1] + 2.4)) * .6; vz += (max(0, BOX[2] + 2.4 - q.z) - max(0, q.z - BOX[3] + 2.4)) * .6; return atan2(vx, vz);
  }
  // that way, or the nearest thing to it that has a floor and nobody standing on it
  step(a, want, sp, dt) {
    const { q } = a, w = this.life.ways, { ground } = this.G.W; let vx = 0, vz = 0; if (want !== null) { let best = -99, y = want, o_ = 0; for (const o of TURN) { const x = sin(want + o), z = cos(want + o); let s = cos(o) + (o * a.side > 0 ? .12 : 0); for (const [r, k] of AHEAD) { const c = this.cell(q.x + x * r, q.z + z * r, q.y); if (c < 0 || w.W[c] < .28) { s -= k; break; } if (w.K[c] > 3.6) s -= k * .2; } for (const b of this.B) { if (b === q || b === this.H && (this.prey === T || this.it === T)) continue; const dx = b.x - q.x, dz = b.z - q.z, f = dx * x + dz * z; if (f > 0 && f < 1.35 && abs(dz * x - dx * z) < .5 && this.at(this.prey || T) !== b) s -= .9 * (1.5 - f); } if (s > best) { best = s; y = want + o; o_ = o; } } if (abs(o_) > .2) a.side = sign(o_); if (best > -5) { vx = sin(y) * sp; vz = cos(y) * sp; } }
    a.vx = damp(a.vx, vx, 8, dt); a.vz = damp(a.vz, vz, 8, dt); const ok = (x, z) => { const c = this.cell(x, z, q.y); return c >= 0 && w.W[c] > .2; }; let x = q.x + a.vx * dt, z = q.z + a.vz * dt; if (ok(q.x, q.z) && !ok(x, z)) { if (ok(x, q.z)) { z = q.z; a.vz = 0; } else if (ok(q.x, z)) { x = q.x; a.vx = 0; } else { x = q.x; z = q.z; a.vx = a.vz = 0; } }
    q.x = x; q.z = z; const s = hypot(a.vx, a.vz), g = ground.drop(x, q.y + .55, z, 1.4); if (g) q.y = damp(q.y, g.point.y, 16, dt); q.yaw = dampAng(q.yaw, s > .6 ? atan2(a.vx, a.vz) : a.look, s > .6 ? 11 : 7, dt); q.p.speed = s > .15 ? s : 0; q.p.act = s > .3 ? 'idle' : a.act; const f = floor((q.p.phase || 0) / Math.PI); if (f !== a.foot) { a.foot = f; if (s > 1.4) this.G.sound.from?.(q, 4.5, o => o.step(0)); }
  }
  // hers go out in front of her when there's somebody to catch. When somebody's trying to catch her, she looks over her shoulder
  hands(dt) {
    const b = this.G.tamra, P = this.G.player, c = this.me && this.it !== T && this.prey === T && P.pace > 1 ? this.a(this.it) : null, back = c && hypot(c.q.x - P.wp.x, c.q.z - P.wp.z) < 8; if (back) { (this.eyeB ??= P.wp.clone()).set(c.q.x, c.q.y + 1, c.q.z); if (!b.lookAt || b.lookAt === this.eyeB) { b.lookAt = this.eyeB; if (random() < dt) b.face.set('glad'); } } else if (b.lookAt && b.lookAt === this.eyeB) b.lookAt = null; const near = this.me === 2 && this.it === T && !P.ride && P.pace > 1.8 && this.itT > .5 ? this.nearest(P.wp) : null, on = near && hypot(near.q.x - P.wp.x, near.q.z - P.wp.z) < 2.6 ? 1 : 0; this.reachK = damp(this.reachK || 0, on, 9, dt); if (this.reachK > .02 && !b.over) b.over = this.reach ??= Q => { const k = this.reachK; Q.aLx = lerp(Q.aLx, -1.3, k); Q.aRx = lerp(Q.aRx, -1.42, k); Q.aLz = lerp(Q.aLz, -.10, k); Q.aRz = lerp(Q.aRz, .10, k); Q.eL = lerp(Q.eL, .16, k); Q.eR = lerp(Q.eR, .10, k); }; else if (this.reachK < .02) this.bare();
  }
  // something for the drums to do
  get beat() { return this.on && this.me === 2 && !this.ending ? .55 : 0; }

  // ---------------------------------------------------------------- and somebody's mother calls
  pray(a) { const { q } = a; this.let(a); if (this.it === 'bahir') this.it = one(this.A)?.q.n; this.life.early(q); if (this.sayT < 0 && this.G.folk.near(q) < 14) this.say([q.name, 'I have to go to *prayers.* Nobody *move!*', 'glad']); }
  async supper(d0) {
    const { G, life } = this, d = life.doors.halima; this.ending = 1; this.slow(0); this.over = life.days; this.call_ = { x: d.x, z: d.z }; this.bold = null; const near = d0 < 24 && !G.scripted && (!G.chatting || G.street.over || this.mine === G.chatting || G.bird?.light) && !G.street.cur?.walk, z = this.a('zuzu'), hers = this.me === 2 && this.it === T || this.still, home = () => { for (const a of [...this.A]) { this.let(a); life.early(a.q); for (const l of a.q.L.legs) if (l.k === 'walk') l.k2 = 1.65; } };
    const W = this.A.map(a => a.q), by = W.find(q => q.n !== this.it && q.n !== 'zuzu' && q.n !== 'bahir') || W[0], it = hers ? 'Tamra' : this.name(this.it); this.last = this.it; this.still = hers ? 1 : 0; this.day = life.days;
    if (near) { if (z) await this.say(['Halima', 'Zuzu! *Supper!*', 'happy'], ['Zuzu', 'Five more *minutes!*', 'worry'], ['Halima', 'It’s *hot!*', 'sly']); else await wait(1); home(); await this.say([by.name, `*${it}’s* still *It!* Till *tomorrow!*`, 'glad'], hers ? ['Tamra', '…Is that a *rule?*', 'wonder'] : null, hers ? [W.find(q => q !== by)?.name || by.name, 'It’s *the* rule!', 'glad'] : it === 'Karim' ? ['Karim', '…It’s *always* me.', 'worry'] : null); } else home();
    this.ending = 0; this.on = false; this.me = 0; this.bare(); G.visits.save();
  }
  // he's been waiting to do that since he was nine
  old() {
    const { G } = this, j = G.folk.list.jiddo.p, was = j.over; let t = 0; this.old_ = 1; const o = j.over = (P, u, dt) => { was?.(P, u, dt); t += dt; const k = smooth(0, .22, t) * smooth(1.1, .7, t); P.aRx = lerp(P.aRx, -1.45, k); P.aRz = lerp(P.aRz, .15, k); P.eR = lerp(P.eR, .1, k); P.spX += .16 * k; if (t > 1.2 && j.over === o) j.over = was; }; G.sound.pat(.14); G.tamra.face.set('shock');
    this.still = 1; this.news = 1; this.noT = 0; this.day = this.life.days; if (this.me) { this.me = 0; this.bold = null; if (this.it === T) this.it = one(this.A).q.n; } G.visits.save();
  }
}
