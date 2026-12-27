"""Pieces of an old harbour out of a story: sun-baked houses, carved windows, onion domes, cloth, pots, palms.

The one rule for anything made here: could somebody in a tale told a thousand years ago have owned it?
Nobody is checking dates. It only has to feel as though a flying carpet would not be out of place next to it.
"""
from lib import *
import lib, functools, zlib

# the paintbox
WHITE, CHALK, PINK, APRI, SKYW = C('#f3ede2'), C('#e6d6b8'), C('#dcab90'), C('#e3c08a'), C('#d6d0b6')      # highlights; then walls: pale stone, rose clay, ochre, a green-grey wash
LIME, GLAZE, LAPIS, GOLD = C('#efe1c6'), C('#3b9a95'), C('#37649a'), C('#d9a441')                             # sun-warmed plaster; tiles; brass and gilding
SEAG, TEAL, INDIGO, MADDER, SAFF = C('#4f9c8c'), C('#1f7480'), C('#33508a'), C('#c2483c'), C('#eab03a')
WOOD, DARKW, PALEW, SAND, STONE = C('#8d5b3a'), C('#5b3a30'), C('#c89a68'), C('#dcc294'), C('#b9a78d')
CORAL, LEAF, OLIVE, DEEP = C('#d8a183'), C('#5d9a4c'), C('#8fa052'), C('#2f5f52')
NIGHTW, LIT = C('#27394f'), C('#ffcf73')
CLOTH = [MADDER, C('#2d7f9a'), SAFF, C('#e7ded0'), C('#7a9a58'), C('#c96a83')]

def own(f):
    """A piece that rolls its own dice, by where it stands. Redrawing it moves nothing else in town."""
    @functools.wraps(f)
    def w(g, *a, **k):
        n = [round(float(q), 2) for p in a for q in (p if isinstance(p, tuple) else (p,)) if isinstance(q, (int, float))]
        keep = lib.rng; lib.rng = np.random.default_rng(zlib.crc32(repr((f.__name__, np.round(np.array(g.M[-1]), 2).tolist(), n)).encode()))
        try: return f(g, *a, **k)
        finally: lib.rng = keep
    return w

# ---------------------------------------------------------------- what is underfoot. The patterns are painted in paint.py; here they are only laid
KINDS = {k: i for i, k in enumerate(('earth', 'ripples', 'cobbles', 'brick', 'stars', 'marble', 'harbour', 'paving', 'clay'))}
def lay(g, V, F, kind, wear=0., tint=(1, 1, 1)):
    """A piece of floor. `wear`, for every corner: 0 as it was laid, one half and trodden earth has covered it, 1 and the desert has."""
    g.add(V, F, np.asarray(tint, float) * .955, sway=KINDS[kind] / 16, glow=np.clip(np.broadcast_to(np.asarray(wear, float), len(V)), 0, 1), var=0, blotch=.05)
def floorplan(g, xs, ys, z, base, zones=(), sand=None, step=1.05, hole=None, tint=(1, 1, 1)):
    """A flat place with more than one kind of ground in it. zones: (kind, how far inside it a point is, how softly it stops); the last one that applies wins, and where two meet there is earth."""
    def cuts(P): return np.array(sorted({round(float(q), 4) for a, b in zip(P[:-1], P[1:]) for q in np.linspace(a, b, max(1, round((b - a) / step)) + 1)}))
    X, Y = cuts(xs), cuts(ys); sand = sand or (lambda x, y: 0.); at = {}
    def corner(k, x, y):
        w = 0. if k < 0 or not zones[k][2] else .5 * (1 - float(smooth(0, zones[k][2], zones[k][1](x, y))))
        for q, (kind, d, soft) in enumerate(zones):
            if q > k and soft: w = max(w, .5 * (1 - float(smooth(0, soft, -d(x, y)))))
        return max(w, sand(x, y))
    for i in range(len(X) - 1):
        for j in range(len(Y) - 1):
            cx, cy = (X[i] + X[i + 1]) / 2, (Y[j] + Y[j + 1]) / 2
            if hole and hole(cx, cy): continue
            k = max([q for q, (_, d, _) in enumerate(zones) if d(cx, cy) > 0], default=-1); V, W, F, ix = at.setdefault(k, ([], [], [], {})); f = []
            for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)):
                if (a, b) not in ix: ix[a, b] = len(V); V.append((X[a], Y[b], z)); W.append(corner(k, X[a], Y[b]))
                f.append(ix[a, b])
            F.append(tuple(f))
    for k, (V, W, F, _) in at.items(): lay(g, V, F, base if k < 0 else zones[k][0], W, tint)
def floordisc(g, x, y, z, r0, r1, kind, wear=None, seg=30, step=.9, tint=(1, 1, 1), f=lambda a: 1.):
    """The same, round."""
    m = max(1, round((r1 - r0) / step)); P = [(x + (r0 + (r1 * f(a) - r0) * j / m) * math.cos(a), y + (r0 + (r1 * f(a) - r0) * j / m) * math.sin(a), z) for j in range(m + 1) for a in np.arange(seg) * TAU / seg]
    lay(g, P, [(j * seg + i, (j + 1) * seg + i, (j + 1) * seg + (i + 1) % seg, j * seg + (i + 1) % seg) for j in range(m) for i in range(seg)], kind, 0. if wear is None else [wear(a, b) for a, b, _ in P], tint)

def keel(w, h, n=8, x=0, z=0, p=.34):
    """The arch everything here is cut to: broad shoulders, and then a point."""
    return arch(w, h - w / 2 * p * .55, n, p, x, z)

def cloth(g, f, n, bands, sway):
    """Woven stuff: f(u, v) -> xyz, dyed in crisp bands [(v0, v1, colour), ...] from top to bottom."""
    for a, b, c in bands: q = lambda v: a + (b - a) * v; g.grid(lambda u, v: f(u, q(v)), n, max(1, int(round((b - a) * 9))), lambda u, v: c * (1 - .09 * q(v)), both=True, sway=lambda u, v: sway(u, q(v)), var=0)

def weave(g, f, nu, nv, col, both=False, sway=0):
    """A carpet, knot by knot: col(i, j) paints one square of f(u, v), and every square keeps its own colour."""
    sw = sway if callable(sway) else (lambda u, v: sway)
    for j in range(nv):
        i = 0
        while i < nu:
            c = col(i, j); k = i + 1
            while k < nu and k - i < 4 and col(k, j) is c: k += 1
            q = [(i / nu, j / nv), (k / nu, j / nv), (k / nu, (j + 1) / nv), (i / nu, (j + 1) / nv)]; g.add([f(u, v) for u, v in q], [(0, 1, 2, 3), (3, 2, 1, 0)] if both == 'two' else [(0, 1, 2, 3)], c, sway=[sw(u, v) for u, v in q], var=0, blotch=.02); i = k

def kilim(nu, nv, a, b, c, n=3):
    """The pattern: a toothed border, and n stepped diamonds down the middle."""
    dk = a * .62; w = nv / n
    def col(i, j):
        d = min(i, nu - 1 - i, j, nv - 1 - j)
        if d == 0: return dk
        if d == 1: return b
        if d in (2, 3): return c if ((i + 1) // 2 + (j + 1) // 2) % 2 else dk
        if d == 4: return b
        cj = (int(j / w) + .5) * w - .5; q = abs(i - (nu - 1) / 2) + int(abs(j - cj) * (nu - 10) / w + .5)
        return b if q < 1.5 else dk if q < 2.6 else c if q < 4.6 else b if q < 5.6 else a if q < 8.6 or (i + j) % 4 else c
    return col

def wall(col): return LIME if col is WHITE else col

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

def bars(g, poly, y, col, step=.17, t=.017, both=True):
    """Turned wood, laid slantwise and cut to fit a (convex) opening."""
    P = np.array(poly, float); Q = np.roll(P, -1, 0)
    for s in (-1, 1):
        a, b = P[:, 1] + s * P[:, 0], Q[:, 1] + s * Q[:, 0]; lo, hi = a.min(), a.max(); n = max(2, int(round((hi - lo) / (step * 1.414)))); o = np.array([-s * -1, 1.]) / 2 ** .5 * t * 1.0
        for k in range(1, n):
            c = lo + (hi - lo) * k / n; E = []
            for i in range(len(P)):
                if (a[i] - c) * (b[i] - c) < 0: E.append(P[i] + (Q[i] - P[i]) * (c - a[i]) / (b[i] - a[i]))
            if len(E) >= 2:
                e, f = E[0], E[1]; q = [e - o, f - o, f + o, e + o]; q = q if (q[1][0] - q[0][0]) * (q[2][1] - q[0][1]) - (q[2][0] - q[0][0]) * (q[1][1] - q[0][1]) > 0 else q[::-1]; g.add([(u, y - .012 * (s > 0), v) for u, v in q], [(0, 1, 2, 3)], col * (1 if s > 0 else .86), var=0, blotch=0)

def alfiz(g, w, h, y, col, x=0, z=0, m=.16, d=.06, tile=None, p=.34):
    """The square panel an arch is set in. `tile` glazes the two corners above it."""
    A = np.array(keel(w, h, 8, x, z, p))[2:]; A = np.r_[[[x + w / 2, z]], A, [[x - w / 2, z]]]; X1 = w / 2 + m; Z1 = z + A[:, 1].max() - z + m * .8; sp = z + h - w / 2; o = []
    for a, b in A:
        if b <= sp + 1e-6: o.append((x + math.copysign(X1, a - x), b)); continue
        da, db = a - x, b - sp; k = min(X1 / max(abs(da), 1e-6), (Z1 - sp) / max(db, 1e-6)); o.append((x + da * k, sp + db * k))
    o = np.array(o); f = lambda q, yy: (q[0], yy, q[1]); hi = mix(col, [1, 1, .95], .14); bd = min(.06, m * .35); ins = lambda q: (min(max(q[0], x - X1 + bd), x + X1 - bd), min(q[1], Z1 - bd))
    for i in range(len(A) - 1):
        up = min(A[i][1], A[i + 1][1]) > sp - .02; g.add([f(A[i], y - d), f(o[i], y - d), f(o[i + 1], y - d), f(A[i + 1], y - d)], [(0, 1, 2, 3)], hi, var=.015)
        if up and tile is not None: e0, e1 = ins(o[i]), ins(o[i + 1]); g.add([f(A[i], y - d - .006), f(e0, y - d - .006), f(e1, y - d - .006), f(A[i + 1], y - d - .006)], [(0, 1, 2, 3)], tile, var=.015, blotch=.10)
        g.add([f(A[i], y + .02), f(A[i], y - d), f(A[i + 1], y - d), f(A[i + 1], y + .02)], [(0, 1, 2, 3)], col * .72, var=.01)
        if abs(abs(o[i][0] - x) - X1) < 1e-4 and abs(o[i + 1][1] - Z1) < 1e-4 and abs(abs(o[i + 1][0] - x) - X1) > 1e-4 or abs(o[i][1] - Z1) < 1e-4 and abs(abs(o[i + 1][0] - x) - X1) < 1e-4 and abs(o[i + 1][1] - Z1) > 1e-4: g.add([f(o[i], y - d), (x + math.copysign(X1, o[i][0] + o[i + 1][0] - 2 * x), y - d, Z1), f(o[i + 1], y - d)], [(0, 1, 2)], hi, var=.015); up and tile is not None and g.add([f(ins(o[i]), y - d - .006), f(ins((x + math.copysign(X1, o[i][0] + o[i + 1][0] - 2 * x), Z1)), y - d - .006), f(ins(o[i + 1]), y - d - .006)], [(0, 1, 2)], tile, var=.015, blotch=.10)
    if tile is not None:
        fr = min(.13, w * .10); fl = mix(LIME, WHITE, .4)
        for s in (-1, 1):
            c0 = (x + s * (X1 - bd - fr * 1.25), Z1 - bd - fr * 1.25); [g.add([(c0[0] + fr * k * math.cos(a), y - d - .010, c0[1] + fr * k * math.sin(a)) for a, k in ((q - .5, .55), (q, 1.), (q + .5, .55), (q, .12))], [(0, 1, 2, 3)], fl, var=0, blotch=0) for q in np.arange(4) * TAU / 4 + TAU / 8]; g.add([(c0[0] + fr * .25 * math.cos(a), y - d - .014, c0[1] + fr * .25 * math.sin(a)) for a in np.arange(4) * TAU / 4], [(0, 1, 2, 3)], GOLD, var=0, blotch=0)
                                                                               # a thin gilt line round the arch, so the corners read as tiles and not as paint
        for i in range(1, len(A) - 2): a, b = A[i], A[i + 1]; n1, n2 = (np.array([q[0] - x, q[1] - (sp - .2)]) for q in (a, b)); n1 /= np.linalg.norm(n1); n2 /= np.linalg.norm(n2); g.add([f(a, y - d - .012), f(a + n1 * .035, y - d - .012), f(b + n2 * .035, y - d - .012), f(b, y - d - .012)], [(0, 1, 2, 3)], mix(GOLD, WHITE, .25), var=0, blotch=0)
    for s in (-1, 1): q = [(x + s * X1, y - d, z), (x + s * X1, y + .02, z), (x + s * X1, y + .02, Z1), (x + s * X1, y - d, Z1)]; g.add(q[::s], [(0, 1, 2, 3)], col * .92, var=.01)
    g.add([(x - X1, y - d, Z1), (x + X1, y - d, Z1), (x + X1, y + .02, Z1), (x - X1, y + .02, Z1)], [(0, 1, 2, 3)], hi, var=.01); return Z1

@own
def window(g, x, z, w=.8, h=1.3, y=0, col=TEAL, shut=True, lit=True, pots=False):
    """A pointed window: carved screen below, a fan of coloured glass above. A lamp behind it after dark."""
    wd = mix(col, WOOD, .55); P = keel(w, h, 8, x, z); pane(g, P, y - .012, lit); Zt = alfiz(g, w, h, y, mix(LIME, SAND, .22), x, z, .11, .07, tile=pick([GLAZE, LAPIS, None, None, None]) if shut else None)
    r = z + h * .56; bars(g, [(x - w / 2, z), (x + w / 2, z), (x + w / 2, r), (x - w / 2, r)], y - .03, wd, w / 5.2); g.box((x, y - .035, r), (w, .05, .055), wd, .01, cell=9); g.box((x, y - .035, z + .03), (w, .05, .06), wd, .01, cell=9); g.box((x, y - .07, z - .05), (w + .30, .20, .09), mix(LIME, SAND, .35), .02, cell=9)
    top = [q for q in P if q[1] > r]; K = [(x + w / 2, r)] + top + [(x - w / 2, r)]; c = np.array([x, r]); G_ = [C('#3f8f9a'), C('#e0a040'), C('#c8574a'), C('#e0a040'), C('#3f8f9a')]; gl = R() < (.75 if pots else .4); e = []
    for i in range(6):                                                         # five petals of glass, in lead
        a = math.pi * i / 5; d = np.array([math.cos(a), math.sin(a) + 1e-9]); best = 9.
        for (a0, b0), (a1, b1) in zip(K[:-1], K[1:]):
            q0, q1 = np.array([a0, b0]) - c, np.array([a1, b1]) - c; det = d[0] * (q0 - q1)[1] - d[1] * (q0 - q1)[0]
            if abs(det) < 1e-9: continue
            t, u = (q0[0] * (q0 - q1)[1] - q0[1] * (q0 - q1)[0]) / det, (d[0] * q0[1] - d[1] * q0[0]) / det
            if t > 0 and -1e-6 <= u <= 1 + 1e-6: best = min(best, t)
        e.append(c + d * (best if best < 9 else w / 2))
    for i in range(5):
        if gl: g.add([(x, y - .02, r + .03), (e[i][0], y - .02, e[i][1]), (e[i + 1][0], y - .02, e[i + 1][1])], [(0, 1, 2)], G_[i], glow=.85 if lit else 0, var=0, blotch=0)
        if i: q = e[i]; n = np.array([-(q - c)[1], (q - c)[0]]); n = n / np.linalg.norm(n) * .016; g.add([(c[0] + n[0], y - .035, c[1] + n[1]), (c[0] - n[0], y - .035, c[1] - n[1]), (q[0] - n[0], y - .035, q[1] - n[1]), (q[0] + n[0], y - .035, q[1] + n[1])], [(3, 2, 1, 0)], wd, var=0, blotch=0)
    if pots and R() < .55:                                                     # somebody's rug, put out to air
        a, b = pick([(MADDER, SAFF), (INDIGO, C('#d9c08a')), (C('#8a3a4a'), C('#e0c890')), (C('#3f7468'), C('#e0b45c'))]); q = w * .62; L = R(.5, .72)
        cloth(g, lambda u, v: [x + (u - .5) * q, y - .185 - .012 * math.sin(u * 9) * v, z + .005 - v * L], 5, [(0, .10, a), (.10, .17, b), (.17, .80, a), (.80, .87, b), (.87, 1, a)], lambda u, v: .12 * v); r2 = q * .24; g.add([(x + r2 * k, y - .205, z - L * .48 + r2 * j) for k, j in ((-1, 0), (0, -1), (1, 0), (0, 1))], [(0, 1, 2, 3)], b, sway=.06, var=0, blotch=0); g.add([(x - q / 2, y - .02, z + .012), (x - q / 2, y - .19, z + .012), (x + q / 2, y - .19, z + .012), (x + q / 2, y - .02, z + .012)], [(0, 1, 2, 3)], a, var=0)

def _olddoor(g, x, w, h, y, col, z):
    wd = mix(col, WOOD, .42); P = np.array(keel(w, h, 10, x, z)); c = np.array([mix(wd * .72, wd, (b - z) / h) for a, b in P]); g.add(np.c_[P[:, 0], np.full(len(P), y - .02), P[:, 1]], [tuple(range(len(P)))], c)
    for i in range(1, 6): g.box((x - w / 2 + w * i / 6, y - .03, z + h * .4), (.05 if i == 3 else .022, .05 if i == 3 else .03, h * .78), wd * (.55 if i == 3 else .66), 0)
    for q in (.42, 1.02, 1.6):
        g.box((x, y - .045, z + q), (w * .94, .03, .08), mix(col, DARKW, .55), .01)
        for i in range(8): u, v, r = x - w * .42 + w * .84 * i / 7, z + q, .024; g.add([(u - r, y - .068, v), (u, y - .068, v - r), (u + r, y - .068, v), (u, y - .068, v + r)], [(0, 1, 2, 3)], GOLD, var=0, blotch=0)
    for s in (-1, 1): g.lathe([(.05, 0), (.065, .03), (0, .05)], GOLD, 8, (x + s * w * .1, y - .09, z + 1.18))
    alfiz(g, w, h, y, mix(LIME, SAND, .3), x, z, .22, .11, tile=GLAZE if float(np.dot(col, [.3, .5, .2])) < .38 else LAPIS); g.box((x, y - .22, z + .06), (w + .5, .5, .13), mix(STONE, WHITE, .3), .03)

def door(g, x, w=1.15, h=2.25, y=0, col=TEAL, z=0):
    """Two leaves of old wood under a point, studded, in a square of plaster with glazed corners. They open."""
    _olddoor(Geo('scrap'), x, w, h, y, col, z); leaves_(g, x, w, h, y, col, z)          # doors used to be painted shut. That one is still made, and thrown away, so that the dice fall as they did
@own
def leaves_(g, x, w, h, y, col, z):
    wd = mix(col, WOOD, .42); P = keel(w, h, 10, x, z); arc = P[2:]; top = arc[5]; M_ = g.M[-1]; k = dict(leaf=True)
    for s, H_ in ((1, [(x, z), (x + w / 2, z)] + arc[:6]), (-1, [(x, z), top] + arc[6:] + [(x - w / 2, z)])):
        n = len(H_); cc = np.array([mix(wd * .72, wd, (b - z) / h) for a, b in H_]); g.add([(a, y - .045, b) for a, b in H_], [tuple(range(n))], cc, **k); g.add([(a, y - .006, b) for a, b in H_], [tuple(range(n))[::-1]], cc * .86, **k)
        for i in range(n): a, b = H_[i], H_[(i + 1) % n]; g.add([(b[0], y - .045, b[1]), (a[0], y - .045, a[1]), (a[0], y - .006, a[1]), (b[0], y - .006, b[1])], [(0, 1, 2, 3)], wd * .6, var=0, **k)
        for i in (1, 2): g.box((x + s * w * i / 6, y - .052, z + h * .4), (.022, .03, h * .78), wd * .66, 0, **k)
        g.box((x + s * .016, y - .058, z + h * .42), (.030, .04, h * .82), wd * .55, 0, **k)
        for q in (.42, 1.02, 1.6):
            if q > h - .35: continue
            g.box((x + s * w * .238, y - .066, z + q), (w * .46, .03, .08), mix(col, DARKW, .55), .01, **k)
            for i in range(4): u, v, r = x + s * w * (.06 + .12 * i), z + q, .024; g.add([(u - r, y - .084, v), (u, y - .084, v - r), (u + r, y - .084, v), (u, y - .084, v + r)], [(0, 1, 2, 3)], GOLD, var=0, blotch=0, **k)
        g.blob((x + s * w * .1, y - .088, z + 1.17), (.045, .034, .045), GOLD, 1, 0, **k); g.tube([(x + s * w * .1 + .05 * math.sin(a), y - .115, z + 1.12 - .05 * math.cos(a)) for a in np.linspace(0, TAU, 9)], .010, GOLD, 4, cap=False, **k)
    alfiz(g, w, h, y, mix(LIME, SAND, .3), x, z, .22, .11, tile=GLAZE if float(np.dot(col, [.3, .5, .2])) < .38 else LAPIS); g.box((x, y - .22, z + .06), (w + .5, .5, .13), mix(STONE, WHITE, .3), .03)
    q = g.xf([[x, y, z]])[0]; d = np.array(M_)[:3, :3] @ [0, -1, 0]; g.doors.append([round(float(v), 3) for v in (q[0], q[2], -q[1], math.atan2(d[0], -d[1]), w, h)])
def lattice(g, x, z, w, h, y, col, n=5, lit=True):
    g.add([[x - w/2, y, z], [x + w/2, y, z], [x + w/2, y, z + h], [x - w/2, y, z + h]], [(0, 1, 2, 3)], C('#2c4450') if not lit else C('#4e6a6a'), glow=.9 if lit else 0, var=0, blotch=0)
    bars(g, [(x - w/2, z), (x + w/2, z), (x + w/2, z + h), (x - w/2, z + h)], y - .02, col, w / n * .92, .016)

def rawshan(g, x, z, w=1.9, h=2.5, d=.75, y=0, col=SEAG, lit=True):
    """A carved wooden bay window, so that the people inside can see everything and nobody can see them."""
    col = mix(col, WOOD, .48); dk = mix(col, DEEP, .35); lt = mix(col, WHITE, .16); lit and g.lamp(x, y - d - .5, z + 1.2, .5); g.eyebox((x, y - d / 2 - .1, z + 1.12), (w + .4, d + .4, 2.3))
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
    if plant: tuft(g, x, y, z + r * 1.6 * tall, r * 1.9, pick([LEAF, OLIVE, C('#4d8a5a')]), 11, pick([None, C('#c8473f'), C('#f3efe0'), None]))

@own
def jars(g, x, y, z, n=4, s=1., solid=True):
    """Water, oil, more water. Somebody carried every one of these up from the harbour on their head."""
    spots = []
    for i in range(60):
        r = R(.17, .30) * s; a, q = R(0, TAU), R(0, .30 + .16 * n) * s; p = (x + q * math.cos(a), y + q * math.sin(a) * .62)
        if len(spots) >= n or any(math.hypot(p[0] - u, p[1] - v) < (r + e) * .98 for u, v, e in spots): continue
        spots.append((*p, r)); c = pick([C('#c67a55'), C('#b9664a'), C('#d6a06c'), C('#a8573a'), C('#cf8f66')]); h = r * R(2.5, 3.4); k = R(.86, 1.05); dk = c * .86
        with g.at(*p, z, rx=R(-.05, .05), ry=R(-.05, .05), rz=R(0, 6)):
            g.lathe([(r * .42, 0), (r * .70, h * .14), (r * k, h * .42), (r * k * .97, h * .60), (r * .60, h * .80), (r * .36, h * .87), (r * .34, h * .95), (r * .52, h), (r * .40, h * .985), (r * .28, h * .93)], np.array([dk, c, c, mix(c, WHITE, .12), c, dk, c, mix(c, WHITE, .2), C('#4a2f2a'), C('#33201f')]), 12)
            if R() < .6: [g.tube([(sx * r * .34, 0, h * .90), (sx * r * .72, 0, h * .88), (sx * r * .78, 0, h * .74)], r * .10, c, 5) for sx in (-1, 1)]
        solid and g.colbox((*p, z + h * .4), (r * 1.7, r * 1.7, h * .8))

def tuft(g, x, y, z, r, col, n=14, flower=None, sway=.35):
    for i in range(n):
        a = R(0, TAU); e = R(.25, 1.25); l = r * R(.7, 1.15); w = l * R(.13, .2); d = np.array([math.cos(a) * math.cos(e), math.sin(a) * math.cos(e), math.sin(e)]); s = np.array([-math.sin(a), math.cos(a), 0]) * w; b = np.array([x, y, z])
        tip = b + d * l - [0, 0, l * .16]; m = b + d * l * .55 + [0, 0, l * .06]; cc = np.array([col * .62, col * .95, col * .95, mix(col, [1, 1, .6], .3)])
        g.add([b, m + s, m - s, tip], [(0, 1, 3), (0, 3, 2)], cc, sway=[0, sway * .5, sway * .5, sway], var=.09)
        if flower is not None and R() < .5: [g.blob(tip + rng.normal(0, l * .06, 3), l * .06, flower, 1, sway=sway) for _ in range(3)]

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
    """One long piece of dyed cloth on poles: high at the back, heavy in the middle, two woven bands and a scalloped hem at the front."""
    c1 = mix(c1, C('#b08a68'), .14); c2 = mix(c2, C('#e0c48c'), .55)
    with g.at(x, y, 0, rz=rz):
        a, b = g.xf([[-w / 2, 0, z], [w / 2, -d, z - drop]]); g.awn.append([round(float(q), 2) for q in (a[0], -a[1], b[0], -b[1], a[2], b[2])])         # cloth is springy: the game wants to know where
        n = max(6, int(w / .42)); lip = lambda u: .13 * 4 * u * (1 - u)        # the front edge hangs between its poles
        f = lambda u, v: [(u - .5) * w, -v * d, z - drop * v - sag * math.sin(math.pi * v) * (.7 + .3 * math.sin(u * 9)) - lip(u) * v + .02 * math.sin(u * w * 5) * v]
        cloth(g, f, n, [(0, .76, c1), (.76, .79, c2), (.79, .84, c1), (.84, .94, c2), (.94, 1, c1)], lambda u, v: .22 * math.sin(math.pi * v) + .06 * v)
        h = lambda u, v: [(u - .5) * w, -d - .01 - .02 * v, z - drop - lip(u) + .02 * math.sin(u * w * 5) - .13 * v]; g.grid(h, n, 1, c1 * .9, both=True, sway=lambda u, v: .10 + .2 * v, var=.01); m = max(8, int(w / .21))
        for i in range(m):
            u = (i + .5) / m; p = np.array(h(u, 1)); q = w / m * .5; v = [p + [-q, 0, .01], p + [q, 0, .01], p + [q * .72, -.004, -.055], p + [0, -.01, -.115], p + [-q * .72, -.004, -.055]]; g.add(v, [(0, 1, 2, 3, 4)], c1 * .9, sway=[.3, .3, .4, .5, .4], var=0, blotch=0); g.add(v, [(4, 3, 2, 1, 0)], c1 * .74, sway=[.3, .3, .4, .5, .4], var=0, blotch=0)
        if poles:
            for s in (-1, 1): g.tube([(s * w * .485, -d * .97, zb), (s * w * .485, -d * .97, z - drop + .1)], .045, mix(WOOD, WHITE, .15), 7); g.lathe([(.05, 0), (.075, .05), (.02, .14), (.0, .2)], GOLD, 7, (s * w * .485, -d * .97, z - drop + .1)); g.colbox((s * w * .485, -d * .97, zb + 1), (.14, .14, 2))

def lantern(g, x, y, z, s=1., col=SAFF, cord=.3):
    """A hanging brass lamp, lit after dark."""
    g.lamp(x, y, z + .1, 1.0 * s)
    if cord: g.tube([(x, y, z + .3 * s), (x, y, z + .3 * s + cord)], .012, DARKW, 4)
    g.lathe([(.05 * s, 0), (.10 * s, .035 * s), (.115 * s, .09 * s)], mix(col, DARKW, .35), 6, (x, y, z), a0=.3); g.lathe([(.10, .08), (.14, .16), (.10, .25)], C('#e9b765'), 6, (x, y, z), a0=.3, glow=1.0, var=0, blotch=0) if s == 1 else g.lathe([(.10 * s, .08 * s), (.14 * s, .16 * s), (.10 * s, .25 * s)], C('#e9b765'), 6, (x, y, z), a0=.3, glow=1.0, var=0, blotch=0)
    g.lathe([(.12 * s, .25 * s), (.06 * s, .32 * s), (.01, .36 * s)], mix(col, DARKW, .25), 6, (x, y, z), a0=.3)

@own
def lampline(g, a, b, n=6, sag=.5, colours=(LIT,)):
    """Little glass oil lamps, each on three chains, along a cord."""
    a, b = np.array(a, float), np.array(b, float); P = [a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)] for t in np.linspace(0, 1, 15)]; g.tube(P, .012, DARKW, 4, cap=False, sway=.06); n = max(2, int(round(n * .72)))
    for i in range(n):
        t = (i + .5) / n; q = a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)]; p = q - [0, 0, .46]; c = pick([LIT, LIT, C('#ffb45c'), C('#ffb45c'), C('#7fd0c0')]) if len(colours) > 1 else pick([LIT, C('#ffb45c')]); g.lamp(*p, .5)
        for k in range(3): e = k * TAU / 3 + .4; g.tube([q, p + [.085 * math.cos(e), .085 * math.sin(e), .19]], .005, mix(GOLD, DARKW, .4), 3, cap=False, sway=.08)
        g.lathe([(.015, -.03), (.03, 0), (.075, .05), (.085, .10), (.055, .15), (.09, .20)], np.array([GOLD, GOLD, c, c, c * .95, mix(c, WHITE, .3)]), 8, p, glow=1., sway=.08, var=0, blotch=0)

@own
def laundry(g, a, b, n=5, sag=.3):
    """Washing: lengths of cloth, and here and there a long robe with its arms out."""
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); P = [a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)] for t in np.linspace(0, 1, 13)]; g.tube(P, .014, PALEW, 4, cap=False); o = np.array([d[1], -d[0], 0]); K = [C('#efe4cc'), C('#efe4cc'), C('#b5523f'), C('#3f7486'), C('#d3a24c'), C('#7d8f5c'), C('#8f5a68'), C('#e2cfa6')]
    for i in range(n):
        t = (i + R(.40, .60)) / n; c = pick(K); p = a + (b - a) * t - [0, 0, sag * 4 * t * (1 - t)]; L = np.linalg.norm(b - a) / n
        if i % 3 == 1: robe(g, p, d, min(.52, L * .5), R(1.0, 1.25), c); continue
        w = min(L * .86, R(.5, .85)); h = R(.65, 1.15); e = mix(c, C('#7a4a3a') if c.sum() > 2 else WHITE, .4)
        cloth(g, lambda u, v: p + d * (u - .5) * w * (1 - .06 * v) + [0, 0, -v * h] + o * .05 * math.sin(u * 8 + i) * v, 4, [(0, .82, c), (.82, .90, e), (.90, 1, c)], lambda u, v: .06 + .75 * v)

def robe(g, p, d, w, h, c):
    """A long robe hung by its shoulders. p is the middle of the neck, d runs along the line."""
    p, d = np.array(p, float), np.array(d, float); o = np.array([d[1], -d[0], 0]); wd = lambda v: w * (.30 + .30 * v ** 1.3)
    e = mix(c, C('#7a4a3a') if c.sum() > 2 else WHITE, .45); cloth(g, lambda u, v: p + d * (u * 2 - 1) * wd(v) + [0, 0, -.02 - .05 * (abs(u * 2 - 1)) * (1 - v) - v * h] + o * (.05 * math.sin(u * 9) * v + .02), 6, [(0, .90, c), (.90, 1, e)], lambda u, v: .05 + .7 * v)
    for sg in (-1, 1): g.add([p + d * q + [0, 0, -z] + o * (.02 + sg * .012) for q, z in ((-.03, .03), (.03, .03), (.03, .45 * h), (-.03, .45 * h))], [(0, 1, 2, 3)], e, sway=[.05, .05, .3, .3], var=0, blotch=0)
    for s in (-1, 1): g.grid(lambda u, v: p + d * s * (w * .27 + u * w * .62) + [0, 0, -.05 - .10 * u - v * (.20 + .16 * u)] + o * .02, 3, 2, c * .92, both=True, sway=lambda u, v: .1 + .35 * v, var=0)

def crisp(prof, cols):
    """An outline for lathe where every band keeps its own colour right up to its edge."""
    P, K = [], []
    for i, c in enumerate(cols): e = .0006 * (i > 0); P += [(prof[i][0], prof[i][1] + e), prof[i + 1]]; K += [c, c]
    return P, np.array(K)

def crate(g, x, y, z, s=.6, col=PALEW, rz=0, fill=None):
    """What a ship brings home: a bale of cloth tied with rope, a brass-cornered chest or, with `fill`, a square basket of fruit."""
    hh = s * .8; dk = mix(WOOD, DARKW, .5); rope = C('#cbb084'); kind = 2 if fill is not None else int(abs(math.floor(x * 7.3) + math.floor(y * 3.1) + math.floor(z * 1.3))) % 2
    def loop(h_, w_, d_, k, along):
        q = .10 * s; P = [(-w_ + q, -d_), (w_ - q, -d_), (w_, -d_ + q), (w_, d_ - q), (w_ - q, d_), (-w_ + q, d_), (-w_, d_ - q), (-w_, -d_ + q), (-w_ + q, -d_)]; g.tube([(k, u, h_ + v) if along else (u, k, h_ + v) for u, v in P], .020 * s + .006, rope, 5, cap=False)
    with g.at(x, y, z, rz=rz):
        g.colbox((0, 0, s * .4), (s, s, s * .8))
        if kind == 0:
            c = [C('#d9c9a4'), C('#a9604a'), C('#5f7a94'), C('#9a9462')][int(abs(math.floor(x * 5.7 + y * 2.3))) % 4]; g.box((0, 0, hh / 2), (s * .97, s * .97, hh), c, .13 * s, cell=max(.2, s * .4), var=.04)
            for k in (-.22, .22): loop(hh / 2, s * .492, hh * .505, k * s, False)
            loop(hh / 2, s * .492, hh * .505, 0, True); g.blob((0, -.22 * s, hh + .02 * s), (.06 * s, .05 * s, .035 * s), rope, 1, .05)
        elif kind == 1:
            c = mix(col, C('#8a5638'), .55); g.box((0, 0, hh * .36), (s * .94, s * .94, hh * .72), c, .02, cell=max(.25, s * .45)); g.box((0, 0, hh * .86), (s, s, hh * .27), mix(c, WHITE, .06), .05 * s, cell=max(.25, s * .45))
            for q in (-.30, .30): g.box((q * s, 0, hh * .5), (.085 * s, s * 1.012, hh * 1.006), dk, .006, cell=9)
            g.box((0, -s * .5, hh * .68), (.17 * s, .03, .22 * s), GOLD, .008, cell=9)
        else:
            c = mix(col, C('#d9b06a'), .5)
            for k in range(6): zz = hh * (k + .5) / 6; w_ = s * (.90 + .05 * zz / hh + .025 * (k % 2)); g.box((0, 0, zz), (w_, w_, hh / 6 + .004), mix(c, WOOD, .28 * (k % 2)), .012, cell=9, var=.03)
            loop_ = [(-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1)]; g.tube([(a_ * s * .475, b_ * s * .475, hh) for a_, b_ in loop_], .028 * s + .008, mix(c, WHITE, .12), 6, cap=False)
            r = s * .115; g.box((0, 0, hh + .002), (s * .86, s * .86, .02), mix(fill, DARKW, .5), 0, cell=9)
            for i in range(26): g.blob((R(-.36, .36) * s, R(-.36, .36) * s, hh + R(0, .10) * s), r, mix(fill, WHITE, R(0, .12)), 1, .06, var=.07)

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

def dome(g, x, y, z, r, col=C('#2f9c96'), ribs=0, solid=True, tall=1.):
    """An onion of glazed tiles on a painted drum. `ribs` flutes it, for the important ones."""
    Q_ = [(1.0, 0), (1.0, .30), (.95, .34), (1.05, .52), (1.09, .74), (1.03, .98), (.86, 1.22), (.60, 1.44), (.32, 1.62), (.13, 1.76), (.04, 1.92)]; Q_ = [(a, b if b < .35 else .34 + (b - .34) * tall) for a, b in Q_]; top = Q_[-1][1]
    if solid: n = 14; q = [Q_[i] for i in (0, 1, 4, 6, 7, 8, 10)]; g.solid([[x + r * a * math.cos(t), y + r * a * math.sin(t), z + r * b] for a, b in q for t in np.arange(n) * TAU / n], [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(q) - 1) for j in range(n)])
    pl = mix(LIME, SAND, .2); g.lathe([(r * 1.04, 0), (r * 1.04, .06 * r), (r, .08 * r), (r, .27 * r), (r * 1.05, .29 * r), (r * 1.05, .34 * r), (r * .95, .36 * r)], np.array([pl, pl, LAPIS, LAPIS, GOLD, pl, pl]), 24 if r > 1 else 14, (x, y, z)); m = 12 if r < 2.2 else 20
    for i in range(m if solid else 0):                                         # a ring of diamonds on the drum
        a = i / m * TAU; e = .085 * r; rr = r * 1.012; P_ = [(x + rr * math.cos(a + da), y + rr * math.sin(a + da), z + .175 * r + dz) for da, dz in ((-e / r, 0), (0, -e), (e / r, 0), (0, e))]; g.add(P_, [(0, 1, 2, 3)], mix(GOLD, WHITE, .35) if i % 2 else mix(GLAZE, WHITE, .35), var=0, blotch=0)
    S_ = Q_[2:]; hi = C('#e6f0c8')
    if ribs:
        k = ribs * 4; f = lambda u, v: (lambda a, b: [x + r * a * math.cos(u * TAU) * (1 + .045 * math.cos(u * TAU * ribs) * min(1, a * 1.6)), y + r * a * math.sin(u * TAU) * (1 + .045 * math.cos(u * TAU * ribs) * min(1, a * 1.6)), z + r * b])(*(np.interp(v * (len(S_) - 1), range(len(S_)), [q[i] for q in S_]) for i in (0, 1)))
        g.grid(f, k, len(S_) - 1, lambda u, v: mix(mix(col, col * .62, .5 - .5 * math.cos(u * TAU * ribs)), hi, .28 * v), var=0)
    else: g.lathe([(r * a, r * b) for a, b in S_], np.array([mix(col, hi, t) for t in np.linspace(0, .32, len(S_))]), 22 if r > 1 else 14, (x, y, z))
    q = min(1.5, .5 + r * .3); g.lathe([(.05 * q, 0), (.15 * q, .13 * q), (.04 * q, .27 * q), (.10 * q, .38 * q), (.03 * q, .50 * q), (.06 * q, .58 * q), (.01, 1.0 * q)], GOLD, 8, (x, y, z + r * top - .06 * q))

def windtower(g, x, y, z, w=1.9, h=4.2, col=WHITE, near=True):
    """Barjeel: the coast's chimney-for-wind."""
    if near: g.colbox((x, y, z + h / 2 + .08), (w + .24, w + .24, h + .16))
    g.box((x, y, z + h / 2), (w, w, h), col, .07); g.box((x, y, z + h * .46), (w + .16, w + .16, .14), mix(col, SAND, .4), .03); g.box((x, y, z + h + .06), (w + .3, w + .3, .2), mix(col, SAND, .25), .05)
    for r in range(4):
        with g.at(x, y, 0, rz=r * math.pi / 2):
            for s in (-1, 0, 1):
                P = arch(w * .22, h * .42, 6, x=s * w * .29, z=z + h * .52); g.add([(a, -w / 2 - .012, b) for a, b in P], [tuple(range(len(P)))], C('#5d6b86'), var=0); near and frame(g, w * .22, h * .42, -w / 2, mix(col, WHITE, .4), s * w * .29, z + h * .52, .04, .05)
            for s in (-.3, .3) if near else (): g.tube([(s * w, -w / 2 + .1, z + h * .97), (s * w, -w / 2 - .5, z + h * .97)], .045, WOOD, 5)

def spire(g, x, y, z, h, r=1.1, col=None, glaze=None):
    """One of the slim towers that tell a ship it is nearly home."""
    col = mix(LIME, SAND, .35) if col is None else col; glaze = GLAZE if glaze is None else glaze; q = lambda t: r * (1.12 - .34 * t); hi = mix(col, WHITE, .35); prof, cs = [(r * 1.35, -2), (r * 1.35, .06 * h), (r * 1.2, .075 * h)], [col * .92, col, hi]
    for a, b, c in ((.08, .27, col), (.27, .275, GOLD), (.275, .315, glaze), (.315, .32, GOLD), (.32, .50, col), (.50, .505, GOLD), (.505, .545, LAPIS), (.545, .55, GOLD), (.55, .70, col)): prof += [(q(a), a * h), (q(b), b * h)]; cs += [c, c]
    prof += [(q(.7) * 1.25, .715 * h), (q(.7) * 1.3, .725 * h), (q(.7) * 1.6, .74 * h), (q(.7) * 1.65, .775 * h), (q(.7) * 1.45, .775 * h), (q(.7) * 1.45, .75 * h), (r * .56, .75 * h), (r * .54, .90 * h), (r * .72, .905 * h), (r * .72, .915 * h)]; cs += [hi, col * .85, hi, hi, hi, col * .8, col, col, hi, hi]
    g.lathe(prof, np.array(cs), 12, (x, y, z)); [g.add([(x + r * .57 * math.cos(a + s * .22), y + r * .57 * math.sin(a + s * .22), z + zz * h) for s, zz in ((-1, .765), (1, .765), (1, .85), (0, .875), (-1, .85))], [(0, 1, 2, 3, 4)], C('#4a5570'), glow=1, var=0, blotch=0) for a in np.arange(6) * TAU / 6]; dome(g, x, y, z + .905 * h, r * .64, glaze, solid=False, tall=1.25)

def star(g, x, y, z, r, hh=.5, water=.36, bowl=True):
    """An eight-pointed pool, as low as a seat, with a lotus of marble that bubbles rather than squirts."""
    A = np.arange(16) * TAU / 16 + TAU / 32; ring = lambda k, zz: np.array([[x + r * k * (1.0 if i % 2 else .80) * math.cos(a), y + r * k * (1.0 if i % 2 else .80) * math.sin(a), z + zz] for i, a in enumerate(A)]); pl = mix(LIME, WHITE, .4); T_ = [(1, 0, None), (1, hh - .10, None), (1.04, hh - .08, pl), (1.04, hh, pl), (.88, hh, pl), (.86, water - .2, C('#3f8f9c'))]
    for (a, za, c), (b, zb, d) in zip(T_[:-1], T_[1:]):
        P, Q = ring(a, za), ring(b, zb)
        for i in range(16): j = (i + 1) % 16; g.add([P[i], P[j], Q[j], Q[i]], [(0, 1, 2, 3)], [GLAZE, LAPIS][i % 2] if d is None else d, var=.02, blotch=.02)
    g.add(np.r_[ring(.87, water), [[x, y, z + water]]], [(i, (i + 1) % 16, 16) for i in range(16)], C('#4fb0b4'), var=0)
    for i in range(16): P, Q = ring(1.006, .06), ring(1.006, hh - .16); a, b, c, d = P[i], P[(i + 1) % 16], Q[(i + 1) % 16], Q[i]; m = (a + b + c + d) / 4; g.add([(a + d) / 2 * .3 + m * .7, (a + b) / 2 * .8 + m * .2, (b + c) / 2 * .3 + m * .7, (c + d) / 2 * .8 + m * .2], [(0, 1, 2, 3)], mix(GOLD, WHITE, .4), var=0, blotch=0)
    if bowl: s = r / 2.5; g.lathe([(.50 * s, 0), (.34 * s, .12), (.16 * s, water + .06), (.20 * s, water + .12), (.74 * s, water + .30), (.80 * s, water + .36), (.70 * s, water + .33), (.05, water + .30)], pl, 16, (x, y, z)); [g.blob((x + .66 * s * math.cos(a), y + .66 * s * math.sin(a), z + water + .27), (.15 * s, .15 * s, .10), pl, 1, .02) for a in np.arange(8) * TAU / 8]

def basin(g, x, y, z, r, hh=.5, water=.36, deep=.30):
    """The same pool for getting into: a rim to climb over, a floor under the water, and the lotus in the middle."""
    A = np.arange(16) * TAU / 16 + TAU / 32; f = max(.02, water - deep); hh = max(hh, .46); ring = lambda k, zz: np.array([[x + r * k * (1.0 if i % 2 else .80) * math.cos(a), y + r * k * (1.0 if i % 2 else .80) * math.sin(a), z + zz] for i, a in enumerate(A)])
    L = [(1.03, -.05), (1.03, hh), (.87, hh), (.87, f)]
    for (a, za), (b, zb) in zip(L[:-1], L[1:]): g.solid(np.r_[ring(a, za), ring(b, zb)], [(i, (i + 1) % 16, 16 + (i + 1) % 16, 16 + i) for i in range(16)])
    g.solid(np.r_[ring(.87, f), [[x, y, z + f]]], [(i, (i + 1) % 16, 16) for i in range(16)]); s = r / 2.5; g.colbox((x, y, z + (water + .30) / 2), (s * .95, s * .95, water + .30))

def parapet(g, w, d, z, col, style=0, t=.24, h=.55, step=.75, near=True):
    if isinstance(style, tuple): parapet(Geo('scrap'), w, d, z, col, style[1], t, h, step, near); return crest(g, w, d, z, col, style[0])                         # (somebody has to throw the dice the old edge threw)
    for sx, sy, ww, dd in ((0, -1, w, t), (0, 1, w, t), (-1, 0, t, d - 2 * t), (1, 0, t, d - 2 * t)): g.box((sx * (w - t) / 2, sy * (d - t) / 2, z + h / 2 - .05), (ww, dd, h + .1), col, .04 if near else 0, cell=1.1 if near else 9)
    g.box((0, -d / 2 - .03, z + .02), (w + .14, .2, .12), mix(col, SAND, .3), .03)
    n = max(3, int(w / step)); s = w / n
    for i in range(n):
        x = -w / 2 + s * (i + .5); zz = z + h
        if style == 0: P = [(x - s * .36, zz), (x + s * .36, zz), (x + s * .36, zz + .14), (x + s * .19, zz + .14), (x + s * .19, zz + .28), (x, zz + .42), (x - s * .19, zz + .28), (x - s * .19, zz + .14), (x - s * .36, zz + .14)]
        elif style == 1: P = [(x - s * .4, zz), (x + s * .4, zz), (x + s * .3, zz + .22), (x, zz + .4), (x - s * .3, zz + .22)]
        else: P = [(x - s * .30, zz), (x + s * .30, zz), (x + s * .30, zz + .12), (x + s * .18, zz + .12), (x + s * .18, zz + .24), (x + s * .07, zz + .24), (x + s * .07, zz + .36), (x - s * .07, zz + .36), (x - s * .07, zz + .24), (x - s * .18, zz + .24), (x - s * .18, zz + .12), (x - s * .30, zz + .12)]
        g.prism(P, -d / 2, -d / 2 + t, col, mix(col, WHITE, .4))

def lip(g, w, d, h, c, L=.36, horns=False, gap=None, t=.2, solid=True, seat=(.1, .012)):
    """The edge of a roof. On the older houses the corners stand up, like ears. gap: (side, from, to), where some stairs come up. seat: how far down over the wall it reaches, and how far out."""
    k = .42 if horns else 0; hi = mix(c, WHITE, .30)
    for i, W in enumerate((w, d, w, d)):
        with g.at(math.sin(i * math.pi / 2) * w / 2, -math.cos(i * math.pi / 2) * d / 2, h, rz=i * math.pi / 2):
            for a, b in ([(-W / 2, W / 2)] if not gap or gap[0] != i else [(-W / 2, gap[1]), (gap[2], W / 2)]):
                if b - a < .1: continue
                E = lambda x, s: [(x, L + k), (x - s * .20, L + k + .03), (x - s * .42, L + k * .34), (x - s * .86, L)] if k and abs(abs(x) - W / 2) < .01 else [(x, L)]
                g.prism([(a, -seat[0]), (b, -seat[0])] + E(b, 1) + E(a, -1)[::-1], -seat[1], t, c, hi, var=0); solid and g.colbox(((a + b) / 2, t / 2, L / 2 - .1), (b - a, t, L + .2))

def spout(g, x, z, c, run=1.5):
    """A gutter, and what thirty winters of it have done to the paint."""
    g.box((x, -.24, z), (.15, .56, .11), mix(WOOD, STONE, .45), 0, cell=9); d = mix(c * .83, C('#8f8a96'), .16); q = R(-.05, .05); w = R(.12, .19)
    g.add([(x - w, -.013, z - .05), (x + w, -.013, z - .05), (x + w * .8 + q, -.013, z - run * .5), (x + w * .3 + q, -.013, z - run), (x - w * .5 + q, -.013, z - run * .8)], [(0, 4, 3, 2, 1)], np.array([d, d, mix(d, c, .5), c, mix(c, d, .1)]), var=0)

@own
def crest(g, w, d, z, col, kind):
    """The other ways of finishing off a roof. For a long time every house in the row had the same zigzag, as if one builder had won a bet."""
    hi = mix(col, WHITE, .35); f = -d / 2
    if kind == 3: lip(g, w, d, z, col, .44, True, t=.24, solid=False); return                                                    # ears
    if kind == 6: lip(g, w, d, z, col, .50, False, t=.26, solid=False); [g.box((0 if a else b * (w - .26) / 2, a * (d - .26) / 2, z + .54), (w + .10 if a else .36, .36 if a else d + .10, .10), hi, .02, cell=9) for a, b in ((-1, 0), (1, 0), (0, -1), (0, 1))]; return          # nothing at all, with a ledge on it
    if kind == 5:                                                                                                         # a crown over the door, with a hole in it for each pigeon
        lip(g, w, d, z, col, .40, True, t=.24, solid=False); a = min(1.7, w * .26); K = [(-a - .55, -.05), (a + .55, -.05), (a + .55, .42), (a + .22, .50), (a, .72), (a, .98), (a * .72, 1.10), (a * .40, 1.40), (0, 1.62), (-a * .40, 1.40), (-a * .72, 1.10), (-a, .98), (-a, .72), (-a - .22, .50), (-a - .55, .42)]
        g.prism([(p, z + q) for p, q in K], f - .05, f + .30, col, hi, var=0)
        for x in (-a * .56, 0, a * .56): Q_ = keel(.34, .56, 5, x, z + .42 + (.12 if x == 0 else 0)); [g.add([(p, y, q) for p, q in Q_], [tuple(range(len(Q_)))[::s]], mix(C('#3b5669'), C('#6b7f86'), .4), var=0, blotch=0) for y, s in ((f - .062, 1), (f + .312, -1))]
        g.lathe([(.05, 0), (.13, .10), (.04, .22), (.08, .32), (.01, .62)], GOLD, 8, (0, f + .12, z + 1.58)); return
    # kind 4: a wall with more sky in it than wall
    H, t = .74, .16; g.box((0, 0, z + .04), (w, d, .10), col, 0, cell=9)
    for sx, sy, L in ((0, -1, w), (0, 1, w), (-1, 0, d), (1, 0, d)):
        with g.at(sx * (w - t) / 2, sy * (d - t) / 2, z, rz={(0, -1): 0, (1, 0): math.pi / 2, (0, 1): math.pi, (-1, 0): -math.pi / 2}[(sx, sy)]):
            g.box((0, 0, .11), (L, t + .04, .22), col, .02, cell=9); g.box((0, 0, H + .05), (L + .06, t + .10, .12), hi, .03, cell=9); n = max(3, round((L - .4) / .50)); b = (L - .4) / n
            for i in range(n + 1):
                x = -L / 2 + .2 + b * i; q = .2 if i in (0, n) else .07; g.box((x, 0, H * .5 + .06), (q * 2, t, H - .1), col, 0, cell=9)
                if i < n: m = x + b / 2; g.prism([(x + .06, H + .01), (x + .06, H - .24), (x + .11, H - .16), (m, H - .03), (x + b - .11, H - .16), (x + b - .06, H - .24), (x + b - .06, H + .01)][::-1], -t / 2, t / 2, col, var=0)
    for sx in (-1, 1): g.box((sx * (w / 2 - .17), f + .17, z + .55), (.36, .36, 1.1), col, .03, cell=9); g.lathe([(.10, 0), (.17, .14), (.12, .30), (.02, .42)], hi, 8, (sx * (w / 2 - .17), f + .17, z + 1.09))

def coralstone(g, x, z, y=0, n=8):
    """Where the plaster has fallen."""
    worn(g, x, z + n * .034, y, .42 + n * .045, LIME * .97); g = Geo('scrap')                                         # it used to be loose bricks. They are still laid, out of sight, so that nothing after them moves
    for i in range(n): r = i // 3; g.box((x + (i % 3 - 1) * .36 + (r % 2) * .17 + R(-.02, .02), y - .012, z + r * .2), (R(.28, .34), .06, .16), mix(CORAL, SAND, R(0, .8)), .025, cell=9, var=.06)

@own
@own
def bare(g, x, z, y, s, col):
    """What the plaster was hiding: the same wall, a little browner, and in no particular shape."""
    n = 15; a = R(0, TAU); k = [R(.80, 1.10) for _ in range(n)]; g.add([(x + math.cos(a + TAU * i / n) * s * 1.42 * k[i], y, z + math.sin(a + TAU * i / n) * s * .98 * k[i]) for i in range(n)], [tuple(range(n))], mix(col, C('#b98f62'), .17), var=0, blotch=.04)

def worn(g, x, z, y, s, col, gap=.012):
    """A place where the plaster has come away and nobody has minded: a few courses of stone, drawn round, and a crack going off."""
    bare(g, x, z, y - gap * .5, s, col)
    ink = mix(C('#a58a6a'), WOOD, .35)
    def line(a, b, t=.011):
        a, b = np.array(a), np.array(b); d = b - a; q = np.array([d[1], -d[0]]) / (np.linalg.norm(d) + 1e-6) * t; m = (a + b) / 2 + R(-.012, .012); g.add([(a[0] - q[0] * .5, y - gap, a[1] - q[1] * .5), (a[0] + q[0] * .5, y - gap, a[1] + q[1] * .5), (m[0] + q[0], y - gap, m[1] + q[1]), (b[0] + q[0] * .3, y - gap, b[1] + q[1] * .3), (b[0] - q[0] * .3, y - gap, b[1] - q[1] * .3), (m[0] - q[0], y - gap, m[1] - q[1])], [(0, 1, 2, 5), (5, 2, 3, 4)], ink, var=0, blotch=0)
    done = []
    for k in range(40):                                                        # drawn like somebody who got bored: a corner here, three sides there
        w, h = R(.26, .48), R(.17, .27); u, v = R(-1, 1) * s * 1.15, R(-1, 1) * s * .7
        if len(done) > 2 + s * 4 or any(abs(u - q[0]) < (w + q[2]) / 2 + .05 and abs(v - q[1]) < (h + q[3]) / 2 + .045 for q in done): continue
        done.append((u, v, w, h)); c = [(x + u + sx * w / 2 + R(-.025, .025), z + v + sz * h / 2 + R(-.02, .02)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; miss = int(R(0, 7))
        for i in range(4):
            if i != miss: line(c[i], c[(i + 1) % 4])
    a = R(.5, 1.2) * pick([-1, 1]); p = np.array([x + s * .9 * math.sin(a), z + s * .7]); 
    for i in range(int(3 + s * 4)):
        d = np.array([math.sin(a) * .5 + R(-.6, .6), 1.]) * R(.10, .22); t = np.array([d[1], -d[0]]); t = t / np.linalg.norm(t) * .014; k = p + d; g.add([(p[0] - t[0], y - gap, p[1] - t[1]), (p[0] + t[0], y - gap, p[1] + t[1]), (k[0] + t[0] * .8, y - gap, k[1] + t[1] * .8), (k[0] - t[0] * .8, y - gap, k[1] - t[1] * .8)], [(0, 1, 2, 3)], ink, var=0, blotch=0); p = k

def house(g, x, y, w, d, h, col=WHITE, rz=0, z=0, par=0, solid=True, fine=False):
    """A plain coral-stone body. Its front wall lies at local y = -d/2; the caller dresses it."""
    return _House(g, x, y, z, w, d, h, col, rz, par, solid, fine)
class _House:
    def __init__(s, g, x, y, z, w, d, h, col, rz, par, solid, fine=False):
        col = wall(col); s.g, s.w, s.d, s.h, s.col, s.fine = g, w, d, h, col, fine; s.cm = g.at(x, y, z, rz=rz); s.cm.__enter__()
        dust = mix(SAND, C('#cfa574'), .5); soil = lambda p: (lambda t: col[None] * (1 - t) + dust[None] * t)(.46 * (1 - smooth(.35, 1.55, p[:, 2] + .3 * np.sin(p[:, 0] * 1.7 + p[:, 1] * 2.3 + x)))[:, None])            # the street, trying to climb the wall
        g.box((0, 0, h / 2 - .3), (w, d, h + .6), soil, .09, cell=.95, blotch=.045); g.box((0, 0, .14), (w + .12, d + .12, .5), mix(mix(col, STONE, .55), dust, .25), .05)
        if solid:                                                              # the roof is a place, with a low wall round it
            g.colbox((0, 0, h / 2 - 1), (w, d, h + 2)); [g.colbox((a * (w - .3) / 2, b * (d - .3) / 2, h + .27), (w if b else .3, d if a else .3, .54)) for a, b in ((0, -1), (0, 1), (-1, 0), (1, 0))]
        parapet(g, w, d, h, col, par); s.f = -d / 2
        for q in (-.52, -.12): g.box((0, -d / 2 - .02, h + q), (w + .04, .07, .06), mix(col, WHITE, .3), .01, cell=9)                  # a carved band under the roof
        if isinstance(par, tuple): par = par[1]
        n = int(w / .42); t = GLAZE if par == 0 else LAPIS if par == 2 else col * .80
        for i in range(n): a, b, r = -w / 2 + w * (i + .5) / n, h - .32, .125; (g if s.fine else Geo('scrap')).add([(a - r, -d / 2 - .014, b), (a, -d / 2 - .014, b - r), (a + r, -d / 2 - .014, b), (a, -d / 2 - .014, b + r)], [(0, 1, 2, 3)], t if i % 2 or par == 1 else mix(GOLD, col, .3), var=.02, blotch=0)
    def __enter__(s): return s
    def __exit__(s, *a): s.cm.__exit__(None, None, None)
    def side(s, k):
        """Dress another wall: k = 1 east, 2 back, 3 west. y is then measured from that wall."""
        a = k * math.pi / 2; dd = s.w / 2 if k % 2 else s.d / 2; return s.g.at(math.sin(a) * dd, -math.cos(a) * dd, 0, rz=a)
