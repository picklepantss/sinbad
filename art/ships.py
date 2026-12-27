"""Other people's ships. One more of them drops anchor with every lamp that comes home, because now they can see where home is."""
from kit import *
from boats import hull, lateen
RUST, INK, CORN, CREAM = C('#c4502f'), C('#33508c'), C('#e9a93a'), C('#efe0c0')

def rolled(g, a, b, col, r=.17):
    a, b = np.array(a, float), np.array(b, float); g.tube([a + (b - a) * t + [0, 0, .12 * math.sin(math.pi * t)] for t in np.linspace(-.04, 1.04, 9)], np.r_[.03, np.full(7, .055), .025], WOOD, 6)
    g.tube([a + (b - a) * t + [0, 0, .12 * math.sin(math.pi * t) - r * .8] for t in np.linspace(.02, .98, 25)], [r * (.55 + .5 * math.sin(math.pi * t) ** .5) * (.80 if i % 4 == 0 else 1.) for i, t in enumerate(np.linspace(0, 1, 25))], col, 7)
def post(g, x, y, z, lean, s=1.7):
    """a crooked arm over the end of the ship, with a lamp on it"""
    k = 1 if y > 0 else -1; g.tube([(x, y, z), (x, y, z + 1.75), (x, y + k * .16, z + 1.93), (x, y + k * .40, z + 2.0), (x, y + k * .70, z + 1.95)], [.07, .055, .05, .045, .035], WOOD, 6); lantern(g, x, y + k * .68, z + 1.12, s, cord=.36)
def deckhouse(g, y0, y1, w, z, h, col, trim):
    m = (y0 + y1) / 2; g.box((0, m, z + h / 2), (w, y1 - y0, h), col, .03, cell=.5); g.box((0, m, z + h + .05), (w + .28, y1 - y0 + .28, .10), trim, .03, cell=.7)
    for s in (-1, 1):
        for i, y in enumerate(np.linspace(y0 + .55, y1 - .55, max(2, int((y1 - y0) / 1.1)))): P = arch(.42, .70, 5, x=y, z=z + .28); v = [(s * (w / 2 + .006), a, b) for a, b in P]; g.add(v if s > 0 else v[::-1], [tuple(range(len(P)))], C('#3b5669'), glow=1)
def shade(g, y0, y1, w, z, c1, c2, n=8):
    cloth(g, lambda u, v: [(u - .5) * w, y0 + (y1 - y0) * v, z - .30 * (2 * u - 1) ** 2 - .10 * math.sin(math.pi * v)], 10, [(i / n, (i + 1) / n, c1 if i % 2 else c2) for i in range(n)], lambda u, v: .12 * math.sin(math.pi * v))
    for x in (-1, 1):
        for y in (y0 + .1, y1 - .1): g.tube([(x * w * .48, y, .2), (x * w * .48, y, z - .27)], .035, WOOD, 5)

def saffron():
    """a trader, twelve metres, with one big yellow sail put up to dry"""
    g = Geo('saffron'); L = 12.5; f = hull(g, L, 4.0, 2.1, C('#6d4632'), C('#a87a4e'), INK, 1.9, 1.1, n=24, m=8, fat=.56, z0=.75, stripe=CREAM); g.box((0, 1.1, .18), (3.0, 6.4, .1), C('#b98f62'), .02, cell=.7); deckhouse(g, 2.7, 5.0, 2.3, .22, 1.15, C('#8a5a3c'), INK)
    for x, y in ((-.8, -1.7), (.75, -1.2), (.2, -2.4)): crate(g, x, y, .23, .75, PALEW, R(0, 1), pick([C('#e8892f'), C('#c0392b')]))
    for i in range(5): g.lathe([(.1, 0), (.24, .3), (.3, .6), (.1, 1.0), (.14, 1.1)], C('#c98a63'), 8, (-1.05 + .5 * i, 1.7 + R(-.2, .2), .22))
    g.tube([(0, -.5, .1), (0, -.75, 7.6)], [.16, .09], WOOD, 8); lateen(g, None, (.28, -5.4, 2.8), (.28, 2.9, 10.6), (.28, 2.6, 2.3), CORN, (), stripes=CREAM, nu=12, belly=1.2); post(g, 0, 5.75, 1.7, 1); post(g, 0, -5.7, 2.2, -1, 1.5); return g
def rust():
    """a long one from round the cape: two masts, one red sail up and one put away"""
    g = Geo('rust'); L = 18; f = hull(g, L, 5.2, 2.7, C('#8a5a3c'), C('#a87a4e'), C('#2d6f7a'), 2.8, 1.6, n=28, m=9, fat=.55, z0=.9, stripe=C('#d9b25c')); g.box((0, 1.5, .22), (3.9, 9.4, .1), C('#b98f62'), .02, cell=.8); deckhouse(g, 4.4, 7.4, 3.0, .27, 1.35, C('#7d4f36'), C('#2d6f7a'))
    for x, y in ((-1.1, -2.6), (1.0, -2.2), (.2, -3.4), (-.2, 2.6)): crate(g, x, y, .27, .95, PALEW, R(0, 1), pick([C('#e8892f'), C('#7a9a48'), None]))
    shade(g, .6, 3.6, 3.6, 2.55, C('#e8d8b4'), C('#c4502f')); g.tube([(0, -1.2, .1), (0, -1.6, 10.4)], [.21, .11], WOOD, 8); g.tube([(0, 4.0, 1.5), (0, 4.25, 8.0)], [.15, .08], WOOD, 7)
    lateen(g, None, (.36, -8.0, 3.8), (.36, 3.2, 14.0), (.36, 2.7, 3.0), RUST, (), stripes=CREAM, nu=13, belly=1.7); rolled(g, (-.25, 1.4, 4.4), (-.25, 7.6, 11.2), CREAM, .2); post(g, 0, 8.3, 2.3, 1, 2.0); post(g, 0, -8.3, 3.2, -1, 1.9); return g
def indigo():
    """a pearl boat: low, blue, and full of cushions, with her sail put away"""
    g = Geo('indigo'); L = 10.5; f = hull(g, L, 3.0, 1.6, C('#3f6f9c'), C('#a87a4e'), CREAM, 1.5, .9, n=22, m=8, fat=.60, z0=.70, stripe=C('#e6d3a8')); g.box((0, .9, .10), (2.1, 5.4, .1), C('#b98f62'), .02, cell=.7); shade(g, .4, 3.7, 2.3, 2.2, CREAM, INK, 6)
    for i in range(4): g.box((-.55 + (i % 2) * 1.1, 1.2 + (i // 2) * 1.5, .27), (.75, .75, .24), [C('#c4502f'), CORN, C('#2f8f86'), CORN][i], .10, cell=.4)
    for i in range(6): g.tube([(-.95 + .1 * i, -3.3, .25 + .05 * (i % 3)), (-.80 + .1 * i, 2.8, .52 + .05 * (i % 3))], .035, PALEW, 5)
    for x, y in ((.5, -1.6), (.62, -2.3), (.1, -2.0)): basket(g, x, y, .16, .30, .34, pick([C('#e8dcc0'), None]))
    g.tube([(0, -.6, .1), (0, -.8, 6.4)], [.13, .07], WOOD, 7); rolled(g, (.2, -4.2, 2.2), (.2, 2.3, 8.6), CREAM, .16); post(g, 0, 4.8, 1.35, 1, 1.5); post(g, 0, -4.8, 1.8, -1, 1.4); return g

if __name__ == '__main__':
    t0 = time.time(); reset(); seed(77); gs = [saffron(), rust(), indigo()]; P = {}; obs = []
    for g in gs: obs.append(to_object(g)); P['_lamps_' + g.name] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in g.lamps]
    for o in obs:
        for q in obs: q.hide_render = q is not o
        bake_ao([o], dist=2.6, samples=20)
    for o in obs: o.hide_render = False
    export('ships', obs, P)
    if '-look' in sys.argv:
        S = shots()
        for o, k in zip(obs, (2.6, 3.5, 2.1)):
            for q in obs: q.hide_render = q is not o
            look(S + f'ship_{o.name}.jpg', (-6 * k, -7 * k, 2.9 * k), (0, 0, 1.6 * k), 36, (640, 520), sun=(50, 0, -40), samples=8)
    print('  done', round(time.time() - t0, 1), 's')
