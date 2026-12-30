"""The city on the hill, and the hill is somebody (giant.py). It used to be the loudest city in the world. It has been whispering for nineteen years.

Three rings of houses round a square, on the round of his belly. Every row is drawn straight, like any street, and then bent until it goes round.
Angles are from his feet (0) by way of his left side (90) to his chin (180). x to his left, z towards his feet, as in the game."""
from kit import *
import sys
from skyline import dwelling, hole
from pocket import archwall
SQ, RA, RB = 18.2, 16.1, 13.3                                              # how high: the square, the street round it, the lane behind the outer houses
TONES = [c for c, n in ((LIME, 4), (CHALK, 4), (mix(CHALK, C('#c9c2e2'), .45), 3), (mix(LIME, PINK, .7), 3), (mix(LIME, SKYW, .7), 3), (mix(LIME, APRI, .55), 2), (mix(LIME, GLAZE, .20), 2)) for _ in range(n)]
OCHRE, CREAM, BRICK, DUSK, MOSS, ROSEW = C('#d9a441'), C('#f1e7d3'), C('#b8504a'), C('#5f7fa8'), C('#7f9a63'), C('#c98a9a'); WOOL = [(OCHRE, CREAM), (BRICK, CREAM), (DUSK, CREAM), (MOSS, CREAM), (ROSEW, CREAM)]
RUGS = [(BRICK, OCHRE, CREAM), (DUSK, CREAM, OCHRE), (C('#8a3f4e'), C('#e0c890'), DUSK), (C('#3f7468'), C('#e0b45c'), CREAM), (C('#6b4a72'), C('#e6c9a0'), ROSEW)]; SHEET = C('#ece8e6')
def deg(d): return d * math.pi / 180
def at(th, r, y=0.): return (r * math.sin(deg(th)), -r * math.cos(deg(th)), y)   # an angle and a distance -> Blender

class Round(Geo):
    b = None
    @contextmanager
    def ring(s, r0, th, out=True):
        """Inside this, x runs along the ring from angle th, and -y is the way the street is: outwards, or (out=False) inwards."""
        k = s.b; s.b = (r0, deg(th), out)
        try: yield s
        finally: s.b = k
    def xf(s, v):
        p = super().xf(v)
        if s.b is None: return p
        r0, th, out = s.b; a, r = (th + p[:, 0] / r0, r0 - p[:, 1]) if out else (th - p[:, 0] / r0, r0 + p[:, 1]); return np.stack([r * np.sin(a), -r * np.cos(a), p[:, 2]], -1)
    def mark(s, name, x=0, y=0, z=0, rz=0): p, q = s.xf([[x, y, z], [x + .01 * math.sin(rz), y - .01 * math.cos(rz), z]]); d = q - p; s.pts[name] = [round(float(p[0]), 3), round(float(p[2]), 3), round(float(-p[1]), 3), round(math.atan2(d[0], -d[1]), 3)]
    def box(s, c, size, col, bevel=.04, cell=1.1, *a, **k):
        if s.b and max(size[:2]) > 1.6: e = (1.3 if s.b[2] is False else 1.9, 9.); cell = (*(e if abs(np.array(s.M[-1])[0, 0]) > .7 else e[::-1]), 2.3)           # only as many corners as it takes to go round
        super().box(c, size, col, bevel, cell, *a, **k)
    def add(s, v, f, col, leaf=False, **k): super().add(v, f, col, **k)            # (nobody's front door moves here)
    def colbox(s, c, size):
        k = 0 if abs(np.array(s.M[-1])[0, 0]) > .7 else 1; n = max(1, math.ceil(size[k] / 1.6)) if s.b else 1
        for i in range(n): e, w = list(c), list(size); w[k] = size[k] / n; e[k] = c[k] - size[k] / 2 + w[k] * (i + .5); super().colbox(e, w)

def ledge(g, r0, r1, y, a0=0., a1=360., n=None):
    n = n or max(2, round((a1 - a0) / 5)); A = np.linspace(a0, a1, n + 1); g.solid([at(a, r, y) for a in A for r in (r0, r1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)])
def floor(g, r0, r1, y, kind, a0=0., a1=360., step=1.0, tint=(1, 1, 1)):
    n = max(2, round(deg(a1 - a0) * r1 / step)); m = max(1, round((r1 - r0) / step)); A = np.linspace(a0, a1, n + 1); lay(g, [at(a, r0 + (r1 - r0) * j / m, y) for a in A for j in range(m + 1)], [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)], kind, 0., tint); ledge(g, r0, r1, y, a0, a1)
def ramp(g, x0, x1, y0, z0, y1, z1): g.solid([(x0, y0, z0), (x1, y0, z0), (x1, y1, z1), (x0, y1, z1)], [(0, 1, 2, 3)])
def flight(g, w, y0, z0, y1, z1, n, col=C('#d8cbb8'), rug=None, fat=0.):
    """Steps, from (y0, z0) to (y1, z1), as wide as w (and fat wider for every metre further out). What you actually walk on is a slope; nobody has ever noticed."""
    dy, dz = (y1 - y0) / n, (z1 - z0) / n
    for i in range(n): lo = min(z0, z1) - .5; top = z0 + dz * (i + (1 if dz > 0 else 0)); g.box((0, y0 + dy * (i + .5), (top + lo) / 2), (w + fat * abs(y0 + dy * (i + .5)), abs(dy) + .02, top - lo), mix(col, WHITE, .12 * (i % 2)), .03, cell=2.4)
    a, b = [(w + fat * abs(q)) / 2 for q in (y0, y1)]; g.solid([(-a, y0, z0 + .02), (a, y0, z0 + .02), (b, y1, z1 + .02), (-b, y1, z1 + .02)], [(0, 1, 2, 3)])
    if rug:
        a, b, c = rug; q = w * .30
        for i in range(n):
            top = z0 + dz * (i + (1 if dz > 0 else 0)) + .015; e = y0 + dy * i, y0 + dy * (i + 1); k = e if dz > 0 else e[::-1]; f = -1 if (e[1] < e[0]) == (dz > 0) else 1
            for x0, x1, cc in ((-q, -q * .82, b), (-q * .82, q * .82, a), (q * .82, q, b)): g.add([(x0, min(e), top), (x1, min(e), top), (x1, max(e), top), (x0, max(e), top)], [(0, 1, 2, 3)], cc, var=.02); yy = k[0] - .02 * f; g.add([(x0, yy, top - abs(dz)), (x1, yy, top - abs(dz)), (x1, yy, top), (x0, yy, top)], [(0, 1, 2, 3), (3, 2, 1, 0)], cc * .9, var=.02)
            g.add([(-q * .24, min(e) + .05, top + .008), (0, min(e) + .02, top + .008), (q * .24, max(e) - .05, top + .008), (0, max(e) - .02, top + .008)], [(0, 1, 2, 3)], c, var=0)

def carpet(g, r, th, L, W, k, flip=False):
    a, b, c = RUGS[k % len(RUGS)]; nu, nv = 14, max(12, int(L / .24)); col = kilim(nu, nv, a, b, c, max(2, round(L / 1.7)))
    with g.ring(r, th), g.at(0, 0, RA): weave(g, lambda u, v: ((v - .5) * L + .03 * math.sin(u * 7), (u - .5) * W * (-1), .035 + .012 * math.sin(v * 23 + u * 5)), nu, nv, col); [g.add([(s * L / 2, y - .03, .035), (s * (L / 2 + .14), y - .03, .02), (s * (L / 2 + .14), y + .03, .02), (s * L / 2, y + .03, .035)], [(0, 1, 2, 3), (3, 2, 1, 0)], CREAM, var=.02) for s in (-1, 1) for y in np.linspace(-W / 2 + .1, W / 2 - .1, 11)]
def washed(g, th, k):
    """The two that are missing. Hung across the street to dry: nobody gets past a wet carpet"""
    a, b, c = [q * .82 for q in RUGS[k % len(RUGS)]]; L, H = 4.36, 2.72; nu, nv = 14, 18; col = kilim(nu, nv, a, b, c, 3)
    with g.at(0, 0, 0, rz=deg(th)):
        y0, y1 = -16.20, -20.80; z = lambda q: RA + 3.12 - .16 * math.sin(math.pi * q); g.tube([(0, y0 + (y1 - y0) * q, z(q) + .02) for q in np.linspace(0, 1, 9)], .022, CREAM, 5)
        weave(g, lambda u, v: (.10 * math.sin(v * 9) * u, y0 - .12 - v * L, z(.02 + .96 * v) - u * H - .12 * u * abs(math.sin(v * 3.1))), nu, nv, col, both='two')
        [g.box((0, y0 - .12 - q * L, z(q) + .03), (.12, .05, .15), WOOD, .01, cell=9) for q in (.03, .2, .4, .6, .8, .97)]; g.colbox((0, (y0 + y1) / 2, RA + 1.65), (.34, 4.8, 3.3))

def bolster(g, x, y, z, h=1.5, r=.24, k=0):
    """What they've tied to every corner, so that nobody says ow"""
    a, b = WOOL[k % 5]; n = 5; prof, cs = [], []
    for i in range(n): t0, t1 = h * i / n, h * (i + 1) / n; prof += [(r * .84, t0 + .02), (r, (t0 + t1) / 2), (r * .84, t1 - .02)]; cs += [(a if i % 2 else b) * .86, a if i % 2 else b, (a if i % 2 else b) * .86]
    g.lathe([(r * .3, 0)] + prof + [(r * .3, h + .02)], np.array([a * .8] + cs + [a]), 9, (x, y, z)); [g.lathe([(r * .92, q), (r * 1.02, q + .03), (r * .92, q + .06)], WOOD, 9, (x, y, z)) for q in (h * .27, h * .70)]; g.colbox((x, y, z + h / 2), (r * 1.7, r * 1.7, h))
def cosy(g, prof, k, seg=18, bob=.38):
    """Knitted. prof: (r, z) from the hem up."""
    a, b = WOOL[k % 5]; P, cs = [], []
    for i, ((r0, z0), (r1, z1)) in enumerate(zip(prof[:-1], prof[1:])):
        for t in (0, .5): r, z = r0 + (r1 - r0) * t, z0 + (z1 - z0) * t; P.append((r * (1.02 if t else .985), z)); cs.append((a if i % 2 == 0 else b) * (1. if t else .84))
    P.append(prof[-1]); cs.append(a); g.lathe(P, np.array(cs), seg, wob=.02); g.lathe([(prof[0][0] * .97, prof[0][1] - .02), (prof[0][0] * 1.06, prof[0][1] + .03), (prof[0][0] * .99, prof[0][1] + .10)], b, seg); bob and g.blob((0, 0, prof[-1][1] + bob * .8), bob, b, 2, .18, 3.)
def hushlamp(g, x, y, z, k=0, s=1., power=.8):
    """A lantern with its hat on. What gets out, gets out at the bottom."""
    with g.at(x, y, z, sc=s): g.tube([(0, 0, .62), (0, 0, .42)], .012, DARKW, 4); a, b = WOOL[k % 5]; g.lathe([(.03, .44), (.15, .36), (.20, .20), (.235, .02), (.26, -.10)][::-1], np.array([a * .8, a, b, a, a * .8]), 10); g.lathe([(.01, -.02), (.17, -.06)], LIT, 10, glow=1); g.lathe([(.17, -.06), (.01, -.10)][::-1], LIT, 10, glow=1); g.lamp(0, 0, -.2, power * s)
def bracket(g, x, y, z, k=0, s=1., power=.8): g.tube([(x, y + .55, z + .5), (x, y + .30, z + .72), (x, y, z + .64)], .028, DARKW, 5); hushlamp(g, x, y, z, k, s, power)
def plaindoor(g, x, y, col, w=.98, h=2.0, z=0.):
    wd = mix(col, WOOD, .42); K = keel(w, h, 7, x, z); g.add([(p, y - .03, q) for p, q in K], [tuple(range(len(K)))], np.array([mix(wd * .75, wd, (q - z) / h) for p, q in K]), var=.01); alfiz(g, w, h, y, mix(LIME, SAND, .3), x, z, .17, .10); [g.box((x + w * q, y - .045, z + h * .42), (.022, .03, h * .80), wd * .62, 0, cell=9) for q in (-.25, 0, .25)]; g.box((x, y - .055, z + h * .5), (w * .9, .03, .07), mix(wd, DARKW, .5), 0, cell=9); g.box((x, y - .18, z + .05), (w + .4, .42, .12), mix(STONE, WHITE, .3), .03)
DOORS = [TEAL, INDIGO, C('#3f7468'), C('#8a4a5a'), C('#c08a3a'), LAPIS, C('#6b5a8a')]
def sleeper(g, x, y, z, rz=0., k=0, L=1.0):
    """Somebody, under a blanket, on a roof, on a warm night."""
    a, b = pick(WOOL); h = pick([DARKW, C('#3a3040'), C('#5a4038'), C('#c9c4bc'), CREAM])
    with g.at(x, y, z, rz=rz, sc=L):
        g.box((0, 0, .06), (.78, 1.72, .12), mix(CREAM, a, .25), 0, cell=9); g.box((0, .66, .17), (.56, .30, .13), CREAM, .06, cell=9); s = pick([-1, 1]) * R(.02, .10)
        f = lambda u, v: (lambda X, Y: (X, Y, .10 + .27 * max(0, 1 - ((X - s * math.sin(v * 4)) / .33) ** 2) ** .5 * (.75 + .30 * math.sin(math.pi * min(1, v * 1.15)) - .12 * v)))((u - .5) * .80, .47 - 1.32 * v); g.grid(f, 6, 6, lambda u, v: a if int(v * 5.99) % 2 else b, var=.02); g.blob((s, .62, .28), (.15, .17, .15), h, 1, .05)

def tower(g, th, r, y0, y1, w, col, top=3.0, dc=None):
    """A square tower with a room at the top that has no walls, so that everybody can hear what's in it. Nobody can, at present."""
    x, y, _ = at(th, r)
    with g.at(x, y, 0, rz=deg(th)):
        h = y1 - y0; g.box((0, 0, y0 + h / 2), (w, w, h), lambda p: mix(np.repeat(col[None], len(p), 0), STONE, (.35 * smooth(y0 + 3, y0, p[:, 2]))[:, None]), .08, cell=1.6); g.colbox((0, 0, y0 + h / 2), (w, w, h)); q = mix(col, SAND, .28)
        for z in (y0 + h * .34, y0 + h * .68): g.box((0, 0, z), (w + .16, w + .16, .16), q, .04, cell=9)
        g.box((0, 0, y1 + .10), (w + .5, w + .5, .26), q, .06, cell=9); g.box((0, 0, y1 - .16), (w + .28, w + .28, .24), mix(col, WHITE, .3), .05, cell=9)
        for f in range(4):
            with g.at(0, 0, 0, rz=f * math.pi / 2):
                with g.at(0, -w / 2, 0): [hole(g, 0, z, .62, 1.25, col, mix(GLAZE, LIME, .4)) for z in np.arange(y0 + 2.4, y1 - 2.2, 3.4)]
        P = w / 2 - .22
        for sx in (-1, 1):
            for sy in (-1, 1): g.lathe([(.27, 0), (.27, .16), (.17, .24), (.155, top - .55), (.24, top - .38), (.27, top - .30), (.27, top)], mix(col, WHITE, .3), 8, (sx * P, sy * P, y1 + .23)); g.colbox((sx * P, sy * P, y1 + .23 + top / 2), (.4, .4, top))
        for sx, sy, a, b in ((0, -1, w, .16), (0, 1, w, .16), (-1, 0, .16, w), (1, 0, .16, w)): g.box((sx * (w / 2 - .06), sy * (w / 2 - .06), y1 + .55), (a - .3 if a > 1 else a, b - .3 if b > 1 else b, .5), q, .03, cell=9)
        z = y1 + .23 + top; g.box((0, 0, z + .16), (w + .44, w + .44, .34), mix(col, WHITE, .2), .06, cell=9); g.colbox((0, 0, z + .16), (w + .4, w + .4, .34)); dome(g, 0, 0, z + .32, w * .47, dc if dc is not None else GLAZE, ribs=8 if w > 3 else 0, solid=False, tall=1.12); g.mark('i', 0, 0, y1 + .23); return z

def drape(name, lumps, hem=.10, slope=4.6, n=44, m=16, folds=9, amp=.07, sd=0, stripe=None, sway=.35):
    """A sheet, thrown over some things. lumps: (x, y, how high, how wide), each with a flat top."""
    g = Geo(name); L = np.array(lumps, float); c = np.average(L[:, :2], axis=0, weights=L[:, 3] + .05); k = 14.; V, cs, sw = [], [], []
    def H(p): d = np.linalg.norm(p[None] - L[:, :2], axis=1); h = L[:, 2] - slope * (np.sqrt(np.maximum(0, d - L[:, 3]) ** 2 + .004) - .063); return float(np.log(np.exp(k * h).sum()) / k)
    top = H(c)
    for i in range(n):
        a = TAU * i / n; d = np.array([math.cos(a), math.sin(a)]); q = [0.]; rr = np.linspace(0, 3, 400); hh = np.array([H(c + d * r) for r in rr]); e = int(np.argmax(hh < hem)); rr, hh = rr[:e + 1], hh[:e + 1]; s = np.r_[0, np.cumsum(np.hypot(np.diff(rr), np.diff(hh)))]; f = math.sin(folds * a + 1.3 * math.sin(2 * a + sd) + sd)
        for j in range(1, m + 1): t = j / m; r, h = np.interp(t * s[-1], s, rr), np.interp(t * s[-1], s, hh); w = float(smooth(.35, 1, t)); V.append((*(c + d * (r + amp * w * (.6 + f))), h + .02 * f * (j == m))); cs.append(np.clip(mix(SHEET, C('#b9b6cc'), .24 * w * (.5 - .5 * f)), 0, 1) if not (stripe is not None and j in (m - 1, m - 2)) else mix(stripe, C('#b9b6cc'), .3 * (.5 - .5 * f))); sw.append(sway * w)
    V.append((*c, top)); cs.append(SHEET); sw.append(0); F = [(i * m + j, i * m + j + 1, ((i + 1) % n) * m + j + 1, ((i + 1) % n) * m + j) for i in range(n) for j in range(m - 1)] + [(n * m, i * m, ((i + 1) % n) * m) for i in range(n)]; g.add(V, F, np.array(cs), sway=sw, var=0, blotch=.015); Q = np.array(V)[:-1].reshape(n, m, 3); g.skin = lambda h, a: (lambda q: (lambda k: q[k] + (q[k - 1] - q[k]) * (h - q[k][2]) / max(1e-6, q[k - 1][2] - q[k][2]))(max(1, int(np.argmax(q[:, 2] < h)))))(Q[int(round(a / TAU * n)) % n]); return g

# ---------------------------------------------------------------- the rows
def row(g, a0, a1, r0, d, y, out, hs, tops, base=0., wide=(4.6, 6.4), full=(), pins={}, beds=.35):
    """Houses from angle a0 to a1. hs: how high they may be. base: how much further down the back of them goes. full: near which angles there's a proper door. pins: how high whoever stands at that angle is, whatever the dice say."""
    L = deg(a1 - a0) * r0; n = max(1, round(L / (sum(wide) / 2))); W = np.array([R(*wide) for _ in range(n)]); W *= L / W.sum(); H = []; last = None
    for i in range(n):
        for _ in range(30):
            h = R(*hs)
            if not H or abs(h - H[-1]) > .35: break
        H.append(h)
    E = np.r_[0, np.cumsum(W)] / r0 * 180 / math.pi; E = a0 + E if out else a1 - E; among = lambda i, q: min(E[i], E[i + 1]) <= q < max(E[i], E[i + 1])
    for i in range(n):
        for q, h in pins.items():
            if among(i, q): H[i] = h
    s = 0.
    for i, (w, h) in enumerate(zip(W, H)):
        c = pick(TONES)
        while last is not None and c is last: c = pick(TONES)
        last = c; s += w; x = s - w / 2; th = a0 + math.degrees(x / r0) if out else a1 - math.degrees(x / r0)
        with g.ring(r0, a0 if out else a1, out), g.at(x, 0, y):
            low = (-9, H[i + 1] - .0 if i + 1 < n else -4, tops if base == 0 else -9, H[i - 1] if i else -4); dx = R(-.22, .22) * w; bed = R() < beds and h < hs[1] - .3; dwelling(g, w - .02, d, h, c, dx, low, lambda u, v: 0. if v < 0 else -base, 'none' if bed else pick(['room', 'room', 'bubble', 'twins', 'vault', 'wind', 'shade', 'line', 'line'])); g.colbox((0, 0, h / 2 - 1 - base / 2), (w, d, h + 2 + base))
            if base > 2.8: g.box((0, 0, -base / 2 - 2.0), (w - .02, d, base - 1.6), c, 0, var=0)
            if base:
                with g.at(0, d / 2, 0, rz=math.pi): [hole(g, q * w * .26 + R(-.2, .2), -base + R(1.5, 1.9), R(.45, .6), R(.8, 1.05), c, mix(c, WHITE, .5)) for q in (-1, 1)]
            col = pick(DOORS); (door(g, dx, 1.05, 2.1, -d / 2, col) if any(among(i, q) for q in full) else plaindoor(g, dx, -d / 2, col)); g.box((dx, -d / 2 - .5, .03), (.9, .6, .05), pick(WOOL)[0], .02, cell=9)
            if base == 0 and w > 4:                                                # the square is on the other side, a floor higher up
                with g.at(0, d / 2, tops, rz=math.pi): plaindoor(g, R(-.2, .2) * w, 0, pick(DOORS), .9, 1.9)
            if bed: m = max(1, int((w - 1.) / 1.05)); [sleeper(g, (j - (m - 1) / 2) * 1.05, R(-.5, .2) - .2, h, R(-.12, .12) + (0 if R() < .7 else math.pi), 0, R(.75, 1.)) for j in range(m) if R() < .8]
            if i % 2 == 0: bracket(g, -w / 2 + .12, -d / 2 - .62, 2.35, i, 1.)
            if i % 3 == 1: bolster(g, w / 2 - .02, -d / 2 - .12, 0, 1.35, .20, i)

def bedhouse(g):
    """Where they put visitors, and children who say they aren't tired: one big roof with the whole sky on it, and stairs down the front."""
    c = mix(CHALK, C('#c9c2e2'), .5); w, d, h = 7.50, 5.7, 4.4; n = 15
    with g.ring(13.5, 79.1), g.at(w / 2, 0, RA):
        g.box((0, 0, h / 2 - 1), (w, d, h + 2), c, .06, var=0); x1, x0 = 3.05, -1.45; lip(g, w, d, h, c, .52, True, (0, x1 - .10, x1 + .62), t=.22, seat=(.10, .002)); g.colbox((0, 0, h / 2 - 1), (w, d, h + 2))
        for i in range(n): x = x0 + (x1 - x0) * (i + .5) / n; t = h * (i + 1) / n; g.box((x, -d / 2 - .62, t / 2 - .3), ((x1 - x0) / n + .01, 1.24, t + .6), mix(c, WHITE, .3 * (i % 2)), .03, cell=9)
        g.box((x1 + .28, -d / 2 - .62, h / 2 - .3), (.60, 1.24, h + .6), mix(c, WHITE, .2), .03, cell=9); g.box((x1 + .55, -d / 2 - .62, h + .25), (.14, 1.24, .62), c, .03, cell=9); g.colbox((x1 + .55, -d / 2 - .62, h + .25), (.14, 1.24, .7)); g.box((x1 + .28, -d / 2 - 1.20, h + .25), (.6, .12, .62), c, .03, cell=9); g.colbox((x1 + .28, -d / 2 - 1.2, h + .25), (.6, .12, .7))
        y0, y1 = -d / 2 - 1.24, -d / 2; q = 6; X = np.linspace(x0 - .02, x1, q + 1); Z = lambda x: .02 + h * (x - x0) / (x1 - x0); g.solid([(x, y, Z(x)) for x in X for y in (y0, y1)] + [(x1 + .62, y, h + .02) for y in (y0, y1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2)[::-1] for i in range(q + 1)]); g.solid([(x, y0, z) for x in X for z in (0, max(.02, Z(x)))] + [(x1 + .62, y0, z) for z in (0, h)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(q + 1)])
        with g.at(0, -d / 2, 0): hole(g, -2.7, 1.3, .6, 1.05, c, mix(LAPIS, LIME, .4)); hole(g, -2.7, 3.0, .5, .8, c, mix(LAPIS, LIME, .4)); plaindoor(g, -2.7 + 1.0, 0, TEAL) if False else None
        for i in range(7): b = (i % 4 - 1.5) * 1.55 + (.4 if i > 3 else 0); y = 1.35 if i < 4 else -1.15; g.mark(f'bed{i}', b, y, h, 0); g.box((b, y, h + .07), (.92, 1.86, .14), mix(CREAM, WOOL[i % 5][0], .18), .05, cell=9); g.box((b, y + .70 * (1 if i < 4 else 1), h + .20), (.62, .34, .14), CREAM, .06, cell=9)
        jars(g, -3.2, 2.2, h, 3, .8); lantern(g, 3.1, 2.3, h + 1.0, .9, cord=.0) if False else None; tuft(g, 3.3, 2.35, h + .30, .42, LEAF, 26, WHITE); pot(g, 3.3, 2.35, h, .28); g.mark('roof', 1.9, -2.0, h)

def well(g, x, y, z):
    """It has a lid on it. The lid has a cushion on it. The cushion has a stone on it."""
    st = C('#cdbfae')
    with g.at(x, y, z):
        g.lathe([(1.02, 0), (1.02, .10), (.92, .16), (.92, .62), (1.0, .66), (1.0, .80), (.74, .80), (.72, -.9)], np.array([st * .9, st, st, st, mix(st, WHITE, .4), mix(st, WHITE, .5), st * .8, st * .3]), 16, solid=True); g.lathe([(.73, -.6), (.01, -.6)], C('#22304a'), 16)
        for s in (-1, 1): g.box((s * 1.10, 0, 1.2), (.14, .16, 2.4), WOOD, .02, cell=9); g.colbox((s * 1.1, 0, 1.2), (.2, .2, 2.4))
        g.box((0, 0, 2.38), (2.6, .15, .15), WOOD, .02, cell=9); g.lathe([(.13, -.30), (.16, -.24), (.16, .24), (.13, .30)], CREAM, 10) if False else g.tube([(-.35, 0, 2.38), (.35, 0, 2.38)], .15, CREAM, 9)
        hushlamp(g, 0, 0, 1.82, 2, .8, 1.1)

def city():
    g = Round('hush'); seed(1956)
    # what is underfoot
    floor(g, 1.9, 10.75, SQ, 'paving', step=1.05); floor(g, 16.3, 20.75, RA, 'cobbles'); floor(g, 25.7, 29.6, RB, 'earth'); g.lathe([(20.9, RA - 5), (20.9, RA - .02)], LIME * .9, 60)
    # the inner ring: a street on one side and a square on the other. Left out: the steps (0), the roof where children sleep (95), the yard with the well (215)
    row(g, 9, 79, 13.5, 5.7, RA, True, (4.4, 6.6), SQ - RA, full=(12, 70)); bedhouse(g); row(g, 111.1, 204, 13.5, 5.7, RA, True, (4.5, 6.9), SQ - RA, full=(180,)); row(g, 239.5, 351, 13.5, 5.7, RA, True, (4.4, 6.4), SQ - RA)
    # the second: their doors look at the first ones' doors
    row(g, 185.5, 534.5, 23.2, 5.5, RA, False, (3.6, 6.2), 0, base=RA - RB, full=(188, 365, 390, 432, 452), pins={394: 5.9}, wide=(4.8, 6.8))
    # the third, that holds the rest of them in
    for a, b in ((52, 86.6), (93.4, 129), (231, 268.6), (275.4, 308)): row(g, a, b, 31.6, 4.4, RB, False, (3.0, 5.2), 0, base=5.2, wide=(4.4, 6.4), beds=.15)
    # steps up to the square, steps down to the gate
    flight(g, -.06, -16.62, RA, -10.68, SQ, 8, rug=RUGS[0], fat=.312)
    with g.at(0, 0, 0, rz=math.pi): flight(g, 0, -20.5, RA, -26.0, 14.4, 7, rug=RUGS[1], fat=.192)
    floor(g, 25.9, 30.8, 14.4, 'paving', 171, 189)
    # the yard with the well in it, between the square and the street, and the way down out of it
    w = mix(CHALK, C('#c9c2e2'), .35); floor(g, 10.6, 13.42, SQ, 'brick', 205, 226.4); floor(g, 13.4, 16.35, SQ, 'brick', 213, 226.4); g.lathe([(16.35, RA - 1), (16.35, SQ)], w, 6, a0=deg(213 - 90), a1=deg(226.4 - 90))
    with g.ring(16.25, 213): L = deg(13.4) * 16.25; g.box((L / 2, 0, SQ + .40), (L, .22, .90), w, .05); g.colbox((L / 2, 0, SQ + .5), (L, .24, 1.1)); [tuft(g, q, .02, SQ + .86, .26, LEAF, 10, C('#e8a0b0')) for q in (.7, 2.1, 3.3)]
    with g.at(0, 0, 0, rz=deg(213)): g.box((0, -14.85, (RA + SQ) / 2 + .3), (.22, 3.0, SQ - RA + 1.1), w, .05, cell=2.); g.colbox((0, -14.85, (RA + SQ) / 2 + .3), (.26, 3.0, SQ - RA + 1.2))
    with g.at(0, 0, 0, rz=deg(209.1)): flight(g, 1.96, -13.40, SQ, -16.55, RA, 8)
    with g.at(*at(215.7, 10.62), rz=deg(215.7) + math.pi): archwall(g, -2.0, 2.0, SQ - .3, SQ + 3.5, 1.9, 2.7, -.2, .2, w, out=True); g.box((0, 0, SQ + 3.55), (4.1, .56, .16), mix(w, WHITE, .4), .03, cell=2.); bracket(g, 1.45, -.72, SQ + 2.2, 2)
    well(g, *at(217.5, 13.3, SQ)); bolster(g, *at(213.6, 13.2, SQ), 1.4, .2, 3); x, y, _ = at(224.4, 15.0); pot(g, x, y, SQ, .42); palm(g, x, y, SQ + .5, 3.6, (.3, .2), 11, .62, lf=9)
    # the square: a pool nobody has ever found the bottom of, and it's always warm
    m = mix(LIME, WHITE, .4); g.lathe([(2.10, SQ - .3), (2.10, SQ + .34), (2.18, SQ + .38), (2.18, SQ + .46), (1.72, SQ + .46), (1.70, SQ - .5)], np.array([m * .9, m, m, WHITE, m, C('#3f8f9c')]), 28, solid=True); g.lathe([(1.71, SQ + .26), (.01, SQ + .26)], C('#4aa6b0'), 28); g.lathe([(.16, SQ - .4), (.16, SQ + .8)], m, 9); g.lathe([(.30, SQ + .62), (.33, SQ + .74), (.30, SQ + .92), (.20, SQ + 1.06), (.03, SQ + 1.12)], np.array([BRICK, CREAM, BRICK, CREAM, BRICK]), 10)
    for a in (40, 138, 232, 318):
        x, y, _ = at(a, 8.7); g.lathe([(.26, 0), (.26, .12), (.09, .22), (.07, 2.7), (.12, 2.78)], DARKW, 8, (x, y, SQ)); g.colbox((x, y, SQ + 1.4), (.24, .24, 2.8)); g.tube([(x - .5, y, SQ + 2.72), (x + .5, y, SQ + 2.72)], .035, DARKW, 5); [lantern(g, x + s * .46, y, SQ + 2.1, 1.25, cord=.42) for s in (-1, 1)]; g.lamp(x, y, SQ + 2.1, 1.5)
    for a, k in ((68, 1), (160, 3), (292, 0)): q = pick(WOOL); awning(g, *at(a, 9.25, SQ + 2.5), 3.0, 1.9, .5, q[0], CREAM, 7, rz=deg(a) + math.pi, zb=SQ)
    for a, r in ((22, 9.6), (52, 9.9), (100, 9.9), (183, 9.9), (252, 9.9), (338, 9.6)): x, y, _ = at(a, r); pot(g, x, y, SQ, R(.30, .40), plant=True)
    # carpets, end to end, all the way round. Two are at the washer's
    for i in range(20):
        if i in (2, 11): continue
        carpet(g, 18.55 + R(-.15, .15), 86 - i * 18 + R(-.6, .6), 5.1, 2.75, i * 3 + (i > 9))
    washed(g, 119, 6); washed(g, 344, 1)
    for a, r, k in ((8.6, 16.9, 0), (351.4, 16.9, 1), (185.2, 20.2, 2), (174.8, 20.2, 4), (205.4, 16.7, 2)): bolster(g, *at(a, r, RA), 1.5, .24, k)
    # Nadim's window. He isn't allowed out: he has a nose
    with g.ring(20.45, 34, False):
        c = mix(TEAL, WOOD, .5); W, D, z = 1.9, .85, RA + 2.45
        g.box((0, -D / 2, z), (W + .2, D + .1, .18), c * .8, .03, cell=9); g.box((0, -D + .05, z + .36), (W, .10, .62), c, .03, cell=9); [g.box((s * (W / 2 - .05), -D / 2, z + .36), (.10, D, .62), c, .03, cell=9) for s in (-1, 1)]; [g.box((s * (W / 2 - .06), -D + .06, z + 1.25), (.11, .11, 1.3), c * .8, .02, cell=9) for s in (-1, 1)]; g.box((0, -D / 2, z + 1.98), (W + .3, D + .2, .26), c, .04, cell=9); g.lathe([(1.05, 0), (.8, .34), (.3, .62), (0, .7)], c * .8, 10, (0, -D * .4, z + 2.1)); g.add([(-W / 2, -.03, z), (W / 2, -.03, z), (W / 2, -.03, z + 1.9), (-W / 2, -.03, z + 1.9)], [(0, 1, 2, 3)], C('#f2c070'), glow=.85, var=0); [g.prism([(s * .7 - .06, z - .08), (s * .7 + .06, z - .08), (s * .7 + .06, z - .5), (s * .7 - .06, z - .8)], -.40, 0, c * .8) for s in (-1, 1)]; g.lamp(0, -1.0, z + 1.2, 1.1); g.mark('window', 0, -.42, z + .1)
    # five towers. In each of them, something enormous, in a jumper
    tw = [mix(LIME, CORAL, .20), mix(CHALK, SKYW, .5), mix(LIME, PINK, .6), mix(LIME, GLAZE, .2), mix(CHALK, C('#c9c2e2'), .4)]; T = []
    for k, (a, r, y0, y1, w_, dc) in enumerate(((232.9, 13.45, RA - 1, 28.6, 3.5, GLAZE), (0, 29.7, RB - 5, 21.6, 3.5, C('#d08a5a')), (90, 31.6, RB - 7, 21.9, 3.4, LAPIS), (272, 31.6, RB - 7, 23.4, 3.4, C('#d08a5a')), (180, 28.6, 18.55, 19.4, 3.7, GLAZE))): tower(g, a, r, y0, y1, w_, tw[k], 3.0, dc); T.append(g.pts.pop('i'))
    # the gate, and the wall that goes with it
    c = tw[4]
    with g.at(*at(180, 28.6), rz=math.pi): archwall(g, -3.2, 3.2, 10, 18.6, 2.7, 3.0 + 4.4, -1.0, 1.0, c, out=True) if False else None
    with g.at(*at(180, 28.6, 14.4), rz=math.pi): archwall(g, -3.1, 3.1, 0, 4.4, 2.7, 3.15, -1.05, 1.05, c, out=True); [g.box((s * 2.2, 0, -2.4), (1.75, 2.1, 4.9), c, .05, cell=2.4) for s in (-1, 1)]; g.box((0, 0, 4.42), (6.5, 2.4, .2), mix(c, WHITE, .4), .04, cell=9); g.mark('gate', 0, 0, 0)
    [bracket(g, s * 1.98, 27.0, 16.45, 1 + s, 1., 1.) for s in (-1, 1)]
    [bracket(g, *q) for q in ()]; 
    for s in (-1, 1): x, y, _ = at(180 + s * 4.4, 27.2); bolster(g, x, y, 14.4, 1.5, .25, 1 + s)
    for a, b, z in ((-51.8, -3.6, RB), (3.6, 51.8, RB), (129.2, 173.6, 14.0), (186.4, 230.8, 14.0)):
        L = deg(b - a) * 29.0; c = mix(LIME, SAND, .22)
        with g.ring(29.0, a): g.box((L / 2, 0, z - 1.4), (L, .9, 8.2), c, .05, var=0); g.colbox((L / 2, 0, z - .8), (L, .9, 9.0)); [g.box((q, -.12, z + 2.95), (.62, .55, .62), mix(c, WHITE, .2), .04, cell=9) for q in np.arange(.6, L - .3, 1.25)]
    return g, T

def loud():
    """What's in the towers, each round its own middle, and what it has on."""
    obs = []; brass = C('#d8a23c')
    g = Geo('i0'); r, w = 1.12, 1.5                                          # a drum
    with g.at(0, 0, 1.38, ry=math.pi / 2): g.lathe([(.01, -w / 2), (r * .97, -w / 2), (r, -w / 2 + .05), (r * 1.10, 0), (r, w / 2 - .05), (r * .97, w / 2), (.01, w / 2)], np.array([CREAM, CREAM, WOOD, BRICK, WOOD, CREAM, CREAM]), 22); [g.tube([(r * 1.05 * math.cos(a), r * 1.05 * math.sin(a), -w * .42), (r * 1.12 * math.cos(a + .14), r * 1.12 * math.sin(a + .14), 0), (r * 1.05 * math.cos(a + .28), r * 1.05 * math.sin(a + .28), w * .42)], .025, CREAM, 4) for a in np.arange(11) * TAU / 11]
    for s in (-1, 1): [g.tube([(s * .5, q * 1.0, 0), (s * .5, -q * .55, .95)], .08, WOOD, 6) for q in (-1, 1)]
    obs.append(g); g = Geo('i1')                                              # a gong
    for s in (-1, 1): g.tube([(s * 1.18, 0, 0), (s * 1.18, 0, 2.6)], .09, DARKW, 7)
    g.tube([(-1.35, 0, 2.55), (1.35, 0, 2.55)], .10, DARKW, 7); [g.tube([(s * .45, 0, 2.5), (s * .45, 0, 2.05)], .02, CREAM, 4) for s in (-1, 1)]
    with g.at(0, 0, 1.32, rx=math.pi / 2): g.lathe([(.01, -.06), (.24, -.12), (.32, -.05), (.94, -.05), (.98, 0), (.94, .06), (.32, .06), (.24, .13), (.01, .10)], np.array([brass * 1.1, brass * 1.1, brass * .7, brass, brass * .8, brass, brass * .7, brass * 1.1, brass * 1.1]), 26)
    obs.append(g); g = Geo('i2')                                              # a wheel of bells
    for s in (-1, 1): g.tube([(s * .5, 0, 0), (s * .28, 0, 1.4)], .09, DARKW, 7)
    g.tube([(-.42, 0, 1.4), (.42, 0, 1.4)], .08, WOOD, 8); obs.append(g); g = Geo('r2'); g.tube([(-.10, 0, 1.4), (.10, 0, 1.4)], .13, WOOD, 8); g.tube([(0, 1.02 * math.cos(a), 1.4 + 1.02 * math.sin(a)) for a in np.linspace(0, TAU, 25)], .06, WOOD, 6, cap=False); [g.tube([(0, 0, 1.4), (0, math.cos(a), 1.4 + math.sin(a))], .045, WOOD, 5) for a in np.arange(4) * TAU / 4 + .4]
    for a in np.arange(9) * TAU / 9: g.lathe([(.17, -.34), (.15, -.26), (.11, -.12), (.07, -.04), (.01, 0)], brass, 9, (0, 1.06 * math.cos(a), 1.4 + 1.06 * math.sin(a)))
    obs.append(g); g = Geo('i3')                                              # two horns
    for s in (-1, 1): P = [(s * (1.5 * t - .25), s * .16, .95 + 1.25 * t ** 2.2) for t in np.linspace(0, 1.12, 9)]; g.tube(P, [.05, .06, .07, .09, .11, .14, .19, .27, .44], brass, 11, cap=False); g.tube([(s * .55, s * .16, 0), (s * .55, s * .16, 1.16)], .08, DARKW, 6)
    obs.append(g); g = Geo('i4')                                              # and the one that woke him
    g.lathe([(.98, 0), (1.02, .06), (.86, .22), (.72, .60), (.66, 1.05), (.52, 1.36), (.24, 1.52), (.01, 1.56)], np.array([brass * .7, brass * 1.1, brass, brass * .9, brass, brass * 1.1, brass, brass]), 22, (0, 0, .75)); g.lathe([(.90, .05), (.62, .6), (.01, 1.3)][::-1], C('#5a4030'), 18, (0, 0, .75)); g.tube([(0, 0, 2.2), (0, 0, 2.95)], .07, DARKW, 6); g.tube([(0, 0, 1.9), (0, 0, .75)], .04, DARKW, 5); g.blob((0, 0, .66), .17, DARKW, 2, .02); obs.append(g)
    for k, P in enumerate(([(1.42, .10), (1.46, .9), (1.44, 1.7), (1.20, 2.35), (.70, 2.78), (.15, 2.92)], [(1.34, .10), (1.34, .9), (1.30, 1.7), (1.16, 2.3), (.66, 2.74), (.12, 2.9)], [(1.38, .12), (1.44, .8), (1.42, 1.5), (1.24, 2.1), (.80, 2.58), (.15, 2.78)], [(1.34, .30), (1.50, .9), (1.52, 1.5), (1.40, 2.1), (.9, 2.6), (.15, 2.85)], [(1.18, .55), (1.24, .9), (1.10, 1.4), (.96, 1.9), (.70, 2.4), (.18, 2.66)])): g = Geo(f'w{k}'); cosy(g, P, k); obs.append(g)
    return obs

def loose():
    """The gate, the lid, the things under sheets."""
    obs = []; g = Geo('gate'); wd = mix(WOOD, DUSK, .15); [g.box((-1.32 + 2.64 * (i + .5) / 8, 0, 1.62), (.32, .20, 3.24), mix(wd, DARKW, R(0, .35)), .02, cell=9) for i in range(8)]; [g.box((0, s * .14, z), (2.6, .08, .20), DARKW, .02, cell=9) for z in (.5, 1.5, 2.5) for s in (-1, 1)]; [g.blob((x, s * .19, z), .05, C('#d8a23c'), 1, 0) for x in np.linspace(-1.1, 1.1, 6) for z in (.5, 1.5, 2.5) for s in (-1, 1)]; [g.tube([(s * .55, -.3, 1.02), (s * .55, -.36, .9), (s * .55, -.3, .78)], .03, DARKW, 5) for s in (-1, 1)]; g.box((0, 0, .05), (2.66, .34, .16), CREAM, .06, cell=9); obs.append(g)
    g = Geo('lid'); g.lathe([(.98, 0), (1.0, .03), (1.0, .10), (.96, .13), (.01, .14)], WOOD, 18); g.lathe([(.80, .13), (.88, .22), (.80, .34), (.45, .41), (.01, .43)], np.array([BRICK, BRICK, CREAM, BRICK, BRICK]), 16); g.blob((.05, .02, .56), (.30, .26, .20), STONE, 2, .16); obs.append(g)
    g = Geo('horn'); tin = C('#b9b4c8'); q = [(0, 0, 0), (.10, .01, .03), (.26, .02, .07), (.48, .03, .09), (.74, .03, .10), (.98, .03, .13), (1.14, .03, .17)]; g.tube(q, [.026, .022, .028, .044, .075, .125, .19], tin, 12, cap=False); g.tube([(a, b, c) for a, b, c in q[::-1]], [.180, .118, .069, .040, .024, .018, .020], C('#5b5470'), 12, cap=False); g.lathe([(.020, -.03), (.050, -.012), (.050, .012), (.020, .03)], C('#d9a441'), 9); obs.append(g)          # they don't look, they listen
    g = Geo('sock'); a, b = WOOL[1]; g.lathe([(.052, 0), (.062, .02), (.056, .05), (.054, .085), (.058, .12), (.056, .15), (.064, .155), (.064, .185), (.050, .19)], np.array([a * .8, a, b, a, b, a, b, b, b * .8]), 11); obs.append(g)
    g = Geo('slip'); V, F = ico(2); g.add(np.stack([V[:, 0] * .070, V[:, 1] * .125 - .045, np.maximum(-.75, V[:, 2]) * (.050 + .012 * smooth(.2, -.9, V[:, 1])) + .038], -1), F, BRICK, var=0); g.tube([(.052 * math.cos(t), .012 + .058 * math.sin(t), .072) for t in np.linspace(0, TAU, 13)], .014, CREAM, 6, cap=False); g.blob((0, -.115, .080), .026, CREAM, 1, .15); obs.append(g)
    g = Geo('cover'); a, b = DUSK, CREAM; f = lambda u, v: (lambda X: (-X, .52 - 1.42 * v, .15 + .30 * max(0, 1 - (X / .40) ** 2) ** .5 * (.86 + .16 * math.sin(math.pi * min(1, v * 1.2)) - .22 * v)))((u - .5) * .98); g.grid(f, 9, 12, lambda u, v: b if v < .1 or int(v * 11.99) % 4 == 2 else a, sway=lambda u, v: .10 * abs(u - .5), var=.01); obs.append(g)
    obs += [drape('s_chair', [(0, .22, 1.02, .22), (0, -.12, .50, .24)], stripe=DUSK), drape('s_table', [(0, 0, .74, .52)], folds=11, stripe=BRICK, sd=1), drape('s_lamp', [(0, 0, 1.62, .06), (0, 0, 1.34, .20)], slope=7, folds=7, sd=2), drape('s_sofa', [(-.55, .1, .82, .22), (0, .1, .82, .22), (.55, .1, .82, .22), (0, -.2, .46, .4), (-.6, -.2, .60, .12), (.6, -.2, .60, .12)], folds=13, stripe=OCHRE, sd=3), drape('s_cage', [(0, 0, 1.30, .14), (0, 0, 1.0, .30)], slope=8, folds=8, stripe=MOSS, sd=4)]
    # somebody's head makes a round top, and then there are shoulders
    under = lambda h, w=1.: [(0, 0, h, .03 * w), (0, 0, h - .02, .075 * w), (0, 0, h - .07, .115 * w), (0, 0, h - .16, .135 * w), (0, 0, h - .33, .185 * w), (0, 0, h - .50, .24 * w)]
    # hers: the headband goes on the outside, or how would anybody know? And the plait didn't fit
    g = drape('s_girl', under(1.30, 1.05), hem=.13, slope=7.5, folds=9, amp=.06, sd=.4, m=22, stripe=OCHRE); GO, HA = C('#d8a23c'), C('#33262f'); on = lambda h, a, o: (lambda q: q * np.array([1 + o / np.hypot(*q[:2]), 1 + o / np.hypot(*q[:2]), 1]))(g.skin(h, a)); g.tube([on(1.165 + .012 * math.sin(t), t, .006) for t in np.linspace(0, TAU, 23)], .020, GO, 6, cap=False); g.blob(on(1.17, math.pi / 2, .012), .040, GO, 2, .05); [g.blob(on(1.10 - .070 * i, math.pi / 2, .022) + np.array([.013 * (-1) ** i, 0, 0]), .060 - .003 * i, HA, 2, .04, 3., i) for i in range(8)]; g.blob(on(.565, math.pi / 2, .026), .036, GO, 2, .03); g.blob(on(.51, math.pi / 2, .030), .045, HA, 2, .10); obs.append(g)
    obs += [drape('s_big', under(1.24) + [(.165, .03, 1.02, .035), (-.165, .03, 1.02, .035), (0, .15, .74, .16)], hem=.12, slope=7.5, folds=8, amp=.06, sd=2.2, stripe=MOSS, m=20), drape('s_kid', under(1.08, 1.1), hem=.12, slope=7, folds=8, amp=.06, sd=1.7, stripe=DUSK, m=20)]
    g = drape('s_tiny', under(.86, 1.), hem=.08, slope=7.5, folds=7, amp=.05, sd=2.6, stripe=BRICK, m=20); [g.blob(g.skin(.715, -math.pi / 2) * np.array([1, .985, 1]) + np.array([s * .050, .008 * abs(s), 0]), (.026, .014, .036), C('#1d1830'), 2, 0) for s in (-1, 1)]; obs.append(g)          # he has done this before
    obs += [drape('s_goat', [(0, .42, .84, .16), (0, .1, .84, .19), (0, -.2, .86, .18), (0, -.48, 1.10, .10), (.09, -.44, 1.36, .015), (-.09, -.44, 1.36, .015), (0, -.70, .92, .07)], hem=.16, slope=6, folds=11, amp=.05, sd=3.1)]; return obs

if __name__ == '__main__':
    reset(); t0 = __import__('time').time(); g, T = city(); L = loud(); Q = loose(); print({q.name: sum(len(f) - 2 for f in q.F) for q in [g] + L + Q}, round(__import__('time').time() - t0, 1), 's'); obs = {q.name: to_object(q) for q in [g] + L + Q}; p = shots()
    if '-look' in sys.argv:
        from mathutils import Euler
        for k, (x, y, z, a) in enumerate(T):
            for n in 'iw': o = obs[f'{n}{k}']; o.location = (x, -z, y); o.rotation_euler = Euler((0, 0, a)); o.hide_render = n == ('i' if '-wool' in sys.argv else 'w')
        obs['gate'].location = (0, 28.6, 14.4); x, y, _ = at(217.5, 13.3); obs['lid'].location = (x, y, SQ + .8)
        for i, q in enumerate(Q[3:]): obs[q.name].location = (-4.2 + 1.55 * (i % 6), 4.2 + 1.7 * (i // 6), SQ)
        look(p + 'h_top.jpg', (0, -52, 60), (0, 1, 14), 36, (1100, 900)); look(p + 'h_square.jpg', at(6, 9.8, SQ + 2.6), at(200, 9, SQ + 1.6), 20, (1000, 640)); look(p + 'h_street.jpg', at(60, 18.8, RA + 1.6), at(33, 18.6, RA + 2.0), 22, (800, 640)); look(p + 'h_side.jpg', (150, 40, 46), (0, 0, 15), 54, (1400, 520), sun=(60, 0, 60)); look(p + 'h_gate.jpg', (3, 44, 17), (0, 28, 17), 24, (800, 640), sun=(50, 0, 40)); look(p + 'h_roof.jpg', at(97, 21.5, 23.5), at(95, 11, 20.5), 24, (800, 640), sun=(50, 0, 60)); look(p + 'h_sheets.jpg', (-.4, -3.4, SQ + 1.9), (-.2, 5.2, SQ + .5), 30, (1000, 640)); look(p + 'h_yard.jpg', at(211, 9.3, SQ + 1.7), at(217, 14, SQ + 1), 20, (800, 640)); look(p + 'h_wet.jpg', at(100, 19.2, RA + 1.7), at(119, 18.4, RA + 1.4), 24, (800, 640), sun=(50, 0, 60)); look(p + 'h_wet2.jpg', at(4, 18.4, RA + 1.7), at(344, 18.4, RA + 1.5), 24, (800, 640), sun=(50, 0, 60)); sys.exit()
