"""Insides. A room is a small stage: a back wall with its door and windows, a wall on either side, a ceiling of palm
beams, and nobody's wall where you are sitting. Rooms are lit the way rooms are: by what comes in at the window and by
what is burning on the table. Both are worked out here, bounce and all, and kept in the paint (alpha is lamp, u is window),
so that the game can turn either one up or down as the day goes by.

Room axes: x to the right, y away from you (the back wall is y = 0, you are at y = -9 or so), z up.
"""
from kit import *
import kit, json
from pocket import rugflat, disc, crisp, melon

Hole = lambda kind, x, z, w, h, d=None, **k: dict(kind=kind, x=x, z=z, w=w, h=h, d=d if d is not None else {'win': .34, 'door': .34, 'niche': .24}[kind], **k)
def top(w, h, u): r = w / 2; q = h - r * .34 * .55; return q - r + r * math.sqrt(max(0, 1 - u * u)) * (1 + .34 * max(0, 1 - 1.4 * u))
BRASS, COPPER, CREAM = C('#d39a3c'), C('#b8603a'), C('#efe0c2')

def plaster(g, x0, x1, H, ops, cols, zs, cell=.40):
    """A wall that faces you, with holes in it. cols[i] is painted from zs[i] up to zs[i + 1]."""
    ed = sorted({round(o['x'] + o['w'] / 2 * math.cos(math.pi * i / 10), 4) for o in ops for i in range(11)}); X = [x for x in np.linspace(x0, x1, max(2, int(round((x1 - x0) / cell)) + 1)).round(4).tolist() if all(abs(x - e) > .07 for e in ed)]; X = sorted(set(X + ed + [round(x0, 4), round(x1, 4)]))
    Z = sorted(set([round(z, 4) for z in zs] + [round(z, 4) for z in np.arange(cell, H - .1, cell) if all(abs(z - q) > .10 for q in zs)])); V, F, K, ix = [], [], [], {}
    def vert(x, z, b):
        k = (round(x, 3), round(z, 3), b)
        if k not in ix: ix[k] = len(V); V.append((x, 0, z)); t = float(np.clip((z - .3) / (H - .3), 0, 1)); K.append(np.asarray(cols[b]) * (1 - .16 * t ** 2))
        return ix[k]
    def col(a, b, za, zb, zc, zd):
        L = [q for q in Z if max(za, zb) + .015 < q < min(zc, zd) - .015]; lo = (za, zb)
        for hi in [(q, q) for q in L] + [(zc, zd)]:
            m = (lo[0] + lo[1] + hi[0] + hi[1]) / 4; i = max(0, min(len(cols) - 1, int(np.searchsorted(zs, m, 'right')) - 1)); F.append((vert(a, lo[0], i), vert(b, lo[1], i), vert(b, hi[1], i), vert(a, hi[0], i))); lo = hi
    for a, b in zip(X, X[1:]):
        m = (a + b) / 2; o = next((o for o in ops if abs(m - o['x']) < o['w'] / 2), None)
        if o is None: col(a, b, 0, 0, H, H); continue
        r = o['w'] / 2; q = lambda x: o['z'] + top(o['w'], o['h'], min(1, abs(x - o['x']) / r))
        if o['z'] > .02: col(a, b, 0, 0, o['z'], o['z'])
        col(a, b, q(a), q(b), H, H)
    g.add(V, F, np.array(K), var=0, blotch=.06)

def reveal(g, o, col):
    """The thickness of the wall, all round a hole."""
    r = o['w'] / 2; P = [(o['x'] - r, o['z'])] + [(o['x'] - r * math.cos(math.pi * i / 10), o['z'] + top(o['w'], o['h'], abs(math.cos(math.pi * i / 10)))) for i in range(11)] + [(o['x'] + r, o['z'])]; d = o['d']; c = np.array([o['x'], o['z'] + o['h'] * .45])
    for a, b in zip(P, P[1:]):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) < 1e-5: continue
        n = max(1, int(abs(a[1] - b[1]) / .4))
        for k in range(n): p, q = [(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (k / n, (k + 1) / n)]; g.add([(p[0], 0, p[1]), (p[0], d, p[1]), (q[0], d, q[1]), (q[0], 0, q[1])], [(3, 2, 1, 0)], col, var=.01)
    if o['z'] > .02 or o['kind'] != 'door': [g.add([(o['x'] - r + o['w'] * i / 3, -.0, o['z']), (o['x'] - r + o['w'] * (i + 1) / 3, -.0, o['z']), (o['x'] - r + o['w'] * (i + 1) / 3, d, o['z']), (o['x'] - r + o['w'] * i / 3, d, o['z'])], [(0, 1, 2, 3)], col, var=0) for i in range(3)]

def fan(g, prof, y, col, **k): P = np.array(prof); c = P.mean(0); n = len(P); g.add([(c[0], y, c[1])] + [(a, y, b) for a, b in P], [(0, i + 1, (i + 1) % n + 1) for i in range(n)], col, var=0, blotch=0, **k)
def rim(g, o, col, t=.09, d=.035, tile=None):
    """A flat painted border round an arch, on the face of the wall."""
    r = o['w'] / 2; P = [(o['x'] - r, o['z'])] + [(o['x'] - r * math.cos(math.pi * i / 12), o['z'] + top(o['w'], o['h'], abs(math.cos(math.pi * i / 12)))) for i in range(13)] + [(o['x'] + r, o['z'])]; c = np.array([o['x'], o['z'] + o['h'] * .5]); Q = []
    for a in P: v = np.array(a) - c; v[1] = max(v[1], 0) if abs(a[0] - o['x']) > r - 1e-4 else v[1]; v = v / (np.linalg.norm(v) + 1e-9) if abs(a[0] - o['x']) < r - 1e-4 else np.array([math.copysign(1, a[0] - o['x']), 0]); Q.append(np.array(a) + v * t)
    for i in range(len(P) - 1):
        a, b, e, f = P[i], P[i + 1], Q[i + 1], Q[i]
        if np.linalg.norm(np.subtract(a, b)) < 1e-5 and np.linalg.norm(np.subtract(e, f)) < 1e-5: continue
        cc = col if tile is None or i % 2 else tile; g.add([(a[0], -d, a[1]), (b[0], -d, b[1]), (e[0], -d, e[1]), (f[0], -d, f[1])], [(3, 2, 1, 0)], cc, var=.02); g.add([(f[0], -d, f[1]), (e[0], -d, e[1]), (e[0], 0, e[1]), (f[0], 0, f[1])], [(3, 2, 1, 0)], np.asarray(cc) * .8, var=0); g.add([(a[0], 0, a[1]), (b[0], 0, b[1]), (b[0], -d, b[1]), (a[0], -d, a[1])], [(3, 2, 1, 0)], np.asarray(cc) * .85, var=0)

def glaze(g, o, wood):
    """What the window is shut with: turned wood below, five petals of coloured glass above."""
    x, z, w, h, y = o['x'], o['z'], o['w'], o['h'], o['d']; P = keel(w, h, 10, x, z); fan(g, P, y - .02, C('#ffffff'), glow=1.); see = o.get('see', 0); q = lambda P_, c, d: g.add([(x + (a - .5) * w, y - d, z + b * h * .56) for a, b in P_], [tuple(range(len(P_)))], c, glow=.85, var=0, blotch=0)
    q([(0, 0), (1, 0), (1, 1), (0, 1)], C('#dcebee'), .022)                    # a little of what is out there, seen through the holes
    if see == 0: q([(0, 0), (.40, 0), (.40, .62), (.30, .62), (.30, .74), (0, .74)], C('#f6dfba'), .026); q([(.52, 0), (1, 0), (1, .50), (.86, .50), (.86, .58), (.72, .70), (.58, .58), (.52, .50)], C('#efcfae'), .026); q([(.10, .24), (.20, .24), (.20, .46), (.15, .54), (.10, .46)], C('#a88f9a'), .030)
    elif see == 1: q([(0, 0), (1, 0), (1, .46), (0, .46)], C('#7fbccb'), .026); q([(.55, .40), (.80, .40), (.76, .32), (.59, .32)], C('#9a6a54'), .030); q([(.68, .42), (.69, .82), (.83, .45)], C('#fff3dc'), .030)
    else: q([(0, 0), (1, 0), (1, .30), (0, .30)], C('#f6e4c4'), .026); [q([(a - .13, .28), (a + .13, .28), (a + .09, .62), (a, .74), (a - .09, .62)], C('#9cc29a') * k, .028) for a, k in ((.2, 1.), (.55, .94), (.86, 1.))]
    if o.get('open'): return
    r = z + h * .56; bars(g, [(x - w / 2, z), (x + w / 2, z), (x + w / 2, r), (x - w / 2, r)], y - .07, wood, w / 5.2, .020); g.box((x, y - .075, r), (w, .06, .06), wood, .01, cell=9); g.box((x, y - .075, z + .03), (w, .06, .06), wood, .01, cell=9)
    c = np.array([x, r]); K = [C('#3f9fae'), C('#f0b048'), C('#d85a4c'), C('#f0b048'), C('#3f9fae')]; e = []
    for i in range(6):
        a = math.pi * i / 5; q = .02
        while q < h and abs(q * math.cos(a)) < w / 2 - .004 and r + q * math.sin(a) < z + top(w, h, min(1, abs(q * math.cos(a)) / (w / 2))) - .004: q += .004
        e.append(c + q * np.array([math.cos(a), math.sin(a)]))
    for i in range(5):
        m = (e[i] + e[i + 1]) / 2; m = c + (m - c) * (1.0 if i in (0, 4) else 1.06); g.add([(x, y - .05, r + .03), (*[e[i][0]], y - .05, e[i][1]), (m[0], y - .05, m[1]), (e[i + 1][0], y - .05, e[i + 1][1])], [(0, 1, 2, 3)], K[i], glow=.62, var=0, blotch=0)
        if i: q = e[i]; n = np.array([-(q - c)[1], (q - c)[0]]); n = n / np.linalg.norm(n) * .018; g.add([(c[0] + n[0], y - .07, c[1] + n[1]), (c[0] - n[0], y - .07, c[1] - n[1]), (q[0] - n[0], y - .07, q[1] - n[1]), (q[0] + n[0], y - .07, q[1] + n[1])], [(3, 2, 1, 0)], wood, var=0, blotch=0)

def frieze(g, x0, x1, z, a, b, s=.20, ops=()):
    """Little lozenges along the top of the dado."""
    n = max(1, int(round((x1 - x0) / s)))
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n
        if any(abs(x - o['x']) < o['w'] / 2 + s * .5 and o['z'] < z + .1 and o['z'] + o['h'] > z for o in ops): continue
        c, q = (a, .062) if i % 2 else (b, .036); g.add([(x - q, -.004, z), (x, -.004, z - q), (x + q, -.004, z), (x, -.004, z + q)], [(0, 1, 2, 3)], c, var=0, blotch=0)

def street(g, x, kind=0, top=2.32):
    """What you see of outdoors when the door opens: too bright to have any detail in it."""
    q = lambda P, c, y: g.add([(x + a, y, b) for a, b in P], [tuple(range(len(P)))], c, glow=.85, var=0, blotch=0)
    sky_, wall_, far_, floor_ = C('#cfe4ee'), C('#fff2d8'), C('#e6d3bd'), C('#ecd3a8'); q([(-2.4, -.3), (2.4, -.3), (2.4, top), (-2.4, top)], sky_, 2.2); q([(-2.4, -.3), (2.4, -.3), (2.4, .42), (-2.4, .42)], floor_, 2.05)
    if kind == 0: q([(-2.4, .40), (-.62, .40), (-.62, 2.05), (-.95, 2.05), (-.95, 1.8), (-2.4, 1.8)], wall_, 2.1); q([(.10, .40), (2.4, .40), (2.4, 2.3), (.72, 2.3), (.72, 1.55), (.10, 1.55)], far_, 2.12); q(keel(.34, .62, 6, 1.02, .40), C('#8a7a90'), 2.08); q(keel(.20, .34, 6, .40, 1.0), C('#a08a92'), 2.08)
    elif kind == 1: q([(-2.4, .40), (2.4, .40), (2.4, .92), (-2.4, .92)], C('#6fb0c4'), 2.1); q([(-1.0, .86), (.2, .86), (.05, .72), (-.8, .72)], C('#8a5a44'), 2.08); q([(-.42, .90), (-.36, 1.9), (.25, 1.02)], C('#fff6e4'), 2.08)      # the harbour
    else: q([(-2.4, .40), (2.4, .40), (2.4, 1.15), (-2.4, 1.15)], wall_, 2.1); [q([(a - .5, 1.05), (a + .5, 1.05), (a + .34, 1.55), (a, 1.75), (a - .34, 1.55)], C('#8fb88a') * (1 - .06 * i), 2.09 - .01 * i) for i, a in enumerate((-1.1, .75, 1.6))]

class Room:
    """name, width, depth, height; then colours: wall, dado, band, and two for the lozenges on it."""
    def __init__(s, name, W, D, H=3.1, wall=C('#d8b48e'), dado=C('#8c4a3c'), band=C('#e7c98c'), dots=(MADDER, INDIGO), dz=.95, wood=WOOD, floor=('tile', C('#b98a68'), C('#7f4a3a')), door=(1.9, 1.15, 2.25, C('#2f6f78')), back=(), left=(), right=(), skirt=None, ceil=C('#8a5c3e'), outlook=0):
        s.name, s.W, s.D, s.H = name, W, D, H; s.s, s.f = Geo('r_' + name), Geo('f_' + name); s.wood = wood; s.L = L = D + 4.2; g = s.s; s.holes = [{'see': outlook, **o} for o in back]; s.door = door; s.panes = []; s.bake = []; s.outlook = outlook
        if door: s.holes.append(Hole('door', door[0], 0, door[1], door[2]))
        zs = [0, .11, dz, dz + .13]; cols = [mix(dado, DARKW, .45) if skirt is None else skirt, dado, band, wall]
        for ops, w, at in ((s.holes, W, dict()), ([dict(o) for o in left], L, dict(x=-W / 2, y=-L / 2, rz=math.pi / 2)), ([dict(o) for o in right], L, dict(x=W / 2, y=-L / 2, rz=-math.pi / 2))):
            side = -1 if at.get('rz', 0) > 0 else 1 if at else 0
            for o in ops:
                if side: o['x'] = (o['x'] + L / 2) if side < 0 else -(o['x'] + L / 2)          # on a side wall, x is how far back (-y)
            with g.at(**at):
                plaster(g, -w / 2, w / 2, H, ops, cols, zs, .40 if not side else .46); frieze(g, -w / 2, w / 2, dz + .065, *dots, ops=ops)
                for o in ops:
                    c = mix(wall, WHITE, .10); reveal(g, o, c); rim(g, o, o.get('rim', band), .085, .03, o.get('tile'))
                    if o['kind'] == 'win': glaze(g, o, mix(wood, DARKW, .25)); g.box((o['x'], -.05, o['z'] - .04), (o['w'] + .26, .20, .07), mix(band, WOOD, .25), .02, cell=.4); s.bake.append((np.array(g.M[-1]) @ [o['x'], o['d'] - .06, o['z'] + o['h'] * .47, 1], np.array(g.M[-1])[:3, :3] @ [0, -1, 0], o['w'], o['h']))
                    if o['kind'] == 'win' and not side: s.panes.append([round(o['x'], 3), round(o['z'], 3), round((-1 if o.get('open') else 1) * o['w'] / 2, 3), round(o['h'], 3)])
                    if o['kind'] == 'niche': fan(g, keel(o['w'], o['h'], 10, o['x'], o['z']), o['d'], o.get('col', wall * .80)); [g.box((o['x'], o['d'] / 2, q), (o['w'] - .02, o['d'], .035), wood, .008, cell=.5) for q in o.get('shelves', ())]
                g.box((0, -.05, H - .10), (w, .10, .20), mix(wood, DARKW, .3), .02, cell=.5)
        if door:                                                                  # the street, too bright to look at; the threshold; and the two leaves, each hung from its own hinge
            x, dw, dh, dc = door; street(g, x, s.outlook, max(2.32, dh + .3)); g.box((x, .17, .0), (dw, .36, .05), mix(STONE, WHITE, .3), .01, cell=.3); s.leaf = [inleaf(name, dw, dh, sg, dc) for sg in (-1, 1)]
        s.floor(*floor)
        for i in range(int(W / .24)): x0 = -W / 2 + i * .24; c = mix(ceil, DARKW, R(.0, .4)); g.add([(x0, -L * k, H) for k in (0, .33, .66, 1)] + [(x0 + .235, -L * k, H) for k in (0, .33, .66, 1)], [(j, j + 1, j + 5, j + 4) for j in range(3)], c, var=.02)
        for i in range(int(round(W / .82))): x = -W / 2 + W * (i + .5) / round(W / .82); g.tube([(x, .0, H - .09), (x, -L * .3, H - .09), (x, -L * .6, H - .09), (x, -L, H - .09)], .085, mix(ceil, PALEW, .18), 7, cap=False)
        c = s.f; c.colbox((0, .2, H / 2), (W + 1, .4, H)); c.colbox((-W / 2 - .2, -L / 2, H / 2), (.4, L, H)); c.colbox((W / 2 + .2, -L / 2, H / 2), (.4, L, H)); c.colbox((0, -L / 2, -.25), (W + 1, L + 1, .5))
    def floor(s, kind, a, b):
        g, W, L = s.s, s.W, s.L
        if kind == 'tile':
            n = int(round(W / .42)); m = int(round(L / .42)); u, v = W / n, L / m
            for i in range(n):
                for j in range(m): x, y = -W / 2 + i * u, -j * v; g.add([(x + .008, y - v + .008, 0), (x + u - .008, y - v + .008, 0), (x + u - .008, y - .008, 0), (x + .008, y - .008, 0)], [(0, 1, 2, 3)], a, var=.055)
            for i in range(1, n):
                for j in range(1, m): x, y, q = -W / 2 + i * u, -j * v, .085; g.add([(x - q, y, .003), (x, y - q, .003), (x + q, y, .003), (x, y + q, .003)], [(0, 1, 2, 3)], b, var=.04)
            g.add([(-W / 2, -L, -.004), (W / 2, -L, -.004), (W / 2, 0, -.004), (-W / 2, 0, -.004)], [(0, 1, 2, 3)], b * .8)
        elif kind == 'plank':
            n = int(round(L / .22)); v = L / n
            for j in range(n):
                y = -j * v; c = mix(a, b, R(0, .55)); x = -W / 2
                while x < W / 2 - .01: w = min(R(.5, .9), W / 2 - x); w = W / 2 - x if W / 2 - x - w < .25 else w; g.add([(x + .003, y - v + .006, 0), (x + w - .003, y - v + .006, 0), (x + w - .003, y - .006, 0), (x + .003, y - .006, 0)], [(0, 1, 2, 3)], c, var=.02); x += w
            g.add([(-W / 2, -L, -.004), (W / 2, -L, -.004), (W / 2, 0, -.004), (-W / 2, 0, -.004)], [(0, 1, 2, 3)], b * .45)
        else:
            n = int(round(W / .5)); m = int(round(L / .5)); g.grid(lambda p, q: [(p - .5) * W, (q - 1) * L, .006 * math.sin(p * 31 + q * 23)], n, m, lambda p, q: mix(a, b, .5 + .5 * math.sin(p * 13 + 5 * math.sin(q * 9))))

def inleaf(name, w, h, s, col):
    """The back of a front door: planks, two rails, a bar across. Its hinge is at the origin."""
    g = Geo(f"{'xr' if s > 0 else 'xl'}_{name}"); r = w / 2; q = lambda x: top(w, h, min(1, abs(x) / r)) - .012; wd = mix(col, WOOD, .30)
    for i in range(4):
        a, b = r * i / 4 + .004, r * (i + 1) / 4 - .003; n = [(a, .01), (b, .01), (b, q(b)), (a, q(a))]
        g.add([((x - r) * s, -.02, z) for x, z in n], [(0, 1, 2, 3)[::s]], wd * (1 - .05 * (i % 2)), var=.02); g.add([((x - r) * s, .03, z) for x, z in n], [(3, 2, 1, 0)[::s]], wd * .9, var=.02)
    for z in (.35, 1.05, 1.62): g.box((-r * .5 * s, -.035, z), (r * .96, .035, .11), wd * .72, .008, cell=.3)
    g.box((-r * .985 * s, -.03, h * .43), (.035, .05, h * .82), wd * .62, .006, cell=.5); g.lathe([(.05, 0), (.06, .02), (.0, .035)], BRASS, 8, (-r * .86 * s, -.075, 1.22)); return g

# ---------------------------------------------------------------- what people own
def cushion(g, x, y, z=0, s=.52, a=MADDER, b=SAFF, rz=0, h=.13):
    with g.at(x, y, z, rz=rz):
        n = 6; f = lambda u, v, k: [(u - .5) * s, (v - .5) * s, h * (.5 + k * .5 * (1 - abs(2 * u - 1) ** 3.2) ** .6 * (1 - abs(2 * v - 1) ** 3.2) ** .6)]; cc = lambda u, v: b if abs(abs(2 * u - 1) - .62) < .13 or abs(2 * v - 1) > .9 and abs(2 * u - 1) > .9 else a
        g.grid(lambda u, v: f(u, v, 1), 9, n, cc, var=0); g.grid(lambda u, v: f(1 - u, v, -1), 9, n, a * .8, var=0); [g.blob(((i - .5) * s * .97, (j - .5) * s * .97, h * .5), .022, b, 1, 0) for i in (0, 1) for j in (0, 1)]
def bolster(g, x, y, z, L=.8, r=.11, a=MADDER, b=SAFF, rz=0):
    with g.at(x, y, z + r, rz=rz, ry=math.pi / 2): P, K = crisp([(.02, -L / 2 - .02), (r * .8, -L / 2), (r, -L / 2 + .06), (r, -L / 2 + .14), (r * 1.03, 0), (r, L / 2 - .14), (r, L / 2 - .06), (r * .8, L / 2), (.02, L / 2 + .02)], [b, b, b, a, a, b, b, b]); g.lathe(P, K, 12)
def rug(g, x, y, w, d, a, b, c, rz=0, z=.008): rugflat(g, x, y, z - .02, w, d, a, b, c, rz)
def mat(g, x, y, w, d, col=C('#d9bd84'), rz=0, b=None):
    with g.at(x, y, .006, rz=rz):
        n = max(3, int(w / .09))
        for i in range(n): c = col * (1 if i % 2 else .92) if b is None or 2 <= i < n - 2 else b; a0, a1 = -w / 2 + w * i / n, -w / 2 + w * (i + 1) / n; g.add([(a0, -d / 2, .006), (a1, -d / 2, .006), (a1, 0, .006), (a0, 0, .006), (a1, d / 2, .006), (a0, d / 2, .006)], [(0, 1, 2, 3), (3, 2, 4, 5)], c, var=.01)
def lowtable(g, x, y, r=.46, h=.30, col=WOOD, inlay=C('#e6cf9c'), solid=True):
    """Eight sides, an arch in each, and a star on the top that somebody's grandfather let into the wood."""
    dk = mix(col, DARKW, .35)
    with g.at(x, y):
        for i in range(8):
            a, b = (i + .5) * TAU / 8, (i + 1.5) * TAU / 8; p, q = np.array([math.cos(a), math.sin(a)]) * r * .84, np.array([math.cos(b), math.sin(b)]) * r * .84; m = (p + q) / 2
            for u, v in ((p, p + (q - p) * .28), (q + (p - q) * .28, q)): g.add([(*u, 0), (*v, 0), (*v, h - .03), (*u, h - .03)], [(0, 1, 2, 3)], col, var=.02)
            u, v = p + (q - p) * .28, q + (p - q) * .28; g.add([(*u, h * .45), (*m, h * .68), (*v, h * .45), (*v, h - .03), (*u, h - .03)], [(0, 1, 2, 3, 4)], col, var=.02)
        g.lathe([(r * .80, h - .06), (r, h - .045), (r, h - .008), (r * .985, h)], np.array([dk, dk, mix(col, WHITE, .1), mix(col, WHITE, .18)]), 8, a0=TAU / 16); g.lathe([(r * .985, h), (.001, h + .001)], col, 8, a0=TAU / 16)
        for k, c in ((.80, inlay), (.62, dk), (.50, inlay)): A = np.arange(16) * TAU / 16; g.add([(0, 0, h + .004 * (3 if k < .55 else 2 if k < .7 else 1))] + [(r * k * (1 if i % 2 else .74) * math.cos(t), r * k * (1 if i % 2 else .74) * math.sin(t), h + .004 * (3 if k < .55 else 2 if k < .7 else 1)) for i, t in enumerate(A)], [(0, i + 1, (i + 1) % 16 + 1) for i in range(16)], c, var=0, blotch=.02)
    if solid: g.colbox((x, y, h / 2), (r * 1.6, r * 1.6, h))
def tray(g, x, y, z, r=.30, col=BRASS): g.lathe([(.001, .0), (r * .9, .0), (r, .03), (r * .97, .032), (r * .88, .012), (.001, .010)], np.array([col * .7, col * .7, mix(col, WHITE, .3), mix(col, WHITE, .3), col, col]), 22, (x, y, z)); g.tube([(x + r * .6 * math.cos(t), y + r * .6 * math.sin(t), z + .013) for t in np.linspace(0, TAU, 19)], .006, col * .7, 3, cap=False)
def cup(g, x, y, z, col=C('#b5522e'), s=1.): g.lathe([(.022 * s, 0), (.030 * s, .012 * s), (.024 * s, .03 * s), (.036 * s, .062 * s), (.034 * s, .064 * s), (.030 * s, .055 * s), (.001, .054 * s)], np.array([CREAM, CREAM, mix(CREAM, C('#7fb0b0'), .3), CREAM, CREAM, col, col]), 10, (x, y, z)); g.lathe([(.001, 0), (.05 * s, .004), (.052 * s, .010)], C('#5f9aa0'), 10, (x, y, z - .004))
def teapot(g, x, y, z, s=1., col=BRASS, rz=0):
    with g.at(x, y, z, rz=rz, sc=s):
        hi = mix(col, WHITE, .35); g.lathe([(.06, 0), (.075, .012), (.055, .03), (.105, .09), (.115, .14), (.085, .20), (.045, .235), (.05, .25), (.03, .275), (.012, .30), (.018, .315), (.002, .335)], np.array([col * .7, col, col * .8, col, hi, col, col * .8, hi, col, col, hi, col]), 14)
        g.tube([(.09, 0, .10), (.16, 0, .13), (.19, 0, .20), (.225, 0, .25)], [.022, .018, .013, .010], col, 7); g.tube([(-.08, 0, .20), (-.15, 0, .21), (-.175, 0, .14), (-.14, 0, .08), (-.095, 0, .08)], .010, col * .8, 5, cap=False)
def plate(g, x, y, z, r=.13, col=C('#4f93a0'), fill=None, n=6, ball=.03):
    g.lathe([(.001, .006), (r * .5, .0), (r, .028), (r * .97, .032), (r * .5, .010), (.001, .010)], np.array([col, col, CREAM, CREAM, col, mix(col, WHITE, .2)]), 14, (x, y, z))
    if fill is not None: [g.blob((x + r * .55 * math.sqrt(k / n) * math.cos(k * 2.4), y + r * .55 * math.sqrt(k / n) * math.sin(k * 2.4), z + .012 + ball * (1.0 if k else 1.9)), ball, fill, 1, .06, var=.06) for k in range(n)]
def loaf(g, x, y, z, r=.13, rz=0): g.lathe([(.001, 0), (r, .0), (r * 1.02, .018), (r * .9, .034), (.001, .040)], np.array([C('#b98448'), C('#b98448'), C('#d9a864'), C('#e6bd7e'), C('#d8a45e')]), 14, (x, y, z), wob=.008); [g.blob((x + r * .5 * math.cos(k * 2.1 + rz), y + r * .5 * math.sin(k * 2.1 + rz), z + .036), (.016, .016, .005), C('#8a5a2e'), 1, 0) for k in range(5)]
def shelf(g, x, z, w, d=.24, col=WOOD, y=0): g.box((x, y - d / 2, z), (w, d, .045), col, .008, cell=.4); [g.add([(x + s * w * .42 - .02, y, z - .02), (x + s * w * .42 - .02, y - d * .8, z - .02), (x + s * w * .42 - .02, y, z - .20), (x + s * w * .42 + .02, y, z - .02), (x + s * w * .42 + .02, y - d * .8, z - .02), (x + s * w * .42 + .02, y, z - .20)], [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2)], col * .8) for s in (-1, 1)]
BOOKS = [C('#8a3a34'), C('#3c5a78'), C('#4f6f55'), C('#a8793a'), C('#6a4a6a'), C('#7a5a40'), C('#355f66')]
def books(g, x, y, z, n=5, rz=0, s=1.):
    """A pile. The one you want is second from the bottom."""
    q = z
    for i in range(n):
        w, d, h = R(.20, .30) * s, R(.15, .22) * s, R(.03, .065) * s
        with g.at(x + R(-.02, .02), y + R(-.02, .02), q, rz=rz + R(-.35, .35)): c = pick(BOOKS); g.box((0, 0, h / 2), (w, d, h), c, .006, cell=9); g.box((.006, 0, h / 2), (w * .985, d * .93, h * .72), CREAM, 0, cell=9); g.box((-w * .5 + .01, 0, h / 2), (.022, d * 1.01, h * 1.02), c * .85, .004, cell=9)
        q += h
    return q
def row(g, x0, x1, y, z, h=.24, tilt=True):
    """Books that have been put away."""
    x = x0
    while x < x1 - .03: w = R(.025, .055); k = h * R(.72, 1.0); c = pick(BOOKS); g.box((x + w / 2, y, z + k / 2), (w - .003, .15, k), c, .004, cell=9); R() < .5 and g.box((x + w / 2, y - .0765, z + k * .78), (w - .008, .004, .018), BRASS, 0, cell=9); x += w
def scrolls(g, x, y, z, n=6, L=.34):
    for i in range(n): a = R(-.12, .12); p = np.array([x + (i % 3 - 1) * .062 + (.031 if i > 2 else 0), y, z + .03 + (i // 3) * .052]); d = np.array([math.sin(a), math.cos(a), 0]) * L / 2; g.tube([p - d, p + d], .028, mix(CREAM, C('#c9a66a'), R(0, .6)), 8); g.tube([p - d * .1, p + d * .1], .0295, pick([MADDER, INDIGO, SEAG]), 8, cap=False)
def chest(g, x, y, w=.9, d=.5, h=.5, rz=0, col=C('#7a4a34'), trim=BRASS, solid=True):
    with g.at(x, y, 0, rz=rz):
        g.box((0, 0, h * .33 + .03), (w, d, h * .62), col, .015, cell=.3); n = 7; P = [(d / 2 * math.cos(math.pi * i / n), h * .64 + .03 + h * .34 * math.sin(math.pi * i / n)) for i in range(n + 1)]
        for (a, b), (c, e) in zip(P, P[1:]): g.add([(-w / 2, a, b), (w / 2, a, b), (w / 2, c, e), (-w / 2, c, e)], [(0, 1, 2, 3)], mix(col, WHITE, .05), var=.03)
        for s in (-1, 1): g.add([(s * w / 2, a, b) for a, b in P], [tuple(range(n + 1))[::s]], col * .9)
        for q in (-.36, 0, .36): g.box((q * w, -d / 2 - .004, h * .36), (.05, .016, h * .66), trim, .004, cell=9); [g.add([(q * w - .025, a * 1.012, b + .006), (q * w + .025, a * 1.012, b + .006), (q * w + .025, c * 1.012, e + .006), (q * w - .025, c * 1.012, e + .006)], [(0, 1, 2, 3)], trim, var=0) for (a, b), (c, e) in zip(P, P[1:])]
        g.box((0, -d / 2 - .015, h * .62), (.12, .03, .13), mix(trim, WHITE, .2), .01, cell=9)
    if solid: g.colbox((x, y, h / 2), (abs(w * math.cos(rz)) + abs(d * math.sin(rz)), abs(d * math.cos(rz)) + abs(w * math.sin(rz)), h))
def bed(g, x, y, w=1.0, L=2.0, rz=0, a=MADDER, b=SAFF, c=INDIGO, h=.26, frame_=True, solid=True):
    """Head at the far end (+y). The blanket has been through several children."""
    with g.at(x, y, 0, rz=rz):
        if frame_: g.box((0, 0, h * .5), (w, L, h * .55), WOOD, .02, cell=.4); [g.box((i * (w / 2 - .05), j * (L / 2 - .05), h * .55), (.09, .09, h * 1.1 + (.28 if j > 0 else .06)), mix(WOOD, DARKW, .3), .02, cell=9) for i in (-1, 1) for j in (-1, 1)]; g.box((0, L / 2 - .03, h + .18), (w - .1, .05, .26), mix(WOOD, WHITE, .06), .02, cell=.3)
        z = h if frame_ else 0; g.box((0, 0, z + .06), (w * .94, L * .95, .14), CREAM * .96, .05, cell=.3)
        f = lambda u, v: [(u - .5) * w * 1.03, (v * .70 - .5) * L * .97, z + .15 + .016 * math.sin(u * 9 + v * 5) - (.13 * smooth(.40, .5, abs(u - .5)))]; bands = lambda u, v: b if int(v * 13) in (2, 10) else c if int(v * 13) in (4, 8) else a if v < .95 else b
        g.grid(f, 10, 26, bands, both=False, var=0); g.box((0, L * .36, z + .17), (w * .62, .30, .13), WHITE * .97, .055, cell=.15)
    if solid: g.colbox((x, y, .2), (abs(w * math.cos(rz)) + abs(L * math.sin(rz)), abs(L * math.cos(rz)) + abs(w * math.sin(rz)), .4))
def diwan(g, x, y, w, d=.72, rz=0, a=MADDER, b=SAFF, c=None, h=.30, n=3, solid=True):
    """A long seat along a wall, with more cushions than anybody has guests. Its back is at y."""
    with g.at(x, y, 0, rz=rz):
        g.box((0, -d / 2, h * .42), (w, d, h * .84), mix(WOOD, DARKW, .12), .02, cell=.35); q = int(w / .34); [fan(g, keel(.22, h * .56, 6, -w / 2 + w * (i + .5) / q, h * .12), -d - .006, DARKW * .8) for i in range(q)]
        f = lambda u, v: [(u - .5) * w * .985, -v * d * .99, h + .055 + .012 * math.sin(u * 17) * (v < .9)] if v < .999 else [(u - .5) * w * .985, -d * .995, h - .06]; m = int(w / .15); g.grid(f, m, 6, lambda u, v: (b if int(u * m) % 6 == 3 else a) if v < .98 else mix(b, a, .3), var=0)
        for i in range(n): X = -w / 2 + w * (i + .5) / n; k = [a, c if c is not None else mix(a, DEEP, .5), b][i % 3]; o = [b, a, CREAM][i % 3]; g.box((X, -.14, h + .25), (w / n * .80, .16, .36), mix(k, WHITE, .04), .07, cell=.16); g.box((X, -.225, h + .25), (w / n * .30, .012, .30), o, .004, cell=.16)
    if solid: M = lambda p, q: (x + p * math.cos(rz) - q * math.sin(rz), y + p * math.sin(rz) + q * math.cos(rz)); c0 = M(0, -d / 2); g.colbox((*c0, h / 2 + .02), (abs(w * math.cos(rz)) + abs(d * math.sin(rz)), abs(d * math.cos(rz)) + abs(w * math.sin(rz)), h + .04))
def curtain_(g, x, y, z0, z1, w, col, trim=SAFF, tie=0, rz=0, n=14, amp=.045):
    """Hangs from z1. tie: -1 or 1 gathers it to that side at waist height."""
    with g.at(x, y, 0, rz=rz):
        def f(u, v):
            t = (z1 - z0) * v; k = 0 if not tie else math.exp(-((t - (z1 - z0) * .60) / ((z1 - z0) * .24)) ** 2) * .62 + .30 * smooth(.5, 1, v); X = (u - .5) * w; X = X + (tie * w * .5 - X) * k; return [X, amp * math.sin(u * n * 2.1) * (1 - .4 * (1 - v)), z1 - t]
        g.grid(f, n * 2, 12, lambda u, v: (trim if v > .955 or .90 < v < .925 else col) * (1 - .10 * (.5 + .5 * math.sin(u * n * 2.1 + 1.5))), both=True, var=0); g.tube([(-w / 2 - .06, 0, z1 + .02), (w / 2 + .06, 0, z1 + .02)], .020, BRASS, 6)
def hooks(g, x, z, n=3, w=.9, things=()):
    g.box((x, -.02, z), (w, .04, .09), WOOD, .01, cell=.4)
    for i in range(n):
        X = x - w / 2 + w * (i + .5) / n; g.tube([(X, -.03, z), (X, -.10, z - .01), (X, -.11, z + .04)], .012, BRASS, 5)
        if i < len(things) and things[i] is not None:
            c, L, W_ = things[i]; g.grid(lambda u, v: [X + (u - .5) * (W_ * (.35 + .65 * smooth(0, .35, v))), -.11 - .05 * math.sin(math.pi * u) - .02 * math.sin(u * 14) * v, z + .02 - v * L], 9, 9, lambda u, v: c * (1 - .10 * (.5 + .5 * math.sin(u * 14))) if v < .93 else mix(c, WHITE, .3), both=True, var=0)
def oil(g, x, y, z, k=.7, col=COPPER):
    """A little clay lamp with a flame like a leaf."""
    g.lathe([(.035, 0), (.06, .012), (.062, .03), (.04, .042), (.012, .04)], np.array([col * .8, col, mix(col, WHITE, .15), col, col * .5]), 10, (x, y, z)); g.tube([(x, y - .05, z + .028), (x, y - .10, z + .036)], [.018, .010], col, 6); g.lathe([(.001, 0), (.014, .018), (.011, .035), (.001, .07)], C('#ffe2a0'), 6, (x, y - .10, z + .036), glow=1., var=0, blotch=0); g.lamp(x, y - .10, z + .10, k)
def candle(g, x, y, z, h=.12): g.lathe([(.05, 0), (.055, .01), (.016, .02), (.016, .02 + h), (.001, .02 + h)], np.array([BRASS, BRASS, CREAM, CREAM, CREAM]), 8, (x, y, z)); g.lathe([(.001, 0), (.010, .014), (.008, .03), (.001, .055)], C('#ffe2a0'), 6, (x, y, z + .03 + h), glow=1., var=0, blotch=0); g.lamp(x, y, z + h + .10, .5)
def lamp(g, x, y, z, s=1., col=SAFF, cord=None, H=3.1): lantern(g, x, y, z, s, col, cord if cord is not None else max(.05, H - z - .3 * s)); g.hung = getattr(g, 'hung', set()) | {len(g.lamps) - 1}
def brazier(g, x, y, r=.26, h=.34, solid=True):
    g.lathe([(r * .75, 0), (r * .5, h * .25), (r * .42, h * .5), (r * .9, h * .82), (r, h), (r * .92, h), (r * .8, h * .88), (.001, h * .84)], np.array([COPPER * .7, COPPER * .8, COPPER, COPPER, mix(COPPER, WHITE, .2), COPPER * .7, C('#3a2420'), C('#3a2420')]), 16, (x, y, 0)); [g.blob((x + r * .6 * math.sqrt(k / 12) * math.cos(k * 2.4), y + r * .6 * math.sqrt(k / 12) * math.sin(k * 2.4), h * .90), r * .16, C('#ff9a4a') if k % 3 else C('#5a3a34'), 1, .2, glow=1. if k % 3 else 0, var=.05) for k in range(12)]; g.lamp(x, y, h + .16, .8); solid and g.colbox((x, y, h / 2), (r * 1.8, r * 1.8, h))
def sack(g, x, y, r=.24, h=.42, col=C('#cdb48c'), fill=None): g.lathe([(r * .9, 0), (r * 1.08, h * .2), (r, h * .6), (r * .8, h * .85), (r * .92, h), (r * .82, h * .98), (.001, h * .93)], np.array([col * .75, col * .92, col, col, mix(col, WHITE, .15), fill if fill is not None else col * .6, fill if fill is not None else col * .6]), 12, (x, y, 0), wob=.03); g.colbox((x, y, h / 2), (r * 1.7, r * 1.7, h))
def picture(g, x, z, w, h, a, b, c, d=.02): g.box((x, -d / 2, z), (w, d, h), mix(WOOD, DARKW, .3), .01, cell=.3); fan(g, [(x - w * .42, z - h * .42), (x + w * .42, z - h * .42), (x + w * .42, z + h * .42), (x - w * .42, z + h * .42)], -d - .003, a); return x, z, -d - .006
def sit(r, name, x, y, rz=0, z=0): r.f.mark(name, x, y, z, rz)

# ---------------------------------------------------------------- more of what people own
PLATES = [C('#3f8f9c'), C('#c8873a'), C('#b5523e'), C('#4f7f5a'), C('#3d5f96'), C('#8a4a62')]
def wallplate(g, x, z, r=.17, a=None, b=CREAM, half=0):
    """A painted dish on a nail. half: -1 or 1 leaves that side of one that was broken in an argument."""
    a = pick(PLATES) if a is None else a; n = 20; T = [math.pi * .5 + s * i / (n if not half else n) * (TAU if not half else math.pi) * (half or 1) * (1 if half else 1) for s in (1,) for i in range(n + (1 if half else 0))]
    if half: J = [(.10, .8), (-.08, .45), (.09, .1), (-.10, -.3), (.05, -.7)]; edge = [(x + r * q, z + r * w) for q, w in J][::-1]
    for k, c, y in ((1., b, -.030), (.88, a, -.036), (.66, b, -.040), (.56, a, -.044), (.24, b, -.048)):
        P = [(x + r * k * math.cos(t), z + r * k * math.sin(t)) for t in T]; P = P + [(x + (p - x) * k, z + (q - z) * k) for p, q in edge] if half else P; P = P[::-1] if half > 0 else P; fan(g, P[::-1] if half else P, y, c)
    if not half: [g.add([(x + r * .77 * math.cos(t) + dx * r, -.041, z + r * .77 * math.sin(t) + dz * r) for dx, dz in ((-.07, 0), (0, -.07), (.07, 0), (0, .07))], [(0, 1, 2, 3)], b, var=0, blotch=0) for t in np.arange(8) * TAU / 8]
def bowls(g, x0, x1, y, z, n=5, cols=PLATES):
    """A shelf of crockery: some of it stacked, one of it a different height from the rest."""
    for i in range(n):
        x = x0 + (x1 - x0) * (i + .5) / n; c = cols[(i * 5 + 1) % len(cols)]; k = int(R(1, 4))
        if R() < .3: pot(g, x, y, z, R(.055, .08), c); continue
        for j in range(k): r = .085 - .004 * j; g.lathe([(r * .45, 0), (r * .5, .012), (r * .95, .055), (r, .066), (r * .9, .062), (r * .4, .02), (.001, .018)], np.array([c * .8, c, c, mix(c, WHITE, .3), CREAM, CREAM, CREAM]), 12, (x, y, z + j * .026))
def bunch(g, x, y, z, kind='herb', L=.42):
    """Hung up to dry: herbs, onions, peppers."""
    g.tube([(x, y, z), (x, y, z - .08)], .006, C('#b99a62'), 3)
    if kind == 'herb':
        c = pick([OLIVE, LEAF, C('#7a8f5a'), C('#8f7a9a')]); [g.tube([(x, y, z - .06), (x + math.cos(a) * .05, y + math.sin(a) * .05, z - L * .6), (x + math.cos(a) * .085, y + math.sin(a) * .085, z - L)], [.012, .018, .006], mix(c, DARKW, R(0, .3)), 4) for a in np.arange(9) * TAU / 9 + .2]
    else:
        c, r = (C('#c9843e'), .048) if kind == 'onion' else (C('#e9dcc4'), .036) if kind == 'garlic' else (C('#c23a2c'), .022)
        for i in range(int(L / (r * .95))): a = i * 2.4; q = z - .08 - i * r * .95; g.blob((x + math.cos(a) * r * .9, y + math.sin(a) * r * .9, q), (r, r, r * (1.0 if kind != 'pepper' else 2.1)), mix(c, DARKW, R(0, .22)), 1, .05)
def pan(g, x, y, z, r=.15, col=COPPER):
    """On its hook, bottom outwards, because that is the side she polishes."""
    P = [(0., .0), (r * .8, .0), (r, -.02), (r * 1.02, -.07)]
    with g.at(x, y, z, rx=math.pi / 2): g.lathe([(.001, .07), (r * .85, .07), (r, .055), (r * 1.03, 0)], np.array([mix(col, WHITE, .22), col, col, col * .7]), 16)
    g.box((x, y - .02, z + r + .13), (.03, .02, .28), col * .6, .006, cell=9)
def cauldron(g, x, y, r=.30, col=COPPER, fire=True, soup=C('#c9843e')):
    h = r * 1.15; b = .20; [g.box((x + r * .75 * math.cos(a), y + r * .75 * math.sin(a), b / 2), (.12, .12, b), mix(STONE, C('#8a5a48'), .5), .03, cell=9) for a in np.arange(5) * TAU / 5]
    g.lathe([(r * .3, b), (r * .8, b + h * .15), (r * 1.02, b + h * .5), (r * .96, b + h * .82), (r * 1.06, b + h), (r * .98, b + h), (r * .88, b + h * .84), (.001, b + h * .82)], np.array([col * .45, col * .6, col, col, mix(col, WHITE, .3), col * .8, soup, mix(soup, WHITE, .1)]), 18, (x, y, 0))
    if fire: [g.blob((x + R(-.6, .6) * r, y + R(-.6, .6) * r - .02, .07 + R(0, .04)), .05, C('#ff9a4a') if i % 3 else C('#5a3a34'), 1, .3, glow=1. if i % 3 else 0) for i in range(14)]; g.lamp(x, y - r * .4, .16, .55)
    g.colbox((x, y, .3), (r * 2, r * 2, .6))
def loom(g, x, y, w=1.5, h=2.1, a=MADDER, b=INDIGO, c=SAFF, done=.55):
    """Half a carpet, and all the threads the other half will be made of."""
    with g.at(x, y, 0):
        for s in (-1, 1): g.box((s * (w / 2 + .08), 0, h / 2), (.12, .14, h), WOOD, .02, cell=.4); g.box((s * (w / 2 + .08), -.20, .06), (.14, .75, .12), mix(WOOD, DARKW, .3), .02, cell=.4)
        for z, r in ((.34, .085), (h - .12, .065)): g.tube([(-w / 2 - .14, 0, z), (w / 2 + .14, 0, z)], r, mix(WOOD, PALEW, .3), 9)
        z0, z1 = .42, h - .18; zt = z0 + (z1 - z0) * done; nu = 25; nv = 27; k = kilim(nu, nv, a, b, c, 1); weave(g, lambda u, v: [(u - .5) * w, -.05, z0 + (zt - z0) * v], nu, nv, k); g.grid(lambda u, v: [(.5 - u) * w, -.035, z0 + (zt - z0) * v], 8, 8, a * .7, var=0)
        n = 34; [g.tube([(-w / 2 + w * (i + .5) / n, -.045, zt), (-w / 2 + w * (i + .5) / n, -.045, z1)], .0045, CREAM, 3, cap=False) for i in range(n)]; g.box((0, -.075, zt + .20), (w + .1, .03, .05), PALEW, .008, cell=9); g.box((0, -.09, zt + .02), (w * .3, .05, .035), PALEW, .008, cell=9)
        for i in range(5): X = -w * .4 + w * .2 * i; K_ = [a, b, c, SEAG, CREAM][i]; g.tube([(X, -.05, zt + .02), (X + .02, -.12, zt - .16), (X - .01, -.13, zt - .32)], .007, K_, 3); g.blob((X - .01, -.13, zt - .36), (.032, .032, .05), K_, 1, .05)
    g.colbox((x, y, h / 2), (w + .3, .3, h))
def skein(g, x, y, z, col, L=.6):
    for s in (-1, 1): q = s * .05; g.tube([(x, y, z), (x + q, y, z - .1), (x + q * 1.5, y, z - L * .6), (x, y, z - L)], [.022, .045, .06, .035], col * (1 if s > 0 else .86), 6)
def rolls(g, x, y, n=4, L=1.6, cols=(MADDER, INDIGO, SAFF, SEAG)):
    """Carpets, standing up straight in the corner as if they had been told off."""
    for i in range(n):
        a = R(-.07, .07); X, Y, r = x + (i % 3) * .27 - .27 + (.13 if i > 2 else 0), y - (i // 3) * .24, R(.10, .13); h = L * R(.86, 1.08); c = cols[i % len(cols)]; d = cols[(i + 1) % len(cols)]
        g.tube([(X, Y, 0), (X + a * h * .5, Y, h * .5), (X + a * h, Y, h)], r, c, 11, cap=False); T = [.10, .16, .5, .84, .90]; [g.tube([(X + a * h * (t - .02), Y, h * (t - .02)), (X + a * h * (t + .02), Y, h * (t + .02))], r * 1.015, d, 11, cap=False) for t in T]; S_ = [(X + a * h + r * (1 - k / 26) * math.cos(k * .62), Y + r * (1 - k / 26) * math.sin(k * .62), h) for k in range(26)]; g.tube(S_, .010, CREAM, 3, cap=False); g.lathe([(r * .98, h - .004), (.001, h - .003)], c * .5, 11, (X + a * h, Y, 0)); [g.tube([(X + a * h + r * math.cos(k), Y + r * math.sin(k), h), (X + a * h + r * 1.05 * math.cos(k), Y + r * 1.05 * math.sin(k), h + .05)], .005, CREAM, 3) for k in np.arange(8) * TAU / 8]
        g.colbox((X, Y, h / 2), (r * 2, r * 2, h))
def rugpile(g, x, y, n=6, w=1.0, d=.62):
    z = 0
    for i in range(n): h = R(.055, .085); c = [MADDER, INDIGO, SAFF, SEAG, C('#8a4a62'), CREAM * .92][i % 6]; e = [CREAM, SAFF, MADDER, CREAM, SAFF, INDIGO][i % 6]; W_, D_ = w * R(.90, 1.02), d * R(.92, 1.02); g.box((x + R(-.02, .02), y, z + h / 2), (W_, D_, h), c, h * .45, cell=.2); [g.box((x + q * W_, y, z + h / 2), (.05, D_ * 1.006, h * 1.01), e, h * .4, cell=9) for q in (-.32, .32)]; z += h
    g.colbox((x, y, z / 2), (w, d, z)); return z
def wallrug(g, x, z, w, h, a, b, c, y=-.03):
    nu = 19; nv = int(nu * h / w * .8) | 1; k = kilim(nu, nv, a, b, c, max(1, round(h / w))); g.tube([(x - w / 2 - .08, y - .01, z + h / 2 + .02), (x + w / 2 + .08, y - .01, z + h / 2 + .02)], .018, WOOD, 6); weave(g, lambda u, v: [x + (u - .5) * w, y - .012 * math.sin(u * 9), z - h / 2 + v * h], nu, nv, k); [g.tube([(x - w / 2 + w * (i + .5) / 14, y - .005, z - h / 2), (x - w / 2 + w * (i + .5) / 14 + .01, y - .01, z - h / 2 - .09)], .007, CREAM, 3) for i in range(14)]
def oven(g, x, y, r=.85, col=C('#c98a62')):
    """A clay oven the size of an argument, with a mouth that is always open."""
    with g.at(x, y, 0):
        g.box((0, 0, .32), (r * 2.05, r * 1.9, .64), mix(col, STONE, .4), .05, cell=.35); prof = [(r, .62), (r * 1.0, .86), (r * .90, 1.16), (r * .66, 1.42), (r * .30, 1.56), (.001, 1.60)]; g.lathe(prof, np.array([col, col, mix(col, WHITE, .12), mix(col, WHITE, .2), mix(col, WHITE, .2), col]), 26); g.box((0, -r * .99, .60), (.92, .26, .07), mix(STONE, WHITE, .25), .02, cell=.3)
        P = keel(.62, .60, 9, 0, .64); y0 = -r - .035; fan(g, [(a * 1.32, .64 + (b - .64) * 1.22) for a, b in P], y0 + .015, mix(col, DARKW, .25)); fan(g, P, y0, C('#2a1512')); fan(g, [(a * .86, .64 + (b - .64) * .74) for a, b in P], y0 - .006, C('#ff8a3c'), glow=1.); fan(g, [(a * .56, .64 + (b - .64) * .44) for a, b in P], y0 - .012, C('#ffe08a'), glow=1.)
        g.lamp(0, y0 - .30, .86, 1.7); g.tube([(0, .1, 1.5), (0, .3, 2.1), (0, .4, 3.2)], [.17, .15, .15], mix(col, DARKW, .3), 10); g.colbox((0, 0, .8), (r * 2, r * 1.9, 1.6)); w_ = [(.55, .28), (.95, .18), (1.15, .5)]; [g.box((-r * .7 + .16 * i, -r * .98, .15 + .13 * (i % 2)), (.13, .18, .13), mix(WOOD, PALEW, R()), .03, cell=9) for i in range(4)]
def table_(g, x, y, w=1.4, d=.7, h=.74, col=PALEW):
    g.box((x, y, h - .03), (w, d, .07), col, .015, cell=.3); [g.box((x + i * (w / 2 - .09), y + j * (d / 2 - .08), h / 2 - .03), (.09, .09, h - .06), col * .78, .012, cell=9) for i in (-1, 1) for j in (-1, 1)]; g.box((x, y, .22), (w - .12, .06, .06), col * .75, .01, cell=9); g.colbox((x, y, h / 2), (w, d, h))
def stool_(g, x, y, h=.40, r=.20, col=None):
    col = mix(WOOD, PALEW, .35) if col is None else col; [g.tube([(x + r * .85 * math.cos(a), y + r * .85 * math.sin(a), 0), (x + r * .55 * math.cos(a), y + r * .55 * math.sin(a), h - .04)], .022, col * .8, 5) for a in (.6, 2.2, 3.8, 5.4)]; g.lathe([(r * .92, h - .05), (r, h - .03), (r * .98, h), (.001, h + .008)], np.array([col * .7, col, mix(col, WHITE, .12), col]), 14, (x, y, 0)); g.colbox((x, y, h / 2), (r * 1.7, r * 1.7, h))
def desk(g, x, y, w=.95, d=.5, h=.36, col=WOOD, tilt=True):
    """You sit on the floor at it."""
    g.box((x, y, h - .02), (w, d, .04), col, .01, cell=.3); [g.add([(x + s * (w / 2 - .03), y - d / 2 + .02, 0), (x + s * (w / 2 - .03), y + d / 2 - .02, 0), (x + s * (w / 2 - .03), y + d / 2 - .02, h - .03), (x + s * (w / 2 - .03), y - d / 2 + .02, h - .03)], [(0, 1, 2, 3)], col * .8) for s in (-1, 1)]; g.box((x, y + d / 2 - .02, h * .55), (w - .06, .02, h * .7), col * .85, .004, cell=.3); g.colbox((x, y, h / 2), (w, d, h))
def openbook(g, x, y, z, w=.42, rz=0, col=C('#7a3a34'), lines=9):
    with g.at(x, y, z, rz=rz):
        g.box((0, 0, .010), (w, w * .70, .02), col, .004, cell=9)
        for s in (-1, 1):
            g.grid(lambda u, v: [s * (u * w * .47 + .004), (v - .5) * w * .64, .024 + .030 * math.sin(min(1, u * 1.15) * math.pi) ** .7 * (1 - u * .4)] if s > 0 else [s * ((1 - u) * w * .47 + .004), (v - .5) * w * .64, .024 + .030 * math.sin(min(1, (1 - u) * 1.15) * math.pi) ** .7 * (1 - (1 - u) * .4)], 6, 2, CREAM, var=0)
            for i in range(lines): v = .24 - .48 * i / (lines - 1); L = R(.55, .95); g.add([(s * w * .08, v * w, .058), (s * w * (.08 + .30 * L), v * w, .056), (s * w * (.08 + .30 * L), v * w + .006, .056), (s * w * .08, v * w + .006, .058)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], C('#5a4038'), var=0, blotch=0)
def cradle(g, x, y, rz=0, col=C('#8a5a3c'), quilt=C('#e8a88a')):
    with g.at(x, y, 0, rz=rz):
        for s in (-1, 1): g.tube([(-.24, s * .32, .10), (-.12, s * .32, .035), (0, s * .32, .02), (.12, s * .32, .035), (.24, s * .32, .10)], .024, col * .8, 6); fan_ = [(-.20, .12), (.20, .12), (.25, .50), (.12, .60), (0, .63), (-.12, .60), (-.25, .50)]; g.add([(a, s * .37, b) for a, b in fan_], [tuple(range(7)) if s < 0 else tuple(range(7))[::-1]], col); g.add([(a, s * .35, b) for a, b in fan_], [tuple(range(7))[::-1] if s < 0 else tuple(range(7))], col * .85)
        for s in (-1, 1): g.add([(s * .20, -.37, .12), (s * .20, .37, .12), (s * .25, .37, .42), (s * .25, -.37, .42)], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], col); g.add([(s * .185, -.36, .12), (s * .185, .36, .12), (s * .235, .36, .42), (s * .235, -.36, .42)], [(3, 2, 1, 0) if s > 0 else (0, 1, 2, 3)], col * .85); g.tube([(s * .25, -.37, .43), (s * .25, .37, .43)], .018, mix(col, WHITE, .2), 5)
        g.box((0, 0, .22), (.38, .70, .16), CREAM, .05, cell=.2); g.grid(lambda u, v: [(u - .5) * .46, -.34 + v * .44, .33 + .05 * math.sin(u * math.pi)], 6, 8, lambda u, v: quilt if int(u * 4.99) % 2 == int(v * 5.99) % 2 else mix(quilt, CREAM, .65), var=0); g.box((0, .24, .32), (.24, .16, .07), WHITE, .03, cell=9)
    g.colbox((x, y, .3), (.62, .8, .6))
def ladder(g, x, y, z0, z1, lean=.5, w=.42, rz=0):
    with g.at(x, y, 0, rz=rz):
        for s in (-1, 1): g.tube([(s * w / 2, -lean, z0), (s * w / 2, 0, z1)], .028, PALEW, 6)
        n = int((z1 - z0) / .27); [g.tube([(-w / 2, -lean + lean * (i + .5) / n, z0 + (z1 - z0) * (i + .5) / n), (w / 2, -lean + lean * (i + .5) / n, z0 + (z1 - z0) * (i + .5) / n)], .018, PALEW * .9, 5) for i in range(n)]
def column(g, x, y, H, r=.22, col=None, cap=None, solid=True):
    col = mix(LIME, WHITE, .5) if col is None else col; cap = GOLD if cap is None else cap
    g.box((x, y, .10), (r * 3, r * 3, .20), mix(col, STONE, .3), .03, cell=.4); g.lathe([(r * 1.35, .2), (r * 1.4, .28), (r * 1.05, .38), (r, .5), (r * .9, H - .75), (r * 1.0, H - .7), (r * .95, H - .62), (r * 1.25, H - .40), (r * 1.7, H - .16)], np.array([cap, cap, col, col, col, cap, col, mix(col, SAND, .2), col]), 16, (x, y, 0)); g.box((x, y, H - .08), (r * 3.6, r * 3.6, .16), mix(col, WHITE, .3), .02, cell=.4); solid and g.colbox((x, y, H / 2), (r * 2.2, r * 2.2, H))
def armillary(g, x, y, z, r=.42, stand=None, at=(0, 0, 0)):
    """The whole sky, in brass, about the size of a washing basket."""
    ring = lambda R_, rx, ry, c, w=.012: g.tube([tuple(np.array([x, y, z]) + np.array(rot(rx, ry) @ np.array([R_ * math.cos(t), R_ * math.sin(t), 0]))) for t in np.linspace(0, TAU, 33)], w, c, 5, cap=False)
    def rot(a, b): ca, sa, cb, sb = math.cos(a), math.sin(a), math.cos(b), math.sin(b); return np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]])
    ring(r, 0, 0, BRASS, .018); ring(r * .96, math.pi / 2, 0, BRASS, .014); ring(r * .93, .4, .2, mix(BRASS, WHITE, .25)); ring(r * .90, math.pi / 2, 1.0, BRASS); ring(r * .86, 1.1, -.5, C('#8fb0b4')); g.blob((x, y, z), r * .17, C('#3d6f96'), 2, 0); g.tube([(x - r * .55, y, z - r * .85), (x + r * .55, y, z + r * .85)], .010, BRASS, 5); g.blob((x + r * .62, y - .02, z + r * .3), .035, SAFF, 1, 0); g.blob((x - r * .5, y - .1, z - r * .42), .024, CREAM, 1, 0)
    if stand is not None: g = stand; x, y, z = at
    g.lathe([(.22, 0), (.23, .03), (.08, .07), (.045, .16), (.06, z - r - .16), (.10, z - r - .06), (.03, z - r + .01)], np.array([BRASS * .7, BRASS, BRASS, BRASS * .8, BRASS, BRASS, BRASS]), 14, (x, y, 0)); g.colbox((x, y, z / 2), (.45, .45, z))
def skyring(g, x, y, z, yaw=0, up=.5, L=1.5, r=1.0):
    """The whole sky in brass, taller than he is, standing on the floor in front of the window, and a plain tube through the middle to look along.
    There's no glass in it: you get less sky, and so more of it. (On a pole, the size of a plate, it was an electric fan.)"""
    d = np.array([math.sin(yaw) * math.cos(up), math.cos(yaw) * math.cos(up), math.sin(up)]); c = np.array([x, y, z]); q = lambda t: c + d * t; a = np.array([math.cos(yaw), -math.sin(yaw), 0.]); b = np.cross(a, d); P = lambda t, k, u=0., v=0.: c + a * (u + k * math.cos(t)) + b * (v + k * math.sin(t)); pale = mix(BRASS, WHITE, .3); round_ = lambda k, w, c_, u=0., v=0., n=49: g.tube([P(t, k, u, v) for t in np.linspace(0, TAU, n)], w, c_, 7, cap=False)
    g.tube([q(L * t) for t in (-.42, -.37, -.30, -.20, 0, .15, .30, .43, .50)], .036, BRASS, 12); [g.tube([q(t - .02), q(t + .02)], .046, pale, 12) for t in (-L * .41, L * .49)]; [g.tube([q(t), q(t + e)], .028, C('#1c1a2e'), 10) for t, e in ((-L * .42 - .004, .003), (L * .50 + .002, .003))]; g.tube([q(-.04), q(.04)], .058, pale, 14)
    round_(r, .026, BRASS); round_(r * .93, .008, pale); [g.tube([P(t, r * .93), P(t, r * (1.0 if i % 3 else 1.05))], .005 if i % 3 else .010, pale, 4) for i, t in enumerate(np.arange(36) * TAU / 36)]; [g.tube([P(t, k * r) for k in (.05, .2, .5, .8, 1.)], .013, BRASS, 6) for t in (0, math.pi)]; round_(r * .56, .013, BRASS, 0, r * .37, 37)      # the path the sun takes, which goes round something else entirely
    for t, k in ((.35, .74), (.95, .60), (2.35, .70), (2.80, .56), (3.75, .72), (4.35, .66), (5.05, .74), (5.80, .64)):
        p = P(t, r * k); e = b * .062 + a * .020; f = a * .022 - b * .007; g.add([p - e * .35, p + f, p + e, p - f], [(0, 1, 2, 3), (3, 2, 1, 0)], C('#fbe9b0'), var=0, blotch=0); g.tube([P(t, r * k), P(t, r * .93)], .005, pale, 3)             # the stars, on stalks
    foot = P(-math.pi / 2, r); g.box((x, foot[1], .045), (.96, .40, .09), WOOD, .02, cell=.3); g.box((x, foot[1], (foot[2] + .05) / 2), (.26, .20, foot[2] + .01), WOOD * .9, .03, cell=.3); [g.tube([(x + s_ * .42, foot[1], .07), tuple(P(-math.pi / 2 + s_ * .42, r))], .030, WOOD, 7) for s_ in (-1, 1)]; g.colbox((x, foot[1] - .04, 1.1), (1.9, .32, 2.2))      # (nobody walks through the sky)
def cage(g, x, y, z, r=.2, h=None, top=None, col=SAFF, door=True):
    h = r * 1.9 if h is None else h; g.lathe([(r * .6, 0), (r, .02), (r * 1.04, .05), (r, .06), (.001, .055)], col * .9, 14, (x, y, z)); n = 14
    for k in range(n):
        a = k / n * TAU
        if door and abs(((a - 4.71 + math.pi) % TAU) - math.pi) < .42: continue
        g.tube([(x + r * .97 * math.cos(a) * q, y + r * .97 * math.sin(a) * q, z + .05 + b) for q, b in ((1, 0), (1, h * .6), (.8, h * .86), (.45, h * 1.02), (.05, h * 1.08))], .006, col, 3, cap=False)
    g.tube([(x + r * math.cos(a), y + r * math.sin(a), z + .05 + h * .6) for a in np.linspace(0, TAU, 21)], .008, col, 4, cap=False); g.tube([(x, y, z + h * 1.1), (x, y, top if top is not None else z + h * 1.1 + .1)], .008, DARKW, 4); g.tube([(x - r * .8, y, z + h * .42), (x + r * .8, y, z + h * .42)], .008, WOOD, 4)
def toyboat(g, x, y, z, s=1., col=C('#b5523e'), rz=0):
    with g.at(x, y, z, rz=rz, sc=s): g.grid(lambda u, v: [(u - .5) * .30, (v - .5) * .11 * math.sin(math.pi * min(1, max(0, u * .94 + .03))) ** .6, .05 * abs(2 * v - 1) ** 1.6 + .03 * abs(2 * u - 1) ** 2], 10, 6, col, both=True, var=0); g.tube([(0, 0, .01), (0, 0, .26)], .006, WOOD, 4); g.add([(0, .004, .06), (.13, .004, .07), (0, .004, .25)], [(0, 1, 2), (2, 1, 0)], CREAM, var=0); g.add([(-.004, .004, .08), (-.004, .004, .22), (-.09, .004, .08)], [(0, 1, 2), (2, 1, 0)], CREAM * .94, var=0)
def scribble(g, x, z, w, h, what, seed_=0):
    """A child's drawing, pinned up."""
    g.add([(x - w / 2, -.012, z - h / 2), (x + w / 2, -.012, z - h / 2), (x + w / 2, -.018, z + h / 2), (x - w / 2, -.018, z + h / 2)], [(0, 1, 2, 3)], mix(CREAM, C('#d8c090'), .2 * (seed_ % 3)), var=0); g.blob((x, -.025, z + h / 2 - .012), .012, MADDER, 1, 0); y = -.024
    q = lambda P, c, t=.008: g.tube([(x + a * w, y, z + b * h) for a, b in P], t, c, 3, cap=False); O = lambda cx, cy, r, c, t=.008, n=12: q([(cx + r * math.cos(k), cy + r * math.sin(k) * w / h) for k in np.linspace(0, TAU, n)], c, t); B_, R__, G_, Y_, K_ = C('#33609a'), C('#c2402f'), C('#4f8a4a'), C('#e0a030'), C('#3a2a34')
    if what == 'sun': O(0, .05, .17, Y_, .012); [q([(.22 * math.cos(a), .05 + .22 * math.sin(a) * w / h), (.33 * math.cos(a), .05 + .33 * math.sin(a) * w / h)], Y_) for a in np.arange(9) * TAU / 9]; q([(-.06, .02), (0, -.02), (.06, .02)], K_)
    elif what == 'house': q([(-.25, -.35), (-.25, .05), (0, .35), (.25, .05), (.25, -.35), (-.25, -.35)], R__, .010); q([(-.06, -.35), (-.06, -.1), (.06, -.1), (.06, -.35)], B_)
    elif what == 'cat': O(0, .12, .15, K_, .009); q([(-.14, .22), (-.12, .40), (-.03, .27)], K_); q([(.14, .22), (.12, .40), (.03, .27)], K_); q([(-.1, -.02), (-.2, -.36), (.2, -.36), (.1, -.02)], K_, .009); q([(.2, -.34), (.38, -.2), (.34, .05)], K_)
    elif what == 'boat': q([(-.32, -.1), (-.2, -.28), (.2, -.28), (.32, -.1), (-.32, -.1)], R__, .010); q([(0, -.1), (0, .36), (.24, 0), (0, 0)], K_); q([(-.42, -.32), (-.28, -.38), (-.12, -.32), (.04, -.38), (.2, -.32), (.36, -.38), (.44, -.33)], B_, .010)
    elif what == 'man': O(0, .26, .10, K_, .009); q([(0, .12), (0, -.14)], B_, .014); q([(-.2, .1), (0, .02), (.2, .1)], K_); q([(-.14, -.38), (0, -.14), (.14, -.38)], K_)
    elif what == 'goat': q([(-.25, .02), (.2, .02), (.2, -.16), (-.25, -.16), (-.25, .02)], K_, .010); [q([(a, -.16), (a, -.38)], K_) for a in (-.22, -.1, .08, .18)]; O(.30, .16, .09, K_, .009); q([(.27, .26), (.2, .40)], K_); q([(.34, .26), (.34, .40)], K_); q([(-.25, .0), (-.34, .12)], K_)
    elif what == 'flower': q([(0, -.38), (0, .02)], G_, .010); [O(.13 * math.cos(a), .14 + .13 * math.sin(a) * w / h, .07, R__) for a in np.arange(5) * TAU / 5]; O(0, .14, .06, Y_, .012)
    else: O(0, -.05, .30, G_, .010); O(0, .22, .09, G_, .010); [q([(a, b), (a * 1.35, b * 1.5 + .03)], G_, .010) for a, b in ((-.26, .08), (.26, .08), (-.24, -.24), (.24, -.24))]

# ---------------------------------------------------------------- light
def lights(objs, kind, rooms, samples):
    """Bake what one kind of light does, bounces included, and hand back one number per point."""
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.cycles.max_bounces = 3; sc.cycles.diffuse_bounces = 3; sc.cycles.sample_clamp_indirect = 3.
    sc.world = sc.world or bpy.data.worlds.new('w'); sc.world.use_nodes = True; bg = next(n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'); keep = bg.inputs[1].default_value; bg.inputs[1].default_value = 0.; made = []
    for i, r in enumerate(rooms):
        if kind == 'lamp':
            for j, (x, y, z, k) in enumerate(r.s.lamps + r.f.lamps): h = j in getattr(r.s, 'hung', ()); d = bpy.data.lights.new('l', 'POINT'); d.energy = (62 if h else 34) * k; d.shadow_soft_size = .10; d.color = (1, 1, 1); o = bpy.data.objects.new('l', d); o.location = (x + i * 40, y, z - (.26 if h else 0)); made.append(o)
        else:
            f = bpy.data.lights.new('l', 'AREA'); f.shape = 'RECTANGLE'; f.size, f.size_y = r.W * .9, r.H * .8; f.energy = 20 * r.W * r.H; o = bpy.data.objects.new('l', f); o.rotation_euler = Vector((0, 1, -.10)).to_track_quat('-Z', 'Y').to_euler(); o.location = (i * 40, -r.L + .3, r.H * .60); made.append(o)          # and a little from where you are sitting, as on any stage
            for p, n, w, h in r.bake: d = bpy.data.lights.new('l', 'AREA'); d.shape = 'RECTANGLE'; d.size, d.size_y = w * .9, h * .85; d.energy = 95 * w * h; o = bpy.data.objects.new('l', d); o.rotation_euler = Vector((float(n[0]), float(n[1]), float(n[2]) - .12)).to_track_quat('-Z', 'Y').to_euler(); o.location = (float(p[0]) + float(n[0]) * .05 + i * 40, float(p[1]) + float(n[1]) * .05, float(p[2])); made.append(o)
    [bpy.context.collection.objects.link(o) for o in made]; out = []; sc.render.bake.target = 'VERTEX_COLORS'
    for ob in objs:
        me = ob.data; a = me.color_attributes.new('L', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a
        for o in sc.objects: o.select_set(o == ob)
        bpy.context.view_layer.objects.active = ob; bpy.ops.object.bake(type='DIFFUSE', pass_filter={'DIRECT', 'INDIRECT'}); n = len(me.vertices); q = np.empty(n * 4, np.float32); me.color_attributes['L'].data.foreach_get('color', q); out.append(np.maximum(0, q.reshape(n, 4)[:, 0])); me.color_attributes.remove(me.color_attributes['L']); me.color_attributes.active_color = me.color_attributes['Col']
    [bpy.data.objects.remove(o) for o in made]; bg.inputs[1].default_value = keep; return out

def part(r, name, x, y, z=0, rz=0, loose=True):
    """Something that moves by itself. Build it round its own pivot; the light it was baked in is the light where it stands."""
    g = Geo(f'm_{r.name}_{name}'); r.extra = getattr(r, 'extra', []) + [g]; r.f.mark('m_' + name, x, y, z, rz); g.pivot = (x, y, z); g.loose = loose; return g

def finish(rooms, fast=False, only_look=None):
    """Bake, then one file per room, so that nobody has to download a house they haven't knocked at."""
    t = time.time(); objs, lay = [], []
    for i, r in enumerate(rooms):
        for g in [r.s, r.f] + (r.leaf if r.door else []) + getattr(r, 'extra', []):
            if not g.n: continue
            o = to_object(g, .0); leaf = g.name[0] == 'x'; o.location = (i * 40 + g.pivot[0], g.pivot[1], g.pivot[2]) if hasattr(g, 'pivot') else (i * 40 + (r.door[0] + (r.door[1] / 2 if g.name[1] == 'r' else -r.door[1] / 2) if leaf and g.name[1] in 'lr' else r.more['door2'][0] + (r.door[1] / 2 if g.name[1] == 'q' else -r.door[1] / 2) if leaf else 0), -(r.D + 1.) if g in getattr(r, 'extra', []) else 0, 0); objs.append(o); lay.append(r)
            if getattr(g, 'loose', 0): o.visible_shadow = o.visible_diffuse = False             # it won't always be here: leave no shade behind
    bpy.context.view_layer.update(); print('  laid out', round(time.time() - t, 1), 's,', sum(len(o.data.vertices) for o in objs), 'points')
    bake_ao(objs, 1.5, 12 if fast else 48, '#6b4a58', .66); print('  shade', round(time.time() - t, 1)); L = lights(objs, 'lamp', rooms, 12 if fast else 72); print('  lamps', round(time.time() - t, 1)); W_ = lights(objs, 'win', rooms, 12 if fast else 72); print('  windows', round(time.time() - t, 1))
    for o, l, w in zip(objs, L, W_):
        me = o.data; n = len(me.vertices); c = np.empty(n * 4, np.float32); me.color_attributes['Col'].data.foreach_get('color_srgb', c); c = c.reshape(n, 4); c[:, 3] = 1 - np.exp(-l * .62); c[:, 3] = np.minimum(c[:, 3], .99); g = np.empty(len(me.loops) * 2, np.float32); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); me.uv_layers['SwayGlow'].data.foreach_get('uv', g); g = g.reshape(-1, 2); gl = 1 - g[:, 1]
        G_ = next(q for r in rooms for q in [r.s, r.f] + (r.leaf if r.door else []) + getattr(r, 'extra', []) if q.name == o.name); raw = np.concatenate(G_.Col); gl_ = np.concatenate(G_.Gl); assert len(raw) == n; fire = (gl_ > .95) & (raw[:, 2] < .85); c[fire, 3] = 1.; c[(gl_ > .3) & ~fire, 3] = 0.; keep_ = gl_ > .3; c[keep_, :3] = raw[keep_]          # what burns has alpha 1; what glows because the day is behind it has 0. Neither is shaded
        me.color_attributes['Col'].data.foreach_set('color_srgb', c.ravel()); g[:, 0] = (1 - np.exp(-w * 1.05))[li]; me.uv_layers['SwayGlow'].data.foreach_set('uv', g.ravel())
    for i, r in enumerate(rooms):
        mine = [o for o, q in zip(objs, lay) if q is r]
        for o in mine: o.location = (0, 0, 0)
        away = [o for o in objs if o not in mine]; [bpy.context.collection.objects.unlink(o) for o in away]; so = collider(r.f); so.name = 'solid'; export('home-' + r.name, mine + [so]); bpy.data.objects.remove(so); [bpy.context.collection.objects.link(o) for o in away]; p = os.path.join(ASSETS, f'home-{r.name}.model.json'); d = json.load(open(p))
        d['info'] = dict(W=r.W, D=r.D, H=r.H, door=[round(float(q), 3) for q in r.door[:3]] if r.door else None, panes=r.panes, lamps=[[round(float(x), 3), round(float(z), 3), round(float(-y), 3), round(float(k), 2)] for x, y, z, k in r.s.lamps + r.f.lamps], spots={k: [round(float(q), 3) for q in v] for k, v in {**r.s.pts, **r.f.pts}.items()}, **getattr(r, 'more', {})); json.dump(d, open(p, 'w'), separators=(',', ':'))
    print('  rooms done', round(time.time() - t, 1), 's')

def netting(g, x, y, z, w, h, sag=.3, n=13, m=8, col=C('#a88f62')):
    """A net, which is mostly holes."""
    P = lambda u, v: (x + (u - .5) * w, y - .10 * math.sin(u * math.pi) - .03 * v, z - sag * math.sin(u * math.pi) * (.4 + .6 * v) - v * h)
    for k in range(-m, n + 1):
        for s_ in (1, -1):
            L = [(u, v) for u, v in (((k + s_ * j + (0 if s_ > 0 else m)) / n, j / m) for j in range(m + 1)) if -.001 <= u <= 1.001]
            if len(L) > 1: g.tube([P(*q) for q in L], .0055, col, 3, cap=False)
    g.tube([P(u, 0) for u in np.linspace(0, 1, 13)], .014, col, 5); [g.blob(np.array(P((i + .5) / 6, 1)) - [0, .02, .02], .045, C('#d8c48a') if i % 2 else MADDER, 1, .03) for i in range(6)]
