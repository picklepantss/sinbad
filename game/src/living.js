// After the voyage: the town, and every day after that. Nobody has to do anything.
import * as THREE from 'three';
import { Life } from './life.js';
import { Visits } from './visits.js';
import { Circle } from './circle.js';
import { Street } from './passing.js';
import { FORTH } from './days.js';
import { Hours } from './hours.js';
import { Tag } from './tag.js';
import { Wander } from './wander.js';
import { Trays } from './trays.js';
import { Together } from './together.js';
import { Yard } from './yard.js';
import { Harbour } from './harbour.js';
import { Simsima } from './bird.js';
import { Rod } from './rod.js';
import { Sill } from './sill.js';
import { Bay } from './bay.js';
import { Berth } from './berth.js';
import { Friends } from './friends.js';
import { sea } from './sea.js';
import { wait, until } from './stage.js';
const { PI, sin, cos, max } = Math;
// whoever has been up all night is having supper by the sea when you first come out of the door
const FIRST = [['ghali', 'cups'], ['badr', 'cups'], ['yunus', 'pots']];
// The town going on by itself, whatever the story happens to be doing. Every door in it answers, from the first minute to
// the last.   still: the clock waits (whole: but nothing's missing).   night: the story has borrowed half of them, and will give them back
export async function town(G, h, day = 0, o = {}) {
  G.life ??= new Life(G); await G.life.start(h, day, o); G.visits ??= new Visits(G); G.circle ??= new Circle(G); G.street ??= new Street(G); G.hours ??= new Hours(G); G.tag ??= new Tag(G); G.wander ??= new Wander(G); if (!o.night && (!o.still || o.whole)) { G.rod ??= new Rod(G); G.together ??= new Together(G); G.yard ??= new Yard(G); G.harbour ??= new Harbour(G); const n = o.shy ? 0 : G.season.lamps || 1; G.yard.stage(max(1, n)); G.harbour.stage(n); if (n > 1) Sill.on(G).then(s => s.stage(n)).catch(e => console.error(e)); }
  G.about = dt => { G.visits.tick(dt); if (!o.night) G.circle.tick(dt); if (G.tame !== false && !o.night) { G.street.tick(dt); G.tag.tick(dt); G.trays?.tick(dt); G.together?.tick(dt); G.yard?.tick(dt); G.harbour?.tick(dt); G.friends?.tick(dt); G.bay?.tick(dt); G.berth?.tick(dt); } G.rod?.tick(dt); G.sill?.tick(dt); G.hours.tick(dt); G.wander.tick(dt); };
}
// and while there's nobody there to see it, it needn't
export function away(G) { G.about = null; if (!G.life?.on) return; G.life.on = false; G.street?.hush(); G.visits?.endCall(); G.friends?.away(); G.bay?.away(); G.berth?.away(); for (const n in G.folk.list) { const q = G.folk.list[n]; if (q.L && q.away) q.p.speed = 0; } }
// fetched while the title is up, so that nobody waits for it later
export function soon(G) { G.life ??= new Life(G); G.life.fetch().catch(() => {}); }
// who and what lies where in the harbour, now that there's an island in it
export function berths(G) {
  const { W, goat, tamra } = G, c = W.crab; G.market.stock(false); G.market.carpet(); W.lit = max(1, G.season.lamps); W.star.g.visible = false; c.g.position.set(12, 0, 64); c.g.rotation.y = PI; c.rise = c.wantRise = 0; c.speed = 0; sea.isle.value.set(12, 64, 30, 1); c.wantOpen = 0; W.dhowAt = [58, 24, PI * .5 + .3, 0]; W.boat.held = false; Object.assign(W.boat, { x: 13.2, z: 11.2, h: 0, v: 0 }); goat.b.face.map = 1; if (G.lampMesh) G.lampMesh.visible = false; tamra.over = null; tamra.act = 'idle'; tamra.face.set('calm'); tamra.lookAt = null;
}
export async function living(G) {
  const { W, player: P, goat, cam: C, stage, sound } = G, s = G.save.get().town || {}, fresh = !s.woke, noon = s.h > 7 && s.h < 17.5; G.mode = 'walk'; G.townOn = true; G.lock(true); G.life ??= new Life(G); G.life.dune = 1; await town(G, G.day0 ?? (fresh ? 5.2 : s.h ?? 5.2), s.day || 0);
  G.trays ??= new Trays(G); (G.friends ??= new Friends(G)).open(G.season.lamps).catch(e => console.error(e)); (G.bay ??= new Bay(G)).open(G.season.lamps).catch(e => console.error(e)); (G.berth ??= new Berth(G)).open(G.season.lamps).catch(e => console.error(e)); berths(G);
  hoopoe(G).catch(e => console.error(e)); P.place(W.ground, -54.4, 23.9, 1.9, 1.4); goat.place(W.ground, -54.2, 25.2, 1.6, 1.4); goat.route = null; goat.follow(); C.free(); C.yaw = 1.9; C.pitch = .12; C.at.copy(P.wp).y += 1.1; G.quiet = false; G.free = true; G.lock(false);
  if (G.part === 'out') { sound.play('town'); await stage.iris(true, 1.1); } else { if (fresh) G.visits.onOut = () => { G.visits.onOut = null; for (const [n, at] of FIRST) G.life.already(n, at); opening(G).catch(e => console.error(e)); }; await G.visits.wake(fresh ? { first: 1, day: 0 } : noon ? { nap: 1, h: s.h, day: s.day } : { day: (s.day || 0) + (s.h > 5.3 ? 1 : 0) }); }
  G.season.open().catch(e => console.error(e)); const n = await until(dt => { G.season.tick(dt); return G.season.off; }); G.lock(true); sound.play(null); await stage.iris(false, .9); G.street?.hush(); away(G); return 7 + n;
}
// she comes with you everywhere, once she's come at all. The first time, she falls out of the sky
export async function hoopoe(G) {
  const b = G.bird ??= new Simsima(G), P = G.player; if (b.here) return; await until(() => b.street_() && P.grounded); if (G.save.get().bird) { b.place(P.wp.x - sin(P.yaw) * 3 + 2, P.wp.y + 3.2, P.wp.z - cos(P.yaw) * 3, P.yaw); b.go('tamra'); b.met = 1; return; } let t = 0; await until(dt => (t += b.street_() ? dt : 0) > 4.5); await b.arrive();
}
// out of the door, on the first morning, and there it all is
async function opening(G) {
  const { cam: C, player: P, goat, stage, sound } = G, V = G.visits, tall = G.camera.aspect < 1, live = () => !V.at; await until(() => !V.busy); if (!live()) return; const a = P.wp.clone(), d = [.60, -.80], at = (f, s, y) => [a.x + d[0] * f - d[1] * s, y, a.z + d[1] * f + d[0] * s]; P.frozen = true; const [gx, , gz] = at(1.75, 1.5, 0); goat.goTo(gx, gz, 'idle', 2.5);
  tall ? C.tall(at(-6.4, 1.4, 3.5), at(40, 2.8, 9), at(-5.2, 1.2, 3.2), at(40, 2.8, 9), 7.5, 46) : C.cut(at(-6.4, 3.1, 3.1), at(40, 4.1, 7), at(-4.8, 2.9, 2.9), at(40, 4.1, 7.2), 7.5, 40); stage.card('<span lang="ar" dir="rtl">هنا لا يُقفل باب</span>Nobody<br>Locks a Door', 3.6, 'tale'); const [px, , pz] = at(1.7, .3, 0); await V.glide(px, pz, 1.15, 2.5); P.vel.set(0, 0, 0); P.yaw = 2.5; await wait(3.0); P.frozen = false; goat.follow(); C.free(); C.yaw = FORTH; C.pitch = .16;
}
