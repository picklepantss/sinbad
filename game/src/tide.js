// Once in forty years the sea goes out: past the steps, past the boats, past the place where the anchors are. How high it
// stands is sea.level; everything that floats comes down with it, and lies over on its side when it gets to the bottom.
//   await tide.load()     tide.set(LOW)     await tide.go(LOW, 14)     tide.go(0, 9)
import * as THREE from 'three';
import { sea } from './sea.js';
import { ebb, painted, glowMap, sparks, light } from './paint.js';
import { model } from './world.js';
import { until } from './stage.js';
import { clamp, damp, smooth } from './body.js';
const { min, max, sin, cos, abs, hypot, PI } = Math, V = new THREE.Vector3(), M = new THREE.Matrix4();
export const LOW = -8.3, GLASS = ['#3fd0b4', '#ffa53a', '#f0606c', '#4f9ce0'];
export class Tide {
  constructor(G) { this.G = G; G.W.tide = this; this.t = 0; this.hulls = new Map(); this.lamps = 0; this.shine = 0; }
  // how far down the bottom is, for the surf; and what the sea has been hiding: the feet of the harbour wall, the rest of the steps, everything the town has ever dropped
  async load() {
    if (this.g) return; const { G } = this, { W } = G, L = W.land, z0 = -30, n = L.nx, m = L.nz - (z0 - L.z0), D = new Uint16Array(n * m); for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) D[j * n + i] = THREE.DataUtils.toHalfFloat(L.H[(z0 - L.z0 + j) * n + i]);
    const t = this.bed = new THREE.DataTexture(D, n, m, THREE.RedFormat, THREE.HalfFloatType); t.magFilter = t.minFilter = THREE.LinearFilter; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.needsUpdate = true; sea.bedT.value = t; sea.bedB.value.set(L.x0 - .5, z0 - .5, 1 / n, 1 / m);
    const g = await model('tide'), S = new THREE.Group(), O = this.o = {}; for (const o of [...g.scene.children]) { O[o.name] = o; if (o.name.endsWith('_solid')) continue; o.material = o.name === 'floats' ? (this.glass = painted({ defines: { TINTED: 1, NEAR: 2, BUOY: 1 } })) : o.name === 'plants' ? W.place : /^(souk|s_)/.test(o.name) ? (this.near ??= painted({ defines: { NEAR: 1 } })) : W.wood; o.castShadow = o.name !== 'floats'; o.receiveShadow = true; S.add(o); }
    const P = this.P = g.marks; O.valve.position.set(...P.hinge); O.valve.rotation.x = 1.33; const sp = sparks(P.glow.length, 0), q = new THREE.Color(); P.glow.forEach(([x, y, z, r, c, k], i) => { sp.pos.set([x, y, z], i * 3); q.set(GLASS[c]); sp.col.set([q.r, q.g, q.b], i * 3); sp.k[i] = .5 + .4 * k; }); sp.mesh.geometry.setDrawRange(0, P.glow.length); this.halo = sp; S.add(sp.mesh);
    this.glow = glowMap(P.glow.map(([x, y, z, r, c, k]) => [x, y, z, GLASS[c], 2.6 * k, 6 + 5 * r]), [4, 84, 48, 128], [-8.2, -1.2, -4.2]); W.scene.add(S); S.visible = false; S.updateMatrixWorld(true); this.g = S; light.under.value.w = 1; this.home = {}; for (const n in O) this.home[n] = [O[n].position.clone(), O[n].scale.clone()]; this.set(sea.level);
  }
  // deep: it has come back, and somebody's still down here
  set(v) { sea.level = v; light.under.value.y = v; ebb.k.value = this.deep ? 1 : smooth(-.4, -2.4, v); ebb.lap.value = v; this.bob(); if (this.g) this.g.visible = this.deep || v < -.25; this.stand(this.keep || v < -2); sea.swell = 1 - .72 * smooth(-1, -6, v); }
  // only while there's no sea on it can anybody walk on the bottom, so only then does it count
  stand(on) { if (!this.g || on === !!this.on) return; this.on = on ? 1 : 0; const g = this.G.W.ground; if (on) { g.lay('tide', this.o.tide_solid, ...(this.shut ? [] : [this.o.stock_solid])); g.posts.push(...this.posts()); } else { g.lift('tide'); g.posts = g.posts.filter(p => !p.tide); } }
  // everything on the stalls has gone, and so has bumping into it
  strip() { this.shut = 1; if (this.on) { this.stand(false); this.stand(true); } }
  // shut one of the stalls like a parasol, towards wherever `at` is. k: 1 as it was, 0 gone
  fold(n, at, kx, ky = kx) { const o = this.o[n], [p, s] = this.home[n]; o.visible = kx > .01; o.position.set(at.x + (p.x - at.x) * kx, at.y + (p.y - at.y) * ky, at.z + (p.z - at.z) * kx); o.scale.set(s.x * kx, s.y * ky, s.z * kx); }
  unfold() { this.shut = 0; this.deep = 0; for (const n in this.home || {}) { const o = this.o[n], [p, s] = this.home[n]; o.position.copy(p); o.scale.copy(s); if (!n.endsWith('_solid')) o.visible = true; } if (this.o) this.o.valve.rotation.x = 1.33; }
  // glass floats: the light in each of them goes up with it when the water gets there
  bob() { const v = sea.level; if (!this.halo || this.bobbed === v) return; this.bobbed = v; const p = this.halo.pos; this.P.glow.forEach(([x, y, z, , , , up], i) => { p[i * 3 + 1] = y + (up || 0) * clamp(smooth(-.2, 1.3, v - y + .4 * sin(x * 1.7 + z))); }); this.halo.mesh.geometry.attributes.position.needsUpdate = true; }
  posts() { const y = this.G.W.land, L = this.P.posts.map(([x, z, r, top]) => ({ x, z, r, top, tide: 1 })); for (let i = 0; i < 6; i++) for (const s of [-1, 1]) L.push({ x: 10 + s * 1.25, z: .8 + i * 2.7, r: .14, top: 1, tide: 1 }); const [x, z] = this.P.mast; L.push({ x, z, r: .30, top: 2, tide: 1 }); return L; }
  go(v, secs, ease = smooth) { const a = sea.level; let t = 0; return until(dt => { t += dt; this.set(a + (v - a) * ease(0, 1, t / secs)); return t >= secs; }); }
  // how far below its own middle a hull reaches when it leans over by that much
  under(o, k) { let c = this.hulls.get(o); if (!c) { const P = []; o.updateMatrixWorld(true); const inv = o.matrixWorld.clone().invert(); o.traverse(m => { if (!m.isMesh || m.userData.pen || /sail|flag|mast|rig|lamp/.test(m.name)) return; const p = m.geometry.attributes.position; M.multiplyMatrices(inv, m.matrixWorld); const st = max(1, p.count / 900 | 0); for (let i = 0; i < p.count; i += st) { V.fromBufferAttribute(p, i).applyMatrix4(M); if (V.y < 3) P.push(V.x, V.y); } }); c = { P, at: {}, k: 0, v: 0, s: (o.position.x * 7.3 | 0) % 2 ? 1 : -1 }; this.hulls.set(o, c); } const K = Math.round(k * 50), had = c.at[K]; if (had !== undefined) return [c, had]; const s = sin(k), q = cos(k); let lo = 1e9; for (let i = 0; i < c.P.length; i += 2) lo = min(lo, c.P[i] * s + c.P[i + 1] * q); return [c, c.at[K] = -lo]; }
  aground(o, x, z, h, lift, roll = .46) {
    const L = this.G.W.land, b = L.at(x, z), [c, d0] = this.under(o, 0), w = sea.level + lift, gap = b + d0 - w; if (gap < -.05) { c.k *= .9; c.v = 0; c.hit = 0; if (c.k > .002) o.rotation.z += c.k * c.s; return; }
    const want = roll * smooth(0, .95, gap), dt = this.dt || .016; if (!c.hit && gap > .02) { c.hit = 1; this.onGround?.(o); } c.v += ((want - c.k) * 26 - c.v * 3.1) * dt; c.k += c.v * dt; const k = c.k * c.s, [, d] = this.under(o, k), s = sin(h), q = cos(h), a = L.at(x + s * 2, z + q * 2), e = L.at(x - s * 2, z - q * 2);
    o.position.y = max(o.position.y, b + d - .10); o.rotation.set(-Math.atan2(a - e, 4) * smooth(0, .8, gap), h, k, 'YXZ');
  }
  // the lamps of the market: lit (1) or not (0)
  tick(dt) {
    this.dt = min(dt, .05); this.t += dt; this.shine = damp(this.shine, this.lamps, 1.6, dt); if (this.glow) { const k = this.shine; if (k > .004 && this.g.visible) this.glow.on(k); else this.glow.off(); this.halo.mesh.visible = k > .01; this.halo.mesh.material.uniforms.px.value = this.G.W.pxH * .5; this.o.floats.visible = true; this.glass.uniforms.glowK && (this.glass.uniforms.glowK.value = k); }
    if (sea.level > -.02 && !this.keep) { if (this.on || this.g?.visible) this.set(sea.level); return; }
    const B = this.G.W.boat; if (B && !B.air) { const [c, d0] = this.under(B.g, 0), b = this.G.W.land.at(B.x, B.z), gap = b + d0 - (sea.level + .30); if (gap > 0) { c.v += ((.50 * smooth(0, .9, gap) - c.k) * 26 - c.v * 3.1) * this.dt; c.k += c.v * this.dt; const [, d] = this.under(B.g, c.k); B.g.position.y = max(B.g.position.y, b + d - .08); B.y = B.g.position.y - .30; B.tilt.rotation.set(0, 0, c.k); } }
  }
}
