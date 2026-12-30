// What came home with the fourth lamp: a very large neighbour. He's far enough out to be scenery and near enough to talk to,
// so long as you don't mind who else hears. He has the light model (art/farhim.py); the one you can walk about on is giant.js.
//   At sunrise he says good morning, and the street says it back. They'd got used to doing without, over there.
import * as THREE from 'three';
import { model } from './world.js';
import { painted, sparks, glow } from './paint.js';
import { sea } from './sea.js';
import { COL, PITCH } from './folk.js';
import { smooth } from './body.js';
const { sin, cos, PI, hypot, max, random } = Math, TAU = PI * 2, v3 = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z), V = v3(), M = 'Mishmish', T = 'Tamra', ALL = 'Everybody';
const AT = [-210, 150, .626], SUNUP = 6.02, BED = 21.95, loud = (who, t, m, k = 1) => [who, t, m, { loud: 1, vol: k }];
const MORNING = [
  [loud(M, '*GOOD MORNING!*', 'glad'), loud(ALL, '*GOOD MORNING!*', 'glad'), ['Idris', '…It *was* going to be.', 'dry']],
  [loud(M, '*GOOD MORNING!*', 'glad'), loud(ALL, '*GOOD MORNING!*', 'glad'), loud(M, '*…IS IT?*', 'worry'), loud(ALL, '*YES!*', 'glad')],
  [loud(M, '*GOOD MORNING!*', 'glad'), loud('Amina', '*FIVE MORE MINUTES!*', 'cross'), loud(M, '*…GOOD MORNING IN FIVE MINUTES!*', 'happy')],
  [loud(M, '*GOOD MORNING!*', 'glad'), loud(ALL, '*GOOD MORNING!*', 'glad'), loud('Halima', '*BREAD’S UP!*', 'glad'), loud(M, '*IS THERE A BIG ONE?*', 'wonder')],
  [loud(M, '*GOOD MORNING!*', 'glad'), loud(ALL, '*GOOD MORNING!*', 'glad'), [T, 'He’s got *nineteen years* of them saved up.', 'happy']],
];
const NIGHT = [[loud(M, '*Good night!*', 'calm', .6), loud(ALL, '*Good night!*', 'calm', .5)], [loud(M, '*Good night! I’m only going to LIE here!*', 'happy', .6)], [loud(M, '*Good night! …Who’s SNORING?*', 'wonder', .6), [T, '…*He* is.', 'dry']]];
// three of them come over in the afternoons, to practise
const KIDS = { nagham: [-11.60, -.14], nadim: [-10.85, -.16], hams: [-10.15, -.14] }, FROM = 14.6, TILL = 18.6;
const TALK = [
  [['Nagham', 'You can just *say* things here.', 'wonder'], [T, 'What have you said so *far?*', 'happy'], loud('Nagham', '*PLUMS!*', 'proud')],
  [['Nadim', 'I bumped into a *pot.*', 'proud'], [T, 'What *happened?*', 'wonder'], ['Nadim', '*Nothing!* The man said *“mind the pot.”*', 'glad']],
  [['Hams', 'That lady’s *singing.*', 'wonder'], [T, 'She always does. At the *washing.*', 'calm'], ['Hams', 'On *purpose?*', 'wonder']],
  [[T, 'How do you get *over* here?', 'wonder'], ['Nagham', 'He puts us down.', 'calm'], ['Hams', 'With his *finger.*', 'proud']],
  [['Nadim', 'We played *statues* with your lot.', 'happy'], [T, 'Who *won?*', 'wonder'], ['Hams', '*Won?*', 'dry'], ['Nagham', 'They *blink.*', 'dry']],
];
export class Bay {
  constructor(G) { this.G = G; this.t = 0; this.n = {}; this.said = -1; this.nighted = -1; this.kids = []; }
  async open(lamps) {
    this.live = lamps > 3; if (!this.live) return this.show(false); if (this.g) return this.show(true); if (this.coming) return; this.coming = 1; const { G } = this, A = await model('farhim'), g = this.g = new THREE.Group(), own = { lampsOn: this.on = { value: 7 }, lampsOff: { value: -99 }, winK: this.win = { value: .16 } };
    for (const [i, o] of [...A.scene.children].entries()) { o.material = painted({ sway: 0 }); Object.assign(o.material.uniforms, own); o.castShadow = o.receiveShadow = false; g.add(o); } g.position.set(AT[0], 0, AT[1]); g.rotation.y = AT[2];
    const L = A.marks.lamps, s = this.many = sparks(L.length, .25), c = new THREE.Color(); L.forEach((p, i) => { c.set(['#ffb04e', '#ffc36a', '#ff9c40'][i % 3]); s.pos.set(p, i * 3); s.col.set([c.r, c.g, c.b], i * 3); s.k[i] = .7 + .5 * ((i * 37 % 10) / 10); }); s.mesh.geometry.setDrawRange(0, L.length); g.add(s.mesh, this.warm = glow('#ff9a45', 74, 0)); this.warm.position.set(0, 24, 0);
    { const b = A.marks.bulk, q = atob(b.d), a = Uint8Array.from(q, x => x.charCodeAt(0)), t = this.foam = new THREE.DataTexture(a, b.nx, b.nz, THREE.RedFormat); t.magFilter = t.minFilter = THREE.LinearFilter; t.unpackAlignment = 1; t.needsUpdate = true; this.box = [b.x0, b.z0, 1 / (b.nx * b.cell), 1 / (b.nz * b.cell)]; }
    COL[M] ??= '#ffc48a'; PITCH[M] ??= .2; G.W.scene.add(g); this.coming = 0; this.show(this.live); this.visit().catch(e => console.error(e));
  }
  show(on) { if (!this.g) return; this.g.visible = on; if (on) { sea.bulkT.value = this.foam; sea.bulkO.value.set(...this.box); sea.bulkB.value.set(AT[0], AT[1], sin(AT[2]), cos(AT[2])); } else sea.bulkB.value.set(1e5, 1e5, 0, 1); for (const q of this.kids) q.root.visible = false; }
  away() { if (this.live) { this.live = 0; this.show(false); } }
  next(k, L) { const i = this.n[k] = (this.n[k] ?? -1) + 1; return L[i % L.length]; }
  // ---------------------------------------------------------------- the children
  async visit() {
    const { G } = this, { people } = await import('./hush.js'); await people(G); const me = this; this.kids = Object.entries(KIDS).map(([n, [x, z]]) => { const p = G.make.person(n, { act: 'sitEdge', townlit: true }); G.W.scene.add(p.root); p.root.position.set(x, 1.30, z); p.edge = .04 - z; p.root.rotation.y = 0; p.root.visible = false; p.face.set('happy'); p.n = n; p.near?.(true); return p; });
    G.thing({ stay: 1, label: 'Sit in on it', pri: .7, r: 2.6, y: 2, near: () => V.set(-10.8, 1.2, -.9).clone(), when: () => me.here && !me.busy && G.chapter === 8 && G.street?.free() && !G.player.ride && !G.player.seated && !G.chatting, go: () => me.chat().catch(e => console.error(e)) });
  }
  async chat() { this.busy = 1; const { G } = this; for (const p of this.kids) G.guests[p.n[0].toUpperCase() + p.n.slice(1)] = p; try { await G.street.aside(this.next('kids', TALK), { aside: 1 }); } finally { this.busy = 0; } }
  tick(dt) {
    const { G, g } = this; if (!g || !this.live) return; const t = this.t += dt, h = G.life.h, day = G.life.days, P = G.player.wp, out = !G.in.at; g.position.y = -cos(t / 10 * TAU) * .24; g.visible = out || !G.in.at; this.on.value = h > 17.5 || h < 5.6 ? 7.4 : 6; this.win.value = h > 19 || h < 1 ? 1 : .3; const dark = max(smooth(18.4, 19.6, h), smooth(5.6, 4.8, h)); this.many.mesh.visible = dark > .01; const off = max(0, G.camera.position.distanceTo(g.position) - 110), u = this.many.mesh.material.uniforms; u.px.value = G.W._lm.uniforms.px.value * (.8 + off / 95); u.far.value = 300 + off * 5; this.warm.material.opacity = .30 * smooth(40, 160, off) * dark;
    if (h > SUNUP && h < SUNUP + .5 && this.said !== day && out && G.street?.free() && !G.chatting && !G.scripted) { this.said = day; G.sound.gull?.(); G.street.aside(this.next('up', MORNING), { aside: 1 }); }
    if (h > BED && h < BED + .5 && this.nighted !== day && out && G.street?.free() && !G.chatting && !G.scripted) { this.nighted = day; G.street.aside(this.next('bed', NIGHT), { aside: 1 }); }
    const here = this.kids.length && h > FROM && h < TILL && out; if (!here !== !this.here && (!this.kids.length || hypot(P.x + 10.8, P.z + .3) > 24 || G.in.at)) this.here = here; for (const [i, p] of this.kids.entries()) { const on = !!this.here && out; p.root.visible = on; if (!on) continue; const d = hypot(P.x - p.root.position.x, P.z - p.root.position.z); if (d > 45) { p.root.visible = d < 90; } p.near?.(d < 14); if (!this.busy && (p.mood_ = (p.mood_ ?? i) - dt) < 0) { p.mood_ = 3 + random() * 4; p.face.set(['happy', 'glad', 'wonder', 'calm'][random() * 4 | 0]); } p.lookAt = this.busy || d < 3 ? G.player.head ?? null : null; p.tick(dt); }
  }
}
