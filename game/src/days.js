// Who is where, and when. Nobody in Port Marjan has ever seen this written down.
// A day is a list of [hour they mean to be there, place]. They leave in time to arrive, more or less.
const P = Math.PI, H = P / 2, sq = 5.2;
// ---- houses: which door, who sleeps there
export const HOMES = {
  yunus: { d: 0, who: ['yunus'] }, safiya: { d: 1, who: ['safiya'] }, idris: { d: 2, who: ['idris', 'nawal'] }, khan: { d: 3, who: ['nasrin', 'nuri'] }, ghali: { d: 4, who: ['ghali', 'faraj'] }, halima: { d: 5, who: ['halima', 'anis', 'zuzu'] }, salim: { d: 6, who: ['shukri', 'salim'] }, layla: { d: 7, who: ['layla'] }, badr: { d: 8, who: ['badr'] }, sitti: { d: 9, who: ['sitti'] },
  yasin: { d: 10, who: ['yasin'] }, huda: { d: 11, who: ['huda', 'tariq', 'bulbul'] }, siraj: { d: 12, who: ['siraj'] }, hanan: { d: 13, who: ['hanan', 'karim'] }, sabir: { d: 14, d2: 15, who: ['sabir'] }, tower: { d: 16, who: ['masud', 'porter'] }, zaman: { d: 17, who: ['zaman'] }, rima: { d: 18, who: ['rima'] }, dunya: { d: 19, who: ['dunya', 'hadi'] }, samira: { d: 20, who: ['samira'] }, chess: { d: 21, who: ['zayd', 'zaki'] }, amina: { d: 22, who: ['amina'] }, daoud: { d: 23, who: ['daoud', 'jiddo', 'mimi', 'sami'] },
  mosque: { who: [] }, palace: { who: ['bahir', 'latif', 'jabir'] },
};
// from Sitti's step: along the wall, past the lantern and away over the causeway. Which way "forward" is when you come out in the morning
export const FORTH = 3.0;
export const HOME = {}; for (const h in HOMES) for (const n of HOMES[h].who) HOME[n] = h;
// ---- places. Each is a list of spots: x, z, which way you face, what you do there, how high the seat is
const row = (n, f) => Array.from({ length: n }, (_, i) => f(i, n > 1 ? i / (n - 1) : .5));
export const TELLER = [-10.44, -30.94];                                       // the corner of the tree's stone ring where the stories come from
const arc = (r, n, a, b) => row(n, (i, k) => { const t = (a + (b - a) * k) * P / 180, x = TELLER[0] + Math.sin(t) * r, z = TELLER[1] + Math.cos(t) * r; return [x, z, t + P, 'listen', 5.255]; });
export const CIRCLE = [...arc(2.25, 5, -22, 112), ...arc(3.25, 7, -26, 116), ...arc(4.25, 9, -24, 114), ...arc(5.25, 8, 6, 112), ...arc(6.25, 9, 8, 108)];
export const PLACES = {
  tea: [[-17.55, -35.1, H, 'sitTea', 5.64], [-17.55, -30.3, H, 'sitTea', 5.64], [-17.55, -34.25, H, 'sitTea', 5.64], [-17.55, -31.15, H, 'sitTea', 5.64], [-17.55, -33.4, H, 'sitTea', 5.64], [-17.55, -29.45, H, 'sitTea', 5.64], [-14.02, -36.36, -.97, 'stool', 5.55], [-15.36, -36.39, .93, 'stool', 5.55], [-14.95, -35.12, 2.84, 'stool', 5.55]],
  // Yunus's tables on the quay. In front of you is the tea, so you step on to the cushion from behind
  cups: [[-28.41, -5.73, -0.98, 'sitTea', 1.42, -.7, .22], [-29.23, -4.25, 3.11, 'sitTea', 1.42, -.7, .22], [-30.14, -5.33, 1.43, 'sitTea', 1.42, -.7, .22], [-26.73, -5.65, -3.07, 'sitTea', 1.42, -.7, .22], [-27.48, -7.26, 0.80, 'sitTea', 1.42, -.7, .22], [-26.16, -7.31, -0.73, 'sitTea', 1.42, -.7, .22], [-29.82, -7.31, 2.80, 'sitTea', 1.42, -.7, .22], [-30.14, -8.91, 0.73, 'sitTea', 1.42, -.7, .22], [-28.94, -8.97, -0.63, 'sitTea', 1.42, -.7, .22]],
  kettle: [[-11.2, -38.7, 0, 'stir']], teller: [[...TELLER, .785, 'sitEdge', 5.64]], ring: [[-10, -32.6, 1.9, 'sitEdge', 5.64], [-10.9, -30.5, .2, 'sitEdge', 5.64]],
  circle: CIRCLE,
  pool: [[.5, -28.85, P, 'wash'], [2, -28.85, P, 'wash'], [3.5, -28.85, P, 'wash'], [-1.2, -30.8, H, 'wash'], [-1.2, -33, H, 'wash'], [5.25, -31, -H, 'wash'], [5.25, -33, -H, 'wash']],
  bench: [[12, -26.98, P, 'sitEdge', 5.69], [11.2, -26.98, P, 'sitEdge', 5.69], [12.8, -26.98, P, 'sitEdge', 5.69]], bench2: [[20, -26.98, P, 'sitEdge', 5.69], [19.2, -26.98, P, 'sitEdge', 5.69], [20.8, -26.98, P, 'sitEdge', 5.69]],
  ybench: [[10.42, -67, -H, 'sitEdge', 7.21], [10.42, -66.3, -H, 'sitEdge', 7.21], [10.42, -67.7, -H, 'sitEdge', 7.21]],
  stall: [[-5.72, -55.95, H, 'sit', 5.98]], desk: [[22.6, -33.45, 0, 'teach']], school: [[21.4, -31.35, P, 'sit', 5.225], [22.6, -31.35, P, 'sit', 5.225], [23.8, -31.35, P, 'sit', 5.225], [21.95, -30.2, P, 'sit', 5.225], [23.2, -30.2, P, 'sit', 5.225]], tiny: [[25.4, -30, -2.45, 'squat', 5.41]],
  // where the paving stops. What happens after that is in trays.js
  dune: [[-33.4, -9.2, -H, 'idle'], [-33.0, -10.6, -H, 'idle'], [-32.2, -9.6, -H, 'idle'], [-31.8, -8.4, -H, 'idle'], [-31.2, -10.6, -H, 'idle']],
  step: [[7.7, -38.75, 0, 'folded'], [4.6, -38.75, .3, 'idle']],
  well: [[4.6, -68.55, P, 'draw'], [2.75, -70.2, H, 'draw'], [6.5, -70.2, -H, 'draw']], trough: [[3.7, -74.25, 0, 'scrub'], [5.3, -74.25, 0, 'scrub']], yard: [[2.2, -73.6, 1.2, 'idle'], [7.6, -72.6, -1.2, 'idle']],
  // the quay
  edge: [[-8.6, -.3, 0, 'sitEdge', 1.29], [-7.7, -.3, 0, 'sitEdge', 1.29], [13.4, -.3, 0, 'sitEdge', 1.29], [-26, -.3, 0, 'sitEdge', 1.29], [14.3, -.3, 0, 'sitEdge', 1.29], [-25.1, -.3, 0, 'sitEdge', 1.29]], far: [[-17.2, -1.0, .15, 'gaze']],
  fisher: [[25, -.15, 0, 'doze', 1.29]], fish: [[27.4, -.42, P, 'sell']], nets: [[27.2, -4.75, 0, 'sitMend', 1.21], [28.7, -4.75, -.2, 'sitMend', 1.21]], oven2: [[24.9, -9.7, -.5, 'knead']], wool: [[1.3, -10.75, .3, 'polish']],
  // the beach past the end of the quay: three on the rope, two with mallets (see yard.js), one with a plane, two with needles, one with a spoon
  yard: [[-47.78, -10.43, -2.19, 'haul'], [-47.07, -9.85, -2.19, 'haul'], [-46.36, -9.28, -2.19, 'haul']], yardH: [[-48.53, -15.41, -2.09, 'hammer'], [-47.78, -17.06, -2.09, 'hammer'], [-54.15, -16.1, 1.05, 'hammer']], yardP: [[-49.31, -8.02, -2.09, 'plane']], yardS: [[-55.3, -22.46, .88, 'sitMend'], [-54.17, -22.62, -.52, 'sitMend']], yardT: [[-56.5, -15.42, 2.62, 'stir']], yardV: [[-43.1, -11.2, -2.02, 'folded']],
  jetty: [[9.4, 9.4, P, 'hips']], porch: [[-54.4, 24.0, 1.25, 'knead']],
  // up the hill
  gate: [[5.8, -105.5, 0, 'stand']], gate2: [[5.8, -105.5, 0, 'sitEdge', 13.10 + .47]], book: [[1.85, -103.0, 0, 'readEdge', 12.60 + .47]], fisher2: [[23.9, -.75, 0, 'sitEdge', 1.2 + .47]], oven3: [[23.7, -9.2, .3, 'knead']], steps: [[1.4, -103.0, 0, 'write']], rail: [[-7, -89.05, 0, 'lean'], [-6, -89.05, 0, 'lean'], [7.6, -89.05, 0, 'lean'], [8.6, -89.05, 0, 'lean']], pavilion: [[23.45, -100.56, 0, 'sitEdge', 13.23], [25.40, -98.6, -P / 2, 'sitEdge', 13.23], [21.50, -98.6, P / 2, 'sitEdge', 13.23]],
  // work that Folk and Pocket know how to do; they only need to be got there
  tray: ['@', 'tea'], carpet: ['@', 'carpet', .2], spice: ['@', 'spice'], fruit: ['@', 'fruit'], lamps: ['@', 'lamps'], bread: ['@', 'bread'], scope: ['@', 'scope'], ledger: ['@', 'ledger', .1], clocks: ['@', 'clocks', H], weather: ['@', 'weather', -H], birds: ['@', 'birds', P], sweets: ['@', 'sweets', H], garden: ['@', 'noor', -.6],
  chessW: [[-.62, -66.9, H, 'chess', 6.72]], chessE: [[1.42, -66.9, -H, 'chess', 6.72]],
  chase: [[12, -4.6, P, 'idle']], chase2: [[11.7, -4.9, P, 'idle']], ball: [[9.2, -66, -2, 'idle']], ball2: [[7, -74, 0, 'idle']], porter: [[-6.4, -6.6, -H, 'carry']],
  // the Pocket's two balconies are reached through the houses behind them
  balconyS: ['@', 'samira', 0, 'samira'], balconyA: ['@', 'amina', P, 'amina'],
};
// ---- rounds: from one thing to the next and back to the first. x, z, facing, what, for how many seconds
export const ROUNDS = {
  serve: [[-11.0, -36.55, P, 'pour', 5], [-16.0, -34.4, -H, 'tray', 4], [-16.0, -30.4, -H, 'tray', 4], [-13.6, -34.9, -2.4, 'tray', 3], [-9.6, -34.4, 1.2, 'tray', 5]],
  pots: [[-31.4, -10.9, .75, 'tray', 6], [-28.15, -4.45, -2.2, 'pour', 5], [-25.65, -6.2, -1.9, 'pour', 5], [-31.4, -10.9, .75, 'tray', 5], [-28.35, -7.85, -1.85, 'tray', 4], [-30.55, -4.3, 2.2, 'pour', 5]],
  tealight: [[-11.0, -36.55, P, 'pour', 7], [-16.0, -33.2, -H, 'tray', 5], [-8.4, -35.4, -.5, 'tray', 5]],
  shop: [[-23.6, -6.4, P, 'think', 8], [-13.7, -6.6, P, 'point', 6], [14.1, -6.7, P, 'think', 6], [23.2, -8.0, P, 'hold', 7]],
  // the two of them do the market side by side, and agree about nothing in it. Then the sheikh, who only looks; and Daoud, who only counts
  stalls: [[-21.6, -6.4, P, 'think', 9], [-11.7, -6.6, P, 'point', 8], [3.8, -7.5, P, 'folded', 8], [13.1, -6.6, P, 'think', 8]], stalls2: [[-22.6, -6.4, P, 'point', 9], [-12.7, -6.6, P, 'folded', 8], [2.8, -7.5, P, 'think', 8], [12.1, -6.6, P, 'point', 8]],
  stalls3: [[-20.5, -6.7, P, 'folded', 9], [-10.6, -6.7, P, 'think', 9]], stalls4: [[11.0, -6.8, P, 'think', 7], [4.9, -7.3, P, 'hips', 7], [-14.7, -6.7, P, 'write', 8]],
  shop2: [[23.2, -8.0, P, 'hold', 6], [27.2, -5.1, 0, 'think', 5], [4.4, -7.7, P, 'show', 7], [-22.2, -6.5, P, 'point', 7]],
  water: [[4.6, -68.55, P, 'draw', 7], [-9.7, -36.2, P, 'pour', 5], [24.4, -32.2, -1, 'pour', 4], [4.6, -68.55, P, 'draw', 7], [21.2, -8.7, P, 'pour', 4], [-26.2, -8.6, -1.2, 'pour', 4]],
  deliver: [[21.2, -8.7, P, 'hold', 3], ['door', 6], ['door', 4], ['door', 2], ['door', 1], ['door', 0], [-15.2, -36.9, .6, 'hold', 4], ['door', 13], ['door', 10], ['door', 7]],
  visits: [['door', 5], ['door', 1], ['door', 22], ['door', 13]], seek: [[-5.4, -30, 0, 'far', 4], [4.6, -36.8, 1, 'far', 4], [-4.4, -8, 1.6, 'far', 5], [18, -5, -1.6, 'far', 4]],
  escape: [[-19, -34, 1.2, 'hop', 3], [-1.3, -35.4, .5, 'point', 5], [8.6, -35.8, 2.6, 'hop', 4], [22.4, -42, P, 'idle', 3], [22.4, -58, P, 'hop', 4], [20.4, -89.2, -2, 'point', 7], [6.4, -101.8, P, 'waveBig', 9]],
  yardM: [[-50.72, -10.22, -2.42, 'point', 8], [-47.3, -12.6, -2.1, 'think', 6], [-57.6, -14.6, 2.0, 'hips', 6], [-50.72, -10.22, -2.42, 'far', 7]],
  watch: [[-28, -4.2, 0, 'lantern', 5], [-6, -3.2, 0, 'lantern', 4], [20, -4.2, 0, 'lantern', 5], [-4.4, -27.4, P, 'lantern', 4], [14, -36.6, .4, 'lantern', 5], [-14.4, -27.4, 1, 'lantern', 5], [-5.4, -50, P, 'lantern', 4], [3.2, -65.8, P, 'lantern', 5]],
  tag: [[-4.2, -28.4, 0, 'hop', 1.2], [6.6, -28.2, 0, 'waveBig', 1.4], [7.2, -35.8, 0, 'hop', 1.0], [-3.8, -36, 0, 'waveBig', 1.4]], tag2: [[6.6, -28.2, 0, 'hop', 1.2], [7.2, -35.8, 0, 'waveBig', 1.4], [-3.8, -36, 0, 'hop', 1.0], [-4.2, -28.4, 0, 'waveBig', 1.4]],
  inspect: [[7.0, -89.6, 0, 'folded', 9], [17.9, -96, -1.2, 'hips', 6], [3, -90.4, P, 'think', 7], [-14, -95.6, 1.4, 'folded', 8], [-.6, -102.8, 0, 'write', 9]],
  tag3: [[6.9, -29.4, 0, 'gasp', 1.6], [-3.2, -29.2, 0, 'laugh', 2.4], [-3.2, -35.2, 0, 'gasp', 1.6], [6.6, -35.0, 0, 'laugh', 2.4]],
  // the lamplighter's walk is as long as the wick is: see Life.wick
};
// ---- and the days. `~` = whoever has been asked goes to the tree; whoever hasn't stays behind a lit window (or does what's after the stroke)
const day = s => s.split('|').map(e => { const [h, ...p] = e.trim().split(' '); return [+h, p.join(' ')]; });
export const DAYS = Object.fromEntries(Object.entries({
  yunus: '5.2 home|6.2 pots|11.75 pool|12.05 mosque|12.7 home|14.8 serve|18.25 mosque|18.8 serve|19.7 ~circle/tealight|22.4 bed',
  safiya: '6.1 queue|8.1 home|9.3 shop|11 cups|12.2 home|13.8 tea|15.2 yardS|16.9 far|18.45 home|19.6 ~circle|22 bed',
  idris: '5.2 fisher|12.2 home|14.5 fisher|18.2 home|19.7 ~circle|22.3 bed', nawal: '5.9 fish|8.1 school|11.4 fish|12.8 home|14.3 nets|15.4 yardT|17.1 edge|18.5 home|19.6 ~circle|21.8 bed',
  nuri: '7 carpet|12.05 mosque|12.9 home|14.4 carpet|18.25 mosque|18.45 home|19.7 ~circle|22.2 bed', nasrin: '6.2 queue|7.9 home|9 wool|12.05 mosque|14 trough|16.4 in:amina|18.2 home|19.7 ~circle|22.2 bed',
  ghali: '5.3 cups|8.0 yardM|11.4 tea|14.2 nets|15.3 yardM|17.4 edge|18.25 mosque|19 home|19.7 ~circle|22.4 bed', faraj: '5.7 queue|7.6 spice|12.05 mosque|12.8 home|14.1 spice|18.1 home|19.6 ~circle|22.4 bed',
  halima: '4.75 bread|11.8 home|13 bed|15 bread|18 home|19.6 ~circle|21.4 bed', anis: '4.9 oven2|6.6 deliver|9.6 yardP|12.05 mosque|12.8 home|14.6 oven2|15.9 yardH|17.4 edge|18.5 home|19.6 ~circle|22 bed', zuzu: '6.7 home|8.1 school|11.3 chase|12.9 home|14.2 chase|15.9 tag|18.6 home|19.6 ~circle|21 bed',
  salim: '6.3 fruit|12.05 mosque|12.9 home|14.2 fruit|18.2 home|19.7 ~circle|22 bed', shukri: '6 queue|7.5 home|8.4 kettle|12.4 home|13.4 bed|16.2 kettle|20.2 ~circle|22.4 bed',
  layla: '6.5 queue|7.9 lamps|12.5 home|14.6 lamps|18.7 wickL|19.8 ~circle|22.6 bed', badr: '5.8 cups|8.7 bed|14.6 home|15.6 tea|17.4 home|19.7 ~circle/scope|21.8 scope|24 scope',
  yasin: '4.6 mosque|6.2 step|8.3 stalls3|10.4 tea|11.7 mosque|13 home|15.8 step|18.1 mosque|19 home|19.7 ~circle|21.6 bed',
  huda: '6.3 home|7.4 visits|11 home|14 visits|16.3 seek|17.6 home|19.6 ~circle|22 bed', tariq: '7.2 sweets|12.5 home|14.4 sweets|18 home|19.6 ~circle|22 bed', bulbul: '7.2 stall|12.5 home|14.4 stall|15.2 escape|17.7 home|19.6 ~circle/bed|21.9 bed',
  siraj: '5.2 wickR|7.3 cups|9 bed|13.6 home|14.3 tea|15.5 yard|17.5 wickR|19.8 ~circle|22.2 home|24 home', hanan: '6.6 home|7.7 desk|11.4 home|14.2 tea|16 shop2|18.25 mosque|18.45 home|19.6 ~circle|22.2 bed', karim: '5.9 queue|7.85 home|8.2 school|11.3 chase2|12.8 home|14.2 chase2|15.9 tag2|18.6 home|19.6 ~circle|21 bed',
  sabir: '6 water|9.3 yard|10.9 water|12.05 mosque|12.8 home|14.6 water|15.4 yard|18.1 home|19.7 ~circle|22 bed',
  masud: '0 watch|4.3 knockup|5 loaf|7.85 cups|9.6 bed|13.3 home|15.8 tea|18.25 mosque|19 ~circle|22.1 watch', porter: '5.8 porter|8.6 tiny|9.7 yard|12.05 mosque|12.8 tea|14.6 porter|15.8 yard|18.25 mosque|19 bench|19.7 ~circle|21.4 bed',
  zaman: '6.4 queue|8.9 clocks|12.05 mosque|12.8 home|14.1 clocks|18.2 home|19.6 ~circle|22 bed', rima: '7.6 weather|12.7 home|13.8 weather|16.6 rail|20 ~circle|22 bed',
  dunya: '6.6 home|15.2 ring|17 home|19.4 teller|22 bed', hadi: '6.6 queue|9.1 birds|12.05 mosque|12.8 home|14.1 birds|19.4 circle|21.9 bed',
  samira: '6.6 home|8.3 stalls|12 home|14 balconyS|15.5 well|16.8 trough|18 home|19.6 ~circle|21.8 bed', amina: '6.6 home|8.3 stalls2|12.05 home|14.1 balconyA|15.55 well|16.6 home|19.6 ~circle|21.8 bed',
  zayd: '7.2 chessW|12.05 mosque|12.9 home|14.4 chessW|18.25 mosque|19 home|19.6 ~circle|22 bed', zaki: '7.3 chessE|12.05 mosque|12.9 home|14.4 chessE|18.25 mosque|19 home|19.6 ~circle|22 bed',
  daoud: '5.8 ledger|8.9 stalls4|11 ledger|12.05 mosque|12.8 home|14 ledger|18.6 home|19.6 ~circle|22 bed', mimi: '6.6 ball|8.1 school|11.4 home|13 ball|15.9 tag2|18.6 home|19.5 circle|21 bed', sami: '6.7 ball2|8.1 school|11.4 home|13 ball2|15.9 tag|18.6 home|19.5 circle|21 bed', jiddo: '6.4 ybench|10.2 bench|12.05 mosque|12.9 bench2|15.6 tea|18.25 mosque|19 circle|21.2 bed',
  noor: '6.2 garden|16.9 ybench|18.4 garden|19.6 ~circle|22 garden', sitti: '4.8 home|6.6 porch|8.5 cups|9.95 yardV|11.4 jetty|12.6 home|15.4 jetty|17.6 porch|19.4 circle|23.7 bed',
  latif: '7.6 inspect|11.6 home|15 inspect|17.6 pavilion|19 home|24 home', jabir: '0 gate', bahir: '0 home',
}).map(([n, s]) => [n, day(s)]));
// ---- every other day there's no ball and no tag, because of the wind, or the light, or the trays
export const DUNE = Object.fromEntries(Object.entries({
  zuzu: '6.7 home|8.1 school|11.3 chase|12.4 home|13.2 dune|18.45 home|19.6 ~circle|21 bed', karim: '5.9 queue|7.85 home|8.2 school|11.3 chase2|12.4 home|13.2 dune|18.45 home|19.6 ~circle|21 bed',
  mimi: '6.6 ball|8.1 school|11.4 home|13.2 dune|18.45 home|19.5 circle|21 bed', sami: '6.7 ball2|8.1 school|11.4 home|13.2 dune|18.45 home|19.5 circle|21 bed',
}).map(([n, s]) => [n, day(s)]));
export const DUNEFREE = { bahir: day('5.6 home|7.6 fisher2|9.4 oven3|12.05 mosque|12.95 in:*|15.0 dune|18.9 circle|22.6 bed') };
// ---- and once somebody has knocked: he can't stop. A different door every day, whatever is on the table, and always last at tag
export const FREE = Object.fromEntries(Object.entries({
  bahir: '5.6 home|7.6 fisher2|9.4 oven3|12.05 mosque|12.95 in:*|15.3 tea|16.3 tag3|18.25 mosque|19.0 circle|22.6 bed', latif: '6.6 book|12.05 mosque|13 bench2|15.6 tea|18.25 mosque|19.1 circle|22.6 home', jabir: '6.2 gate2|12.05 mosque|12.9 gate2|19.4 circle|22.3 home',
}).map(([n, s]) => [n, day(s)]));
export const VISITS = ['yunus', 'sitti', 'chess', 'safiya', 'idris', 'layla', 'huda', 'yasin', 'samira'];                    // who has him to lunch. They don't know either
// ---- where the chairs have got to. x, z, which way, and somewhere to look for the ground from
export const STRAYS = [[23.9, -.75, 0, 3], [10.9, 8.9, .3, 3], [24.0, -9.9, -.4, 3], [-29.4, -12.0, .2, 3], [-12.5, -37.7, .5, 7.6], [-23.2, -31.3, 1.4, 7.6], [14.3, -27.0, P, 7.6], [.4, -65.6, P, 9.5], [6.9, -68.4, -2.2, 9.5], [-4.4, -61.0, 1.5, 9.5], [5.8, -105.5, 0, 15.4], [1.85, -103.0, 0, 15.4], [-8.4, -89.6, 0, 15.4], [-54.0, 25.3, 1.0, 3]];
// ---- who thinks of bringing a light
export const LAMPED = ['masud', 'sitti', 'ghali', 'halima', 'daoud', 'yasin', 'layla', 'amina', 'porter', 'badr', 'yunus', 'huda', 'idris', 'safiya', 'dunya', 'noor', 'siraj', 'shukri', 'latif'];
// ---- how fast each of them goes, and how far they lean on the way
export const PACE = { jiddo: .62, bulbul: .95, tariq: .97, dunya: .7, noor: .85, sitti: 1.15, yasin: .95, ghali: .95, latif: 1.0, shukri: 1.0, bahir: .9, jabir: 1.35, porter: 1.15, sabir: 1.2, siraj: 1.35, safiya: 1.05, zayd: .85, zaki: .85, nasrin: 1.0, zuzu: 2.0, karim: 2.0, mimi: 2.0, sami: 1.9, anis: 1.75, nawal: 1.6, huda: 1.5, masud: 1.05, rima: 1.3, layla: 1.25 };
