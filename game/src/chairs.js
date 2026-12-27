// The Sultan's chairs, once they have got out. Every one of them is the same chair: on somebody's head, on a goat,
// or standing about the town with somebody in it, which is what they had been hoping for.
import * as THREE from 'three';
import { painted } from './paint.js';
import { clamp } from './body.js';
const { sin, PI } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = v3(0, 1, 0), HEAD = v3(), ONE = v3(1, 1, 1);
const MOST = 72;
export class Chairs {
  constructor(G) { this.G = G; this.A = []; this.M = null; this.t = 0; this.m = new THREE.Matrix4(); this.ready = G.in.get('palace').then(r => this.build(r)).catch(e => console.error(e)); }
  build(r) {
    const s = r.chairs.geometry, g = new THREE.BufferGeometry(), n = s.attributes.position.count, c = new Float32Array(n * 4), k = s.attributes.color; g.setAttribute('position', s.attributes.position); g.setAttribute('normal', s.attributes.normal); g.setIndex(s.index); for (let i = 0; i < n; i++) c.set([k.getX(i), k.getY(i), k.getZ(i), .9], i * 4); g.setAttribute('color', new THREE.BufferAttribute(c, 4)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(n * 2), 2));
    const M = this.M = new THREE.InstancedMesh(g, painted({ sway: 0 }), MOST); M.count = 0; M.castShadow = M.receiveShadow = true; M.frustumCulled = false; this.G.W.town.add(M);
  }
  // where: 'head' (k is how far up the pile), 'hip', 'goat', or a place on the ground [x, y, z, yaw]
  add(o) { const c = { p: v3(), q: new THREE.Quaternion(), s: 1, k: 0, on: 1, ...o }; this.A.push(c); return c; }
  drop(c) { const i = this.A.indexOf(c); if (i >= 0) this.A.splice(i, 1); }
  // put down, from wherever it was, in a small arc
  to(c, at, secs = .5) { c.from = [c.p.clone(), c.q.clone()]; c.f = 0; c.secs = secs; c.where = at; c.who = null; }
  // how far the top of somebody's hat is above the place their head turns. Ask while their arms are down
  crown(b) { if (b.crown_) return b.crown_; b.root.updateMatrixWorld(true); const m = b.meshes[0]; m.skeleton.update(); m.computeBoundingBox(); const y = m.boundingBox.clone().applyMatrix4(m.matrixWorld).max.y - b.b.head.o.getWorldPosition(HEAD).y; m.boundingBox = null; return b.crown_ = clamp(y, .1, .8); }
  pose(c, P, Q) {
    const w = c.where; if (Array.isArray(w)) { P.set(w[0], w[1], w[2]); Q.setFromAxisAngle(UP, w[3] || 0); return; }
    const b = c.who, H = b.b[w === 'goat' ? 'body' : 'head'].o, E = this.E ??= new THREE.Euler(), yaw = b.root.rotation.y, bob = sin((b.phase || 0) * 2) * (b.speed > .3 ? 1 : 0); H.getWorldPosition(P);
    if (w === 'goat') { P.y += c.up; Q.setFromEuler(E.set(-.03 * bob, yaw, .05 * sin(b.phase || 0) * (b.speed > .3 ? 1 : 0), 'YXZ')); P.addScaledVector(HEAD.set(sin(yaw), 0, Math.cos(yaw)), c.fwd || 0); return; }
    if (w === 'hip') { const s = b.h / 1.5; P.x += Math.cos(yaw) * .40 * s; P.z -= sin(yaw) * .40 * s; P.y += -.98 * s + .10; Q.setFromEuler(E.set(-.12 + .03 * bob, yaw + .5, -.24 + .03 * bob, 'YXZ')); return; }
    const lean = .40; P.y += c.up + .10 + c.k * .21; P.addScaledVector(HEAD.set(sin(yaw), 0, Math.cos(yaw)), .20 - c.k * .02); Q.setFromEuler(E.set(lean + .025 * bob, yaw + sin(c.k * 5 + 1) * .10, PI + .035 * sin(b.phase || 0) * (b.speed > .3 ? 1 : 0) + sin(c.k * 3) * .03, 'YXZ'));
  }
  tick(dt) {
    const M = this.M; if (!M) return; this.t += dt; M.visible = !this.G.in.at; if (!M.visible) return; const P = this.P ??= v3(), Q = this.Q ??= new THREE.Quaternion(), S = this.S ??= v3(); let n = 0; const eye = this.G.camera.position;
    for (const c of this.A) {
      if (!c.on || c.who && c.who.root.visible === false) continue; this.pose(c, P, Q); if (c.from) { c.f += dt / c.secs; const k = clamp(c.f), e = k * k * (3 - 2 * k); c.p.copy(c.from[0]).lerp(P, e); c.p.y += sin(k * PI) * .28; c.q.copy(c.from[1]).slerp(Q, e); if (k >= 1) { c.from = null; c.done?.(); c.done = null; } } else { c.p.copy(P); c.q.copy(Q); }
      if (n < MOST && (Array.isArray(c.where) && !c.from || eye.distanceToSquared(c.p) > 1.7)) M.setMatrixAt(n++, this.m.compose(c.p, c.q, S.copy(ONE).multiplyScalar(c.s)));
    }
    if (n || M.count) M.instanceMatrix.needsUpdate = true; M.count = n;
  }
}
