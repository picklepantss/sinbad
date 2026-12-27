// Seven camels and two people, going along the top of the dunes. They come up from the beach, over the great dune, past
// their own camp and on until they can't be seen, and after a while somebody comes back the other way. If you go up there
// to say hello they are on the next dune. Nobody ever says who they are.
import * as THREE from 'three';
import { smooth } from './body.js';
import { painted } from './paint.js';
const { sin, abs, atan2, max, min, hypot } = Math, V = new THREE.Vector3();
const WAYS = [
  [[-196, 6], [-160, -4], [-128, -12], [-101, -24], [-104, -37], [-114, -49], [-122, -60], [-130, -78], [-134, -98], [-131, -118], [-122, -136], [-106, -158], [-98, -176], [-104, -194], [-124, -226], [-156, -262], [-204, -302], [-262, -344]],
  [[214, -226], [170, -238], [120, -262], [70, -276], [20, -272], [-34, -284], [-90, -296], [-150, -318], [-214, -346]],
  [[330, -30], [286, -58], [238, -88], [196, -122], [166, -168], [150, -214], [156, -262], [190, -318]],
  [[-250, -40], [-262, -86], [-258, -130], [-240, -176], [-232, -226], [-250, -280], [-290, -340]],
];
export class Caravan {
  constructor(W) {
    this.W = W; this.way = 1; this.g = new THREE.Group(); W.scene.add(this.g); this.ways = WAYS.map(P => this.crest(P)); this.on(0, .30); this.mist = 0; this.seen = 0;
    const mat = this.mat = painted({ defines: { MIRAGE: 1 } }), piece = n => W.piece(n, false, mat);
    this.line = ['w', 'c', 'c', 'c', 'w', 'c', 'c', 'c', 'c'].map((k, i) => { const g = new THREE.Group(), o = { g, k, at: 0, f: i * 1.7 }; if (k === 'c') { g.add(piece('farcamel')); o.a = piece('farlegs'); o.b = piece('farlegs2'); g.add(o.a, o.b); o.a.position.y = o.b.position.y = 1.6; for (const q of [o.a, o.b]) q.children.forEach(m => { m.position.y = -1.6; }); } else g.add(piece('farwalker')); g.traverse(m => { m.castShadow = m.receiveShadow = false; }); this.g.add(g); return o; }); let d = 0; for (const o of this.line) { o.at = d; d += o.k === 'c' ? 5.4 : 3.2; } this.len = d;
  }
  // camels walk along the very top: from a rough line on the map to the highest line near it
  crest(P) {
    const L = this.W.land, c = new THREE.CatmullRomCurve3(P.map(([x, z]) => new THREE.Vector3(x, 0, z))), n = Math.round(c.getLength() / 5), Q = c.getSpacedPoints(n), T = Q.map((p, i) => { const a = Q[max(0, i - 1)], b = Q[min(n, i + 1)], l = hypot(b.x - a.x, b.z - a.z); return [-(b.z - a.z) / l, (b.x - a.x) / l]; });
    let O = Q.map((p, i) => { let best = -1e9, o = 0; for (let k = -11; k <= 11; k++) { const h = L.at(p.x + T[i][0] * k, p.z + T[i][1] * k) - k * k * .012; if (h > best) { best = h; o = k; } } return o; }); for (let k = 0; k < 4; k++) O = O.map((v, i) => (O[max(0, i - 1)] + v * 2 + O[min(n, i + 1)]) / 4);
    return new THREE.CatmullRomCurve3(Q.map((p, i) => { const x = p.x + T[i][0] * O[i], z = p.z + T[i][1] * O[i]; return new THREE.Vector3(x, L.at(x, z), z); }));
  }
  on(k, at = .12) { this.k = k; this.c = this.ways[k]; this.L = this.c.getLength(); this.s = this.L * at; }
  near(p) { let d = 1e9; for (const o of this.line) if (o.g.visible) d = min(d, hypot(o.g.position.x - p.x, o.g.position.z - p.z)); return d; }
  tick(dt, t, cam, p, G) {
    this.s += dt * 1.25; if (this.s > this.L + this.len + 30) { this.on((this.k + 1 + (Math.random() * 2 | 0)) % this.ways.length, 0); this.way *= -1; } if (G?.trays?.on && this.k === 0 && !this.going) this.going = 1;      /* somebody else has the ridge today */ if (!this.g.visible) return;
    if (p && this.mist < .02 && !this.going && this.near(p) < 30) { this.going = 1; this.ring = .01; this.seen++; const say = [null, '…They were *right* there.', 'You saw them too. You did. I saw you see them.', null, 'One day I’m going to be *behind* you!'][this.seen]; if (say && G) this.say = [2.2, say]; }
    if (this.ring) { const b = this.ring; this.ring += dt; if ((b / .31 | 0) !== (this.ring / .31 | 0)) G?.sound.jingle(.034 * (1 - this.ring / 2.6)); if (this.ring > 2.5) this.ring = 0; } if (this.say && (this.say[0] -= dt) < 0) { const [, w] = this.say; this.say = null; if (!G.chatting && !G.in.at) G.say('Tamra', w, ['shock', 'cross', 'wonder'][min(2, this.seen - 1)], { secs: 3.4 }); }
    this.mist = max(0, min(1, this.mist + dt * (this.going ? .62 : -.3))); this.mat.uniforms.going.value = smooth(0, 1, this.mist);
    if (this.going && this.mist >= 1) { this.going = 0; let best = this.k, far = 0; for (let k = 0; k < this.ways.length; k++) if (k !== this.k && !(k === 0 && G?.trays?.on)) for (const at of [.25, .45, .6]) { const q = this.ways[k].getPointAt(at, V), d = hypot(q.x - p.x, q.z - p.z), v = d > 95 ? 1e3 - d : d; if (v > far) { far = v; best = k; this.next = at; } } this.on(best, this.next); this.s += this.len * .5; }
    for (const o of this.line) { const s = this.s - o.at, on = s > 0 && s < this.L; o.g.visible = on && this.mist < 1; if (!on) continue; const u = s / this.L, k = this.way > 0 ? u : 1 - u, q = o.g.position; this.c.getPointAt(k, q); this.c.getTangentAt(k, V); q.y = this.W.land.at(q.x, q.z) - .06; o.g.rotation.y = atan2(V.x * this.way, V.z * this.way); const f = t * 2.1 + o.f, a = sin(f) * .30; if (o.a) { o.a.rotation.x = a; o.b.rotation.x = -a; } q.y += abs(sin(f)) * .10 - 4.5 * (1 - smooth(0, .03, u) * smooth(1, .97, u)); o.g.rotation.z = sin(f) * .025; }
  }
}
