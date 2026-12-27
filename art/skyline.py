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

# ---------------------------------------------------------------- one plain house, and all the ways there are of being plain
def hole(g, x, z, a, b, c, trim=None):
    """A window as somebody's uncle makes them: a point at the top, bars, a sill to put a melon on."""
    if trim is not None: K = keel(a + .28, b + .22, 5, x, z - .07); g.add([(p, -.012, q) for p, q in K], [tuple(range(len(K)))], trim, var=.01)
    K = keel(a, b, 5, x, z); g.add([(p, -.02, q) for p, q in K], [tuple(range(len(K)))], PANE, glow=1. if R() < .8 else 0, var=0, blotch=0)
    for p, q, r, s in [(a * k, .024, .02, b * (1.18 if k == 0 else .98)) for k in (-.25, 0, .25)] + [(0, a * .5, b * k - .022, b * k + .022) for k in (.28, .58)]: g.add([(x + p - q, -.045, z + r), (x + p + q, -.045, z + r), (x + p + q, -.045, z + s), (x + p - q, -.045, z + s)], [(0, 1, 2, 3)], DARKW, var=.02, blotch=0)
    g.box((x, -.07, z - .08), (a + .30, .16, .08), mix(c, WHITE, .3), 0, cell=9)

def foot(g, W, gz, c, wash=None):
    """Where the street leans against the wall: sand at the bottom, gone by knee height. Some people paint a band there, to hide it, and then there is sand on the band."""
    n = max(1, round(W / 1.3)); X = np.linspace(-W / 2, W / 2, n + 1); s = mix(SAND, C('#cfa574'), .5); up = R(.95, 1.25)
    k = [(-.6, mix(c, s, .85)), (.06, mix(c, s, .62)), (.85, c)] if wash is None else [(-.6, mix(wash, s, .85)), (.06, mix(wash, s, .55)), (.42, wash), (up, wash)]; m = len(k); V, K = [], []
    for x in X:
        z = gz(x); q = R(-.05, .05)
        for i, (h, col) in enumerate(k): V.append((x, -.014, z + h + (q * (2 if wash is None else .5) if i == m - 1 else 0))); K.append(col)
    g.add(V, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n) for j in range(m - 1)], np.array(K), var=0)

def bubble(g, x, y, z, r, c, up=.30):
    k = mix(c, WHITE, .5); A = np.linspace(.1, 1.5, 6); g.lathe([(r, 0), (r, up)] + [(r * math.cos(a), up + r * .94 * math.sin(a)) for a in A] + [(.05, up + r * .97), (.09, up + r * 1.03), (.01, up + r * 1.16)], k, 14, (x, y, z), var=0)
    n = 8; q = [(1., 0), (1., up / r), (.74, up / r + .64), (.3, up / r + .9)]; g.solid([[x + r * a * math.cos(t), y + r * a * math.sin(t), z + r * b] for a, b in q for t in np.arange(n) * TAU / n], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(3) for j in range(n)] + [tuple(range(3 * n, 4 * n))])

SPREAD = [C('#7d3f2c'), C('#b8452f'), C('#dd9a3c'), C('#8a4a34'), C('#a9a35a')]                                        # dates, peppers, apricots, more dates, something nobody will eat
def mat(g, x, y, z, a, b, rz):
    with g.at(x, y, z, rz=rz):
        g.add([(-a / 2, -b / 2, .02), (a / 2, -b / 2, .02), (a / 2, b / 2, .02), (-a / 2, b / 2, .02)], [(0, 1, 2, 3)], mix(PALEW, SAND, R(.3, .8)), var=.02); a, b = a - .24, b - .24; n = 2 if a > 1.5 else 1; k = pick(SPREAD)
        for i in range(n): x0, x1 = -a / 2 + a * i / n + .04 * i, -a / 2 + a * (i + 1) / n - .04 * (n - 1 - i); g.add([(x0, -b / 2, .035), (x1, -b / 2, .035), (x1, b / 2, .035), (x0, b / 2, .035)], [(0, 1, 2, 3)], k if i == 0 else pick(SPREAD), var=.05, blotch=.3)

def shade(g, x, y, z, a, b, col, reed=False):
    """Four sticks and something to sit under."""
    q = [R(1.75, 2.0), R(1.75, 2.0), R(2.1, 2.35), R(2.1, 2.35)]; P = [(-a / 2, -b / 2), (a / 2, -b / 2), (a / 2, b / 2), (-a / 2, b / 2)]
    for (u, v), t in zip(P, q): g.box((x + u * .96, y + v * .96, z + t / 2), (.08, .08, t + .06), WOOD, 0, cell=9)
    n = 6; e = lambda u, v: (x - a / 2 + a * u, y - b / 2 + b * v, z + (q[0] * (1 - u) + q[1] * u) * (1 - v) + (q[3] * (1 - u) + q[2] * u) * v - (.05 if reed else .26) * 4 * u * (1 - u) * (.4 + 2.4 * v * (1 - v)))
    kc = (lambda u, v: mix(C('#c9a468'), C('#a5814c'), (math.floor(u * 13) % 2) * .8)) if reed else (lambda u, v: mix(col, SAND, .15) if .12 < v < .88 else mix(col, WHITE, .55)); m = 13 if reed else n; g.grid(e, m, 3, kc, sway=0 if reed else (lambda u, v: .14 * 4 * u * (1 - u))); g.grid(lambda u, v: np.array(e(1 - u, v)) - (0, 0, .015), m, 3, lambda u, v: np.asarray(kc(1 - u, v)) * .82, sway=0 if reed else (lambda u, v: .14 * 4 * u * (1 - u)))

def hanging(g, x, z, L):
    """A rug over the edge of the roof, being beaten by nobody."""
    a, b, c = pick([(MADDER, SAFF, INDIGO), (INDIGO, LIME, MADDER), (C('#8a3f4a'), SAFF, TEAL), (TEAL, LIME, SAFF)]); D = R(1.2, 1.7); w = R(.9, 1.15); k = kilim(6, 9, a, b, c)
    def f(u, v): s = v * (D + .5); return (x - w / 2 + w * u, .22 if s < .25 else -.05 - .02 * math.sin(u * 9) if s > .5 else .22 - (s - .25) * 1.08, z + (L - .25 + s if s < .25 else L + .025 if s < .5 else L + .5 - s))
    weave(g, f, 6, 9, k)

def dwelling(g, w, d, h, c, dx=None, low=(-9, -9, -9, -9), at=None, top=None, gap=None):
    """One plain house: a box of sun-dried clay, a lip round the roof, two or three holes for windows, and whatever has been put on top of it since.
    dx: where its door is, if you can knock on it. low: how high the neighbours come up each of its four walls. at(u, v): the ground there. top: what is on the roof."""
    at = at or (lambda u, v: 0); g.box((0, 0, h / 2 - 1.4), (w, d, h + 2.8), c, .06, cell=3.2, var=0)
    old = R() < .55; L = R(.30, .46); lip(g, w, d, h, c, L, old, gap, seat=(.10, .002)); trim = mix(c, WHITE, .55) if R() < .62 else pick([mix(GLAZE, LIME, .45), mix(LAPIS, LIME, .5), None]); wash = pick([mix(LAPIS, LIME, .55), mix(GLAZE, LIME, .5), mix(APRI, CORAL, .4), mix(ROSE, WOOD, .15)]) if R() < .26 else None; poles = R() < .5; rug = R() < .13
    for f, W in enumerate((w, d, w, d)):
        a = f * math.pi / 2; X, Y = math.sin(a) * w / 2, -math.cos(a) * d / 2; lo = low[f]
        if lo > h - .5: continue
        with g.at(X, Y, 0, rz=a):
            if lo < -5: foot(g, W, lambda s: at(X + math.cos(a) * s, Y + math.sin(a) * s), c, wash)
            m = max(1, int(W / 1.9)); shown = []
            for fl in range(max(1, int((h - .6) / 2.4))):
                for k in range(m):
                    hx, hz, p, q = -W / 2 + W * (k + .5) / m + R(-.2, .2), h - 1.85 - fl * 2.4 + R(-.15, .15), R(.42, .62), R(.75, 1.05)
                    if R() < (.72 if f == 0 else .5) and hz > lo + .35 and not (f == 0 and dx is not None and hz < 2.7 and abs(hx - dx) < 1.15): hole(g, hx, hz, p, q, c, trim); shown.append((hx, hz))
            if poles and h - .7 > lo: n = max(3, int(W / .68)); [g.box((-W / 2 + W * (i + .5) / n, -.13, h - .36 + R(-.02, .02)), (.11, R(.32, .46), .11), mix(WOOD, DARKW, R(0, .6)), 0, cell=9) for i in range(n)]
            elif lo < -5 and W > 2.6 and R() < .6: spout(g, R(-.34, .34) * W, h + .04, c, R(1.2, 2.1))
            if lo < -5 and R() < .42: p, q, s = R(-.32, .32) * W, R(.3, .72) * h, R(.5, .9); s = min(s, W * .30); q = min(q, h - s * 1.1 - .5); e = W / 2 - s * 1.5; p = next((float(u) for u in np.clip([p, -p, e, -e], -e, e) if all(abs(u - a) > s * 1.3 + .4 or abs(q - b) > s + .6 for a, b in shown)), None); p is None or worn(g, p, q, 0, s, c)      # (never round the corner, and never across a window)
            if rug and f in (0, 2, 3) and lo < h - 2.4: rug = False; hanging(g, R(-.2, .2) * W, h, L)
    top = top or pick(['room'] * 5 + ['bubble'] * 3 + ['twins', 'vault', 'wind', 'wind', 'shade', 'shade', 'reed', 'reed', 'line', 'line', 'mats', 'mats', 'mats']); s = pick([-1, 1]); free = [(-s * w * .22, -d * .16)]
    if top == 'room':                                                                                                 # another daughter got married
        a, b, u = w * R(.44, .60), d * R(.46, .66), R(2.05, 2.5); c2 = mix(c, pick(TONE), .55)
        with g.at(s * (w - a) / 2, (d - b) / 2, h):
            g.box((0, 0, u / 2 - .05), (a, b, u + .1), c2, .05, cell=9, var=0); g.colbox((0, 0, u / 2), (a, b, u)); lip(g, a, b, u, c2, R(.16, .3), not old and R() < .7, t=.15, seat=(.09, .002))
            with g.at(0, -b / 2, 0): K = keel(.72, 1.35, 5, -a * .18, .02); g.add([(p, -.02, q) for p, q in K], [tuple(range(len(K)))], mix(DARKW, INDIGO, R(0, .5)), var=0); a > 2.1 and hole(g, a * .26, .95, .42, .7, c2, trim)
            for i, W in ((1, b), (2, a), (3, b)):
                with g.at(math.sin(i * math.pi / 2) * a / 2, -math.cos(i * math.pi / 2) * b / 2, 0, rz=i * math.pi / 2): R() < .75 and hole(g, R(-.2, .2) * W, .8, .45, .8, c2, trim)
        if R() < .5: free = [(-s * w * .24, d * .1), (-s * w * .2, -d * .26)]
    elif top == 'bubble': bubble(g, 0, d * .06, h, min(w, d) * R(.30, .38), c); free = []
    elif top == 'twins': r = min(w * .23, d * .3); [bubble(g, k * w * .245, d * .1, h, r, c, .22) for k in (-1, 1)]; free = [(0, -d * .3)] if d > 4.4 else []
    elif top == 'vault':
        r, a, k = d * .30, w * .40, mix(c, WHITE, .5); g.grid(lambda u, v: (-a + 2 * a * u, d * .1 + r * math.cos(math.pi * (1 - v)), h + .25 + r * .86 * math.sin(math.pi * v)), 1, 9, k, var=0)
        for q in (-1, 1): g.box((0, d * .1 + q * r, h + .1), (2 * a, .1, .4), k, 0, cell=9, var=0); E = [(q * a, d * .1 + r * math.cos(t), h + .25 + r * .86 * math.sin(t)) for t in np.linspace(0, math.pi, 10)] + [(q * a, d * .1 - r, h - .05), (q * a, d * .1 + r, h - .05)]; g.add(E, [tuple(range(12))[::q]], k, var=0)
        g.colbox((0, d * .1, h + .45), (2 * a, r * 1.9, .9)); free = [(0, -d * .36)]
    elif top == 'wind': windtower(g, s * w * .18, d * .14, h, R(1.25, 1.6), R(2.2, 3.4), mix(c, WHITE, .3), near=False); g.colbox((s * w * .18, d * .14, h + 1.6), (1.5, 1.5, 3.2))
    elif top in ('shade', 'reed'): shade(g, s * w * .06, d * .04, h, w * .66, d * .60, pick([SAFF, MADDER, C('#e7ded0'), TEAL, C('#c96a83')]), top == 'reed'); free = [(s * w * .06, 0)]
    elif top == 'line':
        for q in (-1, 1): g.box((q * w * .38, d * .1, h + .85), (.07, .07, 1.8), WOOD, 0, cell=9)
        g.box((0, d * .1, h + 1.66), (w * .76, .03, .03), DARKW, 0, cell=9); n = max(2, int(w / 1.1))
        for i in range(n): x0 = -w * .34 + w * .68 * i / n; x1, z0 = x0 + w * .68 / n * R(.6, .9), h + 1.66 - R(.6, 1.05); g.add([(x0, d * .1, h + 1.67), (x1, d * .1, h + 1.67), (x1, d * .1, z0), (x0, d * .1, z0 + .04)], [(0, 1, 2, 3), (3, 2, 1, 0)], pick(CLOTH), sway=.2)
        free = [(0, -d * .24)]
    else: free = [(-w * .2, -d * .1), (w * .22, d * .16)]
    for x, y in free:
        if R() < .7: mat(g, x, y, h, min(R(1.2, 2.2), w * .42), R(.9, 1.3), R(-.15, .15))
    if R() < .3 and top != 'bubble': x, y = s * w * .34, -d * .33; r = R(.20, .28); k = pick([C('#c67a55'), C('#b9664a'), C('#cf8f66')]); g.lathe([(r * .45, 0), (r * .95, r * 1.1), (r * .9, r * 1.7), (r * .4, r * 2.4), (r * .52, r * 2.7)], k, 8, (x, y, h))

TONE = [c for c, n in ((LIME, 4), (CHALK, 3), (mix(LIME, WHITE, .55), 4), (HONEY, 3), (mix(HONEY, APRI, .5), 2), (mix(LIME, PINK, .7), 2), (mix(PINK, CORAL, .35), 1), (mix(SAND, ROSE, .45), 2), (mix(LIME, GLAZE, .24), 1), (mix(LIME, LAPIS, .22), 1)) for _ in range(n)]
LANE = [(x, -z) for x, z in land.WAYS['lane w'][0]]; RAHBA = (-25.2, 68.6, 4.3)
LANES = [(LANE, 1.95), ([(-31.4, 62.2), (-64, 62.2)], 1.2), ([(-28.4, 78.9), (-64, 78.9)], 1.2), ([(-30.8, 68.6), RAHBA[:2]], 1.7), ([(50.2, 74), (50.2, 99)], 1.25)]
SPIRES = [(-45.5, 70.6, 21, 1.2), (56.5, 85.4, 20, 1.2)]
YARDS = [(-51.0, -46.3, 51.2, 61.2, 1), (-44.4, -39.6, 80.2, 90.0, -1), (43.6, 48.8, 78.0, 87.8, -1)]                 # from, to; near, far; which side the gate is on: 1 uphill, -1 down. (The last one has the lane along its other side, and a wall against it)
def clear(x, y): return all(off(P, x, y) > w for P, w in LANES) and math.hypot(x - RAHBA[0], y - RAHBA[1]) > RAHBA[2] and all(math.hypot(x - a, y - b) > 2.1 for a, b, _, _ in SPIRES) and not any(a < x < b and c < y < d for a, b, c, d, _ in YARDS)
STAIR = (53.7, 3.35)                                                                                                  # the row whose last house has steps up the outside, and how high they go

def quarter(g):
    """The old quarters, either side: blank walls, high windows, and lanes just wide enough for a camel and a remark. You can go anywhere in them, and over the top. There is nothing to find but shade."""
    import pocket
    seed(1975); H = []; last = None; rows = [(y, d, -57 + 3.5 * math.sin(y * .41), min(-17.55 if y < 84 else -15.4, 0)) for y, d in ((48.75, 4.7), (53.7, 4.8), (58.6, 4.6), (65.9, 4.9), (70.9, 4.8), (75.5, 4.2), (82.6, 4.8), (87.5, 4.7), (92.3, 4.5))] + [(y, d, 38.6 + 1.2 * math.sin(y), 62.5 - 2.5 * math.sin(y * .7)) for y, d in ((80.4, 4.7), (85.4, 4.8), (90.3, 4.6))]
    for y, d, x0, x1 in rows:
        X = np.arange(x0, x1, .1); ok = [all(clear(x, yy) for yy in np.linspace(y - d / 2 - .1, y + d / 2 + .1, 7)) for x in X]; i = 0; Z = None
        while i < len(X):
            if not ok[i]: i += 1; Z = None; continue
            j = i
            while j < len(X) and ok[j]: j += 1
            a, L = X[i], X[j - 1] - X[i]; first = i == 0; i = j
            if L < 2.4: continue
            m = max(1, round(L / R(3.6, 4.7))); W = np.array([R(.70, 1.42) for _ in range(m)]); W *= L / W.sum()
            for w in W:
                cx, cy = a + w / 2, y + R(-.26, .26); a += w; z0 = ground(cx, cy); st = first and y == STAIR[0]; first = False; tall = R() < .15 and not st
                for _ in range(30):                                                  # the next roof is never level with the last one, and hardly ever further than a jump
                    h = R(2.75, 4.7)
                    if Z is None or .3 < abs(z0 + h - Z) < .92: break
                if st: h = STAIR[1]; cy = y
                Z = z0 + h; k = pick(TONE)
                while k is last: k = pick(TONE)
                last = k; H.append(dict(x=cx, y=cy, w=w - .03, d=d, h=h + (R(1.7, 2.4) if tall else 0), z=z0, rz=0 if st else R(-.05, .05), c=mix(k, SAND, R(0, .16)), st=st))
    H += [dict(x=x, y=y, w=w, d=d, h=h, z=ground(x, y - 2), rz=0, c=mix(pick(TONE), SAND, R(0, .16)), st=False) for x, y, w, d, h in ((-27.5, 43.3, 3.9, 5.6, 4.1), (-49.0, 44.0, 5.6, 5.0, 3.6))]       # two that the rows leave out
    B = H + [dict(x=x, y=y, w=w if abs(rz) < .1 else d, d=d if abs(rz) < .1 else w, h=h, z=5.2) for x, y, w, d, h, rz, _, _ in DOORS]
    def over(q, u, v):                                                               # how high the houses next door come, just outside this wall
        x, y = q['x'] + u, q['y'] + v; return max([b['z'] + b['h'] - q['z'] for b in B if b is not q and abs(x - b['x']) < b['w'] / 2 + .05 and abs(y - b['y']) < b['d'] / 2 + .05], default=-9)
    for q in H:
        w, d, h, z0, rz = q['w'], q['d'], q['h'], q['z'], q['rz']; e = .42; low = [min(over(q, *p) for p in P) for P in ([(s * w * .4, -d / 2 - e) for s in (-1, 0, 1)], [(w / 2 + e, s * d * .4) for s in (-1, 0, 1)], [(s * w * .4, d / 2 + e) for s in (-1, 0, 1)], [(-w / 2 - e, s * d * .4) for s in (-1, 0, 1)])]
        with g.at(q['x'], q['y'], z0, rz=rz): dwelling(g, w, d, h, q['c'], None, low, lambda u, v: ground(q['x'] + u, q['y'] + v) - z0, 'home' if q['st'] else None, (3, -d / 2, -d / 2 + 1.0) if q['st'] else None); g.colbox((0, 0, h / 2 - 1), (w + .03, d, h + 2))
        if q['st']: roofstairs(g, q)
    for x, y, h, r in SPIRES: z = ground(x, y) - .4; spire(g, x, y, z, h, r); g.colbox((x, y, z + 5), (2.4, 2.4, 14)); shell(g, x, y, [(1.3, z + 11), (1.2, z + .7 * h), (2.1, z + .74 * h), (2.1, z + .79 * h), (1.0, z + .80 * h), (1.0, z + .95 * h), (.1, z + h + 1.5)], 8)
    for Y in YARDS: yard(g, *Y)
    # an arch at the bottom of the lane, so that you know it is one; lamps where somebody always forgets the step; one line of washing for each alley
    c = mix(LIME, SAND, .2); z = ground(-31.75, 45.4) - .1
    with g.at(-31.75, 45.4, z): pocket.archwall(g, -2.5, 2.4, -.6, 4.3, 2.7, 3.3, -.4, .4, c, out=True); g.box((0, 0, 4.34), (5.0, 1.0, .16), mix(c, WHITE, .4), .03, cell=2.); lantern(g, 0, -.1, 2.75, 1.35, cord=.4)
    for x, y, a in ((-33.9, 51.5, 0), (-30.4, 57.0, math.pi), (-33.9, 65.0, 0), (-28.8, 72.6, math.pi), (-29.5, 83.0, 0), (-40.5, 61.2, math.pi / 2), (-36.4, 77.9, math.pi / 2), (-22.6, 72.6, -math.pi / 2)): z = ground(x, y); lantern(g, x, y, z + 2.35, 1.3, cord=.3); g.tube([(x - .32 * math.cos(a), y - .32 * math.sin(a), z + 2.78), (x, y, z + 2.74)], .022, DARKW, 5)
    laundry(g, (-38.4, 61.0, ground(-38, 62) + 3.0), (-38.0, 63.4, ground(-38, 62) + 3.2), 4, .2); laundry(g, (-46.4, 77.7, ground(-46, 79) + 3.0), (-46.2, 80.1, ground(-46, 79) + 3.1), 4, .2)
    oldtree(g, *RAHBA[:2], ground(*RAHBA[:2]))
    for x, y, r in ((-28.4, 65.6, .36), (-22.2, 65.5, .30), (-33.4, 47.4, .34), (-29.9, 53.4, .28), (-31.4, 69.9, .32)): pot(g, x, y, ground(x, y), r, plant=True)
    return H

@own
def yard(g, x0, x1, y0, y1, up):
    """A gap between houses with a gate to it, which is called a garden. Everybody's grandmother has a stool in it."""
    import pocket; c = mix(LIME, WHITE, .5); x = (x0 + x1) / 2; ye = y1 if up > 0 else y0; z = ground(x, ye); W = x1 - x0 + .5; q = R(-.6, .6)
    with g.at(x, ye - up * .85, z): pocket.archwall(g, -W / 2, W / 2, -1.3, 2.55, 1.7, 3.55, -.22, .22, c, cx=q, out=True); g.box((0, 0, 2.58), (W, .60, .13), mix(c, WHITE, .4), .03, cell=3.); lantern(g, q + 1.25, up * .42, 2.05, 1.15, cord=.25)
    if x0 > 0:
        n = 4; a, b = y0 + .63, y1 + .2
        for i in range(n): y_, L = a + (b - a) * (i + .5) / n, (b - a) / n; zt = ground(x1, y_) + 1.95; zb = min(ground(x1, y_ - L / 2), ground(x1, y_ + L / 2)) - .7; g.box((x1 + .05, y_, (zt + zb) / 2), (.42, L + .02, zt - zb), c, .03, cell=2.2, solid=True); g.box((x1 + .05, y_, zt + .05), (.56, L + .06, .12), mix(c, WHITE, .4), .03, cell=9)
    s = pick([-1, 1]); bx, by = x + s * ((x1 - x0) / 2 - .32), (y0 + y1) / 2 - up * .8; bz = ground(bx, by); g.box((bx, by, bz + .12), (.62, 2.3, .66), mix(c, STONE, .25), .05, cell=2.); g.colbox((bx, by, bz + .12), (.62, 2.3, .66)); [g.box((bx - s * .02, by + k, bz + .50), (.50, .62, .11), pick([MADDER, SAFF, TEAL, C('#c96a83')]), .05, cell=9) for k in (-.62, .55)]
    jars(g, x - s * ((x1 - x0) / 2 - .62), ye - up * 1.5, ground(x, ye - up * 1.5), 3, .95)
    if x0 > -50:                                                                                                      # (the first one already had a palm in it, looking puzzled)
        tx, ty = x - s * .5, (y0 + y1) / 2 - up * 1.9; tz = ground(tx, ty); tr = mix(WOOD, STONE, .4); g.tube([(tx, ty, tz - .3), (tx + .08, ty, tz + 1.2), (tx - .06, ty + .08, tz + 2.2)], [.20, .14, .11], tr, 8); g.colbox((tx, ty, tz + 1), (.42, .42, 2.4)); g.lathe([(.95, -.3), (.95, .18), (.80, .20), (.78, .06), (.02, .06)], mix(CHALK, SAND, .3), 12, (tx, ty, tz))
        for a, b, h, r in ((0, .1, 3.5, 1.15), (.4, .75, 2.9, .95), (2.4, .8, 3.0, 1.0), (4.4, .75, 2.8, .95)): leaves(g, (tx + math.cos(a) * b, ty + math.sin(a) * b, tz + h), (r, r, r * .72), C('#6f9f4f'), 78, .36, flower=pick([None, C('#e8a13a')]))

@own
def roofstairs(g, q):
    """Steps up the outside of the last house before the sand. Whoever built them was in no doubt that you would want to go up. What is at the top: a rug, some shade, and the whole west."""
    x, y0, y1, z1 = q['x'] - q['w'] / 2 - .55, q['y'] - q['d'] / 2 - .5, q['y'] + q['d'] / 2 - 1.0, q['z'] + q['h']; z0 = ground(x, y0 - .2); n = int(round((z1 - z0) / .2)); c = q['c']; b = min(z0, ground(x, y1)) - .6
    Y = lambda i: y0 + (y1 - y0) * i / n; Z = lambda i: z0 + (z1 - z0) * i / n; t = (y1 - y0) / n
    for i in range(n): k = mix(c, pick([WHITE, STONE, SAND]), R(.05, .4)); g.box((x - .02, Y(i + .5) - .03, Z(i + 1) - .06), (1.14, t + .10, .12), k, .03, cell=2., var=.02); g.add([(x - .54, Y(i), Z(i) - .02), (x + .55, Y(i), Z(i) - .02), (x + .55, Y(i), Z(i + 1) - .1), (x - .54, Y(i), Z(i + 1) - .1)], [(0, 1, 2, 3)], mix(k, c, .6), var=.01)
    for i in range(n): g.add([(x - .55, Y(i), b), (x - .55, Y(i + 1), b), (x - .55, Y(i + 1), Z(i + 1) - .1), (x - .55, Y(i), Z(i + 1) - .1)], [(3, 2, 1, 0)], c, var=0, blotch=.04)
    g.box((x, y1 + .5, (z1 + b) / 2), (1.1, 1.0, z1 - b), c, .04, cell=3., var=0); g.colbox((x, y1 + .5, (z1 + b) / 2), (1.1, 1.0, z1 - b)); e = .3
    g.solid([[x - .55, y0 - e, z0 - .02], [x + .55, y0 - e, z0 - .02], [x + .55, y1, z1], [x - .55, y1, z1]], [(0, 1, 2, 3)]); g.solid([[x - .55, y0 - e, z0 - .02], [x - .55, y1, z1], [x - .55, y1, b], [x - .55, y0 - e, b]], [(0, 1, 2, 3)])
    pot(g, x - .28, y1 + .74, z1, .22, plant=True); X, Y = q['x'] - q['w'] / 2 + 1.40, q['y'] - .95                     # her cushion. The goat's is the one next to it, and nothing at all is over their heads
    with g.at(X - .22, Y + .62, z1 + .02): weave(g, lambda u, v: ((.5 - v) * 1.75, (u - .5) * 2.7, .014), 12, 8, kilim(12, 8, MADDER, SAFF, INDIGO))
    for k, col in ((0, C('#c96a83')), (1.25, TEAL)): g.box((X, Y + k, z1 + .10), (.62, .56, .15), col, .06, cell=9)
    g.lathe([(.05, 0), (.34, .30), (.36, .33), (.02, .34)], GOLD, 14, (X - .72, Y + .62, z1 + .03)); [g.lathe([(.035, .35), (.05, .43), (.04, .43), (.02, .36)], c_, 7, (X - .72 + u, Y + .62 + v, z1 + .03)) for u, v, c_ in ((.12, -.12, TEAL), (.05, .16, MADDER))]
    u, v = q['x'] + q['w'] / 2 - .74, q['y'] + q['d'] / 2 - .92; shade(g, u, v, z1, 1.3, 1.7, SAFF); jars(g, u + .3, v + .1, z1, 2)
    g.mark('roof', X, Y, z1 + .19, -math.pi / 2)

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
    for (x, y, w, d, h, rz, q, col), side, top in zip(DOORS, ((-9, -9), (-9, -9), (-9, -9), (3.2, -9), (3.2, 3.2), (-9, 3.4)), ('reed', 'room', 'bubble', 'shade', 'wind', 'line')):
        fx, fy = x + math.sin(rz) * (d / 2 + .5), y - math.cos(rz) * (d / 2 + .5); z = T if abs(x) < 34 else ground(fx, fy) + .03
        with g.at(x, y, z, rz=rz):
            dwelling(g, w, d, h, mix(pick(TONE), SAND, R(0, .16)), q, (-9, side[0], -9, side[1]), (lambda u, v: 0) if abs(x) < 34 else (lambda u, v: ground(x + u, y + v) - z), top); door(g, q, 1.05, 2.0, y=-d / 2, col=col); lantern(g, q + (.95 if q < 0 else -.95), -d / 2 - .28, 2.25, 1.1, cord=.3); g.colbox((0, 0, h / 2 - .5), (w + .04, d, h + 1))
            if abs(x) > 34: g.box((q, -d / 2 - .45, -.10), (1.7, .9, .26), mix(STONE, WHITE, .35), .04, cell=1.); g.colbox((q, -d / 2 - .45, -.10), (1.7, .9, .26))

# three drums, like a cake somebody important ordered, and then somebody more important said: taller. How wide, from where, how high; windows in front, windows behind; how wide and high they are, and where they start
DRUMS = ((16.5, 0, 9.5, 14, 11, 1.9, 4.0, 3.2), (11.8, 9.5, 7.6, 11, 9, 1.6, 3.5, 1.7), (6.9, 17.1, 11.5, 9, 7, 1.25, 5.2, 2.6)); CROWN = 28.6
def palace(g, x, y, z):
    """Where the Sultan lives, presumably. Round, because nobody told the builder to stop. Its front door is in hill.py."""
    hi = mix(HONEY, WHITE, .35); gilt = C('#dfa53e')
    def ball(px, py, pz, r, col, seg=14):                                                                            # a small dome on a drum, without the trimmings
        g.lathe([(r * 1.06, 0), (r * 1.06, .14 * r), (r * .94, .16 * r), (r * .94, .5 * r), (r * 1.06, .54 * r), (r * 1.14, .84 * r), (r * 1.06, 1.14 * r), (r * .8, 1.46 * r), (r * .42, 1.76 * r), (r * .1, 2.02 * r), (r * .05, 2.5 * r), (.01, 2.7 * r)], np.array([hi, hi, HONEY, HONEY, mix(col, WOOD, .25), col, mix(col, WHITE, .12), mix(col, WHITE, .28), mix(col, WHITE, .4), GOLD, GOLD, GOLD]), seg, (px, py, pz))
    def teeth(r, zz, n, col, a0=0, a1=TAU):
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n; s = r * (a1 - a0) / n * .33
            with g.at(math.sin(a) * r, -math.cos(a) * r, zz, rz=a): g.prism([(-s, -.1), (s, -.1), (s, .42), (0, .95), (-s, .42)], 0, .35, col, hi)
    def ring(r, n, w, h, zz, a0, a1, lit=.8, rim=.22, tile=None, sure=-1):
        for i in range(n):
            a = a0 + (a1 - a0) * (i + .5) / n
            with g.at(math.sin(a) * r, -math.cos(a) * r, zz, rz=a): P = keel(w, h, 9); g.add([(p, -.10, q) for p, q in P], [tuple(range(len(P)))], PANE, glow=1 if R() < lit or i == sure else 0, var=0, blotch=0); alfiz(g, w, h, -.06, hi, 0, 0, rim, .16, tile)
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
        for r, z0, h, n, _, w, wh, zz in DRUMS:
            gap = .24 if z0 == 0 else 0; g.lathe([(r * 1.05, z0 - (9 if z0 == 0 else .2)), (r * 1.01, z0 + h * .3), (r, z0 + h - 1.5)], np.array([HONEY * .93, HONEY, HONEY]), 44, (0, 0, 0), a0=-math.pi / 2 + gap, a1=1.5 * math.pi - gap)         # the bottom one has a hole in it for the front door
            g.lathe([(r, z0 + h - 1.5), (r + .5, z0 + h - .9), (r + .5, z0 + h), (r - .8, z0 + h), (0, z0 + h + .02)], np.array([hi, hi, hi, HONEY, HONEY]), 44)
            if z0 < 17: g.lathe([(r * 1.012, z0 + h - 2.05), (r * 1.012, z0 + h - 1.62)], ROSE, 44); teeth(r + .15, z0 + h, int(r * 3.0), hi, -2.0, 2.0); ring(r * 1.004, n, w, wh, z0 + zz, -1.75, 1.75); continue
            ring(r * 1.004, n, w, wh, z0 + zz, -1.75, 1.75, tile=LAPIS, sure=5); g.lathe([(r * 1.09, z0 - .1), (r * 1.09, z0 + .9), (r * 1.02, z0 + 1.25)], np.array([hi, hi, HONEY]), 44); band = z0 + h - 2.75                  # and round the tall one, where everybody can see it, a belt
            g.lathe([(r * 1.004, band), (r * 1.03, band + .12), (r * 1.03, band + .26)], np.array([hi, hi, GOLD]), 44); g.lathe([(r * 1.014, band + .26), (r * 1.014, band + 1.14)], LAPIS, 44); g.lathe([(r * 1.03, band + 1.14), (r * 1.03, band + 1.28), (r * 1.004, band + 1.4)], np.array([GOLD, hi, hi]), 44)
            for i in range(36):
                a = i / 36 * TAU; q = r * 1.022; g.add([(q * math.sin(a + da), -q * math.cos(a + da), band + .70 + dz) for da, dz in ((-.052, 0), (0, -.32), (.052, 0), (0, .32))], [(0, 1, 2, 3)], mix(GOLD, WHITE, .35) if i % 2 else mix(GLAZE, WHITE, .35), var=0, blotch=0)
        dome(g, 0, 0, CROWN, 6.9, gilt, ribs=22, solid=False, tall=1.16)
        for a, dist, r, h, c in ((-1.52, 16.8, 2.5, 13, gilt), (-.98, 17.2, 2.1, 10.8, HONEY), (.98, 17.2, 2.1, 11.6, HONEY), (1.50, 16.6, 2.9, 19.5, gilt)): tower(a, dist, r, h, c)
        for a, dist, r, h, c in ((-1.25, 11.6, 1.8, 7.6, gilt), (-.52, 12.2, 1.35, 6.2, HONEY), (.52, 12.2, 1.35, 6.2, HONEY), (1.2, 11.4, 1.6, 9.8, gilt)): tower(a, dist, r, h, c, 9.5, 3)
        tower(2.3, 9.0, 1.5, 18, gilt, 12, 3); [ball(9.3 * math.sin(a), -9.3 * math.cos(a), 17.1, 1.32, c) for a, c in ((-1.36, gilt), (-.72, HONEY), (.72, HONEY), (1.36, gilt), (-2.05, HONEY), (3.05, HONEY), (-2.7, gilt))]
        a = 1.75 * 2 / 9; g.mark('lonely', DRUMS[2][0] * math.sin(a), -DRUMS[2][0] * math.cos(a), 17.1 + 2.6 + 2.2, a)                                # one of those windows has somebody in it
    import lib; dice = lib.rng; behind(g, x, y, z, hi, teeth, ring, tower, gilt); lib.rng = dice                       # (the garden below still gets the dice it always had)
    for i in range(26):                                                                                               # the only garden in sight, and it is behind a wall
        a = R(-1.9, 1.9); q = R(21, 27); px, py = x + q * math.sin(a), y - q * math.cos(a)
        if py > 107.6 and not inside(px, py, 1.5): palm(g, px, py, ground(px, py) - .3, R(5.5, 9), (R(-1, 1), R(-1, 1)), 9, dates=False, lf=8, scars=False) if i % 2 else leaves(g, (px, py, ground(px, py) + .7), (R(1.6, 2.6), R(1.6, 2.4), R(1.2, 2.0)), mix(LEAF, DEEP, R(.1, .5)), 46, .8)

def behind(g, x, y, z, hi, teeth, ring, tower, gilt):
    """The back of the palace. For as long as nobody could walk round it, there wasn't one. Now there are windows, and out of the middle one hangs somebody's evening."""
    seed(1002); b0, b1 = 1.86, TAU - 1.86; edge = lambda r: r * 1.004
    with g.at(x, y, z, sc=1.12):
        for r, z0, h, _, n, w, wh, zz in DRUMS:
            ring(edge(r), n, w, wh, z0 + zz, b0, b1, .45, tile=LAPIS if z0 > 17 else None); z0 < 17 and teeth(r + .15, z0 + h, int(r * 3.0 * (TAU - 4) / 4), hi, 2.0, TAU - 2.0)
            for i in range(n + 1):                                                                                    # flat pillars between them, so that the sun has something to do
                a = b0 + (b1 - b0) * i / n
                with g.at(math.sin(a) * r, -math.cos(a) * r, 0, rz=a): g.prism([(-.30, z0 - .2), (.30, z0 - .2), (.26, z0 + h - (2.1 if z0 < 17 else 2.8)), (-.26, z0 + h - (2.1 if z0 < 17 else 2.8))], -.20, .30, HONEY, hi) if z0 else [g.add([(s * .34, -.70, -2), (s * .34, .2, -2), (s * .27, .2, h - 2.1), (s * .27, -.22, h - 2.1)], [(0, 1, 2, 3)[::s]], HONEY * .95) for s in (-1, 1)] + [g.add([(-.34, -.70, -2), (.34, -.70, -2), (.27, -.22, h - 2.1), (-.27, -.22, h - 2.1)], [(0, 1, 2, 3)], hi)]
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

def shell(f, x, y, pts, n=16):
    """Something round to bump into, going up: (how wide, how high), from the bottom."""
    f.solid([[x + r * math.cos(t), y + r * math.sin(t), z] for r, z in pts for t in np.arange(n) * TAU / n], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(pts) - 1) for j in range(n)])

def skyline(f):
    palace(f, 3, 127.5, 12.4)
    # you can walk all the way round it, and fly round the top
    P = lambda a, r, z: [3 + r * math.sin(a), 127.5 - r * math.cos(a), z]; A = np.linspace(.29, TAU - .29, 33); f.solid([P(a, 19.6, z) for a in A for z in (8, 27)], [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(32)])
    shell(f, 3, 127.5, [(19.6, 27), (15.4, 28), (15.4, 33), (12.2, 35.6), (8.6, 37.4), (8.6, 44.6), (9.2, 48.5), (8.4, 52.5), (5.4, 56.8), (1.2, 60.5), (.1, 63)], 20); shell(f, 10.5, 134.2, [(2.2, 30), (2.2, 46), (1.6, 49), (.1, 51)], 8)
    for a, d, r, top in ((-1.52, 18.8, 3.2, 32), (-.98, 19.3, 2.8, 29), (.98, 19.3, 2.8, 30), (1.50, 18.6, 3.7, 41), (2.42, 18.9, 2.6, 30), (-2.42, 18.9, 2.6, 31)): c = P(a, d, 20); shell(f, c[0], c[1], [(r, 26), (r, top - 3), (r * .6, top), (.1, top + 1.5)], 8); f.colbox(tuple(c), (r * 1.6, r * 1.6, 24)); [f.solid([[c[0] + r * math.cos(t + k * TAU / 8), c[1] + r * math.sin(t + k * TAU / 8), z] for t in (0, TAU / 8) for z in (8, 30)], [(0, 2, 3, 1)]) for t0 in (0,) for k in range(8)]
