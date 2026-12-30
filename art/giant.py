"""Somebody large, lying on his back in the sea with his hands full. People took him for a hill and built a city on it (see hush.py).

Everything is given in the game's own numbers, measured from his navel: x to his left, y up out of the water, z towards his feet.
He's put together out of soft round shapes that melt into one another, and then a skin is drawn over the lot."""
from kit import *
import sys
SKIN, SKIN2, ROSY, PALM, NAIL = C('#c58a5f'), C('#a96f4d'), C('#cc6f58'), C('#d9a47c'), C('#e6c3a2')
ROBE, ROBE2, HEM = C('#54789c'), C('#3f5f86'), C('#d6b265'); BEARD, BEARD2, LASH = C('#e9e4d8'), C('#c3c4c8'), C('#3a3346')
GRASS, GRASS2, GRASS3 = C('#a59a4e'), C('#87913f'), C('#c4a85a')
def B(P): P = np.asarray(P, float); return np.stack([P[..., 0], -P[..., 2], P[..., 1]], -1)       # the game's way round -> Blender's

# ---------------------------------------------------------------- soft shapes: how far is it from here to his skin?
def ell(c, r):
    c, r = np.array(c, float), np.array(r, float)
    def f(p): q = (p - c) / r; k0 = np.sqrt((q * q).sum(-1)) + 1e-9; k1 = np.sqrt(((q / r) ** 2).sum(-1)) + 1e-9; return k0 * (k0 - 1) / k1
    return f
def cap(a, b, ra, rb=None):
    a, b = np.array(a, float), np.array(b, float); rb = ra if rb is None else rb; d = b - a; L = (d * d).sum()
    def f(p): t = np.clip(((p - a) * d).sum(-1) / L, 0, 1); return np.linalg.norm(p - a - d * t[..., None], axis=-1) - (ra + (rb - ra) * t)
    return f
def chain(pts, rs): return [cap(pts[i], pts[i + 1], rs[i], rs[i + 1]) for i in range(len(pts) - 1)]
def smin(a, b, k): h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k / 4
def melt(shapes):
    """[(shape, how softly it joins what came before; negative: cut out)]"""
    def f(p):
        d = None
        for s, k in shapes:
            q = s(p)
            if d is None: d = q
            elif k > 0: d = smin(d, q, k)
            else: d = -smin(-d, q, -k)
        return d
    return f

def skin(f, lo, hi, h):
    """A net laid over f = 0, a knot in every cell it goes through, each pulled down on to the surface."""
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / h).astype(int) + 1; ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1); D = np.concatenate([f(G[i:i + 16].reshape(-1, 3)) for i in range(0, n[0], 16)]).reshape(n); s = D < 0
    c = np.zeros(n - 1, bool); a = s[:-1, :-1, :-1]
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): c |= s[i:n[0] - 1 + i, j:n[1] - 1 + j, k:n[2] - 1 + k] != a
    ix = np.full(n - 1, -1); ix[c] = np.arange(c.sum()); I = np.argwhere(c); P = lo + (I + .5) * h
    def grad(p, e=.05): return np.stack([f(p + e * np.eye(3)[i]) - f(p - e * np.eye(3)[i]) for i in range(3)], -1) / (2 * e)
    for _ in range(5): g = grad(P); d = f(P); step = g * (d / np.maximum((g * g).sum(-1), .05))[:, None]; L = np.linalg.norm(step, axis=1, keepdims=True); P = P - step * np.minimum(1, h * .5 / np.maximum(L, 1e-9))
    F = []
    for axis in range(3):
        u, v = (axis + 1) % 3, (axis + 2) % 3; A = [slice(None)] * 3; Z = [slice(None)] * 3; A[axis] = slice(0, -1); Z[axis] = slice(1, None); e = s[tuple(A)] != s[tuple(Z)]; into = s[tuple(A)]
        E = np.argwhere(e); E = E[(E[:, u] > 0) & (E[:, v] > 0) & (E[:, u] < n[u] - 1) & (E[:, v] < n[v] - 1)]
        def at(du, dv): q = E.copy(); q[:, u] -= du; q[:, v] -= dv; return ix[q[:, 0], q[:, 1], q[:, 2]]
        Q = np.stack([at(1, 1), at(0, 1), at(0, 0), at(1, 0)], 1); o = into[E[:, 0], E[:, 1], E[:, 2]]; Q[~o] = Q[~o][:, ::-1]; F.append(Q)
    F = np.concatenate(F); N = grad(P); N /= np.linalg.norm(N, axis=1, keepdims=True) + 1e-9; return P, F, N
def under(P, F, y): """nobody will ever see this side of him"""; k = (P[F][:, :, 1] > y).any(1); F = F[k]; u, i = np.unique(F, return_inverse=True); return u, i.reshape(F.shape)
def put(g, f, lo, hi, h, col, below=-3., solid=False):
    P, F, N = skin(f, lo, hi, h); u, F = under(P, F, below); P, N = P[u], N[u]; c = col(P, N) if callable(col) else np.repeat(np.asarray(col, float)[None], len(P), 0)
    g.add(B(P), [tuple(q) for q in F], c, var=0, blotch=.035); solid and g.solid(B(P), [tuple(q) for q in F]); return P, F, N

# ---------------------------------------------------------------- him
TRUNK = melt([(ell((0, -2, 0), (39, 20, 37)), 0), (ell((0, -4, -44), (31, 19, 31)), 9), (ell((29, -3, -61), (13.5, 14, 14)), 8), (ell((-29, -3, -61), (13.5, 14, 14)), 8), (ell((0, -5, 35), (29, 15, 23)), 9)]
    + [(s, 6) for s in chain([(12.5, -5, 40), (15, -1.5, 72)], [13, 10])] + [(s, 6) for s in chain([(-12.5, -5, 40), (-15, -1.5, 72)], [13, 10])] + [(cap((0, -3, -62), (0, -1, -84), 16, 14), 8)])
SLEEVE = {1: melt([(s, 5) for s in chain([(32, -1, -60), (44, -2, -42), (44, 0, -23)], [10.5, 9.4, 9])] + [(s, 4) for s in chain([(44, 0, -23), (37, 8, -27), (30.5, 13.4, -31.5)], [9, 8.4, 9])]),
    -1: melt([(s, 5) for s in chain([(-32, -1, -60), (-44, -4, -36), (-44, -5, -8)], [10.5, 9, 7.6])] + [(s, 4) for s in chain([(-44, -5, -8), (-41, -4.6, 12)], [7.6, 7.8])])}
KH, ZH = 1.15, -72.                                                       # his head is drawn a little bigger than it was thought of
def H(p): p = np.asarray(p, float); return np.array([p[0] * KH, p[1] * KH, ZH + (p[2] - ZH) * KH])
def big(f): return lambda p: KH * f(np.stack([p[..., 0] / KH, p[..., 1] / KH, ZH + (p[..., 2] - ZH) / KH], -1))
EYE, RE = (9.4, 11.6, -97.3), 6.
two = lambda c, r, k: [(ell(c, r), k), (ell((-c[0], c[1], c[2]), r), k)]
SKULL = [(ell((0, -1, -99), (23, 18.6, 27)), 0), (ell((0, 3, -78), (13.5, 11.5, 10)), 7), *two((11.8, 7.4, -87.6), (9.2, 8.8, 9.0), 6), *two((9, 11.4, -106.6), (9.4, 7.4, 4.6), 5), (ell((0, 12.2, -82.5), (9, 5.6, 5)), 4), *two((9.4, 19.4, -97.3), (6.3, 4.8, 5.3), -1.6),
    (cap((0, 14.6, -104), (0, 20.8, -90.8), 3.0, 4.7), 3.5), (ell((0, 21.2, -89.4), (5.0, 5.2, 5.2)), 2.2), *two((4.6, 18.4, -88.6), (3.2, 3.4, 3.7), 1.4)]
_plain = melt(SKULL)
def side(y, z):
    """how far out his temple is, at this height"""
    x = 40.
    for _ in range(60): x -= max(.02, .8 * float(_plain(np.array([[x, y, z]]))[0]))
    return x
def laugh(y, z0, z1, r=1.25, n=7):
    """One of the lines beside his eye. They're a good metre across and make very decent stairs."""
    P = [];
    for t in np.linspace(0, 1, n): z = z0 + (z1 - z0) * t; yy = y - .7 * (2 * t - 1) ** 2; P.append((side(yy, z) + r * .22, yy - r * .55, z))
    return chain(P, [r * (.35 + .65 * math.sin(math.pi * (.12 + .76 * t))) for t in np.linspace(0, 1, n)])
STAIRS = [(12.7, -101.4, -92.4), (10.9, -102.4, -91.0), (9.1, -102.4, -90.2), (7.5, -99.6, -91.0)]
RIM = [(21.4, 6.4, -96.0), (23.2, 7.4, -100.4), (27.4, 7.6, -103.2), (31.8, 7.2, -101.2), (34.2, 6.6, -95.6), (33.4, 5.8, -89.6), (30.6, 4.9, -85.2), (26.8, 4.2, -83.0)]
EAR = [(ell((26.8, 3.7, -93.2), (8.3, 2.3, 11.2)), .8)] + [(s, .9) for s in chain(RIM, [1.3, 1.55, 1.7, 1.7, 1.7, 1.7, 2.0, 2.7])] + [(s, 1.0) for s in chain([(31.5, 5.0, -90.5), (31.6, 5.0, -93.5), (31.3, 5.0, -96.6), (30.2, 4.9, -99.2), (27.6, 4.8, -100.8)], [1.2, 1.5, 1.6, 1.5, 1.3])] + [(s, .8) for s in chain([(27.6, 5.7, -99.4), (30.2, 5.7, -96.4), (30.6, 5.5, -92.4), (29.2, 5.2, -88.6), (26.6, 5.2, -87.0)], [.7, 1.0, 1.15, 1.15, 1.0])] + [(s, .8) for s in chain([(24.6, 5.9, -99.0), (28.0, 5.5, -97.2)], [.6, .9])] + [(ell((25.4, 7.0, -92.2), (4.0, 4.0, 4.0)), -1.2), (ell((22.2, 8.3, -88.4), (2.0, 1.9, 2.2)), .9), (cap((25, 5.7, -92.2), (15, 6.0, -92.2), 2.15, 1.7), -.7)]
def other(L): return [((lambda f: lambda p: f(p * np.array([-1., 1, 1])))(f), k) for f, k in L]
FACE0 = SKULL[:1] + SKULL[1:] + [(s, .8) for q in STAIRS for s in laugh(*q)] + EAR + other(EAR[:-1] + [(cap((25, 5.7, -92.2), (19, 6.0, -92.2), 2.15, 1.7), -.7)]) + [(ell((2.7, 17.9, -84.4), (1.35, 1.5, 3.2)), -.6), (ell((-2.7, 17.9, -84.4), (1.35, 1.5, 3.2)), -.6)]; _bare = melt(FACE0)
def bed():
    """The salt spring, and where it goes. It has been going there every night for nineteen years, and it's worn itself a bed."""
    way = np.array([(15.6, 12.4, -98.0), (17.2, 11.0, -98.6), (19.2, 9.2, -98.4), (20.6, 7.8, -96.8), (21.2, 7.0, -95.0), (22.4, 5.8, -93.6), (23.8, 4.6, -92.8), (25.0, 3.8, -92.4)]); u = np.linspace(0, len(way) - 1, 64); K = np.stack([np.interp(u, range(len(way)), way[:, k]) for k in range(3)], -1)
    grad = lambda K, e=.5: (lambda N: N / np.linalg.norm(N, axis=1, keepdims=True))(np.stack([_bare(K + q) - _bare(K - q) for q in e * np.eye(3)], -1)); soft = lambda K, n: [K.__setitem__(slice(1, -1), (K[:-2] + 2 * K[1:-1] + K[2:]) / 4) for _ in range(n)]
    for i in range(12): K = K - grad(K) * (.7 * _bare(K))[:, None]; soft(K, 6 if i < 9 else 2)
    N = grad(K, .9); soft(N, 14); N /= np.linalg.norm(N, axis=1, keepdims=True); d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]; t = np.linspace(0, d[-1], 56); K, N = (np.stack([np.interp(t, d, Q[:, k]) for k in range(3)], -1) for Q in (K, N)); return K, N
WAY, WAYN = bed(); _face = melt(FACE0 + [(s, -.5) for s in chain([WAY[i] + WAYN[i] * (.62 + .50 * smooth(36, 52, i)) for i in (*range(0, 56, 4), 55)], [1.70, 1.35] + [1.18] * 12 + [1.3])]); FACE = big(_face)
JOWL = big(melt([(s, 5) for s in chain([(0, 5.6, -72.5), (0, 7.6, -63), (0, 7.2, -53), (0, 6.6, -45)], [13.8, 10.0, 7.6, 4.0])] + [(s, 4) for k in (1, -1) for s in chain([(12.5 * k, 7.0, -75), (18.4 * k, 6.4, -80), (21.4 * k, 6.6, -85)], [7.6, 4.8, 2.0])] + [(ell((0, 17.0, -80.6), (6.9, 4.6, 5.4)), -1.6)]))
WHISK = [(2.0, 15.0, -81.9), (5.0, 16.6, -80.5), (8.8, 16.9, -78.2), (13.0, 15.8, -76.2), (17.2, 15.4, -76.0), (20.6, 16.2, -78.2), (21.6, 17.6, -81.4), (19.8, 18.8, -83.2)]
BROW = [(3.4, 17.9, -105.0), (7.0, 19.4, -106.9), (11.6, 19.3, -107.7), (15.4, 17.0, -106.4), (17.2, 14.6, -104.2)]
COILS = [(-110.5, 24.4, 19.6, 3.6, .10), (-115.4, 26.0, 20.8, 4.8, -.14), (-122.0, 24.6, 19.4, 5.4, .16), (-128.4, 20.0, 15.4, 5.6, -.12)]
def coils():
    L = [(ell((0, 0, -121), (23, 18.5, 14)), 0)]
    for z, rx, ry, r, tilt in COILS: L += [(s, 1.0) for s in chain([(rx * math.sin(a), -2 + ry * math.cos(a), z + tilt * rx * math.sin(a)) for a in np.linspace(-2.0, 2.0, 15)], [r] * 15)]
    return melt(L + [(ell((0, 4, -136), (9, 8, 6)), 2)])
LAPEL = [(7.6, 14.2, -25.5), (10.6, 15.4, -36), (14.2, 15.2, -49), (18.6, 13.0, -61), (20, 11, -70)]
# the hand he keeps something in. d: along his fingers; u: across his palm
PALM_C, FD = np.array([22.0, 16.4, -37.6]), np.array([-.84, .06, -.54]); FD /= np.linalg.norm(FD); FU = np.cross([0, 1, 0], FD); FU /= np.linalg.norm(FU); UP = np.cross(FD, FU)
def hand(p, a, b, c): return PALM_C + FD * a + FU * b + UP * c
def FINGER(k): return hand(None, 6.4 - .5 * abs(k - 1.6), (k - 1.5) * 3.75, .6)                # where each finger begins: 0 the little one, up by his chin
FL = [(5.4, 4.6, 1.58), (6.4, 5.4, 1.72), (6.6, 5.6, 1.76), (6.2, 5.2, 1.70)]                      # two bones each, and how thick
TOES = [(11.0, 15.0, 107.6, 2.9), (14.2, 15.0, 108.6, 2.05), (16.7, 14.0, 108.9, 1.85), (18.9, 12.6, 108.8, 1.7), (20.6, 10.9, 108.4, 1.5)]
SHIN = melt([(s, 4) for s in chain([(15, -1.5, 71), (14.8, -4.0, 103)], [9.7, 6.8])] + [(ell((14.4, -4, 107), (5.6, 6, 6)), 4), (ell((15.2, 5.0, 108.2), (6.3, 9.6, 4.0)), 4)] + [(ell((x, y, z), (r, r * 1.25, r * 1.05)), .7) for x, y, z, r in TOES])
BLANKET = melt([(ell((0, -2, 0), (39.6, 20.6, 37.6)), 0), (ell((0, -5, 35), (30, 15.8, 23.8)), 9)] + [(s, 9) for s in chain([(12.5, -5, 40), (15.2, -1.0, 78)], [13.8, 10.9])] + [(s, 13) for s in chain([(-12.5, -5, 40), (-15.2, -1.0, 78)], [13.8, 10.9])])

def fold(P, k=.42): return np.sin(P[:, 0] * k + 2.2 * np.sin(P[:, 2] * .09) + P[:, 1] * .3) * .5 + .5
def robe(P, N):
    c = mix(ROBE, ROBE2, (.55 * fold(P))[:, None]); n = noise3(P, .08, 3); t = smooth(.38, .72, N[:, 1] + .22 * n)[:, None]; c = mix(c, mix(GRASS2, GRASS, smooth(-.5, .6, noise3(P, .16, 5))[:, None]), t)                    # what has blown on to him and grown there
    c = mix(c, GRASS3, (.55 * smooth(-22, -34, P[:, 2]) * smooth(17, 9, np.abs(P[:, 0])) * smooth(-.6, .5, noise3(P, .3, 8)))[:, None]); return mix(c, C('#4a5a55'), (.5 * smooth(1.6, -.6, P[:, 1]))[:, None])
def sleeve(P, N): c = mix(ROBE, ROBE2, (.6 * fold(P, .7))[:, None]); return mix(c, C('#465768'), (.5 * smooth(1.6, -.6, P[:, 1]))[:, None])
def flesh(P, N):
    P = np.stack([np.abs(P[:, 0]) / KH, P[:, 1] / KH, ZH + (P[:, 2] - ZH) / KH], -1); c = np.repeat(SKIN[None], len(P), 0); q = lambda a, r: np.exp(-(((P - np.array(a)) / np.array(r)) ** 2).sum(-1))[:, None]
    c = mix(c, ROSY, .80 * q((12.8, 15, -87), (6, 9, 6))); c = mix(c, ROSY, .62 * q((0, 25, -89), (5.5, 5, 5))); c = mix(c, SKIN2, .30 * smooth(-.2, .7, noise3(P, .11, 2))[:, None]); c = mix(c, ROSY, .42 * smooth(23.5, 27, P[:, 0])[:, None])
    c = mix(c, SKIN2 * .45, .95 * np.clip(q((2.7, 17.8, -85.9), (1.6, 1.7, 2.2)), 0, 1)); c = mix(c, SKIN2 * .30, .97 * np.clip(q((20.0, 5.8, -92.2), (3.4, 2.2, 2.2)) * 1.6, 0, 1)); c = mix(c, SKIN2 * .8, .55 * q((25.4, 3.6, -92.2), (4, 1.4, 4)))
    return mix(c, C('#7d6a55'), (.55 * smooth(1.8, -.4, P[:, 1]))[:, None])
def hairs(P, N): w = np.sin(P[:, 0] * 1.5 + 1.8 * np.sin(P[:, 2] * .22 + P[:, 0] * .1)) * .5 + .5; c = mix(BEARD, BEARD2, (.75 * w ** 2)[:, None]); return mix(c, C('#8f9094'), (.5 * smooth(2.5, -.4, P[:, 1]))[:, None])
def wound(P, N):
    d = np.stack([np.abs(((P[:, 2] - ZH) / KH + ZH) - z - t * P[:, 0] / KH) for z, _, _, _, t in COILS], -1).min(-1); c = mix(ROBE * 1.08, ROBE2, (.75 * smooth(1.2, 4.4, d))[:, None]); c = mix(c, WHITE, (.35 * smooth(.9, .2, d))[:, None]); return mix(c, C('#465768'), (.5 * smooth(1.6, -.6, P[:, 1]))[:, None])
def cloth_(P, N): return mix(ROBE * 1.06, ROBE2, (.6 * (np.sin(P[:, 2] * .8 + P[:, 0] * .5) * .5 + .5))[:, None])
def ankle(P, N):
    c = np.repeat(SKIN[None], len(P), 0); c = mix(c, ROSY, (.45 * smooth(9, 15, P[:, 1]))[:, None]); c = np.where((P[:, 2] < 97)[:, None], sleeve(P, N), c); c = np.where(((P[:, 2] >= 95.4) & (P[:, 2] < 97))[:, None], HEM[None], c); return mix(c, C('#7d6a55'), (.55 * smooth(1.8, -.4, P[:, 1]))[:, None])

def lid(g, up, k):
    """Half of a very large eyelid, shut. It turns round the middle of the eye. k: 1 his left, -1 his right"""
    r, A = RE + (.24 if up else .16), 1.38; e = lambda a: .36 - .26 * (a / .98) ** 2 if abs(a) < 1.0 else .36 - .26 * (1 / .98) ** 2 - .30 * (abs(a) - 1.0); n, m = 26, 9
    def f(u, v): a = (-A + 2 * A * u) * (-1 if up else 1); q = e(a); b = -1.25 + (q + 1.25) * v if up else 1.15 + (q - .02 - 1.15) * v; return B(H(np.array(EYE) * [k, 1, 1] + [r * math.sin(a), r * math.cos(a) * math.cos(b), r * math.cos(a) * math.sin(b)]))
    g.grid(f, n, m, lambda u, v: mix(SKIN, ROSY, .30 + .25 * v) * (1 - .10 * float(smooth(.8, 1, v))), both=True, var=0, blotch=.02)
    if not up: return
    E = [(-.98 + 1.96 * u) for u in np.linspace(0, 1, 15)]; g.tube([B(H(np.array(EYE) * [k, 1, 1] + [(r + .05) * math.sin(a), (r + .05) * math.cos(a) * math.cos(e(a)), (r + .05) * math.cos(a) * math.sin(e(a))])) for a in E], [.10 + .26 * math.cos(a * 1.35) for a in E], LASH, 6, var=0)
    for i, a in enumerate(np.linspace(-.78, .78, 7)):                      # from close by, a row of cypresses
        q = e(a); o = np.array([math.sin(a), math.cos(a) * math.cos(q), math.cos(a) * math.sin(q)]); c = np.array(EYE) * [k, 1, 1] + r * o; d = o * .55 + np.array([math.sin(a) * .9, .10, .95]); d /= np.linalg.norm(d); L = 2.5 + 1.0 * abs(a) * (1.4 if a * k > 0 else .8)
        P = [c + d * L * t + np.array([0, .9, .0]) * t * t for t in np.linspace(0, 1, 7)]; g.tube([B(H(p)) for p in P], [.30, .40, .42, .38, .28, .16, .03], mix(LASH, DEEP, .30), 6, var=0)

def tears(g):
    K, N = WAY - WAYN * (.16 - .20 * smooth(38, 54, np.arange(56)))[:, None], WAYN; T = np.gradient(K, axis=0); S = np.cross(T, N); S /= np.linalg.norm(S, axis=1, keepdims=True) + 1e-9; V = []; n = len(K)
    for i in range(n): w = .86 + .10 * math.sin(i * .9) + .42 * max(0, 1 - i / 5) + .55 * max(0, (i - n + 8) / 8) ** 2; V += [H(K[i] + S[i] * w * q + N[i] * .05 * abs(q)) for q in (-1, -.5, 0, .5, 1)]
    def pool(o, up, r, s, squash=1.):                                        # one in the corner of his eye, and one where it all ends up
        a = np.cross(up, [0, 0, 1.]); a /= np.linalg.norm(a); b = np.cross(up, a); P = [H(o)] + [H(o + (a * math.cos(t) * squash + b * math.sin(t)) * r * q * (1 + .10 * math.sin(3 * t + s * 9) + .06 * math.sin(5 * t))) for q in (.5, 1.) for t in np.linspace(0, TAU, 24, endpoint=False)]
        g.add(B(P), [(0, 1 + i, 1 + (i + 1) % 24) for i in range(24)] + [(1 + i, 25 + i, 25 + (i + 1) % 24, 1 + (i + 1) % 24) for i in range(24)], C('#a8dbe6'), sway=[s] * 49, glow=[0] + [.5] * 24 + [1] * 24, var=0, blotch=0)
    pool(K[0] - T[0] / np.linalg.norm(T[0]) * .5 + N[0] * .10, N[0], 1.35, .94); pool(np.array([25.35, 3.24, -92.15]), np.array([0, 1., 0]), 2.4, .97)
    F = [(5 * i + j, 5 * i + j + 1, 5 * i + j + 6, 5 * i + j + 5) for i in range(n - 1) for j in range(4)]; g.add(B(V), F, C('#a8dbe6'), sway=[k // 5 / n * .9 for k in range(5 * n)], glow=[abs(k % 5 - 2) / 2 for k in range(5 * n)], var=0, blotch=0); return [[round(float(q), 2) for q in H(p)] for p in (K - N * .25)[::2]]

def quilt(g):
    """What they've tucked him in with: sixty small fields, and a hedge along every seam."""
    PAL = [C('#d9b456'), C('#8ea84e'), C('#5f8650'), C('#a58fbd'), C('#b0794c'), C('#ddd2a0'), C('#c9973f')]; Z = np.linspace(33, 78, 8); na = 11
    def at(a, z, lift=0.):                                                   # a: how far round him, from his left side over the top to his right
        o = np.array([0, -7., z]); d = np.array([math.sin(a), math.cos(a), 0]); t = 60.
        for _ in range(50):
            t -= max(.01, .75 * float(BLANKET((o + d * t)[None])[0]))
            if t < 9.6: t = 9.6; break                                        # between his knees it hangs, like a hammock
        return o + d * (t + lift)
    A = np.linspace(-1.42, 1.42, na + 1); last = {}
    for j in range(len(Z) - 1):
        for i in range(na):
            c = pick([q for q in range(len(PAL)) if q not in (last.get((i - 1, j)), last.get((i, j - 1)))]); last[i, j] = c; col = PAL[c]; along = (i + j) % 2; n = 5; m = 8
            for k in range(m):
                u0, u1 = k / m, (k + 1) / m; f = (lambda u, v: at(A[i] + (A[i + 1] - A[i]) * (u0 + (u1 - u0) * u), Z[j] + (Z[j + 1] - Z[j]) * v, .10 + .25 * (k % 2))) if along else (lambda u, v: at(A[i] + (A[i + 1] - A[i]) * v, Z[j] + (Z[j + 1] - Z[j]) * (u0 + (u1 - u0) * (1 - u)), .10 + .25 * (k % 2)))
                g.grid(lambda u, v: B(f(u, v)), 1, n - 2, col * (1.05 if k % 2 else .90), var=.02, blotch=.05)
    hedge = mix(OLIVE, DEEP, .45)
    for z in Z[1:-1]: g.tube([B(at(a, z, .25)) for a in np.linspace(A[0], A[-1], 45)], [.42 + .12 * math.sin(k * 2.3) for k in range(45)], hedge, 5, var=.03)
    for a in A[1:-1]: g.tube([B(at(a, z, .25)) for z in np.linspace(Z[0], Z[-1], 30)], [.42 + .12 * math.sin(k * 1.9 + a) for k in range(30)], hedge, 5, var=.03)
    for z, r, c in ((32.2, 1.7, C('#efe6d2')), (30.0, 1.5, C('#e2d6bc')), (78.4, .9, HEM)): g.tube([B(at(a, z, .1)) for a in np.linspace(-1.5, 1.5, 49)], [r * (1 + .10 * math.sin(k * 1.7)) for k in range(49)], c, 8, var=.01)
    for _ in range(26):                                                      # a tree wherever two hedges meet and nobody has minded
        a, z = A[int(R(1, na))], Z[int(R(1, len(Z) - 1))]; p = at(a, z); g.tube([B(p), B(p + [0, 1.6, 0])], .22, WOOD, 5); g.blob(B(p + [0, 2.6, 0]), R(1.1, 1.8), mix(C('#6f8f4a'), DEEP, R(0, .5)), 2, .16, sd=int(R(0, 99)), top=C('#a9b45c'))

def fingers(M):
    """Shut, they're a hill with four ridges and light in the cracks. Straight here; the game bends them."""
    obs = []
    for k in range(4):
        a, b, r = FL[k]; o = FINGER(k); g = Geo(f'fa{k}'); put(g, melt([(s, 1) for s in chain([o, o + FD * a], [r * 1.02, r])]), o - 12, o + 12, .8, flesh2, -99); obs.append(g); M[f'fa{k}'] = [round(float(q), 3) for q in o]
        o2 = o + FD * a; g = Geo(f'fb{k}'); put(g, melt([(s, 1) for s in chain([o2, o2 + FD * b], [r, r * .84])] + [(ell(o2 + FD * (b + .2) - UP * r * .55, (1.2, .8, 1.2)), .3)]), o2 - 12, o2 + 12, .8, flesh2, -99); obs.append(g); M[f'fb{k}'] = [round(float(q), 3) for q in o2]
    o = hand(None, -2.0, 6.0, 1.0); d = FD * .45 + FU * .8 + UP * .35; d /= np.linalg.norm(d); g = Geo('ta'); put(g, melt([(s, 1) for s in chain([o, o + d * 5.2], [2.7, 2.2])]), o - 12, o + 12, .8, flesh2, -99); obs.append(g); M['ta'] = [round(float(q), 3) for q in o]
    o2 = o + d * 5.2; d2 = FD * .50 + FU * .85 + UP * .15; d2 /= np.linalg.norm(d2); g = Geo('tb'); put(g, melt([(s, 1) for s in chain([o2, o2 + d2 * 4.4], [2.2, 1.8])]), o2 - 12, o2 + 12, .8, flesh2, -99); obs.append(g); M['tb'] = [round(float(q), 3) for q in o2]
    M['fdir'], M['faxis'], M['palm'] = [[round(float(q), 4) for q in v] for v in (FD, FU, hand(None, 1.5, .5, 4.4))]; return obs
def held(n):
    """There's a lamp in there. How warm his fingers are is worked out with the hand shut, so ask where the lamp is from where each bone has got to."""
    if n != 'palm' and n[:2] not in ('fa', 'fb', 'ta', 'tb'): return None
    def turn(q, o, a, ax): v = q - o; return o + v * math.cos(a) + np.cross(ax, v) * math.sin(a) + ax * (ax @ v) * (1 - math.cos(a))
    q = hand(None, 1.5, .5, 4.6)
    if n[0] == 'f': k = int(n[2]); o = FINGER(k); q = turn(q, o, SHUT[0], FU); q = turn(q, o + FD * FL[k][0], SHUT[1], FU) if n[1] == 'b' else q
    if n[0] == 't': o = hand(None, -2.0, 6.0, 1.0); q = turn(q, o, -SHUT[2], FD); q = turn(q, o + THUMB * 5.2, -SHUT[3], FD) if n[1] == 'b' else q
    return [[*B(q), 3.0]]
SHUT = (1.25, 1.50, 1.05, 1.25); THUMB = FD * .45 + FU * .8 + UP * .35; THUMB /= np.linalg.norm(THUMB)      # how far each joint bends (and see tick in giant.js)
def flesh2(P, N): c = np.repeat(SKIN[None], len(P), 0); c = mix(c, SKIN2, .30 * smooth(-.2, .7, noise3(P, .11, 2))[:, None]); d = ((P - PALM_C) @ UP)[:, None]; return mix(c, PALM, .5 * smooth(-.5, 2, d))

def him():
    M = {}; body, head, beard, turban, quilt_, coat, palm = (Geo(n) for n in ('body', 'head', 'beard', 'turban', 'quilt', 'coat', 'palm'))
    put(body, TRUNK, (-48, -6, -90), (48, 22, 86), 1.7, robe); [put(coat, SLEEVE[s], (min(s * 18, s * 58), -8, -76), (max(s * 18, s * 58), 26, 24), 1.4, sleeve) for s in (1, -1)]
    for s in (1, -1): put(coat, melt([(c, 2) for c in chain([np.array(p) * [s, 1, 1] for p in LAPEL], [2.0, 2.5, 2.7, 2.8, 2.4])]), (min(s * 2, s * 26), 6, -76), (max(s * 2, s * 26), 21, -20), .95, cloth_, 0)
    put(head, FACE, (-46, -5, -134), (46, 32, -62), .74, flesh, below=-2.5); put(beard, JOWL, (-30, -4, -100), (30, 26, -36), .80, hairs, below=-1.5); put(turban, big(coils()), (-38, -5, -154), (38, 32, -108), 1.25, wound, below=-2.5); quilt(quilt_)
    put(palm, melt([(ell(PALM_C, (7.6, 3.6, 7.6)), 0), (ell(hand(None, 1.2, .3, 4.6), (4.2, 1.9, 4.2)), -1.4), (cap(PALM_C - FD * 10, PALM_C - FD * 3, 5.4, 4.6), 3), (cap(hand(None, -4, 5, .5), hand(None, 0, 7, 1), 3.2, 2.6), 2)]), PALM_C - 20, PALM_C + 20, .9, flesh2, -99); cuff = [hand(None, -11 + .3 * math.sin(3 * t), 8.4 * math.cos(t), 7.6 * math.sin(t) - .6) for t in np.linspace(0, TAU, 25)]; coat.tube([B(p) for p in cuff], 1.15, HEM, 8, cap=False)
    r = PALM_C * 0 + np.array([-41., -4.6, 12]); put(palm, melt([(ell((-40, -4.2, 22), (6.4, 5.4, 7)), 0)] + [(s, 1) for k in range(4) for s in chain([(-44.4 + k * 3.3, -3.2, 26), (-45.6 + k * 3.7, -2.6 - .5 * abs(k - 1.5), 36.5 - abs(k - 1.4) * 1.3)], [1.9, 1.6])] + [(cap((-35.5, -3, 18), (-31.6, -2.4, 26), 2.2, 1.7), 1.5)]), (-54, -8, 10), (-26, 4, 42), .9, flesh2, -1.2)
    obs = [body, coat, head, beard, turban, quilt_, palm] + fingers(M)
    for s, n in ((1, 'L'), (-1, 'R')):
        g = Geo('shin' + n); put(g, SHIN if s > 0 else (lambda p: SHIN(p * np.array([-1., 1, 1]))), (min(s * 2, s * 28), -14, 60), (max(s * 2, s * 28), 21, 116), .95, ankle, -99); obs.append(g); M['shin' + n] = [15 * s, -1.5, 71]
        for u in (1, 0): g = Geo(('lidU' if u else 'lidD') + n); lid(g, u, s); obs.append(g)
        M['eye' + n] = [round(float(q), 3) for q in H(np.array(EYE) * [s, 1, 1])]; q = np.array(BROW) * [s, 1, 1]; g = Geo('brow' + n); put(g, big(melt([(c, 1) for c in chain(q, [1.1, 1.9, 2.0, 1.5, .5])])), H((min(s * 1, s * 20), 10, -112)), H((max(s * 1, s * 20), 24, -98)), .6, hairs, -9); obs.append(g); M['brow' + n] = [round(float(v), 3) for v in H(q[2])]
        for k in range(46): t = R(0, 1); i = min(3, int(t * 4)); c = q[i] + (q[i + 1] - q[i]) * (t * 4 - i); a = R(-1, 1); p = H(c + [0, 1.2, a * 1.1]); d = np.array([s * R(.2, .9), R(.6, 1.2), -.5 + a * .4]); d /= np.linalg.norm(d); L = R(1.4, 2.6) * (1 - .4 * t); w = np.cross(d, [0, 0, 1.]); w /= np.linalg.norm(w); g.add(B([p - w * .28, p + w * .28, p + d * L * .6 + w * .16, p + d * L, p + d * L * .6 - w * .16]), [(0, 1, 2, 3, 4)], mix(BEARD, BEARD2, R(0, .6)), var=.02)
        q = np.array(WHISK) * [s, 1, 1]; g = Geo('whisk' + n); put(g, big(melt([(c, 1) for c in chain(q, [1.5, 2.35, 2.45, 1.95, 1.5, 1.15, .85, .6])])), H((min(-s * 3, s * 25), 8, -88)), H((max(-s * 3, s * 25), 24, -70)), .56, hairs, -9); obs.append(g); M['whisk' + n] = [round(float(v), 3) for v in H(q[0])]
    put(head, big(melt([(s, 1.2) for s in chain([(-5.0, 15.0, -76.6), (-2.6, 16.5, -76.9), (0, 16.6, -76.9), (2.6, 16.5, -76.9), (5.0, 15.0, -76.6)], [.9, 1.45, 1.35, 1.45, .9])])), H((-7.5, 11, -79.5)), H((7.5, 20, -74)), .5, lambda P, N: np.repeat(mix(SKIN, ROSY, .7)[None], len(P), 0), -9)      # shut, you can walk over them
    lip = Geo('lip'); put(lip, big(melt([(s, 1.2) for s in chain([(-5.0, 14.6, -75.6), (-2.6, 16.2, -74.3), (0, 16.7, -73.9), (2.6, 16.2, -74.3), (5.0, 14.6, -75.6)], [1.0, 1.55, 1.75, 1.55, 1.0])])), H((-7.5, 11, -78.5)), H((7.5, 20, -70)), .5, lambda P, N: np.repeat(mix(SKIN, ROSY, .7)[None], len(P), 0), -9); mouth = Geo('mouth'); put(mouth, big(melt([(ell((0, 14.2, -76.6), (6.4, 1.2, 2.6)), 0)])), H((-8, 10, -81)), H((8, 18, -72)), .8, lambda P, N: np.repeat(C('#4a2230')[None], len(P), 0), -9); obs += [lip, mouth]; st = Geo('stream'); M['stream'] = tears(st); obs.append(st); M['lip'] = [round(float(v), 3) for v in H((0, 14, -76))]
    M['nose'] = [round(float(v), 3) for v in H((0, 18, -84.5))]; M['spring'] = M['stream'][0]; M['ear'] = [round(float(v), 3) for v in H((25.4, 3.2, -92.2))]; M['canal'] = [round(float(v), 3) for v in H((21.4, 5.8, -92.2))]
    return obs, M

def bulk(nx=96, nz=208, x0=-66., z0=-158., cell=1.32):
    """How far it is to him from anywhere in the sea near by, for the foam"""
    X, Z = np.meshgrid(x0 + cell * (np.arange(nx) + .5), z0 + cell * (np.arange(nz) + .5)); P = np.stack([X, np.full_like(X, .1), Z], -1).reshape(-1, 3); hand_ = melt([(ell((-40, -4.2, 22), (6.4, 5.4, 7)), 0), (cap((-41, -3, 26), (-40, -3, 37), 6, 5), 2)])
    d = np.min([f(P) for f in (TRUNK, SLEEVE[1], SLEEVE[-1], FACE, big(coils()), JOWL, BLANKET, SHIN, lambda p: SHIN(p * np.array([-1., 1, 1])), hand_)], 0); import base64; return dict(x0=x0, z0=z0, cell=cell, nx=nx, nz=nz, d=base64.b64encode(np.clip(d * 8 + 40, 0, 255).astype(np.uint8).tobytes()).decode())

if __name__ == '__main__':
    import hush
    reset(); seed(41); t0 = __import__('time').time(); G_, M = him(); print({g.name: sum(len(f) - 2 for f in g.F) for g in G_}, round(__import__('time').time() - t0, 1), 's'); obs = {g.name: to_object(g, held(g.name)) for g in G_}; p = shots()
    g, T = hush.city(); L = hush.loud(); Q = hush.loose(); city = {q.name: to_object(q) for q in [g] + L + Q}; g.pts.update({f'i{k}': t for k, t in enumerate(T)}); g.pts['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in g.lamps]
    def pose(wool=True):
        from mathutils import Euler
        for k, (x, y, z, a) in enumerate(T):
            for n in 'iw': o = city[f'{n}{k}']; o.location = (x, -z, y); o.rotation_euler = Euler((0, 0, a)); o.hide_render = n == ('i' if wool else 'w')
        city['gate'].location = (0, 28.6, 14.4); x, y, _ = hush.at(217.5, 13.3); city['lid'].location = (x, y, hush.SQ + .8); [setattr(city[q.name], 'hide_render', True) for q in Q[2:]]
    if '-look' in sys.argv:
        pose(); w = [a for a in sys.argv if a[0] != '-'][1:]
        V = dict(side=((230, 40, -30), (0, 9, -20), 40, (1600, 560)), dusk=((330, 12, 60), (0, 10, -10), 52, (1600, 460)), face=((60, 66, -50), (0, 10, -100), 36, (1000, 800)), top=((0, 270, 40), (0, 0, -14), 38, (700, 1000)), ear=((62, 30, -104), (27, 6, -96), 40, (900, 700)), walk=((0, 15.8, -31), (3, 19, -80), 24, (900, 640)), feet=((40, 34, 170), (0, 8, 60), 40, (900, 640)), quarter=((120, 80, 90), (0, 8, -10), 40, (1200, 700)))
        for n, (e, t, l, r) in V.items():
            if not w or n in w: look(p + f'g_{n}.jpg', B(e), B(t), l, r, sun=(60, 0, 60))
        sys.exit()
    if '-fast' not in sys.argv: pose(); [setattr(o, 'hide_render', False) for o in [*obs.values(), *city.values()]]; [setattr(city[q.name], 'location', (300, 60 + 6 * i, 0)) for i, q in enumerate(L + Q[2:]) if q.name[0] != 'w']; loose = [o for n, o in obs.items() if n[:2] in ('fa', 'fb', 'ta', 'tb')]; [setattr(o, 'location', (0, 60 * i, 300)) for i, o in enumerate(loose)]; bake_ao(list(obs.values()), dist=6., samples=16, strength=.8); [setattr(o, 'location', (0, 0, 0)) for o in loose]; bake_ao(list(city.values()), dist=2.4, samples=16)
    for o in city.values(): o.location = (0, 0, 0); o.rotation_euler = (0, 0, 0)
    him_ = Geo('giant')
    for q in G_:
        if q.name[:2] in ('fa', 'fb', 'ta', 'tb', 'mo', 'st') or q.name[:3] == 'lid': continue
        V = np.concatenate(q.V); him_.cV.append(V); him_.cF += [tuple(i + him_.cn for i in f) for f in q.F]; him_.cn += len(V)
    for s in (1, -1): V, F = ico(3); him_.solid(B(H(np.array(EYE) * [s, 1, 1] + V * (RE + .2))), F)                              # shut, his eyes are two hills
    V, F = ico(2); fist = Geo('fist'); fist.solid(B(hand(None, 0, 0, 0) + [0, 1.2, 0] + V * [8.4, 6.0, 8.4]), F); M['bulk'] = bulk()
    export('giant', list(obs.values()) + [collider(him_), collider(fist)], M); export('hush', list(city.values()) + [collider(g)], g.pts); print('  done', round(__import__('time').time() - t0, 1), 's', {k: v for k, v in M.items() if k not in ('bulk', 'stream')})
