// Whoever is needed tonight, borrowed out of their own evenings: where they stand, which way they walk, and who says what while
// everybody goes on walking. Every voyage after the first is put together with this, and it gives them all back afterwards.
import * as THREE from 'three';
import { wait } from './stage.js';
const { hypot, max, ceil } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
export class Troupe {
  constructor(G) { Object.assign(this, { G, on: [], lent: new Set(), own: [], saying: null }); G.troupe = this; }
  tick(dt) { for (const f of [...this.on]) f(dt); }
  get tall() { return this.G.camera.aspect < 1; }
  get quiet() { return !this.G.chatting && !this.G.scripted && !this.G.player.locked; }
  who(n) { return this.G.folk.list[n]; }
  floor(x, z, from = this.from ?? 3.6) { const { W } = this.G; return W.ground.drop(x, from, z, 24)?.point.y ?? W.land.at(x, z); }
  // every frame, until you call what it gives you
  each(f) { this.on.push(f); return () => { this.on = this.on.filter(q => q !== f); }; }
  // once, the first time that's true
  when(test, then) { const off = this.each(dt => { if (test(dt)) { off(); Promise.resolve(then()).catch(e => console.error(e)); } }); return off; }
  // something to press, that goes when the story does
  thing(o) { o.voyage = 1; this.own.push(o); return this.G.thing(o); }
  un(o) { if (!o) return null; this.own = this.own.filter(q => q !== o); this.G.unthing(o); return null; }
  // something said while everybody goes on walking. Whoever speaks next, speaks. [secs] is a pause
  async chat(lines, o = {}) {
    const { G } = this, me = this.saying = {}; G.bird?.yield?.(); G.chatting = me; let r = 'done'; for (const l of lines) { const [a, t, m, x] = Array.isArray(l) ? l : [l]; if (this.saying !== me || G.scripted) { r = 'cut'; break; } if (typeof a === 'number') { await wait(a); continue; } if (typeof a === 'function') { a(); continue; } x?.cam?.(); if (await G.say(a, t, m, { aside: 1, ...o, ...x }) === 'cut') { r = 'cut'; break; } await wait(x?.gap ?? .14); }
    if (G.chatting === me) { G.chatting = null; G.tamra.face.set('calm'); } return this.saying === me ? r : 'cut';
  }
  hush() { if (this.G.chatting === this.saying) { this.G.chatting = null; this.G.lineId++; this.G.stage.clear(); } this.saying = null; }
  // somebody, over there, doing that. They stay until they're told
  put(n, x, z, yaw = 0, act = 'stand', y) { const { G } = this, q = this.who(n), L = q.L; G.life.lend(n); if (q.light) G.life.lights.drop(q); q.p.over = null; q.p.air = 0; q.p.vy = 0; q.r0 ??= q.r; Object.assign(q, { x, z, y: y ?? this.floor(x, z), yaw, away: true, i: 0, mien: null, lines: null, r: 0 }); L.to = { x, y: q.y, z, yaw }; L.far = 130; L.gait = null; L.rush = 0; q.p.act = q.base = act; q.p.edge = /Edge|doze/.test(act) ? .16 : 0; q.sits = /^(sit|doze|squat|stool)/.test(act); q.asleep = act === 'doze' ? 1 : 0; q.there = 1; this.lent.add(n); return q; }
  // what they'd say if she asked: a list of little talks, in turn
  lines(n, L) { const q = this.who(n); q.lines = L; q.i = 0; q.r = L ? 2.4 : 0; return q; }
  // a way across the sand: through these places, and none of them a corner
  trail(pts) { const c = new THREE.CatmullRomCurve3(pts.map(([x, z]) => v3(x, 0, z)), false, 'centripetal'), n = max(2, ceil(c.getLength() / 1.3)), P = c.getSpacedPoints(n); let L = 0; const R = P.map((p, i) => { if (i) L += hypot(p.x - P[i - 1].x, p.z - P[i - 1].z); return [p.x, this.floor(p.x, p.z), p.z, 1.5, L]; }); return { P: R, L, i: 0 }; }
  // pts: where to, by way of. there: they've arrived
  walk(n, pts, { v = 1.7, yaw = 0, act = 'stand', gait = null, late = 0, side = 0, then } = {}) {
    const q = this.who(n), L = q.L, p = this.trail([[q.x, q.z], ...pts]), [x, z] = pts[pts.length - 1]; q.sits = false; q.asleep = 0; q.hidden = false; L.to = { x, z, y: this.floor(x, z), yaw }; L.side = side; L.rush = 1; L.gait = gait; L.wait = late; L.v = 0; q.p.act = 'idle'; q.there = 0; L.legs = [{ k: 'walk', p, s: 0, k2: v / L.pace }, { k: 'do', t: 0, act, secs: 1e9, yaw, first: () => { q.there = 1; q.base = act; then?.(q); } }]; return q;
  }
  // everybody home
  done() { const { G } = this; for (const n of this.lent) { const q = this.who(n); if (q.light) G.life.lights.drop(q); q.lines = null; q.r = q.r0 ?? q.r; q.mien = null; q.p.over = null; q.p.lookAt = q.stare = q.with = null; Object.assign(q.L, { far: 0, rush: 0, gait: null, side: 0, held: 0 }); } for (const o of this.own) G.unthing(o); this.lent.clear(); this.own = []; this.on = []; this.hush(); if (G.troupe === this) G.troupe = null; }
}
