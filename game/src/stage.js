// Words, wipes and painted stills.
import * as THREE from 'three';
import { light } from './paint.js';
const $ = s => document.querySelector(s);
// One clock for the whole film, driven by the frame loop, so that nothing drifts when a phone is slow or a tab sleeps.
export const clock = { t: 0, jobs: [], step(dt) { this.t += dt; const J = this.jobs; this.jobs = []; for (const j of J) { let done = true; try { done = j(dt); } catch (e) { console.error(e); } if (!done) this.jobs.push(j); } } };
export const wait = s => new Promise(r => { const end = clock.t + s; clock.jobs.push(() => clock.t >= end && (r(), true)); });
export const until = f => new Promise(r => clock.jobs.push(dt => { const v = f(dt); if (v) { r(v); return true; } }));
export const over = (s, f) => { let t = 0; return until(dt => { t += dt; const k = Math.min(1, t / s); f(k); return k >= 1; }); };
export class Stage {
  constructor() { this.sub = $('#sub'); this.who = $('#who'); this.line = $('#line'); this.hint = $('#hint'); this.wipeEl = $('#wipe'); this.r = 150; this.busy = 0; this.queue = 0; this.setWipe(0); }
  setWipe(r) { this.r = r; this.wipeEl.style.setProperty('--r', r + 'vmax'); this.wipeEl.style.visibility = r > 99 ? 'hidden' : 'visible'; document.body.classList.toggle('dark', r < 60); }
  iris(open, s = .9) { const a = Math.min(100, this.r), b = open ? 100 : 0; return over(s, k => this.setWipe(a + (b - a) * (open ? k * k : 1 - (1 - k) * (1 - k)))); }
  show(name, text, col, low, how = '') { this.sub.hidden = false; this.sub.classList.toggle('low', !!low && !how); this.sub.classList.toggle('hush', how === 'hush'); this.sub.classList.toggle('loud', how === 'loud'); this.who.textContent = name || ''; this.who.style.color = col || '#ffd97a'; this.line.innerHTML = text.replace(/\*(.+?)\*/g, '<em>$1</em>'); this.sub.classList.toggle('aside', !name); this.sub.style.animation = 'none'; void this.sub.offsetWidth; this.sub.style.animation = ''; }
  clear() { this.sub.hidden = true; }
  prompt(t) { if (t === this.pt) return; this.pt = t; $('#act').hidden = !t; $('#act b').textContent = t || ''; }
  stick(s) { const e = $('#stick'); if (!s) { e.hidden = true; return; } e.hidden = false; e.style.left = s.x + 'px'; e.style.top = s.y + 'px'; e.firstElementChild.style.transform = `translate(${s.dx * 40}px,${s.dy * 40}px)`; }
  async card(html, s = 3.4, cls = '') { const c = $('#card'); c.className = cls; c.innerHTML = html; c.hidden = false; await wait(s); c.classList.add('out'); await wait(.7); c.hidden = true; }
}
// A still: the action stops and becomes a painting for a moment. An edge-keeping smudge (Kuwahara)
// turns the frame into flat patches, dark lines are pulled out of it, and the camera pushes in.
export class Still {
  constructor(renderer) {
    this.r = renderer; this.on = 0; this.rt = null; this.cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); this.m = new THREE.ShaderMaterial({ depthTest: false, depthWrite: false, uniforms: { tex: { value: null }, px: { value: new THREE.Vector2() }, brush: light.brush, k: { value: 0 }, zoom: { value: 1 }, c: { value: new THREE.Vector2(.5, .5) }, flash: { value: 0 }, asp: { value: 1 } },
      vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: `uniform sampler2D tex, brush; uniform vec2 px, c; uniform float k, zoom, flash, asp; varying vec2 u;
vec4 quad(vec2 p, vec2 a, vec2 b){ vec3 m = vec3(0.), s = vec3(0.); float n = 0.; for (int i = 0; i < 5; i++) for (int j = 0; j < 5; j++) { vec2 o = mix(a, b, vec2(float(i), float(j)) / 4.); vec3 q = texture2D(tex, p + o * px).rgb; m += q; s += q * q; n += 1.; } m /= n; s = abs(s / n - m * m); return vec4(m, s.r + s.g + s.b); }
void main(){ vec2 p = c + (u - c) / zoom; vec3 b = texture2D(brush, u * vec2(asp, 1.) * 1.3).rgb - .5; p += (b.rg) * .0035 * k; float R = 1. + 4.4 * k; vec4 A = quad(p, vec2(-R, -R), vec2(0.)), B = quad(p, vec2(0., -R), vec2(R, 0.)), C = quad(p, vec2(-R, 0.), vec2(0., R)), D = quad(p, vec2(0.), vec2(R)); vec4 m = A; if (B.a < m.a) m = B; if (C.a < m.a) m = C; if (D.a < m.a) m = D;
  float l0 = dot(texture2D(tex, p + vec2(px.x, 0.) * 2.).rgb - texture2D(tex, p - vec2(px.x, 0.) * 2.).rgb, vec3(.33)), l1 = dot(texture2D(tex, p + vec2(0., px.y) * 2.).rgb - texture2D(tex, p - vec2(0., px.y) * 2.).rgb, vec3(.33)); float e = smoothstep(.05, .26, length(vec2(l0, l1))) * k;
  vec3 col = m.rgb * (1. + (b.r * .42 + b.b * .22) * k); col = mix(col, col * vec3(1.06, 1.0, .90) + vec3(.012, .006, 0.), k); col = mix(col, vec3(.10, .05, .09), e * .62); float v = smoothstep(1.05, .35, length((u - .5) * vec2(1.05, 1.15))); col = mix(col, vec3(.96, .90, .76), k * (1. - smoothstep(.0, .02, min(min(u.x, 1. - u.x) * asp, min(u.y, 1. - u.y)) - .012 + b.r * .012))); col *= mix(1., .82 + .18 * v, k); gl_FragColor = vec4(mix(col, vec3(1., .98, .9), flash), 1.);
  #include <colorspace_fragment>
}` }); this.scene = new THREE.Scene(); this.q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), this.m); this.q.frustumCulled = false; this.scene.add(this.q);
  }
  take(scene, camera, c = [.5, .5]) { const s = this.r.getDrawingBufferSize(new THREE.Vector2()); this.rt?.dispose(); this.rt = new THREE.WebGLRenderTarget(s.x, s.y, { samples: 4, type: THREE.HalfFloatType }); this.r.setRenderTarget(this.rt); this.r.render(scene, camera); this.r.setRenderTarget(null); this.m.uniforms.tex.value = this.rt.texture; this.m.uniforms.px.value.set(1.15 / 1280 * Math.min(1, 1280 / s.x) * 1.0, 1.15 / 1280 * s.x / s.y); this.m.uniforms.asp.value = s.x / s.y; this.m.uniforms.c.value.set(...c); this.on = 1; }
  async hold(scene, camera, { secs = 3, c = [.5, .5], triple = false, takes = null, every = .62, onBeat } = {}) { this.triple = triple; this.takes = takes; this.every = every; this.from = [scene, camera]; this.t = 0; this.secs = secs; this.beat = -1; this.onBeat = onBeat; this.take(scene, camera, c); await wait(secs); this.on = 0; this.rt.dispose(); this.rt = null; }
  draw(dt) { this.t += dt; const u = this.m.uniforms; if (this.takes) { const n = Math.min(this.takes.length - 1, Math.floor(this.t / this.every)); if (n !== this.beat) { this.beat = n; this.takes[n](); this.take(...this.from); this.onBeat && this.onBeat(n); } const q = this.t - n * this.every, end = n === this.takes.length - 1; u.zoom.value = 1.02 + q * (end ? .022 : .10); u.k.value = Math.min(1, .35 + q * 3); u.flash.value = Math.max(0, .18 - q * 1.4); } else if (this.triple) { const n = Math.min(2, Math.floor(this.t / .42)); if (n !== this.beat) { this.beat = n; this.onBeat && this.onBeat(n); } const q = this.t - n * .42; u.zoom.value = [1, 1.35, 1.85][n] * (1 + Math.min(.16, q * (n < 2 ? .4 : .05))); u.k.value = n < 2 ? .25 : Math.min(1, .3 + q * 3); u.flash.value = Math.max(0, .16 - q * 1.5); } else { if (this.beat < 0) { this.beat = 0; this.onBeat && this.onBeat(0); } u.zoom.value = 1.03 + this.t * .016; u.k.value = Math.min(1, this.t * 2.2); u.flash.value = Math.max(0, .20 - this.t * .7); } this.r.render(this.scene, this.cam); }
}
