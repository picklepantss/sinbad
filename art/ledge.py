"""One shelf, in one yard, under one window. Forty times too big, because that is how big it is when you're as tall as a thimble.
A unit here is two and a half centimetres. x: 0 is the wall and -18 is where the shelf stops; z runs along it, from the sewing (-60)
to the bottle (+50). What's alive, what's made of light and what's made of glass is made in the game."""
from kit import *
OAK, OAK2, OAKD = C('#a8764c'), C('#c4925f'), C('#5e3b2c'); PLASTER, CLAY, CLAY2, SOIL, MOSS = C('#d9cdb8'), C('#c0714a'), C('#dc9a6c'), C('#4a3228'), C('#6f8a3e')
MADDER_, INDIGO_, STRAW, IVORY, IRON = C('#b83c3a'), C('#3c5490'), C('#e0b45c'), C('#efe3c8'), C('#57505c'); MINT, MINT2, MINTD = C('#6fa044'), C('#a7c860'), C('#39662f')
Z0, Z1, EDGE = -62, 58, -18.
WZ, WW, WH = -12., 40., 52.                                             # the window: middle, width, height
TR = dict(x0=-17.3, x1=-1.55, z0=-24., z1=2.4, h=5.0, t=.75)             # the clay trough: the only way past it is through something, or along the edge with the ants
class Tiny(Geo):
    def on(s, x, z, y=0., rz=0, sc=1, rx=0, ry=0): return s.at(x, -z, y, rz, sc, rx, ry)
def B(x, y, z): return (x, -z, y)                                       # the game's way round -> Blender's
def spline(P, n):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; q = np.linspace(0, d[-1], n); K = np.c_[[np.interp(q, d, P[:, k]) for k in range(P.shape[1])]].T
    for _ in range(max(2, n // len(P))): K[1:-1] = (K[:-2] + 2 * K[1:-1] + K[2:]) / 4
    return K

# ------------------------------------------------------------------ the board, and the wall behind it
def grain(x, z, k):
    w = noise3([[x * .22, z * .035, k * 9.]], 1., 4)[0]; r = math.sin((x + 1.6 * w) * 4.6 + 2.2 * noise3([[x * .6, z * .09, k]], 1., 7)[0]) * .5 + .5; f = noise3([[x * 5.5, z * .22, k * 3.]], 1., 2)[0]
    return np.clip(mix(OAK, OAK2, .55 * r + .25 * f + .15) * (1 - .22 * float(smooth(.72, 1., r))), 0, 1)
def board():
    g = Tiny('board'); T = 1.7; ks = [(-18., -12.15), (-11.95, -6.05), (-5.85, .2)]
    for k, (a, b) in enumerate(ks):
        nx, nz = 14, 72; knots = [(R(a + 1.2, b - 1.2), R(Z0 + 6, Z1 - 6), R(.35, .8)) for _ in range(3)]
        def col(u, v):
            x, z = a + (b - a) * u, Z0 + (Z1 - Z0) * v; c = grain(x, z, k); e = min(u, 1 - u) * (b - a)
            for kx, kz, kr in knots: d = math.hypot(x - kx, (z - kz) * .45); c = mix(c, OAKD, .8 * math.exp(-(d / kr) ** 2)); c = mix(c, OAK2, .3 * math.exp(-((d - kr * 1.6) / .3) ** 2))
            return mix(c, OAKD, .55 * float(smooth(.35, 0, e)))
        f = lambda u, v: B(a + (b - a) * u, -.10 * float(smooth(.10, 0, min(u, 1 - u))) + .035 * noise3([[u * 9, v * 14, k]], 1., 3)[0], Z0 + (Z1 - Z0) * (v))
        g.grid(lambda u, v: f(u, v), nx, nz, col, var=.02, blotch=.03)
        g.add([B(b, -.1, Z0), B(b, -.1, Z1), B(b, -T, Z1), B(b, -T, Z0)], [(0, 1, 2, 3), (3, 2, 1, 0)], OAKD, var=0); g.add([B(a, -.1, Z0), B(a, -.1, Z1), B(a, -T, Z1), B(a, -T, Z0)], [(3, 2, 1, 0), (0, 1, 2, 3)], OAKD if k else mix(OAK, OAK2, .5), var=0)
        for z in (Z0 + 1.6, -30.5, 21.2, Z1 - 1.6): g.lathe([(0, .10), (.20, .09), (.34, .03), (.36, -.04)][::-1], mix(IRON, C('#8a5a40'), R(0, .4)), 11, B((a + b) / 2 + R(-.5, .5), 0, z))
    n = 60; prof = [(-18., -.10), (-18.18, -.14), (-18.36, -.34), (-18.42, -.75), (-18.38, -1.3), (-18.2, -1.62), (-17.9, -1.7)]              # its front, worn round by sleeves
    def edge(u, v): t = v * (len(prof) - 1); i = min(len(prof) - 2, int(t)); q = t - i; a, b = prof[i], prof[i + 1]; w = .10 * noise3([[u * 40, v, 0]], 1., 5)[0]; return B(a[0] + (b[0] - a[0]) * q + w, a[1] + (b[1] - a[1]) * q, Z0 + (Z1 - Z0) * u)
    g.grid(lambda u, v: edge(1 - u, v), n, 6, lambda u, v: mix(grain(-17 + v * 3, Z0 + (Z1 - Z0) * (1 - u), 7), OAK2, .35 * math.exp(-((v - .25) / .2) ** 2)), var=.02)
    g.add([B(-18, 0, Z1), B(.2, 0, Z1), B(.2, -T, Z1), B(-18, -T, Z1)], [(0, 1, 2, 3), (3, 2, 1, 0)], OAKD); g.add([B(-18, 0, Z0), B(.2, 0, Z0), B(.2, -T, Z0), B(-18, -T, Z0)], [(3, 2, 1, 0), (0, 1, 2, 3)], OAKD)
    g.add([B(-18, -T, Z0), B(.2, -T, Z0), B(.2, -T, Z1), B(-18, -T, Z1)], [(0, 1, 2, 3), (3, 2, 1, 0)], OAKD * .8)
    g.colbox(B(-9.1, -1.5, -2), (18.4, Z1 - Z0, 3.)); return g
def inside(z, y):                                                       # is this bit of wall window?
    u = abs(z - WZ) / (WW / 2); return u < 1 and y < WH - WW / 2 + WW / 2 * math.sqrt(max(0, 1 - u * u)) * (1 + .30 * max(0, 1 - 1.4 * u))
def rim(n=36, d=0.):
    """the outline of the window, foot to foot"""
    r = WW / 2 + d; P = [(WZ - r, 0.), (WZ - r, WH * .28), (WZ - r, WH - WW / 2)]
    for i in range(1, n): t = math.pi - math.pi * i / n; P.append((WZ + r * math.cos(t), WH - WW / 2 + r * math.sin(t) * (1 + .30 * max(0, 1 - 1.4 * abs(math.cos(t))))))
    return P + [(WZ + r, WH - WW / 2), (WZ + r, WH * .28), (WZ + r, 0.)]
def wall():
    """limewash, which from here has hills in it"""
    g = Tiny('wall'); H, a, b = 74., Z0 - 40., Z1 + 40.
    def relief(z, y): return .55 * noise3([[z * .10, y * .10, 1.]], 1., 6)[0] + .22 * noise3([[z * .34, y * .34, 2.]], 1., 9)[0]
    def tint(z, y): w = noise3([[z * .06, y * .06, 5.]], 1., 3)[0]; c = mix(PLASTER, C('#c3b49f'), .5 + .5 * w); return mix(c, C('#a58f7c'), .45 * float(smooth(7, 0, y)) * (.6 + .4 * noise3([[z * .3, y * .3, 0]], 1., 8)[0]))
    P = np.array(rim(40, 1.6)); out = []                                # the opening, joined ring by ring to a rectangle
    K = 7; L = []
    for k in range(K + 1):
        t = (k / K) ** 1.5
        for z, y in P: u = (z - WZ) / (WW / 2 + 1.6); zz, yy = WZ + u * 34., y * (H - 2) / WH if abs(u) < .999 else min(y * 1.42, H - 2); L.append((z + (zz - z) * t, y + (yy - y) * t))
    m = len(P); V = [B(relief(z, y) - .3, y, z) for z, y in L]; F = [(k * m + i, k * m + i + 1, (k + 1) * m + i + 1, (k + 1) * m + i) for k in range(K) for i in range(m - 1)]; g.add(V, F + [f[::-1] for f in F], np.array([tint(z, y) for z, y in L]), var=0, blotch=.02)
    for z0, z1, n in ((a, WZ - 32.6, 14), (WZ + 32.6, b, 20)):
        zz = lambda u: z0 + (z1 - z0) * u; g.grid(lambda u, v: B(relief(zz(u), v * (H - 2)) - .3, v * (H - 2), zz(u)), n, 22, lambda u, v: tint(zz(u), v * (H - 2)), both=True, var=0, blotch=.02)
    g.grid(lambda u, v: B(relief(a + (b - a) * u, -30 + 30 * v) - .3, -30 + 30 * v, a + (b - a) * u), 40, 6, lambda u, v: tint(a + (b - a) * u, 0) * (.55 + .45 * v), var=0)
    g.grid(lambda u, v: B(relief(a + (b - a) * u, H - 2 + 40 * v) - .3, H - 2 + 40 * v, a + (b - a) * u), 30, 6, lambda u, v: tint(a + (b - a) * u, H), var=0)
    A, I = np.array(rim(40, 1.9)), np.array(rim(40, 0.)); W_, W2 = C('#7d5236'), C('#9a6a45')                       # a frame, in three steps
    prof = [(1.9, -.4), (1.9, .55), (1.3, .75), (1.2, 1.15), (.5, 1.25), (.35, .85), (0, .7), (0, -2.4)]; m = len(A)
    V = []; cc = []
    for d, o in prof: q = I + (A - I) * (d / 1.9); V += [B(-o, max(0, y), z) for z, y in q]; cc += [mix(W_, W2, float(np.clip(o, 0, 1.2)) / 1.2)] * m
    F = [(k * m + i, k * m + i + 1, (k + 1) * m + i + 1, (k + 1) * m + i) for k in range(len(prof) - 1) for i in range(m - 1)]; g.add(V, F + [f[::-1] for f in F], np.array(cc), var=.03)
    g.solid([B(-.2, 0, a), B(-.2, 0, b), B(-.2, 74, b), B(-.2, 74, a)], [(0, 1, 2, 3), (3, 2, 1, 0)]); return g
LAT = dict(beads=[], rods=[])
def lattice_():
    """turned wood: a bead, a spindle, a bead. Somebody made every one of them on a bow lathe, with his foot. (One of each here; LAT says where they all go)"""
    D, L_, M_ = C('#6b4430'), C('#96653f'), C('#7d5236'); s = 5.0; nz, ny = int(WW / s), int(WH / s) + 1; ok = {}
    for i in range(nz + 1):
        for j in range(ny + 1): z, y = WZ - WW / 2 + i * s, 1.4 + j * s; ok[i, j] = (z, y) if inside(z * .996 + WZ * .004, y + .4) and 0 < i < nz else None
    b = Tiny('bead'); b.lathe([(0, -1.02), (.55, -.92), (.95, -.42), (1.02, 0), (.95, .42), (.55, .92), (0, 1.02)], np.array([D, M_, L_, L_, L_, M_, D]), 12)
    r = Tiny('rod'); r.lathe([(q, t) for q, t in zip((.30, .30, .46, .52, .46, .30, .33, .50, .56, .50, .33, .30, .46, .52, .46, .30, .30), (0, .15, .18, .20, .22, .27, .40, .45, .5, .55, .60, .73, .78, .80, .82, .85, 1.))], np.array([D, D, L_, L_, L_, M_, M_, L_, L_, L_, M_, M_, L_, L_, L_, D, D]), 9)
    LAT['beads'] = [[round(p[0], 2), round(p[1], 2)] for p in ok.values() if p]; R_ = LAT['rods'] = []; rod = lambda z, y, dz, dy, L: R_.append([round(q, 2) for q in (z, y, dz, dy, L)])
    for (i, j), p in ok.items():
        if not p: continue
        for di, dj in ((1, 0), (0, 1)):
            if ok.get((i + di, j + dj)): rod(p[0] + di, p[1] + dj, di, dj, s - 2)
        for di, dj in ((-1, 0), (1, 0), (0, 1)):                        # and out to the frame where there isn't another bead
            if ok.get((i + di, j + dj)) is None:
                z, y = p; k = 1.
                while inside(z + di * k, y + dj * k) and k < 9: k += .25
                if k > 1.4: rod(z + di, y + dj, di, dj, k - 1)
        if j == 0: rod(p[0], 0, 0, 1, p[1] - 1)
    return [b, r]

# ------------------------------------------------------------------ somebody's sewing
CUSH = (-8.2, -53.0, 2.7, 2.15)                                         # the pincushion: x, z, how wide, how high
SOCKP = [(-8.4, 0, -39.6), (-8.3, .1, -36.5), (-7.6, .55, -33.2), (-7.2, 1.7, -30.2), (-7.6, 3.45, -27.4), (-8.0, 4.92, -24.8), (-8.0, 5.10, -22.4)]      # the floor of the sock
def spool_(g, x, z, y, col, s=1., rx=0, rz=0, solid=True, h=2.0):
    with g.on(x, z, y, rz, s, rx):
        w = C('#c89a62'); g.lathe([(0, 0), (.72, 0), (.78, .10), (.78, .22), (.52, .30), (.50, h - .30), (.78, h - .22), (.78, h - .10), (.72, h), (.24, h), (.20, h - .16), (0, h - .16)], np.array([w * .8] + [w] * 3 + [w * .8] * 2 + [w] * 3 + [mix(w, WHITE, .15), w * .4, w * .3]), 18)
        n = 13; P = []; K_ = []
        for i in range(n * 2 + 1): t = i / (n * 2); P.append((.70 + (.045 if i % 2 else -.03) + .10 * math.sin(math.pi * t), .30 + (h - .60) * t)); K_.append(col if i % 2 else col * .72)
        g.lathe(P, np.array(K_), 18, var=.01)
        if solid: g.solid(*cyl(.80, h))
def cyl(r, h, n=9, z=0.):
    V = [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), z) for i in range(n)] + [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), z + h) for i in range(n)]; return V, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [tuple(range(n, 2 * n)), tuple(range(n))[::-1]]
def button(g, x, z, y, r, col, rx=0, rz=0, holes=4, solid=True):
    with g.on(x, z, y, rz, 1, rx):
        t = .11 * r + .07; seg = 26; HR, hr = .30 * r, .13 * r; prof = [(0, 0), (r * .92, 0), (r, t * .4), (r * .98, t * .85), (r * .88, t), (r * .74, t * .80), (r * .62, t * .72), (0, t * .72)]; g.lathe(prof, np.array([col * .7, col * .7, col, mix(col, WHITE, .25), mix(col, WHITE, .3), col * .9, col, col]), seg, var=.02)
        for i in range(holes): a = TAU * (i + .5) / holes; g.lathe([(hr, t * .73), (hr * .8, t * .76), (0, t * .74)], np.array([col * .5, col * .22, col * .18]), 9, (HR * math.cos(a), HR * math.sin(a), 0), var=0)
        if solid: g.solid(*cyl(r * .96, t * .85))
WICK = (-2.6, -47.8)
def lamp_(g, d):
    x, z = WICK; g.lathe([(0, .02), (.80, .02), (.88, .12), (1.22, .52), (1.34, .86), (1.28, .92), (1.10, .62), (.70, .40), (0, .38)], np.array([mix(CLAY, CLAY2, .5)] * 4 + [CLAY2, CLAY2, mix(CLAY, SOIL, .5), SOIL, SOIL]), 18 if d else 8, B(x, 0, z))
    g.tube([B(x - 1.05, .74, z), B(x - 1.45, .90, z), B(x - 1.78, 1.02, z)], [.34, .27, .20], mix(CLAY, CLAY2, .7), 8 if d else 5, cap=False, squash=.6); g.tube([B(x - 1.5, .96, z), B(x - 1.80, 1.12, z), B(x - 1.90, 1.24, z)], [.10, .09, .05], SOIL, 5)
def sewing():
    g = Tiny('sewing'); seed(11); x, z, r, h = CUSH; RD = MADDER_
    with g.on(x, z):                                                    # stuffed with sawdust, sewn into eight, and stabbed by everybody
        n, m = 40, 12
        def f(u, v): a = u * TAU; t = v * math.pi * .60; q = 1 - .085 * math.exp(-(((u * 8 + .5) % 1 - .5) / .13) ** 2) * math.sin(min(math.pi, t * 1.1)); return (r * math.sin(t + .0) ** .82 * q * math.cos(a), r * math.sin(t) ** .82 * q * math.sin(a), h * (.52 + .50 * math.cos(t) - .10 * math.exp(-(t / .22) ** 2)))
        g.grid(lambda u, v: f(1 - u, v), n, m, lambda u, v: mix(RD * (.72 + .28 * float(smooth(1., .5, v))), C('#e0705a'), .22 * math.sin(v * 3)), var=.01, blotch=.04)
        for i in range(8): a = (i) / 8; g.tube([np.array(f(a, v)) * [1.0, 1.0, 1.0] + [0, 0, .03] for v in np.linspace(.03, .92, 12)], .045, STRAW, 5, cap=False)
        g.blob((0, 0, h * .97), (.30, .30, .14), STRAW, 2, .05); g.solid(*cyl(r * .80, h * .60, 12))
        V, F = ico(2); g.solid(np.array(V) * [r * .96, r * .96, h * .60] + [0, 0, h * .42], F)
        for a, t, L, c, ti in ((.3, .62, 2.3, '#e9e2d4', .5), (1.2, .80, 2.0, '#3c6fa8', .8), (2.1, .55, 2.6, '#eab03a', .35), (2.9, .84, 1.9, '#c23a44', .9), (3.8, .66, 2.4, '#4f9c8c', .55), (4.6, .86, 2.1, '#eab03a', .85), (5.5, .60, 2.5, '#e9e2d4', .45)):
            p = np.array((r * math.sin(t * 1.9) * math.cos(a) * .92, r * math.sin(t * 1.9) * math.sin(a) * .92, h * (.52 + .5 * math.cos(t * 1.9)) - .12)); d = np.array((math.cos(a) * ti, math.sin(a) * ti, 1.)); d /= np.linalg.norm(d); g.tube([p, p + d * L], [.034, .034], C('#cfd2d8'), 6, cap=False); g.blob(p + d * L, .17, C(c), 2, 0)
    # everybody's thread, and one of them has got away
    for x, z, col, s in ((-4.6, -56.4, INDIGO_, 1.35), (-2.6, -53.6, STRAW, 1.1), (-3.0, -50.2, C('#5f8f6a'), 1.25), (-12.6, -57.2, C('#efe3c8'), 1.45), (-14.6, -54.4, C('#a85a86'), 1.05), (-2.4, -45.6, C('#d9825a'), 1.0)): spool_(g, x, z, 0, col, s, rz=R(0, 6), h=2.0 if s < 1.3 else 2.6)
    spool_(g, -12.8, -48.6, .98, C('#c8343c'), 1.25, rx=math.pi / 2, rz=1.15); 
    with g.on(-12.8, -48.6, 0, 1.15): g.solid([(sx * .95, sy * 1.25 - 1.25, q) for sx in (-1, 1) for sy in (-1, 1) for q in (0, 1.9)], BOXF)
    P = spline([B(-12.2, .10, -47.3), B(-11.0, .09, -45.6), B(-8.6, .09, -46.6), B(-6.4, .09, -45.4), B(-6.6, .09, -42.8), B(-9.6, .09, -42.0), B(-10.0, .09, -40.4), B(-8.8, .10, -38.6), B(-8.2, .26, -35.6), B(-7.4, .92, -32.2), B(-7.3, 2.5, -29.0), B(-7.7, 4.1, -26.4), B(-7.4, 4.86, -24.3)], 90); g.tube(P, .085, np.array([C('#c8343c') * (.86 if i % 2 else 1.08) for i in range(len(P))]).clip(0, 1), 6, cap=True, var=0, blotch=0)
    # buttons, off everything he owns
    for x, z, y, r, c, rx, rz, k in ((-11.6, -51.2, 0, .85, '#efe3c8', 0, .3, 4), (-5.4, -48.6, 0, 1.05, '#3c5490', 0, 1.1, 4), (-5.2, -48.4, .19, .8, '#e0b45c', .06, .2, 2), (-15.2, -45.6, 0, .95, '#8a4a3c', 0, .5, 4), (-3.6, -42.4, 0, .7, '#efe3c8', 0, 1.9, 2), (-14.4, -41.0, 0, 1.15, '#4f9c8c', 0, .1, 4)): button(g, x, z, y, r, C(c), rx, rz, k)
    # a needle, standing in the crack between two boards, where you'd lose one
    with g.on(-11.0, -43.6, -.3, .4, 1, .12, .10): g.tube([(0, 0, 0), (0, 0, 1.2), (0, 0, 3.0)], [.03, .07, .085], C('#d6d9e0'), 7, cap=False); g.tube([(.10 * math.cos(a), 0, 3.32 + .34 * math.sin(a)) for a in np.linspace(-math.pi / 2, 1.5 * math.pi, 17)], .045, C('#d6d9e0'), 6, cap=False)
    # what he mends by. He's gone out and left it on
    lamp_(g, 1.); V, F = cyl(1.32, 1.0, 10); g.solid(np.array([tuple(q) for q in V], float) + [WICK[0], -WICK[1], 0], F)
    # scissors nobody has shut
    for s in (-1, 1):
        with g.on(-15.2, -50.0, .22 + .13 * (s > 0), .55 + s * .17): g.add([(-.42 * s, -3.2, 0), (.10 * s, -7.4, 0), (.26 * s, -3.2, 0), (-.42 * s, -3.2, .16), (.10 * s, -7.4, .05), (.26 * s, -3.2, .10), (0, 0, 0), (0, 0, .16), (.3 * s, 0, 0), (.3 * s, 0, .16)], [(3, 4, 5), (5, 4, 3), (0, 1, 4, 3), (3, 4, 1, 0), (1, 2, 5, 4), (4, 5, 2, 1), (3, 5, 9, 7), (7, 9, 5, 3), (0, 3, 7, 6), (6, 7, 3, 0), (2, 8, 9, 5), (5, 9, 8, 2)], C('#b9bcc6'), var=.02); g.tube([(s * .15, 0, .08), (s * .5, 1.4, .08)], .16, C('#8a8d98'), 7); g.tube([(s * .72 + .62 * math.cos(a), 2.25 + .95 * math.sin(a), .10) for a in np.linspace(0, TAU, 21)], .15, C('#8a8d98'), 7, cap=False)
    g.lathe([(.30, 0), (.30, .36), (.24, .48), (0, .52)], C('#8a8d98'), 12, B(-15.2, 0, -50.0))
    with g.on(-15.2, -50.0, 0, .55): g.solid([(sx * (.9 if sy < 0 else 1.5), sy, z_) for sx in (-1, 1) for sy in (-6.6, 3.1) for z_ in (0, .30)], BOXF)
    return g
def knight():
    """Zaki has been playing with a date stone since the spring"""
    g = Tiny('knight'); K_ = C('#5a3a30'); K2 = C('#8a5c46'); seed(3)
    g.lathe([(0, 0), (.92, 0), (.98, .10), (.94, .28), (.72, .40), (.78, .52), (.66, .66), (.50, .74), (0, .74)], np.array([K_] * 3 + [K2, K_, K2, K_, K_, K_]), 20)
    prof = [(.52, .70), (.60, 1.10), (.56, 1.55), (.66, 1.95), (.60, 2.42), (.38, 2.78), (.20, 2.96), (.14, 3.24), (-.02, 3.00), (-.22, 2.92), (-.60, 2.62), (-.96, 2.22), (-1.06, 2.00), (-.98, 1.80), (-.78, 1.76), (-.50, 1.92), (-.22, 1.90), (-.30, 1.62), (-.52, 1.24), (-.56, .70)]
    P = np.array(prof); c = P.mean(0); L = [(1., -.0), (.96, .20), (.84, .33), (.62, .40)]; V = []; n = len(P)
    for s in (1, -1):
        rows = [[(y, s * o * (1.15 if q[1] < 1.6 else .92), z) for q in P for y, z in [(c[0] + (q[0] - c[0]) * k, c[1] + (q[1] - c[1]) * k)]] for k, o in L]; W_ = [p for r_ in rows for p in r_]; F = [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i) for k in range(3) for i in range(n)] + [tuple(range(3 * n, 4 * n))]; g.add([(p[1], p[0], p[2]) for p in W_], F if s < 0 else [f[::-1] for f in F], np.array([mix(K_, K2, .1 + .25 * k) for k in range(4) for _ in range(n)]), var=0)
    for i in range(7): t = i / 6; y = .60 + .10 * math.sin(t * 5); g.blob((0, .64 - .36 * t ** 3, 1.0 + 1.75 * t), (.16, .20, .20), K2, 1, .05)
    for s in (-1, 1): g.blob((s * .37, -.42, 2.44), (.07, .13, .12), C('#efe3c8'), 1, 0); g.blob((s * .41, -.44, 2.44), (.04, .06, .06), C('#2a1a1c'), 1, 0)
    g.tube([(s * .30, -.92, 1.98) for s in (-1, 0, 1)], .03, C('#2a1a1c'), 5); g.solid(*cyl(.95, .74)); g.solid([(sx * .42, sy, z_) for sx in (-1, 1) for sy in (-.7, .62) for z_ in (.7, 2.95)], BOXF); return g

# ------------------------------------------------------------------ Daoud's sock
def sockat(t):                                                          # along it: where the floor is, how big round it is
    P = spline([B(*p) for p in SOCKP], 41); i = min(39, int(t * 40)); q = t * 40 - i; p = P[i] + (P[i + 1] - P[i]) * q; T = P[min(40, i + 1)] - P[max(0, i - 1)] if 0 < i else P[1] - P[0]; T = T / np.linalg.norm(T); r = float(np.interp(t, [0, .05, .12, .3, .46, .58, .8, .93, 1.0], [2.35, 2.25, 1.95, 1.95, 2.25, 2.15, 1.85, 1.55, 1.05])); return p, T, r
def sock():
    """knitted by his mother, for a much larger man than anybody she'd met. Every stitch is here, so the light comes in between them"""
    g = Tiny('sock'); seed(21); Y1, Y2 = C('#46689e'), C('#d8a04a'); rows, n = 62, 28; da = TAU / n
    def pt(t, a, k=1.):                                                 # a goes round from the floor; soft, so it sags
        p, T, r = sockat(min(1, max(0, t))); s = np.cross(T, [0, 0, 1.]); s /= np.linalg.norm(s); u = np.cross(s, T); h = r * (1.70 - .10 * math.sin(t * 9 + 1) - .07 * math.sin(t * 23)); x = math.sin(a) * r * 1.05; y = ((1 - math.cos(a)) / 2) ** .86 * h; w = .045 * noise3([[t * 9, math.cos(a) * 1.5, math.sin(a) * 1.5]], 1., 5)[0]; return p + s * x * (k + w) + u * (y * (k + w * .5) + (1 - k) * .25)
    ink = lambda t, a: Y2 if t < .085 or t > .845 or (.40 < t < .60 and math.cos(a) > .40) else Y1
    for i in range(rows):
        t0, t1 = (i - .22) / rows, (i + 1.12) / rows; tt = (i + .5) / rows
        for j in range(n):
            a = da * j
            if (tt > .955 and math.cos(a) < .35 - .25 * math.sin(j * 2.4)) or (tt > .925 and math.cos(a) < -.35 + .3 * math.sin(j * 1.7)): continue
            col = ink(tt, a) * R(.94, 1.06); k = .95 if tt < .13 and j % 2 else 1.; w = np.linalg.norm(pt(tt, a + da) - pt(tt, a)) * .27
            for sd in (-1, 1):                                          # two grains, leaning apart: a V, and the next one sits in it
                A, E_ = pt(t0, a + da * .10 * sd, k), pt(t1, a + da * .47 * sd, k); M_ = (A + E_) / 2; out = M_ - pt(tt, a, .5); out /= np.linalg.norm(out) + 1e-9; d = E_ - A; ax = np.cross(d, out); ax /= np.linalg.norm(ax) + 1e-9; q = .22; A2, E2 = A + d * q, E_ - d * q
                V = [A, A2 - ax * w, A2 + ax * w, E2 - ax * w, E2 + ax * w, E_, A2 + out * .13, E2 + out * .13]; F = [(0, 1, 6), (0, 6, 2), (1, 3, 7, 6), (2, 6, 7, 4), (3, 5, 7), (4, 7, 5)]
                if np.dot(np.cross(V[1] - V[0], V[6] - V[0]), out) < 0: F = [f[::-1] for f in F]
                g.add(V, F, np.clip(np.array([col * .62, col * .78, col * .78, col * .86, col * .86, col * .70, mix(col, WHITE, .10), mix(col, WHITE, .16)]), 0, 1), var=0, blotch=0)
    fl = lambda u, v: pt(u * .985, (v - .5) * 2.5, .955 - .03 * math.cos((v - .5) * 2.5)); g.grid(fl, 62, 14, lambda u, v: ink(u * .985, (v - .5) * 2.5) * (.80 if int(u * 62.01) % 2 else .62), both=True, var=.02)      # what's underfoot
    fs = lambda u, v: pt(u * .985, (v - .5) * 4.6, .955); U = [fs(i / 24, j / 12) for i in range(25) for j in range(13)]; g.solid(U, [(i * 13 + j, (i + 1) * 13 + j, (i + 1) * 13 + j + 1, i * 13 + j + 1) for i in range(24) for j in range(12)])
    ring = [pt(.004, a, 1.0) for a in np.linspace(0, TAU, 33)]; g.tube(ring, .20, Y2, 8, cap=False); return g                      # the top, rolled over
def darn():
    """the mending so far. uv.x: how far from either end, for the twanging"""
    g = Tiny('darn'); red = C('#d8433f'); p, T, r = sockat(.965); s = np.cross(T, [0, 0, 1.]); s /= np.linalg.norm(s); u = np.array([0, 0, 1.])
    for i in range(7):
        x = -1.15 + i * .30; y0, y1 = .12 + .06 * abs(x), 2.6 - .55 * x * x + .12 * math.sin(i * 2); P = [p + s * (x + .05 * math.sin(k * 1.2 + i)) + u * (y0 + (y1 - y0) * k / 8) - T * .1 for k in range(9)]; g.tube(P, .050, red, 6, cap=False, sway=[math.sin(math.pi * k / 8) for k in range(9)], var=.02)
    for j in range(4): y = 2.25 - j * .24; g.tube([p + s * (-1.25 + 2.0 * k / 12) + u * y - T * (.1 + .07 * (1 if (k + j) % 2 else -1)) for k in range(13)], .048, red, 6, cap=False, sway=[.4 * math.sin(math.pi * k / 12) for k in range(13)], var=.02)
    return g

# ------------------------------------------------------------------ the trough, and what grows in it
X0, X1, T0, T1, TH, TK = (TR[k] for k in ('x0', 'x1', 'z0', 'z1', 'h', 't'))
WAY = [(-8.0, -23.4), (-8.0, -21.0), (-9.6, -18.4), (-11.2, -15.6), (-10.0, -12.6), (-7.0, -11.0), (-5.2, -8.4), (-6.0, -5.4), (-8.8, -3.6), (-9.4, -.8), (-8.6, 2.0)]      # where the ground is trodden, by whom nobody knows
_way = spline([(x, 0, z) for x, z in WAY], 70)[:, [0, 2]]
def offway(x, z): return float(np.min(np.hypot(_way[:, 0] - x, _way[:, 1] - z)))
def soil(x, z):
    """how high the earth is"""
    w = offway(x, z); e = min(x - X0 - TK, X1 - TK - x, z - T0 - TK, T1 - TK - z); y = 4.15 + .55 * noise3([[x * .28, z * .28, 1.]], 1., 6)[0] + .16 * noise3([[x * .9, z * .9, 2.]], 1., 9)[0] + .55 * float(smooth(1.0, 3.2, w)); y -= .20 * float(smooth(1.1, 0, w)); y += .30 * float(smooth(1.4, .2, e)) * float(smooth(.6, 2., w))
    y = y + (4.94 - y) * float(smooth(3.4, .9, z - T0)) * float(smooth(2.6, 1.2, abs(x + 8))); y = y + (4.94 - y) * float(smooth(3.4, .9, T1 - z)) * float(smooth(3., 1.4, abs(x + 8.6))); d = math.hypot(x + 11.6, (z + 7.6) * .85); return y - .52 * float(smooth(2.3, 1.1, d))                 # (a hollow, with some of this evening's watering still in it)
def trough():
    g = Tiny('trough'); seed(31); cx, cz, w, l = (X0 + X1) / 2, (T0 + T1) / 2, X1 - X0, T1 - T0
    def ring(d, y, n=11, r=1.3):
        r = max(.15, r - d); hx, hz = w / 2 - d, l / 2 - d; P = []
        for kx, kz, a0 in ((1, 1, 0), (-1, 1, 1), (-1, -1, 2), (1, -1, 3)):
            for i in range(n): a = (a0 + i / (n - 1)) * math.pi / 2; P.append((cx + kx * (hx - r) + r * math.cos(a), y, cz + kz * (hz - r) + r * math.sin(a)))
        out = []
        for i in range(len(P)):
            a, b = P[i], P[(i + 1) % len(P)]; m = max(1, int(math.hypot(a[0] - b[0], a[2] - b[2]) / 1.1)); out += [(a[0] + (b[0] - a[0]) * k / m, y, a[2] + (b[2] - a[2]) * k / m) for k in range(m)]
        return out
    prof = [(.9, 0), (.55, .10), (.45, .9), (.36, 1.7), (.20, 1.85), (.20, 2.05), (.34, 2.2), (.30, 3.4), (.20, 3.55), (-.18, 3.75), (-.26, 4.1), (-.26, 4.7), (-.12, 4.96), (.14, 5.04), (.50, 5.0), (.68, 4.82), (.74, 4.3), (.74, 3.6)]
    base = ring(0, 0); m = len(base); V = []; K_ = []
    def at(d, y): return [(x - d * nx, y, z - d * nz) for (x, _, z), (nx, nz) in zip(base, N)]
    N = []
    for i in range(m): a, b = base[i - 1], base[(i + 1) % m]; t = np.array((b[0] - a[0], b[2] - a[2])); t /= np.linalg.norm(t); N.append((t[1], -t[0]) if (t[1] * (base[i][0] - cx) - t[0] * (base[i][2] - cz)) > 0 else (-t[1], t[0]))
    for k, (d, y) in enumerate(prof):
        for i, (x, yy, z) in enumerate(at(d, y)): n_ = noise3([[x * .5, y * .8, z * .5]], 1., 3)[0]; V.append(B(x + .05 * n_, yy + .04 * n_, z)); c = mix(CLAY, CLAY2, .35 + .4 * n_ + (.35 if y > 4.9 else 0)); c = mix(c, C('#e8dcc4'), .55 * float(smooth(.1, .5, noise3([[x * .22, y * .9, z * .22]], 1., 12)[0])) * float(smooth(4.6, 1., y)) * .8); K_.append(c * (.55 if k > 15 else 1))      # (lime, where the water has come through)
    F = [(k * m + i, k * m + (i + 1) % m, (k + 1) * m + (i + 1) % m, (k + 1) * m + i) for k in range(len(prof) - 1) for i in range(m)]; g.add(V, F + [f[::-1] for f in F], np.array(K_), var=0, blotch=.03)
    S = [B(*p) for d, y in ((.45, 0), (-.2, 4.0), (-.2, 4.85), (.1, 5.02), (.55, 5.0), (.74, 4.6), (.74, 3.4)) for p in at(d, y)]; g.solid(S, [(k * m + i, k * m + (i + 1) % m, (k + 1) * m + (i + 1) % m, (k + 1) * m + i) for k in range(6) for i in range(m)] + [(k * m + i, (k + 1) * m + i, (k + 1) * m + (i + 1) % m, k * m + (i + 1) % m) for k in range(6) for i in range(m)])
    nx, nz = 40, 66; ex = lambda u: X0 + .6 + (w - 1.2) * u; ez = lambda v: T0 + .6 + (l - 1.2) * v
    def dirt(u, v): x, z = ex(u), ez(v); a = noise3([[x * .7, z * .7, 0]], 1., 4)[0]; q = offway(x, z); c = mix(SOIL, C('#6b4a38'), .45 + .45 * a); c = mix(c, C('#8a6549'), .55 * float(smooth(1.3, .2, q))); mo = float(smooth(.05, .42, noise3([[x * .33, z * .33, 7.]], 1., 2)[0])) * float(smooth(.9, 2.2, q)); c = mix(c, mix(MOSS, C('#8fa848'), .5 + .5 * a), .92 * mo); d = math.hypot(x + 11.6, (z + 7.6) * .85); return mix(c, C('#2f2230'), .6 * float(smooth(2.2, 1.2, d)))
    G_ = lambda u, v: B(ex(u), soil(ex(u), ez(v)), ez(v)); g.grid(G_, nx, nz, dirt, both=False, var=.03, blotch=.03); U = [G_(i / 28, j / 44) for i in range(29) for j in range(45)]; g.solid(U, [q for i in range(28) for j in range(44) for q in [(i * 45 + j, i * 45 + j + 1, (i + 1) * 45 + j + 1, (i + 1) * 45 + j), (i * 45 + j, (i + 1) * 45 + j, (i + 1) * 45 + j + 1, i * 45 + j + 1)]])
    for _ in range(150):                                                # crumbs of it, and grit
        x, z = R(X0 + 1.1, X1 - 1.1), R(T0 + 1.1, T1 - 1.1); r = R(.05, .20) if offway(x, z) > 1. else R(.04, .09); g.blob(B(x, soil(x, z) + r * .3, z), (r, r * R(.7, 1), r * .8), mix(SOIL, C('#9a7a5c'), R(0, .7)), 1, .25, sd=R(0, 9))
    for x, z, r, c in ((-12.4, -20.8, .75, '#b9a58c'), (-4.3, -19.0, .62, '#a89a94'), (-12.2, -12.4, .55, '#c9b49a'), (-3.8, -13.6, .8, '#9c8f8a'), (-11.7, -3.0, .66, '#b9a58c'), (-4.0, -2.2, .7, '#a89a94')): g.blob(B(x, soil(x, z) + r * .22, z), (r, r * .8, r * .62), C(c), 2, .14, sd=x, solid=True)
    return g
def leaf(g, p, d, up, L, W_, col, curl=.35, fold=.16, n=5, sway=.2, back=None):
    """mint: a fold down the middle, quilted between the veins, teeth along the edge"""
    d = np.asarray(d, float); d /= np.linalg.norm(d); s = np.cross(d, up); s /= np.linalg.norm(s) + 1e-9; u = np.cross(s, d); V = []; K_ = []; S_ = []; a1 = mix(col, MINT2, .55)
    for i in range(n + 1):
        t = i / n; q = math.sin(math.pi * min(1, .06 + t * .97) ** .74) ** .9 * W_ * .5 if i < n else 0.; c = np.asarray(p) + d * L * (t - .12 * curl * t * t) - u * L * curl * t * t * .55; tooth = 1 + (.10 if i % 2 else -.04)
        for k, w in enumerate((-1, -.52, 0, .52, 1)): puff = .045 * L * (abs(w) == .52) * (1 if i % 2 else .3); V.append(c + s * q * w * (tooth if abs(w) == 1 else 1) + u * (fold * abs(w) * q * 1.5 + puff)); K_.append(a1 if w == 0 else mix(col, MINTD, .30 * (i % 2 == 0) + .12) if abs(w) == .52 else mix(col, MINT2, .22)); S_.append(sway * t ** 1.4)
    F = [(i * 5 + k, i * 5 + k + 1, (i + 1) * 5 + k + 1, (i + 1) * 5 + k) for i in range(n) for k in range(4)]; g.add(V, F, np.array(K_), sway=S_, var=.04, blotch=.03)
STEMS = [(-12.6, -21.8, 8.6, .20), (-4.9, -21.6, 9.4, .22), (-12.9, -18.4, 7.2, .18), (-5.6, -18.2, 10.4, .23), (-7.2, -16.0, 7.8, .19), (-3.7, -16.2, 8.8, .20), (-13.0, -15.0, 9.8, .22), (-8.0, -14.6, 5.4, .15), (-12.4, -11.4, 8.0, .19), (-3.7, -11.2, 10.0, .22), (-8.2, -8.8, 9.2, .22), (-7.5, -7.4, 6.4, .17), (-3.6, -6.2, 8.6, .20), (-13.2, -9.6, 7.4, .18), (-13.1, -5.4, 9.0, .21), (-8.4, -5.9, 5.2, .15), (-4.0, -3.0, 9.6, .22), (-5.8, -1.4, 7.0, .18), (-12.6, -2.0, 8.4, .20), (-11.9, .4, 6.2, .16), (-4.6, .6, 7.8, .19),
         (-16.0, -21.2, 8.2, .20), (-15.9, -17.4, 9.4, .22), (-16.3, -10.6, 7.6, .18), (-15.5, -7.2, 10.2, .23), (-16.1, -3.2, 8.8, .20), (-15.0, .4, 7.0, .18), (-2.6, -20.0, 9.0, .20), (-2.5, -13.4, 8.2, .19), (-2.6, -8.4, 7.4, .18), (-2.5, -4.6, 9.4, .21), (-2.7, -.2, 6.6, .17)]
SHROOMS = [(-14.5, -18.9, .95, .62), (-14.9, -16.9, 1.45, .80), (-14.2, -14.9, 1.95, .92)]      # x, z, how high, how wide. As good as a drum
def mint():
    """what the tea was made of. Its trunks are square; nobody has ever been small enough to notice"""
    g = Tiny('mint'); seed(41); st = Tiny('stems'); STK, STK2 = C('#7a5a62'), C('#7f9a4e')
    for si, (x, z, h, r) in enumerate(STEMS):
        y0 = soil(x, z) - .3; lx, lz = R(-.9, .9), R(-.9, .9); off = offway(x, z)
        def P(t): return np.array(B(x + lx * t * t * 1.3 + .10 * math.sin(t * 9 + si), y0 + h * t, z + lz * t * t * 1.3 + .10 * math.cos(t * 8 + si)))
        nn = int(h / 1.05); K_ = [mix(STK, STK2, float(smooth(.1, .6, k / nn))) for k in range(nn + 1)]
        st.tube([P(k / nn) for k in range(nn + 1)], [r * (1.25 if k == 0 else 1) * (1 - .55 * k / nn) for k in range(nn + 1)], np.array(K_), 4, cap=False, sway=[.10 * (k / nn) ** 2 for k in range(nn + 1)], var=.03)
        for k in range(1, nn): st.lathe([(r * 1.0 * (1 - .5 * k / nn), -.10), (r * 1.55 * (1 - .5 * k / nn), 0), (r * 1.0 * (1 - .5 * k / nn), .10)], K_[k], 7, P(k / nn), sway=.10 * (k / nn) ** 2)
        a0 = R(0, TAU); flower = si % 5 == 2
        for k in range(1, nn + 1):
            t = k / nn; p = P(t); a = a0 + k * math.pi / 2 + R(-.25, .25); L = (2.35 - 1.35 * t) * R(.85, 1.12); low = p[2] - 4.6
            if low < 1.9 and (off < 2.6 or min(math.hypot(x - q[0], z - q[1]) for q in SHROOMS) < 2.4): continue                       # nobody likes being slapped in the face by a leaf
            for s in (0, 1): b = a + s * math.pi; d = np.array((math.cos(b), math.sin(b), .42 - .5 * (1 - t) + R(-.12, .12))); leaf(g, p + d * r * .6, d, [0, 0, 1.], L, L * .62, mix(MINT, MINTD, R(0, .55)), R(.25, .75), sway=.10 * t * t + .16)
        top = P(1.)
        if flower:
            for j in range(6): yy = j * .34; [st.blob(top + [q * .20 * (1 - j / 8) * math.cos(b), q * .20 * (1 - j / 8) * math.sin(b), yy + .1] , .15 * (1 - j / 9), mix(C('#c9a6d8'), C('#efe0f2'), R(0, 1)), 1, .1, sway=.16) for q, b in [(1.3, TAU * i / 7 + j) for i in range(7)]]
            st.tube([top, top + [0, 0, 2.1]], [.07, .03], STK2, 5, sway=.16)
        else:
            for j in range(6): b = a0 + j * 2.4; d = np.array((math.cos(b), math.sin(b), 1.1 + .25 * j)); leaf(g, top - [0, 0, .1], d, [0, 0, 1.], R(.55, .95), R(.34, .5), mix(MINT2, MINT, R(0, .6)), .5, sway=.24)
    for _ in range(64):                                                 # seedlings, round leaves on a thread
        x, z = R(X0 + 1.3, X1 - 1.3), R(T0 + 1.6, T1 - 1.6)
        if offway(x, z) < .95 or math.hypot(x + 11.6, z + 7.6) < 1.8: continue
        y = soil(x, z); hh = R(.35, .95); a = R(0, TAU); st.tube([B(x, y - .05, z), B(x + .05, y + hh, z)], .025, MINT2, 4, sway=[0, .14]); [leaf(g, B(x + .05, y + hh, z), (math.cos(a + s * math.pi), math.sin(a + s * math.pi), .35), [0, 0, 1.], R(.30, .42), .30, MINT2, .4, .05, 3, .18) for s in (0, 1)]
    for x, z, a, L in ((-10.6, -19.8, .6, 1.7), (-6.9, -13.0, 2.2, 1.5), (-10.9, -13.7, 4.0, 1.9), (-5.0, -9.9, 5.2, 1.4), (-7.6, -2.0, 1.2, 1.6), (-9.0, -16.8, 3.1, 1.3)): leaf(g, B(x, soil(x, z) + .14, z), (math.cos(a), math.sin(a), .05), [0, 0, 1.], L, L * .6, mix(C('#b98a4a'), C('#7d6a3a'), R(0, 1)), -.45, .3, sway=0)      # last week's
    for x, z, h, w in SHROOMS: y = soil(x, z); st.lathe([(.16, 0), (.12, h * .5), (.11, h * .92)], C('#efe6d2'), 9, B(x, y - .05, z)); st.lathe([(.11, h * .80), (w * .98, h * .80), (w, h * .86), (w * .90, h * 1.0), (w * .58, h + .20), (0, h + .27)], np.array([C('#d9c4a8'), C('#e6d2b4'), C('#c4744a'), C('#c9623e'), C('#d57a4e'), C('#dc8a5a')]), 18, B(x, y - .05, z)); [st.blob(B(x + w * .62 * math.cos(a), y + h + .06 + .06 * q, z + w * .62 * math.sin(a)), (.10, .10, .035), C('#f4e6cc'), 1, .1) for q, a in enumerate((.4, 1.9, 3.1, 4.4, 5.5))]
    for x, z in ((-12.7, -16.9), (-12.1, -16.5), (-12.5, -16.1), (-4.2, -7.7), (-3.9, -7.2)): y = soil(x, z); h = R(.55, 1.0); st.lathe([(.075, 0), (.06, h * .8), (.05, h)], C('#efe6d2'), 7, B(x, y - .05, z)); st.lathe([(.05, h * .86), (.30 * h + .06, h * .84), (.27 * h + .06, h * .98), (.16 * h, h * 1.12), (0, h * 1.17)], np.array([C('#d9c4a8'), C('#c98a5a'), C('#c07a4a'), C('#d99a64'), C('#e0a874')]), 11, B(x, y - .05, z))
    return [g, st]

# ------------------------------------------------------------------ the bottle's end of it: somebody has tucked it in
BZ, BY = 43.8, 4.72                                                     # the middle of its belly; how high the middle of it is. It lies along the shelf with its neck to the north
BOTTLE = [(0, -5.0), (2.80, -5.0), (3.12, -4.52), (2.64, -3.96), (4.20, -2.0), (4.72, 0), (3.92, 2.0), (2.0, 3.6), (1.62, 5.0), (1.56, 7.6), (2.06, 8.0), (2.06, 8.6), (1.62, 8.8)]      # (how far out, how far towards the cork). A little fatter in the neck than it is; it has to have a door in it
def softbox(g, w, d, h, col, seam, n=5, puff=2.6, dent=None, solid=True):
    def f(sx, sy, top): q = (1 - abs(sx) ** puff) * (1 - abs(sy) ** puff); e = 1 - .07 * (sx * sx * sy * sy); z = h * (.5 + .5 * q ** .42 * top); z -= dent(sx * w / 2, sy * d / 2) if dent and top > 0 else 0; return (sx * w / 2 * e, sy * d / 2 * e, max(.02, z))
    m = 22; crease = lambda sx, sy: .10 * math.sin(sx * 9 + sy * 3) * (abs(sy) > .72) + .08 * math.sin(sy * 11) * (abs(sx) > .72)
    for top in (1, -1): g.grid((lambda u, v: f(2 * u - 1, 2 * v - 1, top)) if top > 0 else (lambda u, v: f(1 - 2 * u, 2 * v - 1, top)), m, m, lambda u, v: np.clip(col * (1 + crease(2 * u - 1, 2 * v - 1)) * (.80 if top < 0 else 1), 0, 1), var=.01, blotch=.02)
    P = [f(*p, 0) for p in [(-1 + 2 * i / 14, -1) for i in range(14)] + [(1, -1 + 2 * i / 14) for i in range(14)] + [(1 - 2 * i / 14, 1) for i in range(14)] + [(-1, 1 - 2 * i / 14) for i in range(15)]]; g.tube(P, .09, seam, 6, cap=False)
    if solid: k = 14; V = [f(-1 + 2 * i / k, -1 + 2 * j / k, 1) for i in range(k + 1) for j in range(k + 1)]; g.solid(V, [(i * (k + 1) + j, (i + 1) * (k + 1) + j, (i + 1) * (k + 1) + j + 1, i * (k + 1) + j + 1) for i in range(k) for j in range(k)]); g.solid([f(sx, sy, 0)[:2] + (q,) for sx in (-1, 1) for sy in (-1, 1) for q in (0, h * .5)], BOXF)
PIL = (-9.0, 33.6)                                                      # Mimi's, from the doll's bed
def bedding():
    g = Tiny('bedding'); seed(51); W_, PK, BL = C('#f3ead8'), C('#d98a86'), C('#4f8f94')
    with g.on(*PIL, 0): softbox(g, 7.4, 7.2, 3.3, W_, PK, dent=lambda x, y: .42 * math.exp(-(x / 1.6) ** 2) * float(smooth(1.4, -2., y)))
    return g
LINE = [(-5.0, 2.80), (-4.52, 3.12), (-3.96, 2.64), (-3.2, 3.36), (-2.0, 4.20), (-.9, 4.62), (0, 4.72), (1.0, 4.52), (2.0, 3.92), (2.9, 2.86)]      # the same line, a little closer together: see bottle.js
def blanket():
    """one of Mimi's handkerchiefs, over his feet"""
    g = Tiny('blanket'); seed(53); W_, BL = C('#f3ead8'), C('#4f8f94')
    def f(u, v):                                                        # over the belly from one side of the shelf to the other
        z = BZ + 1.7 + 4.3 * v; x = (u - .5) * 2; r = float(np.interp(-(z - BZ), [q[0] for q in LINE], [q[1] for q in LINE])) + .24; r = max(r, 3.5); a = x * 1.62; L = max(0, abs(x) - .60) / .40; fold = .22 * math.sin(v * 17 + x * 2) * L
        if abs(a) < 1.02: X, Y = (r + .06) * math.sin(a), BY + (r + .06) * math.cos(a)
        else: s = math.copysign(1, a); X, Y = s * ((r + .06) * math.sin(1.02) + (abs(a) - 1.02) * 1.9 + fold + .5 * L * L), (BY + (r + .06) * math.cos(1.02)) * (1 - L) ** 1.15 + .06 + .10 * abs(math.sin(v * 9 + x)) * (L > .85)
        return B(-9 + X, max(.07, Y), z + .10 * math.sin(x * 7))
    def dye(u, v): e = min(u, 1 - u) * 2.4, min(v, 1 - v); k = min(e); return W_ if .05 < k < .10 else BL * (.92 + .08 * math.sin(v * 17 + u * 9))
    g.grid(f, 60, 22, dye, both=True, var=.01, blotch=.03); g.grid(lambda u, v: tuple(np.array(f(u, 0)) + [0, -v * 1.0, .16 + .10 * math.sin(v * 3)]), 60, 4, lambda u, v: W_ if v < .4 else mix(BL, W_, .25), both=True, var=.01)
    return g
def gifts():
    """what people have left him, on the step. He'd have to come out to fetch it"""
    g = Tiny('gifts'); seed(57); SU, SD, CI, CD = C('#f7f0e2'), C('#e2d3bb'), C('#d8935a'), C('#a9623a'); x0, z0 = -6.4, 28.0
    W1, D1, H1 = 1.02, .78, .40
    def lump(x, y, z, yaw):
        with g.on(x, z, yaw, y): g.box((0, 0, H1 / 2), (W1, D1, H1), mix(SU, SD, R(0, .5)), .06, cell=.5, var=.05, blotch=.05); [g.blob((R(-.44, .44) * W1, R(-.44, .44) * D1, H1), (.05, .05, .03), pick([SU, SD, C('#ffffff')]), 1, .2) for _ in range(4)]
    for i in range(7):                                                  # sugar, built like a flight of stairs by somebody who can't leave a thing alone
        z = 25.5 + D1 * i
        for k in (-1, 0, 1):
            for j in range(i + 1):
                if k == 0 and j < i: continue                           # nobody will ever see that one
                lump(-7.9 + k * (W1 + .03) + .035 * math.sin(i * 7 + j * 3 + k), H1 * j, z + .02 * math.sin(j * 5 + i + k), .035 * math.sin(i * 3 + j * 5 + k * 2))
    a, b, z0, z1 = -7.9 - 1.5 * W1 - .03, -7.9 + 1.5 * W1 + .03, 25.5 - D1, 25.5 + D1 * 6.5; g.solid([(a, -z0, 0), (b, -z0, 0), (a, -z1, H1 * 7), (b, -z1, H1 * 7), (a, -z1, 0), (b, -z1, 0)], [(0, 1, 3, 2), (2, 3, 5, 4), (0, 2, 4), (1, 5, 3), (0, 4, 5, 1)])      # (feet go up it as if it were a ramp)
    # and the spoon the honey came on, which makes a very good bridge
    a, b = np.array(B(-4.7, .62, 25.2)), np.array(B(-6.0, 3.40, 33.2)); ax = b - a; L = np.linalg.norm(ax); ax /= L; side = np.cross(ax, (0, 0, 1)); side /= np.linalg.norm(side); up = np.cross(side, ax); hw = lambda v: .50 + .12 * math.sin(v * 3.1) + .16 * float(smooth(.86, 1., v))
    def stick(u, v): t = u * TAU; return tuple(a + ax * L * v + side * hw(v) * math.copysign(abs(math.cos(t)) ** .7, math.cos(t)) + up * .17 * math.copysign(abs(math.sin(t)) ** .8, math.sin(t)))
    g.grid(stick, 18, 22, lambda u, v: mix(CI, CD, .5 + .5 * math.sin(u * 19 + math.sin(v * 7) * 1.8)), var=.03, blotch=.05); fan = [stick(i / 18, 1.) for i in range(18)]; g.add(fan, [tuple(range(18))], CI)
    c0 = a - ax * 1.35 - up * .05
    def bowl(u, v): t = u * TAU; q = 1 - v; r = math.sqrt(max(0, 1 - q * q)) if v < .5 else math.sqrt(max(0, 1 - q * q)) ; return tuple(c0 + ax * 1.62 * r * math.cos(t) + side * 1.22 * r * math.sin(t) - up * .62 * q + up * .10)
    g.grid(bowl, 26, 9, lambda u, v: mix(CI, CD, .5 + .5 * math.sin(u * 23 + v * 5)) if v > .3 else mix(CI, C('#e6a53a'), .8 - v), both=True, var=.03, blotch=.05)
    g.solid([tuple(a + side * .60 * s_ + up * h_ + ax * (L * e)) for s_ in (-1, 1) for h_ in (-.3, .16) for e in (0, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (1, 5, 7, 3), (0, 2, 6, 4)])
    # a date, and an almond
    g.blob(B(-2.6, .62, 28.0), (.62, 1.15, .60), C('#8a4a2c'), 3, .10); g.tube([B(-2.6, .62, 26.9), B(-2.62, .70, 26.6)], .10, C('#c9a36a'), 6); g.solid([(-2.6 + sx * .5, -(28.0 + sz * .95), z_) for sx in (-1, 1) for sz in (-1, 1) for z_ in (0, 1.1)], BOXF)
    g.blob(B(-2.2, .36, 30.4), (.55, .92, .34), C('#c98f5a'), 3, .06); g.solid([(-2.2 + sx * .45, -(30.4 + sz * .75), z_) for sx in (-1, 1) for sz in (-1, 1) for z_ in (0, .62)], BOXF)
    return g
def wedge():
    """two buttons, so that it shouldn't roll. Daoud thinks of things"""
    g = Tiny('wedge'); button(g, 0, 0, 0, 1.25, C('#8a4a3c'), solid=False); return g
def saucer():
    """for the cat"""
    g = Tiny('saucer'); W_, BL = C('#eee6d6'), C('#4a6fa0'); g.lathe([(0, .10), (1.5, .0), (1.7, .10), (2.7, .72), (3.05, .98), (3.12, 1.06), (3.02, 1.10), (2.6, .86), (1.9, .46), (0, .40)], np.array([W_ * .7, W_ * .7, W_ * .8, W_, BL, W_, W_, BL, W_, W_]), 36, var=.01)
    g.solid([(r * math.cos(TAU * i / 16), r * math.sin(TAU * i / 16), z) for r, z in ((3.1, 0), (3.12, 1.08), (2.5, .84), (1.7, .42)) for i in range(16)] + [(0, 0, .40)], [(k * 16 + i, k * 16 + (i + 1) % 16, (k + 1) * 16 + (i + 1) % 16, (k + 1) * 16 + i) for k in range(3) for i in range(16)] + [(48 + i, 48 + (i + 1) % 16, 64) for i in range(16)]); return g
def snail():
    """his house, and he himself, who comes out when he's asked properly"""
    g = Tiny('snail'); A, B_, D = C('#c98f5a'), C('#efd2a0'), C('#7d4c38'); n = 54; V = []; K_ = []; seg = 12
    for i in range(n + 1):
        t = i / n; a = t * TAU * 2.6; k = math.exp(-1.55 * (1 - t)); R0, r = .72 * k, .42 * k; c = np.array([0, R0 * math.cos(a) * -1, .80 + R0 * math.sin(a)]); o = np.array([0, -math.cos(a), math.sin(a)]); s = 1 if t < .985 else 1.12; x = .46 * (1 - t) ** 1.2
        for j in range(seg): b = TAU * j / seg; V.append(c + o * r * s * math.cos(b) + np.array([1., 0, 0]) * (r * s * 1.05 * math.sin(b))); K_.append(mix(mix(A, B_, .5 + .5 * math.cos(b * 2)), D, .55 * (math.sin(t * 60) > .4)))
    g.add(V, [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n) for j in range(seg)], np.array(K_), var=0); g.solid(*[(np.array(ico(1)[0]) * [.55, .95, .95] + [0, 0, .85]), ico(1)[1]])
    b = Tiny('snailBody'); S1, S2 = C('#d9b48a'), C('#b88a64'); P = [(0, 1.35, .06), (0, .8, .16), (0, .1, .24), (0, -.7, .26), (0, -1.25, .34), (0, -1.62, .60), (0, -1.80, .78)]; b.tube(P, [.05, .22, .34, .36, .32, .27, .20], S1, 10, squash=.8); b.blob((0, -1.84, .80), (.23, .22, .20), mix(S1, WHITE, .1), 2, 0)
    for s in (-1, 1): b.tube([(s * .10, -1.86, .92), (s * .17, -1.92, 1.22), (s * .22, -1.90, 1.46)], [.055, .045, .04], S1, 6); b.blob((s * .22, -1.90, 1.52), .115, C('#f7f0e0'), 2, 0); b.blob((s * .225, -2.00, 1.53), (.05, .03, .06), C('#2a1a1c'), 1, 0); b.tube([(s * .10, -2.0, .74), (s * .20, -2.18, .70)], [.035, .02], S2, 5)
    return [g, b]
def moth():
    out = []; M1, M2 = C('#fff1d2'), C('#a87a4c'); g = Tiny('moth'); g.lathe([(0, -.42), (.07, -.34), (.10, -.12), (.13, .10), (.11, .24), (.05, .32), (0, .33)], np.array([C('#7a5236'), M2, C('#7a5236'), M2, C('#7a5236'), M2, M2]), 9); V = g.V[-1]; g.V[-1] = np.c_[V[:, 0], -V[:, 2], V[:, 1]]; [g.tube([(s * .03, -.30, .04), (s * .12, -.52, .12), (s * .22, -.62, .10)], [.012, .010, .018], M2, 4) for s in (-1, 1)]; out.append(g)
    w = Tiny('mothwing')
    def lobe(P, z, spot, r):                                            # a round wing: pale, with a soft dark hem and one spot
        P = np.array(P, float); n = len(P); T = []
        for i in range(n):
            a, b, c, d = P[(i - 1) % n], P[i], P[(i + 1) % n], P[(i + 2) % n]
            for k in range(3): t = k / 3; T.append(.5 * ((2 * b) + (-a + c) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (-a + 3 * b - 3 * c + d) * t ** 3))
        T = np.array(T); m = len(T); c = np.array(spot); V, K = [(c[0] * .6, c[1] * .6, z + .05)], [WHITE]
        for f, col in ((.55, M1), (.84, M1), (1., M2)):
            for q in T: p = c * .6 * (1 - f) + q * f; V.append((p[0], p[1], z + .05 * (1 - f * f))); K.append(mix(col, WHITE, .25 if f < .9 else 0))
        F = [(0, 1 + i, 1 + (i + 1) % m) for i in range(m)] + [(1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m) for j in range(2) for i in range(m)]
        w.add(V, F, np.array(K), var=0); w.blob((spot[0], spot[1], z + .045), (r, r, .012), C('#8a5b48'), 1, 0); w.blob((spot[0], spot[1], z + .055), (r * .45, r * .45, .012), M1, 1, 0)
    lobe([(0, -.10), (.30, -.42), (.74, -.56), (.98, -.34), (.86, -.02), (.50, .14), (.12, .10)], .035, (.62, -.24), .085); lobe([(0, .02), (.36, .04), (.62, .22), (.60, .50), (.34, .62), (.10, .40)], .012, (.40, .34), .06); out.append(w); return out
def ant():
    """one of a great many, with a sesame seed"""
    g = Tiny('ant'); K_ = C('#3a2226'); g.blob((0, .24, .13), (.10, .17, .10), K_, 1, 0); g.blob((0, .02, .13), (.06, .09, .06), K_, 1, 0); g.blob((0, -.16, .16), (.085, .10, .08), K_, 1, 0); [g.tube([(s * .04, y, .13), (s * .17, y + d * .5, .17), (s * .24, y + d, .0)], .014, K_, 3, cap=False, sway=.3 * (1 if (i + (s > 0)) % 2 else -1)) for s in (-1, 1) for i, (y, d) in enumerate(((.10, .10), (.02, .0), (-.06, -.10)))]; [g.tube([(s * .03, -.23, .20), (s * .08, -.34, .28)], .010, K_, 3) for s in (-1, 1)]; g.blob((0, -.06, .38), (.11, .19, .09), C('#efdcae'), 1, 0); return g

# ------------------------------------------------------------------ and what he's got. It isn't a lot
def chair():
    g = Tiny('chair'); W_, W2 = C('#a8683c'), C('#c98a54')
    for sx in (-1, 1): g.tube([(sx * .33, -.30, 0), (sx * .31, -.29, .46)], [.040, .048], W_, 7); g.tube([(sx * .34, .34, 0), (sx * .31, .30, .46), (sx * .33, .40, 1.16)], [.040, .050, .038], W_, 7); g.blob((sx * .33, .41, 1.20), .07, W2, 1, 0); g.tube([(sx * .32, -.29, .20), (sx * .32, .32, .20)], .026, W2, 5)
    g.box((0, 0, .47), (.76, .74, .07), W2, .02); g.lathe([(0, .50), (.33, .50), (.36, .56), (.30, .63), (0, .64)], MADDER_, 16)
    for z in (.76, .92, 1.08): g.tube([(-.32, .33 + (z - .46) * .11, z), (0, .37 + (z - .46) * .11, z + .02), (.32, .33 + (z - .46) * .11, z)], .035, W2, 6)
    return g
def table():
    g = Tiny('table'); W_, W2 = C('#a8683c'), C('#c98a54'); g.lathe([(0, .44), (.52, .44), (.55, .47), (.55, .51), (.52, .53), (0, .53)], W2, 20); [g.tube([(.34 * math.cos(a), .34 * math.sin(a), .45), (.42 * math.cos(a), .42 * math.sin(a), 0)], [.045, .035], W_, 6) for a in (.4, 2.5, 4.6)]; return g
def onecup():
    g = Tiny('onecup'); c = C('#4f9c98'); g.lathe([(0, 0), (.10, 0), (.10, .02), (.15, .10), (.165, .22), (.150, .22), (.13, .10), (0, .05)], np.array([c * .8, c, c, c, C('#f1e4c8'), C('#f1e4c8'), c * .7, C('#a8562a')]), 14); g.tube([(.155, 0, .18), (.235, 0, .16), (.235, 0, .08), (.145, 0, .06)], .020, c, 6); return g
def hooks():
    """five handles. He kept the handles"""
    g = Tiny('hooks'); W_ = C('#a8683c'); g.box((0, 0, 0), (1.9, .06, .16), W_, .02); cs = ['#c8653a', '#e0b45c', '#7f9a58', '#a85a86', '#3c6fa8']
    for i in range(6):
        x = -.78 + i * .312; g.tube([(x, -.03, .02), (x, -.10, .0), (x, -.11, .05)], .016, C('#d9a83c'), 5)
        if i < 5: c = C(cs[i]); g.tube([(x + .01, -.10, .02), (x + .085, -.10, -.03), (x + .085, -.10, -.13), (x - .02, -.10, -.17)], .022, c, 6); g.blob((x + .0, -.10, .035), (.034, .02, .03), c, 1, .2); g.blob((x - .03, -.10, -.17), (.034, .02, .03), c, 1, .2)
    return g
def hammock():
    g = Tiny('hammock'); W_, S_ = C('#efe3c8'), C('#5d8f94'); f = lambda u, v: ((v - .5) * 1.15 * math.sin(math.pi * u) ** .45, -1.7 + 3.4 * u, -.62 * math.sin(math.pi * u) ** .9 + .16 * (2 * v - 1) ** 2 * math.sin(math.pi * u)); g.grid(f, 22, 10, lambda u, v: S_ if int(v * 10.01) in (2, 7) else W_, both=True, var=.01); [g.tube([(0, s * 1.7, 0), (0, s * 2.2, .35)], .035, C('#c9a870'), 5) for s in (-1, 1)]; g.blob((0, 1.05, -.26), (.36, .24, .12), C('#d98a86'), 2, .05); return g
def carpet():
    g = Tiny('mat'); n = 40; R_ = [(0, C('#e6ab45')), (.34, C('#e6ab45')), (.36, MADDER_), (.92, MADDER_), (.94, IVORY), (1.10, IVORY), (1.12, C('#2f5f88')), (1.45, C('#2f5f88'))]; V = [(r * math.cos(TAU * i / n), r * math.sin(TAU * i / n), .03) for r, _ in R_ for i in range(n)]; g.add(V, [(k * n + i, k * n + (i + 1) % n, (k + 1) * n + (i + 1) % n, (k + 1) * n + i)[::-1] for k in range(len(R_) - 1) for i in range(n)], np.array([c for _, c in R_ for i in range(n)]), var=0); return g
def golden():
    """the lamp he reads by, without its shade"""
    g = Tiny('reading'); G_ = C('#eab03a'); g.lathe([(0, -.42), (.10, -.38), (.16, -.30), (.42, -.10), (.46, .04), (.40, .16), (.22, .26), (.16, .34), (.22, .40), (.10, .52), (.05, .62), (0, .63)], np.array([G_ * .8, G_, G_, G_, mix(G_, WHITE, .3), G_, G_, G_ * .8, G_, mix(G_, WHITE, .3), G_, G_]), 16, glow=.0); [g.lathe([(.10, 0), (.0, .012)], C('#fff2c0'), 6, (.44 * math.cos(a), .44 * math.sin(a), .0), glow=1.) for a in np.linspace(0, TAU, 9)[:-1]]; g.tube([(0, 0, .6), (0, 0, 2.6)], .022, G_, 5); return g

# ------------------------------------------------------------------ the same shelf, the size it is
def sill():
    """x: 0 is the wall. In metres"""
    k = 1 / 40.; g = Tiny('sill')
    with g.at(sc=k):
        g.box(B(-9., -.85, -2), (18.6, 120, 1.7), OAK, .3, cell=14); [g.box(B(-7.5, -3.4, z), (15, 2.0, 3.6), OAKD, .3, cell=20) for z in (-50, -2, 46)];
        x, z, r, h = CUSH; g.blob(B(x, h * .5, z), (r, r, h * .55), MADDER_, 2, .02); [g.tube([B(x + .9 * math.cos(a), h * .8, z + .9 * math.sin(a)), B(x + 1.8 * math.cos(a), h + 1.7, z + 1.8 * math.sin(a))], .05, C('#cfd2d8'), 4) or g.blob(B(x + 1.8 * math.cos(a), h + 1.75, z + 1.8 * math.sin(a)), .22, C(c), 1, 0) for a, c in ((.4, '#3c6fa8'), (1.9, '#eab03a'), (3.3, '#e9e2d4'), (4.8, '#c23a44'))]
        lamp_(g, 0); g.blob(B(WICK[0] - 1.95, 1.8, WICK[1]), (.32, .32, .62), C('#ffd27a'), 1, 0, glow=1.)
        for x, z, col, s in ((-4.6, -56.4, INDIGO_, 1.35), (-2.6, -53.6, STRAW, 1.1), (-3.0, -50.2, C('#5f8f6a'), 1.25), (-12.6, -57.2, C('#efe3c8'), 1.45)): g.lathe([(.78 * s, 0), (.78 * s, .22), (.72 * s, .3), (.76 * s, 1.7 * s), (.78 * s, 1.75 * s), (.78 * s, 2 * s), (0, 2 * s)], np.array([PALEW, PALEW, col, col, PALEW, PALEW, PALEW]), 10, B(x, 0, z))
        Y1, Y2 = C('#46689e'), C('#d8a04a'); P = [sockat(t) for t in np.linspace(0, .97, 15)]; g.tube([p + [0, 0, r * .78] for p, T, r in P], [r * (.95 if i else 1.05) for i, (p, T, r) in enumerate(P)], np.array([Y2 if i < 2 or i > 12 else Y1 for i in range(15)]), 10, squash=.80); g.tube(spline([B(-12.2, .2, -47.3), B(-8.6, .2, -46.6), B(-6.6, .2, -42.8), B(-9.6, .2, -40.4), B(-8.4, .9, -38.4)], 14), .13, C('#c8343c'), 4)
        w, l, cx, cz = X1 - X0, T1 - T0, (X0 + X1) / 2, (T0 + T1) / 2; g.box(B(cx, 2.4, cz), (w - .7, l - .7, 4.8), mix(CLAY, CLAY2, .3), .5, cell=9); g.box(B(cx, 4.55, cz), (w, l, .9), mix(CLAY, CLAY2, .6), .3, cell=9); g.box(B(cx, 4.9, cz), (w - 1.6, l - 1.6, .5), SOIL, .1, cell=9); seed(41)
        for si, (x, z, h, r) in enumerate(STEMS):
            a0 = R(0, TAU); g.tube([B(x, 4.4, z), B(x + R(-.8, .8), 4.6 + h, z + R(-.8, .8))], [r * 1.4, r * .5], MINTD, 3)
            for j in range(int(h / 1.0)): t = (j + 1) / (h / 1.0); [leaf(g, B(x, 4.6 + h * t, z), (math.cos(a0 + j * 1.57 + s * math.pi), math.sin(a0 + j * 1.57 + s * math.pi), .3), [0, 0, 1.], 2.5 - 1.2 * t, 1.6 - .7 * t, mix(MINT, MINTD, R(0, .6)), .5, .1, 2, .02) for s in (0, 1)]
        with g.on(*PIL, 0): g.blob((0, 0, 1.6), (3.7, 3.6, 1.7), C('#f3ead8'), 2, .02)
        BL = C('#4f8f94'); g.lathe([(0, .1), (1.9, .1), (3.0, .9), (3.1, 1.1), (1.8, .5), (0, .45)], C('#eee6d6'), 14, B(-12.6, 0, 26.4))
        def f(u, v): z = BZ - .9 + 5.9 * v; a = (u - .5) * 2 * 1.62; r = 4.95 if v < .4 else 4.95 - 1.5 * (v - .4) / .6; s = math.copysign(1, a); L = max(0, abs(a) - 1.02) / .6; return B(-9 + (r * math.sin(a) if L == 0 else s * (r * math.sin(1.02) + L * 1.2)), max(.1, BY + r * math.cos(a) if L == 0 else (BY + r * math.cos(1.02)) * (1 - L)), z)
        g.grid(f, 18, 5, BL, both=True, var=.01)
    return g

SPOTS = dict(wick=[WICK[0] - 1.95, 1.22, WICK[1]], way=[[round(float(a), 2) for a in p] for p in _way[::3]], stems=[[x, z, h, r] for x, z, h, r in STEMS], trough=[X0, X1, T0, T1, TH], cush=CUSH, shrooms=[[x, round(soil(x, z), 2), z, w, h] for x, z, h, w in SHROOMS], bottle=dict(z=BZ, y=BY, x=-9.0, prof=BOTTLE), pillow=PIL, window=[WZ, WW, WH], sock=[[round(float(q), 3) for q in (p[0], p[2], -p[1], r)] for p, T, r in [sockat(t) for t in np.linspace(0, 1, 17)]])
if __name__ == '__main__':
    reset(); t = time.time(); L_ = []; solid = []
    for f in (board, wall, lattice_, sewing, knight, sock, darn, trough, mint, bedding, blanket, gifts, wedge, saucer, snail, moth, ant, chair, table, onecup, hooks, hammock, carpet, golden, sill):
        seed(5); q = f(); L_ += q if isinstance(q, list) else [q]
    obs = {g.name: to_object(g, 0.) for g in L_}
    stay = ['board', 'wall', 'sewing', 'sock', 'trough', 'mint', 'stems', 'bedding', 'blanket', 'gifts']; hide = [o for n, o in obs.items() if n not in stay]
    for o in hide: o.hide_render = True
    bake_ao([obs[n] for n in ('board', 'wall', 'sewing', 'trough', 'mint', 'stems', 'bedding', 'blanket', 'gifts')], dist=5., samples=20, strength=.80, tint='#4a4a8c')
    for o in hide: o.hide_render = False
    G_ = Tiny('ledge'); n = 0
    for g in L_:
        if g.name in stay and g.cV: G_.cV += g.cV; G_.cF += [tuple(i + G_.cn for i in f) for f in g.cF]; G_.cn += g.cn
    extra = [collider(g) for g in L_ if g.name in ('knight', 'saucer', 'snail')]
    SPOTS['lattice'] = LAT; SPOTS['soil'] = dict(nx=40, nz=92, y=[round(soil(X0 + (X1 - X0) * i / 40, T0 + (T1 - T0) * j / 92), 2) for i in range(41) for j in range(93)])
    small = obs.pop('sill'); export('ledge', list(obs.values()) + [collider(G_)] + extra, SPOTS); export('sill', [small], {}); print('  done', round(time.time() - t, 1), 's')
