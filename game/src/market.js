// Port Marjan with nothing glued down: things a goat might eat, people who mind, people who don't,
// and a carpet that will take you anywhere so long as nobody is looking.
import * as THREE from 'three';
import { Flight } from './flight.js';
import { height } from './sea.js';
import { damp, clamp, smooth } from './body.js';
import { wait, until } from './stage.js';
import { YELPS } from './pocket.js';
const { sin, cos, PI, hypot, atan2, random, min, max, abs } = Math, V = new THREE.Vector3(), T = 'Tamra';
const YELP = {                                                               // what they say when a goat goes by at a gallop
  nuri: ['Mind the rugs! Mind the — thank you.', 'They have feelings!'], halima: ['Slowly past the dough!', 'He owes me nine loaves!'], faraj: ['Don’t make a breeze!', 'Not near the — ah — *ah—*'], salim: ['Fruit doesn’t like to be startled!', 'Special price! For going away!'], layla: ['Is there a race on?', 'Lights on after dark, please!'], yunus: ['Tea?', 'Tea for the road, then!'], idris: ['…mm. Wind’s up…'], badr: ['This is an *observatory!*', 'I had nearly found it!'], zuzu: ['Me next! ME NEXT!', 'Faster! FASTER!'], porter: ['Not today. Not today. Not today.', 'I saw nothing. I’m a wall.'], sitti: ['In my day we had *two* goats.'], ...YELPS,
};
export class Market {
  constructor(G) { this.G = G; this.cool = {}; this.t = 0; this.stocked = false; this.rugThing = null; }
  // speak up, but never over anybody
  async aside(lines, o) { const { G } = this; if (G.street) return G.street.aside(lines, o); if (G.scripted || G.chatting || G.mode === 'shot') return; await G.talk(lines, o); }
  stock(night) {
    const { G } = this, { W } = G, A = G.appetite, F = G.folk, L = F.list; A.clear(o => o.town); const put = o => A.put({ town: 1, ...o }), say = (l, o) => wait(.5).then(() => this.aside(l, o)), once = {}, first = (k, l) => { if (once[k]) return; once[k] = 1; say(l); };
    if (!night) {
      put({ n: 'orange', at: [-22.95, 2.22, -7.95], back: 9, crumb: '#f2a03c', r: 2.0, then: () => first('orange', [['Salim', 'One orange. I’ll put it with the others he owes me.', 'dry']]) });
      put({ n: 'orange', name: 'the *other* orange'.replace(/\*/g, ''), at: [-21.55, 2.22, -7.95], back: 60, crumb: '#f2a03c', r: 1.6, then: () => { G.sound.goatLow = .42; wait(.9).then(() => G.sound.bleat(.2)); wait(45).then(() => { G.sound.goatLow = 1; }); first('surprise', [['Salim', '…*That* was the surprise.', 'shock'], [T, 'His *voice!*', 'glad']]); } });
      put({ n: 'pepper', at: [-12.2, 1.72, -7.95], back: 7, crumb: '#e2502a', then: () => first('pepper', [['Faraj', 'You are going to do that all day, aren’t you.', 'sleepy'], [T, 'Yes.', 'glad']]) });
      put({ n: 'bread', name: 'the lightest loaf', at: [21.75, 2.10, -10.1], back: 7, r: 2.6, then: () => first('bread', [['Halima', 'I put a feather in that one. I wondered what it would do.', 'think']]) });
      put({ n: 'fish', at: [25.6, 1.32, -1.9], size: 1.5, roll: PI / 2, yaw: .6, crumb: '#bcd7e2', then: () => { F.cat.act = 'curl'; first('fish', [['Idris', 'Mm… got one…', 'sleep'], [T, 'He did, for a minute.', 'dry']]); } }); F.fish.visible = false; F.cat.act = 'sit';
      put({ n: 'book', at: [14.55, 5.42, -27.75], yaw: .6, crumb: '#f4ecd8', then: () => say([['Master Badr', 'That was *Why Islands Do Not Move!*', 'shock'], [T, 'Did he like it?', 'worry'], ['Master Badr', '…He finished it. Nobody’s ever finished it.', 'happy']]) });
      put({ n: 'biscuit', at: [-60.2, 17.02, 20.3], crumb: '#d9a765', then: () => say([[T, 'That was Sitti’s emergency biscuit.', 'shock'], [T, 'We were never here.', 'worry']]) });
      this.kite = put({ n: 'kite', at: [-20.0, 9.3, -15.4], pitch: -.9, yaw: .5, size: 1.5, r: 2.6, then: () => { this.kiteGone = true; say([['Karim', 'HE ATE OUR KITE!', 'shock'], ['Zuzu', 'He got it *down!*', 'glad']]); } });
      put({ n: 'turban', at: [3.6, 9.52, -15.8], roll: .12, r: 2.4, then: () => { this.turbanGone = true; say([['Salim', 'Is that my *best turban?* Up there? Has he *got* my—', 'shock'], ['Salim', 'Well. It never suited me.', 'sad']]); } });
    } else {
      put({ n: 'orange', at: [-22.95, 2.22, -7.95], back: 9, crumb: '#f2a03c' }); put({ n: 'pepper', at: [-12.2, 1.72, -7.95], back: 6, crumb: '#e2502a' }); put({ n: 'bread', name: 'the lightest loaf', at: [21.75, 2.10, -10.1], back: 6, r: 2.6 }); if (!this.kiteGone) put({ n: 'kite', at: [-20.0, 9.3, -15.4], pitch: -.9, yaw: .5, size: 1.5, r: 2.6 }); if (!this.turbanGone) put({ n: 'turban', at: [3.6, 9.52, -15.8], roll: .12, r: 2.4 });
      put({ n: 'biscuit', at: [14.55, 5.32, -27.75], crumb: '#d9a765' });
    }
    { const Q = W.Q, B = W.px.book, c = Q.chess, f = Q.rose; B.visible = false; put({ n: 'elephant', name: 'the white elephant', at: [c[0] + .10, c[1] + .335, c[2] - .10], yaw: .8, size: .62, back: 50, crumb: '#f6ecd2', then: () => first('elephant', [['Zayd', 'He’s eaten my *elephant!*', 'shock'], ['Zaki', '…Then it’s *his* turn.', 'calm']]) });
      put({ n: 'rose', at: [f[0] - .1, f[1] - .15, f[2] - .35], back: 90, crumb: '#cf2f40', then: () => first('rose', [['Noor', 'That’s quite all right. It was only the *best* one.', 'dry']]) });
      put({ n: 'book', name: 'the gatekeeper’s book', at: [B.position.x, B.position.y, B.position.z], yaw: .1, back: 60, crumb: '#f4ecd8', then: () => first('ledger', [['Daoud', 'He’s eaten *Tuesday!*', 'shock'], [T, 'Did anything happen on Tuesday?', 'worry'], ['Daoud', '…Now we’ll never know.', 'sad']]) }); }
    put({ n: 'fig', at: [-10.9, 5.26, -28.5], back: 25, crumb: '#7a4a6a', r: 2.2 }); put({ n: 'slipper', at: W.T.slipper.slice(0, 3), r: 2.2, up: 3, crumb: '#e6d8c8', then: () => say([[T, 'He says it needed the other one.', 'dry']]) });
    const bob = (o, x, z, y) => { o.bob = [x, z, y]; return o; }; bob(put({ n: 'lamp', at: [-16.5, .05, 3.4], r: 2.6, roll: .3, size: 1.2, crumb: '#cf9a3f', then: () => say([[T, 'Fulful! There might have been somebody *in* that!', 'shock'], [T, '…He says there’s more room where they are now.', 'dry']]) }), -16.5, 3.4, -.06);
    bob(put({ n: 'bottle', at: [30.4, .05, 3.0], r: 2.6, roll: 1.2, size: 1.3, crumb: '#9fd0c0', then: () => say([[T, 'There was a *message* in that!', 'shock'], [T, 'Fulful, what did it say?', 'worry']]).then(() => { G.sound.bleat(.12); }) }), 30.4, 3.0, .02);
    this.stocked = true;
  }
  carpet() {                                                                 // it only rises when Nuri looks away. So wait till he does
    if (this.rugThing) G_un(this); const { G } = this, F = G.folk; this.rugThing = G.thing({ label: 'Hop on the carpet', near: () => V.copy(F.rug.position).clone(), r: 2.4, y: 3, when: () => F.rugY > .55 && F.rug.visible && !F.rugOut && !G.player.swim, go: () => this.board() });
  }
  board() {
    const { G } = this, { W, player: P, goat: g, tamra, folk: F, sound } = G, R = F.rug; const both = P.ride || (g.ground === W.ground && hypot(g.pos.x - P.pos.x, g.pos.z - P.pos.z) < 9); P.unride(); F.rugOut = true; R.add(tamra.root); tamra.root.position.set(0, .03, .28); tamra.root.rotation.set(0, 0, 0); tamra.act = 'fly'; tamra.speed = 0; tamra.air = 0; tamra.lookAt = null; tamra.face.set('glad'); P.body.yaw = 0; if (both) { g.hot = g.float = 0; g.mode = 'show'; R.add(g.b.root); g.b.root.position.set(0, .0, -.42); g.b.root.rotation.set(0, 0, 0); g.b.act = 'lie'; g.b.speed = 0; g.b.air = 0; g.b.lookAt = null; g.b.face.set('shock'); wait(2.5).then(() => g.b.face.set('dry')); }
    sound.whoosh(.12); sound.sparkle(6, 76); G.lineId++; G.stage.clear(); G.mode = 'fly'; const f = G.fly = new Flight(G, { g: R, v: 8.4, turn: 1.55, climb: 5.2, size: .95, low: .9, top: 30, home: [-8, -2, 62], dist: 5.4, look: .95, label: 'Hop off', stepped: dt => { if (f.skim && random() < dt * 14) W.puff(V.copy(f.p).setY(.15), { n: 1, size: .5, up: .8, d: .6, spread: 1.2 }); W.windH = f.h; W.wantWind = .25 + .6 * smooth(8, 12, f.sp); },
      done: () => { G.mode = 'walk'; G.fly = null; W.windH = null; W.wantWind = 0; const v = f.vel.clone(); P.place(W.ground, f.p.x, f.p.z, f.h, f.p.y + .1); P.grounded = false; P.jumped = true; P.vel.copy(v).multiplyScalar(.6); P.vel.y = 3.2; P.airT = .3; tamra.act = 'idle'; g.b.root.rotation.set(0, 0, 0); if (both) { g.ground = W.ground; W.ground.group.add(g.b.root); g.pos.copy(P.pos); g.b.act = 'idle'; g.mode = 'follow'; P.ride = g; g.mode = 'ride'; } P.sync(); G.shored && G.shore(); sound.whoosh(.08); this.homing(f); } }); f.vy = 2.6; f.sp = 3;
    const N = F.list.nuri; wait(3).then(async () => { if (G.mode !== 'fly') return; await this.aside([['Nuri', 'Has anybody seen—', 'worry']]); await wait(6); if (G.mode === 'fly') await this.aside([['Nuri', 'No. It’ll be under the others.', 'calm']]); });
  }
  homing(f) { const { G } = this, F = G.folk, R = F.rug, a = R.position.clone(), h0 = R.rotation.y, b = new THREE.Vector3(...F.rugAt), D = a.distanceTo(b), S = max(1.6, D / 13); let t = 0; until(dt => { t += dt; const k = smooth(0, 1, t / S); R.position.lerpVectors(a, b, k); R.position.y += sin(k * PI) * (3 + D * .10); const d = (atan2(b.x - a.x, b.z - a.z) - h0 + 9 * PI) % (2 * PI) - PI; R.rotation.set(0, h0 + d * smooth(0, .3, k) * (1 - smooth(.85, 1, k)) + 0, sin(t * 3) * .12 * (1 - k)); if (k >= 1) { F.rugOut = false; F.rugY = .2; } return k >= 1; }).then(() => { if (!this.told && hypot(G.player.pos.x - b.x, G.player.pos.z - b.z) < 14) { this.told = 1; this.aside([['Nuri', 'There. You see? Hasn’t moved.', 'proud']]); } }); }
  tick(dt) {
    const { G } = this, P = G.player, F = G.folk; this.t += dt; for (const o of G.appetite.list) if (o.bob && !o.gone) { const [x, z, y] = o.bob; o.g.position.set(x + sin(this.t * .3) * .3, height(x, z) + y, z + cos(this.t * .23) * .3); o.g.rotation.y += dt * .15; }
    if (G.mode !== 'walk' || !P.ride || P.pace < 6 || P.ground !== G.W.ground) return;
    for (const n in F.list) { const q = F.list[n], d = F.near(q); if (d > 2.9 || q.hidden || q.talk || q.stare || q.keep || q.sits || n === 'camel' || (q.yard ?? q.inner) && G.pocket.hushed || this.t < (this.cool[n] || 0)) continue; this.cool[n] = this.t + 14; const act = q.p.act; if (n !== 'idris' && n !== 'porter') { q.p.act = 'gasp'; q.keep = true; q.p.face.set('shock'); wait(1.3).then(() => { q.keep = false; if (q.p.act === 'gasp') q.p.act = act; }); } if (!G.scripted && !G.chatting && !G.quiet && this.t - (this.last || -9) > 4 && YELP[n]) { this.last = this.t; const i = q.y_ = ((q.y_ ?? -1) + 1) % YELP[n].length; G.say(q.name, YELP[n][i], n === 'zuzu' ? 'glad' : 'shock', { secs: 2 }); } break; }
  }
}
const G_un = m => { m.G.unthing(m.rugThing); m.rugThing = null; };
