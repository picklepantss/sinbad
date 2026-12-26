"""What stands behind Port Marjan: a few hundred plain houses climbing a hill, one palace that got all the gold, and the desert.

Ordinary houses are small, pale and crowded, and no two roofs are level. Only the palace shows off. Where the town stops, the sand starts.
Nobody can walk here. It is all for looking at, so every piece is as cheap as it can be and still cast a good shadow.
"""
from kit import *
HONEY, ROSE, PANE = C('#ecd8ae'), C('#dcb38a'), C('#46597c')

def inside(x, y, e=0): return -19 - e < x < 18.8 + e and 38 < y < 85.5 + e                                             # the walled town has this ground to itself (pocket.py)

def dunes(x, y):
    """Long backs and steep fronts, marching. Returns height 0..1, and which side of the crest this is."""
    s = (y * .021 + x * .006 + .42 * math.sin(x * .021 + y * .004) + .20 * math.sin(x * .047 - y * .012 + 1.3)) % 1; h = s / .70 if s < .70 else (1 - s) / .30; return h ** 1.25 * (.72 + .28 * math.sin(x * .031 + 2)), s >= .70

def ground(x, y):
    k = 1 - float(smooth(20, 34, abs(x + .1))); y0 = y; y = y - 36 * k if y > 44 else y
    z = 4.6 + 15 * smooth(44, 92, y + 3 * math.sin(x * .07)) * (.75 + .25 * math.sin(x * .045 + 1)) + 9 * smooth(80, 130, y) + 2.0 * float(noise3([x, y, 0], .06, 2)) * smooth(46, 60, y) - 7.5 * smooth(44, 92, abs(x - 2)) * smooth(-10, 30, y)
    wild = max(float(smooth(66, 96, abs(x - 1)) * smooth(50, 84, y0)), float(smooth(122, 160, y0))); return z + wild * (15 * dunes(x, y0)[0] + 9 * smooth(130, 230, y0) - 2) - 60 * smooth(225, 268, abs(x))

def desert(f):
    """The hill the town stands on, turning into sand on both sides and behind."""
    X = np.r_[np.linspace(-268, -132, 40)[:-1], np.linspace(-132, 134, 100), np.linspace(134, 270, 40)[1:]]; Y = np.r_[np.linspace(26, 150, 42), np.linspace(150, 262, 28)[1:]]; n = len(Y)
    def col(x, y):
        h = float(noise3([x, y, 0], .09, 4)); town = float(smooth(96, 70, abs(x - 1)) * smooth(128, 104, y)); d, lee = dunes(x, y); c = mix(mix(C('#dcb87c'), C('#d3a26c'), smooth(-.4, .6, h)), C('#b3a96f'), town * smooth(.1, .6, float(noise3([x, y, 5], .05, 8))) * .6); w = 1 - town
        return mix(c, mix(C('#efcf8c'), C('#c98f5c'), .85) if lee else mix(C('#dfb06c'), C('#f4d998'), d), w * .8)
    vv = [[x, y, ground(x, y) - (3.4 if y < 48 and abs(x - 2) < 30 or inside(x, y, 2) else 0)] for x in X for y in Y]
    f.add(vv, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(len(X) - 1) for j in range(n - 1)], np.array([col(x, y) for x in X for y in Y]), var=0)

def slab(g, c, size, col, *a, var=.03, **k):
    """A box as seen from a boat: four sides and a lid, twenty-eight corners in all."""
    (x, y, z), (a, b, e) = c, [q / 2 for q in size]; hi = mix(col, WHITE, .16)
    for u, v in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        p = [(x + (u * a if u else s * -v * a), y + (v * b if v else s * u * b)) for s in (-1, 1)]; g.add([(*q, z + h_ * e) for h_ in (-1, .2, 1) for q in p], [(0, 1, 3, 2), (2, 3, 5, 4)], np.array([col, col, col, col, hi, hi]), var=var)
    g.add([(x - a, y - b, z + e), (x + a, y - b, z + e), (x + a, y + b, z + e), (x - a, y + b, z + e)], [(0, 1, 2, 3)], hi, var=.02)

def dwelling(g, w, d, h, c, near, dx=None):
    """One plain house: a box of sun-dried clay, a lip round the roof, two or three holes for windows. That's all it needs to be."""
    t, L = .22, R(.28, .5); body = g.box if near else functools.partial(slab, g)
    body((0, 0, h / 2 - 1.4), (w, d, h + 2.8), c, .05, cell=3.2, var=.035)
    for sx, sy, ww, dd in ((0, -1, w, t), (0, 1, w, t), (-1, 0, t, d - 2 * t), (1, 0, t, d - 2 * t)): slab(g, (sx * (w - t) / 2, sy * (d - t) / 2, h + L / 2), (ww, dd, L), c, var=.02) if not near else g.box((sx * (w - t) / 2, sy * (d - t) / 2, h + L / 2 - .02), (ww, dd, L), c, .03, cell=9, var=.02)
    def hole(x, z, a, b):
        P = keel(a, b, 5, x, z); g.add([(p, -.02, q) for p, q in P], [tuple(range(len(P)))], PANE, glow=1. if R() < (.42 if dx is None else .8) else 0, var=0, blotch=0)
        if dx is not None: [g.box((x + a * k, -.03, z + b * .44), (.045, .05, b * .88), DARKW, 0, cell=9) for k in (-.25, 0, .25)]; [g.box((x, -.035, z + b * k), (a, .05, .045), DARKW, 0, cell=9) for k in (.28, .58)]
        if near: g.box((x, -.07, z - .05), (a + .22, .16, .08), mix(c, WHITE, .3), 0, cell=9)
    for face, L_, lit in ((0, w, 1), (1, d, 1), (-1, d, 1)):
        with g.at(math.sin(face * math.pi / 2) * w / 2, -math.cos(face * math.pi / 2) * d / 2, 0, rz=face * math.pi / 2):
            m = max(1, int(L_ / 1.9))
            for fl in range(max(1, int((h - .6) / 2.4))):
                for k in range(m):
                    if R() < (.72 if face == 0 else .4): hx, hz, a, b = -L_ / 2 + L_ * (k + .5) / m + R(-.2, .2), h - 1.75 - fl * 2.4 + R(-.15, .15), R(.42, .62), R(.75, 1.05); face == 0 and dx is not None and hz < 2.7 and abs(hx - dx) < 1.15 or hole(hx, hz, a, b)
            if R() < .45: worn(g, R(-.32, .32) * L_, R(.25, .75) * h, 0, R(.5, .9), c)
    q = R()
    if q < .10: g.lathe([(min(w, d) * .36, 0), (min(w, d) * .36, .3)] + [(min(w, d) * .36 * math.cos(a), .3 + min(w, d) * .34 * math.sin(a)) for a in np.linspace(.1, 1.54, 6)], mix(c, WHITE, .35), 14, (0, 0, h))                      # a whitewashed bubble
    elif q < .20: windtower(g, w * .16, d * .12, h, 1.3, R(1.9, 3.0), near=False)
    elif q < .32: a, b = w * R(.28, .40), d * R(.28, .40); g.box((w * .18, d * .15, h + .9), (a * 1.3, b * 1.3, 1.9), mix(c, SAND, .2), .04, cell=9)                          # the room at the top of the stairs
    elif q < .44: k = pick(CLOTH); g.add([(-w * .4, -d * .3, h + 1.7), (w * .3, -d * .3, h + 1.6), (w * .3, d * .3, h + 2.1), (-w * .4, d * .3, h + 2.2)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(k, SAND, .25), sway=.1); [g.box((sx * w * .33 - w * .05, sy * d * .29, h + .9), (.07, .07, 1.8), WOOD, 0, cell=9) for sx in (-1, 1) for sy in (-1, 1)]
    elif q < .54:
        for sx in (-1, 1): g.box((sx * w * .40, -d * .1, h + .8), (.07, .07, 1.7), WOOD, 0, cell=9)                   # washing
        g.box((0, -d * .1, h + 1.56), (w * .8, .03, .03), DARKW, 0, cell=9)
        for k in range(3): x0, x1, z0 = -w * .32 + k * w * .22, -w * .32 + k * w * .22 + w * R(.13, .18), h + 1.56 - R(.6, 1.0); g.add([(x0, -d * .1, h + 1.57), (x1, -d * .1, h + 1.57), (x1, -d * .1, z0), (x0, -d * .1, z0 + .04)], [(0, 1, 2, 3), (3, 2, 1, 0)], pick(CLOTH), sway=.2)

def crowd(f):
    """The houses nobody has counted. Shoulder to shoulder, each row standing on the hats of the one in front."""
    seed(1975); n = 0; y = 50.5; row = 0
    while y < 103:
        x = -70 + R(0, 3); edge = 70 - max(0, (y - 74)) * .55 + 4 * math.sin(row * 2.1)
        while x < edge:
            w, d, h = R(2.9, 5.2), R(4.4, 5.6), R(2.7, 5.4) + (R(1.2, 2.6) if R() < .14 else 0); cx, cy = x + w / 2, y + R(-.9, .9); x += w + (R(1.0, 2.6) if R() < .20 else R(.02, .22))
            if cx < -edge or inside(cx, cy, 3.4) or (cx - 3) ** 2 + (cy - 112) ** 2 < 24 ** 2: continue
            c = mix(pick([LIME, LIME, HONEY, CHALK, CHALK, mix(LIME, PINK, .45), mix(LIME, APRI, .6)]), SAND, R(0, .30))
            with f.at(cx, cy, ground(cx, cy), rz=R(-.07, .07)): dwelling(f, w, d, h, c, abs(cx) < 44 and y < 74)
            n += 1
        y += R(4.9, 5.7); row += 1
    return n

@own
def neighbours(f, T):
    """And the ones on either side of the upper square, whose front doors open on to it. Low at the sea end, so the sea still gets in."""
    seed(41); n = 0
    for side, x0, x1 in ((-1, 24.15, 62), (1, 28.05, 64)):
        x = x0; col = 0
        while x < x1:
            d = R(4.3, 5.2); y = 26.6 + (R(0, 2.4) if col else 0); end = (39.4 if side < 0 else 40.4) if col < 1 else 49.5
            while y < end - 2.4:
                w = min(R(3.2, 5.0), end - y); h = R(2.7, 3.5) if y < 30 else R(3.2, 5.6); cx, cy = side * (x + d / 2), y + w / 2; y += w + (R(.9, 1.6) if R() < .16 else R(.02, .16)); c = mix(pick([LIME, LIME, HONEY, CHALK, CHALK, mix(LIME, PINK, .45), mix(LIME, APRI, .6)]), SAND, R(0, .30))
                with f.at(cx, cy, T if col < 1 else max(ground(cx, cy), T - 1.2) if x < 45 else ground(cx, cy), rz=-side * math.pi / 2 + R(-.03, .03)): q = R(-1, 1) * (w / 2 - 1.1); dwelling(f, w, d, h, c, col < 2, None if col else q); col or door(f, q, 1.05, 2.0, y=-d / 2, col=pick([MADDER, TEAL, C('#6f4a34'), INDIGO])); col or lantern(f, q + (.95 if q < 0 else -.95), -d / 2 - .28, 2.25, 1.1, cord=.3)
                if col < 1: f.colbox((cx, cy, T + h / 2 - .5), (d, w + .3, h + 1))
                n += 1
            x += d + (R(.1, .3) if col != 1 else R(1.4, 2.0)); col += 1
    return n

def palace(g, x, y, z):
    """Where the Sultan lives, presumably. Nobody in Port Marjan has ever been asked in. Round, because nobody told the builder to stop."""
    hi = mix(HONEY, WHITE, .35); gilt = C('#dfa53e')
    def ball(px, py, pz, r, col, seg=14):                                                                            # a small dome on a drum, without the trimmings
        g.lathe([(r * 1.06, 0), (r * 1.06, .14 * r), (r * .94, .16 * r), (r * .94, .5 * r), (r * 1.06, .54 * r), (r * 1.14, .84 * r), (r * 1.06, 1.14 * r), (r * .8, 1.46 * r), (r * .42, 1.76 * r), (r * .1, 2.02 * r), (r * .05, 2.5 * r), (.01, 2.7 * r)], np.array([hi, hi, HONEY, HONEY, mix(col, WOOD, .25), col, mix(col, WHITE, .12), mix(col, WHITE, .28), mix(col, WHITE, .4), GOLD, GOLD, GOLD]), seg, (px, py, pz))
    def teeth(r, zz, n, col, a0=0, a1=TAU):
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n; s = r * (a1 - a0) / n * .33
            with g.at(math.sin(a) * r, -math.cos(a) * r, zz, rz=a): g.prism([(-s, -.1), (s, -.1), (s, .42), (0, .95), (-s, .42)], 0, .35, col, hi)
    def ring(r, n, w, h, zz, a0, a1, lit=.8, rim=.22):
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n
            with g.at(math.sin(a) * r, -math.cos(a) * r, zz, rz=a): P = keel(w, h, 9); g.add([(p, -.10, q) for p, q in P], [tuple(range(len(P)))], PANE, glow=1 if R() < lit else 0, var=0, blotch=0); alfiz(g, w, h, -.06, hi, 0, 0, rim, .16)
    def tower(a, dist, r, h, col, base=0, wins=5):
        px, py = dist * math.sin(a), -dist * math.cos(a); c = mix(HONEY, ROSE, R(0, .45))
        g.lathe([(r * 1.12, -7), (r * 1.06, 0), (r, h * .5), (r * .98, h - 1.5), (r * 1.2, h - .9), (r * 1.22, h - .15), (r * 1.22, h), (r * .9, h)], np.array([c * .94, c, c, c, hi, hi, hi, c]), 16, (px, py, base))
        with g.at(px, py, base):
            for i in range(wins):
                q = a * .4 + (i - (wins - 1) / 2) * .62
                with g.at(math.sin(q) * r, -math.cos(q) * r, h * .58 + 1.1 * (i % 2), rz=q): P = keel(.62, 1.5, 6); g.add([(u, -.07, v) for u, v in P], [tuple(range(len(P)))], PANE, glow=1 if R() < .7 else 0, var=0, blotch=0)
        ball(px, py, base + h, r * .88, col)
    seed(1001)
    with g.at(x, y, z):
        for r, z0, h, n, w, wh, zz in ((16.5, 0, 9.5, 14, 1.9, 4.0, 3.6), (11.8, 9.5, 7.0, 11, 1.6, 3.4, 1.9), (7.6, 16.5, 5.2, 9, 1.3, 2.7, 1.3)):                       # three drums, like a cake somebody important ordered
            g.lathe([(r * 1.05, z0 - (9 if z0 == 0 else .2)), (r * 1.01, z0 + h * .3), (r, z0 + h - 1.5)], np.array([HONEY * .93, HONEY, HONEY]), 44, (0, 0, 0)); g.lathe([(r, z0 + h - 1.5), (r + .5, z0 + h - .9), (r + .5, z0 + h), (r - .8, z0 + h), (0, z0 + h + .02)], np.array([hi, hi, hi, HONEY, HONEY]), 44)
            g.lathe([(r * 1.012, z0 + h - 2.05), (r * 1.012, z0 + h - 1.62)], ROSE, 44); teeth(r + .15, z0 + h, int(r * 3.0), hi, -2.0, 2.0); ring(r * 1.004, n, w, wh, z0 + zz - .4, -1.75, 1.75)
        dome(g, 0, 0, 21.6, 6.2, gilt, ribs=22, solid=False, tall=1.02)
        for a, dist, r, h, c in ((-1.52, 16.8, 2.5, 13, gilt), (-.98, 17.2, 2.1, 10.8, HONEY), (.98, 17.2, 2.1, 11.6, HONEY), (1.50, 16.6, 2.9, 17.5, gilt)): tower(a, dist, r, h, c)
        for a, dist, r, h, c in ((-1.25, 11.6, 1.8, 7.6, gilt), (-.52, 12.2, 1.35, 6.2, HONEY), (.52, 12.2, 1.35, 6.2, HONEY), (1.2, 11.4, 1.6, 9.8, gilt)): tower(a, dist, r, h, c, 9.5, 3)
        tower(2.3, 9.0, 1.5, 17, gilt, 12, 3); [ball(6.4 * math.sin(a), -6.4 * math.cos(a), 21.6, 1.15, c) for a, c in ((-1.3, gilt), (-.66, HONEY), (.66, HONEY), (1.3, gilt))]
        with g.at(0, -16.6, 0):                                                                                       # the gate, which is mostly for being looked down from
            g.box((0, -.4, 5.0), (9.2, 4.4, 17), HONEY, .12, cell=4); P = keel(4.8, 9.2, 14, 0, .2); g.add([(p, -2.64, q) for p, q in P], [tuple(range(len(P)))], PANE, glow=1, var=0); alfiz(g, 4.8, 9.2, -2.62, hi, 0, .2, 1.2, .34, tile=LAPIS); g.box((0, -2.66, 12.35), (8.6, .16, .9), LAPIS, .02, cell=9)
            for i in range(9): q = -3.8 + i * .95; g.add([(q - .26, -2.76, 12.35), (q, -2.76, 12.05), (q + .26, -2.76, 12.35), (q, -2.76, 12.65)], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0, blotch=0)
            for i in range(8): q = -4.1 + i * 1.17; g.prism([(q - .38, 13.4), (q + .38, 13.4), (q + .38, 13.9), (q, 14.5), (q - .38, 13.9)], -2.5, -2.1, hi, hi)
            for s in (-1, 1): g.lathe([(1.4, -7), (1.3, 13.2), (1.6, 13.8), (1.6, 14.6), (1.1, 14.6)], np.array([HONEY * .94, HONEY, hi, hi, hi]), 14, (s * 5.0, -1.6, 0)); ball(s * 5.0, -1.6, 14.6, 1.25, gilt)
    for i in range(26):                                                                                               # the only garden in sight, and it is behind a wall
        a = R(-1.7, 1.7); q = R(20, 25); px, py = x + q * math.sin(a), y - q * math.cos(a)
        if not inside(px, py, 1.5): palm(g, px, py, ground(px, py) - .3, R(5.5, 9), (R(-1, 1), R(-1, 1)), 9, dates=False, lf=8, scars=False) if i % 2 else leaves(g, (px, py, ground(px, py) + .7), (R(1.6, 2.6), R(1.6, 2.4), R(1.2, 2.0)), mix(LEAF, DEEP, R(.1, .5)), 46, .8)

def skyline(f):
    desert(f); n = crowd(f); palace(f, 3, 112, 13.5); seed(12)
    for x, y, h, r in ((-33, 60, 21, 1.2), (52, 78, 20, 1.2)): spire(f, x, y, ground(x, y) - 1, h, r)
    for i in range(26): x, y = R(-72, 74), R(49, 100); inside(x, y, 3) or palm(f, x, y, ground(x, y) - .3, R(5, 8.5), (R(-1, 1), R(-1, 1)), 9, dates=False, lf=8, scars=False)
    for i in range(14): x, y = pick([-1, 1]) * R(74, 104), R(56, 74); palm(f, x, y, ground(x, y) - .3, R(4.5, 7.5), (R(-1.4, 1.4), R(-1, 1)), 9, dates=False, lf=8, scars=False)                                                # the last of the green
    for i in range(25):                                                                                               # the way the camels go, along the crest, out and out of sight
        t = i / 24; x = -96 - 118 * t; y = 104 + 30 * t + 6 * math.sin(t * 7); f.mark(f'trail{i}', x, y, max(ground(x + a, y + b) for a in (-2, 0, 2) for b in (-2, 0, 2)) - .3)
    return n
