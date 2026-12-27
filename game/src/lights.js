// After dark, whoever thinks of it brings a light: up the hill, along the quay, home from the tree. From the lighthouse
// you can count them. They are put down beside a chair, and picked up again when it's time to go.
import * as THREE from 'three';
import { painted, sparks } from './paint.js';
import { damp, smooth, clamp } from './body.js';
import { LAMPED } from './days.js';
const { sin, cos, hypot, max, min } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), UP = v3(0, 1, 0), SIZE = .66, ONE = v3(SIZE, SIZE, SIZE), MOST = 28; let TALL = .5;
// the ship's lamp from the boats, with its glass lit
const lamp = o => {
  const g = o.geometry.clone(), n = g.attributes.position.count, P = new Float32Array(n * 3), C = new Float32Array(n * 4), U = new Float32Array(n * 2), V = v3(), src = g.attributes.color; o.updateMatrix(); for (let i = 0; i < n; i++) { V.fromBufferAttribute(g.attributes.position, i).applyMatrix4(o.matrix); P.set([V.x, V.y, V.z], i * 3); const r = src.getX(i), e = src.getY(i), b = src.getZ(i), glass = g.attributes.uv.getY(i) > .5; C.set(glass ? [1, .72, .30, 1] : [r, e, b, .6], i * 4); U[i * 2 + 1] = glass ? 1 : 0; }
  const m = new THREE.BufferGeometry(); m.setAttribute('position', new THREE.BufferAttribute(P, 3)); m.setAttribute('color', new THREE.BufferAttribute(C, 4)); m.setAttribute('uv', new THREE.BufferAttribute(U, 2)); if (g.index) m.setIndex(g.index.clone()); m.computeBoundingBox(); const b = m.boundingBox; m.translate(0, -b.min.y, 0); TALL = (b.max.y - b.min.y) * SIZE; m.computeVertexNormals(); return m;
};
export class Lights {
  constructor(life) {
    const { G } = life, { W } = G; Object.assign(this, { life, G, A: [], m: new THREE.Matrix4(), q: new THREE.Quaternion(), v: v3(), s: v3(), at: v3(), look: 0, k: 0 });
    const g = lamp(W.small.handlamp), M = this.M = new THREE.InstancedMesh(g, painted({ sway: 0, defines: { TINTED: 1 } }), MOST); M.count = 0; M.castShadow = false; M.frustumCulled = false; W.town.add(M); const P = this.P = sparks(MOST); W.town.add(P.mesh); for (let i = 0; i < MOST; i++) P.col.set([1, .76, .40], i * 3);
  }
  // in the hand: an arm held out a little, so that nobody walks into their own lamp
  give(q, hold = null) { let l = q.light; if (!l) { l = q.light = { q, p: v3(), k: 0, on: 1 }; this.A.push(l); } l.at = null; l.on = 1; if (hold) { q.p.over = l.hold = hold; } else if (!q.p.over) q.p.over = l.hold = T => { T.aRx = -.66; T.aRz = .44; T.eR = .58; }; return l; }
  // and on the ground
  down(q, x, y, z) { const l = q.light; if (!l) return; if (q.p.over === l.hold) q.p.over = null; l.hold = null; l.at = v3(x, y, z); l.f = 0; }
  drop(q) { const l = q.light; if (!l) return; if (q.p.over === l.hold) q.p.over = null; q.light = null; l.on = 0; }
  // who ought to have one, looked at now and then
  think() {
    const { life, G } = this, L = G.folk.list, h = life.h, dark = h > 18.9 || h < 4.7; for (const n of LAMPED) {
      const q = L[n], S = q?.L; if (!S || S.held) continue; const leg = S.legs[0], walk = leg?.k === 'walk', out = !S.in && !q.hidden; if (!q.light) { if (dark && out && walk && !q.p.over && !q.sits && S.place !== 'mosque') this.give(q); continue; }
      if (!dark && !(S.place === 'circle' && !S.legs.length) || S.in || q.hidden) { this.drop(q); continue; } if (walk) { if (q.light.at) this.give(q); } else if (!S.legs.length && !q.light.at) { if (S.place === 'circle') this.beside(q); else this.drop(q); }
    }
  }
  beside(q) { const S = q.L, t = S.to; if (!t) return this.drop(q); this.down(q, t.x + cos(t.yaw) * .46 + sin(t.yaw) * .12, 5.21, t.z - sin(t.yaw) * .46 + cos(t.yaw) * .12); }
  tick(dt) {
    const { G, M, P, m, s, v } = this, W = G.W; if ((this.look -= dt) < 0) { this.look = .3; this.think(); } if (!this.A.length) { if (M.count) { M.count = 0; P.mesh.geometry.setDrawRange(0, 0); } if (this.mine) { this.mine = 0; G.lampAt = null; G.lampOn = 0; } return; }
    const p = G.player.wp; let n = 0, best = null, bd = 9; for (const l of this.A) {
      const q = l.q; l.k = damp(l.k, l.on ? 1 : 0, 4, dt); if (l.at) { l.f = min(1, l.f + dt * 2.4); if (l.f >= 1) l.p.copy(l.at); else { this.hand(q, v); l.p.copy(v).lerp(l.at, l.f * l.f * (3 - 2 * l.f)); } this.q.setFromAxisAngle(UP, q.yaw); } else if (l.on) { this.hand(q, l.p); this.q.setFromAxisAngle(UP, q.yaw); }
      const vis = l.at || q.p.root.visible !== false; if (!vis || l.k < .02 || n >= MOST) continue; m.compose(l.p, this.q, s.copy(ONE).multiplyScalar(l.k)); if (l.out) { this.unlit(m); continue; } M.setMatrixAt(n, m); P.col.set(l.gold ? [1, .84, .46] : [1, .76, .40], n * 3); if (l.gold) l.flare = max(0, (l.flare ?? 1) - dt * .8); const i = n * 3; P.pos[i] = l.p.x; P.pos[i + 1] = l.p.y + TALL * .42; P.pos[i + 2] = l.p.z; P.k[n] = l.k * (l.at ? .55 : l.gold ? 1.1 + 1.4 * l.flare : .8); n++; const d = hypot(l.p.x - p.x, l.p.z - p.z) + Math.abs(l.p.y - p.y); if (d < bd) { bd = d; best = l; }
    }
    for (let i = this.A.length - 1; i >= 0; i--) if (!this.A[i].on && this.A[i].k < .03) this.A.splice(i, 1); M.count = n; if (n) M.instanceMatrix.needsUpdate = true; const g = P.mesh.geometry; g.setDrawRange(0, n); g.attributes.position.needsUpdate = g.attributes.k.needsUpdate = true; if (g.attributes.color) g.attributes.color.needsUpdate = true; else if (g.attributes.col) g.attributes.col.needsUpdate = true; if (this.D) { this.D.count = this.dn; this.D.visible = M.visible && this.dn > 0; if (this.dn) this.D.instanceMatrix.needsUpdate = true; this.dn = 0; } P.mesh.material.uniforms.px.value = W.pxH; M.visible = P.mesh.visible = !G.in.at;
    // the nearest one lights your face, if nothing better is doing it
    if (this.mine && G.lampAt !== this.at) this.mine = 0; if ((!G.lampAt || this.mine) && !G.lamp?.visible && !G.in.at) { const K = best ? smooth(9, 3, bd) : 0; this.k = damp(this.k, K, 3, dt); if (this.k > .02) { if (best) { if (!this.mine) this.at.copy(best.p); this.at.lerp(v.copy(best.p).setY(best.p.y + .7), 1 - Math.exp(-5 * dt)); } G.lampAt = this.at; G.lampOn = .5 * this.k; this.mine = 1; } else if (this.mine) { this.mine = 0; G.lampAt = null; G.lampOn = 0; } } else this.mine = 0;
  }
  // it has burned all its oil, and is only being carried
  unlit(m) { if (!this.D) { const g = this.M.geometry.clone(), u = g.attributes.uv, c = g.attributes.color; for (let i = 0; i < u.count; i++) if (u.getY(i) > .5) { u.setY(i, 0); c.setXYZW(i, .13, .15, .20, .1); } this.D = new THREE.InstancedMesh(g, painted({ sway: 0 }), MOST); this.D.frustumCulled = false; this.G.W.town.add(this.D); this.dn = 0; } this.dn ??= 0; if (this.dn < MOST) this.D.setMatrixAt(this.dn++, m); }
  hand(q, o) { q.p.b.handR.o.getWorldPosition(o); o.y -= TALL + .03; return o; }
}
