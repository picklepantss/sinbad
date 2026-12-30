// Faces are drawn, not modelled: a small canvas laid over the front of each head, redrawn whenever
// the expression changes. 1970s cel manners: tall eyes in two flat browns, one heavy lash line that
// starts thin and ends thick, a dash for a nose.
import * as THREE from 'three';
import { paintFlank } from './album.js';
const TAU = Math.PI * 2, N = 256, abs = Math.abs;
// A line the way a brush makes it: thin, thick, thin. P: a few points it goes through; w: its greatest width; a, b: what is left of that at either end; at: where along it the hand pressed hardest.
const along = (P, t) => { const m = P.length - 1, k = Math.min(m - 1, Math.floor(t * m)), u = t * m - k, p = i => P[Math.max(0, Math.min(m, i))], a = p(k - 1), b = p(k), c = p(k + 1), d = p(k + 2); return [0, 1].map(i => .5 * (2 * b[i] + (c[i] - a[i]) * u + (2 * a[i] - 5 * b[i] + 4 * c[i] - d[i]) * u * u + (3 * b[i] - a[i] - 3 * c[i] + d[i]) * u * u * u)); };
const brush = (x, P, w, a = .2, b = .2, at = .5, n = 16) => { const L = [], R = []; for (let i = 0; i <= n; i++) { const t = i / n, p = along(P, t), q = along(P, Math.min(1, t + .02)), o = along(P, Math.max(0, t - .02)), dx = q[0] - o[0], dy = q[1] - o[1], l = Math.hypot(dx, dy) || 1, k = w / 2 * (t < at ? a + (1 - a) * Math.sin(Math.PI / 2 * t / at) : b + (1 - b) * Math.sin(Math.PI / 2 * (1 - t) / (1 - at))); L.push([p[0] - dy / l * k, p[1] + dx / l * k]); R.push([p[0] + dy / l * k, p[1] - dx / l * k]); } x.beginPath(); L.concat(R.reverse()).forEach((p, i) => i ? x.lineTo(p[0], p[1]) : x.moveTo(p[0], p[1])); x.closePath(); x.fill(); x.beginPath(); x.arc(P[0][0], P[0][1], w / 2 * a, 0, TAU); x.arc(P[P.length - 1][0], P[P.length - 1][1], w / 2 * b, 0, TAU); x.fill(); };
export const MOODS = {            // brow lift, brow tilt (+ worried, - cross), lids (1 open), mouth, eye size
  calm: [0, 0, 1, 'smile'], happy: [.25, .05, 1, 'grin'], glad: [.3, .1, 0, 'grin', 1, 'arc'], sad: [.05, .9, .8, 'frown'], worry: [.3, .8, 1, 'wave'], cross: [-.35, -.9, .8, 'frown'], shock: [.75, .2, 1.15, 'oh', .72], wonder: [.5, .25, 1.12, 'oo', 1.08], dry: [0, -.1, .55, 'flat'], sly: [.1, -.35, .62, 'side'], sleep: [.05, .3, 0, 'flat', 1, 'shut'], sleepy: [.1, .4, .38, 'flat'], ow: [.1, .6, 0, 'grit', 1, 'squeeze'], proud: [.35, -.2, .7, 'side'], think: [.2, .2, .9, 'side'], sneeze: [.6, .9, .15, 'oo'] };
export class Face {
  constructor(o = {}) {
    this.o = { iris: '#5b3626', brow: '#2b2636', eye: 1, gap: .37, y: -.02, lash: 1, blush: '#e07a5c', blushK: .55, age: 0, freckles: 0, mouthY: -.52, browW: 1, skin: '#c98d62', lip: '#7a2f34', tiny: 0, px: 2, ...o };
    this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = N * this.o.px; this.x = this.cv.getContext('2d'); this.x.scale(this.o.px, this.o.px); this.tex = new THREE.CanvasTexture(this.cv); this.tex.flipY = false; this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 4; this.tex.premultiplyAlpha = true;
    this.mood = 'calm'; this.blink = 1; this.talk = 0; this.look = [0, 0]; this.next = 1 + Math.random() * 4; this.key = ''; this.t = 0; this.draw();
  }
  set(m) { if (MOODS[m]) this.mood = m; }
  tick(dt, talking) {
    this.t += dt; this.next -= dt; if (this.next < 0) { this.next = 1.8 + Math.random() * 3.6; this.blinkT = .16; } if (this.blinkT > 0) this.blinkT -= dt; this.blink = this.blinkT > .03 ? .06 : 1;
    if (talking) { if ((this.tk = (this.tk || 0) - dt) < 0) { this.tk = .085 + Math.random() * .07; this.talk = [0, 1, 2, 1, 3, 2][Math.floor(Math.random() * 6)]; } } else this.talk = 0;
    const k = this.mood + '|' + (this.blink < 1) + '|' + this.talk + '|' + Math.round(this.look[0] * 6) + '|' + Math.round(this.look[1] * 5) + '|' + (this.o.lid || 1); if (k !== this.key) { this.key = k; this.draw(); }
  }
  draw() {
    const { x, o } = this, [bl, bt, lid0, mouth0, es = 1, shape = 'open'] = MOODS[this.mood]; x.clearRect(0, 0, N, N); x.lineCap = x.lineJoin = 'round'; const P = (u, v) => [128 + u * 128, 128 - v * 128], ink = '#2a1c26', lid = Math.min(1.15, lid0) * this.blink * (o.lid || 1), grown = o.eye < .97, S = grown ? .44 + .58 * o.eye : o.eye, q = Math.sqrt(S);
    const line = (pts, w, a, b, at) => brush(x, pts, w, a, b, at), oval = (a, b, c, d, r = 0) => { x.beginPath(); x.ellipse(a, b, c, d, r, 0, TAU); x.fill(); };
    for (const s of [-1, 1]) {                                                             // cheeks: a blush and three quick strokes
      const [cx, cy] = P(s * .555, -.345); x.globalAlpha = o.blushK * .85; x.fillStyle = o.blush; oval(cx, cy, 17, 10.5, s * .10); x.globalAlpha = o.blushK; x.fillStyle = '#b54f3c'; for (let i = -1; i < 2; i++) line([[cx + i * 6.4 + 2.4, cy - 4.6], [cx + i * 6.4 - 2.4, cy + 4.6]], 2.6, .3, .1, .3); x.globalAlpha = 1;
      if (o.freckles) { x.fillStyle = '#8a4f34'; for (const [a, b] of [[.29, -.225], [.385, -.27], [.235, -.295]]) { const [fx, fy] = P(s * a, b); oval(fx, fy, 1.9, 1.7); } }
    }
    for (const s of [-1, 1]) {                                                             // eyes. k runs from the nose (-1) to the ear (1)
      const [ex, ey] = P(s * o.gap, o.y), w = 18.2 * S, h = (grown ? 24 : 28.5) * S, X = k => ex + s * k * w; x.fillStyle = ink;
      if (shape !== 'open' || lid < .2) {
        if (shape === 'arc') line([[X(-1.04), ey + 6], [X(-.6), ey - 5 * q], [X(0), ey - 10.5 * q], [X(.6), ey - 5 * q], [X(1.04), ey + 6]], 7.4 * q, .3, .3);
        else if (shape === 'squeeze') { line([[X(1.05), ey - 11 * q], [X(-.72), ey + 1]], 6.6 * q, .25, .9, .85); line([[X(-.72), ey], [X(1.05), ey + 12 * q]], 6.6 * q, .9, .25, .15); }
        else line([[X(-1), ey + 3], [X(-.45), ey + 9 * q], [X(.25), ey + 10.5 * q], [X(1.02), ey + 3]], 6.8 * q, .25, .6, .7);
        if (o.lash && shape !== 'squeeze') { const y = shape === 'arc' ? ey + 3 : ey + 4; line([[X(.94), y], [X(1) + s * (4 + 3 * o.lash), y + (shape === 'arc' ? 1 : 5)]], 4.6 * q, .9, .1, .1); if (o.lash > 1) line([[X(.66), y + (shape === 'arc' ? -7 : 5)], [X(.72) + s * 5, y + (shape === 'arc' ? -12 : 11)]], 3.8 * q, .9, .1, .1); }
      } else if (o.tiny) {                                                                  // a dot, with a good deal of eyelid
        const lx = this.look[0] * 4.6, ly = -this.look[1] * 3.4, t = Math.min(1, lid + .08); oval(ex + lx, ey + ly, 8.8 * es, 12.6 * es * t); x.fillStyle = '#fff'; oval(ex - 2.8 + lx, ey - 4.6 * t + ly, 3, 3.7 * t); x.fillStyle = ink; const d = (1 - lid) * 11; line([[X(-1.12), ey - 8 + d], [X(-.2), ey - 17.5 + d * 1.3], [X(1.20), ey - 7 + d]], 5.6, .2, .55, .62); line([[X(-.62), ey + 15.5], [X(.15), ey + 18], [X(.85), ey + 14.5]], 2.2, .1, .1);
      } else {
        const dn = (1 - lid) * h * 1.15, top = ey - h + dn, bot = ey + h * .84, a = ey - h * .08 + Math.max(0, dn) * .36, b = ey - h * .20 + Math.max(0, dn) * .46; x.save(); x.beginPath(); x.moveTo(X(-.97), a); x.bezierCurveTo(X(-.92), top + h * .20, X(-.52), top, X(-.02), top); x.bezierCurveTo(X(.54), top, X(.95), top + h * .24, X(1), b); x.bezierCurveTo(X(1), ey + h * .44, X(.62), bot, X(.03), bot); x.bezierCurveTo(X(-.56), bot, X(-.95), ey + h * .46, X(-.97), a); x.closePath(); x.fillStyle = '#fffaf0'; x.fill(); x.clip();
        const ix = ex + this.look[0] * 7.8 * q - s * 1.3, iy = ey + h * .02 - this.look[1] * 6.4, iw = (grown ? 12.4 : 13.3) * S * es, ih = (grown ? 17.6 : 22) * S * es; x.fillStyle = o.iris; oval(ix, iy, iw, ih); x.save(); x.beginPath(); x.ellipse(ix, iy, iw, ih, 0, 0, TAU); x.clip(); x.fillStyle = o.iris2 || '#b9764a'; oval(ix, iy + ih * .78, iw * .96, ih * .72); x.restore();      // two flat browns, one black
        x.strokeStyle = ink; x.lineWidth = 2.7; x.beginPath(); x.ellipse(ix, iy, iw, ih, 0, 0, TAU); x.stroke(); x.fillStyle = ink; oval(ix, iy - ih * .02, iw * .53, ih * .54); x.fillStyle = 'rgba(42,24,44,.26)'; x.beginPath(); x.ellipse(ex, top - h * .06, w * 1.3, h * .40, 0, 0, TAU); x.fill();
        x.fillStyle = '#fff'; oval(ix - iw * .36, iy - ih * .42, iw * .40, ih * .32, -.18); oval(ix + iw * .42, iy + ih * .46, iw * .19, ih * .14); x.restore(); x.fillStyle = ink;
        line([[X(-1), a + 1], [X(-.76), top + h * .24], [X(-.08), top - 1], [X(.60), top + h * .08], [X(1.05), b]], (grown ? 6.8 : 8) * q, .22, .8, .64); line([[X(.99), ey + h * .16], [X(.72), ey + h * .62], [X(.10), bot + .6]], 3, .8, .1, .15); lid > .7 && line([[X(-.50), top - 5.5 * q], [X(.18), top - 8 * q], [X(.88), top - 1.5 * q]], 2.3, .1, .1);
        if (o.lash) { line([[X(.94), b - 1], [X(1.02) + s * (3 + 3.6 * o.lash), b - h * .20]], 5.6 * q, .95, .1, .1); if (o.lash > 1) line([[X(.80), top + h * .22], [X(.94) + s * 4.6, top + h * .02]], 4.4 * q, .95, .1, .1); }
      }
      const by = ey - h * (grown ? 1.42 : 1.33) - (grown ? 3 : 0) - bl * 15, bw = (grown ? 20.5 : 18.5) * q; x.fillStyle = o.brow; line([[ex - s * bw * .92, by - bt * 8.5 + 1.5], [ex - s * bw * .30, by - 5.6 - bt * 2.5], [ex + s * bw * .36, by - 5.4 + bt * 2.5], [ex + s * bw * 1.08, by + 4 + bt * 6.5]], 8.6 * o.browW, .62, .14, .36);
      if (o.age) { x.fillStyle = 'rgba(96,46,42,.72)'; for (let i = 0; i < o.age; i++) line([[X(1) + s * 5.5, ey + 1 + i * 6], [X(1) + s * 15.5, ey - 3 + i * 9]], 2.7, .8, .1, .2); line([[X(-.72), ey + h * 1.06], [X(0), ey + h * 1.24], [X(.78), ey + h * 1.02]], 2.6, .1, .1); const [mx, my] = P(s * .27, -.31); line([[mx, my], [mx + s * 8.5, my + 11], [mx + s * 7, my + 25]], 2.9, .2, .1); }
    }
    { const [nx, ny] = P(0, -.245); x.fillStyle = 'rgba(104,46,40,.9)'; line([[nx - 6, ny + 4], [nx - 1, ny + 8], [nx + 5.5, ny + 4.5]], 3.4, .15, .3, .4); }
    const [mx, my] = P(0, o.mouthY); x.strokeStyle = ink; x.fillStyle = ink;
    const open = (w, h, teeth) => { x.beginPath(); x.moveTo(mx - w, my - 2); x.quadraticCurveTo(mx, my + 1.5, mx + w, my - 2); x.bezierCurveTo(mx + w * .92, my + h * .72, mx + w * .45, my + h, mx, my + h); x.bezierCurveTo(mx - w * .45, my + h, mx - w * .92, my + h * .72, mx - w, my - 2); x.closePath(); x.fillStyle = o.lip; x.fill(); x.save(); x.clip(); x.fillStyle = '#e4806f'; oval(mx + 1, my + h * 1.05, w * .60, h * .50); if (teeth) { x.fillStyle = '#fffaf0'; x.beginPath(); x.moveTo(mx - w, my - 4); x.lineTo(mx + w, my - 4); x.lineTo(mx + w * .8, my + h * .24); x.quadraticCurveTo(mx, my + h * .38, mx - w * .8, my + h * .24); x.fill(); } x.restore(); x.lineWidth = 2.6; x.stroke(); x.fillStyle = ink; line([[mx - w - 2, my - 4], [mx, my + .5], [mx + w + 2, my - 4]], 4.4, .3, .3); };
    const round = (a, b, dy) => { x.fillStyle = o.lip; oval(mx, my + dy, a, b); x.lineWidth = 3.4; x.stroke(); if (b > 10) { x.save(); x.clip(); x.fillStyle = '#e4806f'; oval(mx, my + dy + b * .85, a * .8, b * .55); x.restore(); } };
    const M = this.talk ? ['', 'small', 'mid', 'oo'][this.talk] : mouth0;
    if (M === 'smile') line([[mx - 15, my - 3], [mx - 7, my + 4], [mx + 5, my + 4.4], [mx + 15.5, my - 3.4]], 4.8, .35, .35); else if (M === 'grin') open(20, 19, 1); else if (M === 'frown') line([[mx - 12, my + 6], [mx, my - 2.5], [mx + 12, my + 6]], 4.8, .3, .3); else if (M === 'flat') line([[mx - 11, my + 2], [mx, my + 1], [mx + 11, my + 2.4]], 4.6, .35, .35); else if (M === 'side') line([[mx - 11, my + 3], [mx + 1, my + 5], [mx + 10, my + .5], [mx + 14.5, my - 5.5]], 4.8, .3, .45, .6);
    else if (M === 'wave') line([[mx - 15, my + 3], [mx - 8, my - 3], [mx, my + 2.4], [mx + 8, my + 6.4], [mx + 15, my + .5]], 4.6, .3, .3); else if (M === 'grit') { x.fillStyle = '#fffaf0'; x.beginPath(); x.roundRect(mx - 16, my - 6, 32, 14, 5); x.fill(); x.lineWidth = 3.4; x.stroke(); x.fillStyle = ink; line([[mx - 15, my + 1], [mx + 15, my + 1]], 2, 1, 1); for (let i = -1; i < 2; i++) line([[mx + i * 7.4, my - 5], [mx + i * 7.4, my + 7]], 2, 1, 1); }
    else if (M === 'oh') round(10.5, 14.5, 7); else if (M === 'oo') round(6.8, 8.2, 4); else if (M === 'small') open(10, 8); else if (M === 'mid') open(14, 14, 1);
    this.tex.needsUpdate = true;
  }
}
// The goat's sheet: his flank (where the map comes up in ink), and one side of his face.
export class GoatFace {
  constructor() { this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = 1024; this.x = this.cv.getContext('2d'); this.hide = document.createElement('canvas'); this.hide.width = 1024; this.hide.height = 512; this.tex = new THREE.CanvasTexture(this.cv); this.tex.flipY = false; this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.anisotropy = 4; this.tex.premultiplyAlpha = true; this.map = 0; this.eaten = []; this.fresh = null; this.mood = 'dry'; this.next = 2; this.key = this.hideKey = ''; this.look = [0, 0]; }
  set(m) { this.mood = m; }
  add(n) { this.eaten = this.eaten.filter(q => q !== n).concat(n); this.fresh = { n, k: 0 }; }
  tick(dt) { this.next -= dt; if (this.next < 0) { this.next = 2 + Math.random() * 4; this.bt = .2; } this.bt = (this.bt || 0) - dt; if (this.fresh) { this.fresh.k = Math.min(1, this.fresh.k + dt * 1.4); if (this.fresh.k >= 1) this.fresh = null; } const h = [Math.round(this.map * 60), this.eaten.join(), this.fresh ? Math.round(this.fresh.k * 12) : ''].join(), k = [this.mood, this.bt > 0, h].join(); if (k !== this.key) { this.key = k; if (h !== this.hideKey) { this.hideKey = h; this.paintHide(); } this.draw(); } }
  paintHide() { const x = this.hide.getContext('2d'), S = 1024; x.clearRect(0, 0, S, S); for (const side of [0, 1]) { x.fillStyle = '#3d3a44'; for (const [u, v, a, b, r] of side ? [[.03, .82, 46, 58, .2], [.30, 1.0, 44, 20, .05], [.86, .93, 34, 30, -.3]] : [[.03, .82, 38, 50, .2], [.30, 1.0, 36, 18, -.05], [.66, 1.0, 34, 24, .1]]) { x.beginPath(); x.ellipse((.02 + .46 * (side ? 1 - u : u) + side * .5) * S, S - (.52 + .46 * v) * S, a, b, r, 0, TAU); x.fill(); } paintFlank(x, S, side, this.map, this.eaten, this.fresh); } }
  draw() {
    const x = this.x, W = 512; x.setTransform(1, 0, 0, 1, 0, 0); x.clearRect(0, 0, 1024, 1024); x.drawImage(this.hide, 0, 0); x.setTransform(2, 0, 0, 2, 0, 0); x.lineCap = x.lineJoin = 'round';
    const H = (u, v) => [(.52 + .46 * u) * W, W - (.02 + .46 * v) * W], [ex, ey] = H(.355, .645), m = this.mood, shut = this.bt > 0 || m === 'sleep' || m === 'bliss', wide = m === 'shock' ? 1.22 : 1, half = m === 'dry' ? .42 : 0, ink = '#2a1c26', a = 25 * wide, b = 24 * wide;       // face: u brow-to-nose, v chin-to-brow
    x.fillStyle = ink;
    if (shut) { const k = m === 'bliss' ? -1 : 1; brush(x, [[ex - 25, ey - 2 * k], [ex - 8, ey + 13 * k], [ex + 12, ey + 13 * k], [ex + 26, ey - 1 * k]], 7.6, .3, .4); if (k > 0) for (const [p, q] of [[-15, -21], [0, -1], [15, 19]]) brush(x, [[ex + p, ey + 10 - abs(p) * .22], [ex + q, ey + 20 - abs(p) * .22]], 4.4, .8, .1, .1); }
    else {
      const eye = () => { x.beginPath(); x.moveTo(ex - a, ey + 3); x.bezierCurveTo(ex - a * .94, ey - b * .70, ex - a * .42, ey - b, ex + a * .04, ey - b); x.bezierCurveTo(ex + a * .56, ey - b, ex + a * .98, ey - b * .52, ex + a * 1.04, ey + 1); x.bezierCurveTo(ex + a * .86, ey + b * .66, ex + a * .42, ey + b * .82, ex, ey + b * .82); x.bezierCurveTo(ex - a * .48, ey + b * .82, ex - a * .90, ey + b * .58, ex - a, ey + 3); x.closePath(); };
      x.save(); eye(); x.fillStyle = '#eab03a'; x.fill(); x.clip(); x.fillStyle = '#f7d06a'; x.beginPath(); x.ellipse(ex, ey + b * .74, a * .9, b * .62, 0, 0, TAU); x.fill(); x.fillStyle = ink; const pw = m === 'shock' ? 9 : 15, ph = m === 'shock' ? 4.6 : 7.4, px = ex + 1 + (this.look?.[0] || 0) * 5; x.beginPath(); x.roundRect(px - pw, ey - ph + 2, pw * 2, ph * 2, ph * .8); x.fill();
      x.fillStyle = '#fff'; x.beginPath(); x.ellipse(ex - 9, ey - 9 + half * 9, 6, 5, 0, 0, TAU); x.fill(); x.beginPath(); x.ellipse(ex + 12, ey + 11, 2.6, 2.2, 0, 0, TAU); x.fill(); if (half) { x.fillStyle = '#ddd2c0'; x.beginPath(); x.moveTo(ex - a - 6, ey - b - 6); x.lineTo(ex + a + 6, ey - b - 6); x.lineTo(ex + a + 6, ey - b + b * 1.9 * half); x.quadraticCurveTo(ex, ey - b + b * 2.0 * half, ex - a - 6, ey - b + b * 1.7 * half); x.fill(); } x.restore();
      x.fillStyle = ink; brush(x, [[ex - a * 1.04, ey + 4], [ex - a * .80, ey - b * .62], [ex - a * .02, ey - b * 1.03], [ex + a * .72, ey - b * .72], [ex + a * 1.20, ey + 2]], 7.4, .35, .5, .55); brush(x, [[ex + a * 1.08, ey + 2], [ex + a * .62, ey + b * .68], [ex, ey + b * .84], [ex - a * .62, ey + b * .66], [ex - a, ey + 3]], 3.6, .7, .3); if (half) brush(x, [[ex - a * 1.02, ey - b + b * 1.7 * half], [ex, ey - b + b * 1.93 * half], [ex + a * 1.12, ey - b + b * 1.88 * half]], 6.4, .5, .6);
      const lift = m === 'shock' ? 12 : m === 'dry' ? 2 : 5, tip = m === 'sad' || m === 'worry' ? 9 : m === 'dry' ? -5 : 0; brush(x, [[ex - a * .72, ey - b - 9 - lift - tip * .5], [ex + 2, ey - b - 14 - lift], [ex + a * .92, ey - b - 6 - lift + tip]], 5.4, .2, .3);          // an eyebrow, which goats are not supposed to have
    }
    x.fillStyle = 'rgba(224,122,92,.42)'; const [cx, cy] = H(.545, .405); x.beginPath(); x.ellipse(cx, cy, 17, 10.5, 0, 0, TAU); x.fill(); x.fillStyle = 'rgba(181,79,60,.62)'; for (let i = -1; i < 2; i++) brush(x, [[cx + i * 6 + 2, cy - 4.4], [cx + i * 6 - 2, cy + 4.4]], 2.4, .3, .1, .3);
    this.tex.needsUpdate = true;
  }
}
export class CamelFace {                                                       // one eye, seen from both sides. It has lashes, and opinions
  constructor() { this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = 512; this.x = this.cv.getContext('2d'); this.tex = new THREE.CanvasTexture(this.cv); this.tex.flipY = false; this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.premultiplyAlpha = true; this.next = 3; this.bt = 0; this.key = null; this.shut = false; }
  set() {}
  tick(dt) { this.next -= dt; if (this.next < 0) { this.next = 3 + Math.random() * 5; this.bt = .26; } this.bt -= dt; const k = this.shut || this.bt > 0; if (k !== this.key) { this.key = k; this.draw(k); } }
  draw(shut) {
    const x = this.x, W = 512, H = (u, v) => [(.52 + .46 * u) * W, W - (.02 + .46 * v) * W], [ex, ey] = H(.33, .70), ink = '#2a1c26', P = (a, b) => [ex + a, ey + b]; x.clearRect(0, 0, W, W); x.lineCap = x.lineJoin = 'round';
    if (shut) { x.fillStyle = ink; brush(x, [P(-20, 0), P(-7, 9), P(8, 9), P(21, -2)], 6.4, .3, .4); for (const [a, b, c, d] of [[-11, 7, -17, 19], [-2, 10, -4, 23], [8, 9, 10, 21], [16, 4, 22, 14]]) brush(x, [P(a, b), P((a + c) / 2 - 1, (b + d) / 2), P(c, d)], 3.6, .9, .1, .1); }
    else {
      x.save(); x.beginPath(); x.ellipse(ex, ey + 1, 19, 16, 0, 0, TAU); x.clip(); x.fillStyle = '#5a3324'; x.fillRect(ex - 24, ey - 24, 48, 48); x.fillStyle = '#7d4a30'; x.beginPath(); x.ellipse(ex, ey + 15, 15, 9, 0, 0, TAU); x.fill(); x.fillStyle = '#1c1118'; x.beginPath(); x.ellipse(ex + 1, ey + 3, 9.5, 10, 0, 0, TAU); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(ex - 7, ey + 1, 4, 3.6, 0, 0, TAU); x.fill(); x.fillStyle = '#c48f56'; x.fillRect(ex - 24, ey - 26, 48, 21); x.restore();
      x.fillStyle = ink; brush(x, [P(-23, 1), P(-10, -6), P(8, -6), P(27, -3)], 8, .4, .3); brush(x, [P(21, 2), P(12, 14), P(-3, 17), P(-16, 10)], 3, .5, .3); for (const [a, c, d] of [[-14, -29, -9], [-6, -17, -17], [4, 1, -21], [13, 19, -20], [21, 34, -13]]) brush(x, [P(a, -5), P((a + c) / 2 + 1, d * .62 - 3), P(c, d)], 4.2, .9, .1, .1); brush(x, [P(-26, -21), P(-4, -29), P(24, -24)], 4, .2, .3);
    }
    x.fillStyle = 'rgba(224,122,92,.35)'; x.beginPath(); x.ellipse(ex + 28, ey + 32, 14, 8.5, 0, 0, TAU); x.fill(); this.tex.needsUpdate = true;
  }
}

export class CatFace {                                                         // two eyes, slightly closed, like somebody listening to a long excuse
  constructor(asleep) {
    this.cv = document.createElement('canvas'); this.cv.width = this.cv.height = 512; const x = this.cv.getContext('2d'), ink = '#2a1c26'; x.translate(384, 384); x.lineCap = x.lineJoin = 'round';
    for (const s of [-1, 1]) {
      const ex = s * 47, ey = -7, P = (a, b) => [ex + s * a, ey + b];
      if (asleep) { x.fillStyle = ink; brush(x, [P(-19, -1), P(-7, 8), P(8, 8), P(21, -3)], 6, .3, .4); }
      else {
        const eye = () => { x.beginPath(); x.moveTo(...P(-19, 7)); x.bezierCurveTo(...P(-17, -10), ...P(-4, -19), ...P(9, -17)); x.bezierCurveTo(...P(18, -15), ...P(23, -9), ...P(24, -5)); x.bezierCurveTo(...P(21, 8), ...P(10, 17), ...P(-2, 17)); x.bezierCurveTo(...P(-11, 17), ...P(-18, 13), ...P(-19, 7)); x.closePath(); };
        x.save(); eye(); x.fillStyle = '#c9c24a'; x.fill(); x.clip(); x.fillStyle = '#e8e07a'; x.beginPath(); x.ellipse(...P(2, 13), 20, 13, 0, 0, TAU); x.fill(); x.fillStyle = ink; x.beginPath(); x.ellipse(...P(1, 0), 5.6, 17, 0, 0, TAU); x.fill(); x.fillStyle = '#fff'; x.beginPath(); x.ellipse(ex - 5, ey - 7, 4.4, 5, 0, 0, TAU); x.fill(); x.restore();
        x.fillStyle = ink; brush(x, [P(-21, 9), P(-17, -8), P(-3, -19), P(11, -18), P(29, -8)], 6.6, .4, .5); brush(x, [P(25, -4), P(17, 10), P(1, 18), P(-13, 15), P(-19, 8)], 3, .6, .4);
      }
      x.fillStyle = ink; for (const [a, b, c, d] of [[34, 27, 100, 14], [35, 35, 104, 35], [33, 43, 96, 55]]) brush(x, [[s * a, b], [s * (a + c) / 2, (b + d) / 2 - 3], [s * c, d]], 2.6, .5, .1);
    }
    x.fillStyle = '#b5525a'; x.beginPath(); x.moveTo(-10, 17); x.quadraticCurveTo(0, 13, 10, 17); x.quadraticCurveTo(7, 26, 0, 29); x.quadraticCurveTo(-7, 26, -10, 17); x.fill(); x.fillStyle = ink; brush(x, [[0, 28], [-1, 37], [-9, 42], [-17, 37]], 3.2, .6, .2); brush(x, [[0, 28], [1, 37], [9, 42], [17, 37]], 3.2, .6, .2);
    this.tex = new THREE.CanvasTexture(this.cv); this.tex.flipY = false; this.tex.colorSpace = THREE.SRGBColorSpace; this.tex.premultiplyAlpha = true;
  }
  set() {} tick() {}
}
