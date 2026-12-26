// Seven camels and two people, going along the top of the dunes. They come out from behind the last house and go
// on until they can't be seen, and after a while somebody comes back the other way. Nobody ever says who they are.
import * as THREE from 'three';
import { smooth } from './body.js';
const { sin, abs, atan2 } = Math;
export class Caravan {
  constructor(W) {
    this.W = W; this.way = 1; this.g = new THREE.Group(); W.town.add(this.g); const P = []; for (let i = 0; W.T['trail' + i]; i++) P.push(new THREE.Vector3(...W.T['trail' + i].slice(0, 3))); this.c = new THREE.CatmullRomCurve3(P); this.L = this.c.getLength(); this.s = this.L * .30; const piece = n => W.piece(n, false, W.wood);
    this.line = ['w', 'c', 'c', 'c', 'w', 'c', 'c', 'c', 'c'].map((k, i) => { const g = new THREE.Group(), o = { g, k, at: 0, f: i * 1.7 }; if (k === 'c') { g.add(piece('farcamel')); o.a = piece('farlegs'); o.b = piece('farlegs2'); g.add(o.a, o.b); o.a.position.y = o.b.position.y = 1.6; for (const q of [o.a, o.b]) q.children.forEach(m => { m.position.y = -1.6; }); } else g.add(piece('farwalker')); g.traverse(m => { m.castShadow = m.receiveShadow = false; }); this.g.add(g); return o; }); let d = 0; for (const o of this.line) { o.at = d; d += o.k === 'c' ? 5.4 : 3.2; } this.len = d;
  }
  tick(dt, t, cam) {
    this.g.visible = cam.position.z > -110 && cam.position.z < 230; this.s += dt * 1.25; if (this.s > this.L + this.len + 30) { this.s = 0; this.way *= -1; } if (!this.g.visible) return;
    for (const o of this.line) { const s = this.s - o.at, on = s > 0 && s < this.L; o.g.visible = on; if (!on) continue; const u = s / this.L, k = this.way > 0 ? u : 1 - u; this.c.getPointAt(k, o.g.position); this.c.getTangentAt(k, V); o.g.rotation.y = atan2(V.x * this.way, V.z * this.way); const p = t * 2.1 + o.f, a = sin(p) * .30; if (o.a) { o.a.rotation.x = a; o.b.rotation.x = -a; } o.g.position.y += abs(sin(p)) * .10 - 4.5 * (1 - smooth(0, .05, u) * smooth(1, .95, u)); o.g.rotation.z = sin(p) * .025; }
  }
}
const V = new THREE.Vector3();
