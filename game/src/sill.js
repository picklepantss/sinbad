// Daoud's shelf, the size it is: under his window, over the bench. What people have found, and nobody has come for yet.
import * as THREE from 'three';
import { painted, light } from './paint.js';
import { model } from './world.js';
import { Bottle, BELLY } from './bottle.js';
const { sin, random } = Math, S = 1 / 40, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3();
export const SHELF = v3(11.0, 7.69, -66.9), tiny = (x, y, z, out = v3()) => out.set(SHELF.x + x * S, SHELF.y + y * S, SHELF.z + z * S);        // from forty times too big, to here
export class Sill {
  // there's only ever one of it
  static async on(G) { if (G.sill) return G.sill; const M = await model('sill'); return G.sill ??= new Sill(G, M); }
  constructor(G, M) {
    this.G = G; this.t = 0; const all = this.all = new THREE.Group(), g = this.g = new THREE.Group(); G.W.scene.add(all); g.position.copy(SHELF); all.add(g); const src = M.scene.children.find(o => o.isMesh), m = src.clone(); m.material = painted({}); m.castShadow = m.receiveShadow = true; g.add(m);
    const b = this.b = new Bottle(G, {}); b.o.scale.setScalar(S); this.home = tiny(-9, BELLY, 43.8); b.o.position.copy(this.home); all.add(b.o); b.frost = 1; b.k = this.dim = .30; b.reach = .10; b.lo = -.085; b.hi = .74; this.snoring = 1; this.sz = 1.2; this.shy = 0;
    const c = this.cat = G.make.cat('cat'); c.act = 'curl'; tiny(-7.6, 0, 11.4, c.root.position); c.root.rotation.y = .1; all.add(c.root);
    // Zaki's grandmother's, if anybody asks. It's the size of a bucket, if you're a jinni
    { const n = 24, k = 6, P = [], C = [], U = [], I = [], a = new THREE.Color('#dfe4ea'), d = new THREE.Color('#9aa3b2'), e = new THREE.Color('#e8b85a'); for (let j = 0; j <= k; j++) for (let i = 0; i <= n; i++) { const t = i / n * 6.2832, q = j / k, r = (j === k ? 0 : .0145 - .0042 * q ** 2.2), y = .031 * (j === k ? 1.02 : q); P.push(Math.cos(t) * r, y, Math.sin(t) * r); const c = j === 0 ? e : (i + j) % 2 ? a : d; C.push(c.r, c.g, c.b, 0); U.push(0, 0); } for (let j = 0; j < k; j++) for (let i = 0; i < n; i++) { const q = j * (n + 1) + i; I.push(q, q + n + 1, q + 1, q + 1, q + n + 1, q + n + 2); } const q = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); q.setAttribute('color', new THREE.Float32BufferAttribute(C, 4)); q.setAttribute('uv', new THREE.Float32BufferAttribute(U, 2)); q.setIndex(I); q.computeVertexNormals(); const h = this.thimble = new THREE.Mesh(q, painted({ side: THREE.DoubleSide })); h.castShadow = true; tiny(-13.2, 0, -51.4, h.position); all.add(h); this.thimbleAt = h.position.clone(); }
  }
  get at() { return this.b.o.position; }
  // he's out, and so's the cat
  empty(on) { this.gone = on; this.b.o.visible = this.cat.root.visible = !on; if (on) { this.thimble.visible = false; light.magPos.value.w = 0; } return this; }
  // 2: it has only just come. 3 and on: he's out, and he's left the door open
  stage(n) { const { b } = this; this.n = n; this.snoring = n < 3 ? 1 : 0; b.ajar = n < 3 ? 0 : .8; this.shy = 0; this.thimble.visible = n < 3 && !this.gone; b.pace = n < 3 ? .030 : 0; if (n > 2) b.eaten = 1; return this; }
  // rubbed: which he takes for weather
  rub(k = 1) { this.shake = Math.max(this.shake || 0, k); this.hush = 2.6; }
  tick(dt) {
    const { b, G } = this, near = G.camera.position.distanceTo(SHELF); this.t += dt; if (this.gone) return; if (near > 34 || G.in.at || G.set) { if (this.was) { this.was = 0; light.magPos.value.w = 0; } return; } this.was = 1; const q = this.shake = Math.max(0, (this.shake || 0) - dt * 1.4), held = this.held;
    if (!held) { b.o.position.copy(this.home); b.o.position.x += .006 * q * sin(this.t * 47); b.o.rotation.set(0, .05 * q * sin(this.t * 41), 0); b.turn = .10 * q * sin(this.t * 33); } this.hush = Math.max(0, (this.hush || 0) - dt); b.want = this.shy > 0 ? 1 - this.shy : 1; b.snore = this.snoring && !this.hush ? 1 : 0; b.k = this.dim * (1 - .5 * Math.min(1, q)); b.tick(dt, S); if (!this.picture) light.magPos.value.w *= .55;
    if ((this.sz -= dt) < 0) { this.sz = 3.7; if (this.snoring && !this.hush && near < 9) G.sound.from?.(this.at, 7, s => s.snore(2.3, .045)); } if (near < 22) this.cat.tick(dt);
  }
  off() { this.b.off(); this.all.removeFromParent(); if (this.G.sill === this) this.G.sill = null; }
}
