"""The old town, which everybody calls the Pocket, because everything ends up in it.

A small walled quarter at the top of the stair street. One gate, one crooked lane with cloth over it,
one yard round a well where people actually live, one garden behind a plain door, and the roofs.
The gate, the lane, the stairs and the sea are in one straight line: from inside you can always see
a slice of blue. Everything here is on foot, on purpose: the walls can be walked all the way round.

Heights: G0 is the gate and the lower lane (level with the square), G1 the upper lane, G2 the yard.
"""
from kit import *
import kit
from town import flags, steps, stall, T, S
G0, G1, G2, WK = T, 5.96, 6.72, 10.4                                    # WK: the walk along the top of the wall
PL = [WHITE, CHALK, PINK, APRI, SKYW, C('#f0dcc0'), C('#e6d8d2')]
Z_ = math.pi / 2; FACE = dict(S=0, E=Z_, N=math.pi, W=-Z_)

_rawshan = rawshan
def rawshan(g, x, z, w=1.9, h=2.5, d=.75, y=0, *a, **k): _rawshan(g, x, z, w, h, d, y, *a, **k); g.colbox((x, y - d / 2, z + h / 2), (w, d, h))          # in here the streets are narrow enough for a camera to end up inside somebody's bay window
def face(g, side, x, y, z):
    """Stand in front of a wall that looks `side`: local x runs along it, -y comes out of it."""
    return g.at(x, y, z, rz=FACE[side])

def roofwalls(g, x0, x1, y0, y1, z, col, gaps={}, sides='SNEW', style=1, h=.5, t=.24):
    """A low wall round a roof, with openings where you are meant to go through."""
    for s in sides:
        a, b = (x0, x1) if s in 'SN' else (y0 + t, y1 - t); cut = sorted(gaps.get(s, [])); runs = []; p = a
        for u, v in cut: runs.append((p, u)); p = v
        runs.append((p, b))
        for u, v in runs:
            u, v = max(u, a), min(v, b)
            if v - u < .3: continue
            m, L = (u + v) / 2, v - u; c, d = ((m, (y0 + t / 2) if s == 'S' else (y1 - t / 2)), (L, t)) if s in 'SN' else (((x0 + t / 2) if s == 'W' else (x1 - t / 2), m), (t, L))
            g.box((*c, z + h / 2), (*d, h), col, .04, cell=1.2); g.colbox((*c, z + .27), (max(d[0], .28), max(d[1], .28), .54))
            if style is None: continue
            n = max(1, int(L / .8)); w = L / n
            for i in range(n):
                q = u + w * (i + .5); r = w * .38; P = [(q - r, z + h), (q + r, z + h), (q + r * .8, z + h + .18), (q, z + h + .36), (q - r * .8, z + h + .18)] if style == 1 else [(q - r, z + h), (q + r, z + h), (q + r, z + h + .12), (q + r * .55, z + h + .12), (q + r * .55, z + h + .24), (q + r * .2, z + h + .24), (q + r * .2, z + h + .34), (q - r * .2, z + h + .34), (q - r * .2, z + h + .24), (q - r * .55, z + h + .24), (q - r * .55, z + h + .12), (q - r, z + h + .12)]
                with (g.at() if s in 'SN' else g.at(c[0], 0, 0, rz=Z_)):
                    if s in 'SN': g.prism(P, c[1] - t / 2, c[1] + t / 2, col, mix(col, WHITE, .4))
                    else: g.prism(P, -t / 2, t / 2, col, mix(col, WHITE, .4))

def block(g, x0, x1, y0, y1, zb, zr, col, gaps={}, sides='SNEW', style=1, roof=True):
    col = wall(col); cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0; g.box((cx, cy, zr - .16), (w + .10, d + .10, .09), mix(col, WHITE, .3), .02, cell=3.); g.box((cx, cy, (zb - .8 + zr) / 2), (w, d, zr - zb + .8), col, .08, cell=.95, blotch=.045); g.colbox((cx, cy, (zr - 1) / 2), (w, d, zr + 1))
    g.box((cx, cy, zb + .16), (w + .10, d + .10, .5), mix(col, STONE, .5), .05, cell=2.)
    if roof: rc = mix(mix(col, SAND, .45), CORAL, .12); g.grid(lambda u, v: [x0 + .2 + (w - .4) * u, y0 + .2 + (d - .4) * v, zr + .015], max(3, int(w / .9)), max(3, int(d / .9)), lambda u, v: mix(rc, WHITE, .2 * float(noise3([x0 + w * u, y0 + d * v, zr], .7, 2))), var=0); roofwalls(g, x0, x1, y0, y1, zr, col, gaps, sides, style)

def bare(g, x, z, y=0, n=8): coralstone(g, x, z, y, n)

def merlons(g, x0, x1, z, y, col, h=.62, step=1.05, t=.34):
    """Teeth along the outside of a wall, on a low kerb. Runs along local x."""
    L = x1 - x0; g.box(((x0 + x1) / 2, y, z + .22), (L, t, .44), col, .05, cell=1.3); n = max(1, round(L / step)); w = L / n
    for i in range(n):
        q = x0 + w * (i + .5); r = w * .33; g.prism([(q - r, z + .42), (q + r, z + .42), (q + r, z + .42 + h * .55), (q + r * .55, z + .42 + h * .86), (q, z + .42 + h), (q - r * .55, z + .42 + h * .86), (q - r, z + .42 + h * .55)], y - t / 2, y + t / 2, col, mix(col, WHITE, .45))
    g.colbox(((x0 + x1) / 2, y, z + .5), (L, t, 1.0))

def curtain(g, x0, x1, y0, y1, out, col=None, zt=WK, zb=2., gap=None):
    """A length of town wall you can walk along. `out` is the side that looks away from the town."""
    col = mix(CHALK, SAND, .32) if col is None else col; cx, cy, w, d = (x0 + x1) / 2, (y0 + y1) / 2, x1 - x0, y1 - y0
    g.box((cx, cy, (zb + zt) / 2), (w, d, zt - zb), col, .06, cell=1.25, blotch=.07); g.colbox((cx, cy, (zb + zt) / 2), (w, d, zt - zb)); floorplan(FL, (x0, x1), (y0, y1), zt + .03, 'brick', tint=(1.06, 1.05, 1.02)); flags(SC, x0, x1, y0, y1, zt + .02, .8, (C('#d8c8ab'), C('#cdbb9c'), C('#e0d2b8')))
    along = out in 'SN'
    with (g.at() if along else g.at(x0 if out == 'W' else x1, 0, 0, rz=Z_)):
        if along: [merlons(g, a, b, zt, y0 + .17 if out == 'S' else y1 - .17, col) for a, b in ([(x0, gap[0]), (gap[1], x1)] if gap else [(x0, x1)])]
        else: merlons(g, y0, y1, zt, -.17 if out == 'W' else .17, col)

def tower(g, x, y, r, zb, zt, col, teeth=9, skirt=.35):
    P = [(r + skirt, zb), (r + skirt * .4, zb + 1.6), (r, zb + 3), (r, zt - .5), (r + .14, zt - .4), (r + .14, zt + .42)]; g.lathe([(a, b) for a, b in P], np.array([mix(col, STONE, .5), col, col, col, mix(col, WHITE, .3), mix(col, WHITE, .3)]), 26, (x, y, 0)); g.lathe([(0.01, zt), (r + .14, zt)][::-1], mix(col, SAND, .3), 26, (x, y, 0)); g.lathe([(r - .22, zt), (r - .22, zt + .42), (r + .14, zt + .42)], mix(col, WHITE, .3), 26, (x, y, 0))
    n = 14; g.solid([[x + (r + .1) * math.cos(t), y + (r + .1) * math.sin(t), z] for z in (zb, zt) for t in np.arange(n) * TAU / n] + [[x, y, zt]], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [(n + i, n + (i + 1) % n, 2 * n) for i in range(n)])
    for i in range(teeth):
        a = i / teeth * TAU
        with g.at(x + (r - .04) * math.cos(a), y + (r - .04) * math.sin(a), zt, rz=a + Z_): g.prism([(-.3, .42), (.3, .42), (.3, .78), (.17, .98), (0, 1.08), (-.17, .98), (-.3, .78)], -.17, .17, col, mix(col, WHITE, .45))

def archwall(g, x0, x1, z0, z1, w, h, y0, y1, col, inner=None, cx=0., pointed=.3, solid=True, out=False):
    """A thick wall with an arched way through it. (out: whether the light gets at the inside of the arch. In a gate it shouldn't)"""
    A = arch(w, h, 16, pointed, cx, z0)[1:]; A = A[1:]; inner = col if inner is None else inner; A = [(cx + w / 2, z0)] + A + [(cx - w / 2, z0)]
    for y, sg in ((y0, 1), (y1, -1)):
        for a, b in ((x0, cx - w / 2), (cx + w / 2, x1)):
            n, m = max(1, round((b - a) / .9)), max(1, round((z1 - z0) / .9)); v = [[a + (b - a) * i / n, y, z0 + (z1 - z0) * j / m] for i in range(n + 1) for j in range(m + 1)]; f = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1)[::sg] for i in range(n) for j in range(m)]; g.add(v, f, col, blotch=.06)
        for (a, za), (b, zb) in zip(A[1:-1], A[2:-1]): v = [[b, y, zb], [a, y, za], [a, y, z1], [b, y, z1]]; g.add(v, [(0, 1, 2, 3)[::sg]], col, var=0, blotch=.06)
    for (a, za), (b, zb) in zip(A[:-1], A[1:]): g.add([[a, y0, za], [b, y0, zb], [b, y1, zb], [a, y1, za]], [(0, 1, 2, 3) if out else (3, 2, 1, 0)], inner, var=.02)
    if solid:
        for a, b in ((x0, cx - w / 2), (cx + w / 2, x1)): g.colbox(((a + b) / 2, (y0 + y1) / 2, (z0 + z1) / 2), (b - a, y1 - y0, z1 - z0))
        g.colbox((cx, (y0 + y1) / 2, (z0 + h + z1) / 2), (w, y1 - y0, z1 - z0 - h))

def canopy(g, x0, x1, y0, y1, z, col, col2=None, sag=.42, along='x', ropes=True):
    """Cloth stretched across the lane from roof to roof. From below, shade; from above, a drum."""
    col = mix(col, C('#a88060'), .12); col2 = mix(col, C('#f0dcb0'), .62) if col2 is None else col2; W, D = x1 - x0, y1 - y0
    def f(u, v): e = 4 * u * (1 - u) if along == 'x' else 4 * v * (1 - v); o = 4 * v * (1 - v) if along == 'x' else 4 * u * (1 - u); return [x0 + W * u, y0 + D * v, z - sag * e * (.75 + .25 * o) + .05 * math.sin(u * 9 + v * 7)]
    fl = f if along == 'x' else (lambda u, v: f(v, u)); cloth(g, fl, 10, [(0, .08, col), (.08, .13, col2), (.13, .17, col), (.17, .19, col2), (.19, .81, col), (.81, .83, col2), (.83, .87, col), (.87, .92, col2), (.92, 1, col)], lambda u, v: .16 * 4 * u * (1 - u))
    if ropes:
        for u in (0, 1):
            for v in (0, 1): p = f(u, v); q = [p[0] + (-.5 if u == 0 else .5) * (along == 'x'), p[1] + (-.5 if v == 0 else .5) * (along == 'y'), p[2] + .22]; g.tube([p, q], .018, PALEW, 4, cap=False)
    a, b = g.xf([[x0, y1, z], [x1, y0, z]]); g.awn.append([round(float(q), 2) for q in (a[0], -a[1], b[0], -b[1], a[2] - sag * .5, b[2] - sag * .5)])
def balcony(g, x, z, w=1.7, d=1.05, col=SEAG, y=0, cloth=None, h=2.15):
    """An open one of carved wood, with a tall lit doorway behind, for somebody to lean out of and disagree."""
    col = mix(col, WOOD, .45); dk = mix(col, DEEP, .35); lt = mix(col, WHITE, .2); pane(g, keel(w * .72, h, 10, x, z), y - .015); alfiz(g, w * .72, h, y, mix(LIME, SAND, .3), x, z, .16, .08, tile=LAPIS); g.box((x, y - d / 2, z - .07), (w, d, .16), dk, .03); g.colbox((x, y - d / 2, z - .07), (w, d, .16)); g.colbox((x, y - d + .05, z + .4), (w, .1, .8)); g.lamp(x, y - .06, z + h - .22, .7)
    for s in (-1, 1): g.prism([(x + s * (w / 2 - .22) - .06, z - .12), (x + s * (w / 2 - .22) + .06, z - .12), (x + s * (w / 2 - .22) + .06, z - .5), (x + s * (w / 2 - .22) - .06, z - .8)][::1], y - d * .55, y, dk)
    g.box((x, y - d + .05, z + .42), (w - .06, .05, .80), col, .01, cell=9); n = 4
    for i in range(n):                                                         # four carved panels: a star in each, cut through
        a, b, r = x - w / 2 + .06 + (w - .12) * (i + .5) / n, z + .44, (w - .12) / n * .40; g.box((a, y - d + .015, b), (r * 2.15, .03, .62), lt, .01, cell=9)
        for t in (0, TAU / 8): g.add([(a + r * .86 * math.cos(t + k * TAU / 4), y - d - .006 - .003 * (t > 0), b + r * .86 * math.sin(t + k * TAU / 4)) for k in range(4)], [(0, 1, 2, 3)], dk * .8, var=0, blotch=0)
        g.add([(a + r * .3 * math.cos(k * TAU / 4), y - d - .014, b + r * .3 * math.sin(k * TAU / 4)) for k in range(4)], [(0, 1, 2, 3)], GOLD, var=0, blotch=0)
    for s in (-1, 1): g.box((x + s * (w / 2 - .03), y - d / 2, z + .42), (.05, d - .06, .80), col, .01, cell=9); g.box((x + s * (w / 2 - .05), y - d / 2, z + .87), (.09, d, .08), dk, .02); g.box((x + s * (w / 2 - .05), y - d + .05, z + .46), (.10, .10, .94), dk, .02, cell=9); g.blob((x + s * (w / 2 - .05), y - d + .05, z + .99), .07, GOLD, 1, 0)
    g.box((x, y - d + .05, z + .87), (w, .1, .08), dk, .02)
    if cloth is not None: c = mix(cloth, C('#a88060'), .12); q = w * .36; kit.cloth(g, lambda u, v: [x + (u - .5) * q, y - d - .03 - .02 * math.sin(u * 9), z + .92 - v * .70], 5, [(0, .72, c), (.72, .78, SAFF), (.78, .90, c), (.90, 1, SAFF)], lambda u, v: .3 * v)
def disc(g, x, y, z, r, col, seg=14, d=.05):
    """A round thing hanging flat on a wall, looking out of it."""
    a = np.arange(seg) * TAU / seg; g.prism([(x + r * math.cos(t), z + r * math.sin(t)) for t in a], y - d, y, col, mix(col, DARKW, .3))

def shop(g, w=2.5, col=MADDER, h=2.55, aw=True, glowk=.75, base=.5, d=.82, col2=WHITE):
    """A cupboard with a person in it: a raised platform in front of a deep painted niche."""
    P = np.array(arch(w, h, 12, .30, 0, base - .02)); c = np.array([mix(C('#b98262'), C('#6e4650'), float(np.clip((b - base) / h, 0, 1))) for a, b in P]); g.add(np.c_[P[:, 0], np.full(len(P), -.012), P[:, 1]], [tuple(range(len(P)))], c, glow=glowk, var=0, blotch=.1); frame(g, w, h, 0, mix(LIME, SAND, .2), 0, base, .14, .09, .30)
    g.box((0, -d / 2, base / 2), (w + .3, d, base), mix(STONE, WHITE, .35), .05, cell=.7, solid=True); g.box((0, -d / 2, base + .02), (w + .36, d + .06, .07), PALEW, .02, cell=.7); g.lamp(0, -.6, base + 1.6, .8)
    for z in (1.42, 1.95): g.box((0, -.10, z), (w * (.92 if z < 1.6 else .84), .2, .045), WOOD, .01, cell=9)
    if aw: awning(g, 0, 0, base + h + .42, w + .5, 1.25, .42, col, col2, 7, .06, poles=False)

def stack(g, x, y, z, a=0, hi=2, fill=None):
    for i, (dx, dy, k) in enumerate([(0, 0, 0), (1.12, .1, 0), (.06, .04, 1)][:hi + 1]): crate(g, x + dx * math.cos(a) - dy * math.sin(a), y + dx * math.sin(a) + dy * math.cos(a), z + k * .82, 1.02, mix(PALEW, WOOD, R(.1, .6)), a + R(-.08, .08), fill if i > 0 else None)
    g.colbox((x, y, z + .82), (1.0, 1.0, 1.64)); g.colbox((x + 1.12 * math.cos(a), y + 1.12 * math.sin(a), z + .41), (1.0, 1.0, .82))

def vine(g, P, r=.55, col=LEAF, flower=C('#d8437a'), n=46, size=.24):
    """Bougainvillea: goes where it likes."""
    for p in P: leaves(g, p, (r * R(.8, 1.2), r * R(.35, .5), r * R(.7, 1.1)), col, n, size, flower)

def rugflat(g, x, y, z, w, h, a, b, c, rz=0):
    long_ = w >= h; W_, H_ = (h, w) if long_ else (w, h); nu = 21; nv = int(nu * H_ / W_ * .8) | 1; k = kilim(nu, nv, a, b, c, max(1, round(H_ / W_ * 1.6)))
    f = lambda u, v: [(u - .5) * w, (v - .5) * h, .03 + .010 * math.sin(u * 11 + v * 7)]
    with g.at(x, y, z, rz=rz): weave(g, f, nv, nu, lambda i, j: k(j, i)) if long_ else weave(g, f, nu, nv, k)

# ---------------------------------------------------------------- the goods. Every one of them came off a ship
@own
def clocks(g):
    """Ways of asking what time it is: the stars, the sand, the sun and an elephant."""
    B1, B2 = C('#cf9a3f'), C('#a87438'); D = [(-.86, 2.35, .25, B1), (-.27, 2.52, .30, B2), (.37, 2.36, .25, C('#9fb0a4')), (.90, 2.42, .2, B1), (-.98, 1.66, .15, B2), (1.0, 1.68, .15, B1)]
    for i, (x, z, r, c) in enumerate(D):                                       # astrolabes, on hooks
        disc(g, x, -.03, z, r, mix(c, DARKW, .25), 20); disc(g, x, -.055, z, r * .90, mix(c, WHITE, .28), 20, d=.01); g.tube([(x + r * .84 * math.cos(q), -.07, z + r * .84 * math.sin(q)) for q in np.linspace(0, TAU, 21)], .010, mix(c, DARKW, .45), 3, cap=False)
        a = i * 2.1; o = np.array([x + r * .26 * math.cos(a), z + r * .26 * math.sin(a)]); g.tube([(o[0] + r * .50 * math.cos(q), -.075, o[1] + r * .50 * math.sin(q)) for q in np.linspace(0, TAU, 17)], .013, mix(c, DARKW, .3), 3, cap=False); b = i * 1.3 + .5; e = np.array([math.cos(b), math.sin(b)]) * r * .92; g.tube([(x - e[0], -.09, z - e[1]), (x + e[0], -.09, z + e[1])], [.022, .022], mix(c, DARKW, .15), 4)
        for k in range(7): q = k * 2.4 + i; rr = r * (.25 + .5 * ((k * .37) % 1)); g.add([(x + rr * math.cos(q) + dx, -.08, z + rr * math.sin(q) + dz) for dx, dz in ((-.014, 0), (0, -.014), (.014, 0), (0, .014))], [(0, 1, 2, 3)], C('#2b5a92'), var=0)
        g.tube([(x + .035 * math.cos(q), -.05, z + r + .03 + .035 * math.sin(q)) for q in np.linspace(0, TAU, 9)], .009, c, 3, cap=False)
    for x, s in ((-.52, 1.25), (-.12, .95), (.22, 1.4), (.62, 1.1)):           # hourglasses, all running at their own speed
        g.lathe([(.09 * s, 0), (.09 * s, .02), (.075 * s, .03), (.012, .11 * s), (.075 * s, .19 * s), (.09 * s, .2 * s), (.09 * s, .22 * s)], np.array([WOOD, WOOD, C('#e8c98a'), C('#f0dcae'), C('#cfe6e6'), WOOD, WOOD]), 10, (x, -.11, 1.445)); [g.tube([(x + .082 * s * math.cos(q), -.11 + .082 * s * math.sin(q), 1.45), (x + .082 * s * math.cos(q), -.11 + .082 * s * math.sin(q), 1.445 + .21 * s)], .007, WOOD, 3) for q in (.5, 2.1, 3.7, 5.3)]
    with g.at(-.66, -.46, .57, rz=.5):                                         # the elephant. Every half hour, in theory, something happens
        e = C('#7f8aa6'); g.box((0, .02, .03), (.40, .62, .06), WOOD, .02); [g.tube([(a * .10, b, .06), (a * .10, b, .26)], [.055, .06], e, 7) for a in (-1, 1) for b in (-.10, .16)]; g.blob((0, .04, .36), (.17, .24, .17), e, 2, .03); g.blob((0, -.24, .42), (.115, .12, .12), e, 2, .03); [g.blob((a * .13, -.19, .42), (.035, .09, .11), mix(e, C('#c98a8a'), .3), 1, .03) for a in (-1, 1)]
        g.tube([(0, -.33, .40), (0, -.41, .30), (0, -.42, .17), (0, -.47, .12)], [.055, .045, .035, .028], e, 7); [g.tube([(a * .055, -.32, .35), (a * .075, -.42, .31), (a * .06, -.47, .35)], [.016, .013, .004], WHITE, 5) for a in (-1, 1)]; [g.blob((a * .075, -.325, .455), .014, C('#241a2c'), 1, 0) for a in (-1, 1)]
        P_, K_ = crisp([(.187, -.11), (.186, -.065), (.182, .0), (.12, .10), (.02, .125)], [SAFF, MADDER, MADDER, MADDER]); g.lathe(P_, K_, 12, (0, .05, .43)); [g.tube([(a * .10, .05 + b * .10, .52), (a * .10, .05 + b * .10, .76)], .013, GOLD, 5) for a in (-1, 1) for b in (-1, 1)]; g.box((0, .05, .55), (.24, .24, .04), GOLD, .01); P_, K_ = crisp([(.17, .76), (.165, .79), (.15, .80), (.17, .87), (.13, .96), (.05, 1.03), (.022, 1.05), (.006, 1.12)], [GOLD, GOLD, GLAZE, GLAZE, GLAZE, GLAZE, GOLD]); g.lathe(P_, K_, 12, (0, .05, 0)); g.blob((0, .05, .62), (.04, .04, .06), MADDER, 1, .02); g.blob((0, .05, .70), .032, C('#dda277'), 1, 0)
    g.lathe([(.14, 0), (.17, .03), (.17, .16), (.12, .2), (.03, .24)], C('#4f8f9c'), 12, (1.0, -.5, .57)); g.lathe([(.2, 0), (.215, .015), (.03, .02)], C('#e4d2a8'), 16, (.42, -.52, .58))                                      # a jar that drips, and a plate
def weather(g):
    K = ['#3f93b4', '#9fd0da', '#c8687a', '#e3b04e', '#5fa88a', '#5f6fae', '#ece2c8']
    def bottle(x, y, z, s, c, gl=0.): c = C(c); g.lathe([(.05 * s, 0), (.10 * s, .02 * s), (.115 * s, .12 * s), (.09 * s, .22 * s), (.035 * s, .27 * s), (.03 * s, .36 * s), (.042 * s, .37 * s)], np.array([c * .7, c, mix(c, WHITE, .3), c, c * .9, c, mix(c, WHITE, .5)]), 9, (x, y, z), glow=gl); g.lathe([(.028 * s, .36 * s), (.034 * s, .42 * s), (0.01, .43 * s)], C('#b98a5a'), 7, (x, y, z))
    for i in range(8): bottle(-1.0 + i * .28, -.11, 1.445, R(.75, 1.05), pick(K), .35 if i % 3 == 0 else 0)
    for i in range(7): bottle(-.86 + i * .285, -.11, 1.975, R(.7, 1.0), pick(K), .35 if i % 3 == 1 else 0)
    for i, (x, s) in enumerate(((-1.05, 1.5), (-.72, 1.1), (.72, 1.25), (1.02, 1.7))): bottle(x, -.55, .56, s, K[(i * 2 + 1) % 7], .3 if i == 3 else 0)
    for i in range(5): x = -.95 + .47 * i; g.tube([(x, -1.02, 3.0), (x, -1.02, 2.72)], .006, DARKW, 3); bottle(x, -1.02, 2.34, .85, K[(i * 3) % 7], .5)
def birds(g):
    for i, (x, y, z, r) in enumerate(((-.9, -.55, .6, .24), (1.0, -.5, .6, .21), (-.62, -.3, 1.9, .2), (.05, -.34, 2.05, .24), (.72, -.3, 1.86, .19))):
        c = pick([SAFF, C('#c98a4a'), SEAG, C('#b5522e')]); g.lathe([(r, 0), (r * 1.06, .03), (r, .06)], c, 12, (x, y, z)); h = r * 1.5
        for k in range(10): a = k / 10 * TAU; P = [(x + r * .97 * math.cos(a) * q, y + r * .97 * math.sin(a) * q, z + .05 + b) for q, b in ((1, 0), (1, h * .7), (.75, h * 1.05), (.05, h * 1.3))]; g.tube(P, .008, c, 3, cap=False)
        g.blob((x, y, z + .13), (.055, .075, .06), pick([C('#f0d060'), C('#7fc0a8'), C('#e88a6a'), WHITE]), 1, .05); g.blob((x, y - .06, z + .20), .04, pick([C('#f0d060'), C('#7fc0a8'), C('#e88a6a')]), 1, .03); z > 1.5 and g.tube([(x, y, z + h * 1.3), (x, y, 2.75)], .007, DARKW, 3)
    basket(g, .62, -.55, .57, .15, .14, C('#d9b45a'))
def sweets(g):
    for i, (x, c, n) in enumerate(((-.95, '#e8a8b0', 4), (-.48, '#d99a4a', 4), (.5, '#cfe0a8', 4), (.98, '#f3e6c8', 4))):
        g.lathe([(.01, 0), (.2, 0), (.23, .03), (.21, .035)], C('#e6c05a'), 14, (x, -.5, .57)); pyramid(g, x, -.5, .59, .3, C(c), n, .042)
    for i in range(7): g.lathe([(.07, 0), (.085, .06), (.085, .2), (.06, .24), (.065, .27)], mix(pick([C('#d9862f'), C('#b5522e'), C('#e8c060'), C('#8a3a4a')]), WHITE, R(0, .2)), 9, (-.9 + i * .3, -.11, 1.445));
    for i in range(6): g.lathe([(.06, 0), (.08, .05), (.075, .18), (.05, .22)], pick([C('#d9862f'), C('#e8d8b0'), C('#7a9a58')]), 9, (-.8 + i * .32, -.11, 1.975))
    for i in range(9): x = -1.0 + i * .25; g.tube([(x, -1.0, 2.98), (x, -1.0, 2.86)], .006, DARKW, 3); g.tube([(x, -1.0, 2.86), (x + .02, -1.0, 2.62), (x, -1.0, 2.40)], [.03, .042, .02], mix(C('#8a3f2a'), C('#d08a3a'), R()), 6, sway=.12)
def skeins(g, a, b, z, n=9):
    """The dyer's wool, hung across the lane to dry."""
    a, b = np.array([*a, z], float), np.array([*b, z], float); g.tube([a, b], .035, WOOD, 6); d = (b - a) / np.linalg.norm(b - a); K = ['#c2483c', '#2d6f9a', '#eab03a', '#7a5a9a', '#4f9c8c', '#d8653a', '#c96a83', '#33508a', '#8fa052']
    for i in range(n):
        p = a + (b - a) * (i + .5) / n; c = C(K[i % 9]); L = R(.75, 1.05)
        for s in (-1, 1): q = np.array([d[1], -d[0], 0]) * .05 * s; g.tube([p + [0, 0, .03], p + q + [0, 0, -.12], p + q * 1.5 + [0, 0, -L * .6], p + [0, 0, -L]], [.03, .06, .085, .05], c * (1 if s > 0 else .86), 6, sway=[0, .1, .3, .5])
def melon(g, x, y, z, r=.2): g.blob((x, y, z + r * .9), (r * 1.15, r, r), mix(C('#5f8f4a'), C('#a9b85a'), R()), 2, .04)

FL, SC = Geo('pfloor'), Geo('scrap')                                       # what is underfoot; and the old paving, which is still rolled for and thrown away, so that nothing else in town moves
def floors():
    """Cobbles through the gate, a lane that has been earth since before there were lanes, bricks where people live, and stars where one of them prays for rain."""
    n = lambda x, y, f=.5, s=5: float(noise3([x, y, 0], f, s)); mid = lambda x, y: .85 - abs(x + 5.4) + .25 * n(x, y, .8)
    floorplan(FL, (-7.1, -3.7), (42.1, 45.4), G0 + .004, 'cobbles'); floorplan(FL, (-7.4, -3.4), (45.4, 51), G0, 'earth', [('cobbles', mid, .5)]); floorplan(FL, (-7.4, -3.4), (52.4, 55), G1, 'earth', [('cobbles', mid, .5)]); floorplan(FL, (-7.4, -2.4), (55, 59), G1, 'earth', [('cobbles', lambda x, y: 2.1 - math.hypot(x + 5.0, y - 57) + .3 * n(x, y), .7)])
    for x, y in (((-1.0, 6.1), (55, 59)), ((2.3, 6.1), (59, 63.5))): floorplan(FL, x, y, G2, 'earth', [('brick', lambda x, y: min(1.55 - abs(y - 57) if y < 59 else 9, 1.45 - abs(x - 4.2) if y > 58.4 else 9) + .3 * n(x, y), .6)])
    earth = [('earth', lambda x, y, a=a, b=b, r=r: r - math.hypot(x - a, y - b) + .5 * n(x, y), .9) for a, b, r in ((9.6, 75.2, 2.5), (-4.4, 75.6, 1.9), (10.6, 64.6, 1.5))]; floorplan(FL, (-5, 11), (63.5, 76.5), G2, 'brick', earth, lambda x, y: .40 * float(smooth(.2, .8, n(x, y, .23, 9))))
    floorplan(FL, (-10.8, 0.0), (41.8, 45.4), 11.8 + .024, 'paving'); floorplan(FL, (6.45, 15.3), (49.8, 58.6), G2, 'stars', tint=(.97, 1.0, .97))

# ---------------------------------------------------------------- the place
def build():
    seed(41); w, i, o, X, P = Geo('pwall'), Geo('plane'), Geo('pyard'), [], {}
    wc = mix(CHALK, SAND, .32); gc = C('#e9d2ae')
    # ------------------------------------------------------------------ floors
    for x0, x1, y0, y1, z in ((-7.4, -3.4, 45.4, 51, G0), (-7.4, -3.4, 52.4, 55, G1), (-7.4, -2.4, 55, 59, G1), (-1.0, 6.1, 55, 59, G2), (2.3, 6.1, 59, 63.5, G2)): flags(SC, x0, x1, y0, y1, z, .72); i.colbox(((x0 + x1) / 2, (y0 + y1) / 2, z - 1.5), (x1 - x0, y1 - y0, 3))
    flags(SC, -24.0, 28.0, 40.0, 42.1, T, 1.05); flags(SC, -7.1, -3.7, 42.1, 45.4, G0 + .01, .72); i.colbox((-5.4, 43.3, G0 - 1.5), (3.4, 4.4, 3))
    steps(i, -5.4, 51, 52.4, G0, G1, 4.0)
    with i.at(-2.4, 57, 0, rz=-Z_): steps(i, 0, 0, 1.4, G1, G2, 4.0)
    flags(SC, -5, 11, 63.5, 76.5, G2, .95); o.colbox((3, 70, G2 - 1.5), (16, 13, 3)); i.colbox((-1.7, 57, G1 - 1.6), (2, 4, 3))

    spare = Geo('spare')                                                       # there was a gutter here. It looked like a ladder. Its dice are still rolled, so that nothing else in town moves
    for k in range(13): spare.box((-5.4 + R(-.08, .08), 45.8 + k * .4, G0 + .012), (.3, .34, .03), mix(STONE, C('#8f9aa0'), R(0, .6)), .01, cell=9)

    # ------------------------------------------------------------------ the gate, and the wall you can walk
    zg = 11.8; gx = -5.4
    archwall(w, -10.8, 0.0, G0 - .4, zg, 3.4, 4.7, 41.8, 45.4, gc, mix(gc, C('#9a7a8a'), .42), gx, .34)
    flags(SC, -10.8, 0.0, 41.8, 45.4, zg + .02, .85, (C('#e2d0ae'), C('#d8c39c'), C('#ead9bb')))
    with w.at(gx, 41.8, G0):                                                                                          # the face of it: three frames, a band of blue tiles, a row of little windows
        alfiz(w, 4.05, 4.52, 0, LAPIS, 0, 0, .30, .10, tile=LAPIS); frame(w, 3.4, 4.3, 0, mix(LIME, SAND, .15), 0, 0, .34, .16, .34)
        for sx in (-1, 1): [w.add([(sx * (2.17 + dx) , -.115, z_ + dz) for dx, dz in ((-.09, 0), (0, -.13), (.09, 0), (0, .13))][::sx], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3) if k % 2 else GLAZE, var=0) for k, z_ in enumerate(np.arange(.3, 4.6, .36))]
        for k in range(13): w.box((-3.0 + k * .5, -.05, 5.35), (.42, .06, .42), [LAPIS, GLAZE][k % 2], .02, cell=9); q = -3.0 + k * .5; w.add([(q - .12, -.09, 5.35), (q, -.09, 5.23), (q + .12, -.09, 5.35), (q, -.09, 5.47)], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0)
        for z in (5.05, 5.65): w.box((0, -.06, z), (6.7, .12, .09), mix(LIME, SAND, .2), .02)
        for x in (-2.3, 0, 2.3): pane(w, arch(.42, .7, 6, x=x, z=5.85), -.012); frame(w, .42, .7, 0, mix(gc, WHITE, .5), x, 5.85, .08, .05)
    merlons(w, -7.2, -6.35, zg, 41.97, gc); merlons(w, -4.45, -3.6, zg, 41.97, gc)
    for dx in (-.4, 0, .4): w.box((gx + dx, 41.35, zg + .02), (.36, 2.7, .08), mix(PALEW, STONE, R(.1, .5)), .012, cell=1.2, var=.06)                  # where things are hauled up that won't fit through a gate
    w.colbox((gx, 41.35, zg - .03), (1.2, 2.7, .16)); [w.box((gx + a, 41.3, zg - .1), (.14, 2.2, .16), WOOD, .02) for a in (-.45, .45)]; w.tube([(gx + 1.15, 42.0, zg), (gx + 1.15, 42.0, zg + 2.7), (gx + .95, 40.4, zg + 2.9)], .07, WOOD, 7); w.tube([(gx + .95, 40.45, zg + 2.9), (gx + .95, 40.45, zg + 1.5)], .02, PALEW, 4); w.lathe([(.05, 0), (.07, .05), (.04, .12)], C('#4a4552'), 8, (gx + .95, 40.45, zg + 1.4))
    for x in (-9.3, -1.5):                                                                                            # square towers either side, each with a blind arch, a screened window and a belt of tiles
        w.box((x, 43.25, (G0 - .6 + zg) / 2), (3.1, 4.1, zg - G0 + .6), gc, .06, cell=1.1, blotch=.06); w.colbox((x, 43.25, (G0 - .6 + zg) / 2), (3.1, 4.1, zg - G0 + .6)); w.box((x, 43.25, G0 + .2), (3.2, 4.2, .6), mix(gc, STONE, .5), .05, cell=2.)
        with w.at(x, 41.2, G0):
            alfiz(w, 1.5, 4.6, 0, mix(LIME, SAND, .25), 0, 0, .34, .10, tile=GLAZE); P_ = keel(1.5, 4.6, 10, 0, 0); x > -5 and leaves_(w, 0, 1.0, 1.95, -.012, C('#8a5a3c'), 0); w.add([(a, -.012, b) for a, b in P_], [tuple(range(len(P_)))], mix(gc, CORAL, .35), var=0); window(w, 0, 2.6, .62, 1.05, -.012, C('#8a5a3c'), shut=False)
            for k in range(6): w.box((-1.27 + k * .508, -.05, 5.35), (.42, .06, .42), [LAPIS, GLAZE][k % 2], .02, cell=9); q = -1.27 + k * .508; w.add([(q - .12, -.09, 5.35), (q, -.09, 5.23), (q + .12, -.09, 5.35), (q, -.09, 5.47)], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0)
            for z in (5.05, 5.65): w.box((0, -.06, z), (3.2, .12, .09), mix(LIME, SAND, .2), .02)
        merlons(w, x - 1.55, x + 1.55, zg, 41.37, gc, step=.62)
        for s_ in (-1, 1):
            tx_ = x + s_ * 1.52; w.lathe([(.36, G0 - .6), (.36, G0 + .5), (.27, G0 + .6), (.25, zg - .3), (.34, zg - .1), (.34, zg + .05), (.22, zg + .1), (.21, zg + 1.5), (.33, zg + 1.62), (.33, zg + 1.72)], np.array([mix(gc, STONE, .4), mix(gc, STONE, .3), LIME, LIME, GOLD, LAPIS, LIME, LIME, LIME, LIME]), 12, (tx_, 41.25, 0)); [w.lathe([(.265, z_), (.265, z_ + .22)], c_, 12, (tx_, 41.25, 0)) for z_, c_ in ((G0 + 2.3, GLAZE), (G0 + 4.2, LAPIS), (zg + .7, GLAZE))]; dome(w, tx_, 41.25, zg + 1.66, .34, solid=False, tall=1.15); w.colbox((tx_, 41.25, (G0 + zg) / 2), (.6, .6, zg - G0 + 2))
    lantern(w, gx, 41.45, G0 + 3.35, 1.7, cord=.45); lantern(w, gx, 44.4, G0 + 3.5, 1.4, cord=.5)
    w.mark('gate', gx, 43.0, G0); w.mark('gatetop', gx, 43.6, zg, 0); w.mark('ledger', -7.62, 41.25, G0, .12); w.mark('plank', gx, 40.3, zg); w.mark('gatein', gx, 47.2, G0, math.pi)
    # the gatekeeper's place: a bench, a table for the book, a jug
    w.box((-9.2, 40.6, G0 + .24), (1.5, .6, .48), mix(STONE, WHITE, .4), .05, solid=True); pot(w, -10.4, 40.7, G0, .3, C('#c98a63'), tall=1.3); w.box((-7.55, 40.55, G0 + .82), (.62, .46, .06), WOOD, .02); [w.tube([(-7.55 + a * .24, 40.55 + b * .16, G0), (-7.55 + a * .2, 40.55 + b * .13, G0 + .8)], .028, WOOD, 5) for a in (-1, 1) for b in (-1, 1)]; w.colbox((-7.55, 40.55, G0 + .42), (.6, .46, .84))
    # curtain walls: south stretch, west, north, east
    curtain(w, -18.0, -12.35, 43.0, 45.4, 'S', gap=(-14.95, -13.2))
    # the bite out of the battlements: three hundred years of children who were told to be home by sunset
    for x, y, h, s in ((-14.86, 43.16, .34, .30), (-14.62, 43.2, .15, .26), (-13.30, 43.16, .36, .28), (-13.52, 43.2, .17, .24), (-14.2, 43.62, .10, .16), (-13.8, 43.8, .08, .13)): w.box((x, y, WK + h / 2), (s, .30, h), mix(wc, WHITE, R(.1, .3)), .05, cell=.5, taper=.12)
    bare(w, -14.1, 9.75, 43.0, 6); w.tube([(-13.55, 43.5, WK + .10), (-13.75, 43.2, WK + .09), (-14.0, 42.98, WK + .04), (-14.05, 42.9, WK - .5), (-14.0, 42.92, WK - 1.1), (-14.07, 42.9, 8.72)], .030, C('#d9b98a'), 6); [w.blob((-14.03, 42.9, z), (.062, .062, .07), C('#c9a472'), 1, .01) for z in (10.05, 9.6, 9.15, 8.75)]; w.tube([(-13.55, 43.4, WK + .06), (-13.55, 43.4, WK + .62)], .045, WOOD, 6)
    w.grid(lambda u, v: [-13.55 - .42 * u, 43.4 - .05 * math.sin(u * 5), WK + .60 - .20 * v * (1 - .5 * u) - .10 * u * u], 5, 2, lambda u, v: MADDER, both=True, var=0, sway=.6)
    with w.at(-12.35, 44.2, 0, rz=-Z_): steps(w, 0, 0, 1.6, WK, zg, 2.3, mix(wc, WHITE, .2)); w.box((0, .8, 5.6), (2.4, 1.6, 9.2), wc, .04, cell=1.3)
    w.colbox((-11.55, 44.2, 5.4), (1.6, 2.4, 9.9)); w.box((-10.95, 42.9, 11.5), (.5, .3, 1.2), wc, .04)
    with w.at(-11.65, 43.1, 0): w.box((0, 0, 11.2), (1.6, .3, 1.5), wc, .05, solid=True)
    curtain(w, -17.5, -15.5, 45.4, 84, 'W'); curtain(w, -15.5, 15.3, 82, 84, 'N', gap=(10.75, 12.25)); curtain(w, 15.3, 17.3, 47.0, 84, 'E')
    for x, y in ((-17.0, 44.0), (-16.8, 83.2), (16.6, 83.2), (16.6, 47.2)): tower(w, x, y, 1.75, 1.5, WK + .5, wc, 10)
    for x, z in ((-16.2, 6.6), (-13.6, 8.9), (-15.0, 9.3)): bare(w, x, z, 43.0, 7)
    # stairs to the top, just inside on the left
    with i.at(-7.5, 46.3, 0, rz=Z_): steps(i, 0, 0, 7.4, G0, WK, 1.6, mix(CHALK, SAND, .3))
    for k in range(8): x = -8.0 - k * .925; h = (k + .1) / 8 * (WK - G0); i.box((x, 46.3, G0 + h / 2 - .2), (.93, 1.56, h + .4), mix(CHALK, SAND, .3), .02, cell=1.2)
    i.colbox((-15.2, 46.3, WK - 2.5), (.65, 1.7, 5)); i.box((-15.2, 46.3, WK - 2.6), (.65, 1.7, 5.2), wc, .03)
    i.mark('stair1', -7.2, 46.3, G0)

    # ------------------------------------------------------------------ the houses
    H = {}
    # west of the lower lane
    block(i, -15.5, -7.4, 47.1, 55.0, G0, 10.8, mix(LIME, CHALK, .5), dict(S=[(-15.5, -13.2)], N=[(-13, -11)], E=[(47.2, 48.9)], W=[(48, 51)]))
    block(i, -15.5, -7.4, 55.0, 63.5, G1, 11.6, CHALK, dict(S=[(-13, -11)], E=[(59.4, 61.4)], N=[(-9.5, -7.6)], W=[(58, 61)]), style=2)
    # east of it
    block(i, -3.4, 0.4, 45.4, 49.6, G0, 11.4, WHITE, dict(S=[(-3.4, 0.4)], W=[(45.6, 47.4)], N=[(-2.8, .2)]), 'NEW')
    block(i, -3.4, 6.4, 49.6, 55.0, G0, 11.2, SKYW, dict(S=[(-2.8, .2)], N=[(-1.4, .6)], W=[], E=[]), style=2)
    # between the lane and the yard
    block(i, -7.4, 2.3, 59.0, 63.5, G1, 11.8, CHALK, dict(S=[(-1.4, .6)], W=[(59.4, 61.4)], E=[(60, 62.4)], N=[(-7.2, -5.2)]))
    # the room over the lane
    i.box((4.2, 61.25, (G2 + 3.4 + 12.5) / 2), (3.9, 4.5, 12.5 - G2 - 3.4), LIME, .06, cell=.95, blotch=.045); i.colbox((4.2, 61.25, (G2 + 3.4 + 12.5) / 2), (3.9, 4.5, 12.5 - G2 - 3.4)); roofwalls(i, 2.3, 6.1, 59, 63.5, 12.5, LIME, dict(W=[(60, 62.4)], E=[(60, 62.4)])); beams(i, 3.4, 59.0, G2 + 3.3, 6); [i.box((4.2, 59.6 + k * .85, G2 + 3.34), (3.8, .16, .16), WOOD, .02, cell=9) for k in range(5)]
    archwall(i, 2.3, 6.1, G2, G2 + 3.42, 3.1, 3.15, 59.0, 59.4, LIME, mix(LIME, SAND, .4), 4.2, .2); archwall(i, 2.3, 6.1, G2, G2 + 3.42, 3.1, 3.15, 63.1, 63.5, LIME, mix(LIME, SAND, .4), 4.2, .2)
    block(i, 6.1, 15.3, 58.6, 63.5, G2, 11.7, PINK, dict(W=[(60, 62.4)], E=[(59, 61)]), style=2)
    # round the yard
    block(o, -11.0, -5.0, 63.5, 76.5, G2, 12.1, WHITE, dict(E=[(73.6, 76.4)], S=[(-7.2, -5.2)], W=[(68, 70)], N=[(-8.8, -6)]))
    block(o, -15.5, -11.0, 63.5, 82.0, G2, 11.4, CHALK, dict(E=[(68, 70)], W=[(72, 75)], N=[(-14, -12)]))
    block(o, -11.0, -2.4, 76.5, 82.0, G2, 13.2, APRI, dict(S=[(-8.8, -6)], E=[], W=[]), style=2)
    block(o, -2.4, 5.6, 76.5, 82.0, G2, 13.8, SKYW, dict(W=[(78, 80)], E=[(78, 80)]))
    block(o, 5.6, 15.3, 76.5, 82.0, G2, 12.4, WHITE, dict(W=[(78, 80)], S=[(11.6, 13.6)], E=[(79, 81)], N=[(8, 10)]), style=2)
    block(o, 11.0, 15.3, 63.5, 76.5, G2, 12.8, APRI, dict(N=[(11.6, 13.6)], S=[(12, 14)], E=[(66, 69)]))
    # the odd corner behind the bath house, and the garden's walls
    w.box((13.75, 48.05, 7.2), (3.1, 2.9, 6.4), wc, .06, cell=1.2, solid=True)

    # ------------------------------------------------------------------ the lane, dressed. West side
    with face(i, 'E', -7.4, 49.7, G0): shop(i, 2.6, C('#33508a')); clocks(i); i.mark('clocks', 0, -.42, .54); i.mark('clocks_f', 0, -1.7, 0)
    with face(i, 'E', -7.4, 52.9, G1 - .02): door(i, .45, 1.05, 2.1, col=C('#8a4a7a')); rawshan(i, -.2, 2.9, 2.2, .7, col=C('#8a5a3c')); lantern(i, 1.4, -.35, 2.2, 1.2, cord=.4)
    with face(i, 'E', -7.4, 57.0, G1): shop(i, 2.6, C('#c96a83')); sweets(i); i.mark('sweets', 0, -.42, .54); rawshan(i, 0, 3.75, 2.4, .7, col=SEAG); window(i, 3.6, 3.4, .8, 1.3, col=SEAG)
    # east side
    with face(i, 'W', -3.4, 47.7, G0): shop(i, 2.6, C('#2d7f9a')); weather(i); i.mark('weather', 0, -.42, .54); window(i, 0, 3.9, .8, 1.2, col=TEAL, pots=True)
    with face(i, 'W', -3.4, 53.5, G1): door(i, .3, 1.05, 2.1, col=TEAL); window(i, -1.1, 3.0, .8, 1.3, col=TEAL); window(i, .6, 3.0, .8, 1.3, col=TEAL, pots=True)
    with face(i, 'W', -3.4, 50.6, G0): window(i, 0, 1.5, .9, 1.3, col=MADDER, pots=True); bare(i, .4, 3.6)
    # the upper lane: south side looks north, north side looks south
    with face(i, 'N', 1.6, 55.0, G2): shop(i, 2.6, C('#7a9a58')); birds(i); i.mark('birds', 0, -.42, .54); i.mark('parrot', -1.62, -.75, 0)
    with face(i, 'N', -2.3, 55.0, G1): rawshan(i, 0, 2.6, 2.0, .7, col=INDIGO)
    with face(i, 'N', 5.0, 55.0, G2): window(i, 0, 3.0, .8, 1.2, col=SEAG, pots=True)
    with face(i, 'S', -5.6, 59.0, G1): door(i, 0, 1.1, 2.15, col=C('#8a5a3c')); window(i, -1.0, 3.3, .8, 1.2, col=C('#8a5a3c')); window(i, .9, 3.3, .8, 1.2, col=C('#8a5a3c'), pots=True)
    with face(i, 'S', -.4, 59.0, G2): window(i, -1.7, 2.6, .8, 1.3, col=SEAG); rawshan(i, .9, 2.3, 2.1, .7, col=SEAG); i.box((.7, -.35, .24), (2.2, .6, .48), mix(STONE, WHITE, .4), .05, solid=True); [pot(i, .1 + k * .45, -.35, .48, .14, plant=True) for k in range(4)]
    with face(i, 'S', 4.2, 59.0, G2): lattice(i, 0, 4.1, 1.5, 1.2, -.06, SEAG, 6); i.box((0, -.06, 4.02), (1.8, .16, .1), WOOD, .02); lantern(i, 0, -.4, 2.55, 1.3, cord=.4)
    # the door nobody tries
    with face(i, 'W', 6.1, 56.9, G2):
        archwall(i, -1.72, 1.92, -.3, 3.25, 1.15, 2.4, 0, .36, CHALK, mix(CHALK, SAND, .3), 0, .3); i.box((.1, .18, 3.28), (3.7, .46, .12), mix(CHALK, SAND, .3), .03, cell=1.2); frame(i, 1.15, 2.1, 0, mix(CHALK, SAND, .4), 0, 0, .16, .08); i.box((0, -.2, .05), (1.5, .45, .1), mix(STONE, WHITE, .3), .02)
        i.mark('gdoor', 0, 0, 0); vine(i, [(-1.3, .05, 3.1), (-.5, -.05, 3.35), (.6, 0, 3.3), (1.5, .05, 3.1)], .5, n=40)
    # overhead: cloth, wool, washing, lamps. All of it washed too often to be any one colour
    canopy(i, -7.3, -3.5, 46.6, 49.0, G0 + 4.55, C('#c8685a')); canopy(i, -7.3, -3.5, 50.0, 52.0, G0 + 4.75, C('#5f8fa8')); canopy(i, -7.3, -3.5, 53.1, 55.0, G0 + 5.0, C('#e0b45c'))
    canopy(i, -4.6, -2.2, 55.1, 58.9, G2 + 3.9, C('#7f9f7a'), along='y'); canopy(i, -1.2, 1.0, 55.1, 58.9, G2 + 4.05, C('#c98a94'), along='y'); canopy(i, 2.4, 4.7, 55.1, 58.9, G2 + 4.0, C('#6a8fb0'), along='y')
    skeins(i, (-6.9, 55.6), (-3.5, 55.6), G1 + 3.7, 9)
    lampline(i, (-7.3, 49.5, G0 + 3.7), (-3.5, 49.5, G0 + 3.7), 5, .3, (LIT, C('#ff9a6a'), C('#9fe0c8'))); lampline(i, (-1.7, 55.1, G2 + 3.2), (-1.7, 58.9, G2 + 3.2), 5, .3, (LIT, C('#f0a0b0'), C('#9fe0c8')))
    for x, y, z, r, pl in ((-6.95, 47.75, G0, .28, 1), (-3.85, 49.75, G0, .3, 1), (-3.8, 52.6, G1, .26, 1), (-6.95, 54.6, G1, .3, 1), (-7.0, 58.5, G1, .34, 1), (-2.8, 58.6, G1, .28, 0), (5.7, 55.5, G2, .32, 1), (5.65, 58.5, G2, .3, 1), (-.65, 55.4, G2, .26, 0)): pot(i, x, y, z, r, plant=bool(pl)); i.colbox((x, y, z + .3), (r * 1.6, r * 1.6, .7))
    for x, y, z, c in ((-3.75, 45.75, G0, C('#e8892f')), (-3.9, 51.0, G0, None)): crate(i, x, y, z, .55, mix(PALEW, WOOD, .3), R(0, .3), c)
    rugflat(i, -5.4, 53.7, G1, 1.3, 2.0, MADDER, INDIGO, SAFF)

    # ------------------------------------------------------------------ the yard
    # stairs to the roofs, up the west side; arches underneath with somebody's jars in them
    with o.at(-4.25, 66.0, 0): steps(o, 0, 0, 9.0, G2, 12.1, 1.5, mix(LIME, SAND, .2))
    for k in range(9): y = 66.55 + k; h = (k + .1) / 9 * 5.38; o.box((-4.25, y, G2 + h / 2 - .2), (1.46, 1.02, h + .4), mix(LIME, SAND, .15), .02, cell=1.1); k and o.colbox((-4.25, y, G2 + (k / 9 * 5.38 - .15) / 2), (1.46, 1.02, k / 9 * 5.38 - .15))
    o.colbox((-4.25, 75.8, 9.4), (1.5, 1.5, 5.4)); o.box((-4.25, 75.75, 9.3), (1.5, 1.5, 5.6), mix(LIME, SAND, .15), .03); o.mark('stair2', -4.25, 65.6, G2)
    with face(o, 'E', -3.5, 73.4, G2): pane(o, arch(1.3, 2.4, 8), -.012, False); frame(o, 1.3, 2.4, 0, mix(LIME, SAND, .2), 0, 0, .14, .07); [pot(o, a, -.3, 0, .24, plant=False) for a in (-.35, .2)]
    # north side: Samira's house in the middle, with the balcony
    with face(o, 'S', 1.6, 76.5, G2): door(o, -2.2, 1.15, 2.3, col=INDIGO); window(o, 1.9, 1.0, .9, 1.4, col=INDIGO, pots=True); balcony(o, 0, 3.35, 2.0, 1.1, INDIGO, cloth=C('#c2483c')); o.mark('samira', 0, -.52, 3.36); window(o, -2.6, 4.0, .8, 1.3, col=INDIGO); window(o, 2.7, 4.0, .8, 1.3, col=INDIGO); windtower(o, 1.6, 2.6, 7.08, 1.9, 4.2, SKYW); o.mark('hamper', 0, -1.35, 0); [o.lathe([(.05, 0), (.05, .06)], WOOD, 8, (0, -1.3, 5.7))]; o.tube([(0, -.02, 5.78), (0, -1.4, 5.78)], .04, WOOD, 6)
    with face(o, 'S', -3.0 + 11.2, 76.5, G2): door(o, 1.0, 1.1, 2.2, col=SEAG); rawshan(o, -.6, 3.0, 2.3, .7, col=SEAG); window(o, 2.0, 3.4, .8, 1.2, col=SEAG)
    with face(o, 'S', -3.0, 76.5, G2): bare(o, .1, 3.4)
    # south side: Amina's, straight across from her sister
    with face(o, 'N', -1.2, 63.5, G2): door(o, 1.9, 1.1, 2.2, col=C('#c8653a')); balcony(o, 0, 3.1, 2.0, 1.1, C('#c8653a'), cloth=C('#2d7f9a')); o.mark('amina', 0, -.52, 3.11); window(o, -1.9, 1.0, .9, 1.4, col=C('#c8653a'), pots=True)
    # east side
    with face(o, 'W', 11.0, 70.0, G2): rawshan(o, 2.6, 2.9, 2.5, .75, col=C('#8a5a3c')); door(o, 0, 1.2, 2.35, col=MADDER); window(o, -3.4, 1.1, .9, 1.4, col=MADDER, pots=True); window(o, 2.8, .95, 1.0, 1.4, col=MADDER); window(o, -2.4, 3.6, .8, 1.3, col=MADDER); window(o, 0, 3.6, .8, 1.3, col=MADDER); bare(o, -4.9, 2.6); vine(o, [(4.9, -.1, 5.6), (5.4, -.1, 4.9), (5.6, -.1, 4.0), (5.5, -.1, 3.0), (4.6, -.1, 5.9), (5.6, -.15, 2.0), (5.7, -.2, 1.0)], .62); o.box((3.0, -.42, .24), (2.0, .62, .48), mix(STONE, WHITE, .4), .05, solid=True); o.mark('bench', 3.0, -.42, .48)
    # the south-east corner house, and west of the sabat
    with face(o, 'N', 8.6, 63.5, G2): window(o, 0, 1.0, .9, 1.4, col=TEAL); window(o, 0, 3.4, .9, 1.3, col=TEAL, pots=True); lantern(o, -1.4, -.4, 2.6, 1.3, cord=.4)
    # the well
    wx, wy = 4.6, 70.4; o.lathe([(1.0, 0), (1.0, .72), (1.08, .74), (1.08, .86), (.72, .86), (.70, .3)], np.array([mix(STONE, WHITE, .3), mix(STONE, WHITE, .4), WHITE, WHITE, WHITE, C('#4d5f78')]), 16, (wx, wy, G2)); o.lathe([(.01, 0), (.72, 0)][::-1], C('#2f5f78'), 14, (wx, wy, G2 + .42)); o.colbox((wx, wy, G2 + .43), (1.9, 1.9, .86))
    for s in (-1, 1): o.tube([(wx + s * .92, wy, G2), (wx + s * .86, wy, G2 + 2.35)], .06, WOOD, 7)
    o.tube([(wx - 1.05, wy, G2 + 2.3), (wx + 1.05, wy, G2 + 2.3)], .06, DARKW, 7); o.lathe([(.14, -.05), (.14, .05)], WOOD, 10, (wx, wy, G2 + 2.3)); o.tube([(wx + .1, wy, G2 + 2.3), (wx + .1, wy, G2 + 1.3)], .014, PALEW, 4); o.lathe([(.10, 0), (.15, .24), (.155, .26)], WOOD, 10, (wx + .1, wy, G2 + 1.02)); o.mark('well', wx, wy, G2)
    jars(o, wx - 1.75, wy + 2.5, G2, 3, 1.); jars(o, 8.0, 64.2, G2, 4, 1.05)
    # and the trough the well fills, where a goat on fire might go
    o.box((wx - .1, wy + 2.35, G2 + .26), (2.1, .85, .52), mix(STONE, WHITE, .3), .06, cell=.7); o.box((wx - .1, wy + 2.35, G2 + .5), (1.8, .56, .06), C('#4a93a6'), 0); o.colbox((wx - .1, wy + 2.35, G2 + .26), (2.1, .85, .52)); o.mark('trough', wx - .1, wy + 2.35, G2 + .5)
    # the mulberry
    tx, ty = -.6, 69.6; o.lathe([(1.25, 0), (1.25, .36), (1.12, .42), (.8, .40)], mix(CHALK, SAND, .3), 14, (tx, ty, G2)); o.colbox((tx, ty, G2 + .2), (2.1, 2.1, .4)); tr = mix(WOOD, STONE, .45)
    o.tube([(tx, ty, G2 + .3), (tx - .12, ty + .1, G2 + 1.3), (tx + .1, ty + .05, G2 + 2.4), (tx + .02, ty - .1, G2 + 3.5)], [.42, .30, .27, .2], tr, 9); o.colbox((tx, ty, G2 + 1.6), (.6, .6, 3.2))
    for a, ln, up in ((.4, 1.9, 1.5), (2.2, 1.8, 1.7), (3.6, 1.9, 1.3), (5.1, 1.7, 1.6)): o.tube([(tx, ty, G2 + 2.7), (tx + math.cos(a) * ln * .5, ty + math.sin(a) * ln * .5, G2 + 3.0 + up * .5), (tx + math.cos(a) * ln, ty + math.sin(a) * ln, G2 + 3.0 + up)], [.17, .11, .05], tr, 6)
    for a, d, z, s in ((.4, 1.8, 4.7, 1.2), (2.2, 1.8, 4.9, 1.25), (3.6, 1.8, 4.6, 1.2), (5.1, 1.7, 4.8, 1.2), (0, .1, 5.5, 1.35), (1.3, 1.2, 5.3, 1.1)): leaves(o, (tx + math.cos(a) * d, ty + math.sin(a) * d, G2 + z), (s, s, s * .62), C('#5a9a50'), 120, .36)
    lantern(o, tx + .9, ty - 1.1, G2 + 2.7, 1.2, cord=.9); lantern(o, tx - 1.0, ty - .7, G2 + 2.9, 1.1, cord=.8)
    # the longest game of chess in Port Marjan
    rugflat(o, .4, 66.9, G2, 2.7, 1.9, C('#8a3a4a'), C('#e6d0a0'), C('#3f7f74')); o.lathe([(.16, 0), (.2, .02), (.06, .06), (.05, .2), (.36, .23), (.37, .27), (.01, .27)], mix(WOOD, SAFF, .2), 14, (.4, 66.9, G2 + .03)); o.colbox((.4, 66.9, G2 + .15), (.6, .6, .3)); o.mark('chess', .4, 66.9, G2)
    seed(903); o.box((.4, 66.9, G2 + .315), (.56, .56, .035), DARKW, .01, cell=9)
    for a in range(8):
        for b in range(8):
            q = lambda u, v: (.4 + (a + u - 4) * .062, 66.9 + (b + v - 4) * .062, G2 + .335); o.add([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], [(0, 1, 2, 3)], C('#f0e2c0') if (a + b) % 2 else C('#a5452f'), var=0, blotch=0)
    for a, b, k, hh in ((0, 1, 0, .8), (0, 4, 0, 1.3), (1, 2, 0, .7), (1, 5, 0, .7), (2, 3, 0, .7), (3, 6, 0, 1.), (7, 2, 1, 1.), (7, 4, 1, 1.3), (6, 1, 1, .7), (6, 5, 1, .7), (5, 4, 1, .7), (4, 7, 1, .7)): cc = [C('#f3e8cc'), C('#8f3527')][k]; o.lathe([(.020, 0), (.022, .012), (.012, .03 * hh), (.018, .055 * hh), (.012, .078 * hh), (.002, .088 * hh)], cc, 7, (.4 + (a - 3.5) * .062, 66.9 + (b - 3.5) * .062, G2 + .335), var=0, blotch=0)
    seed(904)
    for k in range(3): o.lathe([(.028, 0), (.042, .08)], C('#b5522e'), 7, (.4 + [.72, -.66, .60][k], 66.9 + [.55, .60, -.62][k], G2 + .04))
    for s in (-1, 1): o.blob((.4 + s * 1.02, 66.9, G2 + .10), (.32, .36, .10), [C('#2d7f9a'), SAFF][s > 0], 2, .04)
    # odds and ends of living
    for x, y, r in ((-2.9, 75.7, .36), (-1.9, 75.9, .28), (10.4, 75.8, .4), (10.5, 64.2, .38), (9.8, 64.0, .26), (6.6, 64.1, .3), (10.45, 72.6, .28), (-4.5, 64.2, .3)): pot(o, x, y, G2, r, plant=True); o.colbox((x, y, G2 + .3), (r * 1.6, r * 1.6, .7))
    for x, y, a in ((9.9, 74.6, .2), (10.3, 74.0, .9)): basket(o, x, y, G2, .28, .3, pick([C('#c23a44'), C('#e8892f')]))
    lampline(o, (-4.9, 66.2, G2 + 4.6), (tx, ty, G2 + 4.0), 6, .4, (LIT, C('#ff9a6a'), C('#9fe0c8'))); lampline(o, (tx, ty, G2 + 4.0), (10.9, 71.6, G2 + 4.6), 11, .8, (LIT, C('#ff9a6a'), C('#9fe0c8'), C('#f0a0b0')))
    o.mark('kids', 7.8, 67.6, G2); o.mark('hens', 7.4, 73.2, G2); o.mark('yard', 3.2, 69.0, G2); o.mark('yardin', 4.2, 64.2, G2)

    # ------------------------------------------------------------------ the garden behind the plain door
    gx0, gx1, gy0, gy1 = 6.45, 15.3, 49.8, 58.6; flags(SC, gx0, gx1, gy0, gy1, G2, .62, (C('#cfd8c8'), C('#d9d2ba'), C('#bfd0c4'), C('#e2dcc8'))); o.colbox((10.9, 54.2, G2 - 1.5), (gx1 - gx0, gy1 - gy0, 3))
    o.box((10.9, 49.65, G2 + 2.0), (gx1 - gx0, .3, 4.6), LIME, .05, cell=.95, solid=True)
    for x in np.arange(gx0 + .4, gx1 - .2, .55):                                                                     # a band of tiles all the way round
        k = int(round((x - gx0) / .55)); [o.add([(x - .13 * s, y + s * .05, G2 + 1.0), (x, y + s * .05, G2 + .87), (x + .13 * s, y + s * .05, G2 + 1.0), (x, y + s * .05, G2 + 1.13)][::-1], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0) for y, s in ((49.82, 1), (58.57, -1))]; [o.box((x, y + s * .02, G2 + 1.0), (.53, .04, .5), [LAPIS, GLAZE][k % 2], .02, cell=9) for y, s in ((49.82, 1), (58.57, -1))]
    for y, s_ in ((49.82, 1), (58.57, -1)): [o.box(((gx0 + gx1) / 2, y + s_ * .03, G2 + zz), (gx1 - gx0 - .1, .07, .07), mix(LIME, WHITE, .3), .01, cell=9) for zz in (.71, 1.29)]
    fx, fy = 11.0, 54.0; star(o, fx, fy, G2, 1.45, .46, .34); basin(o, fx, fy, G2, 1.45, .46, .34); o.mark('wet9', fx, fy, G2 + .34, 1.45 * .84); o.mark('gfount', fx, fy, G2 + .8)
    for x, y in ((8.0, 51.3), (14.0, 51.4), (13.9, 57.0)):                                                           # pomegranates
        o.tube([(x, y, G2), (x + .1, y + .05, G2 + .9), (x - .05, y, G2 + 1.8)], [.15, .11, .08], tr, 7); o.colbox((x, y, G2 + .8), (.4, .4, 1.6)); o.colbox((x, y, G2 + 2.45), (1.9, 1.6, 1.05)); [leaves(o, (x + dx, y + dy, G2 + 2.3 + dz), (.85, .85, .6), C('#4d8f58'), 70, .26) for dx, dy, dz in ((0, 0, .3), (.55, .2, 0), (-.5, -.2, .05))]
        for k in range(8): a = R(0, 6); o.blob((x + .95 * math.cos(a), y + .95 * math.sin(a), G2 + 2.1 + R(0, .7)), .10, mix(C('#c8323a'), C('#e88a4a'), R(0, .5)), 1, .05)
    for x, y, c in ((7.2, 53.3, '#e2607a'), (7.1, 54.3, '#f3efe0'), (9.4, 50.4, '#f0b0a0'), (10.4, 50.35, '#d8323f'), (11.6, 50.4, '#f3efe0'), (12.6, 50.35, '#e2607a'), (14.8, 53.2, '#d8323f'), (14.8, 54.4, '#f0d060'), (14.8, 55.4, '#e2607a'), (9.6, 58.0, '#f0d060'), (10.7, 58.05, '#e2607a'), (11.8, 58.0, '#f3efe0')): leaves(o, (x, y, G2 + .45), (.5, .42, .45), C('#4a8a52'), 34, .2); [o.blob((x + R(-.38, .38), y + R(-.3, .3), G2 + R(.45, .95)), R(.08, .12), C(c), 1, .2) for _ in range(6)]
    o.box((14.75, 52.0, G2 + .22), (.6, 1.4, .44), mix(STONE, WHITE, .5), .05, solid=True); lampline(o, (6.6, 58.3, G2 + 3.4), (15.0, 50.2, G2 + 3.6), 9, .8, (LIT, C('#9fe0c8'), C('#f0a0b0')))
    o.mark('noor', 13.1, 55.6, G2, -.6); o.mark('rose', 10.4, 50.35, G2 + .95); o.mark('garden', 9.0, 54.4, G2)

    # ------------------------------------------------------------------ the roofs, where the washing is
    for a, b, n in (((-15, 49.2, 13.0), (-8, 49.6, 13.0), 6), ((-10.7, 66.4, 14.2), (-5.6, 65.4, 14.0), 5), ((-1.6, 79.0, 15.9), (-8.5, 80.4, 15.4), 6), ((12.0, 64.6, 14.8), (13.0, 73.8, 14.8), 7), ((-15.2, 61.5, 13.8), (-8.2, 62.6, 13.6), 6)): laundry(i if a[1] < 63 else o, a, b, n, .3); [((i if a[1] < 63 else o).tube([(p[0], p[1], p[2] - 2.6), (p[0], p[1], p[2] + .1)], .045, WOOD, 6)) for p in (a, b)]
    for g, x, y, z, rz in ((i, -12.6, 57.6, 11.6, 0), (o, -8.6, 70.6, 12.1, .0), (o, 10.4, 79.4, 12.4, .0)): awning(g, x, y + 1.4, z + 2.3, 3.0, 2.6, .3, pick([SAFF, C('#c96a83'), C('#2d7f9a')]), WHITE, 7, .2, zb=z); [g.tube([(x + s * 1.45, y + 1.35, z), (x + s * 1.45, y + 1.35, z + 2.3)], .045, WOOD, 6) for s in (-1, 1)]; rugflat(g, x, y + .1, z + .02, 2.0, 1.4, pick([MADDER, INDIGO]), SAFF, WHITE); [g.blob((x + dx, y + .5, z + .12), (.3, .24, .12), pick(CLOTH), 2, .05) for dx in (-.6, .1, .7)]
    for g, x, y, z, r in ((i, -8.2, 54.2, 10.8, .3), (i, -14.8, 54.0, 10.8, .36), (i, 5.6, 50.4, 11.2, .34), (i, 5.4, 54.2, 11.2, .28), (i, -6.7, 63.0, 11.8, .3), (i, 1.6, 63.0, 11.8, .26), (i, 14.4, 62.6, 11.7, .36), (o, -10.4, 64.2, 12.1, .3), (o, -14.8, 81.2, 11.4, .34), (o, 14.6, 77.2, 12.4, .32), (o, -10.4, 77.2, 13.2, .3), (o, 4.9, 77.2, 13.8, .3)): pot(g, x, y, z, r, plant=True)
    for g, x, y, z in ((i, 2.6, 52.6, 11.2), (o, 12.9, 69.4, 12.8)):                                                 # peppers and apricots, drying on mats
        g.grid(lambda u, v: [x + (u - .5) * 2.0, y + (v - .5) * 1.5, z + .04 + .010 * math.sin(u * 11 + v * 7)], 8, 6, C('#d9c08a'), var=.03); [g.blob((x + R(-.85, .85), y + R(-.6, .6), z + .07), (.06, .08, .05), mix(pick([C('#c8323a'), C('#e8892f')]), DARKW, R(0, .25)), 1, .1) for _ in range(46)]
    # a plank over the lane, for people who are in a hurry and have good shoes
    for g, x, y0, y1, z in ((i, -.4, 54.6, 59.4, 11.32),): [g.box((x + dx, (y0 + y1) / 2, z + .28), (.30, y1 - y0, .06), mix(PALEW, STONE, R(.1, .5)), .012, cell=1.2, var=.06) for dx in (-.33, 0, .33)]; g.solid([[x - .55, y0, z - .08], [x + .55, y0, z - .08], [x + .55, y0 + .35, z + .31], [x - .55, y0 + .35, z + .31], [x + .55, y1, z + .31 + .22], [x - .55, y1, z + .31 + .22]], [(0, 1, 2, 3), (3, 2, 4, 5)])
    o.mark('r1', -7.8, 70.0, 12.1); i.mark('r2', 1.6, 52.4, 11.2); i.mark('r3', -11.0, 51.0, 10.8)
    # the pigeon tower: you can see it from the sea
    px, py, pz = -13.2, 78.6, 11.4; prof = [(1.75, 0), (1.7, .6), (1.5, 1.2), (1.38, 4.2), (1.55, 4.5), (1.55, 4.75), (1.2, 4.9), (1.12, 6.6), (1.3, 6.85), (1.3, 7.05), (.95, 7.2), (.6, 7.9), (.12, 8.5)]; o.lathe(prof, np.array([mix(LIME, SAND, .3)] * 3 + [LIME] + [LAPIS] * 2 + [LIME] * 2 + [GLAZE] * 2 + [C('#2f9c96')] * 3), 18, (px, py, pz)); o.lathe([(.05, 0), (.12, .12), (.03, .26), (.01, .7)], SAFF, 8, (px, py, pz + 8.45)); o.colbox((px, py, pz + 3), (2.6, 2.6, 6))
    for lv, (z, r, n) in enumerate(((1.7, 1.46, 9), (2.5, 1.43, 9), (3.3, 1.40, 9), (5.4, 1.16, 7), (6.0, 1.14, 7))):
        for k in range(n):
            a = (k + .5 * (lv % 2)) / n * TAU
            with o.at(px + r * math.cos(a), py + r * math.sin(a), pz + z, rz=a + Z_): o.prism(arch(.26, .36, 5), -.05, .02, C('#4a4560')); o.tube([(0, .02, -.08), (0, -.32, -.08)], .025, WOOD, 4); (k * 7 + lv * 3) % 5 == 0 and o.blob((0, -.22, .02), (.08, .13, .09), pick([WHITE, C('#aab4c4')]), 1, .05)
    o.mark('doves', px, py, pz + 6)

    # ------------------------------------------------------------------ outside the gate: melons, honesty, and something to climb
    stall(w, -14.7, 41.45, 3.2, C('#7a9a58'), WHITE, z=T)
    with w.at(-14.7, 41.45, T):
        for k in range(16): melon(w, -1.3 + (k % 6) * .5 + (.25 if k > 11 else 0), -.25 + .42 * ((k // 6) % 2), .92 + (.30 if k > 11 else 0), R(.17, .22))
        w.lathe([(.01, .01), (.14, .012), (.18, .05), (.16, .05)], C('#c9933f'), 12, (1.35, -.35, .92))
    for k in range(7): melon(w, -16.8 + R(-.3, .5), 41.0 + R(-.5, .5), T, R(.18, .26))
    stack(w, -12.2, 41.55, T, 0, 2); w.mark('melons', -14.7, 40.2, T)
    vine(w, [(-17.2, 43.0, 10.6), (-16.4, 42.95, 10.8), (-15.6, 42.9, 10.6), (-17.6, 42.6, 9.8), (-16.8, 42.85, 9.9), (-15.9, 42.85, 9.8)], .7, n=60)

    # ------------------------------------------------------------------ things that move: separate pieces, each about its own origin
    def piece(n): g = Geo('x_' + n); X.append(g); return g
    A_ = [(a, b) for a, b in arch(3.4, 4.3, 14, .34)[1:]]
    for n, s in (('leafL', 1), ('leafR', -1)):                                                                       # hinge at the origin; the leaf reaches 1.7 m along +x (left) or -x (right)
        g = piece(n); half = [(a, b) for a, b in A_ if a * -s >= -.001 and b > .01]; prof = [(-1.7 * s, .03), (0, .03)] + sorted(half, key=lambda q: abs(q[0])); prof = [(a + 1.7 * s, b) for a, b in prof]; prof = [p for k, p in enumerate(prof) if k == 0 or p != prof[k - 1]]; wd = C('#7a5038')
        area = sum(prof[k][0] * prof[(k + 1) % len(prof)][1] - prof[(k + 1) % len(prof)][0] * prof[k][1] for k in range(len(prof))); prof = prof if area > 0 else prof[::-1]; g.prism(prof, -.07, .07, wd, mix(wd, DARKW, .3)); top = lambda x: float(np.interp(abs(x - 1.7 * s), *zip(*sorted((abs(a), b) for a, b in half))))
        for k in range(6): x = s * (.16 + k * .28); h = top(x) - .12; [g.box((x, y, h / 2 + .06), (.25, .03, h), mix(wd, pick([SAND, DARKW]), R(0, .22)), .01, cell=1.) for y in (-.085, .085)]
        for z in (.5, 1.5, 2.5): g.box((s * .85, -.115, z), (1.62, .03, .14), C('#4a4552'), .01, cell=9); [g.blob((s * (.12 + .21 * k), -.14, z), .035, C('#c9933f'), 1) for k in range(8)]
        for z in (.7, 2.1): g.box((s * .85, .13, z), (1.6, .07, .16), mix(wd, DARKW, .35), .02, cell=9)
        g.lathe([(.11, -.02), (.13, 0), (.11, .02)], SAFF, 10, (s * 1.5, -.16, 1.35))
    g = piece('bar'); g.box((0, 0, 0), (3.2, .13, .2), mix(WOOD, DARKW, .3), .03, cell=.6); [g.box((x, 0, 0), (.1, .16, .24), C('#4a4552'), .02) for x in (-1.2, 1.2)]
    g = piece('door'); P_ = [(a + .5, b) for a, b in arch(1.0, 2.02, 10)]; g.prism(P_, -.04, .04, C('#5f8f6a'), mix(C('#5f8f6a'), DARKW, .3)); [g.box((.12 + .19 * k, -.05, .95), (.02, .02, 1.7), C('#466d52'), 0, cell=9) for k in range(5)]; g.lathe([(.05, 0), (.06, .03), (0, .05)], SAFF, 8, (.86, -.07, 1.0))
    g = piece('wash'); K = [MADDER, LIME, C('#3f7486'), C('#d3a24c'), LIME, C('#8f5a68'), C('#7d8f5c')]                    # garments on a line that runs along +x; the line itself is drawn by the game
    for k, c in enumerate(K):
        x = -3.3 + k * 1.1
        if k % 2 == 0: robe(g, (x, 0, 0), (1, 0, 0), .66, 1.25, mix(c, C('#a88060'), .12)); continue
        e = mix(c, C('#8a4a3a') if c.sum() > 2 else WHITE, .4); cloth(g, lambda u, v: [x + (u - .5) * .9, .04 * math.sin(u * 8 + k) * v, -.02 - v * 1.05], 5, [(0, .8, c), (.8, .88, e), (.88, 1, c)], lambda u, v: .05 + .55 * v)
    g = piece('hamper'); basket(g, 0, 0, 0, .27, .24, None); g.tube([(-.24, 0, .24), (0, 0, .62), (.24, 0, .24)], .014, PALEW, 4, cap=False); g.grid(lambda u, v: [(u - .5) * .42, (v - .5) * .42, .215 + .02 * math.sin(u * 7 + v * 5)], 4, 4, lambda u, v: C('#c2483c') if (int(u * 4) + int(v * 4)) % 2 else WHITE, both=True, var=0)
    g = piece('ball'); V, F = ico(3); sm = lambda p: abs((((math.atan2(p[1], p[0]) + math.pi) / TAU * 6) % 1) - .5) * 2; g.add(V * .2, F, np.array([C('#6b3f2a') if sm(p) > .86 and abs(p[2]) < .93 else [C('#b9743f'), C('#a8653a')][int((math.atan2(p[1], p[0]) + math.pi) / TAU * 6) % 2] for p in V]), var=0, blotch=0)
    for n, c in (('hen', C('#c8794a')), ('hen2', C('#efe6d6'))):
        g = piece(n); g.blob((0, .02, .2), (.12, .17, .12), c, 2, .04); g.blob((0, .20, .27), (.05, .09, .10), c * .8, 1, .05); g.tube([(0, -.10, .24), (0, -.15, .34), (0, -.17, .38)], [.07, .05, .045], c, 7); g.blob((0, -.18, .40), .05, c, 1, .02); g.add([(0, -.22, .40), (.02, -.215, .385), (0, -.28, .375), (-.02, -.215, .385)], [(0, 1, 2), (0, 2, 3), (1, 3, 2)], SAFF, var=0); g.blob((0, -.17, .455), (.015, .05, .03), C('#c8323a'), 1, .1); g.blob((0, -.22, .35), (.015, .02, .03), C('#c8323a'), 1); [g.tube([(s * .05, 0, .12), (s * .05, .0, 0), (s * .05, -.05, .005)], .011, SAFF, 4) for s in (-1, 1)]; [g.blob((s * .045, -.195, .415), .010, C('#241a2c'), 1, 0) for s in (-1, 1)]
    g = piece('parrot'); gr = C('#3f9a5a'); g.tube([(0, 0, 0), (0, 0, 1.25)], .025, WOOD, 6); g.lathe([(.16, 0), (.17, .02), (.03, .05)], WOOD, 10); g.tube([(-.2, 0, 1.25), (.2, 0, 1.25)], .02, WOOD, 6); g.blob((0, .0, 1.44), (.075, .085, .14), gr, 2, .03); g.blob((0, -.02, 1.62), .075, mix(gr, C('#eab03a'), .25), 2, .02); g.add([(0, .05, 1.36), (.05, .10, 1.10), (0, .12, 1.0), (-.05, .10, 1.10)], [(0, 1, 2, 3), (3, 2, 1, 0)], C('#2d6f9a'), var=0); [g.blob((s * .07, .02, 1.42), (.025, .07, .12), C('#c8323a'), 1, .05) for s in (-1, 1)]; g.tube([(0, -.085, 1.64), (0, -.125, 1.62), (0, -.12, 1.585)], [.03, .022, .006], C('#33283a'), 5); [(g.blob((s * .058, -.055, 1.64), .022, WHITE, 1, 0), g.blob((s * .064, -.068, 1.64), .011, C('#241a2c'), 1, 0)) for s in (-1, 1)]
    # Tariq's daughter, four months old, wrapped up to the chin. Lies along +x with her face turned up and out
    g = piece('bundle'); bl = C('#bfe0e0'); sk = C('#c98e5e'); g.tube([(-.20, 0, -.01), (-.14, 0, 0), (-.03, 0, .01), (.07, 0, .015), (.13, 0, .02)], [.035, .072, .092, .088, .072], bl, 11); [g.tube([(-.13 + k * .075, -.05, .085), (-.09 + k * .075, -.095, .01), (-.12 + k * .075, -.055, -.07)], [.012, .013, .010], C('#e07a8c'), 5) for k in range(3)]
    H = np.array([.205, -.012, .035]); f = np.array([.10, -.72, .69]); f /= np.linalg.norm(f); u = np.array([1., 0, 0]); u -= f * f.dot(u); u /= np.linalg.norm(u); rr = np.cross(f, u); on = lambda a, b, r=.1015: tuple(H + r * (f * math.cos(a) * math.cos(b) + rr * math.sin(a) * math.cos(b) + u * math.sin(b)))
    g.blob(tuple(H), (.10, .10, .10), sk, 3, .0); g.blob(tuple(H - f * .030 + u * .012), (.108, .108, .108), bl, 3, .0); g.tube([on(-.25, .62, .098), on(-.05, .82, .118), on(.12, .70, .13)], [.018, .013, .003], C('#33283a'), 5)
    for q in (-1, 1): g.tube([on(q * .20, -.02), on(q * .32, -.10), on(q * .46, -.09), on(q * .56, .0)], .0062, C('#33283a'), 4); P_ = [on(q * .60 + .13 * math.cos(t), -.36 + .10 * math.sin(t), .1025) for t in np.arange(8) * TAU / 8]; g.add(P_, [tuple(range(8)), tuple(range(8))[::-1]], C('#e2836e'), var=0)
    g.blob(on(0, -.14, .100), (.013, .013, .013), mix(sk, C('#e2836e'), .4), 1, 0)
    g = piece('wail'); P_ = [on(.19 * math.cos(t), -.50 + .17 * math.sin(t), .1035) for t in np.arange(12) * TAU / 12]; g.add(P_, [tuple(range(12)), tuple(range(12))[::-1]], C('#6e2430'), var=0); P_ = [on(.12 * math.cos(t), -.58 + .07 * math.sin(t), .1045) for t in np.arange(8) * TAU / 8]; g.add(P_, [tuple(range(8)), tuple(range(8))[::-1]], C('#e2707a'), var=0)      # her opinion, when she has one
    g = piece('book'); g.box((0, 0, .03), (.5, .36, .04), C('#8a3a3a'), .01); [g.grid(lambda u, v: [s * .24 * u, (v - .5) * .32, .06 + .045 * math.sin(u * 2.4)], 5, 1, lambda u, v: C('#f0e4c8') * (1 - .14 * (1 - u)), both=True, var=0) for s in (-1, 1)]; [g.box((s * .13, -.11 + k * .055, .112), (.15, .008, .004), C('#6b5a4a'), 0, cell=9) for s in (-1, 1) for k in range(5)]
    # bare earth under all of it, unseen, so that nobody who jumps against a leaning wall can come down inside the hill
    for x0, x1, y0, y1 in ((-26, 30, 40.2, 50), (-18.5, 18.5, 50, 85)): w.solid([[x0, y0, 5.19], [x1, y0, 5.19], [x1, y1, 5.19], [x0, y1, 5.19]], [(0, 1, 2, 3)])
    # two cracks nobody needs to be stuck in: beside the west tower, and behind the melons
    for x0, x1, y0, y1, z1 in ((-19.2, -17.0, 41.0, 46.2, 10.9), (-16.6, -10.9, 42.4, 43.3, 8.5)): w.solid([[x, y, z] for z in (G0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))], [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
    for k in (w, i, o): P.update(k.pts)
    floors(); return [w, i, o, FL], X, P

if __name__ == '__main__':
    import lib; lib.TOP = .66; reset(); t = time.time(); gs, X, P = build(); print('  built', round(time.time() - t, 1), 's', {g.name: g.n for g in gs}); lamps = sum((g.lamps for g in gs), []); obs = [to_object(g, lamps) for g in gs]; ex = [to_object(g, .42) for g in X]
    if '-nobake' not in sys.argv: [setattr(e, 'hide_render', True) for e in ex]; bake_ao(obs, soft=True); [setattr(e, 'hide_render', False) for e in ex]
    cg = Geo('pocket')
    for g in gs: cg.cF += [tuple(k + cg.cn for k in f) for f in g.cF]; cg.cV += g.cV; cg.cn += sum(len(v) for v in g.cV)
    col = collider(cg); col.hide_render = True; P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in lamps if l[3] != .8 and l[3] < 2]; P['_awn'] = sum((g.awn for g in gs), []); P['_doors'] = sum((g.doors for g in gs), []); export('pocket', obs + [col, veil(gs, 'pocket_eye')] + ex, P); print('  done', round(time.time() - t, 1), 's')
    if '-look' in sys.argv:
        for e in ex: e.hide_render = True
        p = shots(); V = dict(gate=((-4.4, 27, 7.0), (-5.4, 43, 8.4), 26), lane=((-5.4, 45.6, 6.7), (-5.4, 56, 7.3), 24), back=((-5.5, 54.5, 7.6), (-5.3, 44, 6.9), 28), upper=((-6.8, 57, 7.5), (5, 57, 8.4), 24), yard=((4.2, 62.6, 8.3), (1.8, 72, 8.6), 22), yard2=((9.5, 75.5, 8.6), (0, 66, 8.4), 22), garden=((7.2, 57.6, 8.4), (12, 53, 7.6), 22), roofs=((-9, 72, 16), (-3, 44, 9), 24), top=((22, 30, 34), (0, 62, 7), 26))
        for n, (e, l, f) in V.items():
            if len(sys.argv) < 4 or n in sys.argv: look(p + f'pocket_{n}.jpg', e, l, f, (900, 560))
