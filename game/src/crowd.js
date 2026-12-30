// People take up room. You slip round them, as you would in any market. They give a little, they let you squeeze by when
// there's no other way, and if you were running they have something to say about it.
import { damp, clamp } from './body.js';
import { BUMP } from './street.js';
const { sin, cos, hypot, abs, max, min, random } = Math, SMALL = new Set(['zuzu', 'karim', 'mimi', 'sami', 'bulbul']), split = s => s.split(' ').filter(Boolean);
const BROAD = new Set(['halima', 'yunus', 'ghali', 'bahir', 'zaki', 'jiddo', 'hadi', 'dunya', 'nasrin', 'zaman', 'badr']), DOWN = /^sit|^chess|^listen|^tell$|^eat/, FLAT = /^sleep|^lie/;
export class Crowd {
  constructor(G) { this.G = G; this.pool = []; this.out = []; this.t = 0; this.jam = 0; this.last = -99; this.hit = {}; this.used = {}; this.pat = 0; this.x = this.z = 0; }
  // the same people, for the goat
  him(list) { const g = this.G.goat, L = this.gl ??= []; L.length = 0; const add = (q, x, y, z, r) => { if (Math.abs(y - g.pos.y) < 1.1 && hypot(x - g.pos.x, z - g.pos.z) < 1.7) { const b = (this.gp ??= [])[L.length] ??= {}; b.q = q; b.x = x; b.z = z; b.r = r; L.push(b); } }; for (const q of list) { if (q.n === 'camel') { for (const f of [-.45, .1, .65]) add(q, q.x + sin(q.yaw) * f, q.y, q.z + cos(q.yaw) * f, .42); continue; } if (!FLAT.test(q.p.act)) { const R = q.R ?? q; add(q, R.x, R.y, R.z, (SMALL.has(q.n) ? .13 : BROAD.has(q.n) ? .24 : .18) + (DOWN.test(q.p.act) ? .06 : 0)); } } g.folk = L.length ? L : null; }
  // who is close enough to walk into, and how much of them there is
  add(q, x, y, z, r, h) { const b = this.pool[this.out.length] ??= {}; b.q = q; b.x = x; b.y = y; b.z = z; b.r = r; b.h = h; this.out.push(b); }
  one(q, x, y, z) { const P = this.G.player, a = q.p.act; if (hypot(x - P.pos.x, z - P.pos.z) > 2.6 || abs(y - P.pos.y) > 1.6 || FLAT.test(a)) return; const me = P.ride ? .40 : .20, r = (SMALL.has(q.n) ? .17 : BROAD.has(q.n) ? .28 : .23) + (DOWN.test(a) ? .08 : 0); this.add(q, x, y, z, r + me, (q.p.h || 1.6) * (DOWN.test(a) ? .7 : 1)); }
  tick(dt) {
    const { G } = this, P = G.player, L = G.folk?.list, A = G.in?.at && G.visits?.at; this.t += dt; this.out.length = 0; if (!L) return;
    if (A) { if (!P.frozen) for (const q of A.cast) { const R = q.R; if (R && !R.wing && !q.hidden) this.one(q, R.x, R.y, R.z); } }
    else if (P.ground === G.W.ground && !P.frozen) for (const n in L) { const q = L[n]; if (q.hidden || q.L?.in || q.inside) continue; if (n === 'camel') { if (hypot(q.x - P.pos.x, q.z - P.pos.z) < 4) for (const f of [-.45, .1, .65]) this.add(q, q.x + sin(q.yaw) * f, q.y, q.z + cos(q.yaw) * f, .42 + (P.ride ? .4 : .2), 2); continue; } this.one(q, q.x, q.y, q.z); }
    if (G.goat.mode === 'follow' || G.goat.mode === 'wild') this.him(A ? A.cast.filter(q => q.R && !q.R.wing && !q.hidden) : P.ground === G.W.ground ? Object.values(L).filter(q => !q.hidden && !q.L?.in && !q.inside) : []); else G.goat.folk = null;
    // pushing, and not getting anywhere: they let you through
    const I = G.input, wants = !P.locked && (hypot(I.mx, I.my) > .3 || P.auto?.sp > .4), went = hypot(P.pos.x - this.x, P.pos.z - this.z) / max(dt, .001); this.x = P.pos.x; this.z = P.pos.z; this.v = damp(this.v || 0, went, 9, dt); const m = P.met; if (m) this.on = this.t;
    this.jam = wants && this.v < 1 && this.t - this.on < .15 ? this.jam + dt : max(0, this.jam - dt); if (this.jam > .35) { this.jam = 0; this.by = .9; } this.by = max(0, (this.by || 0) - dt); P.room = damp(P.room ?? 1, this.by ? .2 : 1, this.by ? 12 : 3, dt); P.folk = this.out.length ? this.out : null;
    P.met = null; if (m) this.touch(m.q, m.nx, m.nz, m.v);
    for (const n in L) { const q = L[n]; if (!q.give) continue; const g = q.give, on = this.t - g.t < .12; g.k = damp(g.k, on ? g.to : 0, on ? 14 : 5, dt); q.gx = g.x * g.k; q.gz = g.z * g.k; if (!on && g.k < .003) { q.give = null; q.gx = q.gz = 0; } }
  }
  touch(q, nx, nz, v) {
    const { G } = this, low = q.sits || DOWN.test(q.p.act), g = q.give ??= { k: 0 }; g.x = -nx; g.z = -nz; g.t = this.t; g.to = q.n === 'camel' ? 0 : low ? .02 : .04 + .10 * clamp(v / 4.5); if (v < 2.4 || q.n === 'camel') return;
    if (this.t - this.pat > .6 && G.sound.on) G.sound.noise('lowpass', 420, 170, .10, .07); this.pat = this.t; this.mind(q);
  }
  // the goat, leaning on somebody
  nudge(q, x, z) { if (q.n === 'camel') return; const d = hypot(x, z) || 1, g = q.give ??= { k: 0 }; g.x = -x / d; g.z = -z / d; g.t = this.t; g.to = .045; if (this.t - (this.nud ?? -9) > 6) { this.nud = this.t; if (random() < .4) this.mind(q, 1); } }
  // not every time, and never the same person twice in a row
  mind(q, goat = 0) {
    const { G } = this, S = G.street, n = q.n, kid = SMALL.has(n); if (!S || !S.free() || S.cur || G.tag?.me || G.chatting || G.quiet || q.talk || q.L?.held || this.t - this.last < 14 || this.t - (this.hit[n] ?? -99) < 80) return;
    const is = { kid, ride: !!G.player.ride, tea: q.p.act === 'sitTea', carry: q.p.act === 'carry', asleep: !!q.asleep, goat }, ok = BUMP.map((e, i) => ({ i, w: split(e[0]), l: e.slice(1) })).filter(({ w }) => w.includes('kid') === kid && (!is.asleep || w.includes('asleep')) && w.every(t => is[t]) && w.includes('goat') === !!goat), own = ok.filter(e => e.w.some(t => t !== 'kid')); let b = null, bn = 1e9;
    for (const e of own.length && random() < .7 ? own : ok) { const k = (this.used[e.i] || 0) + random() * .5; if (k < bn) { bn = k; b = e; } } if (!b) return; this.used[b.i] = (this.used[b.i] || 0) + 1; this.last = this.hit[n] = this.t; S.you[n] = 1; S.gT = max(S.gT, 6);
    S.run({ id: 'bump', src: b.l.map((s, i) => (i % 2 ? 'T glad: ' : n + (kid ? ' glad: ' : ' dry: ')) + s).join('\n'), who: [] }, q, { over: 1, pass: 1 });
  }
}
