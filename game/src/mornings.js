// You wake up in Sitti's loft, because that is where people put you. What happens before breakfast.
//   wake(V, { h, day, carried, nap, first })     the curtain is down when this is called, and up when it returns
import * as THREE from 'three';
import { wait, until, over } from './stage.js';
import { clamp, smooth } from './body.js';
import { MORNING, PRESENT } from './talk.js';
const { sin, PI, hypot, floor, max } = Math, v3 = (x, y, z) => new THREE.Vector3(x, y, z);
const next = (V, k, L) => L[(V.nth[k] = (V.nth[k] ?? -1) + 1) % L.length];
// what people have left on the step, on the shelf. One from every house that has been to the tree
export function gifts(V, r) { for (const k in r.gifts || {}) r.gifts[k].visible = V.given.includes(k); }
export async function wake(V, o = {}) {
  const { G, life } = V, r = await G.in.get('sitti'); if (V.at) V.clear(); V.endCall(); V.busy = 0; G.player.ride && G.dismount(); life.set(o.h ?? 5.2, o.day ?? life.days); life.rate = .35; G.circle?.dawn?.();
  const fresh = o.nap || o.first ? [] : (G.circle?.hung || []).filter(h => PRESENT[h] && !V.given.includes(h) && (h !== 'dunya' || G.circle.nights > 0)); V.given.push(...fresh); gifts(V, r); V.begin(r, 'sitti', life.doors.sitti, 'wake', 1, { ...o, fresh }); V.save(); await G.stage.iris(true, 1.3);
}
// what's left of it, hanging out of him
function cloth(V, goat) {
  const g = new THREE.PlaneGeometry(.30, .62, 8, 14), P = g.attributes.position, C = new Float32Array(P.count * 4), U = new Float32Array(P.count * 2), K = ['#c2583f', '#f3e2b4', '#2f7f9c'].map(c => new THREE.Color(c)); for (let i = 0; i < P.count; i++) { const u = P.getX(i) / .15, v = .5 - P.getY(i) / .62, c = K[[0, 0, 1, 2, 2, 1, 0, 0][floor(clamp(v) * 7.99)]]; P.setXYZ(i, u * .15 * (.35 + .65 * v), -v * .62, .05 * sin(u * 5 + v * 3) * (.3 + v)); C.set([c.r, c.g, c.b, .6], i * 4); U.set([.3, 0], i * 2); }
  g.setAttribute('color', new THREE.BufferAttribute(C, 4)); g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.computeVertexNormals(); const o = new THREE.Mesh(g, V.G.in.mat); goat.b.b.jaw.o.add(o); o.position.set(0, -.02, .17); o.rotation.set(.12, .5, 0); return { o, n: -1, over: 0 };
}
export async function morning(V, A, o) {
  const { G, life } = V, { player: P, tamra: T, goat, sound } = G, S = A.r.spots.bed, live = () => V.at === A && !A.out, bed = { x: S[0], y: S[1], z: S[2], yaw: S[3] }, here = A.up.some(q => q.n === 'sitti'), say = s => s && live() ? V.speak(s) : null, K = MORNING; A.abed = A.snug = A.morn = 1; P.frozen = P.seated = true; G.input.carry(0, true); V.sitY = bed.y; P.pos.set(bed.x, bed.y, bed.z); P.vel.set(0, 0, 0); P.yaw = bed.yaw; T.act = 'sleep'; T.snap = 1; T.face.set('sleep'); wait(.1).then(() => { T.snap = 0; });
  const Q = V.quilt({ n: 'tamra', p: T }, { ...bed, turn: bed.yaw }); Q.k = Q.want = 1; A.blanket = Q; sound.play(null); V.view(A, 'bed'); await wait(1.5); if (!live()) return; const up = () => { if (!A.snug) return; A.snug = 0; T.act = 'sitBed'; T.face.set('sleepy'); if (Q.want > 0) Q.want = .1; };
  if (o.first || !o.nap && !o.carried && life.days % 3 === 0) {
    // there was a blanket
    goat.place(A.r.ground, -.50, 1.08, -PI / 2 - .06, 0); goat.stay('idle', -PI / 2 - .06); await wait(.9); if (!live()) return; for (let i = 0; i < 3 && live() && A.snug; i++) { Q.want = [.45, -.25, -1.5][i]; goat.b.act = 'shake'; wait(.5).then(() => { if (goat.b.act === 'shake') goat.b.act = 'idle'; }); sound.noise('bandpass', 520, 300, .35, .06, .8); if (i) sound.bleat(.03); await wait(i === 1 ? 1.2 : .85); } if (!live()) return; Q.o.visible = false; const rag = cloth(V, goat); goat.b.face.set('happy'); if (A.snug) { up(); T.face.set('shock'); } let c = 0; until(dt => { c += dt; const n = floor(c / 1.35); if (n !== rag.n) { rag.n = n; if (live()) sound.chew(); goat.b.chew = .6; rag.o.scale.y = max(.2, 1 - n * .09); } return rag.over || !live(); }).then(() => { rag.o.removeFromParent(); rag.o.geometry.dispose(); });
    await wait(.35); const talk = say(o.first ? K.first : here ? next(V, 'mb', K.blanket) : K.gone); await wait(2.6); if (live() && G.cam.shot?.home && A.abed) G.cam.back(); await talk; rag.over = 1; if (live()) { sound.chew(); sound.hic?.(); goat.stay('idle', null); const g = V.goatSpot(A); if (g) V.goatGo(g, 'lie', 1.6); }
  } else { up(); await wait(.5); await say(o.nap ? next(V, 'mn', here ? K.nap : K.napAlone) : o.carried && here ? next(V, 'mc', K.carried) : here ? next(V, 'mm', K.many) : K.alone); }
  if (!live()) return; A.done = 1; sound.play('home'); if (o.fresh?.length && here) { await wait(.5); const both = o.fresh.some(k => k === 'samira' || k === 'amina') && V.given.includes('samira') && V.given.includes('amina'), k = o.fresh.includes('palace') ? 'palace' : both ? 'plate' : o.fresh[0]; await say(PRESENT[k]); (V.saw ??= new Set()).add(k); }
  if (!o.first) return; await until(() => !live() || !A.abed); await wait(.7); await say(K.rules); await wait(1.0); await say(K.why); V.woke = 1; V.save();
}
// legs first. Then the rest of her
export async function rise(V) {
  const A = V.at, { G } = V, { player: P, tamra: T, sound } = G; if (!A?.abed || V.busy) return; V.busy = 1; const w = A.r.spots.wake, a = P.pos.clone(), y0 = P.yaw; A.abed = 0; if (A.snug) { A.snug = 0; T.face.set('sleepy'); } if (A.blanket?.o.visible) A.blanket.want = -.72; T.act = 'idle'; sound.noise('bandpass', 500, 260, .4, .05, .8); if (G.cam.shot?.home) G.cam.back(); await wait(.22); if (V.at !== A) return; sound.whoosh(.05); T.air = 1;
  await over(.52, k => { P.pos.set(a.x + (w[0] - a.x) * k, a.y + (w[1] - a.y) * k * k + sin(k * PI) * .34 * (1 - k * .4), a.z + (w[2] - a.z) * k); P.yaw = y0 + (w[3] - y0) * smooth(0, .8, k); }); if (V.at !== A) return; T.air = 0; P.seated = false; P.frozen = false; P.pos.set(w[0], w[1], w[2]); P.vel.set(0, 0, 0); P.grounded = true; T.face.set('calm'); sound.step(0); V.noise('bump'); V.busy = 0;
}
// and back up again. By night it's tomorrow; by day it's only later
export async function bed(V) {
  const A = V.at, { G, life } = V, { player: P, tamra: T, sound, stage } = G; if (!A || A.out || V.busy) return; V.busy = 1; const h = life.h, night = h > 18.5 || h < 4.6, L = A.r.spots.ladder; V.hushUp(); V.stand(); P.frozen = true; await V.glide(L[0], L[2] - .1, 1.7, L[3]); if (V.at !== A) return; A.out = 1; T.act = 'reach'; sound.creak(.35, .03); await over(.7, k => { P.pos.y = k * 1.0; P.pos.z = L[2] - .1 - k * .35; }); await stage.iris(false, .7); T.act = 'idle'; sound.play(null);
  await wake(V, night ? { day: life.days + (h > 12 ? 1 : 0) } : { day: life.days, h: Math.max(h + 1.5, 17.3), nap: 1 });
}
