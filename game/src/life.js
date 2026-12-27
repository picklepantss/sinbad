// A town that would go on without you. Forty-two people get up, go to work, go to the mosque, eat, quarrel, nap, drink
// tea and go home, and each of them is somewhere at any moment whether you are looking or not.
//   life.h     what time it is            life.days   how many mornings there have been
//   q.L        somebody's day: what they are doing, where they are headed, whose house they are in
import * as THREE from 'three';
import { GLTFLoader } from '../lib/addons.js';
import { Ways, along } from './ways.js';
import { HOMES, HOME, PLACES, ROUNDS, DAYS, PACE, FREE, DUNE, DUNEFREE, VISITS } from './days.js';
import { damp, dampAng, clamp, smooth } from './body.js';
import { lamps } from './paint.js';
import { bytes } from './world.js';
import { Lights } from './lights.js';
import { Line } from './line.js';
const { sin, cos, PI, hypot, atan2, random, max, min, abs, floor, ceil } = Math, V = new THREE.Vector3(), O = {}, O2 = {}, v3 = (x, y, z) => new THREE.Vector3(x, y, z);
export const NEW = { bahir: 'Sultan', latif: 'Latif', jabir: 'Jabir', siraj: 'Siraj', masud: 'Masud', huda: 'Huda', dunya: 'Dunya', yasin: 'Sheikh Yasin', safiya: 'Safiya', jiddo: 'Jiddo', ghali: 'Ghali', hanan: 'Hanan', shukri: 'Shukri', nasrin: 'Nasrin', sabir: 'Sabir', anis: 'Anis', nawal: 'Nawal', bulbul: 'Bulbul' };
// how far in front of a seat you stand before you sit down on it
const FRONT = { sitEdge: .62, readEdge: .62, stool: .55, squat: .6, sitTea: 1.3, tell: .62 };
// the lamplighter's walk: he is under each lamp at the moment it comes on (see lampWay in paint.js)
const WICK = { wickR: [[17.6, 1.6, -73.8], [18.0, 3.4, -64], [18.17, -5, -56], [18.42, -5.4, -44.6], [18.66, -5, -27.4], [18.87, -4.4, -10.6], [19.66, 31, -6.2]], wickL: [[18.87, -5.4, -10.4], [19.42, -31, -5.8]] };
WICK.dawn = [...WICK.wickR.slice(0, 5), ...WICK.wickL];
const AMEN = h => h < 9 ? 5.95 : h < 15 ? 12.66 : 18.74;                                      // nobody walks out before it's over
const DAWN = -12.34;                                                         // and in the morning he goes round again and puts them out
export class Life {
  constructor(G) { this.G = G; this.on = false; this.h = 5.6; this.days = 1; this.rate = 1; this.t = 0; this.met = new Set(); this.taken = new Map(); this.budget = 0; this.pairT = 0; this.glow = new Float32Array(32); }
  get abs() { return this.days * 24 + this.h; }
  // seconds to the hour. The night is shorter: most people spend it asleep
  secs(h = this.h) { return h >= 22 || h < 4.4 ? 26 : h > 17.2 && h < 19.6 ? 76 : 50; }           // nobody hurries a sunset
  fetch() {
    return this.got ??= (async () => { const J = async n => { const r = await fetch('./assets/' + n); if (!r.ok) throw new Error(n + ' ' + r.status); return r.json(); }, [m, w] = await Promise.all([J('neighbours.model.json'), J('ways.json')]); this.G.make.more(await new GLTFLoader().parseAsync(await bytes(m.gz), '')); this.ways = new Ways(w, await bytes(w.gz)); })().catch(e => { this.got = null; throw e; });
  }
  // still: the clock waits. night: a night out of the story, with its own sky, and everybody it needs already where it wants them
  async start(h = 5.6, day = this.days, o = {}) {
    await this.fetch(); const { G } = this, { W, folk } = G, L = folk.list;
    if (!this.cast) {
      this.cast = 1; for (const n in NEW) { const q = folk.at(n, [0, 1.2, 0], 'idle', 0, { r: 2.4, met: true }); q.name = NEW[n]; } this.props(); W.palace.k = W.palace.wk = 0;
      this.doors = Object.fromEntries(Object.entries(HOMES).map(([n, o]) => [n, o.d === undefined ? null : W.doors.list[o.d]])); this.doors.mosque = { x: 6.2, y: 5.2, z: -39.55, yaw: 0, w: 1.4, fake: 'curtain' }; this.doors.palace = { x: 4.39, y: 13.1, z: -107.5, yaw: 0, w: 1.3, fake: 'wicket' }; this.byDoor = new Map(Object.entries(this.doors).map(([n, d]) => [d, n])); this.byDoor.set(W.doors.list[15], 'sabir');
      for (const n in L) if (n !== 'camel') { const q = L[n]; q.met = q.met || !o.shy; q.yard ??= q.inner; q.inner = 0; q.desk ??= { x: q.x, z: q.z, y: q.y, yaw: q.yaw, act: q.base }; q.L = { n, legs: [], in: null, k: 0, v: 0, off: .2, side: .22 + .22 * random(), dodge: 0, pace: (PACE[n] || 1.25) * (.95 + .1 * random()), jit: (random() - .5) * .16, seat: null, place: '' }; }
      L.ghali.p.limp = 1; L.idris.asleep = 0; this.lights = new Lights(this); this.line = new Line(this);
    }
    this.on = true; this.stopped = !!(o.still || o.night); this.sky = !o.night; for (const n in L) if (L[n].L?.held === 'story') L[n].L.held = 0; if (!o.night) { folk.night = false; if (!o.shy) G.pocket.wantAjar = G.pocket.opened = 1; G.pocket.night = 0; } this.set(h, day); if (o.night) for (const n in L) if (L[n].L && !NEW[n]) this.lend(n);
  }
  // somebody has a part in the story tonight. It puts them where it wants them
  lend(n) { const q = this.G.folk.list[n], S = q.L; this.free(q); Object.assign(S, { held: 'story', in: null, balcony: null, low: null, legs: [], round: null, stop: null, place: '', to: null, lead: null }); Object.assign(q, { hidden: false, away: false, asleep: 0, sits: false, x: q.desk.x, y: q.desk.y, z: q.desk.z, yaw: q.desk.yaw }); q.p.act = q.base = q.desk.act; q.p.speed = 0; }
  // things people carry about with them
  props() {
    const { W, folk } = this.G, L = folk.list, mat = this.paint = W.wood, col = h => new THREE.Color(h), solid = (g, c) => { const n = g.attributes.position.count, a = new Float32Array(n * 4), k = col(c); for (let i = 0; i < n; i++) a.set([k.r, k.g, k.b, .05], i * 4); g.setAttribute('color', new THREE.BufferAttribute(a, 4)); g.attributes.uv.array.fill(0); const m = new THREE.Mesh(g, mat); m.castShadow = true; return m; }, lathe = (P, c, n = 14) => solid(new THREE.LatheGeometry(P.map(p => new THREE.Vector2(...p)), n), c); this.solid = solid; this.lathe = lathe;
    { const g = new THREE.Group(); g.add(lathe([[.001, 0], [.13, .01], [.20, .12], [.21, .24], [.15, .36], [.075, .42], [.075, .48], [.105, .52], [.06, .52]], '#b5764a')); L.sabir.p.attach('chest', g, .25, .06, .02); g.rotation.set(.1, 0, -.18); L.sabir.jar = g; L.sabir.p.over = T => { if (!g.visible) return; T.aLx = -.35; T.aLz = 1.35; T.eL = 2.0; T.hdZ -= .10; T.spZ -= .05; }; }
    { const g = new THREE.Group(), s = solid(new THREE.CylinderGeometry(.016, .02, 2.1, 6), '#6b4630'), t = lathe([[.001, 0], [.035, .02], [.045, .07], [.02, .13], [.001, .15]], '#d99a3c', 8); t.position.y = 1.05; g.add(s, t); L.siraj.p.attach('handR', g, 0, .35, .04); L.siraj.pole = g; this.flame = new THREE.Sprite(new THREE.SpriteMaterial({ color: '#ffc864', transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, map: this.dot() })); this.flame.scale.setScalar(.5); this.flame.position.y = 1.16; g.add(this.flame); }
    { const g = W.piece('handlamp', false); g.scale.setScalar(.8); L.masud.p.attach('handR', g, 0, -.22, .03); L.masud.lamp = g; this.torch = new THREE.Sprite(this.flame.material.clone()); this.torch.scale.setScalar(1.1); g.add(this.torch); }
    { const g = new THREE.Group(), b = lathe([[.001, 0], [.20, .01], [.26, .10], [.27, .13], [.24, .13], [.18, .04], [.001, .03]], '#c79a5c', 16); g.add(b); for (let i = 0; i < 5; i++) { const o = W.piece('bread', false); o.scale.setScalar(.62); o.position.set(sin(i * 1.26) * .10, .12 + (i % 2) * .05, cos(i * 1.26) * .10); g.add(o); } L.anis.p.attach('head', g, 0, .27, 0); L.anis.basket = g; L.anis.p.over = T => { if (!g.visible) return; T.aRx = -.45; T.aRz = -1.75; T.eR = 1.25; T.hdX = T.hdZ = 0; }; }
    { const g = solid(new THREE.BoxGeometry(.24, .035, .30), '#7a3f34'); L.latif.p.attach('handL', g, .02, 0, .08); L.latif.book = g; }
  }
  // a glass of something, in the hand you drink with. It tips when the arm does
  cup(p, on) { if (!p.cupG) { if (!on) return; const g = new THREE.Group(); g.add(this.lathe([[.001, 0], [.026, .002], [.030, .018], [.040, .062], [.034, .060], [.030, .050]], '#f2e6cc', 10), this.lathe([[.0335, .030], [.0375, .046]], '#b5422e', 10), this.lathe([[.031, .050], [.001, .051]], '#a8622c', 10)); p.attach('handR', g, 0, -.065 * p.h / 1.5, .035); g.rotation.set(1.65, 0, 0); p.cupG = g; } p.cupG.visible = !!on; }
  dot() { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'), g = x.createRadialGradient(32, 32, 2, 32, 32, 31); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.22, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); }
  // ---------------------------------------------------------------- what somebody means to do
  plan(q) { const d = this.dune && this.days % 2 === 1; return this.freed && (d && DUNEFREE[q.n] || FREE[q.n]) || d && DUNE[q.n] || DAYS[q.n]; }
  // the same people, with different days. Whatever they are doing now, it is on the new list as well
  change() { const L = this.G.folk.list; for (const n in FREE) { const q = L[n], S = q.L, k = this.index(q); S.k = k; S.due = this.days * 24 + this.plan(q)[k][0] - (this.h < this.plan(q)[0][0] ? 24 : 0); S.lead = null; } L.bahir.L.pace = 1.65; }
  want(q, name) { if (name === 'in:*') return 'in:' + VISITS[this.days % VISITS.length]; if (name[0] !== '~') return name; const [to, or] = name.slice(1).split('/'); return this.met.has(q.n) && !this.G.homeEve ? to : or || (HOME[q.n] ? 'home' : 'garden'); }
  index(q, h = this.h) { const D = this.plan(q); let k = D.length - 1; for (let i = 0; i < D.length; i++) if (D[i][0] <= h) k = i; return h < D[0][0] ? D.length - 1 : k; }
  next(q) { const D = this.plan(q), S = q.L, k = (S.k + 1) % D.length; let d = D[k][0] - (D[S.k] || D.at(-1))[0]; if (d <= 0) d += 24; return [k, S.due + d]; }
  // where that is
  dest(q, name) {
    const { W } = this.G, S = q.L; if (name === 'home' || name === 'bed' || name.startsWith('in:')) { const r = name[0] === 'i' ? name.slice(3) : HOME[q.n]; return { k: 'in', room: r, d: this.doors[r], mode: name[0] === 'i' ? 'guest' : name }; }
    if (name === 'mosque') return { k: 'in', room: 'mosque', d: this.doors.mosque, mode: 'pray' }; if (WICK[name]) return { k: 'wick', pts: this.h < 12 ? WICK.dawn.map(p => [p[0] + DAWN, p[1], p[2]]) : WICK[name] }; if (ROUNDS[name]) return { k: 'round', pts: ROUNDS[name] };
    if (name === 'queue') return this.spot(this.line.dest(q)); if (name === 'knockup') return this.spot({ x: 19.7, z: -11.9, y: 1.2, yaw: -2.51, act: 'stand' }); if (name === 'loaf') return this.spot({ x: 22.3, z: -8.3, y: 1.2, yaw: PI, act: 'eatUp' });
    const P = PLACES[name]; if (!P) { console.warn('no such place', name); return this.dest(q, 'home'); } if (P[0] === '@') { if (P[3]) return { k: 'balcony', room: P[3], d: this.doors[P[3]], ...q.desk, act: 'lean' }; const D = q.desk; return { ...this.spot({ x: D.x, y: D.y, z: D.z, yaw: D.yaw, act: D.act }), desk: 1 }; }
    let i = P.findIndex((_, j) => !this.taken.has(name + j)); if (i < 0) i = P.length - 1; const s = P[i]; this.taken.set(name + i, q.n); S.seat = name + i; const y = s[4] || W.ground.y(s[0], s[1], s[1] < -88 ? 15.4 : s[1] < -46 ? 9.5 : s[1] < -25 ? 7.6 : 3.6); return { ...this.spot({ x: s[0], z: s[1], y, yaw: s[2], act: s[3], f: s[5], drop: s[6] }), desk: ['chessW', 'chessE', 'chase', 'chase2', 'ball', 'ball2', 'porter'].includes(name) };
  }
  spot(s) { const f = s.f ?? FRONT[s.act]; return { k: 'spot', ...s, ax: s.x + (f ? sin(s.yaw) * f : 0), az: s.z + (f ? cos(s.yaw) * f : 0), ay: f ? s.y - (s.drop ?? (s.act === 'squat' ? .2 : .42)) : s.y }; }
  free(q) { if (q.L.wash) { this.taken.delete(q.L.wash); q.L.wash = null; } if (q.L.seat) { this.taken.delete(q.L.seat); q.L.seat = null; } }
  // the step in front of a door
  step(d, f = 1.05, s = 0) { const p = this.G.W.doors.out(d, f, s); return [p.x, d.y, p.z]; }
  // ---------------------------------------------------------------- setting out
  leave(q) {                                                                   // from wherever they are to somewhere they can walk from. Returns that place
    const S = q.L, legs = S.legs = []; this.free(q); S.round = S.stop = null; q.away = true; q.asleep = 0; q.sits = false; if (S.balcony) { S.in = S.balcony; S.balcony = null; } if (S.in) { const d = S.d2 || this.doors[S.in]; legs.push({ k: 'out', d, t: 0 }); return this.step(d); }
    if (S.low) { const [x, y, z] = S.low; legs.push({ k: 'rise', t: 0, x, y, z }); S.low = null; return [x, y, z]; } return [q.x, q.y, q.z];
  }
  go(q, name) {
    const S = q.L; let from = this.leave(q); const to = this.dest(q, name); S.place = name; S.to = to; const walk = (x, y, z) => { const p = this.ways.path(...from, x, y, z); if (p && p.L > .3) S.legs.push({ k: 'walk', p, s: 0 }); else if (!p) S.legs.push({ k: 'jump', x, y, z }); };
    if (name === 'mosque') { const P = PLACES.pool, i = P.findIndex((_, j) => !this.taken.has('pool' + j)); if (i >= 0) { const [x, z, yaw] = P[i], y = this.G.W.ground.y(x, z, 7.6); this.taken.set(S.wash = 'pool' + i, q.n); walk(x, y, z); S.legs.push({ k: 'do', t: 0, act: 'wash', secs: 4.5, yaw, last: () => { this.taken.delete(S.wash); S.wash = null; } }); from = [x, y, z]; } }
    if (name === 'circle' && this.onHang) { const p = this.onHang(q); if (p) { walk(p.x, p.y, p.z); S.legs.push({ k: 'do', t: 0, act: p.act, secs: p.secs, yaw: p.yaw, first: p.first }); from = [p.x, p.y, p.z]; } }      // first the lamp, then yourself
    if (to.k === 'in' || to.k === 'balcony') { walk(...this.step(to.d)); S.legs.push({ k: 'in', d: to.d, t: 0, room: to.room, mode: to.mode }); if (to.k === 'balcony') S.legs.push({ k: 'sill', t: 0, to }); }
    else if (to.k === 'round' || to.k === 'wick') S.round = { pts: to.pts, i: 0, wick: to.k === 'wick' }; else { walk(to.ax, to.ay, to.az); S.legs.push({ k: 'sit', t: 0, to }); }
  }
  // go over there a moment, do that, and then carry on with what you were at
  errand(q, x, z, yaw, act, secs, first) { const S = q.L; if (!S.round || S.in) return false; const y = this.floor(x, z), p = this.ways.path(q.x, q.y, q.z, x, y, z); if (!p) return false; S.legs = [{ k: 'walk', p, s: 0 }, { k: 'do', t: 0, act, secs, yaw, first }]; return true; }
  // done before the clock says so
  early(q) { const S = q.L, [k, due] = this.next(q); S.k = k; S.due = due; S.lead = null; this.go(q, this.want(q, this.plan(q)[k][1])); }
  // no walking: they were there all along
  put(q, name) {
    const S = q.L, to = (this.free(q), S.legs = [], S.round = S.stop = null, S.low = null, S.in = null, S.balcony = null, S.v = 0, S.dodge = 0, S.place = name, S.to = name === 'queue' ? this.spot(this.line.dest(q, 1)) : this.dest(q, name)), p = q.p; q.away = true; q.asleep = 0; q.hidden = false; p.speed = 0; if (p.act !== 'spice') p.act = 'idle';
    if (to.k === 'in') { S.in = to.room; S.mode = to.mode; q.hidden = true; const [x, y, z] = this.step(to.d, -.8); Object.assign(q, { x, y, z, yaw: to.d.yaw }); } else if (to.k === 'balcony') { this.pop(q, to); } else if (to.k === 'round' || to.k === 'wick') { S.round = { pts: to.pts, i: 0, wick: to.k === 'wick' }; const a = to.pts, i = floor(random() * a.length), s = this.beside(q, this.roundAt(S.round, i)); Object.assign(q, { x: s.x, y: s.y, z: s.z, yaw: s.yaw }); S.round.i = to.k === 'wick' ? max(1, a.findIndex(r => r[0] > this.h)) : i; if (to.k === 'wick') { const r = a[max(0, S.round.i - 1)]; q.x = r[1]; q.z = r[2]; q.y = this.floor(q.x, q.z); } }
    else { Object.assign(q, { x: to.x, y: to.y, z: to.z, yaw: to.yaw }); this.settled(q, to); p.snap = 1; }
  }
  // they got there before the clock says so
  already(n, name) { const q = this.G.folk.list[n], S = q?.L, D = q && this.plan(q), k = D ? D.findIndex(d => d[1] === name) : -1; if (k < 0 || S.held || this.abs > this.days * 24 + D[k][0]) return; S.k = k; S.due = this.days * 24 + D[k][0]; S.lead = null; S.arr = this.abs; this.put(q, name); }
  // how far in front of them the seat ends
  edge(to) { const g = this.G.W.ground; for (let d = .04; d < .7; d += .03) if (g.y(to.x + sin(to.yaw) * d, to.z + cos(to.yaw) * d, to.y + .5) < to.y - .2) return d; return 0; }
  floor(x, z) { return this.G.W.ground.y(x, z, z < -88 ? 15.4 : z < -46 ? 9.5 : z < -25 ? 7.6 : 3.6); }
  // the bread and the water both stop at Salim's. Whoever comes second stands next to the first, not in the same shoes
  beside(q, s) {
    if (s.door || !s.act) { q.L.stop = null; return s; } const L = this.G.folk.list, N = this.ways, close = (o, x, z) => o && o.x !== undefined && hypot(o.x - x, o.z - z) < .62;
    const held = (x, z) => Object.values(L).some(o => { const O = o.L; return o !== q && O && !O.in && (close(O.round ? O.stop : O.to, x, z) || (!O.legs.length || O.legs[0].k === 'do') && close(o, x, z)); });
    if (held(s.x, s.z)) for (const d of [.78, -.78, 1.5, -1.5]) { const x = s.x + cos(s.yaw) * d, z = s.z - sin(s.yaw) * d, y = this.floor(x, z), m = N.near(x, y, z, 1); if (abs(y - s.y) < .15 && m >= 0 && N.W[m] > .3 && hypot(N.X[m] - x, N.Z[m] - z) < .3 && !held(x, z)) { s = { ...s, x, y, z }; break; } }
    return q.L.stop = s;
  }
  roundAt(R, i) { const p = R.pts[i % R.pts.length]; if (R.wick) return { x: p[1], z: p[2], y: this.floor(p[1], p[2]), yaw: 0 }; if (p[0] === 'door') { const d = this.G.W.doors.list[p[1]], [x, y, z] = this.step(d, 1.0); return { x, y, z, yaw: d.yaw + PI, act: 'knock', secs: 1.3, door: d }; } return { x: p[0], z: p[1], y: this.floor(p[0], p[1]), yaw: p[2], act: p[3], secs: p[4] }; }
  pop(q, to) { const S = q.L; S.in = null; S.balcony = to.room; q.hidden = false; Object.assign(q, { x: to.x, y: to.y, z: to.z, yaw: to.yaw }); q.p.act = to.act; q.away = false; }
  settled(q, to) {
    const S = q.L; S.low = FRONT[to.act] ? [to.ax, to.ay, to.az] : null; q.p.act = q.base = to.act === 'eatUp' ? 'hold' : to.act; q.sits = !!S.low || to.act.startsWith('sit') || to.act === 'listen'; q.yaw = to.yaw; q.p.edge = /Edge|doze/.test(to.act) ? this.edge(to) : 0; if (to.desk) q.away = false; if (S.place === 'queue') this.line.join(q); else this.line.eat(q); if (S.place === 'fisher') q.asleep = 1; this.G.folk.i_ = 0; q.i = q.i || 0; if (S.place === 'chase') this.G.folk.kids.a = 0; this.onSettle && this.onSettle(q, S.place);
  }
  // set the clock, and everybody with it
  set(h, day = this.days) { this.h = h; this.days = day; this.taken.clear(); this.line.clear(); const L = this.G.folk.list; for (const n in L) { const q = L[n]; if (!q.L) continue; const k = this.index(q); q.L.k = k; q.L.due = this.days * 24 + this.plan(q)[k][0] - (h < this.plan(q)[0][0] ? 24 : 0); q.L.seat = null; q.L.lead = null; q.talk = 0; q.keep = false; this.put(q, this.want(q, this.plan(q)[k][1])); } if (this.sky !== false) this.G.W.setDay(h, day); this.windows(9); }
  // ---------------------------------------------------------------- one moment of everybody
  tick(dt) {
    if (!this.on) return; const { G } = this, { W } = G, L = G.folk.list; this.t += dt; const R = this.rate, s = this.secs(); if (!this.stopped) { this.h += dt * R / s; if (this.h >= 24) { this.h -= 24; this.days++; this.turn(); } } if (this.sky !== false) W.setDay(this.h, this.days); this.budget = 2;
    for (const n in L) { const q = L[n], S = q.L; if (!S || S.held === 'tag' || S.held === 'tray') continue; this.think(q, S); this.move(q, S, dt); }
    this.line.tick(dt);
    this.windows(dt); this.palace(dt); this.shoes(L); this.carry(L); this.lights.tick(dt); if ((this.pairT -= dt) < 0) { this.pairT = .25; this.pass(L); }
  }
  // midnight. Some of them have a different sort of day tomorrow, but they're asleep in both
  turn() { const L = this.G.folk.list; for (const n of [...Object.keys(DUNE), 'bahir']) { const q = L[n], S = q?.L, D = q && this.plan(q); if (!S) continue; S.k = D.length - 1; S.due = (this.days - 1) * 24 + D.at(-1)[0]; S.lead = null; } }
  think(q, S) {
    if (S.held || S.called) return; const D = this.plan(q); let [k, due] = this.next(q); if (S.lead == null || S.leadK !== k) { if (due - this.abs > 2.6 || this.budget <= 0) return; this.budget--; const to = this.want(q, D[k][1]); let m = 6; if (to !== S.place) { const d = this.look(q, to), a = S.in || S.balcony ? this.step(S.d2 || this.doors[S.in || S.balcony]) : this.bound(q), p = d && this.ways.path(...a, ...d); if (p) m = p.L; } S.lead = S.place === 'circle' || S.place === 'teller' ? 0 : m / S.pace / this.secs() * (this.easy ? max(1, this.rate / 1.1) : 1) + .04 + (to === 'mosque' ? .56 : 0); S.leadK = k; }
    if (S.place === 'queue' && this.line.holds(q)) return;
    if (S.place === 'mosque' && this.abs < this.days * 24 + AMEN(this.h) + (S.side - .22) * 1.1) return;
    if (this.abs < due - S.lead + S.jit * .5) return; if (!S.legs.length && (q.talk || !S.round?.wick && abs(this.abs - (S.arr ?? -9)) < .3 && D[k][1] !== 'mosque')) return; for (;;) { S.k = k; S.due = due; const [k2, d2] = this.next(q); if (d2 > this.abs) break; k = k2; due = d2; } S.lead = null; S.jit = (random() - .5) * .16; const to = this.want(q, D[k][1]); if (to === S.place) return; if (S.in && this.stayIn && this.stayIn(q, to)) return; if (S.in && S.legs.length === 0 && (to === 'home' || to === 'bed') && S.in === HOME[q.n]) { S.place = to; S.mode = to; this.onMode && this.onMode(q); return; } this.go(q, to);
  }
  bound(q) { const S = q.L, t = S.to; if (S.round?.wick && this.h < 12) { const w = S.round.pts.at(-1); return [w[1], this.floor(w[1], w[2]), w[2]]; } return S.legs.length && !S.round && t ? t.d ? this.step(t.d) : t.ax !== undefined ? [t.ax, t.ay, t.az] : [q.x, q.y, q.z] : [q.x, q.y, q.z]; }
  look(q, name) { const S = q.L, seat = S.seat, to = this.dest(q, name); if (S.seat !== seat) { this.taken.delete(S.seat); S.seat = seat; } if (to.d) return this.step(to.d); if (to.k === 'round') { const s = this.roundAt(to, 0); return [s.x, s.y, s.z]; } if (to.k === 'wick') return [to.pts[0][1], this.floor(to.pts[0][1], to.pts[0][2]), to.pts[0][2]]; return [to.ax, to.ay, to.az]; }
  seen(q, r = 46) { if (this.G.in.at) return false; const c = this.G.camera.position; return hypot(c.x - q.x, c.z - q.z) < r; }
  // is anybody going to notice whether this one is drawn?
  unseen(q, cam) { const S = q.L; if (!S) return false; const p = cam.position, dx = q.x - p.x, dz = q.z - p.z, d2 = dx * dx + dz * dz, far = S.far || 64; if (d2 > far * far) return true; if (d2 < 1.5 && abs(q.y + q.p.h * .62 - p.y) < q.p.h * .7) return true; if (d2 > 64) { cam.getWorldDirection(V); if (dx * V.x + dz * V.z < -3.5) return true; } if (S.far) return false; if (p.z > -20 && p.y < 11 && q.z < -44) return true; if (p.y < 10.5 && p.z < -46 && p.z > -84 && p.x < 17 && q.z > -36) return true; if (p.x > 18 && p.z < -46 && p.z > -86 && q.x < 16 && q.z > -84) return true; return false; }
  move(q, S, dt) {
    const p = q.p, leg = S.legs[0]; S.fast = this.rate > 1 ? min(this.easy ? 1.1 : 3.2, this.rate) : 1; if (!leg) { if (S.round && !q.talk) this.round(q, S); else if (q.away) { p.speed = 0; S.v = 0; } if (q.away && !S.in && !S.round) this.rest(q, S, dt); return; }
    if (this[leg.k](q, S, leg, dt)) { S.legs.shift(); if (!S.legs.length) { S.lead = null; S.arr = this.abs; if (!S.round) p.speed = 0; } }
  }
  // standing or sitting about: turn to whoever is talking to you, then back to what you were doing
  rest(q, S, dt) { const e = this.G.W.eye; if (q.with && !q.sits && S.to?.yaw !== undefined) { const a = atan2(q.with.x - q.x, q.with.z - q.z) - S.to.yaw; q.yaw = dampAng(q.yaw, S.to.yaw + clamp(atan2(sin(a), cos(a)), -.8, .8), 3, dt); } else if (q.talk && !q.sits) q.yaw = dampAng(q.yaw, atan2(e.x - q.x, e.z - q.z), 4, dt); else if (S.to && S.to.yaw !== undefined) q.yaw = dampAng(q.yaw, S.to.yaw, 3, dt); if (q.p.snap && (S.snapT = (S.snapT || 0) + dt) > .5) { q.p.snap = 0; S.snapT = 0; } }
  walk(q, S, leg, dt) {
    const p = q.p, G = this.G, P = G.player, W = G.W, seen = this.seen(q), pace = S.pace * S.fast * (leg.k2 || 1) * (S.stroll || 1); let v = q.talk && !S.stroll || S.wait > 0 ? 0 : pace, dodge = 0; if (S.wait > 0) S.wait -= dt; along(leg.p, leg.s, O);
    if (seen && P.ground === W.ground) {                                       // she's in the way: round her, or stop if there's no room to
      const x = P.pos.x - q.x, z = P.pos.z - q.z, f = x * O.dx + z * O.dz, s = x * -O.dz + z * O.dx; if (abs(P.pos.y - q.y) < 1.3 && f > -.3 && f < 1.7 && abs(s) < .85) { dodge = s > 0 ? -.75 + s * .3 : .75 + s * .3; if (f < .75 && f > 0 && abs(s) < .5 && !S.rush) v *= .25; }
      if (!dodge) for (const m of this.crowd || []) { if (m === q) continue; const a = m.x - q.x, b = m.z - q.z, g = a * O.dx + b * O.dz, r = a * -O.dz + b * O.dx; if (g > 0 && g < 1.25 && abs(r) < .55 && abs(m.y - q.y) < 1) { dodge = r > 0 ? -.45 : .45; if (g < .7) v *= .6; break; } }
    }
    const left = leg.p.L - leg.s; if (left < .7 && S.legs.length > 1) v = min(v, max(.5, left * 2.2)); if (seen && left < 1.5 && P.ground === W.ground && !S.rush) { along(leg.p, leg.p.L, O2); if (hypot(P.pos.x - O2.x, P.pos.z - O2.z) < .85 && abs(P.pos.y - q.y) < 1 && (leg.w = (leg.w || 0) + dt) < 9) v = 0; }      /* she's standing where he was going to. After you */ S.v = damp(S.v, v, 7, dt); leg.s += S.v * dt; along(leg.p, leg.s, O); S.dodge = damp(S.dodge, dodge, 4, dt); S.off = damp(S.off, min(S.side, max(0, O.w - .42)), 2, dt); let off = S.off + S.dodge; off = clamp(off, -max(.1, O.w - .30), max(.1, O.w - .30)); const end = smooth(0, .8, leg.p.L - leg.s) * smooth(0, .8, leg.s); off *= end;
    q.x = O.x - O.dz * off; q.z = O.z + O.dx * off; const y = seen ? W.ground.drop(q.x, max(O.y, q.y) + .55, q.z, 1.8)?.point.y ?? O.y : O.y; q.y = seen ? damp(q.y, y, 16, dt) : O.y; if (abs(q.y - y) > .8) q.y = y;
    if (q.talk && !S.stroll) { const e = W.eye; q.yaw = dampAng(q.yaw, atan2(e.x - q.x, e.z - q.z), 5, dt); } else { along(leg.p, leg.s + .55, O2); q.yaw = dampAng(q.yaw, atan2(O2.dx, O2.dz), 7, dt); } p.act = q.talk && !S.stroll ? 'idle' : S.gait || 'idle'; p.speed = S.v > .12 ? S.v : 0; return leg.s >= leg.p.L - .03;
  }
  // somebody else has hold of them
  by(q, S, leg, dt) { return leg.f(dt); }
  jump(q, S, leg) { q.x = leg.x; q.y = leg.y; q.z = leg.z; return true; }
  // out of the door and into it. If nobody can see, nobody opens it
  out(q, S, leg, dt) {
    const d = leg.d, W = this.G.W; if (!leg.t) { const P = this.G.player.pos, s = this.step(d); if (!this.G.in.at && hypot(P.x - s[0], P.z - s[2]) < .95 && abs(P.y - s[1]) < 1 && (leg.w = (leg.w || 0) + dt) < 7) return false;      // after you
      S.d2 = null; const r = S.in; S.in = null; if (this.onOut) this.onOut(q, r); const [x, y, z] = this.step(d, -.8); q.x = x; q.y = y; q.z = z; q.yaw = d.yaw; q.hidden = false; S.v = 0; if (!this.seen(q, 34)) { const [a, b, c] = this.step(d); q.x = a; q.y = b; q.z = c; return true; } this.swing(d); if (!d.fake && !this.G.in.at && this.G.sound.on && this.seen(q, 14)) this.G.sound.creak(.5, .03); }
    leg.t += dt; const f = -.8 + max(0, leg.t - .28) * 1.25, [x, y, z] = this.step(d, f); q.x = x; q.z = z; q.y = f > .05 ? W.ground.drop(x, y + .7, z, 1.6)?.point.y ?? y : y + .02; q.p.speed = leg.t > .28 ? 1.1 : 0; q.p.act = 'idle'; q.yaw = d.yaw; return f >= 1.05;
  }
  ['in'](q, S, leg, dt) {
    const d = leg.d, end = () => { S.in = leg.room; this.line.eat(q); S.mode = leg.mode; S.d2 = null; q.hidden = true; q.p.speed = 0; S.v = 0; this.onIn && this.onIn(q, leg.room); return true; }; if (!leg.t) { if (!this.seen(q, 34)) return end(); if (d.fake !== 'curtain') this.swing(d); leg.yaw = q.yaw; } leg.t += dt; const wait = d.fake === 'curtain' ? .5 : .30; q.yaw = dampAng(q.yaw, d.yaw + PI, 9, dt); if (leg.t < wait) { q.p.speed = 0; return false; }
    const f = 1.05 - (leg.t - wait) * 1.2, [x, y, z] = this.step(d, f); q.x = damp(q.x, x, 12, dt); q.z = damp(q.z, z, 12, dt); q.y = f > .1 ? this.G.W.ground.drop(x, y + .7, z, 1.6)?.point.y ?? y : y + .02; q.p.speed = 1.1; q.p.act = 'idle'; return f <= -.8 ? end() : false;
  }
  swing(d, secs = 1.5) { if (d.fake === 'wicket') { this.G.W.palace.wantWicket = 1; this.wicketT = 2.2; } else if (!d.fake) this.G.W.doors.open(d, 1, secs); }
  sill(q, S, leg, dt) { if ((leg.t += dt) < 1.4) return false; this.pop(q, leg.to); return true; }
  // sitting down is a thing you do backwards
  sit(q, S, leg, dt) {
    const to = leg.to; if (!leg.t) leg.a = [q.x, q.y, q.z]; leg.t += dt; const low = FRONT[to.act], T = low ? .75 : .3, k = smooth(low ? .3 : 0, 1, leg.t / T); q.p.speed = !low && hypot(to.x - leg.a[0], to.z - leg.a[2]) > .25 ? .8 : 0; q.yaw = dampAng(q.yaw, to.yaw, 11, dt); q.x = leg.a[0] + (to.x - leg.a[0]) * k; q.z = leg.a[2] + (to.z - leg.a[2]) * k; q.y = leg.a[1] + (to.y - leg.a[1]) * k; if (k > .05) q.p.act = to.act === 'eatUp' ? 'hold' : to.act; if (leg.t < T) return false; q.x = to.x; q.y = to.y; q.z = to.z; q.p.speed = 0; this.settled(q, to); return true;
  }
  rise(q, S, leg, dt) { if (!leg.t) { leg.a = [q.x, q.y, q.z]; q.p.act = 'idle'; } leg.t += dt; const k = smooth(0, 1, leg.t / .5); q.x = leg.a[0] + (leg.x - leg.a[0]) * k; q.y = leg.a[1] + (leg.y - leg.a[1]) * k; q.z = leg.a[2] + (leg.z - leg.a[2]) * k; q.p.speed = 0; return leg.t >= .5; }
  // stand there and do that for a while
  ['do'](q, S, leg, dt) { if (!leg.t) { q.p.act = leg.act; leg.first && leg.first(); } leg.t += dt * S.fast; q.p.speed = 0; S.v = 0; q.yaw = dampAng(q.yaw, leg.yaw, 6, dt); if (q.talk) leg.t = min(leg.t, leg.secs * .5); if (leg.t < leg.secs) return false; q.p.act = 'idle'; leg.last?.(); return true; }
  // on to the next thing on the round
  round(q, S) {
    const R = S.round, a = R.pts; if (R.wick) { if (R.i >= a.length) { if (!R.done) { R.done = 1; S.legs.push({ k: 'do', t: 0, act: 'waveBig', secs: 4.5, yaw: q.n === 'siraj' ? -PI / 2 : PI / 2 }); } else if (q.p.act !== 'gaze') q.p.act = 'gaze'; q.p.speed = 0; return; } const r = a[R.i], y = this.floor(r[1], r[2]), p = this.ways.path(q.x, q.y, q.z, r[1], y, r[2]); if (!p) { R.i++; return; } const left = max(.02, r[0] - this.h) * this.secs(); S.legs.push({ k: 'walk', p, s: 0, k2: clamp(p.L / left, .45, 2.1) / S.pace }); R.i++; return; }
    if (this.budget <= 0) return; this.budget--; const s = this.beside(q, this.roundAt(R, R.i)), p = this.ways.path(q.x, q.y, q.z, s.x, s.y, s.z); if (p && p.L > .3) S.legs.push({ k: 'walk', p, s: 0 }); else if (!p) S.legs.push({ k: 'jump', ...s }); const run = { hop: 1, waveBig: 1 }[s.act]; S.legs.push({ k: 'do', t: 0, act: s.act, secs: s.secs, yaw: s.yaw, first: s.door && this.seen(q, 24) ? () => { this.G.sound.on && this.seen(q, 12) && this.G.sound.knock(); } : null }); if (s.door) { const r = this.byDoor.get(s.door), up = () => !r || HOMES[r].who.some(n => this.G.folk.list[n]?.L?.in === r); S.legs.push({ k: 'do', t: 0, act: q.n === 'huda' ? 'folded' : 'hold', secs: 2.2, yaw: s.yaw, first: () => { if (this.seen(q, 34) && up()) this.swing(s.door, 2.4); } }); if (q.n === 'huda' && r && up()) S.legs.push({ k: 'in', d: s.door, t: 0, room: r, mode: 'guest' }, { k: 'hush', t: 0, secs: 22 }, { k: 'out', d: s.door, t: 0 }); } R.i = (R.i + 1) % a.length;
  }
  hush(q, S, leg, dt) { return (leg.t += dt * S.fast) > leg.secs; }
  // ---------------------------------------------------------------- windows, gates, things in hands
  windows(dt) {
    const L = this.G.folk.list, h = this.h, dusk = h > 12 ? smooth(17.2, 18.9, h) : 1 - smooth(5.4, 7.2, h), g = this.glow, H = lamps.home.value; const up = {}, bed = {}; for (const n in L) { const S = L[n].L; if (!S || !S.in) continue; (S.mode === 'bed' ? bed : up)[S.in] = 1; } const set = (i, v) => { g[i] = damp(g[i], v * dusk, 1.6, dt); H[i] = g[i]; }; for (const n in HOMES) { const d = HOMES[n].d; if (d === undefined) continue; const v = this.lively ? 1 : n === 'siraj' ? 0 : this.G.in.at?.name === n ? 1 : up[n] ? 1 : this.stirred?.n === n && this.G.street?.t < this.stirred.t ? .8 : bed[n] ? .10 : 0; set(d, v); if (HOMES[n].d2) set(HOMES[n].d2, v); } { const up = L.bahir && L.bahir.L?.in !== 'palace' ? 0 : 1; set(24, up); set(25, this.freed ? up : 0); } set(26, h > 3.5 && h < 21.5 ? 1 : .3); 
  }
  // one pair on the step for everybody who's inside
  shoes(L) {
    let n = 0; for (const k in L) { const S = L[k].L; if (S && S.in === 'mosque') n++; } this.shoesN = n; const { W } = this.G; if (!this.shoeG) { const src = W.treats.slipper; if (!src) return; const cols = ['#b5422e', '#c79a5c', '#4a5a6a', '#8a5a3a', '#d8a94a', '#3f6f52', '#7a4a34', '#a8432e', '#5a6a7a', '#c86a50', '#6a4a34', '#d8953a', '#33688a', '#8a4a62', '#4f8f86', '#9a6c48'], P = [], N = [], K = [], U = []; src.updateMatrixWorld(true); const g = src.geometry.index ? src.geometry.toNonIndexed() : src.geometry, a = g.attributes.position, b = g.attributes.normal, M = new THREE.Matrix4(), O = new THREE.Object3D(), box = new THREE.Box3(), m0 = new THREE.Matrix4().compose(new THREE.Vector3(), src.quaternion, src.scale); for (let i = 0; i < a.count; i++) box.expandByPoint(V.fromBufferAttribute(a, i).applyMatrix4(m0)); const size = box.getSize(new THREE.Vector3()), k = .27 / max(size.x, size.z), mid = box.getCenter(new THREE.Vector3()), nm = new THREE.Matrix3(); for (let j = 0; j < 22; j++) { const c = new THREE.Color(cols[j % 16]), col = j % 8, row = floor(j / 8), jig = sin(j * 7.7) * .12; for (const s of [-1, 1]) { O.position.set(-1.15 + col * .40 + s * .065 + (col > 3 ? .02 : -.02) + (abs(-1.15 + col * .4) < .62 ? 0 : 0), 0, .10 + row * .36 + s * jig * .15); O.rotation.set(0, (size.z > size.x ? 0 : PI / 2) + PI + jig + s * .06, 0); O.scale.setScalar(k * (.86 + .3 * abs(sin(j * 3.3)))); O.updateMatrix(); M.copy(O.matrix).multiply(new THREE.Matrix4().makeTranslation(-mid.x, -box.min.y, -mid.z)).multiply(m0); nm.getNormalMatrix(M); for (let i = 0; i < a.count; i++) { V.fromBufferAttribute(a, i).applyMatrix4(M); const y = V.y; P.push(V.x, V.y, V.z); V.fromBufferAttribute(b, i).applyMatrix3(nm).normalize(); N.push(V.x, V.y, V.z); const f = y < .02 ? .62 : 1; K.push(c.r * f, c.g * f, c.b * f, .55); U.push(0, 0); } } } const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); q.setAttribute('normal', new THREE.Float32BufferAttribute(N, 3)); q.setAttribute('color', new THREE.Float32BufferAttribute(K, 4)); q.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); const o = this.shoeG = new THREE.Mesh(q, this.paint); o.castShadow = o.receiveShadow = true; o.userData.n = a.count * 2; o.position.set(6.2, 5.345, -39.32); W.town.add(o); this.shoeN = -1; }
    if (n !== this.shoeN) { this.shoeN = n; this.shoeG.visible = n > 0; this.shoeG.geometry.setDrawRange(0, min(22, n) * this.shoeG.userData.n); }
  }
  palace(dt) { const D = this.G.W.palace; if (this.freed && this.h > 5.9 && this.h < 22.7) D.wantWicket = 1; if (this.wicketT > 0 && (this.wicketT -= dt) <= 0) D.wantWicket = 0; D.wicket = damp(D.wicket, D.wantWicket || 0, 4, dt); D.open = damp(D.open, D.wantOpen || 0, .9, dt); }
  carry(L) {
    const a = n => L[n].L; const s = a('sabir'); L.sabir.jar.visible = s.place === 'water' && L.sabir.p.act !== 'draw' && L.sabir.p.act !== 'pour'; { const w = s.legs[0]; L.sabir.jar.visible ||= !!w && w.k === 'walk' && s.place === 'water'; } L.siraj.pole.visible = a('siraj').place === 'wickR'; this.flame.material.opacity = .9; L.masud.lamp.visible = a('masud').place === 'watch' || a('masud').place === 'knockup'; L.anis.basket.visible = a('anis').place === 'deliver'; L.latif.book.visible = a('latif').place === 'inspect' || a('latif').place === 'book' || !!L.latif.reads;
    if (L.masud.lamp.visible && a('masud').legs[0]?.k === 'walk') L.masud.p.over ??= T => { if (!L.masud.lamp.visible) return; T.aRx = -.55; T.aRz = .42; T.eR = .5; }; this.G.folk.trayOn = ['tray', 'pour'].includes(L.yunus.p.act) || a('yunus').place === 'serve' || a('yunus').place === 'tealight' || a('yunus').place === 'tray';
  }
  // nobody sits down to tea with a tray in his hand, or a basket on his head
  down(q) { for (const k of ['pole', 'lamp', 'basket', 'jar', 'loaf']) if (q[k]?.isObject3D) q[k].visible = false; if (q.n === 'yunus') this.G.folk.tray.visible = false; }
  // people who meet in the street put a hand on their heart
  pass(L) {
    if (this.G.in.at) return; const near = this.crowd = []; for (const n in L) { const q = L[n]; if (q.L && !q.L.in && !q.hidden && this.seen(q, 26)) near.push(q); } for (let i = 0; i < near.length; i++) for (let j = i + 1; j < near.length; j++) { const a = near[i], b = near[j], wa = a.L.legs[0]?.k === 'walk', wb = b.L.legs[0]?.k === 'walk'; if (!wa && !wb || a.asleep || b.asleep) continue; const d = hypot(a.x - b.x, a.z - b.z); if (d > 2.6 || abs(a.y - b.y) > 1.4) continue; const k = a.n + b.n; if ((this.said ??= {})[k] > this.t) continue; const f = (q, o) => (o.x - q.x) * sin(q.yaw) + (o.z - q.z) * cos(q.yaw); if (wa && f(a, b) < 0 || wb && f(b, a) < 0) continue; this.said[k] = this.t + 70; for (const [q, o] of [[a, b], [b, a]]) { q.glance = o; q.glanceT = 1.7; if (!q.p.over && q.p.h > 1.2) q.p.heart = 1.25; } }
  }
}
