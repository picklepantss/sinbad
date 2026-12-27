// Nobody in this town likes to be out when somebody knocks.
// So somebody shouts for them, and they put down whatever it is and come running, straight past you, in at the door, and shut it.
// And then they open it to you, as if they had been there all along.
import * as THREE from 'three';
import { wait, until, over } from './stage.js';
import { clamp } from './body.js';
import { HOMES } from './days.js';
import { along } from './ways.js';
import { COMING, SHOUT, RELAY, BEHIND, WIND, KEEP } from './street.js';
const { hypot, abs, sin, cos, atan2 } = Math, V = new THREE.Vector3(), RAY = new THREE.Ray(), O = {};
const NOT = /^(mosque|circle|teller|tealight|watch|knockup|bed|school|scope|chair)$/, SLOW = { dunya: 1.5, ghali: 2, yasin: 2.1, zayd: 2.1, zaki: 2.2, badr: 2.3, daoud: 2.9, shukri: 3.3, zaman: 3, siraj: 3, sabir: 3.2 };

// whoever lives there and could be fetched
export function owner(v, name) {
  const { life } = v, L = v.G.folk.list, to = life.step(life.doors[name]); let best = null; if (life.h < 5.6 || life.h > 21.6) return null;
  for (const [i, n] of HOMES[name].who.entries()) {
    const q = L[n], S = q.L; if (!S || S.held || q.talk || q.asleep && S.place !== 'fisher' || !COMING[n] || !v.words(name, 'visit', [q])[0]) continue; if (S.balcony === name) return { q, L: 0 };
    const k = S.legs[0]?.k, last = S.legs[S.legs.length - 1]; if (S.in && (S.mode !== 'guest' || S.legs.length) || S.balcony || NOT.test(S.place) || k === 'in' || k === 'out' || k === 'hush' || last?.k === 'in' && last.room !== name) continue;
    const p = life.ways.path(...(S.in ? life.step(life.doors[S.in]) : [q.x, q.y, q.z]), ...to); if (p && p.L < 150 && (!best || p.L + i * 25 < best.w)) best = { q, L: p.L, w: p.L + i * 25 };
  }
  return best;
}
// everybody who might have answered is in one place, and you can't knock on that
export function praying(v, name) { const L = v.G.folk.list; return HOMES[name].who.some(n => L[n].L?.place === 'mosque'); }

// could you see somebody standing there?
function plain(G, x, y, z) {
  const c = G.camera, p = c.position, d = V.set(x, y + 1.2, z).distanceTo(p); if (d > 60) return false; V.project(c); if (abs(V.x) > 1.12 || abs(V.y) > 1.2 || V.z > 1) return false;
  RAY.origin.copy(p); RAY.direction.set(x - p.x, y + 1.2 - p.y, z - p.z).normalize(); const h = G.W.ground.bvh.raycastFirst(RAY, THREE.DoubleSide); return !h || h.distance > d - .4;
}
// a long way off and round a corner: there's no need to watch all of it
function skip(G, q, sp) {
  const S = q.L, i = S.legs.findIndex(l => l.k === 'walk'), l = S.legs[i]; if (!l || l.p.L < sp * 6 || !S.legs.slice(0, i).every(o => o.k === 'rise') || plain(G, q.x, q.y, q.z)) return;
  for (const t of [5.6, 5, 6.3, 4.4, 7, 7.8, 8.6, 9.6]) { const s = l.p.L - sp * t; if (s < 0) continue; along(l.p, s, O); if (plain(G, O.x, O.y, O.z)) continue; S.legs.splice(0, i); l.s = s; Object.assign(q, { x: O.x, y: O.y, z: O.z, yaw: atan2(O.dx, O.dz) }); q.p.act = 'idle'; return; }
}
// one shot that isn't hers: along the wall and past her nose, with somebody small and a long way off getting bigger
const wrap = a => atan2(sin(a), cos(a));
function pelt(G, l, D) {
  const { cam: C, player: P, W } = G, asp = G.camera.aspect, tall = asp < 1; if (C.shot) return false; const R = [10, 7, 4.4, 2.6].map(s => { along(l.p, Math.max(0, l.p.L - s), O); return new THREE.Vector3(O.x, O.y + 1.15, O.z); }), H = P.wp.clone().setY(P.wp.y + 1.15), g = G.goat.pos, gh = { x: g.x + sin(G.goat.yaw) * .8, z: g.z + cos(G.goat.yaw) * .8 }; let best = null;
  const open = (a, b) => { RAY.origin.copy(a); const d = RAY.direction.copy(b).sub(a).length(); RAY.direction.normalize(); const h = W.ground.bvh.raycastFirst(RAY, THREE.DoubleSide); return !h || h.distance > d - .15; };
  const who = Object.values(G.folk.list).filter(q => !q.hidden && q.L && !q.L.in && q.n !== 'camel' && G.folk.near(q) < 9 && q.L.legs[0] !== l), by = (p, e, b) => { const k = clamp(((p.x - e.x) * (b.x - e.x) + (p.z - e.z) * (b.z - e.z)) / ((b.x - e.x) ** 2 + (b.z - e.z) ** 2), 0, 1); return hypot(p.x - e.x - (b.x - e.x) * k, p.z - e.z - (b.z - e.z) * k); };
  for (const f of [.45, .8, 1.2, 1.7, 2.3, 3]) for (const s of [1.5, -1.5, 2.1, -2.1, 2.7, -2.7, 3.3, -3.3]) {
    const e = W.doors.out(D, f, s, 1.30); if (!open(H, e) || !open(e, R[2]) || !open(e, R[1])) continue; const at = p => atan2(p.x - e.x, p.z - e.z), a0 = at(R[1]), a = [R[0], R[1], R[2]].map(p => wrap(at(p) - a0)), t = wrap(at(H) - a0), few = Math.max(...a) - Math.min(...a), all = Math.max(t, ...a) - Math.min(t, ...a), her = all < (tall ? .32 : .95); if (!her && few > (tall ? .36 : .8)) continue;
    const d = e.distanceTo(H), gap = Math.min(...a.map(x => abs(wrap(x - t)))) - atan2(.30, d), w = her ? all : few, A = her ? [t, ...a] : a, score = w + (her ? 0 : tall ? .25 : 1) + (open(e, R[0]) ? 0 : .3) + (gap < .04 ? 1.6 : 0) + (by(g, e, R[2]) < .6 || by(gh, e, R[2]) < .5 || by(gh, e, R[1]) < .45 ? .9 : 0) + (Math.min(hypot(g.x - e.x, g.z - e.z), hypot(gh.x - e.x, gh.z - e.z)) < 1.25 ? .7 : 0) + who.reduce((n, q) => n + (by(q, e, R[1]) < .5 ? .5 : 0) + (hypot(q.x - e.x, q.z - e.z) < 1 ? 1 : 0), 0) + abs(d - 2.4) * .22; if (!best || score < best.score) best = { score, e, w, mid: a0 + (Math.max(...A) + Math.min(...A)) / 2 };
  }
  if (!best || best.score > 2.1) return false; const { e, mid, w } = best, l_ = new THREE.Vector3(e.x + sin(mid) * 4, e.y - .10, e.z + cos(mid) * 4), hf = clamp(w + .42, .5, 1.4), fov = clamp(2 * Math.atan(Math.tan(hf / 2) / asp) * 180 / Math.PI, 30, tall ? 56 : 44), e2 = e.clone().lerp(l_, .02); C[tall ? 'tall' : 'cut'](e, l_, e2, l_, 7, fov); C.shot.home = 1; return C.shot;
}
// a hand up to the mouth, and the whole street knows
function holler(q, to) { const p = q.p, was = p.over; let t = 0; if (!q.with) { q.with = to; wait(1.5).then(() => { if (q.with === to) q.with = null; }); } p.over = (T, tt, dt, b) => { was?.(T, tt, dt, b); t += dt; const k = clamp(t * 7) * clamp((1.5 - t) * 6), m = (n, v) => { T[n] += (v - T[n]) * k; }; m('aRx', -1.25); m('aRz', -.34); m('eR', 2.25); T.hdX -= .16 * k; T.spX -= .06 * k; if (t > 1.6) p.over = was; }; }
// whoever is about, and nearest to that
function about(v, x, z, far, not) {
  const { G } = v, L = G.folk.list; let m = null; for (const n in L) { const o = L[n]; if (n === 'camel' || not.includes(o) || !o.L || o.hidden || o.L.in || o.asleep || o.talk || o.L.held) continue; const d = hypot(o.x - x, o.z - z); if (d < far) { far = d; m = o; } } return m;
}

export async function fetch(v, c, none) {
  const { G, life } = v, { player: P, goat, sound, W } = G, f = owner(v, c.name), live = () => v.call === c, D = life.doors[c.name]; if (!f) return v.speak(praying(v, c.name) ? 'T calm: Everybody’s at *prayers.* I’ll come back in a bit.' : none, { all: 1, call: c });
  const q = f.q, S = q.L, up = [q], cry = (o, text) => { up.push(o); holler(o, q); return v.speak(`${o.n} ${text[0]}: ${text[1].replace(/\{N\}/g, q.name)}`, { up, out: 1, aside: 1, low: 1, call: c, secs: 1.75 }); }, next = (k, a) => a[(v[k] = (v[k] ?? -1) + 1) % a.length]; c.coming = q;
  if (f.L > 13) {                                                              // the street passes it on, if there's any of it about. If not, he does it himself
    const T = v.heard[c.name] ??= {}, m = about(v, P.wp.x, P.wp.z, 15, HOMES[c.name].who.map(n => G.folk.list[n])); if (!T.none || !m) { T.none = 1; await v.speak(none, { all: 1, call: c }); if (!live()) return; }
    if (m) { await cry(m, next('shouts', SHOUT)); if (!live()) return; const o = f.L > 40 && about(v, (q.x + P.wp.x) / 2, (q.z + P.wp.z) / 2, 26, [...HOMES[c.name].who.map(n => G.folk.list[n]), m]); if (o) { await cry(o, next('relays', RELAY)); if (!live()) return; } }
    else { await wait(.2); if (!live()) return; sound.bleat(.10); goat.b.act = 'bleat'; await wait(.9); if (goat.b.act === 'bleat') goat.b.act = 'idle'; if (live() && !v.heardGoat) { v.heardGoat = 1; await v.speak(`${q.n} wonder: Was that the *goat?*`, { up, out: 1, aside: 1, low: 1, call: c }); } if (!live()) return; }
  } else await wait(.25);
  if (!live()) return; if (S.held || S.in && S.mode !== 'guest') { c.coming = null; return; } const high = S.balcony, Q = S.place === 'queue' ? life.line.q : [], i = Q.indexOf(q.n), mate = i < 0 ? null : G.folk.list[Q[i + 1] || Q[i - 1]]; if (mate) up.push(mate); const said = v.speak(mate ? `${q.n} ${KEEP[0]}\n${mate.n} ${KEEP[1]}` : `${q.n} ${COMING[q.n][high ? 1 : 0] ?? COMING[q.n][0]}`, { up, out: 1, aside: 1, low: 1, call: c }); S.fetched = S.called = 1; S.stroll = 1; q.asleep = 0;
  if (high) {                                                                  // down off the balcony
    await said; if (!live()) return back(v, q); const { x, z, yaw } = q; await over(.55, k => { if (!S.balcony) return; q.yaw = yaw + Math.PI * Math.min(1, k * 1.6); q.x = x - sin(yaw) * k * .75; q.z = z - cos(yaw) * k * .75; }); if (!live()) return back(v, q);
    S.in = high; S.balcony = null; S.place = S.mode = 'home'; S.legs = []; q.hidden = q.away = true; await wait(.8);
  } else {
    await wait(.35); if (!live()) return back(v, q); if (S.place !== 'home') life.go(q, 'home'); S.rush = 1; const sp = SLOW[q.n] || clamp(f.L / 4.4, 1.7, 4.1); for (const l of S.legs) if (l.k === 'walk') l.k2 = sp / S.pace; skip(G, q, sp); let t = 0, shot = null; const run = S.legs.find(l => l.k === 'walk'), look = new THREE.Vector3(); if (run && run.p.L - run.s < 9) shot = false;
    await until(dt => { t += dt; c.t = 0; if (!live() || S.in === c.name || S.held || t > 45) return true; const far = S.legs[0] === run ? run.p.L - run.s : 0; G.tamra.lookAt = far > 1 ? look.set(q.x, q.y + 1.3, q.z) : null;
      if (shot === null && far < Math.min(12, sp * 3.2) && P.pace < .3 && !P.frozen) shot = pelt(G, run, D); if (shot && (far < 1.5 || P.pace > .5 || G.cam.shot !== shot)) { if (G.cam.shot === shot) G.cam.back(); shot = false; }
       if (hypot(q.x - P.pos.x, q.z - P.pos.z) < 1.9 && !P.frozen && P.grounded) { const [a, s] = W.doors.rel(D, P.pos); if (a < 1.8 && abs(s) < .85) { const k = (s >= 0 ? 1 : -1) * dt * 2; P.pos.x += cos(D.yaw) * k; P.pos.z -= sin(D.yaw) * k; } } return false; });      /* mind out */
    G.tamra.lookAt = null; if (shot && G.cam.shot === shot) G.cam.back();
    S.rush = 0; S.stroll = 0; if (!live()) { S.called = 0; return; } if (S.in !== c.name) { c.coming = null; return back(v, q); } c.wait = 1; await wait(.7);
  }
  if (!live()) { S.called = 0; return; } c.wait = 1; const B = BEHIND[v.puffed = (v.puffed ?? -1) + 1]; if (B) { await v.speak(B, { host: q, all: 1, out: 1, low: 1, call: c }); await wait(.25); } S.called = 0; if (!live()) return; c.coming = null; v.answer(c);
}
// she's gone, or she was never there. He goes back to whatever it was
export function back(v, q) { const S = q.L, { life } = v; S.rush = S.stroll = S.called = 0; if (!S.fetched || S.held || q.inside) return; S.fetched = 0; const to = life.want(q, life.plan(q)[S.k][1]); if (to !== S.place) life.go(q, to); S.lead = null; }
export function gone(v, q) { const near = v.G.folk.near(q) < 18 && !q.L.in; back(v, q); if (near) wait(.4).then(() => { if (!v.G.chatting && !q.hidden && !v.at) v.speak(q.n + ' ' + WIND[(v.winds = (v.winds ?? -1) + 1) % WIND.length], { up: [q], out: 1, all: 1, aside: 1, low: 1 }); }); }
