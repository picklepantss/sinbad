// The look. Three kinds of surface:
//   painted  - places: gouache. The light's edge is broken by brush marks, shade is violet-blue.
//   cel      - people: two flat tones, a drawn face, and an ink line from a swollen back shell.
//   sky      - three paintings, cross-faded as the evening goes on.
import * as THREE from 'three';

const c = h => new THREE.Color(h);                       // sRGB hex -> linear
export const light = {                                   // one light for everything, changed by time of day
  sunDir: { value: new THREE.Vector3(-.55, .5, .55).normalize() }, sunCol: { value: c('#fff') }, sky: { value: c('#fff') }, ground: { value: c('#fff') },
  haze: { value: c('#fff') }, hazeSun: { value: c('#fff') }, hazeK: { value: .002 }, night: { value: 0 }, warm: { value: c('#ffb35c') },
  lampPos: { value: new THREE.Vector3(0, -99, 0) }, lampK: { value: 0 }, starCol: { value: c('#ffdf9a') }, starPos: { value: new THREE.Vector3(0, -99, 0) }, starK: { value: 0 },
  beamK: { value: 0 }, beamDir: { value: new THREE.Vector3(0, 0, 1) }, beamPos: { value: new THREE.Vector3(-61, 18.35, 17) },
  time: { value: 0 }, wind: { value: 1 }, brush: { value: null }, celLift: { value: 1 }, inkCol: { value: c('#241a2c') },
};
light.sunBase = new THREE.Vector3(-.55, .5, .55).normalize();
// afternoon -> sunset -> dusk -> night. `sky` is light from above, `ground` bounced light from below.
const HOURS = [
  { t: 0, sun: [-.62, .56, .50], sunCol: '#fff0cd', sunK: 1.02, sky: '#8f9bc9', skyK: .60, ground: '#b79a94', gK: .46, haze: '#cde4e6', hazeSun: '#f1efdc', hazeK: .0020, night: 0, ink: '#33222e' },
  { t: 1, sun: [-.86, .20, .47], sunCol: '#ffb877', sunK: 1.0, sky: '#7d7fb6', skyK: .62, ground: '#97838f', gK: .44, haze: '#aeb0b8', hazeSun: '#f3c08c', hazeK: .0026, night: .35, ink: '#2c1c30' },
  { t: 2, sun: [-.70, .22, .60], sunCol: '#8d8fc4', sunK: .42, sky: '#5a6aa8', skyK: .62, ground: '#4f5486', gK: .44, haze: '#4b638f', hazeSun: '#8a7a9a', hazeK: .0027, night: .85, ink: '#1c1730' },
  { t: 3, sun: [.62, .60, .48], sunCol: '#a9c6f2', sunK: .60, sky: '#40589a', skyK: .60, ground: '#34406f', gK: .42, haze: '#2a56a0', hazeSun: '#4478bc', hazeK: .0024, night: 1, ink: '#161328' },
];
const A = new THREE.Color(), B = new THREE.Color();
const S1 = new THREE.Vector3();
function between(a, b, k, dim) {
  const m = (n, kn) => { A.set(a[n]); B.set(b[n]); if (kn) { A.multiplyScalar(a[kn]); B.multiplyScalar(b[kn]); } return A.lerp(B, k); }, d = light.sunDir.value;
  d.fromArray(a.sun).lerp(S1.fromArray(b.sun), k).normalize(); if (dim) d.y = Math.max(.2, d.y), d.normalize(); light.sunBase.copy(d);
  light.sunCol.value.copy(m('sunCol', 'sunK')).multiplyScalar(dim ? 1 - .55 * Math.sin(k * Math.PI) : 1); light.sky.value.copy(m('sky', 'skyK')); light.ground.value.copy(m('ground', 'gK')); light.haze.value.copy(m('haze')); light.hazeSun.value.copy(m('hazeSun')); light.inkCol.value.copy(m('ink'));
  light.hazeK.value = a.hazeK + (b.hazeK - a.hazeK) * k; light.night.value = a.night + (b.night - a.night) * k;
}
export function setHour(t) { t = Math.max(0, Math.min(3, t)); const i = Math.min(2, Math.floor(t)), k = t - i; between(HOURS[i], HOURS[i + 1], k, t > 2 && t < 3); sky.mix.value = t; sky.dawn.value = 0; sky.moon.value.copy(MOON); sky.sunP.value.copy(SUNK); lamps.on.value = 3; lamps.off.value = -3; lamps.win.value = 1; }
// Whoever stays long enough gets a whole day of it. `mix` is where that hour stands on the evening's scale: morning is an evening the other way round.
const DAY = [
  { h: 0, ...HOURS[3], sun: [.06, .82, .50], mix: 3 },
  { h: 4.5, ...HOURS[3], sun: [-.60, .48, .52], mix: 3 },
  { h: 5.35, sun: [.74, .20, .58], sunCol: '#b3bdd6', sunK: .42, sky: '#5f7db8', skyK: .62, ground: '#50628c', gK: .44, haze: '#6f8db0', hazeSun: '#d6bfae', hazeK: .0028, night: .80, ink: '#1f1933', mix: 2 },
  { h: 6.3, sun: [.90, .19, .42], sunCol: '#ffdcb2', sunK: 1.0, sky: '#84a0cc', skyK: .62, ground: '#a59a96', gK: .45, haze: '#c4d4de', hazeSun: '#fbe3c6', hazeK: .0027, night: .22, ink: '#2e1f33', mix: 1.05 },
  { h: 7.7, sun: [.80, .38, .50], sunCol: '#ffeaca', sunK: 1.02, sky: '#8b9ccf', skyK: .61, ground: '#b29b9e', gK: .46, haze: '#cadde6', hazeSun: '#f6ead8', hazeK: .0022, night: 0, ink: '#33222e', mix: .22 },
  { h: 9.4, sun: [.60, .62, .50], sunCol: '#fff3da', sunK: 1.05, sky: '#90a0d0', skyK: .62, ground: '#bca49a', gK: .48, haze: '#d2e8ea', hazeSun: '#f2f1e2', hazeK: .0019, night: 0, ink: '#33222e', mix: 0 },
  { h: 12.2, sun: [.06, .90, .43], sunCol: '#fff8e8', sunK: 1.10, sky: '#93a5d6', skyK: .66, ground: '#c4ac9a', gK: .52, haze: '#d8edee', hazeSun: '#f2f4e6', hazeK: .0018, night: 0, ink: '#33222e', mix: 0 },
  { h: 15.6, ...HOURS[0], mix: 0 }, { h: 18, ...HOURS[1], mix: 1 }, { h: 19.1, ...HOURS[2], mix: 2 }, { h: 20.3, ...HOURS[3], mix: 3 }, { h: 24, ...HOURS[3], sun: [.06, .82, .50], mix: 3 } ];
export function setDay(h) {
  h = ((h % 24) + 24) % 24; let i = 0; while (DAY[i + 1].h <= h) i++; const a = DAY[i], b = DAY[i + 1], k = (h - a.h) / (b.h - a.h); between(a, b, k, a.mix + b.mix > 4.5 && a.mix !== b.mix); const mix = a.mix + (b.mix - a.mix) * k; sky.mix.value = mix; sky.dawn.value = h < 12 ? 1 : 0;
  { const e = h < 12 ? (h - 6.0) * .16 : (18.25 - h) * .16; sky.sunP.value.set(h < 12 ? .95 : -.95, Math.max(-.2, Math.min(.6, e)), .31).normalize(); }                   // the disc itself: up out of one side of the harbour, down into the other
  { const p = Math.max(0, Math.min(1, ((h < 12 ? h + 24 : h) - 19) / 10.8)); sky.moon.value.set(Math.cos(p * 2.6 + .28) * .9, .20 + .52 * Math.sin(p * Math.PI), .46).normalize(); }
  lamps.on.value = h < 12 ? 3 : (h - 17.7) / 2.1; lamps.off.value = h > 12 ? -3 : (h - 5.3) / 1.7; lamps.win.value = h < 12 ? h < 4 ? Math.max(.07, .30 - h * .09) : h < 6.4 ? .07 + (h - 4) * .16 : Math.max(0, .45 - (h - 6.4) * .5) : h < 20 ? Math.max(0, (h - 17.4) / 2.6) : h < 21.6 ? 1 : 1 - (h - 21.6) * .29; return mix;
}
// Who is lit. The street lamps go on one after another, in the order the lamplighter gets to them, and out again the same way; windows when there is somebody behind them.
export const lamps = { on: { value: 3 }, off: { value: -3 }, win: { value: 1 }, home: { value: new Float32Array(32).fill(1) }, fig: { value: new THREE.Vector2(1, 1) } };
export const LAMPS = `uniform float lampsOn, lampsOff; uniform vec2 fig; float figTree(vec3 p){ return smoothstep(5.4, 3.4, length(p.xz - vec2(-11.5, -32.))) * step(5., p.y); } float lampWay(vec3 p){ return p.z < -44. ? clamp(p.z + 78., 0., 34.) * .01 : p.z < -25. ? .35 + .01 * (abs(p.x + 5.4) * .45 + max(0., p.z + 44.) * .6) : .55 + .01 * abs(p.x + 4.4); } float lampLit(vec3 p){ float s = lampWay(p); return smoothstep(s, s + .02, lampsOn) * (1. - smoothstep(s, s + .02, lampsOff)) * mix(1., fig.x, figTree(p)); }`;
export const lampUni = { lampsOn: lamps.on, lampsOff: lamps.off, fig: lamps.fig };               // fig: how bright it is under the big tree, and whether the lamps that were always there are there

const NOISE = `float hash1(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}`;
const COMMON = `
uniform vec3 sunDir,sunCol,sky,ground,haze,hazeSun,warm,lampPos,starCol,starPos,beamDir,beamPos,inkCol; uniform float hazeK,night,lampK,starK,beamK,time,celLift; uniform sampler2D brush;
vec3 air(vec3 col, vec3 wp){                               // distance is painted too: paler, toward the sky's colour
  vec3 d = wp - cameraPosition; float L = length(d); d /= L; float f = 1. - exp(-pow(L * hazeK, 1.35)); vec3 h = mix(haze, hazeSun, pow(max(0., dot(normalize(vec3(d.x, .0, d.z)), normalize(vec3(sunDir.x, 0., sunDir.z)))), 3.)); return mix(col, h, f); }
float beam(vec3 wp){ vec3 d = wp - beamPos; d.y *= .35; float L = length(d); return (1. - step(abs(wp.x), 17.4) * step(-84., wp.z) * (1. - smoothstep(-44., -42.8, wp.z)) * (1. - smoothstep(9.5, 11.5, wp.y))) * beamK * smoothstep(.955, .995, dot(d / L, beamDir)) * smoothstep(420., 40., L); }
float lampSpots(vec3 wp, vec3 n){                           // the pierced lamp throws an eight-fold pattern of light on the ground
  vec3 d = wp - lampPos; float r = length(d.xz) + max(0., d.y) * .6; float a = atan(d.z, d.x) + time * .12; float ring = r * 1.15; float k = floor(ring); float m = 8. + 8. * mod(k, 2.);
  vec2 q = vec2((fract(a / 6.28318 * m + .5 * mod(k, 2.)) - .5) * r * 6.28318 / m, (fract(ring) - .5) / 1.15); q = abs(q); float star = min(max(q.x, q.y), (q.x + q.y) * .74); return smoothstep(.27, .20, star) * smoothstep(.35, .9, r) * smoothstep(6.5, 2.0, r); }
`;
const SHADOW = `
float softShadow(vec2 jitter, float bias){
#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
  DirectionalLightShadow s = directionalLightShadows[0]; vec4 q = vDirectionalShadowCoord[0]; q.xy += jitter * q.w; return receiveShadow ? getShadow(directionalShadowMap[0], s.shadowMapSize, s.shadowIntensity, s.shadowBias - bias, s.shadowRadius, q) : 1.;
#else
  return 1.;
#endif
}`;
// The same shadow without the grain, for people: a small even grid of taps gives an edge clean enough to look cut out.
const CLEAN = `
float cleanShadow(float bias){
#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
  if (!receiveShadow) return 1.; DirectionalLightShadow s = directionalLightShadows[0]; vec4 q = vDirectionalShadowCoord[0]; vec3 p = q.xyz / q.w; p.z += s.shadowBias - bias; if (p.x < 0. || p.x > 1. || p.y < 0. || p.y > 1. || p.z > 1.) return 1.;
  vec2 t = 1.25 / s.shadowMapSize; float a = 0.; for (int i = -1; i < 2; i++) for (int j = -1; j < 2; j++) a += texture(directionalShadowMap[0], vec3(p.xy + vec2(float(i), float(j)) * t, p.z)); return a / 9.;
#else
  return 1.;
#endif
}`;
// lanterns that can be lit one at a time (only what lives in the nest pays for them)
const FIRELIGHT = `{ float F = 0.; for (int i = 0; i < FIRES; i++) { if (fires[i].w < .01) continue; vec3 df = fires[i].xyz - vW; float lf = length(df); F += fires[i].w * (.42 + .75 * max(0., dot(n, df / lf))) * smoothstep(13., 1.5, lf) / (1. + lf * lf * .055); } F *= 1.9; F = F / (1. + F * .72); col += alb * vec3(1.20, .74, .36) * F; col /= 1. + max(vec3(0.), col - .62) * .62; }`;
const uni = extra => ({ ...THREE.UniformsUtils.clone(THREE.UniformsLib.lights), ...light, ...extra });

// an open door is a hole in a wall. There are never more than a few of them open where you can see
export const holes = { n: 4, a: { value: Array.from({ length: 4 }, () => new THREE.Vector4(0, -999, 0, 0)) }, b: { value: Array.from({ length: 4 }, () => new THREE.Vector4(1, 0, .5, 1)) } };

export function painted(opt = {}) {
  const u = uni({ glowCol: { value: c(opt.glow || '#ffc566') }, flash: { value: 0 }, swayK: { value: opt.sway ?? 1 }, ...lampUni, winK: lamps.win, home: lamps.home, ...(opt.defines?.HOLES ? { holeA: holes.a, holeB: holes.b } : {}) });
  const m = new THREE.ShaderMaterial({
    uniforms: u, lights: true, side: THREE.DoubleSide, vertexColors: true, defines: { ...(opt.defines || {}) },
    vertexShader: `
#include <common>
#include <shadowmap_pars_vertex>
attribute float wid; uniform float time, wind, swayK, winK, home[32]; varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vSway;
void main(){
  #include <beginnormal_vertex>
  #include <defaultnormal_vertex>
  vec3 transformed = position; vec3 on = objectNormal;
  #ifdef USE_INSTANCING
  transformed = (instanceMatrix * vec4(transformed, 1.)).xyz; on = mat3(instanceMatrix) * on;
  #endif
  vec4 w0 = modelMatrix * vec4(transformed, 1.); float s = uv.x * swayK;
#ifdef LEAVES
  if (uv.x > .985) s = 0.;                                      // a door is not a curtain
#endif
  w0.xyz += s * wind * vec3(.16 * sin(time * 1.7 + w0.x * .55 + w0.z * .4) + .05 * sin(time * 4.3 + w0.x * 2.1), .06 * sin(time * 2.6 + w0.z * 1.3 + w0.x), .13 * sin(time * 1.4 + w0.z * .6 + w0.y * .7) + .05 * sin(time * 3.9 + w0.z * 1.9));
  vec4 worldPosition = w0; vec4 mvPosition = viewMatrix * w0; gl_Position = projectionMatrix * mvPosition;
  #include <shadowmap_vertex>
  vW = w0.xyz; vN = normalize(mat3(modelMatrix) * on); vC = color; vGlow = uv.y; vSway = s; if (wid > .5) { int id = int(wid + .5); if (id > 15) vGlow *= home[id - 16]; else { float q = fract(float(id) * .618) * .92; vGlow *= smoothstep(q, q + .06, winK); } }
}`,
    fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${LAMPS}${SHADOW}${opt.defines?.FIRES ? 'uniform vec4 fires[FIRES];' : ''}
uniform vec3 glowCol; uniform float flash; varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vSway;
#ifdef HOLES
uniform vec4 holeA[HOLES], holeB[HOLES];
bool gone(vec3 p){ for (int i = 0; i < HOLES; i++) { vec3 d = p - holeA[i].xyz; if (d.y < .13 || d.y > 3.2) continue; float r = holeB[i].z, z = d.x * holeB[i].y + d.z * holeB[i].x, u = abs(d.x * holeB[i].x - d.z * holeB[i].y) / r; if (z > .2 || z < -2.5) continue; if (z < -.1) { if (u * r < r + .19 && d.y < 2.8) return true; continue; } if (u > 1.) continue; if (d.y < holeB[i].w + r * sqrt(1. - u * u) * (1. + .34 * max(0., 1. - 1.4 * u))) return true; } return false; }
#endif
void main(){
#ifdef HOLES
  if (gone(vW)) discard;
#endif
  vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.); vec3 an = abs(n); vec2 q = an.y > .62 ? vW.xz : an.x > an.z ? vW.zy : vW.xy;
  vec3 b1 = texture2D(brush, q * .115).rgb - .5; vec3 b2 = texture2D(brush, q.yx * .43 + .31).rgb - .5; float big = b1.r, dry = b2.g, tooth = b2.b;
  vec3 alb = vC.rgb; alb *= 1. + big * .42 + dry * .20 + tooth * .10; alb *= mix(vec3(.95, .99, 1.07), vec3(1.05, 1., .93), clamp(.5 + big * 1.6, 0., 1.));      // strokes shift warm and cool, not only light and dark
  float sh = softShadow(vec2(big, dry) * .0035, 0.); float ndl = dot(n, sunDir) + vSway * .15; float lit = smoothstep(-.02, .30, ndl + big * .45 + dry * .22) * sh;
  vec3 amb = mix(ground, sky, n.y * .5 + .5) * (1. + .12 * dry); vec3 col = alb * (amb + sunCol * lit);
  col += alb * sky * .22 * smoothstep(.25, .0, abs(lit - .5)) ;                                                                                    // a wet edge where light meets shade
  float mn = smoothstep(.4, 1., night); float dye = (max(vC.r, max(vC.g, vC.b)) - min(vC.r, min(vC.g, vC.b))) / max(.05, max(vC.r, max(vC.g, vC.b))); dye *= 1. - smoothstep(.50, .62, vC.g / max(.02, vC.r)) * step(vC.g, vC.r); col = mix(col, dot(col, vec3(.25, .60, .15)) * vec3(.26, .74, 2.35), (.90 - .50 * smoothstep(.48, .92, dye)) * mn);      // by moonlight a pale wall, or a dune, is as blue as the sky; what has been dyed or has leaves keeps a little of itself
  float w = vC.a * smoothstep(.15, .9, night) * lampLit(vW); w = mix(w, w * w * 1.15, mn); col += alb * mix(warm, vec3(1., .66, .20), mn) * w * (1.25 + .5 * big);                             // and a lamp is a pool you walk through, not a wash over the wall
  vec3 dl = lampPos - vW; float L = length(dl); float near = lampK * (.35 + .65 * max(0., dot(n, dl / L))) / (1. + L * L * .16) * smoothstep(11., 3., L); col += alb * starCol * near * 1.15; col += alb * starCol * lampK * .55 * lampSpots(vW, n) * step(.25, n.y);
  vec3 ds = starPos - vW; float Ls = length(ds); col += alb * starCol * starK * (.4 + .6 * max(0., dot(n, ds / Ls))) / (1. + Ls * Ls * .10) * 2.2 * smoothstep(24., 5., Ls);
  col += alb * vec3(1., .86, .55) * beam(vW) * (.16 + .46 * max(0., dot(n, normalize(beamPos - vW))));      // it picks out the walls that face it, and leaves the night where it was
  FIRELIGHT
  float g = vGlow * smoothstep(.2, .75, night);
#ifdef TINTED
  float hot = pow(abs(dot(n, normalize(cameraPosition - vW))), 2.2); col = mix(col, vC.rgb * (.95 + .4 * big) + vec3(1., .80, .46) * .62 * hot, g);      // coloured glass, with a flame somewhere behind it
#else
  col = mix(col, glowCol * (.80 + .5 * big + .25 * dry) * (.55 + .55 * vC.r + .3 * vC.g), g);
#endif
  col = mix(col, vec3(1.), flash); gl_FragColor = vec4(air(col, vW), 1.);
  #include <colorspace_fragment>
}`.replace('FIRELIGHT', opt.defines?.FIRES ? FIRELIGHT : '') });
  return m;
}

export function cel(opt = {}) {
  const u = uni({ face: { value: opt.face || null }, hasFace: { value: opt.face ? 1 : 0 }, frontK: { value: opt.front ?? 1 }, tone: { value: c(opt.tone || '#ffffff') }, lit: { value: opt.lit ?? 0 }, soft: { value: 0 }, heat: { value: 0 }, flanks: { value: opt.flanks ? 1 : 0 } });
  return new THREE.ShaderMaterial({
    uniforms: u, lights: true, vertexColors: true, side: opt.side ?? THREE.FrontSide, shadowSide: opt.shadowSide ?? null, defines: { ...(opt.defines || {}) },
    vertexShader: `
#include <common>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
varying vec3 vW, vN; varying vec3 vC; varying vec2 vUv; varying float vX;
void main(){ vX = position.x;
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <defaultnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  #include <project_vertex>
  #include <worldpos_vertex>
  #include <shadowmap_vertex>
  vW = worldPosition.xyz; vN = normalize(mat3(modelMatrix) * objectNormal); vC = color.rgb; vUv = uv;
}`,
    fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${CLEAN}${opt.defines?.FIRES ? 'uniform vec4 fires[FIRES];' : ''}
uniform sampler2D face; uniform float hasFace, frontK, lit, soft, heat, flanks; uniform vec3 tone; varying vec3 vW, vN; varying vec3 vC; varying vec2 vUv; varying float vX;
void main(){
  vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.); vec3 alb = vC * tone; if (heat > .001) alb = mix(alb, vec3(1., .085, .02) * (.35 + .75 * dot(alb, vec3(.33))), heat * (.90 + .08 * sin(time * 9. + vW.y * 5.))); if (hasFace > .5) { vec2 fu = vUv; if (flanks > .5 && fu.x < .5 && fu.y < .5 && vX < 0.) fu.x += .5; vec4 f = textureGrad(face, fu, dFdx(vUv), dFdy(vUv)); alb = mix(alb, f.rgb / max(f.a, .001), f.a); }
  vec3 b = texture2D(brush, vW.xy * .5 + vW.zz * .3).rgb - .5; float sh = smoothstep(.34, .60, cleanShadow(.0012)); vec3 key = normalize(vec3(sunDir.x, max(sunDir.y, .35), sunDir.z)); float front = hasFace * frontK * smoothstep(.49, .40, length(vUv - .5)) * step(.02, vUv.x); float l = smoothstep(.02, .07, (dot(n, key) + front * .62) * mix(min(1., sh * 1.4), 1., front * .55) - .05 + b.g * .02);
  WITHINSIDE
  vec3 lightT = sunCol + mix(ground, sky, .75) * .85, shadeT = mix(ground, sky, .66) * 1.42; vec3 col = alb * mix(shadeT, lightT, l * (.35 + .65 * sh));
  THIN
  float w = smoothstep(.15, .9, night); vec3 dl = lampPos - vW; float L = length(dl); float k = lampK / (1. + L * L * .10) * smoothstep(12., 3., L); float ll = smoothstep(.0, .06, dot(n, dl / L) + .15); col += alb * starCol * k * (.35 + 1.0 * ll);
  vec3 ds = starPos - vW; float Ls = length(ds); col += alb * starCol * starK * (.3 + .9 * smoothstep(0., .06, dot(n, ds / Ls) + .1)) / (1. + Ls * Ls * .10) * 1.6 * smoothstep(24., 5., Ls); col += alb * vec3(1., .86, .55) * beam(vW) * (.2 + .4 * max(0., dot(n, normalize(beamPos - vW)))); col += alb * warm * w * TOWN;
  col = mix(col, mix(mix(vec3(1.25, .80, .30), vec3(1.0, .58, .17), soft), mix(vec3(1.25, 1.08, .72), vec3(1.02, .86, .48), soft), smoothstep(-.2, .8, dot(n, normalize(cameraPosition - vW)))), lit * step(.5, vUv.y) * (1. - hasFace));                // a lamp's own glass
  FIRELIGHT
  col += alb * vec3(1., .42, .16) * heat * .55 * night; gl_FragColor = vec4(air(col * celLift, vW), 1.);
  #include <colorspace_fragment>
}`.replace('WITHINSIDE', opt.inside ? 'if (!gl_FrontFacing) { l = 0.; alb *= vec3(.52, .47, .55); }      // up a sleeve, or under a hem' : '').replace('THIN', opt.thin ? 'col = mix(col, alb * lightT * vec3(.90, .80, .62), smoothstep(.0, -.12, dot(n, key)) * (.3 + .7 * sh));      // paper, with the sun behind it' : '').replace('TOWN', opt.townlit ? '.42' : '.10').replace('FIRELIGHT', opt.defines?.FIRES ? FIRELIGHT : '') });
}

// ---------------------------------------------------------------- indoors
// A room has its own weather: what comes in at the window, what the lamps do, and a warm sort of dusk everywhere else.
// Each point of it was asked in Blender how much window it can see (uv.x) and how much lamp (alpha). The sun itself is
// worked out here, through the real shape of each window, so that a patch of it crosses the carpet as the day goes on.
const WITHIN = [
  { h: 0, amb: '#33457a', aK: .62, win: '#5e86cf', wK: .42, sun: '#86aef2', sK: .55, pane: '#2c4c86', lampK: 1 },
  { h: 4.6, amb: '#33457a', aK: .62, win: '#5e86cf', wK: .42, sun: '#86aef2', sK: .45, pane: '#2c4c86', lampK: 1 },
  { h: 5.5, amb: '#5d6390', aK: .62, win: '#a3a9d4', wK: .60, sun: '#c9b6d8', sK: .0, pane: '#a6a4cc', lampK: .8 },
  { h: 6.5, amb: '#a2909a', aK: .66, win: '#f2cdb8', wK: .86, sun: '#ffc896', sK: 1.35, pane: '#ffe2cc', lampK: .25 },
  { h: 8.5, amb: '#b09c98', aK: .74, win: '#f6ecd6', wK: 1.30, sun: '#ffe4b4', sK: 1.75, pane: '#fff6e2', lampK: 0 },
  { h: 12.2, amb: '#b8a49a', aK: .78, win: '#f8f0de', wK: 1.38, sun: '#fff0cc', sK: 1.85, pane: '#fffbef', lampK: 0 },
  { h: 15.6, amb: '#b59c8c', aK: .74, win: '#f8e4c0', wK: 1.30, sun: '#ffdca0', sK: 1.75, pane: '#fff2d4', lampK: 0 },
  { h: 17.8, amb: '#94788a', aK: .62, win: '#f4b888', wK: 1.05, sun: '#ffae66', sK: 1.45, pane: '#ffd09a', lampK: .35 },
  { h: 19.0, amb: '#4c5384', aK: .60, win: '#7f86bf', wK: .50, sun: '#b59ab8', sK: .0, pane: '#6673ae', lampK: 1 },
  { h: 20.3, amb: '#33457a', aK: .62, win: '#5e86cf', wK: .42, sun: '#86aef2', sK: .55, pane: '#2c4c86', lampK: 1 }, { h: 24, amb: '#33457a', aK: .62, win: '#5e86cf', wK: .42, sun: '#86aef2', sK: .55, pane: '#2c4c86', lampK: 1 } ];
export const indoor = { amb: { value: c('#998') }, win: { value: c('#fff') }, sunIn: { value: c('#fff') }, paneCol: { value: c('#fff') }, dirIn: { value: new THREE.Vector3(.5, .6, -.6).normalize() }, lampI: { value: 0 }, fireI: { value: 1 }, panes: { value: Array.from({ length: 6 }, () => new THREE.Vector4()) }, paneZ: { value: -2.5 }, want: 0 };
export function setIndoor(h) {
  h = ((h % 24) + 24) % 24; let i = 0; while (WITHIN[i + 1].h <= h) i++; const a = WITHIN[i], b = WITHIN[i + 1], k = (h - a.h) / (b.h - a.h), m = (o, n, q) => { A.set(a[n]).multiplyScalar(q ? a[q] : 1); B.set(b[n]).multiplyScalar(q ? b[q] : 1); o.value.copy(A.lerp(B, k)); };
  m(indoor.amb, 'amb', 'aK'); m(indoor.win, 'win', 'wK'); m(indoor.sunIn, 'sun', 'sK'); m(indoor.paneCol, 'pane'); indoor.want = a.lampK + (b.lampK - a.lampK) * k; const day = h > 5.6 && h < 19, u = day ? (h - 6) / 12.6 : (((h + 6) % 24) - .6) / 11.4, e = Math.sin(Math.PI * Math.max(.04, Math.min(.96, u)));
  indoor.dirIn.value.set(Math.cos(Math.PI * u) * (day ? .95 : .55), .30 + .85 * e, -.62).normalize();
}
export function room(opt = {}) {
  const { want, ...I } = indoor, u = uni({ ...I, patchK: { value: opt.patch ?? 1 }, tint: { value: c(opt.tint || '#ffffff') } });
  return new THREE.ShaderMaterial({ uniforms: u, lights: true, side: THREE.DoubleSide, vertexColors: true,
    vertexShader: `
#include <common>
#include <shadowmap_pars_vertex>
varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vWin;
void main(){
  #include <beginnormal_vertex>
  #include <defaultnormal_vertex>
  vec3 transformed = position; vec3 on = objectNormal;
  #ifdef USE_INSTANCING
  transformed = (instanceMatrix * vec4(transformed, 1.)).xyz; on = mat3(instanceMatrix) * on;
  #endif
  vec4 worldPosition = modelMatrix * vec4(transformed, 1.); vec4 mvPosition = viewMatrix * worldPosition; gl_Position = projectionMatrix * mvPosition;
  #include <shadowmap_vertex>
  vW = worldPosition.xyz; vN = normalize(mat3(modelMatrix) * on); vC = color; vGlow = uv.y; vWin = uv.x;
}`,
    fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${SHADOW}
uniform vec3 amb, win, sunIn, paneCol, dirIn, tint; uniform float lampI, fireI, patchK, paneZ; uniform vec4 panes[6]; varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vWin;
float patchAt(vec3 p){                                       // stand here and look back at the sun: is there a window in the way?
  if (dirIn.z > -.05) return 0.; float t = (paneZ - p.z) / dirIn.z; if (t < .02) return 0.; vec2 q = p.xy + dirIn.xy * t; float s = 0., b = .012 + t * .012;
  for (int i = 0; i < 6; i++) { vec4 w = panes[i]; float r = abs(w.z); if (r < .01) continue; float u = abs(q.x - w.x) / r, y = q.y - w.y; if (u > 1.05 || y < -.05 || y > w.w + .2) continue; float top = w.w - r * 1.187 + r * sqrt(max(0., 1. - u * u)) * (1. + .34 * max(0., 1. - 1.4 * u)); float k = smoothstep(top + b, top - b, y) * smoothstep(1. + b / r, 1. - b / r, u) * smoothstep(-b, b, y); if (w.z > 0.) { float st = r * .385; vec2 g = abs(fract(vec2(q.x - w.x + y, q.x - w.x - y) / st / 1.414) - .5) * st * 1.414; k *= mix(1., smoothstep(.012 - b * .3, .026 + b, min(g.x, g.y)), step(y, w.w * .56)); } s += k; }
  return min(1., s); }
void main(){
  vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.); vec3 an = abs(n); vec2 q = an.y > .62 ? vW.xz : an.x > an.z ? vW.zy : vW.xy;
  vec3 b1 = texture2D(brush, q * .17).rgb - .5; vec3 b2 = texture2D(brush, q.yx * .61 + .31).rgb - .5; float big = b1.r, dry = b2.g, tooth = b2.b;
  vec3 alb = vC.rgb * tint; alb *= 1. + big * .34 + dry * .16 + tooth * .08; alb *= mix(vec3(.96, .99, 1.05), vec3(1.04, 1., .94), clamp(.5 + big * 1.6, 0., 1.));
  float sh = softShadow(vec2(big, dry) * .0035, 0.); float w = vWin * (1. + big * .5 + dry * .25);
  vec3 col = alb * (amb * (.86 + .14 * n.y + .10 * dry) + win * w * mix(.62, 1., sh));
  float p = patchK * patchAt(vW + n * .01) * smoothstep(.02, .22, dot(n, dirIn) + big * .16) * smoothstep(.25, .6, sh + dry * .3); col += alb * sunIn * p * (.92 + .5 * big);
  float a = vC.a * lampI; col += alb * mix(vec3(1.18, .70, .33), vec3(1.10, .80, .46), smoothstep(.35, .95, vC.a)) * a * (1.55 + .7 * big) * mix(.80, 1., sh);
  float g = vGlow; if (g > .001) { vec3 gl = vC.a > .995 ? vC.rgb * mix(.55, 1.45, clamp(lampI, 0., 1.)) : paneCol * mix(.80 + .25 * vC.rgb, vC.rgb * 1.08, step(.8, g) * step(g, .9)) * (1. + .22 * big); col = mix(col, gl, g > .8 ? 1. : g); }
  col /= 1. + max(vec3(0.), col - .72) * .55; gl_FragColor = vec4(col, 1.);
  #include <colorspace_fragment>
}` });
}

// The ink line: the figure again, slightly swollen, seen only from behind. It swells and thins like a pen.
export function ink(opt = {}) {
  return new THREE.ShaderMaterial({
    uniforms: { ...light, width: { value: opt.width ?? 1 } }, side: THREE.BackSide, vertexColors: true,
    vertexShader: `
#include <common>
#include <skinning_pars_vertex>
uniform float width; varying vec3 vC, vW;
${NOISE}
void main(){
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 wp = modelMatrix * vec4(transformed, 1.); vec3 n = normalize(mat3(modelMatrix) * objectNormal); float d = length(wp.xyz - cameraPosition); float pen = .72 + .5 * sin(position.y * 9. + position.x * 7.) * sin(position.z * 8. + 1.);
  wp.xyz += n * width * pen * clamp(d * .00165, .0032, .035); vW = wp.xyz; vC = color.rgb; gl_Position = projectionMatrix * viewMatrix * wp; gl_Position.z += .0002 * gl_Position.w;
}`,
    fragmentShader: `${COMMON}
varying vec3 vC, vW;
void main(){ vec3 col = mix(inkCol, vC * inkCol * 3.2, .35); gl_FragColor = vec4(air(col, vW), 1.);
  #include <colorspace_fragment>
}` });
}

// ---------------------------------------------------------------- sky
const MOON = new THREE.Vector3(.80, .36, .42).normalize(), SUNK = new THREE.Vector3(-.95, .035, .31).normalize();
export const sky = { a: { value: null }, b: { value: null }, n: { value: null }, mix: { value: 0 }, dawn: { value: 0 }, moon: { value: MOON.clone() }, sunP: { value: SUNK.clone() } };
export const SKYFN = `
uniform sampler2D skyA, skyB, skyN; uniform float skyMix, skyDawn;
vec3 skyAt(vec3 d){ float u = atan(d.x, d.z) / 6.2831853 + .5; float e = asin(clamp(d.y, -1., 1.)) * 57.29578; float v = clamp((e + 4.) / 86., .012, .995); vec2 q = vec2(u, v);
  vec3 a = textureLod(skyA, q, 0.).rgb, b = textureLod(skyB, skyDawn > .5 ? vec2(1. - q.x, q.y) : q, 0.).rgb, n = textureLod(skyN, q, 0.).rgb; if (skyDawn > .5) b = mix(b, dot(b, vec3(.3, .5, .2)) * vec3(1.0, 1.0, 1.05), .46) + vec3(.03, .03, .035); vec3 col = mix(a, b, smoothstep(.0, 1., skyMix)); n = mix(n, dot(n, vec3(.3, .5, .2)) * vec3(.20, .68, 2.5), .62); return mix(col, n, smoothstep(1.15, 2.6, skyMix)); }`;
export const skyUni = { skyA: sky.a, skyB: sky.b, skyN: sky.n, skyMix: sky.mix, skyDawn: sky.dawn };
export function skyDome() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, uniforms: { ...light, ...skyUni, moon: sky.moon, sunP: sky.sunP }, vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `${COMMON}${SKYFN}
uniform vec3 moon, sunP; varying vec3 vD;
void main(){ vec3 d = normalize(vD); vec3 col = skyAt(d); vec3 b = texture2D(brush, vec2(atan(d.x, d.z) * 3., d.y * 5.)).rgb - .5;
  float s = acos(clamp(dot(d, sunP), -1., 1.)) + b.g * .004; float low = smoothstep(.25, .9, skyMix) * smoothstep(1.75, 1.2, skyMix); col = mix(col, vec3(1., .93, .68), low * smoothstep(.072, .066, s)); col += vec3(1., .55, .2) * low * exp(-s * 7.) * .45;
  float mk = smoothstep(1.7, 2.4, skyMix); float r = acos(clamp(dot(d, moon), -1., 1.)); vec3 t = normalize(cross(vec3(0., 1., 0.), moon)), bt = cross(moon, t); vec2 p = vec2(dot(d, t), dot(d, bt)) / .082; float disc = smoothstep(1.02, .97, length(p) + b.g * .05);
  float sea = smoothstep(.42, .36, length(p - vec2(-.3, .25)) + b.r * .3) * .5 + smoothstep(.30, .24, length(p - vec2(.32, -.05)) + b.r * .3) * .4 + smoothstep(.22, .17, length(p - vec2(-.12, -.42)) + b.r * .2) * .4; vec3 mc = mix(vec3(1., .96, .82), vec3(.78, .80, .74), sea); mc *= .92 + .12 * p.x * -1. + b.r * .25;
  col = mix(col, mc, disc * mk); col += vec3(.45, .62, .85) * mk * exp(-max(0., r - .08) * 9.) * .30; float tw = step(.965, hash(floor(d.xz / max(.2, d.y) * 60.))); 
  gl_FragColor = vec4(col, 1.);
  #include <colorspace_fragment>
}`.replace('float tw = step(.965, hash(floor(d.xz / max(.2, d.y) * 60.))); ', '') });
  const o = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 32), m); o.frustumCulled = false; o.renderOrder = -10; return o;
}

// a soft round of light, for lamps and the star
let dot; const dotTex = () => { if (dot) return dot; const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.12, 'rgba(255,255,255,.62)'); g.addColorStop(.35, 'rgba(255,255,255,.2)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); dot = new THREE.CanvasTexture(cv); return dot; };
// many small lights, drawn as one thing: a point each, with a colour and how bright it is just now
export function sparks(most) {
  const g = new THREE.BufferGeometry(), pos = new Float32Array(most * 3), col = new Float32Array(most * 3), k = new Float32Array(most); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('col', new THREE.BufferAttribute(col, 3)); g.setAttribute('k', new THREE.BufferAttribute(k, 1)); g.setDrawRange(0, 0);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { night: light.night, time: light.time, px: { value: 600 } }, vertexShader: `attribute vec3 col; attribute float k; uniform float night, time, px; varying vec3 c; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * p; gl_Position.z -= .02 * gl_Position.w / max(1., -p.z) * 14.; float a = smoothstep(.2, .75, night) * k * (.88 + .12 * sin(time * 4.7 + position.x * 9.) * sin(time * 2.9 + position.z * 5.)) * smoothstep(300., 50., -p.z); c = mix(col, vec3(1., .74, .38), .45) * a; gl_PointSize = px * 1.7 / max(1., -p.z); }`, fragmentShader: `varying vec3 c; void main(){ float r = length(gl_PointCoord - .5) * 2.; float g = pow(max(0., 1. - r), 2.6) * .50 + smoothstep(.20, .02, r) * .35; gl_FragColor = vec4(c * g, 1.); }` }); const mesh = new THREE.Points(g, m); mesh.frustumCulled = false; mesh.renderOrder = 5; return { mesh, pos, col, k };
}
export function glow(col = '#ffbe62', size = 1, k = 1) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex(), color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: k, fog: false })); s.scale.setScalar(size); return s; }
