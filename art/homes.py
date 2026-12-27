"""Everybody's house, from the inside. One idea each: the thing you would tell somebody about afterwards.

python3 homes.py              all of them
python3 homes.py safiya -fast just that one, quickly and a bit speckled
"""
from rooms import *
import pocket as PK
HOMES = {}; PI = math.pi; rng_ = lambda s: s * (R(-1, 1) + R(-1, 1))
def home(f): HOMES[f.__name__] = f; return f
def pair(r, x, y, dx=.98, a=MADDER, b=SAFF, c=None, table=True, tilt=.42, seat=.13, back=0.):
    """Two people and something between them. They sit a little turned out, the way people sit when they'd like you to see their faces."""
    g = r.s
    if table: lowtable(g, x, y - .02, .42, .30)
    cushion(g, x - dx, y + back, 0, .60, a, b, .2); cushion(g, x + dx, y + back, 0, .60, c if c is not None else a, b, -.25)
    s = 1 if dx > 0 else -1; r.f.mark('host', x - dx, y + back, seat, s * (PI / 2 - tilt)); r.f.mark('guest', x + dx, y + back, seat, -s * (PI / 2 - tilt)); r.f.mark('table', x, y, .33)
def tea(g, x, y, z=.30, pot_=BRASS): tray(g, x, y, z, .30); teapot(g, x - .02, y + .09, z + .012, .70, pot_, .6); cup(g, x - .17, y - .10, z + .014); cup(g, x + .16, y - .11, z + .014)
def look(r, n, x, y, z=1.): r.f.mark('l_' + n, x, y, z)
def at(r, n, x, y, rz=0, z=0): r.f.mark(n, x, y, z, rz)
def flatart(g, x, z, w, h, col, y=-.012): g.add([(x - w / 2, y, z - h / 2), (x + w / 2, y, z - h / 2), (x + w / 2, y, z + h / 2), (x - w / 2, y, z + h / 2)], [(0, 1, 2, 3)], col, var=0, blotch=.04)
def dallah(g, x, y, z, s=1., col=BRASS, rz=0):
    """A coffee pot. Not a teapot. There is no mistaking it."""
    with g.at(x, y, z, rz=rz, sc=s): g.lathe([(.075, 0), (.085, .015), (.075, .06), (.04, .13), (.035, .16), (.055, .20), (.062, .215), (.045, .25), (.018, .29), (.010, .34), (.018, .36), (.001, .385)], np.array([col * .7, col, col, col * .85, col, mix(col, WHITE, .3), col, col, col, mix(col, WHITE, .3), col, col]), 14); g.tube([(.045, 0, .17), (.11, 0, .215), (.165, 0, .235), (.185, 0, .20)], [.026, .022, .012, .004], col, 6); g.tube([(-.05, 0, .19), (-.12, 0, .20), (-.13, 0, .11), (-.07, 0, .05)], .009, col * .75, 5, cap=False)
def bunting(g, a, b, cols, n=9, sag=.22): P = lambda t: np.array(a, float) + (np.array(b, float) - np.array(a, float)) * t - [0, 0, 4 * sag * t * (1 - t)]; g.tube([P(t) for t in np.linspace(0, 1, 13)], .006, DARKW, 3); [g.add([P((i + .1) / n), P((i + .9) / n), P((i + .5) / n) - [0, 0, .20]], [(0, 1, 2), (2, 1, 0)], cols[i % len(cols)], var=0) for i in range(n)]

# ================================================================ the harbour front
@home
def yunus():
    """He sells tea. Forty pots of it. Behind the forty pots there is one that isn't."""
    r = Room('yunus', 6.0, 4.4, wall=C('#dfc08c'), dado=C('#2c6259'), band=C('#ecd29c'), dots=(C('#c2542f'), C('#e3a83c')), door=(-2.05, 1.12, 2.2, C('#8a4a34')), back=[Hole('win', -.35, .98, 1.1, 1.42)], outlook=1, floor=('tile', C('#b98a62'), C('#4f7a70'))); g = r.s
    rug(g, -.1, -2.45, 3.1, 1.9, C('#2f6f6a'), C('#b5483a'), C('#e8c070')); pair(r, -.1, -2.35, a=C('#b5483a'), b=C('#e8c070'), c=C('#2f6f6a')); tea(g, -.1, -2.37)
    K = [BRASS, COPPER, C('#4f93a0'), C('#c8a24a'), C('#b5523e'), C('#5f8a6a'), C('#8a9aa0'), C('#3d5f86')]
    for j, z in enumerate((1.02, 1.46, 1.90)):
        shelf(g, 1.72, z, 2.05, .27)
        for i in range(6 if j != 1 else 7): n = 6 if j != 1 else 7; teapot(g, 1.72 - .86 + 1.72 * (i + .5) / n, -.15, z + .024, R(.60, .92), K[(i * 3 + j * 2) % 8], R(-.5, .5) + PI * (i % 2))
    brazier(g, 1.75, -.80, .27, .36); teapot(g, 1.75, -.80, .37, 1.25, COPPER, .5); dallah(g, 2.62, -.42, .46, 1.05, BRASS, 2.6); chest(g, 2.55, -.40, .62, .46, .42, 0, C('#5f3a30')); cup(g, 2.40, -.52, .47, C('#2e1a16'))
    for x, y, c in ((-2.72, -1.55, C('#4a5f3a')), (-2.62, -2.10, C('#8a4a2c')), (-2.75, -2.65, C('#2e2a24'))): sack(g, x, y, .25, .44, fill=c)
    curtain_(g, -1.0, -.09, .98, 2.52, .34, C('#c2542f'), tie=-1); curtain_(g, .30, -.09, .98, 2.52, .34, C('#c2542f'), tie=1)
    g.tube([(-.62, -.16, .95), (-.80, -.10, 2.10)], .014, PALEW, 5); g.grid(lambda u, v: [-.80 - u * .02 + .44 * u, -.12 - .04 * math.sin(u * 7 + v * 2), 2.08 - v * .26 - .06 * u], 8, 3, C('#2f6fae'), both=True, var=0)                                     # the blue flag: good morning, brother
    g.tube([(-1.35, -.55, 0), (-1.35, -.55, 1.28)], .02, WOOD, 6); g.tube([(-1.58, -.55, 1.28), (-1.12, -.55, 1.28)], .018, WOOD, 6); g.lathe([(.16, 0), (.17, .03), (.02, .05)], WOOD, 10, (-1.35, -.55, 0)); p = part(r, 'son', -1.33, -.55, 1.30); p.blob((0, -.01, .14), (.07, .085, .14), C('#d8452f'), 2, 0); p.tube([(0, .05, .06), (.02, .11, -.18)], [.045, .02], C('#2f6fae'), 5); [p.blob((s_ * .062, .01, .13), (.022, .07, .11), C('#2f6fae'), 1, 0) for s_ in (-1, 1)]; q = part(r, 'sonhead', -1.33, -.56, 1.55); q.blob((0, -.03, .05), .064, C('#d8452f'), 2, 0); q.tube([(0, -.085, .05), (0, -.135, .035), (0, -.14, .0)], [.024, .017, .003], C('#e9c24a'), 5); [q.blob((s_ * .036, -.078, .068), .016, CREAM, 1, 0) for s_ in (-1, 1)]; [q.blob((s_ * .040, -.092, .068), .008, DARKW, 1, 0) for s_ in (-1, 1)]         # a parrot. He's adopted
    lamp(g, -.1, -2.0, 2.12, 1.15); lamp(g, 1.75, -1.35, 2.36, .8); oil(g, -.95, -.13, 1.0, .5); g.box((-.95, -.12, .985), (.3, .2, .03), WOOD, .006)
    [bunch(g, 2.35 - i * .28, -2.5 + i * .3, 3.0, 'herb') for i in range(3)]; at(r, 'alone', 2.05, -1.12, PI * .80); at(r, 'son', -1.0, -1.25, .5); at(r, 'goat', 1.95, -2.75, -2.2); look(r, 'pots', 1.6, -.6); look(r, 'coffee', 2.55, -.75, .5); look(r, 'flag', -.45, -.5); look(r, 'sacks', -2.5, -2.0, .5); return r

@home
def safiya():
    """A widow. Everything in it is for two."""
    r = Room('safiya', 6.0, 4.4, wall=C('#e2ba8e'), dado=C('#7d4256'), band=C('#ecd0a0'), dots=(C('#b5523e'), C('#3d5f86')), wood=C('#7a4a34'), floor=('tile', C('#c4916a'), C('#8a4a3c')), door=(2.10, 1.12, 2.2, C('#3a6f7c')), back=[Hole('win', -.45, .98, 1.15, 1.45)], left=[Hole('niche', -1.5, .95, .9, 1.25, shelves=(1.5,), col=C('#a86a52'))]); g = r.s
    rug(g, -.35, -2.45, 3.1, 1.95, C('#a8393a'), C('#2f5878'), C('#e8b75a')); pair(r, -.35, -2.35, a=C('#93404a'), b=C('#e3b35c'), c=C('#3f6a78')); tea(g, -.35, -2.37)
    diwan(g, -.45, -.08, 2.3, .72, a=C('#93404a'), b=C('#e3b35c'), c=C('#3f6a78'), n=4)
    # his coat has hung there so long that it has kept his shoulders
    hooks(g, -2.35, 1.95, 2, .84, ((C('#4a6a98'), 1.02, .52), (C('#b5684a'), .92, .44))); chest(g, -2.38, -.42, .86, .48, .46, 0, C('#6a3f34')); candle(g, -2.62, -.42, .50, .14); pot(g, -2.16, -.42, .49, .09, C('#3f8f9c'), plant=True)
    [g.lathe([(.045, 0), (.06, .02), (.055, .05), (.03, .06)], C('#5a3a30'), 8, (-2.62 + i * .16, -.80, 0)) for i in range(0)]; [g.blob((-2.72 + i * .14, -.84, .045), (.045, .12, .045), C('#7a4a30'), 1, .04) for i in range(2)]; [g.blob((-2.32 + i * .11, -.84, .04), (.038, .10, .04), C('#93404a'), 1, .04) for i in range(2)]             # two pairs of shoes
    curtain_(g, -1.14, -.10, 1.0, 2.60, .40, C('#c25a42'), tie=-1); curtain_(g, .24, -.10, 1.0, 2.60, .40, C('#c25a42'), tie=1); wallplate(g, .92, 1.92, .17, C('#3d5f96')); wallplate(g, 1.24, 2.22, .14, C('#b5523e')); shelf(g, 1.10, 1.30, .74, .22); bowls(g, .78, 1.42, -.12, 1.325, 4); wallplate(g, 1.22, 1.72, .12, C('#c8873a'))
    lamp(g, -.35, -2.0, 2.10, 1.15); lamp(g, 2.35, -1.7, 2.3, .8); oil(g, 1.40, -.12, 1.325, .6); jars(g, 2.55, -2.1, 0, 3, .8)
    at(r, 'alone', -1.33, -2.35, PI / 2 - .42, .13); at(r, 'goat', 1.75, -2.8, -2.2); look(r, 'coat', -2.3, -.9); look(r, 'cups', -.35, -2.0, .5); look(r, 'shoes', -2.4, -1.0, .2); return r

@home
def idris():
    """He built her a boat. He built it indoors, because of the rain. He is still thinking about the door."""
    r = Room('idris', 7.2, 4.7, 3.5, wall=C('#d9c3a0'), dado=C('#33688a'), band=C('#eadbb4'), dots=(C('#c8553a'), C('#e8c05a')), door=(-2.75, 1.10, 2.2, C('#b0583a')), back=[Hole('win', .95, 1.05, 1.25, 1.5)], outlook=1, floor=('plank', C('#b08558'), C('#8a6240')), ceil=C('#7a5a44')); g = r.s
    import boats
    G_ = g; g = part(r, 'boat', .75, -2.05, .38, loose=False)
    with g.at(0, 0, .80, rz=-PI / 2 - .10):
        f = boats.hull(g, 4.7, 1.75, .78, C('#e0a54e'), C('#c08f5c'), C('#2f7f86'), .60, .30, stripe=C('#f1e4c8'), fat=.5)
        for y, w in ((-.9, 1.28), (.35, 1.52), (1.4, 1.22)): g.box((0, y, -.12), (w, .28, .06), PALEW, .015)
        g.tube([(0, .05, -.6), (0, .05, 1.62)], [.075, .06], WOOD, 8); g.box((0, .1, -.46), (.85, 2.8, .05), C('#a87a4e'), .02, cell=.5); [g.tube([(s * .02, -2.32 - .10 * k, .52 + .12 * k), (s * .02, -2.42 - .10 * k, .66 + .12 * k)], .035, C('#2f7f86'), 6) for s in (0,) for k in range(2)]
    g = G_
    [(g.box((x, -2.05, .16), (.16, 1.30, .14), WOOD, .02, cell=.3), [g.tube([(x, -2.05 + s * .25, .20), (x, -2.05 + s * .62, .0)], .05, WOOD, 6) for s in (-1, 1)], [g.box((x, -2.05 + s * .52, .38), (.10, .14, .36), WOOD, .02, cell=.3) for s in (-1, 1)]) for x in (-.45, 1.9)]; r.f.colbox((.75, -2.05, .6), (4.0, 1.1, 1.2))
    for i in range(26): a, x, y = R(0, 6), R(-1.2, 2.9), R(-3.4, -.9); g.tube([(x + .05 * math.cos(a + k * .9), y + .05 * math.sin(a + k * .9), .012 + .010 * k) for k in range(5)], .010, C('#e9c48c'), 3, cap=False)                                         # shavings
    bed(g, 2.85, -.95, .86, 1.62, 0, C('#33688a'), C('#e8c05a'), C('#b0583a')); r.f.mark('bed', 2.85, -.95, .42, 0)
    netting(g, -1.0, -.06, 2.55, 1.5, .75)
    table_(g, -.30, -.40, 1.15, .46, .72); coil(g, -.65, -.40, .72, .16, 3); g.box((-.18, -.44, .755), (.34, .07, .06), PALEW, .01); g.box((-.16, -.44, .80), (.10, .055, .06), WOOD, .01); g.tube([(.05, -.34, .745), (.20, -.52, .745)], .018, WOOD, 5); g.box((.21, -.53, .75), (.05, .12, .05), C('#8a9aa0'), .008); toyboat(g, .08, -.36, .735, .8)
    [g.box((-2.05 + .10 * i, -.10 - .02 * i, 1.35), (.09, .03, 2.6), mix(PALEW, WOOD, R(0, .4)), .006, cell=.5) for i in range(4)]; ladder(g, -1.55, -1.92, 0, 1.45, .55, .40, PI / 2 + .2)
    lamp(g, -.9, -2.6, 2.35, 1.1, H=3.5); lamp(g, 2.6, -2.4, 2.55, .9, H=3.5); oil(g, .30, -.52, .72, .6); bunting(g, (-.6, -.25, 3.15), (3.3, -.25, 3.1), [C('#c8553a'), CREAM, C('#33688a'), C('#e8c05a')])
    cushion(g, -2.35, -2.75, 0, .6, C('#33688a'), C('#e8c05a'), .3); cushion(g, -1.05, -3.35, 0, .6, C('#b0583a'), C('#e8c05a'), -.3); at(r, 'host', -2.35, -2.75, PI / 2 - .35, .13); at(r, 'guest', -1.05, -3.35, -2.3, .13); tray(g, -1.72, -3.0, .012, .28); teapot(g, -1.74, -2.92, .02, .7); cup(g, -1.85, -3.10, .02); cup(g, -1.56, -3.10, .02); at(r, 'table', -1.72, -3.0, 0, .02)
    at(r, 'alone', 2.1, -2.05, -PI / 2, .78); at(r, 'nawal', -.55, -2.05, -PI / 2 + .3, .82); at(r, 'goat', -.4, -3.6, 1.2); at(r, 'climb', -1.75, -1.95, PI / 2); look(r, 'door', -2.6, -1.0, 1.4); look(r, 'net', -1.1, -.75); look(r, 'boat', .6, -3.0, 1.); return r

@home
def khan():
    """Nuri sells carpets and Nasrin makes them. There is no floor. There may be one underneath."""
    r = Room('khan', 7.4, 4.8, 3.5, wall=C('#e6bd84'), dado=C('#9a3f36'), band=C('#f0d59a'), dots=(C('#2f6f7a'), C('#e8b23c')), door=(.35, 1.30, 2.45, C('#7a3f30')), back=[Hole('win', -1.35, 1.0, 1.05, 1.45), Hole('win', 2.05, 1.0, 1.05, 1.45)]); g = r.s
    rug(g, .3, -2.6, 3.4, 2.2, C('#a8342f'), C('#244f7c'), C('#eab548')); rug(g, -2.75, -2.6, 1.7, 2.6, C('#2f7f78'), C('#8a2f3a'), C('#f0dcb0'), z=.004); rug(g, 2.95, -2.7, 1.5, 2.4, C('#e0a23a'), C('#7a2f4a'), C('#2f5f8a'), z=.003); rug(g, .4, -.95, 1.5, .9, C('#4f7f4a'), C('#eab548'), C('#a8342f'), z=.012)
    loom(g, -2.65, -1.0, 1.45, 2.2, C('#b03a34'), C('#24507e'), C('#ecb84c')); stool_(g, -2.65, -1.72, .36, .22); at(r, 'loom', -2.65, -1.72, PI, .36)
    K = [C('#c2483c'), C('#2d6f9a'), C('#eab03a'), C('#7a5a9a'), C('#4f9c8c'), C('#d8653a'), C('#c96a83'), C('#33508a'), C('#8fa052')]; g.tube([(-3.5, -2.2, 3.02), (-.6, -2.2, 3.02)], .03, WOOD, 6); [skein(g, -3.3 + i * .30, -2.2, 3.0, K[i], R(.55, .85)) for i in range(9)]
    rugpile(g, 1.28, -.42, 7, 1.0, .60); rugpile(g, 3.1, -1.25, 9, .82, 1.1); at(r, 'pile', 3.1, -1.25, 0, .66); rolls(g, 3.25, -.38, 5, 1.7, (MADDER, INDIGO, SAFF, SEAG)); wallrug(g, -.52, 1.75, .62, 1.35, C('#24507e'), C('#ecb84c'), C('#b03a34')); wallrug(g, 1.33, 1.95, .60, 1.05, C('#8a2f4a'), C('#e8d8a8'), C('#2f7f78'))
    pair(r, .3, -2.7, a=C('#244f7c'), b=C('#eab548'), c=C('#a8342f')); tea(g, .3, -2.72); lamp(g, .3, -2.35, 2.35, 1.2, H=3.5); lamp(g, -2.6, -1.9, 2.25, .8, H=3.5); lamp(g, 3.0, -1.9, 2.5, .9, H=3.5); basket(g, -1.65, -.95, 0, .26, .26, C('#c2483c')); basket(g, -1.55, -1.5, 0, .20, .20, C('#2d6f9a'))
    with r.s.at(-3.7, -3.0, 0, rz=PI / 2): wallrug(g, 0, 1.7, 1.2, 1.5, C('#7a2f4a'), C('#e8b23c'), C('#e8d8a8'))
    with r.s.at(3.7, -3.1, 0, rz=-PI / 2): wallrug(g, 0, 1.75, 1.1, 1.5, C('#2f7f78'), C('#f0dcb0'), C('#b03a34'))
    at(r, 'alone', 2.15, -2.0, -.6); at(r, 'rug', 2.0, -1.2, 0); at(r, 'goat', -1.35, -3.3, 1.9); look(r, 'loom', -2.4, -1.9); look(r, 'pile', 2.7, -1.9, .7); look(r, 'rolls', 3.0, -.9); return r

@home
def ghali():
    """Half of it is a ship and half of it is a spice shop, and the line between the two moves about."""
    r = Room('ghali', 6.4, 4.4, wall=C('#dcc096'), dado=C('#2f4a72'), band=C('#ecd6a4'), dots=(C('#c2482f'), C('#f0e0b8')), door=(.25, 1.10, 2.2, C('#4a7a6a')), back=[Hole('win', -2.25, 1.05, .95, .95), Hole('win', 2.15, 1.0, .9, 1.3)], outlook=1, floor=('plank', C('#b58a5c'), C('#93683f'))); g = r.s
    # his half: a hammock, a sea in a basin, and a leg for every occasion
    P = [np.array([-3.12, -2.25 + 1.75 * t, 1.75 - 1.05 * math.sin(t * PI)]) for t in np.linspace(0, 1, 13)]; g.grid(lambda u, v: [-3.05 + .46 * math.sin(v * PI) * (.4 + .6 * math.sin(u * PI)) + .14, -.42 - 2.2 * u, 1.85 - (.98 + .30 * math.sin(v * PI)) * math.sin(u * PI) ** .8], 18, 8, lambda u, v: C('#e9dcc0') if int(v * 7.9) % 3 else C('#33609a'), both=True, var=0); g.tube([(-3.1, -.05, 2.1), (-2.92, -.42, 1.86)], .016, PALEW, 4); g.tube([(-3.16, -2.95, 2.1), (-2.92, -2.62, 1.86)], .016, PALEW, 4); at(r, 'bed', -2.72, -1.5, 0, .72)
    with g.at(-.93, 0, 0):
        g.box((0, -.03, 2.02), (1.25, .05, .10), WOOD, .01, cell=.3)
        for i, (c, k) in enumerate(((C('#a87a4e'), 0), (C('#7a4a30'), 1), (C('#d8cdb0'), 2), (C('#b5523e'), 3), (C('#c9a24a'), 4))):
            x = -.5 + .25 * i; g.tube([(x, -.06, 2.05), (x, -.09, 1.98)], .008, BRASS, 4); g.lathe([(.055, 0), (.075, -.03), (.070, -.12), (.034, -.24), (.026, -.62), (.034, -.66), (.036, -.70), (.001, -.70)], np.array([c * .8, c, c, c, c, c * .6, c * .6, c * .5]), 10, (x, -.09, 1.96)); k == 4 and [g.tube([(x + .062 * math.cos(a), -.09 + .062 * math.sin(a), 1.96 - q) for a in np.linspace(0, TAU, 11)], .010, GOLD, 4, cap=False) for q in (.08, .14)]; k == 3 and [g.blob((x, -.125, 1.66 - .07 * j), .012, CREAM, 1, 0) for j in range(4)]
    g.lathe([(.36, 0), (.42, .05), (.50, .24), (.53, .26), (.48, .25), (.40, .17), (.001, .165)], np.array([COPPER * .7, COPPER, COPPER, mix(COPPER, WHITE, .3), COPPER, C('#3f8fa8'), C('#5fb0bc')]), 24, (-1.55, -2.65, 0)); toyboat(part(r, 'ship', -1.55, -2.65, .168), .20, 0, 0, .95, C('#c2482f'), PI / 2); g.colbox((-1.55, -2.65, .13), (.8, .8, .26)); chest(g, -2.55, -.36, .8, .46, .46, 0, C('#4a5f6a')); toyboat(g, -2.5, -.38, .47, 1.2, C('#33609a'), .2); coil(g, -2.05, -1.05, 0, .24, 4)
    # and Faraj's half, with everything in jars, and the jars in jars
    for j, z in enumerate((1.02, 1.42, 1.82)):
        shelf(g, 1.28, z, .82, .22); C_ = ['#c2572b', '#e0a52e', '#7a3a22', '#a8b04a', '#e8d9b0', '#8a2f2a', '#5a3a2a', '#d98a3a']
        for i in range(4): c = C(C_[(i * 3 + j * 5) % 8]); g.lathe([(.06, 0), (.075, .02), (.075, .15), (.055, .18), (.06, .20), (.05, .21), (.001, .235)], np.array([mix(c, WHITE, .12), c, mix(c, WHITE, .08), CREAM, CREAM, WOOD, WOOD]), 10, (.98 + i * .20, -.12, z + .024))
    for i, (x, y, c) in enumerate(((2.75, -1.35, '#c2572b'), (2.62, -1.88, '#e0a52e'), (2.80, -2.40, '#7a3a22'), (2.22, -.42, '#a8b04a'), (2.75, -.50, '#d98a3a'))): sack(g, x, y, .24, .40, fill=C(c)); cone(g, x, y, .33, .13, C(c)) if i < 3 else None
    g.tube([(1.2, -.5, 2.62), (3.05, -1.2, 2.62)], .008, DARKW, 4); [bunch(g, 1.4 + i * .36, -.58 - i * .13, 2.62, ('pepper', 'garlic', 'herb', 'pepper', 'onion')[i], .4) for i in range(5)]; [flatart(g, 1.95 + i * .0, 0, 0, 0, CREAM) for i in range(0)]
    rug(g, .55, -2.65, 2.4, 1.7, C('#33508a'), C('#c2482f'), C('#efdcb0')); pair(r, .55, -2.6, .9, a=C('#33508a'), b=C('#efdcb0'), c=C('#c2572b')); tea(g, .55, -2.62); lamp(g, .55, -2.2, 2.15, 1.1); lamp(g, -2.2, -1.9, 2.35, .8); oil(g, .92, -.13, 1.44, .5)
    at(r, 'alone', -1.55, -3.22, PI, 0); at(r, 'faraj', 1.75, -1.15, -.35); at(r, 'goat', 1.9, -3.4, -2.2); look(r, 'legs', -.95, -.8); look(r, 'sea', -1.5, -2.2, .4); look(r, 'spice', 1.35, -.8); return r

@home
def halima():
    """The first light on in the harbour, every day for twenty years."""
    r = Room('halima', 6.4, 4.5, wall=C('#ecca98'), dado=C('#a85a3c'), band=C('#f4dfb0'), dots=(C('#8a3a2c'), C('#e8a83c')), door=(-.25, 1.10, 2.2, C('#5f8a6a')), back=[Hole('win', -1.75, 1.0, 1.1, 1.35)], floor=('tile', C('#cda074'), C('#a8623f'))); g = r.s
    oven(g, 2.05, -1.02, .86, C('#cf9468')); g.tube([(1.18, -1.85, .02), (1.02, -1.1, 1.9)], .02, PALEW, 5); g.lathe([(.001, 0), (.16, .0), (.17, .012), (.001, .014)], PALEW, 14, (1.02, -1.08, 1.98))
    table_(g, -1.75, -.55, 1.7, .62, .76, C('#c99a68')); [loaf(g, -2.35 + i * .30, -.62 + .10 * (i % 2), .76, .125, i) for i in range(4)]; g.lathe([(.12, 0), (.20, .10), (.22, .12), (.19, .11), (.001, .09)], np.array([C('#b98a5c')] * 3 + [CREAM, CREAM]), 14, (-1.06, -.52, .76)); g.blob((-1.06, -.52, .88), (.15, .15, .07), C('#f0dfba'), 2, .04)
    for j, z in enumerate((1.55, 1.92)): shelf(g, -.98 + 2.0, z, .98, .30); [loaf(g, .62 + i * .27, -.17, z + .024 + .035 * (k), .12, i + k) for i in range(4) for k in range(2 if (i + j) % 2 else 3)]
    for i, (x, y, z, a) in enumerate(((-2.75, -1.55, 0, 0), (-2.70, -2.15, 0, .3), (-2.78, -2.72, 0, 0), (-2.25, -2.72, 0, .2), (-2.74, -1.85, .40, .1), (-2.74, -2.45, .40, .2))): sack(g, x, y, .27, .42, C('#e6d6b2'), C('#fbf3e0')) if z == 0 else g.blob((x, y, z + .13), (.26, .28, .15), C('#dfcea8'), 2, .05)
    g.tube([(-2.72, -2.15, .5), (-2.72, -2.15, 1.75)], .02, WOOD, 6); g.grid(lambda u, v: [-2.72 + .55 * u, -2.16 - .05 * math.sin(u * 6), 1.72 - .42 * v], 8, 6, lambda u, v: C('#2e2a34'), both=True, var=0); fan(g, [(-2.46 + .12 * math.cos(a), 1.52 + .10 * math.sin(a)) for a in np.arange(14) * TAU / 14], -2.225, CREAM); [g.tube([(-2.50 + .05 * k, -2.232, 1.57), (-2.47 + .05 * k, -2.232, 1.49)], .006, C('#a8703a'), 3) for k in range(3)]       # the dread ship Crumb
    rug(g, -.55, -2.75, 2.6, 1.6, C('#b5583a'), C('#5f8a6a'), C('#f0dcae')); pair(r, -.55, -2.7, .92, a=C('#5f8a6a'), b=C('#f0dcae'), c=C('#b5583a')); tray(g, -.55, -2.72, .30, .30, COPPER); [loaf(g, -.62 + .12 * i, -2.66, .315 + .035 * i, .12, i) for i in range(3)]; plate(g, -.36, -2.84, .315, .09, C('#4f93a0'), C('#c9862e'), 5, .022)
    for i in range(110): q = R(.006, .026); x, y = (-1.6 + rng_(.55), -1.15 + rng_(.22)) if i % 3 else (1.1 + rng_(.45), -1.95 + rng_(.2)); g.add([(x + q * math.cos(a), y + q * math.sin(a), .005 + .0002 * i) for a in np.arange(6) * TAU / 6], [tuple(range(6))], mix(C('#f3e8cf'), C('#cda074'), R(0, .5)), var=0, blotch=0)
    lamp(g, -.55, -2.3, 2.15, 1.1); lamp(g, -1.75, -.95, 2.3, .8); [bunch(g, .75 - .3 * i, -2.0 - .1 * i, 3.0, ('onion', 'garlic', 'herb')[i]) for i in range(3)]; g.box((2.7, -2.5, .28), (.55, 1.0, .56), mix(WOOD, PALEW, .3), .03, cell=.3); g.box((2.7, -2.5, .60), (.62, 1.05, .10), C('#f0e2c4'), .04, cell=.3); r.f.colbox((2.7, -2.5, .3), (.6, 1.0, .6))
    at(r, 'alone', -2.0, -1.45, -PI / 2 - .35); at(r, 'zuzu', -2.05, -1.95, 1.0); at(r, 'anis', 1.2, -2.05, 2.7); at(r, 'work', -1.6, -1.10, PI); at(r, 'goat', 1.35, -3.2, -2.2); look(r, 'oven', 1.75, -2.1); look(r, 'ship', -2.1, -2.3, .8); look(r, 'loaf', 1.05, -.7, 1.4); return r

@home
def salim():
    """The fruit seller lives upstairs from his own lunch. Shukri does the cooking, and thinks nobody has noticed the rest."""
    r = Room('salim', 6.6, 4.5, wall=C('#efcf8e'), dado=C('#5a7a3c'), band=C('#f6e3b0'), dots=(C('#d8582c'), C('#e8a82c')), door=(2.45, 1.10, 2.2, C('#c2562f')), back=[Hole('win', .75, 1.0, 1.15, 1.4)], floor=('tile', C('#cba070'), C('#7a8a4a'))); g = r.s
    g.box((-1.85, -.42, .10), (2.5, .84, .20), mix(STONE, C('#b5805a'), .4), .03, cell=.35); P = keel(2.3, 1.75, 12, -1.85, .20); fan(g, P, -.02, C('#4a2f2a')); g.box((-1.85, -.40, 2.12), (2.75, .80, .14), mix(WOOD, DARKW, .2), .03, cell=.35); [g.prism([(-1.85 - s_ * 1.36, 2.18), (-1.85 + s_ * 1.36, 2.18), (-1.85 + s_ * .7, 3.0), (-1.85 - s_ * .7, 3.0)], -.72, -.02, C('#d8a878')) for s_ in (1,)]
    with g.at(0, 0, .20): cauldron(g, -2.55, -.48, .27, COPPER, True, C('#c9632e')); cauldron(g, -1.80, -.50, .34, C('#5a5560'), True, C('#d8a23c')); cauldron(g, -1.10, -.46, .22, BRASS, True, C('#7a9a4a'))
    [pan(g, -2.9 + i * .34, -.85, 1.62 + .0, .11 + .02 * (i % 3), [COPPER, BRASS, C('#8a5a48')][i % 3]) for i in range(0)]; [pan(g, -.30 + i * .0, -.03, 1.35 + .44 * i, .15 - .02 * i, [COPPER, BRASS][i % 2]) for i in range(2)]; g.tube([(-3.1, -.86, 1.98), (-.62, -.86, 1.98)], .014, DARKW, 5); [g.tube([(-2.95 + i * .27, -.86, 1.97), (-2.95 + i * .27, -.87, 1.90), (-2.95 + i * .27, -.88, 1.62)], [.006, .010, .010], [WOOD, BRASS, COPPER][i % 3], 4) for i in range(8)]; [g.blob((-2.95 + i * .27, -.88, 1.58), (.04, .02, .05), [WOOD, BRASS, COPPER][i % 3], 1, 0) for i in range(8)]
    F = [C('#e8842c'), C('#c23a2c'), C('#9ab04a'), C('#e8c040'), C('#7a3f5a')]
    for i, (x, y) in enumerate(((2.85, -1.35), (2.80, -1.95), (2.85, -2.55), (2.25, -2.9))): basket(g, x, y, 0, .29, .30, F[i]); pyramid(g, x, y, .28, .2, F[i], 3, .062)
    [melon(g, 1.75 + .30 * i, -3.05 - .05 * (i % 2), 0, .17) for i in range(2)]; g.tube([(-.6, -1.25, 2.86), (2.0, -1.25, 2.86)], .012, DARKW, 4); [bunch(g, -.45 + i * .34, -1.25, 2.86, ('pepper', 'onion', 'garlic', 'pepper', 'herb', 'onion', 'pepper', 'garlic')[i], R(.38, .6)) for i in range(8)]
    # the longest lunch cloth on the harbour
    rug(g, -.35, -2.6, 3.2, 1.7, C('#d8582c'), C('#5a7a3c'), C('#f6e3b0')); g.grid(lambda u, v: [-.35 + (u - .5) * 1.7, -2.6 + (v - .5) * .86, .033 + .002 * math.sin(u * 19)], 16, 8, lambda u, v: C('#f4ead2') if .08 < v < .92 and .05 < u < .95 else C('#c2482f'), var=0)
    for i, (x, y, c, f_) in enumerate(((-.95, -2.45, '#4f93a0', '#d8a23c'), (-.55, -2.75, '#c8873a', '#7a9a4a'), (-.35, -2.42, '#b5523e', '#f0e2c0'), (0., -2.75, '#4f7f5a', '#c23a2c'), (.22, -2.45, '#3d5f96', '#8a4a2c'))): plate(g, x, y, .035, .15 if i == 2 else .115, C(c), C(f_), 9 if i == 2 else 6, .034 if i == 2 else .026)
    loaf(g, -.68, -2.52, .04, .11); loaf(g, -.12, -2.60, .04, .11, 1); teapot(g, .33, -2.78, .035, .65); cup(g, -.95, -2.80, .035); cup(g, .06, -2.38, .035)
    cushion(g, -1.55, -2.5, 0, .6, C('#5a7a3c'), C('#f6e3b0'), .2); cushion(g, .85, -2.55, 0, .6, C('#c2562f'), C('#f6e3b0'), -.2); at(r, 'host', -1.55, -2.5, PI / 2 - .42, .13); at(r, 'guest', .85, -2.55, -PI / 2 + .42, .13); at(r, 'table', -.35, -2.6, 0, .04)
    lamp(g, -.35, -2.2, 2.2, 1.15); lamp(g, 1.65, -1.6, 2.35, .8); at(r, 'alone', -1.55, -1.35, 2.7); at(r, 'salim', 1.95, -2.1, -1.2); at(r, 'goat', 1.75, -3.55, 2.6); look(r, 'pots', -1.8, -1.2, .8); look(r, 'fruit', 2.5, -2.0, .5); return r

# ================================================================ the upper square
@home
def layla():
    """Every lamp she ever made and couldn't sell, because she'd got fond of it."""
    r = Room('layla', 6.0, 4.4, wall=C('#6a6aa0'), dado=C('#3a3a6e'), band=C('#e8c068'), dots=(C('#e8a03c'), C('#7fd0c0')), skirt=C('#2a2850'), door=(2.05, 1.10, 2.2, C('#c8873a')), back=[Hole('win', -.35, .98, 1.15, 1.45)], floor=('tile', C('#a08a80'), C('#4a4a80')), ceil=C('#5a4a5a')); g = r.s
    K = [SAFF, C('#5fb0a8'), C('#d8604a'), C('#e8b23c'), C('#6f8fd0'), C('#c878a0'), C('#9ab85a')]; n = 0
    for i in range(27):
        x, y = -2.7 + (i % 9) * .66 + R(-.12, .12), -.45 - (i // 9) * .78 + R(-.18, .18); z = R(1.95, 2.72) if (i // 9) < 2 else R(2.25, 2.75); c = K[(i * 5 + i // 9) % 7]; s_ = R(.55, 1.25)
        if abs(x + .35) < .55 and y > -.7 or abs(x - 2.05) < .5 and y > -.8: z = 2.6; s_ = .6
        kk = i % 4; lam = len(g.lamps); g.tube([(x, y, z + .28 * s_), (x, y, 3.05)], .006, BRASS, 3); g.lathe([(.05 * s_, 0), (.10 * s_, .03 * s_), (.11 * s_, .06 * s_)], BRASS * .8, 8, (x, y, z)); g.lathe([(.10 * s_, .06 * s_), (.135 * s_, .14 * s_), (.12 * s_, .21 * s_), (.07 * s_, .25 * s_)] if kk != 1 else [(.07 * s_, .06 * s_), (.12 * s_, .12 * s_), (.05 * s_, .26 * s_)], mix(c, C('#ffe0a0'), .35), 8, (x, y, z), glow=1., var=0, blotch=0); g.lathe([(.08 * s_, .245 * s_), (.05 * s_, .29 * s_), (.004, .33 * s_)], BRASS, 8, (x, y, z)); g.lamp(x, y, z + .12, .20 * s_); g.hung = getattr(g, 'hung', set()) | {len(g.lamps) - 1}
    table_(g, -2.0, -.50, 1.35, .58, .74, C('#8a5a40')); g.lathe([(.05, 0), (.11, .03), (.12, .06), (.001, .06)], BRASS * .8, 10, (-2.2, -.48, .74)); [g.tube([(-2.2 + .11 * math.cos(a), -.48 + .11 * math.sin(a), .80), (-2.2 + .14 * math.cos(a), -.48 + .14 * math.sin(a), .92), (-2.2 + .05 * math.cos(a), -.48 + .05 * math.sin(a), 1.06)], .006, BRASS, 3) for a in np.arange(6) * TAU / 6]; [g.add([(-1.75 + .09 * i + dx, -.55 + .05 * (i % 2) + dy, .745) for dx, dy in ((-.035, -.03), (.035, -.02), (.02, .035), (-.03, .03))], [(0, 1, 2, 3)], K[i % 7], var=0) for i in range(6)]
    # one lamp in the window, not lit
    g.lathe([(.06, 0), (.12, .03), (.13, .07), (.16, .17), (.14, .26), (.08, .31), (.05, .36), (.004, .42)], np.array([BRASS * .7, BRASS, BRASS, C('#8a7a70'), C('#8a7a70'), BRASS, BRASS, BRASS]), 10, (-.35, -.02, 1.0)); rug(g, -.35, -2.45, 3.0, 1.85, C('#3d4a8a'), C('#c8603a'), C('#ecc468')); pair(r, -.35, -2.4, a=C('#c8603a'), b=C('#ecc468'), c=C('#5f6fb0')); tea(g, -.35, -2.42, .30, COPPER)
    diwan(g, 2.92, -2.35, 1.7, .66, -PI / 2, a=C('#4a4a8a'), b=C('#ecc468'), c=C('#c8603a'), n=3); chest(g, 1.10, -.36, .7, .46, .44, 0, C('#5a4560'))
    at(r, 'alone', -.35, -.72, PI); at(r, 'work', -2.0, -1.10, PI); at(r, 'goat', 1.55, -3.1, -2.2); look(r, 'dark', -.35, -.7, 1.1); look(r, 'bench', -2.0, -1.2, .8); look(r, 'lamps', .7, -1.6, 1.6); r.more = dict(casts=0); return r

@home
def badr():
    """It is always night in here. He had it painted."""
    r = Room('badr', 6.4, 4.8, 3.3, wall=C('#3f568e'), dado=C('#252f5c'), band=C('#d8a94a'), dots=(C('#f0d890'), C('#8fb0d8')), skirt=C('#1c2246'), door=(-2.25, 1.10, 2.2, C('#6a4a7a')), back=[Hole('win', 1.55, 1.05, 1.2, 1.7)], floor=('plank', C('#8a6a5a'), C('#664a48')), ceil=C('#2a3566')); g = r.s
    starry(g, 190, 3.3, 6.4, 5.5); [starwall(g, x, z, q) for x, z, q in ((-1.3, 2.75, .08), (-.95, 2.3, .05), (-.55, 2.62, .10), (-.15, 2.2, .05), (.25, 2.72, .07), (.55, 2.2, .05), (2.75, 2.72, .08), (2.9, 2.2, .05), (-2.95, 2.72, .07))]; L = [(-1.3, 2.75), (-.95, 2.3), (-.55, 2.62), (-.15, 2.2), (.25, 2.72), (.55, 2.2)]; [g.tube([(a[0], -.012, a[1]), (b[0], -.012, b[1])], .005, C('#d8a94a'), 3) for a, b in zip(L, L[1:])]
    bed(g, .05, -1.32, 1.05, 2.0, 0, C('#2f3f7a'), C('#d8a94a'), C('#7a4a7a')); at(r, 'bed', .05, -1.40, 0, .42)
    skyring(g, 1.72, -.83, 1.54, .10, .20, 1.22, 1.04); armillary(part(r, 'rings', 2.62, -2.15, 1.05, loose=False), 0, 0, 0, .42, g, (2.62, -2.15, 1.05)); q = books(g, -1.18, -.35, 0, 7); books(g, -1.0, -.95, 0, 4); books(g, 2.75, -.42, 0, 8); candle(g, -1.18, -.35, q, .10); scrolls(g, 1.05, -.30, 0, 6, .4)
    picture(g, -1.32, 1.62, .72, .52, C('#e8d6a8'), 0, 0); [g.tube([(-1.32 + .19 * k * math.cos(t), -.030, 1.62 + .19 * k * math.sin(t)) for t in np.linspace(0, TAU, 21)], .004, C('#8a4a34'), 3, cap=False) for k in (.35, .7, 1.05)]; [g.blob((-1.32 + .19 * k * math.cos(a), -.034, 1.62 + .19 * k * math.sin(a)), .016, [MADDER, INDIGO, SAFF][i], 1, 0) for i, (k, a) in enumerate(((.35, 1.), (.7, 3.2), (1.05, 5.1)))]
    curtain_(g, .78, -.12, .75, 2.88, .50, C('#4a2f6a'), C('#d8a94a'), tie=-1); curtain_(g, 2.32, -.12, .75, 2.88, .50, C('#4a2f6a'), C('#d8a94a'), tie=1); rug(g, -1.2, -3.0, 2.9, 1.7, C('#2f3f7a'), C('#7a4a7a'), C('#e8c878')); pair(r, -1.2, -2.95, -.9, a=C('#7a4a7a'), b=C('#e8c878'), c=C('#2f3f7a')); tea(g, -1.2, -2.97); plate(g, -1.32, -2.80, .315, .09, C('#4f93a0'), C('#e8c040'), 4, .024)
    lamp(g, -1.2, -2.6, 2.2, 1.1, H=3.3); lamp(g, 2.6, -1.5, 2.4, .8, H=3.3); at(r, 'alone', 1.65, -1.75, PI); at(r, 'goat', 1.1, -3.4, -2.2); look(r, 'scope', 1.75, -1.6); look(r, 'sky', -.6, -.8, 1.6); look(r, 'sphere', 2.4, -2.5); r.more = dict(always=21.); return r

def starry(g, n, H, W, D):
    for i in range(n): x, y, q = R(-W / 2, W / 2), -R(.1, D), R(.010, .026); g.add([(x - q, y, H - .175), (x, y - q, H - .175), (x + q, y, H - .175), (x, y + q, H - .175)], [(0, 1, 2, 3), (3, 2, 1, 0)], C('#f0d890'), glow=.35, var=0, blotch=0)
def starwall(g, x, z, r_): g.add([(x, -.014, z)] + [(x + r_ * (1 if i % 2 == 0 else .42) * math.cos(i * PI / 5 + PI / 2), -.014, z + r_ * (1 if i % 2 == 0 else .42) * math.sin(i * PI / 5 + PI / 2)) for i in range(10)], [(0, i + 1, (i + 1) % 10 + 1) for i in range(10)], C('#f0d890'), var=0, blotch=0)

@home
def yasin():
    """He has read everything in here except the cats."""
    r = Room('yasin', 6.0, 4.4, wall=C('#e4d0a8'), dado=C('#3f6f52'), band=C('#f0e2bc'), dots=(C('#8a5a34'), C('#4f93a0')), door=(2.1, 1.10, 2.2, C('#4a6a58')), back=[Hole('win', .55, .98, 1.15, 1.45)], floor=('tile', C('#c4a27a'), C('#5f7f62'))); g = r.s
    for x0, x1 in ((-2.92, -.42),):
        g.box(((x0 + x1) / 2, -.16, 1.25), (x1 - x0, .03, 2.5), WOOD * .8, .01, cell=.4); [g.box((x, -.17, 1.25), (.06, .30, 2.5), WOOD, .01, cell=.4) for x in (x0 + .03, (x0 + x1) / 2, x1 - .03)]
        for j, z in enumerate((.12, .58, 1.02, 1.46, 1.90, 2.34)):
            g.box(((x0 + x1) / 2, -.17, z), (x1 - x0, .30, .04), WOOD, .008, cell=.4)
            for a, b in ((x0 + .08, (x0 + x1) / 2 - .05), ((x0 + x1) / 2 + .05, x1 - .08)):
                if j == 5: continue
                if (j + (a > -2)) % 3 == 1: scrolls(g, a + .30, -.18, z + .02, 6, .26); row(g, a + .60, b, -.18, z + .02, .30)
                elif j == 3 and a > -2: row(g, a, a + .45, -.18, z + .02, .28)                                    # a gap, exactly one cat long
                else: row(g, a, b - R(0, .25), -.18, z + .02, .32)
    ladder(g, -.95, -.42, 0, 2.3, .50, .40); desk(g, -1.95, -1.75, 1.05, .5, .36); openbook(g, -1.95, -1.75, .37); candle(g, -1.55, -1.68, .36, .12); scrolls(g, -2.38, -1.70, .36, 3, .28); cushion(g, -1.95, -1.18, 0, .58, C('#3f6f52'), C('#f0e2bc')); at(r, 'work', -1.95, -1.18, 0, .13)
    diwan(g, .55, -.06, 1.5, .66, a=C('#4f7f5a'), b=C('#f0e2bc'), c=C('#8a5a34'), n=2); rug(g, .1, -2.75, 2.7, 1.6, C('#3f6f52'), C('#a8583a'), C('#f0dcae')); pair(r, .1, -2.7, .92, a=C('#a8583a'), b=C('#f0dcae'), c=C('#3f6f52')); tea(g, .1, -2.72)
    for i in range(5): g.lathe([(.05, 0), (.085, .02), (.095, .04), (.085, .036), (.001, .030)], np.array([C('#4f93a0'), C('#4f93a0'), CREAM, CREAM, C('#fbf6ea')]), 12, (2.72, -1.55 - i * .27, 0))
    lamp(g, .1, -2.3, 2.15, 1.1); lamp(g, -1.95, -1.6, 2.2, .85); picture(g, 1.37, 1.75, .34, .46, C('#2f6f6a'), 0, 0); [g.add([(1.37 + a * .10, -.030, 1.75 + b * .13) for a, b in ((0, -1), (1, 0), (0, 1), (-1, 0))], [(0, 1, 2, 3)], C('#e8c878'), var=0)]
    at(r, 'alone', -.55, -1.35, -2.2); at(r, 'cat1', .30, -.36, 0, .36); at(r, 'cat2', -.70, -.20, .2, 1.48); at(r, 'cat3', -.05, -1.55, 2.9); at(r, 'goat', 1.8, -3.0, -2.2); look(r, 'books', -1.6, -.8); look(r, 'milk', 2.4, -2.0, .2); return r

@home
def huda():
    """Everybody in town was born into her hands, and tonight there's somebody new, so mind the hinge."""
    r = Room('huda', 6.2, 4.4, wall=C('#efcaa0'), dado=C('#b5725a'), band=C('#f8e8c4'), dots=(C('#4f8f86'), C('#e8a84a')), door=(-2.1, 1.10, 2.2, C('#4f8f86')), back=[Hole('win', -.15, .98, 1.15, 1.45)], floor=('tile', C('#d8ae84'), C('#a8705a'))); g = r.s
    cradle(part(r, 'cradle', 1.35, -1.35, 0, loose=False), 0, 0, .25, C('#9a6a48'), C('#e89a80')); at(r, 'cradle', 1.35, -1.35, 0, .4); bed(g, 2.45, -1.15, .95, 1.9, 0, C('#4f8f86'), C('#f0cf8a'), C('#c86a50')); at(r, 'bed', 2.45, -1.2, 0, .42); bed(g, 2.55, -3.05, .62, 1.05, PI / 2, C('#e8b04a'), C('#c86a50'), C('#4f8f86'), .18); at(r, 'cot', 2.55, -3.05, 0, .3)
    g.tube([(-1.15, -.55, 2.38), (.3, -.95, 2.22), (1.9, -.75, 2.40)], .008, PALEW, 4)                                         # very small washing
    for i, (t, c) in enumerate(((.08, '#f8f0dc'), (.22, '#e8a88a'), (.36, '#9fc8b8'), (.52, '#f8f0dc'), (.66, '#f0cf7a'), (.80, '#c8dce0'), (.92, '#f8f0dc'))):
        x = -1.15 + 3.05 * t; y = -.55 - .40 * math.sin(min(1, t * 2) * PI / 2) + .2 * max(0, t - .5) * 2; z = 2.38 - .16 * math.sin(t * PI); c = C(c)
        if i % 3 == 0: robe(g, (x, y, z), (1, 0, 0), .20, .30, c)
        else: g.grid(lambda u, v: [x + (u - .5) * .19, y + .012 * math.sin(u * 8), z - v * .27], 3, 3, c, both=True, var=0)
    for j, z in enumerate((1.12, 1.52, 1.92)): shelf(g, 1.42, z, 1.0, .22); [g.lathe([(.05, 0), (.062, .015), (.062, .12), (.045, .15), (.05, .17), (.001, .185)], np.array([K_, K_, K_, CREAM, WOOD, WOOD]), 10, (1.02 + i * .16, -.12, z + .024)) for i, K_ in enumerate([C(c) for c in (['#e8a8b0', '#d99a4a', '#cfe0a8', '#f3e6c8', '#c8703a', '#8fb8b0'] if j % 2 else ['#7a9a6a', '#c8a05a', '#a86a7a', '#5f8f9a', '#e8d8a8', '#b0583a'])])]
    rug(g, -.5, -2.7, 2.7, 1.7, C('#c86a50'), C('#4f8f86'), C('#f8e0b0')); pair(r, -.5, -2.65, .92, a=C('#4f8f86'), b=C('#f8e0b0'), c=C('#c86a50')); tea(g, -.5, -2.67); chest(g, -1.15, -.36, .72, .44, .44, 0, C('#8a5a48')); basket(g, -2.65, -1.75, 0, .27, .32, C('#f8f0dc')); [g.blob((-.05 + .17 * i, -1.35 - .1 * i, .06), .06, [MADDER, C('#4f8f86'), SAFF][i], 1, 0) for i in range(3)]; toyboat(g, .45, -1.75, .02, .8)
    curtain_(g, -.85, -.10, .98, 2.55, .36, C('#f0d8b0'), C('#c86a50'), tie=-1); curtain_(g, .55, -.10, .98, 2.55, .36, C('#f0d8b0'), C('#c86a50'), tie=1); lamp(g, -.5, -2.3, 2.15, .95); oil(g, -1.05, -.36, .47, .6); oil(g, 1.75, -.12, 1.14, .5)
    at(r, 'alone', .85, -1.75, .9); at(r, 'tariq', 1.0, -2.25, 1.3); at(r, 'bulbul', .35, -1.85, -.4); at(r, 'goat', -2.35, -3.0, 2.2); look(r, 'cradle', 1.0, -1.7, .5); look(r, 'wash', .2, -1.3, 1.4); look(r, 'jars', 1.35, -.7); return r

@home
def siraj():
    """He lights two hundred lamps every night, and comes home, and doesn't."""
    r = Room('siraj', 5.4, 4.2, 2.36, wall=C('#5a6a92'), dado=C('#2f3a62'), band=C('#8a94b0'), dots=(C('#c8a050'), C('#5a6a92')), skirt=C('#232c4c'), door=(1.85, 1.05, 1.92, C('#4a5f7a')), back=[Hole('win', -.45, .92, 1.1, 1.02)], floor=('tile', C('#8a8690'), C('#4a5478')), ceil=C('#4a4458')); g = r.s
    for i in range(6): x = 2.25 + (i % 3) * .14; y = -.10 - .10 * (i // 3); g.tube([(x, y, 0), (x + .02, y + .04, 2.22)], .014, PALEW, 5)
    g.tube([(2.30, -.42, 0), (2.05, -.12, 2.20)], .018, WOOD, 6); g.tube([(2.05, -.12, 2.20), (1.98, -.14, 2.27), (1.93, -.18, 2.20)], .010, BRASS, 4)
    for x, y, k in ((2.30, -.85, 1.), (2.38, -1.22, .8), (2.05, -.98, .7)): g.lathe([(.12 * k, 0), (.14 * k, .02), (.13 * k, .30 * k), (.05 * k, .38 * k), (.045 * k, .44 * k), (.06 * k, .45 * k), (.001, .45 * k)], np.array([C('#8a7a5a'), C('#a8905a'), C('#a8905a'), C('#8a7a5a'), BRASS, BRASS, DARKW]), 12, (x, y, 0))
    diwan(g, -.45, -.06, 2.1, .72, a=C('#4a5a8a'), b=C('#c8a050'), c=C('#6a7aa8'), n=3); bed(g, -2.05, -1.62, .92, 2.3, 0, C('#3a4a7a'), C('#c8a050'), C('#6a7aa8')); at(r, 'bed', -2.05, -1.62, 0, .42); rug(g, .25, -2.4, 2.6, 1.7, C('#3a4a7a'), C('#6a7aa8'), C('#d8c08a')); pair(r, .25, -2.35, .9, a=C('#4a5a8a'), b=C('#d8c08a')); tray(g, .25, -2.37, .30, .30, C('#8a8a9a')); teapot(g, .22, -2.28, .312, .7, C('#8a8a9a'), .6); cup(g, .08, -2.47, .314); cup(g, .41, -2.48, .314)
    g.lathe([(.07, 0), (.085, .015), (.085, .16), (.06, .20), (.065, .22), (.05, .215), (.001, .21)], np.array([C('#9fb8c0')] * 4 + [WOOD, WOOD, WOOD]), 12, (.98, -.13, .95)); g.box((.98, -.12, .935), (.36, .22, .03), WOOD, .006); at(r, 'fly', .98, -.13, 0, 1.05)
    scr = [(-1.55, 1.62), (.62, 1.72)]; [wallplate(g, x, z, .12, C('#6a7aa8'), C('#b8bcc8')) for x, z in scr]; at(r, 'alone', -.15, -.42, 0, .36); at(r, 'goat', 1.55, -2.9, -2.2); look(r, 'jar', .95, -.7, .9); look(r, 'poles', 2.0, -.9); look(r, 'bed', -1.4, -1.8, .4); r.more = dict(blind=0., amb=1.45); return r

@home
def hanan():
    """What was taken from the children during lessons, and where it went."""
    r = Room('hanan', 6.2, 4.4, wall=C('#f4d68e'), dado=C('#3f7fa8'), band=C('#fbeec4'), dots=(C('#d8582c'), C('#4f8a4a')), door=(-2.15, 1.10, 2.2, C('#d8702c')), back=[Hole('win', .85, .98, 1.15, 1.45)], floor=('plank', C('#cfa06a'), C('#b3824e'))); g = r.s
    D = ['cat', 'boat', 'goat', 'sun', 'house', 'man', 'flower', 'turtle', 'goat', 'sun', 'boat', 'cat']
    for i, (x, z, w, h) in enumerate(((-1.25, 1.42, .40, .48), (-.75, 1.36, .38, .38), (-.24, 1.45, .38, .50), (-1.22, 1.98, .46, .38), (-.70, 1.86, .36, .44), (-.20, 2.04, .40, .40), (1.85, 1.42, .42, .50), (2.38, 1.40, .40, .40), (1.88, 2.02, .40, .42), (2.42, 1.92, .46, .46), (-.70, 2.42, .42, .36), (2.85, 1.55, .30, .40))): scribble(g, x, z, w, h, D[i], i)
    # the chest
    chest(g, -.75, -.42, .95, .52, .44, 0, C('#a8583a')); g.box((-.75, -.16, .72), (.95, .06, .46), C('#a8583a'), .02, cell=.3); [g.blob((-1.05 + .20 * i, -.44, .52), .07, [MADDER, C('#4f8a4a'), SAFF, C('#33609a')][i], 1, 0) for i in range(4)]; toyboat(g, -.52, -.50, .52, .8, C('#33609a'), .5); g.tube([(-1.12, -.5, .5), (-1.22, -.62, .82)], .012, PALEW, 4)
    for i, (x, y) in enumerate(((-.35, -1.35), (.25, -1.05), (.75, -1.55), (-.05, -1.85), (.45, -2.0), (-.75, -1.55), (1.15, -1.15))): c = [MADDER, C('#33609a'), SAFF, C('#4f8a4a')][i % 4]; (g if i > 4 else part(r, f'top{i}', x, y)).lathe([(.001, 0), (.012, .02), (.055, .07), (.06, .085), (.02, .10), (.012, .15), (.001, .155)], np.array([DARKW, c, c, CREAM, c, WOOD, WOOD]), 10, (x, y, 0) if i > 4 else (0, 0, 0), a0=i)
    with g.at(2.15, -.09, 2.55, ry=.35): g.add([(0, 0, .42), (.28, 0, .05), (0, 0, -.42), (-.28, 0, .05)], [(0, 1, 2, 3), (3, 2, 1, 0)], C('#d8452f'), var=0); g.tube([(0, -.01, .42), (0, -.01, -.42)], .006, WOOD, 3); g.tube([(-.28, -.01, .05), (.28, -.01, .05)], .006, WOOD, 3); g.tube([(0, 0, -.42), (.08, -.02, -.62), (-.05, -.03, -.85), (.05, -.02, -1.0)], .006, CREAM, 3)
    desk(g, 2.35, -1.05, 1.0, .5, .36, PALEW); books(g, 2.05, -1.02, .36, 4); g.box((2.55, -1.06, .372), (.36, .28, .02), C('#33303c'), .004, cell=9); [g.tube([(2.44 + .05 * k, -1.02 - .04 * (k % 2), .386), (2.47 + .05 * k, -1.10 - .02 * k, .386)], .004, CREAM, 3) for k in range(4)]; cushion(g, 2.35, -.52, 0, .56, C('#d8702c'), CREAM); at(r, 'work', 2.35, -.52, 0, .13)
    rug(g, .15, -2.85, 2.7, 1.6, C('#3f7fa8'), C('#d8582c'), C('#fbe8b0')); pair(r, .15, -2.8, .92, a=C('#d8702c'), b=C('#fbe8b0'), c=C('#3f7fa8')); tea(g, .15, -2.82); shelf(g, -2.62, 0, 0) if False else None; lamp(g, .15, -2.4, 2.15, 1.1); lamp(g, 2.35, -1.3, 2.3, .8); basket(g, -2.65, -1.8, 0, .28, .34, C('#fbeec4')); scrolls(g, -2.65, -1.8, .32, 5, .4)
    at(r, 'alone', .2, -1.55, .2); at(r, 'goat', 1.95, -3.2, -2.2); look(r, 'chest', -.75, -1.0, .5); look(r, 'wall', 1.6, -.8, 1.5); look(r, 'slate', 2.5, -1.6, .5); return r

@home
def sabir():
    """Two front doors. He carried one of them home by mistake."""
    r = Room('sabir', 7.2, 4.5, 3.2, wall=C('#d2dccb'), dado=C('#2f7f8a'), band=C('#f0ead0'), dots=(C('#c8703a'), C('#f0d890')), door=(2.55, 1.15, 2.2, C('#2f6f8a')), back=[Hole('win', .1, .98, 1.2, 1.45), Hole('door', -2.55, 0, 1.15, 2.2)], floor=('tile', C('#b8b49a'), C('#4f8f90'))); g = r.s
    street(g, -2.55, 0); r.leaf += [inleaf2('sabir', 1.15, 2.2, s, C('#2f6f8a')) for s in (-1, 1)]; g.box((-2.55, .17, .0), (1.15, .36, .05), mix(STONE, WHITE, .3), .01, cell=.3); r.more = dict(door2=[-2.55, 1.15, 2.2])
    for x, y, k in ((-1.45, -.45, 1.15), (-.95, -.42, .9), (1.15, -.44, 1.2), (1.68, -.40, .85), (-1.55, -1.05, .7), (3.15, -1.75, 1.25), (3.2, -2.4, .95), (-3.2, -1.8, 1.2), (-3.15, -2.45, 1.0), (1.45, -.95, .6)):
        c = pick([C('#c67a55'), C('#b9664a'), C('#d6a06c'), C('#cf8f66')]); h_ = .92 * k; q = .30 * k; g.lathe([(q * .42, 0), (q * .70, h_ * .14), (q, h_ * .42), (q * .97, h_ * .60), (q * .60, h_ * .80), (q * .36, h_ * .87), (q * .34, h_ * .95), (q * .52, h_), (q * .40, h_ * .985), (q * .28, h_ * .93)], np.array([c * .8, c, c, mix(c, WHITE, .12), c, c * .86, c, mix(c, WHITE, .2), C('#4a2f2a'), C('#33201f')]), 16, (x, y, 0)); [g.tube([(x + s * q * .34, y, h_ * .90), (x + s * q * .74, y, h_ * .88), (x + s * q * .80, y, h_ * .72)], q * .09, c, 5) for s in (-1, 1)]; g.colbox((x, y, h_ * .4), (q * 1.6, q * 1.6, h_ * .8))
    # the guest of honour lives on the table
    lowtable(g, .1, -1.25, .40, .42, C('#7a5a44')); g.lathe([(.10, 0), (.20, .05), (.25, .15), (.23, .27), (.18, .33), (.20, .35), (.17, .34), (.001, .30)], np.array([C('#7fb8c0'), C('#8fc8cc'), C('#9fd4d4'), C('#9fd4d4'), C('#8fc8cc'), C('#d8ecea'), C('#5fa8b8'), C('#6fb8c4')]), 20, (.1, -1.25, .42)); at(r, 'fish', .1, -1.25, 0, .76); p = part(r, 'fish', .1, -1.25, .64); p.blob((0, 0, 0), (.060, .020, .038), mix(C('#f08a2c'), C('#9fd4d4'), .12), 2, 0); p.add([(-.050, 0, 0), (-.105, 0, .042), (-.092, 0, 0), (-.105, 0, -.036)], [(0, 1, 2, 3), (3, 2, 1, 0)], mix(C('#f0a850'), C('#9fd4d4'), .15), var=0); p.add([(-.02, 0, .032), (.012, 0, .062), (.03, 0, .030)], [(0, 1, 2), (2, 1, 0)], C('#e8762a'), var=0); p.blob((.034, -.017, .010), .0075, DARKW, 1, 0)
    rug(g, .1, -2.75, 3.0, 1.7, C('#2f7f8a'), C('#c8703a'), C('#f4e6b8')); pair(r, .1, -2.7, 1.02, a=C('#c8703a'), b=C('#f4e6b8'), c=C('#2f7f8a')); tea(g, .1, -2.72, .30, C('#8fb0b4')); lamp(g, .1, -2.3, 2.2, 1.1, H=3.2); lamp(g, -2.4, -1.6, 2.4, .8, H=3.2); lamp(g, 2.5, -1.6, 2.4, .8, H=3.2)
    g.tube([(-.9, -.10, 2.25), (1.1, -.10, 2.25)], .035, PALEW, 7); [g.tube([(x, -.12, 2.25), (x, -.14, 1.95)], .008, PALEW, 3) for x in (-.8, 1.0)]; bed(g, -2.75, -3.35, 1.2, 1.3, PI / 2, C('#2f7f8a'), C('#f4e6b8'), C('#c8703a')) if False else None
    at(r, 'alone', .1, -1.98, PI); at(r, 'goat', 1.9, -3.2, -2.2); look(r, 'fish', .1, -1.7, .6); look(r, 'doors', -2.4, -1.2, 1.2); look(r, 'jars', 1.3, -1.1, .6); return r

def inleaf2(name, w, h, s, col): g = inleaf(name, w, h, s, col); g.name = f"{'xq' if s > 0 else 'xp'}_{name}"; return g

# ================================================================ inside the Pocket
def counter(g, x, stock, col, w=2.5):
    """A shop turned round: the same shelf, seen by the person who dusts it."""
    with g.at(x, 0, 0): g.box((0, -.40, .25), (w + .1, .80, .50), mix(col, WOOD, .35), .03, cell=.35); g.box((0, -.40, .52), (w + .18, .86, .06), PALEW, .015, cell=.35); [fan(g, keel(.34, .32, 6, -w / 2 + w * (i + .5) / 5, .08), -.806, col * .62) for i in range(5)]; [g.box((0, -.10, z), (w * .92, .2, .045), WOOD, .01, cell=.4) for z in (1.42, 1.95)]; stock(g)
    g.colbox((x, -.4, .3), (w + .1, .8, .6))

@home
def zaman():
    """Forty ways of asking what time it is, and forty answers. It is always teatime in one of them."""
    r = Room('zaman', 6.0, 4.4, wall=C('#e3c28a'), dado=C('#6a5a86'), band=C('#ecd49a'), dots=(C('#c8702c'), C('#4f8f9c')), door=(2.15, 1.10, 2.2, C('#6a4a7a')), back=[Hole('win', .72, 1.0, 1.0, 1.4)], floor=('tile', C('#bf9670'), C('#6a5a86'))); g = r.s
    counter(g, -1.55, PK.clocks, C('#7a5a86')); rug(g, -.1, -2.65, 2.9, 1.8, C('#6a4f8a'), C('#c8702c'), C('#efd9a0')); pair(r, -.1, -2.6, a=C('#c8702c'), b=C('#efd9a0'), c=C('#6a5a86')); tea(g, -.1, -2.62)
    fan_ = [(1.55 + .52 * math.cos(a), -1.62 + .52 * math.sin(a)) for a in np.arange(28) * TAU / 28]; g.add([(1.55, -1.62, .012)] + [(a, b, .012) for a, b in fan_], [(0, i + 1, (i + 1) % 28 + 1) for i in range(28)], C('#ecdcb8'), var=0, blotch=.03); [g.box((1.55 + .43 * math.cos(a), -1.62 + .43 * math.sin(a), .014), (.10, .022, .006), DARKW, 0, cell=9) if False else g.tube([(1.55 + .36 * math.cos(a), -1.62 + .36 * math.sin(a), .017), (1.55 + .48 * math.cos(a), -1.62 + .48 * math.sin(a), .017)], .010, C('#7a3a30'), 3) for a in np.arange(12) * TAU / 12]; g.add([(1.55, -1.62, .012), (1.55, -1.24, .012), (1.55, -1.60, .46)], [(0, 1, 2), (2, 1, 0)], BRASS, var=0); g.colbox((1.55, -1.5, .2), (.2, .4, .4))        # a sundial, in the only patch of sun
    for i, h in enumerate((.40, .30, .21, .13, .06)): x = 2.62; y = -1.9 - .22 * i; g.lathe([(.06, 0), (.065, .012), (.03, .02), (.03, .02 + h), (.001, .02 + h)], np.array([BRASS, BRASS, CREAM, CREAM, CREAM]), 10, (x, y, .30)); [g.tube([(x + .031 * math.cos(t), y + .031 * math.sin(t), .32 + .07 * k) for t in np.linspace(0, TAU, 9)], .004, MADDER, 3, cap=False) for k in range(1, 6) if .07 * k < h]; g.lathe([(.001, 0), (.010, .014), (.008, .03), (.001, .055)], C('#ffe2a0'), 6, (x, y, .33 + h), glow=1., var=0, blotch=0)
    g.box((2.62, -2.34, .15), (.34, 1.16, .30), WOOD, .02, cell=.3); g.colbox((2.62, -2.34, .2), (.34, 1.16, .4)); g.lamp(2.55, -2.3, .75, .8); lamp(g, -.1, -2.2, 2.2, 1.1); lamp(g, -1.6, -1.35, 2.45, .8)
    at(r, 'alone', -.62, -1.35, PI - .3); at(r, 'work', -1.4, -1.35, PI); at(r, 'goat', 1.35, -3.25, -2.2); look(r, 'clocks', -1.4, -1.2, .8); look(r, 'dial', 1.5, -2.1, .2); look(r, 'candles', 2.2, -2.4, .5); return r

@home
def rima():
    """She keeps the weather in. Some of it gets out."""
    r = Room('rima', 6.0, 4.4, wall=C('#a9cdc4'), dado=C('#2f6f86'), band=C('#ecdcb0'), dots=(C('#d86a4a'), C('#e8b84a')), door=(-2.2, 1.10, 2.2, C('#2f7a78')), back=[Hole('win', -.75, 1.0, 1.05, 1.42)], floor=('tile', C('#a89a80'), C('#3f8090')), ceil=C('#7a6a5a')); g = r.s
    counter(g, 1.45, PK.weather, C('#4f8f94')); rug(g, -.35, -2.65, 2.9, 1.8, C('#2f7f8f'), C('#d86a4a'), C('#f0e0b0')); pair(r, -.35, -2.6, a=C('#d86a4a'), b=C('#f0e0b0'), c=C('#2f7f8f')); tea(g, -.35, -2.62, .30, C('#8fb0b4'))
    cl = part(r, 'cloud', 2.35, -2.25, 1.98, loose=False)
    for i in range(15): a = i * 2.4; q = .085 * math.sqrt(i); cl.blob((q * 1.35 * math.cos(a), q * .9 * math.sin(a), .06 * math.cos(i * 1.7)), (.21 - .006 * i, .19 - .006 * i, .15 - .004 * i), mix(C('#b8c4d2'), WHITE, .25 + .6 * (i % 3) / 2), 2, .05)       # it only rains on the mint
    pot(g, 2.35, -2.25, 0, .20, C('#c67a4e'), plant=True); g.lathe([(.36, 0), (.42, .015), (.42, .03), (.36, .02), (.001, .018)], np.array([C('#8a5a48'), C('#8a5a48'), C('#a8705a'), C('#5f9fb0'), C('#6fb0c0')]), 20, (2.35, -2.25, 0)); at(r, 'rain', 2.35, -2.25, 0, 1.86); g.colbox((2.35, -2.25, .3), (.5, .5, .6))
    # the cold shelf
    shelf(g, 1.35, 2.42, 1.7, .24, C('#cfdfe6')); [g.lathe([(.024 * k, 0), (.016 * k, -.08 * k), (.001, -.20 * k)], C('#dff2f8'), 6, (.60 + .115 * i, -.20, 2.40)) for i, k in enumerate((.7, 1.1, .6, .9, 1.3, .5, .8, 1.2, .7, .9, .6, 1.1, .8))]; [g.blob((.66 + .23 * i, -.13, 2.455), (.13, .10, .035), WHITE, 1, .05) for i in range(7)]; [g.lathe([(.045, 0), (.09, .02), (.10, .11), (.08, .20), (.032, .24), (.028, .31), (.04, .32)], np.array([C('#9fc8dc')] * 5 + [WHITE, WHITE]), 9, (.85 + .5 * i, -.13, 2.46)) for i in range(3)]
    # last summer, with the cork out
    g.lathe([(.06, 0), (.12, .02), (.135, .13), (.10, .24), (.04, .30), (.036, .38), (.05, .39)], np.array([C('#c8582c'), C('#e07a3a'), C('#f0a050'), C('#f0b060'), C('#e08a4a'), C('#e8a060'), CREAM]), 12, (-.75, -.58, .42), glow=1.); g.lamp(-.70, -.85, .85, 1.5); lowtable(g, -.75, -.58, .34, .42, C('#5a6a70')); at(r, 'summer', -.75, -.58, 0, .82)
    lamp(g, -.35, -2.2, 2.2, 1.0); lamp(g, 1.6, -1.6, 2.2, .7); at(r, 'alone', -.55, -1.35, PI + .15); at(r, 'work', 1.35, -1.35, PI); at(r, 'goat', 1.35, -3.45, -2.4); look(r, 'cloud', 1.75, -2.35, 1.2); look(r, 'cold', 1.2, -1.2, 1.8); look(r, 'summer', -.95, -1.15, .5); return r

@home
def dunya():
    """The best listeners in Port Marjan weigh about an ounce."""
    r = Room('dunya', 6.2, 4.5, 3.5, wall=C('#c89a86'), dado=C('#5a2f50'), band=C('#e3b45a'), dots=(C('#3f8f86'), C('#f0dca8')), door=(-2.15, 1.10, 2.2, C('#8a5a2c')), back=[Hole('win', -.55, 1.0, 1.1, 1.5)], floor=('plank', C('#a87a5a'), C('#7a5244')), ceil=C('#6a4a40')); g = r.s
    # the puppet screen, lit from behind
    X = 1.65; g.box((X, -.10, 1.62), (1.84, .10, 1.30), mix(WOOD, MADDER, .25), .02, cell=.3); q = lambda P, c, y, gl: g.add([(X + a, y, 1.62 + b) for a, b in P], [tuple(range(len(P)))], c, glow=gl, var=0, blotch=0)
    for i in range(6): a, b = -.80 + 1.6 * i / 6, -.80 + 1.6 * (i + 1) / 6; q([(a, -.54), (b, -.54), (b, .54), (a, .54)], mix(C('#f0b860'), C('#ffe6b0'), 1 - abs(i - 2.5) / 3.2), -.156, 1.)
    DK = C('#3a1f2c'); q([(-.80, -.54), (.80, -.54), (.80, -.36), (.3, -.30), (-.25, -.38), (-.80, -.30)], DK, -.160, 1.); bt = part(r, 'boat', X, 0, 1.62, loose=False); s_ = q; q = lambda P, c, y, gl: bt.add([(a, y, b) for a, b in P], [tuple(range(len(P)))], c, glow=gl, var=0, blotch=0); q([(-.5, -.18), (-.2, -.28), (.22, -.28), (.46, -.12), (.52, -.02), (.40, -.10), (.0, -.14), (-.40, -.08)], DK, -.161, 1.); q([(-.02, -.12), (.02, -.12), (.02, .40), (-.02, .40)], DK, -.161, 1.); q([(.03, -.06), (.36, .0), (.05, .38)], C('#8a2f3a'), -.162, 1.); q([(-.36, -.10), (-.26, -.12), (-.26, .06), (-.31, .12), (-.36, .06)], DK, -.162, 1.); q = s_; q([(.60 + .11 * math.cos(a), .30 + .11 * math.sin(a)) for a in np.arange(12) * TAU / 12], C('#ffeec4'), -.162, 1.); g.lamp(X, -.5, 1.65, 1.0); picture_ = None; [g.tube([(X + x, -.17, 1.00), (X + x, -.18, .62)], .008, WOOD, 4) for x in (-.6, -.45, .55)]
    chest(g, 1.75, -.42, 1.1, .5, .5, 0, C('#6a3040')); scrolls(g, 1.5, -.42, .52, 9, .4); scrolls(g, 2.02, -.42, .52, 6, .4); basket(g, 2.75, -1.5, 0, .26, .42, CREAM); scrolls(g, 2.75, -1.5, .40, 6, .5)
    # perches, and everybody on them; the cages are open and nobody has left
    K = [C('#f0d060'), C('#7fc0a8'), C('#e88a6a'), CREAM, C('#6f9fd0'), C('#d8707a')]
    def bird(x, y, z, a, c): g = part(r, f'bird{len([q for q in getattr(r, "extra", [])])}', x, y, z); x = y = z = 0; d = np.array([math.sin(a), -math.cos(a)]); g.blob((x, y, z + .055), (.045, .045, .058), c, 1, .04); g.blob((x + d[0] * .02, y + d[1] * .02, z + .125), .032, c, 1, .02); g.tube([(x + d[0] * .045, y + d[1] * .045, z + .125), (x + d[0] * .075, y + d[1] * .075, z + .118)], [.010, .002], C('#d8803a'), 4); g.tube([(x - d[0] * .03, y - d[1] * .03, z + .04), (x - d[0] * .10, y - d[1] * .10, z + .0)], [.018, .008], c * .75, 4); [g.blob((x + d[0] * .044 + s * d[1] * .016, y + d[1] * .044 - s * d[0] * .016, z + .135), .0065, DARKW, 1, 0) for s in (-1, 1)]
    for j, (y, z) in enumerate(((-1.05, 2.42), (-1.75, 2.72))): g.tube([(-1.35, y, z), (1.35, y, z)], .022, WOOD, 6); [g.tube([(s * 1.3, y, z), (s * 1.3, y, 3.42)], .008, DARKW, 3) for s in (-1, 1)]; [bird(-1.15 + .29 * i + R(-.05, .05), y, z + .02, R(-.5, .5), K[(i * 2 + j) % 6]) for i in range(9 - j)]
    for x, y, z, q_ in ((-2.55, -1.55, 2.0, .24), (2.45, -1.95, 2.15, .22), (-2.7, -2.6, 2.35, .20)): cage(g, x, y, z, q_)
    rug(g, .1, -2.75, 3.0, 1.8, C('#6a2f56'), C('#3f8f86'), C('#f0d49a')); pair(r, .1, -2.7, a=C('#6a2f56'), b=C('#e3b45a'), c=C('#3f8f86')); tea(g, .1, -2.72); [cushion(g, x, y, 0, .5, a, b, q) for x, y, a, b, q in ((-2.35, -.75, C('#3f8f86'), CREAM, .3), (2.45, -3.2, C('#e3b45a'), C('#6a2f56'), -.4))]; bolster(g, -1.2, -3.12, .0, .7, .11, C('#e3b45a'), C('#6a2f56'), .2)
    lamp(g, .1, -2.35, 2.25, 1.0, H=3.5); oil(g, -1.05, -.10, 1.0, .5); at(r, 'alone', -.2, -1.15, 0); at(r, 'perch', 0, -1.05, 0, 2.44); at(r, 'goat', 1.45, -3.55, -2.4); look(r, 'screen', 1.55, -1.1, 1.2); look(r, 'birds', -.7, -1.6, 1.9); look(r, 'scrolls', 2.4, -1.9, .4); return r

def sisters(name, m):
    """Two houses back to back. The same house. Neither of them believes it when you tell them."""
    A, B = (C('#cf6f5a'), C('#3f8f94')) if m > 0 else (C('#3f8f94'), C('#cf6f5a'))
    r = Room(name, 5.8, 4.3, wall=C('#edcfa2'), dado=A, band=C('#f4e2b8'), dots=(B, C('#e8b04a')), door=(-2.0 * m, 1.10, 2.2, B), back=[Hole('win', .15 * m, 1.0, 1.1, 1.42)], floor=('tile', C('#cba27a'), mix(A, C('#a08070'), .4))); g = r.s
    for j, z in enumerate((1.10, 1.50)): shelf(g, 1.75 * m, z, 1.30, .22); [g.lathe([(.05, 0), (.066, .015), (.066, .12), (.05, .15), (.052, .17), (.001, .18)], np.array([k * .8, k, k, CREAM, WOOD, WOOD]), 10, ((1.27 + i * .19) * m, -.12, z + .024)) if (i + j) % 2 else bowls(g, (1.27 + i * .19) * m - .06, (1.27 + i * .19) * m + .06, -.12, z + .024, 1, [k]) for i, k in enumerate([C('#d8a43c'), A, C('#5f8f6a'), B, C('#e8c878'), C('#8a4a62')])]
    wallplate(g, 1.38 * m, 2.10, .15, C('#3d5f96')); wallplate(g, 2.12 * m, 2.10, .15, C('#c8873a')); wallplate(g, 1.75 * m, 2.16, .21, C('#2f6f9a'), CREAM, half=m)            # half of a blue dish
    diwan(g, .15 * m, -.06, 1.9, .70, a=A, b=C('#f0dcae'), c=B, n=3); chest(g, -1.05 * m, -.35, .6, .44, .44, 0, C('#8a5a44')); pot(g, -1.05 * m, -.35, .46, .10, B, plant=True); g.lathe([(.16, 0), (.2, .14), (.19, .15), (.15, .02), (.001, .018)], C('#d8b070'), 14, (2.45 * m, -1.15, 0)); [g.blob(((2.45 + .06 * math.cos(i * 2.1)) * m, -1.15 + .06 * math.sin(i * 2.1), .10), .062, [A, B, C('#e8b04a')][i], 1, 0) for i in range(3)]; [g.tube([((2.42 + .05 * i) * m, -1.15, .12), ((2.62 + .02 * i) * m, -1.02, .42)], .007, PALEW, 4) for i in range(2)]
    curtain_(g, -.55 * m, -.10, 1.0, 2.55, .36, B, C('#f0dcae'), tie=-m); curtain_(g, .85 * m, -.10, 1.0, 2.55, .36, B, C('#f0dcae'), tie=m); bed(g, 2.32 * m, -3.0, .9, 1.7, 0, A, C('#f0dcae'), B)
    rug(g, -.2 * m, -2.6, 2.7, 1.7, A, B, C('#f4e2b8')); g_ = r.s; lowtable(g_, -.2 * m, -2.57, .42, .30); x0 = -.2 * m; cushion(g, x0 - .95 * m, -2.55, 0, .6, B, C('#f0dcae'), .2 * m); cushion(g, x0 + .95 * m, -2.55, 0, .6, A, C('#f0dcae'), -.25 * m); at(r, 'host', x0 + .95 * m, -2.55, m * (-PI / 2 + .42), .13); at(r, 'guest', x0 - .95 * m, -2.55, m * (PI / 2 - .42), .13); at(r, 'table', x0, -2.57, 0, .33); tea(g, x0, -2.57)
    lamp(g, x0, -2.2, 2.15, 1.1); lamp(g, 2.0 * m, -1.5, 2.35, .75); at(r, 'alone', 1.05 * m, -1.15, PI - .35 * m); at(r, 'goat', -1.9 * m, -3.1, 2.2 * m); look(r, 'dish', 1.6 * m, -.8, 1.6); look(r, 'jars', 1.2 * m, -.9, 1.); look(r, 'wool', 2.2 * m, -1.5, .3); return r
@home
def samira(): return sisters('samira', 1)
@home
def amina(): return sisters('amina', -1)

def board(g, x, y, z, s=.062):
    g.box((x, y, z + .018), (s * 9, s * 9, .035), DARKW, .01, cell=9)
    for a in range(8):
        for b in range(8): q = lambda u, v: (x + (a + u - 4) * s, y + (b + v - 4) * s, z + .037); g.add([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], [(0, 1, 2, 3)], C('#f0e2c0') if (a + b) % 2 else C('#a5452f'), var=0, blotch=0)
    for a, b, k, h in ((0, 1, 0, .8), (0, 4, 0, 1.3), (1, 2, 0, .7), (1, 5, 0, .7), (2, 3, 0, .7), (3, 6, 0, 1.), (7, 2, 1, 1.), (7, 4, 1, 1.3), (6, 1, 1, .7), (6, 5, 1, .7), (5, 4, 1, .7), (4, 7, 1, .7)): cc = [C('#f3e8cc'), C('#8f3527')][k]; e = s / .062; g.lathe([(.020 * e, 0), (.022 * e, .012 * e), (.012 * e, .03 * h * e), (.018 * e, .055 * h * e), (.012 * e, .078 * h * e), (.002, .088 * h * e)], cc, 7, (x + (a - 3.5) * s, y + (b - 3.5) * s, z + .037), var=0, blotch=0)

@home
def chess():
    """There is a line down the middle. It is chalk, and it has been there for thirty-one years."""
    r = Room('chess', 6.6, 4.5, wall=C('#dccaa0'), dado=C('#46606a'), band=C('#ecdcb0'), dots=(C('#a5452f'), C('#f3e8cc')), door=(0, 1.15, 2.2, C('#8a4a3a')), back=[Hole('win', -1.55, 1.0, .95, 1.3), Hole('win', 1.55, 1.0, .95, 1.3)], floor=('tile', C('#b9987a'), C('#46606a'))); g = r.s
    for i in range(34): y = -.12 - i * .115; g.add([(-.036 + R(-.01, .01), y, .008), (.036 + R(-.01, .01), y, .008), (.036, y - .105, .008), (-.036, y - .105, .008)], [(3, 2, 1, 0)], C('#fbf6e8') * R(.94, 1.), var=0, blotch=0)
    # his side
    bed(g, -2.65, -1.15, .95, 1.9, 0, C('#3d5f86'), CREAM, C('#6a8aa0')); [picture(g, -2.72 + .42 * i, 1.72, .30, .38, [C('#8fb0c0'), C('#d8c08a')][i % 2], 0, 0) for i in range(2)]; shelf(g, -.80 - .02, 1.35, .40, .22); row(g, -.98, -.68, -.12, 1.375, .24); [g.blob((-2.30 + .11 * i, -2.28, .04), (.036, .10, .04), C('#5a3a30'), 1, 0) for i in range(2)]
    # and his
    with g.at(2.65, -1.15, 0, rz=.10): pass
    bed(g, 2.62, -1.15, .95, 1.9, .07, C('#b5523e'), C('#e8b04a'), C('#8a4a62')); picture(g, 2.55, 1.70, .32, .40, C('#e8b04a'), 0, 0); shelf(g, .82, 1.42, .40, .22); books(g, .80, -.12, 1.445, 5, .3, .7); robe(g, (2.2, -2.0, .86), (.8, .5, 0), .7, .75, C('#8a4a62')) if False else None
    for x, y, c, q in ((1.55, -1.15, C('#e8b04a'), .3), (1.95, -2.35, CREAM, 1.1), (1.25, -.62, C('#8a4a62'), 2.0)): g.grid(lambda u, v: [x + ((u - .5) * .55 * math.cos(q) - (v - .5) * .38 * math.sin(q)), y + ((u - .5) * .55 * math.sin(q) + (v - .5) * .38 * math.cos(q)), .02 + .05 * abs(math.sin(u * 9 + v * 7)) * (1 - abs(2 * u - 1)) * (1 - abs(2 * v - 1)) * 2], 9, 7, c, both=True, var=0)
    [g.blob((2.05 + R(-.3, .3), -2.75 + R(-.2, .2), .04), (.036, .10, .04), C('#7a4a30'), 1, 0) for i in range(3)]; books(g, 2.85, -2.75, 0, 5, .5); plate(g, 1.35, -2.05, .01, .12, C('#b5523e'), C('#8a5a2e'), 3, .02)
    rug(g, 0, -2.85, 2.6, 1.6, C('#7a3a44'), C('#46606a'), C('#ecd9a8')); pair(r, 0, -2.75, .92, a=C('#3d5f86'), b=CREAM, c=C('#b5523e')); board(g, 0, -2.77, .305, .068); cup(g, -.62, -3.12, .02); cup(g, .60, -3.15, .02); cushion(g, 0, -3.72, 0, .55, C('#e8b04a'), C('#46606a')); at(r, 'umpire', 0, -3.70, 0, .13); p = part(r, 'pawn', .102, -2.736, .342); p.lathe([(.024, 0), (.026, .014), (.014, .034), (.021, .066), (.014, .092), (.002, .104)], C('#f3e8cc'), 8, (0, 0, 0), var=0, blotch=0)
    lamp(g, 0, -2.4, 2.15, 1.15); lamp(g, -2.2, -1.5, 2.4, .65); lamp(g, 2.2, -1.5, 2.3, .65); at(r, 'alone', -.92, -2.75, PI / 2 - .42, .13); at(r, 'goat', 1.6, -3.5, -2.4); look(r, 'line', 0, -.9, .1); look(r, 'board', 0, -2.4, .5); look(r, 'mess', 1.6, -1.6, .3); return r

@home
def daoud():
    """The gatekeeper writes down everyone who comes into town. His daughter writes down him."""
    r = Room('daoud', 6.8, 4.6, wall=C('#e6c49a'), dado=C('#a0483a'), band=C('#f0dcae'), dots=(C('#3d6f86'), C('#e8b04a')), door=(.95, 1.10, 2.2, C('#3d6f86')), back=[Hole('win', 2.35, 1.0, 1.05, 1.42)], floor=('tile', C('#c89a70'), C('#7f4a3a'))); g = r.s
    for i, (a, b, c) in enumerate(((C('#c2482f'), CREAM, C('#3d6f86')), (C('#4f8a5a'), C('#e8b04a'), CREAM), (C('#3d5f96'), C('#e8b04a'), C('#c2482f')))): bed(g, -2.85 + i * .98, -.88, .74, [1.35, 1.5, 1.95][i], 0, a, b, c, .20 + .03 * i); at(r, ['bed_mimi', 'bed_sami', 'bed_papa'][i], -2.85 + i * .98, -.92, 0, .36 + .03 * i)
    # how tall everybody was, and when
    for i, (z, c) in enumerate(((.62, 0), (.71, 1), (.80, 0), (.88, 1), (.97, 0), (1.05, 1), (1.12, 0), (1.21, 1), (1.62, 2))): g.box((1.66 + (.0 if c != 2 else .02), -.010, z), (.12 if c != 2 else .20, .012, .012), [MADDER, INDIGO, DARKW][c], 0, cell=9)
    [scribble(g, -2.72 + .52 * i, 1.62 + .10 * (i % 2), .38, .40, w, i + 3) for i, w in enumerate(('goat', 'man', 'house', 'cat', 'boat'))]
    desk(g, 2.35, -1.45, 1.1, .52, .36, WOOD); openbook(g, 2.35, -1.45, .37, .50); candle(g, 2.78, -1.38, .36, .12); books(g, 1.95, -1.35, .36, 3); cushion(g, 2.35, -.88, 0, .56, C('#3d6f86'), CREAM); at(r, 'work', 2.35, -.88, 0, .13); rug(g, -.1, -2.95, 2.9, 1.7, C('#a0483a'), C('#3d6f86'), C('#f0d8a0')); pair(r, -.1, -2.85, a=C('#3d6f86'), b=C('#f0d8a0'), c=C('#a0483a')); tea(g, -.1, -2.87)
    # Jiddo's place, which moves with the sun; indoors it stays put, by the warm wall
    with g.at(-2.75, -2.65, 0, rz=.95): g.box((0, 0, .20), (.72, .62, .40), WOOD, .03, cell=.3); g.box((0, .02, .44), (.68, .58, .12), C('#c2482f'), .05, cell=.2); g.box((0, .30, .78), (.72, .10, .80), WOOD, .03, cell=.3); g.box((0, .22, .74), (.60, .08, .56), C('#e8b04a'), .04, cell=.2)
    g.colbox((-2.75, -2.65, .3), (.8, .7, .6)); at(r, 'jiddo', -2.68, -2.72, .95, .50); p = part(r, 'ball', .55, -1.55, .13); p.blob((0, 0, 0), .13, C('#c2482f'), 2, 0); [p.tube([(.131 * math.cos(t), .131 * math.sin(t) * k, .131 * math.sin(t) * (1 - k)) for t in np.linspace(0, TAU, 19)], .010, CREAM, 4, cap=False) for k in (0, 1)]; toyboat(g, .15, -1.85, .02, .8); lamp(g, -.1, -2.4, 2.2, 1.15); lamp(g, 2.4, -1.7, 2.3, .7)
    at(r, 'alone', 2.35, -.88, 0, .13); at(r, 'sami', .35, -2.05, 2.2); at(r, 'mimi', .75, -1.65, -.6); at(r, 'goat', 1.6, -3.35, -2.3); look(r, 'marks', 1.7, -.7, 1.1); look(r, 'ledger', 2.3, -2.05, .5); look(r, 'beds', -1.6, -2.1, .4); return r

@home
def tower():
    """The gate tower. Two people live in it and have never met: one has it by day and the other by night."""
    r = Room('tower', 5.0, 4.2, 3.4, wall=C('#a9a2a0'), dado=C('#4a5668'), band=C('#d8a45a'), dots=(C('#d8682c'), C('#e8dcc0')), door=(1.65, 1.05, 2.15, C('#6a4a34')), back=[Hole('win', -.15, 1.15, .95, 1.35)], floor=('plank', C('#9a7a5e'), C('#6f5648')), ceil=C('#6a5648')); g = r.s
    bed(g, -1.9, -1.35, .95, 2.05, 0, C('#5a6a86'), C('#d8682c'), C('#e8dcc0')); at(r, 'bed', -1.9, -1.4, 0, .42); hooks(g, .775, 1.90, 2, .42, ((C('#3f5478'), 1.0, .26), (C('#c8702c'), .75, .26))); g.lathe([(.10, 0), (.13, .02), (.12, .05), (.02, .10)], C('#3a4a6a'), 12, (.80, -.16, 1.96)) if False else None
    N = ['sun', 'house', 'cat', 'goat', 'man', 'boat', 'flower']; [scribble(g, -2.12 + .36 * (i % 3) , 2.22 - .40 * (i // 3) , .30, .32, N[i], i + 5) for i in range(5)]      # letters. One of them can't read
    table_(g, .62, -.95, .72, .50, .70); oil(g, .82, -.92, .70, .8); cup(g, .48, -1.05, .70); g.lathe([(.05, 0), (.10, .03), (.09, .16), (.05, .19), (.001, .19)], np.array([BRASS * .8, BRASS, BRASS, BRASS * .8, BRASS]), 10, (.60, -.80, .70)); stool_(g, .55, -1.55, .42, .19)
    for x, y, z, w, d, h, c, q in ((2.05, -1.55, 0, .62, .50, .46, PALEW, .1), (2.10, -1.52, .46, .48, .42, .36, C('#b58a5c'), -.2), (2.12, -2.15, 0, .46, .46, .40, C('#a87a4e'), .3)):
        with g.at(x, y, z, rz=q): g.box((0, 0, h / 2), (w, d, h), c, .03, cell=.3); g.tube([(-w / 2 - .005, 0, h / 2), (-w / 2, 0, h + .006), (w / 2, 0, h + .006), (w / 2 + .005, 0, h / 2)], .014, C('#e8d8b0'), 4); g.tube([(0, -d / 2 - .005, h / 2), (0, -d / 2, h + .006), (0, d / 2, h + .006)], .014, C('#e8d8b0'), 4)
    g.colbox((2.08, -1.7, .4), (.7, 1.2, .8)); g.tube([(2.22, -.5, 3.3), (2.22, -.5, 1.35)], .016, PALEW, 5); g.blob((2.22, -.5, 1.30), (.05, .05, .08), C('#d8682c'), 1, 0); g.lathe([(.16, 0), (.15, .03), (.10, .12), (.08, .2), (.03, .24)], BRASS, 14, (2.22, -.5, 3.05))
    rug(g, .05, -2.75, 2.4, 1.5, C('#4a5a7a'), C('#d8682c'), C('#ecdcb4')); pair(r, .05, -2.7, .86, a=C('#4a5a7a'), b=C('#d8682c'), c=C('#8a8a92')); tray(g, .05, -2.72, .30, .30); teapot(g, .03, -2.62, .312, .7); cup(g, -.12, -2.82, .314); cup(g, .20, -2.83, .314)
    lamp(g, .05, -2.3, 2.2, 1.0, H=3.4); lamp(g, -1.6, -1.3, 2.35, .7, H=3.4); at(r, 'alone', -.75, -.85, PI - .3); at(r, 'goat', 1.35, -3.2, -2.2); look(r, 'coats', .8, -.7, 1.3); look(r, 'notes', -1.2, -1.0, 1.7) ; look(r, 'parcels', 1.7, -1.9, .5); return r

@home
def sitti():
    """Home. The bed is up the ladder and the goat is under it, in theory."""
    r = Room('sitti', 6.8, 4.7, 3.3, wall=C('#f0d0a4'), dado=C('#d2725a'), band=C('#f6e6c0'), dots=(C('#2f7f9c'), C('#e8b04a')), door=(-.72, 1.10, 2.2, C('#2f7f9c')), back=[Hole('win', .85, 1.0, 1.25, 1.42)], outlook=1, floor=('plank', C('#c49668'), C('#9a6c48'))); g = r.s
    # up the ladder
    LZ = 1.50; g.box((-2.42, -1.02, LZ - .05), (1.94, 2.04, .10), PALEW, .02, cell=.35); [g.tube([(x, y, 0), (x, y, LZ + (.62 if y < -1.5 else 0))], .055, WOOD, 7) for x, y in ((-1.50, -1.98), (-3.32, -1.98), (-1.50, -.10))]; [g.tube([(-3.32, -1.98, LZ + z), (-2.15, -1.98, LZ + z)], .024, WOOD, 5) for z in (.34, .58)]; g.tube([(-2.15, -1.98, LZ), (-2.15, -1.98, LZ + .62)], .035, WOOD, 6)
    with g.at(-2.5, -1.0, LZ, rz=PI / 2): bed(g, 0, 0, .95, 1.62, 0, C('#2f7f9c'), C('#e8b04a'), C('#d2725a'), frame_=False, solid=False)
    ladder(g, -1.82, -2.02, 0, LZ + .12, .50, .44); at(r, 'ladder', -1.82, -2.75, PI); at(r, 'bed', -2.5, -1.0, PI / 2, LZ + .22); r.f.colbox((-3.3, -1.0, .8), (.2, 2.0, 1.6)); g.box((-2.95, -.22, LZ + .28), (.5, .06, .4), WOOD, .01, cell=9) if False else None; scribble(g, -2.9, 2.35, .34, .36, 'goat', 1); scribble(g, -2.45, 2.42, .34, .32, 'boat', 2); oil(g, -1.72, -.32, LZ, .5)
    # and under it
    for i in range(70): a = R(0, TAU); q = R(.05, .62) ** .8; x, y = -2.45 + q * 1.05 * math.cos(a), -1.05 + q * .8 * math.sin(a); g.tube([(x, y, .02 + R(0, .10)), (x + .16 * math.cos(a + 1.5 + R(-.6, .6)), y + .16 * math.sin(a + 1.5), .03 + R(0, .11))], .009, mix(C('#e3c069'), C('#b98a3f'), R()), 3)
    g.lathe([(.001, .05), (.40, .05), (.62, .10), (.70, .04), (.72, 0)], C('#d8b25a'), 18, (-2.45, -1.05, 0), wob=.05); at(r, 'goat', -2.45, -1.10, .5, .06); [g.add([(-1.95 + dx, -1.72 + dy, .012) for dx, dy in P], [tuple(range(len(P)))], CREAM, var=0) for P in ([(0, 0), (.28, .02), (.30, .16), (.22, .12), (.18, .20), (.10, .14), (.02, .21)],)]
    # presents
    for j, z in enumerate((1.12, 1.58, 2.04)): shelf(g, 2.44, z, 1.70, .25); [at(r, f'gift{j * 6 + i}', 1.72 + .285 * i, -.13, 0, z + .024) for i in range(6)]
    [at(r, f'gift{18 + i}', .42 + .285 * i, -.06, 0, 1.0) for i in range(4)]
    # one from everybody who comes to the tree. (She says the shelf isn't empty, it's early.)
    gp = lambda n, i, dx=0., dy=0.: part(r, 'g_' + n, (1.72 + .285 * (i % 6) if i < 18 else .42 + .285 * (i - 18)) + dx, (-.13 if i < 18 else -.06) + dy, ((1.12, 1.58, 2.04)[i // 6] + .024) if i < 18 else 1.0); BL = C('#2f6fae')
    teapot(gp('yunus', 0), 0, 0, 0, .78, BL, .4); cup(gp('safiya', 1), 0, 0, 0, C('#b5422e'), 1.9); loaf(gp('halima', 2), 0, 0, 0, .115, 1); q = gp('salim', 3); melon(q, 0, 0, 0, .098); q.tube([(0, 0, .18), (.02, 0, .215)], .010, C('#5a6a34'), 4)
    q = gp('khan', 4); q.tube([(-.115, 0, .055), (.115, 0, .055)], .055, C('#a8342f'), 12); [q.tube([(x - .012, 0, .055), (x + .012, 0, .055)], .058, c, 12) for x, c in ((-.085, SAFF), (-.03, C('#244f7c')), (.03, C('#244f7c')), (.085, SAFF))]; toyboat(gp('idris', 5), 0, 0, .01, .92, C('#e0a54e'), .15)
    q = gp('layla', 6)                                                         # a crooked one. She couldn't sell it, it was too nice
    with q.at(0, 0, 0, ry=.20): q.lathe([(.05, 0), (.075, .02), (.080, .045)], BRASS * .85, 10); q.lathe([(.075, .045), (.098, .11), (.088, .17), (.05, .20)], C('#ffcf7a'), 10, glow=1., var=0, blotch=0); q.lathe([(.058, .198), (.038, .235), (.004, .265)], BRASS, 10); q.tube([(.022 * math.cos(t), 0, .285 + .022 * math.sin(t)) for t in np.linspace(0, TAU, 11)], .005, BRASS, 4, cap=False)
    q = gp('siraj', 7); q.lathe([(.055, 0), (.068, .012), (.068, .13), (.048, .165), (.052, .18), (.04, .176), (.001, .172)], np.array([C('#9fb8c0')] * 4 + [WOOD, WOOD, WOOD]), 12); q.blob((.0, -.066, .085), .013, C('#ffe27a'), 1, 0)
    [wallplate(gp(n, 8, .1425), 0, .135, .135, C('#3d6f96'), half=k) for n, k in (('samira', -1), ('amina', 1))]                     # two presents, on different evenings, that turn out to be one
    q = gp('badr', 10); Q = lambda k, u=0., v=0.: [(u + k * math.cos(t), -.004, .118 + v + k * math.sin(t)) for t in np.linspace(0, TAU, 21)]; q.tube([(0, .006, .118), (0, .012, .118)], .086, BRASS * .78, 20); q.tube(Q(.088), .009, BRASS, 6, cap=False); q.tube(Q(.048, 0, .030), .005, mix(BRASS, WHITE, .3), 5, cap=False); q.tube([(-.070, -.010, .085), (.070, -.010, .151)], .007, mix(BRASS, WHITE, .3), 5); q.blob((0, -.012, .118), .012, SAFF, 1, 0); q.tube([(.018 * math.cos(t), 0, .226 + .018 * math.sin(t)) for t in np.linspace(0, TAU, 11)], .004, BRASS, 4, cap=False); q.box((0, .004, .012), (.13, .07, .024), WOOD, .005, cell=9)          # small enough to hold up by the ring
    q = gp('yasin', 11); [q.box((0, 0, .022 + .042 * i), (.19 - .02 * i, .15, .036), c, .006, cell=9) for i, c in enumerate((C('#3f6f52'), C('#a8583a')))]; q.lathe([(.03, 0), (.055, .012), (.060, .026), (.054, .024), (.001, .018)], np.array([C('#4f93a0'), C('#4f93a0'), CREAM, CREAM, C('#fbf6ea')]), 12, (0, 0, .084))
    q = gp('ghali', 12); q.lathe([(.034, .25), (.044, .225), (.040, .17), (.021, .11), (.017, .03), (.023, .02), (.024, 0)][::-1], np.array([C('#c9a24a')] * 7), 10); [q.tube([(.036 * math.cos(a), .036 * math.sin(a), z) for a in np.linspace(0, TAU, 11)], .007, C('#b5303a'), 4, cap=False) for z in (.19, .16)]; q.box((0, 0, .008), (.11, .09, .016), WOOD, .004, cell=9)
    q = gp('sabir', 13); q.lathe([(.035, 0), (.055, .025), (.082, .085), (.078, .12), (.048, .162), (.028, .176), (.028, .195), (.044, .206), (.022, .20)], C('#c67a55'), 14); [q.tube([(s_ * .028, 0, .185), (s_ * .062, 0, .182), (s_ * .068, 0, .145)], .008, C('#b06a48'), 5) for s_ in (-1, 1)]
    q = gp('zaman', 14); [q.lathe([(.001, z), (.058, z), (.058, z + .014), (.001, z + .014)], WOOD, 12) for z in (0, .216)]; q.lathe([(.040, .014), (.044, .05), (.007, .115), (.044, .18), (.040, .216)], np.array([C('#e8c87a'), C('#e8c87a'), C('#dfeaea'), C('#dfeaea'), C('#dfeaea')]), 12); [q.tube([(.052 * math.cos(a), .052 * math.sin(a), .01), (.052 * math.cos(a), .052 * math.sin(a), .22)], .005, WOOD, 4) for a in (.6, 2.7, 4.8)]
    q = gp('rima', 15); q.lathe([(.03, 0), (.062, .012), (.070, .07), (.052, .125), (.020, .155), (.018, .20), (.026, .206)], np.array([C('#5fa8c0'), C('#6fb8cc'), C('#8fd0dc'), C('#a8dce4'), C('#8fc8d4'), C('#a8dce4'), CREAM]), 12, glow=.0); q.lathe([(.016, .20), (.020, .232), (.001, .236)], C('#c79a5c'), 8)
    q = gp('dunya', 16, 0, -.01); F_ = lambda P, c=CREAM: q.add(P, [tuple(range(len(P))), tuple(range(len(P)))[::-1]], c, var=0)     # a bird, folded out of a shopping list
    F_([(-.10, 0, .10), (.02, -.022, .02), (.055, 0, .07)]); F_([(-.10, 0, .10), (.055, 0, .07), (.02, .022, .02)], CREAM * .92); F_([(-.01, 0, .07), (.035, 0, .065), (-.015, -.105, .165)], CREAM * .97); F_([(-.01, 0, .07), (.035, 0, .065), (-.015, .105, .165)], CREAM * .90); F_([(.045, -.008, .05), (.105, 0, .165), (.055, .008, .075)]); F_([(.105, 0, .165), (.145, 0, .145), (.098, 0, .148)], C('#d8803a')); q.tube([(.0, 0, .0), (.02, 0, .03)], .006, WOOD, 4)
    q = gp('daoud', 17); K_ = C('#6a6670'); q.tube([(.044 * math.cos(t), 0, .225 + .044 * math.sin(t)) for t in np.linspace(0, TAU, 15)], .011, K_, 6, cap=False); q.tube([(0, 0, .182), (0, 0, .015)], .012, K_, 7); [q.box((.026, 0, z), (.052, .014, .022), K_, .003, cell=9) for z in (.03, .07)]; q.blob((0, 0, .176), .018, K_, 1, 0)                              # the key to the gate. He hasn't needed it since
    q = gp('huda', 18); [(q.tube([(x, .0, .115), (x, .0, .045), (x, -.012, .026), (x, -.055, .022)], [.026, .024, .027, .022], C('#d8604a'), 8), q.tube([(x, 0, .098), (x, 0, .122)], .029, CREAM, 8)) for x in (-.036, .036)]
    q = gp('hanan', 19); q.tube([(0, 0, 0), (0, 0, .10)], .012, WOOD, 6); [q.tube([(0, 0, .095), (s_ * .035, 0, .125), (s_ * .048, 0, .19)], [.012, .011, .009], WOOD, 6) for s_ in (-1, 1)]; q.tube([(-.048, 0, .185), (-.02, -.035, .125), (.02, -.035, .125), (.048, 0, .185)], .005, C('#b5422e'), 4); q.blob((0, -.036, .124), (.022, .012, .012), C('#7a4a34'), 1, 0); q.lathe([(.001, 0), (.045, 0), (.04, .02), (.001, .022)], WOOD, 10)       # you'll never find it
    q = gp('chess', 20); q.lathe([(.046, 0), (.050, .018), (.028, .05), (.020, .10), (.030, .118), (.018, .124), (.030, .15), (.034, .165), (.012, .19), (.001, .20)], C('#f3e8cc'), 12)
    q = gp('tower', 21, -.01, -.03); scribble(q, 0, .15, .22, .26, 'cat', 1)
    q = part(r, 'g_noor', .30, -.36); pot(q, 0, 0, 0, .15, C('#c67a55'))                                                                      # she planted it while you were asleep
    for a, h, b in ((.3, .52, .10), (2.2, .40, .12), (4.1, .46, .11), (5.4, .33, .10)): x, y = b * math.cos(a), b * math.sin(a); q.tube([(0, 0, .22), (x * .5, y * .5, .22 + h * .55), (x, y, .22 + h)], [.010, .008, .006], C('#4f8a4a'), 5); [q.blob((x + .040 * math.cos(t), y + .040 * math.sin(t), .225 + h), (.034, .034, .015), C('#f6f0e2'), 1, 0) for t in np.arange(5) * TAU / 5]; q.blob((x, y, .235 + h), .020, C('#e8a83c'), 1, 0)
    tuft(q, 0, 0, .22, .24, C('#4d8a5a'), 12, None)
    # and one that wouldn't go on a shelf
    chair(part(r, 'g_palace', 2.62, -3.55, 0, -.9))
    diwan(g, 3.34, -2.35, 1.9, .70, -PI / 2, a=C('#d2725a'), b=C('#f6e6c0'), c=C('#2f7f9c'), n=3); at(r, 'granny', 2.98, -2.05, -PI / 2 + .25, .36); rug(g, .35, -2.75, 3.0, 1.8, C('#2f7f9c'), C('#d2725a'), C('#f6e2ac')); pair(r, .35, -2.7, .95, a=C('#d2725a'), b=C('#f6e6c0'), c=C('#2f7f9c')); tea(g, .35, -2.72); loaf(g, .48, -2.60, .315, .10)
    curtain_(g, .06, -.10, 1.0, 2.6, .36, C('#f6e6c0'), C('#d2725a'), tie=-1); curtain_(g, 1.60, -.10, 1.0, 2.6, .20, C('#f6e6c0'), C('#d2725a')) if False else None; brazier(g, 2.35, -.75, .24, .34); teapot(g, 2.35, -.75, .35, 1.0, COPPER)
    # the map, with the bite in it
    with g.at(3.4, -2.35, 0, rz=-PI / 2): P = [(-.62, -.40), (.62, -.40), (.62, .08), (.50, .06), (.47, .17), (.36, .16), (.34, .28), (.24, .28), (.20, .40), (-.62, .40)]; fan(g, [(a, 1.78 + b) for a, b in P], -.03, C('#e6d0a0')); g.tube([(-.4, -.036, 1.6), (-.2, -.036, 1.78), (.05, -.036, 1.70), (.2, -.036, 1.85)], .006, MADDER, 3); [fan(g, [(x + q * math.cos(a), z + q * .7 * math.sin(a)) for a in np.arange(9) * TAU / 9], -.036, C('#8fb08a')) for x, z, q in ((-.36, 1.95, .13), (.1, 1.55, .10), (-.05, 1.92, .07))]
    lamp(g, .35, -2.3, 2.25, 1.15, H=3.3); lamp(g, 2.6, -1.6, 2.45, .7, H=3.3); [bunch(g, -.95 + .3 * i, -1.6, 3.2, ('herb', 'garlic', 'herb')[i]) for i in range(3)]; at(r, 'alone', 1.6, -1.35, PI - .3); at(r, 'wake', -1.3, -2.55, .4); look(r, 'map', 2.7, -2.9, 1.2); look(r, 'shelf', 2.3, -.95, 1.5); look(r, 'window', .85, -.75, 1.2); return r

# ================================================================ the two big ones
@home
def mosque():
    """Quiet, cool and red underfoot. Nothing funny happens in here."""
    r = Room('mosque', 11.0, 7.4, 5.2, wall=C('#eee2c8'), dado=C('#2f6f9a'), band=C('#e3b858'), dots=(C('#1f4f7f'), C('#f4ead0')), dz=1.25, skirt=C('#234a6e'), door=None, back=[Hole('win', -3.45, 2.35, 1.15, 1.75), Hole('win', 3.45, 2.35, 1.15, 1.75), Hole('niche', 0, 0, 1.9, 3.35, d=.62, rim=C('#2f6f9a'), tile=C('#e3b858'), col=C('#2a5f8f'))], left=[Hole('door', -4.6, 0, 1.35, 2.7, col=C('#fff2d8'))], floor=('tile', C('#d8c4a0'), C('#a88f6a')), ceil=C('#8a6248')); g = r.s
    # the niche that tells you which way
    for k, (w, h, c) in enumerate(((1.55, 2.95, C('#f0e2c0')), (1.40, 2.78, C('#1f5580')), (1.05, 2.40, C('#3f8f9c')), (.62, 1.95, C('#e8c878')))): fan(g, keel(w, h, 12, 0, .04), .60 - .012 * k, c)
    for a in range(5):
        for b in range(9): x, z = -.52 + .26 * a, .30 + .26 * b; abs(x) < .60 and z < 2.35 - abs(x) and fan(g, [(x + .075 * (1 if i % 2 else .45) * math.cos(i * PI / 8), z + .075 * (1 if i % 2 else .45) * math.sin(i * PI / 8)) for i in range(16)], .545, C('#f4ead0') if (a + b) % 2 else C('#e3b858'))
    g.tube([(0, .30, 3.2), (0, .30, 2.45)], .010, BRASS, 4); g.lathe([(.04, 0), (.10, .04), (.12, .12), (.08, .19), (.12, .27), (.115, .27)], np.array([BRASS, C('#bfe0dc'), C('#e8f4e8'), C('#bfe0dc'), C('#e8f4e8'), C('#e8f4e8')]), 12, (0, .30, 2.16)); g.lamp(0, .05, 2.3, 1.0)
    [fan(g, [(x + .30 * (1 if i % 2 else .62) * math.cos(i * PI / 8 + PI / 16), 3.0 + .30 * (1 if i % 2 else .62) * math.sin(i * PI / 8 + PI / 16)) for i in range(16)], -.010, C('#2f6f9a')) for x in (-1.75, 1.75)]; [fan(g, [(x + .17 * (1 if i % 2 else .62) * math.cos(i * PI / 8), 3.0 + .17 * (1 if i % 2 else .62) * math.sin(i * PI / 8)) for i in range(16)], -.016, C('#e3b858')) for x in (-1.75, 1.75)]
    # rows, so that nobody has to wonder where to stand
    n = 0
    for j in range(7):
        y0 = -1.35 - j * 1.02
        for i in range(12):
            x = -4.95 + .90 * i; a, b = (C('#a8332f'), C('#8a2630')) if (i + j) % 2 else (C('#9a2c30'), C('#b03a34')); g.add([(x - .445, y0 - 1.0, .010), (x + .445, y0 - 1.0, .010), (x + .445, y0, .010), (x - .445, y0, .010)], [(0, 1, 2, 3)], a, var=.03); P = [(-.33, -.94), (.33, -.94), (.33, -.40), (.20, -.22), (0, -.08), (-.20, -.22), (-.33, -.40)]; g.add([(x + p, y0 + q, .014) for p, q in P], [tuple(range(7))], C('#e0bc74'), var=.02); g.add([(x + p * .84, y0 - .04 + q * .90, .018) for p, q in P], [tuple(range(7))], b, var=.02)
    for x in (-3.0, 3.0): column(g, x, -1.95, 5.2, .24, C('#f0e6d0'), C('#e3b858'))
    for a, b in ((-5.5, -3.0), (-3.0, 3.0), (3.0, 5.5)):                       # and an arch from each to the next
        N_ = 14; w = b - a; q = lambda t: 4.55 + (.52 if w > 4 else .42) * (1 - abs(2 * t - 1) ** 2.4) ** .8 - .12; [g.add([(a + w * i / N_, y_, q(i / N_)), (a + w * (i + 1) / N_, y_, q((i + 1) / N_)), (a + w * (i + 1) / N_, y_, 5.2), (a + w * i / N_, y_, 5.2)], [(0, 1, 2, 3) if y_ < -1.95 else (3, 2, 1, 0)], [C('#f0e6d0'), C('#c9705a')][i % 2], var=.01) for i in range(N_) for y_ in (-2.12, -1.78)]; g.add([(a + w * i / N_, y_, q(i / N_)) for i in range(N_ + 1) for y_ in (-2.12, -1.78)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N_)], C('#e8d8b8'), var=0)
    # the steps he stands on
    for i in range(5): g.box((2.0 + .0, -.35 - .30 * (4 - i) * 1.0 + .0, .13 * (i + 1)), (.80, .32, .26 * (i + 1)), mix(WOOD, PALEW, .25), .015, cell=.35)
    [g.tube([(1.6 + .8 * s, -1.62, .55), (1.6 + .8 * s, -.30, 1.75)], .03, WOOD, 6) for s in (0, 1)]; [g.tube([(1.6 + .8 * s, -1.62 + 1.32 * t, .1 + 1.1 * t), (1.6 + .8 * s, -1.62 + 1.32 * t, .55 + 1.2 * t)], .02, WOOD, 5) for s in (0, 1) for t in (0, .33, .66, 1)]; g.colbox((2.0, -.95, .5), (.85, 1.5, 1.0)); at(r, 'minbar', 2.0, -.42, 0, 1.30)
    # one ring of lamps, low enough to light by hand
    Z = 2.95; Y = -4.1; R1 = 1.75; g.tube([(R1 * math.cos(t), Y + R1 * .82 * math.sin(t), Z) for t in np.linspace(0, TAU, 41)], .035, BRASS, 6, cap=False); g.tube([(R1 * .55 * math.cos(t), Y + R1 * .45 * math.sin(t), Z + .32) for t in np.linspace(0, TAU, 29)], .026, BRASS, 6, cap=False); [g.tube([(R1 * math.cos(t), Y + R1 * .82 * math.sin(t), Z), (R1 * .55 * math.cos(t), Y + R1 * .45 * math.sin(t), Z + .32), (0, Y, 5.1)], .010, BRASS, 4) for t in np.arange(6) * TAU / 6]
    for i in range(14): t = i * TAU / 14; x, y = R1 * math.cos(t), Y + R1 * .82 * math.sin(t); g.lathe([(.02, 0), (.055, .03), (.065, .10), (.045, .14), (.062, .18), (.001, .16)], C('#fff0c4'), 8, (x, y, Z - .20), glow=1., var=0, blotch=0); i % 2 == 0 and g.lamp(x, y, Z - .1, .55)
    g.box((-2.05, -.28, .55), (1.0, .36, 1.10), WOOD, .02, cell=.35); [g.box((-2.05, -.30, z), (.94, .36, .03), PALEW, .005, cell=.4) for z in (.40, .80, 1.10)]; row(g, -2.48, -1.70, -.36, .42, .28); row(g, -2.48, -1.95, -.36, .82, .22); g.colbox((-2.05, -.28, .55), (1.0, .4, 1.1)); [g.lathe([(.07, 0), (.08, .02), (.03, .05), (.025, .10), (.06, .14)], BRASS, 10, (-1.65, -.30, 1.115)) for _ in (0,)]
    with r.s.at(-5.5, -5.8, 0, rz=PI / 2): curtain_(g, 1.05, -.10, .06, 2.62, .95, C('#2f7a5a'), C('#e3b858'), tie=-1)
    with r.s.at(-5.5, -5.8, 0, rz=PI / 2): street(g, 1.2, 0)
    [at(r, f'row{j * 8 + i}', -3.15 + .90 * i, -2.05 - 1.02 * j, PI, .02) for j in range(3) for i in range(8)]; at(r, 'imam', 0, -1.15, PI, .02); at(r, 'door', -5.2, -4.6, PI / 2); at(r, 'goat', -4.4, -6.6, .6); at(r, 'guest', -2.25, -6.1, PI, .02); at(r, 'alone', 0, -1.15, PI, .02); look(r, 'niche', 0, -1.6, 1.4); r.more = dict(side=[-5.5, 4.6, 1.35, 2.7], cam=[3.9, 2.35, 1.75, 50]); return r

def chair(g=None):
    """One of four hundred and six."""
    g = g or Geo('chair'); w = C('#b87a3c'); d = C('#8a5228'); c = C('#b5303a')
    for s in (-1, 1):                                                          # two crossed curves a side, like a pair of brackets that have made up
        for k in (-1, 1): g.tube([(s * .19, k * .20, 0), (s * .19, k * .17, .10), (s * .19, 0, .24), (s * .19, -k * .17, .36), (s * .19, -k * .20, .44)], .019, d, 5)
        g.tube([(s * .20, .19, .44), (s * .20, .23, .66), (s * .19, .26, .90)], [.021, .020, .017], d, 5); g.blob((s * .19, .262, .925), .026, GOLD, 1, 0)
    g.box((0, 0, .43), (.44, .42, .04), w, .01, cell=9); g.box((0, -.01, .475), (.39, .37, .06), c, .024, cell=.2); fan_ = [(-.17, .56), (.17, .56), (.18, .80), (.09, .87), (0, .91), (-.09, .87), (-.18, .80)]; g.add([(a, .225 + (b - .5) * .09 - .012, b) for a, b in fan_], [tuple(range(7))], w, var=0); g.add([(a, .225 + (b - .5) * .09 + .012, b) for a, b in fan_], [tuple(range(7))[::-1]], w * .8, var=0); star_ = [(.075 * (1 if i % 2 else .45) * math.cos(i * PI / 8), .715 + .075 * (1 if i % 2 else .45) * math.sin(i * PI / 8)) for i in range(16)]; g.add([(a, .225 + (b - .5) * .09 - .016, b) for a, b in star_], [tuple(range(16))], GOLD, var=0); return g

@home
def palace():
    """A table for thirty, one plate, and four hundred and six chairs. He takes turns."""
    W = 17.0; D = 8.0; H = 6.4; lap, ivory = C('#2a5a9a'), C('#f0e4ca')
    r = Room('palace', W, D, H, wall=ivory, dado=lap, band=C('#e6b84a'), dots=(C('#b5303a'), C('#2a5a9a')), dz=1.35, skirt=C('#1f3a66'), door=(-6.35, 1.9, 3.5, C('#2f6f8a')), back=[Hole('win', x, 2.35, 1.35, 2.6, tile=C('#e6b84a'), rim=lap) for x in (-3.55, -1.15, 1.25, 3.65, 6.05)], floor=('tile', C('#e8dcc4'), C('#2f6a9a')), ceil=C('#2f4a8a'), wood=C('#8a5a3a'), outlook=2); g = r.s
    for x in (-4.85, -2.35, .05, 2.45, 4.85, 7.25): column(g, x, -.42, H - .02, .20, C('#f4ead4'), C('#e6b84a'))
    for i in range(170): x, y, q = R(-W / 2, W / 2), -R(.1, D + 3), R(.02, .045); g.add([(x + q * (1 if k % 2 else .4) * math.cos(k * PI / 4), y + q * (1 if k % 2 else .4) * math.sin(k * PI / 4), H - .19) for k in range(8)][::-1], [tuple(range(8))], C('#f0cf74'), glow=.35, var=0, blotch=0)
    # the fourth wall. You only ever see it over his shoulder; from where you sit it isn't there
    w = Geo('w_palace'); w.pivot = (0, 0, 0); w.loose = 1
    with w.at(0, -(D + 2.9), 0, rz=math.pi): plaster(w, -W / 2, W / 2, H, (), [C('#1f3a66'), lap, C('#e6b84a'), ivory], [0, .11, 1.35, 1.48], .46); frieze(w, -W / 2, W / 2, 1.415, C('#b5303a'), C('#2a5a9a')); w.box((0, -.05, H - .10), (W, .10, .20), mix(C('#8a5a3a'), DARKW, .3), .02, cell=.5)
    # great lamps like upside-down cakes
    for X in (-3.6, 1.2, 6.0):
        for k, (q, z) in enumerate(((1.05, 3.55), (.72, 3.90), (.40, 4.20))): g.tube([(X + q * math.cos(t), -4.4 + q * .85 * math.sin(t), z) for t in np.linspace(0, TAU, 33)], .034, BRASS, 6, cap=False); m = [12, 8, 5][k]; [g.lathe([(.02, 0), (.055, .03), (.068, .11), (.045, .15), (.060, .19), (.001, .17)], [C('#fff0c4'), C('#ffd9a0'), C('#ffe6b4')][k], 7, (X + q * math.cos(t), -4.4 + q * .85 * math.sin(t), z - .20), glow=1., var=0, blotch=0) for t in np.arange(m) * TAU / m]
        [g.tube([(X + 1.05 * math.cos(t), -4.4 + .89 * math.sin(t), 3.55), (X + .72 * math.cos(t), -4.4 + .61 * math.sin(t), 3.90), (X + .40 * math.cos(t), -4.4 + .34 * math.sin(t), 4.20), (X, -4.4, H)], .010, BRASS, 4) for t in np.arange(6) * TAU / 6]; g.lamp(X - .7, -4.4, 3.3, 1.7); g.lamp(X + .7, -4.4, 3.3, 1.7); g.lamp(X, -3.6, 3.7, 1.0)
    # the table. It is laid every evening, all the way down
    T0, T1, TY = -4.3, 5.7, -4.55; g.box(((T0 + T1) / 2, TY, .70), (T1 - T0, 1.05, .08), mix(WOOD, C('#a8683a'), .4), .02, cell=.4); [g.box((x, TY, .34), (.20, .74, .66), WOOD, .04, cell=.4) for x in np.linspace(T0 + .4, T1 - .4, 6)]; g.colbox(((T0 + T1) / 2, TY, .4), (T1 - T0, 1.0, .8))
    g.grid(lambda u, v: [T0 - .02 + (T1 - T0 + .04) * u, TY + (v - .5) * 1.12, .755 - .20 * smooth(.42, .5, abs(v - .5))], 60, 12, lambda u, v: C('#e6b84a') if abs(v - .5) > .47 else lap if abs(v - .5) < .11 else ivory, both=True, var=0)
    K = [C('#4f93a0'), C('#c8873a'), C('#b5523e'), C('#3d5f96')]
    for i in range(14):
        x = T0 + .42 + (T1 - T0 - .9) * i / 13
        for s in (-1, 1): plate(g, x, TY + s * .33, .765, .13, K[(i + (s > 0)) % 4]); g.lathe([(.03, 0), (.034, .008), (.008, .02), (.010, .07), (.036, .10), (.040, .15), (.034, .15), (.001, .09)], GOLD, 8, (x + .19, TY + s * .30, .765))
        if i % 3 == 1: g.lathe([(.05, 0), (.07, .015), (.02, .05), (.02, .18), (.05, .20), (.001, .21)], GOLD, 10, (x, TY, .77)); g.lathe([(.001, 0), (.014, .02), (.010, .05), (.001, .09)], C('#ffe2a0'), 6, (x, TY, .98), glow=1., var=0, blotch=0)
        elif i % 3 == 0: g.lathe([(.05, 0), (.06, .02), (.03, .06), (.20, .12), (.21, .135)], GOLD, 14, (x, TY, .765)); pyramid(g, x, TY, .885, .20, [C('#e8842c'), C('#9ab04a'), C('#7a3f5a'), C('#c23a2c'), C('#e8c040')][i // 3 % 5], 3, .055)
    # his end. The only plate with anything on it
    with g.at(6.55, TY, 0, rz=-PI / 2): g.box((0, 0, .24), (1.05, .86, .48), C('#b5303a'), .06, cell=.3); g.box((0, .02, .54), (.98, .80, .16), C('#e6b84a'), .07, cell=.2); g.box((0, .42, 1.0), (1.10, .14, 1.30), C('#b5303a'), .06, cell=.3); g.box((0, .345, 1.0), (.86, .04, 1.04), lap, .03, cell=.3); [g.blob((s * .52, .42, 1.72), .085, GOLD, 2, 0) for s in (-1, 1)]; [g.box((s * .55, -.02, .66), (.14, .78, .16), GOLD, .05, cell=.3) for s in (-1, 1)]
    g.colbox((6.75, TY, .5), (.8, 1.1, 1.0)); at(r, 'throne', 6.45, TY, -PI / 2, .60); plate(g, 5.45, TY, .77, .16, C('#b5303a'), C('#e8c878'), 8, .024)
    # the way to it
    [g.add([(-7.2 + 14.4 * i / 40, y0, .012), (-7.2 + 14.4 * (i + 1) / 40, y0, .012), (-7.2 + 14.4 * (i + 1) / 40, y1, .012), (-7.2 + 14.4 * i / 40, y1, .012)], [(0, 1, 2, 3)], c, var=.02) for i in range(40) for y0, y1, c in ((-6.75, -5.75, C('#a8303a')), (-6.90, -6.75, C('#e6b84a')), (-5.75, -5.60, C('#e6b84a')))]
    with g.at(-7.55, -4.6, 0): star(g, 0, 0, 0, .62, .46, .30)
    g.colbox((-7.55, -4.6, .3), (1.0, 1.0, .6)); at(r, 'jet', -7.55, -4.6, 0, .40); stand = (-6.0, -2.6); g.tube([(-5.0, -1.25, 0), (-5.0, -1.25, 1.02)], .035, WOOD, 6); g.box((-5.0, -1.30, 1.06), (.56, .42, .04), WOOD, .01, cell=9); openbook(g, -5.0, -1.31, 1.08, .46); g.colbox((-5.0, -1.28, .5), (.5, .4, 1.0)); at(r, 'book', -5.0, -1.95, PI)
    r.extra = [chair(), w]; at(r, 'alone', 5.0, -5.35, 1.2); at(r, 'guest', 4.6, TY - .98, PI, .50); at(r, 'latif', 6.9, -3.2, -.8); at(r, 'goat', 3.4, -6.4, -1.8); look(r, 'chairs', 0, -2.6, 1.); look(r, 'table', -1.5, -5.3, .8); look(r, 'visitors', -5.0, -1.8, 1.); look(r, 'throne', 5.6, -5.5, .8); at(r, 'aisle', -5.6, -6.2, PI / 2); r.more = dict(table=[T0, T1, TY], cam=[3.9, 2.9, 1.65, 50], front=1); return r

if __name__ == '__main__':
    import sys
    for n in [a for a in sys.argv[1:] if not a.startswith('-')] or list(HOMES): bpy.ops.wm.read_factory_settings(use_empty=True); seed(sum(map(ord, n))); finish([HOMES[n]()], '-fast' in sys.argv)
