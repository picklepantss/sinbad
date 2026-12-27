// What people do together. Nobody organises it. Something goes wrong, or something is too heavy for one, and there they are.
import * as THREE from 'three';
import { wait, until } from './stage.js';
import { damp, clamp, smooth } from './body.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random } = Math, V = new THREE.Vector3(), KID = new Set(['zuzu', 'karim', 'mimi', 'sami', 'bulbul']);
const FRUIT = { x0: -24.4, x1: -20.2, z: -7.0, y: 2.22, at: [-22.3, -6.35] };       // Salim's table, from the front
export class Together {
  constructor(G) { this.G = G; this.life = G.life; this.t = 0; this.last = {}; this.busy = null; const f = G.player.onBump; G.player.onBump = (v, x, z) => { f && f(v, x, z); this.bumped(v); }; }
  tick(dt) { this.t += dt; const { G } = this, P = G.player; if (P.ride && P.pace > 6 && !this.busy && abs(P.pos.z - FRUIT.z) < 1.25 && P.pos.x > FRUIT.x0 && P.pos.x < FRUIT.x1 && P.pos.y < 1.8) this.spill(1); }
  bumped() { const p = this.G.player.pos; if (p.x > FRUIT.x0 - .5 && p.x < FRUIT.x1 + .5 && abs(p.z - FRUIT.z) < 1.1 && p.y < 1.9) this.spill(0); }
  // ---------------------------------------------------------------- borrowing people
  // who is about, awake, on their feet, and not in the middle of something
  free(q) { const S = q.L; return S && !S.held && !S.in && !q.hidden && !q.asleep && !q.talk && !q.inside && q.n !== 'camel' && !['mosque', 'queue', 'teller'].includes(S.place); }
  round(x, z, r, y = null) { const L = this.G.folk.list; return Object.values(L).filter(q => this.free(q) && hypot(q.x - x, q.z - z) < r && (y === null || abs(q.y - y) < 2)).sort((a, b) => hypot(a.x - x, a.z - z) - hypot(b.x - x, b.z - z)); }
  take(q) { const S = q.L; if (S.held) return null; const k = { q, place: S.place, from: this.life.leave(q) }; if (q.sits) q.sits = false; S.held = 1; S.rush = 1; q.away = true; return k; }
  give(k) { const { q } = k, S = q.L; if (!S.held) return; S.held = 0; S.lead = null; S.legs = []; S.rush = 0; q.keep = false; q.stare = null; if (S.to?.k === undefined && !k.place) k.place = 'home'; this.life.go(q, k.place); }
  // go there, at that pace, and do that
  go(k, x, z, o = {}) {
    const { q } = k, S = q.L, { life } = this, a = k.from || [q.x, q.y, q.z], y = o.y ?? life.floor(x, z); k.from = null; const p = life.ways.path(...a, x, y, z); if (p && p.L > .15) S.legs.push({ k: 'walk', p, s: 0, k2: (o.v || (KID.has(q.n) ? 3.0 : 1.9)) / S.pace }); if (o.act) S.legs.push({ k: 'do', t: 0, act: o.act, secs: o.secs || .6, yaw: o.yaw ?? q.yaw, first: o.first, last: o.last }); const n = S.legs.length; return until(() => !S.legs.length || !S.held);
  }
  hand(q, obj) { return q.p.attach('handR', obj, 0, -.07 * q.p.h / 1.5, .05); }
  // ---------------------------------------------------------------- Salim's oranges
  async spill(ride) {
    const { G, life } = this, L = G.folk.list, s = L.salim, W = G.W; if (this.busy || G.scripted || !life.on || (this.last.spill ?? -1) === life.days || s.L?.place !== 'fruit' || s.hidden || s.L.legs.length || !G.street?.free()) return; this.last.spill = life.days; this.busy = 'spill'; const n = 7, O = [], P = G.player, side = clamp((P.pos.x - FRUIT.x0) / (FRUIT.x1 - FRUIT.x0), .15, .85);
    for (let i = 0; i < n; i++) { const g = G.appetite.piece('orange'); g.scale.setScalar(.62); const x = FRUIT.x0 + side * (FRUIT.x1 - FRUIT.x0) + (random() - .5) * 1.1; O.push(G.loose.add({ g, r: .085, hop: .42, drag: .32, food: 'orange', goat: 0, at: [x, FRUIT.y + .22 + random() * .2, FRUIT.z - .42], thump: v => G.sound.noise('lowpass', 700, 260, .05, min(.08, v * .015)) })); G.loose.kick(O[i], (random() - .5) * 2.6, 1.2 + random() * 1.6, 1.7 + random() * (ride ? 3.4 : 2.2), 'spill'); }
    G.bird?.hushUp(); G.street.hush(); G.sound.noise('lowpass', 500, 180, .22, .16); s.p.act = 'gasp'; s.keep = true; const say = async (q, t, m, x) => { if (!G.scripted && G.mode === 'walk' && !G.in.at && hypot(P.wp.x - FRUIT.at[0], P.wp.z - FRUIT.at[1]) < 17) await G.say(q.name || q, t, m, x); };
    const wasted = () => O.filter(o => G.loose.list.includes(o)), help = this.round(FRUIT.at[0], FRUIT.at[1], 15, 1.2).filter(q => q !== s && !q.L.legs.some(l => l.k === 'in')).slice(0, 4).map(q => this.take(q)).filter(Boolean); G.chatting = O; say(s, ride ? 'My *oranges!* He’s — that’s my — *stop* them!' : 'My *oranges!*', 'shock'); await wait(1.5); if (s.p.act === 'gasp') s.p.act = 'despair';
    // one of them won't be coming back
    const g = G.goat; if (g.mode === 'follow' && !P.ride && g.ground === W.ground) { const o = wasted().sort((a, b) => hypot(a.p.x - g.pos.x, a.p.z - g.pos.z) - hypot(b.p.x - g.pos.x, b.p.z - g.pos.z))[0]; if (o && hypot(o.p.x - g.pos.x, o.p.z - g.pos.z) < 8) { o.mine = 1; g.goTo(o.p.x, o.p.z, 'eat'); until(dt => { if (g.mode === 'walk' && !o.still) g.walkTo = [o.p.x, o.p.z, 'eat']; return hypot(o.p.x - g.pos.x, o.p.z - g.pos.z) < 1.0 || P.ride; }).then(async () => { if (P.ride) { o.mine = 0; return; } o.held = 1; G.sound.chew(); G.loose.drop(o); this.ate = 1; for (let i = 0; i < 3; i++) { g.b.chew = .4; await wait(.22); G.sound.chew(); } g.b.face.set('bliss'); await wait(1.2); g.b.face.set('dry'); if (g.mode === 'walk' || g.mode === 'stay') g.follow(); }); } }
    // everybody within reach is after one, and there's nothing dignified about it
    let got = 0; const after = async k => { const { q } = k; for (;;) { const o = wasted().filter(o => !o.mine && !o.by).sort((a, b) => hypot(a.p.x - q.x, a.p.z - q.z) - hypot(b.p.x - q.x, b.p.z - q.z))[0]; if (!o) break; o.by = q; for (let tries = 0; tries < 5; tries++) { await this.go(k, o.p.x, o.p.z, { v: KID.has(q.n) ? 3.4 : 2.5 }); if (hypot(o.p.x - q.x, o.p.z - q.z) < .95) break; } if (!G.loose.list.includes(o)) continue; o.held = 1; q.yaw = atan2(o.p.x - q.x, o.p.z - q.z); await this.go(k, q.x, q.z, { act: 'pick', secs: .75, yaw: q.yaw }); if (!G.loose.list.includes(o)) continue; G.loose.list.splice(G.loose.list.indexOf(o), 1); o.g.position.set(0, 0, 0); k.held = this.hand(q, o.g); await this.go(k, FRUIT.at[0] + (k.i - 1.5) * .8, FRUIT.at[1] + .1, { act: 'show', secs: .55, yaw: PI }); k.o = o; got++; } if (k.o) k.done = 1; await this.go(k, FRUIT.at[0] + (k.i - 1.5) * .85, FRUIT.at[1] + .2, { act: 'stand', secs: .2, yaw: PI }); };
    help.forEach((k, i) => { k.i = i; }); const all = Promise.all(help.map(after)); wait(2.2).then(() => help[0] && say(help[0].q, KID.has(help[0].q.n) ? 'I’ve got *one!* I’ve got — come *back!*' : 'There’s one gone under the *boat.*', 'glad')); let late = 0; await Promise.race([all, until(dt => (late += dt) > 26)]);
    // ---- and then he has to thank them
    s.p.act = 'show'; const crew = help.filter(k => k.o); if (crew.length && G.street.free()) {
      await say(s, 'You’re all very *kind.* Take one. *Everybody* take one!', 'happy'); for (const k of crew) { k.q.p.act = 'sip'; } await wait(1.0); G.sound.chew(); await wait(.8); s.p.act = 'think'; await say(s, '…That’s *all* of them.', 'think'); const T = 'Tamra'; await say(T, this.ate ? 'There was *one* more.' : 'You could sell the *melons.*', 'dry'); if (this.ate) { await say(s, '*Was?*', 'worry'); G.sound.bleat(.07); } }
    G.chatting === O && (G.chatting = null); this.ate = 0; for (const o of wasted()) G.loose.drop(o); for (const k of help) { k.held && k.held.removeFromParent(); this.give(k); } s.keep = false; s.p.act = s.base || 'fruit'; this.busy = null;
  }
}
