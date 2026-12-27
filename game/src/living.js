// After the voyage: the town, and every day after that. Nobody has to do anything.
import * as THREE from 'three';
import { Life } from './life.js';
import { Visits } from './visits.js';
import { Circle } from './circle.js';
import { sea } from './sea.js';
import { wait, until } from './stage.js';
const { PI } = Math;
export async function living(G) {
  const { W, player: P, goat, cam: C, stage, tamra, folk, sound } = G, c = W.crab; G.mode = 'walk'; G.townOn = true; G.lock(true); G.life ??= new Life(G); await G.life.start(G.day0 ?? 5.6); G.visits ??= new Visits(G); G.circle ??= new Circle(G); G.extra = dt => { G.visits.tick(dt); G.circle.tick(dt); };
  G.market.stock(false); G.market.carpet(); W.lit = 1; W.star.g.visible = false; c.g.position.set(12, 0, 64); c.g.rotation.y = PI; c.rise = c.wantRise = 0; sea.isle.value.set(12, 64, 30, 1); c.wantOpen = 0; W.dhowAt = [58, 24, PI * .5 + .3, 0]; W.boat.held = false; Object.assign(W.boat, { x: 13.2, z: 11.2, h: 0, v: 0 }); goat.b.face.map = 1; if (G.lampMesh) G.lampMesh.visible = false; tamra.over = null; tamra.act = 'idle'; tamra.face.set('calm'); tamra.lookAt = null;
  P.place(W.ground, -52.6, 23.2, 1.9, 1.4); goat.place(W.ground, -51.6, 24.4, 1.6, 1.4); goat.route = null; goat.follow(); C.free(); C.yaw = 1.9; C.pitch = .12; C.at.copy(P.wp).y += 1.1; G.quiet = false; G.free = true; sound.play('town'); G.lock(false); await stage.iris(true, 1.1); await until(() => false);
}
