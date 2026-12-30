// Passing the time. What people say when you stop, what they say to each other when you don't, and what happens if you
// just sit down next to somebody and stay there for a bit.
import * as THREE from 'three';
import { wait, until, over } from './stage.js';
import { damp, dampAng, clamp, smooth } from './body.js';
import { HOME, HOMES, PLACES, TELLER } from './days.js';
import { read } from './talk.js';
import { STREET, ANY, HAIL, OVER, NOOR, POUR, SMALL, SMALLER, LADDER, HERS, BACK, PASS, DASH, YOU, CALLED, NIGHT, LATE } from './street.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random } = Math, v3 = (x, y, z) => new THREE.Vector3(x, y, z), V = v3(0, 0, 0), V2 = v3(0, 0, 0);
const KID = new Set(['zuzu', 'karim', 'mimi', 'sami', 'bulbul']), split = s => s.split(' ').filter(Boolean);
// Where you can sit when nobody else is. f: how far in front of it you stand first (or behind, if in front is the harbour).
// And where the picture is taken from: eye and look, either in the world, or from the seat: [along the bench, up, out in front]
const B = (e, l, te, tl, fov = 46) => ({ f: .62, eye: e, look: l, tall: [te, tl], fov }), SEATS = {
  tea: { f: .95, fov: 44, goat: i => i < 6 ? { x: -16.05, z: -32.3, yaw: 1.2 } : null, world: i => i > 5 ? [[-12.4, 6.7, -33.0], [-15.2, 5.9, -36.2], [-12.0, 7.0, -32.2], [-15.0, 5.95, -36.0]] : i % 2 ? [[-13.0, 7.0, -26.6], [-17.0, 5.9, -32.4], [-13.4, 7.3, -25.4], [-17.3, 6.1, -31.4]] : [[-12.9, 7.0, -30.4], [-17.2, 5.9, -36.2], [-13.2, 7.3, -29.4], [-17.4, 6.1, -35.4]] },
  cups: { f: -.7, fov: 38, slow: 1, world: i => i < 3 ? [[-24.5, 2.8, -8.3], [-29.5, 1.8, -4.6], [-24.0, 3.1, -8.8], [-29.0, 1.65, -4.8]] : i < 6 ? [[-24.9, 2.8, -11.2], [-27.1, 1.75, -5.6], [-24.95, 3.0, -12.0], [-26.7, 1.6, -6.0]] : [[-26.3, 2.8, -11.9], [-30.0, 1.7, -7.3], [-25.9, 3.05, -12.3], [-29.6, 1.6, -7.7]] },
  ring: { f: .62, fov: 46, world: i => i ? [[-9.0, 6.5, -26.4], [-11.2, 6.4, -31.2], [-9.4, 6.7, -25.6], [-11.1, 6.7, -31.2]] : [[-5.8, 6.5, -30.9], [-10.6, 6.4, -32.8], [-5.2, 6.7, -30.9], [-10.5, 6.7, -32.8]] },
  bench: B([-2.9, 1.75, -2.7], [1.2, .45, 3.6], [-2.0, 2.2, -3.6], [.8, .5, 3.4]), bench2: B([2.9, 1.75, -2.7], [-1.2, .45, 3.6], [2.0, 2.2, -3.6], [-.8, .5, 3.4]),
  ybench: { f: .62, fov: 42, world: () => [[4.6, 8.3, -63.6], [10.2, 7.5, -67.4], [5.4, 8.5, -64.0], [10.0, 7.8, -67.0]] },
  edge: { ...B([-2.5, 1.75, -2.9], [1.4, .35, 4.2], [-1.5, 2.3, -4.0], [.7, .4, 4]), f: -.62 },
  pavilion: { f: .62, fov: 52, world: i => { const k = [0, .55, -.55][i], j = [0, 1.1, -1.1][i]; return [[23.45, 15.0, -103.0], [23.45 + k, 13.7, -97.4], [23.45 - j * .5, 15.2, -103.3], [23.45 + j, 13.7, -97.8]]; } },
  rail: { ...B([-2.2, 1.8, -2.85], [1.4, .6, 5.35], [-1.4, 2.3, -4.0], [.6, .5, 5]), f: 0, flip: i => i > 1, label: 'Lean on the wall' },
};
// Outside the walls there's nobody to sit next to, so the picture goes all the way round you instead, and the day goes by
// a good deal faster. orbit: how far off you are seen from. here: wherever you happen to be standing
export const ROW = [-97.7, 7.66, -44.6], SKY = Math.atan2(-.97, .22), OUT = {
  top: { f: 0, orbit: 5.6, far: 1, here: 1, ok: (x, z, L) => L.at(x, z) > 28.3 },
  sand: { f: 0, orbit: 5.0, far: 1, here: 1, slow_: 1, ok: (x, z, L) => L.normal(x, z, .6, V2).y > .972 && L.trodden(x, z) < .3 && L.at(x, z) > .5 },
  camp: { f: .62, far: 1, fov: 42, world: i => { const r = [-2.1, -.75, 1.0][i], q = (r, u, f) => [-106 + .752 * r + .659 * f, 5.2 + u, -204 - .659 * r + .752 * f]; return [q(...[[4.0, 1.15, 4.7], [4.3, 1.15, 4.75], [5.3, 1.15, 7.2]][i]), q(r * .8 - .2, 1.85, 0), q([-3.6, .2, -.2][i], 1.45, 7.5), q(r * .96, 1.95, 0)]; } },
  hut: { f: .5, r: 1.7, orbit: 4.2, far: 1, label: 'Lie down', view: () => .6 },
  // up the outside stairs of the last house. Two cushions: one each
  roof: { ...B([1.25, 1.72, -2.6], [-.8, .42, 5], [2.35, 2.6, -3.95], [-.85, .9, 5], 48), far: 1 },
  // at the end of the row, with everybody's back to you and the sun in the gap (see trays.js)
  row: { f: 0, r: 1.05, far: 1, fov: 42, wide: 1, quick: 3.2, pri: 2.4, label: 'Sit with them', goat: () => ({ x: -97.2, z: -43.3, yaw: -1.0 }), world: i => { const q = (o, d, u, a, e) => { const b = -1.15 + o, x = ROW[0] - sin(b) * d, z = ROW[2] - cos(b) * d; return [[x, ROW[1] + u, z], [x + sin(a) * 14, ROW[1] + u + e, z + cos(a) * 14]]; }; return [...q(.15, 6.5, 2.4, -1.28, -.5), ...q(.12, 8.5, 2.6, -1.25, .3)]; } },
};
export class Street {
  constructor(G) {
    this.G = G; this.life = G.life; this.n = { ...(G.save.get().town?.said || {}) }; this.cur = null; this.tok = 0; this.sat = null; this.hush_ = 5; this.lookT = 0; this.hailed = {}; this.nods = {}; this.past = {}; this.you = {}; this.rung = { morning: 0, evening: 0 }; this.gT = 3; this.used = {}; this.t = 0; this.day = -1;
    const id = (k, L) => L.map((e, i) => { const [when, src] = e.length === 3 ? [e[1], e[2]] : e, who = e.length === 3 ? e[0] : [], S = new Set(who); for (const l of read(src)) if (l.who && l.who !== 'T' && l.who !== 'Q') S.add(l.who); return { id: k + i, when: split(when), src, who: [...S], r: random() }; });
    this.own = Object.fromEntries(Object.entries(STREET).map(([n, L]) => [n, id(n, L)])); this.any = id('any', ANY); this.small = [id('small', SMALL), id('smaller', SMALLER)]; this.over_ = id('over', OVER); this.hails = Object.fromEntries(Object.entries(HAIL).map(([n, L]) => [n, id('hail' + n, L)]));
    this.seats = []; for (const p in SEATS) PLACES[p].forEach((s, i) => { const [x, z, yaw, act] = s, K = SEATS[p], y = s[4] || 0; this.seats.push({ p, K, i, key: p + i, x, z, yaw, act, y, fx: x + sin(yaw) * K.f, fz: z + cos(yaw) * K.f }); });
    const O = G.W.outside.P, out = (p, act, L) => L.forEach(([x, y, z, yaw], i) => { const K = OUT[p]; this.seats.push({ p, K, i, key: p + i, x, y, z, yaw, act, g: y, fx: x + sin(yaw) * K.f, fz: z + cos(yaw) * K.f }); }); out('camp', 'sitTea', [O.seat0, O.seat1, O.seat2]); out('hut', 'sitLie', [O.hut]); { const [x, y, z, yaw] = G.W.T.roof; out('roof', 'sitTea', [G.W.T.roof]); this.seats.at(-1).g = y - .19; OUT.camp.goat = i => i === 1 && G.camera.aspect > 1 ? { x: -107.23, z: -203.05, yaw: 1.62 } : null; /* half a step out from behind the tent pole */ OUT.roof.goat = () => abs(G.goat.pos.y - y) < 1 ? { x: x - .3, z: z - 1.13, yaw: yaw - .35 } : null; } this.row = { p: 'row', K: OUT.row, i: 0, key: 'row0', act: 'sitKnees', x: ROW[0], y: ROW[1], z: ROW[2], g: ROW[1], fx: ROW[0], fz: ROW[2], yaw: -1.15 }; this.wild = ['top', 'sand'].map(p => ({ p, K: OUT[p], i: 0, key: p, act: 'sitKnees', x: 0, y: 0, z: 0, yaw: 0 }));
    const me = this, P = G.player; G.thing({ stay: 1, get label() { return me.sat ? me.beside_() ? 'Talk to ' + me.beside_().name : 'Stand up' : me.seat_()?.K.label || 'Sit down'; }, get pri() { return me.sat ? 6 : me.seatS?.K.pri ?? (me.seatS?.p === 'sand' ? -1.2 : .2); }, get r() { return me.sat ? 1.05 : me.seat_()?.K.r || 1.05; }, y: 1.5, near: () => { if (me.sat) return P.wp; const s = me.seat_(); return s?.K.wide ? P.wp : s ? V.set(s.fx, s.g ??= me.floor(s), s.fz) : V.set(0, -99, 0); }, when: () => me.sat ? !me.sat.busy : me.free() && !P.seated && !P.swim, go: () => { if (!me.sat) return me.sit(me.seat_()); const q = me.beside_(); q ? me.talk(q) : me.stand(); } });
  }
  state() { return { said: this.n }; }
  floor(s) { const f = this.life.floor(s.fx, s.fz); if (!s.y) s.y = f + (s.act === 'lean' ? 0 : .47); return f; }
  // is this a moment when somebody might say something?
  free() { const { G } = this, C = G.circle; return !G.scripted && !G.in.at && G.mode === 'walk' && !G.player.locked && !G.player.frozen && (G.player.ground === G.W.ground || G.berth?.live && G.player.ground === G.berth.ship?.ground) && !C.view && !C.big?.on && !G.visits.busy; }
  // ---------------------------------------------------------------- when is a good time to say that
  is(t, q) {
    const { G, life } = this, L = G.folk.list; let m; if ((m = /^([hnl])([<>])([\d.]+)$/.exec(t))) { const v = m[1] === 'h' ? life.h : m[1] === 'l' ? G.yard?.n || 1 : G.circle.nights; return m[2] === '<' ? v < +m[3] : v > +m[3]; }
    if ((m = /^(\w*)([@>])(\w+)$/.exec(t))) { const p = m[1] ? L[m[1]] : q, S = p?.L; if (!S || S.place !== m[3] && !(S.place === 'pots' && m[3] === 'tray') || S.in || p.hidden) return false; const going = !S.round && S.legs.length > 0; return m[2] === '>' ? going : !going; }
    if ((m = /^(by|not):(\w+)$/.exec(t))) { const p = L[m[2]], near = !p.hidden && !p.L.in && hypot(p.x - q.x, p.z - q.z) < 9 && abs(p.y - q.y) < 2; return near === (m[1] === 'by'); }
    const h = HOME[q.n] || q.n, H = G.visits.heard[h]; switch (t) { case 'new': return !life.met.has(q.n); case 'met': return life.met.has(q.n); case 'came': return G.circle.hung.includes(h) && G.circle.nights > 0; case 'known': return !!H && Object.keys(H).some(k => k[0] === 'v'); case 'crept': return !!H?.c; case 'freed': return !!life.freed; case 'before': return !life.freed; case 'tagged': return !!G.tag?.old_; case 'untagged': return !G.tag?.old_; case 'it': return !!G.tag?.still; case 'goat': return this.goatNear(); case 'loaf': return !!q.L.loaf; case 'dune': return !!G.trays?.today; case 'shone': return !!G.trays && !G.trays.today && life.days > 1; }
    console.warn('street: when is', t); return false;
  }
  goatNear() { const g = this.G.goat, P = this.G.player; return P.ride === g || g.mode !== 'off' && g.ground === P.ground && hypot(g.pos.x - P.pos.x, g.pos.z - P.pos.z) < 4; }
  fits(e, q) { for (const t of e.when) if (!this.is(t, q)) return false; for (const n of e.who) { if (n === q.n) continue; const p = this.G.folk.list[n]; if (!p || p.hidden || p.L?.in || p.L?.held || hypot(p.x - q.x, p.z - q.z) > 9 || abs(p.y - q.y) > 2.2) return false; } return true; }
  count(e, q) { return (this.n[e.id] || 0) + (e.id.startsWith('any') ? .5 : 0); }
  walking(q) { return q.L?.legs[0]?.k === 'walk'; }
  // the thing they've said least, and of those the one that has most to do with here and now
  pick(q) { const pool = [...this.own[q.n] || [], ...KID.has(q.n) ? [] : this.any].filter(e => this.fits(e, q)); if (pool.every(e => this.n[e.id] > 0)) pool.push(...this.small[KID.has(q.n) ? 1 : 0].filter(() => q.n !== 'bulbul')); if (pool.length > 1 && q.last_) { const i = pool.indexOf(q.last_); if (i >= 0) pool.splice(i, 1); } pool.sort((a, b) => this.count(a) - this.count(b) || b.when.length - a.when.length || a.r - b.r); return pool[0]; }
  // ---------------------------------------------------------------- saying it
  // Noor hasn't got a door you can knock on
  label(q) { return q.n === 'noor' && this.asked_(q) ? 'Ask Noor to the tree' : null; }
  asked_(q) { return !this.life.met.has('noor') && q.L.place === 'garden' && q.saidT > 0; }
  get over() { return !!this.cur?.over; }
  async talk(q) {
    const { G } = this; if (G.scripted) return; if (this.over) this.hush(); if (G.chatting) return; G.greeted = G.time; if (q.n === 'noor' && this.asked_(q)) { this.life.met.add('noor'); const r = await this.run({ id: 'noor', src: NOOR, who: ['noor'] }, q); G.visits.save(); if (r === 'done') G.sound.sparkle(4, 74); return; }
    const e = this.pick(q); if (!e) return; q.last_ = e; this.n[e.id] = (this.n[e.id] || 0) + 1; q.saidT = 1; await this.run(e, q); G.visits.save();
  }
  async run(e, q, o = {}) {
    const { G } = this, L = G.folk.list, my = ++this.tok, up = [...new Set([q, ...e.who.map(n => L[n])])]; if (o.more) up.push(o.more); this.end(); const c = this.cur = { q, up, e, over: !!o.over, more: o.more, t: 0 }; q.glanceT = 0; if (o.over) for (const p of up) p.with = up.length > 1 && !o.more ? up[(up.indexOf(p) + 1) % up.length] : null;
    for (const p of up) if (this.walking(p) && (o.pass || !KID.has(p.n))) { p.L.stroll = 1; if (!o.over) c.walk = p; } if (!o.over && q.p.h > 1.2 && !q.sits && !q.p.over && !q.asleep && !c.walk && this.life.t - (q.heartT ?? -99) > 60) { q.heartT = this.life.t; q.p.heart = 1.1; }
    const r = await G.visits.speak(e.src.replace(/^Q /gm, q.n + ' '), { up, host: q, aside: o.over ? 1 : 0, low: o.pass, out: o.over ? 1 : 0, on: d => this.direct(d) }); if (this.tok === my) this.end(); return r;
  }
  // things people say about what you or the goat have just done
  async aside(lines, o) { const { G } = this; G.bird?.yield(); if (G.scripted || G.chatting && !this.over) return; this.hush(); G.chatting = lines; this.hush_ = max(this.hush_, 9); for (const [who, t, m, x] of lines) { x?.cam?.(); if (await G.say(who, t, m, { ...o, ...(typeof x === 'object' ? x : {}) }) === 'cut') break; await wait(.12); } if (G.chatting === lines) { G.chatting = null; G.tamra.face.set('calm'); } }
  end() { const c = this.cur; this.cur = null; this.G.player.auto = null; if (!c) return; for (const p of c.up) { p.talk = 0; p.with = null; if (p.L) p.L.stroll = 0; } }
  hush() { this.tok++; if (!this.cur) return; this.end(); this.G.visits.hushUp(); }
  async direct([a, b, ...r]) { const { G } = this, T = G.tamra; if (a === 'it') return G.tag.old(); if (a === 'parrot') return G.say('Parrot', [b, ...r].join(' '), 'cross', { aside: this.over }); if (a === 'T') { const secs = +r[0] || 2; if (this.sat) return wait(.4); T.act = b; wait(secs).then(() => { if (T.act === b) T.act = 'idle'; }); return wait(secs * .6); } }
  // ---------------------------------------------------------------- every moment
  tick(dt) {
    const { G, life } = this, P = G.player, L = G.folk.list; this.t += dt; if (this.day !== life.days) { this.day = life.days; this.hailed = {}; this.past = {}; this.you = {}; this.rung = { morning: 0, evening: 0 }; }
    const c = this.cur; if (c) { c.t += dt; if (G.chatting !== G.visits || G.in.at || c.up.some(q => q.hidden && q !== c.more)) { this.hush(); } else { const d = min(...c.up.map(q => q === c.more ? 99 : G.folk.near(q))); if (d > (c.more ? 30 : c.over ? this.sat ? 14 : 10.5 : c.walk ? 9 : 7)) this.hush(); else if (c.walk) this.along(c, d); } this.hush_ = this.sat ? 4.5 + random() * 4 : c.over ? 14 + random() * 8 : 9; }
    if (this.sat) this.sitting(dt);
    if ((this.lookT -= dt) > 0) return; this.lookT = .35; this.gT -= .35; if (!this.free() && !this.sat || G.tag?.me || G.trays?.here) return; if (!G.visits.call && !(P.ride && P.pace > 5) && (this.watch() || this.nod() || this.greet())) return;
    if ((this.hush_ -= .35) > 0 || G.chatting || G.quiet || G.visits.call || P.ride && P.pace > 5) return;
    const e = this.hear(); if (e) { this.n[e.id] = (this.n[e.id] || 0) + 1; this.run(e, L[e.who[0]], { over: 1 }); return; }
    if (this.sat) { if (this.sat.t > 5) { const q = this.beside_(1); if (q) this.talk(q); } return; }
    if (P.pace > 1.2) this.hail();
  }
  // two people, talking. You happen to be walking past
  hear() {
    const { G } = this, L = G.folk.list, e = P => G.folk.near(P), far = this.sat ? 9.5 : 6.2, cam = G.camera; let best = null, bn = 1e9; for (const o of this.over_) { const q = L[o.who[0]], n = this.n[o.id] || 0; if (n > bn || this.t - (this.lastOver?.[o.id] ?? -1e9) < 240 || q.hidden || q.L.in || e(q) > far + 3) continue; const A = o.who.map(k => L[k]); if (A.some(p => p.talk || p.L.held || p.hidden || p.L.in) || min(...A.map(e)) > far || A.some(p => hypot(p.x - q.x, p.z - q.z) > (o.who.length > 1 ? 7.5 : 0))) continue; if (o.who.length > 1 && A.every(p => this.walking(p) && KID.has(p.n))) continue; V.set(q.x, q.y + 1, q.z).project(cam); if (V.z > 1 || abs(V.x) > 1.15 || abs(V.y) > 1.2 || !this.fits(o, q)) continue; if (n < bn || random() < .5) { best = o; bn = n; } }
    return best && bn <= (this.day_n = this.day_n ?? 0) + (this.sat ? 1 : 0) + Math.floor((this.t - (this.lastOver?.[best.id] ?? -1e9)) / 400) ? ((this.lastOver ??= {})[best.id] = this.t, best) : null;
  }
  // a word as you go by
  hail() {
    const { G } = this, L = G.folk.list, P = G.player; for (const n in this.hails) { const q = L[n]; if (this.hailed[n] || q.hidden || q.L.in || q.talk || q.asleep || q.L.held) continue; const d = G.folk.near(q); if (d > 6 || d < 1.4) continue; const dx = q.x - P.wp.x, dz = q.z - P.wp.z; if ((dx * sin(P.yaw) + dz * cos(P.yaw)) / d < .15) continue; const e = this.hails[n].filter(e => this.fits(e, q)).pop(); if (!e) continue; this.hailed[n] = 1; if (random() < .2) continue; this.you[n] = 1; this.hush_ = 8; this.run(e, q, { over: 1 }).then(() => { this.hush_ = 9 + random() * 8; }); q.with = null; return; }
  }
  // ---------------------------------------------------------------- manners
  call(q) { return CALLED[q.n] || q.n[0].toUpperCase() + q.n.slice(1); }
  // a hand on the heart, or if you're small, all of you
  bow(q) { if (q.p.over) return; if (KID.has(q.n) || q.p.h < 1.3) { if (!q.sits && ['idle', 'hop'].includes(q.p.act) && q.p.speed < .3) { const a = q.p.act; q.p.act = 'wave'; wait(1.1).then(() => { if (q.p.act === 'wave') q.p.act = a; }); } } else q.p.heart = 1.25; }
  least(L, k) { let b = null, bn = 1e9; L.forEach((e, i) => { const n = (this.used[k + e.i] || 0) + random() * .6; if (n < bn) { bn = n; b = e; } }); if (b) this.used[k + b.i] = (this.used[k + b.i] || 0) + 1; return b; }
  // everybody greets everybody. Mostly you only see it; if you're close, you hear it too
  greet() {
    const { G, life } = this, L = G.folk.list, t = this.t, h = life.h; let said = null, sd = 7.2; for (const n in L) {
      const a = L[n], S = a.L; if (n === 'camel' || a.hidden || !S || S.in || a.talk || a.asleep || S.held || !this.walking(a)) continue; const fx = sin(a.yaw), fz = cos(a.yaw), da = G.folk.near(a); if (da > 26) continue;
      for (const m in L) { const b = L[m], R = b.L; if (m === n || m === 'camel' || b.hidden || !R || R.in || b.talk || b.asleep || R.held) continue; const dx = b.x - a.x, dz = b.z - a.z, d = hypot(dx, dz); if (d > 2.7 || abs(b.y - a.y) > 1.2 || (dx * fx + dz * fz) / max(d, .1) < .1) continue; if (this.walking(b) && cos(b.yaw - a.yaw) > .75 && d < 1.6 && random() < .8) continue; const key = n < m ? n + m : m + n; if (this.past[key] > t - 110) continue; const near = min(da, G.folk.near(b)), ka = KID.has(n), kb = KID.has(m); if (ka && kb) { this.past[key] = t; continue; }
        if (near < sd && this.gT <= 0 && !G.chatting && !G.quiet) { sd = near; said = [a, b, key]; } else if (near > 7.2 || this.gT > 0) { this.past[key] = t; if (!ka) this.bow(a); if (!kb) this.bow(b); } } }
    if (!said) return false; const [a, b, key] = said; this.past[key] = t; const ka = KID.has(a.n), kb = KID.has(b.n); let A = a, B = b, X; if (ka || kb) { if (kb) { A = b; B = a; } X = this.least(DASH.map((e, i) => ({ i, l: e })), 'dash').l; [A, B] = [B, A]; }
    else { const pr = q => q.L.place === 'mosque', busy = ['knead', 'sweep', 'scrub', 'draw', 'weave', 'polish', 'sitMend', 'tug', 'write', 'wash', 'stir', 'bread', 'spice', 'reach'].includes(b.p.act), fed = ['sitTea', 'eat'].includes(b.p.act), part = h > 4.4 && h < 11 ? 'morning' : h > 17.9 ? 'evening' : null, rung = part && this.rung[part] < LADDER[part].length; if (rung && (this.flip = !this.flip)) { X = LADDER[part][this.rung[part]++]; }
      else { const ok = PASS.map((e, i) => ({ i, w: e[0], l: e.slice(1) })).filter(({ w }) => w === 'busy' ? busy : w === 'fed' || w === 'fed!' ? fed : w === 'pray' ? pr(a) || pr(b) : w === 'prayed' ? !pr(a) && !pr(b) && (h > 12.45 && h < 13.2 || h > 18.3 && h < 18.8 || h > 5.3 && h < 5.9) : w === 'bed' ? h > 21 : !pr(a) && !pr(b) && !(h > 21)), own = ok.filter(e => e.w), e = this.least(own.length && random() < .7 ? own : ok, 'pass'); if (!e) return false; X = e.l; if (e.w === 'fed!') { A = b; B = a; [A, B] = [b, a]; } } }
    const nm = s => s.replace('{A}', this.call(a)).replace('{B}', this.call(b)), src = X.map((s, i) => (i % 2 ? B : A).n + (/[!A-Z]{4}/.test(s) ? ' glad: ' : ' happy: ') + nm(s)).join('\n'); if (!KID.has(A.n)) this.bow(A); if (!KID.has(B.n)) this.bow(B); this.run({ id: 'pass', src, who: [B.n] }, A, { over: 1, pass: 1 }).then(() => { this.gT = 5 + random() * 7; }); return true;
  }
  // and they greet you, whether you've been to tea or not. Once a day each, it's not a parade
  nod() {
    const { G, life } = this, P = G.player.wp, L = G.folk.list, h = life.h; let best = null, bd = 3.8; for (const n in L) { const q = L[n], S = q.L; if (n === 'camel' || !S || q.hidden || S.in || q.talk || q.asleep || S.held || (this.nods[n] || -99) > this.t - 60) continue; const d = G.folk.near(q); if (d > 3.8) continue; const f = ((P.x - q.x) * sin(q.yaw) + (P.z - q.z) * cos(q.yaw)) / max(.1, d); if (f < .1) continue; if (!this.you[n] && d < bd) { bd = d; best = q; } else if (this.you[n]) { this.nods[n] = this.t; this.bow(q); } }
    if (!best || this.gT > 0 || G.chatting || G.quiet || this.sat) return false; const q = best, n = q.n, kid = KID.has(n), home = HOME[n] || n, late = q.L.place === 'cups' && LATE[n], part = late ? null : h > 4.4 && h < 11 ? 'morning' : h > 17.9 && h < 21.5 ? 'evening' : null; this.you[n] = 1; this.nods[n] = this.t; this.bow(q); if (random() < .25) return false; let X; if (part && !kid && this.rung[part] < LADDER[part].length - 1 && random() < .6) { const [s, r] = LADDER[part][this.rung[part]++], hers = HERS[part], k = this.used[part] = (this.used[part] || 0) + 1; X = [r.startsWith('…') || /goodness/.test(r) ? s.replace('{B}', 'Tamra') : r.replace('{A}', 'Tamra'), hers[(k - 1) % hers.length], ...random() < .55 ? [this.least(BACK.map((l, i) => ({ i, l })), 'back').l] : []]; }
    else if (late) X = this.least(LATE[n].map((l, i) => ({ i, l })).filter(({ l }) => !(l[3] > h)), 'late' + n).l.slice(0, 3); else { const ok = YOU.map((e, i) => ({ i, w: split(e[0]), l: e.slice(1) })).filter(({ w }) => w.includes('kid') === kid && w.every(t => t === 'kid' || (t === 'lamp' ? G.circle.hung.includes(home) : this.is(t, q)))), own = ok.filter(e => e.w.some(t => t !== 'kid')), e = this.least(own.length && random() < .6 ? own : ok, 'you'); if (!e) return false; X = e.l; }
    const src = X.map((s, i) => (i % 2 ? 'T glad: ' : n + (kid ? ' glad: ' : ' happy: ')) + s).join('\n'); this.run({ id: 'you', src, who: [] }, q, { over: 1, pass: 1 }).then(() => { this.gT = 6 + random() * 8; }); return true;
  }
  // The watchman, going round. When he says it's all quiet, a window lights up, and it isn't
  watch() {
    const { G, life } = this, L = G.folk.list, q = L.masud, leg = q.L.legs[0]; if (q.L.place !== 'watch' || q.hidden || q.talk || leg?.k !== 'do') { this.stop = 0; return false; } if (this.stop || this.gT > 0 || G.chatting) return false; const d = G.folk.near(q); if (d > 24) return false; this.stop = 1; if (random() < .25) return false;
    const e = this.least(NIGHT.map((e, i) => ({ i, w: split(e[0]), l: e.slice(1) })).filter(e => e.w.every(t => this.is(t, q))), 'night'), who = []; for (const n in HOMES) { const o = life.doors[n]; if (o && hypot(o.x - q.x, o.z - q.z) < 17) for (const k of HOMES[n].who) if (L[k].L?.in === n && L[k].p.h > 1.3) who.push([k, n]); } const w = who[random() * who.length | 0]; if (e.l.length > 1 && !w) return false;
    if (w) wait(2.2).then(() => { life.stirred = { n: w[1], t: this.t + 7 }; }); const src = e.l.map((s, i) => (i % 2 ? w[0] + ' cross' : 'masud calm') + ': ' + s).join('\n'); this.run({ id: 'night', src, who: [] }, q, { over: 1, pass: 1, more: w && L[w[0]] }).then(() => { this.gT = 6 + random() * 6; }); return true;
  }
  // Somebody who is on their way somewhere doesn't stop for you. She falls into step
  along(c, d) {
    const { G } = this, P = G.player, q = c.walk, S = q.L; if (!this.walking(q)) { P.auto = null; S.stroll = 0; return; } const I = G.input; S.stroll = d > 5 ? .02 : d > 3.2 ? .45 : .92; if (P.auto === undefined || c.off || P.ride || P.seated || this.sat) return; if (hypot(I.mx, I.my) > .2) { c.off = 1; P.auto = null; return; }
    const sx = sin(q.yaw), cz = cos(q.yaw), side = c.side ??= (P.pos.x - q.x) * cz - (P.pos.z - q.z) * sx > 0 ? 1 : -1, tx = q.x + cz * side * .95 + sx * .10, tz = q.z - sx * side * .95 + cz * .10, vx = sx * S.v + (tx - P.pos.x) * 1.7, vz = cz * S.v + (tz - P.pos.z) * 1.7, sp = min(3.4, hypot(vx, vz)); P.auto = sp > .25 ? { dir: atan2(vx, vz), sp } : { dir: P.yaw, sp: 0 };
  }
  // ---------------------------------------------------------------- sitting down
  // the nearest place with nobody on it
  seat_() {
    const { G, life } = this, P = G.player.wp; if (this.seatT === G.time) return this.seatS; this.seatT = G.time; if (G.trays?.row(P)) return this.seatS = this.row; let b = null, bd = 1.3; for (const s of this.seats) { if (abs(P.x - s.fx) > 3 || abs(P.z - s.fz) > 3) continue; const d = hypot(P.x - s.fx, P.z - s.fz); if (d > bd || life.taken.has(s.key)) continue; if (abs(P.y - (s.g ??= this.floor(s))) > 1.2) continue; let full = false; const L = G.folk.list; for (const n in L) { const q = L[n]; if (!q.hidden && !q.L?.in && hypot(q.x - s.x, q.z - s.z) < .45 && abs(q.y - s.y) < 1) { full = true; break; } } if (full) continue; bd = d; b = s; } if (!b) b = this.here_(P); return this.seatS = b;
  }
  // the middle of nowhere is a place to sit too, once you've stood in it for a moment
  here_(P) {
    const { G } = this, L = G.W.land, p = G.player, y = L.at(P.x, P.z); if (!p.grounded || p.sled || abs(P.y - y) > .12) return null; for (const s of this.wild) { if (!s.K.ok(P.x, P.z, L) || s.K.slow_ && (p.idle < 2.2 || this.near_(P))) continue; s.x = s.fx = P.x; s.z = s.fz = P.z; s.y = s.g = y; s.yaw = this.view(s); return s; } return null;
  }
  // not on the doorstep of anything, though: there'll be something better to do there
  near_(P) { const O = this.G.W.outside.P, T = this.G.W.T; return [[O.camp, 10], [O.well, 6], [O.pan, 7], [O.ship, 10], [T.sheets, 5]].some(([q, r]) => hypot(P.x - q[0], P.z - q[2]) < r); }
  // what there is to look at, at this time of day: the sun, if it's up to something. Otherwise home, or else the sea
  view(s) { const h = this.life.h; return s.K.view ? s.K.view() : h > 15.8 && h < 20.2 ? SKY : h > 4.6 && h < 7.6 ? atan2(.97, .22) : s.z > -14 ? 0 : atan2(-s.x, -52 - s.z); }
  // whoever is next to you, if they're awake
  beside_(fresh) {
    const { G } = this, s = this.sat?.s; if (!s || s.K.far || G.chatting && !this.over) return null; let b = null, bd = 2.9; const L = G.folk.list; for (const n in L) { const q = L[n]; if (n === 'camel' || q.hidden || q.L.in || q.L.held || q.asleep && n !== 'idris' || this.walking(q) || abs(q.y - s.y) > 1.4) continue; const d = hypot(q.x - s.x, q.z - s.z) + (fresh ? (this.sat.with[n] || 0) * 2 : 0); if (d < bd) { const e = this.pick(q); if (!e || fresh && (this.n[e.id] || 0) > 0 && this.sat.with[n]) continue; bd = d; b = q; } } if (b && fresh) this.sat.with[b.n] = (this.sat.with[b.n] || 0) + 1; return b;
  }
  pose(s) { return s.act === 'sitTea' ? this.sat?.tea ? 'sitTea' : 'sit' : s.act === 'stool' ? this.sat?.tea ? 'stool' : 'sitEdge' : s.act; }
  async sit(s) {
    const { G, life } = this; if (!s || this.sat || !this.free()) return; const { player: P, tamra: T, goat, sound } = G; if (this.over && hypot(this.cur.q.x - s.x, this.cur.q.z - s.z) > 4) this.hush(); G.visits.endCall(); if (P.ride) { G.dismount(); await wait(.1); } const c = G.camera, me = this.sat = { s, t: 0, with: {}, busy: 1, p: c.position.clone(), q: v3(0, 0, -1).applyQuaternion(c.quaternion).multiplyScalar(6).add(c.position), fov: c.fov, k: 0 }, live = () => this.sat === me; this.lx = this.ly = 0; life.taken.set(s.key, 'tamra'); P.frozen = true; P.auto = null; G.input.carry(0, true); G.noStand = true; G.cam.free(); await G.visits.glide(s.fx, s.fz, s.K.quick || 1.9); if (!live()) return; P.vel.set(0, 0, 0); P.seated = true; T.lookAt = null;
    const a = P.pos.clone(), y0 = P.yaw; let sat = 0; await over(.55, k => { if (!live()) return; P.yaw = dampAng(P.yaw, s.yaw, 12, 1 / 40); const e = smooth(.25, 1, k); P.pos.set(a.x + (s.x - a.x) * e, a.y + (s.y - a.y) * e + (s.K.f < 0 ? 0 : sin(e * PI) * .03), a.z + (s.z - a.z) * e); if (!sat && k > .2) { sat = 1; T.edge = /Edge/.test(s.act) ? life.edge(s) : 0; T.act = this.pose(s); } }); if (!live()) return; P.pos.set(s.x, s.y, s.z); P.yaw = s.yaw; me.busy = 0; this.hush_ = min(this.hush_, 3.2);
    if (goat.mode !== 'off') { const g = this.beside(s); g ? goat.goTo(g.x, g.z, 'lie', g.yaw) : goat.stay('sit', goat.yaw); } if (s.p === 'tea' || s.p === 'cups') this.brew(me); if (s.p === 'camp') G.wander.tea(me); if (s.p === 'roof') G.wander.roof(me); if (s.p === 'top') G.wander.sat(me); if (s.p === 'row') G.trays.sat(me);
  }
  // room for a goat, near your feet and out of everybody's way
  beside(s) {
    const own = s.K.goat?.(s.i); if (own) return own; const W = this.G.W, L = this.G.folk.list, sx = sin(s.yaw), cz = cos(s.yaw), back = s.K.f < 0 ? -1 : 1; let best = null, bs = 1e9; this.frame(s, this.G.camera.aspect < 1, V, V2); const vx = V2.x - V.x, vz = V2.z - V.z, vl = vx * vx + vz * vz, hx = s.x - V.x, hz = s.z - V.z, hl = hx * hx + hz * hz; for (const o of [1.15, -1.15, 1.6, -1.6, .8, -.8]) for (const f of [.75, 1.1, 1.5]) { const x = s.x + sx * f * back + cz * o, z = s.z + cz * f * back - sx * o, h = W.ground.drop(x, s.g + 1.0, z, 1.6); if (!h || abs(h.point.y - s.g) > .12) continue; let bad = abs(f - .9) + abs(abs(o) - 1.2); { const px = x - V.x, pz = z - V.z, a = clamp((px * vx + pz * vz) / vl), b = (px * hx + pz * hz) / hl; if (a < .62) bad += 3 * smooth(1.3, .3, hypot(px - vx * a, pz - vz * a)); if (b < 1.05) bad += 4 * smooth(1.0, .3, hypot(px - hx * min(1, b), pz - hz * min(1, b))); if (hypot(px, pz) < 2) bad += 4; } for (const k of [-.45, .45]) { const u = W.ground.drop(x + cz * k, s.g + 1.0, z - sx * k, 1.6); if (!u || abs(u.point.y - s.g) > .15) bad += 5; } for (const n in L) { const q = L[n]; if (!q.hidden && !q.L?.in && hypot(q.x - x, q.z - z) < 1.0) bad += 3; } if (bad < bs) { bs = bad; best = { x, z, yaw: s.yaw + (o > 0 ? -.9 : .9) }; } } return bs < 4 ? best : null;
  }
  stand() {
    const { G, life } = this, me = this.sat; if (!me || me.busy) return; const s = me.s, { player: P, tamra: T, goat } = G; if (this.cur) this.hush(); this.sat = null; life.taken.delete(s.key); life.rate = 1; life.easy = 0; G.noStand = false; P.seated = false; T.act = 'idle'; T.edge = 0; T.lookAt = null; T.face.set('calm'); life.cup(T, false); const C = G.cam, c = G.camera.position; C.free(); C.yaw = atan2(P.wp.x - c.x, P.wp.z - c.z); C.pitch = .16; C.lift = 0; C.snap = 1; const a = P.pos.clone(); P.vel.set(0, 0, 0); if (s.K.f) over(.26, k => { P.pos.set(a.x + (s.fx - a.x) * k, a.y + (s.g + .02 - a.y) * k, a.z + (s.fz - a.z) * k); }).then(() => { P.frozen = false; P.grounded = true; }); else P.frozen = false; goat.follow(); this.hush_ = 6; if (s.K.far && me.t > 3.2 && !G.trays?.here) life.set(life.h, life.days);                    // by now they're all somewhere else
  }
  // somebody at the same table
  company(s) { const L = this.G.folk.list; for (const n in L) { const q = L[n]; if (q.sits && !q.hidden && !q.L?.in && hypot(q.x - s.x, q.z - s.z) < 2.1) return true; } return false; }
  // The town goes on round you, and the light goes on round the town. Rather faster than usual, if you're comfortable
  sitting(dt) {
    const { G, life } = this, me = this.sat, P = G.player, T = G.tamra, I = G.input, s = me.s; if (G.in.at) { this.sat = null; return; } me.t += dt; if (!me.busy) { P.pos.y = s.y; if (hypot(I.mx, I.my) > .45) { if ((me.push = (me.push || 0) + dt) > .12) return this.stand(); } else me.push = 0; }
    const h = life.h, story = h > 18.55 && h < 19.75, talk = G.chatting ? .15 : 1, want = G.trays?.here ? G.trays.sun ? .5 : .8 : s.K.far ? 1 + 5.5 * smooth(3, 9, me.t) * (G.chatting ? .5 : 1) : story || s.K.slow && this.company(s) ? 1 : 1 + 2.6 * smooth(12, 30, me.t) * talk; life.easy = +!s.K.far; life.rate = damp(life.rate, want, .8, dt); if (story && !me.told && !s.K.far && h > 19.2 && !G.chatting && G.circle.last !== life.days) { me.told = 1; const near = hypot(s.x - TELLER[0], s.z - TELLER[1]) < 45; if (near) G.visits.speak('T calm: It’s nearly *story* time.', { all: 1 }); }
    const c = this.cur; if (c) { const q = G.visits.who_ && c.up.includes(G.visits.who_) ? G.visits.who_ : c.q; T.lookAt = (me.eye ??= v3(0, 0, 0)).set(q.x, q.y + q.p.h * (q.sits ? .6 : .9), q.z); } else T.lookAt = null; if (T.act !== this.pose(s) && !me.busy && T.act !== 'wave') T.act = this.pose(s);
  }
  frame(s, tall, E, T) { const { K, x, y, z, yaw } = s, sx = sin(yaw), cz = cos(yaw); if (K.orbit) { const a = this.sat?.a ?? this.view(s), u = this.sat ? this.ly || 0 : 0, d = K.orbit * (tall ? 1.32 : 1) * (1 - .22 * max(0, -u)), o = tall ? .25 : .95; E.set(x - sin(a) * d + cos(a) * o, y + 1.35 + u * 3.6, z - cos(a) * d - sin(a) * o); E.y = max(E.y, this.G.W.land.at(E.x, E.z) + .5); T.set(x + sin(a) * 14 + cos(a) * o, y + (tall ? 1.9 : 1.75) - u * 5, z + cos(a) * 14 - sin(a) * o); return; } if (K.world) { const w = K.world(s.i); E.set(...w[tall ? 2 : 0]); T.set(...w[tall ? 3 : 1]); return; } const m = K.flip?.(s.i) ? -1 : 1, at = (o, [r, u, f]) => o.set(x + cz * r * m + sx * f, y + u, z - sx * r * m + cz * f), [e, l] = tall && m > 0 ? K.tall : [K.eye, K.look]; at(E, e); at(T, l); }
  // from wherever the picture was to where it's best, without hurrying. You can still look about
  camera(dt, cam) {
    const v = this.sat, C = this.G.cam, I = this.G.input, tall = cam.aspect < 1; v.k += dt; if (v.s.K.orbit) { v.a ??= this.view(v.s); if (v.k > 1) v.a -= I.lx; this.ly = clamp((this.ly || 0) + I.ly * .8, -.55, .8); if (!v.busy && v.s.K.here) { const P = this.G.player, d = atan2(sin(v.a - P.yaw), cos(v.a - P.yaw)); if (abs(d) > .95) v.turn = 1; if (v.turn) { P.yaw = v.s.yaw = dampAng(P.yaw, v.a, 2.6, dt); if (abs(d) < .12) v.turn = 0; } } this.frame(v.s, tall, V, V2); const k = smooth(0, 2.3, v.k), f = (tall ? 62 : 52); C.P.copy(v.p).lerp(V, k); C.T.copy(v.q).lerp(V2, k); C.snap = 1; C.apply(dt, v.fov / (tall ? 1 + (1 - cam.aspect) * .42 : 1) * (1 - k) + f / (tall ? 1 + (1 - cam.aspect) * .42 : 1) * k); return; } this.lx = clamp(damp((this.lx || 0) - I.lx * 1.1, 0, .2, dt), -1.1, 1.1); this.ly = clamp(damp((this.ly || 0) + I.ly * 1.1, 0, .2, dt), -.25, .6); this.frame(v.s, tall, V, V2); const g = this.lx + sin(this.t * .06) * .035, ex = V.x - V2.x, ez = V.z - V2.z; V.x = V2.x + ex * cos(g) + ez * sin(g); V.z = V2.z + ez * cos(g) - ex * sin(g); V.y += this.ly * 3.2; const k = smooth(0, 2.3, v.k), f = v.s.K.fov + (tall ? 12 : 0); C.P.copy(v.p).lerp(V, k); C.T.copy(v.q).lerp(V2, k); C.snap = 1; C.apply(dt, v.fov / (tall ? 1 + (1 - cam.aspect) * .42 : 1) * (1 - k) + f * k);
  }
  // at a low table he comes round to whichever side of you nobody's sitting
  elbow(s) { const L = this.G.folk.list; let b = null, bd = -1; for (const o of [1, -1, .85, -.85]) for (const f of [0, -.3, .25]) { const x = s.x + sin(s.yaw) * f + cos(s.yaw) * o, z = s.z + cos(s.yaw) * f - sin(s.yaw) * o; let d = 3; for (const n in L) { const q = L[n]; if (n !== 'yunus' && !q.hidden && !q.L?.in) d = min(d, hypot(q.x - x, q.z - z)); } for (const e of this.seats) if (e !== s && e.p === 'cups') d = min(d, hypot(e.x - x, e.z - z) + .25); if (d > bd + .1) { bd = d; b = [x, z]; } } return b; }
  // you didn't ask. You sat down, which is asking
  async brew(me) {
    const { G, life } = this, q = G.folk.list.yunus, s = me.s, live = () => this.sat === me, low = s.p === 'cups'; await until(() => !live() || q.L.place === (low ? 'pots' : 'serve') && !q.L.in && !q.talk && !q.hidden && me.t > 1.2); if (!live()) return; const S = q.L, [bx, bz] = low ? this.elbow(s) : [s.x + sin(s.yaw) * 1.25 + cos(s.yaw) * .35, s.z + cos(s.yaw) * 1.25 - sin(s.yaw) * .35], ok = life.errand(q, bx, bz, low ? atan2(s.x + sin(s.yaw) * .5 - bx, s.z + cos(s.yaw) * .5 - bz) : s.yaw + PI, 'pour', 3.0, () => { me.pour = 1; }); if (!ok) return; await until(() => !live() || me.pour); if (!live()) return; await wait(.5); G.visits.noise('pour'); if (this.over) this.hush(); wait(1.5).then(() => { if (!live()) return; me.tea = 1; G.tamra.act = this.pose(s); life.cup(G.tamra, true); G.visits.noise('clink'); }); if (G.chatting) return; const L = this.pours ??= POUR.map(([when, src], i) => ({ id: 'pour' + i, when: split(when), src, who: ['yunus'] })), e = L.filter(e => this.fits(e, q)).sort((a, b) => this.count(a) - this.count(b))[0]; this.n[e.id] = (this.n[e.id] || 0) + 1; await this.run(e, q);
  }
}
