// The other side of the door. A house is a small stage with its own light: what comes in at the window, and what is
// burning on the table. While you are in one the town goes on without you, only nobody draws it.
import * as THREE from 'three';
import { GLTFLoader } from '../lib/addons.js';
import { light, indoor, room, glow, setIndoor } from './paint.js';
import { Ground } from './player.js';
import { bytes } from './world.js';
import { damp, clamp, smooth } from './body.js';
const { sin, cos, PI, abs, min, max, hypot, atan2, tan } = Math, V = new THREE.Vector3(), W_ = new THREE.Vector3(), K = new THREE.Color(), LAMP = new THREE.Color('#ffb765');
const grab = async n => { const r = await fetch('./assets/' + n); if (!r.ok) throw new Error(n + ' ' + r.status); return r.json(); };
export class Indoors {
  constructor(G) {
    this.G = G; const S = this.scene = new THREE.Scene(); S.background = new THREE.Color('#1a1320'); const low = G.low, s = this.sun = new THREE.DirectionalLight(); s.castShadow = true; s.shadow.mapSize.set(low ? 1024 : 2048, low ? 1024 : 2048); Object.assign(s.shadow.camera, { left: -5.6, right: 5.6, top: 6, bottom: -5, near: 1, far: 30 }); s.shadow.bias = -.0012; s.shadow.normalBias = .02; s.shadow.radius = 2.4; S.add(s, s.target);
    this.mat = room(); this.wood = room({ patch: 0 }); this.rooms = {}; this.at = null; this.pan = 0; this.door = 0; this.want = 0; this.lampK = 0; this.dark = 0; this.t = 0; 
    // dust, where the sun comes in
    const n = low ? 60 : 130, g = new THREE.BufferGeometry(), a = new Float32Array(n * 3); for (let i = 0; i < n * 3; i++) a[i] = Math.random(); g.setAttribute('position', new THREE.BufferAttribute(a, 3)); this.dust = new THREE.Points(g, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { time: light.time, px: { value: 700 }, col: indoor.sunIn, dirIn: indoor.dirIn, panes: indoor.panes, size: { value: new THREE.Vector3(6, 3, 5) }, k: { value: 1 } }, vertexShader: `uniform float time, px; uniform vec3 size, dirIn; uniform vec4 panes[6]; varying float a; void main(){ vec3 s = position * vec3(41.3, 17.9, 29.7); vec3 p = fract(position + vec3(sin(time * .05 + s.x) * .04, -time * .008 * (.5 + position.x), sin(time * .04 + s.y) * .05)); vec3 w = vec3((p.x - .5) * size.x, p.y * size.y, .15 + p.z * size.z); float t = -w.z / min(-.05, dirIn.z); vec2 q = w.xy + dirIn.xy * t; float s0 = 0.; for (int i = 0; i < 6; i++) { vec4 b = panes[i]; float r = abs(b.z); if (r < .01) continue; s0 += smoothstep(r + .05, r - .10, abs(q.x - b.x)) * smoothstep(-.05, .1, q.y - b.y) * smoothstep(b.w + .05, b.w - .15, q.y - b.y); } a = min(1., s0) * (.35 + .65 * fract(s.z * 7.)) * (.6 + .4 * sin(time * .9 + s.x * 3.)); vec4 m = viewMatrix * vec4(w, 1.); gl_Position = projectionMatrix * m; gl_PointSize = px * .0105 * (.6 + .8 * fract(s.y * 5.)) / max(.5, -m.z) ; }`, fragmentShader: `uniform vec3 col; uniform float k; varying float a; void main(){ float r = length(gl_PointCoord - .5) * 2.; gl_FragColor = vec4(col * a * k * smoothstep(1., .1, r) * .42, 1.); }` })); this.dust.frustumCulled = false; this.dust.renderOrder = 6; S.add(this.dust);
  }
  // Fetch a house. Whoever is walking up to a door has usually started this before they get there.
  get(name) {
    return this.rooms[name] ??= (async () => {
      const got = await grab(`home-${name}.model.json`), I = got.info, src = await new GLTFLoader().parseAsync(await bytes(got.gz), ''), g = new THREE.Group(), leaf2 = {}; let solid, L, R, chair; g.name = name;
      for (const o of [...src.scene.children]) { if (o.name === 'solid') { solid = o; continue; } if (o.name === 'chair') { chair = o; continue; } const leaf = /^x([lrpq])_/.exec(o.name); o.material = leaf ? this.wood : this.mat; o.receiveShadow = true; o.castShadow = o.name[0] === 'f' || !!leaf || I.casts === 1; if (leaf) { const p = new THREE.Group(); const k = leaf[1], q = 'rq'.includes(k) ? 1 : -1; p.position.set((k === 'l' || k === 'r' ? I.door[0] : I.door2[0]) + q * I.door[1] / 2, 0, 0); p.add(o); g.add(p); if (k === 'r') R = p; else if (k === 'l') L = p; else leaf2[k] = p; } else g.add(o); }
      g.add(solid); const ground = new Ground(g, solid); ground.dry = true; ground.room = name; g.remove(solid);
      const lamps = I.lamps.map(([x, y, z, k]) => { const s = glow('#ffc46a', .9 + k * 1.1, 0); s.position.set(x, y, z); g.add(s); s.userData.k = k; return s; });
      return { name, I, g, ground, L, R, L2: leaf2.p, R2: leaf2.q, chairs: chair && this.stack(g, chair, I), lamps, W: I.W, D: I.D, H: I.H, spots: I.spots, things: [] };
    })().catch(e => { delete this.rooms[name]; throw e; });
  }
  // Four hundred and six chairs: thirty at a table laid for thirty, and the rest wherever a chair will go.
  stack(g, chair, I) {
    chair.updateMatrixWorld(true); const geo = chair.geometry.clone(), src = geo.attributes.position, flat = new Float32Array(src.count * 3); for (let i = 0; i < src.count; i++) V.fromBufferAttribute(src, i).applyMatrix4(chair.matrixWorld).toArray(flat, i * 3); geo.setAttribute('position', new THREE.BufferAttribute(flat, 3)); const A = [], [x0, x1, ty] = I.table, z0 = -ty, n = 14, wob = i => (sin(i * 12.9898) * 43758.5453 % 1); const put = (x, y, z, yaw, up = 1) => A.length < 406 && A.push([x, y, z, yaw + wob(A.length) * .10, up]);
    for (let i = 0; i < n; i++) for (const s of [-1, 1]) put(x0 + .42 + (x1 - x0 - .9) * i / (n - 1), 0, z0 + s * .98, s < 0 ? 0 : PI);
    for (let k = 0; k < 2; k++) for (let i = 0; i < 17; i++) put(-3.7 + i * .60, 0, 2.15 + k * .62, 0);
    for (let k = 0; k < 2; k++) for (let i = 0; i < 9; i++) for (let h = 0; h < 8 - (i + k) % 3; h++) put(8.12 - k * .58, h * .5, 1.7 + i * .60, -PI / 2, h % 2 ? -1 : 1);
    for (let k = 0; k < 2; k++) for (let i = 0; i < 20; i++) for (let h = 0; h < 4 + (i * 7 + k) % 2; h++) put(-3.9 + i * .575, h * .5, .92 + k * .56, 0, h % 2 ? -1 : 1);
    for (let j = 0; A.length < 406; j++) { const h = j / 8 | 0; put(-8.05, h * .5, 5.9 + (j % 8) * .56, PI / 2, h % 2 ? -1 : 1); }
    const M = new THREE.InstancedMesh(geo, this.mat, 406), O = new THREE.Object3D(); A.forEach(([x, y, z, yaw, up], i) => { O.position.set(x, y + (up < 0 ? 1.0 : 0), z); O.rotation.set(0, yaw, up < 0 ? PI : 0, 'YXZ'); O.updateMatrix(); M.setMatrixAt(i, O.matrix); }); M.castShadow = M.receiveShadow = true; M.frustumCulled = false; g.add(M); return M;
  }
  spot(n) { const s = this.at?.spots[n]; return s && { x: s[0], y: s[1], z: s[2], yaw: s[3] }; }
  show(r) { if (this.at) this.scene.remove(this.at.g); this.at = r; if (!r) return; this.scene.add(r.g); this.door = this.want = 0; r.I.panes.length > 6 && console.warn('panes', r.name); indoor.panes.value.forEach((v, i) => v.fromArray(r.I.panes[i] || [0, 0, 0, 0])); indoor.paneZ.value = 0; this.dust.material.uniforms.size.value.set(r.W, r.H, r.D + 1.5); this.pan = 0; this.fresh = true; }
  // what the light in here does to people
  lit(dt) {
    if (this.at.I.always !== undefined) setIndoor(this.at.I.always); if (this.at.I.amb) indoor.amb.value.multiplyScalar(this.at.I.amb); const h = (this.dim ?? 1) * (this.at.I.blind !== undefined ? this.at.I.blind : 1), k = this.lampK = this.fresh ? indoor.want * h : damp(this.lampK, indoor.want * h, 2.5, dt); indoor.lampI.value = k * (.96 + .04 * sin(this.t * 7.3) * sin(this.t * 3.1)); const r = this.at, w = indoor.win.value, a = indoor.amb.value, d = indoor.dirIn.value;
    light.sunDir.value.set(d.x * .75, .82, .42).normalize(); light.sunCol.value.copy(w).multiplyScalar(.80 * (1 - .75 * k)).add(K.copy(LAMP).multiplyScalar(.86 * k)); light.sky.value.copy(a).multiplyScalar(1.0).add(K.copy(LAMP).multiplyScalar(.10 * k)); light.ground.value.copy(a).multiplyScalar(.95).add(K.set('#c9805a').multiplyScalar(.14 * (1 - k) + .22 * k)); light.hazeK.value = 0; light.lampK.value = this.G.lampOn ? .8 : 0;
    const s = this.sun, q = 1 - k; V.set(d.x * q + .12 * k, d.y * q + 1. * k, d.z * q + .18 * k).normalize(); s.target.position.set(clamp(this.G.player.wp.x * .4, -1.2, 1.2), 0, r.D * .5); s.position.copy(s.target.position).addScaledVector(V, 14); s.target.updateMatrixWorld();
    for (const L of r.lamps) L.material.opacity = .50 * k; this.dust.material.uniforms.k.value = 1; this.fresh = false;
  }
  // The camera sits where the fourth wall would be, and turns its head to keep you in the picture.
  camera(dt, cam, focus) {
    const r = this.at, asp = cam.aspect, tall = asp < 1, C = this.G.cam, w = r.W / 2; const [bk, hi, lk, fm] = r.I.cam || [2.75, 1.95, 1.10, 46], back = r.D + (tall ? max(3.3, bk) : bk), fov = tall ? 50 : clamp(2 * Math.atan(tan(r.I.cam ? .72 : .52) / asp * 1.02) * 180 / PI, 30, fm), hx = tan(fov * PI / 360) * asp * (back - r.D * .5), room_ = max(0, w - hx * .92), px = clamp(focus.x * (tall ? .9 : .45), -room_ - .35, room_ + .35); this.pan = this.fresh ? px : damp(this.pan, px, 2.2, dt); this.near = damp(this.near || 0, clamp(focus.z / r.D), 1.5, dt);
    const I = this.G.input; this.lookX = damp((this.lookX || 0) - I.lx * 1.2, 0, 1.2, dt); this.lookY = damp((this.lookY || 0) + I.ly * 1.2, 0, 1.2, dt); this.lookX = clamp(this.lookX, -.6, .6); this.lookY = clamp(this.lookY, -.3, .45);
    C.P.set(this.pan * .8 + this.lookX * 3.0, hi + this.lookY * 2.2, back + this.near * .25); C.T.set(this.pan + this.lookX * .6, lk - .12 * this.near, r.D * .22); C.yaw = PI; C.pitch = .16; C.at.copy(focus); C.apply(dt, fov / (tall ? 1 + (1 - asp) * .42 : 1));
  }
  tick(dt) {
    const r = this.at; if (!r) return; this.t += dt; this.dust.material.uniforms.px.value = this.G.W.pxH; this.door = damp(this.door, this.want, 5, dt); if (r.L) { r.L.rotation.y = this.door * 1.62; r.R.rotation.y = -this.door * 1.62; } if (r.L2) { this.door2 = damp(this.door2 || 0, this.want2 || 0, 5, dt); r.L2.rotation.y = this.door2 * 1.62; r.R2.rotation.y = -this.door2 * 1.62; } this.lit(dt); for (const o of r.things) o.tick && o.tick(dt, this.t);
  }
}
