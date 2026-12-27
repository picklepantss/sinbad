"""What the sea keeps under itself: the feet of the harbour wall, the rest of the steps, everything the town ever dropped,
and, once in forty years, a market. Its keeper has eight arms and a stall for every one of them."""
from kit import *
from boats import hull, lateen
import land
BONE, WEED, WEED2, SLIME = C('#e9dfc6'), C('#3f6a50'), C('#6d7f45'), C('#5f7f74')
GLASS = {'teal': C('#58c9b4'), 'amber': C('#ffb648'), 'rose': C('#f0808a'), 'blue': C('#5fa8d8')}
MX, MZ = land.SOUK
def gy(x, z): return land.at(x, z)
class Sea(Geo):
    """The same pile of paint, but asked for in the game's own numbers: x along the shore, z out to sea."""
    def on(s, x, z, h=0., rz=0, sc=1, rx=0, ry=0): return s.at(x, -z, gy(x, z) + h, rz, sc, rx, ry)

def ribbon(g, p, L, w, col, lean=(0, 0), sway=.3, hang=False, seed_=0):
    """One blade of weed. Hanging from something, or lying about waiting for the water to come back"""
    k = -1 if hang else 1; n = 5; a = R(0, TAU); c, s = math.cos(a), math.sin(a); V = []; S = []
    for i in range(n + 1):
        t = i / n; q = w * (1 - t) ** .6 * (.55 + .45 * math.sin(t * 9 + seed_)); x = lean[0] * t * t + .06 * math.sin(t * 5 + seed_); y = lean[1] * t * t
        V += [(p[0] + x - c * q, p[1] + y - s * q, p[2] + k * L * t), (p[0] + x + c * q, p[1] + y + s * q, p[2] + k * L * t)]; S += [sway * t] * 2
    F = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)]; g.add(V, F + [f[::-1] for f in F], mix(col, WEED2, R(0, .4)), sway=S, var=.06, blotch=.12)
def flat(g, x, y, z, r, col, n=5, a0=0., fat=.42):
    """a starfish, having a lie down"""
    P = [(x + (r if k % 2 == 0 else r * fat) * math.cos(a0 + k * math.pi / n), y + (r if k % 2 == 0 else r * fat) * math.sin(a0 + k * math.pi / n), z + (.015 if k % 2 == 0 else .05 * r / .2)) for k in range(2 * n)]; g.add(P + [(x, y, z + .09 * r / .2)], [(k, (k + 1) % (2 * n), 2 * n) for k in range(2 * n)], col, var=.02)
def barnacles(g, pts, r=.045):
    for p in pts: k = r * R(.6, 1.3); g.lathe([(k, 0), (k * .55, k * .8), (k * .38, k * .66), (.004, k * .45)], np.array([C('#d9d2c2'), C('#efe8da'), C('#8d8578'), C('#6d665c')]), 6, p, var=.05)
def rope(g, a, b, sag=.3, r=.022, col=C('#a98a5c'), n=12, sway=0): a, b = np.array(a, float), np.array(b, float); P = [a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)] for t in np.linspace(0, 1, n + 1)]; g.tube(P, r, col, 5, cap=False, sway=sway); return P
def slab(g, prof, x0, x1, col, solid=True):
    """a side view (out from the wall, up), made as thick as the stairs are wide"""
    n = len(prof); A = [(x0, -a, b) for a, b in prof]; B = [(x1, -a, b) for a, b in prof]; g.add(A, [tuple(range(n))[::-1]], col); g.add(B, [tuple(range(n))], col)
    if solid: g.solid(A + B, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])

def anchor(g, s=1., col=C('#6a5148')):
    """lying as it fell: ring, stock, shank and two flukes"""
    g.tube([(0, 0, 0), (0, 0, 2.2 * s)], [.13 * s, .09 * s], col, 7); g.tube([(-.62 * s, 0, 1.95 * s), (.62 * s, 0, 1.95 * s)], .075 * s, WOOD, 6); g.tube([(.22 * s * math.cos(a), 0, 2.42 * s + .22 * s * math.sin(a)) for a in np.linspace(0, TAU, 13)], .04 * s, col, 5, cap=False)
    P = [(1.02 * s * math.sin(a), 0, .92 * s - 1.0 * s * math.cos(a)) for a in np.linspace(-1.15, 1.15, 11)]; g.tube(P, [.05 * s, .08 * s, .10 * s, .11 * s, .12 * s, .12 * s, .12 * s, .11 * s, .10 * s, .08 * s, .05 * s], col, 7)
    for k in (-1, 1): x, z = 1.02 * s * math.sin(1.15) * k, .92 * s - s * math.cos(1.15); g.add([(x - k * .30 * s, -.17 * s, z - .16 * s), (x - k * .30 * s, .17 * s, z - .16 * s), (x + k * .10 * s, 0, z + .30 * s), (x - k * .10 * s, 0, z + .02 * s)], [(0, 1, 2), (2, 1, 0), (0, 2, 3), (1, 3, 2)], mix(col, DARKW, .2))
def chain(g, P, r=.10, col=C('#6a5148')):
    P = np.array(P, float); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = int(d[-1] / (r * 1.75))
    for i in range(n):
        t = (i + .5) / n * d[-1]; p = np.array([np.interp(t, d, P[:, k]) for k in range(3)]); q = np.array([np.interp(min(d[-1], t + .05), d, P[:, k]) for k in range(3)]) - p; q /= np.linalg.norm(q) + 1e-9; up = np.array([0, 0, 1.]); s = np.cross(q, up); s /= np.linalg.norm(s) + 1e-9; up = np.cross(s, q); e = s if i % 2 else up
        g.tube([p + q * r * 1.25 * math.cos(a) + e * r * .72 * math.sin(a) for a in np.linspace(0, TAU, 9)], r * .24, col, 4, cap=False)
def amphora(g, x, y, z, s=1., col=None, rx=0, ry=0, rz=0, solid=True, neck=1.):
    col = pick([C('#c67a55'), C('#b9664a'), C('#d6a06c'), C('#a8573a')]) if col is None else col
    with g.at(x, y, z, rz, s, rx, ry):
        g.lathe([(.05, 0), (.17, .12), (.34, .50), (.38, .86), (.31, 1.16), (.15 * neck, 1.36), (.12 * neck, 1.52), (.18 * neck, 1.60), (.15 * neck, 1.62), (.10 * neck, 1.50)], np.array([col * .8, col, col, col, mix(col, WHITE, .12), col, col, mix(col, WHITE, .15), col * .55, col * .35]), 14)
        for k in (-1, 1): g.tube([(k * .30, 0, 1.17), (k * .40, 0, 1.36), (k * .30, 0, 1.51), (k * .13, 0, 1.52)], .032, mix(col, DARKW, .15), 5)
        if solid: g.colbox((0, 0, .75), (.62, .62, 1.5))
def rock(g, x, z, r, h=.7, col=C('#6e7f8a'), weed=6, sd=0):
    p = (x, -z, gy(x, z) + r * h * .28); g.blob(p, (r, r * R(.75, 1.), r * h), col, 2, .30, sd=sd, top=mix(col, WEED, .55), solid=True)
    for i in range(weed): a = R(0, TAU); q = r * R(.55, .9); ribbon(g, (x + q * math.cos(a), -z + q * math.sin(a), p[2] + r * h * .62), R(.35, .8) * r, .10 * r, WEED, (math.cos(a) * r * .5, math.sin(a) * r * .5), .12, True, i)
def scallop(n, R0, wave=.05, cup=.5, rib=.10, a=1.28):
    """f(u, v): a fan with ribs, from the hinge out to a frilled edge. In its own x (across), y (out), z (up)"""
    def f(u, v):
        q = (u - .5) * 2 * a; k = math.cos(q * n) ; r = R0 * (1 + wave * k) * (1 - .20 * (abs(u - .5) * 2) ** 3); w = v ** .92; return (r * w * math.sin(q), r * w * math.cos(q), cup * (w ** 1.9) * R0 * .42 + rib * k * w)
    return f

# ------------------------------------------------------------------ under the harbour
def shore():
    g = Sea('shore'); Q = 1.2; bed = -3.6; D = C('#5f7a6c')
    for r in range(6):                                                         # the wall goes on down, and gets greener
        x = -34 - (r % 2) * .6; zc = Q - .02 - .27 - (r + 4) * .56
        while x < 36: w = R(1.1, 2.1); a, b = max(x, -34), min(x + w, 36); (b - a > .15) and g.box(((a + b) / 2, .28 + R(-.03, .03), zc), (b - a - .03, .62, .54), mix(mix(STONE, D, .35 + .11 * r), C('#3e5a52'), R(0, .35)), .06, cell=9, var=.05); x += w
    g.solid([(-34, -.02, 0), (36, -.02, 0), (36, -.02, bed - .4), (-34, -.02, bed - .4)], [(0, 3, 2, 1)])
    for i in range(120): x = R(-34, 36); abs(x + 9) > 1.9 and ribbon(g, (x, -.06, R(-1.2, .25)), R(.4, 1.3), R(.05, .10), WEED, (0, -R(0, .15)), .10, True, i)
    barnacles(g, [(R(-34, 36), -.04, R(-2.6, -.3)) for _ in range(90)], .055)
    # the steps don't stop where everybody thought they did
    n = 20
    for i in range(6, n): k = (i - 6) / (n - 6); g.box((-9, -.35 - i * .34, Q - .3 - i * .24), (3.2, .4, .5), mix(mix(C('#d8c9ae'), C('#7f9a8a'), .8), C('#54756a'), k * .8), .05)
    yb = lambda z: .35 + .34 * (Q - .1 - z) / .24
    for r in range(9): z = Q - .55 - r * .56; y1 = min(yb(z + .27) - .14, .35 + .34 * (n - 1) + .15); y1 > .4 and z > bed - .3 and g.box((-9, -y1 / 2, z), (3.06, y1, .54), mix(STONE, D, min(.9, .1 + r * .14)), .05, cell=.95, var=.05)
    e = .28; slab(g, [(.0, Q), (.35 + .34 * n + .1, Q - .05 - .24 * n), (.35 + .34 * n + .1, bed - .4), (0, bed - .4)], -10.6, -7.4, D * 0 + .5) if False else g.solid([(x, -a, b) for x in (-10.6, -7.4) for a, b in ((-.3, Q + .02), (.30, Q - .02), (.35 + .34 * n, bed + .02), (.35 + .34 * n, bed - .4), (-.3, bed - .4))], [(0, 1, 6, 5), (1, 2, 7, 6), (2, 3, 8, 7), (0, 4, 3, 2, 1), (5, 6, 7, 8, 9)])
    for i in range(16): k = R(0, 1); ribbon(g, (-9 + pick([-1, 1]) * 1.56, -(.6 + 5.6 * k), Q - .5 - 4.0 * k), R(.3, .8), .07, WEED, (0, 0), .08, True, i)
    flat(g, -9.9, -5.5, -2.62, .17, C('#d9703f'), 5, .4); flat(g, -8.2, -3.05, -.89, .13, C('#c4566a'), 5, 1.)
    # the jetty's legs
    for i in range(6):
        for s in (-1, 1):
            x, z = 10 + s * 1.25, .8 + i * 2.7; g.tube([(x, -z, -2.0), (x + R(-.04, .04), -z, bed - .3)], [.115, .13], mix(WOOD, D, .45), 7); barnacles(g, [(x + .12 * math.cos(a), -z + .12 * math.sin(a), R(-3.2, -.2)) for a in np.linspace(0, TAU, 7)[:6]], .05)
            for k in range(3): a = R(0, TAU); ribbon(g, (x + .11 * math.cos(a), -z + .11 * math.sin(a), R(-.9, .1)), R(.5, 1.1), .06, WEED, (math.cos(a) * .12, math.sin(a) * .12), .10, True, k)
        i % 2 == 0 and g.tube([(8.75, -(.8 + i * 2.7), -2.9), (11.25, -(.8 + i * 2.7), -.7)], .06, mix(DARKW, D, .4), 6)
    return g

def lost():
    """Forty years of 'oh, no'."""
    g = Sea('lost'); P = {}
    with g.on(-2.5, 23, -.35, .5, 1, .0, 1.05): anchor(g, 1.25)
    chain(g, [(-3.9, -23.6, gy(-3.9, 23.6) + .5), (-5.4, -24.4, gy(-5.4, 24.4) + .08), (-7.2, -23.6, gy(-7.2, 23.6) + .06), (-8.8, -25.4, gy(-8.8, 25.4) + .06), (-10.8, -26.2, gy(-10.8, 26.2) - .05)], .12); g.colbox((-2.0, -23, gy(-2, 23) + .5), (2.2, 1.2, 1.2))
    for x, z, r, t in ((-15.4, 13.2, .5, 1.25), (-16.5, 14.0, 1.7, .25), (-14.6, 14.3, 2.6, .5), (3.6, 17.2, .9, 1.35), (17.5, 9.5, 2.2, 1.2), (18.4, 10.3, .3, .2)): amphora(g, x, -z, gy(x, z) - .18, R(.75, 1.05), rx=t, rz=r)
    with g.on(-21.5, 21.5, .02, .35, 1, -.16, .10):                                     # somebody's front door
        for i in range(5): g.box((-.52 + i * .26, 0, .06), (.25, 2.2, .09), mix(INDIGO, C('#5f8a94'), R(.2, .5)), .015, cell=.8)
        for y in (-.75, .75): g.box((0, y, .13), (1.3, .16, .06), mix(DARKW, SLIME, .3), .015)
        g.tube([(.38 + .11 * math.cos(a), 0 + .11 * math.sin(a), .20) for a in np.linspace(0, TAU, 11)], .018, GOLD, 5, cap=False); flat(g, -.2, .3, .12, .15, C('#d9703f'), 5, .2)
    g.mark('door', -21.5, -21.5, gy(-21.5, 21.5), 0)
    with g.on(20.5, 19.5, .32, 1.1, 1, 0, .5):                                           # half a cart
        for a in range(10): g.tube([(0, 0, 0), (.62 * math.cos(a * TAU / 10), .62 * math.sin(a * TAU / 10), 0)], .035, mix(WOOD, SLIME, .35), 5)
        g.tube([(.66 * math.cos(a), .66 * math.sin(a), 0) for a in np.linspace(0, TAU, 21)], .06, mix(WOOD, SLIME, .25), 6, cap=False); g.lathe([(.12, -.1), (.13, .1), (.05, .12)], DARKW, 8)
    with g.on(-5.2, 14.6, .02, .7): [g.add([(k * .16 + .10 * math.sin(a) * (1.15 if abs(a) < 1.5 else .8), .24 * math.cos(a) + k * .12, .02) for a in np.linspace(-math.pi, math.pi, 12)[:-1]] + [(k * .16, k * .12, .055)], [(i, (i + 1) % 11, 11) for i in range(11)], C('#b9824e')) or g.tube([(k * .16 - .09, .06 + k * .12, .05), (k * .16, .14 + k * .12, .12), (k * .16 + .09, .06 + k * .12, .05)], .018, C('#8a4a38'), 4) for k in (-1, 1)]     # a pair of sandals, side by side
    P['sandals'] = [-5.2, 14.6]
    # what's left of somebody else's evening
    bx, bz = -31, 40; K = C('#5a4a44')
    for i in range(9):
        t = i / 8; z = bz - 7.5 + 15 * t; wdt = 2.7 * math.sin(math.pi * (.12 + .76 * t)) ** .7; ht = 2.9 * (.72 + .28 * abs(2 * t - 1)); y0 = gy(bx, z) - .25
        for s in (-1, 1):
            k = R(.55, 1.) if (i + (s > 0)) % 3 else R(.28, .5); q = np.linspace(0, k, 8); g.tube([(bx + s * wdt * math.sin(min(1.5, a * 1.62)) ** .8 + .25 * (1 - a), -z, y0 + ht * (1 - math.cos(a * 1.5))) for a in q], [.15 - .07 * a for a in q], mix(K, SLIME, R(.1, .5)), 6)
            g.colbox((bx + s * wdt * .8, -z, y0 + .7), (.4, .35, 1.5))
        z < bz + 5 and i % 2 and ribbon(g, (bx + wdt * .9, -z, y0 + 1.0), .7, .08, WEED, (.1, 0), .1, True, i)
    g.tube([(bx + .25, -(bz - 9), gy(bx, bz - 9) + 1.9), (bx + .25, -(bz - 8), gy(bx, bz - 8) + .4), (bx + .25, -bz, gy(bx, bz) - .02), (bx + .25, -(bz + 8.6), gy(bx, bz + 8.6) + .2)], [.13, .2, .2, .15], K, 7)
    for i in range(4): z = bz - 3 + i * 1.8; g.box((bx - 2.1, -z, gy(bx, z) + .62 + .1 * (i % 2)), (.10, 2.2, .26), mix(K, SLIME, R(.2, .6)), .02, cell=.8)
    # stones with weed on them, where there have always been stones
    for i, (x, z, r) in enumerate(((-27, 12, 1.0), (-25.2, 13.4, .6), (24, 14, .9), (30.5, 17, 1.3), (32.6, 16, .7), (-14, 31, 1.1), (-12.2, 32.2, .6), (-46, 33, 1.7), (-43, 35.5, .9), (45, 40, 1.8), (47.6, 42, 1.0), (4, 30.5, .55), (-22, 52, 1.2), (52, 70, 2.1), (-36, 74, 1.9), (-33, 76.5, .9), (-8, 98, 1.0), (57, 96, 1.6))): rock(g, x, z, r, R(.6, .9), sd=i)
    for x, z, r, c, n in ((-4.0, 10.5, .22, '#d9703f', 5), (6.5, 20.5, .19, '#c4566a', 5), (-18.5, 9.5, .26, '#e0a04a', 5), (14, 13.5, .2, '#d9703f', 6), (-11.5, 20, .17, '#8f6aa8', 5), (22, 29, .24, '#d9703f', 5), (-3, 35, .2, '#e0a04a', 5)): flat(g, x, -z, gy(x, z) + .01, r, C(c), n, R(0, 2))
    for i in range(46):                                                       # small shells, and the smooth sort of pebble
        x, z = R(-34, 40), R(3, 36); s = R(.05, .11); c = pick([C('#f1e4d0'), C('#e8b8a0'), C('#d9cbe0'), C('#c9d6d0')]); f = scallop(5, s * 1.6, .06, .5, s * .10, 1.1); y = gy(x, z); a = R(0, TAU)
        with g.at(x, -z, y + .02, a): g.grid(lambda u, v: f(u, v), 10, 2, lambda u, v: c * (1 - .16 * v), both=True, var=.02)
    return g, P

# ------------------------------------------------------------------ the market
def plants():
    g = Sea('plants')
    for i in range(210):
        x, z = R(-60, 76), R(16, 124); r = math.hypot(x - MX, z - MZ)
        if r < 21 or math.hypot(x - 12, z - 64) < 20 and R() < .8: continue
        n = int(R(2, 6)); c = pick([WEED, WEED, WEED2, C('#7a4a4a')])
        for k in range(n): a = R(0, TAU); q = R(0, .35); L = R(.35, 1.1); ribbon(g, (x + q * math.cos(a), -z + q * math.sin(a), gy(x, z) + .01), .10 + .1 * L, R(.05, .10), c, (math.cos(a) * L, math.sin(a) * L), .06, False, i + k)
    for i in range(26):                                                       # a hedge of it round the rim
        a = R(-.4, 3.6) if i % 2 else R(2.4, 6.2); r = R(20, 26); x, z = MX + r * math.cos(a), MZ + r * math.sin(a) * .95
        if z < 95 and abs(x - 22) < 9: continue
        for k in range(5): b = R(0, TAU); L = R(.5, 1.5); ribbon(g, (x + R(-.5, .5), -z + R(-.5, .5), gy(x, z)), .3 + .5 * L, .09, pick([WEED, WEED2, C('#7a4a4a')]), (math.cos(b) * L * .6, math.sin(b) * L * .6), .12, False, i + k)
    return g

def souk():
    g = G0 = Sea('souk'); b = Sea('floats'); stock = {n: Sea('s_' + n) for n in 'run one three four five six eight seven'.split()}; L = []; P = {}; OLD = mix(WOOD, SLIME, .25); POLE = mix(WOOD, BONE, .35); CR, MD, TL, SF = C('#eadcbc'), C('#b8493c'), C('#2f7f86'), C('#dba13c')
    def ball(x, y, z, r, c, k=1., hang=.0, lift=0.):
        """a fisherman's glass float in its bit of net, with a light in it that nobody has explained"""
        up = (lift + 2 * (r + hang)) / 4; col = GLASS[c]; b.blob((x, y, z), r, col, 2, 0, glow=1., var=.02, blotch=0, sway=up); D = C('#4a4238')
        for a in (0, math.pi / 2): b.tube([(x + r * 1.03 * math.cos(q) * math.cos(a), y + r * 1.03 * math.cos(q) * math.sin(a), z + r * 1.03 * math.sin(q)) for q in np.linspace(0, TAU, 15)], .008 + r * .018, D, 3, cap=False, sway=up)
        b.tube([(x + r * 1.03 * math.cos(q), y + r * 1.03 * math.sin(q), z) for q in np.linspace(0, TAU, 15)], .008 + r * .018, D, 3, cap=False, sway=up)
        if hang: b.tube([(x, y, z + r), (x, y, z + r + hang)], .012, D, 3, sway=[(lift + 2 * hang) / 4, lift / 4])
        L.append([round(x, 2), round(z, 2), round(-y, 2), round(r, 2), 'teal amber rose blue'.split().index(c), k, round(up * 4, 2)])
    def garland(p, q, sag, n, cols, r=(.17, .25), skip=0, flags=None):
        p, q = np.array(p, float), np.array(q, float); up = lambda t: sag * 8 * t * (1 - t); at = lambda t: p + (q - p) * t - [0, 0, sag * 4 * t * (1 - t)]; ts = np.linspace(0, 1, 15); b.tube([at(t) for t in ts], .018, C('#5a4c3c'), 4, sway=[up(t) / 4 for t in ts])
        for i in range(n): t = (i + .6 + skip) / (n + skip + .2); s = at(t); rr = R(*r); ball(s[0], s[1], s[2] - rr - .14, rr, cols[i % len(cols)], .55 + rr, .14, up(t))
        if flags:                                                             # and between the lights the flags of ships that won't be needing them
            m = int(np.linalg.norm(q - p) / .62)
            for i in range(m):
                t = (i + .5) / m; u = at(t - .19 / np.linalg.norm(q - p)); v = at(t + .19 / np.linalg.norm(q - p)); w = (u + v) / 2 - [0, 0, .46]; c = flags[i % len(flags)]; b.add([u, v, w], [(0, 1, 2), (2, 1, 0)], c, sway=[up(t) / 4, up(t) / 4, (up(t) + .30) / 4], var=.04)
    def canopy(x, z, rz, w, d, h, c1, c2, back=.35, front=0., n=6, lamp=(0, .1)):
        """a sail that has retired. Local -y is where the customers stand"""
        with g.on(x, z, 0, rz):
            def f(u, v): return [(u - .5) * w, d * (.5 - v), h - back * (1 - v) - front * v - .30 * math.sin(math.pi * u) * math.sin(math.pi * v) * .8 + .10 * math.cos(TAU * u) * (1 - v)]
            for i in range(n): c = c1 if i % 2 == 0 else c2; g.grid(lambda u, v: f((i + u) / n, v), 3, 6, c, both=True, sway=lambda u, v: .10 * math.sin(math.pi * v) + .12 * v, var=.02)
            for i in range(n * 2): u0, u1 = i / (2 * n), (i + 1) / (2 * n); p, q = np.array(f(u0, 1)), np.array(f(u1, 1)); g.add([p, q, q - [0, 0, .14], (p + q) / 2 - [0, 0, .30], p - [0, 0, .14]], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], c1 if (i // 2) % 2 == 0 else c2, sway=[.12, .12, .22, .28, .22], var=.02)
            for u, v in ((0, 0), (1, 0), (0, 1), (1, 1)): p = f(u, v); g.tube([(p[0], p[1], -.4), (p[0] * 1.01, p[1], p[2] + .10)], .055, POLE, 6)
            q = np.array(f(.5 + lamp[0] / w, .5 - lamp[1] / d))
        c_, s_ = math.cos(rz), math.sin(rz); ball(x + q[0] * c_ - q[1] * s_, -z + q[0] * s_ + q[1] * c_, gy(x, z) + q[2] - .34, .20, 'amber', 1.5, .14)
    # in through the ribs of something that was once in no hurry either
    RX = 22.5
    for z, w, h in ((92.2, 3.6, 6.0), (95.8, 3.4, 5.5), (99.2, 3.1, 4.9)):
        for s in (-1, 1):
            y0 = gy(RX + s * w, z) - .5; H = h + .5 + (.16 if s > 0 else 0); Q_ = [(RX + s * (w * math.cos(t * math.pi / 2) ** .72 - .34 * smooth(.8, 1., t)) + s * .45 * math.sin(math.pi * t), -z - .4 * math.sin(math.pi * t) + s * .12 * t, y0 + H * math.sin(t * 1.52) ** .92) for t in np.linspace(0, 1, 17)]
            g.tube(Q_, [.36 - .10 * t - .20 * max(0, t - .55) / .45 for t in np.linspace(0, 1, 17)], BONE, 9, var=.03); g.colbox((RX + s * (w + .1), -z, y0 + 1.6), (.7, .7, 3.4)); barnacles(g, [(RX + s * (w + .1) - s * .32, -z + R(-.3, .3), y0 + R(.6, 2.2)) for _ in range(5)], .07); ribbon(g, (RX + s * w * .62, -z - .3, y0 + H * .84), 1.1, .09, WEED, (0, 0), .2, True, z)
    ball(RX, -92.6, gy(RX, 92) + 4.35, .50, 'amber', 2.2, 1.1); ball(RX, -96.1, gy(RX, 96) + 4.15, .32, 'teal', 1.1, .9); ball(RX, -99.5, gy(RX, 99) + 3.65, .32, 'rose', 1.1, .75)
    # the mast of a ship that sank standing up. Everything hangs from it
    mx, mz = MX + 1.0, MZ - .6; mh = 8.8; my = gy(mx, mz); lean = .30; top = (mx + lean, -mz, my + mh); g.tube([(mx, -mz, my - .6), (mx + lean * .5, -mz, my + mh * .5), top], [.27, .20, .13], OLD, 9); g.lathe([(.28, 0), (.50, .10), (.54, .40), (.42, .44)], mix(WOOD, DARKW, .3), 10, (mx + lean * .9, -mz, my + mh * .84)); P['mast'] = [round(mx, 2), round(mz, 2)]
    for i in range(7): z_ = my + .3 + i * .16; g.tube([(mx + .29 * math.cos(a), -mz + .29 * math.sin(a), z_ + .02 * a) for a in np.linspace(0, TAU, 11)], .05, C('#a98a5c'), 5, cap=False)
    g.tube([(mx - 2.1, -mz + .1, my + 6.35), (mx + 2.4, -mz + .1, my + 6.75)], [.08, .07], OLD, 6)
    P['top'] = [round(float(top[0]), 2), round(float(top[2]), 2), round(-float(top[1]), 2)]
    rim = [(12.6, 105.2), (14.6, 97.6), (31.0, 96.2), (39.4, 104.6), (40.2, 113.4), (12.0, 113.6), (35.4, 121.0)]; G3 = [['amber', 'teal', 'amber'], ['teal', 'amber', 'blue', 'amber'], ['amber', 'teal', 'rose'], ['teal', 'amber', 'teal'], ['amber', 'teal', 'amber', 'blue']]; FL = [CR, MD, CR, TL]
    for i, (x, z) in enumerate(rim):
        y = gy(x, z); h = 3.7 + .5 * math.sin(i * 2.1); a = math.atan2(z - MZ, x - MX); tip = (x + .22 * math.cos(a), -(z + .22 * math.sin(a)), y + h)
        if i % 3 == 1: g.tube([(x, -z, y - .4), ((x + tip[0]) / 2, (-z + tip[1]) / 2, y + h * .5), tip], [.10, .075, .07], PALEW, 7); k = np.array(tip) + [0, 0, .06]; e = np.array([math.sin(a), math.cos(a), 0]); g.add([k - .15 * e - [0, 0, .2], k + .15 * e - [0, 0, .2], k + .19 * e + [0, 0, .55], k + [0, 0, .74], k - .19 * e + [0, 0, .55]], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], MD)       # an oar, standing to attention
        else: g.tube([(x, -z, y - .4), (x + R(-.1, .1), -z, y + h * .5), tip], [.14, .11, .07], mix(WOOD, BONE, R(.2, .6)), 7)
        g.solid([(x + dx * .16, -z + dy * .16, y + q) for q in (-.2, h) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); garland(top, tip, .85, 5, G3[i % 5], skip=.35, flags=FL if i % 2 else None)
    for a, c in ((0, 1), (2, 3), (3, 4), (5, 0)): p, q = [(x, -z, gy(x, z) + 3.4) for x, z in (rim[a], rim[c])]; garland(p, q, .6, 3, G3[(a + 2) % 5], (.14, .20))
    # a strip of carpet all the way up to her, gone soft at the edges
    def runner(u, v): z = 100.6 + 12.6 * v; x = 22.7 + 3.4 * v + .25 * math.sin(v * 7); w = .95; X = x + (u - .5) * 2 * w; return (X, -z, gy(X, z) + .035 + .02 * math.sin(v * 31 + u * 3))
    dk, md, lt = C('#8f3a3e'), C('#c25546'), C('#ecd3a0')
    stock['run'].grid(lambda u, v: runner(u, v), 16, 54, lambda u, v: dk if min(u, 1 - u) < .07 else lt if min(u, 1 - u) < .13 else (lt if abs((v * 9) % 1 - .5) * 2 + abs(u - .5) * 3.2 < .55 else dk if abs((v * 9) % 1 - .5) * 2 + abs(u - .5) * 3.2 < .72 else md), var=.02)
    # ---- her chair. It was on its way to somebody much bigger
    tx, tz = MX + .4, MZ + 8.9; ty = gy(tx, tz); P['throne'] = [round(tx, 2), round(ty + .55, 2), round(tz, 2), math.pi]; P1, P2, P3 = C('#f6e6d4'), C('#eeb3a0'), C('#d0757a')
    def fan(u, v): k = .5 + .5 * math.sin(v * 15 - 1.0); c = mix(P1, P2, float(smooth(.25, .85, v))); c = mix(c, P3, (.50 if v > .5 else .25) * k * float(smooth(.2, .5, v))); return c * (1 - .16 * (.5 - .5 * math.cos((u - .5) * 2 * 1.28 * 26)) * float(smooth(.1, .4, v)))
    lo = scallop(26, 3.4, .03, .32, .10); g.blob((tx, -tz - .1, ty - .45), (2.9, 2.6, .95), C('#8d8f94'), 3, .22, sd=3, top=C('#b9b3a0'))
    with g.at(tx, -tz - 1.7, ty + .40): g.grid(lo, 100, 10, fan, both=True, var=.015); g.solid([(0, 0, -.3)] + [lo(u, 1.) for u in np.linspace(0, 1, 13)], [(0, i + 1, i + 2) for i in range(12)])
    g.colbox((tx, -tz, ty + .1), (4.4, 3.2, 1.0)); P['hinge'] = [round(tx, 2), round(ty + .40, 2), round(tz + 1.7, 2)]
    v = Sea('valve'); up = scallop(26, 3.9, .035, -.30, .11); v.grid(up, 100, 12, fan, both=True, var=.015); v.tube([(-.85, .02, .02), (0, -.06, .04), (.85, .02, .02)], [.10, .17, .10], P2, 7)
    for x, y, r, c in ((-1.85, .55, .55, SF), (1.9, .50, .55, TL), (-1.65, 1.30, .46, MD), (1.70, 1.25, .46, C('#8f5a68'))): g.blob((tx + x, -tz + y, ty + .80), (r, r * .8, r * .42), c, 2, .06, sd=x)
    KN = [(C('#a8443a'), C('#ead9b4'), C('#2f6f7f')), (C('#2f5f86'), C('#ead9b4'), C('#c98a3c')), (C('#7a3b4c'), C('#e6c78c'), C('#3f7f78')), (C('#c07a34'), C('#f0e2c4'), C('#8a3a3a'))]
    def carpet(p0, ux, uy, nu, nv, pal): a, b_, c = pal; p0, ux, uy = (np.array(q, float) for q in (p0, ux, uy)); weave(g, lambda u, v: p0 + ux * u + uy * v, nu, nv, kilim(nu, nv, a, b_, c, 2), both='two', sway=lambda u, v: .10 * v)
    def roll(x, y, z, L_, r, pal, up=False): g.tube([(x, y, z), (x, y, z + L_)] if up else [(x - L_ / 2, y, z), (x + L_ / 2, y, z)], r, pal[0], 11); [g.tube([(x, y, z + q), (x, y, z + q + .05)] if up else [(x - L_ / 2 + q, y, z), (x - L_ / 2 + q + .05, y, z)], r * 1.012, pal[1], 11, cap=False) for q in (.10, L_ - .16)]
    # ---- One sells carpets. He says forty
    g = stock['one']; ox, oz, oa = 34.8, 100.6, -.86; canopy(ox, oz, oa, 5.0, 2.5, 3.05, CR, MD, .35)
    with g.on(ox, oz, 0, oa):
        g.tube([(-2.4, 1.12, 2.36), (2.4, 1.12, 2.40)], .05, PALEW, 6)
        for i in range(3): carpet((-2.05 + i * 1.42, 1.06, 2.34), (1.25, 0, 0), (0, -.10, -1.75), 17, 24, KN[i])
        for i, (x, y, z) in enumerate(((-1.75, .35, .19), (-1.72, -.05, .18), (-1.74, .16, .50), (1.65, .30, .19), (1.70, -.08, .18))): roll(x, y, z, 1.35, .19 - .01 * (i % 2), KN[(i + 1) % 4])
        for i in range(3): roll(-2.75 + .10 * math.cos(i * 2.1), .75 + .12 * math.sin(i * 2.1), .05, 1.25 + .16 * i, .11, KN[i], True)
        g.lathe([(.24, 0), (.30, .25), (.28, .55), (.31, .58)], C('#b98f62'), 12, (-2.75, .75, 0)); [g.box((0, .25, .03 + i * .07), (1.5 - .03 * i, 1.05 - .02 * i, .07), KN[i % 4][0], .02, cell=.6) for i in range(5)]
        g.colbox((0, 1.05, 1.2), (4.6, .3, 2.5)); g.colbox((-1.75, .15, .3), (1.4, .9, .6)); g.colbox((1.7, .1, .2), (1.4, .8, .45)); g.colbox((0, .25, .18), (1.5, 1.05, .36)); g.mark('one', 0, -.9, 0); g.mark('oneat', 0, -2.5, 0, math.pi); g.mark('onerise', .62, .72, 0)
    # ---- Two has nothing to sell of his own. Five old posts to do it behind, and what he has found so far
    g = G0; posts = [(11.6, 107.2), (14.4, 106.4), (13.2, 109.8), (10.4, 110.6), (15.8, 109.2)]; P['posts'] = [[x, z, .17, round(gy(x, z) + 3.3 + .4 * math.sin(i * 1.9), 2)] for i, (x, z) in enumerate(posts)]
    for i, (x, z) in enumerate(posts):
        y = gy(x, z); h = 3.3 + .4 * math.sin(i * 1.9); g.tube([(x, -z, y - .4), (x + .02, -z, y + h)], [.18, .15], mix(WOOD, SLIME, R(.2, .6)), 8); barnacles(g, [(x + .16 * math.cos(a), -z + .16 * math.sin(a), y + R(.2, 1.2)) for a in np.linspace(0, TAU, 6)[:5]], .06); q = .18
        if i == 0: g.lathe([(.05, 0), (.10, .02), (.11, .08)], C('#b98f62'), 9, (x - .02, -z - q - .06, y + 1.75)); g.tube([(x, -z - q, y + 1.8), (x + .03, -z - q - .02, y + 2.3)], .014, PALEW, 4)                                       # a ladle
        if i == 1: g.blob((x + .04, -z - q - .10, y + 1.8), (.17, .12, .20), C('#8f5a68'), 2, .08); g.tube([(x, -z - q - .06, y + 1.95), (x, -z - q, y + 2.25)], .016, DARKW, 4)                                                    # a purse
        if i == 2: g.box((x, -z - q - .04, y + 1.9), (.34, .05, .44), GOLD, .03); g.box((x, -z - q - .075, y + 1.9), (.24, .012, .34), C('#a9c4c8'), .0)                                                                          # a looking-glass
        if i == 3: g.tube([(x + .02, -z - q - .03, y + 2.1), (x + .02, -z - q - .06, y + 1.72), (x + .03, -z - q - .26, y + 1.66)], [.08, .075, .06], C('#8a4a38'), 7)                                                              # one boot
        if i == 4: g.tube([(x + .20 * math.cos(a), -z - q - .02, y + 1.95 + .24 * math.sin(a)) for a in np.linspace(.2, TAU - .2, 13)], .022, GOLD, 5, cap=False)                                                                    # somebody's necklace
    g.mark('two', 13.0, -108.2, gy(13, 108.2)); g.mark('twoat', 14.9, -103.9, gy(14.9, 103.9), 0); g.mark('tworise', 15.4, -112.2, gy(15.4, 112.2))
    # ---- Three: a barrel, and three shells that are somebody else's problem
    g = stock['three']; x, z = 17.4, 101.8; y = gy(x, z)
    with g.at(x, -z, y):
        g.lathe([(.40, -.1), (.50, .25), (.52, .45), (.46, .80), (.44, .82), (.01, .82)], OLD, 16); [g.tube([(r * math.cos(a), r * math.sin(a), h) for a in np.linspace(0, TAU, 21)], .022, C('#5b4a44'), 4, cap=False) for r, h in ((.505, .20), (.485, .70))]; g.lathe([(.80, .82), (.82, .85), (.78, .88), (.01, .88)], C('#b98f62'), 22); g.colbox((0, 0, .45), (1.35, 1.35, .9))
        g.tube([(-1.05, 1.05, -.3), (-1.0, 1.0, 2.95)], .05, POLE, 6); cx, cy, r = -.55, .55, 1.55                                                                 # a parasol, from when it was a topsail
        for i in range(12): a, c_ = i * TAU / 12, (i + 1) * TAU / 12; f = lambda u, v: (cx + r * v * math.cos(a + (c_ - a) * u), cy + r * v * math.sin(a + (c_ - a) * u), 3.0 - .75 * v ** 1.4 - .06 * math.sin(math.pi * u) * v); g.grid(f, 2, 4, TL if i % 2 else CR, both=True, sway=lambda u, v: .10 * v, var=.02)
        for a, r in ((-.9, 1.55), (.4, 1.6)): g.lathe([(.30, 0), (.26, .22), (.17, .34), (.02, .38)], C('#d9cdb8'), 12, (r * math.cos(a), r * math.sin(a), 0))      # limpets, to sit on
    ball(x - .55, -z + .55, y + 2.42, .19, 'amber', 1.4, .30)
    g.mark('three', x, -z, y + .88); g.mark('threeat', x + .95, -z - .95, y, 0); g.mark('threerise', x - 1.5, -z - .3, y)
    # ---- Four: rope. Mostly his end of it
    g = stock['four']; x, z = 38.0, 108.4; oa = -math.pi / 2 - .05
    with g.on(x, z, 0, oa):
        g.lathe([(.55, -.2), (.50, .1), (.34, .2), (.30, .9), (.44, 1.0), (.48, 1.18), (.20, 1.24), (.01, 1.24)], OLD, 12); g.tube([(.32 * math.cos(a), .32 * math.sin(a), .22 + .085 * (a / TAU)) for a in np.linspace(0, TAU * 7, 78)], .05, C('#b9986a'), 5); g.tube([(-1.2, 0, 1.10), (1.2, 0, 1.12)], .06, DARKW, 6); g.colbox((0, 0, .6), (.9, .9, 1.3))
        for i, (a, c, r) in enumerate(((-1.7, .5, .50), (-1.5, -.7, .36), (1.6, .75, .44), (-2.4, 1.2, .40), (-1.72, .5, .36))): coil(g, (a, a, -2.75, a, a)[i], (c, c, .2, c, c)[i], .02 if i < 4 else .42, r, 5, mix(C('#b9986a'), SLIME, R(0, .3)))
        for k in (-1, 1): g.tube([(k * 2.7, 1.9, -.4), (k * 2.75, 1.9, 2.9)], .07, POLE, 6)
        hung = lambda u, v: [(u - .5) * 5.4, 1.9 - .35 * v + .10 * math.sin(u * 9), 2.8 - (1.5 + .5 * math.sin(u * 5 + 1)) * v - .5 * math.sin(math.pi * u) * (1 - v * .5)]; NC = C('#8f7a58')        # nets, hung up
        g.tube([hung(u, 0) for u in np.linspace(0, 1, 21)], .025, C('#a98a5c'), 5); g.tube([hung(u, 1) for u in np.linspace(0, 1, 21)], .022, C('#a98a5c'), 4, sway=.10)
        for k in range(-8, 27):
            for sg in (-1, 1): N_ = [(k / 26 + sg * .20 * v + (.2 if sg < 0 else 0), v) for v in np.linspace(0, 1, 7)]; N_ = [hung(a, c) for a, c in N_ if 0 <= a <= 1]; len(N_) > 1 and g.tube(N_, .009, NC, 3, sway=[.02 + .015 * i for i in range(len(N_))])
        for i in range(10): q = hung((i + .5) / 10, 1); g.blob(q, (.09, .06, .06), C('#cf9f5f'), 1, .05, sway=.10)
        for q in range(5): g.blob((-3.3 + R(-.6, .6), 1.0 + R(-.4, .4), .16), (R(.4, .7), R(.35, .6), R(.18, .34)), mix(NC, SLIME, R(.1, .5)), 2, .3, sd=q)                     # and in the only other state nets are ever in
        g.tube([(-1.05, .95, -.3), (-1.0, .95, 2.35), (-.6, .85, 2.62), (-.2, .75, 2.52)], [.06, .05, .04, .025], POLE, 6)
    c_, s_ = math.cos(oa), math.sin(oa); ball(x - .2 * c_ - .75 * s_, -z - .2 * s_ + .75 * c_, y + 2.12, .21, 'amber', 1.5, .20)
    with g.on(x, z, 0, oa): g.mark('four', 0, -1.3, 0); g.mark('fourat', 0, -4.2, 0, math.pi); g.mark('fourrise', .9, .9, 0)
    # ---- Five is somewhere in here
    g = stock['five']; fx, fz = 34.6, 115.6
    for i, (dx, dz, s, t, a) in enumerate(((0, 0, 1.45, 0, 0), (-1.1, .7, 1.1, 0, 1), (1.05, .5, 1.2, 0, 2), (.25, 1.35, 1.35, 0, .4), (-1.5, -.65, .95, 1.42, 2.2), (1.7, -.75, 1.0, 1.38, -.9), (2.1, .9, .9, 0, 0), (-2.0, 1.6, 1.0, .3, 1.), (.9, 2.3, 1.1, 0, 0), (1.9, 1.9, 1.2, 0, 1.3), (-.8, 2.0, 1.2, 0, 2.))): amphora(g, fx + dx, -(fz + dz), gy(fx + dx, fz + dz) - .12, s, rx=t, rz=a, neck=1.75 if i == 0 else 1.)
    g.mark('five', fx, -fz, gy(fx, fz) - .12 + 1.62 * 1.45); g.mark('fiveat', fx - 1.6, -(fz - 1.9), gy(fx - 1.6, fz - 1.9), 0)
    # ---- Six, and across the way, for a little less, Eight
    sx, sz = 16.2, 116.8
    for k, c1, n in ((-1, MD, 'six'), (1, TL, 'eight')):
        g = stock[n]; x, z = sx + .30 * k, sz + 2.0 * k; y = gy(x, z)
        with g.at(x, -z, y + .16, math.pi / 2, (1, 1, -1)): hull(g, 3.4, 1.45, .64, mix(c1, SLIME, .12), C('#8a6a4c'), C('#e6d3a8'), .1, .06, n=16, m=6, fat=.5)
        g.box((x, -z, y + .84), (2.7, .86, .07), PALEW, .02, cell=.6); g.colbox((x, -z, y + .42), (3.0, 1.2, .92)); canopy(x, z + k * .35, 0 if k > 0 else math.pi, 3.8, 2.2, 2.75, CR, c1, .30) if k < 0 else canopy(x, z + .35, 0, 3.8, 2.2, 2.75, CR, c1, .30)
        for i in range(4):                                                    # the same four teapots
            with g.at(x - 1.02 + i * .68, -z, y + .875, .3 * k): c = [GOLD, C('#b5522e'), C('#3f8f9c'), C('#8f5a68')][i]; g.lathe([(.06, 0), (.13, .05), (.15, .13), (.10, .22), (.05, .24), (.02, .29), (.004, .30)], c, 10); g.tube([(.13, 0, .10), (.22, 0, .16), (.26, 0, .24)], [.03, .022, .016], c, 5); g.tube([(-.13, 0, .18), (-.23, 0, .17), (-.22, 0, .08), (-.13, 0, .06)], .016, mix(c, DARKW, .3), 4)
        g.mark(n, x, -(z - k * .55), y + 1.0); g.mark(n + 'rise', x + .9, -(z + k * 1.0), gy(x, z))
    g.mark('aisle', sx + 1.0, -sz, gy(sx + 1, sz)); g.mark('aisleat', sx + 3.0, -sz, gy(sx + 3, sz), 0)
    # ---- and Seven's, which is a very small table with nothing on it
    g = stock['seven']; x, z = 20.9, 113.6; y = gy(x, z); g.box((x, -z, y + .40), (.95, .62, .06), PALEW, .02); [g.tube([(x + a * .38, -z + c * .22, y - .1), (x + a * .36, -z + c * .2, y + .38)], .035, WOOD, 5) for a in (-1, 1) for c in (-1, 1)]; g.colbox((x, -z, y + .25), (.95, .62, .5)); g.lathe([(.24, 0), (.21, .20), (.13, .30), (.02, .33)], C('#d9cdb8'), 12, (x + .1, -z - .95, y)); g.mark('seven', x, -z, y + .43); g.mark('sevenat', x, -(z - 1.15), y, math.pi)
    # some more things worth looking at: what the sea took, in no particular order
    g = G0
    for k in (-1, 1): x, z = tx + k * 2.55, tz - 2.75; y = gy(x, z); g.tube([(x, -z, y - .3), (x + k * .10, -z, y + 1.5), (x + k * .02, -z + .02, y + 2.35), (x - k * .30, -z + .05, y + 2.70), (x - k * .60, -z + .05, y + 2.58)], [.075, .06, .05, .04, .025], POLE, 7); ball(x - k * .60, -z + .05, y + 2.12, .28, 'amber', 1.25, .16); g.colbox((x, -z, y + .8), (.16, .16, 1.8))
    for x, z, r, c in ((30.4, 105.0, .17, 'teal'), (19.8, 106.4, .18, 'teal'), (31.4, 113.6, .19, 'amber'), (22.4, 117.8, .15, 'teal'), (30.8, 118.6, .16, 'amber')): y = gy(x, z); g.tube([(x, -z, y - .2), (x + .03, -z, y + 1.35), (x + .22, -z, y + 1.62), (x + .42, -z, y + 1.58)], [.05, .04, .035, .02], POLE, 6); ball(x + .42, -z, y + 1.58 - r - .10, r, c, .7, .10); g.colbox((x, -z, y + .6), (.12, .12, 1.4))
    for i, (x, z, n) in enumerate(((31.0, 98.6, 3), (18.8, 98.4, 2), (37.4, 104.4, 2), (13.6, 103.6, 2), (37.6, 113.0, 3))):
        for k in range(n): a = R(0, TAU); q = (.0, .55, .62)[k]; e, f = x + q * math.cos(a), z + q * math.sin(a); (crate if (i + k) % 2 else basket)(g, e, -f, gy(e, f), *((R(.5, .68), PALEW, R(0, 1.5), pick([C('#f3e4d0'), C('#e7c8b4'), C('#cfe0da')])) if (i + k) % 2 else (.32, .34, pick([C('#f0dcc8'), C('#3b4a5e'), C('#e2a48c')])))); g.colbox((e, -f, gy(e, f) + .2), (.55, .55, .45))
    for i, (x, z, r) in enumerate(((17.6, 93.0, .8), (27.4, 92.6, .9), (28.8, 94.0, .5), (9.6, 102.4, .9), (41.6, 107.6, 1.1), (41.8, 110.4, .8), (32.0, 123.4, 1.2), (20.6, 123.6, 1.3), (9.8, 114.6, .9))): rock(g, x, z, r, R(.6, .9), sd=30 + i)
    P['mussels'] = [[round(x + q * math.cos(a), 2), round(gy(x, z) + .50 + .05 * k, 2), round(z + q * math.sin(a), 2), round(a, 2)] for x, z in ((17.6, 93.0), (27.4, 92.6), (9.6, 102.4), (41.6, 107.6)) for k, (a, q) in enumerate(((R(0, 6), .1), (R(0, 6), .45), (R(0, 6), .5), (R(0, 6), .4)))]
    # little coloured corals along the rim, because it's a holiday
    for i in range(46):
        a = R(0, TAU); r = R(14.5, 21); x, z = MX + r * math.cos(a), MZ + r * math.sin(a) * .95
        if z < 101 and abs(x - 22.5) < 6 or math.hypot(x - tx, z - tz) < 5: continue
        c = pick([C('#e0776a'), C('#f0b48a'), C('#d9a0b8'), C('#e8c46a')]); y = gy(x, z)
        for k in range(int(R(3, 7))): b_ = R(0, TAU); h = R(.25, .75); g.tube([(x, -z, y - .05), (x + .10 * math.cos(b_), -z + .10 * math.sin(b_), y + h * .5), (x + .24 * math.cos(b_), -z + .24 * math.sin(b_), y + h)], [.05, .04, .045], c, 5)
    P['glow'] = L
    for q in stock.values(): P |= q.pts
    return g, b, v, P, list(stock.values())

if __name__ == '__main__':
    t0 = time.time(); reset(); seed(41); sh = shore(); lo, P = lost(); pl = plants(); so, fl, va, Q, st = souk(); P |= Q; P |= lo.pts; P |= so.pts; P |= sh.pts; gs = [sh, lo, pl, so, fl, va] + st; obs = [to_object(g) for g in gs]; print('  made', round(time.time() - t0, 1))
    with_ = [o for o in obs if o.name in ('shore', 'lost', 'souk') or o.name.startswith('s_')]
    ground = bpy.data.meshes.new('sand'); xs, zs = np.arange(-60, 80, 2.), np.arange(-2, 130, 2.); V = [(x, -z, gy(x, z)) for z in zs for x in xs]; n = len(xs); ground.from_pydata(V, [], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i)[::-1] for j in range(len(zs) - 1) for i in range(n - 1)]); go = bpy.data.objects.new('sand', ground); bpy.context.collection.objects.link(go)
    if '-fast' not in sys.argv: bake_ao(with_, dist=2.2, samples=16)
    def hull_of(n, gs):
        c = Sea(n)
        for g in gs: c.cV += g.cV; c.cF += [tuple(k + c.cn for k in f) for f in g.cF]; c.cn += g.cn
        return collider(c)
    col, col2 = hull_of('tide', gs[:6]), hull_of('stock', st); bpy.data.objects.remove(go) if '-look' not in sys.argv else None
    export('tide', obs + [col, col2], P); print('  done', round(time.time() - t0, 1), 's')
    if '-look' in sys.argv:
        S = shots(); m = go.data; a = m.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); a.data.foreach_set('color_srgb', np.tile([.80, .76, .70, 1.], len(m.vertices)).astype(np.float32)); m.materials.append(obs[0].data.materials[0]); col.hide_render = col2.hide_render = True; obs[5].location = (P['hinge'][0], -P['hinge'][2], P['hinge'][1]); obs[5].rotation_euler = (math.radians(76), 0, 0)
        for n_, e, t, l in (('gate', (22, -84, -4.4), (25, -108, -4.4), 24), ('over', (8, -86, 5), (26, -108, -6), 26), ('throne', (23, -104, -5.2), (26.2, -117, -5.6), 28), ('steps', (-1, -13, -.6), (-9, -2, -1.4), 28), ('west', (25, -108, -4.4), (13, -109, -6.4), 22), ('east', (26, -108, -4.4), (38, -107, -6.4), 22), ('one', (30, -106, -5.0), (35, -100, -6.0), 26), ('six', (24, -112, -4.6), (15, -117.5, -6.4), 26)): look(S + f'tide_{n_}.jpg', e, t, l, (900, 560), sun=(48, 0, -30), samples=6, strength=2.6)
