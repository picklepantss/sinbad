// What there is to do outside the walls. One thing in each place, and none of them is any use: slide down it, sit on top
// of it, shout into it, knock on it, steer it. Nobody explains any of it afterwards.
import * as THREE from 'three';
import { light, dunes } from './paint.js';
import { wait, until, over } from './stage.js';
import { damp, dampAng, clamp, smooth } from './body.js';
import { FOOT, HOOF, SLED } from './outside.js';
const { sin, cos, PI, hypot, atan2, abs, min, max, random, floor } = Math, v3 = (x, y, z) => new THREE.Vector3(x, y, z), V = v3(0, 0, 0), N = v3(0, 0, 0), TAU = PI * 2, T = 'Tamra';
const near = (a, b) => { a = (a - b) % TAU; return a > PI ? a - TAU : a < -PI ? a + TAU : a; };
const WELL = 'The well', DOOR = 'Nobody';
const TUT = [['*Tamra!* That’s for *looking* at!', 'shock', '…I’m *looking.*', 'dry'], ['People wash their *hands* in that.', 'dry', 'I’m washing my *feet.*', 'happy'], ['…Is it *cold?*', 'happy', '*Come and see!*', 'glad']];
// it says what you say, and then it says what it thinks
const ECHO = [
  [[T, '*Hello!*', 'glad'], [WELL, '…hello.'], [T, '*Tamra!*', 'glad'], [WELL, '…*Which* Tamra?'], [T, '…', 'shock']],
  [[T, '…Who’s *there?*', 'worry'], [WELL, '…Who’s *where?*'], [T, 'Up *here!*', 'happy'], [WELL, '…This *is* up here.'], [T, '…', 'think']],
  [[T, 'Are you my *echo?*', 'think'], [WELL, '…Are you *mine?*']],
  [[T, 'What’s it like down there?', 'happy'], [WELL, '…Damp. *You?*'], [T, '…Sandy.', 'dry'], [WELL, '…*Oh,* nice.']],
  [[T, 'Do you want anything?', 'happy'], [WELL, '…Do you have a *bucket?*'], [T, 'It’s on *your* rope.', 'think'], [WELL, '…So it *is.*']],
  [[T, '*Hello!*', 'glad'], [WELL, '…You *said* that.']],
];
const LATE = [[T, 'Goodnight, well.', 'sleepy'], [WELL, '…Goodnight, *Tamra.*'], [WELL, '…The *other* one.']];
// a door in the middle of a desert, and what is on the far side of it, which is more desert
const KNOCK = [
  [[DOOR, '…Nobody.'], [T, 'Nobody *what?*', 'think'], [DOOR, '…Nobody *home.*']],
  [[T, 'Then who’s *talking?*', 'cross'], [DOOR, '…I’m *out.*']],
  [[T, 'When will you be *back?*', 'think'], [DOOR, '…When you’ve *gone.*']],
  [[DOOR, '…We don’t *want* any.'], [T, 'I haven’t *got* any.', 'dry'], [DOOR, '…*Good.*']],
  [[DOOR, '…Is it the goat again?'], [T, 'He’s with *me.*', 'proud'], [DOOR, '…That’s what the *last* one said.']],
  [[DOOR, '…'], [T, 'I can hear you *breathing.*', 'sly'], [DOOR, '…That’s the *wind.*']],
];
const BEHIND = [[[DOOR, '…Wrong *side.*']], [[DOOR, '…*Other* side.'], [T, 'It’s the *same door!*', 'cross'], [DOOR, '…Is it.']], [[DOOR, '…I can do this all *day.*']]];
const KNOCKLATE = [[DOOR, '…Do you know what *time* it is?'], [T, 'No.', 'worry'], [DOOR, '…No, nor do *I.* …Is it *late?*'], [T, '…Quite.', 'sleepy'], [DOOR, '…Then *goodnight.*']];
// somebody else's roof, and whoever is underneath it, who can count feet
const BELOW = 'Downstairs', ROOF = [
  [[BELOW, '…Is that *you,* Mahmoud?'], [T, '…No?', 'worry'], [BELOW, '…*Oh,* good. Then there’s *tea.*']],
  [[BELOW, '…That’s *six* feet.'], [T, 'Only two of them are *mine.*', 'happy'], [BELOW, '…Does he take *sugar?*'], [T, 'He takes the *cup.*', 'dry']],
  [[T, 'Who’s *Mahmoud?*', 'think'], [BELOW, '…My *husband.* He’s been on his way up since *Tuesday.*']],
], RAIN = [[BELOW, '…Is that *rain?*'], [T, 'It’s *Tamra.*', 'calm'], [BELOW, '…Ah, well. *Nearly.*']];
const DOWN = [['…*Again.*', 'glad'], ['There’s sand in my *everything.*', 'happy'], ['He did that whole thing *backwards.*', 'wonder'], ['One more. …*Two* more.', 'happy'], ['I *won.*', 'proud'], ['My feet are full of *dune.*', 'dry'], ['…Up is a lot *longer.*', 'dry']];
const SHIP = [[2.6, '…*Oh.*', 'wonder'], [6.4, '*Fulful.* Are you *seeing* this?', 'shock'], [10.5, '*Mind the hill!*', 'glad']];
const TOP = { day: ['That’s the whole *town.* …I could put it in my *pocket.*', 'happy'], sun: ['…*Tssssss.*', 'calm', 'That’s the sun going *in.*', 'happy'], night: ['One, two, three, four… *Fulful,* you’re not *counting.*', 'sleepy'], dawn: ['…It does this *every day.* And nobody *told* me.', 'wonder'] };
export class Wander {
  constructor(G) {
    this.G = G; this.L = G.W.land; const O = this.O = G.W.outside, P = this.P = O.P, W = G.W; this.t = 0; this.n = {}; this.sA = this.sB = 0; this.on = null; this.gs = null; this.pushed = new Set(); this.dates = [];
    const free = () => !this.on && G.street.free() && !G.player.seated && !G.player.sled && !G.player.ride, at = (n, dy = 0) => v3(P[n][0], P[n][1] + dy, P[n][2]), add = o => { o.stay = 1; o.when ??= free; return G.thing(o); };      /* not copied: some of them change their minds */
   
    G.player.onSled = (why, s) => this.slid(why, s);
    add({ label: 'Slide', get pri() { return G.trays?.here ? .9 : -.4; }, r: 3, near: () => G.player.wp, when: () => !this.on && G.street.free() && !G.player.seated && !G.player.sled && !G.trays?.two && (this.dir = G.player.steep(G.player.pace > .6 ? G.player.yaw : G.cam.yaw)) !== null, go: () => { const b = G.trays?.brink(this.dir); if (b) b.then(ok => { if (ok) { this.dir = .05; this.slide(); } }); else this.slide(); } });
    this.well = v3(-62, P.well[1], -37); add({ label: 'Call down the well', near: this.well, r: 3.1, y: 2, go: () => this.call() });
    this.door = v3(...P.pan); const side = () => { const q = G.player.wp, r = P.front[3]; return (q.x - P.pan[0]) * sin(r) + (q.z - P.pan[2]) * cos(r) > 0 ? 1 : 0; }; this.side = side; const me = this; add({ get label() { return me.peep && side() ? 'Look through the keyhole' : 'Knock'; }, near: () => side() ? V.fromArray(P.front) : V.fromArray(P.back), r: 1.5, y: 2, go: () => this.peep && side() ? this.look() : this.knock() });
    add({ get label() { return me.on === 'sail' ? 'Let go' : 'Take the tiller'; }, near: at('tiller'), get r() { return me.on === 'sail' ? 9 : 2.5; }, get pri() { return me.on === 'sail' ? 6 : .5; }, y: 4, when: () => O.gone ? false : this.on === 'sail' ? this.sailT > 1.6 && this.sailT < this.sailE : free(), go: () => this.on === 'sail' ? (this.sailE = this.sailT) : this.sail() });
    add({ label: 'Call out', near: at('camp'), r: 6.5, y: 2, pri: -1, when: () => free() && !this.called, go: () => this.camp() });
    { const s = G.W.T.sheets; add({ label: 'Climb up', near: v3(s[0], s[1], s[2]), r: 2.2, y: 2.2, when: () => free() && !G.visits.busy && !G.visits.at, go: () => this.sheets() }); }
    add({ label: 'Shake the palm', near: () => { const q = this.palm(); return q ? V.set(q.x, q.y, q.z) : V.set(0, -99, 0); }, r: 1.5, y: 2, when: () => free() && !this.shaking && !!this.palm(), go: () => this.shake(this.palm()) });
  }
  // you're in the fountain. If somebody grown up is looking, they have something to say about it
  tut() {
    const { G } = this, L = G.folk.list, P = G.player.wp; if (!G.street.free()) return false; let b = null, bd = 11; for (const n in L) { const q = L[n]; if (n === 'camel' || q.hidden || !q.L || q.L.in || q.talk || q.asleep || q.L.held || q.p.h < 1.3 || abs(q.y - P.y) > 1.6) continue; const d = hypot(q.x - P.x, q.z - P.z); if (d < bd) { bd = d; b = q; } }
    if (!b) return false; const [a, m, r, k] = this.next('tut', TUT); G.street.run({ id: 'tut', src: `${b.n} ${m}: ${a}\nT ${k}: ${r}`, who: [] }, b, { over: 1, pass: 1 }); return true;
  }
  // ---------------------------------------------------------------- what the sand remembers
  soft(x, y, z) { if (hypot(x - this.P.pan[0], z - this.P.pan[2]) < 27) return null; const h = this.L.at(x, z); return abs(h - y) < .16 && h > .10 && this.L.trodden(x, z) < .45 ? h : null; }
  mark(p, yaw, f, o, w, l, k) { const sx = sin(yaw), cz = cos(yaw), x = p.x + sx * f + cz * o, z = p.z + cz * f - sx * o, h = this.soft(x, p.y, z); if (h !== null) this.O.prints.put(this.L, x, z, yaw + (random() - .5) * .16, w, l, k, h); }
  hoofs(p, yaw, s) { const o = s & 1 ? -.11 : .11; this.mark(p, yaw, .32, o, .13, .14, HOOF); this.mark(p, yaw, -.28, -o, .13, .14, HOOF); }
  prints() {
    const { G } = this, { player: P, goat } = G; if (P.ground !== G.W.ground || G.mode !== 'walk') return; const b = P.ride ? goat.b : G.tamra, s = floor(b.phase / PI); if (s !== this.sA) { this.sA = s; if (P.grounded && !P.swim && !P.sled && b.speed > .3) P.ride ? this.hoofs(P.pos, P.yaw, s) : this.mark(P.pos, P.yaw, .14, s & 1 ? -.085 : .085, .14, .27, FOOT); }
    if (!P.ride && goat.ground === G.W.ground && goat.b.root.visible && ['follow', 'come', 'rush', 'walk', 'dash'].includes(goat.mode)) { const s = floor(goat.b.phase / PI); if (s !== this.sB) { this.sB = s; if (goat.b.speed > .3 && !goat.b.air) this.hoofs(goat.pos, goat.yaw, s); } }
  }
  get sand() { const h = this.G.W.hour; return h > 2 ? '#7288ae' : h > 1 ? '#e0a878' : '#efd2a0'; }
  tick(dt) {
    const { G } = this, { player: P, sound, W } = G; this.t += dt; if (G.in.at) return; this.prints(); this.sledding(dt); this.sledgoat(dt); this.lost(dt); this.falling(dt);
    // wading about in the spring
    { const q = this.P.pool, w = this.O.water_.uniforms.stir.value, d = hypot(P.wp.x - q[0], (P.wp.z - q[2]) * 1.24), inn = d < 9 && P.wp.y < q[1] - .06; w.x = damp(w.x, P.wp.x, 9, dt); w.y = damp(w.y, P.wp.z, 9, dt); w.z = damp(w.z, inn ? min(1, .25 + P.pace * .4) : 0, 3, dt); const st = !inn && !P.swim && P.ground === W.ground ? W.wade(P.wp) : null, on = inn || !!st, lv = inn ? q[1] : st?.y; P.wading = on; P.sog = on ? 7 : max(0, (P.sog || 0) - dt);
      if (on && !this.wet) { sound.splash(st ? .11 : .08); if (st) W.puff(V.set(P.wp.x, lv + .02, P.wp.z), { n: 6, size: .26, up: 1.7, d: .5, k: .7, spread: .5, col: '#dff2ee' }); if (this.t - (this.wetT || -99) > 70 && !G.chatting) { this.wetT = this.t; if (!st || !this.tut()) this.say('*Cold!* Cold, cold, cold, cold.', 'shock', .5); } }
      if (on && P.pace > .8 && (this.wadeT = (this.wadeT || 0) - dt) < 0) { this.wadeT = .34; sound.splash(.03); W.puff(V.set(P.wp.x, lv + .02, P.wp.z), { n: 2, size: .22, up: .9, d: .4, k: .6, spread: .4, col: '#dff2ee' }); } this.wet = on; }
    // two slippers outside a door. They belong to somebody
    if (hypot(P.wp.x - this.door.x, P.wp.z - this.door.z) < 80) { if (!this.slippers) this.slippers = [0, 1].map(i => { const s = this.P['slip' + i]; return G.appetite.put({ n: 'slipper', at: [s[0], s[1] - .02, s[2]], yaw: s[3] + PI, r: 1.7, size: .56, crumb: '#b5422e', name: i ? 'the slipper' : 'the slipper', then: () => { this.shoes = (this.shoes || 0) + 1; wait(.9).then(() => this.line(DOOR, this.shoes > 1 ? '…I only *had* two.' : '…Was that my *slipper?*')); } }); }); } else if (this.slippers) { this.slippers.forEach(o => G.appetite.drop(o)); this.slippers = null; this.shoes = 0; }
    // by night the fire is the only light for miles, and it can't keep still
    { const q = this.P.fire, d = hypot(P.wp.x - q[0], P.wp.z - q[2]), k = smooth(26, 11, d) * smooth(.25, .75, light.night.value); if (k > .01 && (!G.lampAt || this.lit)) { G.lampAt = (this.fireAt ??= v3(q[0], q[1] + 1.0, q[2])); G.lampOn = k * (.98 + .07 * sin(this.t * 9.1) * sin(this.t * 6.3) + .05 * sin(this.t * 14.7)); light.spotK.value = 0; this.lit = 1; } else if (this.lit) { this.lit = 0; G.lampAt = null; G.lampOn = 0; light.spotK.value = 1; } }
    // somebody has been getting out
    { const s = W.T.sheets; if (!this.n.saw && P.wp.z < s[2] - 1 && hypot(P.wp.x - s[0], P.wp.z - s[2]) < 13 && G.street.free() && !G.chatting) { this.n.saw = 1; this.say('…Are those *sheets?*', 'wonder', .3).then(() => this.say('Somebody’s been getting *out.*', 'sly', .5)); } }
    // whoever lives here has been expecting somebody small
    if (hypot(P.wp.x - this.P.camp[0], P.wp.z - this.P.camp[2]) > 70) { this.O.fourth.visible = !!G.save.get().town?.camp; this.called = 0; }
  }
  // ---------------------------------------------------------------- saying things out here
  say(text, mood, after = 0) { const { G } = this; return wait(after).then(() => G.bird?.yield()).then(() => G.scripted || G.chatting || G.in.at ? null : G.say(T, text, mood)); }
  line(who, text, mood) { return this.G.say(who, text, mood, { aside: 0, vol: who === T ? 1 : .7 }); }
  // a conversation with something that isn't there. Walk off and it stops, and then it calls after you
  async talk(L, p, r, bye) { const { G } = this; for (const [who, text, mood] of L) { if (hypot(G.player.wp.x - p.x, G.player.wp.z - p.z) > r || G.in.at) { if (bye) { await wait(1.0); if (!G.in.at && !G.scripted) await this.line(bye[0], bye[1]); } return false; } if (who === T) G.tamra.face.set(mood || 'calm'); if (await this.line(who, text, mood) === 'cut') return false; await wait(who === T ? .55 : .25); } return true; }
  // she stays where she is until you push the stick
  pose(act, look) { const { G } = this, a = G.tamra; a.act = act; a.lookAt = look || null; const P = G.player; let on = 1; until(() => { if (!on || P.pace > .5 || a.act !== act) { if (a.act === act) a.act = 'idle'; a.lookAt = null; return true; } return false; }); return () => { on = 0; }; }
  next(k, L) { const i = this.n[k] || 0; this.n[k] = i + 1; return L[i % L.length]; }
  // ---------------------------------------------------------------- the well
  async call() {
    const { G, well } = this, P = G.player, h = G.life.h; if (this.on) return; this.on = 'well'; const a = atan2(P.pos.x - well.x, P.pos.z - well.z), x = well.x + sin(a) * 1.42, z = well.z + cos(a) * 1.42; P.frozen = true; await G.visits.glide(x, z, 2, a + PI); P.vel.set(0, 0, 0); P.yaw = a + PI; P.frozen = false; const up = this.pose('lean', v3(well.x, well.y - 1, well.z)); this.on = 'well'; const late = (h > 20.6 || h < 4.4) && !this.n.late; if (late) this.n.late = 1; await this.talk(late ? LATE : this.next('well', ECHO), well, 4.6, [WELL, '…*Hello?*']); up(); G.tamra.face.set('calm'); this.on = null;
  }
  // ---------------------------------------------------------------- the door
  async knock() {
    const { G, P: Q } = this, P = G.player, f = this.side(), m = f ? Q.front : Q.back, h = G.life.h; if (this.on) return; this.on = 'door'; P.frozen = true; const c = v3(Q.pan[0] + sin(m[3]) * .92, 0, Q.pan[2] + cos(m[3]) * .92); await G.visits.glide(c.x, c.z, 2.2, m[3] + PI); P.vel.set(0, 0, 0); P.yaw = m[3] + PI; P.frozen = false; const up = this.pose('knock'); for (let i = 0; i < 3; i++) { await wait(.30); G.sound.knock(.9); } await wait(1.0); up(); const p = this.door, late = f && (h > 21 || h < 4.6) && !this.n.klate; if (late) this.n.klate = 1;
    await this.talk(late ? KNOCKLATE : f ? this.next('knock', KNOCK) : this.next('behind', BEHIND), p, 7); G.tamra.face.set('calm'); if (f && this.n.knock % 3 === 0) this.peep = 1; this.on = null;
  }
  // you shouldn't, really
  async look() {
    const { G, P: Q } = this, P = G.player, m = Q.front, k = Q.keyhole; if (this.on) return; this.on = 'door'; this.peep = 0; P.frozen = true; const r = m[3]; await G.visits.glide(Q.pan[0] + sin(r) * .84 + cos(r) * .10, Q.pan[2] + cos(r) * .84 - sin(r) * .10, 2, r + PI); P.vel.set(0, 0, 0); P.yaw = r + PI; const e = this.eye ??= new Peep(), g = e.mesh; g.position.set(k[0] + sin(r) * .10, k[1], k[2] + cos(r) * .10); g.rotation.y = r; this.O.g.add(g); g.visible = true; e.set(0, 0); const at = (d, x = 0, y = 0) => v3(k[0] + sin(r) * d + cos(r) * x, k[1] + y, k[2] + cos(r) * d - sin(r) * x), tall = G.camera.aspect < 1; G.lock(true); G.tamra.root.visible = false; const goat = G.goat.b.root.visible; G.goat.b.root.visible = false; G.cam[tall ? 'tall' : 'cut'](at(1.1, .02, .05), at(0), at(.40, .004, .008), at(0), 1.5, 30);
    await wait(2.4); await over(.35, q => e.set(q, 0)); G.sound.step(1); await wait(.55); await over(.22, q => e.set(1, q)); await wait(.5); await over(.12, q => e.set(1, 1, q)); await wait(.5); await over(.14, q => e.set(1, 1, 1 - 2 * q)); await wait(.55); await over(.10, q => e.set(1, 1, -1 + q)); await over(.08, q => e.set(1, 1 - q)); await over(.09, q => e.set(1, q)); await wait(.25); await this.line(DOOR, '…Do you *mind?*'); G.cam.back(); g.visible = false; G.tamra.root.visible = true; G.goat.b.root.visible = goat; G.lock(false); P.frozen = false; G.tamra.face.set('shock'); G.tamra.act = 'gasp'; await over(.4, q => { P.pos.x += sin(r) * .025; P.pos.z += cos(r) * .025; }); await this.line(T, '*Sorry!*', 'shock'); if (G.tamra.act === 'gasp') G.tamra.act = 'idle'; G.tamra.face.set('calm'); this.on = null;
  }
  // ---------------------------------------------------------------- the back of the palace
  // five of the Sultan's best sheets, tied together, and a window left open. The door is round the front; this is better
  async sheets() {
    const { G } = this, { player: P, tamra: a, goat, sound, cam: C, visits: V, life } = G, m = G.W.T.sheets, x = m[0], y0 = m[1]; if (this.on || V.busy) return; this.on = 'sheets'; V.busy = 1; V.endCall(); P.frozen = true; let r = null, err = null; G.in.get('palace').then(q => { r = q; }, e => { err = e; });
    if (goat.mode !== 'off') goat.stay('idle', atan2(x - goat.pos.x, m[2] - goat.pos.z)); await V.glide(x, m[2] + .12, 2.2, 0); P.vel.set(0, 0, 0); P.yaw = 0; const first = !this.n.sheets; this.n.sheets = 1; a.act = 'shimmy'; a.steer = 0; a.lookAt = null; goat.b.lookAt = a.root.position;
    C.cut([x + 4.4, y0 + 1.3, m[2] - 6.2], [x, y0 + 1.7, m[2] + .4], [x + 2.6, y0 + 3.4, m[2] - 5.6], [x, y0 + 4.5, m[2] + 1], 6.4, 46); sound.rope(.05); let k = -1; if (first) { wait(1.1).then(() => this.line(T, '…*Silk.* They’re all *silk.*', 'wonder')); wait(4.3).then(() => { this.line(T, 'You stay *there.*', 'happy'); wait(.9).then(() => sound.bleat(.07)); }); }
    await over(5.6, q => { const n = q * 6, i = min(5, floor(n)), f = smooth(.12, .88, n - i), h = (i + f) / 6; a.steer = (i + f) * PI + PI / 2; if (i !== k) { k = i; sound.rope(.035); sound.step(1); } P.pos.set(x - .1 * h + .05 * sin(q * 9), y0 + .15 + 3.75 * h, m[2] + .12 + 1.02 * h); P.yaw = 0; });
    a.act = 'reach'; sound.whoosh(.05); await over(.55, q => { P.pos.set(x - .1, y0 + 3.9 + 1.05 * smooth(0, .7, q), m[2] + 1.14 + .55 * smooth(.4, 1, q)); }); await G.stage.iris(false, .35); await until(() => r || err); a.act = 'idle'; a.steer = 0; goat.b.lookAt = null; this.on = null;
    if (err) { V.busy = 0; C.back(); P.place(G.W.ground, x, m[2] - .4, PI, y0 + .1); P.frozen = false; await G.stage.iris(true, .4); return G.say(T, 'It’s *shut.*', 'think'); }
    V.sill = [-4.75, 1.7];      /* down over the chairs */
    V.begin(r, 'palace', life.doors.palace, 'sneak'); G.stage.iris(true, .4);
  }
  // ---------------------------------------------------------------- the camp
  async camp() {
    const { G } = this, P = G.player, first = !G.save.get().town?.camp, L = first || !this.O.fourth.visible ? [[T, '…*Hello?*', 'happy'], [T, '…Your kettle’s *boiling!*', 'worry']] : [[T, '…*Hello?*', 'happy'], [T, '…There’s a *fourth* one.', 'wonder'], [T, '…It’s *little.*', 'calm']]; if (this.on) return; this.on = 'camp'; this.called = 1; const up = this.pose('waveBig'); wait(1.6).then(up); await this.talk(L, v3(...this.P.camp), 9); G.tamra.face.set('calm'); this.on = null;
  }
  // you sat down by their fire. That's what it's for
  async tea(me) {
    const { G } = this, live = () => G.street.sat === me, s = G.save.get().town || {}, again = this.O.fourth.visible; await wait(2.2); if (!live()) return; G.visits.noise('pour'); await wait(1.5); if (!live()) return; me.tea = 1; G.life.cup(G.tamra, true); G.tamra.act = 'sitTea'; G.visits.noise('clink'); await wait(1.6); if (!live()) return; G.save.set({ town: { ...G.save.get().town, camp: 1 } }); if (again) { await this.say('It’s exactly my *size.*', 'happy'); return; } await this.say('…Still *hot.*', 'wonder'); await wait(.4); if (!live()) return; await this.say('They were here a *minute* ago.', 'think'); await wait(.8); if (!live()) return; for (let i = 0; i < 7; i++) { G.sound.jingle(.030 - i * .003); await wait(.33); } if (live()) G.tamra.face.set('glad');
  }
  // the stairs are on the outside, so nobody can say you came through the house
  async roof(me) {
    const { G } = this, live = () => G.street.sat === me, h = G.life.h, dark = (h > 20.4 || h < 4.6) && !this.n.rain, n = this.n.roof || 0; await wait(1.9); if (!live()) return; const L = dark ? RAIN : n === 1 && G.goat.mode === 'off' ? ROOF[2] : ROOF[n]; if (L && !G.chatting) { if (dark) this.n.rain = 1; else this.n.roof = n + 1; await this.talk(L, G.player.wp.clone(), 3); if (!live()) return; await wait(.5); } if (!live()) return; G.visits.noise('clink'); me.tea = 1; G.life.cup(G.tamra, true); G.tamra.act = 'sitTea'; G.tamra.face.set('happy');
  }
  // ---------------------------------------------------------------- the ship
  async sail() {
    const { G, O } = this, { player: P, tamra: a, goat, sound, cam: C, W } = G; if (this.on) return; this.on = 'sail'; this.sailT = 0; this.sailE = 14.5; const m = this.P.tiller, yaw = this.P.ship[3], ship = O.ship; P.frozen = true; { const p0 = P.pos.clone(), w0 = P.yaw, d = hypot(m[0] - p0.x, m[2] - p0.z); a.act = 'hop'; await over(max(.45, d / 3.2), q => { const e = smooth(0, 1, q); P.pos.set(p0.x + (m[0] - p0.x) * e, p0.y + (m[1] - p0.y) * smooth(0, .7, q) + .34 * sin(q * PI) * min(1, d), p0.z + (m[2] - p0.z) * e); P.yaw = dampAng(P.yaw, yaw, 9, 1 / 40); }); } P.vel.set(0, 0, 0); P.yaw = yaw; ship.updateMatrixWorld(true); const own = ship.worldToLocal(P.pos.clone()), fx = sin(yaw), fz = cos(yaw), S0 = ship.position.clone(), at = (r, u, f) => v3(S0.x + fz * r + fx * f, S0.y + u, S0.z - fx * r + fz * f); a.act = 'helm'; a.lookAt = null; sound.step(1); sound.rope(.05);
    // he was on lookout before you'd found the steps
    const bow = this.P.bow, own2 = ship.worldToLocal(v3(bow[0], bow[1], bow[2])), aboard = goat.mode !== 'off'; if (aboard) { goat.stay('idle', yaw); goat.mode = 'show'; goat.b.act = 'idle'; goat.b.speed = 0; goat.b.air = 0; goat.b.lookAt = null; goat.b.root.visible = true; } const tall = G.camera.aspect < 1, eye = at(tall ? .9 : 1.9, tall ? 4.9 : 4.1, tall ? -12.4 : -11.2), to = at(0, 1.7, 3), E = v3(0, 0, 0), L = v3(0, 0, 0); C.follows(() => E.copy(eye).setY(eye.y + .16 * sin(this.t * .7)), () => L.copy(to).setY(to.y + .10 * sin(this.t * .7 + .6)), 20, 50);
    let said = 0, creak = .6, k = 0, st = 0; const seen = this.n.sail || 0, d = dunes; d.at.value.set(ship.position.x, ship.position.z, sin(yaw), cos(yaw)); d.ph.value = 0; sound.whoosh(.10);
    await until(dt => {
      this.sailT += dt; const t = this.sailT, on = t < this.sailE; k = damp(k, on ? 1 : 0, on ? 1.0 : 1.5, dt); st = damp(st, on ? clamp(G.input.mx) * 1 : 0, 2.4, dt); if (abs(G.input.mx) < .01 && !on) st = damp(st, 0, 3, dt); a.steer = st; O.sailing = k; O.lean = st; d.roll.value = k; d.ph.value += dt * (.30 + .60 * k); const h = yaw - st * .42; d.at.value.z = damp(d.at.value.z, sin(h), 2, dt); d.at.value.w = damp(d.at.value.w, cos(h), 2, dt); light.wind.value = 1 + 1.7 * k; G.waves = .10 * k; G.breeze = .9 * k;
      ship.updateMatrixWorld(true); P.pos.copy(own); ship.localToWorld(P.pos); P.yaw = yaw; if (aboard) { goat.pos.copy(own2); ship.localToWorld(goat.pos); goat.yaw = yaw; goat.b.root.position.copy(goat.pos); goat.b.root.rotation.set(0, yaw, 0); if (on && t > 8 && !this.barked) { this.barked = 1; sound.bleat(.10); goat.b.act = 'point'; } } C.roll = damp(C.roll || 0, k * (.02 * sin(this.t * 1.1 + 1) - st * .06), 3, dt); if ((creak -= dt) < 0) { creak = 1.3 + random() * 1.2; if (k > .3) sound.rope(.045 * k); }
      if (k > .5 && (this.sprayT = (this.sprayT || 0) - dt) < 0) { this.sprayT = .06; const s = random() < .5 ? -1 : 1, f = 3.5 + random() * 2.2, w = s * (1.9 + random() * .5); W.puff(V.set(ship.position.x + sin(yaw) * f + cos(yaw) * w, ship.position.y + .4, ship.position.z + cos(yaw) * f - sin(yaw) * w), { n: 1, size: .8, up: 1.5, d: .9, k: .6, spread: .7, col: this.sand }); }
      if (!seen && said < SHIP.length && t > SHIP[said][0] && on) { const [, l, q] = SHIP[said++]; if (said === 2) { goat.b.face.set('dry'); wait(1.4).then(() => sound.bleat(.08)); } this.line(T, l, q); } if (on && t > 5 && !this.gulled) { this.gulled = 1; sound.gull(); }
      return !on && k < .02;
    });
    O.sailing = 0; O.lean = 0; d.roll.value = 0; light.wind.value = 1; G.waves = 0; G.breeze = 0; C.roll = 0; a.steer = 0; this.gulled = this.barked = 0; this.n.sail = seen + 1; const S = ship.position, trod = O.prints.near(S.x, S.z, 26); if (trod > 5) O.prints.shift(this.L, S.x, S.z, 30, -sin(yaw) * -5.5, -cos(yaw) * -5.5); await wait(.9); a.act = 'idle';
    if (!seen) { await this.line(T, '…We’re *exactly* where we were.', 'dry'); this.ashore(yaw); await wait(.5); if (hypot(P.wp.x - S.x, P.wp.z - S.z) < 24) await this.line(T, trod > 5 ? '…Then why are my *footprints* over there?' : '…*Aren’t* we?', 'think'); } else { this.ashore(yaw); await this.line(T, this.next('landed', ['Nice *parking.*', 'Same time *tomorrow,* then.', '…She’s getting *better* at it.']), 'happy'); } a.face.set('calm'); this.on = null;
  }
  ashore(yaw) { const { G } = this, { player: P, goat, cam: C } = G; C.back(); C.yaw = yaw; C.pitch = .22; P.frozen = false; P.grounded = true; if (goat.mode === 'show') { const S = this.O.ship.position, x = S.x + cos(yaw) * 3.4 - sin(yaw) * 5, z = S.z - sin(yaw) * 3.4 - cos(yaw) * 5; goat.pos.set(x, this.L.at(x, z), z); goat.b.act = 'idle'; goat.follow(); } }
  // ---------------------------------------------------------------- the gardens
  palm() { const p = this.G.player.wp; if (this.palmT === this.t) return this.palmS; this.palmT = this.t; let b = null, bd = 1.5; for (const q of this.O.palms) { const d = hypot(q.x - p.x, q.z - p.z); if (d < bd && abs(q.y - p.y) < 1.6) { bd = d; b = q; } } return this.palmS = b; }
  async shake(q) {
    const { G, O, L } = this, P = G.player, a = atan2(P.pos.x - q.x, P.pos.z - q.z), way = a + PI; this.shaking = 1; P.frozen = true; P.auto = null; await G.visits.glide(q.x + sin(a) * .62, q.z + cos(a) * .62, 2.4, way); P.vel.set(0, 0, 0); P.yaw = way; P.frozen = false; const up = this.pose('push'), bare = this.pushed.has(q); this.pushed.add(q); let last = 0;
    over(1.5, k => { O.shake(q, sin(k * 34) * .030 * (1 - k) ** .7 * min(1, k * 8), way); if ((k * 9 | 0) !== last) { last = k * 9 | 0; G.sound.noise('bandpass', 2600, 1500, .16, .05 * (1 - k), .8); } }).then(() => O.shake(q, 0, 0)); await wait(.55); const c = q.t[3], H = (/palmA/.test(q.m.name) ? 6.7 : 5.0) * q.t[4], lx = /palmA/.test(q.m.name) ? .7 : -.9, cx = q.x + (cos(c) * lx) * q.t[4], cz = q.z - (sin(c) * lx) * q.t[4], n = bare ? 0 : 6;
    for (let i = 0; i < n; i++) { const g = O.piece('date'), u = random() * TAU, r = .5 + random() * .9; g.scale.setScalar(1.05); g.position.set(cx, q.y + H, cz); G.W.town.add(g); this.dates.push({ g, x: cx + sin(u) * r, z: cz + cos(u) * r, x0: cx, z0: cz, t: -i * .09, y: q.y + H, v: 0, n: 0 }); } await wait(.5); up();
    if (bare) { await this.say(this.next('bare', ['…That’s all it *had.*', 'It’s *thinking* about it.']), 'dry', .4); this.shaking = 0; return; }
    await wait(.9); const at = this.dates.filter(d => !d.eaten), first = !this.n.dates; this.n.dates = (this.n.dates || 0) + 1; if (first) this.say('*Dates!*', 'glad'); const g = G.goat; if (at.length && g.mode === 'follow' && !G.appetite.busy && hypot(g.pos.x - q.x, g.pos.z - q.z) < 14) { for (const d of at) { if (P.ride || !['walk', 'follow'].includes(g.mode)) break; g.slow = 5; const e = atan2(g.pos.x - d.x, g.pos.z - d.z); g.goTo(d.x + sin(e) * .72, d.z + cos(e) * .72, 'eat', e + PI); let t = 0; await until(dt => (t += dt) > 2.2 || g.mode !== 'walk' || hypot(g.pos.x - d.x, g.pos.z - d.z) < .95); if (g.mode !== 'walk') break; g.b.chew = .3; G.sound.chew(); d.eaten = 1; d.g.removeFromParent(); await wait(.2); } g.slow = 0; if (g.mode === 'walk') g.follow(); if (at.every(d => d.eaten)) this.say(first ? '…I was going to *share* those.' : this.next('ate', ['*One.* I said save me *one.*', '…He didn’t even *look* at me.', 'You’re *welcome.*']), 'dry', .3); } this.shaking = 0;
  }
  falling(dt) { if (!this.dates.length) return; const { L } = this; this.dates = this.dates.filter(d => { if (d.eaten) return false; d.t += dt; if (d.t < 0) return true; const y = L.at(d.x, d.z) + .04; if (d.n < 3) { d.v -= 13 * dt; d.y += d.v * dt; if (d.y < y) { d.y = y; d.v *= -.32; d.n++; if (d.n === 1) this.G.sound.tok(.035); } const k = min(1, d.t / .9); d.g.position.set(d.x0 + (d.x - d.x0) * k, d.y, d.z0 + (d.z - d.z0) * k); d.g.rotation.x += dt * 7 * (3 - d.n); } if (d.t > 90) { d.g.removeFromParent(); return false; } return true; }); }
  // ---------------------------------------------------------------- down
  slide() {
    const { G } = this, { player: P, goat, sound } = G; if (P.sled || this.dir === null) return; P.sit(this.dir); G.tamra.face.set('glad'); G.cam.free(); sound.whoosh(.06); this.groove = 0; this.wheed = 0; this.gs = null; G.trays?.off(P.sled);
    if (['follow', 'come', 'walk', 'rush'].includes(goat.mode) && goat.ground === P.ground && hypot(goat.pos.x - P.pos.x, goat.pos.z - P.pos.z) < 9) { goat.mode = 'show'; goat.b.act = 'sit'; goat.b.speed = 0; goat.b.air = 0; goat.b.lookAt = null; goat.b.face.set('dry'); this.gs = { t: 0, trail: [], side: random() < .5 ? -1.25 : 1.25, yaw: goat.yaw, w: 0, v: 0, x: goat.pos.x, z: goat.pos.z, spin: (random() < .5 ? -1 : 1) * (.7 + random() * .6), k: 0, r: 0 }; }
  }
  sledding(dt) {
    const { G } = this, { player: P, sound, W } = G, s = P.sled; if (!s) return; const v = P.pace, fly = !P.grounded; if (!fly) { this.groove += v * dt; while (this.groove > .40) { this.groove -= .40; const f = -.25 - this.groove, x = P.pos.x + sin(P.yaw) * f, z = P.pos.z + cos(P.yaw) * f; if (this.L.trodden(x, z) < .6 && P.pos.y > .1) this.O.prints.put(this.L, x, z, P.yaw, .46, .80, SLED); } if ((this.hiss = (this.hiss || 0) - dt) < 0) { this.hiss = .11; sound.noise('bandpass', 1500 + v * 90, 1100 + v * 60, .26, .010 + v * .0042, .7); } if (v > 3 && (this.dustT = (this.dustT || 0) - dt) < 0) { this.dustT = .055; const o = (random() - .5) * .9 - s.st * .4; W.puff(V.set(P.wp.x - sin(P.yaw) * .4 + cos(P.yaw) * o, P.wp.y + .06, P.wp.z - cos(P.yaw) * .4 - sin(P.yaw) * o), { n: 1, size: .20 + v * .022, up: .5 + v * .05, d: .55, k: .5, spread: .3, col: this.sand }); } }
    if (v > 7.5 && !this.wheed) { this.wheed = 1; if (!(this.n.slide % 3) && !G.trays?.race) this.say(this.n.slide ? '*Wheeeeeeee—*' : '*Waaaa*—haha—*haaaaa!*', 'glad'); }
  }
  slid(why, s) {
    const { G } = this, { player: P, sound, W, tamra: a } = G; if (why === 'off') { sound.whoosh(.09); a.face.set('shock'); return; } if (why === 'land') { sound.pat(.14); W.puff(P.wp, { n: 5, size: .7, up: .8, d: .7, k: .6, spread: .9, col: this.sand }); a.face.set('glad'); return; } const theirs = G.trays?.ends(why, s); if (why === 'jump') { sound.whoosh(.06); a.face.set('calm'); return this.after(s); }
    this.n.slide = (this.n.slide || 0) + 1; W.puff(P.wp, { n: 4, size: .5, up: .5, d: .8, k: .5, spread: .7, col: this.sand }); if (why === 'bump') { sound.pat(.2); a.face.set('ow'); this.say('*Ow.* …Who put *that* there?', 'ow', .2); } else if (why === 'wet') { sound.splash(.25); this.say('I *meant* to do that.', 'proud', .9); } else if (theirs) a.face.set('glad'); else if (s.len > 14) { const [l, m] = this.next('down', DOWN); a.face.set('glad'); this.say(l, m, .55); } else a.face.set('calm'); this.after(s);
  }
  after(s) { if (this.gs) { this.gs.free = 1; this.gs.h = this.G.player.yaw; } }
  // He slides on his bottom, turning slowly round, and gives nobody the satisfaction
  sledgoat(dt) {
    const s = this.gs; if (!s) return; const { G, L } = this, { player: P, goat } = G; if (goat.mode !== 'show' || P.ride) { this.gs = null; goat.b.root.rotation.set(0, goat.yaw, 0); return; } s.t += dt; let tx, tz; if (!s.free) { s.trail.push([s.t, P.pos.x, P.pos.z, P.yaw]); const lag = s.t - .42; while (s.trail.length > 2 && s.trail[1][0] < lag) s.trail.shift(); const [, x, z, h] = s.trail[0]; tx = x + cos(h) * s.side; tz = z - sin(h) * s.side; const k = smooth(0, .7, s.t), nx = s.x + (tx - s.x) * min(1, dt * (3 + 9 * k)), nz = s.z + (tz - s.z) * min(1, dt * (3 + 9 * k)); s.v = damp(s.v, hypot(nx - s.x, nz - s.z) / max(dt, .001), 12, dt); s.x = nx; s.z = nz; }
    else { s.v = max(0, s.v - (s.v > 6 ? 5 : 2.6) * dt); s.x += sin(s.h) * s.v * dt; s.z += cos(s.h) * s.v * dt; if (s.v < .25) { s.rest = (s.rest || 0) + dt; if (s.rest > .8 && !s.up) { s.up = 1; goat.b.act = 'shake'; G.W.puff(V.set(s.x, L.at(s.x, s.z) + .5, s.z), { n: 5, size: .4, up: .5, d: .6, k: .5, spread: .8, col: this.sand }); } if (s.rest > 1.6) { goat.pos.set(s.x, L.at(s.x, s.z), s.z); goat.yaw = s.yaw; goat.b.root.rotation.set(0, s.yaw, 0); goat.b.act = 'idle'; goat.follow(); this.gs = null; return; } } }
    s.w = damp(s.w, s.spin * clamp(s.v / 5), 2, dt); s.yaw += s.w * dt; const y = L.at(s.x, s.z), n = L.normal(s.x, s.z, .6, N), dn = n.x * sin(s.yaw) + n.z * cos(s.yaw), ac = n.x * cos(s.yaw) - n.z * sin(s.yaw); s.k = damp(s.k, s.up ? 0 : atan2(dn, n.y), 9, dt); s.r = damp(s.r, s.up ? 0 : -atan2(ac, n.y), 9, dt); goat.pos.set(s.x, y, s.z); goat.yaw = s.yaw; goat.b.root.position.copy(goat.pos); goat.b.root.rotation.set(s.k, s.yaw, s.r, 'YXZ'); if (s.v > 3 && random() < dt * 9) G.W.puff(V.set(s.x, y + .1, s.z), { n: 1, size: .5, up: .5, d: .6, k: .45, spread: .6, col: this.sand });
  }
  // ---------------------------------------------------------------- the edge of the paper
  // Walk far enough and you find you've been walking home for some time. The sea is more direct about it
  lost(dt) {
    const { G } = this, { player: P, cam: C } = G; if (G.mode !== 'walk' || P.ground !== G.W.ground || C.shot) return; const dx = P.wp.x + 20, dz = P.wp.z + 120, d = hypot(dx, dz); if (d < 212) { if (d < 190) this.far = 0; this.gone = 0; return; }
    const v = P.sled ? 0 : P.pace, inn = atan2(-dx, -dz), out = (P.vel.x * dx + P.vel.z * dz) / d; if (P.swim) { const k = smooth(244, 270, d); if (k > 0) { P.vel.x -= dx / d * k * 16 * dt; P.vel.z -= dz / d * k * 16 * dt; } }
    if (v > .5 && abs(near(inn, C.yaw)) > .5) { const w = (.13 + .30 * smooth(228, 262, d)) * min(1.6, v / (P.swim ? 2.5 : 4)), e = near(inn, C.yaw); C.yaw += Math.sign(e) * w * dt; this.far = (this.far || 0) + dt; if (this.far > 7 && !this.gone && out < 1) { this.gone = 1; P.swim ? this.say('The sea says *no.*', 'dry') : this.say(this.next('lost', ['…I was walking *straight.*', 'That’s the *same dune.* …Isn’t it?', '…The desert’s *shy* today.']), 'think'); } }
  }
  // something to say when you've got somewhere worth sitting down
  top(h) { return h > 17.9 && h < 19 ? 'sun' : h > 19.3 || h < 4.4 ? 'night' : h > 4.8 && h < 7 ? 'dawn' : 'day'; }
  async sat(me) {
    const { G } = this, live = () => G.street.sat === me, k = this.top(G.life.h); this.n.top ??= {}; if (this.n.top[k]) return; if (k === 'sun') { await until(() => !live() || light.sunP_ < .02); } else await wait(4.5); G.bird?.yield(); if (!live() || G.chatting) return; this.n.top[k] = 1; const L = TOP[k]; await this.say(L[0], L[1]); if (L[2] && live()) { await wait(.7); if (live()) await this.say(L[2], L[3]); }
  }
}
// ---------------------------------------------------------------- what you see through a keyhole, and what sees you
class Peep {
  constructor() { const c = this.c = document.createElement('canvas'); c.width = 192; c.height = 256; this.tex = new THREE.CanvasTexture(c); this.tex.colorSpace = THREE.SRGBColorSpace; this.mesh = new THREE.Mesh(new THREE.PlaneGeometry(.075, .10), new THREE.MeshBasicMaterial({ map: this.tex, transparent: true })); this.mesh.renderOrder = 6; }
  // dark: how much of the light somebody is standing in; open: the eye; look: left, right
  set(dark, open, look = 0) {
    const x = this.c.getContext('2d'); x.clearRect(0, 0, 192, 256); x.save(); x.beginPath(); x.arc(96, 88, 62, 0, 7); x.moveTo(66, 120); x.lineTo(126, 120); x.lineTo(150, 238); x.lineTo(42, 238); x.closePath(); x.fillStyle = '#1a1016'; x.lineWidth = 12; x.strokeStyle = '#a8803e'; x.lineJoin = 'round'; x.stroke(); x.fill(); x.clip(); const g = x.createRadialGradient(96, 100, 10, 96, 110, 150); g.addColorStop(0, '#ffe6a2'); g.addColorStop(.5, '#ffb850'); g.addColorStop(1, '#c8641e'); x.fillStyle = g; x.fillRect(0, 0, 192, 256); x.globalAlpha = dark; x.fillStyle = '#3b2430'; x.fillRect(0, 0, 192, 256); x.globalAlpha = 1;
    if (open > .02) { const y = 92, h = 34 * open; x.beginPath(); x.moveTo(36, y); x.quadraticCurveTo(96, y - h * 1.9, 156, y); x.quadraticCurveTo(96, y + h * 1.5, 36, y); x.fillStyle = '#fff6e2'; x.fill(); x.save(); x.clip(); x.beginPath(); x.arc(96 + look * 24, y - 2, 25, 0, 7); x.fillStyle = '#5a3a1c'; x.fill(); x.beginPath(); x.arc(96 + look * 26, y - 2, 13, 0, 7); x.fillStyle = '#120a0e'; x.fill(); x.beginPath(); x.arc(88 + look * 26, y - 12, 6, 0, 7); x.fillStyle = '#fff'; x.fill(); x.restore(); x.beginPath(); x.moveTo(30, y + 2); x.quadraticCurveTo(96, y - h * 2.05, 162, y + 2); x.lineWidth = 8; x.strokeStyle = '#1a0e14'; x.lineCap = 'round'; x.stroke(); x.beginPath(); x.moveTo(40, y - h * 1.1 - 16); x.quadraticCurveTo(96, y - h * 1.7 - 30, 158, y - h * .9 - 20); x.lineWidth = 11; x.stroke(); } else if (dark > .9) { x.beginPath(); x.moveTo(36, 96); x.quadraticCurveTo(96, 112, 156, 96); x.lineWidth = 7; x.strokeStyle = '#1a0e14'; x.lineCap = 'round'; x.stroke(); }
    x.restore(); this.tex.needsUpdate = true;
  }
}
