// The carpet. It has a pattern, a fringe and, it turns out, opinions about where it wants to be.
//   rug.o  where it is      rug.wave  how much it's enjoying itself      rug.furl  1: rolled up      rug.hang  1: over a hook by one end
import * as THREE from 'three';
import { cel } from './paint.js';
import { damp, clamp, smooth, lerp } from './body.js';
const { sin, cos, PI, max, min, abs } = Math;
export class Rug {
  constructor(src, scene) {
    this.o = new THREE.Group(); const g = src.geometry, n = g.attributes.position.count, S = new THREE.Vector3(), M = src.matrixWorld, P = this.P = new Float32Array(n * 3), N = this.N = new Float32Array(n * 3); for (let i = 0; i < n; i++) { S.fromBufferAttribute(g.attributes.position, i).applyMatrix4(M); S.toArray(P, i * 3); S.fromBufferAttribute(g.attributes.normal, i).transformDirection(M); N[i * 3 + 1] = S.y; N[i * 3] = S.x; N[i * 3 + 2] = S.z; }
    const q = this.geo = new THREE.BufferGeometry(); q.setAttribute('position', new THREE.BufferAttribute(new Float32Array(P), 3).setUsage(THREE.DynamicDrawUsage)); q.setAttribute('normal', new THREE.BufferAttribute(new Float32Array(N), 3).setUsage(THREE.DynamicDrawUsage)); q.setAttribute('color', g.attributes.color); q.setAttribute('uv', g.attributes.uv); q.setIndex(g.index); const m = this.m = new THREE.Mesh(q, this.mat = cel({ side: THREE.DoubleSide })); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; this.o.add(m); scene?.add(this.o); this.t = Math.random() * 9; this.wave = this.w = .3; this.furl = this.f = 0; this.hang = this.h = 0; this.sag = 0; this.L = 1.05; this.tick(0);
  }
  tick(dt) {
    if (!this.o.visible) return; const t = this.t += dt, w = this.w = damp(this.w, this.wave, 4, dt), f = this.f = damp(this.f, this.furl, 5, dt), h = this.h = damp(this.h, this.hang, 5, dt), { P, N, L } = this, A = this.geo.attributes.position.array, B = this.geo.attributes.normal.array, z0 = lerp(L + .12, -L, f), r0 = .075;
    for (let i = 0; i < P.length; i += 3) {
      const x = P[i], y = P[i + 1], z = P[i + 2]; let ny = N[i + 1], u = z / L, e = .35 + .65 * u * u; const a = z * 3.4 - t * 6.2, b = x * 3.1 + t * 4.1; let Y = w * (.085 * e * sin(a) + .030 * sin(b)), dz = w * .085 * e * 3.4 * cos(a), dx = w * .030 * 3.1 * cos(b), X = x, Z = z; if (this.sag) { const q = 1 - min(1, (x * x) / .46 + u * u); Y -= this.sag * max(0, q); }
      if (z > z0) { const r = r0 + .020 * (z - z0), k = (z - z0) / r; Z = z0 + sin(k) * (r + (y > 0 ? .008 : 0)); Y = r - cos(k) * r + Y * .2; const s = ny > .5 ? 1 : ny < -.5 ? -1 : 0; A[i] = X; A[i + 1] = Y; A[i + 2] = Z; B[i] = 0; B[i + 1] = s * cos(k); B[i + 2] = -s * sin(k); continue; }
      if (h > .002) { const q = (z + L), Zh = -L + .10 * sin(q * 2.2 + t * .9) * q * .4, Yh = -q * .98; Z = lerp(Z, Zh, h); Y = lerp(Y, Yh, h); X = x * lerp(1, .55 + .45 * min(1, q * .8), h) + h * .05 * sin(q * 3 + t * 1.3); const s = ny > 0 ? 1 : -1; A[i] = X; A[i + 1] = Y + y * (1 - h); A[i + 2] = Z + y * h; B[i] = -dx * s * (1 - h); B[i + 1] = lerp(ny, 0, h); B[i + 2] = lerp(-dz * s, s, h); continue; }
      const s = ny > .5 ? 1 : ny < -.5 ? -1 : 0; A[i] = X; A[i + 1] = Y + y; A[i + 2] = Z; if (s) { const l = 1 / Math.hypot(dx, 1, dz); B[i] = -dx * l * s; B[i + 1] = l * s; B[i + 2] = -dz * l * s; }
    }
    this.geo.attributes.position.needsUpdate = this.geo.attributes.normal.needsUpdate = true;
  }
}
