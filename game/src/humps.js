// The part of the camel was played by a goat, with a girl on it, between a lamp and a bedsheet. It goes where you go; and somebody
// who can't see it, because she's got her back to it, tells everybody what it does.
import * as THREE from 'three';
import { Show, GAP } from './shades.js';
import { damp, dampAng, clamp } from './body.js';
const { sin, cos, PI, abs, atan2, sign, random } = Math, TAU = PI * 2, H = PI / 2, V = new THREE.Vector3(), MID = (GAP[0] + GAP[1]) / 2, FAR = 3.1, FEET = -.043;
export class Humps {
  // z: where the sheet is. tell(what): something's happened. late(dt): what else there is to do before the light's drawn
  constructor(G, b, z, { tell, late, x = 0 } = {}) {
    const { tamra: T, goat } = G; Object.assign(this, { G, b, z, tell, more: late, x, v: 0, y: 0, vy: 0, side: 1, yaw: H, t: 0, flap: true, label: '', on: true, still: 0, run: 0, walked: 0, gone: 0, idle: 0, auto: 0, p: new THREE.Vector3(), said: {} }); this.show = new Show(G.r); this.show.cast(T.root, goat.b.root); b.at(V); this.L = V.clone(); this.D = z - V.z; this.p.set(V.x, 5.2, z);
    // (they do it a long way off, under everything, where nobody can see how it's done)
    this.at = new THREE.Vector3(-8, -60, -40); goat.mode = 'off'; goat.b.lookAt = T.lookAt = null; for (const r of [T.root, goat.b.root]) { r.removeFromParent(); G.W.scene.add(r); r.scale.setScalar(1); r.visible = true; r.rotation.order = 'YXZ'; } T.act = 'ride'; T.rs = 0; this.pace0 = b.pace; b.pace = 0; this.pose(1 / 30); this.draw();
  }
  get a() { return atan2(this.x, this.D); }
  told(k) { const n = this.said[k] = (this.said[k] || 0) + 1; this.tell?.(k, n - 1); }
  step(dt, ix, iy, I) {
    this.t += dt; const up = this.y > 0 || this.vy > 0; if (!this.on) ix = this.to === undefined || abs(this.to - this.x) < .12 ? 0 : clamp((this.to - this.x) * 1.1, -.7, .7); this.idle = abs(ix) > .1 || I.jump ? 0 : this.idle + dt; if (this.idle < .1) this.auto = 0;
    // left to himself he gets bored, and goes for a walk
    if (this.on && this.idle > 4.4) { this.auto = this.auto || (this.x > 0 ? -1 : 1); if (this.x * this.auto > 1.3) this.auto *= -1; ix = this.auto * .62; if (random() < dt * .22 && !up) this.hop(); }
    const w = clamp(ix * 1.2, -1, 1) * 2.0; this.v = damp(this.v, w, up ? 1.8 : 6, dt); this.x += this.v * dt; if (abs(this.x) > 3.0) { this.x = sign(this.x) * 3.0; this.v *= -.2; } if (this.on && I.jump && !up) this.hop();
    if (up) { this.vy -= 8.4 * dt; this.y += this.vy * dt; if (this.y <= 0) { this.y = this.vy = 0; this.G.goat.b.squash(-1.8); this.G.tamra.squash(-1.2); this.G.sound.pat?.(.14); } }
    const sp = abs(this.v), s = sp > .35 ? sign(this.v) : this.side; if (s !== this.side) { this.side = s; if (this.walked > .5) this.told('turn'); this.walked = 0; }
    if (sp > .35) { this.walked += dt; this.still = 0; if (this.walked > .25 && !this.said.walk) this.told('walk'); if (sp > 1.35) { if ((this.run += dt) > .7 && !this.ran) { this.ran = 1; this.told('run'); } } } else { this.run = this.ran = 0; if (!up && (this.still += dt) > 2.4 && this.still - dt <= 2.4) this.told('still'); }
    const g = abs(this.x) > 2.55 ? 1 : abs(this.x) < 1.9 ? 0 : this.gone; if (g !== this.gone) { this.gone = g; this.told(g ? 'off' : 'on'); } this.pose(dt); this.G.player.wp.copy(this.p);
  }
  hop() { this.vy = 2.75; this.y = .001; this.G.goat.b.squash(1.6); this.G.sound.boing?.(); this.told('jump'); this.still = 0; }
  pose(dt) {
    const { G } = this, { tamra: T, goat } = G, b = goat.b, r = b.root, sp = abs(this.v) * FAR / this.D * 1.35, up = this.y > 0; this.yaw = dampAng(this.yaw, this.side * H, 9, dt); r.position.copy(this.at); r.position.y += this.y; const k = up ? clamp(-this.vy * .05, -.3, .3) : 0; r.rotation.set(k, this.yaw, 0); b.speed = up || sp < .2 ? 0 : sp; b.air = up ? 1 : 0; b.vy = this.vy; b.act = 'idle';
    const h = goat.seat(); T.root.position.set(r.position.x + sin(this.yaw) * sin(k) * h, r.position.y + cos(k) * h, r.position.z + cos(this.yaw) * sin(k) * h); T.root.rotation.set(k, this.yaw, 0); T.yaw = this.yaw; T.speed = T.air = 0; T.act = 'ride'; T.rs = damp(T.rs || 0, clamp(sp / 8) * (up ? .35 : 1), 6, dt); T.rp = b.phase; T.ru = damp(T.ru || 0, b.air, 8, dt); T.rf = 0;
  }
  // everybody on the paper goes with them. They're all on the same bit of paper
  draw() { const { b } = this, a = this.a, O = this.at; b.way = a / TAU - MID; this.G.tamra.root.updateMatrixWorld(true); this.G.goat.b.root.updateMatrixWorld(true); V.set(O.x - sin(a) * FAR, O.y - FEET * FAR, O.z - cos(a) * FAR); b.picture = this.show.draw(this.G.W.scene, V, -b.way, b.lo, b.hi); }
  late(dt) { this.draw(); this.more?.(dt); }
  off() { this.b.picture = null; this.b.pace = this.pace0; this.show.dispose(); }
}
