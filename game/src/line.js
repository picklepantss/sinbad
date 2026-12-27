// The line for bread. It's there every morning before the sun is, and it doesn't move, because the first one in it is the
// night watchman, and he has only come to say good morning. He's been saying it since five.
import { damp, dampAng } from './body.js';
const { hypot, atan2, min, PI } = Math, HERS = [22.9, -9.9];
const AT = [[22.3, -8.3], [23.2, -8.2], [24.1, -8.0], [25.0, -7.72], [25.9, -7.4], [26.8, -7.1], [27.7, -6.9], [28.6, -6.95], [29.4, -7.3]];
const STAND = { shukri: 'hips', nasrin: 'folded', zaman: 'think', safiya: 'folded', faraj: 'hips', karim: 'hop' };
const hug = T => { T.aLx = -.50; T.aLy = -.45; T.aLz = -.42; T.eL = 1.62; }, GIRTH = { shukri: [.20, .43], nasrin: [.14, .40], hadi: [.10, .27] };
export class Line {
  constructor(life) { this.life = life; this.q = []; this.t = 0; }
  him() { const S = this.life.G.folk.list.masud.L; return S.place === 'loaf' && !S.held && !S.called; }
  // where the n-th of them stands, and who they're looking at the back of
  at(i) { const k = min(i + (this.him() ? 1 : 0), AT.length - 1), a = AT[k], b = k ? AT[k - 1] : HERS; return { x: a[0], z: a[1], y: 1.2, yaw: atan2(b[0] - a[0], b[1] - a[1]) }; }
  // setting out, you only know roughly where it is. You find the end of it when you get there
  dest(q, there) { if (!there) return { x: 21.0, y: 1.2, z: -6.1, yaw: PI / 2, act: 'idle' }; const i = this.q.indexOf(q.n); return { ...this.at(i < 0 ? this.q.length : i), act: STAND[q.n] || 'idle' }; }
  join(q) { if (!this.q.includes(q.n)) this.q.push(q.n); }
  holds(q) { return !q.L.loaf && this.q.includes(q.n) && this.life.h < 8.7; }                 // you've stood there this long
  clear() { const L = this.life.G.folk.list; this.q = []; this.t = 0; for (const n in L) this.eat(L[n]); }
  // hers to them. Under the arm, where it's warm
  give(q) {
    const { G } = this.life; if (!q.loaf) { const o = q.loaf = G.W.piece('bread', false); const k = q.p.h / 1.55, [x, z] = GIRTH[q.n] || [.085, .165]; o.scale.set(.60, .9, 1.62).multiplyScalar(min(1.05, k)); q.p.attach('chest', o, x * k, -.03 * k, z * k); o.rotation.set(1.42, -.62, -x * 2.0); }
    q.L.loaf = 1; q.loaf.visible = true; if (!q.p.over) q.p.over = hug; if (q.p.h > 1.2) q.p.heart = 1.1; if (G.sound.on && !G.in.at && G.folk.near(q) < 14) G.sound.pat();
  }
  eat(q) { if (!q.L?.loaf) return; q.L.loaf = 0; q.loaf.visible = false; if (q.p.over === hug) q.p.over = null; }
  tick(dt) {
    const { life } = this, L = life.G.folk.list; this.q = this.q.filter(n => { const S = L[n].L; return S.place === 'queue' && !S.held && !S.in; });
    for (const n in L) { const q = L[n], S = q.L, w = S?.legs[0]; if (S?.place !== 'queue' || S.in || S.held || this.q.includes(n)) continue; if (!w) this.join(q); else if (w.k === 'walk' && w.p.L - w.s < 1.2) { S.legs = []; this.join(q); } }
    this.q.forEach((n, i) => {                                                 // somebody goes, and everybody else goes one along. Not all at once
      const q = L[n], S = q.L, p = q.p; if (S.legs.length || S.called) return; const s = this.at(i), late = q.x < s.x - 1.1, x = late ? s.x - .5 : s.x, z = late ? -5.7 : s.z, dx = x - q.x, dz = z - q.z, d = hypot(dx, dz), f = i ? L[this.q[i - 1]] : null, k = min(1, .1 / (d || 1));
      const gap = f ? hypot(f.x - q.x, f.z - q.z) : 9, go = d > (S.shuf ? .04 : .3) && !q.talk && (late || gap > .74 || hypot(f.x - q.x - dx * k, f.z - q.z - dz * k) >= gap); S.shuf = go;
      if (!go) { S.to = { ...S.to, yaw: s.yaw }; S.qv = 0; if (d <= .3 && !q.talk) p.act = STAND[n] || 'idle'; return; }
      const v = S.qv = damp(S.qv || 0, min(late ? S.pace : 1.05, d * 2.6 + .15) * S.fast, 8, dt), m = min(1, v * dt / d); q.x += dx * m; q.z += dz * m; p.speed = v; p.act = 'idle'; S.to = { ...S.to, yaw: d > .2 ? atan2(dx, dz) : s.yaw }; q.yaw = dampAng(q.yaw, S.to.yaw, 5, dt);
    });
    const h = L.halima, q = L[this.q[0]]; if (!q || this.him() || h.L.place !== 'bread' || h.L.legs.length || h.L.held || h.L.called || h.talk || q.talk || q.L.called || q.L.legs.length || hypot(q.x - AT[0][0], q.z - AT[0][1]) > .3) { if (!q?.L.loaf) this.t = 0; return; }
    this.t += dt * q.L.fast; if (this.t > 2.8 && !q.L.loaf) this.give(q); if (this.t > 4.4) { this.t = 0; this.q.shift(); life.early(q); }
  }
}
