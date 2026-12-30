"""The Chickpea. Forty years on dry land, and mended with whatever was nearest: a table, two shutters, half a cupboard, somebody's good sheets.

She's drawn with her bow to the south (-y), standing on the sand (z = 0), her deck a little higher than a tall man's head would like.
Her cabin is drawn separately, somewhere else, because in it you are at sea. And everything on board that is iron comes away in your hand."""
from kit import *
from boats import hull, lateen
OLDW, OLDP, IRON, DK = C('#a5795a'), C('#c9a983'), C('#4c4a55'), 1.55
TEALW, RUST, CREAM, OCHRE = C('#6fa09c'), C('#b8603e'), C('#ecdcb8'), C('#d9a854')
L, B, DEEP, RIM = 17., 5.8, 2.55, 2.25

def half(f, y): return max(f(max(.02, min(.98, .5 - y / L)), v)[0] for v in np.linspace(.4, 1, 12))
def wide(f, y, z):                                                            # how far it is from the middle to the side, here, at this height
    b = 0.
    for v in np.linspace(.12, 1, 23):
        lo, hi = 0., 1.
        for _ in range(18): m = (lo + hi) / 2; lo, hi = (m, hi) if f(m, v)[1] > y else (lo, m)
        x, _, h = f(lo, v)
        if h <= z + .03: b = max(b, x)
    return b
def eyes(g, f):
    for s in (-1, 1):
        p = np.array(f(.86, .84)) * [s, 1, 1]; a = .80; c = p + [s * .05, 0, 0]; nn = np.array([s * math.cos(a), -math.sin(a), -.1]); nn /= np.linalg.norm(nn); t = np.cross([0, 0, 1], nn); t /= np.linalg.norm(t); b = np.cross(nn, t)
        for rr, dd, k in ((.50, .02, mix(WHITE, OLDP, .2)), (.32, .038, C('#3f8f97')), (.165, .054, C('#3a3038'))): g.add([c + nn * dd + t * rr * 1.25 * math.cos(q) + b * rr * math.sin(q) * .9 for q in np.arange(20) * TAU / 20], [tuple(range(20))], k, var=.02, blotch=.06)
        g.tube([c + nn * .03 + t * .70 * math.cos(q) + b * (.56 * math.sin(q) + .05) for q in np.linspace(.5, 2.7, 10)], .042, C('#3a3038'), 5)

def ship():
    g = Geo('hull'); PATCH = {}                                              # (first plank, last, from, to) -> what it's mended with
    for s, u0, u1, v0, v1, c in ((-1, .30, .52, .30, .72, CREAM), (-1, .52, .60, .20, .55, RUST), (1, .60, .74, .42, .84, TEALW), (1, .26, .36, .24, .60, OCHRE), (-1, .74, .82, .50, .80, OCHRE), (1, .42, .50, .10, .40, CREAM)): PATCH.setdefault(s, []).append((u0, u1, v0, v1, c))
    f = hull(g, L, B, DEEP, OLDW, mix(OLDW, DARKW, .25), mix(OLDW, DARKW, .35), 2.5, .85, n=34, m=11, fat=.52, z0=RIM, stripe=mix(TEALW, OLDP, .22), transom=.80, post=.34)
    for s in PATCH:                                                          # a patch is planks the other way about, nailed on
        for u0, u1, v0, v1, c in PATCH[s]:
            n = max(3, int((u1 - u0) * L / .34))
            for i in range(n):
                a, b = u0 + (u1 - u0) * i / n + .0006, u0 + (u1 - u0) * (i + 1) / n - .0006; e0, e1 = v0 + R(-.03, .02), v1 + R(-.02, .03); cc = mix(c, DARKW, R(.02, .16)); V = np.linspace(e0, e1, 6); P = []
                for v in V:
                    for u in (a, b): p = np.array(f(u, v)); q1, q2 = np.array(f(u + .004, v)) - p, np.array(f(u, min(1, v + .01))) - np.array(f(u, min(1, v + .01) - .01)); nn = np.cross(q1, q2); nn /= np.linalg.norm(nn) + 1e-9; nn *= np.sign(nn[0]) or 1; P.append((p + nn * .055) * [s, 1, 1]); P.append((p - nn * .03) * [s, 1, 1])
                F = []; k = lambda j, u, o: 4 * j + 2 * u + o
                for j in range(5): F += [(k(j, 0, 0), k(j, 1, 0), k(j + 1, 1, 0), k(j + 1, 0, 0)), (k(j, 0, 1), k(j, 0, 0), k(j + 1, 0, 0), k(j + 1, 0, 1)), (k(j, 1, 0), k(j, 1, 1), k(j + 1, 1, 1), k(j + 1, 1, 0))]
                F += [(k(0, 0, 1), k(0, 1, 1), k(0, 1, 0), k(0, 0, 0)), (k(5, 0, 0), k(5, 1, 0), k(5, 1, 1), k(5, 0, 1))]; F = [q if s > 0 else q[::-1] for q in F]; g.add(P, F, cc, var=.02)
                for v in (e0 + .04, e1 - .04): u = (a + b) / 2; p = np.array(f(u, v)); nn = np.cross(np.array(f(u + .004, v)) - p, np.array(f(u, v)) - np.array(f(u, v - .01))); nn /= np.linalg.norm(nn) + 1e-9; nn *= np.sign(nn[0]) or 1; g.blob((p + nn * .06) * [s, 1, 1], .028, IRON, 1, 0)
    eyes(g, f)
    # the deck: planks fore and aft
    for q in range(-7, 8):
        x = q * .345; Y = [y for y in np.linspace(-L / 2 + .4, 3.05, 90) if wide(f, y, DK - .08) - .05 > abs(x) + .10]
        if Y: g.box((x, (Y[0] + Y[-1]) / 2, DK - .04), (.33, Y[-1] - Y[0], .08), mix(OLDP, [WHITE, OLDW, DARKW][q % 3], .14), .012, cell=1.3)
    # rails, on posts, with one place to get on
    for s in (-1, 1):
        for y in np.arange(-6.6, 3.0, 1.2):
            if s > 0 and -.9 < y < .6: continue
            h = min(half(f, y) * .965, wide(f, y, DK + .1) - .07); g.tube([(s * h, y, DK - .02), (s * half(f, y) * .965, y, DK + 1.1)], .06, OLDW, 6)
        for y0, y1 in (((-7.0, -.95), (.75, 3.0)) if s > 0 else ((-7.0, 3.0),)): g.tube([(s * half(f, y) * .965, y, DK + 1.12 + .06 * max(0, -y - 4) ** 1.6) for y in np.linspace(y0, y1, 14 if y1 - y0 > 4 else 6)], .062, mix(OLDW, DARKW, .3), 7)
        for a, b in zip(np.linspace(-7.6, 3.0, 13), np.linspace(-7.6, 3.0, 13)[1:]):                             # you can't fall off, but you can jump
            if s > 0 and b > -.95 and a < .75: continue
            p, q = s * half(f, a) * .95, s * half(f, b) * .95; o = s * .30; g.solid([(p, a, DK - .5), (q, b, DK - .5), (q, b, DK + 1.12), (p, a, DK + 1.12), (p + o, a, DK - .5), (q + o, b, DK - .5), (q + o, b, DK + 1.12), (p + o, a, DK + 1.12)], [(0, 1, 2, 3), (4, 5, 6, 7), (3, 2, 6, 7), (0, 1, 5, 4), (0, 3, 7, 4), (1, 2, 6, 5)])
    g.colbox((0, -2.35, DK - .25), (B, 10.9, .5)); g.box((0, -3.6, DK + .10), (1.5, 1.6, .20), OLDW, .03, solid=True); [g.box((q * .30 - .6, -3.6, DK + .22), (.27, 1.5, .05), mix(OLDP, DARKW, .1 + .1 * (q % 2)), .01) for q in range(5)]                         # a hatch
    # a step up at the bow, for whoever's on lookout
    for i in range(6): y = -5.55 - i * .27; g.box((0, y, DK + .42), (2 * wide(f, y - .12, DK + .39) - .16, .25, .07), mix(OLDP, [OLDW, WHITE, DARKW][i % 3], .16), .012, cell=1.2)
    g.box((0, -5.40, DK + .20), (3.0, .07, .42), mix(OLDW, DARKW, .2), .01); g.colbox((0, -6.4, DK + .20), (3.4, 2.0, .50)); g.box((0, -5.2, DK + .10), (1.2, .30, .20), OLDW, .02, solid=True)
    # the cabin: leaning walls, a flat roof to stand on and be in charge
    y0, y1, top = 3.0, 8.5, 3.92; W1, W2 = mix(OLDW, C('#8a5a3c'), .35), mix(OLDW, C('#7d4f36'), .5); w = lambda y, z: half(f, y) * .95 + .16 * (z - DK) * (y - y0) / (y1 - y0)
    for s in (-1, 1):
        nz = 7; Y = np.linspace(y0, y1, 6)
        for a, b in zip(Y, Y[1:]):
            for k in range(nz): z0, z1 = [DK + .30 + (top - DK - .30) * q / nz for q in (k, k + 1)]; v = [(s * w(a, z0), a, z0), (s * w(b, z0), b, z0), (s * w(b, z1), b, z1), (s * w(a, z1), a, z1)]; g.add(v, [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], [W1, W2][k % 2], var=.03)
        g.solid([(s * w(y, z), y, z) for z in (DK - .3, top) for y in (y0, y1)], [(0, 1, 3, 2)])
        for q, yy in enumerate((5.35,)):                                       # a window each side, for the weather
            zz = 2.95; n = np.array([s, 0, 0]); P = keel(.86, 1.05, 7); V = [(s * (w(yy + a, zz + b - .5) + .03), yy + a, zz - .52 + b) for a, b in P]; g.add(V, [tuple(range(len(V)))[::(-1 if s > 0 else 1)]], C('#3b5669'), glow=1); g.tube([(s * (abs(p[0]) + .02), p[1], p[2]) for p in V] + [(s * (abs(V[0][0]) + .02), V[0][1], V[0][2])], .055, CREAM, 6, cap=False)
            for d in (-1, 1): g.box((s * (w(yy + d * .72, zz) + .07), yy + d * .72, zz), (.06, .46, 1.02), TEALW, .02, cell=.6)
            g.mark(f'win{"P" if s > 0 else "S"}', s * (w(yy, zz) + .2), yy, zz)
        Y = np.linspace(y0, y1 - .02, 9); g.add([q for y in Y for q in ((s * w(y, 2.3), y, f(.5 - y / L, 1)[2] - .04), (s * f(.5 - y / L, 1)[0], y, f(.5 - y / L, 1)[2] + .01))], [((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) if s > 0 else (2 * i + 2, 2 * i + 3, 2 * i + 1, 2 * i)) for i in range(8)], mix(OLDW, DARKW, .3), var=.02)
    hw = w(y0, DK) + .02
    for a, b, zz in ((-hw, -.80, None), (.80, hw, None)): g.add([(a, y0, DK), (b, y0, DK), (b, y0, top), (a, y0, top)], [(0, 1, 2, 3)], W1, var=.03); g.colbox(((a + b) / 2, y0 + .1, (DK + top) / 2), (b - a, .2, top - DK))
    g.add([(-.80, y0, 3.55), (.80, y0, 3.55), (.80, y0, top), (-.80, y0, top)], [(0, 1, 2, 3)], W2, var=.03); g.add([(-.80, y0 + .5, DK), (.80, y0 + .5, DK), (.80, y0 + .5, 3.55), (-.80, y0 + .5, 3.55)], [(0, 1, 2, 3)], C('#3a2c30'), var=0); g.colbox((0, y0 + .3, 2.6), (1.7, .2, 2.2))
    for x in (-.86, .86): g.box((x, y0 - .03, 2.56), (.12, .12, 2.04), CREAM, .02)
    g.box((0, y0 - .03, 3.60), (1.84, .12, .14), CREAM, .02)
    yb = y1; hb, ht = w(yb, DK), w(yb, top); rim_ = [(f(0, v)[0], f(0, v)[2]) for v in np.linspace(.06, 1, 9)]; half_ = rim_ + [(ht, max(top, rim_[-1][1] + .1)), (ht * .98, top + .75), (ht * .62, top + .85), (ht * .30, top + 1.08), (0, top + 1.18)]; O = half_ + [(-x, z) for x, z in half_[:-1][::-1]]; n = len(O)
    for y, r in ((yb + .06, 1), (yb - .08, -1)): g.add([(x, y, z) for x, z in O], [tuple(range(n))[::-1] if r > 0 else tuple(range(n))], W2, var=.02)
    g.tube([(x, yb, z) for x, z in O] + [(O[0][0], yb, O[0][1])], .085, TEALW, 6, cap=False)
    for x in (-1.12, 1.12): P = keel(1.0, 1.25, 7, x=x, z=2.25); g.add([(-a, yb + .075, b) for a, b in P], [tuple(range(len(P)))], C('#3b5669'), glow=1); g.tube([(-a, yb + .09, b) for a, b in P] + [(-P[0][0], yb + .09, P[0][1])], .05, CREAM, 6, cap=False)
    g.mark('winA', 0, yb + .3, 2.9)
    Y = np.linspace(y0 - .2, yb, 9); g.add([(s * (w(max(y, y0), top) + .03), y, top + .045) for y in Y for s in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(8)], mix(OLDP, OLDW, .3), var=.02)
    for q in range(-8, 9):
        x = q * .345; ye = [y for y in np.linspace(y0 - .25, yb, 60) if w(min(max(y, y0), yb), top) > abs(x) + .10]
        if ye: g.box((x, (ye[0] + ye[-1]) / 2, top + .03), (.33, ye[-1] - ye[0], .08), mix(OLDP, [WHITE, OLDW, DARKW][q % 3], .16), .012, cell=1.3)
    g.colbox((0, (y0 + yb) / 2 - .1, top - .10), (2 * ht, yb - y0 + .3, .34))
    for s in (-1, 1):
        for y in np.linspace(y0 - .1, yb - .3, 5): g.box((s * (w(y, top) - .06), y, top + .52), (.10, .10, .95), OLDW, .02)
        g.tube([(s * (w(y, top) - .06), y, top + 1.02) for y in np.linspace(y0 - .1, yb - .1, 7)], .058, mix(OLDW, DARKW, .3), 7); g.solid([(s * (w(y, top) - .06), y, z) for z in (top, top + 1.02) for y in (y0 - .2, yb)], [(0, 1, 3, 2)]); g.solid([(s * (w(y, top) + .10), y, z) for z in (top, top + 1.02) for y in (y0 - .2, yb)], [(0, 1, 3, 2)])
    g.colbox((0, yb, top + .5), (2 * ht, .2, 1.1)); g.box((-.42, y0 - .14, top + .52), (.10, .10, .95), OLDW, .02); g.tube([(-w(y0, top) + .06, y0 - .14, top + 1.02), (-.42, y0 - .14, top + 1.02)], .058, mix(OLDW, DARKW, .3), 7); g.colbox((-(w(y0, top) + .42) / 2, y0 - .14, top + .5), (w(y0, top) - .42, .12, 1.1))
    # nine steps, up the left-hand side
    for i in range(8): z = DK + (i + 1) * (top - DK) / 8.; y = .95 + i * .27; g.box((1.62, y, z - .05), (1.25, .32, .07), mix(OLDP, DARKW, .1 + .06 * (i % 2)), .012); g.colbox((1.62, y, (z + DK) / 2 - .02), (1.25, .28, z - DK))
    for x in (1.0, 2.24): g.tube([(x, .72, DK + .05), (x, 3.0, top - .05)], .06, OLDW, 6)
    g.box((.98, 2.94, top + .52), (.10, .10, .95), OLDW, .02)
    g.tube([(.98, .80, DK + .95), (.98, 2.9, top + 1.0)], .045, mix(OLDW, DARKW, .3), 6); g.tube([(.98, .80, DK), (.98, .80, DK + 1.0)], .05, OLDW, 6)
    # mast: it was two masts, once
    g.tube([(0, -1.2, 0), (.03, -1.2, 3.4), (.06, -1.18, 4.6)], [.21, .185, .18], OLDW, 10); g.tube([(-.08, -1.24, 3.5), (-.04, -1.28, 6.5), (0, -1.34, 10.2)], [.17, .14, .08], mix(OLDP, OLDW, .4), 9); g.colbox((0, -1.2, 3), (.42, .42, 5))
    for z in (3.65, 3.95, 4.25, 4.52): g.tube([(-.02 + .235 * math.cos(a), -1.21 + .235 * math.sin(a), z + .05 * math.sin(a)) for a in np.linspace(0, TAU, 13)], .045, CREAM, 5, cap=False)
    g.blob((0, -1.34, 10.28), .13, OCHRE, 1, 0)
    # the tiller, polished by one hand; the rudder
    g.prism([(-.06, .2), (.06, .2), (.06, top + 1.02), (-.06, top + 1.02)], 8.58, 9.0, mix(OLDW, DARKW, .25)); g.prism([(-.05, .2), (.05, .2), (.05, 1.7), (-.05, 1.7)], 8.95, 9.4, mix(OLDW, DARKW, .25))
    coil(g, -1.75, -2.4, DK, .34, 4, OLDP); g.mark('drum', -1.55, 1.55, DK); g.mark('board', 2.3, -.08, DK); g.mark('foot', 6.4, -.08, 0); g.mark('door', 0, 2.25, DK); g.mark('helm', .28, 6.75, top + .07); g.mark('bow', 0, -6.55, DK + .46); g.mark('hawse', 0, -8.0, 2.9); g.mark('mast', 0, -1.2, DK); g.mark('bell', -.80, y0 - .24, 3.35)
    t = Geo('tiller'); t.tube([(0, 0, 0), (.02, -.9, .16), (0, -2.0, .02)], [.085, .068, .05], mix(WOOD, OLDW, .4), 8); t.blob((0, -2.03, .02), .085, mix(WOOD, OLDW, .3), 1, 0); g.mark('tiller', 0, 8.72, top + 1.0)
    S_ = []
    for i, x in enumerate((-1, 1)):                                          # two halves of a door
        d = Geo(f'door{i}'); d.box((-x * .40, 0, 1.0), (.78, .07, 2.0), [TEALW, mix(TEALW, OLDP, .25)][i], .015, cell=.6); [d.box((-x * .40, -.05, z), (.70, .04, .12), mix(TEALW, DARKW, .25), .01) for z in (.35, 1.65)]; d.blob((-x * .70, -.07, 1.0), .05, OCHRE, 1, 0); S_.append(d); g.mark(f'hinge{i}', x * .80, y0 - .01, DK)
    p = Geo('gangway'); n = 9
    for i in range(3): p.tube([(0, (i - 1) * .27, .02), (4.1, (i - 1) * .27, -1.66)], .10, mix(OLDP, OLDW, .3 * i), 6, squash=.55)
    for i in range(n): q = (i + .5) / n; p.box((4.1 * q, 0, .07 - 1.68 * q), (.09, .86, .05), OLDW, .01)
    p.solid([(0, -.48, .06), (0, .48, .06), (4.2, .48, -1.70), (4.2, -.48, -1.70), (0, -.48, -.2), (0, .48, -.2), (4.2, .48, -2.0), (4.2, -.48, -2.0)], [(0, 1, 2, 3), (4, 5, 6, 7), (0, 3, 7, 4), (1, 2, 6, 5), (0, 1, 5, 4), (3, 2, 6, 7)]); g.mark('gang', 2.55, -.08, DK + .02)
    s = Geo('sail'); PAT = ((.20, .30, .075, RUST), (.36, .18, .06, OCHRE), (.52, .34, .085, C('#e8c7a0')), (.70, .22, .07, C('#c98f6a')), (.42, .60, .07, C('#a9a870')), (.30, .52, .05, CREAM), (.60, .62, .06, RUST)); lateen(s, None, (0, -6.4, 1.9), (0, 4.6, 10.4), (0, 3.6, 1.75), C('#e9d8b0'), PAT, stripes=C('#d9b98a'), nu=18, belly=1.55); g.mark('sail', .28, 0, DK)
    fl = Geo('flag'); fl.grid(lambda u, v: [0, u * 1.7, (v - .5) * .62 * (1 - u * .8)], 10, 2, OCHRE, sway=lambda u, v: u, both=True); g.mark('flag', 0, -1.34, 10.0)
    return [g, t, *S_, p, s, fl]

def cabin():
    """In here it's a stormy night, or a calm afternoon, depending on who has the bucket. Forty years of maps, all of the same place."""
    g = Geo('cabin'); W, D, H_ = 5.0, 5.2, 2.55; w1, w2 = mix(C('#8a5a3c'), OLDW, .3), mix(C('#7a4c34'), OLDW, .2); sheet_ = C('#ead8ae'); ink = C('#7a5240')
    [g.box(((q + .5) * W / 14, 0, -.04), (W / 14 - .004, D, .08), mix(OLDP, [WHITE, OLDW, DARKW][q % 3], .18), .006, cell=1.2) for q in range(-7, 7)]; g.add([(-W / 2 - .2, -D / 2 - .2, -.012), (W / 2 + .2, -D / 2 - .2, -.012), (W / 2 + .2, D / 2 + .2, -.012), (-W / 2 - .2, D / 2 + .2, -.012)], [(0, 1, 2, 3)], DARKW, var=0); g.add([(-.62, -D / 2 - .06, -.02), (.62, -D / 2 - .06, -.02), (.62, -D / 2 - .06, 2.3), (-.62, -D / 2 - .06, 2.3)], [(3, 2, 1, 0)], DARKW, var=0); g.colbox((0, 0, -.25), (W, D, .5))
    # y = -D/2 is the door (forward), +D/2 the stern windows
    def plank(a, b, z0, z1, hole=None):
        a, b = np.array(a, float), np.array(b, float); n = 8
        for k in range(n):
            q0, q1 = z0 + (z1 - z0) * k / n, z0 + (z1 - z0) * (k + 1) / n; spans = [(0., 1.)]
            for h in hole or []:
                if q1 > h[2] + .02 and q0 < h[3] - .02: spans = [t for s in spans for t in ([(s[0], min(s[1], h[0])), (max(s[0], h[1]), s[1])] if s[0] < h[1] and s[1] > h[0] else [s]) if t[1] - t[0] > .001]
            for u0, u1 in spans: P0, P1 = a + (b - a) * u0, a + (b - a) * u1; g.add([(*P0, q0), (*P1, q0), (*P1, q1), (*P0, q1)], [(0, 1, 2, 3)], [w1, w2][k % 2], var=.03)
        c = (a + b) / 2; g.colbox((*c, (z0 + z1) / 2), (max(.16, abs(b[0] - a[0])), max(.16, abs(b[1] - a[1])), z1 - z0))
    wz0, wz1 = .84, 2.10                                                     # eight planks of .32: the windows go from the third to the sixth
    plank((-W / 2, D / 2), (W / 2, D / 2), 0, H_, [(.10, .30, wz0, wz1), (.40, .60, wz0, wz1), (.70, .90, wz0, wz1)]); plank((W / 2, D / 2), (W / 2, -D / 2), 0, H_, [(.42, .66, wz0, wz1)]); plank((-W / 2, -D / 2), (-W / 2, D / 2), 0, H_, [(.34, .58, wz0, wz1)]); plank((W / 2, -D / 2), (-W / 2, -D / 2), 0, H_, [(.40, .60, 0, 2.05)])
    q0, q1 = H_ * 2 / 8, H_ * 7 / 8 - .32; q0, q1 = .6375, 2.231
    for x in (-1.5, 0, 1.5): g.box((x, D / 2, q0 - .02), (1.14, .20, .09), CREAM, .02); g.box((x, D / 2, q1 + .02), (1.14, .14, .09), CREAM, .02); [g.box((x + s * .53, D / 2, (q0 + q1) / 2), (.09, .14, q1 - q0), CREAM, .02) for s in (-1, 1)]; g.box((x, D / 2, (q0 + q1) / 2), (.05, .06, q1 - q0), CREAM, .01); g.box((x, D / 2, (q0 + q1) / 2 + .1), (1.0, .06, .05), CREAM, .01)
    for s, yy in ((1, D / 2 - .54 * D), (-1, -D / 2 + .46 * D)): x = s * W / 2; g.box((x, yy, q0 - .02), (.20, 1.36, .09), CREAM, .02); g.box((x, yy, q1 + .02), (.14, 1.36, .09), CREAM, .02); [g.box((x, yy + d * .62, (q0 + q1) / 2), (.14, .09, q1 - q0), CREAM, .02) for d in (-1, 1)]; g.box((x, yy, (q0 + q1) / 2), (.06, .05, q1 - q0), CREAM, .01); g.mark(f'pane{"P" if s > 0 else "S"}', x, yy, 1.45)
    [g.mark(f'pane{i}', x, D / 2, 1.45) for i, x in enumerate((-1.5, 0, 1.5))]
    for x in (-.56, .56): g.box((x, -D / 2, 1.05), (.12, .16, 2.1), CREAM, .02)
    g.box((0, -D / 2, 2.16), (1.24, .16, .20), CREAM, .02); [g.box((s * .27, -D / 2 - .02, 1.03), (.52, .06, 2.0), [TEALW, mix(TEALW, OLDP, .25)][s > 0], .015, cell=.6) for s in (-1, 1)]; g.solid([(-.6, -D / 2, 0), (.6, -D / 2, 0), (.6, -D / 2, 2.2), (-.6, -D / 2, 2.2)], [(0, 1, 2, 3)])
    for i in range(6): y = -D / 2 + .35 + i * .90; g.box((0, y, H_ - .08), (W, .17, .19), w2, .025, cell=.9)
    for q in range(-6, 7): g.add([(q * .385 - .1925, -D / 2, H_ - .003), (q * .385 + .1925, -D / 2, H_ - .003), (q * .385 + .1925, D / 2, H_ - .003), (q * .385 - .1925, D / 2, H_ - .003)], [(3, 2, 1, 0)], mix(w1, DARKW, .12 * (q % 2)), var=.02)
    # forty years of maps. They're all of one hill, from the same side
    def chart(o, ux, uz, w, h, k):
        o, ux, uz = (np.array(q, float) for q in (o, ux, uz)); n = np.cross(ux, uz); P = lambda a, b, e=0.: o + ux * a * w + uz * (b * h + .03 * math.sin(a * 7 + k)) + n * (.02 + e); c = mix(sheet_, [OCHRE, WHITE, OLDP][k % 3], .22); nn = 6
        for i in range(nn): a, b = -.5 + i / nn, -.5 + (i + 1) / nn; q = [P(a, -.5), P(b, -.5), P(b, .5), P(a, .5)]; g.add(q, [(0, 1, 2, 3)], c, var=.02)
        X = np.linspace(-.42, .42, 15); hill = lambda a, e=0: -.16 + .42 * math.exp(-((a - .04) / .17) ** 2) + .03 * math.sin(a * 11 + k)
        g.tube([P(a, hill(a), .006) for a in X], .011, ink, 4); [g.tube([P(a, -.30 - .05 * j + .012 * math.sin(a * 30), .006) for a in np.linspace(-.36, .10 + .1 * j, 7)], .006, ink, 3) for j in range(2)]
        for d in (-1, 1): g.tube([P(-.22 + d * .035, -.12, .007), P(-.22 - d * .035, -.02, .007)], .013, RUST, 4)                                                     # you are here
    k = 0
    for o, ux, w, h in (((-W / 2 + .03, -1.78, 1.55), (0, 1, 0), 1.25, .85), ((-W / 2 + .03, 1.55, 1.75), (0, 1, 0), 1.0, .70), ((-W / 2 + .03, 1.62, 1.02), (0, 1, 0), .9, .55), ((W / 2 - .03, 1.45, 1.55), (0, -1, 0), 1.05, .8), ((W / 2 - .03, -1.95, 1.62), (0, -1, 0), 1.0, .85), ((-1.62, -D / 2 + .03, 1.58), (-1, 0, 0), 1.3, .9), ((1.62, -D / 2 + .03, 1.62), (-1, 0, 0), 1.25, .85)): chart(o, ux, (0, 0, 1), w, h, k); k += 1
    # the table, with the newest one on it
    t = .80; g.box((0, .35, t), (1.95, 1.15, .07), mix(WOOD, OLDW, .3), .02); [g.box((sx * .80, .35 + sy * .42, t / 2), (.10, .10, t), DARKW, .02) for sx in (-1, 1) for sy in (-1, 1)]; g.colbox((0, .35, t / 2), (1.95, 1.15, t + .06)); chart((.10, .35, t + .035), (1, 0, 0), (0, 1, 0), 1.45, .92, 7)
    g.lathe([(.02, 0), (.055, .01), (.05, .09), (.035, .09), (.03, .03)], CREAM, 10, (.70, .02, t + .04))
    g.mark('stand', 0, 1.62, 0); g.lathe([(.34, 0), (.34, .06), (.12, .16), (.10, .72), (.24, .86), (.25, .92), (.02, .92)], mix(WOOD, OLDW, .25), 14, (0, 1.62, 0)); g.colbox((0, 1.62, .45), (.5, .5, .92)); g.mark('compass', 0, 1.62, .925)
    # his bunk: made, and not slept in
    g.box((1.98, .35, .36), (.96, 2.0, .10), w2, .02); g.box((1.52, .35, .30), (.06, 2.0, .60), w2, .02); g.box((2.0, .35, .48), (.86, 1.9, .16), CREAM, .06, cell=.4); g.box((2.0, -.02, .575), (.90, 1.16, .05), C('#b8603e'), .02, cell=.4); g.blob((2.0, 1.06, .62), (.30, .20, .10), WHITE, 2, .04, 0); g.colbox((2.0, .35, .32), (.98, 2.0, .62))
    # a chair he sleeps in instead, and rolls and rolls of paper
    g.box((-1.35, .55, .42), (.62, .60, .07), WOOD, .02); [g.box((-1.35 + a * .26, .55 + b * .25, .2), (.06, .06, .42), DARKW, .01) for a in (-1, 1) for b in (-1, 1)]; g.box((-1.64, .55, .86), (.06, .58, .82), WOOD, .02); g.colbox((-1.38, .55, .4), (.66, .62, .8)); g.box((-1.33, .55, .47), (.52, .50, .07), C('#7f8a5a'), .03)
    for i in range(9): a = i * 2.4; r = .05 + .016 * i; g.tube([(-2.12 + r * math.cos(a), -.35 + r * math.sin(a), .02), (-2.12 + 1.7 * r * math.cos(a), -.35 + 1.7 * r * math.sin(a), .80 + .20 * R())], .043, mix(sheet_, [OCHRE, WHITE][i % 2], .25), 7)
    g.lathe([(.25, 0), (.29, .30), (.27, .32), (.24, .02)], mix(OLDP, DARKW, .15), 14, (-2.12, -.35, 0)); g.colbox((-2.12, -.35, .3), (.55, .55, .7))
    crate(g, -2.05, 2.10, 0, .62, OLDP, .1); g.colbox((-2.05, 2.10, .3), (.62, .62, .62)); g.box((2.02, 2.12, .22), (.80, .52, .44), mix(DARKW, WOOD, .4), .03, solid=True); g.box((2.02, 2.12, .50), (.82, .54, .14), WOOD, .04)
    for j in range(2): g.box((-2.28, 1.0, .50 + j * .0), (.02, .02, .02), WOOD, 0)
    g.mark('captain', -.55, 1.28, 0); g.mark('in', 0, -1.95, 0); g.mark('lamp', 0, .35, 1.98); g.mark('chart', .10, .35, t + .05); g.mark('chair', -1.33, .55, .5)
    for x, y, z, n in ((-2.36, .02, 1.95, 'hook'), (-2.36, -.95, 2.0, 'pan'), (2.36, -1.15, 1.1, 'ladle'), (2.36, .75, 2.12, 'key'), (.62, .72, .86, 'spoon'), (-.62, .10, .86, 'glass'), (2.02, 2.12, .60, 'pot'), (-2.05, 2.10, .66, 'kettle')): g.mark(f'iron_{n}', x, y, z)
    return g

def iron():
    """Everything on board that will go to a goat if he calls it."""
    O = []; I, I2, I3 = IRON, mix(IRON, C('#8a8a96'), .35), mix(IRON, C('#7a4a3a'), .35)
    def one(n):
        g = Geo('x_' + n); O.append(g); return g
    g = one('pot'); g.lathe([(.02, 0), (.15, .01), (.21, .08), (.215, .20), (.19, .27), (.205, .29), (.18, .29), (.17, .26), (.19, .12), (.12, .05), (.01, .045)], I, 16); [g.tube([(s * .19, -.05, .20), (s * .28, 0, .22), (s * .19, .05, .20)], .016, I2, 5) for s in (-1, 1)]
    g = one('pan'); g.lathe([(.02, 0), (.17, .005), (.21, .06), (.195, .06), (.16, .022), (.01, .02)], I, 16); g.tube([(0, -.19, .045), (0, -.36, .085), (0, -.54, .095)], [.022, .018, .024], I2, 6)
    g = one('ladle'); g.lathe([(.01, -.06), (.06, -.045), (.085, 0), (.075, 0), (.05, -.035), (.005, -.045)], I2, 12); g.tube([(0, .075, 0), (0, .10, .20), (0, .085, .46), (0, .04, .53), (0, .0, .50)], .013, I2, 6)
    g = one('spoon'); g.blob((0, 0, 0), (.04, .058, .012), I2, 2, 0); g.tube([(0, .05, 0), (0, .16, .012), (0, .26, 0)], .009, I2, 5)
    g = one('kettle'); g.lathe([(.02, 0), (.14, .01), (.185, .08), (.17, .18), (.09, .24), (.10, .26), (.03, .29), (.035, .32), (0, .335)], I3, 15); g.tube([(0, -.15, .09), (0, -.25, .14), (0, -.29, .23)], [.035, .024, .018], I3, 7); g.tube([(-.13, 0, .20), (-.10, 0, .36), (.10, 0, .36), (.13, 0, .20)], .014, I2, 6)
    g = one('hook'); g.tube([(0, 0, .20), (0, 0, .05), (0, -.05, -.02), (0, -.11, .02), (0, -.12, .08)], [.022, .022, .020, .016, .006], I, 6); g.tube([(.045 * math.cos(a), 0, .24 + .045 * math.sin(a)) for a in np.linspace(0, TAU, 10)], .014, I, 5, cap=False)
    g = one('hoop'); g.lathe([(.30, -.025), (.312, -.025), (.312, .025), (.30, .025), (.30, -.025)], I2, 22)
    g = one('key'); g.tube([(.05 * math.cos(a), 0, .05 * math.sin(a)) for a in np.linspace(0, TAU, 11)], .014, I2, 5, cap=False); g.tube([(0, 0, -.05), (0, 0, -.24)], .013, I2, 5); [g.box((.03, 0, z), (.05, .016, .025), I2, 0) for z in (-.17, -.22)]
    g = one('lid'); g.lathe([(.21, 0), (.215, .012), (.12, .05), (.03, .062), (.03, .09), (.045, .11), (0, .125)], I, 16)
    g = one('glass'); g.tube([(0, .20, 0), (0, .02, 0)], .036, C('#b08a45'), 9); g.tube([(0, .03, 0), (0, -.20, 0)], .046, C('#8a5a3c'), 9); [g.lathe([(.05, -.012), (.056, 0), (.05, .012)], C('#c9a24a'), 9) for _ in ()]
    g = one('tin'); g.grid(lambda u, v: [(u - .5) * 1.0, .05 * math.sin(u * 6), (v - .5) * 1.5], 8, 6, C('#8d8f9a'), both=True, sway=lambda u, v: 0)
    g = one('bell'); g.lathe([(.02, .30), (.06, .29), (.10, .22), (.12, .10), (.17, .0), (.155, .0), (.10, .10), (.07, .21), (.01, .26)], C('#a8803c'), 14); g.tube([(0, 0, .22), (0, 0, .02)], .012, I, 5); g.blob((0, 0, .0), .035, I, 1, 0); g.tube([(-.04, 0, .30), (0, 0, .36), (.04, 0, .30)], .014, I, 5)
    g = one('bucket'); g.lathe([(.02, .01), (.14, 0), (.19, .32), (.175, .32), (.13, .03), (.01, .03)], np.array([OLDP] * 6), 14); [g.lathe([(r, z - .015), (r + .012, z), (r, z + .015)], I2, 14) for r, z in ((.152, .05), (.182, .26))]; g.tube([(-.18, 0, .30), (-.15, 0, .46), (.15, 0, .46), (.18, 0, .30)], .011, I2, 5)
    g = one('anchor'); g.tube([(0, 0, 0), (0, 0, 1.55)], [.085, .06], I, 8); g.tube([(.13 * math.cos(a), 0, 1.68 + .13 * math.sin(a)) for a in np.linspace(0, TAU, 13)], .035, I2, 6, cap=False); g.tube([(0, -.46, 1.36), (0, .46, 1.36)], .045, I3, 7); [g.blob((0, s * .48, 1.36), .07, I3, 1, 0) for s in (-1, 1)]
    g.tube([(-.72, 0, .52), (-.60, 0, .20), (-.32, 0, .02), (0, 0, -.04), (.32, 0, .02), (.60, 0, .20), (.72, 0, .52)], [.03, .065, .08, .085, .08, .065, .03], I, 8); [g.add([(s * .52, -.15, .36), (s * .52, .15, .36), (s * .84, .02, .74), (s * .84, -.02, .74), (s * .60, -.15, .32), (s * .60, .15, .32)], [(0, 1, 2, 3), (5, 4, 3, 2), (0, 4, 5, 1), (0, 3, 4), (1, 5, 2)], I2) for s in (-1, 1)]
    g = one('link'); g.tube([(.065 * math.cos(a), .115 * math.sin(a), 0) for a in np.linspace(0, TAU, 11)], .024, I2, 5, cap=False)
    # and what they make the sea with
    g = one('sieve'); g.lathe([(.36, -.05), (.375, -.05), (.375, .06), (.36, .06), (.355, .0), (.01, -.005)], np.array([OLDW] * 4 + [CREAM] * 2), 24); g.lathe([(.01, -.02), (.355, -.02)], CREAM, 24); [g.blob((r * math.cos(a), r * math.sin(a), .018), .020, mix(OCHRE, CREAM, R(.1, .6)), 1, .05, sd=i) for i in range(26) for r, a in [(.31 * math.sqrt(R(.02, 1)), i * 2.4)]]
    g = one('pole'); g.tube([(0, 0, -1.7), (.02, 0, 0), (0, 0, 1.9)], [.075, .062, .05], OLDW, 7)
    g = one('gull'); g.tube([(0, 0, -1.9), (0, 0, 0)], .018, OLDP, 5); g.blob((0, 0, .05), (.09, .20, .085), WHITE, 2, 0); g.tube([(0, -.18, .08), (0, -.28, .07)], [.02, .004], OCHRE, 5)
    for s in (-1, 1): q = [(s * .05, -.09, .08), (s * .05, .09, .08), (s * .34, .07, .24), (s * .34, -.05, .24), (s * .74, .13, .13)]; F = [(0, 1, 2, 3), (3, 2, 4)]; g.add(q, F if s < 0 else [t[::-1] for t in F], WHITE, var=0); g.add(q, F if s > 0 else [t[::-1] for t in F], C('#c9ccd6'), var=0)
    [g.blob((s * .045, -.13, .11), .014, C('#2a2530'), 1, 0) for s in (-1, 1)]
    g = one('barrel'); g.lathe([(.02, 0), (.30, 0), (.36, .38), (.30, .82), (.27, .82), (.27, .76), (.01, .76)], np.array([OLDW] * 5 + [C('#4f8f9c')] * 2), 16); [g.lathe([(r, z - .03), (r + .015, z), (r, z + .03)], I2, 16) for r, z in ((.332, .16), (.345, .60))]
    g = one('bottle'); g.lathe([(.01, 0), (.05, .0), (.055, .12), (.045, .16), (.018, .20), (.018, .25), (.0, .25)], C('#7fae9a'), 11); g.tube([(0, 0, .02), (0, 0, .13)], .024, CREAM, 7); g.lathe([(.0, .24), (.017, .24), (.019, .29), (0, .29)], C('#a8794f'), 8)
    g = one('compass'); g.lathe([(.01, 0), (.15, 0), (.17, .03), (.17, .075), (.155, .08), (.14, .05), (.01, .05)], np.array([C('#b08a45')] * 5 + [CREAM] * 2), 22); [g.box((.105 * math.cos(a), .105 * math.sin(a), .055), (.022, .022, .006), C('#5a4038'), 0) for a in np.arange(4) * math.pi / 2]
    g = one('needle'); g.add([(0, -.115, .068), (.020, 0, .068), (0, 0, .076), (-.020, 0, .068)], [(0, 1, 2), (0, 2, 3)], C('#c23b32'), var=0); g.add([(0, .10, .068), (.020, 0, .068), (0, 0, .076), (-.020, 0, .068)], [(1, 0, 2), (2, 0, 3)], C('#3f6f96'), var=0)
    return O

if __name__ == '__main__':
    reset(); seed(5); A = ship(); seed(6); K = cabin(); seed(7); I = iron(); obs = []; M = {}; OUT = {}
    from kit import to_object
    for g in [*A, K, *I]: o = to_object(g, g.lamps if hasattr(g, 'lamps') else None); OUT[g.name] = o; obs.append(o); M.update({(('c_' + k) if g is K else k): v for k, v in g.pts.items()}) if g.pts else None
    if '-look' in sys.argv:
        for o in obs: o.hide_render = True
        pos = {'tiller': 'tiller', 'door0': 'hinge0', 'door1': 'hinge1', 'gangway': 'gang', 'sail': 'sail', 'flag': 'flag'}
        def show(*n): [setattr(OUT[k], 'hide_render', False) for k in n]
        for k, m in pos.items(): q = A[0].pts[m]; OUT[k].location = (q[0], -q[2], q[1])
        what = [a for a in sys.argv[1:] if a[0] != '-'] or ['ship', 'cabin', 'iron']
        if 'ship' in what:
            show('hull', *pos)
            for v, e, t, l in (('a', (17, -17, 7.5), (0, -.5, 3.2), 33), ('b', (-15, 17, 8), (0, .5, 3.0), 33), ('c', (5.6, -7.5, 6.2), (0, 2.2, 2.6), 24), ('d', (3.4, 3.4, 7.0), (0, 7, 4.2), 22)): look(shots() + f'pea_{v}.jpg', e, t, l, (1100, 760), samples=20)
            [setattr(OUT[k], 'hide_render', True) for k in ('hull', *pos)]
        if 'cabin' in what:
            show('cabin')
            for v, e, t in (('e', (0, -2.3, 1.75), (0, 2, 1.1)), ('f', (1.9, 1.9, 2.0), (-1.2, -1.2, .9))): look(shots() + f'pea_{v}.jpg', e, t, 17, (1100, 760), samples=20, strength=6)
            OUT['cabin'].hide_render = True
        if 'iron' in what:
            for i, g in enumerate(I): OUT[g.name].hide_render = False; OUT[g.name].location = ((i % 11 - 5) * .95, 0, 1.9 if i < 11 else 0)
            look(shots() + 'pea_g.jpg', (1.5, -14, 3.0), (0, 0, 1.3), 46, (1500, 700), samples=20)
    else: obs += [collider(g) for g in (*A, K) if len(g.cV)]; export('chickpea', obs, M)
