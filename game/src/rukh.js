// The Rukh, who is as wide as a street; her chick, who is afraid of the dark; and the nest they live in,
// on top of the sea arch, made of everything the sea has mislaid.
import * as THREE from 'three';
import { painted, cel, ink, glow } from './paint.js';
import { Ground } from './player.js';
import { damp, dampAng, clamp, smooth, lerp } from './body.js';
const { sin, cos, PI, min, max, abs, atan2, hypot, random } = Math, V = new THREE.Vector3(), V2 = new THREE.Vector3(), Q = new THREE.Quaternion(), Q2 = new THREE.Quaternion(), E = new THREE.Euler(), M = new THREE.Matrix4();
export const fires = { value: Array.from({ length: 5 }, () => new THREE.Vector4(0, 0, 0, 0)) };
const lit = m => { m.uniforms.fires = fires; return m; }, plain = (r, col, z = 1) => { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14, 0, PI * 2, 0, r), new THREE.MeshBasicMaterial({ color: col })); m.rotation.x = PI / 2; m.scale.setScalar(z); return m; };
// pieces, each hung from its own joint; tree says which joint hangs from which
function rig(self, gltf, marks, tree, width) {
  const g = self.g = new THREE.Group(), B = self.B = new THREE.Group(); g.add(B); const live = lit(cel({ defines: { FIRES: 5 } })), pen = ink({ width }), J = self.J = {}, src = {}; self.mat = live; for (const o of [...gltf.scene.children]) { src[o.name] = o; B.add(o); } g.updateMatrixWorld(true);
  for (const n in marks) { const h = J[n] = new THREE.Group(); h.position.set(...marks[n]); B.add(h); h.updateMatrixWorld(true); const o = src[n]; h.attach(o); o.material = live; o.castShadow = o.receiveShadow = true; o.frustumCulled = false; const p = new THREE.Mesh(o.geometry, pen); p.frustumCulled = false; o.add(p); } g.updateMatrixWorld(true);
  for (const [n, par] of tree) { J[par].attach(J[n]); } for (const n in J) { J[n].userData.p = J[n].position.clone(); } return J;
}
function eyes(J, par, at, r, iris) { return at.map(([x, y, z, turn]) => { const e = new THREE.Group(); J[par].add(e); e.position.set(x, y, z).sub(J[par].userData.w); const ball = new THREE.Mesh(new THREE.SphereGeometry(r, 26, 18), new THREE.MeshBasicMaterial({ color: '#fff6df' })), pup = new THREE.Group(); pup.scale.setScalar(r); const a = plain(iris[2], iris[0], 1.012), b = plain(iris[3], iris[1], 1.024), hi = plain(.16, '#fffaf0', 1.04); hi.rotation.set(PI / 2 - .42, 0, .34); pup.add(a, b, hi); e.add(ball, pup); e.rotation.y = turn; e.userData = { ball, pup, turn }; return e; }); }
const look = (es, target, dt, night) => { for (const e of es) { const p = e.userData.pup; let y = 0, x = 0; if (target) { V.copy(target); e.worldToLocal(V); y = clamp(atan2(V.x, V.z), -.5, .5); x = clamp(-atan2(V.y, hypot(V.x, V.z)), -.4, .4); } p.rotation.y = damp(p.rotation.y, y, 7, dt); p.rotation.x = damp(p.rotation.x, x, 7, dt); e.userData.ball.material.color.setRGB(1 - .42 * night, .965 - .34 * night, .875 - .10 * night); p.children[0].material.color.copy(p.userData.c ??= p.children[0].material.color.clone()).multiplyScalar(1 - .22 * night); } };

export class Rukh {
  constructor(A) {
    const m = A.rukhP; rig(this, A.rukh, m, [['head', 'body'], ['jaw', 'head'], ['lidL', 'head'], ['lidR', 'head'], ['foreL', 'armL'], ['handL', 'foreL'], ['foreR', 'armR'], ['handR', 'foreR'], ['armL', 'body'], ['armR', 'body'], ['tail', 'body'], ['legL', 'body'], ['legR', 'body']], 2.4);
    this.J.head.userData.w = new THREE.Vector3(...m.head); this.eyes = eyes(this.J, 'head', [[.60, 3.86, 5.02, .42], [-.60, 3.86, 5.02, -.42]], .42, ['#f0a92e', '#241a2c', .92, .50]); this.t = 0; this.phase = 0; this.flap = 1; this.fold = 0; this.flapS = 1; this.foldS = 0; this.legs = 1; this.legS = 1; this.target = null; this.blink = 2; this.lids = .18; this.nod = 0; this.nodS = 0; this.yawS = 0; this.talk = 0; this.g.visible = false; this.breath = 0;
    this.saddle = new THREE.Group(); this.saddle.position.set(0, 1.72, .95); this.J.body.add(this.saddle);
  }
  // flap 0..1 how hard; fold 0..1 wings away; legs 0 tucked .. 1 down
  tick(dt, night = 1) {
    if (!this.g.visible) return; const J = this.J; this.t += dt; const k = this.flapS = damp(this.flapS, this.flap, 2.2, dt), f = this.foldS = damp(this.foldS, this.fold, 2.2, dt); this.legS = damp(this.legS, this.legs, 2.5, dt); this.phase += dt * (2.1 + 2.6 * k); const p = this.phase, a = (.10 + .62 * k), open = 1 - f, glide = (1 - k) * open;
    for (const [n, s] of [['L', 1], ['R', -1]]) {                               // shoulder first, elbow after, fingers last
      const A = J['arm' + n], F = J['fore' + n], H = J['hand' + n]; E.set(0, 0, s * (sin(p) * a * open + .12 + glide * .05 * sin(this.t * .9))); Q.setFromEuler(E); X.set(s * .16, -.10, -.98).normalize(); Z.set(s * -.55, .80, -.18).negate(); Z.addScaledVector(X, -Z.dot(X)).normalize(); if (s > 0) { V.copy(X); } else V.copy(X).negate(); Y.crossVectors(Z, V).normalize(); Z.crossVectors(V, Y); M.makeBasis(V, Y, Z); Q2.setFromRotationMatrix(M); Q.slerp(Q2, f); A.quaternion.copy(Q); A.scale.x = lerp(1, .54, f); A.scale.y = lerp(1, .9, f);
      F.rotation.z = s * (sin(p - .75) * a * .62 - .10 - .02 * glide) * open; H.rotation.z = s * (sin(p - 1.35) * a * .66 - .06 + glide * .18) * open; H.rotation.y = -s * .10 * k * cos(p) * open; }
    this.breath = sin(this.t * 1.5); const B = this.B; B.position.y = -sin(p + .3) * .34 * k * open; J.body.scale.set(1 + .012 * this.breath, 1 + .015 * this.breath, 1); J.tail.rotation.x = .06 * sin(p - 1) * k + f * .18; J.tail.rotation.y = (this.steer || 0) * .25; for (const [n, s] of [['L', 1], ['R', -1]]) { J['leg' + n].rotation.x = lerp(1.32, 0, this.legS); J['leg' + n].rotation.z = 0; }
    // the head keeps its eye on you
    let y = 0, x = 0; if (this.target) { V2.copy(this.target); this.B.worldToLocal(V2); V2.sub(J.head.position); y = clamp(atan2(V2.x, V2.z), -.9, .9); x = clamp(-atan2(V2.y - 2.2, hypot(V2.x, V2.z)), -.35, .75); } this.yawS = damp(this.yawS, y, 2.2, dt); this.nodS = damp(this.nodS, x * .8 + this.nod, 2.0, dt); J.head.rotation.set(this.nodS + .02 * this.breath + sin(p) * .05 * k, this.yawS, -(this.steer || 0) * .12 + (this.tilt || 0), 'YXZ'); this.talk = max(0, this.talk - dt); J.jaw.rotation.x = damp(J.jaw.rotation.x, this.talk > 0 ? .30 + .16 * sin(this.t * 19) : 0, 14, dt);
    this.blink -= dt; if (this.blink < -.18) this.blink = 2.4 + random() * 3.5; const shut = this.blink < 0 ? 1 : this.lids; for (const n of ['lidL', 'lidR']) { const s = n === 'lidL' ? 1 : -1; J[n].rotation.set(lerp(-1.15, .62, shut), s * .42, 0, 'YXZ'); } look(this.eyes, this.target, dt, night * .8);
  }
}
const X = new THREE.Vector3(), Y = new THREE.Vector3(), Z = new THREE.Vector3();

export class Chick {
  constructor(A) {
    const m = A.chickP; rig(this, A.chick, m, [['cjaw', 'chick'], ['clidL', 'chick'], ['clidR', 'chick'], ['cwingL', 'chick'], ['cwingR', 'chick']], 1.7); this.J.chick.userData.w = new THREE.Vector3(0, 0, 0); this.eyes = eyes(this.J, 'chick', [[.50, 1.92, 1.0, .40], [-.50, 1.92, 1.0, -.40]], .315, ['#5a7fa8', '#1d1826', 1.0, .74]); this.t = 0; this.fear = 1; this.lids = 0; this.hopV = 0; this.y = 0; this.pos = new THREE.Vector3(); this.yaw = 0; this.wantYaw = 0; this.down = 0; this.downS = 0; this.target = null; this.peepT = 0; this.flutter = 0; this.asleep = false; this.blink = 2; this.to = null; this.dirx = this.dirz = 0;
  }
  peep(sound) { this.peepT = .22; sound?.peep(); } jump(v = 3.4) { if (this.y <= .001) this.hopV = v; }
  tick(dt, night = 1) {
    const J = this.J, S = J.chick; this.t += dt; const t = this.t; this.downS = damp(this.downS, this.down, 3, dt);
    if (this.to) { const dx = this.to.x - this.pos.x, dz = this.to.z - this.pos.z, d = hypot(dx, dz); if (d < .25) { this.to = null; this.arrive && this.arrive(); } else { this.wantYaw = atan2(dx, dz); if (this.y <= .001) { this.hopV = 3.0; this.dirx = dx / d; this.dirz = dz / d; this.flutter = .4; } const s = min(2.6, d * 3); this.pos.x += this.dirx * s * dt; this.pos.z += this.dirz * s * dt; } }
    if (this.hopV || this.y > 0) { this.y += this.hopV * dt; this.hopV -= 14 * dt; if (this.y <= 0) { this.y = 0; this.hopV = 0; this.sq = .22; } } this.sq = damp(this.sq || 0, 0, 7, dt); const br = this.asleep ? .035 * sin(t * 1.4) : .015 * sin(t * 3), sh = this.fear * sin(t * 47) * .018;
    this.yaw = dampAng(this.yaw, this.wantYaw, 4, dt); { const b = -.08; this.g.position.set(this.pos.x + sh + sin(this.yaw) * b, this.pos.y + this.y - this.downS, this.pos.z + cos(this.yaw) * b); } this.g.rotation.y = this.yaw; S.scale.set(1 + this.sq * .5 - br * .5, 1 - this.sq + br - (this.asleep ? .10 : 0), 1 + this.sq * .5 - br * .5); S.rotation.z = (this.asleep ? .10 : 0) + sin(t * 1.7) * .02; S.rotation.x = this.asleep ? .16 : 0;
    this.flutter = max(0, this.flutter - dt); const w = this.flutter > 0 ? .55 + .5 * sin(t * 34) : .06 + this.fear * .05 * sin(t * 40); J.cwingL.rotation.z = damp(J.cwingL.rotation.z, w, 20, dt); J.cwingR.rotation.z = -J.cwingL.rotation.z; this.peepT -= dt; J.cjaw.rotation.x = damp(J.cjaw.rotation.x, this.peepT > 0 ? .55 : 0, 22, dt);
    this.blink -= dt; if (this.blink < -.15) this.blink = 1.6 + random() * 3; const shut = this.asleep ? 1 : this.blink < 0 ? 1 : this.lids; this.shutS = damp(this.shutS || 0, shut, 16, dt); for (const [n, s] of [['clidL', 1], ['clidR', -1]]) J[n].rotation.set(lerp(-1.25, .72, this.shutS), s * .40, 0, 'YXZ'); look(this.eyes, this.target, dt, night * .55); const big = 1 + this.fear * .06; for (const e of this.eyes) e.scale.setScalar(big);
  }
}

export class Aerie {                                                          // the nest, with both of them in it
  constructor(W, A, at, yaw) {
    const g = this.g = new THREE.Group(), mat = lit(painted({ defines: { FIRES: 5 } })); let solid; for (const o of [...A.nest.scene.children]) { g.add(o); if (o.name.endsWith('_solid')) solid = o; else { o.material = mat; o.castShadow = o.receiveShadow = true; } } this.m = A.nestP; g.position.copy(at); g.rotation.y = yaw; W.scene.add(g); g.updateMatrixWorld(true); this.ground = new Ground(g, solid); this.ground.bound = p => { const d = hypot(p.x, p.z); if (d > 9.7) { p.x *= 9.7 / d; p.z *= 9.7 / d; } }; this.W = W;
    this.rukh = new Rukh(A); W.scene.add(this.rukh.g); this.chick = new Chick(A); g.add(this.chick.g); const e = this.m.egg; this.chick.pos.set(e[0], .05, e[2]); this.chick.down = this.chick.downS = .85; this.chick.wantYaw = this.chick.yaw = .9; this.live = false;
    this.torches = [0, 1, 2, 3, 4].map(i => { const p = this.m['torch' + i], h = glow('#ffb95a', 6.5, 0), c = glow('#ffe2a0', 2.0, 0), b = new THREE.Mesh(new THREE.LatheGeometry([[.29, -.15], [.365, .05], [.29, .28]].map(q => new THREE.Vector2(...q)), 8), new THREE.MeshBasicMaterial({ color: '#ffd88a', transparent: true, opacity: 0 })), o = { i, lit: false, r: 3.3, k: 0, h, c, b, at: () => V.set(p[0], p[1], p[2]).applyMatrix4(g.matrixWorld) }; for (const q of [h, c]) { q.position.set(p[0], p[1] - .02, p[2]); q.visible = false; g.add(q); } b.position.set(p[0], p[1] - .02, p[2]); b.rotation.y = .4; g.add(b); return o; }); this.ground.posts = [{ x: 0, z: 0, r: 1.25, top: -9 }]; this.ground.balls = this.torches.map(o => Object.assign(o.at().clone(), { r: 1.0 })); this.ground.balls.push(this.cb = Object.assign(new THREE.Vector3(), { r: 2.5, solid: 1.9 }));
  }
  // (the camera slides round a lantern rather than through it)
  world(n, y = 0) { const m = this.m[n]; return new THREE.Vector3(m[0], m[1] + y, m[2]).applyMatrix4(this.g.matrixWorld); }
  put(x, y, z) { return new THREE.Vector3(x, y, z).applyMatrix4(this.g.matrixWorld); }
  // she stands on the rim, on the side with the longest view
  perch() { const r = this.rukh; this.g.add(r.g); r.g.position.set(-9.3, 5.15, .5); r.g.rotation.set(0, PI / 2, 0, 'YXZ'); r.g.scale.setScalar(1); r.g.visible = true; r.flap = 0; r.flapS = 0; r.fold = 1; r.foldS = 1; r.legs = r.legS = 1; r.nod = .10; r.steer = 0; }
  dark() { for (const o of this.torches) { o.lit = false; o.k = 0; } }
  tick(dt, night, cam) {
    this.rukh.tick(dt, night); const near = this.live || cam && cam.distanceTo(this.g.position) < 160; this.chick.g.visible = near; if (near) { this.chick.tick(dt, night); const q = this.ground.posts[0]; q.x = this.chick.pos.x; q.z = this.chick.pos.z; q.top = this.chick.out && this.chick.y < 1.2 ? 2.2 : -9; this.cb.copy(this.chick.g.position).applyMatrix4(this.g.matrixWorld).y += 1.3; } const t = this.rukh.t || 0; this.tt = (this.tt || 0) + dt;
    this.torches.forEach((o, i) => { o.k = damp(o.k, o.lit ? 1 : 0, 3, dt); const f = o.k * (.92 + .08 * sin(this.tt * 11 + i * 2) * sin(this.tt * 7.3 + i)); o.h.visible = o.c.visible = o.b.visible = o.k > .02; o.h.material.opacity = .34 * f; o.c.material.opacity = .55 * f; o.b.material.opacity = f; const p = o.at(); if (cam) { V2.copy(cam).sub(p).setLength(.5).add(p); this.g.worldToLocal(V2); o.h.position.copy(V2); o.c.position.copy(V2); } fires.value[i].set(p.x, p.y, p.z, f * night); });
  }
}
