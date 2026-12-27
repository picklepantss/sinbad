"""What stands round Port Marjan: two old quarters of plain houses climbing the hill, and one palace that got all the gold.

Ordinary houses are small, pale and crowded, and no two roofs are level. Only the palace shows off. Where the town stops, the sand starts (land.py),
and there is nothing in between to stop you going there. All of it can be walked in.
"""
from kit import *
import land
HONEY, ROSE, PANE = C('#ecd8ae'), C('#dcb38a'), C('#46597c')

def inside(x, y, e=0): return -19 - e < x < 18.8 + e and 38 < y < 85.5 + e                                             # the walled town has this ground to itself (pocket.py)
def ground(x, y): return land.at(x, -y)                                                                                 # the one sheet of ground everything stands on (land.py)
def off(P, x, y):
    """How far (x, y) is from a line of points."""
    best = 1e9
    for (ax, ay), (bx, by) in zip(P[:-1], P[1:]): L = (bx - ax) ** 2 + (by - ay) ** 2; t = min(1, max(0, ((x - ax) * (bx - ax) + (y - ay) * (by - ay)) / L)); best = min(best, math.hypot(ax + (bx - ax) * t - x, ay + (by - ay) * t - y))
    return best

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
        if dx is not None: [g.add([(x + p - q, -.045, z + r), (x + p + q, -.045, z + r), (x + p + q, -.045, z + s), (x + p - q, -.045, z + s)], [(0, 1, 2, 3)], DARKW, var=.02, blotch=0) for p, q, r, s in [(a * k, .024, .02, b * (1.18 if k == 0 else .98)) for k in (-.25, 0, .25)] + [(0, a * .5, b * k - .022, b * k + .022) for k in (.28, .58)]]
        if near: g.box((x, -.07, z - .05), (a + .22, .16, .08), mix(c, WHITE, .3), 0, cell=9)
    for face, L_, lit in ((0, w, 1), (1, d, 1), (-1, d, 1)) + (((2, w, 1),) if dx is not None else ()):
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

TONES = [LIME, LIME, HONEY, CHALK, CHALK, mix(LIME, PINK, .45), mix(LIME, APRI, .6)]
LANE = [(x, -z) for x, z in land.WAYS['lane w'][0]]; RAHBA = (-25.2, 68.6, 4.3)
LANES = [(LANE, 1.95), ([(-31.4, 62.2), (-64, 62.2)], 1.2), ([(-28.4, 78.9), (-64, 78.9)], 1.2), ([(-30.8, 68.6), RAHBA[:2]], 1.7), ([(50.2, 74), (50.2, 99)], 1.25)]
SPIRES = [(-45.5, 70.6, 21, 1.2), (56.5, 85.4, 20, 1.2)]
def clear(x, y): return all(off(P, x, y) > w for P, w in LANES) and math.hypot(x - RAHBA[0], y - RAHBA[1]) > RAHBA[2] and all(math.hypot(x - a, y - b) > 2.1 for a, b, _, _ in SPIRES)

def quarter(g):
    """The old quarters, either side: blank walls, high windows, and lanes just wide enough for a camel and a remark. You can go anywhere in them. There is nothing to find but shade."""
    seed(1975); n = 0; rows = [(y, d, -57 + 3.5 * math.sin(y * .41), min(-17.55 if y < 84 else -15.4, 0)) for y, d in ((48.75, 4.7), (53.7, 4.8), (58.6, 4.6), (65.9, 4.9), (70.9, 4.8), (75.5, 4.2), (82.6, 4.8), (87.5, 4.7), (92.3, 4.5))] + [(y, d, 38.6 + 1.2 * math.sin(y), 62.5 - 2.5 * math.sin(y * .7)) for y, d in ((80.4, 4.7), (85.4, 4.8), (90.3, 4.6))]
    for y, d, x0, x1 in rows:
        X = np.arange(x0, x1, .1); ok = [all(clear(x, yy) for yy in np.linspace(y - d / 2 - .1, y + d / 2 + .1, 7)) for x in X]; i = 0
        while i < len(X):
            if not ok[i]: i += 1; continue
            j = i
            while j < len(X) and ok[j]: j += 1
            a, L = X[i], X[j - 1] - X[i]; i = j
            if L < 2.4: continue
            m = max(1, round(L / R(3.7, 4.5))); W = np.array([R(.8, 1.25) for _ in range(m)]); W *= L / W.sum()
            for w in W:
                cx, cy = a + w / 2, y + R(-.22, .22); a += w; h = R(2.9, 5.0) + (R(1.0, 2.2) if R() < .16 else 0); c = mix(pick(TONES), SAND, R(0, .30))
                with g.at(cx, cy, ground(cx, cy), rz=R(-.03, .03)): dwelling(g, w - .03, d, h, c, True, 99); g.colbox((0, 0, h / 2 - 1), (w + .06, d, h + 2))
                n += 1
    for x, y, w, d, h in ((-27.5, 43.3, 3.9, 5.6, 4.1), (-49.0, 44.0, 5.6, 5.0, 3.6)):                                  # two that the rows leave out
        with g.at(x, y, ground(x, y - 2), rz=0): dwelling(g, w, d, h, mix(pick(TONES), SAND, R(0, .3)), True, 99); g.colbox((0, 0, h / 2 - 1), (w, d, h + 2))
    for x, y, h, r in SPIRES: z = ground(x, y) - .4; spire(g, x, y, z, h, r); g.colbox((x, y, z + 5), (2.4, 2.4, 14))
    # an arch at the bottom of the lane, so that you know it is one; lamps where somebody always forgets the step; one line of washing for each alley
    import pocket; c = mix(LIME, SAND, .2); z = ground(-31.75, 45.4) - .1
    with g.at(-31.75, 45.4, z): pocket.archwall(g, -2.5, 2.4, -.6, 4.3, 2.7, 3.3, -.4, .4, c); g.box((0, 0, 4.34), (5.0, 1.0, .16), mix(c, WHITE, .4), .03, cell=2.); lantern(g, 0, -.1, 2.75, 1.35, cord=.4)
    for x, y, a in ((-33.9, 51.5, 0), (-30.4, 57.0, math.pi), (-33.9, 65.0, 0), (-28.8, 72.6, math.pi), (-29.5, 83.0, 0), (-40.5, 61.2, math.pi / 2), (-39.0, 77.9, math.pi / 2), (-22.6, 72.6, -math.pi / 2)): z = ground(x, y); lantern(g, x, y, z + 2.35, 1.3, cord=.3); g.tube([(x - .32 * math.cos(a), y - .32 * math.sin(a), z + 2.78), (x, y, z + 2.74)], .022, DARKW, 5)
    laundry(g, (-38.4, 61.0, ground(-38, 62) + 3.0), (-38.0, 63.4, ground(-38, 62) + 3.2), 4, .2); laundry(g, (-44.4, 77.7, ground(-44, 79) + 3.0), (-44.2, 80.1, ground(-44, 79) + 3.1), 4, .2)
    oldtree(g, *RAHBA[:2], ground(*RAHBA[:2]))
    for x, y, r in ((-28.4, 65.6, .36), (-22.2, 65.5, .30), (-33.4, 47.4, .34), (-29.9, 53.4, .28), (-31.4, 69.9, .32)): pot(g, x, y, ground(x, y), r, plant=True)
    return n

@own
def oldtree(g, x, y, z):
    """The one they built the houses round. A seat runs all the way about it, worn by three hundred years of grandmothers."""
    tr = mix(WOOD, STONE, .5); g.lathe([(1.75, -.4), (1.75, .40), (1.62, .45), (1.15, .45), (1.10, .30), (.02, .30)], mix(CHALK, SAND, .3), 16, (x, y, z)); g.colbox((x, y, z + .2), (3.0, 3.0, .5)); g.colbox((x, y, z + 1.5), (.85, .85, 3))
    g.tube([(x, y, z + .2), (x + .12, y, z + 1.3), (x - .10, y + .15, z + 2.4), (x + .15, y, z + 3.5)], [.55, .38, .34, .26], tr, 10)
    for a, ln, up in ((.4, 2.4, 1.3), (1.8, 2.2, 1.7), (3.1, 2.7, 1.2), (4.5, 2.3, 1.6), (5.5, 1.8, 2.1)): g.tube([(x, y, z + 2.5), (x + math.cos(a) * ln * .5, y + math.sin(a) * ln * .5, z + 2.7 + up * .7), (x + math.cos(a) * ln, y + math.sin(a) * ln, z + 2.8 + up)], [.22, .15, .07], tr, 7)
    for a, d, h, s in ((.4, 2.5, 4.4, 1.7), (1.8, 2.4, 4.7, 1.6), (3.1, 2.8, 4.2, 1.8), (4.5, 2.4, 4.6, 1.6), (0, .2, 5.7, 1.9), (5.6, 1.5, 5.3, 1.5), (2.5, 1.4, 5.4, 1.5)): leaves(g, (x + math.cos(a) * d, y + math.sin(a) * d, z + h), (s, s, s * .62), C('#6a9a4e'), 120, .44)

DOORS = [(-36.75, 43.55, 5.3, 4.9, 3.9, 0, -.9, MADDER), (-42.85, 43.7, 5.4, 4.7, 4.6, 0, 1.0, TEAL), (-26.7, 38.15, 4.3, 5.1, 3.6, math.pi / 2, .6, C('#6f4a34')), (30.6, 30.3, 3.9, 5.0, 3.4, -math.pi / 2, -.6, INDIGO), (30.6, 34.25, 3.95, 5.0, 4.8, -math.pi / 2, .7, TEAL), (30.6, 38.25, 3.95, 5.0, 4.2, -math.pi / 2, -.5, MADDER)]
@own
def neighbours(g, T):
    """The houses with front doors, either side of the square and along the street out to the well: Yasin, Huda, Siraj; Hanan; and Sabir, who has two."""
    for x, y, w, d, h, rz, q, col in DOORS:
        fx, fy = x + math.sin(rz) * (d / 2 + .5), y - math.cos(rz) * (d / 2 + .5); z = T if abs(x) < 34 else ground(fx, fy) + .03
        with g.at(x, y, z, rz=rz):
            dwelling(g, w, d, h, mix(pick(TONES), SAND, R(0, .25)), True, q); door(g, q, 1.05, 2.0, y=-d / 2, col=col); lantern(g, q + (.95 if q < 0 else -.95), -d / 2 - .28, 2.25, 1.1, cord=.3); g.colbox((0, 0, h / 2 - .5), (w + .04, d, h + 1))
            if abs(x) > 34: g.box((q, -d / 2 - .45, -.10), (1.7, .9, .26), mix(STONE, WHITE, .35), .04, cell=1.); g.colbox((q, -d / 2 - .45, -.10), (1.7, .9, .26))

def palace(g, x, y, z):
    """Where the Sultan lives, presumably. Round, because nobody told the builder to stop. Its front door is in hill.py."""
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
    with g.at(x, y, z, sc=1.12):
        for r, z0, h, n, w, wh, zz in ((16.5, 0, 9.5, 14, 1.9, 4.0, 3.6), (11.8, 9.5, 7.0, 11, 1.6, 3.4, 1.9), (7.6, 16.5, 5.2, 9, 1.3, 2.7, 1.3)):                       # three drums, like a cake somebody important ordered
            gap = .24 if z0 == 0 else 0; g.lathe([(r * 1.05, z0 - (9 if z0 == 0 else .2)), (r * 1.01, z0 + h * .3), (r, z0 + h - 1.5)], np.array([HONEY * .93, HONEY, HONEY]), 44, (0, 0, 0), a0=-math.pi / 2 + gap, a1=1.5 * math.pi - gap);         # the bottom one has a hole in it for the front door g.lathe([(r, z0 + h - 1.5), (r + .5, z0 + h - .9), (r + .5, z0 + h), (r - .8, z0 + h), (0, z0 + h + .02)], np.array([hi, hi, hi, HONEY, HONEY]), 44)
            g.lathe([(r * 1.012, z0 + h - 2.05), (r * 1.012, z0 + h - 1.62)], ROSE, 44); teeth(r + .15, z0 + h, int(r * 3.0), hi, -2.0, 2.0); ring(r * 1.004, n, w, wh, z0 + zz - .4, -1.75, 1.75)
        dome(g, 0, 0, 21.6, 6.2, gilt, ribs=22, solid=False, tall=1.02)
        for a, dist, r, h, c in ((-1.52, 16.8, 2.5, 13, gilt), (-.98, 17.2, 2.1, 10.8, HONEY), (.98, 17.2, 2.1, 11.6, HONEY), (1.50, 16.6, 2.9, 17.5, gilt)): tower(a, dist, r, h, c)
        for a, dist, r, h, c in ((-1.25, 11.6, 1.8, 7.6, gilt), (-.52, 12.2, 1.35, 6.2, HONEY), (.52, 12.2, 1.35, 6.2, HONEY), (1.2, 11.4, 1.6, 9.8, gilt)): tower(a, dist, r, h, c, 9.5, 3)
        tower(2.3, 9.0, 1.5, 17, gilt, 12, 3); [ball(6.4 * math.sin(a), -6.4 * math.cos(a), 21.6, 1.15, c) for a, c in ((-1.3, gilt), (-.66, HONEY), (.66, HONEY), (1.3, gilt))]
    import lib; dice = lib.rng; behind(g, x, y, z, hi, teeth, ring, tower, gilt); lib.rng = dice                       # (the garden below still gets the dice it always had)
    for i in range(26):                                                                                               # the only garden in sight, and it is behind a wall
        a = R(-1.9, 1.9); q = R(21, 27); px, py = x + q * math.sin(a), y - q * math.cos(a)
        if py > 107.6 and not inside(px, py, 1.5): palm(g, px, py, ground(px, py) - .3, R(5.5, 9), (R(-1, 1), R(-1, 1)), 9, dates=False, lf=8, scars=False) if i % 2 else leaves(g, (px, py, ground(px, py) + .7), (R(1.6, 2.6), R(1.6, 2.4), R(1.2, 2.0)), mix(LEAF, DEEP, R(.1, .5)), 46, .8)

def behind(g, x, y, z, hi, teeth, ring, tower, gilt):
    """The back of the palace. For as long as nobody could walk round it, there wasn't one. Now there are windows, and out of the middle one hangs somebody's evening."""
    seed(1002); b0, b1 = 1.86, TAU - 1.86; edge = lambda r: r * 1.004
    with g.at(x, y, z, sc=1.12):
        for r, z0, h, n, w, wh, zz in ((16.5, 0, 9.5, 11, 1.9, 4.0, 3.6), (11.8, 9.5, 7.0, 9, 1.6, 3.4, 1.9), (7.6, 16.5, 5.2, 7, 1.3, 2.7, 1.3)):
            ring(edge(r), n, w, wh, z0 + zz - .4, b0, b1, .45); teeth(r + .15, z0 + h, int(r * 3.0 * (TAU - 4) / 4), hi, 2.0, TAU - 2.0)
            for i in range(n + 1):                                                                                    # flat pillars between them, so that the sun has something to do
                a = b0 + (b1 - b0) * i / n
                with g.at(math.sin(a) * r, -math.cos(a) * r, 0, rz=a): g.prism([(-.30, z0 - .2), (.30, z0 - .2), (.26, z0 + h - 2.1), (-.26, z0 + h - 2.1)], -.20, .30, HONEY, hi) if z0 else [g.add([(s * .34, -.70, -2), (s * .34, .2, -2), (s * .27, .2, h - 2.1), (s * .27, -.22, h - 2.1)], [(0, 1, 2, 3)[::s]], HONEY * .95) for s in (-1, 1)] + [g.add([(-.34, -.70, -2), (.34, -.70, -2), (.27, -.22, h - 2.1), (-.27, -.22, h - 2.1)], [(0, 1, 2, 3)], hi)]
        g.lathe([(16.5 * 1.075, -3), (16.5 * 1.07, .35), (16.5 * 1.04, .62)], np.array([mix(STONE, HONEY, .5), mix(STONE, HONEY, .4), hi]), 30, (0, 0, 0), a0=b0 - math.pi / 2, a1=b1 - math.pi / 2)
        for a, r, h in ((2.42, 1.95, 11.4), (-2.42, 1.95, 12.6)): tower(a, 16.9, r, h, gilt if a < 0 else HONEY)
        with g.at(0, edge(16.5), 3.2, rz=math.pi):                                                                    # the middle window: open, and left by in a hurry
            K = keel(1.9, 4.0, 9); g.add([(p, -.106, q) for p, q in K], [tuple(range(len(K)))], PANE, glow=1, var=0, blotch=0)
            for s in (-1, 1):
                with g.at(s * 1.08, -.16, 0, rz=-s * .75): g.box((s * .43, 0, 1.42), (.84, .06, 2.7), MADDER, .02, cell=.6); [g.box((s * .43, y_, u), (.74, .05, .12), mix(MADDER, WOOD, .5), .01, cell=9) for u in (.45, 1.42, 2.4) for y_ in (-.045, .045)]
            g.box((0, -.26, -.10), (2.5, .46, .17), hi, .03, cell=.6); g.tube([(-.86, -.20, .28), (.86, -.20, .28)], .05, WOOD, 7); P = [(.10, -.24, .28), (.12, -.56, .02)]; dye = [C('#f0e4c8'), C('#b5404a'), C('#e8c060'), C('#3f6fa0'), C('#e9d3b4')]
            top, foot = np.array((.12, -.56, .02)), np.array((.02, -1.36, -3.92)); g.tube([P[0], (.11, -.50, .22), P[1]], .075, dye[0], 8)
            for i, c in enumerate(dye):
                a, b = top + (foot - top) * i / 5, top + (foot - top) * (i + 1) / 5; q = [a + (b - a) * u + [.05 * math.sin(i * 2.1 + u * 3.1) * math.sin(u * math.pi), -.05 * math.sin(u * math.pi), 0] for u in np.linspace(0, 1, 8)]
                g.tube(q, [.07, .135, .195, .22, .215, .18, .125, .07], c, 9, squash=.62); g.blob(tuple(b), .115, mix(c, dye[(i + 1) % 5], .5), 2, .05)
                for s in (-1, 1): e = b + [s * .05, -.03, 0]; k = R(.24, .34); g.add([e, e + [s * k, -.06, R(-.02, .10)], e + [s * k * .72, -.05, -R(.13, .20)]], [(0, 1, 2)], dye[(i + (s > 0)) % 5]); g.add([e, e + [s * k, -.055, R(-.02, .10)], e + [s * k * .72, -.045, -R(.13, .20)]], [(0, 2, 1)], dye[(i + (s > 0)) % 5] * .9)
    P = lambda r, u: (x, y + r, u); g.mark('sheets', *P(20.55, ground(x, y + 20.55)), 0); g.mark('sill', *P(19.1, z + 3.2 * 1.12), 0)

def skyline(f):
    palace(f, 3, 127.5, 12.4)
    # you can walk all the way round it
    P = lambda a, r, z: [3 + r * math.sin(a), 127.5 - r * math.cos(a), z]; A = np.linspace(.29, TAU - .29, 33); f.solid([P(a, 19.6, z) for a in A for z in (8, 44)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(32)])
    for a, d, r in ((-1.52, 18.8, 3.2), (-.98, 19.3, 2.8), (.98, 19.3, 2.8), (1.50, 18.6, 3.7), (2.42, 18.9, 2.6), (-2.42, 18.9, 2.6)): c = P(a, d, 20); f.colbox(tuple(c), (r * 1.6, r * 1.6, 24)); [f.solid([[c[0] + r * math.cos(t + k * TAU / 8), c[1] + r * math.sin(t + k * TAU / 8), z] for t in (0, TAU / 8) for z in (8, 30)], [(0, 2, 3, 1)]) for t0 in (0,) for k in range(8)]
