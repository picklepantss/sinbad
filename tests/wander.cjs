// A robot that runs and jumps about the town and the country round it at random, looking for places nobody should be able to get to: under the sand, under a floor, or inside a house without a door.
// node tests/wander.cjs [seed] [seconds]       several seeds can run side by side
const { chromium } = require('playwright'), { serve, args } = require('./shot.cjs');
(async () => {
  const [s, port] = await serve(), b = await chromium.launch({ args }), p = await b.newPage({ viewport: { width: 320, height: 180 } }), bad = []; p.on('pageerror', e => bad.push('ERR ' + e.message.slice(0, 300)));
  await p.goto(`http://localhost:${port}/game/index.html?manual&ch=1&nochase`); await p.waitForFunction('window.done', null, { timeout: 60000 });
  const r = await p.evaluate(async ([seed, secs]) => {
    const P = G.player, W = G.W, rnd = () => (seed = seed * 16807 % 2147483647) / 2147483647, seen = {}, under = {}, inside = {}, pause = () => new Promise(r => setTimeout(r)); for (let i = 0; i < 90; i++) G.step(1 / 30); G.lock(false); G.quiet = true;
    const from = [[-12.2, -38.8, 5.2], [-14.2, -43.9, 10.4], [-5.4, -44, 11.8], [-5.4, -47, 5.2], [-7, -73, 12.1], [4, -66, 6.72], [1.6, -52, 11.2], [-11, -51, 10.8], [9, -54.4, 6.72], [2, -57, 6.72], [21, -43.5, 10.6], [8, -48.2, 11.7],
      [0, -6, 1.2], [-33, -10, 1.2], [35, -10, 1.2], [-23, -33, 5.2], [27, -33, 5.2], [3, -98, 12.6], [28, -96.4, 12.6], [-14, -96.4, 12.6], [0, -86.4, 12.6], [-31, -72, 9], [-36, -52, 7], [-62, -40, 5.2], [48, -40, 4], [80, -44, 4], [38, -76, 9], [3, -152, 12], [-206, -50, 5.4], [-61, 24, 1.5]], L = W.land, t0 = performance.now(); let homes = 0, walks = 0;
    while (performance.now() - t0 < secs * 1000) {
      walks++; const q = from[Math.floor(rnd() * from.length)], trail = []; let a = rnd() * 6.28; for (let i = 0; i < 900 && (G.visits?.busy || G.in.at || P.ground !== W.ground || G.scripted); i++) { if (G.in.at && !G.visits.busy) G.visits.leave(); G.step(1 / 30); if (i % 30 === 0) await pause(); } P.unride(); P.seated = false; P.place(W.ground, q[0], q[1], a, Math.max(q[2], L.at(q[0], q[1])));      /* leaning on a door gets you indoors: out again first */ G.goat.place(W.ground, q[0], q[1], 0, q[2]);
      for (let k = 0; k < 400; k++) {
        if (k % 12 === 0 && rnd() < .5) a += (rnd() - .5) * 2.6; if (rnd() < .06) G.input.jump = true; const c = G.cam.yaw; G.input.fake = [-Math.sin(a - c), Math.cos(a - c)]; G.step(1 / 30); if (P.ground !== W.ground || G.visits?.busy || G.scripted) { homes++; break; } const { x, y, z } = P.pos, at = Math.round(x) + ',' + Math.round(z); trail.push([x, y, z].map(v => +v.toFixed(1))); if (trail.length > 25) trail.shift(); seen[at] = 1;
        if (L.at(x, z) > y + .6 || y < -2.5) { under[at] = trail[0]; break; } if (P.grounded && Math.abs(x) < 16.5 && z < -43.4 && z > -83.4 && y < 5.1965) inside[at] = trail[0]; }      // 5.19 is the hidden floor under the houses; the lane itself is 5.2
      await pause(); }
    return { walks, homes, places: Object.keys(seen).length, under, inside }; }, [+(process.argv[2] || 7), +(process.argv[3] || 45)]);
  const n = Object.keys(r.under).length + Object.keys(r.inside).length; console.log(JSON.stringify(r), bad.length ? bad : 'no errors', n ? 'FOUND A WAY IN' : 'nowhere to fall'); await b.close(); s.close(); process.exit(n || bad.length ? 1 : 0);
})();
