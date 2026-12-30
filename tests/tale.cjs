// A whole voyage of the season, played with the stick and the button from its first picture to the morning after.
// node tests/tale.cjs 4            episode four, everything       node tests/tale.cjs 4 3 5     only its parts 3 to 5 (so that three of these can run side by side)
// PHONE=1 an upright window   RUN=1 somebody in a hurry, who doesn't stop to listen   SOUND=1 every noise made, though not heard   FILM=3 a picture every three seconds, with what's being said under it, into $OUT/tale-4-3.jpg
// SIZE=1600x900 SNAP='Oh|Four' one big picture the moment somebody says that, into $OUT/snap-4-0.jpg, snap-4-1.jpg and so on
// It says how long every part took, how long the longest stretch was in which she couldn't move, and where the robot got stuck, if it did.
// A step file (tale4.js) gives back [[name, async () => …], …]; what it's handed is T, below.
const { chromium } = require('playwright'), { serve, args } = require('./shot.cjs'), fs = require('fs'), path = require('path'); const [, , n = 4, from = 0, to = 99] = process.argv, out = process.env.OUT || require('os').tmpdir();
(async () => {
  const [s, port] = await serve(), b = await chromium.launch({ args }), phone = !!process.env.PHONE, film = +(process.env.FILM || 0), big = (process.env.SIZE || '').split('x').map(Number), size = big[1] ? { width: big[0], height: big[1] } : phone ? { width: 390, height: 844 } : { width: 640, height: 360 }, p = await b.newPage({ viewport: size }), bad = [];
  p.on('pageerror', e => bad.push('ERR ' + (e.stack || e.message).slice(0, 700))); p.on('console', m => { const t = m.text(); if (t.startsWith('#')) console.log(t.slice(2)); else if (m.type() === 'error') bad.push('LOG ' + t.slice(0, 500)); }); p.on('response', r => r.status() > 399 && bad.push(r.status() + ' ' + r.url()));
  await p.addInitScript(v => localStorage.setItem('goat-map-2', v), JSON.stringify({ lamps: n - 1, home: 1, bird: { said: {} }, town: { woke: 1, day: 3, h: 17 } }));
  await p.goto(`http://localhost:${port}/game/index.html?manual&ch=${+n + 7}&nochase&part=${from}${process.env.Q || ''}`); await p.waitForFunction('window.done', null, { timeout: 60000 });
  const steps = fs.readFileSync(path.join(__dirname, `tale${n}.js`), 'utf8');
  const r = await p.evaluate(async ([steps, from, to, film, w, h, Q]) => {
    const G = window.G, P = G.player, I = G.input, pause = ms => new Promise(r => setTimeout(r, ms)), say = (...a) => console.log('#', ...a), sub = () => G.stage.sub?.textContent || '', strip = [], stuck = [], snap = Q.snap ? Q.snap.split('|') : [], snaps = []; if (Q.sound) { G.sound.muted = true; G.sound.start(); } let acc = 0, tight = 0, worst = 0, where = '', steps_ = 0;
    const pic = async () => { G.draw(film); const c = document.createElement('canvas'), k = film ? (w > h ? .5 : .42) : 1; c.width = w * k; c.height = h * k + 26; const x = c.getContext('2d'); x.fillStyle = '#111'; x.fillRect(0, 0, c.width, c.height); x.drawImage(G.r.domElement, 0, 0, w * k, h * k); x.font = '11px sans-serif'; x.fillStyle = '#fff'; const t = G.time.toFixed(0) + ' ' + (G.stage.pt ? '[' + G.stage.pt + '] ' : '') + sub(); x.fillText(t.slice(0, 54), 4, h * k + 11); x.fillText(t.slice(54, 110), 4, h * k + 23); strip.push(c); };
    // one step. She can't move: somebody else has the picture, or her
    const step = async () => { G.step(1 / 30); steps_++; for (let i = 0; i < 6; i++) await null; const no = P.locked || P.frozen || G.cam.shot; tight = no ? tight + 1 / 30 : 0; if (tight > worst) { worst = tight; where = sub(); } if (film && (acc += 1 / 30) >= film) { acc = 0; await pic(); } if (snap.length) { const t = sub(), i = snap.findIndex(q => q && t.includes(q)); if (i >= 0) { const q = snap[i]; snap[i] = ''; for (let k = 0; k < 24; k++) G.step(1 / 30); G.draw(.016); snaps.push([i, G.r.domElement.toDataURL('image/jpeg', .93)]); } } if (steps_ % 30 === 0) await pause(0); };
    const go = async (secs, f) => { for (let i = 0; i < secs * 30; i++) { if (f && f(i)) return true; await step(); } return false; };
    const stick = (x, y) => { I.fake = [x, y]; }, push = a => stick(-Math.sin(a), Math.cos(a));
    const press = async (label, secs = 60, hold = 0) => { if (!await go(secs, () => G.stage.pt === label)) { stuck.push(`no “${label}” (there's “${G.stage.pt || ''}”), after “${sub()}”`); return false; } await go(.35); I.act = true; if (hold) { I.hold = 1; await go(hold); I.hold = 0; } await go(.1); return true; };
    // loading something big takes real time, and no game time
    const ready = async f => { for (let i = 0; i < 3000 && !f(); i++) { await step(); await pause(8); } };
    const T = { G, P, I, go, stick, push, press, ready, say, sub, stuck, pause, step, Q };
    const run = await (new Function('T', 'return (async () => {' + steps + '})()'))(T); const list = [];
    for (let k = from; k < Math.min(to + 1, run.length); k++) { const [name, f] = run[k]; const t0 = G.time, s0 = stuck.length; worst = tight = 0; await f(); stick(0, 0); list.push([k, name, G.time - t0]); say(String(k).padStart(2), name.padEnd(12), (G.time - t0).toFixed(0).padStart(4) + ' s', '  longest without her feet ' + worst.toFixed(1) + ' s' + (worst > 12 ? ' (…“' + where + '”)' : ''), stuck.slice(s0).map(q => '\n#      STUCK ' + q).join('')); }
    let url = ''; if (film) { const cols = w > h ? 8 : 12, cw = strip[0].width, ch = strip[0].height, c = document.createElement('canvas'); c.width = cw * cols; c.height = ch * Math.ceil(strip.length / cols); const x = c.getContext('2d'); strip.forEach((q, i) => x.drawImage(q, (i % cols) * cw, (i / cols | 0) * ch)); url = c.toDataURL('image/jpeg', .85); }
    return { stuck, snaps, url, secs: list.reduce((a, q) => a + q[2], 0) };
  }, [steps, +from, +to, film, size.width, size.height, { run: !!process.env.RUN, sound: !!process.env.SOUND, snap: process.env.SNAP || '' }]).catch(e => (bad.push('RUN ' + (e.stack || e).slice(0, 900)), { stuck: [], url: '', secs: 0 }));
  for (const [i, u] of r.snaps || []) fs.writeFileSync(path.join(out, `snap-${n}-${i}.jpg`), Buffer.from(u.split(',')[1], 'base64'));
  if (r.url) { const f = path.join(out, `tale-${n}-${from}${phone ? 'p' : ''}.jpg`); fs.writeFileSync(f, Buffer.from(r.url.split(',')[1], 'base64')); console.log(f); }
  await b.close(); s.close(); bad.push(...r.stuck); console.log(r.secs.toFixed(0) + ' s,', bad.length ? bad.length + ' faults' : 'no faults'); for (const t of bad) console.log(t); process.exitCode = bad.length ? 1 : 0;
})();
