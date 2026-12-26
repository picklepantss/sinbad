"""Port Marjan: quay, market, stair street, upper square, mole and lighthouse."""
from kit import *
S = __import__('tempfile').gettempdir() + '/'
Q, T = 1.2, 5.2                                              # heights of the quay and of the upper square

def flags(g, x0, x1, y0, y1, z, s=.95, cols=(C('#dccdb0'), C('#d2c0a4'), C('#e4d8c2'), C('#cdb79c'), C('#d9c3b0')), skip=None):
    """Big worn paving stones, each its own colour, with gaps between."""
    nx, ny = int((x1 - x0) / s), int((y1 - y0) / s); sx, sy = (x1 - x0) / nx, (y1 - y0) / ny; J = rng.normal(0, .11, (nx + 1, ny + 1, 2)); J[[0, -1]] = 0; J[:, [0, -1]] = 0
    P = lambda i, j: np.array([x0 + i * sx + J[i, j, 0] + (.5 * sx if j % 2 and 0 < i < nx else 0), y0 + j * sy + J[i, j, 1]])
    g.add([[x0, y0, z - .035], [x1, y0, z - .035], [x1, y1, z - .035], [x0, y1, z - .035]], [(0, 1, 2, 3)], C('#b39e88'))
    for i in range(nx):
        for j in range(ny):
            q = np.array([P(i, j), P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)]); c = q.mean(0)
            if skip and skip(*c): continue
            q = c + (q - c) * .955; o = c + (q - c) * 1.03; c3 = pick(cols); h = z + R(-.008, .012); v = np.r_[np.c_[q, np.full(4, h)], np.c_[o, np.full(4, z - .034)]]
            g.add(v[:4], [(0, 1, 2, 3)], c3, var=.045, blotch=.07)
            for k in range(4): g.add(v[[4 + k, 4 + (k + 1) % 4, (k + 1) % 4, k]], [(0, 1, 2, 3)], c3 * .78, var=.02)

def quaywall(g, x0, x1, y, z, rows=4):
    for r in range(rows):
        x = x0 - (r % 2) * .6
        while x < x1: w = R(1.1, 1.9); a, b = max(x, x0), min(x + w, x1); (b - a > .15) and g.box(((a + b) / 2, y + .28 + R(-.03, .03), z - .27 - r * .56), (b - a - .03, .62, .54), mix(mix(STONE, SAND, R(0, .8)), C('#6f8f80'), .5 * smooth(1, 3, r + .4)), .06, cell=9, var=.05); x += w

def steps(g, x, y0, y1, z0, z1, w, col=C('#d8c9ae')):
    n = int(round((z1 - z0) / .19)); dy, dz = (y1 - y0) / n, (z1 - z0) / n
    for i in range(n): g.box((x, y0 + dy * (i + .5), z0 + dz * (i + 1) - .3), (w, dy + .05, .6), mix(col, pick([WHITE, CORAL, STONE]), R(0, .25)), .035, cell=1.3)
    e = .25; g.solid([[x - w/2, y0 - e, z0], [x + w/2, y0 - e, z0], [x + w/2, y1, z1], [x - w/2, y1, z1]], [(0, 1, 2, 3)])

def bollard(g, x, y, z): g.lathe([(.2, 0), (.17, .35), (.24, .45), (.22, .58), (.05, .64)], mix(STONE, DEEP, .35), 9, (x, y, z)); g.colbox((x, y, z + .3), (.4, .4, .6))

def stall(g, x, y, w, col, col2=WHITE, d=1.3, rz=0, z=Q):
    """A market table under a striped awning. Goods go on top at local z .92"""
    with g.at(x, y, z, rz=rz):
        for s in (-1, 1):
            for t in (-1, 1): g.box((s * (w/2 - .1), t * (d/2 - .1), .42), (.09, .09, .84), WOOD, .015, cell=9)
        g.box((0, 0, .87), (w, d, .09), PALEW, .02, cell=.6)
        for i in range(int(w / .5)): g.grid(lambda u, v: [(-w/2 + .5 * (i + u) * w / (.5 * int(w / .5))), -d/2 - .02 - .02 * math.sin(u * math.pi), .85 - v * (.42 + .05 * math.sin(i * 2))], 2, 3, (col2 if i % 2 else col) * .96, both=True, sway=lambda u, v: .3 * v)
        g.colbox((0, 0, .6), (w, d, 1.2)); awning(g, 0, d/2 + .25, 2.95, w + .5, d + 1.0, .5, col, col2, max(5, int(w * 2.2))); 
        for s in (-1, 1): g.tube([(s * (w + .5) * .485, d/2 + .2, 0), (s * (w + .5) * .485, d/2 + .2, 2.95)], .045, WOOD, 7)

def build():
    seed(11); q = Geo('quay'); r = Geo('row'); u = Geo('upper'); l = Geo('light'); f = Geo('far'); m = Geo('market'); P = {}; du = Geo('scrap')             # du: pieces no longer wanted. They are still made, and thrown away, so that the dice fall the same way for everything after them
    # ------------------------------------------------------------------ ground
    q.colbox((1, 13, Q - 2), (70, 26, 4)); flags(q, -34, 36, .55, 13.2, Q); quaywall(q, -34, 36, 0, Q - .02)
    x = -34
    while x < 36: w = min(R(1.3, 2.1), 36 - x); q.box((x + w/2, .3, Q + .015), (w - .03, .66, .13), mix(C('#e6dcc8'), STONE, R(0, .5)), .05, cell=9, var=.04); x += w
    for x in (-30, -22, -13, -3, 4.5, 16, 24, 32): bollard(q, x, .45, Q + .06)
    for x, y in ((-29.4, 1.4), (17, 1.3), (5.6, 1.5), (31, 2)): coil(q, x, y, Q, R(.3, .42), 4)
    # landing steps down to the water
    for i in range(6): q.box((-9, -.35 - i * .34, Q - .3 - i * .24), (3.2, .4, .5), mix(C('#d8c9ae'), C('#7f9a8a'), i / 7), .04)
    # the jetty where the Lentil waits
    for i in range(29): q.box((10 + R(-.03, .03), -.2 - i * .5, Q - .12), (2.7 + R(-.1, .1), .46, .09), mix(PALEW, STONE, R(.1, .7)), .015, cell=9, var=.07)
    for i in range(6):
        for s in (-1, 1): q.tube([(10 + s * 1.25, -.8 - i * 2.7, -2.2), (10 + s * 1.25 + R(-.05, .05), -.8 - i * 2.7, Q + (.72 if i in (1, 3, 5) or s < 0 else .05))], .11, mix(WOOD, STONE, .35), 7)
    for s in (-1, 1): q.box((10 + s * 1.1, -7.2, Q - .27), (.16, 14.4, .2), DARKW, .02)
    q.colbox((10, -7, Q - .57), (2.8, 15, 1.0)); lantern(q, 8.75, -14.3, Q + .71, 1.4, cord=0); q.mark('jetty', 10, -11.5, Q, 0); q.mark('board', 11.2, -12.4, Q, math.pi / 2); q.mark('mooring', 13.2, -11.2, 0, math.pi)

    # ------------------------------------------------------------------ the row of houses along the quay (front walls at y = 13)
    with house(r, -29, 17, 7.6, 8, 6.2, PINK, par=1) as h:
        door(r, -1.9, y=h.f, z=.4 - .4, col=INDIGO); window(r, 1.6, 1.1, 1.0, 1.4, h.f, INDIGO, pots=True); rawshan(r, .1, 3.0, 2.6, y=h.f, col=SEAG); coralstone(r, -2.9, 3.9, h.f)
        with h.side(1): window(r, -1.2, 3.2, .8, 1.3, col=INDIGO)
        with r.at(0, 0, 6.2): awning(r, -1, 3, 2.4, 4.2, 3.2, .4, SAFF, WHITE, 8)
        pot(r, 2.6, -2.4, 6.2, .3, plant=True)
    with house(r, -20.6, 17, 7.6, 8, 8.8, WHITE, par=0) as h:
        door(r, 1.9, 1.25, 2.4, h.f, C('#a5443a')); lattice(r, -1.6, 1.0, 1.7, 1.2, h.f - .02, SEAG, 6); rawshan(r, -1.7, 3.1, 2.4, y=h.f, col=C('#8a5a3c')); rawshan(r, 1.8, 3.1, 2.1, y=h.f, col=C('#8a5a3c')); beams(r, 6.6, h.f, 6.15, 8)
        for i in (-2.4, 0, 2.4): window(r, i, 6.5, .8, 1.3, h.f, C('#8a5a3c'))
        windtower(r, 1.6, 1.8, 8.8, 2.0, 4.4)
        with h.side(3): window(r, .5, 5, .8, 1.3, col=C('#8a5a3c')); coralstone(r, 1.8, 7, n=7)
    # alley with an arch over it
    r.box((-15.5, 14.0, 5.2), (2.8, 1.3, 1.9), CHALK, .05); r.prism([(-16.9, 4.3)] + [(-15.5 - 1.15 * math.cos(a), 3.1 + 1.2 * math.sin(a)) for a in np.linspace(0, math.pi, 9)] + [(-14.1, 4.3)], 13.4, 14.6, CHALK); window(r, -15.5, 4.75, .7, 1.0, 13.34, TEAL, shut=False)
    r.box((-15.5, 20, 2.4), (2.8, .4, 5), mix(CHALK, STONE, .3), .05, solid=True); r.box((-15.5, 13.8, Q + 1.0), (.01, .01, .01), CHALK, 0); pot(r, -16.3, 14.8, Q, .36, plant=True); lantern(r, -15.5, 13.9, 3.55, 1.5)
    with house(r, -10.6, 17, 7, 8, 7.0, APRI, par=2) as h:
        for i in (-2, 0, 2): pane(r, arch(1.3, 2.3, x=i, z=.1), h.f - .012, True); r.lamp(i, h.f - .7, 1.2, .8); frame(r, 1.3, 2.3, h.f, WHITE, i, .1, .16, .1)
        rawshan(r, 1.3, 3.3, 2.2, y=h.f, col=C('#33718a')); window(r, -1.9, 3.6, .95, 1.5, h.f, C('#33718a'), pots=True); beams(r, 6, h.f, 6.0, 6)
        with h.side(1):
            window(r, -1.6, 3.4, .8, 1.3, col=C('#33718a')); window(r, 1.4, 4.4, .8, 1.3, col=C('#33718a')); coralstone(r, .2, 1.6, n=9)
        dome(r, -1.2, 1, 7.0, 1.7)
    # ---- the stair street, x -7..-2
    steps(r, -4.4, 13.2, 25, Q, T, 4.0)
    for i in range(12):                                                          # a cheek wall closes the slit between the stair and the khan
        y0, y1 = 13.05 + i, 14.05 + i; zt = Q + (T - Q) * min(1, max(0, (y1 - 13.2) / 11.8)) + .42; r.box((-2.12, (y0 + y1) / 2, (Q - .6 + zt) / 2), (.62, 1.0, zt - Q + .6), mix(CHALK, STONE, .25 + .1 * (i % 2)), .03, solid=True)
    for x0, x1, y1 in ((-17, -14, 20), (14.5, 16.9, 21)):                            # paving for the two blind alleys
        n = 6; r.add([[x0, 12.2, Q - .035], [x1, 12.2, Q - .035], [x1, y1, Q - .035], [x0, y1, Q - .035]], [(0, 1, 2, 3)], mix(STONE, DEEP, .45))
        for i in range(n): ya, yb = 12.3 + (y1 - 12.3) * i / n, 12.3 + (y1 - 12.3) * (i + 1) / n; r.add([[x0, ya, Q - .02], [x1, ya, Q - .02], [x1, yb - .05, Q - .02], [x0, yb - .05, Q - .02]], [(0, 1, 2, 3)], mix(STONE, C('#d8c9ae'), .3 + .4 * (i % 2)))
    with house(r, 2.6, 18, 9, 10, 9.4, WHITE, par=1) as h:                                                                                    # the khan: three deep arches
        for i in (-2.9, 0, 2.9): pane(r, arch(2.1, 3.0, x=i, z=.05), h.f - .012, True); r.lamp(i, h.f - .8, 1.5, 1.2); frame(r, 2.1, 3.0, h.f, mix(SAND, WHITE, .3), i, .05, .26, .16)
        rawshan(r, 0, 4.0, 3.2, 2.5, .95, h.f, C('#3f8f80')); window(r, -3.2, 4.4, .9, 1.5, h.f, C('#3f8f80')); window(r, 3.2, 4.4, .9, 1.5, h.f, C('#3f8f80'))
        for i in (-3.3, -1.1, 1.1, 3.3): window(r, i, 7.0, .75, 1.2, h.f, C('#3f8f80'), shut=False)
        beams(r, 8, h.f, 6.75, 10)
        with h.side(3): rawshan(r, -1, 4.6, 1.9, col=C('#3f8f80')); window(r, 2.6, 5.4, .8, 1.3, col=C('#3f8f80')); door(r, 2.4, 1.0, 2.0, col=C('#c2483c'), z=1.55); window(r, -3.6, 2.2, .7, 1.1, col=C('#3f8f80'))
        with r.at(0, 0, 9.4): awning(r, 1.8, 4, 2.5, 4.4, 3.4, .5, C('#2d7f9a'), WHITE, 8)
        windtower(r, -2.9, 2.8, 9.4, 1.8, 3.6)
    with house(r, 11.2, 17, 6.8, 8, 6.6, SKYW, par=0) as h:
        door(r, 0, 1.2, 2.3, h.f, SAFF * .92); window(r, -2.1, 1.1, .9, 1.4, h.f, MADDER, pots=True); window(r, 2.1, 1.1, .9, 1.4, h.f, MADDER); rawshan(r, -1.2, 3.1, 2.4, y=h.f, col=C('#b5574a')); window(r, 1.9, 3.5, .95, 1.5, h.f, MADDER); coralstone(r, 2.2, 5.4, h.f, 5)
        pot(r, 2, -2, 6.6, .34, plant=True); pot(r, 1.2, -2.6, 6.6, .24, plant=True)
    r.box((15.7, 18, 2.6), (2.2, .4, 5), CHALK, .05, solid=True); lampline(r, (14.6, 13.3, 4.6), (16.9, 13.3, 4.4), 3, .35); pot(r, 15.2, 15.5, Q, .4, plant=True); crate(r, 16.2, 16, Q, .7)
    with house(r, 20.4, 17.2, 7.2, 8.4, 8.4, WHITE, par=2) as h:
        pane(r, arch(1.9, 2.4, x=-1.5, z=.1), h.f - .012); frame(r, 1.9, 2.4, h.f, C('#c98d6c'), -1.5, .1, .24, .14); door(r, 1.9, 1.1, 2.2, h.f, SEAG); rawshan(r, -1.6, 3.4, 2.3, y=h.f, col=C('#5f7f9e')); window(r, 1.9, 3.7, .9, 1.5, h.f, C('#5f7f9e'), pots=True)
        for i in (-2.2, 0, 2.2): window(r, i, 6.1, .75, 1.2, h.f, C('#5f7f9e'))
        dome(r, 1.5, 1.5, 8.4, 1.5, C('#d9925f'))
    with house(r, 29.4, 17, 8, 8, 5.8, PINK, par=1) as h:
        door(r, -2.3, 1.2, 2.2, h.f, TEAL); window(r, .2, 1.1, 1, 1.4, h.f, TEAL); window(r, 2.4, 1.1, 1, 1.4, h.f, TEAL); rawshan(r, .9, 2.9, 2.9, y=h.f, col=SEAG); windtower(r, -2.2, 1.5, 5.8, 1.9, 4.8, PINK)
        with h.side(1): rawshan(r, -1, 2.9, 2.0, col=SEAG)
    r.box((34.7, 14, 1.9), (2.8, 1.0, 3.6), CHALK, .06, solid=True); parapet(r, 1, 1, 0, CHALK) if False else None; r.colbox((36.3, 7, 3), (.6, 14, 6)); r.colbox((-34.4, 11, 3), (.6, 8, 6))
    for y in (2, 5, 8, 11): q.box((35.6, y, Q + .45), (.55, 2.9, 1.0), CHALK, .06)
    laundry(r, (-7.0, 17, 6.8), (-1.95, 18.4, 6.9), 5); laundry(r, (-7.0, 21, 7.6), (-1.95, 20.4, 8.4), 5, .4); lampline(r, (-7.05, 14.0, 5.6), (-1.95, 14.0, 5.8), 5, .5, (LIT, C('#ff9a6a'), C('#9fe0c8')))
    for i, s in enumerate((-1, 1, -1, 1, -1)): pot(r, -4.4 + s * 1.75, 14.6 + i * 2.0, Q + (1.4 + i * 2.0) / 11.8 * 4 + .02, R(.22, .32), plant=True)

    # ------------------------------------------------------------------ upper square
    u.colbox((2, 33, T - 3), (52, 16, 6)); u.colbox((-16.2, 24.9, T - .15), (19.6, .5, 2.1)); u.colbox((13.0, 24.9, T - .15), (31, .5, 2.1)); flags(u, -24, 28, 25, 40, T, 1.05)
    u.box((-15.6, 25.0, (T) / 2 + .1), (18.4, .5, T), mix(CHALK, SAND, .35), .06); u.box((12.8, 25.0, T / 2 + .1), (30.4, .5, T), mix(CHALK, SAND, .35), .06)
    for x0, n in ((-24, 9), (-1.9, 14)):
        for i in range(n): u.box((x0 + 1 + i * 2.05, 25, T + .42), (1.5, .42, .62), CHALK, .05); u.box((x0 + 1 + i * 2.05, 25, T + .78), (1.7, .5, .12), WHITE, .03)
    for x, y, r0, z0, k in ((2, 32, 2.5, T, 0),):                                                                    # the fountain
        prof = [(r0, 0), (r0, .5), (r0 + .12, .52), (r0 + .12, .64), (r0 - .28, .64), (r0 - .3, .2)]; u.lathe(prof, np.array([C('#4a93a6'), C('#6fb3bb'), WHITE, WHITE, WHITE, C('#4f97a5')]), 8, (x, y, z0), a0=TAU / 16); u.lathe([(0, 0), (r0 - .29, 0)][::-1], C('#58b3b8'), 8, (x, y, z0 + .42), a0=TAU / 16, sway=0); u.lathe([(.3, 0), (.2, .5), (.14, 1.1), (.75, 1.35), (.82, 1.45), (.7, 1.42), (.1, 1.4), (.12, 1.8), (.02, 2.0)], mix(WHITE, SAND, .2), 12, (x, y, z0 + .3)); u.colbox((x, y, z0 + .4), (4.6, 4.6, .8)); u.mark('fountain', x, y, z0 + 2.0)
    # the fig tree everyone sits under
    tx, ty = -11.5, 32; u.lathe([(1.7, 0), (1.7, .42), (1.55, .46), (1.2, .46)], mix(CHALK, SAND, .3), 14, (tx, ty, T)); u.colbox((tx, ty, T + .2), (3.0, 3.0, .45)); tr = mix(WOOD, STONE, .5)
    u.tube([(tx, ty, T + .2), (tx + .1, ty, T + 1.2), (tx - .15, ty + .1, T + 2.2), (tx + .1, ty, T + 3.2)], [.5, .34, .32, .26], tr, 10); u.colbox((tx, ty, T + 1.5), (.8, .8, 3))
    for a, ln, up in ((.3, 2.1, 1.2), (1.9, 2.0, 1.5), (3.3, 2.3, 1.1), (4.7, 2.0, 1.4), (5.6, 1.5, 1.9)): u.tube([(tx, ty, T + 2.3), (tx + math.cos(a) * ln * .5, ty + math.sin(a) * ln * .5, T + 2.4 + up * .7), (tx + math.cos(a) * ln, ty + math.sin(a) * ln, T + 2.5 + up)], [.22, .14, .07], tr, 7)
    for a, d, z, s in ((.3, 2.2, 3.9, 1.5), (1.9, 2.1, 4.2, 1.5), (3.3, 2.4, 3.8, 1.6), (4.7, 2.1, 4.1, 1.5), (0, .2, 5.0, 1.7), (5.6, 1.3, 4.8, 1.3), (2.6, 1.2, 4.9, 1.3)): leaves(u, (tx + math.cos(a) * d, ty + math.sin(a) * d, T + z), (s, s, s * .68), C('#4f8f4c'), 150, .42)
    for i in range(7): a = i * .9; lantern(u, tx + 1.9 * math.cos(a), ty + 1.9 * math.sin(a), T + 2.55 + .3 * (i % 2), 1, cord=.7)
    u.mark('fig', tx - .3, ty - 2.2, T, 0)
    with house(du, -19, 43, 9, 7, 6.6, WHITE, z=T) as h: door(du, 2, y=h.f, col=C('#8a4a7a')); window(du, -2.4, 1.1, 1, 1.4, h.f, TEAL, pots=True); rawshan(du, -1.8, 3.2, 2.6, y=h.f, col=SEAG); window(du, 2.2, 3.6, .9, 1.4, h.f, SEAG); dome(du, 1.6, 0, 6.6, 1.8)
    with house(du, -9.4, 43.5, 8, 7, 9.0, APRI, z=T, par=2) as h: door(du, -2, y=h.f, col=TEAL); rawshan(du, 1.3, 3.2, 2.6, y=h.f, col=C('#8a5a3c')); window(du, -2.2, 3.6, .9, 1.4, h.f, TEAL); [window(du, i, 6.4, .8, 1.2, h.f, TEAL) for i in (-2.4, 0, 2.4)]; windtower(du, -1.8, 1, 9, 2, 4.4, APRI)
    # the bath house with its big dome
    with house(du, 2.4, 45, 12, 9, 6.0, WHITE, z=T, par=1) as h:
        door(du, 0, 1.8, 3.2, h.f, C('#2f7f93')); [window(du, i, 1.4, 1, 1.8, h.f, C('#2f7f93'), shut=False) for i in (-4.4, -2.5, 2.5, 4.4)]; dome(du, 0, 0, 6.0, 3.7); dome(du, -4.4, -2.4, 6, 1.2); dome(du, 4.4, -2.4, 6, 1.2)
        for i in range(-5, 6): du.box((i * 1.02, h.f - .02, 4.55), (.8, .05, .5), C('#4a9aac') if i % 2 else C('#e0b45c'), .01)
    with house(du, 14, 43.2, 8, 7, 7.4, SKYW, z=T) as h: door(du, 2, y=h.f, col=MADDER); rawshan(du, -1.4, 3.2, 2.8, y=h.f, col=INDIGO); window(du, 2.3, 3.7, .9, 1.4, h.f, INDIGO, pots=True); window(du, -1.5, 1.1, 1.1, 1.4, h.f, INDIGO); windtower(du, 2, 1.5, 7.4, 1.8, 4)
    with house(u, 23.4, 42, 8, 8, 5.4, WHITE, z=T, par=2) as h: door(u, 0, y=h.f, col=SEAG); window(u, -2.3, 1.1, 1, 1.4, h.f, SEAG); window(u, 2.3, 1.1, 1, 1.4, h.f, SEAG); rawshan(u, 0, 3.0, 2.4, y=h.f, col=SEAG)
    u.colbox((-24.6, 33, T + 1), (1, 18, 4)); u.colbox((28.4, 33, T + 1), (1, 18, 4)); u.colbox((23.6, 40.4, T + 1), (10.4, 1.2, 4)); u.colbox((-21.6, 40.4, T + 1), (6.6, 1.2, 4))
    # the slots between neighbours are walled up, a step below the lower roof: nowhere to fall down and be stuck
    for g, x0, x1, y0, y1, z0, h in ((r, -25.25, -24.35, 13.7, 20.9, 0, 5.7), (r, 7.05, 7.85, 13.7, 20.9, 0, 6.1), (r, 23.95, 25.45, 13.9, 20.9, 0, 5.3), (r, -7.15, -6.35, 13.5, 20.9, 0, 6.4), (r, -2.45, -1.85, 13.5, 22.9, 0, 6.4), (r, -34.1, -32.75, 13.8, 20.9, 0, 2.7), (r, 33.35, 36.1, 14.0, 20.9, 0, 2.7), (du, -14.55, -13.35, 40.2, 46, T - Q, 6.0), (du, -5.45, -3.55, 40.9, 46, T - Q, 5.4), (du, 8.35, 10.05, 40.9, 46, T - Q, 5.4), (du, 17.95, 19.45, 40.2, 46, T - Q, 4.8), (du, -25.2, -23.4, 40.2, 46, T - Q, 4.8), (u, 27.3, 28.9, 40.2, 46, T - Q, 4.8)):
        g.box(((x0 + x1) / 2, (y0 + y1) / 2, Q + z0 + h / 2 - .4), (x1 - x0, y1 - y0, h + .8), mix(CHALK, STONE, .35), .02, cell=.95, blotch=.05, solid=True)
    # the back lane: a shelf of washing and pots between the roofs and the square
    LZ = 4.0
    for x0, x1 in ((-34.2, -6.45), (-1.82, 36.2)):
        u.box(((x0 + x1) / 2, 22.5, LZ / 2 - .28), (x1 - x0, 4.6, LZ + .5), mix(CHALK, SAND, .3), .03, cell=2.); u.colbox(((x0 + x1) / 2, 22.5, LZ / 2 - .5), (x1 - x0, 4.6, LZ + 1)); flags(u, x0, x1, 20.3, 24.72, LZ, .8, (C('#cbbda6'), C('#c2b39d'), C('#d6c9b4')))
    for x0, x1, z in ((-34.3, -24.2, LZ), (28.2, 36.2, LZ)): u.box(((x0 + x1) / 2, 24.9, z + .5), (x1 - x0, .4, 1.2), CHALK, .05, solid=True)
    for i, x in enumerate((-29.5, -22.6, -12.4, 5.4, 9.8, 18.4, 26.4)): laundry(u, (x - .3, 21.3, LZ + 2.5 + .2 * (i % 2)), (x + .5, 24.75, LZ + 2.3), 4, .22)
    for x, y in ((-26, 24.1), (-19.2, 24.2), (-9.2, 23.9), (.2, 24.2), (8, 24.1), (13.2, 21.7), (16.2, 24.2), (22.6, 24.2), (33, 24.0)): pot(u, x, y, LZ, R(.26, .4), plant=True)
    for x, y in ((-14.9, 23.9), (-14.1, 24.0), (23.9, 24.1), (30.6, 22.4)): crate(u, x, y, LZ, .62, mix(PALEW, WOOD, R(0, .5)), R(0, .4), pick([None, C('#e8892f'), C('#7a9a48')]))
    u.mark('sock', -12.05, 23.2, LZ + 1.05); u.mark('lane', -10, 22.6, LZ)
    # telescope terrace, pots, benches
    for x, y in ((-22, 26.5), (-1, 26.5), (6, 26.6), (17, 26.5), (26, 27), (1.3, 39.6), (8, 39.2), (19, 39)): pot(u, x, y, T, R(.3, .45), plant=True)
    for x in (12, 20): u.box((x, 27.0, T + .24), (2.4, .7, .48), mix(CHALK, SAND, .4), .06, solid=True)
    lampline(u, (-3.0, 29.0, T + 4.6), (-9.6, 31, T + 4.8), 6, .7, (LIT, C('#ff9a6a'), C('#9fe0c8'), C('#f0a0b0'))); u.tube([(-3, 29, T), (-3, 29, T + 4.7)], .06, WOOD, 7); u.tube([(9, 29, T), (9, 29, T + 4.7)], .06, WOOD, 7); lampline(u, (-3, 29, T + 4.6), (9, 29, T + 4.6), 9, .9, (LIT, C('#ff9a6a'), C('#9fe0c8')))
    palm(u, 20.5, 33.5, T, 7.4, (1.0, -.5)); palm(u, 24.6, 35.5, T, 6.2, (.4, -.9)); palm(u, -21.5, 36.6, T, 6.8, (-.7, -.8)); u.mark('scope', 15.9, 28, T, 0)
    tz = T; u.tube([(17, 27.6, tz), (17, 27.7, tz + 1.25)], .05, DARKW, 6); u.tube([(17.5, 28.1, tz), (17, 27.7, tz + 1.25), (16.6, 28.2, tz)], .035, DARKW, 5); u.tube([(17, 28.3, tz + 1.12), (17, 26.9, tz + 1.62)], [.07, .11], SAFF, 9)

    # ------------------------------------------------------------------ market
    stall(m, -22.4, 8.4, 3.6, MADDER)
    with m.at(-22.4, 8.4, Q): pyramid(m, -1.2, .1, .92, .4, C('#e8892f'), 4); pyramid(m, -.3, .15, .92, .4, C('#c23a44'), 4, .08); pyramid(m, .6, .1, .92, .4, C('#e9c04a'), 4); basket(m, 1.35, 0, .92, .32, .22, C('#6d3a2a')); [m.blob((R(-1.5, 1.5), -.42, .97), .06, C('#7aa04a'), 1) for _ in range(12)]; basket(m, -1.5, -1.05, 0, .36, .36, C('#e8892f')); basket(m, 1.5, -1.1, 0, .34, .34, C('#7a9a48')); 
    for i in range(6): m.blob((-20.0 + R(-.3, .3), 7.6 + R(-.5, .5), Q + .22), (.3, .24, .24), C('#5f8f4a'), 2, .05)
    m.mark('fruit', -22.4, 9.7, Q, 0)
    stall(m, -12.2, 9.2, 3.8, C('#2d7f9a'))
    with m.at(-12.2, 9.2, Q):
        for i, c in enumerate(('#d9952b', '#b23b2a', '#7f9a3e', '#e2c23e', '#8a4a2e', '#d8653a')): cone(m, -1.55 + i * .62, .12 + .1 * (i % 2), .92, .24, C(c))
        for i in range(5): basket(m, -1.6 + i * .8, -1.05, 0, .28, .4, pick([C('#c23a44'), C('#e0d0a8'), C('#5a7a44'), C('#6d3a2a')]))
        for i in range(9): m.tube([(-1.7 + i * .42, .75, 2.7), (-1.7 + i * .42, .75, 2.35)], .008, PALEW, 3); m.blob((-1.7 + i * .42, .75, 2.2), (.06, .06, .2), pick([C('#b23b2a'), C('#7f9a3e'), C('#e2d6b0')]), 1, .2, sway=.15)
    m.mark('spice', -12.2, 10.5, Q, 0)
    # the carpet seller, in front of the khan
    rugs = [(MADDER, INDIGO, SAFF), (C('#2d6a7a'), C('#e0a24a'), WHITE), (C('#8a3a4a'), C('#e6d0a0'), C('#3f7f74')), (C('#d8a040'), MADDER, C('#2b4a6a')), (C('#4a6a4a'), C('#e8c8a0'), MADDER)]
    def rugcol(k, u_, v): a, b, c = rugs[k % 5]; e = min(u_, 1 - u_) * 1.0, min(v, 1 - v) * 1.6; d = min(e); return b if .06 < d < .13 else c if .2 < d < .235 or (abs(u_ - .5) * 1.1 + abs((v * 3) % 1 - .5) < .3 and d > .25) else a
    def rug(x, y, z, w, h, k, hang=True, rz=0):
        with m.at(x, y, z, rz=rz):
            fn = (lambda a, b: [(a - .5) * w, .03 * math.sin(a * 9) * b, -b * h]) if hang else (lambda a, b: [(a - .5) * w, (b - .5) * h, .02 + .012 * math.sin(a * 11 + b * 7)])
            m.grid(fn, 18, 24, lambda a, b: rugcol(k, a, b), both=hang, sway=(lambda a, b: .22 * b) if hang else 0, var=0)
    m.tube([(-1.4, 11.9, Q + 3.0), (6.6, 11.9, Q + 3.0)], .05, WOOD, 7)
    for x in (-1.4, 2.6, 6.6): m.tube([(x, 11.9, Q), (x, 11.9, Q + 3.1)], .055, WOOD, 7); m.colbox((x, 11.9, Q + 1), (.2, .2, 2))
    for i in range(4): rug(-.6 + i * 1.05 + (2.4 if i > 1 else 0), 11.85, Q + 2.98, .95, 2.2 + .2 * (i % 2), i)
    rug(2.6, 9.3, Q, 2.0, 2.8, 4, False)
    for i in range(5): m.tube([(-1.1 + .3 * (i % 3), 9.0, Q + .14 + .25 * (i // 3)), (-1.1 + .3 * (i % 3), 10.4, Q + .14 + .25 * (i // 3))], .14, rugs[i][0], 9); m.tube([(-1.1 + .3 * (i % 3), 8.99, Q + .14 + .25 * (i // 3)), (-1.1 + .3 * (i % 3), 9.01, Q + .14 + .25 * (i // 3))], .1, rugs[i][1], 9)
    m.colbox((-.8, 9.7, Q + .3), (1.0, 1.5, .6)); m.mark('carpet', 4.9, 10.0, Q, .2); m.mark('shyrug', 2.6, 9.3, Q, 0)
    # lamp seller
    stall(m, 12.6, 9.4, 3.2, C('#7a5a9a'), C('#efe2c4'))
    with m.at(12.6, 9.4, Q):
        for i in range(7): lantern(m, -1.35 + i * .45, -.35 + .5 * (i % 2), 1.75 + .16 * (i % 3), 1, pick([SAFF, C('#c98a4a'), C('#7fb0a8')]), .6)
        for i in range(5): m.lathe([(.05, 0), (.13, .03), (.16, .09), (.05, .15), (.03, .2)], mix(SAFF, WOOD, R(0, .5)), 9, (-1.2 + i * .6, -.1, .92)); m.tube([(-1.2 + i * .6 + .12, -.1, 1.0), (-1.2 + i * .6 + .3, -.1, 1.06)], [.04, .02], mix(SAFF, WOOD, .3), 5)
    m.mark('lamps', 12.6, 10.7, Q, 0)
    # bread oven
    with m.at(23.6, 11.6, Q): m.blob((0, 0, .7), (1.15, 1.0, 1.15), mix(CORAL, WHITE, .45), 3, .05, solid=True, flat=-.7); m.lathe([(.42, 0), (.38, .5)], C('#ffb35a'), 12, (0, -.72, .42), glow=1); m.prism(arch(.8, .7, 8, z=.38), -1.06, -.9, C('#ff9d47'), glow=1.); frame(m, .8, .7, -1.05, C('#b06a4a'), 0, .38, .14, .1); m.tube([(0, .3, 1.6), (0, .35, 2.7)], [.22, .17], CHALK, 9); m.box((-1.9, -.3, .45), (1.3, .9, .9), PALEW, .03, solid=True)
    with m.at(21.7, 11.3, Q + .9):
        for i in range(11): m.lathe([(.0, .06), (.17, .05), (.2, .02), (.18, 0)][::-1], mix(C('#e0a860'), C('#b9713c'), R(0, .6)), 10, (R(-.45, .45), R(-.3, .3), .02 + .055 * (i // 3)))
    m.mark('bread', 22.9, 9.9, Q, 0); m.mark('smoke', 23.6, 11.95, Q + 2.8)
    # fish: a rack of nets, a barrow of silver fish, a sleeping place
    with m.at(27.6, 3.4, Q):
        for s in (-1, 1): m.tube([(s * 1.6, 0, 0), (s * 1.6, 0, 1.9)], .06, WOOD, 7)
        m.tube([(-1.8, 0, 1.85), (1.8, 0, 1.85)], .05, WOOD, 7); m.colbox((0, 0, 1), (3.4, .3, 2))
        for i in range(12): m.tube([(-1.5 + i * .27, 0, 1.85), (-1.5 + i * .27 + .1, -.18, .9), (-1.5 + i * .25, -.1, .25)], .012, C('#4f8f90'), 3, sway=[0, .1, .2])
        for j in range(6): m.tube([(-1.5, -.02 - .03 * j, 1.65 - .25 * j), (0, -.14, 1.6 - .25 * j), (1.45, -.02 - .03 * j, 1.65 - .25 * j)], .012, C('#4f8f90'), 3, sway=.08)
        for i in range(5): m.blob((-1.2 + i * .6, -.05, 1.8), .09, C('#e0a24a'), 1)
        m.box((-.2, -2.0, .35), (2.0, .9, .5), PALEW, .03, solid=True); 
        for i in range(12): x, y = -1.0 + .155 * i, -2.0 + .1 * (i % 2); m.blob((x, y, .66), (.07, .3, .05), mix(C('#9fc3cc'), WHITE, R(0, .4)), 2, .03); m.add([[x, y + .27, .66], [x - .08, y + .42, .67], [x + .08, y + .42, .67]], [(0, 1, 2)], C('#6f9aa8'))
    m.mark('fisher', 25.0, .15, Q, 0)
    # tea corner on the west
    for x, y in ((-29.5, 8.2), (-26.8, 6.6), (-29.2, 5.2)):
        m.lathe([(.05, 0), (.42, .02), (.42, .06), (.12, .1), (.1, .4), (.5, .44), (.52, .48), (.5, .5)], C('#b9824e'), 12, (x, y, Q)); m.colbox((x, y, Q + .25), (.8, .8, .5)); m.lathe([(.1, 0), (.14, .08), (.09, .17), (.04, .2)], C('#e6c05a'), 9, (x, y, Q + .5)); 
        for i in range(3): a = R(0, 6); m.lathe([(.03, 0), (.045, .09)], C('#b5522e'), 7, (x + .3 * math.cos(a + i * 2), y + .3 * math.sin(a + i * 2), Q + .5))
        for i in range(3): a = R(0, 1) + i * 2.1; m.blob((x + .95 * math.cos(a), y + .95 * math.sin(a), Q + .13), (.36, .36, .14), pick(CLOTH), 2, .05)
    awning(m, -28.4, 12.6, Q + 3.2, 6.4, 7.0, .5, C('#e0a24a'), WHITE, 12, .3, zb=Q); m.mark('tea', -27.9, 10.4, Q, .2)
    for x, y, a in ((-17.2, 2.2, .3), (-16.4, 2.6, .9), (-16.9, 2.4, 0), (18.6, 2.3, .4), (32.6, 9.8, .2), (32.8, 10.8, .1)): crate(m, x, y, Q + (.5 if (x, a) == (-16.9, 0) else 0), .62, mix(PALEW, WOOD, R(0, .5)), a, pick([None, C('#e8892f'), C('#7a9a48')]))
    for x, y in ((-18.4, 1.7), (-18.9, 2.3), (19.8, 1.6), (20.2, 2.2), (6.6, 2.4), (33.4, 7.6), (33.1, 8.4)):
        g = m; hh = R(.8, 1); g.lathe([(.1, 0), (.22, .25), (.3, .55 * hh), (.24, .85 * hh), (.1, 1.0 * hh), (.14, 1.1 * hh), (.1, 1.12 * hh)], mix(C('#c98a63'), C('#d9b487'), R()), 11, (x, y, Q)); g.colbox((x, y, Q + .5), (.5, .5, 1))
    # somewhere to climb: big crates beside two stalls (one hop from the awning) and against the low roofs behind
    def stack(g, x, y, z, a=0, hi=2, fill=None):
        for i, (dx, dy, k) in enumerate([(0, 0, 0), (1.12, .1, 0), (.06, .04, 1)][:hi + 1]): crate(g, x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), z + k * .82, 1.02, mix(PALEW, WOOD, R(.1, .6)), a + R(-.08, .08), fill if i > 0 else None)
        g.colbox((x, y, z + .82), (1.0, 1.0, 1.64)); g.colbox((x + 1.12 * math.cos(a), y + 1.12 * math.sin(a), z + .41), (1.0, 1.0, .82))
    stack(m, -19.35, 8.3, Q, .05, 2); stack(m, 9.55, 9.5, Q, math.pi, 2); stack(u, -31.5, 21.8, LZ, .0, 2); stack(u, 11.6, 21.8, LZ, .0, 2); stack(u, 31.4, 21.8, LZ, .0, 2); stack(u, -9.0, 21.8, LZ, math.pi, 2)
    palm(m, -6.8, 5.6, Q, 6.6, (.7, -.9)); palm(m, 7.9, 6.4, Q, 7.4, (-.6, -.7)); palm(m, 31.2, 5.2, Q, 6.0, (.9, -.4)); palm(m, -33, 9.6, Q, 7.0, (-.9, -.5))
    for x, y in ((-6.8, 5.6), (7.9, 6.4), (31.2, 5.2)): m.lathe([(.95, 0), (.95, .3), (.82, .34), (.6, .24)], mix(CHALK, SAND, .3), 10, (x, y, Q)); tuft(m, x + .4, y, Q + .25, .5, LEAF, 10); tuft(m, x - .4, y - .2, Q + .25, .4, OLIVE, 10, C('#e2607a')); m.colbox((x, y, Q + .15), (1.7, 1.7, .3))
    lampline(m, (-15.0, 12.9, Q + 5.2), (-6.8, 5.8, Q + 5.6), 7, .9); lampline(m, (-6.8, 5.8, Q + 5.6), (7.9, 6.6, Q + 5.9), 10, 1.0, (LIT, C('#ff9a6a'), C('#9fe0c8'))); lampline(m, (7.9, 6.6, Q + 5.9), (17, 13, Q + 5.2), 7, .8)
    m.mark('start', 6.6, -1.0 + 4, Q, 0); m.mark('home', -46, -8.6, Q, 0)

    # ------------------------------------------------------------------ mole, islet, lighthouse
    A, B = np.array([-34, 4.0]), np.array([-55, -12.5]); D = B - A; Ln = np.linalg.norm(D); D /= Ln; ang = math.atan2(D[1], D[0]); n = int(Ln / 1.5)
    with l.at(A[0], A[1], 0, rz=ang):
        l.colbox((Ln / 2 - .5, 0, Q - 1.5), (Ln + 3, 3.9, 3)); 
        for i in range(n):
            for j in range(3): l.box((-.3 + i * Ln / n + .75, -1.25 + j * 1.25, Q - .3), (Ln / n - .05, 1.2, .6), mix(C('#dccdb0'), pick([STONE, WHITE, CORAL]), R(0, .4)), .05, cell=9, var=.04)
        for s in (-1, 1):
            for i in range(int(Ln / 1.3)): l.blob((i * 1.3 + R(-.3, .3), s * R(2.4, 3.1), R(-.3, .35)), (R(.7, 1.1), R(.6, .9), R(.5, .8)), mix(STONE, C('#7d8f8c'), R(.1, .7)), 2, .3, sd=i + 50 * s, top=mix(STONE, WHITE, .35))
        for i in (.25, .6, .9): l.box((Ln * i, 1.7, Q + .3), (.3, .3, .7), CHALK, .04); lantern(l, Ln * i, 1.7, Q + .66, 1.5, cord=0)
    cx, cy = -61, -17; l.lathe([(9.6, -2.5), (9.0, .4), (8.4, 1.25), (8.2, 1.4), (0.01, 1.4)], np.array([C('#5f7f7c'), STONE, SAND, C('#ddd0b4'), C('#ddd0b4')]), 30, (cx, cy, 0), wob=.12); l.solid([[cx + 8.4 * math.cos(t), cy + 8.4 * math.sin(t), 1.4] for t in np.arange(24) * TAU / 24] + [[cx, cy, 1.4]], [(i, (i + 1) % 24, 24) for i in range(24)])
    for i in range(34): a = i / 34 * TAU + R(-.05, .05); rr = R(8.6, 10.2); l.blob((cx + rr * math.cos(a), cy + rr * math.sin(a), R(-.4, .3)), (R(.9, 1.7), R(.8, 1.5), R(.7, 1.4)), mix(STONE, C('#7d8f8c'), R(.1, .7)), 2, .32, sd=i, top=mix(STONE, WHITE, .35))
    H = 15.5; z0 = 1.4; r_ = lambda z: 4.0 - 1.15 * ((z - z0) / H) ** .8 if z > z0 else 4.0; bands = []; prof = []
    for i in range(32): z = z0 + H * i / 31; prof.append((r_(z), z)); t = i / 31; bands.append(C('#3d8d9c') if .30 < t < .36 or .62 < t < .68 else C('#e2ab55') if .37 < t < .39 or .60 < t < .62 else mix(WHITE, SAND, .35 * (1 - t) ** 3))
    l.lathe(prof, np.array(bands), 36, (cx, cy, 0)); l.solid([[cx + r_(z) * math.cos(t), cy + r_(z) * math.sin(t), z] for z in (z0 - .5, z0 + H * .5, z0 + H) for t in np.arange(20) * TAU / 20], [(i * 20 + j, i * 20 + (j + 1) % 20, (i + 1) * 20 + (j + 1) % 20, (i + 1) * 20 + j) for i in range(2) for j in range(20)])
    turns = 1.42; a1 = 2.35; a0 = a1 - turns * TAU; N = 100; W = 1.55                                               # the stair ends at angle a1 beside the gallery
    def helix(t): z = z0 + H * t; return a0 + (a1 - a0) * t, z, r_(z)
    sv, svf = [], []
    for i in range(N):
        t, t2 = i / N, (i + 1) / N; aa, z, rr = helix(t); ab, zb, rb = helix(t2); c = mix(C('#dccdb0'), pick([STONE, WHITE, CORAL]), R(0, .3)); g = lambda a, r1, zz: [cx + r1 * math.cos(a), cy + r1 * math.sin(a), zz]; zt = zb; ex = .012
        v = [g(aa, rr - .1, zt), g(aa, rr + W, zt), g(ab + ex, rr + W, zt), g(ab + ex, rr - .1, zt)]; lo = [p[:2] + [zt - .55] for p in v]; l.add(v, [(0, 1, 2, 3)], c); l.add([lo[1], lo[2], v[2], v[1]], [(0, 1, 2, 3)], c * .92); l.add([lo[0], lo[1], v[1], v[0]], [(0, 1, 2, 3)], c * .8); l.add(lo, [(3, 2, 1, 0)], c * .7)
        if i % 2 == 0 and 2 < i < N - 2: am = (aa + ab) / 2; l.box((0, 0, 0), (.01, .01, .01), c, 0) if False else None; p = g(am, rr + W - .1, zt); l.tube([p, p[:2] + [zt + .72]], .05, WHITE, 6)
    for i in range(N + 1): aa, z, rr = helix(i / N); sv += [[cx + (rr - .3) * math.cos(aa), cy + (rr - .3) * math.sin(aa), z], [cx + (rr + W) * math.cos(aa), cy + (rr + W) * math.sin(aa), z], [cx + (rr + W) * math.cos(aa), cy + (rr + W) * math.sin(aa), z + 3.2]]
    for i in range(N): svf += [(i * 3, i * 3 + 1, i * 3 + 4, i * 3 + 3)] + ([(i * 3 + 1, i * 3 + 2, i * 3 + 5, i * 3 + 4)] if 5 < i < N - 1 else [])
    l.solid(sv, svf); l.tube([[cx + (helix(t)[2] + W - .1) * math.cos(helix(t)[0]), cy + (helix(t)[2] + W - .1) * math.sin(helix(t)[0]), helix(t)[1] + .78] for t in np.linspace(.03, .985, 90)], .06, C('#3d8d9c'), 6)
    zt = z0 + H; rt = 2.6; RG = 4.75; aa0 = a1; aa1 = a1 + TAU - 1.95; K = 40                                        # gallery: a ring with a gap where the stair comes up
    for i in range(K):
        a, b = aa0 + (aa1 - aa0) * i / K, aa0 + (aa1 - aa0) * (i + 1) / K; g = lambda t, rr, zz: [cx + rr * math.cos(t), cy + rr * math.sin(t), zz]; c = mix(C('#dccdb0'), WHITE, .3 * (i % 2)); l.add([g(a, rt - .3, zt), g(a, RG, zt), g(b, RG, zt), g(b, rt - .3, zt)], [(0, 1, 2, 3)], c); l.add([g(a, RG, zt - .4), g(b, RG, zt - .4), g(b, RG, zt), g(a, RG, zt)], [(0, 1, 2, 3)], WHITE); l.add([g(a, rt - .3, zt - .4), g(a, RG, zt - .4), g(b, RG, zt - .4), g(b, rt - .3, zt - .4)], [(3, 2, 1, 0)], STONE * .85)
        l.add([g(a, RG - .02, zt), g(b, RG - .02, zt), g(b, RG - .02, zt + .7), g(a, RG - .02, zt + .7)], [(0, 1, 2, 3)], WHITE); l.add([g(a, RG - .24, zt), g(b, RG - .24, zt), g(b, RG - .24, zt + .7), g(a, RG - .24, zt + .7)], [(3, 2, 1, 0)], CHALK); l.add([g(a, RG - .28, zt + .7), g(a, RG + .03, zt + .7), g(b, RG + .03, zt + .7), g(b, RG - .28, zt + .7)], [(0, 1, 2, 3)], C('#3d8d9c')); l.solid([g(a, 0, zt), g(a, RG, zt), g(b, RG, zt), g(a, RG - .2, zt), g(b, RG - .2, zt), g(b, RG - .2, zt + 3), g(a, RG - .2, zt + 3)], [(0, 1, 2), (3, 4, 5, 6)])
    l.lathe([(rt + .06, 0), (rt + .06, .14), (.01, .14)], C('#e3d6bd'), 24, (cx, cy, zt - .1)); l.solid([[cx + (rt + .4) * math.cos(t), cy + (rt + .4) * math.sin(t), zt] for t in np.arange(16) * TAU / 16], [tuple(range(16))])
    l.solid([[cx + (rt + .1) * math.cos(t), cy + (rt + .1) * math.sin(t), z] for z in (zt, zt + 3) for t in np.linspace(aa1, aa1 + 1.95 - .32, 9)], [(i, i + 1, i + 10, i + 9) for i in range(8)])
    for i in range(8):                                                                                               # pavilion
        a = i * TAU / 8 + TAU / 16; px, py = cx + 2.45 * math.cos(a), cy + 2.45 * math.sin(a); l.lathe([(.2, 0), (.2, .16), (.13, .22), (.12, 2.6), (.2, 2.72), (.22, 2.86)], WHITE, 10, (px, py, zt)); l.colbox((px, py, zt + 1), (.36, .36, 2))
        b = a + TAU / 8; p1, p2 = np.array([px, py]), np.array([cx + 2.45 * math.cos(b), cy + 2.45 * math.sin(b)]); mid = (p1 + p2) / 2; L = np.linalg.norm(p2 - p1)
        with l.at(mid[0], mid[1], zt, rz=math.atan2(*(p2 - p1)[::-1])): hw = L / 2; l.prism([(-hw, 3.4), (-hw, 2.7)] + [(-(hw - .18) * math.cos(t), 2.55 + .55 * math.sin(t)) for t in np.linspace(0, math.pi, 9)] + [(hw, 2.7), (hw, 3.4)], -.13, .13, CHALK); l.box((0, 0, 3.32), (L + .1, .36, .16), C('#3d8d9c'), .02)
    dome(l, cx, cy, zt + 3.36, 2.55)
    l.lathe([(.9, 0), (.8, .1), (.3, .2), (.2, .5), (.24, .55)], C('#c9933f'), 14, (cx, cy, zt)); l.colbox((cx, cy, zt + .5), (.9, .9, 1.2))
    for i in range(7):                                                                                               # the seven lamps, one arm each
        a = i * TAU / 7 - math.pi / 2; e = (cx + 1.15 * math.cos(a), cy + 1.15 * math.sin(a)); l.tube([(cx, cy, zt + .45), (cx + .6 * math.cos(a), cy + .6 * math.sin(a), zt + .62), (*e, zt + 1.0)], [.06, .045, .05], C('#c9933f'), 6); l.lathe([(.05, 0), (.22, .05), (.24, .1), (.2, .12)], C('#c9933f'), 10, (*e, zt + 1.0)); l.lathe([(.17, .1), (.23, .3), (.18, .52)], C('#86a6ac'), 7, (*e, zt + 1.0)); l.lathe([(.24, .5), (.14, .66), (.03, .78)], C('#c9933f'), 7, (*e, zt + 1.0)); l.mark(f'lamp{i}', *e, zt + 1.3)
    l.mark('lamproom', cx + 3.7 * math.cos(1.2), cy + 3.7 * math.sin(1.2), zt, 1.2); l.mark('towertop', cx, cy, zt + 1.6); l.mark('tower', cx, cy, z0)
    with house(l, -57.4, -23.6 + 1.6, 4.6, 3.6, 2.9, WHITE, z=1.4, rz=1.25, par=2) as h: door(l, -.9, 1.0, 2.0, h.f, INDIGO); window(l, 1.0, 1.0, .8, 1.1, h.f, INDIGO, pots=True)
    l.mark('sitti2', -57.2, -13.6, 1.4, 1.0); 
    for x, y in ((-54.6, -14.6), (-55.4, -20.0), (-54.9, -19.3), (-66.4, -12.6)): pot(l, x, y, 1.4, .34, plant=True)
    palm(l, -55.0, -22.8, 1.35, 5.4, (.9, -.6), sc=.92); laundry(l, (-59.6, -23.3, 3.6), (-65.6, -22.4, 3.7), 6); l.tube([(-65.6, -22.4, 1.3), (-65.6, -22.4, 3.8)], .05, WOOD, 6); lantern(l, -56.0, -19.4, 3.0, 1.4)

    # ------------------------------------------------------------------ the hill behind, and far houses
    def inside(x, y, e=0): return -19 - e < x < 18.8 + e and 38 < y < 85.5 + e                                        # the walled town has this ground to itself (pocket.py)
    def ground(x, y):
        k = 1 - float(smooth(20, 34, abs(x + .1))); y0 = y; y = y - 36 * k if y > 44 else y; return 4.6 + 15 * smooth(44, 92, y + 3 * math.sin(x * .07)) * (.75 + .25 * math.sin(x * .045 + 1)) + 9 * smooth(80, 130, y) + 2.0 * float(noise3([x, y, 0], .06, 2)) * smooth(46, 60, y) - 7.5 * smooth(44, 92, abs(x - 2)) * smooth(-10, 30, y) - 12 * smooth(80, 140, abs(x))
    def gcol(x, y): h = float(noise3([x, y, 0], .09, 4)); return mix(mix(C('#d9bd8c'), C('#cf9f7c'), smooth(-.4, .6, h)), C('#93a663'), smooth(.0, .55, float(noise3([x, y, 5], .05, 8))) * .8)
    X = np.linspace(-130, 134, 67); Y = np.linspace(26, 150, 32); vv = [[x, y, ground(x, y) - (3.4 if y < 48 and abs(x - 2) < 30 or inside(x, y, 2) else 0)] for x in X for y in Y]; f.add(vv, [(i * 32 + j, (i + 1) * 32 + j, (i + 1) * 32 + j + 1, i * 32 + j + 1) for i in range(66) for j in range(31)], np.array([gcol(x, y) for x in X for y in Y]))
    for s in (-1, 1):                                                                                                # rocky shore either side
        for i in range(46): t = i / 46; x = (36 if s > 0 else -34) + s * t * 62; y = 14 + 9 * math.sin(t * 5) * t + 10 * t + R(-2, 2); k = R(1.4, 3.4); f.blob((x, y, R(-.5, 1.0)), (k * 1.2, k, k * R(.6, 1.0)), mix(STONE, C('#c0937a'), R(0, .8)), 2, .34, sd=i + 99 * s, top=mix(SAND, C('#c9c08c'), R()))
        g = f; xs = np.linspace(34, 100, 20) * s; f.add([[x, y + (2.5 * math.sin(x * .21) + 1.5 * math.sin(x * .5) if j > 1 else 0) + (6 * (1 - abs(x) / 100) if j == 3 else 0), z * (1 - .35 * smooth(70, 100, abs(x)))] for x in xs for j, (y, z) in enumerate(((14, -1.4), (20, 1.5), (30, 2.6), (39, -1.8)))], [(i * 4 + j, (i + 1) * 4 + j, (i + 1) * 4 + j + 1, i * 4 + j + 1)[::s] for i in range(19) for j in range(3)], SAND)
    spots = []
    for i in range(400):
        x, y = R(-62, 64), R(50, 96)
        if all(abs(x - a) > 6.2 or abs(y - b) > 6.6 for a, b in spots) and len(spots) < 46:
            spots.append((x, y)); w, d, h = R(4.4, 6.6), R(4.4, 6), R(3.6, 7.4); z = ground(x, y) - .5; c = pick([WHITE, WHITE, PINK, APRI, CHALK, SKYW]); col = pick([TEAL, INDIGO, MADDER, SEAG, C('#8a5a3c')]); f, keep = du if inside(x, y, 4.5) else f, f
            with f.at(x, y, z, rz=R(-.25, .25)):
                f.box((0, 0, h / 2 - 1), (w, d, h + 2), c, .08, cell=3.5); parapet(f, w, d, h, c, 1, h=.4, step=1.5, near=False); n = int(w / 1.7)
                for j in range(int(h / 2.6)):
                    for k in range(n): P_ = arch(.75, 1.2, 5, x=-w / 2 + w * (k + .5) / n, z=.8 + j * 2.5); f.add([(a, -d / 2 - .02, b) for a, b in P_], [tuple(range(len(P_)))], mix(col, C('#31506a'), .45), glow=1. if R() < .55 else 0)
                t = R(); dome(f, 0, 0, h, w * .28, pick([C('#3fa39b'), C('#d9925f'), WHITE]), solid=False) if t < .25 else windtower(f, w * .18, d * .15, h, 1.6, R(2.6, 4), near=False) if t < .55 else None
            f = keep
    for i in range(11): x, y = R(-66, 68), R(50, 90); palm(du if inside(x, y, 3) else f, x, y, ground(x, y) - .3, R(5, 8), (R(-1, 1), R(-1, 1)), 9, dates=False, lf=8, scars=False)
    for i in range(30): x, y = R(-90, 92), R(48, 100); leaves(du if inside(x, y, 3) else f, (x, y, ground(x, y) + .5), (R(1.2, 2.4), R(1.2, 2.2), R(.9, 1.6)), mix(LEAF, OLIVE, R()), 40, .85)
    # ------------------------------------------------------------------ either side of the old town's gate (the gate itself is in pocket.py)
    seed(77)
    with house(u, -21.7, 43, 6.6, 7, 6.2, PINK, z=T) as h: door(u, 1.4, y=h.f, col=C('#8a4a7a')); window(u, -1.6, 1.1, 1, 1.4, h.f, TEAL, pots=True); rawshan(u, -.6, 3.1, 2.4, y=h.f, col=SEAG)
    with house(u, 6.2, 45, 12, 9, 6.0, WHITE, z=T, par=1) as h:                                                      # the bath house with its big dome
        door(u, 0, 1.8, 3.2, h.f, C('#2f7f93')); [window(u, i, 1.4, 1, 1.8, h.f, C('#2f7f93'), shut=False) for i in (-4.4, -2.5, 2.5, 4.4)]; dome(u, 0, 0, 6.0, 3.7); dome(u, -4.4, -2.4, 6, 1.2); dome(u, 4.4, -2.4, 6, 1.2)
        for i in range(-5, 6): u.box((i * 1.02, h.f - .02, 4.55), (.8, .05, .5), C('#4a9aac') if i % 2 else C('#e0b45c'), .01)
    with house(u, 15.85, 43.2, 6.8, 7, 7.4, SKYW, z=T) as h: door(u, 1.7, y=h.f, col=MADDER); rawshan(u, -1.2, 3.2, 2.6, y=h.f, col=INDIGO); window(u, 2.1, 3.7, .9, 1.4, h.f, INDIGO, pots=True); window(u, -1.4, 1.1, 1.1, 1.4, h.f, INDIGO); windtower(u, 1.6, 1.5, 7.4, 1.8, 4)
    for x0, x1, y0, y1, h in ((-25.4, -24.6, 40.2, 46, 4.8), (12.0, 12.6, 40.2, 46.4, 5.4), (19.1, 19.6, 40.2, 46, 4.8)): u.box(((x0 + x1) / 2, (y0 + y1) / 2, T + h / 2 - .4), (x1 - x0, y1 - y0, h + .8), mix(CHALK, STONE, .35), .02, cell=.95, blotch=.05, solid=True)
    for k in (q, r, u, l, f, m): P.update(k.pts)
    return [q, r, u, m, l, f], P

if __name__ == '__main__':
    reset(); t = time.time(); gs, P = build(); print('  built', round(time.time() - t, 1), 's', {g.name: g.n for g in gs}); lamps = sum((g.lamps for g in gs), []) + [[23.6, 10.0, 2.0, 2.2]]; obs = [to_object(g, lamps) for g in gs]
    if '-nobake' not in sys.argv: bake_ao(obs)
    cg = Geo('town')
    for g in gs:
        if g.cV: cg.cF += [tuple(i + cg.cn for i in f) for f in g.cF]; cg.cV += g.cV; cg.cn += g.cn_ if hasattr(g, 'cn_') else sum(len(v) for v in g.cV)
    col = collider(cg); col.hide_render = True; P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in lamps if l[3] != .8 and l[3] < 2]; P['_awn'] = sum((g.awn for g in gs), []); export('town', obs + [col, veil(gs, 'town_eye')], P); print('  done', round(time.time() - t, 1), 's')
    if '-look' in sys.argv:
        for o in bpy.data.objects:
            if o.name.endswith('_solid'): o.hide_render = True
        look(S + 'town1.jpg', (12, -30, 7), (0, 14, 6), 30); look(S + 'town2.jpg', (-24, -2, 3.2), (-8, 14, 4), 26); look(S + 'town3.jpg', (-36, -36, 8), (-60, -15, 9), 30); look(S + 'town4.jpg', (24, 27, 7.4), (-10, 36, 7), 26)
