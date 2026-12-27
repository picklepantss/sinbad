// What a light is for. With every lamp that comes home, one more ship finds its way in, and the town hangs up one more line
// of flags and lamps to say it has been seen.
//   harbour.stage(n)    as it is with so many lamps home, one to seven
import * as THREE from 'three';
import { model } from './world.js';
import { clamp, smooth, lerp } from './body.js';
const { sin, cos, PI, hypot, abs, min, max, random, floor, atan2 } = Math, V = new THREE.Vector3(), v3 = (x, y, z) => new THREE.Vector3(x, y, z), C = h => new THREE.Color(h);
// who, where she lies, which way round, how far out she sits
const SHIPS = [['saffron', -31, 47, 1.9, .55], ['rust', 88, 52, -1.2, .62], ['indigo', -9, 24.5, .5, .45], ['saffron', 70, 88, 2.6, .55], ['rust', -74, 78, .9, .62], ['indigo', 43, 11.5, 1.75, .45], ['saffron', 112, 22, -.4, .55], ['rust', -38, 118, 2.2, .62]], LONG = { saffron: 12.5, rust: 18, indigo: 10.5 }, WIDE = { saffron: 1.9, rust: 2.5, indigo: 1.45 };
// two that never stop here. They just like to be seen going past
const PAST = [['rust', 430, 2.6], ['saffron', 610, -2.0]];
// where the lines hang: on the houses, and on the poles along the water. And which goes up when
const WALL = [[-28.6, 6.6, -12.95], [-16.6, 7.6, -12.95], [-.6, 8.2, -12.95], [9.6, 7.1, -12.95], [23.4, 7.9, -12.95], [31.4, 6.3, -12.95]], POLE = [[-20.6, -1.95], [-9.6, -1.95], [5.6, -1.95], [16.8, -1.95], [27.6, -1.95]], LINES = [[2, 1], [2, 2], [1, 1], [3, 2], [1, 0], [3, 3], [4, 3], [0, 0], [4, 4], [5, 4]], UP = [0, 2, 3, 4, 6, 7, 8, 10];
const FLAG = ['#e9a93a', '#c4502f', '#efe0c0', '#2f8f86', '#efe0c0'].map(C);
export class Harbour {
  constructor(G) {
    this.G = G; const W = this.W = G.W; this.n = 0; this.t = 0; this.g = new THREE.Group(); W.scene.add(this.g); this.ships = []; this.lines = []; this.posts = []; const night = [];
    this.poles = POLE.map(([x, z]) => { const y = W.ground.y(x, z, 4), o = this.mesh(b => { b.tube([v3(x, y - .2, z), v3(x, y + 5.3, z)], .075, .05, C('#7a563c')); b.ball(v3(x, y + 5.42, z), .13, C('#e0a640')); }); return { x, y, z, o, top: v3(x, y + 5.2, z), post: { x, z, r: .16, top: y + 5 } }; });
    LINES.forEach(([a, b], k) => { const A = v3(...WALL[a]), B = this.poles[b].top, lamps = [], o = this.mesh(q => { const n = 26, sag = 1.0, P = [...Array(n + 1)].map((_, i) => { const u = i / n; return v3().lerpVectors(A, B, u).add(V.set(0, -sag * 4 * u * (1 - u), 0)); }); q.tube(P, .012, .012, C('#6d5a48'), 3, i => .30 * sin(PI * i / n)); for (let i = 1; i < n; i++) { const p = P[i], u = i / n, s = .30 * sin(PI * u); if (i % 5 === 3) { const c = v3(p.x, p.y - .24, p.z); q.tube([p, c], .006, .006, C('#6d5a48'), 3, () => s); q.ball(c, .105, C('#ffdf9a'), s, 1); q.ball(v3(c.x, c.y + .10, c.z), .05, C('#b98a3e'), s); lamps.push([c.x, c.y, c.z, .55]); } else q.flag(p, P[min(n, i + 1)], .17, .40, FLAG[(i + k * 2) % 5], s); } }); this.lines.push({ o, lamps, pole: b, night: this.glow(this.g, lamps) }); });
    model('ships').then(m => {
      const src = {}; for (const o of m.scene.children) src[o.name] = o; const make = n => { const o = src[n].clone(), g = new THREE.Group(); o.position.set(0, 0, 0); o.material = W.wood; o.castShadow = o.receiveShadow = true; g.add(o); g.visible = false; this.g.add(g); g.userData.lamp = this.glow(g, m.marks['_lamps_' + n]); return g; };
      for (const [n, x, z, h, lift] of SHIPS) { const g = make(n), L = LONG[n]; this.ships.push({ g, n, x, z, h, lift, L, on: 0, posts: [-2, -1, 0, 1, 2].map(i => ({ x: x + sin(h) * i * L * .19, z: z + cos(h) * i * L * .19, r: WIDE[n] * (1 - abs(i) * .17), top: 3.4, big: 1 })) }); }
      this.past = PAST.map(([n, z, v], i) => { const g = make(n); g.visible = true; g.children[0].castShadow = false; return { g, z, v, x: (i ? 1 : -1) * (120 + random() * 160) }; }); this.stage(this.n);
    }).catch(e => console.warn(e));
    // kites, off the roofs, on the afternoons nobody has gone sledding
    this.kites = [[-24, 9.6, -17, -34, 27, -38, '#c4502f', '#efe0c0'], [11, 8.6, -17, 5, 31, -44, '#e9a93a', '#2f8f86'], [-9.6, 11.8, -51, -26, 34, -66, '#33508c', '#efe0c0']].map(([ax, ay, az, x, y, z, c1, c2], i) => { const g = new THREE.Group(), o = this.mesh(q => { const p = [v3(0, .95, 0), v3(.62, .22, .08), v3(0, -.85, 0), v3(-.62, .22, .08)], m = v3(0, .22, -.02); for (let k = 0; k < 4; k++) q.tri(p[k], p[(k + 1) % 4], m, C(k % 2 ? c2 : c1)); q.tube([p[0], p[2]], .02, .02, C('#6d4a34'), 4); q.tube([p[1], p[3]], .02, .02, C('#6d4a34'), 4); }, 0); g.add(o); const tail = [...Array(9)].map((_, k) => { const b = this.mesh(q => { q.tri(v3(0, 0, 0), v3(.17, .09, 0), v3(.17, -.09, 0), C(k % 2 ? c1 : c2)); q.tri(v3(0, 0, 0), v3(-.17, -.09, 0), v3(-.17, .09, 0), C(k % 2 ? c1 : c2)); }, 0); this.g.add(b); return b; }); const line = new THREE.Line(new THREE.BufferGeometry().setAttribute('position', new THREE.Float32BufferAttribute(new Float32Array(20 * 3), 3)), new THREE.LineBasicMaterial({ color: '#f4ead2', transparent: true, opacity: .55 })); line.frustumCulled = false; this.g.add(g, line); return { g, tail, line, a: v3(ax, ay, az), b: v3(x, y, z), p: v3(ax, ay, az), up: 0, i }; });
  }
  // a little builder, in the same paint as everything else
  mesh(f, sun = 1) {
    const P = [], K = [], U = [], I = [], put = (p, c, s = 0, g = 0) => { P.push(p.x, p.y, p.z); K.push(c.r, c.g, c.b, 0); U.push(s, g); return P.length / 3 - 1; };
    const b = { tri: (p, q, r, c, s = 0, g = 0) => I.push(put(p, c, s, g), put(q, c, s, g), put(r, c, s, g)), ball: (p, r, c, s = 0, g = 0) => { const R = 5, S = 7, o = []; for (let i = 0; i <= R; i++) for (let j = 0; j <= S; j++) { const a = PI * i / R, e = 2 * PI * j / S; o.push(put(v3(p.x + r * sin(a) * cos(e), p.y + r * 1.15 * cos(a), p.z + r * sin(a) * sin(e)), c, s, g)); } for (let i = 0; i < R; i++) for (let j = 0; j < S; j++) { const a = o[i * (S + 1) + j], d = o[(i + 1) * (S + 1) + j]; I.push(a, a + 1, d, a + 1, d + 1, d); } },
      tube: (L, r0, r1, c, n = 6, s = () => 0) => { let was = null; L.forEach((p, i) => { const d = v3().subVectors(L[min(L.length - 1, i + 1)], L[max(0, i - 1)]).normalize(), x = v3().crossVectors(d, abs(d.y) > .9 ? v3(1, 0, 0) : v3(0, 1, 0)).normalize(), y = v3().crossVectors(d, x), r = lerp(r0, r1, i / (L.length - 1)), now = [...Array(n)].map((_, j) => put(v3().copy(p).addScaledVector(x, cos(j / n * 2 * PI) * r).addScaledVector(y, sin(j / n * 2 * PI) * r), c, s(i))); if (was) for (let j = 0; j < n; j++) { const k = (j + 1) % n; I.push(was[j], was[k], now[j], was[k], now[k], now[j]); } was = now; }); },
      flag: (p, q, w, h, c, s) => { const d = V.subVectors(q, p).normalize().clone(), a = v3().copy(p).addScaledVector(d, -w * .5 + .1), e = v3().copy(p).addScaledVector(d, w * .5 + .1), t = v3().copy(p).addScaledVector(d, .1); t.y -= h; I.push(put(a, c, s), put(e, c, s), put(t, c, min(.9, s + .28))); } };
    f(b); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 4)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); g.computeBoundingSphere(); const o = new THREE.Mesh(g, this.W.wood); o.castShadow = o.receiveShadow = !!sun; this.g.add(o); return o;
  }
  glow(g, L) { const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(L.flatMap(l => l.slice(0, 3)), 3)); q.setAttribute('k', new THREE.Float32BufferAttribute(L.map(l => l[3]), 1)); const p = new THREE.Points(q, this.W.lampMat()); p.frustumCulled = false; p.renderOrder = 5; g.add(p); return p; }
  stage(n) {
    this.n = n; const G = this.W.ground, B = this.W.boat.blocks; G.posts = G.posts.filter(p => !this.posts.includes(p)); this.posts = []; this.ships.forEach((s, i) => { s.on = i < n + 1; s.g.visible = !!s.on && n > 0; if (s.g.visible) this.posts.push(...s.posts); }); for (const p of this.past || []) p.g.visible = n > 0;
    this.lines.forEach((l, i) => { l.on = i < UP[min(7, n)]; l.o.visible = l.night.visible = l.on; }); this.poles.forEach((p, i) => { p.o.visible = this.lines.some(l => l.on && l.pole === i); if (p.o.visible) this.posts.push(p.post); }); G.posts.push(...this.posts);
  }
  tick(dt) {
    const { W, G } = this, t = this.t += dt, e = W.eye, h = G.life?.h ?? 12, dark = h > 17.6 || h < 6; for (const s of this.ships) if (s.g.visible) W.float(s.g, s.x, s.z, s.h + sin(t * .13 + s.x) * .05, s.L * .36, s.lift);
    for (const p of this.past || []) { p.x += p.v * dt; if (abs(p.x) > 520) p.x = -p.x; W.float(p.g, p.x, p.z, p.v > 0 ? PI / 2 : -PI / 2, 6, .6); p.g.visible = this.n > 0 && (G.mode === 'walk' || G.mode === 'fly'); }
    const up = h > 14.6 && h < 18.4 && !G.trays?.today && !G.in.at && this.n > 0; for (const k of this.kites) this.kite(k, up, dt, t);
  }
  kite(k, up, dt, t) {
    k.up = clamp(k.up + (up ? dt / 9 : -dt / 6)); const on = k.up > .01; k.g.visible = k.line.visible = on; for (const b of k.tail) b.visible = on; if (!on) return; const s = t * .5 + k.i * 2.3, e = smooth(0, 1, k.up), x = lerp(k.a.x, k.b.x + sin(s) * 4.4 + sin(s * 2.3) * 1.3, e), y = lerp(k.a.y, k.b.y + sin(s * 2 + 1) * 1.7 + sin(s * 3.1), e), z = lerp(k.a.z, k.b.z + cos(s * .7) * 2.4, e), v = V.set(x - k.p.x, y - k.p.y, z - k.p.z); k.p.set(x, y, z); k.vx = lerp(k.vx || 0, v.x / max(.001, dt), min(1, dt * 3)); k.vy = lerp(k.vy || 0, v.y / max(.001, dt), min(1, dt * 3)); k.g.position.copy(k.p); k.g.rotation.set(-.55, atan2(k.a.x - x, k.a.z - z), clamp(k.vx * .16, -.7, .7) + sin(t * 5.2 + k.i) * .04, 'YXZ');
    // the tail does what the kite did a moment ago
    const H = k.trail ??= []; k.tT = (k.tT || 0) - dt; if (k.tT <= 0) { k.tT = .07; H.unshift(k.p.clone().add(V.set(0, -.85, 0))); if (H.length > 14) H.pop(); } let q = V.copy(k.p); q.y -= .9; let px = q.x, py = q.y, pz = q.z; k.tail.forEach((b, i) => { const w = H[min(H.length - 1, i)] || k.p, tx = lerp(px, w.x, .35) + sin(t * 4 - i * .8) * .10 * i * .3, tz = lerp(pz, w.z, .35), ty = py - .42; b.position.set(tx, ty, tz); b.rotation.set(0, k.g.rotation.y, sin(t * 6 - i) * .6); px = tx; py = ty; pz = tz; });
    const A = k.line.geometry.attributes.position; for (let i = 0; i < 20; i++) { const u = i / 19; A.setXYZ(i, lerp(k.a.x, k.p.x, u), lerp(k.a.y, k.p.y + .2, u) - sin(PI * u) * 2.2 * (1 - .4 * u), lerp(k.a.z, k.p.z, u)); } A.needsUpdate = true;
  }
}
