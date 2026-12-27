// People take up room. At six hours of the day she runs straight at everybody who's out, from three sides: she may not end up inside
// them, and she has to come out the other side.
// node tests/crowd.cjs [hour,hour…]
const { chromium } = require('playwright'), { serve, args } = require('./shot.cjs');
(async () => {
  const [s, port] = await serve(), b = await chromium.launch({ args }), p = await b.newPage({ viewport: { width: 320, height: 180 } }), bad = []; p.on('pageerror', e => bad.push('ERR ' + (e.stack || e.message).slice(0, 400)));
  await p.goto(`http://localhost:${port}/game/index.html?manual&ch=8&nochase&part=out`); await p.waitForFunction('window.done', null, { timeout: 60000 });
  const r = await p.evaluate(async hours => {
    const G = window.G, I = G.input, P = G.player, W = G.W, F = G.folk.list, pause = ms => new Promise(r => setTimeout(r, ms)), { hypot, atan2, sin, cos, abs, min, max, PI } = Math; for (let i = 0; i < 400 && !(G.life?.on && G.street); i++) { G.step(1 / 30); await pause(30); }
    const L = G.life, step = async n => { for (let i = 0; i < n; i++) { G.step(1 / 30); for (let k = 0; k < 3; k++) await null; } }, to = (x, z) => { const d = atan2(x - P.pos.x, z - P.pos.z) - G.cam.yaw; return [-sin(d), cos(d)]; }, floor = (x, y, z) => W.ground.drop(x, y + 1, z, 1.6)?.point.y ?? -99; let n = 0, slow = 0, indoors = 0; const inside = [], stuck = [];
    for (const h of hours) { L.set(h, 2); await step(20); await pause(5); for (const k in F) for (const a of [.7, 2.8, 4.9]) {
      const q = F[k]; if (!q.L || q.L.in || q.hidden || q.L.legs.length && !q.L.round || G.circle.view) continue; const X = q.x, Z = q.z, x0 = X + sin(a) * 1.5, z0 = Z + cos(a) * 1.5, x1 = X - sin(a) * 1.3, z1 = Z - cos(a) * 1.3, y0 = floor(x0, q.y, z0); if (abs(y0 - q.y) > .3 || abs(floor(x1, q.y, z1) - q.y) > .3) continue;
      // (somebody standing in front of a door: lean on it for long enough and it opens, and then she is in somebody's front room)
      const V = G.visits, home = async () => { if (!V.at && !V.busy && !G.in.at) return; indoors++; for (let i = 0; i < 600 && V.busy; i++) { await step(1); await pause(4); } if (V.at) V.clear(); V.endCall(); V.busy = 0; V.cool = 0; }, go = async () => {
        if (G.street.sat) G.street.stand(); P.frozen = P.seated = false; P.place(W.ground, x0, z0, a + PI, y0 + .04); P.vel.set(0, 0, 0); G.cam.yaw = a + PI; G.cam.snap = 1; G.goat.stay('idle', null); await step(2); let lo = 9, room = 1, ok = 0, t = 0;
        for (; t < 150 && !ok; t++) { I.fake = to(x1, z1); await step(1); const d = hypot(q.x - P.pos.x, q.z - P.pos.z); if (d < lo) { lo = d; room = P.room; } ok = hypot(x1 - P.pos.x, z1 - P.pos.z) < .5; } I.fake = null; return { lo, room, ok, t };
      }, { lo, room, ok, t } = await go(); if (V.at || V.busy || G.in.at) { await home(); continue; } if (!ok) { G.crowd.one = () => {}; const o = await go(); delete G.crowd.one; await home(); if (!o.ok) continue; /* can't get past with nobody there? Then that's a table */ } n++; slow = max(slow, t / 30); const at = k + ' at ' + h + ' (' + q.p.act + ' ' + X.toFixed(1) + ' ' + Z.toFixed(1) + ' from ' + a + ')'; if (lo < (q.p.h < 1.2 ? .2 : .3) && room > .9) inside.push('inside ' + at + ': ' + lo.toFixed(2)); if (!ok && hypot(q.x - P.pos.x, q.z - P.pos.z) < .7) stuck.push('never got past ' + at);
    } } return { n, slow, indoors, bad: [...inside, ...stuck] };
  }, (process.argv[2] || '7.5,10,13,15.5,17.5,20.5').split(',').map(Number)); await b.close(); s.close(); bad.push(...r.bad); for (const t of bad) console.log(t); console.log(r.n + ' people run at, slowest way round ' + r.slow.toFixed(1) + 's,', r.indoors + ' doors leaned on,', bad.length ? bad.length + ' faults' : 'no faults'); process.exitCode = bad.length ? 1 : 0;
})();
