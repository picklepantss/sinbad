"""The ship on the beach, one lamp at a time. Nobody in town will tell you who it's for.

Pieces, each shown from the stage it was finished: keel, ribs, planks half way up, planks to the top, deck and paint, masts, and at the
very end her sails and flags. Bow looks south (-y); the keel's underside is z = 0. She is about as long as three camels."""
from kit import *
from boats import hull, lateen
L_, B_, D_ = 11.6, 4.1, 1.95
RAW, RAW2, ROSE, ROSE2, CREAMY, SEA_ = C('#c79a66'), C('#b98855'), C('#c2566a'), C('#a8435a'), C('#f3e3c4'), C('#2f7f86')

def shape():
    g = Geo('tmp'); return hull(g, L_, B_, D_, RAW, RAW2, RAW2, 1.75, 1.25, n=26, m=10, fat=.54, z0=D_ + .10)

def rose():
    f = shape(); out = []
    def ob(n): o = Geo(n); out.append(o); return o
    side = lambda s, u, v, k=1.: (lambda p: np.array([s * p[0], p[1], p[2]]))(f(u, v, k))
    # ---- one: a spine, and two ends for it
    o = ob('r1'); bot = [np.array(f(u, 0)) + [0, 0, -.06] for u in np.linspace(.0, 1., 25)]; o.tube(bot, .135, RAW2, 8, squash=1.25)
    for u, sg in ((0., 1), (1., -1)): P = [(0, f(u, v)[1] + sg * .05, f(u, v)[2] - .02) for v in np.linspace(0, 1, 12)]; o.tube(P + [(0, P[-1][1] + sg * .10, P[-1][2] + .50)], .125, RAW, 8, squash=.8)
    for u in np.linspace(.16, .84, 9): p = f(u, 0); o.box((0, p[1], p[2] + .10), (.42, .20, .10), RAW, .02)
    # ---- two: ribs
    o = ob('r2')
    for i, u in enumerate(np.linspace(.10, .90, 15)):
        P = [side(-1, u, v, .955) for v in np.linspace(1, 0, 9)] + [side(1, u, v, .955) for v in np.linspace(0, 1, 9)][1:]; P[0] = P[0] + [0, 0, .28]; P[-1] = P[-1] + [0, 0, .28]; o.tube(P, .062, mix(RAW, RAW2, (i * .37) % 1), 6, squash=1.25)
    for s in (-1, 1): o.tube([side(s, u, .62, .90) for u in np.linspace(.08, .92, 15)], .035, RAW2, 5)
    # ---- three and four: planks, from the bottom, and the top edge
    def planks(o, v0, v1, k, dark=.0):
        W = np.linspace(v0, v1, max(2, int(round((v1 - v0) * 11))) + 1)
        for s in (-1, 1):
            for j, (a, b) in enumerate(zip(W, W[1:])):
                U = np.linspace(0, 1, 27); c = mix(mix(RAW, RAW2, (j * .43) % 1), CREAMY, .10 * (j % 2)); V = []
                for u in U: p, q = side(s, u, a + .004, k), side(s, u, b - .004, k); V += [p, q]
                F_ = [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(26)]; F_ = F_ if s < 0 else [q[::-1] for q in F_]; o.add(V, F_, c, var=.03); o.add(np.array(V) * [.965, .985, 1] + [0, 0, .03], [q[::-1] for q in F_], mix(c, DARKW, .22), var=.02)
    o = ob('r3'); planks(o, .03, .56, 1.0)
    o = ob('r4'); planks(o, .56, 1.0, 1.0)
    for s in (-1, 1): o.tube([side(s, u, 1) + [0, 0, .03] for u in np.linspace(0, 1, 27)], .085, RAW2, 7)
    for y in (-2.6, -1.0, .8, 2.4): w = max(f(.5 - y / L_, v)[0] for v in np.linspace(0, 1, 20)); o.box((0, y, D_ - .12), (w * 1.86, .26, .09), RAW, .02, cell=.8)
    # ---- five: a deck, a little cabin with a window in it, and paint
    o = ob('r5'); seed(3)
    for s in (-1, 1):
        U = np.linspace(0, 1, 27); bands = [(.02, .30, ROSE2), (.30, .62, ROSE), (.62, .86, ROSE), (.86, .93, CREAMY), (.93, 1.0, SEA_)]
        for a, b, c in bands:
            n = 4 if b - a > .2 else 2; W = np.linspace(a, b, n + 1); V = [side(s, u, w, 1.0) * [1.008, 1.004, 1] for u in U for w in W]; F_ = [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(26) for j in range(n)]; o.add(V, F_ if s < 0 else [q[::-1] for q in F_], c, var=.0, blotch=.06)
        V = [side(s, u, w, .955) for u in U for w in np.linspace(.35, 1, 5)]; F_ = [(i * 5 + j, (i + 1) * 5 + j, (i + 1) * 5 + j + 1, i * 5 + j + 1) for i in range(26) for j in range(4)]; o.add(V, [q[::-1] for q in F_] if s < 0 else F_, C('#a87a4e'), var=0)
        o.tube([side(s, u, 1) + [0, 0, .035] for u in np.linspace(0, 1, 27)], .095, SEA_, 7)
    zt = D_ + .02; Y = np.linspace(-4.7, 4.4, 30); hw = [max(f(.5 - y / L_, v)[0] for v in np.linspace(0, 1, 30) if f(.5 - y / L_, v)[2] < zt + .25) * .96 for y in Y]
    for i in range(29): a, b = Y[i], Y[i + 1]; c = mix(C('#c79c6c'), C('#b98a5c'), .5 * (i % 2)); o.add([(-hw[i], a, zt), (hw[i], a, zt), (hw[i + 1], b - .012, zt), (-hw[i + 1], b - .012, zt)], [(0, 1, 2, 3)], c, var=.03)
    # the cabin: just big enough for a chair, with a bench on its roof for whoever is steering
    o.box((0, 3.05, zt + .52), (2.30, 1.90, 1.04), C('#a8674a'), .03, cell=.6); o.box((0, 3.05, zt + 1.09), (2.62, 2.24, .12), SEA_, .04, cell=.7); [o.box((s * 1.24, 3.05, zt + 1.34), (.08, 2.1, .38), ROSE, .02, cell=.6) for s in (-1, 1)]; o.box((0, 4.10, zt + 1.34), (2.5, .08, .38), ROSE, .02, cell=.6)
    A = keel(.66, .92, 7, x=0, z=zt + .06); o.add([(x, 2.085, z) for x, z in A], [tuple(range(len(A)))], C('#3b5669'), glow=.9); o.tube([(x, 2.08, z) for x, z in A] + [(A[0][0], 2.08, A[0][1])], .035, GOLD, 5, cap=False)
    for s in (-1, 1): A = arch(.42, .52, 6, x=0, z=zt + .34); o.add([(s * 1.158, 3.05 - s * x, z) for x, z in A], [tuple(range(len(A)))], C('#3b5669'), glow=.9); o.tube([(s * 1.165, 3.05 - s * x, z) for x, z in A] + [(s * 1.165, 3.05 - s * A[0][0], A[0][1])], .03, CREAMY, 5, cap=False)
    # the board at the stern, with what she's called on it, for people who don't read: a rose
    f1 = f(0, 1); yb, zb = f1[1] - .02, f1[2] + .98; [o.tube([(s * .34, yb, f1[2] - .15), (s * .34, yb, zb - .1)], .05, SEA_, 6) for s in (-1, 1)]; H_ = [(.12, -.75), (.62, -.10), (.86, .34), (.72, .62), (.34, .80), (0, .92)]; O = [(x, z) for x, z in H_] + [(-x, z) for x, z in H_[:-1][::-1]]
    for y, sg in ((yb + .06, 1), (yb - .04, -1)): o.add([(x, y, zb + z) for x, z in O], [tuple(range(len(O)))[::-1] if sg > 0 else tuple(range(len(O)))], ROSE2, var=.02)
    o.tube([(x, yb + .02, zb + z) for x, z in O] + [(O[0][0], yb + .02, zb + O[0][1])], .055, GOLD, 6, cap=False)
    for r, k, c in ((.30, 7, C('#f2b8b4')), (.215, 7, C('#e58a94')), (.13, 5, C('#c2465e')), (.055, 5, GOLD)): V = [(rr * math.sin(t), yb + .072 + (.30 - r) * .06, zb + .33 + rr * math.cos(t)) for t in np.arange(k * 6) * TAU / (k * 6) for rr in [r * (.80 + .20 * abs(math.cos(k * t / 2 + r * 9)))]]; o.add(V, [tuple(range(len(V)))], c, var=0, blotch=0)
    for s in (-1, 1): V = [(s * x, yb + .068, zb + z) for x, z in ((.20, .08), (.42, -.06), (.52, .10), (.34, .18))]; o.add(V, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], C('#4f8f5a'), var=0)
    for s in (-1, 1):                                                              # and eyes, so that she can see where she's going
        def at(du, dv, k): p = side(s, .855 + du / L_, .70 + dv / 3.1); q = side(s, .860 + du / L_, .70 + dv / 3.1); r = side(s, .855 + du / L_, .705 + dv / 3.1); n = np.cross(q - p, r - p); n /= np.linalg.norm(n); n *= np.sign(n[0] * s); return p + n * (k + .012)
        for rr, dd, k in ((.32, .010, WHITE), (.205, .022, SEA_), (.112, .032, C('#2a2530'))): T_ = np.arange(20) * TAU / 20; V = [at(0, 0, dd)] + [at(rr * 1.3 * math.cos(q), rr * math.sin(q) * (.88 if rr > .3 else 1), dd) for q in T_]; o.add(V, [(0, 1 + i, 1 + (i + 1) % 20) if s < 0 else (0, 1 + (i + 1) % 20, 1 + i) for i in range(20)], k, var=0, blotch=0)
        o.tube([at(.46 * math.cos(q), .36 * math.sin(q) + .02, .03) for q in np.linspace(.35, 2.8, 11)], .028, C('#2a2530'), 5)
    o.tube([(0, f1[1] + .16, f1[2] + .20), (0, f1[1] + .22, f1[2] - .5), (0, f1[1] + .16, 1.6), (0, f1[1] - .02, .55)], [.07, .10, .16, .20], RAW2, 7, squash=.42); o.tube([(0, f1[1] + .16, f1[2] + .22), (0, f1[1] - .8, f1[2] + .36), (0, 3.75, zt + 1.98)], [.045, .042, .035], WOOD, 6)
    # ---- six: something to hang the wind on
    o = ob('r6'); o.tube([(0, -.9, zt - .3), (0, -1.1, 8.6)], [.15, .08], WOOD, 9); o.blob((0, -1.1, 8.68), .13, GOLD, 1); o.tube([(0, -5.6, zt + 1.55), (0, -7.5, zt + 2.35)], [.09, .05], WOOD, 7)
    for s in (-1, 1): [o.tube([side(s, u, 1) + [0, 0, .05], (0, -1.08, 7.7)], .014, PALEW, 4) for u in (.42, .50, .58, .66)]
    o.tube([(0, -7.45, zt + 2.3), (0, -1.1, 8.4)], .014, PALEW, 4); o.tube([(0, 5.55, 4.55), (0, -1.1, 8.4)], .014, PALEW, 4)
    # ---- the sail, rolled up; and at the very end, not
    ya, yb_ = np.array([.28, -5.2, 3.55]), np.array([.28, 2.5, 9.4]); o = ob('furled'); n_ = 26; o.tube([ya + (yb_ - ya) * t + [0, 0, .12 * math.sin(math.pi * t) - .12] for t in np.linspace(.03, .97, n_)], [.10 + .055 * abs(math.sin(i * 1.05)) for i in range(n_)], CREAMY, 8); o.tube([ya + (yb_ - ya) * t + [0, 0, .12 * math.sin(math.pi * t)] for t in np.linspace(-.04, 1.04, 9)], np.r_[.03, np.full(7, .06), .025], WOOD, 6)
    o = ob('sail'); tack = np.array([.28, 3.1, 3.75]); lateen(o, None, tuple(ya), tuple(yb_), tuple(tack), CREAMY, (), nu=20, belly=1.25); nrm = np.cross(yb_ - ya, tack - ya); nrm /= np.linalg.norm(nrm)
    def on(u, v, k): p = ya + (yb_ - ya) * u; q = p + (tack - p) * v; return q + nrm * (1.25 * math.sin(math.pi * min(1, v * 1.02)) * math.sin(math.pi * (u * .8 + .1)) * (1 - v * .4) + k)
    def petal(cx, cy, r, k, n, c, turn=0.):                                      # laid on the cloth, both sides: x along the yard, y down from it, in metres
        for sg in (1, -1):
            T_ = np.arange(n * 8) * TAU / (n * 8); V, S_ = [], []
            for q in np.linspace(0, 1, 5):
                for t in T_: R_ = r * q * (.76 + .24 * abs(math.cos(n * (t + turn) / 2))); v = cy + R_ * math.sin(t); u = cx + R_ * math.cos(t) / max(.3, 1 - v); V.append(on(u, v, sg * k)); S_.append(.30 * math.sin(math.pi * v) * math.sin(math.pi * u))
            m = n * 8; F_ = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(4) for j in range(m)]; o.add(V, F_ if sg > 0 else [q[::-1] for q in F_], c, sway=np.array(S_), var=0, blotch=.03)
    for r, k, n, c, a in ((.175, .012, 7, C('#efb0ae'), 0), (.128, .020, 7, C('#dd7f8c'), .45), (.082, .028, 5, ROSE, .2), (.036, .036, 5, GOLD, 0)): petal(.44, .36, r, k, n, c, a)
    o = ob('flags')
    def flag(p, c, L=1.1, w=.36): p = np.array(p, float); o.grid(lambda u, v: p + [0, u * L, (v - .5) * w * (1 - u * .9)], 8, 2, c, both=True, sway=lambda u, v: u)
    flag((0, -1.1, 8.45), ROSE, 1.7, .46)
    for i in range(9): t = (i + .7) / 9; p = np.array([0, -7.45, zt + 2.3]) * (1 - t) + np.array([0, -1.1, 8.4]) * t - [0, 0, .17]; flag(p, [ROSE, CREAMY, SEA_, GOLD][i % 4], .52, .34)
    for i in range(9): t = (i + .6) / 9; p = np.array([0, 5.55, 4.55]) * (1 - t) + np.array([0, -1.1, 8.4]) * t - [0, 0, .17]; flag(p, [GOLD, SEA_, CREAMY, ROSE][i % 4], .52, .34)
    for y, z in ((-7.3, zt + 1.95), (4.35, zt + 2.35)): lantern(o, 0, y, z - .62, 1.6, cord=.22)
    return out, {'helm': [0, round(zt + 1.15, 3), -3.35, math.pi], 'deck': [0, round(zt, 3), 0, 0], 'bow': [0, round(zt, 3), 4.1, 0], 'mast': [0, round(zt, 3), .9, 0], 'top': [0, 8.6, 1.1, 0]}

if __name__ == '__main__':
    t0 = time.time(); reset(); seed(31); gs, P = rose(); obs = [to_object(g) for g in gs]; own_ = {o.name: o for o in obs}
    for n in own_: own_[n].hide_render = n in ('r3', 'r4')
    bake_ao([own_[n] for n in ('r1', 'r2', 'r5', 'r6', 'furled')], dist=1.6, samples=24)
    for n in own_: own_[n].hide_render = n in ('r5', 'r6', 'furled', 'sail', 'flags')
    bake_ao([own_[n] for n in ('r3', 'r4')], dist=1.6, samples=24); P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for g in gs for l in g.lamps]; export('rose', obs, P)
    if '-look' in sys.argv:
        S = shots(); V = {'a': ['r1', 'r2'], 'b': ['r1', 'r2', 'r3'], 'c': ['r1', 'r2', 'r3', 'r4'], 'd': ['r1', 'r5', 'r6', 'furled'], 'e': ['r1', 'r5', 'r6', 'sail', 'flags']}
        for k, L in V.items():
            for n in own_: own_[n].hide_render = n not in L
            look(S + f'rose_{k}.jpg', (-9.5, -13, 6.0), (0, -.2, 2.9 if k < 'd' else 3.9), 34, (640, 520), sun=(50, 0, -40), samples=8)
        look(S + 'rose_f.jpg', (7.5, 15, 6.5), (0, .5, 3.6), 36, (640, 520), sun=(50, 0, 120), samples=8)
    print('  done', round(time.time() - t0, 1), 's')
