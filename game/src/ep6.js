// The sixth voyage: through a door in the middle of a desert, to where people's shadows go when people stop using them.
// It's all there, but only in pencil. Whatever's in the shade has been painted, and only that will hold you up. And the light is on a goat.
import * as THREE from 'three';
import { Garden, Shade, UP, B1, B2, B3, WALL, AVE, DIAL, SEA, TREE } from './garden.js';
import { OnPaper } from './onpaper.js';
import { light, glow } from './paint.js';
import { town, away } from './living.js';
import { cardOf } from './season.js';
import { Troupe } from './troupe.js';
import { COL, PITCH } from './folk.js';
import { wait, until, over } from './stage.js';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
const { PI, sin, cos, hypot, max, min, abs, atan2, random, floor, sign } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), U_ = v3();
const T = 'Tamra', N = 'Nobody', Y = 'The boy', K = 'The small one', J = 'Captain Jouri', ST = 'Sitti'; Object.assign(COL, { [Y]: '#b9c2f2', [K]: '#e2b6ea', [J]: '#f2a9b4', [N]: COL[N] || '#c9cbe6' }); Object.assign(PITCH, { [Y]: 1.32, [K]: 1.5, [J]: 1.02, [N]: PITCH[N] || .78 });
let S = null;                                                                  // who's here, and what we've borrowed (see Troupe)
const chat = (...a) => S.chat(...a), each = f => S.each(f), when = (t, f) => S.when(t, f), tall = () => S.tall, thing = o => S.thing(o), near = (p, x, z) => hypot(p.x - x, p.z - z), rnd = (a, b) => a + random() * (b - a), live = me => S && S === me;
const shot = (a, la, b, lb, secs, fov) => { const q = p => [p[0], p[1] + (S.in ? UP : 0), p[2]]; S.G.cam[tall() ? 'tall' : 'cut'](q(a), q(la), q(b || a), q(lb || la), secs, fov); };

// ---------------------------------------------------------------- bringing all that, and putting it away again
function pack() {
  if (!S) return; const { G } = S, { W, player: P, goat, tamra, sound } = G; if (G.extra === S.extra) G.extra = null; G.first = null; G.late = S.late0 || null; G.set = null; S.paper?.off(); P.unride?.(); if (P.ground !== W.ground) { P.place(W.ground, PAN[0] + .2, PAN[1] + 3, 0); goat.place(W.ground, PAN[0] + 1.6, PAN[1] + 3, 0); } S.done(); for (const q of S.all) q.off(); for (const o of S.bits) o.off ? o.off() : o.removeFromParent(); for (const n of S.names) delete G.guests[n];
  tamra.over = null; tamra.lookAt = null; tamra.act = 'idle'; goat.b.act = 'idle'; goat.b.lookAt = null; goat.b.air = 0; goat.b.root.rotation.set(0, 0, 0); goat.b.root.visible = true; goat.follow(); P.frozen = P.seated = false; if (G.life) G.life.sky = true; G.mode = 'walk'; G.townOn = true; G.lampAt = null; G.lampOn = 0; G.dist = 0; G.breeze = 0; G.waves = 0; G.tame = true; G.noStand = false; G.hey = null; G.heyLabel = null; G.eyes = null; W.star.g.visible = false; if (G.bird) G.bird.held = 0; G.cam.roll = 0; sound.near(null); S = null;
}
async function begin(G, h) {
  const { W, stage, player: P, goat } = G, day = (G.save.get().town || {}).day || 0; G.lock(true); if (stage.r > 10) await stage.iris(false, .8); G.mode = 'walk'; G.quiet = true; G.free = true; P.unride?.(); P.seated = P.frozen = false; G.cam.free(); G.noStand = false; G.set = null; G.townOn = true; S = Object.assign(new Troupe(G), { all: [], bits: [], names: [], late0: G.late, hour: h, till: h, rate: .02, day });
  await town(G, min(h, 23.9), day, { still: 1, whole: 1 }); away(G); G.townOn = false; G.life.sky = false; for (const o of G.caravan.line) o.g.visible = false; if (G.bird) G.bird.held = 1;
  S.extra = G.extra = dt => { if (!S.in) clock(dt); S.tick(dt); for (const q of S.all) if (q.w.visible) q.tick(dt, G.camera.position, q.slope?.()); if (G.bird) G.bird.held = 1; };
}
const start = async (G, h, resumed) => { if (S && !resumed) { G.extra = S.extra; for (const o of S.own) if (!G.things.includes(o)) G.things.push(o); return false; } if (S) pack(); await begin(G, h); return true; };
function clock(dt) { const { G } = S; if (S.hour < S.till) S.hour = min(S.till, S.hour + S.rate * dt); G.W.setDay(S.hour % 24, S.tint ?? 1); }
const press = (label, at, r = 2.4, o = {}) => new Promise(ok => { const q = thing({ label, near: at, r, pri: 2, when: () => S.G.player.grounded || S.G.player.ride, go: async () => { S.un(q); if (S.G.player.ride) { S.G.dismount(); await wait(.12); } ok(); }, ...o }); });
// somebody's shadow; and it's them the words come out of
function shade(name, like, o = {}) { const { G } = S, q = new Shade(G, like, o.in || S.g?.g || G.W.scene, { name, ...o }); S.all.push(q); if (!o.dumb) says(name, q); return q; }
function says(name, q) { S.names.push(name); S.G.guests[name] = { b: q.p.b, face: { set: m => { q.mood = m; } }, get talking() { return q.p.talking; }, set talking(v) { q.p.talking = v; }, get act() { return q.act; }, set act(v) { q.act = v; } }; }

// ---------------------------------------------------------------- outside: a boy's shadow, and no boy
export const PAN = [30, -216], GATE = [-4.2, -47.6], RUN = [[-4.2, -47.6], [-1.5, -54], [1, -66], [5, -80], [9.5, -95], [8, -112], [6.5, -128], [9, -143], [16, -158], [22, -172], [27, -190], [29.6, -204], [30.05, -213.8]];
const slope = (G, q) => () => { const L = G.W.land, { x, z } = q.pos, e = .35; return U_.set(L.at(x - e, z) - L.at(x + e, z), 2 * e, L.at(x, z - e) - L.at(x, z + e)).normalize(); };
const onsand = (G, q) => { q.floor = (x, z) => G.W.land.at(x, z) + .035; q.slope = slope(G, q); q.lie = 1; q.sun = 1; return q; }, sunlay = q => { const d = light.sunDir.value; q.away = atan2(-d.x, -d.z); q.long = clamp(.75 / Math.tan(Math.asin(clamp(abs(d.y), .22, .95))), .85, 1.9); };
export function invite(G) {
  let q = null, dead = 0; const at = [GATE[0], G.W.land.at(...GATE), GATE[1]];
  return { at: [at[0], at[1] + .1, at[2]], goal: [at[0], at[1] + .2, at[2]], r: 2.6, y: 3, label: 'Look at the shadow', near: 10,
    tick(dt) { const d = near(G.player.wp, ...GATE), on = !G.in.at && d < 60; if (on && !q && !dead) { q = onsand(G, new Shade(G, 'karim', G.W.scene, { lift: .0016, col: '#2c2a52', name: Y })); q.put(GATE[0], GATE[1], .6, 'idle'); } if (!q) return; q.show(on); if (on) { sunlay(q); q.act = d < 9 ? 'waveBig' : 'idle'; q.tick(dt, G.camera.position, q.slope()); } },
    off() { dead = 1; q?.off(); q = null; }, says: () => [[T, 'Whose *shadow’s* that?', 'wonder'], [T, '…Where’s the *rest* of him?', 'think']],
    hint: [['S think: There’s a shadow by the gate with nobody *on* it.', 'T wonder: Whose *is* it?', 'S calm: I looked *up.* There’s usually somebody *up.*'], ['S worry: It *waved* at me.', 'T think: What did?', 'S worry: The *ground.*'], ['S dry: I’ve counted everybody in town, and everybody’s *shadows.*', 'T happy: And?', 'S dry: There’s one *over.*']] };
}
async function tag(G, resumed) {
  await start(G, 16.7, resumed); const { W, player: P, goat, cam: C, stage, tamra, sound } = G, T_ = tall(), me = S; S.on = []; S.in = 0; S.till = 17.3; S.rate = .008; const q = S.boy = onsand(G, shade(Y, 'karim', { in: W.scene, lift: .0016, col: '#2c2a52' })); q.put(GATE[0], GATE[1], .6, 'idle'); each(() => sunlay(q));
  P.place(W.ground, GATE[0] + .5, GATE[1] + 1.9, PI + .2); goat.place(W.ground, GATE[0] + 2.1, GATE[1] + 2.2, PI + .5); goat.stay('idle', PI + .4); sound.play('town'); P.frozen = true; tamra.act = 'idle'; tamra.lookAt = v3(GATE[0], W.land.at(...GATE), GATE[1] - .6); tamra.face.set('wonder'); G.lock(false);
  const y = W.land.at(...GATE), e = G.cues(), a = [GATE[0] - 2.6, y + 2.5, GATE[1] + 3.6]; e(() => shot(a, [GATE[0] + .1, y + .55, GATE[1] + .2], [a[0] + .4, a[1] + .1, a[2] + .3], [GATE[0] + .1, y + .55, GATE[1] + .1], 12, T_ ? 60 : 46)); await stage.iris(true, 1.0); stage.card(cardOf(6), 3.4, 'tale'); await wait(2.5); if (!live(me)) return;
  tamra.act = 'wave'; await wait(1.0); q.act = 'wave'; await wait(1.1); tamra.act = 'waveBig'; await wait(.35); q.act = 'waveBig'; await wait(1.0); tamra.act = 'hips'; tamra.face.set('think'); q.act = 'hips'; await wait(.8); if (!live(me)) return; await chat([[T, 'Whose *are* you?', 'think', { secs: 1.3 }], .3]);
  // it touches her shadow. That counts
  q.act = 'reach'; q.turn(atan2(P.wp.x - q.pos.x, P.wp.z - q.pos.z)); q.go([P.wp.x - .55, P.wp.z - .55], { v: 3.4 }); await wait(.6); sound.pop(1.6, .16); tamra.face.set('shock'); tamra.act = 'idle'; const said = chat([[Y, '*Tag!*', 'glad', { loud: 1, secs: .9 }], .1, [T, '…*HEY!*', 'cross', { loud: 1, secs: .9 }]]);
  // and off it goes, over whatever there is
  const c = new THREE.CatmullRomCurve3(RUN.map(([x, z]) => v3(x, 0, z)), false, 'centripetal'), L = c.getLength(), at = s => c.getPointAt(clamp(s / L), V); let s = 1.5, v = 0, gone = 0, k = 0, waved = 0, t0 = G.time; q.path = null; P.frozen = false; tamra.lookAt = null; e.end(); goat.follow(); C.yaw = PI; C.pitch = .20; C.snap = 1; sound.play('walk'); G.breeze = .25;
  each(dt => { if (gone) return; const d = hypot(P.wp.x - q.pos.x, P.wp.z - q.pos.z), left = L - s, far = d > 17, want = far ? 0 : clamp(max(P.pace, 2.2) + (6.6 - d) * 1.1, 0, 10.5); v = damp(v, want, far ? 5 : 4, dt); if (v < .15) v = 0; s = min(L, s + v * dt); const p = at(s); if (v) { q.yaw = dampAng(q.yaw, atan2(p.x + sin(G.time * 1.3) * .8 - q.pos.x, p.z - q.pos.z), 9, dt); q.pos.x = p.x + sin(s * .21) * 1.0 * min(1, left / 8); q.pos.z = p.z; } q.fast = v / q.k; q.act = far ? 'waveBig' : 'idle'; if (far) q.turn(atan2(P.wp.x - q.pos.x, P.wp.z - q.pos.z)); else q.turnTo = undefined; if (left < .05) gone = 1; });
  const LINES = [[22, [Y, 'You’re *It!*', 'glad']], [48, [T, 'You haven’t got any *legs!*', 'cross']], [52, [Y, 'I’ve got *two!* They’re just *flat!*', 'happy']], [92, [T, 'Whose shadow *are* you?', 'wonder']], [97, [Y, '*Not telling!*', 'glad']], [138, [Y, 'I’m going *in!*', 'happy']], [142, [T, 'In *where?*', 'think']]]; wait(18).then(() => live(me) && !P.ride && s < L * .5 && !gone && chat([[T, '*Fulful!* He’s *fast!*', 'worry']]));
  await until(() => { if (!live(me)) return true; const l = LINES[k]; if (l && s > l[0] && S.quiet) { k++; chat([[l[1][0], l[1][1], l[1][2], { secs: 1.3 }]]); } return gone; }); if (!live(me)) return; q.fast = undefined;
  // under the door, like a letter
  sound.whoosh(.12); const x0 = q.pos.x, z0 = q.pos.z, w0 = q.w; await over(.42, f => { q.pos.set(lerp(x0, PAN[0] + .1, f), q.pos.y, lerp(z0, PAN[1] + .3, f)); q.slim = 1 - f; }); q.show(false); sound.tok?.(); wait(.5).then(() => live(me) && sound.knock(.4)); await until(() => !live(me) || near(P.wp, PAN[0], PAN[1] + 1.6) < 4.2); if (!live(me)) return; S.hush();
}

// ---------------------------------------------------------------- the door
// the garden: made once, and kept
async function indoors(G) {
  const g = S.g = G.garden ??= await Garden.load(G), { W, player: P, goat } = G; g.list = []; g.dens = []; g.dusk = 0; g.lamp.set(0, 1.35, 5); g.toy.visible = false; g.post.visible = true; g.U.hole.value.z = 0; S.in = 1; G.set = g; G.townOn = false; G.W.star.g.visible = false; G.breeze = 0; G.waves = 0; const { list: L } = g; L.length = 0;
  S.c = { gate: g.cast('gate', 0, 0, 3.2, 3.6, { yaw: 0, far: 17.6 }), hand: g.cast('gnomon', DIAL[0], DIAL[1], 1.75, 3.95, { far: 12.4 }), wall: g.cast('wall', 0, WALL, 52, 5.85, { yaw: 0, far: 4.4 }), trees: g.cyp.map(([x, z, , s]) => g.cast('cypress', x, z, 1.75 * s, 5.6 * s, { far: 15 })) }; S.dens = { step: g.shade(0, 1.35, 1.25), one: g.shade(B1[0], B1[1], 2.2), two: g.shade(B2[0], B2[1], 2.2), three: g.shade(B3[0], B3[1], 2.2) };
  const q = S.paper = new OnPaper(G, g); G.first = q.first; G.eyes = q.eyes; const late = S.late0; G.late = dt => { late?.(dt); W.setDay(12, 1); g.tick(dt); g.lit(P.pos); if (g.beds.rose > 2) { const n = min(4, g.beds.rose / 4); if (random() < .8) G.sound.pat(.018 * n); if (random() < .25) G.sound.pop(1 + random() * .9, .02 * n); } g.beds.rose = g.beds.fell = 0; }; g.turn(); return q;
}
const lampgoat = () => { const { G, g, paper: q } = S; if (q.lamp === 'goat') return; q.lamp = 'goat'; G.sound.tink(.16); G.sound.clink(.08); G.goat.b.squash(4); G.goat.b.face.set('glad'); };
async function door(G, resumed) {
  await start(G, 17.3, resumed); const { W, player: P, goat, cam: C, stage, tamra, sound } = G, T_ = tall(), me = S; S.on = []; S.in = 0; const F = W.outside.P.front, r = F[3], y = 4.68; if (resumed) { P.place(W.ground, PAN[0] + 1.2, PAN[1] + 5, PI); goat.place(W.ground, PAN[0] + 2.4, PAN[1] + 5.4, PI); goat.follow(); C.yaw = PI; C.snap = 1; G.lock(false); await stage.iris(true, .8); } if (S.boy) S.boy.show(false); sound.play('hushed'); G.breeze = .35;
  chat([[T, 'It’s *gone.*', 'wonder', { secs: 1.2 }], .4, [T, '…It went *in.*', 'think', { secs: 1.3 }]]); await press('Knock', v3(F[0], F[1] + .6, F[2]), 1.7, { pri: 4 }); if (!live(me)) return; S.hush(); P.unride?.(); P.frozen = true; await G.visits.glide(PAN[0] + sin(r) * .95, PAN[1] + cos(r) * .95, 2.2, r + PI); P.yaw = r + PI; tamra.act = 'knock'; goat.stay('idle', PI);
  const sx = sin(r), cx = cos(r), at = (d, x, h) => [PAN[0] + sx * d + cx * x, y + h, PAN[1] + cx * d - sx * x], e = G.cues(); e(() => shot(at(3.6, 2.5, 1.7), at(.4, .15, 1.15), at(3.3, 2.3, 1.6), at(.4, .15, 1.15), 14, T_ ? 58 : 42)); for (let i = 0; i < 3; i++) { await wait(.3); sound.knock(.9); } await wait(1.0); if (!live(me)) return; tamra.act = 'idle';
  await chat([[N, '…*Nobody.*', 'calm', { secs: 1.3 }], .2, [T, 'A *shadow* just ran in there.', 'cross', { secs: 1.8 }], .3, [N, '…*Nobody* ran in here.', 'calm', { secs: 1.7 }], [T, 'I *saw* him!', 'cross', { secs: 1.1 }], .9, [N, '…You *saw* him?', 'wonder', { secs: 1.6 }], .2, [T, 'He got me. I’m *It.*', 'dry', { secs: 1.5 }], .8, [N, '…You’d better come *in,* then.', 'calm', { secs: 1.9 }], .2]); if (!live(me)) return;
  // it opens. There's no desert behind it, there's nothing
  const leaf = new THREE.Group(), pap = new THREE.MeshBasicMaterial({ color: '#f4ecdc', side: THREE.DoubleSide }), arch = new THREE.Shape(); { const w = .60, h = 1.72; arch.moveTo(-w, 0); arch.lineTo(-w, h); arch.quadraticCurveTo(-w, 2.22, 0, 2.46); arch.quadraticCurveTo(w, 2.22, w, h); arch.lineTo(w, 0); } const white = new THREE.Mesh(new THREE.ShapeGeometry(arch, 10), pap), hole = new THREE.Group(), gl = glow('#fff3d8', 4.6, 0); hole.position.set(...at(.44, 0, .02)); hole.rotation.y = r; white.scale.x = .001; white.position.x = -.6; gl.position.set(0, 1.2, .25); hole.add(white, gl); W.scene.add(hole); S.bits.push(hole);
  sound.creak(1.5, .20, .8); tamra.face.set('wonder'); await over(1.5, k => { const q = smooth(0, 1, k); white.scale.x = max(.001, q); white.position.x = -.6 + .6 * q; gl.material.opacity = .75 * q; }); await wait(.7); if (!live(me)) return; await chat([[T, '…There isn’t anything *there.*', 'wonder', { secs: 1.8 }], .3, [N, '…*Wipe your feet.*', 'calm', { secs: 1.4 }]]); if (!live(me)) return;
  G.lock(true); shot(at(3.3, 0, 1.45), at(0, 0, 1.40), at(.60, 0, 1.30), at(0, 0, 1.30), 1.9, 40); tamra.act = 'idle'; P.frozen = false; P.auto = null; const p0 = P.pos.clone(); over(1.1, k => { P.pos.set(lerp(p0.x, PAN[0] + sx * .5, k), p0.y, lerp(p0.z, PAN[1] + cx * .5, k)); if (k > .6) tamra.root.visible = false; }); sound.whoosh(.12); await wait(1.85); if (!live(me)) return; hole.removeFromParent(); tamra.root.visible = true;
  await inside(G, 1);
}
// everything's white, and then there's some pencil, and then there's you
async function inside(G, walkin) {
  const { player: P, goat, cam: C, stage, tamra, sound } = G, T_ = tall(), me = S, q = await indoors(G), { g } = S, gt = g.cast('goat', 0, 0, 1.25, 1.12, { on: 0, far: 7 }); if (!live(me)) return; q.may = 0; q.lamp = 'stand'; P.place(g.ground, 0, 1.2, 0, 0); P.frozen = true; q.put(.9, -1.5, 0); goat.b.root.visible = false; const n = S.nob = shade(N, 'anis', { h: 1.62 }); n.put(B1[0], B1[1] - .3, PI, 'idle'); n.look(P.pos); sound.play(null, 1.5); tamra.face.set('wonder'); tamra.act = 'idle';
  shot([-1.4, 3.4, 9.5], [-1.4, 24, 18], [-3.4, 2.6, 7.6], [.2, .9, 1.6], 4.4, T_ ? 62 : 50); G.lock(true); if (stage.r < 90) await stage.iris(true, .6); await wait(4.0); if (!live(me)) return; sound.play('small', 3); G.lock(false); const e = G.cues(); e(() => shot([2.5, 1.7, 4.6], [.05, .95, 1.1], [2.3, 1.6, 4.4], [.05, .95, 1.1], 12, T_ ? 56 : 40));
  await chat([[T, '…It’s not *finished.*', 'wonder', { secs: 1.5 }], .3, [N, '…It’s *finished.* It’s only in *pencil.*', 'calm', { secs: 2.2 }], .2]); if (!live(me)) return;
  // his shadow comes in behind him, and there's a goat's worth of garden in it
  goat.b.root.visible = true; q.weigh = 1; q.put(.25, .6, 0); e(() => shot([4.6, 2.3, 3.6], [.0, .55, 1.7], [4.3, 2.2, 3.5], [.0, .55, 1.6], 16, T_ ? 66 : 48)); const gtick = each(() => { gt.x = goat.pos.x; gt.z = goat.pos.z; }); gt.on = 1; sound.hoof(.1); await q.send([.85, 3.15], 2.2); if (!live(me)) return; tamra.lookAt = v3(0, UP + .1, 1.0); await wait(.5); chat([[T, '*Oh!*', 'wonder', { secs: .9 }]]); await wait(.9); q.face = PI; await wait(.8); q.act = 'sniff'; await wait(1.0); if (!live(me)) return; q.act = 'eat'; goat.b.chew = 2.4; const h0 = gt.h, w0 = gt.w; sound.chew?.(); await over(1.9, k => { gt.h = h0 * (1 - k * .97); gt.w = w0 * (1 - .75 * k); if (random() < .12) sound.pat(.06); }); gt.on = 0; gtick(); g.drop(gt); sound.pop(.7, .2); goat.b.squash(6); q.act = 'idle'; await wait(.35); q.weigh = 0; sound.whistle(); goat.b.face.set('shock'); await wait(.6); if (!live(me)) return;
  await chat([[T, '…He’s eaten his *shadow.*', 'shock', { secs: 1.7 }], .2, [N, '…Can you *do* that?', 'wonder', { secs: 1.4 }], [T, '*He* can.', 'dry', { secs: 1.0 }], .2, [N, '…Then he won’t weigh *anything.*', 'think', { secs: 1.8 }], .2]); if (!live(me)) return; goat.b.face.set('proud' in (goat.b.face.M || {}) ? 'proud' : 'glad'); q.face = undefined; q.act = null; tamra.lookAt = null;
  // and out she goes into it. There's no floor
  e.end(); P.frozen = false; C.yaw = 0; C.pitch = .30; C.snap = 1; q.loose = 1; q.onrip = () => { q.loose = 0; }; await until(() => !live(me) || q.falls > 0); if (!live(me)) return; q.onrip = null; await until(() => !live(me) || !q.falling); await wait(1.2); if (!live(me)) return;
  await chat([[T, 'There’s no *FLOOR!*', 'shock', { loud: 1, secs: 1.2 }], .2, [N, '…Not in the *light* there isn’t. Nobody’s *coloured it in.*', 'calm', { secs: 2.6 }], .2, [T, 'Then how do *you* get about?', 'cross', { secs: 1.5 }], .2, [N, '…In the *shade.* The same as anybody.', 'calm', { secs: 2.2 }], .5, [T, '…*Fulful!* Get the *lamp!*', 'glad', { secs: 1.5 }]]); if (!live(me)) return;
  await steer(G);
}
// The first time it's him you're steering
async function steer(G) {
  const { player: P, goat, tamra, sound } = G, me = S, { g, paper: q } = S; q.may = 1; G.heyCall = 1; q.aim = p => p.copy(q.lamp === 'goat' ? V.set(0, 0, 3) : g.lamp).setY(0); q.mid = .5; const off = when(() => q.who === 'goat', () => { G.heyCall = 0; });
  wait(7).then(() => live(me) && !q.swaps && chat([[N, '…Does he do as he’s *told?*', 'think', { secs: 1.5 }], [T, '*No.* You have to *steer.*', 'dry', { secs: 1.7 }]])); await until(() => !live(me) || near(goat.pos, 0, 5) < 1.25); if (!live(me)) return; lampgoat(); chat([.3, [T, 'He’s got it!', 'glad', { secs: 1.0 }], .5, [T, 'It *moves!*', 'wonder', { secs: 1.2 }]]);
  let told = 0; wait(9).then(() => live(me) && !told && chat([[T, 'Go round the *back!* Behind the *door!*', 'worry', { secs: 1.8 }]])); const path = () => [3, 6, 9, 12, 15].every(z => g.dark(0, z) > .5) && q.lamp === 'goat'; await until(() => !live(me) || path()); if (!live(me)) return; told = 1; sound.sparkle(6, 72); await chat([[T, '*There!* Stay *there!* Don’t *move!*', 'glad', { secs: 1.7 }]]); if (!live(me)) return; q.aim = null; q.mid = undefined; if (q.who === 'goat') { G.heyCall = 1; wait(5).then(() => live(me) && q.who === 'goat' && chat([[T, '*My* go!', 'happy', { secs: 1.0 }]])); when(() => q.who === 'her', () => { G.heyCall = 0; }); }
  sound.play('isle', 2); const flowers = when(() => P.pos.z > 5, () => chat([[T, 'They’re *getting up!*', 'glad', { secs: 1.4 }], .6, [N, '…They like *company.*', 'happy', { secs: 1.5 }]])); await until(() => !live(me) || near(P.pos, ...B1) < 1.9 && P.grounded); flowers(); off(); if (!live(me)) return; S.hush(); G.heyCall = 0;
}
export const parts = [tag, door];
