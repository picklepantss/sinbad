// Everything that isn't a street. One sheet of ground from the beach to the last dune, a height for every metre, made in
// art/land.py. It is drawn in squares, small ones near you and large ones far off, and walked on exactly as it is drawn.
import * as THREE from 'three';
import { sands } from './paint.js';
const { min, max, abs, floor, round, hypot, sign, atan2, sin, cos } = Math, N = 32, TOP = 3, V = new THREE.Vector3(), sm = (a, b, x) => { x = max(0, min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
export class Land {
  constructor(D, floors, lamps, low) {
    Object.assign(this, D); const { nx, nz, raw } = D, n = nx * nz, H = this.H = new Float32Array(n), I = new Int32Array(n), hx = (nx + 1) >> 1, hz = (nz + 1) >> 1, m = hx * hz; this.low = low;
    for (let i = 0; i < n; i++) { let d = raw[i] | raw[n + i] << 8; if (d > 32767) d -= 65536; I[i] = d; }                                                          // it only says how each point differs from its neighbours
    for (let j = 1; j < nz; j++) for (let i = 0, a = j * nx; i < nx; i++, a++) I[a] += I[a - nx]; for (let j = 0; j < nz; j++) for (let i = 1, a = j * nx + 1; i < nx; i++, a++) I[a] += I[a - 1]; for (let i = 0; i < n; i++) H[i] = I[i] / 100;
    const layer = k => { const a = new Uint8Array(raw.subarray(2 * n + k * m, 2 * n + (k + 1) * m)); for (let j = 1; j < hz; j++) for (let i = 0; i < hx; i++) a[j * hx + i] += a[(j - 1) * hx + i]; for (let j = 0; j < hz; j++) for (let i = 1; i < hx; i++) a[j * hx + i] += a[j * hx + i - 1]; return a; };
    const E = layer(0), G = layer(1), P = layer(2), se = layer(3), sw = layer(4), lamp = new Float32Array(m); this.soil = E; this.hx = hx; this.hz = hz;
    for (const [x, y, z, k] of lamps) { const g = this.at(x, z); if (y - g > 6 || y < g) continue; const ci = (x - D.x0) / 2, cj = (z - D.z0) / 2; for (let j = max(0, floor(cj - 5)); j < min(hz, cj + 6); j++) for (let i = max(0, floor(ci - 5)); i < min(hx, ci + 6); i++) { const d = hypot((i - ci) * 2, (j - cj) * 2, y - g); if (d < 9) lamp[j * hx + i] += k * (1 - d / 9) ** 2 / (1 + (d / 1.7) ** 2) * min(1, .15 + .85 * (y - g) / d); } }
    const h2 = new Float32Array(m), bl = new Float32Array(m), R = 5; for (let j = 0; j < hz; j++) for (let i = 0; i < hx; i++) h2[j * hx + i] = max(-1, H[min(nz - 1, j * 2) * nx + min(nx - 1, i * 2)]); { const t = new Float32Array(m); for (let j = 0; j < hz; j++) { let s = 0; for (let i = -R; i <= R; i++) s += h2[j * hx + max(0, i)]; for (let i = 0; i < hx; i++) { t[j * hx + i] = s; s += h2[j * hx + min(hx - 1, i + R + 1)] - h2[j * hx + max(0, i - R)]; } } for (let i = 0; i < hx; i++) { let s = 0; for (let j = -R; j <= R; j++) s += t[max(0, j) * hx + i]; for (let j = 0; j < hz; j++) { bl[j * hx + i] = s / (2 * R + 1) ** 2; s += t[min(hz - 1, j + R + 1) * hx + i] - t[max(0, j - R) * hx + i]; } } }          // crests and hollows: how much each place stands out from what's round it
    const a = new Uint8Array(m * 4), b = new Uint8Array(m * 4); for (let i = 0; i < m; i++) { a[i * 4] = E[i] * 4; a[i * 4 + 1] = G[i] * 4; a[i * 4 + 2] = P[i] * 4; a[i * 4 + 3] = 255 * (1 - Math.exp(-1.5 * lamp[i])); b[i * 4] = se[i]; b[i * 4 + 1] = sw[i]; b[i * 4 + 2] = max(0, min(255, 128 + (h2[i] - bl[i]) * 52)); b[i * 4 + 3] = 255; }
    const tex = (d, w, h, f = THREE.RGBAFormat) => { const t = new THREE.DataTexture(d, w, h, f); t.magFilter = t.minFilter = THREE.LinearFilter; t.wrapS = t.wrapT = THREE.ClampToEdgeWrapping; t.needsUpdate = true; return t; };
    // for the sea: how deep it is near the edge, so that the surf follows the beach
    const z1 = -72, z2 = 72, sh = z2 - z1 + 1, S = new Uint8Array(nx * sh * 4); for (let j = 0; j < sh; j++) for (let i = 0; i < nx; i++) S[(j * nx + i) * 4] = max(0, min(255, (H[(z1 - D.z0 + j) * nx + i] + 2) * 100)); this.shore = tex(S, nx, sh); this.shoreBox = new THREE.Vector4(D.x0 - .5, z1 - .5, 1 / nx, 1 / sh);
    const mat = this.mat = sands({ mask: tex(a, hx, hz), hor: tex(b, hx, hz), floors, box: new THREE.Vector4(D.x0 - 1, D.z0 - 1, .5 / hx, .5 / hz) }); this.g = new THREE.Group(); this.nodes = new Map(); this.on = new Set();
    // the same triangles for every square: a grid, and a hem hanging down all round it so that no gap shows between two sizes
    const ix = [], w = N + 1, q = (a, b, c, d) => ix.push(a, b, c, b, d, c); for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) { const p = j * w + i; q(p, p + w, p + 1, p + w + 1); } const e = w * w; for (let i = 0; i < N; i++) { const L = [[i, 1], [(N - i) * w, -w], [N * w + N - i, -1], [i * w + N, w]]; for (let s = 0; s < 4; s++) { const [p, d] = L[s], h = e + s * w + i; q(p, p + d, h, h + 1); } } this.ix = new THREE.BufferAttribute(new Uint16Array(ix), 1); this.rim();
  }
  // exactly the surface that is drawn: each square metre is two triangles
  at(x, z) { const h = this.bare(x, z), b = this.bump ? this.bump(x, z) : -1e9; return b > h ? b : h; }                                  // (and whatever is lying on it: bump(x, z) says how high)
  bare(x, z) { const { nx, nz, H } = this, u = max(0, min(nx - 1.001, x - this.x0)), v = max(0, min(nz - 1.001, z - this.z0)), i = u | 0, j = v | 0, a = j * nx + i, s = u - i, t = v - j, p = H[a], q = H[a + 1], r = H[a + nx], o = H[a + nx + 1]; return s + t < 1 ? p + (q - p) * s + (r - p) * t : o + (r - o) * (1 - s) + (q - o) * (1 - t); }
  normal(x, z, e = .7, out = new THREE.Vector3()) { return out.set(this.at(x - e, z) - this.at(x + e, z), 2 * e, this.at(x, z - e) - this.at(x, z + e)).normalize(); }
  // 0 where it is loose sand, 1 where people have trodden it flat
  trodden(x, z) { const i = Math.round((x - this.x0) / 2), j = Math.round((z - this.z0) / 2); return i < 0 || j < 0 || i >= this.hx || j >= this.hz ? 0 : this.soil[j * this.hx + i] / 63; }
  hit(x, y, z, far) { const h = this.at(x, z); if (h > y + .02 || y - h >= far) return null; const land = this; return { point: new THREE.Vector3(x, h, z), distance: max(0, y - h), land: true, get face() { return { normal: land.normal(x, z) }; } }; }
  // looking along a line: where it goes into a dune
  ray(o, d, far) { let t = 0, y0 = o.y - this.at(o.x, o.z); if (y0 < 0) return null; while (t < far) { const s = max(.35, y0 * .55); t += s; const y = o.y + d.y * t - this.at(o.x + d.x * t, o.z + d.z * t); if (y < 0) { const k = t - s + s * y0 / (y0 - y); return k < far ? k : null; } y0 = y; } return null; }
  square(l, i, j) {
    const key = l * 1e6 + i * 1e3 + j, had = this.nodes.get(key); if (had) return had; const { nx, nz, H } = this, st = 1 << l, w = N + 1, n = w * w + 4 * w, P = new Float32Array(n * 3), Q = new Int8Array(n * 4), oi = i * N * st, oj = j * N * st; let lo = 1e9, hi = -1e9, o = 0;
    const put = (a, b, drop) => { const u = min(nx - 1, oi + a * st), v = min(nz - 1, oj + b * st), h = H[v * nx + u], L = H[v * nx + max(0, u - st)], R = H[v * nx + min(nx - 1, u + st)], T = H[max(0, v - st) * nx + u], B = H[min(nz - 1, v + st) * nx + u], sx = L - R, sz = T - B, m = 127 / hypot(sx, sz, 2 * st); P[o * 3] = this.x0 + u; P[o * 3 + 1] = h - drop; P[o * 3 + 2] = this.z0 + v; Q[o * 4] = sx * m; Q[o * 4 + 1] = 2 * st * m; Q[o * 4 + 2] = sz * m; lo = min(lo, h - drop); hi = max(hi, h); o++; };
    for (let b = 0; b < w; b++) for (let a = 0; a < w; a++) put(a, b, 0); const hem = .5 + st * .9; for (let k = 0; k < w; k++) put(k, 0, hem); for (let k = 0; k < w; k++) put(0, N - k, hem); for (let k = 0; k < w; k++) put(N - k, N, hem); for (let k = 0; k < w; k++) put(N, k, hem);
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(Q, 4, true)); g.setIndex(this.ix); const s = N * st / 2; g.boundingSphere = new THREE.Sphere(new THREE.Vector3(this.x0 + oi + s, (lo + hi) / 2, this.z0 + oj + s), hypot(s, s, (hi - lo) / 2)); g.boundingBox = null;
    const m = new THREE.Mesh(g, this.mat); m.receiveShadow = true; m.castShadow = false; m.matrixAutoUpdate = false; m.visible = false; m.renderOrder = -1; this.g.add(m); this.nodes.set(key, m); return m;
  }
  // past the edge of the sheet it goes on, much the same, until the haze has it
  rim() {
    const P = [], I = [], x0 = this.x0, x1 = x0 + this.nx - 1, z0 = this.z0, z1 = 30, n = round((z1 - z0) / 4), nw = round((x1 - x0) / 4), D = [-3, .5, 16, 42, 84, 150, 250, 420, 760, 1500], K = D.length, ring = []; for (let i = 0; i <= n; i++) ring.push([x0, z1 + (z0 - z1) * i / n, -1, i / n]); for (let i = 1; i <= nw; i++) ring.push([x0 + (x1 - x0) * i / nw, z0, 2 * i / nw - 1, 1]); for (let i = 1; i <= n; i++) ring.push([x1, z0 + (z1 - z0) * i / n, 1, 1 - i / n]);
    const wave = (x, z) => 5.5 + 3.4 * sin(x * .019 + 1.3 * sin(z * .008)) * sin(z * .015 + .7) + 1.6 * sin(x * .041 - z * .033);
    ring.forEach(([x, z, a, b], i) => { const y = this.at(x, z), dry = sm(-1, 2.5, y); D.forEach((d, j) => { const X = x + a * d, Z = z - b * d, w = sm(4, 90, d), f = sm(300, 1200, d); P.push(X, j ? (y - .03) * (1 - w) + w * ((wave(X, Z) * (1 - f) + 2 * f) * dry - 2 * (1 - dry)) : this.at(X, Z) - 4, Z);      /* the hem goes well in under the sheet */
      if (i && j < K - 1) { const p = (i - 1) * K + j; I.push(p, p + K, p + 1, p + 1, p + K, p + K + 1); } }); });
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); g.setIndex(I); g.computeVertexNormals(); const N = g.attributes.normal; let up = 0; for (let i = 0; i < N.count; i++) up += N.getY(i); if (up < 0) console.warn('rim: upside down'); const m = new THREE.Mesh(g, this.mat); m.receiveShadow = false; m.frustumCulled = false; m.renderOrder = -1; this.g.add(m);
  }
  tick(cam) {
    const K = this.low ? .62 : .95, now = this.next ??= new Set(), c = cam.position; now.clear();
    const go = (l, i, j) => { const s = N << l, x = this.x0 + i * s, z = this.z0 + j * s, d = hypot(max(0, x - c.x, c.x - x - s), max(0, z - c.z, c.z - z - s), max(0, c.y - 30) * .6); if (l && d < s * K) { for (let b = 0; b < 2; b++) for (let a = 0; a < 2; a++) go(l - 1, i * 2 + a, j * 2 + b); return; } now.add(this.square(l, i, j)); };
    for (let j = 0; j * (N << TOP) < this.nz - 1; j++) for (let i = 0; i * (N << TOP) < this.nx - 1; i++) go(TOP, i, j); for (const m of this.on) if (!now.has(m)) m.visible = false; for (const m of now) m.visible = true; const was = this.on; this.on = now; this.next = was;
  }
}
