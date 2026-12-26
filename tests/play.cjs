// The whole game from Begin to the last line, played by a robot thumb. It walks everywhere; only the errands after the ending start from set places.
// node tests/play.cjs            everything, about two minutes
// node tests/play.cjs 3 5        from chapter 3 until chapter 5 begins (so three of these can run side by side)
const http = require('http'), fs = require('fs'), path = require('path'), { chromium } = require('playwright'); const root = path.join(__dirname, '..'), out = (process.env.OUT || require('os').tmpdir() + '/');
const T = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.webp': 'image/webp', '.glb': 'model/gltf-binary', '.woff2': 'font/woff2' };
(async () => {
  const s = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split('?')[0])); fs.readFile(f, (e, d) => e ? (r.writeHead(404), r.end()) : (r.writeHead(200, { 'content-type': T[path.extname(f)] || 'application/octet-stream' }), r.end(d))); }).listen(0); const port = s.address().port;
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage({ viewport: { width: +(process.env.SIZE || '640x360').split('x')[0], height: +(process.env.SIZE || '640x360').split('x')[1] }, hasTouch: !!process.env.PHONE, isMobile: !!process.env.PHONE }); const bad = []; p.on('pageerror', e => bad.push('ERR ' + e.message)); p.on('console', m => m.type() === 'error' && bad.push('LOG ' + m.text())); p.on('response', r => r.status() > 399 && bad.push(r.status() + ' ' + r.url()));
  await p.goto(`http://localhost:${port}/game/index.html?manual${process.argv[2] ? '&ch=' + process.argv[2] : ''}`); await p.waitForFunction('window.done', null, { timeout: 60000 }); await p.evaluate(() => { window.go = async sec => { for (let i = 0; i < sec * 30; i++) { G.step(1 / 30); if (window.EVERY && (window.ACC = (window.ACC || 0) + 1 / 30) >= EVERY) { ACC = 0; G.draw(EVERY); await window.shoot(); } if (i % 3 === 0) await 0; if (i % 90 === 0) await new Promise(r => setTimeout(r)); } }; }); await p.addScriptTag({ path: path.join(__dirname, 'bot.js') }); let shot = 0; await p.exposeFunction('shoot', () => p.screenshot({ path: `${out}${process.env.TAG || 'film'}-${String(shot++).padStart(3, '0')}.jpg`, type: 'jpeg', quality: 82 })); if (process.env.FILM) await p.evaluate(`window.EVERY = ${+process.env.FILM}`);
  const from = +(process.argv[2] || 1), upto = +(process.argv[3] || 99), steps = [], run = (ch, name, js, want) => steps.push({ ch, name, js, want });
  const sp = "const sp=(a,b,n)=>Array.from({length:n},(_,i)=>{const t=a+(b-a)*i/(n-1),q=-Math.PI/2+.55+t*2.05*2*Math.PI,r=4.6+16.4*(1-t)**.92;return [r*Math.cos(q),-r*Math.sin(q)*.88,1]});";
  // 1. breakfast
  run(1, 'begin', "if (G.mode === 'title') document.querySelector('#start').click(); await go(3); return await free()");
  run(1, 'oranges', "return await hunt(() => ate('orange'), 40)");
  run(1, 'red basket', "return [await hunt(() => ate('pepper'), 40)]");
  run(1, 'through the gate', "return await bot([[-6,-7,1],[-4.4,-11,1],[-4.4,-26,1],[-5.4,-41,1],[-5.4,-53,1],[-4,-57,1],[1,-57.5,1],[3.6,-62,1]])");
  run(1, 'her sister’s bread', "return [await toward([2.6,-68.5], () => ate('bread'), 30), await until2(() => can('Jump and catch him'), 40)]");
  run(1, 'up to the roofs', "const r = await bot([[-4.2,-65,.6],[-4.25,-76,.8],[-7,-73,.8]]); return [r.slice(-1), await hunt(() => !can('Jump and catch him'), 20, 1), await until2(() => can('Jump and catch him'), 20), await hunt(() => !can('Jump and catch him'), 30, 1), await until2(() => can('Jump and catch him'), 20), P.pos.toArray()]");
  run(1, 'off the plank', "const r = await bot([[1.6,-46,1.4],[-3.4,-44.4,.8],[-5.4,-43.6,.4],[-5.4,-41.2,.4]]); return [r.slice(-1), await toward([-5.4,-36], () => { if (P.pos.z > -40.7) G.input.jump = true; return G.caught; }, 12, .2), !!P.ride]");
  run(1, 'fly him home', "return [await toward([9.6, 7.6], () => G.met, 60, .5), G.goat.b.face.eaten]");
  // LAZY=1 is somebody who just stands there and lets the goat have the map; otherwise she guards it and hands it back
  const lazy = !!process.env.LAZY;
  run(1, 'the map', `G.last = null; await until2(() => G.hey, 60); ${lazy ? '' : 'guard(); '}const t = await until2(() => G.last || act() === 'Give Sitti the map', 90); G.input.fake = [0, 0]; G.extra = null; if (!G.last) G.input.act = true; await go(.5); return [t, await free(60), G.tame, G.last]`);
  run(1, 'board', "const r = await bot([[10.6,10.8]]); await go(1); G.input.act = true; await go(3); return [r, G.chapter]", 2);
  // 2. the sea
  run(2, 'his oranges', `G.last = null; sail(${lazy}); return [await until2(() => G.last, 120), G.last && [G.last.how, G.last.n, 'caught ' + G.last.caught, 'looks ' + G.last.looks]]`);
  run(2, 'voyage', "return [await until2(() => G.chapter === 3, 400), G.goat.b.face.eaten]", 3);
  // 3. the island
  run(3, 'first star', "await go(3); await bot([[0,27.5],[1.5,26.5]]); await go(10); return await free(120)");
  run(3, 'stones', "return await bot([[8,27.6,1],[13,27.6,.8],[14.7,27.3,.6],[16.8,27.2,.6],[18.9,26.7,.6],[21,25.8,.6],[23.2,24.4,.6],[25.3,22.7,.6],[27,21.6,1.4]])");
  run(3, 'back', sp + "await go(3); return (await bot([[25.3,22.7,.6],[23.2,24.4,.6],[21,25.8,.6],[18.9,26.7,.6],[16.8,27.2,.6],[14.7,27.3,.6],[13,27.6,.8],[8,26,1]].concat(sp(0,.405,30)))).slice(-2)");
  run(3, 'spout', "const r = await bot([[3,11.9,.45]]); return [r, await until2(() => P.pos.y > 7.5, 25)]");
  run(3, 'land ahead', sp + "const r = await bot(sp(.5, .56, 4), { max: 8 }); await go(1); return [r.slice(-1), P.pos.toArray()]");
  run(3, 'top', sp + "const r = await bot(sp(.56, 1, 30), { max: 8 }); await go(2); return r.slice(-2)");
  run(3, 'sit', "await bot([[1.2,2.4]]); return await press('Sit down')");
  // 4. on her back, and off it
  run(3, 'she gets up', "return await until2(() => G.chapter === 4, 200)", 4);
  run(4, 'ride', "return await until2(() => G.chapter === 5, 400)", 5);
  // 5. the nest
  run(5, 'something peeps', "await go(5); const r = await bot([[-.6,.2,.8]], { max: 20 }); await until2(() => P.locked, 20); return [r, await free(90)]");
  run(5, 'light the lamps', "G.mount(); await go(.6); const r = [!!P.ride]; for (let i = 0; i < 4 && G.torches.some(o => !o.lit); i++) { await bot([[1.7,1.4,.9]], { max: 6 }); G.input.act = true; await go(1.4); await bot([[2.4,5.2,.9],[-3.2,5.8,.9],[-5.6,1,.9],[-3.2,-5.6,.9],[6,-2.6,.9]], { max: 5 }); r.push(G.torches.filter(o => o.lit).length); } return r");
  run(5, 'climb on', "await go(4); await free(90); await bot([[-6.2,.9,.9]], { max: 14 }); return await press('Climb on', 40)");
  run(5, 'fly', "await until2(() => G.mode === 'fly', 30); await go(16); steerTo(() => G.W.crab.g.position, 34); const t = await until2(() => act() === 'Drop in on Qubqub', 90); G.input.act = true; return [t, await until2(() => G.chapter === 6, 120)]", 6);
  // 6. home
  run(6, 'harbour', "await go(2); return await free(120)");
  run(6, 'mole', "const r = await bot([[-48.2,7.6],[-50.4,10.2],[-52.4,12.2]]); await go(3); return [r.slice(-1), await free(120)]");
  run(6, 'climb', "await go(1); const r = []; for (const q of G.goat.route.slice(4)) r.push(...await bot([[q[0], q[2], .6]], { max: 5 })); return r.slice(-2)");
  run(6, 'light it', "return [await press('Light the lamp'), await until2(() => G.chapter === 7, 120)]", 7);
  // 7. the town is yours, and so is the sky
  run(7, 'ashore', "await go(6); await free(60); await go(12); return P.pos.toArray()");
  run(7, 'another go', "P.place(W.ground, 9.6, 12.4, 0); return [await until2(() => act() === 'Climb on', 20), G.input.act = true, await until2(() => G.mode === 'fly', 20), await go(8), steerTo(() => ({ x: 10, z: 22 }), 24), await until2(() => act() === 'Home for supper', 60), G.input.act = true, await until2(() => G.mode === 'walk' && !P.locked, 20), P.pos.toArray()]");
  run(7, 'visit Qubqub', "P.place(W.ground, 11, 15, 0); const swim = await toward([12, 39], () => P.ground === W.crab.ground, 40); const land = await bot([[0, 25, 1], [-6, 17, 1.2]]); await go(6); return [swim, P.ground === W.crab.ground, G.appetite.list.filter(o => o.isle).length]");
  run(7, 'her nose again', "P.place(W.crab.ground, 3, 11.9, 0); return await until2(() => P.pos.y > 7.5, 25)");
  run(7, 'and back', "P.place(W.crab.ground, 0, 27, 0); await toward([0, 48], () => P.ground === W.ground, 40); return [P.ground === W.ground, await toward([9, 18], () => Math.hypot(P.pos.x - 9, P.pos.z - 18) < 1.5, 40)]");
  // and the gate is shut, from the inside
  run(7, 'over the wall', "P.unride(); P.place(W.ground, -12.2, -38.8, Math.PI, 5.2); G.goat.place(W.ground, -11, -37, Math.PI, 5.2); C.yaw = Math.PI; const hop = async (x, z, t) => { const w = G.time + t; await toward([x, z], () => G.time > w, t + 1, .15); }, up = async (x, z, t) => { G.input.jump = true; await hop(x, z, t); }; const y = [P.pos.y]; await hop(-12.2, -41.7, 1); y.push(P.pos.y); await up(-12.2, -41.7, .7); await up(-12.2, -41.7, .9); await up(-12.2, -41.7, .7); await hop(-14, -41.4, .1); await up(-14, -41.4, .8); for (let i = 0; i < 8 && P.pos.y < 10.3; i++) await up(-14.4, -43.8, 1.1); G.input.fake = [0, 0]; return [P.pos.y > 10.5, y, P.pos.toArray(), P.swim, G.pocket.inside]");
  run(7, 'one loud noise', "P.place(W.ground, -5.8, -50.4, 0, 5.2); await go(1); const was = act(); G.input.act = true; return [was, await until2(() => G.pocket.ph === 1, 30)]");
  run(7, 'the hinge', "P.place(W.ground, -5.6, -45.2, 0, 5.2); const w = await until2(() => act() === 'Lift the bar', 20); G.input.act = true; return [w, await until2(() => G.pocket.party, 40), await until2(() => G.pocket.home, 40), G.save.get().pocket]");
  await p.evaluate(() => { const P = G.player, $ = q => document.querySelector(q); window.act = () => $('#act').hidden ? '' : ($('#act b') || $('#act')).textContent.trim(); window.can = l => G.things.some(o => o.label === l); window.ate = n => G.goat.b.face.eaten.includes(n);
    window.toward = async (to, f, max = 40, r = .5) => { let t = 0, stuck = 0, lx = 0, lz = 0; while (!f() && t < max) { const q = typeof to === 'function' ? to() : to, dx = q[0] - P.pos.x, dz = q[1] - P.pos.z, d = Math.hypot(dx, dz), a = Math.atan2(dx, dz) + P.ground.group.rotation.y - G.cam.yaw; G.input.fake = d > r && !P.locked ? [-Math.sin(a), Math.cos(a)] : [0, 0]; if (P.ride?.float > 0 && t % 1 < .1) G.input.jump = true; await go(.1); t += .1; stuck = Math.hypot(P.pos.x - lx, P.pos.z - lz) < .12 && d > r ? stuck + .1 : 0; lx = P.pos.x; lz = P.pos.z; if (stuck > .5) { G.input.jump = true; stuck = 0; } if (/catch/i.test(act())) { if (d < 1.6) G.input.jump = true; G.input.act = true; } } G.input.fake = [0, 0]; return t >= max ? 'TIMEOUT' : +t.toFixed(1); };
    window.hunt = (f, max, r = .8) => toward(() => [G.goat.pos.x, G.goat.pos.z], f, max, r);
    window.steerTo = (w, alt) => { G.fly.auto = () => { const f = G.fly, o = w(), d = Math.atan2(o.x - f.p.x, o.z - f.p.z) - f.h, a = Math.atan2(Math.sin(d), Math.cos(d)); return [Math.max(-1, Math.min(1, -a * 2)), f.p.y < alt ? .6 : 0]; }; return 1; };
    window.guard = () => { G.extra = () => { const g = G.goat, dx = g.pos.x - P.pos.x, dz = g.pos.z - P.pos.z, a = Math.atan2(dx, dz), w = q => Math.atan2(Math.sin(q), Math.cos(q)); G.input.fake = !P.locked && Math.hypot(dx, dz) < 3 && Math.abs(w(a - P.yaw)) > 1 && g.b.root.visible ? [-Math.sin(a - G.cam.yaw) * .4, Math.cos(a - G.cam.yaw) * .4] : [0, 0]; }; };
    window.sail = lazy => { let t = 0; const wrap = a => { a = (a + Math.PI) % (2 * Math.PI); return a < 0 ? a + Math.PI : a - Math.PI; }; G.extra = dt => { if (G.mode !== 'sail') { G.input.fake = null; return; } t += dt; const B = G.W.boat, Z = G.atsea; if (Z && G.toward && (lazy || Z.still || G.captain?.want > 1)) { t = 0; G.input.fake = null; return; } if (!Z) return; const g = Z.want ? Z.want.g.position : B.z < 320 ? { x: -139, z: 328 } : G.W.crab.world('berth'); G.input.fake = [Math.max(-1, Math.min(1, -wrap(Math.atan2(g.x - B.x, g.z - B.z) - B.h) * 3)), 0]; if (t > 7) { t = 0; if (!G.landing) B.hop(); } }; }; });
  let failed = 0; for (const { ch, name, js, want } of steps) { if (ch < from) continue; if (ch >= upto) break; const t = Date.now(); let v; try { v = await p.evaluate(`(async () => { const P = G.player, C = G.cam, W = G.W; ${js} })()`); } catch (e) { v = 'FAIL ' + e.message.slice(0, 300); } const g = await p.evaluate('G.time.toFixed(0) + "s ch" + G.chapter'); console.log(name.padEnd(18), g.padEnd(10), ((Date.now() - t) / 1000).toFixed(0) + 's real', v === undefined ? '' : JSON.stringify(v)); await p.evaluate('G.draw(.033)'); await p.screenshot({ path: `${out}play-${name.replace(/ /g, '_')}.jpg`, quality: 80, type: 'jpeg' }); if (String(v).startsWith('FAIL') || want && want !== +g.split('ch')[1]) { failed = 1; break; } }
  console.log(bad.length ? bad : 'no errors', failed ? 'STOPPED' : 'done'); await b.close(); s.close(); process.exit(failed || bad.length ? 1 : 0);
})();
