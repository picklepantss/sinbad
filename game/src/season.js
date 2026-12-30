// Seven lamps, seven adventures. The first is the voyage it all began with. Each of the others starts from a town that has
// gone on living in the meantime, and ends with one more light in the lighthouse.
//   season.lamps     how many are home        season.next    the adventure that's waiting, or 0      season.run(n)   have it
//   An adventure is a file: invite(G) says where in the town it begins and what people say about it, and parts is a list of
//   scenes, each of which can set itself up from nothing, so that you can stop in the middle and carry on tomorrow.
import * as THREE from 'three';
import { wait, until } from './stage.js';
import { away, town } from './living.js';
const { hypot, max, min, sin, cos, PI, abs } = Math, V = new THREE.Vector3(), v3 = (x, y, z) => new THREE.Vector3(x, y, z), T = 'Tamra', S = 'Sitti';
export const TALES = [null,
  { ar: 'الجزيرة ذات الرُّكَب', en: 'The Island|With Knees' },
  { ar: 'السوق تحت المدّ', en: 'The Market|Under the Tide' },
  { ar: 'الجنّي الذي لا يخرج', en: 'The Jinni Who|Wouldn’t Come Out' },
  { ar: 'المدينة الهامسة', en: 'The City|That Whispers' },
  { ar: 'القبطان الذي لم يَضِع', en: 'The Captain Who|Wasn’t Lost' },
  { ar: 'حديقة الظلال المُعارة', en: 'The Garden of|Borrowed Shadows' },
  { ar: 'أقصر طريق', en: 'The Shortest|Way' }];
const MADE = 5, NTH = ['', 'First', 'Second', 'Third', 'Fourth', 'Fifth', 'Sixth', 'Last'], COUNT = ['No lamps', 'One lamp', 'Two lamps', 'Three lamps', 'Four lamps', 'Five lamps', 'Six lamps', 'Seven lamps'], LEFT = ['', 'One', 'Two', 'Three', 'Four', 'Five', 'Six'];
export const nameOf = (n, br = '<br>') => TALES[n].en.replace('|', br);
export const cardOf = n => `<span lang="ar" dir="rtl">${TALES[n].ar}</span>${nameOf(n)}`;
const file = n => import(`./ep${n}.js`);
export class Season {
  constructor(G) { this.G = G; this.spot = null; this.off = 0; this.t = 0; }
  get lamps() { const s = this.G.save.get(); return s.lamps || (s.home ? 1 : 0); }
  get next() { const n = this.lamps + 1; return n > 1 && n <= MADE ? n : 0; }
  // ---------------------------------------------------------------- on the title page
  // seven little lamps. The lit ones are stories you can have again, and the one that glimmers is the one you haven't had yet
  title(row, cap, [st, ct, lv], begin) {
    const { G } = this, s = G.save.get(), mid = s.chap > 1 && s.chap < 8 || s.chap === 1 && s.caught, on = s.tale?.n || 0, { lamps, next } = this; let sel = 0; row.hidden = cap.hidden = false; ct.hidden = true; const L = [];
    const pick = n => { sel = n; L.forEach((b, i) => b.setAttribute('aria-pressed', i + 1 === n)); cap.innerHTML = n ? n <= lamps || n === next ? `<span lang="ar" dir="rtl">${TALES[n].ar}</span>${nameOf(n, ' ')}` : 'Still out there somewhere.' : ''; const ok = n && (n <= lamps || n === next); st.hidden = !ok; if (ok) st.textContent = on === n || n === 1 && mid ? 'Carry on' : n === next ? 'Set out' : 'Once more'; };
    for (let n = 1; n < 8; n++) { const b = document.createElement('button'); b.className = n <= lamps ? 'lit' : n === next ? 'next' : ''; b.setAttribute('aria-label', n <= lamps || n === next ? nameOf(n, ' ') : 'A lamp that hasn’t come home yet'); b.innerHTML = '<svg viewBox="0 0 24 34" aria-hidden="true"><path class="g" d="M7.500 12 12 8.500 16.500 12 18.500 20 14.500 27h-5L5.500 20z"/><path class="l" d="M12 1.500v3M9.500 8.500a2.500 2.500 0 1 1 5 0M7.500 12 12 8.500 16.500 12 18.500 20 14.500 27h-5L5.500 20zM5.500 20h13M12 8.500V27M9.500 30.500h5"/></svg>'; b.onclick = () => pick(n); L.push(b); row.append(b); }
    pick(on || (mid ? 1 : next)); st.onclick = () => { if (sel === 1) { if (mid) G.resume = 1; else G.save.set({ caught: 0 }); return begin(mid ? s.chap : 1); } G.resume = on === sel ? 1 : 0; begin(7 + sel); }; const first = on || mid || next; (first ? [st, lv] : [lv, st]).forEach((b, i) => { b.parentNode.append(b); b.classList.toggle('again', i > 0); });
  }
  // ---------------------------------------------------------------- in the town
  // Fulful ate the map, so he knows. Stand about for a moment and he trots off a little way and points
  async open() {
    this.off = 0; this.spot?.off?.(); this.spot = null; const { G } = this, n = this.n = this.next; if (this.D) { G.unthing(this.D); this.D = null; } if (!n) return; const m = await file(n); if (this.n !== n || G.chapter !== 8) return; const s = this.spot = m.invite(G), me = this; this.at = v3(...s.at); this.said = 0;
    this.D = G.thing({ stay: 1, get label() { return typeof s.label === 'function' ? s.label() : s.label; }, near: () => me.at, r: s.r || 2.4, y: s.y || 2.4, pri: 1.6, when: () => me.spot === s && G.chapter === 8 && !G.player.ride && (!s.when || s.when()), go: () => { me.off = n; } });
  }
  tick(dt) {
    const { G } = this, s = this.spot, P = G.player, g = G.goat; if (!s) return; s.tick && s.tick(dt); this.t -= dt; const near = hypot(P.wp.x - this.at.x, P.wp.z - this.at.z), out = !G.in.at && P.ground === G.W.ground && !P.ride && !P.swim && !P.seated && !G.scripted && !G.chatting && g.mode === 'follow' && !(g.hot > 0) && !(g.float > 0) && G.life?.ways;
    if (this.way && (!out || P.idle < .3 && near > 4 || (this.show -= dt) < 0)) { g.route = null; this.way = 0; this.t = near < 14 ? 4 : 40; }
    if (!this.way && out && P.idle > 1.1 && this.t < 0) { const p = G.life.ways.path(P.wp.x, P.wp.y, P.wp.z, ...s.at); this.t = 6; if (p) { g.route = p.P.length > 3 ? p.P.map(q => [q[0], q[1], q[2]]) : [[...s.at], [...s.at]]; g.goal = s.goal || s.at; this.way = 1; this.show = near < 6 ? 1e9 : 9; } }
    if (near < (s.near || 9) && !this.said && out && s.says && G.street?.free() && P.grounded) { this.said = 1; G.street.aside(s.says(), { aside: 1 }); }
  }
  // for anybody who'd like to know what to do next. There's always something; it needn't be done now
  aim() { const { G } = this, s = this.spot; if (G.chapter !== 8 || G.player.locked) return null; if (s) { const near = hypot(G.player.wp.x - this.at.x, G.player.wp.z - this.at.z) < (s.r || 2.4) + 1; return this.here ??= { text: () => this.near ? s.aim?.[1] || s.D?.label || 'Press the button to begin' : `Next adventure: ${s.aim?.[0] || 'follow the hoofprints'}`, at: () => this.at }, this.near = near, this.here; } if (this.next) return null; /* (it's on its way) */ return this.done ??= { text: 'Nothing you have to do today. Knock on any door, or talk to anybody' }; }
  // for a bird who's been asked
  hint() { const h = this.tips?.() || this.spot?.hint; return h ? h[(this.hinted = (this.hinted ?? -1) + 1) % h.length] : null; }
  // ---------------------------------------------------------------- having one
  async run(n) {
    const { G } = this, m = await file(n), sv = G.save.get().tale, k0 = G.resume && sv?.n === n ? sv.k : +G.part || 0; G.resume = 0; G.part = null; this.spot?.off?.(); this.spot = null; this.way = 0; G.goat.route = null; this.tale = n;
    for (let k = min(k0, m.parts.length - 1); k < m.parts.length; k++) { { const was = G.save.get().tale; G.save.set({ tale: { ...(was?.n === n ? was : {}), n, k } }); } this.tips = null; G.aim(); G.things = G.things.filter(t => t.stay); G.extra = null; await m.parts[k](G, k === k0); }
    this.tale = 0; this.tips = null; const t = G.save.get().town || {}; G.save.set({ tale: null, lamps: max(n, this.lamps), home: 1, chap: 8, town: { ...t, h: 5.2, day: (t.day || 0) + 1, woke: 1 } }); this.fresh = n; return 8;
  }
  // The last minute of every one of them: up on the gallery, one more of them where it belongs, and the light going out over the sea
  async home(n, lines = [], o = {}) {
    const { G } = this, { W, player: P, goat, cam: C, stage, tamra, folk, sound, talk } = G, tall = G.camera.aspect < 1, st = folk.list.sitti, at = v3(...W.T['lamp' + (n - 1)].slice(0, 3)), day = (G.save.get().town || {}).day || 0;
    G.lock(true); G.quiet = true; P.unride(); goat.hot = goat.float = 0; if (!stage.wipeEl || stage.r > 10) await stage.iris(false, .7); away(G); await town(G, 21.6, day, { still: 1, whole: 1 }); W.lit = n - 1; G.townOn = true; G.mode = 'walk'; W.star.g.visible = false; P.place(W.ground, -61.1, 20.6, PI - .1, 16.9); goat.place(W.ground, tall ? -60.4 : -60.0, tall ? 21.1 : 20.75, PI + .3, 16.9); goat.stay('idle', PI + .3);
    st.L && (st.L.held = 'story', st.L.legs = [], st.L.in = null); Object.assign(st, { hidden: false, away: false, sits: false, x: tall ? -61.75 : -62.0, y: 16.9, z: tall ? 20.95 : 20.55, yaw: PI - .35, r: 0 }); st.p.act = 'folded'; st.p.face.set('calm'); tamra.act = 'show'; tamra.face.set('proud'); G.focus = v3(-61, 18, 19); const s = W.star; s.dim = .8; s.bob = .04; s.at(() => tamra.b.handR.o.getWorldPosition(v3(0, 0, 0)).add(V.set(tall ? -.02 : .10, tall ? .05 : .13, 0))); s.k = .7; if (tall) s.vis = .68; sound.play('home');
    C[tall ? 'tall' : 'cut']([-60.85, 18.2, 18.75], [-61.05, 17.82, 20.8], [-60.9, 18.2, 18.55], [-61.05, 17.86, 20.8], 9, tall ? 72 : 52); for (const p of [tamra, st.p]) p.lookAt = at.clone(); await stage.iris(true, .7); await wait(.6); if (lines.length) await talk(lines); await s.fly(() => at.clone().setY(at.y + .1), 1.5, .9); s.vis = 0; s.bob = undefined; W.lit = n; W.beamA = 2.4; s.g.visible = false; sound.sparkle(9, 74); sound.stab(2); tamra.act = 'waveBig'; tamra.face.set('glad'); goat.b.face.set('bliss'); await wait(1.5); if (o.after) await talk(o.after); if (o.then) await o.then({ st, tall });
    tamra.lookAt = st.p.lookAt = null; W.beamA = .35; if (o.view) await o.view(); else { if (tall) C.tall([-101, 6, 58], [-56, 15.5, 19], [-96, 6.5, 66], [-54, 15.5, 20], 12, 44); else C.cut([-92, 7, 74], [-30, 11, 24], [-80, 7, 82], [-24, 11, 26], 12, 44); sound.play('walk'); await wait(2.4); }
    await stage.card(n < 7 ? `End of the<br>${NTH[n]} Voyage<small>${COUNT[n]} home. ${LEFT[7 - n]} to go.</small>` : 'The End', 4.8); await stage.iris(false, .8); if (st.L) st.L.held = 0; st.r = 2.4; tamra.act = 'idle'; tamra.face.set('calm'); G.lock(false); G.quiet = false; away(G);
  }
}
