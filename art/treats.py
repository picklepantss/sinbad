"""Things a goat will eat. Each is one small object, a little larger than life, standing on its own foot at z = 0."""
from kit import *

def treats():
    out = []
    def ob(n): o = Geo(n); out.append(o); return o
    def leafy(o, p, d, l, w, c, sw=.1): d = np.array(d, float); d /= np.linalg.norm(d); s = np.cross(d, [0, 0, 1.]); s /= np.linalg.norm(s) + 1e-6; p = np.array(p, float); o.add([p, p + d * l * .5 + s * w + [0, 0, l * .08], p + d * l, p + d * l * .5 - s * w + [0, 0, l * .08]], [(0, 1, 2, 3)], np.array([c * .8, c, mix(c, WHITE, .2), c]), var=.05, sway=sw); o.add([p, p + d * l * .5 + s * w + [0, 0, l * .08], p + d * l, p + d * l * .5 - s * w + [0, 0, l * .08]], [(3, 2, 1, 0)], c * .8, var=.05, sway=sw)
    # an orange with its leaf on
    o = ob('orange'); O = C('#ee8a2c'); o.blob((0, 0, .15), (.16, .16, .15), O, 3, .02, top=C('#f7a94a')); o.tube([(0, 0, .29), (.01, 0, .335)], .012, OLIVE, 5); leafy(o, (.0, 0, .32), (1, .3, .25), .17, .045, LEAF)
    # a red pepper that means it
    o = ob('pepper'); P = [(0, 0, .30), (.015, 0, .23), (.03, -.01, .14), (.02, -.03, .06), (-.03, -.06, .015), (-.075, -.075, .03)]; o.tube(P, [.045, .062, .055, .04, .02, .004], np.array([C('#c22a20'), C('#e2382a'), C('#e2382a'), C('#d32f22'), C('#c22a20'), C('#a32018')]), 10); o.lathe([(.05, 0), (.056, .02), (.02, .035)], LEAF, 8, (0, 0, .295)); o.tube([(0, 0, .32), (.012, .0, .37), (.045, 0, .40)], [.013, .011, .010], LEAF, 6)
    # an open book, blue cloth, a ribbon
    o = ob('book'); B_ = C('#34407a')
    for s in (-1, 1):
        o.grid(lambda u, v: [s * (.02 + u * .27), (v - .5) * .40, .05 + .075 * math.sin(math.pi * u * .9 + .25) - .01], 8, 4, C('#f4ead0'), both=True, var=.01); o.grid(lambda u, v: [s * u * .30, (v - .5) * .44, .02 + .045 * u], 3, 2, B_, both=True, var=.01); o.box((s * .15, 0, .055), (.26, .39, .05), C('#e4d6b4'), .01)
        for i in range(5): o.add([(s * .06, .13 - i * .06, .125 - .0), (s * .22, .13 - i * .06, .128), (s * .22, .115 - i * .06, .128), (s * .06, .115 - i * .06, .125)], [(0, 1, 2, 3), (3, 2, 1, 0)], C('#6a6488'), var=0)
    o.tube([(0, .19, .10), (0, -.20, .115), (.03, -.27, .06), (.02, -.31, .01)], .009, MADDER, 4)
    # a fig
    o = ob('fig'); o.lathe([(.01, 0), (.09, .02), (.125, .09), (.105, .16), (.05, .23), (.022, .29), (.018, .33)], np.array([C('#5a3560'), C('#5a3560'), C('#6d3f72'), C('#7d4d7c'), C('#8a6a7a'), C('#7f9a5a'), C('#7f9a5a')]), 12)
    # a paper kite with a tail
    o = ob('kite'); K = [(0, .0, 0), (.42, 0, .62), (0, 0, 1.05), (-.42, 0, .62)]; mid = (0, -.05, .62)
    for i in range(4): a, b = K[i], K[(i + 1) % 4]; o.add([a, b, mid], [(0, 1, 2), (2, 1, 0)], [C('#d9453a'), C('#f4e6c4'), C('#eab03a'), C('#2d7f9a')][i], var=.02)
    o.tube([(0, -.02, 0), (0, -.06, .62), (0, -.02, 1.05)], .012, WOOD, 4); o.tube([(-.42, -.0, .62), (0, -.06, .62), (.42, 0, .62)], .012, WOOD, 4); Tl = [(0, 0, 0), (.12, -.05, -.18), (-.06, -.10, -.36), (.10, -.10, -.56), (-.02, -.06, -.78)]; o.tube(Tl, .009, PALEW, 4, sway=[0, .1, .2, .3, .4])
    for i in range(1, 5): x, y, z = Tl[i]; o.add([(x, y, z), (x - .10, y, z + .05), (x - .10, y, z - .05)], [(0, 1, 2), (2, 1, 0)], [MADDER, SAFF][i % 2], sway=.1 * i); o.add([(x, y, z), (x + .10, y, z + .05), (x + .10, y, z - .05)], [(0, 1, 2), (2, 1, 0)], [MADDER, SAFF][i % 2], sway=.1 * i)
    # one sock, striped, hanging by its cuff
    o = ob('sock'); S_ = [(0, 0, 0), (0, 0, -.12), (0, 0, -.24), (0, -.01, -.33), (0, -.07, -.40), (0, -.16, -.415), (0, -.22, -.40)]; o.tube(S_, [.068, .066, .062, .066, .066, .058, .02], np.array([C('#f4e6c4'), MADDER, C('#f4e6c4'), MADDER, C('#f4e6c4'), MADDER, MADDER]), 10, squash=.8)
    # a straw hat
    o = ob('hat'); H_ = C('#e3c27a'); o.lathe([(.14, .012), (.40, .0), (.41, .018), (.17, .04), (.165, .14), (.13, .19), (.01, .205)], np.array([H_ * .7, H_ * .8, mix(H_, WHITE, .3), H_, H_, mix(H_, WHITE, .2), H_]), 18, wob=.02); o.lathe([(.178, .04), (.176, .085)], MADDER, 18)
    # an old boot
    o = ob('boot'); L_ = C('#7a4a35'); o.tube([(0, .05, .40), (0, .05, .28), (0, .045, .16), (0, .0, .085), (0, -.12, .07), (0, -.22, .06)], [.092, .085, .08, .082, .075, .045], np.array([L_ * 1.15, L_, L_, L_, L_ * 1.1, L_]), 12); o.box((0, -.06, .02), (.15, .36, .04), DARKW, .012); o.lathe([(.098, 0), (.1, .03)], C('#a5744e'), 12, (0, .05, .385))
    # a bottle with a letter in it
    o = ob('bottle'); G_ = C('#6fae8c'); o.lathe([(.01, 0), (.10, .005), (.11, .04), (.108, .24), (.045, .32), (.04, .42), (.052, .425), (.05, .45)], np.array([G_ * .7, G_ * .8, G_, mix(G_, WHITE, .3), G_, G_, G_ * 1.1, G_ * 1.1]), 14); o.lathe([(.034, .43), (.036, .49), (.0, .495)], C('#b98a5a'), 8); o.tube([(0, -.05, .06), (0, -.05, .25)], .066, C('#f4e6c4'), 9)
    # a feather longer than a boat hook
    o = ob('feather'); F1, F2, F3 = C('#1f4f86'), C('#2f8f98'), C('#eab03a'); spine = lambda u: np.array([.16 * math.sin(u * 2.4), 0, u * 2.3]); wd = lambda u: .30 * math.sin(math.pi * min(1, max(0, (u - .10) / .90)) ** .75) ** .8 if u > .1 else 0
    for s in (-1, 1): o.grid(lambda u, v: spine(u) + np.array([s * wd(u) * v, -.07 * v * v, .16 * v * (1 if u < .96 else 0) + .02 * math.sin(u * 60) * v]), 30, 4, lambda u, v: mix(mix(F1, F2, smooth(.15, .7, u)), F3, smooth(.78, .92, u) if v < 2 else 0) * (1 - .18 * (math.sin(u * 46) > .55)), both=True, var=.01)
    o.tube([spine(u) for u in np.linspace(-.04, .97, 14)], np.linspace(.03, .006, 14), C('#f4e6c4'), 6)
    # a puffball: a dandelion clock grown fat
    o = ob('puffball'); o.tube([(0, 0, 0), (.02, 0, .16), (0, 0, .32)], [.03, .022, .02], C('#cfe0b0'), 7); o.blob((0, 0, .50), .20, C('#f2efe2'), 3, .03, top=C('#ffffff')); seed(3)
    for i in range(70):
        d = rng.normal(0, 1, 3); d /= np.linalg.norm(d); t = np.cross(d, rng.normal(0, 1, 3)); t /= np.linalg.norm(t); p = np.array([0, 0, .50]) + d * .20; o.add([p - t * .02, p + t * .02, p + d * .085 + t * .035, p + d * .10, p + d * .085 - t * .035], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], C('#ffffff'), var=.03, sway=.1)
    [leafy(o, (0, 0, .01), (math.cos(a), math.sin(a), .25), .24, .05, C('#7fa86a')) for a in (0, 1.4, 2.7, 4.2, 5.4)]
    # a piece of spotted shell as big as a bowl
    o = ob('eggshell'); seed(8); E_ = lambda u, v: np.array([.34 * math.sin(v * 1.35) * math.cos(u * TAU), .34 * math.sin(v * 1.35) * math.sin(u * TAU), .36 - .36 * math.cos(v * 1.35) + (.05 * abs(math.sin(u * TAU * 3.5)) if v > .99 else 0)]); sp = [(R(), R(.3, .95), R(.03, .07)) for _ in range(16)]; ec = lambda u, v: C('#3f8f98') if any(((min(abs(u - a), 1 - abs(u - a)) * v * 2.2) ** 2 + (v - b) ** 2) ** .5 < r * 1.6 for a, b, r in sp) else C('#f0e2c6'); o.grid(E_, 42, 10, ec, both=True, var=.01)
    # a playing card with a sun on it, bent at one corner from thirty years of being held on to
    o = ob('card'); bend = lambda u, v: [(u - .5) * .26, .05 * max(0, u + v - 1.35) ** 1.2 - .02 * math.sin(u * 3.1), .02 + v * .38]
    for s in (-1, 1): o.grid(lambda u, v: [bend(u, v)[0], bend(u, v)[1] + s * .005, bend(u, v)[2]], 6, 8, C('#f6ecd2') if s < 0 else C('#3a5a86'), both=True, var=.01)
    [o.add([[x0, bend(.5, .5)[1] - .012, z0], [x1, bend(.5, .5)[1] - .012, z0], [x1, bend(.5, .5)[1] - .012, z1], [x0, bend(.5, .5)[1] - .012, z1]], [(0, 1, 2, 3), (3, 2, 1, 0)], MADDER, var=0) for x0, x1, z0, z1 in ((-.105, .105, .045, .055), (-.105, .105, .365, .375), (-.105, -.095, .045, .375), (.095, .105, .045, .375))]
    P = [(0, bend(.5, .5)[1] - .014, .21)] + [((.075 if k % 2 else .042) * math.cos(k * TAU / 16), bend(.5, .5)[1] - .014, .21 + (.075 if k % 2 else .042) * math.sin(k * TAU / 16)) for k in range(16)]; o.add(P, [(0, 1 + k, 1 + (k + 1) % 16) for k in range(16)] + [(0, 1 + (k + 1) % 16, 1 + k) for k in range(16)], C('#e2a02c'), var=0)
    # one rose, the red one
    o = ob('rose'); o.tube([(0, 0, 0), (.015, 0, .14), (-.01, 0, .30), (0, 0, .42)], [.014, .013, .012, .02], C('#4d7f4a'), 6); leafy(o, (.01, 0, .16), (1, .2, .35), .17, .05, C('#5a9a50')); leafy(o, (-.005, 0, .25), (-1, -.2, .3), .16, .05, C('#4d8f58')); RD = C('#cf2f40')
    for ring, (n, r, h, w, tl) in enumerate(((3, .035, .10, .05, .1), (5, .065, .11, .07, .35), (6, .105, .10, .08, .75), (7, .14, .07, .09, 1.1))):
        for k in range(n):
            a = k * TAU / n + ring * .5; d = np.array([math.cos(a), math.sin(a), 0]); q = np.array([-d[1], d[0], 0]); b = np.array([0, 0, .43]); t = b + d * r + [0, 0, h]; o.add([b, b + d * r * .8 + q * w + [0, 0, h * .5], t + q * w * .7, t + d * .02, t - q * w * .7, b + d * r * .8 - q * w + [0, 0, h * .5]], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], np.array([RD * .55, RD * .8, RD, mix(RD, WHITE, .22), RD, RD * .8]), var=.03)
    # a chilli bush in a cracked pot, for places a merchant's cargo might have rolled to
    o = ob('pepperbush'); seed(4); o.lathe([(.16, 0), (.25, .12), (.27, .24), (.22, .34), (.25, .37), (.20, .36)], C('#c67a55'), 12, wob=.02); o.blob((0, 0, .36), (.2, .2, .05), C('#5b3a30'), 1)
    for i in range(46): a, e = R(0, TAU), R(.2, 1.4); d = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); q = np.array([0, 0, .38]) + d * R(.1, .36); leafy(o, q, d + [0, 0, .1], R(.18, .30), R(.05, .08), mix(LEAF, DEEP, R(0, .5)), .3)
    for i in range(9): a = i * TAU / 9 + R(-.2, .2); r = R(.18, .34); x, y, z = r * math.cos(a), r * math.sin(a), R(.50, .82); o.tube([(x, y, z), (x * 1.08, y * 1.08, z - .08), (x * 1.12, y * 1.12, z - .17)], [.022, .026, .003], C('#e2382a'), 7, sway=.2)
    return out

if __name__ == '__main__':
    reset(); seed(5); obs = [to_object(o) for o in treats()]; export('treats', obs, {})
    if '-look' in sys.argv:
        for i, o in enumerate(obs): o.location = ((i % 5) * 1.1, (i // 5) * 1.6, .8 if o.name in ('sock', 'kite') else 0)
        look(shots() + 'treats.jpg', (2.2, -5.2, 3.2), (2.2, 1.0, .4), 40, (1100, 760), sun=(48, 0, -40))
