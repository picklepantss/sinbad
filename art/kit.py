"""Pieces of the coral-stone coast: houses, balconies, awnings, pots, palms, boats' clutter."""
from lib import *

# the paintbox
WHITE, CHALK, PINK, APRI, SKYW = C('#f3ede2'), C('#e9e2d4'), C('#eccfc4'), C('#efd6ae'), C('#cfe0e2')
SEAG, TEAL, INDIGO, MADDER, SAFF = C('#4f9c8c'), C('#1f7480'), C('#33508a'), C('#c2483c'), C('#eab03a')
WOOD, DARKW, PALEW, SAND, STONE = C('#8d5b3a'), C('#5b3a30'), C('#c89a68'), C('#dcc294'), C('#b9a78d')
CORAL, LEAF, OLIVE, DEEP = C('#d8a183'), C('#5d9a4c'), C('#8fa052'), C('#2f5f52')
NIGHTW, LIT = C('#27394f'), C('#ffcf73')
CLOTH = [MADDER, C('#2d7f9a'), SAFF, C('#e7ded0'), C('#7a9a58'), C('#c96a83')]

def pane(g, prof, y, lit=True):
    """A window's inside: dark by day, lit by night."""
    P = np.array(prof); z0, z1 = P[:, 1].min(), P[:, 1].max(); c = np.array([mix(C('#31506a'), C('#4d7488'), (z - z0) / (z1 - z0)) if not lit else mix(C('#3b5669'), C('#6f8f95'), (z - z0) / (z1 - z0)) for x, z in P])
    g.add(np.c_[P[:, 0], np.full(len(P), y), P[:, 1]], [tuple(range(len(P)))], c, glow=1. if lit else 0, var=0, blotch=0)

def frame(g, w, h, y, col, x=0, z=0, t=.1, d=.08, pointed=.18):
    """A raised rim round an arch."""
    a = np.array(arch(w, h, 10, pointed, x, z))[1:]; a = np.r_[a, a[-1:] * [1, 0] + [0, z]] if False else np.r_[np.array([[x + w / 2, z]]), np.array(arch(w, h, 10, pointed, x, z))[2:], np.array([[x - w / 2, z]])]
    c = np.array([x, z + h * .45]); n = a - c; n /= np.linalg.norm(n, axis=1, keepdims=True); o = a + n * t; o[0, 1] = o[-1, 1] = z
    m = len(a); v = np.r_[np.c_[a[:, 0], np.full(m, y - d), a[:, 1]], np.c_[o[:, 0], np.full(m, y - d), o[:, 1]], np.c_[o[:, 0], np.full(m, y + .02), o[:, 1]], np.c_[a[:, 0], np.full(m, y + .02), a[:, 1]]]
    hi = mix(col, [1, 1, .95], .18)
    for i in range(m - 1):
        g.add(v[[i, m + i, m + i + 1, i + 1]], [(0, 1, 2, 3)], hi, var=.02); g.add(v[[m + i, 2 * m + i, 2 * m + i + 1, m + i + 1]], [(0, 1, 2, 3)], col, var=.02); g.add(v[[3 * m + i, i, i + 1, 3 * m + i + 1]], [(0, 1, 2, 3)], col * .8, var=.02)

def window(g, x, z, w=.8, h=1.3, y=0, col=TEAL, shut=True, lit=True, pots=False):
    pane(g, arch(w, h, x=x, z=z), y - .015, lit); frame(g, w, h, y, col, x, z, .09, .07)
    for i in range(1, 3): g.box((x - w / 2 + w * i / 3, y - .04, z + h * .42), (.035, .035, h * .84), col, 0)
    g.box((x, y - .04, z + h * .5), (w, .035, .035), col, 0); g.box((x, y - .11, z - .06), (w + .34, .26, .1), mix(WHITE, SAND, .3), .02)
    if shut:
        for s in (-1, 1):
            with g.at(x + s * (w / 2 + .08), y - .05, z, rz=s * R(.15, .6)):
                g.box((s * w * .24, 0, h * .42), (w * .46, .045, h * .82), mix(col, WHITE, .06), .015)
                for j in range(3): g.box((s * w * .24, -.03, h * (.17 + .25 * j)), (w * .34, .02, h * .17), mix(col, DEEP, .25), .01)
    if pots:
        for q in (-.24, .08, .3): pot(g, x + q, y - .13, z, .11, plant=True)

def door(g, x, w=1.15, h=2.25, y=0, col=TEAL, z=0):
    P = np.array(arch(w, h, 10, x=x, z=z)); c = np.array([mix(col * .72, col, (b - z) / h) for a, b in P]); g.add(np.c_[P[:, 0], np.full(len(P), y - .02), P[:, 1]], [tuple(range(len(P)))], c)
    for i in range(1, 5): g.box((x - w / 2 + w * i / 5, y - .03, z + h * .4), (.025, .03, h * .78), col * .62, 0)
    for q in (.45, 1.05, 1.6): g.box((x, y - .045, z + q), (w * .94, .03, .07), mix(col, DARKW, .4), .01)
    g.lathe([(.05, 0), (.07, .03), (0, .05)], SAFF, 8, (x + w * .3, y - .08, z + 1)); frame(g, w, h, y, mix(WHITE, SAND, .35), x, z, .2, .12); g.box((x, y - .22, z + .06), (w + .5, .5, .13), mix(STONE, WHITE, .3), .03)

def lattice(g, x, z, w, h, y, col, n=5, lit=True):
    g.add([[x - w/2, y, z], [x + w/2, y, z], [x + w/2, y, z + h], [x - w/2, y, z + h]], [(0, 1, 2, 3)], C('#2c4450') if not lit else C('#4e6a6a'), glow=.9 if lit else 0, var=0, blotch=0)
    m = max(2, int(round(h / w * n)))
    for i in range(1, n): g.box((x - w/2 + w * i / n, y - .02, z + h/2), (.028, .03, h), col, 0, cell=9)
    for j in range(1, m): g.box((x, y - .02, z + h * j / m), (w, .03, .028), col, 0, cell=9)

def rawshan(g, x, z, w=1.9, h=2.5, d=.75, y=0, col=SEAG, lit=True):
    """The carved wooden balcony-window of the Red Sea coast."""
    dk = mix(col, DEEP, .35); lt = mix(col, WHITE, .16); lit and g.lamp(x, y - d - .5, z + 1.2, .5); g.eyebox((x, y - d / 2 - .1, z + 1.12), (w + .4, d + .4, 2.3))
    g.box((x, y - d/2, z + .1), (w + .16, d + .1, .16), dk, .03); g.box((x, y - d/2, z + .42), (w, d, .52), col, .03)
    for i in range(3): g.box((x - w/3 + w/3 * i, y - d - .015, z + .42), (w/3 - .12, .04, .34), lt, .015)
    n = 3
    for i in range(n + 1): g.box((x - w/2 + .04 + (w - .08) * i / n, y - d + .04, z + 1.25), (.08, .08, 1.2), dk, .012, cell=9)
    for i in range(n): lattice(g, x - w/2 + w * (i + .5) / n, z + .7, w / n - .06, 1.08, y - d + .05, lt, 4, lit)
    for s in (-1, 1):
        with g.at(x + s * (w/2 - .03), y - d/2, 0, rz=s * math.pi / 2): lattice(g, 0, z + .7, d - .1, 1.08, 0, lt, 3, lit)
    g.box((x, y - d/2, z + 1.9), (w + .1, d + .06, .26), col, .03); g.box((x, y - d/2 - .1, z + 2.1), (w + .44, d + .4, .1), dk, .03)
    k = 9
    for i in range(k):                                                         # scalloped fringe
        a = x - w/2 - .2 + (w + .4) * (i + .5) / k; r = (w + .4) / k / 2; g.prism([(a - r, z + 2.06), (a - r * .6, z + 1.9), (a, z + 1.84), (a + r * .6, z + 1.9), (a + r, z + 2.06)], y - d - .32, y - d - .28, lt)
    g.lathe([(w * .42, 0), (w * .3, .16), (w * .12, .3), (0, .34)], dk, 8, (x, y - d * .45, z + 2.14))
    for s in (-1, 1): g.prism([(x + s * (w/2 - .2) - .05, z + .04), (x + s * (w/2 - .2) + .05, z + .04), (x + s * (w/2 - .2) + .05, z - .3), (x + s * (w/2 - .2) - .05, z - .5)], y - .32, y, dk)

def pot(g, x, y, z, r=.2, col=None, plant=False, tall=1.):
    col = pick([C('#c67a55'), C('#b9664a'), C('#3f8f9c'), C('#d9b487')]) if col is None else col
    g.lathe([(r * .55, 0), (r * .95, r * .7 * tall), (r * .9, r * 1.2 * tall), (r * .62, r * 1.5 * tall), (r * .8, r * 1.72 * tall), (r * .5, r * 1.68 * tall)], col, 10, (x, y, z))
    if plant: tuft(g, x, y, z + r * 1.6 * tall, r * 1.9, pick([LEAF, OLIVE, C('#4d8a5a')]), 11, pick([None, C('#e2607a'), C('#f3efe0'), SAFF]))

def tuft(g, x, y, z, r, col, n=14, flower=None, sway=.35):
    for i in range(n):
        a = R(0, TAU); e = R(.25, 1.25); l = r * R(.7, 1.15); w = l * R(.13, .2); d = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); s = np.array([-math.sin(a), math.cos(a), 0]) * w; b = np.array([x, y, z])
        tip = b + d * l - [0, 0, l * .16]; m = b + d * l * .55 + [0, 0, l * .06]; cc = np.array([col * .62, col * .95, col * .95, mix(col, [1, 1, .6], .3)])
        g.add([b, m + s, m - s, tip], [(0, 1, 3), (0, 3, 2)], cc, sway=[0, sway * .5, sway * .5, sway], var=.09)
        if flower is not None and R() < .5: g.blob(tip, l * .13, flower, 1, sway=sway)

def leaves(g, c, r, col, n=120, size=.3, flower=None, sway=.5, sun=(-.5, -.3, .8)):
    """A bush or a tree's crown: leaf dabs over a lump, lit side warm, belly cool, like stippled gouache."""
    c = np.asarray(c, float); r = np.broadcast_to(np.asarray(r, float), 3); sun = np.array(sun) / np.linalg.norm(sun); g.blob(c, r * .82, mix(col, DEEP, .55), 2, .25, sway=sway * .5)
    for i in range(n):
        d = rng.normal(0, 1, 3); d /= np.linalg.norm(d); d[2] = abs(d[2]) if R() < .55 else d[2]; p = c + d * r * R(.82, 1.08); t = np.cross(d, rng.normal(0, 1, 3)); t /= np.linalg.norm(t); b = np.cross(d, t); s = size * R(.7, 1.3); l = float(d @ sun) * .5 + .5
        cc = mix(mix(col, C('#2f5a68'), .55), mix(col, C('#fff2a0'), .34), smooth(.2, .95, l + R(-.18, .18))); d2 = d * s * .3
        g.add([p - t * s * .55, p - b * s * .3 + d2, p + t * s * .6, p + b * s * .3 + d2], [(0, 1, 2, 3)], cc, sway=sway, var=.05)
        if flower is not None and l > .4 and R() < .3: g.blob(p + d * .06, size * .3, flower, 1, sway=sway, var=.08)

def palm(g, x, y, z, h=6., lean=(0, 0), fr=15, sc=1., dates=True, lf=15, scars=True):
    """Date palm: stepped trunk, arching fronds with real leaflets, orange dates."""
    n = 11; P = [[x + lean[0] * (i / n) ** 1.7, y + lean[1] * (i / n) ** 1.7, z + h * i / n] for i in range(n + 1)]; g.tube(P, [(.25 - .10 * i / n) * sc * (1.25 if i == 0 else 1) for i in range(n + 1)], mix(WOOD, STONE, .45), 9)
    for i in range(int(h * 3.2) if scars else 0):                                              # old leaf-scars
        t = (i + .5) / (h * 3.2); p = np.array([np.interp(t * n, range(n + 1), [q[k] for q in P]) for k in range(3)]); rr = (.25 - .10 * t) * sc
        g.lathe([(rr * 1.0, -.05), (rr * 1.32, .06), (rr * .96, .11)], mix(mix(WOOD, STONE, .55), WHITE, R(0, .15)), 7, p, a0=R(0, 6), var=.07)
    top = np.array(P[-1]); g.colbox((x, y, z + 1), (.5, .5, 2)); scars and [g.eyebox(tuple((np.array(a) + b) / 2), (.42 * sc, .42 * sc, h / n)) for a, b in zip(P[2:], P[3:])]
    for i in range(fr):
        a = i * 2.399 + R(-.2, .2); e = mix(1.15, -.25, (i / fr) ** .9) + R(-.1, .1); L = R(2.3, 2.9) * sc; m = 9; q = [top]; ang = e
        for j in range(m): q.append(q[-1] + np.array([math.cos(a) * math.cos(ang), math.sin(a) * math.cos(ang), math.sin(ang)]) * L / m); ang -= .19 + .02 * j
        q = np.array(q); base = mix(mix(LEAF, OLIVE, R(0, .8)), DEEP, .30 * i / fr); g.tube(q, np.linspace(.045, .012, m + 1) * sc, mix(OLIVE, PALEW, .3), 4, sway=np.linspace(0, .9, m + 1)); side = np.array([-math.sin(a), math.cos(a), 0]); ts = np.linspace(.14, 1, lf)
        for t in ts:
            p = np.array([np.interp(t * m, range(m + 1), q[:, k]) for k in range(3)]); d = np.array([np.interp(min(1, t + .08) * m, range(m + 1), q[:, k]) for k in range(3)]) - np.array([np.interp((t - .08) * m, range(m + 1), q[:, k]) for k in range(3)]); d /= np.linalg.norm(d) + 1e-9
            for s in (-1, 1):
                ll = (.72 * math.sin(math.pi * min(1, t * .92 + .1)) ** .6 + .1) * sc; tip = p + (side * s * .78 + d * .62 + np.array([0, 0, -.22 - .25 * R()])) * ll; md = p + (tip - p) * .45 + np.array([0, 0, .05]); w = d * .075 * sc; c0 = mix(base, [1, .96, .55], .26 * R()) ; cc = np.array([c0 * .7, c0, c0 * .95, mix(c0, [1, .95, .6], .3)]); sw = [t * .8, t * .9, t * .9, t]
                g.add([p, md + w, md - w, tip], [(0, 1, 3), (0, 3, 2)], cc, sway=sw)
    if dates:
        for i in range(4):
            a = i * 1.6 + R(0, 1); p = top + [math.cos(a) * .32 * sc, math.sin(a) * .32 * sc, -.22 * sc]
            for j in range(9): g.blob(p + rng.normal(0, .09, 3) * sc + [0, 0, -.05 * j * sc], .055 * sc, mix(C('#d2722c'), C('#8c3a24'), R()), 1)

def awning(g, x, y, z, w, d, drop=.5, c1=MADDER, c2=WHITE, stripes=8, sag=.16, poles=True, rz=0, zb=0):
    """Striped cloth on poles, high at the back, scalloped at the front."""
    with g.at(x, y, 0, rz=rz):
        a, b = g.xf([[-w / 2, 0, z], [w / 2, -d, z - drop]]); g.awn.append([round(float(q), 2) for q in (a[0], -a[1], b[0], -b[1], a[2], b[2])])         # cloth is springy: the game wants to know where
        for i in range(stripes):
            col = c1 if i % 2 else c2; u0, u1 = i / stripes, (i + 1) / stripes
            def f(u, v): uu = u0 + (u1 - u0) * u; return [(uu - .5) * w, -v * d, z - drop * v - sag * math.sin(math.pi * v) * (.7 + .3 * math.sin(uu * 9)) + .05 * math.cos(math.pi * 2 * u) * v]
            g.grid(f, 2, 7, lambda u, v: col * (1 - .10 * v), both=True, sway=lambda u, v: .22 * math.sin(math.pi * v) + .06 * v, var=.01)
            def h(u, v): uu = u0 + (u1 - u0) * u; return [(uu - .5) * w, -d - .01, z - drop - .05 + .05 * math.cos(math.pi * 2 * u) - v * (.16 + .16 * math.sin(math.pi * u))]
            g.grid(h, 4, 2, col * .93, both=True, sway=lambda u, v: .10 + .4 * v, var=.01)
        if poles:
            for s in (-1, 1): g.tube([(s * w * .485, -d * .97, zb), (s * w * .485, -d * .97, z - drop + .1)], .045, mix(WOOD, WHITE, .15), 7); g.colbox((s * w * .485, -d * .97, zb + 1), (.14, .14, 2))

def lantern(g, x, y, z, s=1., col=SAFF, cord=.3):
    """A hanging brass lamp, lit after dark."""
    g.lamp(x, y, z + .1, 1.0 * s)
    if cord: g.tube([(x, y, z + .3 * s), (x, y, z + .3 * s + cord)], .012, DARKW, 4)
    g.lathe([(.05 * s, 0), (.10 * s, .035 * s), (.115 * s, .09 * s)], mix(col, DARKW, .35), 6, (x, y, z), a0=.3); g.lathe([(.10, .08), (.14, .16), (.10, .25)], C('#e9b765'), 6, (x, y, z), a0=.3, glow=1.0, var=0, blotch=0) if s == 1 else g.lathe([(.10 * s, .08 * s), (.14 * s, .16 * s), (.10 * s, .25 * s)], C('#e9b765'), 6, (x, y, z), a0=.3, glow=1.0, var=0, blotch=0)
    g.lathe([(.12 * s, .25 * s), (.06 * s, .32 * s), (.01, .36 * s)], mix(col, DARKW, .25), 6, (x, y, z), a0=.3)

def lampline(g, a, b, n=6, sag=.5, colours=(LIT,)):
    a, b = np.array(a, float), np.array(b, float); P = [a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)] for t in np.linspace(0, 1, 15)]; g.tube(P, .012, DARKW, 4, cap=False, sway=.06)
    for i in range(n):
        p = a + (b - a) * (i + .5) / n; t = (i + .5) / n; p = p - [0, 0, sag * 4 * t * (1 - t) + .24]; c = pick(colours); g.lamp(*p, .5); g.lathe([(.02, 0), (.09, .05), (.10, .12), (.05, .2), (.01, .22)], c, 7, p, glow=1., sway=.08, var=0)

def laundry(g, a, b, n=5, sag=.3):
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); P = [a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)] for t in np.linspace(0, 1, 13)]; g.tube(P, .014, PALEW, 4, cap=False)
    for i in range(n):
        t = (i + R(.35, .65)) / n; w = R(.45, .8); h = R(.6, 1.15); c = pick(CLOTH + [WHITE, SKYW]); p = a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)]
        g.grid(lambda u, v: p + d * (u - .5) * w * (1 - .1 * v) + [0, 0, -v * h] + np.array([d[1], -d[0], 0]) * .05 * math.sin(u * 8 + i) * v, 3, 4, lambda u, v: c * (1 - .12 * v), both=True, sway=lambda u, v: .06 + .75 * v)

def crate(g, x, y, z, s=.6, col=PALEW, rz=0, fill=None):
    with g.at(x, y, z, rz=rz):
        for k in (.18, .5, .82):
            for sg in (-1, 1): g.box((sg * s * .48, 0, s * k * .8), (.04, s, s * .2), col, .01, cell=9, var=.07); g.box((0, sg * s * .48, s * k * .8), (s, .04, s * .2), col, .01, cell=9, var=.07)
        g.box((0, 0, .03), (s * .94, s * .94, .05), col * .7, 0, cell=9); g.colbox((0, 0, s * .4), (s, s, s * .8))
        if fill is not None:
            r = s * .115
            for i in range(26): g.blob((R(-.38, .38) * s, R(-.38, .38) * s, s * .66 + R(0, .12) * s), r, mix(fill, WHITE, R(0, .12)), 1, .06, var=.07)

def pyramid(g, x, y, z, r, col, n=4, ball=.075):
    for l in range(n):
        m = n - l
        for i in range(m):
            for j in range(m): g.blob((x + (i - (m - 1) / 2) * ball * 1.9, y + (j - (m - 1) / 2) * ball * 1.9, z + ball + l * ball * 1.45), ball, col, 1, .03, var=.07)

def basket(g, x, y, z, r=.3, h=.3, fill=None, col=PALEW):
    g.lathe([(r * .7, 0), (r * .95, h * .5), (r, h), (r * .92, h * 1.02), (r * .85, h * .8)], np.array([col * .72, col, mix(col, WHITE, .2), col, col * .55]), 12, (x, y, z))
    if fill is not None:
        for i in range(18): a = R(0, TAU); q = r * .74 * math.sqrt(R()); g.blob((x + q * math.cos(a), y + q * math.sin(a), z + h * .9 + (r - q) * .35), r * .2, mix(fill, DARKW, R(0, .25)), 1, .08, var=.06)

def cone(g, x, y, z, r, col):
    g.lathe([(r * 1.12, 0), (r * 1.2, .09), (r * 1.05, .10)], C('#8a6a4c'), 12, (x, y, z)); g.lathe([(r * 1.02, .09), (r * .5, .09 + r * .9), (.01, .09 + r * 1.55)], np.array([col * .85, col, mix(col, WHITE, .2)]), 12, (x, y, z))

def coil(g, x, y, z, r=.35, n=4, col=PALEW):
    P = []
    for i in range(n * 14): a = i / 14 * TAU; P.append((x + (r - .02 * (i / 14)) * math.cos(a), y + (r - .02 * (i / 14)) * math.sin(a), z + .05 + .075 * (i / 14)))
    g.tube(P, .04, col, 5)

def beams(g, w, y, z, n=7, col=WOOD):
    for i in range(n): g.tube([(-w / 2 + w * (i + .5) / n, y + .1, z), (-w / 2 + w * (i + .5) / n, y - .38, z)], .06, mix(col, WHITE, .1), 6)

def dome(g, x, y, z, r, col=C('#3fa39b'), ribs=0, solid=True):
    if solid: n = 14; Q_ = [(1.06, 0), (1.04, .35), (.92, .68), (.66, .96), (.3, 1.16), (.02, 1.3)]; g.solid([[x + r * a * math.cos(t), y + r * a * math.sin(t), z + r * b] for a, b in Q_ for t in np.arange(n) * TAU / n], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(5) for j in range(n)])
    P = [(r * 1.06, 0), (r * 1.06, .2), (r, .22), (r * 1.03, r * .35), (r * .92, r * .68), (r * .66, r * .96), (r * .3, r * 1.16), (.05, r * 1.32)]
    cs = np.array([WHITE, WHITE, WHITE] + [mix(col, C('#d8f0d8'), t) for t in (0, .05, .12, .22, .3)]); g.lathe(P, cs, 22, (x, y, z)); g.lathe([(.05, 0), (.13, .12), (.04, .24), (.09, .34), (.02, .46), (.01, .8)], SAFF, 8, (x, y, z + r * 1.3))

def windtower(g, x, y, z, w=1.9, h=4.2, col=WHITE, near=True):
    """Barjeel: the coast's chimney-for-wind."""
    if near: g.colbox((x, y, z + h / 2 + .08), (w + .24, w + .24, h + .16))
    g.box((x, y, z + h / 2), (w, w, h), col, .07); g.box((x, y, z + h * .46), (w + .16, w + .16, .14), mix(col, SAND, .4), .03); g.box((x, y, z + h + .06), (w + .3, w + .3, .2), mix(col, SAND, .25), .05)
    for r in range(4):
        with g.at(x, y, 0, rz=r * math.pi / 2):
            for s in (-1, 0, 1):
                P = arch(w * .22, h * .42, 6, x=s * w * .29, z=z + h * .52); g.add([(a, -w / 2 - .012, b) for a, b in P], [tuple(range(len(P)))], C('#5d6b86'), var=0); near and frame(g, w * .22, h * .42, -w / 2, mix(col, WHITE, .4), s * w * .29, z + h * .52, .04, .05)
            for s in (-.3, .3) if near else (): g.tube([(s * w, -w / 2 + .1, z + h * .97), (s * w, -w / 2 - .5, z + h * .97)], .045, WOOD, 5)

def parapet(g, w, d, z, col, style=0, t=.24, h=.55, step=.75, near=True):
    for sx, sy, ww, dd in ((0, -1, w, t), (0, 1, w, t), (-1, 0, t, d - 2 * t), (1, 0, t, d - 2 * t)): g.box((sx * (w - t) / 2, sy * (d - t) / 2, z + h / 2 - .05), (ww, dd, h + .1), col, .04 if near else 0, cell=1.1 if near else 9)
    g.box((0, -d / 2 - .03, z + .02), (w + .14, .2, .12), mix(col, SAND, .3), .03)
    n = max(3, int(w / step)); s = w / n
    for i in range(n):
        x = -w / 2 + s * (i + .5); zz = z + h
        if style == 0: P = [(x - s * .36, zz), (x + s * .36, zz), (x + s * .36, zz + .14), (x + s * .19, zz + .14), (x + s * .19, zz + .28), (x, zz + .42), (x - s * .19, zz + .28), (x - s * .19, zz + .14), (x - s * .36, zz + .14)]
        elif style == 1: P = [(x - s * .4, zz), (x + s * .4, zz), (x + s * .3, zz + .22), (x, zz + .4), (x - s * .3, zz + .22)]
        else: P = [(x - s * .42, zz)] + [(x + s * .42 * math.cos(a), zz + .3 * math.sin(a)) for a in np.linspace(0, math.pi, 7)]
        g.prism(P, -d / 2, -d / 2 + t, col, mix(col, WHITE, .4))

def coralstone(g, x, z, y=0, n=8):
    """Where the plaster has fallen: courses of coral block."""
    for i in range(n): r = i // 3; g.box((x + (i % 3 - 1) * .36 + (r % 2) * .17 + R(-.02, .02), y - .012, z + r * .2), (R(.28, .34), .06, .16), mix(CORAL, SAND, R(0, .8)), .025, cell=9, var=.06)

def house(g, x, y, w, d, h, col=WHITE, rz=0, z=0, par=0, solid=True):
    """A plain coral-stone body. Its front wall lies at local y = -d/2; the caller dresses it."""
    return _House(g, x, y, z, w, d, h, col, rz, par, solid)
class _House:
    def __init__(s, g, x, y, z, w, d, h, col, rz, par, solid):
        s.g, s.w, s.d, s.h = g, w, d, h; s.cm = g.at(x, y, z, rz=rz); s.cm.__enter__()
        g.box((0, 0, h / 2 - .3), (w, d, h + .6), col, .09, cell=.95, blotch=.045); g.box((0, 0, .14), (w + .12, d + .12, .5), mix(col, STONE, .55), .05)
        if solid:                                                              # the roof is a place, with a low wall round it
            g.colbox((0, 0, h / 2 - 1), (w, d, h + 2)); [g.colbox((a * (w - .3) / 2, b * (d - .3) / 2, h + .27), (w if b else .3, d if a else .3, .54)) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        parapet(g, w, d, h, col, par); s.f = -d / 2
    def __enter__(s): return s
    def __exit__(s, *a): s.cm.__exit__(None, None, None)
    def side(s, k):
        """Dress another wall: k = 1 east, 2 back, 3 west. y is then measured from that wall."""
        a = k * math.pi / 2; dd = s.w / 2 if k % 2 else s.d / 2; return s.g.at(math.sin(a) * dd, -math.cos(a) * dd, 0, rz=a)
