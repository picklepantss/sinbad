// The Chickpea, once she's home: in the little bay past the end of the quay, with her plank down on the sand. He likes to be near enough
// to ask. From the fifth lamp on, every day; you can walk aboard whenever you like, and they're always pleased.
import * as THREE from 'three';
import { Ship, crew, sailor } from './chickpea.js';
import { model } from './world.js';
import { glow } from './paint.js';
import { wait } from './stage.js';
const { PI, hypot, min, max, random } = Math, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), T = 'Tamra', C = 'Dalil', M = 'Marsa', N = 'Shimal', J = 'Janub', A = 'Adas', W_ = 'Mawja';
const AT = [68, -7.2, PI / 2], UP = 6.2, BED = 21.3, SILL = .19;
// n: who; on: on her (1) or on the sand; where; yaw; act; what the button says; what they say
const HANDS = {
  dalil: { on: 0, at: [66.2, -16.2, -2.6], act: 'captain', say: 'Talk to the captain', L: [
    [[C, 'Excuse me. What’s *that?*', 'wonder'], [T, 'That’s a *bucket.*', 'happy'], .5, [C, '…*Marvellous.*', 'happy']],
    [[C, 'I asked a man the way to the *bread.*', 'proud'], [T, 'Did he *tell* you?', 'wonder'], [C, 'He *took* me.', 'happy']],
    [[C, 'Which way’s *north?*', 'calm'], [T, '*That* way.', 'happy'], .5, [C, 'And do you *need* it for anything?', 'wonder'], [T, '…Not really.', 'think']],
    [[C, 'I asked the baker how she *was.*', 'calm'], [T, 'How *was* she?', 'wonder'], .4, [C, 'We were there till *lunch.*', 'happy']],
    [[C, 'May I ask you something?', 'calm'], [T, 'What?', 'wonder'], .6, [C, 'No, that was *it.* I just like *doing* it.', 'happy']]] },
  mawja: { on: 0, at: [55.2, -15.6, .30], act: 'listen', say: 'Listen with Mawja', L: [
    [[W_, 'It does it all *night.*', 'wonder'], [W_, 'And nobody’s *tilting* it.', 'glad']],
    [[W_, '*Shh.*', 'calm'], 1.6, [W_, '…That was a *good* one.', 'happy']],
    [[W_, 'I’m learning *crab.*', 'proud'], [T, 'What does a crab sound like?', 'wonder'], 1.5, [W_, '…Like *that.*', 'happy']],
    [[T, 'Do you still do the chickpeas?', 'wonder'], [W_, 'Only if *Dalil* can’t sleep.', 'calm'], .5, [W_, 'He says hers is a bit *loud.*', 'happy']]] },
  marsa: { on: 1, at: [1.45, 2.7, .9], act: 'idle', say: 'Talk to Marsa', L: [
    [[M, 'We sail on *Tuesday.*', 'proud'], [T, 'Where *to?*', 'wonder'], .4, [M, 'He’s going to *ask.*', 'dry']],
    [[M, 'Mind the deck. It *moves,* now.', 'calm'], [T, 'Didn’t it *before?*', 'wonder'], [M, 'Only when I pulled the *rope.*', 'dry']],
    [[M, 'I’ve put the anchors away.', 'calm'], [T, 'All *three?*', 'wonder'], [M, 'I kept *one* out. To be *sure.*', 'happy']]] },
  shimal: { on: 1, at: [-1.05, 4.9, .95], act: 'idle', say: 'Ask them the way', L: [
    [[N, 'To the bread? *Left.*', 'calm'], [J, '*Right.*', 'calm'], [N, 'Left *going.*', 'cross'], [J, 'Right coming *back.*', 'cross'], .8, [N, '…*Oh.*', 'shock'], [J, '…*OH.*', 'shock']],
    [[T, 'Which way’s the *sea?*', 'sly'], [N, '*That* way.', 'calm'], [J, 'And *that* way.', 'calm'], .4, [N, 'It’s *all* round.', 'worry'], [J, 'We’ve nothing to argue *about.*', 'sad']],
    [[J, 'He’s left. I’m right.', 'calm'], [N, 'I’m left *handed.*', 'proud'], [J, 'And I’m *right.*', 'sly']]] },
  janub: { on: 1, at: [.55, 5.5, -2.2], act: 'idle' },
  adas: { on: 1, at: [-1.5, -1.35, 1.2], act: 'idle', say: 'See what’s for supper', L: [
    [[T, 'What’s for *supper?*', 'wonder'], [A, 'Chickpeas.', 'calm'], .5, [T, 'But there’s *fish,* now.', 'worry'], [A, 'I know. I put one *in.*', 'proud']],
    [[A, 'It was just in the *water.* Swimming *about.*', 'shock'], [T, 'That’s where they *live.*', 'happy'], [A, 'Without a *pot* or anything!', 'shock']],
    [[A, 'Your goat owes me a *kettle.*', 'cross'], [T, 'He gave it *back!*', 'worry'], [A, '…It’s got *teeth* in it.', 'dry']]] },
};
export class Berth {
  constructor(G) { this.G = G; this.n = {}; this.crew = {}; this.t = 0; }
  async open(lamps) {
    const { G } = this, { W } = G; this.live = lamps > 4; W.outside.parted(this.live); if (!this.live) return this.show(false); if (this.ship) { this.show(true); return; } if (this.coming) return; this.coming = 1;
    const [m] = await Promise.all([model('chickpea'), crew(G)]), s = this.ship = new Ship(G, m).put(AT[0], AT[1], AT[2], 0); s.sill = SILL; s.mode = 'moored'; s.furled = s.furl = .90; s.open = 0; s.doorway(0); s.gangway(1);
    this.panes = [-1, 1].map(d => { const q = glow('#ffbe62', 3.4, 0); q.position.set(d * .9, 2.5, -9.3); s.g.add(q); return q; }); const me = this;
    for (const n in HANDS) { const k = HANDS[n], q = this.crew[n] = sailor(G, k.on ? s.him : s.sand, n), [x, z, yaw] = k.at; q.put(x, z, yaw, k.act, k.on ? 1.55 : W.land.at(x, z)); q.home = yaw; q.p.face.set('happy'); if (k.say) G.thing({ stay: 1, label: k.say, pri: .7, r: 2.1, y: 2.4, near: () => q.world(0, v3()), when: () => me.on && !me.busy && G.chapter === 8 && G.street?.free() && !G.player.ride && !G.player.seated && !G.chatting, go: () => me.talk(n).catch(e => console.error(e)) }); }
    this.coming = 0; this.show(this.live);
  }
  show(v) { const { G, ship } = this; if (!ship) return; ship.show(v); if (!v) { ship.off_ ??= G.W.ground.posts.filter(p => ship.posts.includes(p)); G.W.ground.posts = G.W.ground.posts.filter(p => !ship.posts.includes(p)); if (G.player.ground === ship.ground) G.moor(G.W.ground); } else if (ship.off_) { G.W.ground.posts.push(...ship.off_); ship.off_ = null; } for (const n in this.crew) this.crew[n].root.visible = v; this.on = v; G.first = v ? dt => this.first(dt) : null; }
  away() { if (this.live) { this.live = 0; this.show(false); } }
  // before anybody else has moved, so that whoever's standing on her is standing on her
  first(dt) { const { G, ship } = this, P = G.player.wp, d = hypot(P.x - ship.x, P.z - ship.z); if (d < 170 || (this.k_ = (this.k_ || 0) + 1) % 4 === 0) ship.tick(dt); }
  async talk(n) {
    const { G } = this, q = this.crew[n], L = HANDS[n].L, i = this.n[n] = (this.n[n] ?? -1) + 1, all = n === 'shimal' ? [q, this.crew.janub] : [q]; this.busy = 1; for (const p of all) p.look(() => p.him.g.worldToLocal(G.player.wp.clone())); let part = []; const flush = async () => { if (part.length) await G.street.aside(part, { aside: 1 }); part = []; };
    try { for (const x of L[i % L.length]) { if (typeof x === 'number') { await flush(); await wait(x); } else part.push(x); } await flush(); } finally { this.busy = 0; for (const p of all) { p.look(null); p.turn(p.home); p.p.face.set('happy'); } }
  }
  tick(dt) {
    const { G, ship } = this; if (!ship || !this.live) return; this.t += dt; const h = G.life.h, P = G.player.wp, d = hypot(P.x - ship.x, P.z - ship.z), up = h > UP && h < BED && !G.in.at; for (const q of this.panes) q.material.opacity = .55 * max(0, min(1, (h - 17.8) * 1.4, (23 - h) * 1.2)) * (G.in.at ? 0 : 1);
    for (const n in this.crew) { const q = this.crew[n], see = up || d < 26 && q.root.visible && !G.in.at, e = G.camera.position.distanceTo(q.world(1, v3())); if (q.root.visible !== see) q.root.visible = see; q.peg.r = see ? q.wide : -1; if (!see || e > 110) continue; q.p.near(e < 26); q.tick(dt); }
  }
}
