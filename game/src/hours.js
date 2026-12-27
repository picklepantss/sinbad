// What it sounds like, all day. The cockerel, the bread being slapped about, everybody talking to everybody, the hush when it's
// time to pray, the heat, the swifts, the crickets, and somebody up late with an oud. All of it comes from somewhere, and the
// people making it are really there
import { Doves } from './doves.js';
import { HOMES } from './days.js';
import { damp, clamp, smooth } from './body.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random, floor } = Math, TAU = PI * 2, pick = L => L[floor(random() * L.length)];
// what a pair of hands sounds like. When it goes (in the same time as the arms), what, how far it carries
const WORK = {
  knead: [t => t * 4.2 / TAU + .75, s => s.pat(.10), 6], bread: [t => t * .7, s => s.pat(.09), 6], sweep: [t => t * 2.3 / PI, s => s.broom(.05), 6], scrub: [t => t * 5.2 / TAU, s => s.scrub(.04), 5], polish: [t => t * 7 / TAU / 2, s => s.scrub(.018), 4],
  wash: [t => t * 1.5 / TAU, s => s.noise('bandpass', 1900, 700, .22, .05, 1), 6], draw: [t => t * 2.5 / TAU, s => s.creak(.5, .035, 240), 6], stir: [t => t * 2.6 / TAU / 2, s => s.tink(.012), 5], weave: [t => t * 2.2 / PI, s => s.clack(.05), 6], chess: [(t, p) => t * .13 + (p.seed || 0) + .57, s => s.tok(.06), 7],
  write: [t => t * 1.3, s => s.noise('highpass', 3600, 2600, .10, .008, 1), 3], tug: [t => t * 5 / TAU, s => s.creak(.4, .04, 150), 6], knock: [t => t * 13 / TAU, s => s.knock(.42), 12], sitTea: [(t, p) => t * .11 + (p.seed || p.h * 7) % 1, s => s.clink(.010), 6],
};
const TREES = [[-11.5, 9.6, -32], [-1.4, 9, -20], [17.5, 10, -34], [22.4, 10, -35], [6.3, 10, -58], [-10.3, 15, -98], [9.7, 15, -98], [-20, 6, -7], [2, 6, -5.5], [22, 6, -6]], KHAN = { x: 2.6, y: 6.2, z: -13.4 }, DOME = { x: 6, y: 17, z: -45 }, YARD = { x: 7, y: 7, z: -73.5 }, STARPOOL = { x: 2, y: 5.6, z: -32 }, PALACE = { x: 3, y: 13, z: -96 };
export class Hours {
  constructor(G) { this.G = G; this.life = G.life; this.T = {}; this.pairs = []; this.doves = new Doves(G); this.crowd = 0; this.water = 0; this.hush = 0; this.rest = 60; this.on = 1; this.beat = new Map(); this.t = 0; }
  // every so often, and not all at once
  every(k, a, b, dt) { const t = this.T[k] ??= random() * b; if ((this.T[k] = t - dt) > 0) return false; this.T[k] = a + random() * (b - a); return true; }
  near(L, p, r) { return L.filter(o => hypot((o.x ?? o[0]) - p.x, (o.z ?? o[2]) - p.z) < r); }
  tick(dt) {
    const { G, life } = this, { sound, W } = G, h = life.h, cam = G.camera, e = cam.position, m = cam.matrixWorld.elements; this.t += dt; sound.ear = { x: e.x, y: e.y, z: e.z, rx: m[0], rz: m[2] };
    // it goes quiet, and then the doves go up, and then you see everybody walking the same way
    life.praying = h > 11.95 && h < 12.7 || h > 18.02 && h < 18.8 ? 1 : 0; G.hush = this.hush = damp(this.hush, life.praying || h > 5.2 && h < 5.75 ? 1 : 0, .7, dt); this.doves.tick(dt); this.gossip(dt); if (!sound.on) return; this.score(dt, h);
    const N = []; let c = 0; for (const n in G.folk.list) { const q = G.folk.list[n]; if (q.hidden || q.L?.in || n === 'camel') continue; const d = hypot(q.x - e.x, q.z - e.z); if (d < 26 && !q.asleep) { c += 1 / (1 + d * d / 40); if (d < 15) N.push(q); } } this.crowd = damp(this.crowd, min(.045, c * .011) * (1 - .8 * this.hush), .8, dt); this.water = .05 * max(clamp(1 - hypot(e.x - 2, e.z + 32) / 10) ** 1.5, clamp(1 - hypot(e.x - 3, e.z + 96) / 14) ** 1.5 * .8);
    this.hands(N); const S = (p, k, f, w) => sound.from(p, k, f, w), around = (r, y = 0) => { const a = random() * TAU; return { x: e.x + sin(a) * r, y: e.y + y, z: e.z + cos(a) * r }; }, quay = e.z > -16;
    // morning
    if (h > 4.55 && h < 7.6 && this.every('crow', h < 6 ? 9 : 16, h < 6 ? 22 : 44, dt)) S(YARD, 46, s => s.crow(.20)); else if (h > 15.1 && h < 15.5 && this.wrong !== life.days) { this.wrong = life.days; S(YARD, 46, s => s.crow(.20)); }
    const sing = h < 4.8 || h > 18.9 ? 0 : h < 8.4 ? smooth(4.8, 5.6, h) : h < 10 ? .55 : h < 16.6 ? .22 : .7; if (sing && this.every('bird', 1.1 / sing, 4.2 / sing, dt)) { const L = this.near(TREES, e, 34), t = pick(L.length ? L : TREES), kind = random() < .4 ? 1 : 0; S({ x: t[0], y: t[1], z: t[2] }, 13, s => s.chirp(kind, .05)); }
    if (h > 5.6 && h < 18.2 && this.every('coo', 5, 15, dt)) { const p = random() < .5 ? DOME : pick([[-16, 11, -41], [23, 9, -48], [-2, 13, -62], [8, 18, -104]].map(([x, y, z]) => ({ x, y, z }))); S(p, 20, s => s.coo(.07, .94 + random() * .14)); }
    if (h > 5.4 && h < 18.6 && this.every('gull', quay ? 6 : 13, quay ? 15 : 30, dt)) S({ x: random() * 40 - 15, y: 12, z: 10 + random() * 14 }, 30, s => s.gull());
    // the middle of the day, when even the shade's too hot
    const hot = smooth(12.5, 13.1, h) * smooth(15.9, 15, h); if (hot > .05 && this.every('heat', 3.2, 7, dt)) { const L = this.near(TREES, e, 40), t = pick(L.length ? L : TREES); S({ x: t[0], y: t[1], z: t[2] }, 17, s => s.cicada(4 + random() * 3, .030 * hot)); }
    // supper
    if (h > 16.9 && h < 18.85 && this.every('swift', 2.6, 8, dt)) S(around(16 + random() * 14, 16), 26, s => s.swift(.030));
    // dark
    const dark = h > 18.7 ? smooth(18.7, 19.6, h) : h < 4.9 ? smooth(4.9, 4.3, h) : 0; if (dark > .05) {
      if (this.every('cricket', 1.8, 4.6, dt)) S(around(7 + random() * 8, -1), 9, s => s.crickets(1.1 + random() * 1.4, .022 * dark));
      if (this.every('frog', 4, 13, dt)) S(hypot(e.x - 2, e.z + 32) < hypot(e.x - 3, e.z + 96) ? STARPOOL : PALACE, 10, s => s.frog(.055)); if ((h > 21 || h < 4.5) && this.every('owl', 18, 46, dt)) S({ x: 12, y: 21, z: -41 }, 30, s => s.owl(.06)); if (this.every('cat', 30, 80, dt)) S(around(14, 5), 12, s => s.meow());
      if ((h > 20.4 || h < .6) && !G.circle.view && this.every('oud', 9, 20, dt)) S(KHAN, 26, s => { this.T.oud += s.wander(.30); });
    }
    if (quay && this.every('rope', 5, 13, dt)) S({ x: pick([10, 13.2, 24, -14]), y: 1.2, z: 5 + random() * 6 }, 12, s => random() < .7 ? s.rope(.07) : s.knock(.10)); const camel = G.folk.list.camel; if (camel && !camel.hidden && this.every('camel', 16, 48, dt)) S({ x: camel.x, y: 2.4, z: camel.z }, 9, s => s.groan(.07));
    // what goes on behind doors
    if (this.every('door', 1.6, 4.4, dt)) this.behind(e, S, h);
  }
  hands(N) { const { sound } = this.G; for (const q of N) { const w = WORK[q.p.act]; if (!w || q.p.speed > .3 || q.talk && q.p.act !== 'bread') continue; const k = floor(w[0](q.p.t, q.p)), was = this.beat.get(q); if (was !== k) { this.beat.set(q, k); if (was !== undefined && abs(k - was) < 3) sound.from({ x: q.x, y: q.y + 1, z: q.z }, w[2], w[1]); } } }
  behind(e, S, h) {
    const { life, G } = this, L = G.folk.list; for (const n in HOMES) { const d = life.doors[n]; if (!d || hypot(d.x - e.x, d.z - e.z) > 9) continue; const up = [], bed = []; for (const k of HOMES[n].who) { const q = L[k]; if (q?.L?.in !== n) continue; (q.asleep || q.L.mode === 'sleep' || q.L.place === 'bed' ? bed : up).push(k); } const p = { x: d.x, y: d.y + 1.2, z: d.z };
      if (up.length && random() < .7) { S(p, 4.5, s => up.length > 1 || random() < .3 ? s.murmur(G.PITCH?.[L[pick(up)].name] || 1, 5 + floor(random() * 8), .16) : pick([() => s.tink(.05), () => s.clack(.05), () => s.scrub(.05)])(), 1); return; } if (bed.length) { const q = L[pick(bed)]; S(p, 4, s => s.snore(q.p.h < 1.3 ? 1.6 : 1, .22), 1); return; } }
  }
  // Everybody's always talking to somebody. You can't hear what about, but you can see it's a good one
  gossip(dt) {
    const { G } = this, { sound } = G, P = this.pairs, L = G.folk.list, e = G.camera.position; const ok = q => q.L?.place !== 'teller' && !(G.circle.view && q.L?.place === 'circle') && !q.hidden && !q.L?.in && !q.talk && !q.asleep && !q.L?.held && q.p.speed < .3 && q.p.act !== 'doze';
    for (let i = P.length - 1; i >= 0; i--) { const o = P[i], [a, b] = o.L; o.t -= dt; if (o.t < 0 || !ok(a) || !ok(b) || a.with !== b || b.with !== a) { for (const [q, r] of [[a, b], [b, a]]) { q.mur = 0; if (q.with === r && !q.talk) q.with = null; } P.splice(i, 1); this.T['p' + a.n] = this.T['p' + b.n] = this.t + 5 + random() * 14; continue; }
      if ((o.next -= dt) < 0) { const q = o.L[o.k = 1 - o.k], n = 4 + floor(random() * 11); q.mur = n * .125; o.next = q.mur + .25 + random() * .9; if (random() < .16) { const r = o.L[1 - o.k]; if (['idle', 'folded', 'hips', 'stand'].includes(r.p.act)) r.p.heart = .8; } if (!G.chatting || G.street?.over) sound.from({ x: q.x, y: q.y + 1.3, z: q.z }, 5.5, s => s.murmur(G.PITCH?.[q.name] || 1, n, G.chatting ? .035 : .075)); } }
    for (const n in L) if (L[n].mur > 0) L[n].mur -= dt; if (!this.every('pair', .3, .9, dt) || P.length > 6 || this.hush > .6) return;
    const C = []; for (const n in L) { const q = L[n]; if (n === 'camel' || !ok(q) || q.with || (this.T['p' + n] || 0) > this.t || hypot(q.x - e.x, q.z - e.z) > 34) continue; C.push(q); } if (C.length < 2) return; const a = pick(C); let b = null, d = 3.1; for (const q of C) if (q !== a) { const s = hypot(q.x - a.x, q.z - a.z) + abs(q.y - a.y); if (s < d) { d = s; b = q; } } if (!b) return; a.with = b; b.with = a; P.push({ L: [a, b], k: 0, t: 6 + random() * 12, next: .2 });
  }
  // The tune comes and goes, like the crowd. Early on it's slow; it stops for prayers and doesn't come out in the heat
  piece(h) { return this.life.praying || h < 5.8 || h > 22.3 || h > 12.7 && h < 14.8 ? null : h < 7.4 || h > 18.8 ? 'home' : 'town'; }
  score(dt, h) { const { G } = this; if (G.in.at || G.circle.view || G.circle.big?.on || G.scripted || G.visits.busy) return; if ((this.rest -= dt) < 0) { this.on = 1 - this.on; this.rest = this.on ? 75 + random() * 35 : 30 + random() * 22; } const p = this.on || G.sound.dk > .3 && h > 7.4 ? this.piece(h) : null; if (G.sound.piece !== p) G.sound.play(p); }
}
