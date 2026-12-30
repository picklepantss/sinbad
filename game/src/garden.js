// The garden behind the door. It was drawn with a pencil on a very large sheet of paper, and whoever drew it only ever painted what
// was in shadow. So there's nothing to stand on but shade, and there's one lamp, and a goat is carrying it.
//   garden.lamp          where the light is                    garden.cast(shape, x, z, w, h, o)   something that gets in its way
//   garden.dark(x, z)    how much of a shadow there is, 0..1   garden.grip(x, z)                   whose, and which part of it: to be carried along by
//   Shaders and feet ask the same question in the same way, so what looks painted is painted.
import * as THREE from 'three';
import { light, glow } from './paint.js';
import { Ground } from './player.js';
import { model, baked } from './world.js';
import { damp, clamp, smooth, lerp } from './body.js';
const { sin, cos, PI, abs, min, max, hypot, atan2, sqrt, random, floor, sign } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), O3 = new THREE.Object3D(), K = new THREE.Color();
export const UP = 200, N = 16, DENS = 7, PAPER = '#f4ecdc';
const wob = i => { const q = sin(i * 12.9898 + 4.1) * 43758.5453; return q - floor(q); };
// where everything is
export const DOOR = [0, 0], DIAL = [0, 32, 11.5], B1 = [0, 18.4], B2 = [0, 45.6], WALL = 55, AVE = [58.5, 87], B3 = [0, 91], SEA = [0, 113.5, 21, 18.5], TREE = [0, 142], END = 156;

// ---------------------------------------------------------------- the shapes of things, cut out of black paper. x: -.5 to .5, y: 0 to 1
const poly = (c, P) => { c.beginPath(); P.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x, y)); c.closePath(); c.fill(); }, disc = (c, x, y, r, s = r) => { c.beginPath(); c.ellipse(x, y, r, s, 0, 0, 7); c.fill(); }, stroke = (c, w, ...P) => { c.lineWidth = w; c.lineCap = c.lineJoin = 'round'; c.beginPath(); P.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x, y)); c.stroke(); };
const CUT = {
  full: c => c.fillRect(-.5, 0, 1, 1),
  gate: c => poly(c, [[-1.55, 0], [1.42, 0], [1.46, 1.3], [1.40, 2.15], [1.52, 2.75], [1.36, 3.15], [1.02, 3.22], [.86, 3.48], [.40, 3.56], [.15, 3.42], [-.34, 3.58], [-.62, 3.40], [-.98, 3.44], [-1.24, 3.02], [-1.50, 2.92], [-1.44, 1.9], [-1.58, 1.0]].map(([x, y]) => [-x / 3.2, y / 3.6])),
  gnomon: c => { poly(c, [[-.5, 0], [.5, 0], [.5, .05], [.40, .10], [.32, .15], [.22, .15], [.12, .81], [0, .92], [-.12, .81], [-.22, .15], [-.32, .15], [-.40, .10], [-.5, .05]]); disc(c, 0, .955, .085, .045); },
  cypress: c => { c.beginPath(); c.moveTo(0, 1); c.bezierCurveTo(.24, .80, .50, .42, .44, .20); c.bezierCurveTo(.38, .06, .20, .05, .10, .06); c.lineTo(.09, 0); c.lineTo(-.09, 0); c.lineTo(-.10, .06); c.bezierCurveTo(-.20, .05, -.38, .06, -.44, .20); c.bezierCurveTo(-.50, .42, -.24, .80, 0, 1); c.fill(); },
  // the Sultan, at six, with his arms out so there's more of him
  boy: c => { disc(c, 0, .845, .27, .13); disc(c, 0, .955, .10, .05); disc(c, 0, .70, .155, .125); poly(c, [[-.13, .60], [.13, .60], [.24, .16], [-.24, .16]]); stroke(c, .085, [-.08, .54], [-.30, .50], [-.44, .62]); stroke(c, .085, [.08, .54], [.30, .50], [.44, .62]); disc(c, -.45, .65, .05); disc(c, .45, .65, .05); stroke(c, .09, [-.10, .18], [-.11, .03], [-.18, .03]); stroke(c, .09, [.10, .18], [.11, .03], [.18, .03]); },
  ship: c => { poly(c, [[-.50, .30], [-.40, .10], [-.24, .0], [.24, .0], [.40, .10], [.50, .34], [.38, .27], [.20, .235], [-.20, .235], [-.38, .26]]); poly(c, [[-.02, .2], [.02, .2], [.015, .98], [-.015, .98]]); c.beginPath(); c.moveTo(-.36, .37); c.quadraticCurveTo(-.10, .29, .24, .40); c.quadraticCurveTo(.46, .62, .38, .90); c.quadraticCurveTo(.02, .74, -.36, .37); c.fill(); poly(c, [[.0, .90], [.16, .95], [0, 1]]); },
  tree: c => { poly(c, [[-.14, 0], [.14, 0], [.07, .10], [.07, .42], [-.07, .42], [-.07, .10]]); for (const [x, y, r, s] of [[-.30, .60, .20, .13], [.30, .62, .20, .13], [0, .78, .28, .19], [-.14, .56, .2, .14], [.14, .56, .2, .14], [-.38, .52, .11, .09], [.39, .53, .10, .09]]) disc(c, x, y, r, s); },
  wall: c => { c.fillRect(-.5, 0, 1, .84); for (let i = 0; i < 20; i++) { const x = -.475 + i * .05; poly(c, [[x - .018, .83], [x + .018, .83], [x + .018, .90], [x, 1], [x - .018, .90]]); } },
  urn: c => { poly(c, [[-.22, 0], [.22, 0], [.14, .06], [.38, .34], [.34, .48], [.40, .56], [-.40, .56], [-.34, .48], [-.38, .34], [-.14, .06]]); for (let i = 0; i < 9; i++) stroke(c, .05, [0, .54], [(i - 4) * .115, .92 - abs(i - 4) * .07]); },
  bower: c => { c.lineWidth = .07; c.beginPath(); c.ellipse(0, .60, .44, .34, 0, 0, PI); c.stroke(); disc(c, 0, .97, .04); stroke(c, .05, [-.44, 0], [-.44, .62]); stroke(c, .05, [.44, 0], [.44, .62]); stroke(c, .05, [-.44, .61], [.44, .61]); for (let i = 0; i < 26; i++) { const a = i / 25 * PI; disc(c, cos(a) * .44, .60 + sin(a) * .34, .05 + .03 * wob(i)); } },
  goat: c => { poly(c, [[-.40, .30], [-.42, .62], [.12, .64], [.20, .84], [.42, .80], [.44, .70], [.24, .62], [.18, .30]]); stroke(c, .05, [.20, .82], [.12, .98], [0, .96]); for (const x of [-.36, -.26, .04, .13]) stroke(c, .06, [x, .34], [x, .02]); stroke(c, .05, [-.42, .60], [-.48, .70]); },
};
const NAMES = Object.keys(CUT), TW = 256, COLS = 4, ROWS = 4;
function shapes() {
  const W = TW * COLS, H = TW * ROWS, cv = document.createElement('canvas'); cv.width = W; cv.height = H; const c = cv.getContext('2d', { willReadFrequently: true }); c.fillStyle = c.strokeStyle = '#fff';
  NAMES.forEach((n, i) => { c.save(); c.beginPath(); c.rect(i % COLS * TW, floor(i / COLS) * TW, TW, TW); c.clip(); c.translate((i % COLS + .5) * TW, (floor(i / COLS) + 1) * TW - 8); c.scale(TW - 16, -(TW - 16)); CUT[n](c); c.restore(); });
  const px = c.getImageData(0, 0, W, H).data; let a = new Float32Array(W * H), b = new Float32Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) a[y * W + x] = px[(y * W + x) * 4 + 3] / 255;
  // soft all the way round the edge, a tile at a time, so that how far in you are can be read off it. (The bottom isn't an edge: that's the ground)
  const R = 5; for (let pass = 0; pass < 2; pass++) { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const x0 = x - x % TW; let s = 0; for (let k = -R; k <= R; k++) { const q = x + k; s += q < x0 || q >= x0 + TW ? 0 : a[y * W + q]; } b[y * W + x] = s / (2 * R + 1); } for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const y0 = y - y % TW, base = y0 + TW - 9; let s = 0; for (let k = -R; k <= R; k++) { const q = y + k; s += q < y0 ? 0 : b[min(q, base) * W + x]; } a[y * W + x] = s / (2 * R + 1); } }
  const d = new Uint8Array(W * H); for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) d[(H - 1 - y) * W + x] = a[y * W + x] * 255; const t = new THREE.DataTexture(d, W, H, THREE.RedFormat, THREE.UnsignedByteType); t.minFilter = t.magFilter = THREE.LinearFilter; t.unpackAlignment = 1; t.needsUpdate = true; return { t, d, W, H };
}
const read = (S, i, u, v) => { const x = (i % COLS) * TW + 8 + u * (TW - 16) - .5, y = (ROWS - 1 - floor(i / COLS)) * TW + 8 + v * (TW - 16) - .5, x0 = floor(x), y0 = floor(y), fx = x - x0, fy = y - y0, g = (a, b) => S.d[clamp(b, 0, S.H - 1) * S.W + clamp(a, 0, S.W - 1)]; return ((g(x0, y0) * (1 - fx) + g(x0 + 1, y0) * fx) * (1 - fy) + (g(x0, y0 + 1) * (1 - fx) + g(x0 + 1, y0 + 1) * fx) * fy) / 255; };

// ---------------------------------------------------------------- the same thing, said to the graphics card
const SHADE = `
#define N ${N}
uniform vec3 lamp; uniform vec4 cA[N], cB[N]; uniform vec3 cC[N]; uniform vec4 den[${DENS}]; uniform highp sampler2D shapes; uniform sampler2D brush; uniform float dusk, gT; uniform vec3 paper;
float shadeAt(vec3 q){ float s = 0.;
  for (int i = 0; i < N; i++) { if (cA[i].w < .5) continue; vec2 n = cB[i].zw, d = q.xz - lamp.xz; float t = dot(cA[i].xz - lamp.xz, n) / dot(d, n); if (!(t > 0.) || t > .993) continue; vec2 p = lamp.xz + d * t - cA[i].xz; vec2 u = vec2((p.x * n.y - p.y * n.x) / cB[i].x + .5, (lamp.y + (q.y - lamp.y) * t - cA[i].y) / cB[i].y); if (min(u.x, u.y) < 0. || max(u.x, u.y) > 1.) continue; s = max(s, textureLod(shapes, cC[i].xy + (u * .9375 + .03125) * .25, 0.).r * smoothstep(1., .86, length(d) * (1. - t) / cC[i].z)); }
  for (int i = 0; i < ${DENS}; i++) if (den[i].w > .01 && q.y < 3.4) s = max(s, smoothstep(den[i].z + .22, den[i].z - .22, distance(q.xz, den[i].xy)) * den[i].w);
  return s; }
float brushy(vec2 p){ return texture2D(brush, p * .115).r * .6 + texture2D(brush, p.yx * .43 + .31).g * .4 - .5; }
// how painted it is just here. The last of it goes a brushstroke at a time
float wash(vec3 q, float b){ float s = smoothstep(.44, .56, shadeAt(q) + b * .24); return max(s, smoothstep(.40, .60, dusk * 1.5 - .25 + b * .5)); }
vec3 sheet(vec2 p){ float f = texture2D(brush, p * .9).b, g = texture2D(brush, p * .07 + .3).r; return paper * (1. - .05 * (f - .5) - .05 * (g - .5)); }
vec3 far(vec3 col, float L, float s){ vec3 h = mix(paper, vec3(.045, .085, .23), dusk); return mix(col, h, 1. - exp(-pow(L * .0088, 2.2))); }`;
const SKIN = `#include <common>
#include <skinning_pars_vertex>`;

// ---------------------------------------------------------------- what's drawn on the ground, and what it's like where it's been painted
const X0 = -34, X1 = 34, Z0 = -14, Z1 = 162, PW = 1024, PH = 2048, GREEN = '#3d7d69', GREEN2 = '#4f9170', BED = '#2c5f5c', TILE = '#cf8f7c', TILE2 = '#e6b995', LAP = '#2f5f9a', CREAM = '#eed9ae', WATER = '#2b8fa0', DEEPW = '#1e5f86';
const star8 = (r, k = .541, n = 8, a0 = PI / 8) => Array.from({ length: n * 2 + 1 }, (_, i) => { const a = a0 + i * PI / n, q = i & 1 ? r * k * 1.35 : r; return [cos(a) * q, sin(a) * q]; }), ring = (x, z, r, n = 48, a0 = 0, a1 = TAU, rz = r) => Array.from({ length: n + 1 }, (_, i) => { const a = a0 + (a1 - a0) * i / n; return [x + sin(a) * r, z + cos(a) * rz]; });
function plan() {
  const cv = document.createElement('canvas'); cv.width = PW; cv.height = PH; const c = cv.getContext('2d'), sx = PW / (X1 - X0), sz = PH / (Z1 - Z0); c.scale(sx, sz); c.translate(-X0, -Z0); const rect = (x0, z0, x1, z1, f) => { c.fillStyle = f; c.fillRect(x0, z0, x1 - x0, z1 - z0); }, blob = (x, z, r, f, rz = r) => { c.fillStyle = f; c.beginPath(); c.ellipse(x, z, r, rz, 0, 0, 7); c.fill(); }, line = (P, w, f) => { c.strokeStyle = f; stroke(c, w, ...P); }, fill = (P, f) => { c.fillStyle = f; poly(c, P); };
  rect(X0, Z0, X1, Z1, GREEN); for (let i = 0; i < 150; i++) blob(lerp(X0, X1, wob(i)), lerp(Z0, Z1, wob(i + 400)), 1.2 + 2.6 * wob(i + 90), i & 1 ? GREEN2 : '#357264', 1 + 2 * wob(i + 77));
  // the first walk
  rect(-1.9, -8, 1.9, 21, TILE); rect(-2.15, -8, -1.9, 21, CREAM); rect(1.9, -8, 2.15, 21, CREAM); for (const s of [-1, 1]) for (const z of [4.5, 10.5]) { fill(star8(3.2).map(([x, y]) => [s * 7.4 + x, z + 2 + y]), BED); blob(s * 7.4, z + 2, 1.1, CREAM); } for (let i = 0; i < 15; i++) fill(star8(.62).map(([x, y]) => [x, -5 + i * 1.72 + y]), i & 1 ? LAP : CREAM);
  // the clock
  { const [x, z, r] = DIAL; blob(x, z, r + 1.2, CREAM); blob(x, z, r + .8, LAP); blob(x, z, r - 1.9, CREAM); blob(x, z, r - 2.2, TILE2); fill(star8(r - 2.4, .60, 12, PI / 12).map(([a, b]) => [x + a, z + b]), TILE); fill(star8(5.6, .56).map(([a, b]) => [x + a, z + b]), LAP); fill(star8(4.4, .56).map(([a, b]) => [x + a, z + b]), CREAM); blob(x, z, 2.0, TILE); for (let i = 0; i < 12; i++) { const a = i * PI / 6; blob(x + sin(a) * (r - .55), z + cos(a) * (r - .55), .86, CREAM); } }
  rect(-1.9, 43, 1.9, 58, TILE); rect(-30, WALL - 2.6, 30, WALL - .2, BED); rect(-1.9, WALL - 3, 1.9, WALL, TILE);
  // the walk with the trees
  rect(-2.5, 55.4, 2.5, 94, TILE2); rect(-2.8, 55.4, -2.5, 94, LAP); rect(2.5, 55.4, 2.8, 94, LAP); for (let i = 0; i < 20; i++) fill(star8(.95).map(([x, y]) => [x, 57 + i * 1.92 + y]), i & 1 ? TILE : LAP);
  // the sea, as it was explained to somebody who hadn't seen it
  { const [x, z, a, b] = SEA; blob(x, z, a + .9, CREAM, b + .9); blob(x, z, a, WATER, b); blob(x, z, a * .8, '#257f97', b * .78); blob(x, z, a * .55, DEEPW, b * .52); for (let i = 0; i < 70; i++) { const q = wob(i) * TAU, r = sqrt(wob(i + 31)) * .92, X = x + sin(q) * a * r, Z = z + cos(q) * b * r; line(ring(X, Z, .55, 9, -1.2, 1.2), .13, '#8fd6cc'); } }
  rect(-1.9, 131.5, 1.9, 138, TILE); blob(TREE[0], TREE[1], 10.5, '#356f60'); blob(TREE[0], TREE[1], 9.2, '#4a8a68'); for (let i = 0; i < 90; i++) { const q = wob(i + 7) * TAU, r = 9 * sqrt(wob(i + 8)); blob(TREE[0] + sin(q) * r, TREE[1] + cos(q) * r, .10 + .1 * wob(i), ['#f0c46a', '#e98a8f', '#f7ead2'][i % 3]); }
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.flipY = false; t.generateMipmaps = true; t.minFilter = THREE.LinearMipmapLinearFilter; t.anisotropy = 4; return t;
}
// the pencil: every line twice, not quite in the same place, and a little too long at the corners
function pencil() {
  const pos = [], uv = [], ix = [], L = []; let seed = 0; const add = (P, w = .045, twice = 1) => { for (let k = 0; k <= twice; k++) L.push([P, w * (k ? .7 : 1), k]); };
  const line = (x0, z0, x1, z1, w) => { const n = max(2, floor(hypot(x1 - x0, z1 - z0) / 1.6)), e = .5 / max(1, hypot(x1 - x0, z1 - z0)); add(Array.from({ length: n + 1 }, (_, i) => { const t = -e + (1 + 2 * e) * i / n; return [lerp(x0, x1, t), lerp(z0, z1, t)]; }), w); }, loop = (P, x, z, w) => { for (let i = 0; i < P.length - 1; i++) line(P[i][0] + x, P[i][1] + z, P[i + 1][0] + x, P[i + 1][1] + z, w); };
  line(-1.9, -8, -1.9, 20); line(1.9, -8, 1.9, 20); line(0, -10, 0, 152, .02); for (let i = 0; i < 15; i++) loop(star8(.62), 0, -5 + i * 1.72, .03); for (const s of [-1, 1]) for (const z of [4.5, 10.5]) { loop(star8(3.2), s * 7.4, z + 2, .04); add(ring(s * 7.4, z + 2, 1.1), .03); add(ring(s * 7.4, z + 2, 3.5), .015); }
  { const [x, z, r] = DIAL; for (const q of [r + 1.2, r + .8, r - 1.9, r - 2.2]) add(ring(x, z, q, 90), .04); loop(star8(r - 2.4, .60, 12, PI / 12), x, z, .035); loop(star8(5.6, .56), x, z, .035); add(ring(x, z, 2.0), .03); for (let i = 0; i < 12; i++) { const a = i * PI / 6; add(ring(x + sin(a) * (r - .55), z + cos(a) * (r - .55), .86, 20), .03); line(x + sin(a) * (r + 1.2), z + cos(a) * (r + 1.2), x + sin(a) * (r + 2.0), z + cos(a) * (r + 2.0), .05); } line(-r - 3, z, r + 3, z, .015); }
  line(-1.9, 43, -1.9, WALL); line(1.9, 43, 1.9, WALL); line(-30, WALL - 2.6, 30, WALL - 2.6, .04); line(-2.5, 55.4, -2.5, 94); line(2.5, 55.4, 2.5, 94); for (let i = 0; i < 20; i++) loop(star8(.95), 0, 57 + i * 1.92, .03);
  { const [x, z, a, b] = SEA; add(ring(x, z, a, 90, 0, TAU, b), .05); add(ring(x, z, a + .9, 90, 0, TAU, b + .9), .03); for (let i = 0; i < 70; i++) { const q = wob(i) * TAU, r = sqrt(wob(i + 31)) * .92; add(ring(x + sin(q) * a * r, z + cos(q) * b * r, .55, 9, -1.2, 1.2), .035, 0); } }
  add(ring(TREE[0], TREE[1], 9.2, 70), .04); line(-1.9, 131.5, -1.9, 134); line(1.9, 131.5, 1.9, 134); for (const s of [-1, 1]) { line(s * 27, -8, s * 27, 152, .05); line(s * 27.8, -8, s * 27.8, 152, .03); } for (const z of [-8, 152]) line(-27, z, 27, z, .05);
  for (const [P, w, k] of L) { const s = seed++; let l = 0; P.forEach(([x, z], i) => { const a = P[max(0, i - 1)], b = P[min(P.length - 1, i + 1)], dx = b[0] - a[0], dz = b[1] - a[1], d = hypot(dx, dz) || 1, j = .035, X = x + (wob(s * 31 + i) - .5) * j * 2 + k * .05 * (wob(s) - .5), Z = z + (wob(s * 17 + i + 9) - .5) * j * 2 + k * .05 * (wob(s + 5) - .5), q = w * (.8 + .5 * wob(s + i * 3)); if (i) l += hypot(x - P[i - 1][0], z - P[i - 1][1]); const m = pos.length / 3; pos.push(X - dz / d * q, 0, Z + dx / d * q, X + dz / d * q, 0, Z - dx / d * q); uv.push(l, -1, l, 1); if (i) ix.push(m - 2, m - 1, m, m, m - 1, m + 1); }); }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2)); g.setIndex(ix); return g;
}

// ---------------------------------------------------------------- flowers. They're part of the page: they lie down in the light, and in the shade they stand up
const INK = '#2b2347', BLOOM = [
  (c, F, L) => { for (const [x, h, r, q] of [[-.24, .62, -.16, '#e8b04a'], [.05, .92, .02, '#d8504f'], [.28, .70, .18, '#d8504f']]) { L(.045, '#4f9a62', [x * .4, 0], [x, h * .6], [x + r * .2, h - .16]); F('#5ba56a', [[x * .4, 0], [x + .16, h * .42], [x + .06, h * .1]]); F(q, [[x + r * .2 - .10, h - .20], [x + r * .2 - .12, h + .02], [x + r * .2 - .05, h - .05], [x + r * .2, h + .05], [x + r * .2 + .05, h - .05], [x + r * .2 + .12, h + .02], [x + r * .2 + .10, h - .20], [x + r * .2, h - .27]]); } },
  (c, F, L, D) => { for (const [x, y, r, q] of [[-.25, .24, .24, '#3d8a62'], [.24, .24, .24, '#3d8a62'], [0, .42, .30, '#4c9a68']]) D(q, x, y, r); for (const [x, y, r, q] of [[-.26, .36, .11, '#e98a9a'], [.06, .58, .13, '#d9485f'], [.28, .34, .11, '#f3c9b4'], [-.08, .28, .10, '#d9485f'], [.20, .62, .07, '#e98a9a']]) { D(q, x, y, r); D('rgba(43,35,71,.25)', x + r * .1, y - r * .1, r * .45); } },
  (c, F) => { for (let i = 0; i < 9; i++) { const x = (i - 4) * .045, t = (i - 4) * .12, h = .95 - abs(i - 4) * .09 - (i % 2) * .14; F(i & 1 ? '#5ba56a' : '#3d8a62', [[x - .035, 0], [x + t * .4 - .03, h * .55], [x + t, h], [x + t * .4 + .04, h * .5], [x + .035, 0]]); } },
  (c, F, L, D) => { for (const [x, h] of [[-.16, .72], [.16, .92]]) { L(.04, '#4f9a62', [x * .3, 0], [x, h - .2]); F('#5ba56a', [[x * .3, 0], [x * 2.2, h * .55], [x * .8, h * .2]]); F('#5a6fc4', [[x, h - .22], [x - .15, h - .28], [x - .18, h - .12], [x - .05, h - .14]]); F('#5a6fc4', [[x, h - .22], [x + .15, h - .28], [x + .18, h - .12], [x + .05, h - .14]]); F('#8a8fe0', [[x - .07, h - .18], [x - .09, h], [x, h + .06], [x + .09, h], [x + .07, h - .18]]); D('#f0c04a', x, h - .17, .035); } },
  (c, F, L, D) => { for (const [x, h, r] of [[-.26, .50, .13], [.02, .82, .15], [.27, .58, .13]]) { L(.035, '#4f9a62', [x * .35, 0], [x, h]); for (let i = 0; i < 7; i++) { const a = i * TAU / 7; D('#f7ead2', x + cos(a) * r * .72, h + sin(a) * r * .72, r * .42); } D('#e8a23c', x, h, r * .42); } },
  (c, F) => { F('#2f8fa6', [[-.5, 0], [-.44, .34], [-.22, .62], [.08, .70], [.30, .54], [.30, .36], [.16, .32], [.06, .40], [.10, .48], [-.02, .50], [-.12, .36], [-.04, .16], [.24, .06], [.5, 0]]); F('#eafaf0', [[-.22, .62], [.08, .70], [.30, .54], [.30, .36], [.24, .50], [.06, .60], [-.14, .54]]); },
  (c, F, L, D) => { F('#ef9a4a', [[-.40, .60], [-.20, .78], [.10, .74], [.28, .56], [.10, .40], [-.20, .40]]); F('#e8703a', [[.24, .56], [.46, .76], [.42, .54], [.46, .36]]); F('#e8703a', [[-.10, .76], [.04, .92], [.08, .74]]); D('#fff', -.24, .62, .045); D(INK, -.25, .62, .02); },
  (c, F, L, D) => { for (const [x, h] of [[-.2, .66], [0, .96], [.18, .78]]) { L(.03, '#5ba56a', [x * .4, 0], [x, h]); D('#8a5a48', x, h - .1, .045, .12); } F('#4f9a62', [[-.05, 0], [-.34, .8], [.02, .1]]); F('#4f9a62', [[.05, 0], [.38, .7], [0, .1]]); }];
function blooms() {
  const T = 256, n = BLOOM.length, cv = document.createElement('canvas'); cv.width = T * n; cv.height = T * 2; const c = cv.getContext('2d');
  for (let r = 0; r < 2; r++) BLOOM.forEach((f, i) => {
    c.save(); c.beginPath(); c.rect(i * T, r * T, T, T); c.clip(); c.translate((i + .5) * T, (r + 1) * T - 5); c.scale(T * .92, -T * .92); const ln = r ? 'rgba(92,84,104,.85)' : INK, w = r ? .014 : .022, go = () => { c.lineJoin = c.lineCap = 'round'; c.lineWidth = w; c.strokeStyle = ln; c.stroke(); };
    const F = (q, P) => { c.beginPath(); P.forEach(([x, y], k) => c[k ? 'lineTo' : 'moveTo'](x, y)); c.closePath(); c.fillStyle = r ? PAPER : q; c.fill(); go(); }, L = (W, q, ...P) => { stroke(c, W + w * 1.6, ...P); c.strokeStyle = r ? PAPER : q; stroke(c, W, ...P); }, D = (q, x, y, a, b = a) => { if (q[0] === 'r' && r) return; c.beginPath(); c.ellipse(x, y, a, b, 0, 0, 7); c.fillStyle = r ? PAPER : q; c.fill(); if (q[0] !== 'r') go(); };
    c.strokeStyle = ln; f(c, F, (W, q, ...P) => { c.strokeStyle = ln; L(W, q, ...P); }, D); c.restore();
  });
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 4; return t;
}
class Beds {
  constructor(garden, U, low) {
    this.g = garden; const L = this.L = [], put = (k, x, z, s = 1, f = 0) => L.push({ k, x, z, s: s * (.8 + .45 * wob(L.length * 3.3)), a: f + (wob(L.length * 1.7) - .5) * 1.5, up: 0, v: 0, c: 90 + 60 * wob(L.length) }), m = low ? .6 : 1;
    for (const s of [-1, 1]) for (let z = -5; z < 17; z += .62 / m) if (z > 1.2 || z < -1.2) { put(z * 3 % 2 < 1 ? 0 : 4, s * (2.6 + .3 * wob(z * 7)), z, .85); put(2, s * (3.3 + 1.4 * wob(z * 5)), z + .3, .8); }
    for (const s of [-1, 1]) for (const z of [6.5, 12.5]) for (let i = 0; i < 34 * m; i++) { const a = i * 2.399, r = 1.35 + 1.5 * sqrt(wob(i + z)); put([1, 0, 3, 4][floor(i / 9) % 4], s * 7.4 + sin(a) * r, z + cos(a) * r, .95); }
    { const [x, z, r] = DIAL, n = floor(110 * m); for (let i = 0; i < n; i++) { const a = i / n * TAU; if (abs(sin(a)) < .17) continue; put([0, 4, 3][i % 3], x + sin(a) * (r + 1.9), z + cos(a) * (r + 1.9), .95); if (i & 1) put(1, x + sin(a) * (r + 3.0), z + cos(a) * (r + 3.0), 1.25); if (i % 3 === 0) put(2, x + sin(a) * (r + 4.2), z + cos(a) * (r + 4.2), 1); } }
    for (let x = -24; x < 24; x += .8 / m) if (abs(x) > 2.4) { put([1, 0, 3][floor(abs(x)) % 3], x, WALL - 1.0 - .9 * wob(x), 1.05); }
    for (const s of [-1, 1]) for (let z = AVE[0] - 1; z < AVE[1] + 5; z += .55 / m) { put([4, 0, 3, 2][floor(z) % 4], s * (3.3 + .3 * wob(z * 3)), z, .85); if (wob(z) > .4) put(2, s * (6 + 4 * wob(z * 9)), z, 1); if (wob(z + 3) > .6) put(1, s * (6.5 + 5 * wob(z * 11)), z, 1.2); }
    { const [x, z, a, b] = SEA; for (let i = 0; i < 230 * m; i++) { const q = i * 2.399, r = sqrt((i + .5) / (230 * m)) * .95; put(i % 9 === 4 ? 6 : 5, x + sin(q) * a * r, z + cos(q) * b * r, i % 9 === 4 ? .8 : 1.05, 0); } for (let i = 0; i < 90 * m; i++) { const q = i / (90 * m) * TAU; if (abs(sin(q)) < .16) continue; put(7, x + sin(q) * (a + 1.3), z + cos(q) * (b + 1.3), 1.3); } }
    for (let i = 0; i < 260 * m; i++) { const q = i * 2.399, r = 2.6 + 6.8 * sqrt(i / (260 * m)); put([4, 2, 0, 3, 2, 1][i % 6], TREE[0] + sin(q) * r, TREE[1] + cos(q) * r, .85); }
    const n = L.length, V_ = [], U_ = [], I_ = []; for (const s of [-1, 1]) { const b = V_.length / 3, f = .42; for (const [u, v] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { V_.push(s * u * .5 * cos(f), v, u * .5 * sin(f)); U_.push(.5 + s * u * .5, v); } I_.push(b, b + 1, b + 2, b, b + 2, b + 3); }
    const g = new THREE.InstancedBufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(V_, 3)); g.setAttribute('uv', new THREE.Float32BufferAttribute(U_, 2)); g.setIndex(I_); g.instanceCount = n; g.setAttribute('at', new THREE.InstancedBufferAttribute(new Float32Array(L.flatMap(o => [o.x, o.z, o.a, o.s])), 4)); this.b = new THREE.InstancedBufferAttribute(new Float32Array(n * 2), 2).setUsage(THREE.DynamicDrawUsage); for (let i = 0; i < n; i++) this.b.array[i * 2 + 1] = L[i].k; g.setAttribute('st', this.b);
    this.mesh = new THREE.Mesh(g, new THREE.ShaderMaterial({ uniforms: { ...U, art: { value: blooms() } }, side: THREE.DoubleSide, alphaToCoverage: true, vertexShader: `attribute vec4 at; attribute vec2 st; varying vec2 vU; varying float vUp, vL, vK; varying vec3 vG; uniform float gT, dusk;
void main(){ float up = st.x, fold = clamp(1. - up, 0., 1.) * 1.545, tip = max(0., up - 1.) * 1.1, s = at.w * (st.y > 4.5 && st.y < 5.5 ? 1.25 : 1.); vec3 p = position * vec3(1., 1., mix(.05, 1., clamp(up, 0., 1.))) * s; p.x *= 1.; float sway = up * (.05 * sin(gT * 1.7 + at.x * .7 + at.y * .5)) * position.y; if (st.y > 4.5 && st.y < 6.5) { p.y += up * .10 * sin(gT * 2.1 + at.x * .8 + at.y * .6); p.x += up * .12 * sin(gT * 1.3 + at.y); }
  float a = fold - tip; p.yz = vec2(p.y * cos(a) + p.z * sin(a) * .3, -p.y * sin(a) + p.z * cos(a)); p.x += sway; float c = cos(at.z), n = sin(at.z); vec3 w = vec3(p.x * c + p.z * n + at.x, max(.022 + .010 * fract(at.x * 7.3 + at.y * 3.1), p.y + .02), -p.x * n + p.z * c + at.y); vU = vec2((uv.x * .985 + .0075 + floor(st.y + .5)) / ${BLOOM.length}., uv.y); vUp = up; vK = position.z; vec4 q = modelMatrix * vec4(w, 1.); vG = w; vL = length(q.xyz - cameraPosition); gl_Position = projectionMatrix * viewMatrix * q; }`,
      fragmentShader: `${SHADE}
uniform sampler2D art; varying vec2 vU; varying float vUp, vL, vK; varying vec3 vG;
void main(){ vec4 a = texture2D(art, vec2(vU.x, vU.y * .5 + .5)), b = texture2D(art, vec2(vU.x, vU.y * .5)); float k = smoothstep(.25, .5, vUp); vec4 c = mix(b, a, k); if (c.a < .4) discard; vec3 col = c.rgb; col *= mix(vec3(1.), mix(.80, 1.05, smoothstep(.0, .5, vU.y)) * mix(1., .90, step(.01, vK)) * mix(vec3(1.), vec3(.50, .58, .95), dusk * .55), k); if (k < .5) col = mix(sheet(vG.xz), col, .75); gl_FragColor = vec4(far(col, vL, k), smoothstep(.4, .6, c.a)); 
#include <colorspace_fragment>
}` })); this.mesh.frustumCulled = false; this.i = 0; this.rose = 0; }
  tick(dt) {
    const { L, g, b } = this, A = b.array, h = min(dt, .034); let rose = 0, fell = 0; const cx = g.eye.x, cz = g.eye.z;
    for (let i = 0; i < L.length; i++) { const o = L[i], d2 = (o.x - cx) ** 2 + (o.z - cz) ** 2; if (((i + this.i) & (d2 > 900 ? 7 : 1)) === 0) { const w = g.dark(o.x, o.z) > .5 ? 1 : 0; if (w !== o.w) { if (o.w !== undefined && d2 < 260) w ? rose++ : fell++; o.w = w; } } if (abs(o.up - (o.w || 0)) + abs(o.v) < .002) continue; const e = (o.w || 0) - o.up; o.v += (e * o.c * (o.w ? 1.6 : .8) - o.v * (o.w ? 9 : 13)) * h; o.up = max(0, o.up + o.v * h); if (!o.w && o.up < .004 && o.v < 0) o.up = o.v = 0; A[i * 2] = o.up; }
    this.i++; b.needsUpdate = true; this.rose += rose; this.fell = (this.fell || 0) + fell;
  }
}

// ---------------------------------------------------------------- all of it
export class Garden {
  static async load(G) { const M = await model('garden'); await new Promise(r => setTimeout(r)); return new Garden(G, M); }
  constructor(G, M) {
    this.G = G; this.M = M; const S = this.scene = new THREE.Scene(), g = this.g = new THREE.Group(); g.position.y = UP; S.add(g); S.background = K.set(PAPER).clone(); this.sun = new THREE.DirectionalLight(); S.add(this.sun, this.sun.target); this.t = 0; this.eye = v3(); this.S = shapes(); this.lamp = v3(0, 1.35, 4); this.list = []; this.dens = []; this.dusk = 0; this.casts = [];
    const vec = n => Array.from({ length: n }, () => new THREE.Vector4()); const U = this.U = { lamp: { value: this.lamp }, cA: { value: vec(N) }, cB: { value: vec(N) }, cC: { value: Array.from({ length: N }, () => new THREE.Vector3()) }, hole: { value: new THREE.Vector4(0, 0, 0, 0) }, foot: { value: new THREE.Vector4(0, 0, 0, 0) }, den: { value: vec(DENS) }, shapes: { value: this.S.t }, brush: light.brush, dusk: { value: 0 }, gT: { value: 0 }, paper: { value: K.set(PAPER).clone() } };
    const flat = (vs, fs, o = {}) => new THREE.ShaderMaterial({ ...o, uniforms: { ...U, ...o.uniforms }, vertexShader: vs, fragmentShader: `${SHADE}\n${fs}` });
    // the page
    { const m = new THREE.Mesh(new THREE.PlaneGeometry(460, 520).rotateX(-PI / 2).translate(0, 0, 74), flat(`varying vec3 vG; varying float vL; void main(){ vG = position; vec4 w = modelMatrix * vec4(position, 1.); gl_Position = projectionMatrix * viewMatrix * w; }`, `uniform sampler2D map; varying vec3 vG;
uniform vec4 hole, foot;
void main(){ vec2 q = vG.xz; float b = brushy(q); { vec2 e = q - hole.xy; if (hole.z > .01 && length(e) < hole.z * (1. + b * .9 + .16 * sin(atan(e.y, e.x) * 7.))) discard; } vec2 wq = q + (texture2D(brush, q * .31).rg - .5) * .42 + (texture2D(brush, q.yx * 1.1 + .2).rg - .5) * .13; float L = length(vG + vec3(0., ${UP}., 0.) - cameraPosition), s = wash(vec3(wq.x, 0., wq.y), b); vec3 b1 = texture2D(brush, q * .115).rgb - .5, b2 = texture2D(brush, q.yx * .43 + .31).rgb - .5; vec2 u = (q + (b2.rg + b1.gb) * .16 - vec2(${X0}., ${Z0}.)) / vec2(${X1 - X0}., ${Z1 - Z0}.), o = max(-u, u - 1.);
  vec3 col = texture2D(map, clamp(u, .002, .998)).rgb; col = mix(col, vec3(.10, .24, .30), smoothstep(0., .06, max(o.x, o.y))); col *= 1. + b1.r * .50 + b2.g * .24 + b2.b * .12; col *= mix(vec3(.93, .98, 1.10), vec3(1.07, 1., .90), clamp(.5 + b1.r * 1.8, 0., 1.)); 
  float raw = shadeAt(vec3(wq.x, 0., wq.y)) + b * .24, rim = smoothstep(.72, .56, raw) * s * (1. - dusk); col *= 1. - .34 * rim; col = mix(col, col * vec3(.42, .50, .95) + vec3(.0, .012, .05), dusk * .72);      /* paint collects at the edge, where it dries last */
  vec3 pg = sheet(q); float bleed = smoothstep(.26, .46, raw) * (1. - s); pg *= 1. - .05 * bleed; { float d = length(q - foot.xy); float k = smoothstep(foot.z, foot.z * .25, d) * foot.w; col *= 1. - .50 * k; float h = smoothstep(.30, .10, abs(fract((q.x + q.y * .7) * 11.) - .5)); pg = mix(pg, vec3(.42, .38, .46), k * (.18 + .55 * h)); } gl_FragColor = vec4(far(mix(pg, col, s), L, s), 1.);
#include <colorspace_fragment>
}`, { uniforms: { map: { value: plan() } } })); m.frustumCulled = false; m.renderOrder = -2; g.add(m); this.page = m; }
    { const m = new THREE.Mesh(pencil(), flat(`varying vec3 vG; varying vec2 vU; void main(){ vG = position; vU = uv; vec4 w = modelMatrix * vec4(position + vec3(0., .012, 0.), 1.); gl_Position = projectionMatrix * viewMatrix * w; }`, `varying vec3 vG; varying vec2 vU; void main(){ float b = brushy(vG.xz), s = wash(vec3(vG.x, 0., vG.z), b), L = length(vG + vec3(0., ${UP}., 0.) - cameraPosition), g = texture2D(brush, vG.xz * 1.9).g; float a = smoothstep(1., .2, abs(vU.y)) * (.30 + .75 * smoothstep(.30, .70, g)); a *= mix(.62, .0, s) * smoothstep(75., 20., L); if (a < .01) discard; gl_FragColor = vec4(vec3(.30, .27, .36), a); 
#include <colorspace_fragment>
}`, { transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); m.frustumCulled = false; m.renderOrder = -1; g.add(m); }
    // what's under the page: the same as what's over it
    { const m = this.under = new THREE.Mesh(new THREE.CircleGeometry(9, 32).rotateX(-PI / 2), new THREE.ShaderMaterial({ uniforms: U, vertexShader: `varying vec2 vG; void main(){ vG = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`, fragmentShader: `varying vec2 vG; uniform float gT; float h1(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); } void main(){ vec3 c = vec3(.016, .035, .125); for (int k = 0; k < 2; k++) { vec2 q = vG * (k == 0 ? 3.1 : 5.3), i = floor(q), f = fract(q) - .5; float r = h1(i + float(k) * 9.); c += vec3(1., .92, .7) * step(.62, r) * smoothstep(.20 * fract(r * 31.) + .05, .0, length(f)) * (.7 + .3 * sin(gT * 3. + r * 40.)); } gl_FragColor = vec4(c, 1.);\n#include <colorspace_fragment>\n}` })); m.position.y = -5; m.visible = false; g.add(m); }
    // the sky's paper too, until there's a night
    { const m = this.dome = new THREE.Mesh(new THREE.SphereGeometry(900, 32, 20), flat(`varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * viewMatrix * vec4(position + cameraPosition, 1.); gl_Position = p.xyww; }`, `varying vec3 vD; float h1(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
void main(){ vec3 d = normalize(vD); vec2 q = vec2(atan(d.x, d.z) * 3., d.y * 5.); float b = brushy(q * 2.2), b2 = texture2D(brush, q * .31).r - .5, s = smoothstep(.40, .60, dusk * 1.5 - .25 + b * .7 + d.y * .2); vec3 pg = paper * (1. - .035 * (texture2D(brush, q * 1.3).b - .5) - .03 * smoothstep(.0, .7, d.y)); vec3 nt = mix(vec3(.030, .075, .20), vec3(.012, .022, .085), smoothstep(.0, .65, d.y + b2 * .2)) * (1. + .5 * b2);
  vec2 c = d.xz / (abs(d.y) + .35) * 22., i = floor(c), f = fract(c) - .5; float r = h1(i), st = step(.86, r) * smoothstep(.16 * fract(r * 91.), .0, length(f - (vec2(h1(i + 3.), h1(i + 7.)) - .5) * .6)); nt += vec3(1., .93, .74) * st * smoothstep(.02, .2, d.y) * (.7 + .3 * sin(gT * 2. + r * 50.)); gl_FragColor = vec4(mix(pg, nt, s), 1.); 
#include <colorspace_fragment>
}`, { side: THREE.BackSide, depthWrite: false })); m.frustumCulled = false; m.renderOrder = -3; S.add(m); }
    // things that stand on it: paper on the side the lamp can see
    this.mat = flat(`varying vec3 vG, vN, vP; varying vec3 vC; varying float vL; attribute vec4 color;
void main(){ vec3 p = position, n = normal;
#ifdef USE_INSTANCING
  p = (instanceMatrix * vec4(p, 1.)).xyz; n = mat3(instanceMatrix) * n;
#endif
  vec4 w = modelMatrix * vec4(p, 1.); vP = position; vG = w.xyz - vec3(0., ${UP}., 0.); vN = normalize(mat3(modelMatrix) * n); vC = color.rgb; vL = length(w.xyz - cameraPosition); gl_Position = projectionMatrix * viewMatrix * w; }`, `varying vec3 vG, vN, vP; varying vec3 vC; varying float vL; uniform float bright;
void main(){ vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.), an = abs(n); vec2 q = an.y > .62 ? vG.xz : an.x > an.z ? vG.zy : vG.xy; float b = brushy(q * 1.6); vec3 tl = normalize(lamp - vG); float turn = smoothstep(.10, -.16, dot(n, tl) + b * .25), s = max(wash(vG, b), max(turn, smoothstep(.40, .60, dusk * 1.5 - .25 + b * .5))); s *= 1. - bright; vec3 b1 = texture2D(brush, q * .16).rgb - .5; vec3 col = vC * (1. + b1.r * .42 + b1.g * .2) * mix(.72, 1.08, n.y * .5 + .5); col = mix(col, col * vec3(.42, .50, .95) + vec3(.0, .012, .05), dusk * .62);
  float e = q.x + q.y * .6, hatch = smoothstep(.35, .12, abs(fract(e * 9.) - .5)) * smoothstep(.34, .10, dot(n, tl) + .3 * b) * .20; vec3 pg = sheet(q) * (1. - hatch) * mix(.95, 1.02, n.y * .5 + .5); pg = mix(pg, vC, .06); gl_FragColor = vec4(far(mix(pg, col, s), vL, s) + bright * vC * .6, 1.);
#include <colorspace_fragment>
}`, { side: THREE.DoubleSide, uniforms: { bright: { value: 0 } } });
    this.line = flat(`varying vec3 vG; varying float vL; void main(){ vec3 p = position, n = normal;
#ifdef USE_INSTANCING
  p = (instanceMatrix * vec4(p, 1.)).xyz; n = mat3(instanceMatrix) * n;
#endif
  vec4 w = modelMatrix * vec4(p, 1.); n = normalize(mat3(modelMatrix) * n); float d = length(w.xyz - cameraPosition), pen = .7 + .5 * sin(position.y * 9. + position.x * 7.) * sin(position.z * 8. + 1.); w.xyz += n * pen * clamp(d * .0018, .004, .05); vG = w.xyz - vec3(0., ${UP}., 0.); vL = d; gl_Position = projectionMatrix * viewMatrix * w; gl_Position.z += .0002 * gl_Position.w; }`, `varying vec3 vG; varying float vL; void main(){ float s = max(smoothstep(.4, .6, shadeAt(vG)), dusk); vec3 col = mix(vec3(.23, .20, .27), vec3(.030, .020, .055), s); gl_FragColor = vec4(far(col, vL, s), 1.); 
#include <colorspace_fragment>
}`, { side: THREE.BackSide });
    this.parts = {}; const solids = {}; for (const o of [...M.scene.children]) { if (/_solid$/.test(o.name)) solids[o.name.slice(0, -6)] = baked(o); else this.parts[o.name] = baked(o); } const solid = this.solid = [], stand = (n, x, z, a = 0, s = 1) => { const q = new THREE.Group(); q.position.set(x, 0, z); q.rotation.y = a; q.scale.setScalar(s); q.add(new THREE.Mesh(this.parts[n], this.mat), new THREE.Mesh(this.parts[n], this.line)); g.add(q); if (solids[n]) { const m = new THREE.Mesh(solids[n]); m.position.copy(q.position); m.rotation.copy(q.rotation); m.scale.copy(q.scale); g.add(m); solid.push(m); } return q; }, many = (n, P) => { const a = [this.mat, this.line].map(m => { const q = new THREE.InstancedMesh(this.parts[n], m, P.length); q.frustumCulled = false; g.add(q); return q; }); P.forEach(([x, z, r = 0, s = 1], i) => { O3.position.set(x, 0, z); O3.rotation.set(0, r, 0); O3.scale.setScalar(s); O3.updateMatrix(); a.forEach(q => q.setMatrixAt(i, O3.matrix)); if (solids[n]) { const m = new THREE.Mesh(solids[n]); m.position.copy(O3.position); m.rotation.copy(O3.rotation); m.scale.copy(O3.scale); g.add(m); solid.push(m); } }); O3.scale.setScalar(1); return a; };
    this.stand = stand; this.door = stand('door', 0, 0); this.gnomon = stand('gnomon', DIAL[0], DIAL[1]); for (const [x, z] of [B1, B2, B3]) stand('bower', x, z); this.tree = stand('tree', ...TREE, .3); const wl = []; for (let i = -6; i <= 6; i++) wl.push([i * 4, WALL]); many('wall', wl); this.cyp = []; for (let i = 0; i < 7; i++) for (const s of [-1, 1]) this.cyp.push([s * 4.6, AVE[0] + 2 + i * 4.1, i * 1.3 + s, .92 + .16 * wob(i * 2 + s)]); many('cypress', this.cyp);
    many('urn', [[-3.2, 1.4], [3.2, 1.4], [-3.2, WALL - 4], [3.2, WALL - 4], [-3.4, 131.6], [3.4, 131.6]]); this.low = G.low; this.beds = new Beds(this, U, G.low); g.add(this.beds.mesh);
    const fl = new THREE.Mesh(new THREE.BoxGeometry(120, 1, 260).translate(0, -.5, 74)); g.add(fl); solid.push(fl); this.ground = new Ground(g, ...solid); this.ground.tread = () => 2;
    // the lamp, and what holds it up
    { const q = this.lantern = new THREE.Group(), m = this.mat.clone(); m.uniforms = { ...this.mat.uniforms, bright: { value: 1 } }; q.add(new THREE.Mesh(this.parts.lamp, m), new THREE.Mesh(this.parts.lamp, this.line), this.h1 = glow('#ffd27a', 1.5, .55), this.h2 = glow('#ffc260', 4.2, .18)); this.h1.position.y = this.h2.position.y = .2; g.add(q); } this.post = stand('stand', 0, 5); this.toy = new THREE.Group(); this.toy.add(new THREE.Mesh(this.parts.toy, this.mat), new THREE.Mesh(this.parts.toy, this.line)); this.toy.visible = false; g.add(this.toy);
  }
  // something with a shape, between the lamp and the ground. yaw: which way it faces, if it doesn't turn to the lamp the way a tree does
  cast(shape, x, z, w, h, o = {}) { const c = { i: NAMES.indexOf(shape), x, z, y: 0, w, h, far: 60, on: 1, nx: 0, nz: 1, ...o }; this.list.push(c); return c; }
  drop(c) { this.list = this.list.filter(q => q !== c); }
  shade(x, z, r) { const d = { x, z, r, k: 1 }; this.dens.push(d); return d; }
  // before anybody asks anything: which way everything is turned
  turn() {
    const L = this.lamp, U = this.U; L.y += UP; L.y -= UP; const near = this.list.filter(c => c.on); if (near.length > N) near.sort((a, b) => hypot(a.x - this.eye.x, a.z - this.eye.z) - hypot(b.x - this.eye.x, b.z - this.eye.z)); this.now = near.slice(0, N);
    for (let i = 0; i < N; i++) { const c = this.now[i], A = U.cA.value[i]; if (!c) { A.w = 0; continue; } if (c.yaw !== undefined) { c.nx = sin(c.yaw); c.nz = cos(c.yaw); } else { const dx = L.x - c.x, dz = L.z - c.z, d = hypot(dx, dz) || 1; c.nx = dx / d; c.nz = dz / d; } A.set(c.x, c.y, c.z, 1); U.cB.value[i].set(c.w, c.h, c.nx, c.nz); U.cC.value[i].set(c.i % COLS / COLS, (ROWS - 1 - floor(c.i / COLS)) / ROWS, c.far); }
    for (let i = 0; i < DENS; i++) { const d = i ? this.dens[i - 1] : this.her; d ? U.den.value[i].set(d.x, d.z, d.r, d.k) : U.den.value[i].set(0, 0, 0, 0); }
  }
  meet(c, x, z, y = 0) { const L = this.lamp, dx = x - L.x, dz = z - L.z, t = ((c.x - L.x) * c.nx + (c.z - L.z) * c.nz) / (dx * c.nx + dz * c.nz); if (!(t > 0) || t > .993) return null; const px = L.x + dx * t - c.x, pz = L.z + dz * t - c.z, u = (px * c.nz - pz * c.nx) / c.w + .5, v = (L.y + (y - L.y) * t - c.y) / c.h; if (u < 0 || u > 1 || v < 0 || v > 1) return null; const f = hypot(dx, dz) * (1 - t) / c.far; return f > 1 ? null : { c, u, v, m: read(this.S, c.i, u, v) * clamp((1 - f) / .14) }; }
  // and back: where on the ground that bit of its shadow is
  place(k, o = v3()) { const { c, u, v } = k, L = this.lamp, w = (u - .5) * c.w, cx = c.x + c.nz * w, cz = c.z - c.nx * w, t = max(.012, 1 - (c.y + v * c.h) / L.y), ex = cx - L.x, ez = cz - L.z, l = hypot(ex, ez) || 1, q = min(1 / t, 1 + c.far * .88 / l); return o.set(L.x + ex * q, 0, L.z + ez * q); }
  dark(x, z, y = 0) { if (this.dusk > .5) return 1; let s = 0; for (const c of this.now || []) { const q = this.meet(c, x, z, y); if (q && q.m > s) s = q.m; } for (const d of this.dens) s = max(s, clamp((d.r + .22 - hypot(x - d.x, z - d.z)) / .44) * d.k); return s; }
  // whose shadow she's standing in. What stays put is held on to first
  grip(x, z, was) { for (const d of this.dens) if (d.k > .5 && hypot(x - d.x, z - d.z) < d.r) return { den: d }; if (was?.c?.on) { const q = this.meet(was.c, x, z); if (q && q.m > .30) return q; } let b = null; for (const c of this.now || []) { const q = this.meet(c, x, z); if (q && q.m > .40 && (!b || q.m > b.m)) b = q; } return b; }
  tick(dt) { this.t += dt; this.U.gT.value = this.t; this.U.dusk.value = this.dusk; this.lantern.position.set(this.lamp.x, this.lamp.y - .2, this.lamp.z); const f = 1 + .06 * sin(this.t * 7.3) + .04 * sin(this.t * 12.1); this.h1.material.opacity = .55 * f; this.h2.material.opacity = .18 * f; this.beds.tick(dt); }
  // everybody who isn't made of paper still has to be lit by something
  lit(at) { const l = light, L = this.lamp, k = this.dusk, d = V.set(L.x - at.x, 0, L.z - at.z); d.length() < .3 && d.set(.4, 0, .4); d.normalize().multiplyScalar(.80).setY(.60).normalize(); l.sunBase.copy(d); l.sunDir.value.copy(d); l.sunCol.value.set('#fff3dd').multiplyScalar(lerp(1.0, .62, k)); l.sky.value.set('#a9b2dc').multiplyScalar(lerp(.74, .46, k)); l.ground.value.set('#f0dcc6').multiplyScalar(lerp(.58, .30, k)); l.haze.value.set(PAPER).lerp(K.set('#3c5088'), k); l.hazeSun.value.copy(l.haze.value); l.hazeK.value = .0045; l.night.value = 0; l.inkCol.value.set('#2a2036'); l.starK.value = 0; l.beamK.value = 0; this.sun.position.copy(d).multiplyScalar(30); }
}

// ---------------------------------------------------------------- somebody's shadow, without the somebody
const flatInk = o => new THREE.ShaderMaterial({ side: THREE.DoubleSide, uniforms: { col: { value: K.set(o.col || '#2d2b58').clone() }, lift: { value: o.lift ?? 0 }, brush: light.brush, thin: { value: 0 } }, vertexShader: `${SKIN}
uniform float lift; varying vec3 vP; void main(){ #include <skinbase_vertex>
  vec3 transformed = position;
  #include <skinning_vertex>
  vP = position; vec4 w = modelMatrix * vec4(transformed, 1.); gl_Position = projectionMatrix * viewMatrix * w; gl_Position.z -= lift * gl_Position.w; }`.replace('void main(){ #include', 'void main(){\n#include'), fragmentShader: `uniform vec3 col; uniform sampler2D brush; uniform float thin; varying vec3 vP; void main(){ float b = texture2D(brush, vP.xy * .6 + vP.z * .3).r - .5, e = texture2D(brush, vP.yz * 1.3 + vP.x).g; if (e < thin) discard; gl_FragColor = vec4(col * (1. + .35 * b), 1.);
#include <colorspace_fragment>
}` });
const eyeGeo = new THREE.CircleGeometry(1, 20);
export class Shade {
  // like: whose shape it is. o.h: how tall, if it isn't as tall as them any more
  constructor(G, like, parent, o = {}) {
    this.G = G; const p = this.p = G.make.person(like, { act: 'idle', townlit: false }); this.name = o.name || like; p.name = this.name; this.k = (o.h || p.h) / p.h; this.h = p.h * this.k; this.mat = flatInk(o); p.meshes.forEach((m, i) => { if (i % 2) m.visible = false; else m.material = this.mat; m.castShadow = false; }); for (const m of p.few) m.visible = false; p.few = [];
    const w = this.w = new THREE.Group(), n = this.n = new THREE.Group(); w.add(n); n.add(p.root); parent.add(w); w.rotation.order = 'YXZ'; this.pos = w.position; this.yaw = 0; this.turnTo = undefined; this.v = 0; this.lie = 0; this.long = 1; this.path = null; this.act = 'idle'; this.away = 0; this.side = 1; this.blink = 2 + random() * 3; this.mood = 'calm';
    const M = new THREE.MeshBasicMaterial({ color: '#fdf6e4', side: THREE.DoubleSide, depthTest: true }); this.eyes = [0, 1].map(() => { const m = new THREE.Mesh(eyeGeo, M); m.renderOrder = 2; w.add(m); return m; }); if (o.lift) M.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>\n gl_Position.z -= ${(o.lift * 1.6).toFixed(4)} * gl_Position.w;`); };
  }
  put(x, z, yaw = this.yaw, act = 'idle', y = 0) { this.pos.set(x, y, z); this.yaw = yaw; this.path?.ok('cut'); this.path = null; this.act = act; this.v = 0; this.turnTo = undefined; return this; }
  go(pts, o = {}) { this.path?.ok('cut'); return new Promise(ok => { this.path = { pts: typeof pts[0] === 'number' ? [pts] : pts, i: 0, v: o.v || 2, yaw: o.yaw, act: o.act, ok }; this.turnTo = undefined; }); }
  look(q) { this.face = q; return this; } turn(a) { this.turnTo = a; this.face = null; return this; }
  world(y = 0, o = v3()) { return this.w.localToWorld(o.set(0, y * this.h, 0)); }
  show(v) { this.w.visible = v; return this; }
  // cam: where it's being looked at from. A cut-out's best side is always the one you're on
  tick(dt, cam, up = this.up) {
    const { p, pos, w, n } = this; let sp = 0; if (this.path) { const q = this.path, [x, z] = q.pts[q.i], dx = x - pos.x, dz = z - pos.z, d = hypot(dx, dz), last = q.i === q.pts.length - 1; if (d < (last ? .08 : .4)) { if (last) { this.path = null; if (q.yaw !== undefined) this.turnTo = q.yaw; if (q.act) this.act = q.act; q.ok('done'); } else q.i++; } else { const tv = last ? min(q.v, .4 + d * 3) : q.v; this.v = damp(this.v, tv, 8, dt); sp = this.v; this.yaw += atan2(sin(atan2(dx, dz) - this.yaw), cos(atan2(dx, dz) - this.yaw)) * (1 - Math.exp(-10 * dt)); pos.x += dx / d * min(d, sp * dt); pos.z += dz / d * min(d, sp * dt); } } else { this.v = damp(this.v, 0, 10, dt); const f = typeof this.face === 'function' ? this.face() : this.face, a = this.turnTo ?? (f ? atan2(f.x - pos.x, f.z - pos.z) : null); if (a !== null) this.yaw += atan2(sin(a - this.yaw), cos(a - this.yaw)) * (1 - Math.exp(-6 * dt)); }
    if (this.floor) pos.y = this.floor(pos.x, pos.z); p.speed = this.fast ?? sp / this.k; p.act = p.speed > .2 ? 'idle' : this.act; p.yaw = 0; const V_ = w.parent.worldToLocal(V.copy(cam)), c = atan2(V_.x - pos.x, V_.z - pos.z), base = this.lie > .01 ? this.away + PI + 0 : c; const rel = atan2(sin(this.yaw - (this.lie > .5 ? base : c)), cos(this.yaw - (this.lie > .5 ? base : c))), want = rel < 0 ? -1 : 1; if (abs(sin(rel)) > .22) this.side = want; this.ang = damp(this.ang ?? this.side * 1.15, this.front ? this.side * .35 : this.side * 1.15, 12, dt);
    // laid out on the ground it points away from the light; sitting up, it faces you
    const L = this.lie; w.rotation.set(-L * (PI / 2 - .02), L > .5 ? base : c, 0, 'YXZ'); if (up && L > .01) { V.set(0, 1, 0); Q1.setFromUnitVectors(V, up); w.quaternion.premultiply(Q1); } w.scale.set(this.k, this.k * lerp(1, this.long, L) * (this.slim ?? 1), .03); n.rotation.y = this.ang; p.root.position.set(0, 0, 0); p.root.rotation.y = 0; p.tick(dt); w.updateMatrixWorld(true);
    // two holes where the light comes through
    const H = p.b.head.o.getWorldPosition(V); w.worldToLocal(H); const r = p.h * .105, d = this.side * r * .55, wide = this.mood === 'shock' || this.mood === 'wonder' ? 1.25 : 1, shut = this.mood === 'happy' || this.mood === 'sleepy' ? .45 : 1; this.blink -= dt; if (this.blink < -.12) this.blink = 1.6 + random() * 3.5; const bl = this.blink < 0 ? .12 : shut; this.eyes.forEach((e, i) => { const s = i ? 1 : -1; e.position.set(H.x + d + s * r * .36, H.y + p.h * .125, 9.5); e.scale.set(r * .20 * wide, r * .33 * wide * bl, 1); }); if (this.p.talking) w.scale.y *= 1 + .02 * sin(this.p.t * 11);
  }
  off() { this.w.removeFromParent(); }
}
const Q1 = new THREE.Quaternion();
