// Outside the walls: a well, a door, a ship, somebody's camp and the palm gardens. And the sand in between, which
// remembers you for about a minute.   What there is to do out there is in wander.js
import * as THREE from 'three';
import { light, painted, glow, wet, flame, prints } from './paint.js';
const { sin, cos, PI, hypot, floor, min, max, random, abs, atan2 } = Math, V = new THREE.Vector3(), S = new THREE.Vector3(), Q = new THREE.Quaternion(), E = new THREE.Euler(), M = new THREE.Matrix4(), UP = new THREE.Vector3(0, 1, 0);
const sm = (a, b, x) => { x = max(0, min(1, (x - a) / (b - a))); return x * x * (3 - 2 * x); };
const FAR = { crop: 80, reeds: 120, scrub: 140, cairn: 260 }, LOW = new Set(['crop', 'reeds', 'scrub', 'cairn']), CELL = 72, KEPT = 420;
export class Outside {
  constructor(W, A, cut) {
    this.W = W; const P = this.P = A.outsideP, place = W.place, g = this.g = new THREE.Group(), src = this.src = {}; W.town.add(g); this.plants = []; this.palms = []; this.posts = []; this.t = 0; this.steamT = 0;
    for (const o of [...A.outside.scene.children]) {
      if (o.name === 'outside_solid') g.add(...this.part(o, P.ship));
      else if (o.name === 'outside_eye') g.add(this.eye = o);
      else if (o.name.startsWith('x_')) src[o.name.slice(2)] = o;
      else if (o.name === 'wet') { this.water_ = o.material = wet(A.sea, P.pool); o.renderOrder = 1; g.add(o); }
      else { o.material = place; o.castShadow = o.receiveShadow = true; if (o.name === 'garden' || o.name === 'beach') g.add(...cut(o, 40)); else if (o.name === 'ship') { const s = this.ship = new THREE.Group(); s.position.fromArray(P.ship); o.position.sub(s.position); s.add(o); g.add(s); } else g.add(o); }
    }
    this.plant(P.trees);
    // a fire, small by day; and a line of light under a door that has nothing behind it
    this.fire = flame(); this.fire.position.fromArray(P.fire); this.ember = glow('#ff9a3c', 4.2, 0); this.ember.position.fromArray(P.fire).y += .4; g.add(this.fire, this.ember);
    { const [x, y, z, r] = P.crack, c = this.crack = new THREE.Mesh(new THREE.PlaneGeometry(1.08, .04), new THREE.MeshBasicMaterial({ color: '#ffcf7a', transparent: true, opacity: 0, depthWrite: false })); c.position.set(x + sin(r) * .02, y + .012, z + cos(r) * .02); c.rotation.y = r; this.leak = glow('#ffb04e', 2.6, 0); this.leak.position.set(x + sin(r) * .3, y + .06, z + cos(r) * .3); g.add(c, this.leak); }
    this.fourth = this.piece('cushion'); this.fourth.position.fromArray(P.fourth); this.fourth.rotation.y = P.fourth[3]; this.fourth.visible = false; g.add(this.fourth); this.prints = new Prints(W.low ? 200 : KEPT); g.add(this.prints.mesh);
  }
  // the ship is solid too, but she needn't be there for ever: her part of it comes away by itself
  part(o, [sx, , sz]) { o.updateMatrix(); const p = o.geometry.attributes.position, x = [], z = [], ix = o.geometry.index.array, A = [], B = []; for (let i = 0; i < p.count; i++) { V.fromBufferAttribute(p, i).applyMatrix4(o.matrix); x.push(V.x); z.push(V.z); } for (let i = 0; i < ix.length; i += 3) { const [a, b, c] = [ix[i], ix[i + 1], ix[i + 2]]; (hypot((x[a] + x[b] + x[c]) / 3 - sx, (z[a] + z[b] + z[c]) / 3 - sz) < 10 ? B : A).push(a, b, c); }
    return [this.solid, this.wreck] = [A, B].map(L => { const m = o.clone(); m.geometry = o.geometry.clone().setIndex(L); return m; }); }
  // she's gone to sea; or she's back where she was, for anybody who wants to hear it again
  parted(v) { if (!!v === !!this.gone) return; this.gone = !!v; this.ship.visible = !v; const { ground } = this.W; v ? ground.lift('wreck') : ground.lay('wreck', this.wreck); }
  piece(n) { const g = new THREE.Group(), o = this.src[n].clone(); o.material = this.W.place; o.castShadow = o.receiveShadow = true; g.add(o); return g; }
  // everything that grows is one of nine drawings, turned about. They're put down in fields, so that a field you can't see costs nothing
  plant(T) {
    const mat = this.leaf = painted({ defines: { LEAVES: 1, NEAR: 1 } }); for (const k in T) { const o = this.src[k], by = new Map(); o.updateMatrix(); for (const t of T[k]) { const c = floor(t[0] / CELL) + ',' + floor(t[2] / CELL); by.has(c) ? by.get(c).push(t) : by.set(c, [t]); }
      for (const L of by.values()) { const m = new THREE.InstancedMesh(o.geometry, mat, L.length); let x = 0, z = 0; L.forEach((t, i) => { m.setMatrixAt(i, this.at(t, o)); x += t[0] / L.length; z += t[2] / L.length; if (/^palm[AB]/.test(k)) this.palms.push({ x: t[0], y: t[1], z: t[2], t, o, m, i }); if (/^palm|^gran/.test(k)) this.posts.push([t[0], t[2]]); }); m.castShadow = !LOW.has(k); m.receiveShadow = true; m.name = k; this.g.add(m); this.plants.push({ m, x, z, far: FAR[k] || 520 }); } }
  }
  at([x, y, z, r, s], o, lean = 0, way = 0) { Q.setFromAxisAngle(UP, r); if (lean) Q.premultiply(new THREE.Quaternion().setFromAxisAngle(S.set(cos(way), 0, -sin(way)), lean)); return M.compose(V.set(x, y, z), Q, S.set(s, s, s)).multiply(o.matrix); }
  // give it a push
  shake(p, k, way) { p.m.setMatrixAt(p.i, this.at(p.t, p.o, k, way)); p.m.instanceMatrix.needsUpdate = true; }
  // a trunk is thin enough to look past
  trunk(x, z) { for (const p of this.posts) if (abs(p[0] - x) < .62 && abs(p[1] - z) < .62) return true; return false; }
  water(e) { const [x, , z] = this.P.pool; return sm(34, 4, hypot(e.x - x, e.z - z)) * .8; }
  tick(dt, eye) {
    this.t += dt; const { P, W } = this, n = light.night.value, t = this.t; for (const p of this.plants) p.m.visible = hypot(p.x - eye.x, p.z - eye.z) < p.far + 40;
    const d = hypot(eye.x - P.fire[0], eye.z - P.fire[2]); this.fire.visible = d < 240; this.fire.material.uniforms.k.value = .50 + .34 * sm(.1, .7, n) + .04 * sin(t * 8.3) * sin(t * 5.1); this.ember.material.opacity = (.06 + .60 * sm(.1, .8, n)) * (.9 + .1 * sin(t * 7.1) * sin(t * 4.3));
    const c = sm(.35, .9, n); this.crack.material.opacity = c; this.leak.material.opacity = .42 * c; this.crack.visible = this.leak.visible = c > .01;
    if (d < 46 && (this.steamT -= dt) < 0) { this.steamT = .24 + random() * .3; W.puff(V.set(P.kettle[0] + .28, P.kettle[1] + .1, P.kettle[2]), { n: 1, col: n > .5 ? '#9fb0d0' : '#fff6ea', size: .22, up: .75, d: 1.5, k: .42, spread: .06 }); }
    if (this.sailing > 0) { const k = this.sailing, r = this.ship.rotation, C2 = cos(P.ship[3]), S2 = sin(P.ship[3]);      /* nose up, nose down; and over to one side */
      r.set(sin(t * 1.35) * .050 * k * C2 + sin(t * 1.0 + 1) * .05 * k * S2 + (this.lean || 0) * .11 * k * S2, 0, sin(t * 1.35) * -.050 * k * S2 + sin(t * 1.0 + 1) * .05 * k * C2 + (this.lean || 0) * .11 * k * C2); this.ship.position.y = P.ship[1] + (.10 + .20 * sin(t * 1.35 + .8)) * k; this.rocked = 1; } else if (this.rocked) { this.rocked = 0; this.ship.rotation.set(0, 0, 0); this.ship.position.y = P.ship[1]; }
    this.prints.tick();
  }
}
// ---------------------------------------------------------------- footprints
// The last few hundred of them. Each is a dent: dark on the side the light comes from, bright on the other
export const FOOT = 0, HOOF = 1, SLED = 2;
export class Prints {
  constructor(n) {
    this.n = n; this.i = 0; const q = new THREE.PlaneGeometry(1, 1), g = new THREE.InstancedBufferGeometry(), I = (k, s) => { const a = new THREE.InstancedBufferAttribute(new Float32Array(n * s), s); a.setUsage(THREE.DynamicDrawUsage); g.setAttribute(k, a); return a; }; g.setIndex(q.index); g.setAttribute('position', q.attributes.position); this.a = I('at', 4); this.b = I('how', 4); this.c = I('nm', 3); for (let i = 0; i < n; i++) this.b.array[i * 4 + 3] = -999; g.instanceCount = n; this.mesh = new THREE.Mesh(g, prints()); this.mesh.frustumCulled = false; this.mesh.renderOrder = 1;
  }
  put(L, x, z, yaw, w, l, kind, y = L.at(x, z)) { const i = this.i = (this.i + 1) % this.n, m = L.normal(x, z, .45, V); this.a.setXYZW(i, x, y, z, yaw); this.b.setXYZW(i, w, l, kind, light.time.value); this.c.setXYZ(i, m.x, m.y, m.z); this.new = 1; }
  // how many of them are near here
  near(x, z, r) { const t = light.time.value; let k = 0; for (let i = 0; i < this.n; i++) if (t - this.b.getW(i) < 55 && hypot(this.a.getX(i) - x, this.a.getZ(i) - z) < r) k++; return k; }
  // somebody has moved them, or else somebody has moved everything but them
  shift(L, x, z, r, dx, dz) { const t = light.time.value; for (let i = 0; i < this.n; i++) if (hypot(this.a.getX(i) - x, this.a.getZ(i) - z) < r) { const u = this.a.getX(i) + dx, v = this.a.getZ(i) + dz, m = L.normal(u, v, .45, V); this.a.setXYZ(i, u, L.at(u, v), v); this.c.setXYZ(i, m.x, m.y, m.z); this.b.setW(i, max(this.b.getW(i), t - 20)); } this.new = 1; }
  tick() { if (!this.new) return; this.new = 0; this.a.needsUpdate = this.b.needsUpdate = this.c.needsUpdate = true; }
}
