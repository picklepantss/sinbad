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
  spotK: { value: 1 }, time: { value: 0 }, wind: { value: 1 }, passing: { value: [new THREE.Vector4(0, -99, 0, 0), new THREE.Vector4(0, -99, 0, 0)] }, brush: { value: null }, celLift: { value: 1 }, inkCol: { value: c('#241a2c') },
  under: { value: new THREE.Vector4(0, 0, 0, 0) },                                                   // inside the sea. x: 1 if that's where you're looking from; y: how high up the top of it is; z: how much day there is up there; w: how strongly it dances on things
  magT: { value: null }, magPos: { value: new THREE.Vector4(0, -99, 0, 0) }, magO: { value: new THREE.Vector4(0, -.4, .5, 1) }, magS: { value: new THREE.Vector4(0, 0, 0, 0) },      // a lamp with a paper shade that turns. magPos: where, and how bright; magO: how far round it is, how far down and up the paper goes (as slopes), how far the light gets; magS: somebody's bedsheet, hung up in the way of it (from x to x, at z, and whether it's there)
  glowT: { value: null }, glowBox: { value: new THREE.Vector4(0, 0, 1, 1) }, glowY: { value: new THREE.Vector4(0, 1, 0, 0) },                    // coloured lamps, for places that have any: a small picture of the ground with their light on it
};
light.sunBase = new THREE.Vector3(-.55, .5, .55).normalize(); light.sunP_ = 1;                       // sunP_: how high the disc itself is
// afternoon -> sunset -> dusk -> night. `sky` is light from above, `ground` bounced light from below.
const BARE = ['#fff', '#fff', '#fff', '#fff'], HOURS = [
  { t: 0, sun: [-.62, .56, .50], sunCol: '#fff0cd', sunK: 1.02, sky: '#8f9bc9', skyK: .60, ground: '#b79a94', gK: .46, haze: '#cde4e6', hazeSun: '#f1efdc', hazeK: .0020, night: 0, ink: '#33222e', g: BARE, m: '#a8bcc8' },
  { t: 1, sun: [-.86, .20, .47], sunCol: '#ffb877', sunK: 1.0, sky: '#7d7fb6', skyK: .62, ground: '#97838f', gK: .44, haze: '#aeb0b8', hazeSun: '#f3c08c', hazeK: .0026, night: .35, ink: '#2c1c30', g: BARE, m: '#94809c' },
  { t: 2, sun: [-.70, .22, .60], sunCol: '#8d8fc4', sunK: .42, sky: '#5a6aa8', skyK: .62, ground: '#4f5486', gK: .44, haze: '#4b638f', hazeSun: '#8a7a9a', hazeK: .0027, night: .85, ink: '#1c1730', g: BARE, m: '#3c4c7c', st: .25 },
  { t: 3, sun: [.62, .60, .48], sunCol: '#a9c6f2', sunK: .60, sky: '#40589a', skyK: .60, ground: '#34406f', gK: .42, haze: '#2a56a0', hazeSun: '#4478bc', hazeK: .0024, night: 1, ink: '#161328', g: BARE, m: '#1c3a72', st: .9 },
];
const A = new THREE.Color(), B = new THREE.Color();
const S1 = new THREE.Vector3();
function between(a, b, k, dim) {
  const m = (n, kn) => { A.set(a[n]); B.set(b[n]); if (kn) { A.multiplyScalar(a[kn]); B.multiplyScalar(b[kn]); } return A.lerp(B, k); }, d = light.sunDir.value;
  d.fromArray(a.sun).lerp(S1.fromArray(b.sun), k).normalize(); if (dim) d.y = Math.max(.2, d.y), d.normalize(); light.sunBase.copy(d);
  light.sunCol.value.copy(m('sunCol', 'sunK')).multiplyScalar(dim ? 1 - .55 * Math.sin(k * Math.PI) : 1); light.sky.value.copy(m('sky', 'skyK')); light.ground.value.copy(m('ground', 'gK')); light.haze.value.copy(m('haze')); light.hazeSun.value.copy(m('hazeSun')); light.inkCol.value.copy(m('ink'));
  light.hazeK.value = a.hazeK + (b.hazeK - a.hazeK) * k; light.night.value = a.night + (b.night - a.night) * k;
}
export function setHour(t) { t = Math.max(0, Math.min(3, t)); const i = Math.min(2, Math.floor(t)), k = t - i; between(HOURS[i], HOURS[i + 1], k, t > 2 && t < 3); sky.mix.value = t; sky.dawn.value = 0; sky.moon.value.copy(MOON); sky.sunP.value.copy(SUNK); now.a = now.b = null; gradient(HOURS[i], HOURS[i + 1], k); lamps.on.value = 3; lamps.off.value = -3; lamps.win.value = 1; }
// Whoever stays long enough gets a whole day of it. `mix` is where that hour stands on the evening's scale: morning is an evening the other way round.
// Each hour may have a sky of its own over the painted ones, mixed the way a background painter mixes one: a few flat colours, laid from the horizon up.
// g: horizon, low, middle, top. f: how much of it. c, ck: long flat clouds. st: stars. m: the mountains, which are only ever one colour. sea: deep, middle, pale, foam, glitter
const NIGHT = { ...HOURS[3], g: ['#2c5c9a', '#234c8a', '#1b3d78', '#142f62'], f: .16, c: '#8fb2e0', ck: 0, st: 1, m: '#1c3a72', mix: 3 }, NOON = { night: 0, ink: '#33222e', c: '#ffffff', ck: 0, st: 0, mix: 0 };
// every evening ends green, and then blue, with the first stars in it
const DUSK = [
  { h: 19.45, sun: [-.60, .34, .62], sunCol: '#9fc4c4', sunK: .46, sky: '#5f9ea2', skyK: .60, ground: '#4a6f7c', gK: .44, haze: '#3b8697', hazeSun: '#5aa3a0', hazeK: .0025, night: .74, ink: '#14202c', g: ['#4f9fa8', '#238091', '#217f7c', '#2f8a62'], f: 1, c: '#1b5a66', ck: .35, st: .9, m: '#1c4c5c', mix: 2.3, sea: ['#0f4a60', '#1c7484', '#6fc0b4', '#d5efe2', '#e8f4d8'] },
  { h: 20.5, sun: [-.10, .62, .60], sunCol: '#9fc4e4', sunK: .52, sky: '#47739e', skyK: .60, ground: '#3a5a78', gK: .43, haze: '#2a6488', hazeSun: '#3f7f98', hazeK: .0024, night: .94, ink: '#141a2a', g: ['#2f7298', '#1c5a80', '#185c72', '#1c6458'], f: .9, c: '#16445c', ck: .15, st: 1, m: '#173c5e', mix: 2.8, sea: ['#0d3354', '#195a78', '#5298b0', '#b8d8e0', '#e4f0ec'] },
];
// and every evening gets there its own way
const EVES = {
  red: [
    { h: 17.45, sun: [-.88, .24, .40], sunCol: '#ffa552', sunK: 1.12, sky: '#a56a80', skyK: .64, ground: '#b8735a', gK: .48, haze: '#f2a05e', hazeSun: '#ffc070', hazeK: .0025, night: .08, ink: '#3a1a24', g: ['#ffc15a', '#ff8d3c', '#f36a30', '#e25534'], f: 1, c: '#e2562f', ck: .25, st: 0, m: '#a34a34', mix: .8, sea: ['#3f4a70', '#9a5f68', '#ffb072', '#ffe6bc', '#ffe08a'] },
    { h: 18.15, sun: [-.90, .17, .40], sunCol: '#ff8440', sunK: 1.10, sky: '#96546e', skyK: .62, ground: '#a55a4c', gK: .46, haze: '#e8683c', hazeSun: '#ff9548', hazeK: .0026, night: .28, ink: '#32131f', g: ['#ff9a42', '#f8602c', '#ee4a2a', '#d83c30'], f: 1, c: '#c73a2a', ck: .3, st: 0, m: '#6f2327', mix: 1, sea: ['#37355a', '#8a3f52', '#ff8a52', '#ffd0a0', '#ffd074'] },
    { h: 18.75, sun: [-.84, .20, .48], sunCol: '#d07a72', sunK: .62, sky: '#7a5276', skyK: .60, ground: '#6c4a62', gK: .44, haze: '#a84e52', hazeSun: '#d9684c', hazeK: .0026, night: .56, ink: '#261224', g: ['#f0703c', '#c84644', '#8a3c56', '#4b3a66'], f: 1, c: '#6d2b45', ck: .5, st: .1, m: '#47203a', mix: 1.6, sea: ['#262c54', '#5d3d62', '#d87a66', '#f0c0a8', '#ffc08a'] } ],
  rose: [
    { h: 17.45, sun: [-.88, .25, .40], sunCol: '#ffd093', sunK: 1.06, sky: '#8a86b8', skyK: .62, ground: '#ae8f90', gK: .46, haze: '#dcc3b8', hazeSun: '#fbd6a4', hazeK: .0024, night: .06, ink: '#30202f', g: ['#ffe0a4', '#fcc79c', '#e9b3ae', '#a9a6c6'], f: .72, c: '#f2a48e', ck: .5, st: 0, m: '#a98a9c', mix: .8, sea: ['#2b6480', '#6c97a6', '#f0ccae', '#fff0dc', '#ffe6a8'] },
    { h: 18.15, sun: [-.90, .18, .40], sunCol: '#ffb074', sunK: 1.0, sky: '#8279ae', skyK: .62, ground: '#9d8089', gK: .45, haze: '#cfa3a4', hazeSun: '#f8b688', hazeK: .0026, night: .32, ink: '#2c1c30', g: ['#ffc78a', '#f89f86', '#d58a9e', '#8c86b4'], f: .70, c: '#e07f7c', ck: .75, st: 0, m: '#7d6084', mix: 1, sea: ['#2a5478', '#75819a', '#f3b49a', '#ffe6d0', '#ffd894'] },
    { h: 18.75, sun: [-.82, .20, .50], sunCol: '#b592b0', sunK: .56, sky: '#6c70a8', skyK: .61, ground: '#6a5f80', gK: .44, haze: '#8b7d9c', hazeSun: '#c08c98', hazeK: .0026, night: .58, ink: '#221a30', g: ['#eaa08a', '#b77d96', '#756f9e', '#46608e'], f: .85, c: '#7a5a86', ck: .5, st: .12, m: '#4a4a74', mix: 1.6, sea: ['#24406c', '#50668e', '#b598ac', '#e6d4dc', '#e6c4cc'] } ],
  brown: [
    { h: 17.45, sun: [-.88, .24, .40], sunCol: '#ffc067', sunK: 1.06, sky: '#8f7c74', skyK: .60, ground: '#9c7a5a', gK: .47, haze: '#dfb06a', hazeSun: '#ffd07c', hazeK: .0025, night: .10, ink: '#2e1f1a', g: ['#ffd275', '#f0ae4a', '#c68438', '#86613c'], f: 1, c: '#6a4a30', ck: .8, st: 0, m: '#7a5636', mix: .8, sea: ['#2f4a50', '#7a7a58', '#f0c47c', '#fff0cc', '#ffe49a'] },
    { h: 18.2, sun: [-.90, .17, .40], sunCol: '#ffa03c', sunK: 1.0, sky: '#6c5a58', skyK: .56, ground: '#765439', gK: .44, haze: '#b07a34', hazeSun: '#f6ab44', hazeK: .0026, night: .42, ink: '#1f1512', g: ['#ffb544', '#c4801f', '#664a20', '#2e2821'], f: 1, c: '#17110f', ck: 1, st: .1, m: '#33231a', mix: 1.05, sea: ['#1c2c34', '#5c4c34', '#dc9a48', '#f6dcae', '#ffc862'] },
    { h: 18.8, sun: [-.82, .20, .50], sunCol: '#a08a80', sunK: .48, sky: '#55606a', skyK: .58, ground: '#514c4c', gK: .43, haze: '#6a5c44', hazeSun: '#b07c3c', hazeK: .0026, night: .64, ink: '#17141a', g: ['#c8782a', '#6f5128', '#33403c', '#1f3a3c'], f: 1, c: '#120f12', ck: 1, st: .3, m: '#1d1f22', mix: 1.7, sea: ['#122a34', '#34443e', '#a07c4c', '#d8ccae', '#e6b46c'] } ],
};
const MORN = [
  { h: 0, ...NIGHT, sun: [.06, .82, .50] },
  { h: 4.4, ...NIGHT, sun: [-.60, .48, .52] },
  { h: 5.35, sun: [.74, .20, .58], sunCol: '#b3bdd6', sunK: .42, sky: '#5f7db8', skyK: .62, ground: '#50628c', gK: .44, haze: '#7f9cb4', hazeSun: '#e0bfa8', hazeK: .0028, night: .80, ink: '#1f1933', g: ['#f0c39c', '#a8b2bc', '#5790a8', '#2a5f8c'], f: .92, c: '#4d6a92', ck: .4, st: .5, m: '#3f5f88', mix: 2, sea: ['#1d4468', '#4a7f98', '#c8c4bc', '#eee8e0', '#f4d8c0'] },
  { h: 6.2, sun: [.90, .19, .42], sunCol: '#ffcfa4', sunK: 1.02, sky: '#8a98c8', skyK: .62, ground: '#a8939a', gK: .45, haze: '#dcc8c8', hazeSun: '#ffdcb4', hazeK: .0027, night: .22, ink: '#2e1f33', g: ['#ffe2ac', '#fcc0a0', '#e0b0c0', '#86a6cf'], f: .88, c: '#f58f80', ck: .7, st: .05, m: '#a08cac', mix: 1.05, sea: ['#2c6484', '#7a9fb0', '#fbd0b4', '#fff2e2', '#ffeab4'] },
  { h: 7.7, sun: [.80, .38, .50], sunCol: '#ffeac6', sunK: 1.03, sky: '#8b9ccf', skyK: .61, ground: '#b29b9e', gK: .46, haze: '#cfe0e4', hazeSun: '#f9ecd4', hazeK: .0022, ...NOON, mix: .16, g: ['#fdf2d6', '#dcebe2', '#97d0de', '#57a7d2'], f: .62, m: '#a9bccb' },
  { h: 9.4, sun: [.60, .62, .50], sunCol: '#fff3da', sunK: 1.06, sky: '#90a2d4', skyK: .63, ground: '#bca49a', gK: .48, haze: '#d2e8ea', hazeSun: '#f2f1e2', hazeK: .0018, ...NOON, g: ['#eef8ec', '#c4e8e8', '#7bc9df', '#3f9bd0'], f: .55, m: '#a7c4d2' },
  { h: 12.2, sun: [.06, .90, .43], sunCol: '#fff8e8', sunK: 1.12, sky: '#94a8dc', skyK: .67, ground: '#c6ae9a', gK: .53, haze: '#d9eef0', hazeSun: '#f2f4e6', hazeK: .0016, ...NOON, g: ['#f3faee', '#c9eeee', '#74cbe6', '#3294d6'], f: .74, m: '#acc9d6' },
  { h: 15.4, ...HOURS[0], hazeK: .0018, ...NOON, g: ['#faf3da', '#d6ebe0', '#8dd0dc', '#4aa3cf'], f: .55, m: '#a8bcc8' },
  { h: 16.7, sun: [-.80, .40, .45], sunCol: '#ffe0a0', sunK: 1.08, sky: '#8d94c4', skyK: .61, ground: '#bb9a86', gK: .47, haze: '#e6ddc4', hazeSun: '#fdecbc', hazeK: .0021, ...NOON, mix: .3, g: ['#ffeab4', '#f4e6c4', '#b3d3cf', '#6aa9c4'], f: .85, m: '#b4a89c' },
];
// the first one is orange, because that is what you came for
const WHICH = ['brown', 'red', 'rose'], DAYS = {}; for (const k in EVES) DAYS[k] = [...MORN, ...EVES[k], ...DUSK, { h: 21.4, ...NIGHT }, { h: 24, ...NIGHT, sun: [.06, .82, .50] }];
for (const D of Object.values(DAYS)) for (const q of D) for (const n in q) if (typeof q[n] === 'string') q[n] = c(q[n]); else if (n === 'g' || n === 'sea') q[n] = q[n].map(x => x.isColor ? x : c(x));
export const huge = { k: 0, at: new THREE.Vector3(.10, .30, .95).normalize(), r: { value: .082 }, R: .15 };      // some nights the moon comes closer than it ought to
export const now = { a: null, b: null, k: 0, eve: 'red' };                                              // the two hours we're between
export function setDay(h, day = 1) {
  h = ((h % 24) + 24) % 24; const D = DAYS[now.eve = WHICH[((day % 3) + 3) % 3]]; let i = 0; while (D[i + 1].h <= h) i++; const a = D[i], b = D[i + 1], k = (h - a.h) / (b.h - a.h); between(a, b, k, a.mix + b.mix > 4.2 && a.mix !== b.mix); const mix = a.mix + (b.mix - a.mix) * k; sky.mix.value = mix; sky.dawn.value = h < 12 ? 1 : 0; now.a = a; now.b = b; now.k = k; gradient(a, b, k);
  { const e = h < 12 ? (h - 6.0) * .16 : (18.25 - h) * .16; light.sunP_ = e; sky.sunP.value.set(h < 12 ? .95 : -.97, Math.max(-.2, Math.min(.6, e)), h < 12 ? .31 : .22).normalize(); }                   // the disc itself: up out of one side of the harbour, down into the other
  { const p = Math.max(0, Math.min(1, ((h < 12 ? h + 24 : h) - 19) / 10.8)); sky.moon.value.set(Math.cos(p * 2.6 + .28) * .9, .20 + .52 * Math.sin(p * Math.PI), .46).normalize(); if (huge.k > 0) sky.moon.value.lerp(huge.at, huge.k).normalize(); huge.r.value = .082 + (huge.R - .082) * huge.k; }
  lamps.on.value = h < 12 ? 3 : (h - 17.7) / 2.1; lamps.off.value = h > 12 ? -3 : (h - 5.3) / 1.7; lamps.win.value = h < 12 ? h < 4 ? Math.max(.07, .30 - h * .09) : h < 6.4 ? .07 + (h - 4) * .16 : Math.max(0, .45 - (h - 6.4) * .5) : h < 20 ? Math.max(0, (h - 17.4) / 2.6) : h < 21.6 ? 1 : 1 - (h - 21.6) * .29; return mix;
}
function gradient(a, b, k) { const S = sky, l = (n, m = 0) => (a[n] ?? m) + ((b[n] ?? m) - (a[n] ?? m)) * k; for (let i = 0; i < 4; i++) { A.set((a.g || b.g)[i]); B.set((b.g || a.g)[i]); S.g.value[i].copy(A.lerp(B, k)); } S.k.value.set(l('f'), l('ck'), l('st'), 1); S.c.value.copy(A.set(a.c || b.c).lerp(B.set(b.c || a.c), k)); S.m.value.copy(A.set(a.m).lerp(B.set(b.m), k)); }
// Who is lit. The street lamps go on one after another, in the order the lamplighter gets to them, and out again the same way; windows when there is somebody behind them.
export const lamps = { on: { value: 3 }, off: { value: -3 }, win: { value: 1 }, home: { value: new Float32Array(32).fill(1) }, fig: { value: new THREE.Vector2(1, 1) } };
export const LAMPS = `uniform float lampsOn, lampsOff; uniform vec2 fig; float figTree(vec3 p){ return smoothstep(5.4, 3.4, length(p.xz - vec2(-11.5, -32.))) * step(5., p.y); } float lampWay(vec3 p){ return p.z < -44. ? clamp(p.z + 78., 0., 34.) * .01 : p.z < -25. ? .35 + .01 * (abs(p.x + 5.4) * .45 + max(0., p.z + 44.) * .6) : .55 + .01 * abs(p.x + 4.4); } float lampLit(vec3 p){ float s = lampWay(p); return smoothstep(s, s + .02, lampsOn) * (1. - smoothstep(s, s + .02, lampsOff)) * mix(1., fig.x, figTree(p)); }`;
export const lampUni = { lampsOn: lamps.on, lampsOff: lamps.off, fig: lamps.fig };               // fig: how bright it is under the big tree, and whether the lamps that were always there are there

// the sea from the inside: what colour there is when there's nothing in the way, by which way you look; and the net of light that lies on everything
export const UNDER = `
uniform vec4 under;
vec3 water(vec3 d){ float day = under.z, u = d.y, s = max(0., dot(d, normalize(vec3(sunDir.x * .7, max(.62, sunDir.y * 1.6), sunDir.z * .7)))); vec3 lo = mix(vec3(.004, .020, .060), vec3(.006, .080, .150), day), mi = mix(vec3(.008, .052, .135), vec3(.022, .235, .330), day), hi = mix(vec3(.030, .150, .300), vec3(.230, .660, .680), day);
  return mix(mix(mi, lo, smoothstep(.05, -.75, u)), hi, smoothstep(-.02, .85, u)) + mix(vec3(.02, .06, .10), vec3(.52, .54, .34), day) * pow(s, 5.) * .60; }
float net(vec2 p, float t){ vec2 q = p + .35 * vec2(sin(p.y * .9 + t * .7), sin(p.x * .8 - t * .6)); float a = sin(q.x * 1.55 + 1.1 * sin(q.y * 1.15 + t * .55)) + sin(q.y * 1.75 + 1.1 * sin(q.x * 1.25 - t * .47)), b = sin(q.x * 2.6 - 1.2 * sin(q.y * 1.9 - t * .62) + 2.) + sin(q.y * 2.3 + 1.2 * sin(q.x * 2.1 + t * .51) + 1.); return max(smoothstep(.34, .03, abs(a)), .60 * smoothstep(.30, .03, abs(b))); }
float murk(float L){ return 1. - exp(-pow(L * .033, 1.25)); }`;
const NOISE = `float hash1(vec3 p){return fract(sin(dot(p,vec3(12.9898,78.233,37.719)))*43758.5453);}`;
const COMMON = `
uniform vec3 sunDir,sunCol,sky,ground,haze,hazeSun,warm,lampPos,starCol,starPos,beamDir,beamPos,inkCol; uniform float hazeK,night,lampK,spotK,starK,beamK,time,celLift; uniform sampler2D brush, glowT, magT; uniform vec4 glowBox, glowY, magPos, magO, magS;
${UNDER}
vec3 drowned(vec3 col, vec3 wp){                           // red is the first to go, then everything
  vec3 d = wp - cameraPosition; float L = length(d), day = under.z, h = under.y - wp.y; d /= L; col *= mix(vec3(.52, .82, 1.), vec3(.66, 1., 1.03), day);
  if (h > 0. && L < 40.) { vec3 g = normalize(cross(dFdx(wp), dFdy(wp))); float c = net(wp.xz * .82 + wp.y * vec2(.5, -.35), time) * smoothstep(.05, .75, abs(g.y)) * under.w * smoothstep(38., 9., L) * (.5 + .5 * smoothstep(9., 1., h)) * smoothstep(.0, .4, h); col += (col * 1.25 + vec3(.015, .04, .04)) * c * mix(vec3(.22, .36, .55), vec3(.92, .95, .74), day); }
  return mix(col, water(d), murk(L)); }
// what a crowd of coloured lamps adds up to here. n: which way this bit faces; the light comes from wherever there's more of it, and from above
vec3 glowAt(vec3 p, vec3 n, float hard){ if (glowY.z < .002) return vec3(0.); vec2 u = (p.xz - glowBox.xy) * glowBox.zw; if (min(u.x, u.y) < 0. || max(u.x, u.y) > 1.) return vec3(0.); vec3 g = textureLod(glowT, u, 0.).rgb; if (g.r + g.g + g.b < .004) return vec3(0.); vec2 e = glowBox.zw * 1.1; const vec3 L = vec3(.3, .5, .3); vec2 w = vec2(dot(textureLod(glowT, u + vec2(e.x, 0.), 0.).rgb - textureLod(glowT, u - vec2(e.x, 0.), 0.).rgb, L), dot(textureLod(glowT, u + vec2(0., e.y), 0.).rgb - textureLod(glowT, u - vec2(0., e.y), 0.).rgb, L)); float s = length(w), a = dot(n.xz, w / (s + .02)) + n.y * .55 + .22; return g * mix(.45 + .55 * smoothstep(-.4, .9, a), .42 + .62 * smoothstep(-.03, .05, a), hard) * smoothstep(glowY.y, mix(glowY.x, glowY.y, .45), p.y) * glowY.z; }
vec3 air(vec3 col, vec3 wp){                               // distance is painted too: paler, toward the sky's colour
  if (under.x > .5) return drowned(col, wp); vec3 d = wp - cameraPosition; float L = length(d); d /= L; float f = 1. - exp(-pow(L * hazeK, 1.35)); vec3 h = mix(haze, hazeSun, pow(max(0., dot(normalize(vec3(d.x, .0, d.z)), normalize(vec3(sunDir.x, 0., sunDir.z)))), 3.)); return mix(col, h, f); }
// whoever is cut out of the paper goes walking along the walls, as big as life if the wall is far enough away
float magic(vec3 p, vec3 n){ if (magPos.w < .002) return 0.; vec3 d = p - magPos.xyz; float L = length(d), h = max(.001, length(d.xz)), v = (d.y / h - magO.y) / (magO.z - magO.y); vec2 u = vec2(atan(d.x, d.z) * .15915494 + magO.x, clamp(v, 0., 1.)); float s = textureLod(magT, u, 1.1 + .10 * L).r; s = mix(v < .5 ? .52 : .26, s, smoothstep(-.03, .02, v) * smoothstep(1.06, .96, v)); if (magS.w > .01 && (p.z - magS.z) * (magPos.z - magS.z) < -.004) { float q = magPos.x + d.x * (magS.z - magPos.z) / d.z; s = mix(s, .10, magS.w * smoothstep(magS.x - .03, magS.x + .03, q) * smoothstep(magS.y + .03, magS.y - .03, q)); } return magPos.w * s * (.30 + .70 * max(0., -dot(n, d / L))) / (1. + L * L * .035 / (magO.w * magO.w)) * smoothstep(17. * magO.w, 8. * magO.w, L); }
float beam(vec3 wp){ vec3 d = wp - beamPos; d.y *= .35; float L = length(d); return (1. - step(abs(wp.x), 17.4) * step(-84., wp.z) * (1. - smoothstep(-44., -42.8, wp.z)) * (1. - smoothstep(9.5, 11.5, wp.y))) * beamK * smoothstep(.955, .995, dot(d / L, beamDir)) * smoothstep(420., 40., L); }
float lampSpots(vec3 wp, vec3 n){                           // the pierced lamp throws an eight-fold pattern of light on the ground
  vec3 d = wp - lampPos; float r = length(d.xz) + max(0., d.y) * .6; float a = atan(d.z, d.x) + time * .12; float ring = r * 1.15; float k = floor(ring); float m = 8. + 8. * mod(k, 2.);
  vec2 q = vec2((fract(a / 6.28318 * m + .5 * mod(k, 2.)) - .5) * r * 6.28318 / m, (fract(ring) - .5) / 1.15); q = abs(q); float star = min(max(q.x, q.y), (q.x + q.y) * .74); return spotK * smoothstep(.27, .20, star) * smoothstep(.35, .9, r) * smoothstep(6.5, 2.0, r); }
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
  const u = uni({ ...(opt.defines?.FLOOR ? { floors: opt.floors } : {}), ...(opt.defines?.PEEK ? { peek: opt.peek } : {}), ...(opt.defines?.MIRAGE ? { going: { value: 0 } } : {}), glowCol: { value: c(opt.glow || '#ffc566') }, flash: { value: 0 }, swayK: { value: opt.sway ?? 1 }, ...lampUni, winK: lamps.win, home: lamps.home, ...(opt.defines?.WOOL ? { wool: { value: new THREE.Vector4(0, 0, -99, .2) } } : {}), ...(opt.defines?.HOLES ? { holeA: holes.a, holeB: holes.b } : {}) });
  const m = new THREE.ShaderMaterial({
    uniforms: u, lights: true, side: THREE.DoubleSide, vertexColors: true, defines: { BOUNCE: '1.', SHADE: '1.', ...(opt.defines || {}) },
    vertexShader: `
#include <common>
#include <shadowmap_pars_vertex>
attribute float wid; uniform float time, wind, swayK, winK, home[32]; uniform vec4 passing[2], under; varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vSway;
#ifdef FLOOR
varying vec2 vKind;
#endif
#ifdef WOOL
varying vec3 vO;
#endif
void main(){
#ifdef WOOL
  vO = position;
#endif
  #include <beginnormal_vertex>
  #include <defaultnormal_vertex>
  vec3 transformed = position; vec3 on = objectNormal;
#ifdef FISH
  { float ph = 0.;
  #ifdef USE_INSTANCING
  ph = instanceMatrix[3].x * 3.1 + instanceMatrix[3].z * 2.3;
  #endif
  transformed.x += sin(time * 12. + ph - uv.x * 3.6) * (.012 + .055 * uv.x * uv.x); }      /* a fish is mostly tail */
#endif
  #ifdef USE_INSTANCING
  transformed = (instanceMatrix * vec4(transformed, 1.)).xyz; on = mat3(instanceMatrix) * on;
  #endif
  vec4 w0 = modelMatrix * vec4(transformed, 1.); float s = uv.x * swayK;
#ifdef FISH
  s = 0.;
#endif
#ifdef BUOY
  s = uv.x * 4. * smoothstep(-.2, 1.3, under.y - w0.y + .4 * sin(w0.x * 1.7 + w0.z)); w0.y += s; s = .05 + .22 * smoothstep(0., .8, s);      /* glass floats. That's what it was for */
#endif
#ifdef LEAVES
  if (uv.x > .985) s = 0.;                                      // a door is not a curtain
#endif
  vec3 blow = wind * vec3(.16 * sin(time * 1.7 + w0.x * .55 + w0.z * .4) + .05 * sin(time * 4.3 + w0.x * 2.1), .06 * sin(time * 2.6 + w0.z * 1.3 + w0.x), .13 * sin(time * 1.4 + w0.z * .6 + w0.y * .7) + .05 * sin(time * 3.9 + w0.z * 1.9));
#ifndef FLOOR
  { float wet = smoothstep(.0, .9, under.y - w0.y); if (wet > 0. && under.w > .5) blow = mix(blow, vec3(.52 * sin(time * .62 + w0.x * .35 + w0.z * .28) + .14 * sin(time * 1.3 + w0.y * 1.1), .10 * sin(time * .8 + w0.x), .36 * sin(time * .51 + w0.z * .33 + 1.)), wet); }      /* the sea is a slow wind */
#endif
  w0.xyz += s * blow;
  // leaves, washing and long grass get out of your way as you go by, and swing back after you
  if (s > .01) for (int i = 0; i < 2; i++) { vec3 d = w0.xyz - passing[i].xyz; float l = length(d.xz), k = (1. - smoothstep(.15, .95, l)) * (1. - smoothstep(.9, 1.6, abs(d.y - .75))) * passing[i].w; if (k > .001) w0.xz += d.xz / max(l, .08) * k * min(s, .55) * .85; }
  vec4 worldPosition = w0; vec4 mvPosition = viewMatrix * w0; gl_Position = projectionMatrix * mvPosition;
  #include <shadowmap_vertex>
#ifdef FLOOR
  vKind = uv; s = 0.; w0 = modelMatrix * vec4(transformed, 1.); gl_Position = projectionMatrix * viewMatrix * w0;
#endif
  vW = w0.xyz; vN = normalize(mat3(modelMatrix) * on); vC = color; vGlow = uv.y; vSway = s;
#ifdef FLOOR
  vGlow = 0.;
#endif
  if (wid > .5) { int id = int(wid + .5); if (id > 15) vGlow *= home[id - 16]; else { float q = fract(float(id) * .618) * .92; vGlow *= smoothstep(q, q + .06, winK); } }
}`,
    fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${LAMPS}${SHADOW}${opt.defines?.FIRES ? 'uniform vec4 fires[FIRES];' : ''}
uniform vec3 glowCol; uniform float flash; varying vec3 vW, vN; varying vec4 vC; varying float vGlow, vSway;
#ifdef FLOOR
varying vec2 vKind;
${UNDERFOOT}
#endif
#ifdef HOLES
uniform vec4 holeA[HOLES], holeB[HOLES];
bool gone(vec3 p){ for (int i = 0; i < HOLES; i++) { vec3 d = p - holeA[i].xyz; if (d.y < .13 || d.y > 3.2) continue; float r = holeB[i].z, z = d.x * holeB[i].y + d.z * holeB[i].x, u = abs(d.x * holeB[i].x - d.z * holeB[i].y) / r; if (z > .2 || z < -2.5) continue; if (z < -.1) { if (u * r < r + .19 && d.y < 2.8) return true; continue; } if (u > 1.) continue; if (d.y < holeB[i].w + r * sqrt(1. - u * u) * (1. + .34 * max(0., 1. - 1.4 * u))) return true; } return false; }
#endif
#ifdef MIRAGE
uniform float going;
#endif
#ifdef PEEK
uniform vec3 peek;
#endif
#ifdef WOOL
uniform vec4 wool; varying vec3 vO;
#endif
void main(){
#ifdef WOOL
  if (vO.y < wool.z + wool.w * (atan(vO.x - wool.x, vO.z - wool.y) / 6.2831853 + .5)) discard;                                                              // knitting comes undone round and round, from the bottom
#endif
#ifdef HOLES
  if (gone(vW)) discard;
#endif
#ifdef MIRAGE
  if (going > .001 && texture2D(brush, vec2(gl_FragCoord.x * .0016, gl_FragCoord.y * .0040 - going * .3)).r * .72 + .14 < going) discard;                          // gone, a brushstroke at a time
#endif
#ifdef NEAR
  vec3 off = vW - normalize(vN) * .24 - cameraPosition; float clear = smoothstep(1.25 * float(NEAR), 1.95 * float(NEAR), length(vec2(length(off.xz), max(0., abs(off.y) - 5.2 / float(NEAR) + 2.6)))); if (clear < .12) discard;      /* measured from the middle of the trunk, so that it goes all in one piece */                                 // too close to the lens to be anything but in the way
#endif
#ifdef PEEK
#ifndef NEAR
  float clear = 1.;
#endif
  { vec3 a = peek - cameraPosition, b = vW - cameraPosition; float L = max(.01, length(a)), t = dot(b, a) / (L * L), u = clamp(t, 0., 1.), d = length(b - a * u), r = mix(.42, float(PEEK), u); clear = min(clear, max(smoothstep(r * .72, r, d), smoothstep(.86, .97, t))); if (clear < .12) discard; }      /* a forest is no use if you lose her in it: whatever is between you and her parts */
#endif
  vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.); vec3 an = abs(n); vec2 q = an.y > .62 ? vW.xz : an.x > an.z ? vW.zy : vW.xy;
  vec3 b1 = texture2D(brush, q * .115).rgb - .5; vec3 b2 = texture2D(brush, q.yx * .43 + .31).rgb - .5; float big = b1.r, dry = b2.g, tooth = b2.b;
#ifdef FLOOR
  float lay = floor(vKind.x * 16. + .5); vec3 fl = tread(lay, vW.xz, dFdx(vW.xz), dFdy(vW.xz)), alb = fl * vC.rgb * 1.04; { float wr = vKind.y + (b1.r * .34 + b2.g * .16) * smoothstep(.02, .22, vKind.y) * smoothstep(1.02, .8, vKind.y); alb = mix(alb, tread(0., vW.xz, dFdx(vW.xz), dFdy(vW.xz)) * vC.rgb * vec3(1.02, .99, .96), smoothstep(.20, .44, wr)); alb = mix(alb, sandy(vW.xz, b1.r) * (.35 + .65 * vC.rgb), smoothstep(.60, .84, wr)); } big *= .30; dry *= .35; tooth *= .4;      // what is painted on the ground, and how much sand has blown over it
#else
  vec3 alb = vC.rgb;
#endif
  alb *= 1. + big * .42 + dry * .20 + tooth * .10; alb *= mix(vec3(.95, .99, 1.07), vec3(1.05, 1., .93), clamp(.5 + big * 1.6, 0., 1.));      // strokes shift warm and cool, not only light and dark
  float sh = softShadow(vec2(big, dry) * .0035, 0.); float ndl = dot(n, sunDir) + vSway * .15;
#ifdef SHEER
  { float thru = smoothstep(.05, .5, -ndl); ndl = max(ndl, -ndl * .80); alb = mix(alb, alb * vec3(1.18, 1.30, .55) + vec3(.02, .05, .0), thru); }      /* a leaf with a lamp behind it */
#endif
  float lit = smoothstep(-.02, .30, ndl + big * .45 + dry * .22) * sh;
  vec3 amb = mix(ground, sky, n.y * .5 + .5) * SHADE * (1. + .12 * dry) + sunCol * vec3(.19, .162, .150) * (1. - lit) * (1. - .55 * n.y) * (1. - .75 * night) * BOUNCE; vec3 col = alb * (amb + sunCol * lit);      // a sunlit street throws some of it back: shade in a bright place is never dark
  col += alb * sky * .22 * smoothstep(.25, .0, abs(lit - .5)) ;                                                                                    // a wet edge where light meets shade
  float mn = smoothstep(.4, 1., night); float dye = (max(vC.r, max(vC.g, vC.b)) - min(vC.r, min(vC.g, vC.b))) / max(.05, max(vC.r, max(vC.g, vC.b))); dye *= 1. - smoothstep(.50, .62, vC.g / max(.02, vC.r)) * step(vC.g, vC.r); col = mix(col, dot(col, vec3(.25, .60, .15)) * vec3(.26, .74, 2.35), (.90 - .50 * smoothstep(.48, .92, dye)) * mn);      // by moonlight a pale wall, or a dune, is as blue as the sky; what has been dyed or has leaves keeps a little of itself
  float w = vC.a * smoothstep(.15, .9, night) * lampLit(vW); w = mix(w, w * w * 1.15, mn); col += alb * mix(warm, vec3(1., .66, .20), mn) * w * (1.25 + .5 * big);                             // and a lamp is a pool you walk through, not a wash over the wall
  vec3 dl = lampPos - vW; float L = length(dl); float near = lampK * (.35 + .65 * max(0., dot(n, dl / L))) / (1. + L * L * .16) * smoothstep(11., 3., L); col += alb * starCol * near * 1.15; col += alb * starCol * lampK * .55 * lampSpots(vW, n) * step(.25, n.y);
  vec3 ds = starPos - vW; float Ls = length(ds); col += alb * starCol * starK * (.4 + .6 * max(0., dot(n, ds / Ls))) / (1. + Ls * Ls * .10) * 2.2 * smoothstep(24., 5., Ls);
  col += alb * vec3(1., .86, .55) * beam(vW) * (.16 + .46 * max(0., dot(n, normalize(beamPos - vW))));      // it picks out the walls that face it, and leaves the night where it was
  col += alb * glowAt(vW, n, 0.) * (1. + .5 * big); col += alb * vec3(1., .66, .30) * magic(vW, n) * (1. + .3 * big);
  FIRELIGHT
  float g = vGlow * smoothstep(.2, .75, night);
#ifdef TINTED
  float hot = pow(abs(dot(n, normalize(cameraPosition - vW))), 2.2); col = mix(col, vC.rgb * (.95 + .4 * big) + vec3(1., .80, .46) * .62 * hot, g);      // coloured glass, with a flame somewhere behind it
#else
  col = mix(col, glowCol * (.80 + .5 * big + .25 * dry) * (.55 + .55 * vC.r + .3 * vC.g), g);
#endif
  col = mix(col, vec3(1.), flash); gl_FragColor = vec4(air(col, vW), 1.);
#if defined(NEAR) || defined(PEEK)
  gl_FragColor.a = clear;
#endif
  #include <colorspace_fragment>
}`.replace('FIRELIGHT', opt.defines?.FIRES ? FIRELIGHT : '') }); if (opt.defines?.NEAR || opt.defines?.PEEK) m.alphaToCoverage = true;
  return m;
}

// ---------------------------------------------------------------- the ground
// Nine kinds of floor, painted in art/paint.py, each repeating at its own size. Nothing is ever quite covered by one of them.
const UNDERFOOT = `
uniform highp sampler2DArray floors;
vec3 tread(float k, vec2 p, vec2 gx, vec2 gy){ float s = k < .5 ? 7.4 : k < 1.5 ? 5. : k < 2.5 ? 3.4 : k < 3.5 ? 2.7 : k < 4.5 ? 3.0 : k < 5.5 ? 5.6 : k < 6.5 ? 5.4 : k < 7.5 ? 6.8 : 7.; vec3 t = textureGrad(floors, vec3(p / s, k), gx / s, gy / s).rgb; return t * t * (t * .3 + .7); }
vec3 sandy(vec2 p, float b){ float h = texture2D(brush, p * .0075 + .7).r - .5; return mix(vec3(.700, .432, .196), vec3(.855, .610, .330), clamp(.52 + h * 1.5 + b * .30, 0., 1.)); }`;
// for as long as somebody is at the tiller, the desert goes up and down like a sea
export const dunes = { roll: { value: 0 }, ph: { value: 0 }, at: { value: new THREE.Vector4(-206, -58, -.707, -.707) } };
// and once in forty years the sea goes out, and leaves its floor dark and shining, with water standing wherever it's a little lower. k: how much of that there is
export const ebb = { k: { value: 0 }, deep: { value: 0 }, lap: { value: -99 } };
export function sands(o) {
  const u = uni({ roll: dunes.roll, rollT: dunes.ph, rollAt: dunes.at, mask: { value: o.mask }, hor: { value: o.hor }, floors: o.floors, box: { value: o.box }, ...skyUni, moon: sky.moon, ebb: ebb.k, lap: ebb.lap, ...lampUni });
  return new THREE.ShaderMaterial({ uniforms: u, lights: true, vertexShader: `
#include <common>
#include <shadowmap_pars_vertex>
varying vec3 vW, vN; uniform float roll, rollT; uniform vec4 rollAt;
void main(){
  #include <beginnormal_vertex>
  #include <defaultnormal_vertex>
  vec3 at = position, up = normal; if (roll > .001) { vec2 d = at.xz - rollAt.xy, f = normalize(rollAt.zw); float u = dot(d, f), v = dot(d, vec2(-f.y, f.x)), k = roll * smoothstep(8., 30., length(d)) * smoothstep(420., 200., length(d)), a = u * .112 + rollT * 2.1 + .9 * sin(v * .031 + 1.), b = u * .30 + v * .10 + rollT * 3.6; at.y += k * (2.3 * sin(a) + .55 * sin(b)); up = normalize(up - k * vec3(f.x, 0., f.y) * (2.3 * .112 * cos(a) + .55 * .30 * cos(b))); }
  vec4 worldPosition = vec4(at, 1.); vec4 mvPosition = viewMatrix * worldPosition; gl_Position = projectionMatrix * mvPosition;
  #include <shadowmap_vertex>
  vW = at; vN = up;
}`, fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${LAMPS}${SHADOW}
uniform sampler2D mask, hor; uniform vec4 box; uniform vec3 moon; uniform float ebb, lap; varying vec3 vW, vN;
${SKYFN}${STARS}${UNDERFOOT}
void main(){
  vec3 n = normalize(vN); vec2 q = vW.xz, gx = dFdx(q), gy = dFdy(q), at = (q - box.xy) * box.zw; float L0 = distance(vW, cameraPosition);
  vec3 b1 = texture2D(brush, q * .055).rgb - .5, b2 = texture2D(brush, q.yx * .27 + .31).rgb - .5; float big = b1.r, dry = b2.g; vec4 m = texture2D(mask, at + (b1.gb + b2.rg * .5) * box.zw * 2.2); vec2 past = max(-at, at - 1.) / box.zw; float off = smoothstep(0., 26., max(past.x, past.y)); m *= 1. - off;
  float earth = smoothstep(.34, .60, m.r + big * .35 + dry * .10), green = smoothstep(.30, .62, m.g + big * .55 + dry * .30), pan = smoothstep(.35, .62, m.b + big * .3);
  vec4 ho = texture2D(hor, at); float form = (ho.b - .5) * 2.; if (off > 0.) { ho.rg *= 1. - off; form = mix(form, (texture2D(brush, q * vec2(.00062, .0011) + .2).r + texture2D(brush, q.yx * vec2(.0021, .0013)).g - 1.) * 1.5, off); } float wild = (1. - earth) * (1. - pan); vec3 alb = sandy(q, big);
  // a dune has two sides, and they are two colours, whatever the time is
  float lee = smoothstep(.975, .915, n.y + dry * .010 + big * .012), steep = lee, sunny = smoothstep(.015, .16, -n.x * .92 + n.z * .30 + big * .04) * (1. - lee); alb = mix(alb, vec3(.585, .305, .150), .62 * lee * wild); if (lee > .02) { vec2 t = normalize(n.xz + 1e-4); vec2 w = vec2(dot(q, vec2(-t.y, t.x)) * .42, dot(q, t) * .045); vec4 br = texture2D(brush, w); alb *= 1. + ((br.r - .5) * .34 + (br.g - .5) * .20) * lee * wild; }      /* sand runs down the steep side in long strokes */
  alb = mix(alb, vec3(.905, .670, .330), .52 * sunny * wild); alb *= 1. + .30 * form * (1. - .5 * lee);
  // wind has combed it: close to, and only on the gentle side
  float near = smoothstep(30., 6., L0) * (1. - steep) * (1. - earth) * (1. - pan) * smoothstep(.55, 1.1, vW.y); if (near > .01) { vec2 r = vec2(q.y * .94 - q.x * .34, q.x * .94 + q.y * .34) / 4.6, rx = vec2(gx.y * .94 - gx.x * .34, gx.x * .94 + gx.y * .34) / 4.6, ry = vec2(gy.y * .94 - gy.x * .34, gy.x * .94 + gy.y * .34) / 4.6; float rp = textureGrad(floors, vec3(r, 1.), rx, ry).r; alb *= 1. - .20 * rp * near; alb += vec3(.05, .04, .02) * near * smoothstep(.0, .5, textureGrad(floors, vec3(r + vec2(.0, .012), 1.), rx, ry).r - rp); }
  if (earth > .003) alb = mix(alb, tread(0., q, gx, gy) * vec3(.98, .95, .92), earth); if (pan > .003) alb = mix(alb, tread(8., q, gx, gy) * 1.02, pan);
  if (green > .003) { float bl = b2.b + .5; alb = mix(alb, mix(vec3(.205, .262, .082), vec3(.392, .430, .150), clamp(.5 + big * 1.4 + (bl - .5) * 1.5, 0., 1.)), green * (.72 + .28 * smoothstep(.35, .6, bl))); }
  float tide = smoothstep(.62, .22, vW.y + big * .42 + .05 * sin(q.x * .9 + big * 9.)) * step(q.y, 60.) * step(-60., q.y); alb = mix(alb, alb * vec3(.66, .64, .66), tide);                            // where the last wave got to
  // the floor of the harbour: combed by the tide, and in the troughs there's still some of it left
  float wet = 0., pool = 0., brim = 0.; if (ebb > .001 && vW.y < 1.) { wet = ebb * smoothstep(.30, -.55, vW.y + big * .8) * smoothstep(-3., 1., q.y); vec2 r = vec2(q.y * .97 + q.x * .24, q.x * .97 - q.y * .24) / 5.6 + b1.gb * .05, rx = vec2(gx.y * .97 + gx.x * .24, gx.x * .97 - gx.y * .24) / 5.6, ry = vec2(gy.y * .97 + gy.x * .24, gy.x * .97 - gy.y * .24) / 5.6; float rp = textureGrad(floors, vec3(r, 1.), rx, ry).r, fl = smoothstep(.93, .995, n.y), lo = textureLod(brush, q * vec2(.0062, .0098) + .37, 3.5).b - .5, l2 = textureLod(brush, q.yx * vec2(.026, .017) + .11, 3.).r - .5;
    float cl = smoothstep(46., 9., L0), lie = lo * 1.35 + l2 * .85 + (rp - .5) * .07 * cl + big * .05 + dry * .02, sf = .008 + L0 * .0005; pool = smoothstep(-sf, sf, lie - .075 - (1. - fl) * .6) * wet; pool = max(pool, smoothstep(.08, .0, vW.y - lap) * wet); brim = smoothstep(.055 + sf, .0, abs(lie - .075 + .02)) * fl * (1. - pool); if (under.x > .5) pool = brim = 0.;      /* (there are no puddles in the sea) */ float g = dot(alb, vec3(.3, .5, .2)); alb = mix(alb, mix(g * vec3(1.16, 1.06, .96), g * vec3(.70, .68, .70), max(brim, smoothstep(-.22, .05, lie) * .45)), wet * .85); alb *= 1. - .26 * rp * cl * wet * (1. - pool); alb += vec3(.06, .055, .05) * smoothstep(.35, .0, rp) * cl * wet * (1. - pool); }
  alb *= 1. + big * .20 + dry * .10 + b2.b * .05; alb *= mix(vec3(.97, .99, 1.05), vec3(1.03, 1., .95), clamp(.5 + big * 1.6, 0., 1.));
  // long shadows: how high the sun must be before it clears the next dune was worked out beforehand, for the morning side and the evening side
  ho.rg = ho.rg * .9 - .1; float up = sunDir.y / max(.05, length(sunDir.xz)), ds = smoothstep(-.035, .035, up - (sunDir.x < 0. ? ho.g : ho.r) + dry * .03 + big * .02);
  float sh = softShadow(vec2(big, dry) * .0035, 0.); float ndl = dot(n, sunDir); float lit = smoothstep(-.02, .34, ndl * 1.12 + big * .16 + dry * .10) * sh * ds; lit *= clamp(.97 + (ndl - sunDir.y) * 1.55, .32, 1.15);
  vec3 amb = mix(ground, sky, n.y * .5 + .5) * (1. + .12 * dry + .22 * form); vec3 col = alb * (amb * 1.12 + sunCol * (lit + .20 * (1. - lit) * smoothstep(-.02, .22, sunDir.y))); col += alb * sky * .20 * smoothstep(.25, .0, abs(lit - .5));      /* the side in the shade looks out on a lot of sand that isn't */
  float mn = smoothstep(.4, 1., night); col = mix(col, dot(col, vec3(.25, .60, .15)) * vec3(.26, .74, 2.35), (.90 - .35 * green - .48 * wet) * mn); col *= 1. + .72 * wet * (1. - pool) * mn;      /* wet sand under a big moon is the palest thing there is */
  float w = m.a * smoothstep(.15, .9, night) * lampLit(vW + vec3(0., 3., 0.)); w = mix(w, w * w * 1.15, mn); col += alb * mix(warm, vec3(1., .66, .20), mn) * w * (1.25 + .5 * big);
  vec3 dl = lampPos - vW; float L = length(dl); float nr = lampK * (.35 + .65 * max(0., dot(n, dl / L))) / (1. + L * L * .16) * smoothstep(11., 3., L); col += alb * starCol * nr * 1.15; col += alb * starCol * lampK * .55 * lampSpots(vW, n) * step(.25, n.y);
  vec3 dt = starPos - vW; float Ls = length(dt); col += alb * starCol * starK * (.4 + .6 * max(0., dot(n, dt / Ls))) / (1. + Ls * Ls * .10) * 2.2 * smoothstep(24., 5., Ls); col += alb * vec3(1., .86, .55) * beam(vW) * (.16 + .46 * max(0., dot(n, normalize(beamPos - vW))));
  vec3 gm = glowAt(vW, n, 0.); col += alb * gm * (1.15 + .5 * big);
  if (wet > .001 && under.x < .5) { vec3 v = normalize(vW - cameraPosition), wn = normalize(mix(n + vec3(big * .22 + dry * .16, 0., b1.g * .22 + b2.b * .16), vec3(b1.g * .012, 1., b1.b * .012), pool)), rv = reflect(v, wn); rv.y = abs(rv.y) + .015; rv = normalize(rv); float fr = pow(1. - max(0., dot(-v, wn)), 3.); vec3 up_ = skyAt(rv); float e = asin(clamp(rv.y, -1., 1.)) * 57.29578; if (skyK.z > .01 && pool > .3) up_ = mix(up_, vec3(1., .985, .93), stars(atan(rv.x, rv.z), e) * skyK.z * .8);
    float mn_ = smoothstep(1.7, 2.4, skyMix), md = max(0., dot(rv, moon)); up_ += vec3(1., .95, .80) * mn_ * (smoothstep(.9962, .9972, md) * pool + pow(md, 90.) * .55); vec3 ls = starPos - vW; float ll = length(ls); up_ += starCol * starK * (pow(max(0., dot(rv, ls / ll)), mix(26., 260., pool)) * 1.6) * smoothstep(60., 10., ll) + gm * .16; if (glowY.z > .01 && rv.y > .05 && vW.y < glowY.y) { vec2 q = (vW.xz + rv.xz * (glowY.w - vW.y) / rv.y - glowBox.xy) * glowBox.zw; if (min(q.x, q.y) > 0. && max(q.x, q.y) < 1.) { vec4 g4 = textureLod(glowT, q, 0.); up_ += g4.rgb / (max(g4.r, max(g4.g, g4.b)) + .02) * g4.a * glowY.z * mix(.25, 1.5, pool); } } col = mix(col, up_, wet * mix(.05 + .20 * fr, .62 + .36 * fr, pool)); }
  col = air(col, vW); col = mix(col, mix(haze, skyM, .60 * skyK.x) * (1. - .07 * skyK.x), smoothstep(330., 1250., L0) * smoothstep(.34, -.30, (vW.z - cameraPosition.z) / L0) * (1. - under.x));      /* and inland the last of it goes the colour of the mountains' feet */
  gl_FragColor = vec4(col, 1.);
  #include <colorspace_fragment>
}` });
}

// A scarf lies over a sleeve even when the arm inside it is lifted through where the scarf was: what is drawn as lying over things (figure.py marks it, by
// how short its shading arrow is) counts as a hand's breadth nearer than it is.
const ABOVE = `vec4 above(vec3 s, vec3 w, vec4 p){ float k = clamp(1.94 - 2. * length(s), 0., 1.); if (k <= 0.) return p; vec3 to = cameraPosition - w; float d = length(to); vec4 a = projectionMatrix * viewMatrix * vec4(w, 1.), q = projectionMatrix * viewMatrix * vec4(w + to / d * min(.026, d * .3) * k, 1.); p.z += (q.z / q.w - a.z / a.w) * p.w; return p; }`;
export function cel(opt = {}) {
  const u = uni({ face: { value: opt.face || null }, hasFace: { value: opt.face ? 1 : 0 }, frontK: { value: opt.front ?? 1 }, tone: { value: c(opt.tone || '#ffffff') }, lit: { value: opt.lit ?? 0 }, soft: { value: 0 }, heat: { value: 0 }, own: { value: opt.own ?? 0 }, flanks: { value: opt.flanks ? 1 : 0 } });
  return new THREE.ShaderMaterial({
    uniforms: u, lights: true, vertexColors: true, side: opt.side ?? THREE.FrontSide, shadowSide: opt.shadowSide ?? null, defines: { ...(opt.defines || {}) }, alphaToCoverage: !!opt.defines?.NEAR,
    vertexShader: `
#include <common>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
varying vec3 vW, vN; varying vec3 vC; varying vec2 vUv; varying float vX, vPen;
#ifdef DRAWN
attribute vec3 _shade;
${ABOVE}
#endif
void main(){ vX = position.x; vPen = 1.;
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <defaultnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  #include <project_vertex>
  #include <worldpos_vertex>
  #include <shadowmap_vertex>
#ifdef DRAWN
  // people are drawn: they say themselves which way they would like to be lit, and here and there on them is a stroke of the pen, as thick as a stroke is from wherever you stand
  vPen = color.a; vec3 along = objectNormal; objectNormal = _shade;
  #ifdef USE_SKINNING
  objectNormal = (skinMatrix * vec4(objectNormal, 0.)).xyz;
  #endif
  if (color.a < .01) { vec3 to = cameraPosition - worldPosition.xyz; float d = length(to); to /= d; vec3 up = normalize(mat3(modelMatrix) * objectNormal);
    worldPosition.xyz += normalize(mat3(modelMatrix) * along) * uv.x * smoothstep(.0, .22, dot(up, to)) * clamp(d * .0014, .0026, .02); gl_Position = projectionMatrix * viewMatrix * worldPosition;
    vec4 near = projectionMatrix * viewMatrix * vec4(worldPosition.xyz + to * min(.016 + d * .0006, d * .3), 1.); gl_Position.z = near.z / near.w * gl_Position.w; }      // it lies on top of what it is drawn on
  gl_Position = above(_shade, worldPosition.xyz, gl_Position);
#endif
  vW = worldPosition.xyz; vN = normalize(mat3(modelMatrix) * objectNormal); vC = color.rgb; vUv = uv;
}`,
    fragmentShader: `
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
${COMMON}${CLEAN}${opt.defines?.FIRES ? 'uniform vec4 fires[FIRES];' : ''}
uniform sampler2D face; uniform float hasFace, frontK, lit, soft, heat, flanks, own; uniform vec3 tone; varying vec3 vW, vN; varying vec3 vC; varying vec2 vUv; varying float vX, vPen;
void main(){
#ifdef DRAWN
  if (vPen < .01) { gl_FragColor = vec4(air(mix(inkCol, vC * inkCol * 3.2, .35), vW), 1.);
  #include <colorspace_fragment>
  return; }
#endif
#ifdef NEAR
  float clear = smoothstep(.55 * float(NEAR), float(NEAR), length(vW - cameraPosition)); if (clear < .12) discard;
#endif
  vec3 n = normalize(vN) * (gl_FrontFacing ? 1. : -1.); vec3 alb = vC * tone; if (heat > .001) alb = mix(alb, vec3(1., .085, .02) * (.35 + .75 * dot(alb, vec3(.33))), heat * (.90 + .08 * sin(time * 9. + vW.y * 5.))); if (hasFace > .5) { vec2 fu = vUv; if (flanks > .5 && fu.x < .5 && fu.y < .5 && vX < 0.) fu.x += .5; vec4 f = textureGrad(face, fu, dFdx(vUv), dFdy(vUv)); alb = mix(alb, f.rgb / max(f.a, .001), f.a); }
  vec3 b = texture2D(brush, vW.xy * .5 + vW.zz * .3).rgb - .5; float sh = smoothstep(.34, .60, cleanShadow(.0012)); vec3 key = normalize(vec3(sunDir.x, max(sunDir.y, .35), sunDir.z)); float front = hasFace * frontK * smoothstep(.49, .40, length(vUv - .5)) * step(.02, vUv.x); float l = smoothstep(.02, .07, (dot(n, key) + front * .62) * mix(min(1., sh * 1.4), 1., front * .55) - .05 + b.g * .02);
  WITHINSIDE
  vec3 lightT = sunCol + mix(ground, sky, .75) * .85, shadeT = mix(ground, sky, .66) * 1.42; vec3 col = alb * mix(shadeT, lightT, l * (.35 + .65 * sh));
  THIN
  if (own > .001) col = max(col, alb * vec3(1.16, .94, .70) * (.62 + .38 * l) * own) + alb * vec3(.16, .08, .02) * own * pow(1. - max(0., dot(n, normalize(cameraPosition - vW))), 2.);      // he doesn't need a light on him. He is one
  float w = smoothstep(.15, .9, night); vec3 dl = lampPos - vW; float L = length(dl); float k = lampK / (1. + L * L * .10) * smoothstep(12., 3., L); float ll = smoothstep(.0, .06, dot(n, dl / L) + .15); col += alb * starCol * k * (.35 + 1.0 * ll);
  vec3 ds = starPos - vW; float Ls = length(ds); col += alb * starCol * starK * (.3 + .9 * smoothstep(0., .06, dot(n, ds / Ls) + .1)) / (1. + Ls * Ls * .10) * 1.6 * smoothstep(24., 5., Ls); col += alb * vec3(1., .86, .55) * beam(vW) * (.2 + .4 * max(0., dot(n, normalize(beamPos - vW)))); col += alb * warm * w * TOWN;
  col = mix(col, mix(mix(vec3(1.25, .80, .30), vec3(1.0, .58, .17), soft), mix(vec3(1.25, 1.08, .72), vec3(1.02, .86, .48), soft), smoothstep(-.2, .8, dot(n, normalize(cameraPosition - vW)))) * mix(vec3(1.), vec3(1.55, .88, .52), under.x), lit * step(.5, vUv.y) * (1. - hasFace));                // a lamp's own glass; and the sea takes the gold out of it unless there's more to begin with
  vec3 gm = glowAt(vW, n, 1.); col += alb * mix(vec3(dot(gm, vec3(.34, .45, .21))), gm, .62) * .82;
  FIRELIGHT
  col += alb * vec3(1., .42, .16) * heat * .55 * night; gl_FragColor = vec4(air(col * celLift, vW), 1.);
#ifdef NEAR
  gl_FragColor.a = clear;
#endif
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
    uniforms: { ...light, width: { value: opt.width ?? 1 } }, side: THREE.BackSide, vertexColors: true, defines: { ...(opt.defines || {}) }, alphaToCoverage: !!opt.defines?.NEAR,
    vertexShader: `
#include <common>
#include <skinning_pars_vertex>
uniform float width; varying vec3 vC, vW;
${NOISE}
#ifdef DRAWN
attribute vec3 _shade;
${ABOVE}
#endif
void main(){
  #include <beginnormal_vertex>
  #include <skinbase_vertex>
  #include <skinnormal_vertex>
  #include <begin_vertex>
  #include <skinning_vertex>
  vec4 wp = modelMatrix * vec4(transformed, 1.); vec3 n = normalize(mat3(modelMatrix) * objectNormal); float d = length(wp.xyz - cameraPosition); float pen = .72 + .5 * sin(position.y * 9. + position.x * 7.) * sin(position.z * 8. + 1.);
  wp.xyz += n * width * pen * clamp(d * .00165, .0032, .035)
#ifdef DRAWN
    * color.a
#endif
  ; vW = wp.xyz; vC = color.rgb; gl_Position = projectionMatrix * viewMatrix * wp; gl_Position.z += .0002 * gl_Position.w;
#ifdef DRAWN
  gl_Position = above(_shade, wp.xyz, gl_Position);
#endif
}`,
    fragmentShader: `${COMMON}
varying vec3 vC, vW;
void main(){
#ifdef NEAR
  float clear = smoothstep(.55 * float(NEAR), float(NEAR), length(vW - cameraPosition) - .6); if (clear < .12) discard;      /* the line goes first, or the far side of it is left standing on its own */
#endif
  vec3 col = mix(inkCol, vC * inkCol * 3.2, .35); gl_FragColor = vec4(air(col, vW), 1.);
#ifdef NEAR
  gl_FragColor.a = clear;
#endif
  #include <colorspace_fragment>
}` });
}

// ---------------------------------------------------------------- sky
const MOON = new THREE.Vector3(.80, .36, .42).normalize(), SUNK = new THREE.Vector3(-.95, .035, .31).normalize();
export const sky = { g: { value: [0, 1, 2, 3].map(() => new THREE.Color()) }, k: { value: new THREE.Vector4(0, 0, 0, 1) }, c: { value: new THREE.Color() }, m: { value: new THREE.Color('#a8bcc8') }, a: { value: null }, b: { value: null }, n: { value: null }, mix: { value: 0 }, dawn: { value: 0 }, moon: { value: MOON.clone() }, sunP: { value: SUNK.clone() } };
export const SKYFN = `
uniform sampler2D skyA, skyB, skyN; uniform float skyMix, skyDawn; uniform vec3 skyG[4], skyC, skyM; uniform vec4 skyK;
// one long cloud: flat underneath, torn along the top. q: where it is (round, up), how long, how thick
float streak(float u, float e, vec4 q){ float x = (fract(skyDawn > .5 ? .5 - u + q.x : u - q.x + .5) - .5) / q.z; if (abs(x) > 1.) return 0.; float a = textureLod(brush, vec2(u * 4. + q.y * .37, q.x), 4.).r - .5, b = textureLod(brush, vec2(u * 9. + q.y, e * .05), 1.).b - .5, y = (e - q.y - x * .5) / q.w + b * .10, r = pow(1. - x * x, .72); return smoothstep(.0, .05, y > 0. ? r * (.60 + a * 2.1 + .22 * sin(x * 7. + q.y) + .12 * abs(sin(x * 15. + q.y * 2.))) - y : r * .20 + y); }
vec3 skyAt(vec3 d){ float u = atan(d.x, d.z) / 6.2831853 + .5; float e = asin(clamp(d.y, -1., 1.)) * 57.29578; float v = clamp((e + 4.) / 86., .012, .995); vec2 q = vec2(u, v);
  vec3 col = vec3(0.); if (skyK.x < .995) { vec3 a = textureLod(skyA, q, 0.).rgb, b = textureLod(skyB, skyDawn > .5 ? vec2(1. - q.x, q.y) : q, 0.).rgb, n = textureLod(skyN, q, 0.).rgb; if (skyDawn > .5) b = mix(b, dot(b, vec3(.3, .5, .2)) * vec3(1.0, 1.0, 1.05), .46) + vec3(.03, .03, .035); col = mix(a, b, smoothstep(.0, 1., skyMix)); n = mix(n, dot(n, vec3(.3, .5, .2)) * vec3(.20, .68, 2.5), .62); col = mix(col, n, smoothstep(1.15, 2.6, skyMix)); }
  if (skyK.x > .001) {                                      // the flat ones: four colours from the horizon up, and the painter's brush went sideways
    float b0 = textureLod(brush, vec2(u * 3., e * .010), 0.).r - .5, b1 = textureLod(brush, vec2(u * 7., e * .034 + .4), 0.).g - .5, y = e + (b0 * 7. + b1 * 2.2) * smoothstep(1., 9., e); vec3 g = mix(skyG[0], skyG[1], smoothstep(-1., 8.5, y)); g = mix(g, skyG[2], smoothstep(7., 25., y)); g = mix(g, skyG[3], smoothstep(22., 60., y)); g *= 1. + b0 * .05 + b1 * .035; col = mix(col, g, skyK.x); }
#ifdef CLOUDS
  if (skyK.y > .001) { float c = max(max(streak(u, e, vec4(.285, 15.5, .150, 3.1)), streak(u, e, vec4(.225, 10.2, .060, 1.2))), max(streak(u, e, vec4(.375, 23., .070, 1.8)), max(streak(u, e, vec4(.62, 12.5, .110, 2.0)), streak(u, e, vec4(.72, 20., .060, 1.5))))); col = mix(col, skyC, c * skyK.y); }
#endif
  return col; }`;
const STARS = `float h1(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
// scattered dots, and here and there one with points on it, which can't keep still
float stars(float az, float e){ if (e < 4.) return 0.; float R = floor(e / 7.), n = floor(50. * cos((R + .5) * .12217) + 1.), x = (az / 6.2831853 + .5) * n, i = floor(x); vec2 c = vec2(i, R); float a = h1(c), b = h1(c + 7.3), k = h1(c + 3.1); if (k < .30) return 0.;
  vec2 p = vec2((fract(x) - (.25 + .5 * a)) * 360. / n * cos(e * .017453), e - (R + .25 + .5 * b) * 7.); float s; if (k > .885) { float tw = .72 + .28 * sin(time * (1.3 + 1.5 * a) + b * 40.), z = (1.1 + .9 * a) * tw; vec2 q = abs(p) / z, r = abs(vec2(p.x + p.y, p.x - p.y)) * .7071 / (z * .46); s = max(max(smoothstep(1.04, .90, sqrt(q.x) + sqrt(q.y)), smoothstep(1.06, .88, sqrt(r.x) + sqrt(r.y))), smoothstep(.24, .16, length(p))); }
  else s = smoothstep(.13 + .10 * a, .05 + .06 * a, length(p)) * (.50 + .50 * b); return s * smoothstep(5., 13., e); }
`;
export const skyUni = { skyT: sky.t ??= { value: 0 }, skyA: sky.a, skyB: sky.b, skyN: sky.n, skyMix: sky.mix, skyDawn: sky.dawn, skyG: sky.g, skyK: sky.k, skyC: sky.c, skyM: sky.m };
export function skyDome() {
  const m = new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, defines: { CLOUDS: 1 }, uniforms: { ...light, ...skyUni, moon: sky.moon, moonR: huge.r, sunP: sky.sunP }, vertexShader: `varying vec3 vD; void main(){ vD = position; vec4 p = projectionMatrix * vec4(mat3(viewMatrix) * position, 1.); gl_Position = p.xyww; }`,
    fragmentShader: `${COMMON}${SKYFN}
uniform vec3 moon, sunP; uniform float moonR; varying vec3 vD;
uniform float skyT; float ridge(float a){ return 1. - abs(sin(a)); }
${STARS}void main(){ vec3 d = normalize(vD); vec3 col = skyAt(d); vec3 b = texture2D(brush, vec2(atan(d.x, d.z) * 3., d.y * 5.)).rgb - .5;
  float s = acos(clamp(dot(d, sunP), -1., 1.)) + b.g * .004; float low = smoothstep(.25, .9, skyMix) * smoothstep(1.75, 1.2, skyMix); col = mix(col, vec3(1., .93, .68), low * smoothstep(.072, .066, s)); col += vec3(1., .55, .2) * low * exp(-s * 7.) * .45;
  float mk = smoothstep(1.7, 2.4, skyMix); float r = acos(clamp(dot(d, moon), -1., 1.)); vec3 t = normalize(cross(vec3(0., 1., 0.), moon)), bt = cross(moon, t); vec2 p = vec2(dot(d, t), dot(d, bt)) / moonR; float disc = smoothstep(1.02, .97, length(p) + b.g * .05);
  float sea = smoothstep(.42, .36, length(p - vec2(-.3, .25)) + b.r * .3) * .5 + smoothstep(.30, .24, length(p - vec2(.32, -.05)) + b.r * .3) * .4 + smoothstep(.22, .17, length(p - vec2(-.12, -.42)) + b.r * .2) * .4; vec3 mc = mix(vec3(1., .96, .82), vec3(.78, .80, .74), sea); mc *= .92 + .12 * p.x * -1. + b.r * .25;
  col += vec3(.45, .62, .85) * mk * exp(-max(0., r - moonR) * 9.) * .30; col = mix(col, mc, disc * mk); 
  float az = atan(d.x, d.z), e = asin(clamp(d.y, -1., 1.)) * 57.29578; if (skyK.z > .01) col = mix(col, vec3(1., .985, .93), stars(az + skyT, e) * skyK.z * mix(1. - smoothstep(.10, .20, dot(col, vec3(.3, .5, .2))), 1., smoothstep(.2, .7, skyK.x)));
  { float land = smoothstep(.34, -.30, d.z); if (land > 0. && e < 9.) { float w = (b.r + b.b) * .12, far = land * (1.2 + 2.9 * ridge(az * 1.5 + .4) + 1.2 * ridge(az * 4.5 + 1.) + .55 * ridge(az * 11.5 + 2.) + .22 * ridge(az * 29.5) + w) - 1.4 * (1. - land), close = land * (.3 + 1.9 * ridge(az * 2.5 + 2.2) + .8 * ridge(az * 7.5 + .3) + .40 * ridge(az * 17.5 + 1.) + .15 * ridge(az * 41.5) + w) - 1.4 * (1. - land); vec3 hz = mix(haze, hazeSun, pow(max(0., dot(normalize(vec3(d.x, 0., d.z)), normalize(vec3(sunDir.x, 0., sunDir.z)))), 3.)); float foot = mix(smoothstep(-1.3, 2.3, e), 1., .65 * skyK.x);      /* they stand in their own mist */
    col = mix(col, mix(hz, skyM, .62 * foot), smoothstep(.0, .09, far - e)); col = mix(col, mix(hz, skyM, .92 * foot) * (1. - .10 * smoothstep(.6, 3., close - e)), smoothstep(.0, .09, close - e)); } }
  if (under.x > .5) col = water(d); gl_FragColor = vec4(col, 1.);
  #include <colorspace_fragment>
}` });
  const o = new THREE.Mesh(new THREE.SphereGeometry(10, 48, 32), m); o.frustumCulled = false; o.renderOrder = -10; return o;
}

// a list of lamps, [x, y, z, colour, how strong, how far], made into that small picture. y: from where to where it reaches
export function glowMap(list, [x0, z0, x1, z1], [y0, y1, ym = (y0 + y1) / 2], cell = .36) {                            // (and in the fourth number the lamps themselves, small, for puddles to show; ym: how high up they mostly hang)
  const n = Math.round((x1 - x0) / cell), m = Math.round((z1 - z0) / cell), D = new Uint16Array(n * m * 4), F = THREE.DataUtils.toHalfFloat, C_ = new THREE.Color(), L = list.map(([x, y, z, c, k = 1, r = 6]) => { C_.set(c); return [x, y, z, C_.r * k, C_.g * k, C_.b * k, r, k]; });
  for (let j = 0; j < m; j++) for (let i = 0; i < n; i++) { const x = x0 + (i + .5) * cell, z = z0 + (j + .5) * cell; let r = 0, g = 0, b = 0, a = 0; for (const l of L) { const d = Math.hypot(x - l[0], z - l[2]); if (d > l[6]) continue; a += Math.exp(-d * d * 7) * Math.min(1.6, .4 + l[7] * .4); const h = Math.max(.4, l[1] - y0), q = (1 - d / l[6]) ** 2 / (1 + (d * d + h * h * .5) * .16); r += l[3] * q; g += l[4] * q; b += l[5] * q; } const e = Math.min(1, Math.min(i, j, n - 1 - i, m - 1 - j) / 4); D[(j * n + i) * 4] = F(r * e); D[(j * n + i) * 4 + 1] = F(g * e); D[(j * n + i) * 4 + 2] = F(b * e); D[(j * n + i) * 4 + 3] = F(a * e); }
  const t = new THREE.DataTexture(D, n, m, THREE.RGBAFormat, THREE.HalfFloatType); t.magFilter = t.minFilter = THREE.LinearFilter; t.needsUpdate = true; return { on(k = 1) { light.glowT.value = t; light.glowBox.value.set(x0, z0, 1 / (x1 - x0), 1 / (z1 - z0)); light.glowY.value.set(y0, y1, k, ym); }, off() { if (light.glowT.value === t) light.glowY.value.z = 0; } };
}
// for anything that needs a surface of its own, with the same light and the same air on it. vs gives vW, vN; fs gives vec4 mine()
export function special(vs, fs, o = {}) { return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, ...o, uniforms: { ...light, ...o.uniforms }, vertexShader: `uniform float time; uniform vec4 under; varying vec3 vW, vN;\n${vs}`, fragmentShader: `${COMMON}varying vec3 vW, vN;\n${fs}\nvoid main(){ gl_FragColor = mine();\n  #include <colorspace_fragment>\n}` }); }
// a soft round of light, for lamps and the star
let dot; const dotTex = () => { if (dot) return dot; const cv = document.createElement('canvas'); cv.width = cv.height = 128; const x = cv.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64); g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.12, 'rgba(255,255,255,.62)'); g.addColorStop(.35, 'rgba(255,255,255,.2)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); dot = new THREE.CanvasTexture(cv); return dot; };
// many small lights, drawn as one thing: a point each, with a colour and how bright it is just now
export function sparks(most, own = .45) {
  const g = new THREE.BufferGeometry(), pos = new Float32Array(most * 3), col = new Float32Array(most * 3), k = new Float32Array(most); g.setAttribute('position', new THREE.BufferAttribute(pos, 3)); g.setAttribute('col', new THREE.BufferAttribute(col, 3)); g.setAttribute('k', new THREE.BufferAttribute(k, 1)); g.setDrawRange(0, 0);
  const m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { night: light.night, time: light.time, under: light.under, px: { value: 600 }, far: { value: 300 } }, vertexShader: `attribute vec3 col; attribute float k; uniform float night, time, px, far; uniform vec4 under; varying vec3 c; void main(){ vec4 p = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * vec4(p.xyz * (1. - 1. / max(2., length(p.xyz))), 1.); float a = smoothstep(.2, .75, night) * k * (.88 + .12 * sin(time * 4.7 + position.x * 9.) * sin(time * 2.9 + position.z * 5.)) * smoothstep(far, far * .1667, -p.z); if (under.x > .5) a *= exp(-pow(max(0., -p.z) * .033, 1.25)); c = mix(col, vec3(1., .74, .38), ${own.toFixed(2)}) * a; gl_PointSize = px * 1.7 / max(1., -p.z); }`, fragmentShader: `varying vec3 c; void main(){ float r = length(gl_PointCoord - .5) * 2.; float g = pow(max(0., 1. - r), 2.6) * .50 + smoothstep(.20, .02, r) * .35; gl_FragColor = vec4(c * g, 1.); }` }); const mesh = new THREE.Points(g, m); mesh.frustumCulled = false; mesh.renderOrder = 5; return { mesh, pos, col, k };
}
// Sweet water. uv.x: 0 lying in a pool, .5 running in a channel; uv.y: which way it runs
export function wet(tex, [x, y, z]) {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, uniforms: { ...light, ...skyUni, tex: { value: tex }, spring: { value: new THREE.Vector3(x, y, z) }, stir: { value: new THREE.Vector3(0, 0, 0) } }, vertexShader: `varying vec3 vW; varying vec2 vK; void main(){ vec4 w = modelMatrix * vec4(position, 1.); vW = w.xyz; vK = uv; gl_Position = projectionMatrix * viewMatrix * w; }`, fragmentShader: `${COMMON}${SKYFN}
uniform sampler2D tex; uniform vec3 spring, stir; varying vec3 vW; varying vec2 vK;
void main(){
  vec3 v = normalize(vW - cameraPosition); vec2 p = vW.xz; vec3 br = texture2D(brush, p * .12).rgb - .5; float run = step(.25, vK.x), a = vK.y * 6.28318; vec2 al = vec2(cos(a), sin(a)), q = vec2(dot(p, vec2(-al.y, al.x)), dot(p, al));
  float s = texture2D(tex, run > .5 ? vec2(q.x * .55, q.y * .085 - time * .115) : p * .075 + vec2(.010, .006) * time).r, s2 = texture2D(tex, run > .5 ? vec2(q.x * .8 + .3, q.y * .13 - time * .19) : p.yx * .11 - vec2(.007, .011) * time).g;
  vec2 d = p - spring.xz; float r = length(d * vec2(1., 1.24)), ring = sin(r * 2.5 - time * 1.5 + br.r * 3.) * .5 + .5; ring = smoothstep(.80, .93, ring + (s - .5) * .7) * smoothstep(8.4, 1.5, r) * (1. - run);
  vec3 deep = vec3(.030, .175, .190), pale = vec3(.150, .470, .430), lamp = sky * 1.35 + sunCol * .62; vec3 col = mix(deep, pale, clamp(.36 + br.r * 1.1 + (s - .5) * .8 + run * .25 + .32 * smoothstep(4.5, 8.5, r) * (1. - run), 0., 1.)) * lamp;
  float f = pow(1. - max(0., -v.y), 2.6); vec3 rf = reflect(v, normalize(vec3((s - .5) * .16, 1., (s2 - .5) * .16))); rf.y = abs(rf.y) + .02; col = mix(col, skyAt(normalize(rf)), clamp(f * .82 + .10, 0., .82));
  float line = smoothstep(.62, .74, s * .6 + s2 * .5) * (.35 + .65 * run); col = mix(col, vec3(.86, .95, .90) * (sky * .9 + sunCol * .55), clamp(line * .42 + ring * .50, 0., .8));
  if (stir.z > .01) { float k = length(p - stir.xy); col = mix(col, vec3(.90, .97, .93) * (sky * .9 + sunCol * .55), stir.z * smoothstep(.55, .85, sin(k * 8. - time * 8.) * .5 + .5 + (s - .5) * .5) * smoothstep(1.9, .25, k)); }
  float mn = smoothstep(.4, 1., night); col = mix(col, dot(col, vec3(.25, .60, .15)) * vec3(.26, .80, 2.1), .55 * mn); gl_FragColor = vec4(air(col, vW), .90);
  #include <colorspace_fragment>
}` });
}
// a fire the way it's drawn: three flat colours and a wind of its own. It always faces you
export function flame(s = 1) {
  const g = new THREE.PlaneGeometry(1.5 * s, 1.7 * s).translate(0, .78 * s, 0), m = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, uniforms: { time: light.time, brush: light.brush, k: { value: 1 } }, vertexShader: `uniform float k; varying vec2 u; void main(){ u = uv; vec3 c = (modelMatrix * vec4(0., 0., 0., 1.)).xyz, f = cameraPosition - c; f.y = 0.; f = normalize(f); vec3 w = c + vec3(f.z, 0., -f.x) * position.x * (.55 + .45 * k) + f * .12 + vec3(0., position.y * k, 0.); gl_Position = projectionMatrix * viewMatrix * vec4(w, 1.); }`, fragmentShader: `uniform float time; uniform sampler2D brush; varying vec2 u;
void main(){ float x = (u.x * 2. - 1.) * 1.15, y = u.y; float a = sin(y * 5.2 - time * 7.3) * .5 + sin(y * 9.1 - time * 11.7 + 1.) * .28, b = sin(y * 13. - time * 15.1 + x * 3.) * .5 + sin(x * 9. + time * 5.) * .3; x += (a * .30 + b * .10) * smoothstep(.05, .9, y);
  float w = (.60 + .10 * sin(y * 17. - time * 13.)  * y) * pow(max(0., 1. - y * (1.06 + b * .16)), .82) * smoothstep(-.10, .16, y), d = w - abs(x); if (d < .0) discard; float h = d - .10 * y; vec3 col = h > .30 ? vec3(1., .90, .50) : h > .13 ? vec3(1., .55, .10) : vec3(.86, .20, .04); gl_FragColor = vec4(col, 1.);
  #include <colorspace_fragment>
}` }); const o = new THREE.Mesh(g, m); o.frustumCulled = false; o.renderOrder = 2; return o;
}
// A dent in the sand, whoever made it. It takes the picture that is already there and makes it darker on one side and lighter on the other
export function prints() {
  return new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, polygonOffset: true, polygonOffsetFactor: -3, polygonOffsetUnits: -3, blending: THREE.CustomBlending, blendSrc: THREE.DstColorFactor, blendDst: THREE.SrcColorFactor, blendSrcAlpha: THREE.ZeroFactor, blendDstAlpha: THREE.OneFactor, uniforms: { time: light.time, sunDir: light.sunDir, night: light.night }, vertexShader: `attribute vec4 at, how; attribute vec3 nm; uniform float time; uniform vec3 sunDir; varying vec2 u, s; varying float kind, a;
void main(){ float age = time - how.w; vec3 f = vec3(sin(at.w), 0., cos(at.w)), r = normalize(cross(nm, f)); f = cross(r, nm); vec3 w = at.xyz + r * position.x * how.x + f * position.y * how.y + nm * .014; u = position.xy * 2.; kind = how.z; s = vec2(dot(sunDir, r), dot(sunDir, f)); s /= max(.25, length(s)); a = (1. - smoothstep(48., 80., age)) * step(-.01, age) * (1. - smoothstep(26., 46., distance(w, cameraPosition)));
  gl_Position = a > .003 ? projectionMatrix * viewMatrix * vec4(w, 1.) : vec4(2., 2., 2., 1.); }`, fragmentShader: `uniform float night; varying vec2 u, s; varying float kind, a;
float el(vec2 p, vec2 c, vec2 r){ return 1. - length((p - c) / r); }
float shape(vec2 p){ if (kind > 1.5) return min(1., (1. - abs(p.x)) * 1.4); if (kind > .5) return max(el(p, vec2(.36, 0.), vec2(.34, .86)), el(p, vec2(-.36, 0.), vec2(.34, .86))); return max(el(p, vec2(0., .34), vec2(.80, .60)), el(p, vec2(0., -.52), vec2(.60, .42))); }
void main(){ float e = kind > 1.5 ? .34 : .26, k = kind > 1.5 ? .9 : 1.; vec2 q = kind > 1.5 ? vec2(s.x, 0.) : s; float i = smoothstep(.0, .22, shape(u)), n = smoothstep(.0, .22, shape(u + q * e)), o = smoothstep(.0, .22, shape(u - q * e)); float d = i * (-.060 - .12 * (1. - n) + (kind > 1.5 ? .10 : .055) * (1. - o)) + (1. - i) * (kind > 1.5 ? .09 : .035) * n * k; if (kind > 1.5) d *= max(0., 1. - abs(u.y)) * .92; gl_FragColor = vec4(vec3(.5 + d * a * (1. - .45 * night)), 1.); }` });
}
export function glow(col = '#ffbe62', size = 1, k = 1) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: dotTex(), color: col, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: k, fog: false })); s.scale.setScalar(size); return s; }
