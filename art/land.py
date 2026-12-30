"""The ground everything stands on: beach, streets of earth, palm gardens, and the sand.

One big sheet, a height for every metre, 768 m wide and 576 deep. The game draws it, walks on it and works the surf out from it;
the Blender scripts ask it how high to put a palm. Coordinates here are the game's: x east, z towards the sea.

    python3 land.py          writes game/assets/land.json
    python3 land.py -look    and a picture of it, lit from the west, to look at
"""
import base64, gzip, json, math, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, '..', 'game', 'assets', 'land.json')
X0, Z0, NX, NZ = -384, -384, 769, 577                                      # where the sheet starts, and how many points across and down
x = np.arange(X0, X0 + NX, dtype=float); z = np.arange(Z0, Z0 + NZ, dtype=float); X, Z = np.meshgrid(x, z)        # [row z, column x]

def sm(a, b, v): t = np.clip((np.asarray(v, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a + (b - a) * t
_tab = {}
def noise(px, pz, f, s=0):
    """Smooth noise, about -1..1."""
    if s not in _tab: r = np.random.default_rng(1975 + s); _tab[s] = (r.permutation(4096), r.uniform(0, 2 * math.pi, 4096))
    T, A = _tab[s]; px, pz = np.asarray(px, float) * f + 311.3 + s * 7.7, np.asarray(pz, float) * f + 207.9 - s * 3.1; i, j = np.floor(px).astype(np.int64), np.floor(pz).astype(np.int64); u, v = px - i, pz - j; e = lambda t: t * t * t * (t * (t * 6 - 15) + 10)
    def g(a, b, du, dv): w = A[T[(T[(i + a) & 4095] + j + b) & 4095]]; return np.cos(w) * du + np.sin(w) * dv
    U, V = e(u), e(v); return ((g(0, 0, u, v) * (1 - U) + g(1, 0, u - 1, v) * U) * (1 - V) + (g(0, 1, u, v - 1) * (1 - U) + g(1, 1, u - 1, v - 1) * U) * V) * 1.55
def curve(P):
    """A smooth line through (at, value) pairs."""
    P = np.array(P, float); a, b = P[:, 0], P[:, 1]; d = np.gradient(b, a)
    def f(q):
        q = np.clip(q, a[0], a[-1]); i = np.clip(np.searchsorted(a, q, 'right') - 1, 0, len(a) - 2); h = a[i + 1] - a[i]; t = (q - a[i]) / h; return (2 * t**3 - 3 * t**2 + 1) * b[i] + (t**3 - 2 * t**2 + t) * h * d[i] + (-2 * t**3 + 3 * t**2) * b[i + 1] + (t**3 - t**2) * h * d[i + 1]
    return f
def way(P, px=X, pz=Z):
    """How far from a path, and how far along it (0..1)."""
    P = np.array(P, float); best = np.full(px.shape, 1e9); at = np.zeros(px.shape); L = np.hypot(*np.diff(P, axis=0).T); done = 0; T = L.sum()
    for (ax, az), (bx, bz), l in zip(P, P[1:], L):
        t = np.clip(((px - ax) * (bx - ax) + (pz - az) * (bz - az)) / l**2, 0, 1); d = np.hypot(px - ax - t * (bx - ax), pz - az - t * (bz - az)); k = d < best; best = np.where(k, d, best); at = np.where(k, (done + t * l) / T, at); done += l
    return best, at
def box(x0, x1, z0, z1): return np.maximum(np.maximum(x0 - X, X - x1), np.maximum(z0 - Z, Z - z1))                 # below 0 inside
def rbox(x0, x1, z0, z1): a, b = np.maximum(np.maximum(x0 - X, X - x1), 0), np.maximum(np.maximum(z0 - Z, Z - z1), 0); return np.hypot(a, b) + np.minimum(box(x0, x1, z0, z1), 0)

# ---------------------------------------------------------------- where the sea stops
SHORE = curve([(-384, 46), (-330, 36), (-286, 12), (-246, -4), (-206, 12), (-172, 17), (-138, 0), (-106, -13), (-80, -14), (-58, -9.5), (-44, -7.2), (-34, -6), (36, -3), (45, -8), (60, -13.5), (80, -14), (98, -7), (118, 4), (140, 16), (166, 21), (204, 12), (244, -2), (292, 10), (340, 32), (384, 44)])
# ---------------------------------------------------------------- places
GREAT = (-134., -98.)                                                       # the top of the great dune
SOUK = (26., 108.)                                                          # where there's a market, when the sea goes out
PAN = (30., -216.); CAMP = (-106., -204.); SHIP = (-206., -58.); WELL = (-62., -37.)
WAYS = {                                                                    # paths people have worn, and how wide
    'street': ([(-22, -31.5), (-38, -32.5), (-52, -34.5), (-62, -37)], 5.2), 'beach': ([(-34, -22.5), (-39, -21), (-43.5, -15.5)], 2.6), 'slope': ([(-35.4, -11), (-36.4, -17), (-37.5, -23), (-37, -30)], 2.0),
    'lane w': ([(-31.7, -34), (-31.7, -47), (-32.6, -58), (-30.6, -70), (-27.4, -81), (-23.6, -90), (-14.6, -96.4)], 2.5), 'lane e': ([(35, -22.5), (37.4, -29), (36.2, -45), (34.8, -62), (33.6, -80), (33.2, -91), (28.8, -96.4)], 2.4),
    'east end': ([(35, -10), (38, -14), (38.4, -22), (37.4, -29)], 2.2), 'to the camp': ([(-62, -37), (-70, -62), (-72, -96), (-80, -132), (-94, -170), (-106, -204)], 1.7), 'to the dune': ([(-62, -37), (-76, -29), (-92, -26)], 1.8),
    'behind': ([(-14.6, -96.4), (-26, -99), (-46, -108), (-74, -116)], 1.9), 'to the pan': ([(28.8, -96.4), (39, -101), (50, -120), (50, -150), (40, -182), (32, -206)], 1.7),
    'garden 1': ([(37.4, -29), (50, -31), (66, -33), (84, -31), (103, -35)], 1.5), 'garden 2': ([(66, -33), (67, -44), (72, -52), (70, -70)], 1.4), 'garden 3': ([(36.2, -45), (48, -49), (60, -47), (67, -44)], 1.3), 'garden 4': ([(50, -31), (52, -20), (55, -14)], 1.4),
}
GARDEN = (41, 108, -76, -21)
SPRING = (81., -49.)

def build():
    s = SHORE(X); d = s - Z; W = {k: way(p) for k, (p, w) in WAYS.items()}; path = np.min([np.maximum(0, W[k][0] - w) for k, (_, w) in WAYS.items()], 0)                            # d: how far inland. path: how far off the paths
    # ---- the town: a hill the streets climb. Everything the town has paved is kept just underneath the paving
    hill = curve([(-384, 4.6), (-215, 4.8), (-190, 5.6), (-165, 9.4), (-148, 12.0), (-106, 12.5), (-88, 12.4), (-41, 5.25), (-30, 5.1), (-22.5, 4.0), (-13.5, 1.26), (-5, 1.1), (10, .8), (128, .8)])(Z)
    plain = 5.0 + 1.1 * noise(X, Z, 1 / 95, 3) + .5 * noise(X, Z, 1 / 38, 4)
    ex = np.hypot(np.maximum(0, np.maximum(-44 - X, X - 39)), np.maximum(0, -136 - Z)) + 9 * noise(X, Z, 1 / 34, 9); town = 1 - sm(0, 46, ex)
    h = mix(plain, hill, town)
    g = rbox(*GARDEN[:2], *GARDEN[2:]); g = g + 6 * noise(X, Z, 1 / 19, 7); gk = 1 - sm(-3, 15, g); h = mix(h, 3.3 + .35 * noise(X, Z, 1 / 17, 6) + .022 * np.maximum(0, -Z - 21), gk * sm(36, 46, X))                       # the gardens lie low, where the water is
    # ---- sand: long backs and steep fronts. Two sets that run into each other, so that no line goes on for ever
    def march(ang, lam, seed, warp, lee=.23):
        c, q = math.cos(ang), math.sin(ang); u = (X * c + Z * q) / lam; v = (-X * q + Z * c) / lam; u = u + warp * noise(u * lam, v * lam, 1 / (lam * 1.45), seed) + warp * .42 * noise(X, Z, 1 / (lam * .62), seed + 1); p = u - np.floor(u); up = p / (1 - lee); w = np.where(p < 1 - lee, np.sin(np.clip(up, 0, 1) * math.pi / 2) ** 1.55, 1 - (p - (1 - lee)) / lee)
        return np.clip(w, 0, 1), p >= 1 - lee
    big = np.clip(.62 + .75 * noise(X, Z, 1 / 120, 12), .18, 1.15); a, la = march(.16, 52, 21, .55); b, lb = march(-.55, 74, 31, .5); D1, D2 = a * 6.6 * big, b * 8.8 * np.clip(.35 + .9 * noise(X, Z, 1 / 150, 14), 0, 1.1); dune = np.maximum(D1, D2) + .22 * np.minimum(D1, D2)
    wild = sm(0, 34, -rbox(-52, 44, -158, 40) * -1 + 0) * sm(7, 30, path) * sm(13, 44, d); wild *= sm(-2, 30, g)                                                                     # not in the streets, not on the beach, not in anybody's garden
    small = sm(2, 16, rbox(-47, 40, -152, 40)) * sm(1.5, 8, path) * sm(9, 24, d) * sm(0, 14, g); c_, _ = march(.05, 21, 41, .5, .26); dune = dune * wild + c_ * 1.25 * small * (1 - .7 * wild)               # and by the houses only knee high
    for (px, pz), r0, r1 in ((PAN, 34, 66), (CAMP, 11, 34), (SHIP, 13, 40), (WELL, 7, 20)): dune *= sm(r0, r1, np.hypot(X - px, Z - pz))
    # ---- the great dune: a crescent with its back to the wind and its steep side to the town
    gx, gz = GREAT; v = (Z - gz) / 76; crest = gx + 46 * np.abs(v) ** 1.9 + 3.0 * noise(Z, Z * 0, 1 / 23, 5) + 1.2 * noise(Z, Z * 0, 1 / 9, 6); top = 25 * np.cos(np.clip(np.abs(v), 0, 1) * math.pi / 2) ** 1.12 * (1 + .05 * noise(Z, Z * 0, 1 / 27, 8)); u = X - crest
    back = np.clip(1 + u / (96 * (1 - .45 * np.clip(np.abs(v), 0, 1)) + 6), 0, 1); up_ = top * np.sin(back * math.pi / 2) ** 1.7; face = top - np.maximum(0, u) * .66; great = np.where(u < 0, up_, np.maximum(0, face)); foot = np.maximum(0, u - top / .66); lie = np.clip(great / 2.5, 0, 1); far = sm(.86, 1.12, np.abs(v))
    h = h + np.maximum(dune * (1 - .92 * lie) * np.maximum(far, sm(3, 34, foot + 40 * (u < 0) * (1 - back))), great + .25 * dune * (great > 0) * (u < -8) * (1 - lie * .8))
    # ---- flat places
    r = np.hypot(X - PAN[0], (Z - PAN[1]) * 1.12); h = mix(4.7 + .03 * noise(X, Z, 1 / 6, 2), h, sm(31, 54, r + 5 * noise(X, Z, 1 / 25, 19))); r = np.hypot(X - CAMP[0], Z - CAMP[1]); h = mix(5.2, h, sm(8, 26, r)); r = np.hypot(X - SHIP[0], Z - SHIP[1]); h = mix(5.0, h, sm(9, 34, r)); h = h + .46 * np.exp(-((X - SHIP[0] - 2.5) ** 2 + (Z - SHIP[1] + 1.0) ** 2) / 5.4)              # and what has blown in over the low side of her
    # ---- the beach, and the bottom of the sea
    ramp = np.where(d < 0, np.maximum(-7, .085 * d - .004 * d * d * (d > -28) - 3.1 * (d <= -28)), .085 * np.minimum(d, 14) + .14 * np.maximum(0, d - 14) + .016 * np.maximum(0, d - 14) ** 2); land = np.minimum(h, ramp + .05 * noise(X, Z, 1 / 7, 15)); k = 1 - sm(0, 26, d); h = np.where(d < 0, ramp, mix(h, land, np.maximum(k, (h > land) * 1.)))
    inner = sm(-37.5, -34, X) * sm(39, 36, X); h = np.where((Z > -13) & (inner > 0), mix(h, np.minimum(h, np.where(Z > -1.2, -3.6, .3)), inner), h)                                                       # in front of the quay it is deep straight away
    h = np.where((X < -34) & (Z > -14) & (Z < 0), np.maximum(h, np.where(d > 0, 1.24 - .11 * np.maximum(0, 8 - d) - .02 * np.maximum(0, -36 - X), -9)), h)                                                  # sand up against the end of the quay, level with it
    h = np.where((X > 36) & (X < 52) & (Z > -16) & (Z < 0), np.maximum(h, np.where(d > 0, 1.24 - .11 * np.maximum(0, 8 - d) - .05 * np.maximum(0, X - 38), -9)), h)
    # ---- the bottom of the harbour, which nobody sees but once in forty years. Past the harbour it dips, and that is where the sea stops when it has gone out. In front of the dip there is a bank, and in the bank a hollow big enough for a market
    sx, sz = SOUK; edge = 106 + 9 * noise(X, Z * 0, 1 / 70, 91) + 5 * noise(X, Z, 1 / 23, 92) + 24 * np.exp(-((X - sx) / 34) ** 2); r = np.hypot(X - sx, (Z - sz) * 1.06) + 2.2 * noise(X, Z, 1 / 9, 94)
    bed = -3.0 * sm(0, 30, Z - edge) + .34 * noise(X, Z, 1 / 19, 93) * sm(4, 16, r) - .95 * (1 - sm(9, 19, r)) + .75 * np.exp(-((r - 22.5) / 4.2) ** 2) * sm(2, 9, np.abs(X - sx + 3)); h = np.where(d < -30, h + bed * sm(34, 58, Z), h)
    # ---- under the paving. Sand blows in over the edges of it, a little, wherever there is a way in
    drift = lambda q, e=.10: e * np.clip(.6 + .9 * noise(X, Z, 1 / 4.3, 51), 0, 1.2) - q * .16
    def floor(x0, x1, z0, z1, y, open_=(), deep=.7):
        nonlocal h
        b = box(x0, x1, z0, z1); inside = b < 0; lid = np.full(h.shape, y - deep)
        for side in open_: q = {'w': X - x0, 'e': x1 - X, 'n': Z - z0, 's': z1 - Z}[side]; lid = np.maximum(lid, y + drift(np.maximum(0, q)))
        h = np.where(inside, np.minimum(h, lid), h)
        for side in open_:                                                  # and outside, for a few steps, it is level with the floor
            q = {'w': x0 - X, 'e': X - x1, 'n': z0 - Z, 's': Z - z1}[side]; ok = (q >= 0) & ((Z > z0) & (Z < z1) if side in 'we' else (X > x0) & (X < x1)); h = np.where(ok, mix(y + drift(0), h, sm(0, 7, q)), h)
    floor(-34, 36, -13.4, .5, 1.2, 'we'); floor(-34, 36.2, -21.2, -13, 1.2, deep=.5); floor(-34.2, 36.2, -24.8, -20.2, 4.0, 'we'); floor(-24, 33, -41, -24.6, 5.2, 'we'); h = np.where((X > -17.6) & (X < 17.4) & (Z >= -89) & (Z <= -84), mix(10.7, h, sm(0, 4.4, -84 - Z)), h); floor(-17.6, 17.4, -84, -41, 6.7, deep=1.6); floor(-25.4, 34, -46.6, -39.4, 5.2, deep=.5)
    m = box(17, 29.5, -88.3, -41); h = np.where(m < 0, np.minimum(h, 5.2 + 7.4 * np.clip((-Z - 41.4) / 46.8, 0, 1) - 1.5), h); floor(-15, 29.2, -107, -88, 12.6, 'we', 1.2); m = np.hypot(X - 3, Z + 127.5); h = np.where((m < 27) & (Z < -106), np.minimum(h, 11.9), h)
    # ---- what it is made of
    earth = np.max([(1 - sm(w * .72, w * 1.5 + .9, W[k][0] + 1.0 * noise(X, Z, 1 / 3.6, 61))) * {'to the camp': 1 - .85 * sm(.12, .5, W[k][1]), 'to the dune': 1 - .9 * sm(.2, .8, W[k][1]), 'behind': 1 - .8 * sm(.2, .8, W[k][1]), 'to the pan': 1 - .85 * sm(.1, .5, W[k][1])}.get(k, 1) for k, (_, w) in WAYS.items()], 0)
    yard = 1 - sm(-4, 9, rbox(-52, 42, -118, -42) + 6.0 * noise(X, Z, 1 / 13, 63)); earth = np.maximum(earth, .82 * yard * sm(-40, -46, Z)); earth = np.maximum(earth, .9 * gk * sm(36, 44, X) * (1 - sm(0, 9, g + 3 * noise(X, Z, 1 / 8, 64)))); earth *= sm(1.5, 7, d)
    green = gk * sm(38, 46, X) * np.clip(.30 + 1.0 * noise(X, Z, 1 / 10, 71) + .35 * noise(X, Z, 1 / 4, 72), 0, 1) * (1 - np.max([1 - sm(w, w + 1.4, W[k][0]) for k, (_, w) in WAYS.items() if k.startswith('garden')], 0)); sp = np.hypot(X - SPRING[0], (Z - SPRING[1]) * 1.25); green = np.maximum(green, (1 - sm(9, 17, sp + 3 * noise(X, Z, 1 / 7, 73))) * .9)
    h -= 1.5 * (1 - sm(4.2, 8.2, sp + 1.1 * noise(X, Z, 1 / 5, 74))) * 1.                                                                                                                              # the spring
    pan = 1 - sm(24, 37, np.hypot(X - PAN[0], (Z - PAN[1]) * 1.12) + 6 * noise(X, Z, 1 / 14, 81))
    return h, np.clip(earth, 0, 1), np.clip(green, 0, 1), np.clip(pan, 0, 1)

def plain(b):
    """A packed model with its numbers written out in full (plain.mjs)."""
    import subprocess, tempfile
    with tempfile.TemporaryDirectory() as d: p, q = os.path.join(d, 'p.glb'), os.path.join(d, 'q.glb'); open(p, 'wb').write(b); subprocess.run(['node', os.path.join(HERE, 'plain.mjs'), p, q], check=True); return open(q, 'rb').read()

def standing(h):
    """The town, as far as the sun is concerned: how high whatever stands on each metre is. Read off the finished models, so build those first."""
    top = h.copy()
    for name in ('town', 'pocket', 'outside'):
        p = os.path.join(HERE, '..', 'game', 'assets', name + '.model.json')
        if not os.path.exists(p): continue
        b = plain(gzip.decompress(base64.b64decode(json.load(open(p))['gz']))); n = int.from_bytes(b[12:16], 'little'); J = json.loads(b[20:20 + n]); B = b[28 + n:]
        def acc(i): a = J['accessors'][i]; v = J['bufferViews'][a['bufferView']]; T = {5120: 'i1', 5121: 'u1', 5122: 'i2', 5123: 'u2', 5125: 'u4', 5126: 'f4'}[a['componentType']]; k = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}[a['type']]; w = np.dtype(T).itemsize; s = v.get('byteStride') or w * k; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); q = np.lib.stride_tricks.as_strided(np.frombuffer(B, 'u1', offset=o), (a['count'], w * k), (s, 1)); q = np.frombuffer(q.tobytes(), T).reshape(-1, k).astype(float); return q / {'i1': 127, 'u1': 255, 'i2': 32767, 'u2': 65535}.get(T, 1) if a.get('normalized') else q
        for o in J['nodes']:
            if o.get('name') != name + '_solid': continue
            m = J['meshes'][o['mesh']]['primitives'][0]; V = acc(m['attributes']['POSITION']) * o.get('scale', [1, 1, 1]) + o.get('translation', [0, 0, 0]); T_ = V[acc(m['indices']).astype(int).reshape(-1, 3)]
            for t in T_:                                                        # every triangle, a few points to the metre
                n_ = int(min(60, max(1, np.ceil(np.abs(t - t[[1, 2, 0]])[:, [0, 2]].max() * 1.6)))); u, v = np.meshgrid(np.linspace(0, 1, n_ + 1), np.linspace(0, 1, n_ + 1)); k = u + v <= 1.0001; q = t[0] + u[k][:, None] * (t[1] - t[0]) + v[k][:, None] * (t[2] - t[0])
                i, j = np.round(q[:, 0] - X0).astype(int), np.round(q[:, 2] - Z0).astype(int); ok = (i >= 0) & (i < NX) & (j >= 0) & (j < NZ); np.maximum.at(top, (j[ok], i[ok]), q[ok, 1])
    for x_, z_, r, y in ((3, -127.5, 17.5, 25), (3, -127.5, 13, 32), (3, -127.5, 7.9, 49), (3, -127.5, 5, 56), (-61, 17, 4.6, 17), (-61, 17, 2.4, 22)): top = np.where(np.hypot(X - x_, Z - z_) < r, np.maximum(top, y), top)          # the palace and the lighthouse are taller than anybody can climb
    return top

def shade(h, ax, az, reach=150, top=None):
    """How high the sun has to be, in a given direction, before each point is out of the shadow of the next dune (or of the town). The slope: rise over run."""
    g = h if top is None else top
    L = math.hypot(ax, az); ax, az = ax / L, az / L; out = np.full(h.shape, -1.); i, j = np.meshgrid(np.arange(NX), np.arange(NZ)); t = 2.
    while t < reach: u, v = np.clip(i + ax * t, 0, NX - 1.01), np.clip(j + az * t, 0, NZ - 1.01); a, b = u.astype(int), v.astype(int); fu, fv = u - a, v - b; q = (g[b, a] * (1 - fu) + g[b, a + 1] * fu) * (1 - fv) + (g[b + 1, a] * (1 - fu) + g[b + 1, a + 1] * fu) * fv; out = np.maximum(out, (q - h) / t); t *= 1.045
    return out

_h = None
def at(px, pz):
    """How high the ground is, here."""
    global _h
    if _h is None: _h = build()[0]
    u, v = np.clip(px - X0, 0, NX - 1.01), np.clip(pz - Z0, 0, NZ - 1.01); a, b = int(u), int(v); u, v = u - a, v - b; q = _h; return float((q[b, a] * (1 - u) + q[b, a + 1] * u) * (1 - v) + (q[b + 1, a] * (1 - u) + q[b + 1, a + 1] * u) * v)

def small_(a, n=8): return np.round(np.clip(a, 0, 1) * (2**n - 1)).astype(np.uint8)
def delta(a): a = a.astype(np.int32); a = np.diff(a, axis=1, prepend=0); a = np.diff(a, axis=0, prepend=0); return a                                                       # neighbours are alike, so say only how they differ
def pack(h, earth, green, pan):
    H = np.round(np.clip(h, -14, 80) * 100).astype(np.int32); dl = delta(H).ravel(); lo = (dl & 255).astype(np.uint8); hi = ((dl >> 8) & 255).astype(np.uint8); st = standing(h); E, W = shade(h, .90, .42, top=st), shade(h, -.92, .39, top=st)
    half = lambda a: a[::2, ::2]; enc = lambda a: (delta(a).ravel() & 255).astype(np.uint8).tobytes(); q = lambda a: small_((half(a) + .1) / .9)
    raw = lo.tobytes() + hi.tobytes() + enc(small_(half(earth), 6)) + enc(small_(half(green), 6)) + enc(small_(half(pan), 6)) + enc(q(E)) + enc(q(W)); gz = gzip.compress(raw, 9, mtime=0)
    json.dump({'x0': X0, 'z0': Z0, 'nx': NX, 'nz': NZ, 'great': GREAT, 'pan': PAN, 'camp': CAMP, 'ship': SHIP, 'well': WELL, 'spring': SPRING, 'souk': SOUK, 'ways': {k: p for k, (p, w) in WAYS.items()}, 'gz': base64.b64encode(gz).decode()}, open(OUT, 'w')); print('  land.json', os.path.getsize(OUT) // 1024, 'KB')

def look(h, earth, green, pan, path, el=.30, az=(-.88, .47)):
    from PIL import Image, ImageDraw
    gz, gx = np.gradient(h); n = np.stack([-gx, np.ones_like(h), -gz], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.array([az[0], el, az[1]]); L /= np.linalg.norm(L); l = np.clip((n * L).sum(-1), 0, 1); l = l * (shade(h, *az) < el / math.hypot(*az) + .02)
    c = np.zeros((*h.shape, 3)); c[:] = (232, 196, 138); c = mix(c, np.array([196., 158, 112]), earth[..., None]); c = mix(c, np.array([120., 150, 84]), green[..., None] * .8); c = mix(c, np.array([240., 228, 200]), pan[..., None]); c = np.where(h[..., None] < 0, np.array([70., 150, 165]) * (1 + np.clip(h, -5, 0)[..., None] / 12), c * (.42 + .85 * l[..., None]))
    im = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).resize((NX * 2, NZ * 2), 3); dr = ImageDraw.Draw(im)
    for q in range(-350, 385, 50): dr.line([((q - X0) * 2, 0), ((q - X0) * 2, 8)], fill=(255, 0, 0)); dr.text(((q - X0) * 2 + 2, 0), str(q), fill=(255, 0, 0))
    for q in range(-350, 129, 50): dr.line([(0, (q - Z0) * 2), (8, (q - Z0) * 2)], fill=(255, 0, 0)); dr.text((10, (q - Z0) * 2 - 5), str(q), fill=(255, 0, 0))
    for (a, b, c_, d_) in ((-34, 36, -13, 0), (-34, 36, -25, -20), (-24, 28, -40, -25), (-17.4, 17.3, -84, -46), (17, 29.4, -88, -41), (-15, 29, -106, -88)): dr.rectangle([(a - X0) * 2, (c_ - Z0) * 2, (b - X0) * 2, (d_ - Z0) * 2], outline=(120, 30, 30))
    im.save(path, quality=88)

if __name__ == '__main__':
    q = build(); print('  heights', round(q[0].min(), 2), round(q[0].max(), 2)); pack(*q)
    if '-look' in sys.argv: p = os.path.join(HERE, '..', 'shots', 'land.jpg'); os.makedirs(os.path.dirname(p), exist_ok=True); look(*q, p); print('  ', p)
