"""The Lentil, a trading dhow, a skiff, the tea raft and the sea arch."""
from kit import *
S = __import__('tempfile').gettempdir() + '/'
def hull(g, L, B, D, col, inner, rim, bow=.55, stern=.3, n=26, m=9, fat=.62, z0=0., stripe=None, transom=0., post=1.):
    """A planked shell. Bow looks south (-y). Returns the rim's outline function."""
    def f(u, v, k=1.):
        y = (u - .5) * -L; q = abs(2 * u - 1); wdt = B / 2 * max(1e-3, 1 - q ** (2.6 if u > .5 else 3.2)) ** fat; wdt = max(wdt, transom * B / 2 * (1 - u) * 2 * (u < .5)); a = v * math.pi / 2; sheer = (bow * max(0, 2 * u - 1) ** 2.2 + stern * max(0, 1 - 2 * u) ** 2.4); depth = D * (1 - .55 * q ** 3)
        return wdt * math.sin(a) ** .72 * k, y - (.5 * L * .16 * max(0, 2 * u - 1) ** 2 * math.sin(a)), z0 - depth * math.cos(a) ** .85 * k + sheer * math.sin(a) + (1 - k) * .1
    for s in (-1, 1):
        def sk(u, v): x, y, z = f(u, v); return [s * x, y, z]
        def cl(u, v): w = int(v * 7.99); c = mix(col, DARKW if w % 2 else WHITE, .10); return stripe if stripe is not None and v > .87 else c
        def si(u, v): x, y, z = f(u, v, .93); return [s * x, y, z]
        if s < 0: g.grid(sk, n, m, cl); g.grid(lambda u, v: si(1 - u, v), n, m, inner)
        else: g.grid(lambda u, v: sk(1 - u, v), n, m, lambda u, v: cl(1 - u, v)); g.grid(si, n, m, inner)
        g.tube([[s * f(u, 1)[0], f(u, 1)[1], f(u, 1)[2] + .02] for u in np.linspace(0.0, 1.0, n + 1)], .055 * (L / 5) ** .5, rim, 6)
    for u, sg in ((0., 1), (1., -1)): g.tube([(0, f(u, v)[1] + sg * .002 * L, f(u, v)[2] + (.05 * L / 5 if v > .97 else 0)) for v in np.linspace(0, post if u == 0 else 1, 9)], .0085 * L if L > 10 else .012 * L, mix(col, DARKW, .25), 7)              # stem and sternpost
    return f
def lateen(g, mast, yard_a, yard_b, tack, col, patches=(), stripes=None, nu=16, belly=.8):
    """A three-cornered sail hung from a long slanting yard; the third corner is `tack`."""
    a, b, c = (np.array(q, float) for q in (yard_a, yard_b, tack)); g.tube([a + (b - a) * t + [0, 0, .12 * math.sin(math.pi * t)] for t in np.linspace(-.04, 1.04, 9)], np.r_[.03, np.full(7, .055), .025], WOOD, 6)
    nrm = np.cross(b - a, c - a); nrm /= np.linalg.norm(nrm)
    def f(u, v): p = a + (b - a) * u; q = p + (c - p) * v; return q + nrm * belly * math.sin(math.pi * min(1, v * 1.02)) * math.sin(math.pi * (u * .8 + .1)) * (1 - v * .4)
    def cc(u, v):
        k = stripes if stripes is not None and .80 < v < .90 else col; k = k * (1 - .07 * (int(u * 15.9) % 2))
        for (pu, pv, r, pc) in patches:
            if abs(u - pu) < r and abs(v - pv) < r * 1.3: k = pc
        return k
    g.grid(f, nu * 2, nu, cc, sway=lambda u, v: .30 * math.sin(math.pi * v) * math.sin(math.pi * u), var=0, blotch=.03)
def eye(g, x, y, z, s, r, rz): 
    with g.at(x, y, z, rz=rz): g.lathe([(r, 0), (r * .96, .03), (.01, .035)], WHITE, 14, rx_(g)) if False else None
def lentil():
    """Tamra's boat: small, round and the colour of lentils."""
    g = Geo('hull'); f = hull(g, 4.7, 2.35, .85, C('#d9733f'), C('#b98a5c'), C('#2f7f86'), .62, .34, stripe=C('#f1e4c8'), fat=.5)
    for y, w in ((-.95, 1.72), (.35, 2.05), (1.45, 1.62)): g.box((0, y, -.12), (w, .34, .07), PALEW, .02)
    g.box((0, .1, -.5), (1.15, 3.3, .06), C('#a87a4e'), .02, cell=.5)
    for s in (-1, 1):                                                                # painted eyes on the bow: the boat likes to see where she is going
        px, py, pz = f(.83, .80); a = .74; c = np.array([s * (px + .035), py, pz]); n = np.array([s * math.cos(a), -math.sin(a), -.1]); n /= np.linalg.norm(n); t = np.cross([0, 0, 1], n); t /= np.linalg.norm(t); b = np.cross(n, t)
        for rr, dd, k in ((.215, .0, WHITE), (.14, .012, C('#2f7f86')), (.075, .02, C('#2a2530'))): v = [c + n * dd + t * rr * 1.25 * math.cos(q) + b * rr * math.sin(q) * (.9 if rr > .2 else 1) for q in np.arange(16) * TAU / 16]; g.add(v, [tuple(range(16))], k, var=0, blotch=0)
        g.tube([c + n * .01 + t * .30 * math.cos(q) + b * (.24 * math.sin(q) + .02) for q in np.linspace(.5, 2.7, 8)], .018, C('#2a2530'), 5)
    g.tube([(0, 2.35, .3), (0, 2.5, -.2), (0, 2.45, -.8)], [.05, .08, .1], WOOD, 6); g.tube([(0, 2.4, .36), (0, 1.55, .42)], .035, WOOD, 6)
    g.tube([(0, -2.75, .5), (0, -3.05, .95)], [.07, .05], C('#2f7f86'), 7); g.blob((0, -3.08, 1.02), .09, SAFF, 1)
    basket(g, .52, .9, -.48, .24, .28, C('#e8892f')); coil(g, -.5, 1.0, -.48, .22, 3); pot(g, .55, -1.5, -.48, .13, C('#3f8f9c')); g.blob((-.45, -1.45, -.32), (.3, .24, .17), C('#c96a83'), 2, .06)
    m = Geo('mast'); m.tube([(0, 0, -.6), (0, 0, 3.6)], [.09, .06], WOOD, 8); m.blob((0, 0, 3.66), .08, SAFF, 1); m.tube([(0, 0, 3.5), (0, -2.7, .55)], .012, PALEW, 4)
    lantern(m, 0, -.24, 1.9, 1.3, cord=.3); m.tube([(0, 0, 2.62), (0, -.24, 2.62)], .03, WOOD, 5)
    s = Geo('sail'); lateen(s, None, (0, -2.0, 1.15), (0, 1.35, 4.55), (0, 2.05, .95), C('#f2e6cd'), ((.36, .42, .075, C('#c96a83')), (.62, .22, .06, C('#4f9c8c')), (.5, .68, .07, SAFF)), belly=.62)
    fl = Geo('flag'); fl.grid(lambda u, v: [0, u * 1.0, (v - .5) * .3 * (1 - u * .85)], 8, 2, MADDER, sway=lambda u, v: u)
    return [g, m, s, fl], {'mast': [0, 0, -.35, 0], 'tiller': [0, .1, 1.25, 0], 'goat': [0, 0.03, -1.55, 0], 'lamp': [0, 1.95, -.6, 0]}
def stern(g, f):
    """The captain's cabin: planks that lean out from the hull to a tall painted board."""
    W1, W2 = C('#7d4f36'), C('#8a5a3c'); Y = [3.2, 4.5, 5.8, 7.2, 8.66]; S_ = []
    for y in Y:
        u = max(0., .5 - y / 17); hw = max([f(u, v)[0] for v in np.linspace(0, 1, 60) if f(u, v)[2] < .45] + [.16]); t = 2.05 if y < 8 else 1.86; S_.append([(hw * .96, y, .30), (hw + (t - hw) * .72, y, 1.05), (t, y, 1.45), (t, y, 2.28)])
    for s in (-1, 1):
        for A, B in zip(S_, S_[1:]):
            for k in range(3): v = [(s * p[0], p[1], p[2]) for p in (A[k], B[k], B[k + 1], A[k + 1])]; g.add(v, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [W1, W2, W1][k], var=.03)
    g.add([(-2.05, 3.2, .1), (2.05, 3.2, .1), (2.05, 3.2, 2.28), (-2.05, 3.2, 2.28)], [(0, 1, 2, 3)], W1, var=.03); g.add([(-2.2, 7.4, 2.35), (2.2, 7.4, 2.35), (1.86, 8.66, 2.35), (-1.86, 8.66, 2.35)], [(0, 1, 2, 3)], C('#2d6f7a'), var=.03)
    half = [(.16, .22), (S_[-1][1][0], 1.05), (1.90, 1.45), (1.98, 2.62), (1.60, 2.66), (1.15, 2.74), (.66, 2.92), (.28, 3.10), (0, 3.34)]; O = half + [(-x, z) for x, z in half[:-1][::-1]]; n = len(O)
    for y, r in ((8.70, 1), (8.58, -1)): g.add([(x, y, z) for x, z in O], [tuple(range(n))[::-1] if r > 0 else tuple(range(n))], W2, var=.02)
    g.tube([(x, 8.65, z) for x, z in O] + [(O[0][0], 8.65, O[0][1])], .075, C('#2d6f7a'), 6, cap=False)
    for s in (-1, 1): g.box((s * 2.06, 8.02, 2.64), (.10, 1.26, .60), C('#2d6f7a'), .02, cell=.7, taper=0.)
    g.add([(-1.84, 8.705, 2.34), (1.84, 8.705, 2.34), (1.84, 8.705, 2.62), (-1.84, 8.705, 2.62)][::-1], [(0, 1, 2, 3)], C('#2f4f86'), var=.02)
    for i in range(11): x = -1.65 + i * .33; g.add([(x - .10, 8.712, 2.48), (x, 8.712, 2.36), (x + .10, 8.712, 2.48), (x, 8.712, 2.60)][::-1], [(0, 1, 2, 3)], [GOLD, C('#e6d3a8')][i % 2], var=0, blotch=0)
    g.add([((.17 if q % 2 else .10) * math.cos(q * TAU / 16), 8.712, 2.90 + (.17 if q % 2 else .10) * math.sin(q * TAU / 16)) for q in range(16)][::-1], [tuple(range(16))], GOLD, var=0, blotch=0)
    g.box((0, 8.86, .28), (.12, .34, 1.7), DARKW, .02, cell=.8)
def dhow():
    g = Geo('dhow'); f = hull(g, 17, 5.2, 2.6, C('#8a5a3c'), C('#a87a4e'), C('#2d6f7a'), 2.6, 1.7, n=30, m=11, fat=.55, z0=.8, stripe=C('#e6d3a8'))
    g.box((0, 0, .1), (4.2, 11.5, .1), C('#b98f62'), .02, cell=.6); stern(g, f); g.box((0, 5.3, 2.28), (4.4, 4.4, .16), C('#2d6f7a'), .04)
    for x in (-1.2, 0, 1.2): P = arch(.62, .95, 6, x=x, z=.6); g.add([(a, 3.18, b) for a, b in P], [tuple(range(len(P)))], C('#3b5669'), glow=1); P = keel(.62, .95, 6, x=x * .82, z=1.28); g.add([(-a, 8.705, b) for a, b in P], [tuple(range(len(P)))], C('#3b5669'), glow=1); g.tube([(-a, 8.71, b) for a, b in P] + [(-P[0][0], 8.71, P[0][1])], .035, GOLD, 5, cap=False)
    for s in (-1, 1):
        g.box((s * 2.12, 5.35, 2.64), (.10, 4.1, .60), C('#2d6f7a'), .02, cell=.7); g.box((s * 2.12, 5.35, 2.98), (.20, 4.3, .09), mix(GOLD, WOOD, .25), .03, cell=.7)            # a carved side to the captain's deck
        for i in range(9):
            y = 3.6 + i * .44; o_ = s * 2.18; v = [(o_, y - .11, 2.65), (o_, y, 2.49), (o_, y + .11, 2.65), (o_, y, 2.83)]; g.add(v, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [GOLD, C('#e6d3a8')][i % 2], var=0, blotch=0); o_ = s * 2.06; v = [(o_, q, z) for _, q, z in v]; g.add(v, [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], [GOLD, C('#e6d3a8')][i % 2], var=0, blotch=0)
    for x, y in ((-1, -2), (1.1, -2.4), (.2, -3.0), (-1.2, 1.4), (1.2, 1.0)): crate(g, x, y, .15, .9, PALEW, R(0, 1), pick([C('#e8892f'), C('#7a9a48'), None]))
    for i in range(5): g.lathe([(.1, 0), (.24, .3), (.3, .6), (.1, 1.0), (.14, 1.1)], C('#c98a63'), 9, (R(-1.4, 1.4), R(-.6, .6), .15))
    g.tube([(0, -.6, 0), (0, -.9, 9.6)], [.2, .11], WOOD, 9); g.tube([(0, 3.4, 2), (0, 3.6, 7.6)], [.15, .08], WOOD, 8); g.tube([(-1.95, 7.25, 2.3), (-1.95, 7.25, 4.75), (-1.95, 7.40, 4.92), (-1.95, 7.62, 5.0), (-1.95, 7.92, 4.95)], [.08, .06, .05, .045, .04], WOOD, 7); lantern(g, -1.95, 7.9, 3.95, 2.0, cord=.40); g.tube([(0, -7.9, 2.4), (0, -7.9, 4.55), (0, -8.05, 4.72), (0, -8.28, 4.80), (0, -8.58, 4.75)], [.08, .06, .05, .045, .04], WOOD, 7); lantern(g, 0, -8.55, 3.8, 1.9, cord=.38)
    lateen(g, None, (.35, -7.2, 3.4), (.35, 3.6, 13.2), (.35, 3.0, 2.8), C('#eddcbc'), (), belly=1.6); lateen(g, None, (-.25, 1.0, 3.4), (-.25, 6.6, 10.2), (-.25, 7.9, 5.9), C('#eddcbc'), (), nu=11, belly=.8)
    return [g], {}
def skiff():
    g = Geo('skiff'); hull(g, 3.6, 1.5, .55, C('#4f8f9c'), C('#a87a4e'), C('#e6d3a8'), .4, .25, n=16, m=6, fat=.5); [g.box((0, y, -.06), (1.2, .26, .05), PALEW, .015) for y in (-.7, .5)]; coil(g, .1, -.1, -.3, .2, 3); g.tube([(.5, .9, .12), (-.35, -1.2, .16)], .025, PALEW, 5); return [g], {}
def raft():
    """Tea, halfway. Run by a man who is not in a hurry."""
    g = Geo('raft')
    for i in range(9): g.tube([(-2 + i * .5, -2.4 + R(-.1, .1), 0), (-2 + i * .5, 2.4 + R(-.1, .1), 0)], .25, mix(WOOD, STONE, R(.1, .5)), 8)
    for y in (-1.6, 1.6): g.box((0, y, .27), (4.5, .22, .08), DARKW, .02)
    g.box((0, 0, .32), (3.9, 4.0, .06), PALEW, .01, cell=.5)
    for sx in (-1, 1):
        for sy in (-1, 1): g.tube([(sx * 1.7, sy * 1.7, .3), (sx * 1.7, sy * 1.7, 2.6)], .06, C('#2f7f86'), 7)
    V = [[-2.1, -2.1, 2.55], [2.1, -2.1, 2.55], [2.1, 2.1, 2.55], [-2.1, 2.1, 2.55], [0, 0, 3.9]]
    for k in range(4):
        a, b, t = np.array(V[k]), np.array(V[(k + 1) % 4]), np.array(V[4])
        for i in range(6): p, q = a + (b - a) * i / 6, a + (b - a) * (i + 1) / 6; c, c2 = C('#b5523f'), C('#e6c98e'); fn = lambda u, v: (p + (q - p) * u) * (1 - v) + t * v - np.array([0, 0, .28]) * math.sin(math.pi * v); [g.grid(lambda u, v: fn(u, va + (vb - va) * v), 1, max(1, int((vb - va) * 7)), ck, both=True, sway=.03, var=0) for va, vb, ck in ((0, .06, c), (.06, .14, c2), (.14, .19, c), (.19, .22, c2), (.22, 1, c))]; [g.add([p + (q - p) * (j / 3), p + (q - p) * ((j + .5) / 3) - [0, 0, .22], p + (q - p) * ((j + 1) / 3)], [(0, 1, 2)], c2 if j % 2 else c, sway=[0, .3, 0], var=0) for j in range(3)]
    g.blob((0, 0, 3.98), .12, SAFF, 1); g.lathe([(.05, 0), (.5, .02), (.5, .06), (.12, .1), (.1, .34), (.62, .38), (.64, .44), (.6, .46)], C('#b9824e'), 14, (0, -.7, .35)); g.lathe([(.12, 0), (.2, .1), (.17, .24), (.07, .34), (.03, .4)], SAFF, 10, (.15, -.75, .8)); g.tube([(.32, -.75, .9), (.52, -.75, 1.08)], [.04, .02], SAFF, 5)
    for i in range(4): a = i * 1.5 + .4; g.lathe([(.04, 0), (.055, .1)], C('#b5522e'), 7, (.38 * math.cos(a), -.7 + .38 * math.sin(a), .8))
    for a in (.2, 2.2, 4.4): g.blob((1.15 * math.cos(a), -.7 + 1.0 * math.sin(a), .46), (.34, .34, .13), pick(CLOTH), 2, .05)
    for sx, sy in ((-1, -1), (1, -1), (1, 1)): lantern(g, sx * 1.7, sy * 1.7, 2.05, 1.4, cord=.15)
    pot(g, 1.4, 1.3, .35, .24, plant=True); crate(g, -1.3, 1.3, .35, .5, fill=C('#e8892f')); g.tube([(2.2, -2.2, .3), (2.2, -2.2, 1.3)], .04, WOOD, 5); g.box((2.2, -2.27, 1.35), (.9, .05, .45), C('#f1e4c8'), .015)
    return [g], {'man': [0, .35, -.95, math.pi], 'sign': [2.2, 1.35, 2.31, 0]}
def seaarch():
    """Two old rocks holding hands."""
    g = Geo('arch'); seed(5)
    def f(u, v):
        a = math.pi * u; q = v * TAU; c = np.array([15 * math.cos(a) * (1 + .12 * math.sin(a * 3 + .6)), 2.4 * math.sin(a * 2), -4 + 22 * math.sin(a) ** .62]); up = np.array([math.cos(a) * .9, .1, math.sin(a) + .05]); up /= np.linalg.norm(up); side = np.array([0, 1., 0])
        r = 2.5 + 3.4 * abs(math.cos(a)) ** 2.2 + .5 * math.sin(u * 23); d = up * math.cos(q) + side * math.sin(q) * .92; p = c + d * r; n1 = float(noise3(p, .22, 1)); n2 = float(noise3(p * [1, 1, 2.2], .55, 2)); n3 = float(noise3(p * [1, 1, 3.5], 1.1, 3)); return c + d * r * (1 + .34 * n1 + .18 * n2 + .08 * n3) + np.array([0, 0, .25 * math.floor(3 * n2)])
    def col(u, v):
        p = f(u, v); band = math.sin(p[2] * 1.5 + 2.2 * float(noise3(p, .15, 6))); c = mix(C('#cda088'), C('#b07f72'), float(smooth(-.2, .3, band))); c = mix(c, C('#ecd3b4'), .7 * float(smooth(.55, .8, band))); c = mix(c, C('#5f8580'), .75 * float(smooth(1.6, -.6, p[2]))); top = math.cos(v * TAU) * math.sin(math.pi * u); return mix(c, mix(C('#8fae58'), C('#b9bd6c'), .5 + .5 * float(noise3(p, .5, 9))), float(smooth(.35, .7, top + .35 * float(noise3(p, .4, 8)))))
    g.grid(f, 84, 30, col)
    for i in range(12): a = R(0, TAU); s = pick((-1, 1)); g.blob((s * 15.5 + 6.5 * math.cos(a), 6 * math.sin(a), R(-.6, .4)), (R(1, 2.2), R(1, 2), R(.8, 1.5)), mix(C('#b07f72'), C('#5f8580'), R(.2, .8)), 2, .34, sd=i, top=C('#cda088'))
    for i in range(7): t = .22 + .56 * i / 6; a = math.pi * t; leaves(g, (15 * math.cos(a), 2.0 * math.sin(a * 2), -4 + 22 * math.sin(a) ** .62 + 2.3), (1.6, 1.4, .8), mix(LEAF, OLIVE, R()), 40, .6)
    for i in range(7): t = .30 + .40 * i / 6; a = math.pi * t; zz = -4 + 22 * math.sin(a) ** .62 - 2.4; ln = R(1.5, 4); g.tube([(15 * math.cos(a), 2 * math.sin(a * 2), zz + .5), (15 * math.cos(a), 2 * math.sin(a * 2), zz - ln)], .02, DARKW, 3); lantern(g, 15 * math.cos(a), 2 * math.sin(a * 2), zz - ln - .7, 2.4, pick([SAFF, C('#7fb0a8')]), cord=.2)
    return [g], {}
if __name__ == '__main__':
    names = [a for a in sys.argv[1:] if a[0] != '-'] or ['lentil', 'dhow', 'skiff', 'raft', 'seaarch']
    for n in names:
        reset(); seed(31); gs, P = globals()[n](); lamps = sum((g.lamps for g in gs), []); obs = [to_object(g, lamps) for g in gs]; bake_ao(obs, dist=1.2 if n in ('lentil', 'skiff', 'raft') else 3); P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in lamps if l[3] != .8 and l[3] < 2]; export(n, obs, P)
        if '-look' in sys.argv: k = {'lentil': 1, 'dhow': 3.4, 'skiff': .8, 'raft': 1.1, 'seaarch': 5.5}[n]; look(S + f'boat_{n}.jpg', (-6 * k, -8 * k, 3.4 * k), (0, 0, 1.3 * k), 38, (760, 560), sun=(50, 0, -40))
