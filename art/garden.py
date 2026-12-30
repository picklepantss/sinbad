"""The garden on the far side of a door in the desert. Somebody drew it, and only what's in shadow was ever painted.

Everything here is a thing for the lamp to walk round: it has a side the light can see, and a side it can't. Each one stands at its
own (0, 0, 0); garden.js knows where they go, and what shape their shadows are."""
from kit import *
from hill import cypress
OLD, MOSS, ROSE_, BLUE_ = mix(LIME, C('#d9b88c'), .5), C('#5f8a56'), C('#d2566a'), C('#2d6f86')

def one(n): g = Geo(n); OUT.append(g); return g
OUT = []

def door():                                                                  # the same one, seen from indoors
    g = one('door'); w, h = 1.22, 2.4
    prof = [(-1.55, -.3), (1.42, -.3), (1.46, 1.3), (1.40, 2.15), (1.52, 2.75), (1.36, 3.15), (1.02, 3.22), (.86, 3.48), (.40, 3.56), (.15, 3.42), (-.34, 3.58), (-.62, 3.40), (-.98, 3.44), (-1.24, 3.02), (-1.50, 2.92), (-1.44, 1.9), (-1.58, 1.0)]
    g.prism(prof, -.27, .27, OLD, mix(OLD, C('#b98f66'), .4), solid=True)
    for px, pz, k in ((-1.15, 2.55, 0), (1.12, .62, 1), (-1.22, .55, 2), (1.18, 2.05, 3)):
        for fy in (-1, 1): [g.box((px * (1 if fy < 0 else -1) + (i - .5) * .27 + .07 * (j % 2), fy * .272, pz + j * .12), (.24, .03, .095), mix(C('#c58a5e'), C('#a86f4c'), R()), .012, cell=9) for i in range(2) for j in range(2 + k % 2)]
    from kit import _olddoor
    _olddoor(g, 0, w, h, -.285, BLUE_, 0)
    with g.at(0, 0, 0, rz=math.pi): _olddoor(g, 0, w, h, -.285, mix(BLUE_, C('#8c6a4c'), .4), 0)
    g.mark('front', 0, -1.15, 0); g.mark('back', 0, 1.15, 0, math.pi)

def gnomon():                                                                # the hand of a very large clock
    g = one('gnomon'); c = mix(LIME, C('#e0b49a'), .35); g.lathe([(1.12, 0), (1.12, .16), (.92, .18), (.92, .34), (.70, .37), (.70, .52)], mix(c, WHITE, .2), 8, a0=math.pi / 8); g.colbox((0, 0, .3), (1.5, 1.5, .8))
    V = [(s * .46, t * .46, .5) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(s * .25, t * .25, 3.05) for s, t in ((-1, -1), (1, -1), (1, 1), (-1, 1))] + [(0, 0, 3.45)]
    F = [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 8), (5, 6, 8), (6, 7, 8), (7, 4, 8)]
    for f in F: P = [np.array(V[i]) for i in f]; g.add(P, [tuple(range(len(f)))], mix(C('#d98f72'), C('#c46d62'), R(0, .5)), var=.04)
    for z, r in ((.62, .455), (1.75, .365), (2.92, .275)): g.box((0, 0, z), (r * 2, r * 2, .07), GOLD, .015)
    g.blob((0, 0, 3.60), .17, GOLD, 2, .02); g.colbox((0, 0, 1.8), (.8, .8, 3.0))

def bower():                                                                 # it's always evening under there
    g = one('bower'); r = 1.75; w = mix(WHITE, C('#9cc0a8'), .35); n = 8
    for i in range(n):
        a = TAU * (i + .5) / n; p = np.array([r * math.cos(a), r * math.sin(a)])
        if not (abs(math.sin(a)) > .9): pass
        g.tube([(p[0], p[1], 0), (p[0], p[1], 2.05)], .055, w, 6); g.tube([(p[0] * (math.cos(t)), p[1] * math.cos(t), 2.05 + 1.15 * math.sin(t)) for t in np.linspace(0, math.pi / 2, 7)], .045, w, 6)
    for z, q in ((2.05, r), (2.72, r * .80)): g.tube([(q * math.cos(a), q * math.sin(a), z) for a in np.linspace(0, TAU, 25)], .04, w, 5, cap=False)
    g.blob((0, 0, 3.28), .13, GOLD, 2, 0)
    for i in range(150):
        a = R(0, TAU); t = R(.0, 1.45) if R() < .72 else 0; z = 2.05 + 1.2 * math.sin(t) if t else R(.9, 2.1); q = r * math.cos(t) * 1.02 if t else r * 1.0
        if not t and not any(abs(math.remainder(a - TAU * (k + .5) / n, TAU)) < .20 for k in range(n)): continue
        c = np.array([q * math.cos(a), q * math.sin(a), z]); leaves(g, c, (.15, .15, .13), mix(MOSS, LEAF, R()), 5, .20, sway=.25)
        if R() < .34: d = c / np.linalg.norm(c * [1, 1, .4] + 1e-6); g.blob(c + d * .12, R(.07, .12), pick([ROSE_, C('#f0a7a4'), C('#f7e3c8')]), 1, .25, sway=.25)

def tree():                                                                  # a fig, older than the drawing
    g = one('tree'); bark = mix(WOOD, C('#6a5560'), .45)
    g.tube([(0, 0, -.2), (.1, .05, .8), (-.05, .1, 1.7), (.1, 0, 2.6)], [.95, .62, .52, .60], bark, 12)
    for a in np.arange(7) * TAU / 7 + .3: g.tube([(0, 0, .75), (.75 * math.cos(a), .75 * math.sin(a), .28), (1.7 * math.cos(a + .2), 1.7 * math.sin(a + .2), -.08)], [.30, .20, .05], bark, 7)
    TIPS = []
    for i, a in enumerate(np.arange(8) * TAU / 8 + .1):
        l = R(3.0, 4.3); z = R(3.6, 4.5); g.tube([(0, 0, 2.3), (l * .4 * math.cos(a), l * .4 * math.sin(a), z - .6), (l * math.cos(a + .2), l * math.sin(a + .2), z)], [.34, .20, .07], bark, 7); TIPS.append((l * math.cos(a + .2), l * math.sin(a + .2), z))
    for x, y, z in TIPS: leaves(g, (x, y, z + .2), (1.65, 1.65, 1.05), C('#4f8a5c'), 90, .42, sway=.22)
    leaves(g, (0, 0, 5.1), (2.6, 2.6, 1.3), C('#4f8a5c'), 170, .45, sway=.22); g.colbox((0, 0, 1.4), (1.3, 1.3, 3.2))
    for i in range(26): a = R(0, TAU); q = R(1.2, 4.6); g.blob((q * math.cos(a), q * math.sin(a), R(3.1, 3.7)), .10, C('#7a4468'), 1, .1, sway=.2)

def wall():                                                                  # four metres of it. There are more
    g = one('wall'); c = mix(LIME, C('#e8c9a8'), .3); g.box((0, 0, 2.35), (4.02, .6, 4.9), c, .03, cell=1.3); g.box((0, 0, 4.84), (4.02, .78, .16), mix(c, WHITE, .3), .03, cell=1.4)
    for x in (-1.5, -.5, .5, 1.5): g.prism([(-.36 + x, 4.9), (.36 + x, 4.9), (.36 + x, 5.25), (.20 + x, 5.25), (.20 + x, 5.55), (x, 5.85), (-.20 + x, 5.55), (-.20 + x, 5.25), (-.36 + x, 5.25)], -.16, .16, mix(c, WHITE, .15), mix(c, SAND, .3))
    g.box((0, 0, .20), (4.02, .74, .5), mix(c, C('#c58a6e'), .35), .02, cell=1.4); g.colbox((0, 0, 2.6), (4.02, .7, 5.6))

def urn():
    g = one('urn'); c = C('#c9775a'); g.lathe([(.22, 0), (.26, .05), (.18, .10), (.34, .34), (.42, .62), (.36, .86), (.30, .92), (.40, 1.0), (.36, 1.0), (.26, .90)], np.array([c] * 5 + [mix(c, WHITE, .2)] * 3 + [mix(c, DARKW, .5)] * 2), 14); g.colbox((0, 0, .5), (.7, .7, 1.1)); tuft(g, 0, 0, .92, .62, C('#5d9a5c'), 20, C('#f0b04a'), .3)

def cyp():
    g = one('cypress'); seed(11); cypress(g, 0, 0, 0, 5.4, .74); g.colbox((0, 0, 1.6), (.7, .7, 3.4))

def toy():                                                                   # made by somebody for somebody. It's about as long as a loaf
    g = one('toy'); w = C('#b8603e'); n = 10
    f = lambda u, v: np.array([(u - .5) * .58, .085 * math.sin(v * math.pi - math.pi / 2) * max(0., 1 - abs(2 * u - 1) ** 2.6) ** .6, .10 - .10 * math.cos(v * math.pi - math.pi / 2) * (1 - .5 * abs(2 * u - 1) ** 3) + .09 * abs(2 * u - 1) ** 2.6])
    g.grid(lambda u, v: f(u, v), n, 8, w, both=True); g.grid(lambda u, v: [(u - .5) * .52, (v - .5) * .15 * max(.05, 1 - abs(2 * u - 1) ** 2.4), .085 + .07 * abs(2 * u - 1) ** 2.6], 8, 3, PALEW, both=True)
    g.tube([(.02, 0, .08), (.02, 0, .56)], .010, DARKW, 5); g.tube([(-.20, 0, .27), (.20, 0, .52)], .008, DARKW, 5)
    g.grid(lambda u, v: [(-.19 + .38 * u) * (1 - .25 * v) + .03, .055 * math.sin(math.pi * u) * math.sin(math.pi * min(1, v + .1)), .275 + .235 * u - v * (.13 + .13 * u)], 8, 6, WHITE, both=True); g.add([(.02, 0, .56), (.13, .01, .60), (.02, 0, .63)], [(0, 1, 2), (2, 1, 0)], MADDER)

def lamp():                                                                  # the sixth. It hangs between his horns
    g = one('lamp'); lantern(g, 0, 0, 0, 1.15, GOLD, 0); g.tube([(-.10, 0, .40), (0, 0, .47), (.10, 0, .40)], .012, DARKW, 5)

def stand():
    g = one('stand'); c = mix(DARKW, C('#4c4a55'), .5); [g.tube([(.34 * math.cos(a), .34 * math.sin(a), 0), (.05 * math.cos(a), .05 * math.sin(a), .55), (0, 0, 1.0)], .020, c, 5) for a in np.arange(3) * TAU / 3 + .5]; g.lathe([(.02, .98), (.16, 1.0), (.17, 1.03), (.02, 1.03)], c, 12)

def bench():
    g = one('bench'); c = mix(LIME, C('#cfae92'), .3); g.box((0, 0, .42), (1.8, .5, .10), c, .03); [g.box((s * .66, 0, .20), (.22, .42, .40), mix(c, SAND, .3), .03) for s in (-1, 1)]; g.colbox((0, 0, .24), (1.8, .5, .47))

if __name__ == '__main__':
    reset(); t0 = time.time()
    for i, f in enumerate((door, gnomon, bower, tree, wall, urn, cyp, toy, lamp, stand, bench)): seed(31 + i); f()
    M = {}; obs = [to_object(g, g.lamps if g.name == 'lamp' else 0.) for g in OUT]
    [M.update(g.pts) for g in OUT if g.pts]
    if '-look' in sys.argv:
        X = dict(door=-14, gnomon=-10, bower=-6, tree=1.5, wall=9, urn=12.4, cypress=14, toy=-3, lamp=-2.2, stand=-3.6, bench=-3.0)
        for o in obs: o.location = (X[o.name], -6 if o.name in ('toy', 'lamp', 'stand', 'bench') else 0, .55 if o.name in ('toy', 'lamp') else 0)
        look(shots() + 'garden.jpg', (0, -30, 7), (0, 0, 2.2), 38, (1700, 720), samples=16); look(shots() + 'garden2.jpg', (-2.8, -9.4, 1.7), (-2.8, -6, .7), 30, (1100, 700), samples=16)
    else: export('garden', obs + [collider(g) for g in OUT if len(g.cV)], M); print('  done', round(time.time() - t0, 1), 's')
