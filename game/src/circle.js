// Under the fig tree, after dark: one old woman, telling it to whoever comes. Every house you have knocked at sends
// somebody with a lamp, and the lamps stay. You can see how you are getting on by looking up.
import * as THREE from 'three';
import { mergeGeometries } from '../lib/addons.js';
import { wait, until, over } from './stage.js';
import { damp, dampAng, clamp, smooth } from './body.js';
import { lamps, light, painted, glow, sparks } from './paint.js';
import { HOME, DAYS, CIRCLE, TELLER, STRAYS } from './days.js';
import { TALK, read } from './talk.js';
import { SERIAL, AFTER, COMES, CHAT, ENDING } from './tales.js';
import { Climb } from './climb.js';
import { Chairs } from './chairs.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random, floor, sqrt } = Math, v3 = (x, y, z) => new THREE.Vector3(x, y, z), V = v3(0, 0, 0), V2 = v3(0, 0, 0), HEAD = v3(0, 0, 0);
const TREE = { x: -11.5, y: 5.2, z: -32 }, FLOOR = 5.2, MOST = 26, OPEN = 18.72, SHUT = 22.9, FLAT = 12;
// whose lamp is whose: what colour the glass is, what shape, how big
const LAMP = {
  dunya: ['#ffb93c', 0, 1.2], sitti: ['#ff8f36', 4, 1.05], daoud: ['#ffae38', 3, 1.25], yunus: ['#ff7f30', 6, 1.05], safiya: ['#ee5a62', 2, 1], idris: ['#4fb8ac', 1, 1], khan: ['#ffa632', 5, 1.15], ghali: ['#3f98d8', 4, 1.1], halima: ['#ffcb62', 2, 1.1], salim: ['#86c452', 1, 1.05], layla: ['#ff6c3c', 5, 1.2], badr: ['#8580ee', 1, .92], yasin: ['#ffd98a', 0, 1.05],
  huda: ['#f58f9c', 3, .95], siraj: ['#ffe8a8', 1, 1.25], hanan: ['#62c49a', 0, 1.05], sabir: ['#4aa4e0', 6, 1.1], tower: ['#ff8c3c', 4, 1.15], zaman: ['#d48ae6', 5, 1], rima: ['#5ac8de', 2, 1], samira: ['#ee7038', 3, 1.05], amina: ['#34aa94', 3, 1.05], chess: ['#ffda8c', 5, 1.05], noor: ['#b6de4c', 6, .92], palace: ['#ffc848', 7, 1.5],
};
// radius and height up the side, from the bottom. Brass below g0 and above g1, glass between
const SHAPE = [
  [[[.001, -.03], [.045, .0], [.13, .08], [.155, .17], [.115, .27], [.06, .34], [.085, .37], [.05, .43], [.012, .47]], 1, 5],
  [[[.05, -.01], [.07, .015], [.15, .07], [.185, .16], [.15, .255], [.07, .31], [.09, .335], [.045, .39], [.012, .43]], 1, 5],
  [[[.001, -.04], [.05, .0], [.065, .03], [.10, .13], [.15, .22], [.175, .29], [.12, .32], [.05, .40], [.012, .45]], 2, 5],
  [[[.17, .0], [.185, .02], [.17, .05], [.145, .16], [.10, .25], [.055, .30], [.08, .325], [.04, .38], [.012, .42]], 2, 5],
  [[[.11, .0], [.13, .02], [.12, .05], [.12, .18], [.12, .28], [.135, .31], [.09, .34], [.05, .40], [.012, .44]], 2, 4],
  [[[.001, -.08], [.03, -.03], [.06, .02], [.19, .16], [.075, .30], [.05, .33], [.07, .35], [.03, .41], [.012, .44]], 2, 4],
  [[[.04, -.01], [.06, .01], [.14, .08], [.115, .17], [.075, .21], [.10, .28], [.05, .33], [.07, .35], [.012, .43]], 1, 6],
  [[[.001, -.10], [.04, -.05], [.09, .0], [.15, .05], [.17, .20], [.14, .32], [.17, .345], [.11, .43], [.02, .54]], 3, 5],
];
const SCALE = [0, 2, 4, 7, 9, 12, 14, 16, 19, 21, 24, 26, 28];
export class Circle {
  constructor(G) {
    const { W } = G, s = G.save.get().town || {}; this.G = G; const life = this.life = G.life; this.hung = [...new Set(s.hung || ['dunya'])]; this.told = new Set(s.told || []); this.nights = s.nights || 0; this.serial = s.serial || 0; this.after = s.after || 0; this.owed = s.owed || 0; this.last = s.last ?? -1; life.freed = !!s.freed;
    this.k = new Float32Array(MOST); this.coming = {}; this.tok = 0; this.view = null; this.seat = -1; this.n = 0; this.zoom = this.wantZoom = 0; this.dim = 1; this.nth = {}; this.t = 0; this.abs0 = 0; this.COMES = COMES; this.dues = new Set(); this.big = null; this.placed = null; this.root = new THREE.Group(); W.town.add(this.root); W.figlamps && (W.figlamps.visible = false); this.glass = painted({ defines: { TINTED: 1 }, sway: 1 }); this.cloth = painted({ sway: 0 }); this.lampAt = v3(TREE.x + 1.7, 8.3, TREE.z + 2.0);
    this.beacon = glow('#ffc766', 4, 0); { const [x, y, z, a] = W.T.lonely; this.beacon.position.set(x + sin(a) * 1.2, y + .8, z + cos(a) * 1.2); } W.scene.add(this.beacon); this.sheds(); this.string(); this.cushions(); life.onHang = q => this.bring(q); const me = this; if (life.freed) this.settle_();
    G.thing({ stay: 1, label: 'Sit down', pri: .4, r: 1.5, y: 1.6, near: () => { const i = me.free_(); return i < 0 ? V.set(0, -99, 0) : V.set(CIRCLE[i][0], FLOOR, CIRCLE[i][1]); }, when: () => me.open && !me.view && !G.player.seated && !G.scripted && !G.in.at && (!me.big?.on || !!me.sit_), go: () => me.big && !me.sit_ ? me.big.taken_() : me.sit(me.free_()) });
    G.thing({ stay: 1, get label() { return me.asking?.label || ''; }, pri: 9, r: 99, y: 99, near: () => G.player.wp, when: () => !!me.asking, go: () => { const a = me.asking; me.asking = null; a.yes(); } });
  }
  state() { return { hung: this.hung, told: [...this.told], nights: this.nights, serial: this.serial, after: this.after, owed: this.owed ? 1 : 0, last: this.last, freed: this.life.freed ? 1 : 0 }; }
  get open() { const h = this.life.h; return h > OPEN && h < SHUT; }
  // ---------------------------------------------------------------- the lamps
  // each a little further round and a little further out than the last, which is how a sunflower does it
  place(i) { const a = .785 + i * 2.39996, r = 1.25 + 2.3 * sqrt((i + .5) / MOST); return [TREE.x + sin(a) * r, 7.62 + .50 * (.5 + .5 * sin(i * 5.3 + 1)), TREE.z + cos(a) * r]; }
  lamp(name, cord = 0) {
    const [col, kind, s] = LAMP[name] || LAMP.dunya, [P, g0, g1] = SHAPE[kind], n = kind === 1 || kind === 6 ? 10 : 6, g = new THREE.LatheGeometry(P.map(([r, y]) => new THREE.Vector2(r * s, y * s)), n, kind * .4), m = P.length, N = g.attributes.position.count, C = new Float32Array(N * 4), U = new Float32Array(N * 2), glass = new THREE.Color(col), brass = new THREE.Color(name === 'palace' ? '#d8a03c' : '#8a5f34');
    const q = g.toNonIndexed(), M = q.attributes.position.count, ix = g.index.array, c2 = new Float32Array(M * 4), u2 = new Float32Array(M * 2); for (let t = 0; t < M; t += 3) { const j = [ix[t] % m, ix[t + 1] % m, ix[t + 2] % m], lo = min(...j), in_ = lo >= g0 && lo < g1, c = in_ ? glass : brass; for (let v = 0; v < 3; v++) { c2.set([c.r, c.g, c.b, in_ ? .3 : .5], (t + v) * 4); u2.set([.05, in_ ? 1 : 0], (t + v) * 2); } } q.setAttribute('color', new THREE.BufferAttribute(c2, 4)); q.setAttribute('uv', new THREE.BufferAttribute(u2, 2)); q.computeVertexNormals(); const out = [q];
    if (cord) { const y0 = P[m - 1][1] * s, r = new THREE.CylinderGeometry(.008, .008, cord, 4, 1, true).toNonIndexed(), K = r.attributes.position.count, d = new THREE.Color('#4a3428'), c3 = new Float32Array(K * 4), u3 = new Float32Array(K * 2); r.translate(0, y0 + cord / 2, 0); for (let i = 0; i < K; i++) { c3.set([d.r, d.g, d.b, .3], i * 4); u3.set([.05, 0], i * 2); } r.setAttribute('color', new THREE.BufferAttribute(c3, 4)); r.setAttribute('uv', new THREE.BufferAttribute(u3, 2)); out.push(r); }
    const o = out.length > 1 ? mergeGeometries(out) : q; if (name === 'layla') o.rotateZ(.16); return o;
  }
  // one point of light in the middle of each
  sheds() { const s = sparks(MOST); this.hp = s.pos; this.hc = s.col; this.hk = s.k; this.halo = s.mesh; this.root.add(s.mesh); }
  // everything that has been hung up, as one thing to draw
  string() {
    if (this.mesh) { this.root.remove(this.mesh); this.mesh.geometry.dispose(); this.mesh = null; } this.part = []; const L = []; let at = 0; this.hung.forEach((n, i) => { const [x, y, z] = this.place(i), g = this.lamp(n, 9.25 - y); g.translate(x, y, z); const c = g.attributes.position.count; this.part.push([at, c]); at += c; L.push(g); this.hp.set([x, y + .17 * LAMP[n][2], z], i * 3); const k = new THREE.Color(LAMP[n][0]); this.hc.set([k.r, k.g, k.b], i * 3); });
    const g = mergeGeometries(L); this.base = g.attributes.uv.array.slice(); this.mesh = new THREE.Mesh(g, this.glass); this.mesh.castShadow = false; this.root.add(this.mesh); this.halo.geometry.setDrawRange(0, this.hung.length); this.halo.geometry.attributes.position.needsUpdate = this.halo.geometry.attributes.col.needsUpdate = true; this.stale = 1;
  }
  shine(dt) {
    const h = this.life.h, n = this.hung.length, jump = abs(this.life.abs - this.abs0) > .4; this.abs0 = this.life.abs; let moved = this.stale, sum = 0; const near = this.far < 30 && !this.G.in.at; this.stale = 0;
    for (let i = 0; i < n; i++) { const on = (h > 18.60 + i * .02 || h < 5.0 + i * .014) && i < n - (this.gone || 0) ? 1 : 0, was = this.k[i], k = this.k[i] = jump ? on : damp(was, on, 5, dt); if (abs(k - was) > .002) moved = 1; if (!jump && was < .4 && k >= .4) this.note(i, near ? .05 * smooth(30, 8, this.far) : 0); if (!jump && this.gone && was > .6 && k <= .6) this.note(i, .045); sum += k; }
    this.on = n ? sum / n : 0; const D = this.dim; if (abs(D - (this.dim0 ?? 1)) > .004) { moved = 1; this.dim0 = D; }
    if (moved) { const u = this.mesh.geometry.attributes.uv, a = u.array; for (let i = 0; i < n; i++) { const [s, c] = this.part[i], k = this.k[i] * (i ? D : 1); for (let v = s; v < s + c; v++) a[v * 2 + 1] = this.base[v * 2 + 1] * k; this.hk[i] = k; } u.needsUpdate = true; this.halo.geometry.attributes.k.needsUpdate = true; }
    lamps.fig.value.set(min(1.25, .22 + .085 * n) * this.on * (.45 + .55 * D), 0);
  }
  // every lamp has a note of its own, and at dusk they come on in order. It isn't a tune yet, with one
  note(i, v) { const s = this.G.sound; if (v > .002 && s.on) s.bell(69 + SCALE[i % 13], s.ac.currentTime, v, s.sfx); }
  // whoever is first out of a house is carrying the lamp
  bring(q) {
    const n = HOME[q.n] || (q.n === 'noor' ? 'noor' : null); if (!n || !LAMP[n] || this.hung.includes(n) || this.coming[n]) return null; const i = this.hung.length + Object.keys(this.coming).length, [x, y, z] = this.place(i), a = atan2(x - TREE.x, z - TREE.z), r = max(2.55, hypot(x - TREE.x, z - TREE.z)), p = { x: TREE.x + sin(a) * r, y: FLOOR, z: TREE.z + cos(a) * r, yaw: a + PI, act: 'reach', secs: 2.3 }; this.coming[n] = q.n; p.first = () => { wait(.45).then(() => this.hang(n, q)); }; return p;
  }
  hang(n, q) {
    if (this.hung.includes(n)) { delete this.coming[n]; return; } const { G } = this, i = this.hung.length + (this.up || 0), at = this.place(i), seen = q && !G.in.at && this.far < 34; const done = () => { delete this.coming[n]; if (this.hung.includes(n)) return; this.hung.push(n); this.string(); this.k[i] = this.life.h > 18.6 || this.life.h < 5 ? 1 : 0; this.stale = 1; this.fresh_ = n; G.visits?.save(); };
    if (!seen) return done(); const m = new THREE.Mesh(this.lamp(n, 1.3), this.glass), h = q.p.b.handR.o.getWorldPosition(v3(0, 0, 0)); this.root.add(m); this.up = (this.up || 0) + 1; h.y -= .30; const s = G.sound; s.on && s.noise('bandpass', 1400, 2300, .5, .03, 1.2);
    over(1.15, k => { const e = 1 - (1 - k) ** 2.2; m.position.set(h.x + (at[0] - h.x) * e, h.y + (at[1] - h.y) * e, h.z + (at[2] - h.z) * e); m.rotation.set(sin(k * 9) * .22 * (1 - k), 0, cos(k * 8) * .18 * (1 - k)); }).then(() => { this.root.remove(m); m.geometry.dispose(); this.up--; done(); this.note(i, .10); wait(.10).then(() => this.note(i + 2, .06)); for (const o of this.crowd()) if (o !== q && random() < .6) o.glad = 2; });
  }
  // ---------------------------------------------------------------- something to sit on
  cushions() {
    const S = [['#b5422e', '#e8b04a'], ['#2f6f7c', '#f0d9a4'], ['#dca03c', '#f3e2b4'], ['#6a4a7a', '#e8b04a'], ['#4f8a5a', '#f0d9a4'], ['#c86a50', '#2f4a6a']], n = 10, skin = f => {      // two skins, sewn together round the edge, and stuffed
      const P = [], I = []; for (let a = 0; a <= n; a++) for (let b = 0; b <= n; b++) { const u = a / n * 2 - 1, w = b / n * 2 - 1, full = ((1 - abs(u) ** 2.6) * (1 - abs(w) ** 2.6)) ** .45; P.push(u * .27 * (1 - .10 * (1 - w * w)), .075 + f * full, w * .27 * (1 - .10 * (1 - u * u))); } for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) { const q = a * (n + 1) + b; I.push(...f > 0 ? [q, q + 1, q + n + 1, q + 1, q + n + 2, q + n + 1] : [q, q + n + 1, q + 1, q + 1, q + n + 1, q + n + 2]); } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); return g.toNonIndexed(); };
    const square = mergeGeometries([skin(.095), skin(-.07)]), round = new THREE.LatheGeometry([[.001, .004], [.20, .004], [.265, .035], [.285, .075], [.265, .118], [.20, .150], [.10, .160], [.045, .150], [.001, .146]].map(p => new THREE.Vector2(...p)), 18).toNonIndexed(); round.deleteAttribute('uv');
    this.pads = S.map(([a, b], j) => { const g = (j % 2 ? square : round).clone(), P = g.attributes.position, N = P.count, A = new THREE.Color(a), B = new THREE.Color(b), C = new Float32Array(N * 4); for (let t = 0; t < N; t += 3) { const u = (P.getX(t) + P.getX(t + 1) + P.getX(t + 2)) / 3, w = (P.getZ(t) + P.getZ(t + 1) + P.getZ(t + 2)) / 3, r = hypot(u, w), c = j % 2 ? max(abs(u), abs(w)) > .225 ? B : A : r > .262 || r < .05 ? B : A; for (let v = 0; v < 3; v++) C.set([c.r, c.g, c.b, .85], (t + v) * 4); } g.setAttribute('color', new THREE.BufferAttribute(C, 4)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(N * 2), 2)); const m = new THREE.InstancedMesh(g, this.cloth, 7); m.castShadow = false; m.receiveShadow = true; m.count = 0; m.frustumCulled = false; this.root.add(m); return m; });
    this.pop = new Float32Array(CIRCLE.length); this.flatK = new Float32Array(CIRCLE.length); this.O = new THREE.Object3D();
  }
  // the back rows are chairs, ever since. One for everybody who might
  settle_() { this.flat = FLAT; const X = this.chairs ??= new Chairs(this.G); this.placed ??= new Map(); for (let i = FLAT; i < CIRCLE.length; i++) { const s = CIRCLE[i]; s[3] = 'sitEdge'; s[4] = FLOOR + .47; if (!this.placed.has(i)) this.placed.set(i, X.add({ where: [s[0], FLOOR, s[1], s[2]], on: 0 })); } this.laid = -1; if (this.strays) return; this.strays = STRAYS.map(([x, z, yaw, from]) => X.add({ where: [x, this.G.W.ground.y(x, z, from), z, yaw] })); this.G.in.get('palace').then(r => r.thin?.(119)).catch(() => {}); }
  lay(dt) {
    const N = this.want(), snap = this.far > 36 || !!this.G.in.at; if (snap) this.n = N; else if ((this.layT = (this.layT || 0) - dt) < 0) { this.layT = .16; if (this.n < N) { this.n++; const s = this.G.sound; if (this.far < 18 && s.on) s.noise('lowpass', 420, 150, .10, .10 * smooth(18, 4, this.far)); } else if (this.n > N && !this.life.taken.has('circle' + (this.n - 1))) this.n--; }
    let move = this.n !== this.laid; const sat = this.sat ??= new Set(); if ((this.satT = (this.satT || 0) - dt) < 0) { this.satT = .15; sat.clear(); for (const q of this.crowd()) if (q.L.place === 'circle') sat.add(q.L.seat); if (this.seat >= 0 && this.G.player.seated) sat.add(this.seat); if (this.G.friends?.sat) sat.add(4); }
    for (let i = 0; i < this.pop.length; i++) { const w = i < this.n || this.big?.on && this.placed?.has(i) ? 1 : 0, p = this.pop[i], f = sat.has(i) ? 1 : 0, q = this.flatK[i]; if (p !== w) { this.pop[i] = snap ? w : w ? min(1, p + dt * 3.2) : max(0, p - dt * 5); move = true; } if (q !== f) { this.flatK[i] = snap ? f : f ? min(1, q + dt * 6) : max(0, q - dt * 1.6); move = true; } }
    if (!move) return; this.laid = this.n; if (this.placed) for (const [i, c] of this.placed) { const k = this.pop[i]; c.on = k > 0; c.s = k >= 1 ? 1 : max(.01, 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2); } const O = this.O, top = this.flat ?? CIRCLE.length; this.pads.forEach((m, j) => { let c = 0; for (let i = j; i < top; i += 6) { const k = this.pop[i]; if (k <= 0) continue; const [x, z, yaw] = CIRCLE[i], e = k >= 1 ? 1 : 1 + 2.2 * (k - 1) ** 3 + 1.2 * (k - 1) ** 2, f = this.flatK[i]; O.position.set(x, FLOOR + .012 + (1 - k) * .25, z); O.rotation.set(0, yaw + sin(i * 7.7) * .35, 0); O.scale.set(e * (1 + .05 * f), e * (1 - .42 * f), e * (1 + .05 * f)); O.updateMatrix(); m.setMatrixAt(c++, O.matrix); } m.count = c; m.instanceMatrix.needsUpdate = true; });
  }
  want() { if (this.exact !== undefined) return this.exact; const h = this.life.h; if (h < OPEN || h > SHUT && !this.crowd().length && !this.view) return 0; let top = 0; for (let i = 0; i < CIRCLE.length; i++) if (this.life.taken.has('circle' + i)) top = i + 1; return min(CIRCLE.length, max(this.life.freed ? 18 : 12, top + 4)); }
  free_() { const P = this.G.player.wp; let b = -1, bd = 1e9; for (let i = 0; i < this.n; i++) { if (this.life.taken.has('circle' + i)) continue; const d = hypot(P.x - CIRCLE[i][0], P.z - CIRCLE[i][1]); if (d < bd) { bd = d; b = i; } } return b; }
  // ---------------------------------------------------------------- who's here
  crowd() { const L = this.G.folk.list, out = []; for (const n in L) { const S = L[n].L; if (S && (S.place === 'circle' || S.place === 'teller') && !S.legs.length && !S.in && !L[n].hidden) out.push(L[n]); } return out; }
  // and who will be, if nobody stops them: everybody whose evening says so
  due() { const L = this.G.folk.list, D = this.dues; D.clear(); for (const k in L) if (L[k].L && DAYS[k]?.some(([h, p]) => p === 'circle' || p.startsWith('~circle') && this.life.met.has(k))) D.add(k); return D.size; }
  // and whether tonight there won't be enough to go round
  full() { const n = this.due(); return !this.life.freed && (this.nights >= 1 && n >= 14 || this.nights >= 3 && n >= 9); }
  // ---------------------------------------------------------------- sitting down
  async sit(i) {
    if (i < 0 || this.view) return; const { G, life } = this, { player: P, tamra: T, goat, sound } = G, s = CIRCLE[i], my = ++this.tok; G.visits.endCall(); if (P.ride) { G.dismount(); await wait(.1); } life.taken.set('circle' + i, 'tamra'); this.seat = i; P.frozen = true; G.input.carry(0, true); G.noStand = true; const c = G.camera; this.view = { t: 0, p: c.position.clone(), q: v3(0, 0, -1).applyQuaternion(c.quaternion).multiplyScalar(6).add(c.position), fov: c.fov }; this.zoom = this.wantZoom = 0; this.lx = this.ly = 0; G.cam.free(); await G.visits.glide(s[0], s[1], 1.9); if (this.tok !== my) return; P.vel.set(0, 0, 0); P.seated = true; T.act = this.pose(i); const y = P.pos.y; await over(.35, k => { P.yaw = dampAng(P.yaw, s[2], 13, 1 / 40); P.pos.y = y + (this.high(i) - y) * k; }); P.yaw = s[2]; if (goat.mode !== 'off') goat.goTo(TELLER[0] + 1.55, TELLER[1] - .45, 'lie', 1.0); sound.play('home');
    this.evening(my).catch(e => console.error(e));
  }
  pose(i) { return CIRCLE[i][3]; }
  high(i) { return CIRCLE[i][3] === 'listen' ? CIRCLE[i][4] + .055 : CIRCLE[i][4]; }
  // up again, whenever you like
  rise() {
    const { G, life } = this, { player: P, tamra: T, goat, sound } = G; if (!this.view) return; this.tok++; const talking = G.chatting === G.visits; if (talking) G.visits.hushUp(); this.asking = null; this.view = null; if (G.cam.shot?.home) G.cam.back(); P.seated = false; P.frozen = false; G.noStand = false; T.act = 'idle'; T.lookAt = null; T.face.set('calm'); T.over = null; P.pos.y = FLOOR + .03; life.taken.delete('circle' + this.seat); this.seat = -1; life.rate = this.big ? .15 : 1; this.wantZoom = 0; this.dim_ = 1; this.gone = this.crane = 0; if (!this.big) this.keep(false); const C = G.cam, c = G.camera.position; C.yaw = atan2(P.wp.x - c.x, P.wp.z - c.z); C.pitch = .18; C.lift = 0; goat.follow(); sound.play('town'); if (this.telling) { this.telling = 0; this.G.folk.list.dunya.p.act = 'sitEdge'; G.visits.speak('dunya sly: Off you go, then. It’ll *keep.*', { all: 1, aside: 1, out: 1 }); }
  }
  hurry(q, k) { for (const l of q.L?.legs || []) if (l.k === 'walk') l.k2 = k; }
  // nobody goes home in the middle
  keep(on) { for (const q of on ? this.crowd() : Object.values(this.G.folk.list)) if (q.L && (on || q.L.kept)) { q.L.held = q.L.kept = on ? 1 : 0; } }
  // the picture: all of them from behind, and her in front of them, and the lamps on top
  camera(dt, cam) {
    const v = this.view, C = this.G.cam, I = this.G.input, tall = cam.aspect < 1; v.t += dt; this.zoom = damp(this.zoom, this.wantZoom, .7, dt); this.lx = clamp(damp((this.lx || 0) - I.lx * 1.1, 0, .25, dt), -.75, .75); this.ly = clamp(damp((this.ly || 0) + I.ly * 1.1, 0, .25, dt), -.18, .5);
    const z = this.zoom, a = .87 + (this.seat < 0 ? 0 : clamp((CIRCLE[this.seat][2] - PI - .87) * .42, -.42, .42)) + this.lx + sin(this.t * .07) * .03, d = (tall ? 11.4 : 10.2) - z * (tall ? 3.6 : 3.8), hi = 8.15 - z * .95 + this.ly * 5, f = tall ? 56 - z * 8 : 42 - z * 4; V.set(TELLER[0] + sin(a) * d, hi, TELLER[1] + cos(a) * d); V2.set(TELLER[0] + sin(a) * (1.5 - z * 1.0), (tall ? 7.15 : 6.95) - z * .25, TELLER[1] + cos(a) * (1.5 - z * 1.0)); const k = smooth(0, 1.6, v.t); C.P.copy(v.p).lerp(V, k); C.T.copy(v.q).lerp(V2, k); if (this.crane > 0) { C.P.y += this.crane * 3.2; C.T.y += this.crane * 1.6; } C.snap = 1; C.apply(dt, v.fov / (tall ? 1 + (1 - cam.aspect) * .42 : 1) * (1 - k) + f * k);
  }
  // somebody's face, over the heads of the people in front
  close(q, text) {
    const { G } = this, H = q.p.b.head.o, h = H.getWorldPosition(v3(0, 0, 0)), y0 = q.p.root.rotation.y, w = G.tamra.b.head.o.getWorldPosition(v3(0, 0, 0)), b0 = atan2(w.x - h.x, w.z - h.z) - y0, a = y0 + clamp(atan2(sin(b0), cos(b0)), -.8, .8), O = []; this.eyes_ = { q, at: v3(h.x + sin(a) * 3, h.y + .02, h.z + cos(a) * 3) }; h.y += .1; for (const o of this.crowd()) if (o !== q) O.push(o.p.b.head.o.getWorldPosition(v3(0, 0, 0))); if (G.player.seated) O.push(G.tamra.b.head.o.getWorldPosition(v3(0, 0, 0))); if (G.goat.mode !== 'off') { const g = G.goat.pos, e = G.goat.yaw; for (const [f, y] of [[.5, .85], [.1, .5]]) O.push(Object.assign(v3(g.x + sin(e) * f, g.y + y, g.z + cos(e) * f), { big: 1.5 })); } let best = null; const hat = q.n === 'bahir' || q.n === 'daoud', d0 = hat ? 2.2 : q.p.h > 1.2 ? 1.8 : 1.55;
    for (const s of [-.55, .55, -.28, .28, -.9, .9, -1.25, 1.25]) for (const d of [d0, d0 * 1.3]) for (const u of [.03, .22, .42, .56]) { V2.set(sin(a + s), u, cos(a + s)); let bad = abs(s) * .45 + max(0, abs(s) - .56) * 1.3 + max(0, abs(a + s - y0) - 1.05) * 4 + u * 1.2 + (d - d0) * .5; const ex = h.x + V2.x * d, ez = h.z + V2.z * d; if (hypot(ex - TREE.x, ez - TREE.z) < 1.5) bad += 6; for (const o of O) { const k = clamp(((o.x - h.x) * V2.x + (o.y + .05 - h.y) * V2.y + (o.z - h.z) * V2.z) / (1 + u * u) / d) * d, r = hypot(h.x + V2.x * k - o.x, h.y + V2.y * k - o.y - .05, h.z + V2.z * k - o.z); const R = .42 * (o.big || 1); if (r < R) bad += (k > d * .6 ? 5 : 2.6) * (1 - r / (R + .08)); } if (!best || bad < best[0]) best = [bad, s, d, u]; }
    const [, s, d, u] = best; G.face(q.name, { side: s, turn: a, d, up: u, drop: hat ? -.02 : .10, fov: 25, secs: 2 + text.length * .06, push: .07, x: -.10 * Math.sign(s) }); G.cam.shot.home = 1;
  }
  say(src, o) { return this.G.visits.speak(src, { up: this.crowd(), out: 1, near: (q, t) => this.close(q, t), on: d => this.direct(d), all_: e => this.chorus(e), ...o }); }
  async direct([a, b]) {
    const { G } = this; if (a === 'hill') { this.hill(); return; } if (a === 'wide') { this.wantZoom = 0; this.dim_ = 1; if (G.cam.shot?.home) G.cam.back(); return; } if (a === 'low') { this.wantZoom = 1; this.dim_ = .30; G.sound.play(null); return; } if (a === 'ask') return this.ask(b); if (a === 'parrot') return this.parrot();
  }
  hill() { const { G } = this, tall = G.camera.aspect < 1; G.cam[tall ? 'tall' : 'cut']([-9, 13.6, -24], [tall ? 5 : 3.6, 25, -112], [-8.6, 14.4, -26.5], [tall ? 5.4 : 4.2, 26.6, -112], 7, tall ? 27 : 19); G.cam.shot.home = 1; G.visits.held = 1; }
  // everybody at once. Each of them means it
  chorus(e) { const s = this.G.sound, C = this.crowd(), up = e.mood === 'glad' ? 'laugh' : 'up'; for (const q of C) if (q.n !== 'jiddo' && q.n !== 'dunya') this.jolt(q, up, 1.3 + random() * .5, random() * .22); this.jolt({ p: this.G.tamra }, up, 1.4, .05); let t = 0, n = 0; until(dt => { t += dt; if (t > n * .06) { n++; s.say(.55 + random() * 1.2, .75, 1e7 + performance.now() * 2 + n * 200); s.lastSpeech = 0; } return t > min(.9, .2 + e.text.length * .05); }); return this.G.say('Everybody', e.text, e.mood, {}); }
  // the old man hears every word, he says
  nod(q, dt) { const up = q.talk === 2; q.napK = damp(q.napK ?? 1, up ? 0 : 1, up ? 9 : 1.2, dt); if (!up && q.napK > .5) q.mien = 'sleep'; if (!q.nap) { q.nap = T => { const k = q.L.place === 'circle' && !q.L.legs.length ? q.napK : 0; if (k < .01) return; const b = sin(this.t * 1.1); T.hdX += (.52 + .05 * b) * k; T.spX += (.12 + .02 * b) * k; T.hdZ += .12 * k; }; } q.p.over ??= q.nap; }
  // something you do sitting down, on top of whatever you were doing
  jolt(q, how, secs, late = 0) { const p = q.p, was = p.over, J = p.jolt_ = {}; let t = -late; p.over = (T, tt, dt) => { was?.(T, tt, dt); const k = t < 0 ? 0 : smooth(0, .12, t) * smooth(secs, secs - .35, t); if (k <= 0) return; const L = (a, b) => a + (b - a) * k, w = sin(t * 11) * .16; if (how === 'up') { T.aLx = L(T.aLx, -2.2 + w); T.aRx = L(T.aRx, -2.25 - w); T.aLz = L(T.aLz, .45); T.aRz = L(T.aRz, -.45); T.eL = L(T.eL, .5); T.eR = L(T.eR, .5); T.hdX = L(T.hdX, -.16); T.spX = L(T.spX, -.04); } else if (how === 'laugh') { T.spX = L(T.spX, .16 + .07 * sin(t * 15)); T.hdX = L(T.hdX, -.22 + .05 * sin(t * 15)); } else if (how === 'jump') { T.hy += .10 * k * smooth(.5, .1, t); T.aLx = L(T.aLx, -1.0); T.aRx = L(T.aRx, -1.0); T.eL = L(T.eL, 1.9); T.eR = L(T.eR, 1.9); T.spX = L(T.spX, -.12); } else if (how === 'nod') { T.hdX = L(T.hdX, .5); T.spX = L(T.spX, .28); } }; until(dt => { t += dt; if (t < secs) return false; if (p.jolt_ === J) p.over = was || null; return true; }); }
  // ---------------------------------------------------------------- your turn
  async ask(what) {
    const { G } = this, { sound, tamra: T } = G, my = this.tok, A = { wind: ['Be the wind', 'T glad: *Whoooooo…*', 'sami proud: *WHOOOOO!*'], guess: ['Guess', 'T proud: …A *goat.*', ''], knock: ['Knock', '', ''], bleat: ['Bleat', 'T glad: *Mehhh!*', 'sami glad: *MEHHH!*'] }[what]; if (!A) return; let got = 0; this.asking = { label: A[0], yes: () => { got = 1; } }; let t = 0; await until(dt => (t += dt) > 6.5 || got || this.tok !== my); this.asking = null; if (this.tok !== my) return;
    if (what === 'knock') { if (got) { T.act = 'listen'; this.jolt({ p: T }, 'nod', .9); } for (let i = 0; i < 3; i++) { sound.knock(1); await wait(.24); } for (const q of this.crowd()) if (q.n !== 'jiddo' && q.n !== 'dunya') this.jolt(q, 'jump', .9, random() * .08); sound.play(null); await wait(1.1); return; }
    if (what === 'wind') { sound.whoosh(.12); wait(.35).then(() => sound.whoosh(.10)); this.gust = 1; } const line = got ? A[1] : A[2]; if (line) await this.say(line, { nest: 1 }); if (this.tok !== my) return; if (what === 'wind') { for (const n of ['mimi', 'sami', 'zuzu', 'karim', 'sitti']) { const q = G.folk.list[n]; if (q.L.place === 'circle') this.jolt(q, 'up', 1.2, random() * .3); } sound.whoosh(.16); await wait(.6); } if (what === 'guess' && got) { sound.bleat(.12); await this.say('all glad: *HA!*', { nest: 1 }); } if (what === 'bleat') sound.bleat(.14);
  }
  // ---------------------------------------------------------------- one evening, from the first cushion to the last yawn
  async evening(my) {
    const { G, life } = this, V_ = G.visits, L = G.folk.list, live = () => this.tok === my && G.player.seated, done = () => this.last === life.days; let t = 0, quiet = 1.2;
    if (this.big && ['last', 'story'].includes(this.big.phase)) { await this.big.ending(my); if (!live()) return; this.nights++; this.last = life.days; V_.save(); this.keep(false); await wait(5); life.rate = 1; }
    else if (!done()) {
      // people are still finding their feet
      const late = () => { let any = this.up; for (const n in L) { const q = L[n], S = q.L; if (!S || S.place !== 'circle' && S.place !== 'teller' || !S.legs.length) continue; any = 1; this.hurry(q, life.unseen(q, G.camera) ? 4.2 : 1.35); } return any; }; life.rate = life.h < 19.8 ? 2.4 : 1;
      // dusk goes by while you sit there, and nobody wants to miss the beginning: whoever is late steps out a bit
      while (live() && !(t > 2.6 && !late() && (life.h > 19.86 || t > 40) && L.dunya.L.place === 'teller')) { await until(dt => { t += dt; quiet -= dt; if (life.h > 19.8) life.rate = 1; const l = late(); return !live() || quiet < 0 || t > 2.6 && !l && life.h > 19.86; }); if (!live()) { for (const n in L) this.hurry(L[n], 1); return; } if (quiet < 0) { const n = this.fresh_; this.fresh_ = null; const c = n ? this.once('comes', COMES) : this.chat(); if (c) await this.say(c, { aside: !n }); quiet = n ? 1.2 : 2.2; } if (t > 60) break; }
      if (!live()) return; this.keep(true); life.rate = .16;
      // whoever is here for the first time has something to say
      const here = new Set(this.crowd().map(q => q.n)), need = s => [...new Set(read(s).map(e => e.who).filter(w => w && w !== 'T' && w !== 'H' && w !== 'all'))], best = X => !X?.tale ? null : need(X.tale).every(n => here.has(n)) ? X.tale : X.tale1 && need(X.tale1).every(n => here.has(n)) ? X.tale1 : !X.tale1 && here.has(need(X.tale)[0]) ? X.tale : null; let told = 0;
      for (const h of this.hung) { const line = this.told.has(h) || told > 2 ? null : best(TALK[h]); if (!line) continue; told++; await wait(.5); if (!live()) return; this.wantZoom = .45; await this.say(line); if (!live()) return; this.told.add(h); if (line === TALK[h].tale && (h === 'samira' || h === 'amina')) this.told.add('samira'), this.told.add('amina'); }
      this.wantZoom = .3; await wait(.7); if (!live()) return; if (this.story) { await this.story(my); if (!live()) return; } else {
        const end = life.freed && this.owed && here.has('bahir'), src = end ? ENDING : life.freed ? AFTER[this.after % AFTER.length](here) : SERIAL[min(this.serial, SERIAL.length - 1)](here, life.met.has('bahir')); this.telling = 1; L.dunya.p.act = 'tell'; await this.say(src, end ? { on: d => d[0] === 'up' ? Climb.prototype.crane.call({ C: this, G }) : this.direct(d) } : undefined); if (!live()) return; this.telling = 0; L.dunya.p.act = 'sitEdge'; if (end) this.owed = 0; else if (life.freed) this.after++; else this.serial++; }
      this.nights++; this.last = life.days; V_.save(); this.keep(false); this.wantZoom = 0; this.dim_ = 1; G.sound.play('home'); life.rate = 1; await wait(1.4);
    }
    // and then there's no hurry at all
    if (!live()) return; life.rate = 1; await until(dt => (t += dt, !live() || (quiet -= dt) < -4)); if (!live()) return; life.rate = 2.6; const T = G.tamra; T.face.set('sleepy'); await this.say(this.once('zz', ['T sleepy: I’m not *asleep.* I’m *listening.*', 'T sleepy: Five more *minutes.*', 'T sleepy: …what happened to the *whale*…']), { aside: 1 }); if (!live()) return; let k = 0; T.over = TT => { TT.hdX += .42 * k + .06 * sin(this.t * 1.1) * k; TT.spX += .22 * k; TT.hdZ += .16 * k; }; t = 0; await until(dt => { t += dt; k = smooth(.5, 4, t); if (t > 3) T.face.set('sleep'); return !live() || t > 7; }); if (!live()) return; await this.sleep(my);
  }
  // from over the wall, in the dark
  async parrot() { const { G } = this; if (G.cam.shot?.home) G.cam.back(); this.wantZoom = 0; G.sound.squawk(.12); await wait(.35); this.turned = 3.4; await G.say('Parrot', 'CLOSING AT HIGH TIDE! LAST FIGS! *LAST FIGS!*', 'glad', { vol: .7 }); G.sound.squawk(.05); }
  // They go home. The lamps go out one at a time, the last one first, and it turns out it was a tune after all
  async sleep(my) {
    const { G, life } = this, T = G.tamra, s = G.sound, n = this.hung.length, secs = clamp(4.2 + n * .30, 5, 10.5), live = () => this.tok === my && G.player.seated; let left = 23.35 - life.h; if (left < 0) left += 24; if (left > 8) left = .1; s.play(null); s.crickets?.(4); life.rate = clamp(left * 26 / (secs + 1.5), 1, 9); this.dim_ = 1; let t = 0;
    await until(dt => { t += dt; const k = clamp(t / secs); this.crane = smooth(0, 1, k); this.wantZoom = -.12 * k; this.gone = min(n - 1, floor(max(0, (t - 1.6) / (secs - 1.6)) ** .8 * n)); return !live() || k >= 1; });
    if (!live()) { this.gone = 0; this.crane = 0; return; } await wait(.7); if (!live()) { this.gone = 0; this.crane = 0; return; } this.wantZoom = 0; await G.stage.iris(false, 1.5); if (this.tok !== my) { this.gone = 0; this.crane = 0; return void G.stage.iris(true, .5); } await G.visits.wake({ day: life.days + (life.h > 12 ? 1 : 0), carried: 1 });
  }
  // it's morning, and nobody's here
  dawn() {
    const { G, life } = this, P = G.player, T = G.tamra; this.tok++; if (G.chatting === G.visits) G.visits.hushUp(); this.asking = null; if (this.view) { this.view = null; if (G.cam.shot?.home) G.cam.back(); } if (this.seat >= 0) life.taken.delete('circle' + this.seat); this.seat = -1; P.seated = false; T.over = null; T.lookAt = null; if (this.telling) { this.telling = 0; G.folk.list.dunya.p.act = 'idle'; } this.big?.leave(); this.keep(false); this.zoom = this.wantZoom = 0; this.dim = this.dim_ = 1; this.crane = this.gone = this.turned = 0; this.bigDay = undefined;
  }
  once(k, L) { const i = this.nth[k] = (this.nth[k] ?? -1) + 1; return L[i % L.length]; }
  chat() { const here = new Set(this.crowd().map(q => q.n)), C = CHAT.filter(([w, s]) => !(this.said ??= new Set()).has(s) && w.every(n => here.has(n))); if (!C.length) return null; const c = C[floor(random() * C.length)]; this.said.add(c[1]); return c[1]; }
  // ---------------------------------------------------------------- every moment
  tick(dt) {
    const { G, life } = this, P = G.player.wp; this.t += dt; this.far = hypot(P.x - TREE.x, P.z - TREE.z); this.dim = damp(this.dim, this.dim_ ?? 1, 1.2, dt); this.shine(dt); this.lay(dt); this.halo.material.uniforms.px.value = G.W.pxH; { const b = this.beacon, c = G.camera.position, d = hypot(c.x - 6.3, c.z + 119); b.material.opacity = .85 * life.glow[24]; b.visible = b.material.opacity > .02 && !G.in.at; b.scale.setScalar(clamp(d * .05, 3, 8)); }
    // put down where they already were: nobody saw them bring it
    if ((this.lookT = (this.lookT || 0) - dt) < 0) { this.lookT = .4; for (const q of this.crowd()) { const n = HOME[q.n] || q.n; if (LAMP[n] && !this.hung.includes(n) && !this.coming[n]) this.hang(n, null); } for (const n in this.coming) { const S = G.folk.list[this.coming[n]].L; if (S.place !== 'circle') delete this.coming[n]; } }
    // what the lamps do to people's faces
    const lit = this.on * smooth(25, 13, this.far) * (G.in.at ? 0 : 1); if (lit > .01) { G.lampAt = this.lampAt; G.lampOn = (.34 + .035 * min(12, this.hung.length)) * lit * (.55 + .45 * this.dim); this.mine = 1; } else if (this.mine) { this.mine = 0; G.lampAt = null; G.lampOn = 0; }
    if (life.h > 18.4 && life.h < 20.3 && this.bigDay !== life.days && !G.in.at) { this.bigDay = life.days; this.sit_ = 0; if (this.full() && !this.big) this.big = new Climb(this); } if (this.big) { if (this.big.phase === 'wait') { this.due(); if (life.h > 20.95 || life.h < 18) { this.big.stop(); } } this.big?.tick(dt); } this.chairs?.tick(dt);
    if (this.gust > 0) { this.gust = max(0, this.gust - dt * .45); } this.glass.uniforms.swayK.value = 1 + (this.gust || 0) * 5;
    // and where everybody's looking
    const spk = G.chatting === G.visits ? G.visits.who_ : null, tell = G.folk.list.dunya; if (this.far < 40 && !G.in.at) { const C = this.crowd(), S = spk && C.includes(spk) ? spk : G.chatting === G.visits && this.view ? null : tell.L?.place === 'teller' ? tell : null, T = G.tamra; (S ? S.p : T).b.head.o.getWorldPosition(HEAD); HEAD.y += .08; const turned = this.turned > 0; if (turned) { this.turned -= dt; HEAD.set(-2, 9.5, -64); } for (const q of C) { q.stare = !turned && (q === S || this.far > 14 && q === tell) ? null : (q.stare_ ??= v3(0, 0, 0)).copy(HEAD); if (q === S && !this.view && !turned) q.stare = null; if (!turned && this.eyes_?.q === q && G.cam.shot?.home) q.stare = this.eyes_.at; if (q.glad > 0) q.glad -= dt; q.mien = q.glad > 0 ? 'glad' : this.telling && this.wantZoom > .6 ? 'wonder' : 'happy'; if (q.n === 'jiddo') this.nod(q, dt); } if (this.view) T.lookAt = turned || S && S.p !== T ? HEAD : tell.L?.place === 'teller' ? tell.p.b.head.o.getWorldPosition(this.tl ??= v3(0, 0, 0)) : null; }
    if (this.view) { const I = G.input; G.player.pos.y = this.high(this.seat); if (hypot(I.mx, I.my) > .45) { if ((this.push = (this.push || 0) + dt) > .12 && G.player.seated) { this.push = 0; this.rise(); } } else this.push = 0; } this.onTick?.(dt);
  }
}
