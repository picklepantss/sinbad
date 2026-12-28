// The people you've brought home with you. They aren't on anybody's list, so they keep hours of their own.
//   Qandil    from the third lamp on. By day he's in, and you knock. When the lamps are lit he walks down to the fig tree
//             like anybody else, sits on a red cushion that was put out for him for sixty years, and goes home when it's over
import * as THREE from 'three';
import { Qandil } from './qandil.js';
import { CIRCLE } from './days.js';
import { wait, until } from './stage.js';
const { PI, hypot, atan2 } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), T = 'Tamra', Q = 'Qandil';
const RED = 4, SEAT = CIRCLE[RED], STEP = [9.45, 6.72, -65.9], OUT = 18.85, IN = 22.55;
// pop: that's when he comes out of the bottle
const pop = { pop: 1 };
const KNOCKS = [
  [[Q, '…One *moment!*', 'happy'], 2.4, pop, .5, [Q, 'That *was* one. I counted.', 'proud']],
  [[Q, '…Who *is* it?', 'sly'], .2, [T, 'Tamra.', 'calm'], 1.0, pop, .4, [Q, 'I *knew* it was. I just like being *asked.*', 'happy']],
  [[Q, '…It’s *open!*', 'happy'], .7, [T, 'I don’t *fit!*', 'dry'], 1.1, pop, .4, [Q, 'No. …No, I *see* that.', 'worry']],
  [[Q, '…I was just *coming!*', 'glad'], .5, pop, .3, [Q, 'Was I *quick?*', 'glad'], [T, 'You were *very* quick.', 'happy']],
];
const LATE = [[Q, '…It’s the middle of the *night.*', 'sleepy'], .3, [T, 'Sorry.', 'worry'], .5, [Q, 'Don’t be *sorry.* Come *back.*', 'happy']];
const DAY = [
  [[Q, 'They come and knock *every* day.', 'wonder'], [T, 'What do they *want?*', 'wonder'], .5, [Q, 'Nothing! They say good *morning.*', 'glad']],
  [[Q, 'The porter asked if he might hold the bottle.', 'calm'], [T, 'What did you *say?*', 'wonder'], [Q, 'I said I’d be *in* it.', 'worry'], .5, [Q, 'He said that was the *point.*', 'wonder']],
  [[T, 'Does anybody still ask for wishes?', 'wonder'], [Q, 'The cook did. A bigger *spoon.*', 'calm'], [T, 'Did he *get* one?', 'wonder'], [Q, 'He got two *small* ones. He’s very *happy.*', 'proud']],
  [[Q, 'I’ve moved my chair. It’s by the *door,* now.', 'proud'], [T, 'So you can get *out?*', 'wonder'], .4, [Q, 'So I can hear who’s *coming.*', 'happy']],
];
const EVE = [
  [[Q, 'She’s doing the one with the *camel.*', 'glad'], [T, 'There *was* no camel.', 'sly'], [Q, '*Shh!* It’s nearly the good *bit.*', 'shock']],
  [[Q, 'I was on *time* tonight.', 'proud'], [T, 'You were *early.*', 'happy'], .3, [Q, 'I set out on *Tuesday.*', 'sly']],
  [[Q, 'There’s always somebody sitting *behind* you. Have you noticed?', 'wonder'], [T, 'That’s how you know which way’s the *front.*', 'calm']],
  [[Q, 'The baker counts me. With the loaves.', 'calm'], .3, [Q, '*Eight,* she says. And looks at *me.*', 'happy']],
  [[T, 'Isn’t it lonely, all by yourself in there?', 'worry'], [Q, 'In *there?*', 'wonder'], .4, [Q, 'I’m never *in* there. I’ve only popped back for my *slippers.*', 'happy']],
];
export class Friends {
  constructor(G) {
    this.G = G; this.st = 'in'; this.n = {}; this.t = 0; this.met = new Map(); this.post = { x: 0, z: 0, r: .34, top: -99 }; const me = this, P = G.player, free = () => me.q && G.chapter === 8 && G.street?.free() && !P.ride && !P.seated && !G.chatting && !me.busy;
    G.thing({ stay: 1, label: 'Knock', pri: .8, r: 1.7, y: 2.2, near: () => v3(STEP[0] + .35, STEP[1], STEP[2]), when: () => free() && me.st === 'in', go: () => me.knock().catch(e => console.error(e)) });
    G.thing({ stay: 1, label: 'Talk to Qandil', pri: .7, r: 1.75, y: 2.2, near: () => me.q.pos, when: () => free() && (me.st === 'sat' || me.st === 'out'), go: () => me.talk(me.st === 'sat' ? 'eve' : 'day', me.st === 'sat' ? EVE : DAY).catch(e => console.error(e)) });
  }
  // so many lamps home: who's in town
  async open(n) { this.live = 1; if (this.q) { this.G.guests.Qandil = this.G.guests.Somebody = this.q.p; return; } if (n < 3 || this.coming) return; this.coming = 1; const { G } = this, q = await Qandil.load(G); G.W.scene.add(q.root); G.W.ground.posts.push(this.post); q.root.visible = false; q.k = q.size = q.want = 1; q.floor = null; this.q = q; this.st = 'in'; }
  // …and they've all gone in, because there's an adventure on
  away() { this.live = 0; this.busy = 0; if (this.q) this.home(); }
  home() { const { q, G } = this; this.st = 'in'; q.trail = null; q.root.visible = false; q.p.lookAt = null; this.post.top = -99; if (G.life?.taken.get('circle' + RED) === 'qandil') G.life.taken.delete('circle' + RED); }
  get sat() { return this.live && this.st === 'sat'; }
  far(p, d = 26) { const P = this.G.player.wp; return this.G.in.at || hypot(P.x - p[0], P.z - p[2]) > d; }
  // the bottle's on the shelf with the door open. A small pop, and there's a large man
  out() { const { G, q } = this, a = G.sill?.at; this.st = 'out'; this.t = 0; q.root.visible = true; q.act('idle'); q.put(STEP[0], STEP[2], -PI / 2 + .3, STEP[1]); q.size = .15; q.sv = 0; q.want = .15; q.feel(1, 5); G.sound.pop?.(); if (a) G.W.puff(a.clone(), { n: 4, col: '#ffe2a8', size: .3, d: .7, up: .7, spread: .15, k: .8 }); G.sill?.b.knock?.(.3); }
  // and back. It's a knack
  async in_() { const { G, q } = this; if (this.st !== 'out') return; this.st = 'way'; q.trail = null; await q.go(10.15, -65.9, { v: 1.2, yaw: PI / 2 }); q.feel(.15); await wait(.30); if (this.st !== 'way') return; G.W.puff(q.pos.clone().setY(7.3), { n: 3, col: '#ffe2a8', size: .28, d: .6, up: .8, spread: .15, k: .7 }); G.sound.pfft?.(); this.home(); }
  async knock() {
    const { G, q } = this, { player: P, tamra, sound } = G, h = G.life.h, late = h > IN || h < 6.6; this.busy = 1; try {
      P.yaw = PI / 2; tamra.act = 'knock'; for (let i = 0; i < 3; i++) { wait(.12 + i * .22).then(() => { sound.tok?.(.10); G.sill?.b.knock?.(.7); }); } await wait(1.1); if (tamra.act === 'knock') tamra.act = 'idle'; const L = late ? LATE : this.next('knock', KNOCKS); await this.run(L);
    } finally { this.busy = 0; }
  }
  next(k, L) { const i = this.n[k] = (this.n[k] ?? -1) + 1; return L[i % L.length]; }
  async talk(k, L) { const { q, G } = this; this.busy = 1; this.t = 0; q.feel(1.08, .6); q.p.lookAt = G.player.head ?? null; try { await this.run(this.next(k, L)); } finally { this.busy = 0; q.feel(1); } }
  async run(L) { const { G } = this; let part = []; const flush = async () => { if (part.length) await G.street.aside(part.map(([w, t, m]) => [w, t, m]), { aside: 1 }); part = []; }; for (const x of L) { if (x === pop) { await flush(); if (this.st === 'in' && this.live) this.out(); } else if (typeof x === 'number') { await flush(); await wait(x); } else part.push(x); } await flush(); }
  tick(dt) {
    const { G, q } = this; if (!q || !this.live) return; const h = G.life.h, P = G.player, eve = h > OUT && h < IN; this.t += dt;
    if (eve && G.life.taken.get('circle' + RED) !== 'qandil') G.life.taken.set('circle' + RED, 'qandil');
    if (eve && (this.st === 'in' || this.st === 'out') && !this.busy) {
      const late = h > OUT + .75, p = !late && G.life.ways.path(...STEP, SEAT[0], 5.2, SEAT[1]);
      if (p && !(this.far(STEP) && this.far([SEAT[0], 0, SEAT[1]]))) { if (this.st === 'in') this.out(); this.st = 'going'; q.act('idle'); wait(1.1).then(() => { if (this.st === 'going') q.follow(p, 1.28).then(() => { if (this.st === 'going') this.down(); }); }); } else { q.root.visible = true; this.down(); }
    }
    if (!eve && this.st === 'sat' && !this.busy && !G.circle?.view) { const p = !this.far([SEAT[0], 0, SEAT[1]]) && G.life.ways.path(SEAT[0], 5.2, SEAT[1], ...STEP); if (p) { this.st = 'back'; q.act('idle'); q.follow(p, 1.28).then(() => { if (this.st === 'back') { this.st = 'out'; this.t = 99; } }); } else this.home(); }
    if (this.st === 'going' && h > OUT + 2) this.down(); if (this.st === 'back' && (h > IN + 1.6 || h < 17)) this.home();
    if (this.st === 'out' && !eve && !this.busy && (this.t > 26 || this.far(STEP, 9))) this.in_();
    if (!q.root.visible) return; q.face = this.st === 'out' ? P.wp : null; const near = hypot(P.wp.x - q.pos.x, P.wp.z - q.pos.z) < 5; q.p.lookAt = near && !G.in.at ? (this.eye ??= v3()).copy(P.wp).setY(P.wp.y + .95) : this.st === 'sat' ? G.folk.list.dunya?.p.root.position.clone().setY(6.4) : null; q.tick(dt); Object.assign(this.post, { x: q.pos.x, z: q.pos.z, top: q.pos.y + 1 });
    // everybody he passes says good evening, and he says it back
    if (q.trail) for (const n in G.folk.list) { const f = G.folk.list[n]; if (f.hidden || f.L?.in || n === 'camel' || hypot(f.x - q.pos.x, f.z - q.pos.z) > 2.6 || (this.met.get(n) ?? -99) > this.t - 40) continue; this.met.set(n, this.t); G.street?.bow(f); f.with = null; q.p.hopT = .2; }
  }
  down() { const { q } = this; this.st = 'sat'; q.trail = null; q.put(SEAT[0], SEAT[1], SEAT[2], 5.255); q.act('listen'); q.p.face.set('happy'); }
}
