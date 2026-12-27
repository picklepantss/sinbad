// Every door in town opens. Behind each one there is a bit of passage, a rug, a lamp and a curtain at the far end,
// which is as much of anybody's house as you can see from the street.
import * as THREE from 'three';
import { holes, room } from './paint.js';
import { damp, clamp, smooth } from './body.js';
const { sin, cos, PI, abs, hypot, max, min, sqrt } = Math, V = new THREE.Vector3();
const C = h => new THREE.Color(h);
// a pile of painted quads: position, colour, lamp warmth (alpha), daylight (u) and glow (v)
class Pile {
  constructor() { this.P = []; this.N = []; this.K = []; this.U = []; }
  quad(a, b, c, d, col, lamp, win, glow = 0, nu = 1, nv = 1) {
    const L = (p, q, t) => p.map((x, i) => x + (q[i] - x) * t), at = (u, v) => L(L(a, b, u), L(d, c, u), v), n = V.set(b[0] - a[0], b[1] - a[1], b[2] - a[2]).clone().cross(new THREE.Vector3(d[0] - a[0], d[1] - a[1], d[2] - a[2])).normalize(), f = (q, p) => typeof q === 'function' ? q(p, n) : q;
    for (let i = 0; i < nu; i++) for (let j = 0; j < nv; j++) { const q = [at(i / nu, j / nv), at((i + 1) / nu, j / nv), at((i + 1) / nu, (j + 1) / nv), at(i / nu, (j + 1) / nv)]; for (const k of [0, 1, 2, 0, 2, 3]) { const p = q[k], w = f(col, p); this.P.push(...p); this.N.push(n.x, n.y, n.z); this.K.push(w.r, w.g, w.b, f(lamp, p)); this.U.push(f(win, p), f(glow, p)); } } }
  mesh(mat) { const g = new THREE.BufferGeometry(), S = (n, a, k) => g.setAttribute(n, new THREE.Float32BufferAttribute(a, k)); S('position', this.P, 3); S('normal', this.N, 3); S('color', this.K, 4); S('uv', this.U, 2); const m = new THREE.Mesh(g, mat); m.receiveShadow = true; return m; }
}
function passage(shell, cloth) {
  const X = .74, Y0 = .125, Y1 = 2.75, Z = -2.35, L = [0, 2.02, -1.0], g = new THREE.Group(), p = new Pile(), q = new Pile();
  const lamp = (a, n) => { const d = V.set(L[0] - a[0], L[1] - a[1], L[2] - a[2]), r = d.length(); return clamp((.25 + .75 * max(0, d.dot(n) / r)) * 1.25 / (1 + r * r * .55)); }, day = a => .62 * clamp(1 + a[2] / 2.5) ** 1.5, wall = a => C('#d9bd93').multiplyScalar(.62 + .38 * clamp((a[1] - .1) / 1.4)), dado = C('#9c5b45');
  for (const s of [-1, 1]) { const a = [s * X, Y0, 0], b = [s * X, Y0, Z], c = [s * X, Y1, Z], d = [s * X, Y1, 0], e = y => [[s * X, y, 0], [s * X, y, Z]]; const [l0, l1] = e(Y0), [m0, m1] = e(1.0), [h0, h1] = e(1.06); s > 0 ? (p.quad(l0, l1, m1, m0, dado, lamp, day, 0, 5, 2), p.quad(m0, m1, h1, h0, C('#e3b458'), lamp, day, 0, 5), p.quad(h0, h1, c, d, wall, lamp, day, 0, 6, 4)) : (p.quad(l1, l0, m0, m1, dado, lamp, day, 0, 5, 2), p.quad(m1, m0, h0, h1, C('#e3b458'), lamp, day, 0, 5), p.quad(h1, h0, d, c, wall, lamp, day, 0, 6, 4)); }
  p.quad([-X, Y0, 0], [X, Y0, 0], [X, Y0, Z], [-X, Y0, Z], C('#a8846a'), lamp, day, 0, 3, 6); p.quad([-X, Y1, Z], [X, Y1, Z], [X, Y1, 0], [-X, Y1, 0], C('#7a5238'), lamp, day, 0, 3, 5); p.quad([-X, Y0, Z], [X, Y0, Z], [X, Y1, Z], [-X, Y1, Z], C('#3a2430'), .05, 0);
  // the lamp: brass, with a flame in it
  for (let i = 0; i < 6; i++) { const a = i * PI / 3, b = a + PI / 3, r = .085, R = (t, y, k) => [L[0] + cos(t) * r * k, L[1] + y, L[2] + sin(t) * r * k]; p.quad(R(b, -.10, .7), R(a, -.10, .7), R(a, .08, 1), R(b, .08, 1), C('#ffd98c'), 1, 0, 1); p.quad(R(b, .08, 1), R(a, .08, 1), R(a, .17, .15), R(b, .17, .15), C('#a8732e'), .5, .1); } p.quad([-.008, L[1] + .16, L[2]], [.008, L[1] + .16, L[2]], [.008, Y1, L[2]], [-.008, Y1, L[2]], C('#5b3a30'), .2, .1);
  // the runner, and the curtain at the end, tied back on one side
  const mid = C('#ffffff'), rim = C('#e9c98f'); q.quad([-.42, Y0 + .012, -.10], [.42, Y0 + .012, -.10], [.42, Y0 + .012, Z + .15], [-.42, Y0 + .012, Z + .15], rim, lamp, day, 0, 1, 5); q.quad([-.34, Y0 + .02, -.20], [.34, Y0 + .02, -.20], [.34, Y0 + .02, Z + .15], [-.34, Y0 + .02, Z + .15], mid, lamp, day, 0, 1, 6);
  for (let i = 0; i < 16; i++) { const x0 = -X + i * X / 8, x1 = x0 + X / 8, z = x => Z + .20 + .05 * sin(x * 21), low = x => Y0 + .03 + (x > .05 ? 1.0 * smooth(.05, .5, x) : 0), k = .72 + .28 * cos(x0 * 21 + .6); q.quad([x0, low(x0), z(x0)], [x1, low(x1), z(x1)], [x1, Y1, z(x1)], [x0, Y1, z(x0)], C('#ffffff').multiplyScalar(k), lamp, day, 0, 1, 5); }
  g.add(p.mesh(shell), q.mesh(cloth)); return g;
}
export class Doors {
  constructor(W, list) {
    this.W = W; this.wood = W.leafPaint; this.list = list.map((d, i) => { const [x, y, z, yaw, w, h] = d.at, g = new THREE.Group(), r = w / 2 - .012; g.position.set(x, y, z); g.rotation.y = yaw; g.visible = false; W.town.add(g); g.updateMatrixWorld(true);
      const piv = d.leaf.map((L, s) => { const o = new THREE.Group(); o.position.set(s ? w / 2 : -w / 2, 0, .115); g.add(o); if (!L.length) return o; o.updateMatrixWorld(true); const inv = new THREE.Matrix4().copy(W.town.matrixWorld).invert().multiply(o.matrixWorld).invert(), q = new THREE.BufferGeometry(); for (const a in d.src.geometry.attributes) q.setAttribute(a, d.src.geometry.attributes[a]); q.setIndex(L); const m = new THREE.Mesh(q, this.wood); m.matrixAutoUpdate = false; m.matrix.multiplyMatrices(inv, d.src.matrix); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; o.add(m); return o; });
      return { i, x, y, z, yaw, w, h, r, spring: h - w / 2 * .34 * .55 - w / 2, g, piv, tiles: d.tiles, k: 0, want: 0, v: 0, slot: -1, until: 0, far: d.far, tint: '#a8433a', lamp: 1 }; });
    this.pool = Array.from({ length: holes.n }, () => { const shell = room({ patch: 0 }), cloth = room({ patch: 0 }), lampI = { value: 0 }; shell.uniforms.lampI = cloth.uniforms.lampI = lampI; const g = passage(shell, cloth); g.visible = false; W.town.add(g); return { g, cloth, lampI, d: null }; });
  }
  // a step out from the door (f > 0), or in behind it (f < 0)
  out(d, f, s = 0, y = 0) { return new THREE.Vector3(d.x + sin(d.yaw) * f + cos(d.yaw) * s, d.y + y, d.z + cos(d.yaw) * f - sin(d.yaw) * s); }
  // how far a point is inside, and how far to one side
  rel(d, p) { const x = p.x - d.x, z = p.z - d.z; return [x * sin(d.yaw) + z * cos(d.yaw), x * cos(d.yaw) - z * sin(d.yaw)]; }
  open(d, k = 1, secs = 1.6) { d.want = max(d.want, k); d.until = max(d.until, secs); if (d.slot < 0) { const s = this.pool.findIndex(p => !p.d); if (s < 0) return false; d.slot = s; const p = this.pool[s]; p.d = d; p.g.position.set(d.x, d.y, d.z); p.g.rotation.y = d.yaw; p.g.scale.set((d.w / 2 + .16) / .74, max(1, (d.h + .3) / 2.62), 1); p.g.visible = d.g.visible = true; p.cloth.uniforms.tint.value.set(d.tint); holes.a.value[s].set(d.x, d.y, d.z, 0); holes.b.value[s].set(cos(d.yaw), sin(d.yaw), d.r, d.spring); d.tiles ??= this.W.tilesAt(d).filter(t => t.material !== this.W.paving);      /* not the floor: it has a painting of its own, and nobody ever cut a door in it */
    for (const t of d.tiles) { t.userData.open = (t.userData.open || 0) + 1; t.material = this.W.holed; } } return true; }
  shut(d) { d.until = 0; d.want = 0; }
  tick(dt, lampK) {
    for (const p of this.pool) { const d = p.d; if (!d) continue; if (d.until > 0 && (d.until -= dt) <= 0 && !d.held) d.want = 0; d.v += ((d.want - d.k) * 46 - d.v * 10.5) * dt; d.k = clamp(d.k + d.v * dt, 0, 1.04); d.piv[0].rotation.y = -d.k * 1.78; d.piv[1].rotation.y = d.k * (d.want < .4 && d.k < .4 ? .25 : 1) * 1.78; p.lampI.value = max(.16, lampK) * d.lamp;
      if (!d.want && d.k < .012) { d.k = d.v = 0; p.d = null; p.g.visible = d.g.visible = false; holes.a.value[d.slot].y = -999; d.slot = -1; for (const t of d.tiles) if (!--t.userData.open) t.material = this.W.place; } }
  }
}
