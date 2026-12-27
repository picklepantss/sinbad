// Umm Thamaniya, the mother of eight. She keeps a market at the bottom of the harbour, or rather they do: each of the eight
// has a stall and does as he likes with it, and she sits in the middle with her eyes half shut and tells you what they said.
import * as THREE from 'three';
import { cel, ink, painted } from './paint.js';
import { Face } from './face.js';
import { Arm } from './arm.js';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
const { PI, sin, cos, abs, hypot, min, max, sqrt, atan2, random } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3();
const SKIN = '#b5624f', HOOD = '#efe2c6', EDGE = '#d9c39a';
// how fat she is, at every height
const PEAR = [[0, 1.02], [.30, 1.20], [.80, 1.36], [1.30, 1.38], [1.80, 1.27], [2.25, 1.05], [2.62, .74], [2.88, .40], [3.0, .0]], fat = y => { for (let i = 1; i < PEAR.length; i++) if (y <= PEAR[i][0]) { const [a, r] = PEAR[i - 1], [b, s] = PEAR[i], k = clamp((y - a) / (b - a)); if (i === PEAR.length - 1) return r * sqrt(max(0, 1 - k * k)); const p = PEAR[max(0, i - 2)], q = PEAR[min(PEAR.length - 1, i + 1)], m0 = (s - p[1]) / (b - p[0]) * (b - a), m1 = (q[1] - r) / (q[0] - a) * (b - a), k2 = k * k, k3 = k2 * k; return (2 * k3 - 3 * k2 + 1) * r + (k3 - 2 * k2 + k) * m0 + (3 * k2 - 2 * k3) * s + (k3 - k2) * m1; } return 0; };
const EYE = 1.50, FACE = .98;                                                   // how high up her face is, and how big
// a surface out of a formula: f(u, v) -> [x, y, z]
function sheet(f, nu, nv, col, o = {}) {
  const P = [], K = [], I = [], U = [], c = new THREE.Color(), w = nu + 1; for (let j = 0; j <= nv; j++) for (let i = 0; i <= nu; i++) { const u = i / nu, v = j / nv; P.push(...f(u, v)); c.set(typeof col === 'function' ? col(u, v) : col); K.push(c.r, c.g, c.b); U.push(...(o.uv ? o.uv(u, v) : [0, 0])); if (i < nu && j < nv) { const a = j * w + i; I.push(a, a + 1, a + w, a + 1, a + w + 1, a + w); } }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setAttribute('color', new THREE.Float32BufferAttribute(K, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); g.setIndex(I); g.computeVertexNormals(); if (o.weld) { const n = g.attributes.normal; for (let j = 0; j <= nv; j++) { const a = j * w, b = a + nu; V.fromBufferAttribute(n, a); const x = V.x + n.getX(b), y = V.y + n.getY(b), z = V.z + n.getZ(b), l = hypot(x, y, z) || 1; n.setXYZ(a, x / l, y / l, z / l); n.setXYZ(b, x / l, y / l, z / l); } } return g;
}
export class Umm {
  // at: [x, y, z, yaw]; plan: who sits where (see Arm)
  constructor(G, at, plan) {
    this.G = G; const W = G.W, g = this.root = new THREE.Group(), B = this.B = new THREE.Group(), live = this.mat = cel({ side: THREE.DoubleSide }), pen = ink({ width: 2.1 }), add = (geo, m = live, p = true) => { const o = new THREE.Mesh(geo, m); o.castShadow = true; o.receiveShadow = true; o.frustumCulled = false; B.add(o); if (p) { const q = new THREE.Mesh(geo, pen); q.frustumCulled = false; q.userData.pen = 1; B.add(q); } return o; }; g.position.set(at[0], at[1], at[2]); g.rotation.y = at[3]; g.add(B); W.scene.add(g);
    // the rest of her
    add(sheet((u, v) => { const a = u * TAU, y = v * 3.0, r = fat(y); return [sin(a) * r, y, cos(a) * r]; }, 48, 26, SKIN, { weld: 1 }));
    add(sheet((u, v) => { const a = u * TAU, k = .5 + .5 * cos(a * 8 + PI), r = 1.06 + .72 * v ** 1.3 * (.72 + .28 * k); return [sin(a) * r, .42 * (1 - v) ** 1.6 - .10 * v + .07 * k * v, cos(a) * r]; }, 96, 7, (u, v) => v > .86 ? '#a5533f' : SKIN, { weld: 1 }));                       // and her skirts, which are also her
    // the scarf: whatever isn't face. Rolled at the edge, and knotted under what would be a chin
    const open = y => { const k = (y - 1.42) / 1.02; return abs(k) >= 1 ? 0 : .80 * sqrt(1 - abs(k) ** 2.3); }, top = 3.13, R = y => y < 1.3 ? fat(y) * 1.045 + .025 : lerp(fat(min(y, 2.999)) * 1.045 + .025, 1.467 * sqrt(max(0, 1 - ((y - 1.3) / (top - 1.3)) ** 2.05)), smooth(1.3, 2.75, y) * .9 + .1 * smooth(2.75, 2.95, y)); const hood = (u, v) => { const y = .36 + (top - .36) * v, o = open(y), q = o > 0 ? o : -.05, a = q + (TAU - 2 * q) * u, low = smooth(.75, .36, y), w = low * (.10 + .05 * cos(a * 7)) , r = R(y) + w + .035 * sin(a * 3 + y * 2.2) * smooth(3, 2.2, y); return [sin(a) * r, y - .05 * low * cos(a * 7), cos(a) * r]; };
    add(sheet(hood, 84, 40, (u, v) => v < .035 ? EDGE : HOOD)); { const P = []; for (let i = 0; i <= 44; i++) { const a = i / 44 * TAU, y = 1.42 + 1.02 * .985 * cos(a), q = open(y) * (sin(a) < 0 ? -1 : 1), r = R(y) + .012; P.push(v3(sin(q) * r, y, cos(q) * r)); } const c = new THREE.CatmullRomCurve3(P, true), t = new THREE.TubeGeometry(c, 88, .062, 8, true), k = new THREE.Color(EDGE), n = t.attributes.position.count, C = new Float32Array(n * 3); for (let i = 0; i < n; i++) C.set([k.r, k.g, k.b], i * 3); t.setAttribute('color', new THREE.BufferAttribute(C, 3)); t.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n * 2), 2)); add(t); }
    { const y = .40, r = R(y) + .10, knot = (x, z, sx, sy, sz, rz) => { const s = sheet((u, v) => { const a = u * TAU, b = (v - .5) * PI; return [sin(a) * cos(b) * sx, sin(b) * sy, cos(a) * cos(b) * sz]; }, 14, 9, EDGE, { weld: 1 }), o = add(s); o.position.set(x, y, z); o.rotation.z = rz; B.children[B.children.length - 1].position.copy(o.position); B.children[B.children.length - 1].rotation.z = rz; }; knot(0, r, .13, .11, .10, 0); knot(-.20, r - .03, .20, .10, .06, .42); knot(.20, r - .03, .20, .10, .06, -.42); }
    // her face, which has been awake for some time
    const CHEEK = '#c4735c'; this.face = new Face({ iris: '#6a4526', iris2: '#d99a44', brow: '#8a4436', eye: 1.12, gap: .46, y: .04, lash: 2, blush: '#e58a70', blushK: .5, age: 1, mouthY: -.52, browW: 1.0, lip: '#7a2f34', lid: .5, px: 2 }); add(sheet((u, v) => { const x = (u - .5) * 2 * FACE, y = EYE + (v - .5) * 2 * FACE, r = fat(y) + .006, q = clamp(abs(x) / r, 0, .999); return [x, y, sqrt(1 - q * q) * r]; }, 28, 28, (u, v) => { const k = smooth(1, .72, hypot(u - .5, v - .5) * 2); return '#' + new THREE.Color(SKIN).lerp(new THREE.Color(CHEEK), k).getHexString(); }, { uv: (u, v) => [u, 1 - v] }), this.fm = cel({ face: this.face.tex, front: 1.2 }), false);
    this.eyes = { o: new THREE.Group() }; this.eyes.o.position.set(0, EYE + .05, 1.36); B.add(this.eyes.o); this.b = { head: this.eyes }; this.t = random() * 9; this.lean = this.nodK = this.turn = 0; this.open = 1; this.awake = 1; this.talking = false; this.act = ''; this.at = at; this.sq = this.sqv = 0;
    this.arms = plan.map((p, i) => { const a = new Arm((x, z) => W.land.bare(x, z), { col: SKIN, ...p }); W.scene.add(a.g); a.i = i + 1; return a; }); this.by = Object.fromEntries(this.arms.map(a => [a.n, a]));
    W.land.bump = (x, z) => { let h = -1e9; for (const a of this.arms) h = max(h, a.bump(x, z)); return h; }; W.ground.posts.push(...this.arms.map(a => a.post));
  }
  get pos() { return this.root.position; }
  hide(v) { this.root.visible = !v; for (const a of this.arms) a.g.visible = !v; }
  // whose arm is that, under somebody's foot?
  under(x, y, z) { for (const a of this.arms) if (abs(a.bump(x, z) - y) < .12) return a; return null; }
  tick(dt) {
    const { G, B, face } = this, t = this.t += dt, P = G.player.wp, dx = P.x - this.pos.x, dz = P.z - this.pos.z, d = hypot(dx, dz), a = atan2(dx, dz) - this.root.rotation.y, w = ((a + PI) % TAU + TAU) % TAU - PI; this.sqv += (-this.sq * 120 - this.sqv * 11) * dt; this.sq += this.sqv * dt;
    const doze = this.awake < .5 ? 1 : smooth(9, 16, d) * smooth(.3, .9, sin(t * .21)), drop = doze * smooth(.2, 1, sin(t * .9)); this.nodK = damp(this.nodK, drop, drop > this.nodK ? .8 : 6, dt); this.turn = damp(this.turn, d < 16 ? clamp(w * .42, -.5, .5) : 0, 1.6, dt); const br = sin(t * 1.15), k = 1 + .014 * br + this.sq * .10 + (this.talking ? .008 * sin(t * 11) : 0);
    B.scale.set(1 / sqrt(k), k, 1 / sqrt(k)); B.rotation.set(.05 + .20 * this.nodK + .02 * sin(t * .6), this.turn, .035 * sin(t * .47) + (this.lean || 0), 'YXZ'); B.position.y = .02 * br; face.look = [clamp(w * .8 - this.turn, -1, 1) * smooth(26, 14, d), clamp(d < 9 ? -.55 : -.1, -1, 1)]; const lid = lerp(lerp(.48, .10, this.nodK), .95, this.wide || 0); face.o.lid = Math.round(lid * 12) / 12; face.tick(dt, this.talking);
    for (const q of this.arms) q.tick(dt);
  }
  jolt(k = 1) { this.sqv += 5 * k; }
  dispose() { const { W } = this.G; this.root.removeFromParent(); for (const a of this.arms) a.dispose(); W.land.bump = null; W.ground.posts = W.ground.posts.filter(p => !p.arm); }
}
