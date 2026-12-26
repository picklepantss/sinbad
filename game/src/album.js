// What he has eaten, drawn on his side in blue ink with a little red: Sitti's mother's map
// first, and then everything else, the way old charts fill the empty sea with fish and monsters.
const { sin, cos, PI, min, max, ceil } = Math, TAU = PI * 2, BLUE = '#1f5f8c', RED = '#b5382e';
const L = (x, ...p) => { x.beginPath(); for (let i = 0; i < p.length; i += 2) i ? x.lineTo(p[i], p[i + 1]) : x.moveTo(p[0], p[1]); x.stroke(); }, O = (x, a, b, r, s = r, q = 0, f = 0, g = TAU) => { x.beginPath(); x.ellipse(a, b, r, s, q, f, g); x.stroke(); }, Q = (x, d) => x.stroke(new Path2D(d)), F = (x, d) => x.fill(new Path2D(d)), red = (x, f) => { x.save(); x.strokeStyle = x.fillStyle = RED; f(x); x.restore(); };
// each in a box of -50..50, y down
export const DRAW = {
  orange(x) { O(x, 0, 8, 32); red(x, () => { Q(x, 'M0-24 C6-40 24-42 34-36 C26-24 12-22 0-24Z'); }); O(x, -10, 0, 3); O(x, 8, 16, 2); O(x, -4, 22, 2); },
  pepper(x) { red(x, () => { Q(x, 'M-16-22 C-30-4 -20 26 26 38 C30 38 30 34 26 32 C8 22 14-6 6-22Z'); Q(x, 'M-8-10 C-12 4 -6 16 4 22'); }); Q(x, 'M-20-22 C-12-30 2-30 10-22 M-5-28 C-4-38 4-42 12-42'); },
  bread(x) { Q(x, 'M-38 14 C-40-18 40-18 38 14 C30 24 -30 24 -38 14Z M-18-2 L-8 10 M0-6 L10 6 M16-2 L24 8'); red(x, () => { Q(x, 'M-22-24 C-28-32 -16-34 -22-42 M0-26 C-6-34 6-36 0-46 M22-24 C16-32 28-34 22-42'); }); },
  fish(x) { Q(x, 'M-36 0 C-18-26 14-22 26 0 C14 22 -18 26 -36 0Z M26 0 L44-16 L40 0 L44 16Z M-14-12 C-6-4 -6 4 -14 12 M0-8 C5-3 5 3 0 8'); O(x, -24, -4, 3); red(x, () => Q(x, 'M-4-19 C0-34 14-30 12-17')); },
  book(x) { Q(x, 'M0-18 C-12-30 -32-28 -42-22 L-42 20 C-32 14 -12 14 0 24 C12 14 32 14 42 20 L42-22 C32-28 12-30 0-18 L0 24'); for (let i = 0; i < 3; i++) { L(x, -33, -12 + i * 10, -10, -10 + i * 10); L(x, 10, -10 + i * 10, 33, -12 + i * 10); } red(x, () => L(x, 0, 24, 6, 40)); },
  fig(x) { Q(x, 'M0-40 C2-20 34-8 30 16 C28 36 -28 36 -30 16 C-34-8 -2-20 0-40Z'); red(x, () => { Q(x, 'M-14 4 C-18 14 -14 22 -8 26 M14 4 C18 14 14 22 8 26 M0-6 L0 26'); }); },
  kite(x) { L(x, 0, -46, 26, -10, 0, 26, -26, -10, 0, -46, 0, 26); L(x, -26, -10, 26, -10); red(x, () => { Q(x, 'M0 26 C14 32 -10 38 4 48'); F(x, 'M8 30 L18 25 L18 36Z M-4 42 L-14 37 L-14 47Z'); }); },
  sock(x) { Q(x, 'M-14-42 L14-42 L12 6 C12 20 -14 38 -32 32 C-44 26 -34 14 -24 10 C-14 4 -14 0 -14-10Z'); red(x, () => { L(x, -14, -30, 14, -30); L(x, -14, -18, 13, -18); L(x, -14, -6, 13, -6); }); },
  hat(x) { O(x, 0, 14, 44, 13); Q(x, 'M-22 10 C-22-36 22-36 22 10'); red(x, () => Q(x, 'M-22 6 C-10 14 10 14 22 6 M-22 0 C-10 8 10 8 22 0')); },
  boot(x) { Q(x, 'M-22-42 L8-42 L8 4 C22 10 38 12 38 26 L38 32 L-22 32Z M-22 24 L38 24'); red(x, () => { L(x, -10, -26, 8, -22); L(x, -10, -14, 8, -10); L(x, -10, -2, 8, 2); }); },
  bottle(x) { Q(x, 'M-8-44 L8-44 L8-22 C24-14 22 0 22 38 L-22 38 C-22 0 -24-14 -8-22Z'); red(x, () => { L(x, -10, 0, 12, 0, 12, 26, -10, 26, -10, 0); L(x, -4, 8, 6, 8); L(x, -4, 16, 6, 16); }); },
  feather(x) { Q(x, 'M-30 46 C-10 10 0-20 26-46 C38-12 14 28 -18 32 M-22 22 C-28-8 0-38 26-46 M-10 14 L12 12 M-2-2 L20-6 M8-20 L26-24'); red(x, () => Q(x, 'M14-36 C20-30 26-32 28-38')); },
  puffball(x) { Q(x, 'M0 46 C-4 30 4 20 0 6'); O(x, 0, -14, 12); for (let i = 0; i < 12; i++) { const a = i / 12 * TAU; L(x, cos(a) * 16, -14 + sin(a) * 16, cos(a) * 29, -14 + sin(a) * 29); } red(x, () => { for (const [a, b] of [[34, -38], [42, -20], [38, -50]]) O(x, a, b, 2); }); },
  sign(x) { L(x, -40, -34, 40, -38, 42, 6, -38, 10, -40, -34); L(x, 0, 8, 0, 46); red(x, () => { L(x, -26, -20, 26, -22); L(x, -18, -8, 20, -10); }); },
  eggshell(x) { Q(x, 'M-34-4 L-22-16 L-12-2 L0-16 L12-2 L22-16 L34-4 C34 26 18 42 0 42 C-18 42 -34 26 -34-4Z'); red(x, () => { O(x, -12, 18, 5); O(x, 10, 26, 4); O(x, 14, 8, 3); }); },
  card(x) { Q(x, 'M-26-42 L20-46 L28 38 L-18 44Z M-20-35 L15-38 L21 32 L-13 37Z'); red(x, () => { O(x, 1, 0, 9); for (let i = 0; i < 8; i++) { const a = i / 8 * TAU; L(x, 1 + cos(a) * 12, sin(a) * 12, 1 + cos(a) * 17, sin(a) * 17); } }); },
  rose(x) { Q(x, 'M0 46 C-4 30 4 20 0 4 M-1 30 C-14 32 -22 24 -26 16 C-14 14 -4 20 -1 30 M1 22 C12 24 20 16 24 8 C12 6 4 12 1 22'); red(x, () => { Q(x, 'M0 4 C-26 4 -30-22 -18-32 C-8-46 14-44 20-32 C30-20 24 4 0 4 M-12-14 C-10-30 12-30 12-16 C10-4 -8-6 -6-15 C-2-22 6-20 5-14'); }); },
  biscuit(x) { O(x, 0, 0, 34, 32); Q(x, 'M-18 4 C-10-10 0 10 8-4 M-22-10 L-16-14'); red(x, () => { L(x, 12, 6, 22, 16); L(x, 22, 6, 12, 16); }); },
};
// where each one goes: [side, along him, up him, size, tilt]. Side 0 is his left.
const SPOT = { orange: [0, .17, .80, .88, -.1], pepper: [0, .87, .78, .92, .2], bread: [0, .66, .40, .95, -.1], book: [0, .22, .37, .92, .1], fish: [0, .87, .46, .95, -.2], hat: [0, .45, .16, .9, 0], bottle: [0, .47, .83, .8, .3], sock: [0, .70, .14, .78, -.2], fig: [1, .83, .80, .85, .1], kite: [1, .18, .80, 1.05, .2], boot: [1, .80, .40, .92, -.1], feather: [1, .52, .82, 1.1, .1], puffball: [1, .20, .42, 1.0, -.1], sign: [1, .47, .20, .95, .05], eggshell: [1, .69, .16, .82, 0], biscuit: [1, .30, .14, .75, .2], card: [0, .67, .84, .74, .15], rose: [1, .89, .13, .74, .1] };
export const ALL = Object.keys(SPOT);
// He is longer than the square of paper he is drawn on, so everything is squeezed one way to come out right.
const AX = 78, AY = 132;
export function paintFlank(x, S, side, map, eaten, fresh) {
  const P = (u, v) => [(.02 + .46 * u + side * .5) * S, S - (.52 + .46 * v) * S]; x.lineCap = x.lineJoin = 'round';
  if (map > 0) {                                                             // coastlines, a dotted route, a rose of winds: drawn on as he digests
    x.save(); x.strokeStyle = BLUE; x.lineWidth = S / 150; const path = (pts, k, close, dash) => { x.setLineDash(dash || []); x.beginPath(); const n = ceil(pts.length * min(1, max(0, k))); pts.slice(0, n).forEach(([u, v], i) => { const [a, b] = P(u, v); i ? x.lineTo(a, b) : x.moveTo(a, b); }); close && n === pts.length && x.closePath(); x.stroke(); x.setLineDash([]); }, isle = (cu, cv, r, s) => Array.from({ length: 26 }, (_, i) => { const a = i / 26 * TAU, q = r * (1 + .28 * sin(a * 3 + s) + .14 * sin(a * 7 + s * 2)); return [cu + cos(a) * q * .55, cv + sin(a) * q]; });
    const m = map, fl = u => side ? 1 - u : u; path(isle(fl(.30), .63, .15, 1), m * 4, true); path(isle(fl(.50), .52, .10, 2.4), m * 4 - .6, true); path(isle(fl(.69), .68, .12, 4), m * 4 - 1.1, true); path(Array.from({ length: 40 }, (_, i) => { const t = i / 39; return [fl(.30 + .39 * t), .62 + .14 * sin(t * 6)]; }), m * 4 - 2, false, [S / 100, S / 72]); if (m > .85) { x.strokeStyle = RED; const [a, b] = P(fl(.69), .68), w = S / 64; x.lineWidth = S / 100; x.beginPath(); x.moveTo(a - w * .6, b - w); x.lineTo(a + w * .6, b + w); x.moveTo(a + w * .6, b - w); x.lineTo(a - w * .6, b + w); x.stroke(); }
    x.restore();
  }
  for (const n of eaten) { const s = SPOT[n]; if (!s || s[0] !== side) continue; const [a, b] = P(s[1], s[2]), k = (n === fresh?.n ? fresh.k : 1) * s[3] * S / 1024; if (k <= 0) continue; x.save(); x.translate(a, b); x.scale(AX / 100 * k * (side ? -1 : 1), AY / 100 * k); x.rotate(s[4]); x.strokeStyle = x.fillStyle = BLUE; x.lineWidth = 6.4; DRAW[n](x); x.restore(); }
}
// the same drawing on its own, to float up out of him when it arrives
export function drawing(n, size = 192) { const cv = document.createElement('canvas'); cv.width = cv.height = size; const x = cv.getContext('2d'); under(x, n); x.translate(size / 2, size / 2); x.scale(size / 118, size / 118); x.lineCap = x.lineJoin = 'round'; x.lineWidth = 6.6; x.strokeStyle = x.fillStyle = BLUE; DRAW[n](x); return cv; }
// a pale halo under the ink so that it reads against sky, sea and stone alike
function under(x, n) { const cv = document.createElement('canvas'); cv.width = cv.height = x.canvas.width; const y = cv.getContext('2d'), z = cv.width; y.translate(z / 2, z / 2); y.scale(z / 118, z / 118); y.lineCap = y.lineJoin = 'round'; y.lineWidth = 16; y.strokeStyle = y.fillStyle = '#fff'; DRAW[n](y); y.setTransform(1, 0, 0, 1, 0, 0); y.globalCompositeOperation = 'source-in'; y.fillStyle = '#fff6e2'; y.fillRect(0, 0, z, z); x.save(); x.setTransform(1, 0, 0, 1, 0, 0); x.globalAlpha = .95; x.drawImage(cv, 0, 0); x.restore(); }
