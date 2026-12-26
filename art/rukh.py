"""The Rukh: a mother as wide as a street. Her chick, who is afraid of the dark. Their nest, on top of the sea arch.

The birds are built in pieces, each modelled round its own joint; the game moves them. They face south (-y).
"""
from kit import *

INDIGO, DEEP, SEA, FOAM_, CREAM, GOLD, DARK = C('#24468a'), C('#172c5e'), C('#2f93a0'), C('#93cfc8'), C('#f3e3bf'), C('#eeb13c'), C('#2a2036')

def feather(o, p, d, L, w, cols, sq=.13, curl=0., n=7, lift=0.):
    """One feather: a flattened spindle from p along d. cols = colours from quill to tip."""
    p, d = np.array(p, float), np.array(d, float); d /= np.linalg.norm(d); u = np.linspace(0, 1, n); path = [p + d * L * t + np.array([0, 0, lift * math.sin(math.pi * t) - curl * t * t]) for t in u]
    rad = [w * (.35 + .65 * math.sin(math.pi * min(1, .12 + t * .62))) * (1 if t < .86 else math.sqrt(max(0, 1 - ((t - .86) / .14) ** 2) + .02)) for t in u]
    m = len(cols) - 1; cc = np.array([mix(cols[min(m - 1, int(t * m))], cols[min(m, int(t * m) + 1)], t * m - min(m - 1, int(t * m))) for t in u]); o.tube(path, rad, cc, 6, squash=sq, var=.05, blotch=.03)

def rukh():
    out = {}; seed(41)
    def ob(n, x=0, y=0, z=0): o = Geo(n); out[n] = (o, (x, y, z)); return o
    # ---- the body: a barrel of feathers, dark above, cream below, scalloped like roof tiles
    o = ob('body'); prof = lambda t: 1.95 * math.sin(math.pi * min(1, max(0, .10 + t * .80))) ** .72 * (1 - .28 * smooth(.62, 1, t))
    def f(u, v): t = u; a = v * TAU; r = prof(t); y = -3.1 + 6.0 * t; return np.array([r * math.sin(a) * .95, y, -.05 + .55 * smooth(.35, 0, t) + r * math.cos(a) * (.92 if math.cos(a) > 0 else 1.0)])
    def cf(u, v):
        a = v * TAU; up = math.cos(a); row = u * 15; k = row - math.floor(row); w = v * 22 + .5 * (math.floor(row) % 2); sc = abs((w % 1) - .5) * 2; edge = float(smooth(.52, .8, k + .42 * sc * sc)); back = mix(INDIGO, SEA, float(smooth(-.1, .7, math.sin(row * .9)) * .55 + .15)); back = mix(back, FOAM_, edge * .55); belly = mix(CREAM, C('#d9b98a'), edge * .8); return mix(belly, back, float(smooth(-.28, .10, up)))
    o.grid(f, 60, 66, cf, var=0, blotch=.03)
    for e, t in ((0, .001), (1, .999)): q = np.array([f(t, v) for v in np.arange(24) / 24]); o.add(np.r_[q, [q.mean(0) + [0, -.25 if e == 0 else .25, 0]]], [(i, (i + 1) % 24, 24) if e else ((i + 1) % 24, i, 24) for i in range(24)], CREAM if e == 0 else INDIGO)
    for i in range(46):                                                            # a ruff where the neck goes in, and soft trousers of down underneath
        a = i / 46 * TAU; r = 1.35 + .12 * (i % 2); x, z = r * math.sin(a), .62 + r * math.cos(a) * .95; up = math.cos(a); feather(o, (x * .72, -2.75, z * .8 + .1), (math.sin(a) * .85, 1.0, up * .75), 1.35 + .3 * (i % 3), .30, [SEA, INDIGO, FOAM_] if up > -.15 else [CREAM, CREAM, GOLD], .2)
    # ---- neck and head
    o = ob('head', 0, -2.45, .95); N = [(0, .35, -.25), (0, -.45, .22), (0, -1.0, .95), (0, -1.35, 1.75), (0, -1.55, 2.3)]
    o.tube(N, [1.28, 1.16, .98, .86, .80], np.array([INDIGO, mix(INDIGO, SEA, .4), SEA, mix(SEA, INDIGO, .3), INDIGO]), 22, var=0)
    for row in range(9):                                                             # a cream bib in front, sea-green shawl behind, laid like tiles from the bottom up
        t = .93 - row * .105; q = t * 4; k = min(3, int(q)); c = np.array(N[k]) + (np.array(N[k + 1]) - np.array(N[k])) * (q - k); rr = np.interp(q, range(5), [1.28, 1.16, .98, .86, .80]) * .93; m = 17
        for i in range(m): a = (i + .5 * (row % 2)) / m * TAU; fr = -math.sin(a); feather(o, c + [rr * math.cos(a), rr * .85 * math.sin(a), rr * .42 * math.sin(a) + .1], (math.cos(a) * .42, .22 + .30 * math.sin(a), -.9), .74 + .02 * row, .30, [CREAM, CREAM, C('#e2c491')] if fr > .30 else [SEA, FOAM_, SEA] if fr > .05 else [mix(SEA, INDIGO, .3), INDIGO, FOAM_], .16, n=5)
    V_, F_ = ico(4); hc = np.array([0, -1.75, 2.72]); hr = np.array([1.06, 1.16, .98]); p = V_ * hr * (1 + .05 * smooth(.2, 1, -V_[:, 1:2])); face = smooth(.42, .62, -V_[:, 1] * .86 + .30 * V_[:, 2] * -1 - .36 * np.abs(V_[:, 0]) * 0 + .18 * np.abs(V_[:, 0]) - .30 * smooth(.35, .75, V_[:, 2]))[:, None]; band = smooth(.30, .44, -V_[:, 1] * .86 - .30 * V_[:, 2] + .18 * np.abs(V_[:, 0]) - .30 * smooth(.35, .75, V_[:, 2]))[:, None]
    cc = mix(np.repeat(INDIGO[None], len(V_), 0), SEA, .35 * smooth(-.2, .6, V_[:, 2:3])); cc = mix(cc, GOLD, band); cc = mix(cc, CREAM, face); o.add(p + hc, F_, cc, var=0, blotch=.02)
    BK = [(0, -2.70, 2.72), (0, -3.15, 2.74), (0, -3.62, 2.55), (0, -3.90, 2.15), (0, -3.92, 1.80)]; o.tube(BK, [.44, .42, .31, .16, .02], np.array([GOLD, C('#f3bd4c'), GOLD, C('#c98a35'), DARK]), 14, var=0, squash=.95)
    for s in (-1, 1):
        o.blob((s * .19, -3.12, 2.95), (.045, .10, .05), DARK, 1, 0)
        o.tube([(s * .30, -2.86, 3.36), (s * .62, -2.66, 3.47), (s * .98, -2.22, 3.28)], [.05, .10, .03], DEEP, 6)                           # brows: she looks severe. She is mostly tired
    for i in range(7): a = (i - 3) * .24; feather(o, (math.sin(a) * .45, -1.55, 3.45), (math.sin(a) * 1.0, 1.0, 1.05 - abs(a) * .5), 2.3 - abs(i - 3) * .28, .19, [INDIGO, SEA, INDIGO, GOLD, GOLD], .3, curl=-.35, n=10)
    o = ob('jaw', 0, -5.10, 3.33); o.tube([(0, .2, 0), (0, -.42, -.03), (0, -.86, -.10)], [.36, .28, .04], np.array([C('#d99a35'), C('#d99a35'), C('#c98a35')]), 12, squash=.62); o.tube([(0, .1, .06), (0, -.62, .06)], [.17, .05], C('#c0504a'), 8, squash=.4)
    for s, n in ((1, 'L'), (-1, 'R')):
        ex, ey, ez = s * .60, -5.02, 3.86; o = ob('lid' + n, ex, ey, ez)                    # half a ball: turned back it is an open eye
        o.lathe([(.445 * math.sin(q), .445 * math.cos(q)) for q in np.linspace(1.57, .01, 7)], np.array([DEEP] + [INDIGO] * 6), 18, var=0)
    # ---- wings, three to a side: arm, forearm, hand
    for s, S_ in ((1, 'L'), (-1, 'R')):
        def seg(n, at, L, back, fl, last=False):
            o = ob(n + S_, *at); arm = [(s * L * t, -.12 * math.sin(math.pi * t), .10 * math.sin(math.pi * t)) for t in np.linspace(-.06, 1.03, 7)]; o.tube(arm, [.52, .56, .52, .47, .42, .37, .30] if not last else [.36, .34, .30, .26, .20, .14, .05], np.array([INDIGO, SEA, INDIGO, SEA, INDIGO, SEA, INDIGO]), 10, squash=.62)
            for row, (z, ln, w, cols, m, u0) in enumerate(((-.02, back, .36, [CREAM, FOAM_, INDIGO, DEEP, INDIGO], fl, 0), (.10, back * .62, .33, [INDIGO, INDIGO, SEA, FOAM_], fl + 1, .25), (.22, back * .34, .28, [SEA, INDIGO, GOLD if n == 'arm' else FOAM_], fl + 2, 0))):
                for i in range(m):
                    t = (i + .5 + u0 * .5) / m; x = s * L * (t * 1.05 - .03)
                    if last: a = lerp_(1.45, .16, t ** 1.15); ll = ln * (1 + .62 * math.sin(math.pi * min(1, t * .72))); d = (s * math.cos(a), math.sin(a), -.02 * i); q = [*cols[:-1], GOLD, GOLD] if row == 0 else cols
                    else: a = 1.52 - .10 * t; ll = ln * (1 + .05 * math.sin(i * 2.3)); d = (s * math.cos(a), math.sin(a), 0); q = cols
                    feather(o, (x, .05, z - .012 * i), d, ll, w * (1.12 if last and row == 0 else 1), q, .12, curl=.10 * ll * .12, n=8)
        seg('arm', (s * 1.15, -1.55, .95), 4.4, 3.7, 9); seg('fore', (s * 5.55, -1.55, .95), 4.5, 3.6, 9); seg('hand', (s * 10.05, -1.55, .95), 2.9, 3.0, 8, True)
    # ---- tail, legs
    o = ob('tail', 0, 2.6, .10)
    for row, (z, ln, w, m, cols) in enumerate(((0, 4.7, .50, 7, [INDIGO, INDIGO, SEA, DEEP, GOLD, INDIGO]), (.14, 2.6, .46, 6, [SEA, INDIGO, FOAM_]), (-.12, 2.0, .5, 5, [CREAM, CREAM, C('#d9b98a')]))):
        for i in range(m): a = (i / (m - 1) - .5) * 1.05; feather(o, (math.sin(a) * .4, -.2, z - abs(a) * .1), (math.sin(a), math.cos(a), -.05), ln * (1 - .10 * abs(a)), w, cols, .13, n=10)
    for s, S_ in ((1, 'L'), (-1, 'R')):
        o = ob('leg' + S_, s * .82, .55, -1.25); o.blob((0, 0, -.25), (.66, .78, .85), CREAM, 3, .06, top=C('#e8d2a4'))
        for i in range(22): a = i / 22 * TAU; feather(o, (.45 * math.cos(a), .5 * math.sin(a), -.55), (math.cos(a) * .25, math.sin(a) * .25, -1), .85, .20, [CREAM, CREAM, C('#d9b98a')], .3, n=5)
        o.tube([(0, 0, -.8), (0, .12, -1.5), (0, -.02, -2.1)], [.24, .19, .22], GOLD, 10)
        for a in (-.55, 0, .55, math.pi): q = np.array([math.sin(a), -math.cos(a), 0]); k = 1.15 if abs(a) < 2 else .7; o.tube([(0, -.02, -2.12), q * .45 * k + [0, 0, -2.14], q * .95 * k + [0, 0, -2.26], q * 1.15 * k + [0, 0, -2.34]], [.21, .18, .15, .11], GOLD, 8); o.tube([q * 1.08 * k + [0, 0, -2.28], q * 1.42 * k + [0, 0, -2.32], q * 1.58 * k + [0, 0, -2.50]], [.13, .085, .01], DARK, 7)
    return out
def lerp_(a, b, t): return a + (b - a) * t

def chick():
    out = {}; seed(17); DOWN, PALE = C('#86a5c4'), C('#eef0ec')
    def ob(n, x=0, y=0, z=0): o = Geo(n); out[n] = (o, (x, y, z)); return o
    o = ob('chick'); V_, F_ = ico(4); r = np.array([1.36, 1.28, 1.40]) * (1 + .10 * smooth(.1, -.7, V_[:, 2:3])); m = smooth(.38, .62, -V_[:, 1] - .20 * np.abs(V_[:, 0]) ** 2 - .10 * V_[:, 2])[:, None]; cc = mix(np.repeat(DOWN[None], len(V_), 0) * (1 + .06 * noise3(V_, 3, 1)[:, None]), PALE, m); o.add(V_ * r + [0, 0, 1.36], F_, cc, var=0)
    for row in range(10):                                                          # soft down, laid like tiles, parted round the face
        e = 1.22 - row * .245; m = max(5, int(19 * math.cos(e)))
        for i in range(m):
            a = (i + .5 * (row % 2)) / m * TAU + R(-.06, .06); d = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)])
            if -d[1] > .50 - .30 * max(0, -d[2]) and d[2] > -.80 or -d[1] > .36 and d[2] > .3 and abs(d[0]) < .62: continue
            edge = -d[1] > .25; feather(o, d * [1.30, 1.22, 1.33] + [0, 0, 1.36], d * [.55, .55, .3] + [0, 0, -.62], R(.50, .62), .21, [DOWN, mix(DOWN, PALE, .35), mix(DOWN, PALE, .8 if edge else .5)], .42, curl=-.06, n=5)
    for i in range(5): a = (i - 2) * .32; feather(o, (math.sin(a) * .12, .05, 2.70), (math.sin(a) * .9, .35, 1), .62 - abs(i - 2) * .09, .075, [DOWN, INDIGO, GOLD], .4, curl=-.08, n=6)
    o.tube([(0, -1.16, 1.62), (0, -1.42, 1.62), (0, -1.68, 1.50), (0, -1.74, 1.38)], [.24, .22, .10, .01], np.array([GOLD, C('#f3bd4c'), GOLD, C('#c98a35')]), 10, squash=.85)
    for s in (-1, 1):
        for a in (-.5, 0, .5): o.tube([(s * .52, -.75, .10), (s * .52 + math.sin(a) * .35, -.95 - math.cos(a) * .30, .09), (s * .52 + math.sin(a) * .55, -.95 - math.cos(a) * .52, .05)], [.11, .10, .03], GOLD, 7)
    o = ob('cjaw', 0, -1.16, 1.46); o.tube([(0, 0, 0), (0, -.28, -.02), (0, -.44, -.03)], [.19, .13, .02], C('#d99a35'), 9, squash=.6)
    for s, n in ((1, 'L'), (-1, 'R')):
        o = ob('clid' + n, s * .50, -1.00, 1.92); o.lathe([(.335 * math.sin(q), .335 * math.cos(q)) for q in np.linspace(1.57, .01, 7)], np.array([INDIGO, INDIGO, INDIGO] + [mix(DOWN, PALE, .22)] * 4), 20, var=0, blotch=0)
        o = ob('cwing' + n, s * 1.18, .10, 1.62)
        for i in range(7): t = i / 6; feather(o, (s * .02 * i, .12 * (t - .5) * 2, .05), (s * (.95 - .5 * t), .55 * t, -.75), .95 - .22 * abs(t - .4), .16, [PALE, DOWN, INDIGO], .35, n=6)
    return out

def cage(g, x, y, z, s=2.6):
    B = mix(GOLD, DARK, .25); g.lathe([(.05 * s, 0), (.12 * s, .03 * s), (.13 * s, .07 * s)], B, 8, (x, y, z)); g.lathe([(.105 * s, .07 * s), (.135 * s, .15 * s), (.105 * s, .24 * s)], C('#41547c'), 8, (x, y, z), var=0, blotch=0); g.lathe([(.135 * s, .235 * s), (.07 * s, .31 * s), (.02 * s, .34 * s), (.025 * s, .37 * s)], B, 8, (x, y, z))
    for i in range(4): a = i * TAU / 4 + .4; g.tube([(x + .125 * s * math.cos(a), y + .125 * s * math.sin(a), z + .05 * s), (x + .15 * s * math.cos(a), y + .15 * s * math.sin(a), z + .15 * s), (x + .125 * s * math.cos(a), y + .125 * s * math.sin(a), z + .25 * s)], .012 * s, B, 5)

def nest():
    """Everything the sea has mislaid in a hundred years, woven into a bowl."""
    g = Geo('nest'); seed(23); W1, W2, W3_ = C('#8a6a4c'), C('#6d5140'), C('#a88c68'); RF, RR, HR = 6.3, 8.9, 1.75
    h = lambda r: HR * float(smooth(RF - .4, RR - .2, r)) - .12 * (1 - min(1, r / RF)) if r < RR else HR - .10 * (r - RR)
    # underneath: a fat dark cone of sticks, sitting on the arch like a hat
    g.lathe([(4.2, -4.6), (7.0, -3.6), (9.2, -1.9), (10.2, .2), (10.1, 1.35), (9.6, HR)], np.array([W2 * .7, W2 * .8, W2, W1, W1, W3_]), 44, wob=.35)
    g.lathe([(9.7, HR - .05), (RR, HR), (8.0, h(8.0)), (7.3, h(7.3)), (RF, .02), (3.5, -.07), (.02, -.12)], np.array([W3_, W3_, W1, C('#b79b6c'), C('#cbb080'), C('#d8c08e'), C('#dcc696')]), 44, wob=.07)
    for i in range(330):
        a0 = R(0, TAU); t = R(); z = -3.9 + 6.0 * t; r = 5.6 + 4.75 * float(smooth(-4.6, .4, z)) + R(-.25, .35) if z < 1.2 else R(8.5, 10.3); L = R(.35, .9) * (1 if i % 4 else 1.6); dz = R(-.7, .7); rr = R(.055, .13) * (1.5 if i % 11 == 0 else 1); col = mix(pick([W1, W2, W3_, C('#9c8a78')]), C('#7a5a48'), R(0, .5)); zz = max(z, HR + .02) if z >= 1.2 else z
        g.tube([(r_ * math.cos(a0 + L * (q - .5)), r_ * math.sin(a0 + L * (q - .5)), zz + dz * (q - .5) * (1 if z < 1.2 else .3) + .05 * math.sin(q * 9 + i)) for q in np.linspace(0, 1, 6) for r_ in [r + .25 * math.cos(q * 5 + i)]], [rr * .7, rr, rr, rr, rr * .8, rr * .4], col, 5)
    for i in range(64): a = i / 64 * TAU + R(-.04, .04); r = R(9.75, 10.2); g.tube([(r * math.cos(a), r * math.sin(a), HR - .5), ((r + .35) * math.cos(a + .05), (r + .35) * math.sin(a + .05), HR + R(.5, 1.25)), ((r + R(.4, 1.0)) * math.cos(a + .1), (r + .7) * math.sin(a + .1), HR + R(1.2, 2.0))], [.09, .06, .015], pick([W1, W2, W3_]), 5)
    for i in range(520):                                                           # straw, going round and round the way she turned when she trod it
        a, r = R(0, TAU), 8.3 * math.sqrt(R(.01, 1)); L = R(.5, 1.5); d = a + math.pi / 2 + R(-.55, .55); q = [(r * math.cos(a) + L * k * math.cos(d), r * math.sin(a) + L * k * math.sin(d)) for k in (-.5, 0, .5)]; g.tube([(x, y, h(math.hypot(x, y)) + .035 + (.03 if k == 1 else 0)) for k, (x, y) in enumerate(q)], [.022, .035, .012], pick([C('#e6cf98'), C('#d3b478'), C('#b8955c'), C('#f0dfb0'), C('#c2a46c')]), 4, cap=False)
    for i in range(46): a, r = R(0, TAU), 6.6 * math.sqrt(R()); d = R(0, TAU); feather(g, (r * math.cos(a), r * math.sin(a), h(r) + .05), (math.cos(d), math.sin(d), .04), R(.9, 2.1), R(.12, .20), pick([[INDIGO, SEA, GOLD], [CREAM, CREAM, W3_], [SEA, INDIGO, FOAM_], [CREAM, PALEW, CREAM]]), .07, n=7)
    pol = lambda r, a, dz=0: (r * math.cos(a), r * math.sin(a), h(r) + dz)
    # ---- mislaid things
    with g.at(*pol(7.6, 1.55, -.3), rz=.25, ry=.16, rx=-.10):                          # a mast that still has half its sail
        g.tube([(0, 0, -.6), (0, 0, 6.4)], [.20, .11], WOOD, 9); g.tube([(-2.3, 0, 4.3), (2.4, 0, 5.4)], [.06, .09], WOOD, 7); g.blob((0, 0, 6.45), .15, SAFF, 1)
        g.grid(lambda u, v: [-2.0 + 4.2 * u, .35 * math.sin(math.pi * v) * math.sin(math.pi * u) + .02, 4.38 + 1.02 * u - v * (2.9 - .9 * abs(math.sin(u * 9)) * v)], 20, 12, lambda u, v: mix(C('#e8d6b2'), MADDER, 1 if int(u * 6.99) % 2 else 0), both=True, sway=lambda u, v: .35 * v)
    with g.at(*pol(6.3, 5.55, .10), rz=.8, rx=math.pi + .10):                                  # somebody's boat, wrong way up: it makes a good step
        from boats import hull
        hull(g, 4.4, 2.0, .8, C('#4f8f9c'), C('#a87a4e'), C('#e6d3a8'), .5, .3, n=18, m=8, fat=.5, stripe=C('#c9543f'))
    with g.at(*pol(6.9, 2.45, .55), rz=2.45 - math.pi / 2, rx=-.5):                                 # a wheel with no ship
        g.tube([(.85 * math.cos(q), 0, .85 * math.sin(q)) for q in np.linspace(0, TAU, 25)], .09, WOOD, 7)
        for i in range(8): q = i * TAU / 8; g.tube([(0, 0, 0), (1.18 * math.cos(q), 0, 1.18 * math.sin(q))], [.05, .045], C('#a2714a'), 6)
        g.blob((0, 0, 0), .17, SAFF, 2, 0)
    with g.at(*pol(5.4, 3.75), rz=.5): crate(g, 0, 0, 0, .95, PALEW, .2, C('#e8892f')); crate(g, .95, .4, 0, .75, C('#a87a4e'), 1.0)
    with g.at(*pol(4.6, 1.05), rz=2.4): g.lathe([(.42, 0), (.52, .3), (.55, .62), (.52, .95), (.42, 1.22), (.36, 1.22)], np.array([W1, C('#a2714a'), C('#b07f52'), C('#a2714a'), W1, W2]), 14); g.lathe([(.55, .28), (.56, .36)], DARK, 14); g.lathe([(.55, .88), (.56, .96)], DARK, 14)
    with g.at(*pol(8.4, 4.75, .15), rz=.3, rx=.9): g.tube([(0, 0, 0), (0, 0, 2.2)], .11, C('#4a5566'), 8); g.tube([(1.0 * math.sin(q), 0, .75 - .75 * math.cos(q)) for q in np.linspace(-1.35, 1.35, 13)], [.02] + [.10] * 11 + [.02], C('#4a5566'), 7); g.tube([(-.6, 0, 1.9), (.6, 0, 1.9)], .08, WOOD, 7)
    with g.at(1.6, -3.4, -.06, rz=.35): g.grid(lambda u, v: [(u - .5) * 3.6, (v - .5) * 2.2, .03 + .03 * math.sin(u * 11) * math.sin(v * 7)], 18, 11, lambda u, v: mix(MADDER, C('#2d3f7a'), 1) if min(u, 1 - u) * 3.6 < .28 or min(v, 1 - v) * 2.2 < .28 else (GOLD if (abs(u - .5) * 3.6 + abs(v - .5) * 2.2) % .75 < .22 else MADDER))
    # the half of an egg she came out of, and still prefers
    with g.at(-2.7, 1.9, -.10, rz=.4, rx=.06):
        E_ = lambda u, v, k=1: np.array([1.90 * k * math.sin(.35 + v * 1.10) * math.cos(u * TAU), 1.84 * k * math.sin(.35 + v * 1.10) * math.sin(u * TAU), 1.55 - 1.62 * math.cos(.35 + v * 1.10) + (.30 * abs(math.sin(u * 23.6)) * v ** 4 if v > .5 else 0)]); sp = lambda u, v: mix(C('#efe6cf'), C('#4f9aa3'), float(smooth(.40, .52, float(noise3([math.cos(u * TAU) * 3, math.sin(u * TAU) * 3, v * 4], .9, 7)))))
        g.grid(E_, 48, 12, sp); g.grid(lambda u, v: E_(1 - u, v, .94), 48, 12, C('#fbf6e8'))
    # ---- five ship's lanterns, all out
    LT = [(4.9, 4.98), (8.75, .35), (8.75, 2.02), (5.3, 3.05), (8.75, 4.10)]; P = {}
    for i, (r, a) in enumerate(LT):
        x, y, z = pol(r, a); ux, uy = -math.cos(a), -math.sin(a); g.tube([(x, y, z - .5), (x + .05, y, z + 1.4), (x + ux * .18, y + uy * .18, z + 2.05), (x + ux * .55, y + uy * .55, z + 2.15)], [.10, .08, .07, .05], pick([WOOD, W2]), 7); cage(g, x + ux * .55, y + uy * .55, z + 1.42); P[f'torch{i}'] = [round(x + ux * .55, 3), round(z + 1.82, 3), round(-(y + uy * .55), 3), 0]
    # ---- where feet may go
    rs = [.01, 2, 4, RF - .4, 6.6, 7.2, 7.8, 8.4, RR, 10.0, 10.05]; zs = [h(r) for r in rs[:-1]] + [HR + 5.0]; n = 40; v = [[r * math.cos(a), r * math.sin(a), z] for r, z in zip(rs, zs) for a in np.arange(n) * TAU / n]; g.solid(v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(len(rs) - 1) for j in range(n)])
    def post(x, y, z0, r, hh, m=8): v = [[x + r * math.cos(a), y + r * math.sin(a), z] for z in (z0, z0 + hh) for a in np.arange(m) * TAU / m]; g.solid(v, [(j, (j + 1) % m, m + (j + 1) % m, m + j) for j in range(m)] + [tuple(range(m, 2 * m))])
    for (r, a) in LT: x, y, z = pol(r, a); post(x, y, z - .3, .16, 2.0, 6)
    x, y, z = pol(7.6, 1.55); post(x, y, z - .4, .26, 5); x, y, z = pol(4.6, 1.05); post(x, y, z - .2, .56, 1.42); x, y, z = pol(5.4, 3.75); post(x + .3, y + .3, z - .2, .95, 1.1); post(-2.7, 1.9, -.3, 1.86, 1.45, 14)
    x, y, z = pol(6.3, 5.55); 
    with g.at(x, y, z - .1, rz=.8): g.solid([[a, b, c] for a, b, c in ((-.95, -1.5, -.2), (.95, -1.5, -.2), (.95, 1.5, -.2), (-.95, 1.5, -.2), (-.55, -1.1, .78), (.55, -1.1, .78), (.55, 1.1, .78), (-.55, 1.1, .78), (0, -2.1, -.2), (0, 2.1, -.2))], [(4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (0, 8, 1), (2, 9, 3)])
    P['bush'] = [2.9, h(4.2), 3.0, 0]; P['egg'] = [-2.7, 0, -1.9, 0]; P['rug'] = [1.6, 0, 3.4, 0]
    return g, P

if __name__ == '__main__':
    S = shots(); which = [a for a in sys.argv[1:] if a[0] != '-'] or ['rukh', 'chick', 'nest']; t0 = time.time()
    for n in which:
        reset(); seed(5)
        if n == 'nest':
            g, P = nest(); ob_ = to_object(g); bake_ao([ob_], dist=1.6, samples=32); export(n, [ob_, collider(g)], P)
            if '-look' in sys.argv: bpy.data.objects['nest_solid'].hide_render = True; look(S + 'nest1.jpg', (13, -17, 13), (0, 0, .6), 40, (900, 640), sun=(50, 0, -40)); look(S + 'nest2.jpg', (3, -5.6, 1.9), (-1.6, 2, 1.3), 24, (900, 640), sun=(50, 0, -40))
        else:
            parts = globals()[n](); obs = []; M_ = {}
            for k, (o, at) in parts.items(): ob_ = to_object(o); ob_.location = at; obs.append(ob_); M_[k] = [round(at[0], 3), round(at[2], 3), round(-at[1], 3)]
            bpy.context.view_layer.update(); bake_ao(obs, dist=.7, samples=32, strength=.6); export(n, obs, M_)
            if '-look' in sys.argv:
                if n == 'rukh': look(S + 'rukh1.jpg', (11, -17, 9), (0, 0, .8), 36, (1100, 700), sun=(50, 0, -40)); look(S + 'rukh2.jpg', (3.2, -11, 3.4), (0, -3.5, 2.6), 46, (700, 640), sun=(50, 0, -40)); look(S + 'rukh3.jpg', (-7, 12, 10), (0, 0, .5), 34, (1100, 700), sun=(50, 0, -40))
                else: look(S + 'chick1.jpg', (2.4, -6.2, 2.4), (0, 0, 1.35), 50, (600, 600), sun=(50, 0, -40))
    print('  done', round(time.time() - t0, 1), 's')
