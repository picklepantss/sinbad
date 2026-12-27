// The things in people's houses that won't keep still, and one thing in each house that you can have a go at.
//   dress   gives a room its cats, its goldfish, its weather    TOYS   what they let you do once they've stopped pretending
import * as THREE from 'three';
import { wait, until, over } from './stage.js';
import { damp, dampAng, clamp, smooth, ACTS } from './body.js';
import { glow } from './paint.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random, floor } = Math, TAU = PI * 2, v3 = (x, y, z) => new THREE.Vector3(x, y, z), V = v3(0, 0, 0);
// something small made by hand, painted for indoors: how much lamp it catches, how much it shines by itself
function bit(geo, col, G, { lamp = .5, win = .4, shine = 0 } = {}) { const n = geo.attributes.position.count, c = new THREE.Color(col), a = new Float32Array(n * 4), u = new Float32Array(n * 2); for (let i = 0; i < n; i++) { a.set([c.r, c.g, c.b, lamp], i * 4); u.set([win, shine], i * 2); } geo.setAttribute('color', new THREE.BufferAttribute(a, 4)); geo.setAttribute('uv', new THREE.BufferAttribute(u, 2)); if (!geo.attributes.normal) geo.computeVertexNormals(); const m = new THREE.Mesh(geo, G.in.mat); m.castShadow = !shine; m.receiveShadow = true; return m; }
const ball = (r, q = 1) => new THREE.SphereGeometry(r, 8 + q * 4, 6 + q * 3);
const steam = (r, G, spots, k = 1) => { const L = []; for (const [x, y, z] of spots) for (let i = 0; i < 3; i++) { const s = glow('#fff2dc', .34, 0); s.material.blending = THREE.NormalBlending; s.renderOrder = 7; r.g.add(s); L.push({ s, x, y, z, a: i / 3 }); } return { tick(dt) { for (const p of L) { p.a += dt * .28; if (p.a > 1) p.a -= 1; const q = p.a; p.s.position.set(p.x + sin(q * 5 + p.x * 9) * .06, p.y + q * .75, p.z + .04 + cos(q * 4 + p.z * 7) * .04); p.s.scale.setScalar(.12 + q * .42); p.s.material.opacity = .16 * k * sin(q * PI); } } }; };
const cat = (r, G, s, act, white, kind = 'cat') => { const b = G.make.cat(kind, white); b.act = act; b.root.position.set(s[0], s[1], s[2]); b.root.rotation.y = s[3] || 0; r.g.add(b.root); return b; };

const ROOM = {
  yunus(G, r) {                                                                 // the parrot looks at whoever's talking, and agrees with none of them
    const h = r.parts.sonhead, b = r.parts.son; let want = 0, t = 0, tip = 0; r.things.push({ tick(dt) { if ((t -= dt) < 0) { t = 1.2 + random() * 3; const P = G.player.pos; want = random() < .6 ? clamp(atan2(P.x - h.position.x, P.z - h.position.z), -1.3, 1.3) : random() * 2 - 1; tip = random() < .3 ? .45 : 0; } h.rotation.y = damp(h.rotation.y, want, 14, dt); h.rotation.z = damp(h.rotation.z, tip, 10, dt); b.rotation.z = sin(G.time * 1.3) * .03; if (G.speaker?.name === 'son') h.position.y = r.spots.m_sonhead[1] + abs(sin(G.time * 20)) * .02; } });
    r.parrot = { root: h, face: null, name: 'son', b: { head: { o: h } } };
  },
  idris(G, r) {                                                                 // a sea of floorboards
    const b = r.parts.boat; r.wave = 0; r.sea = 0; r.things.push({ tick(dt, t) { if (r.sway) { r.sway = 0; r.wave = 1.25; } r.wave = max(0, r.wave - dt * .7); const s = r.sea = damp(r.sea, r.aboard ? 1 : 0, 2, dt), k = r.wave * .10 + s * .055; b.rotation.z = sin(t * 2.6) * k; b.rotation.x = cos(t * 2.0) * k * .5; b.position.y = r.spots.m_boat[1] + (sin(t * 2.6 + 1) * .5 + .5) * (r.wave * .10 + s * .05); G.cam.roll = sin(t * 2.6 - .5) * (r.wave * .030 + s * .045); } });
    r.leave = () => { G.cam.roll = 0; r.wave = r.sea = 0; r.aboard = 0; };
  },
  ghali(G, r) {                                                                 // round the world in a washing-up basin
    const m = r.parts.ship; r.blow = 0; let a = .7, v = .1; r.things.push({ tick(dt, t) { if (r.blow > 0) { v = min(2.6, v + dt * 3.2); r.blow -= dt; } v = damp(v, .10, .55, dt); a += v * dt; m.rotation.y = -a; m.rotation.z = sin(t * 2.1) * .06 - v * .09; m.position.y = r.spots.m_ship[1] + sin(t * 2.6) * .006; r.turns = a; } });
  },
  salim(G, r) { r.things.push(steam(r, G, [[-2.55, .95, .48], [-1.8, 1.0, .48], [-1.1, .92, .48]], 1.2)); },
  halima(G, r) { const s = r.spots.l_oven, g = glow('#ff9a4a', 1.5, 0); g.position.set(s[0], .75, s[2] - .5); r.g.add(g); r.things.push({ tick(dt, t) { g.material.opacity = .26 + .05 * sin(t * 9) * sin(t * 4.1); } }); },
  badr(G, r) { const m = r.parts.rings; r.whirl = 0; let v = .05; r.things.push({ tick(dt) { if (r.whirl) { v = 3.4; r.whirl = 0; } v = damp(v, .05, .5, dt); m.rotation.y += v * dt; } }); },
  yasin(G, r) {
    const S = r.spots, A = cat(r, G, S.cat1, 'curl'), B = cat(r, G, S.cat2, 'curl', true, 'cat2'), C = cat(r, G, S.cat3, 'lie'); r.cats = [A, B, C]; A.root.rotation.y = .6; let up = 0;
    r.things.push({ tick(dt) { const P = G.player.pos, d = hypot(P.x - C.root.position.x, P.z - C.root.position.z); C.lookAt = d < 2 ? V.set(P.x, .9, P.z) : null; if (r.stroked > 0) r.stroked -= dt; C.act = r.stroked > 0 ? 'sit' : d < .5 ? 'sit' : 'lie'; up += dt; for (const c of r.cats) c.tick(dt); } });
  },
  huda(G, r) {
    const L = G.folk.list, c = r.parts.cradle, was = G.pocket.babyG, lie = new THREE.Group(), spot = r.spots.cradle; r.rock = 0; let k = 0, held = 0; c.add(lie); lie.position.set(0, spot[1] + .06, -.02); lie.rotation.set(0, PI / 2, 0);
    // whoever's arms she is in, she is in only one pair of them
    r.crib = () => { if (was.parent !== lie) { r.arms = was.parent; r.armsAt = was.rotation.clone(); lie.add(was); was.rotation.set(0, 0, 0); was.position.set(0, 0, 0); L.tariq.p.over = null; } }; r.lift = (T, secs) => { if (held) return; held = 1; r.crib(); T.attach('chest', was, .02, .02, .23); was.rotation.set(.25, 0, .16); const o = T.over; T.over = G.pocket.hug && (q => { const hy = q.hy; ACTS.cradle.call(T, q, T.t); q.hy = hy; }); wait(secs).then(() => { T.over = o; held = 0; if (r.arms) lie.add(was), was.rotation.set(0, 0, 0), was.position.set(0, 0, 0); }); };
    r.leave = () => { held = 0; if (r.arms) { r.arms.add(was); was.rotation.copy(r.armsAt); was.position.set(0, 0, 0); r.arms = null; } L.tariq.p.over = G.pocket.hug; G.tamra.over = null; };
    r.things.push({ tick(dt, t) { if (!held && L.huda.L.in === 'huda') r.crib(); if (r.rock > 0) r.rock -= dt; k = damp(k, r.rock > 0 || L.huda.p.act === 'rock' ? .12 : .035, 3, dt); c.rotation.z = sin(t * 2.5) * k; } });
  },
  siraj(G, r) {                                                                 // it goes and has a look, and it comes home
    const s = glow('#d8ff8a', .5, 0), S = r.spots.fly; r.g.add(s); r.things.push({ tick(dt, t) { const a = smooth(.35, .75, sin(t * .23)), x = S[0] + a * sin(t * .7) * 1.3, y = S[1] + .12 + a * (.25 + .25 * sin(t * 1.1)), z = S[2] + .1 + a * (.9 + .5 * sin(t * .53)); s.position.set(x, y, z); s.material.opacity = .55 + .40 * sin(t * 2.4); s.scale.setScalar(.30 + .16 * sin(t * 2.4)); } });
  },
  hanan(G, r) {
    r.spin = 0; r.tops = [0, 1, 2, 3, 4].map(i => { const g = r.parts['top' + i], s = r.spots['m_top' + i]; return { g, x: s[0], z: s[2], v: 0, a: i, i, lean: 1.25, b: i * 1.7 }; }); { const g = r.parts.top0.clone(); r.g.add(g); r.tops.push({ g, x: 1.0, z: 2.05, v: 0, a: 5, i: 5, lean: 1.25, b: 2.2, spare: 1 }); }
    r.things.push({ tick(dt, t) { if (r.spin) { for (const o of r.tops) if (!o.spare) o.v = 7 + o.i * .7; r.spin = 0; } let up = 0; for (const o of r.tops) { o.v = max(0, o.v - dt * (r.slow || .42)); const w = clamp(o.v / 2.2); if (o.v > .4) up++; o.lean = damp(o.lean, o.v > .05 ? .05 + (1 - w) * .55 : 1.25, o.v > .05 ? 5 : 9, dt); o.b += dt * (o.v > .05 ? 2.2 + (1 - w) * 5 : 0); o.a += o.v * dt * 5; const q = o.v > .05 ? .10 * w : 0; o.g.position.set(o.x + cos(t * .9 + o.i * 2) * q, o.v > .05 ? 0 : .045, o.z + sin(t * .9 + o.i * 2) * q); o.g.rotation.set(cos(o.b) * o.lean, 0, sin(o.b) * o.lean); o.g.children[0].rotation.y = o.a; } r.up = up; } });
  },
  sabir(G, r) { const f = r.parts.fish, s = r.spots.m_fish; let a = 0, w = 1; r.things.push({ tick(dt, t) { const q = r.sung > 0 ? 2.6 : .8 + .5 * sin(t * .4); if (r.sung > 0) r.sung -= dt; w = damp(w, q, 2, dt); a += w * dt; f.position.set(s[0] + cos(a) * .125, s[1] + sin(t * 1.3) * .02 + (r.sung > 0 ? abs(sin(t * 6)) * .05 : 0), s[2] + sin(a) * .125); f.rotation.y = -a - PI / 2 + sin(t * 9) * .12; } }); },
  zaman(G, r) {                                                                 // a hand on every one that has a hand
    const S = r.spots.l_clocks, L = []; for (const [x, y, k] of [[-2.42, 1.72, .5], [-1.62, 1.78, .8], [-.88, 1.70, .6]]) { const g = new THREE.Group(), rod = bit(new THREE.CylinderGeometry(.006, .006, .30, 5), '#8a6a30', G), bob = bit(ball(.035), '#d8a848', G); rod.position.y = -.15; bob.position.y = -.31; g.add(rod, bob); g.position.set(x, y - .42, .34); r.g.add(g); L.push({ g, k }); }
    r.stop = 0; r.run = 1; let t1 = 0, tk = 0; r.things.push({ tick(dt) { r.run = damp(r.run, r.stop > 0 ? 0 : 1, r.stop > 0 ? 9 : 2, dt); if (r.stop > 0) r.stop -= dt; t1 += dt * r.run; for (const o of L) o.g.rotation.z = sin(t1 * (3.2 + o.k * 2) + o.k * 5) * .42; const n = floor(t1 * 2.6); if (n !== tk && r.run > .5) { tk = n; if (G.sound.on) G.sound.tone('triangle', n % 2 ? 1500 : 1180, 700, .02, .016, G.sound.ac.currentTime); } } });
  },
  rima(G, r) {
    const S = r.spots.rain, c = r.parts.cloud, n = 22, g = new THREE.CylinderGeometry(.004, .004, .085, 4), D = Array.from({ length: n }, () => { const m = bit(g.clone(), '#bfe4f4', G, { shine: .25, win: .7 }); m.castShadow = false; r.g.add(m); return { m, x: random() * .40 - .20, z: random() * .28 - .14, y: random() * 1.3, v: 2.4 + random() }; }); r.pour = 1; r.cross = 0; r.things.push({ tick(dt, t) { r.cross = max(0, r.cross - dt); c.position.x = S[0] + sin(t * .7) * .03 + (r.cross > 0 ? sin(t * 42) * .012 : 0); c.position.y = r.spots.m_cloud[1] + sin(t * .9) * .025; c.scale.setScalar(1 + sin(t * 1.3) * .02 + r.cross * .05); for (const o of D) { o.y -= o.v * dt; if (o.y < .42) o.y += 1.42; o.m.position.set(S[0] + o.x, o.y, S[2] + o.z); } } });
  },
  dunya(G, r) {                                                                 // fourteen listeners. Somebody always leaves in the exciting part, and comes straight back
    const B = []; for (const k in r.parts) if (/^bird/.test(k)) { const g = r.parts[k], s = r.spots['m_' + k]; B.push({ g, s, f: 0, w: 0, turn: 0, a: random() * TAU, R: .5 + random() * 1.0, t: random() * 5, hop: 0 }); }
    r.flurry = () => { for (const b of B) if (!b.f) { b.f = .001 + random() * .35; b.w = 0; } }; r.things.push({ tick(dt, t) { for (const b of B) { const { g, s } = b; if (b.f) { b.w += dt; const T = 3.4 + b.R, k = clamp((b.w - b.f) / T), e = sin(k * PI), a = b.a + b.w * 2.4; if (k > 0) { const x = s[0] + (cos(a) * b.R * 1.7 - s[0]) * e, z = s[2] + (2.2 + sin(a) * b.R - s[2]) * e; g.rotation.y = damp(g.rotation.y, 0, 1, dt); if (e > .1) g.rotation.y = atan2(x - g.position.x, z - g.position.z); g.position.set(x, s[1] + e * (.22 + .2 * sin(a * 2)) + abs(sin(b.w * 30)) * .03 * e, z); g.scale.set(1 + abs(sin(b.w * 34)) * .7 * min(1, e * 3), 1, 1); } if (k >= 1) { b.f = 0; g.position.set(s[0], s[1], s[2]); g.scale.setScalar(1); g.rotation.y = 0; } continue; } if ((b.t -= dt) < 0) { b.t = 1.5 + random() * 6; b.turn = random() < .5 ? clamp(atan2(G.player.pos.x - s[0], G.player.pos.z - s[2]), -1.4, 1.4) : random() * 2 - 1; b.hop = random() < .3 ? 1 : 0; } g.rotation.y = damp(g.rotation.y, b.turn, 12, dt); b.hop = max(0, b.hop - dt * 5); g.position.y = s[1] + sin(b.hop * PI) * .05; } } });
  },
  chess(G, r) { const p = r.parts.pawn, s = r.spots.m_pawn; r.slide = 0; let k = 0; r.things.push({ tick(dt) { k = damp(k, r.slide, 5, dt); p.position.set(s[0] - k * .068, s[1] + sin(clamp(abs(r.slide - k)) * PI) * .05, s[2]); } }); },
  daoud(G, r) {                                                                 // in the house! With the *cups* out!
    const g = r.parts.ball, s = r.spots.m_ball, b = r.ball = { x: s[0], z: s[2], y: .13, vx: 0, vz: 0, vy: 0, n: 0, cool: 0 }, L = G.folk.list, R = .13; r.things.push({ tick(dt) {
      const P = G.player, f = r.floor; b.cool -= dt; const hit = (x, z, v, who) => { const dx = b.x - x, dz = b.z - z, d = hypot(dx, dz); if (d > .36 || b.y > .7) return; const k = v / max(.05, d); b.vx = dx * k; b.vz = dz * k; b.vy = v * .35; b.cool = .25; b.who = who; if (who === 'T') { b.n++; r.kicked?.(b.n); } G.sound.boing ? G.sound.tone('sine', 190, 110, .09, .10, G.sound.ac?.currentTime) : 0; };
      if (b.cool < 0 && !P.seated && P.pace > .5) hit(P.pos.x, P.pos.z, 1.3 + P.pace * .7, 'T'); for (const n of ['sami', 'mimi']) { const q = L[n]; if (b.cool < 0 && q.inside && q.R && !q.R.pts && hypot(b.vx, b.vz) < 2.6 && !q.asleep) { const dx = P.pos.x - b.x, dz = P.pos.z - b.z, d = hypot(dx, dz) || 1; if (hypot(b.x - q.R.x, b.z - q.R.z) < .5) { b.vx = dx / d * 1.9; b.vz = dz / d * 1.9; b.vy = .9; b.cool = .6; b.who = n; q.p.hopT = .25; } } }
      b.vy -= 9 * dt; b.y += b.vy * dt; if (b.y < R) { b.y = R; b.vy = abs(b.vy) > .5 ? -b.vy * .5 : 0; } const ok = (x, z) => { const i = floor((x + r.W / 2) / .1), j = floor(z / .1), e = r.grid; if (x < -r.W / 2 + R || x > r.W / 2 - R || z < R || z > r.D + .5) return false; return j >= e.nz || !(e.h[j * e.nx + i] > b.y); }; const nx = b.x + b.vx * dt, nz = b.z + b.vz * dt; if (ok(nx, b.z)) b.x = nx; else { if (abs(b.vx) > .6) G.sound.noise('lowpass', 500, 200, .06, .06); b.vx *= -.6; } if (ok(b.x, nz)) b.z = nz; else { if (abs(b.vz) > .6) G.sound.noise('lowpass', 500, 200, .06, .06); b.vz *= -.6; } const dr = Math.exp(-dt * (b.y <= R + .01 ? 1.0 : .2)); b.vx *= dr; b.vz *= dr; g.position.set(b.x, b.y, b.z); const v = hypot(b.vx, b.vz); if (v > .02) { V.set(b.vz / v, 0, -b.vx / v); Q_.setFromAxisAngle(V, v * dt / R); g.quaternion.premultiply(Q_); } } });
  },
  palace(G, r) {
    // two of the four hundred and six, pulled out for company; and the book, with today in it
    const S = r.spots; Object.assign(S, { guest: [2.30, .47, 6.62, .42], host: [3.52, .47, 6.16, -.52], show: [4.55, 0, 6.75, -.9], reader: [-5.0, 0, 2.48, PI], goatEye: [-7.0, 1.3, 2.75], goatAt: [-4.9, .95, 2.15], door: [-4.6, 0, 1.6, -.8], far: [6.9, 0, 7.35, -PI / 2] }); { const O = new THREE.Object3D(), M = r.chairs; [[404, S.guest], [405, S.host]].forEach(([i, s]) => { O.position.set(s[0] - sin(s[3]) * .06, 0, s[2] - cos(s[3]) * .06); O.rotation.set(0, s[3], 0); O.updateMatrix(); M.setMatrixAt(i, O.matrix); }); M.instanceMatrix.needsUpdate = true;
      // the ones that have gone out: off the tops of the piles, and a few from the table
      r.thin = n => { if (r.thinned) return; r.thinned = n; const e = M.instanceMatrix.array, L = []; for (let i = 0; i < 404; i++) L.push([e[i * 16 + 13] + (sin(i * 91.7) + 1) * .3, i]); L.sort((a, b) => b[0] - a[0]); for (const [, i] of L.slice(0, n)) for (let k = 0; k < 12; k++) e[i * 16 + k] = 0; M.instanceMatrix.needsUpdate = true; }; }
    // ten metres of table, and nobody has ever run down it
    { const t = r.I.table; let up = 0, said = null; r.things.push({ tick(dt) { const V = G.visits, A = V.at, P = G.player; if (!A || A.r !== r || said === A || A.hush || A.out || V.busy || P.frozen || P.seated || G.chatting && !(G.chatting === V && A.want === 'sit')) return void (up = 0); up = P.grounded && P.pos.y > .6 && P.pos.y < 1 && P.pos.x > t[0] && P.pos.x < t[1] && abs(P.pos.z + t[2]) < .6 ? up + dt : 0; if (up < .5) return; const seen = V.heard.palace ??= {}, K = V.talk('palace'), who = n => A.cast.some(q => q.n === n && !q.R.wing), L = who('bahir') ? K.table : who('latif') ? K.tableOf : null; said = A; if (!L) return; A.mid = 1; V.speak(L[seen.up ? 1 : 0], { nest: G.chatting === V }).then(() => { A.mid = 0; }); if (L === K.table) { seen.up = 1; V.save(); } } }); }
    { const m = bit(new THREE.PlaneGeometry(.22, .28, 4, 5), '#f3e8cc', G, { lamp: .5, win: .5 }); m.material = m.material; m.visible = false; const P = m.geometry.attributes.position; for (let i = 0; i < P.count; i++) P.setZ(i, .02 * sin(P.getX(i) * 22) + .015 * sin(P.getY(i) * 17)); m.geometry.computeVertexNormals(); r.page = m; r.g.add(m); }
    const J = r.spots.jet, n = 26, g = ball(.022, 0), D = Array.from({ length: n }, (_, i) => { const m = bit(g.clone(), '#d8f2f8', G, { shine: .35, win: .7 }); m.castShadow = false; r.g.add(m); return { m, a: i * 2.4, k: i / n }; }); r.things.push({ tick(dt) { for (const o of D) { o.k += dt * .85; if (o.k > 1) { o.k -= 1; o.a = random() * TAU; } const q = o.k; o.m.position.set(J[0] + cos(o.a) * q * .26, J[1] + .1 + 2.6 * q - 3.0 * q * q, J[2] + sin(o.a) * q * .26); o.m.scale.set(1, 1 + abs(1 - 2 * q) * 1.4, 1); } } });
  },
  // one from everybody who has come to sit under the tree
  sitti(G, r) { r.gifts = {}; for (const k in r.parts) if (k.startsWith('g_')) { r.gifts[k.slice(2)] = r.parts[k]; r.parts[k].visible = false; } },
};
const Q_ = new THREE.Quaternion();
export function dress(G, r) { ROOM[r.name]?.(G, r); }

// ---------------------------------------------------------------- have a go
// label, where (or beside whoever it is), and what happens. v is Visits: v.speak says a few lines, v.at is the visit
const hold = async (v, act, secs) => { const T = v.G.tamra; T.act = act; await wait(secs); if (T.act === act) T.act = v.G.player.seated ? 'sitTea' : 'idle'; }, here = (v, n) => v.at?.cast.find(q => q.n === n && !q.R.wing), next = (v, k, L) => L[(v.nth['toy' + k] = (v.nth['toy' + k] ?? -1) + 1) % L.length];
export const TOYS = {
  yunus: { label: 'Pour him one', async go(v) { v.noise('pour'); await hold(v, 'pour', 1.9); await v.speak(next(v, 'y', [`yunus wonder: …Is that for *me?*
T calm: It’s your own tea.
yunus sad!: Nobody’s ever poured *me* one.
yunus happy: …It’s *terrible.* Pour me another.`, `yunus happy: You’ve got the wrist for it. My father had the wrist.
T wonder: What have *you* got?
yunus dry: The pots.`])); } },
  idris: { label: 'Get in the boat', at: [-1.45, 1.95], r: 1.1, stay: 1, when: A => A.cast.some(q => q.n === 'idris' && !q.asleep), async go(v, A) {
    const { G } = v, { player: P, tamra: T, goat, sound } = G, r = A.r, I = here(v, 'idris'), N = here(v, 'nawal'), live = () => v.at === A && !A.out; v.busy = 1; P.frozen = true; G.input.carry(0, true); await v.glide(-1.62, 2.0, 1.6, PI / 2); if (!live()) return; T.act = 'reach'; const a = P.pos.clone(); await over(.7, k => { P.pos.set(a.x + 1.15 * smooth(.35, 1, k), .82 * smooth(0, .7, k), a.z + .04); P.yaw = dampAng(P.yaw, PI / 2, 10, 1 / 40); }); P.seated = true; v.sitY = .82; T.act = 'sit'; r.aboard = 1; if (N) v.put(N, { x: .45, y: .82, z: 2.05, yaw: PI / 2 }, 'far'); if (I) v.put(I, v.spot('alone'), 'tug'); goat.rush && goat.stay('idle', null); wait(.4).then(() => sound.bleat(.12)); v.noise('wave');
    const say = async s => live() && v.speak(s); await say(`idris glad: Sit *down* in the middle! And whatever you do, don’t look at the *cupboard!*`); v.noise('wave'); r.wave = 1; if (N) await say(`nawal glad: *WAVE!*`); await say(`T glad: *WHOA!*
idris proud: She’s *riding* it! Look at her go! *Nawal!* What’s the depth?`); v.noise('wave'); r.wave = 1.2; await say(`nawal glad: Four rugs and a *FLOOR!*
idris glad: Then hold *on!* Here comes the *big* one!`); if (!live()) return; v.noise('wave'); r.wave = 2; G.cam.shake = .5; v.gag('bleat'); await wait(1.6); await say(next(v, 'i', [`T glad: Did we get there?
idris happy!: Where?
T think: …*Anywhere.*
idris proud: Oh, *yes.* We always get there. It’s only the *door* that hasn’t noticed.`, `T happy: Where are we now?
nawal proud: Next to the *stove!*
idris calm: Good old stove. I never thought we’d see her again.`])); if (!live()) return; r.aboard = 0; v.busy = 0; } },
  khan: { label: 'Jump on the pile', at: [2.55, 1.5], r: 1.1, async go(v, A) { const { G } = v, { player: P, tamra: T, sound } = G; v.busy = 1; P.frozen = true; await v.glide(2.45, 1.5, 1.8, PI / 2); if (v.at !== A) return; const a = P.pos.clone(); sound.whoosh(.05); T.act = 'hop'; await over(.42, k => { P.pos.set(a.x + .65 * k, .66 * k + sin(k * PI) * .75, a.z - .2 * k); }); for (let i = 0; i < 4; i++) { sound.boing(); T.face.set('glad'); const h = [.75, .9, .6, .3][i]; await over(.36 + h * .22, k => { P.pos.y = .66 + sin(k * PI) * h; }); if (v.at !== A) return; } T.act = 'idle'; P.pos.y = .66; const b = P.pos.clone(); await over(.4, k => { P.pos.set(b.x - .75 * k, .66 * (1 - k * k) + sin(k * PI) * .2, b.z + .35 * k); }); P.pos.y = 0; P.frozen = false; v.busy = 0; await v.speak(next(v, 'k', [`nuri shock: That’s *forty years* of knots!
T glad: It’s the best thing I’ve ever *landed* on!
nasrin sly: …He does it as well. When he thinks I’m out.`, `nasrin happy: Higher. You’ll get the dust out.`])); } },
  ghali: { label: 'Blow', at: [-1.55, 3.1], r: 1.0, async go(v, A) { const { G } = v, r = A.r; v.eye = v3(-1.55, .2, 2.65); v.eyeT = 4; G.sound.noise('bandpass', 500, 1100, 1.1, .14, 1.1); r.blow = 1.1; const n = r.turns; await hold(v, 'blow', 1.2); await wait(1.4); v.blown = (v.blown || 0) + 1; await v.speak(v.blown === 1 ? `ghali glad: *There* she goes! Past Zanzibar! Past the soap!` : v.blown === 2 ? `T happy: That’s twice round the *world.*
ghali calm!: It took me eleven years, the first time. You did it in a *puff.*` : next(v, 'g', [`ghali dry: Mind the goat. He’s an *island,* from where she is.`, `T wonder: Who’s on board?
ghali happy: Everybody. Always.`])); } },
  halima: { label: 'Knead', at: [-1.6, 1.0], r: 1.1, async go(v) { v.G.sound.noise('lowpass', 420, 200, .16, .12); wait(.7).then(() => v.G.sound.noise('lowpass', 420, 200, .16, .12)); wait(1.4).then(() => v.G.sound.noise('lowpass', 420, 200, .16, .12)); await hold(v, 'knead', 2.3); await v.speak(next(v, 'h', [`halima calm: Not *at* it. *With* it.
T think: Like this?
halima happy: Like somebody you’re cross with, and very fond of.`, `T proud: It’s a *goat!*
halima dry: It’s a goat *now.* Wait till it’s risen.`, `halima happy: You’ve got flour on your nose.
T dry: *You’ve* got flour on your nose.
halima calm: I’ve had flour on my nose since I was six.`])); } },
  salim: { label: 'Dance', stay: 1, when: A => A.cast.some(q => q.n === 'shukri' && !q.asleep), async go(v, A) { const { G } = v, { player: P, tamra: T } = G, q = here(v, 'shukri'); if (!q) return; if (q.p.act !== 'twirl' && hypot(q.R.x + 1.55, q.R.z - 1.35) > .4) { v.send(q, v.spot('alone'), 'twirl'); await until(() => v.at !== A || !q.R.pts); } q.p.act = q.R.act = 'twirl'; T.act = 'twirl'; let t = 0, b = 0; const S = G.sound; await until(dt => { if (v.at !== A || P.pace > .5) return true; t += dt; P.yaw += dt * 2.3; if (t > b * .56) { const n = b++ % 4; if (S.on) { const a = S.ac.currentTime; n === 0 || n === 2 ? S.dum?.(a, .5) ?? S.tone('sine', 140, 66, .3, .3, a) : S.noise('bandpass', 2400, 2200, .06, .16, 2, a); } } return t > 6.6; }); T.act = 'idle'; if (v.at !== A) return; await v.speak(next(v, 's', [`shukri glad!: *Lentils!*
T glad: What do I do?
shukri proud: That *was* it! You mind the lentils, and everything *else* is dancing!`, `T glad: You’re not even *out of breath!*
shukri happy: I’m saving it. There’s a *pudding.*`])); } },
  layla: { label: 'Polish one', at: [-2.0, 1.0], r: 1.1, async go(v) { await hold(v, 'polish', 2.2); v.noise('chimes'); await v.speak(next(v, 'l', [`T wonder: It’s got somebody *in* it.
layla happy!: That’s you.
T dry: She needs to brush her *hair.*`, `layla calm: Gently. She’s ticklish on that side.`])); } },
  badr: { label: 'Name another one', async go(v, A) { A.r.whirl = 1; v.eye = v3(0, 3.0, 1.2); v.eyeT = 5; await v.speak(next(v, 'b', [`badr calm: That one, above the door. It is very large and very far away.
T proud: *Sitti.*
badr worry: She is *not* far away.
T dry: She is when I’m *late.*`, `badr calm: That small one. It is always just behind the others.
T happy: *Karim.*
badr think: …He’ll want to know if it has a *hat.*`, `badr proud: And this one is mine. I have been saving it.
T wonder: What’s it called?
badr worry!: …I was hoping you’d ask me something easier.
T happy: *Badr.* It’s called *Badr.*
badr calm: …That is the correct answer.`, `T think: That one looks like a *bun.*
badr dry: That one *is* a bun. I threw it.`])); } },
  yasin: { label: 'Stroke the cat', at: [-.05, 1.55], r: .95, any: 1, async go(v, A) { A.r.stroked = 5; v.G.sound.purr?.(3); v.eye = v3(-.05, .2, 1.55); v.eyeT = 4; await hold(v, 'stir', 2.4); if (A.up.length) await v.speak(next(v, 'ya', [`yasin happy: She likes you. She doesn’t like anybody. She only *permits* me.`, `T happy: She’s *buzzing.*
yasin calm: That’s page four. She got there by herself.`])); } },
  huda: { label: 'Rock the cradle', at: [.7, 1.45], r: 1.0, async go(v, A) { A.r.rock = 3.6; v.eye = v3(1.35, .5, 1.35); v.eyeT = 4; v.G.sound.hum?.(60, 1.2, .05); await hold(v, 'rock', 3); await v.speak(next(v, 'hu', [`T calm: She’s got hold of my *thumb.*
huda happy!: That’s it, then. You’re *hers.*`, `T wonder: What’s she called?
huda dry: We don’t know. She hasn’t *said.*`])); } },
  siraj: { label: 'Sit in the dark', async go(v, A) { v.eye = v3(-.45, 1.4, 0); v.eyeT = 6; A.r.seat = 1; await wait(2.2); await v.speak(next(v, 'si', [`siraj calm: That’s Safiya’s. That’s the khan. That little one’s Nawal’s, she reads under the blanket.
T wonder: You know them *all?*
siraj happy!: I light the street. *They* light the windows. It’s only between us that it’s a *town.*`, `T calm: There’s one just come on.
siraj sly: That’ll be Layla’s. She’s late tonight. The *wick,* I expect.`])); } },
  hanan: { label: 'Spin six', at: [.2, 1.6], r: 1.5, stay: 1, when: A => !A.r.six && A.up.some(q => q.n === 'hanan'), go: (v, A) => six(v, A) },
  sabir: { label: 'Sing to the fish', at: [.1, 1.85], r: .95, async go(v, A) { v.eye = v3(.1, .7, 1.25); v.eyeT = 6; A.r.sung = 6; v.G.sound.sing?.(12, .10); await hold(v, 'sing', 3.0); await v.speak(next(v, 'sa', [`T happy: He’s going *faster!*
sabir glad!: He’s *dancing!* Thirty years, and he never danced for *me!*
sabir worry: …It’ll be the *high* bits. I can’t do the high bits.`, `T wonder: What’s the *next* verse?
sabir calm: There isn’t one. The moon’s in the bucket. Where would you *go* from there?`])); } },
  tower: { label: 'Leave a drawing', at: [-.75, .8], r: 1.05, any: 1, async go(v, A) { await hold(v, 'write', 2.2); v.noise('click'); await v.speak(next(v, 't', [`T proud: There. That’s a girl, and that’s a goat, and that’s *“hello.”*`, `T sly: A cat. With a *hat* on. Let them work *that* out.`])); } },
  zaman: { label: 'Stop them', at: [-1.4, 1.15], r: 1.2, async go(v, A) { const S = v.G.sound; T_(v, 'shh'); await wait(.5); S.play(null); v.still = 5.2; A.r.stop = 4.2; await wait(4.4); T_(v, 'idle'); if (v.at !== A) return; v.noise('chime'); await v.speak(next(v, 'z', [`T calm: You can hear somebody *walking.* Right down on the quay.
zaman happy!: That’s Siraj. He’s *always* on time. He *is* the time.`, `zaman calm: She used to do that. She’d put up one finger, and *all* of them would stop.
T wonder: How?
zaman happy: I never asked. I was afraid she’d *tell* me.`])); } },
  rima: { label: 'Catch a breath', at: [1.4, 1.1], r: 1.1, async go(v) { v.G.sound.noise('bandpass', 420, 900, .7, .09, 1.2); await hold(v, 'reach', .9); v.noise('click'); await v.speak(next(v, 'r', [`T wonder: Is that *me?*
rima proud: *“Tamra. Light and variable. Goat in the west.”*
rima happy!: That’s going on the *good* shelf.`, `rima think: This one’s got a giggle in it. They don’t keep, you know. They go off *all at once.*`])); } },
  dunya: { label: 'Make a shadow', at: [1.55, .95], r: 1.15, async go(v, A) { v.eye = v3(1.65, 1.6, 0); v.eyeT = 6; const k = v.nth.toyd = (v.nth.toyd ?? -1) + 1, s = shadow(v.G, A.r, k % 3); await hold(v, 'reach', 1.6); await v.speak([`T proud: That’s an *eagle!*
dunya sly: It’s a goat. With *ambitions.*`, `T think: That’s a whale. With *sandals.*
dunya glad!: *Both* sandals! …Oh, he’ll be so *pleased.*`, `T sly: Who’s this?
dunya dry: That’s *me.* I know my own nose.`][k % 3]); s.gone = 1; } },
  samira: { label: 'Knock on the wall', at: [1.35, .9], r: 1.1, any: 1, go: v => tap(v, 'amina', `samira shock: You *KNOCKED!* She’ll think it was *me!*`, `T glad: She knocked *back!*
samira wonder!: …Three times. That’s… when we were little, three times was *“are you awake?”*
T sly: What’s two?
samira calm: …Two’s *“yes.”*`, `samira sad: …She’s out. Or she’s counting to a hundred. She always was *stubborn.*`) },
  amina: { label: 'Knock on the wall', at: [-1.35, .9], r: 1.1, any: 1, go: v => tap(v, 'samira', `amina shock: What did you do *THAT* for?`, `T glad: She knocked *back!*
amina wonder!: Three times? That’s *“are you awake?”* We had one bed. One of us was always supposed to be *asleep.*
T sly: What do you say if you are?
amina calm: …*Twice.*`, `amina calm: She’s not in. …I’m not *worried.* I’m only saying she’s not *in.*`) },
  chess: { label: 'Move a pawn', at: [.05, 2.0], r: 1.2, async go(v, A) { v.eye = v3(0, .35, 2.75); v.eyeT = 5; T_(v, 'reach'); await wait(.7); v.noise('click'); A.r.slide = A.r.slide ? 0 : 1; await wait(.5); T_(v, 'idle'); if (A.up.length) await v.speak(next(v, 'c', [`zaki shock: She’s *MOVED* one!
zayd shock: *Nobody’s* moved that one since the *flood!*
> wait .8
zayd think: …
zaki think: …
zaki calm!: …It’s a *good* move.`, `zayd calm: She’s moved it back.
zaki sly: That’s even *better.*`])); } },
  daoud: { label: 'Be measured', at: [1.75, .7], r: 1.0, async go(v) { await hold(v, 'folded', 1.4); await v.speak(next(v, 'da', [`mimi calm: Stand *straight.* Heels in. No *hair.*
T worry: I can’t take my hair *off.*
daoud proud!: *“Tamra. In.”* …There. Now you’re on the *wall.* You’ll have to come back, and see how you’re getting on.`, `mimi think: *“Tamra. Same as before. Goat: wider.”*`])); } },
  palace: { label: 'Slide', at: [-5.6, 7.2], r: 1.7, stay: 1, any: 0, go: (v, A) => glideAll(v, A) },
  sitti: { label: 'Wipe the goat’s feet', when: A => A.up.length > 0, async go(v) { const g = v.G.goat; g.b.act = 'shake'; await hold(v, 'scrub', 1.8); await v.speak(next(v, 'gs', [`sitti dry: He’s got four.
T worry: I *know* he’s got four.
sitti dry: You’ve done the same one *twice.*`, `sitti sly: There. That’s the cleanest thing that’s come through that door all day.`])); } },
};
const T_ = (v, a) => { v.G.tamra.act = a; };
// somebody on the other side of the plaster
async function tap(v, who, before, yes, no) {
  const { G } = v, A = v.at, S = G.sound; T_(v, 'knock'); await wait(.14); for (let i = 0; i < 3; i++) { S.knock(.8); await wait(.24); } T_(v, 'idle'); if (A.hush) { A.noise = 2; return; } if (A.up.length) await v.speak(before); if (v.at !== A) return; const q = G.folk.list[who].L; await wait(.9); if (v.at !== A) return; if (q.in === who && q.mode !== 'bed') { for (let i = 0; i < 3; i++) { S.knock(.35); await wait(.26); } G.life.tapped = G.life.abs; await wait(.6); if (A.up.length) await v.speak(yes); else await v.speak('T wonder: …Somebody knocked *back.*'); } else if (A.up.length) await v.speak(no);
}
// a shape on the lit screen, made of two hands and a good deal of confidence
function shadow(G, r, k) {
  const P = [[[-.36, .10], [-.24, .20], [-.10, .10], [-.05, .13], [-.08, .27], [-.015, .17], [.015, .17], [.08, .27], [.05, .13], [.10, .10], [.24, .20], [.36, .10], [.22, .05], [.08, -.04], [.02, -.19], [-.02, -.19], [-.08, -.04], [-.22, .05]],
    [[-.36, -.02], [-.29, .10], [-.12, .16], [.08, .14], [.20, .05], [.27, .08], [.27, .23], [.335, .15], [.42, .21], [.35, .02], [.23, -.08], [.16, -.10], [.16, -.24], [.02, -.24], [.02, -.205], [.10, -.20], [.10, -.12], [-.06, -.13], [-.06, -.24], [-.20, -.24], [-.20, -.205], [-.12, -.20], [-.12, -.13], [-.27, -.11]],
    [[-.16, -.26], [-.18, -.06], [-.17, .10], [-.08, .22], [.05, .24], [.13, .17], [.13, .08], [.29, .0], [.145, -.035], [.17, -.07], [.13, -.09], [.15, -.12], [.10, -.17], [.02, -.18], [.07, -.26]]][k];
  const Q = []; P.forEach((p, i) => { const q = P[(i + 1) % P.length]; Q.push(new THREE.Vector2(p[0] * .82 + q[0] * .18, p[1] * .82 + q[1] * .18), new THREE.Vector2(p[0] * .18 + q[0] * .82, p[1] * .18 + q[1] * .82)); });
  const m = new THREE.Mesh(new THREE.ShapeGeometry(new THREE.Shape(Q)), new THREE.MeshBasicMaterial({ color: '#2c1620', transparent: true, opacity: 0, side: THREE.DoubleSide })); m.position.set(1.65, 1.70, .178); r.g.add(m); const o = { gone: 0 }; let a = 0, x = 0;
  until(dt => { x += dt; a = damp(a, o.gone || G.in.at !== r ? 0 : 1, 6, dt); m.material.opacity = .86 * a; if (r.parts.boat) r.parts.boat.scale.x = max(.001, 1 - a * 1.25); m.scale.set(1.12 * (.8 + .2 * a) * (1 + sin(x * 7) * .09 * (k === 0)), 1.12 * (.8 + .2 * a), 1); m.position.y = 1.70 + sin(x * 2.2) * .04; m.position.x = 1.65 + sin(x * .8) * .10; if (o.gone && a < .02) { r.g.remove(m); m.geometry.dispose(); m.material.dispose(); return true; } return false; }); return o;
}
// Seventeen metres of polished floor, and in thirty years nobody has thought of it
async function glideAll(v, A) {
  const { G } = v, { player: P, tamra: T, sound } = G, B = here(v, 'bahir'), L = here(v, 'latif'), live = () => v.at === A && !A.out, say = s => live() && v.speak(s), n = v.slid = (v.slid ?? -1) + 1, Z = 7.45, X0 = -5.9; v.busy = 1; P.frozen = true;
  // off you go: a run, and then nothing at all under your feet but shine
  const run = (who, z, x1, lag = 0) => { const me = who === 'T'; let x = X0, sp = 0, t = -lag, k = 0; return until(dt => { if (!live()) return true; if ((t += dt) < 0) return false; const slid = x > X0 + 2.1; sp = slid ? max(.4, sp - dt * (sp * .32 + .35)) : min(6.6, sp + dt * 9); if (slid && !k) { k = 1; sound.noise('bandpass', 1500, 520, 1.5, .10, .8); } const stop = clamp((x1 - x) / 1.4); x += min(sp, .25 + sp * (slid ? min(1, stop + .15) : 1)) * dt; if (me) { P.pos.x = x; P.pos.z = z; P.yaw = PI / 2; P.vel.set(slid ? 0 : sp * .62, 0, 0); T.act = slid ? 'slide' : 'idle'; } else { const R = who.R; R.x = x; R.z = z; R.yaw = PI / 2; R.pts = null; R.to = { x, y: 0, z, yaw: PI / 2 }; who.p.speed = slid ? 0 : sp * .7; who.p.act = R.act = slid ? 'slide' : 'idle'; } return x >= x1 - .06; }); };
  const cam = (z, who) => { const e = v3(0, 0, 0), l = v3(0, 0, 0), f = G.camera.aspect < 1 ? .66 : 1; let x = X0; G.cam.follows(() => { x += ((who ? who.R.x : P.pos.x) - x) * .16; return e.set(min(f < 1 ? 6.2 : 7.9, x + 3.0 * f), 1.22, z + 3.1 * f); }, () => l.set(x - .1, .98, z - .45), 9, 40); G.cam.shot.home = 1; };      // from in front, looking back, or you’d never see her arms go out
  await v.glide(X0, Z, 2.4, PI / 2); if (!live()) return; T.act = 'idle'; await wait(.15); T.face.set('glad'); cam(Z); if (n) { if (B) { v.put(B, { x: X0, y: 0, z: Z - 1.0, yaw: PI / 2 }, 'idle'); } if (n > 1 && L) v.put(L, { x: X0, y: 0, z: Z - 2.0 + .25, yaw: PI / 2 }, 'idle'); await wait(.3); say(next(v, 'sl', ['bahir glad: Last one to the throne’s a *Sultan!*', 'T glad: *Ready?*', 'bahir happy: *Mind* the carpet!'])); if (B) run(B, Z - 1.0, 4.9, .12); if (n > 1 && L) run(L, Z - 1.75, 4.2, .35); }
  await run('T', Z, 5.6); if (!live()) return; T.act = 'cheer'; await wait(.5); G.cam.back(); T.act = 'idle';
  if (!n) {
    await say(`bahir wonder: …Is that *allowed?*
T glad: It’s your *floor!*
bahir think: …So it *is.*`); if (!live()) return; if (B) { v.send(B, { x: X0, y: 0, z: Z - 1.0, yaw: PI / 2 }, 'idle'); B.R.run = 3.6; const t0 = A.t; await until(() => !live() || !B.R.pts || A.t - t0 > 7); if (!live()) return; cam(Z - 1.0, B); await wait(.4); B.p.face.set('glad'); B.keep = true; run(B, Z - 1.0, 4.4); await wait(.7); sound.say?.(1.3, .8); await say('bahir glad: *WHEEEEEEEE!*'); await until(() => !live() || B.R.x > 4.2); if (!live()) return; B.keep = false; v.noise('bump'); wait(.12).then(() => v.noise('clink')); wait(.3).then(() => v.noise('bump')); G.cam.back(); if (L) { v.send(L, { x: 5.9, y: 0, z: Z - .5, yaw: -PI / 2 }, 'gasp'); await say(`latif shock!: Your *MAJESTY!*
> wait .9
bahir calm: …Latif.
bahir proud: Take your *shoes* off.`); if (live()) L.p.act = L.R.act = 'idle'; } else await say(`bahir glad!: I’ve had this floor for *THIRTY YEARS!*`); }
  } else await say(next(v, 'sm', [n > 1 && L ? 'latif wonder!: …I’ve been *polishing* it. All this time. I never once *asked* it.' : 'bahir happy: The trick’s in the *elbows.*', 'bahir proud: I *won!*\nT dry: You had *longer legs.*\nbahir calm: …I’ve had them all along. Nobody ever *said.*']));
  if (!live()) return; P.frozen = false; v.busy = 0; if (B) v.send(B, { x: P.pos.x > 0 ? P.pos.x - 1.7 : P.pos.x + 1.7, y: 0, z: Z - .6, yaw: 0 }, 'idle'); if (L) v.send(L, v.spot('latif'), 'write');
}
// six at once. You walk up to one and it goes; and by the time you've done the sixth, the first is thinking of lying down
async function six(v, A) {
  const { G } = v, { player: P, sound } = G, r = A.r, live = () => v.at === A && !A.out, q = here(v, 'hanan'), say = s => live() && v.speak(s); r.six = 1; r.slow = .62; if (q) v.send(q, { x: 2.0, y: 0, z: 1.7, yaw: -1.3 }, 'cheer'); v.eyeT = 0; say(`hanan proud: Give them a twist as you go by. *Six.* All up at once. I’ll count.`); let best = 0, t = 0, won = 0, last = 0; const N = ['', '*One!*', '*Two!*', '*Three!*', '*Four!*', '*Five!*'];
  await until(dt => { if (!live()) return true; t += dt; for (const o of r.tops) if (o.v < 3.6 && !P.seated && hypot(P.pos.x - o.x, P.pos.z - o.z) < .42) { if (o.v < .4) { sound.noise('bandpass', 700, 1700, .12, .08, 2); sound.sparkle?.(1, 70 + r.up * 3); } o.v = 5.2; } if (r.up > best && r.up < 6 && t - last > .7) { best = r.up; last = t; if (best > 2) say('hanan glad: ' + N[best]); } if (r.up >= 6) { won = 1; return true; } return t > 40; });
  if (!live()) return; for (const o of r.tops) o.v = won ? 8 : o.v; r.slow = 0; if (won) { sound.sparkle?.(9, 74); G.tamra.act = 'cheer'; await say(`hanan glad!: *SIX!*
T glad: *SIX!!*
karim shock: *SIX?!*
hanan proud: …Right. Nobody saw that. I’m a *teacher.*
> wait .6
hanan sly: …*Seven.*`); G.tamra.act = P.seated ? 'sitTea' : 'idle'; } else await say(`hanan happy: *${['None', 'One', 'Two', 'Three', 'Four', 'Five'][best]}.* That’s very good. *Mine’s* five.`); r.six = 0; if (live() && q) v.send(q, v.spot('host'), 'sitTea');
}
