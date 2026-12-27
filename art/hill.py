"""What makes a town out of a lot of houses: somewhere to pray, somewhere to drink tea, and somewhere to look up to.

The mosque on the upper square, the tea place under the big tree, the school (a mat), and the long way up to the
Sultan's front door, with water running down the middle of it. Everything above the square is open to anybody.
It always has been. Nobody has ever told them.
"""
from kit import *
AX, Y0, Y1, Z0, Z1, N = 23.45, 41.4, 88.2, 5.2, 12.6, 9                     # the avenue: its middle, where it starts and stops, how high, and in how many flights
L, UP, FL = (Y1 - Y0) / N, (Z1 - Z0) / N, 2.1
TX0, TX1, TY = -15.0, 29.2, 106.0                                           # the terrace: from here to there, and the line of the palace's front wall
GX = 3.0                                                                     # the middle of the palace
MARB = [C('#ead9ba'), C('#e2cda8'), C('#f0e2c6'), C('#dec7a6'), C('#e6cfb2')]

def vine(g, P, r=.55, col=LEAF, flower=C('#d8437a'), n=46, size=.24):
    for p in P: leaves(g, p, (r * R(.8, 1.2), r * R(.35, .5), r * R(.7, 1.1)), col, n, size, flower)
def moon(g, x, y, z, r):
    """A small gilt crescent, lying on its back. z is the tip of whatever it is balanced on."""
    z += r * .95; A = np.linspace(math.radians(-218), math.radians(38), 17); g.tube([(x + r * math.cos(a), y, z + r * math.sin(a)) for a in A], [.012 + r * .20 * math.cos((a + math.pi / 2) * .66) ** 2 for a in A], GOLD, 6)
def cypress(g, x, y, z, h, r=.60):
    """A dark green flame."""
    c = mix(DEEP, LEAF, .30); prof = lambda t: r * float(np.interp(t, [0, .06, .22, .5, .78, 1], [.35, .84, 1, .82, .46, .03])); g.tube([(x, y, z - .1), (x, y, z + .7)], [.12, .09], mix(WOOD, STONE, .3), 6)
    g.lathe([(prof(t) * .86, .35 + t * (h - .35)) for t in (0, .06, .22, .5, .78, 1)], np.array([mix(c, C('#2b4a5a'), .5 - .3 * t) for t in (0, .06, .22, .5, .78, 1)]), 8, (x, y, z), sway=.10)
    for i in range(int(24 * h)):
        t = 1 - math.sqrt(R(0, 1)); a = R(0, TAU); q = prof(t) * R(.88, 1.10); d = np.array([math.cos(a), math.sin(a), 0]); s = np.array([-d[1], d[0], 0]); p = np.array([x, y, z + .35 + t * (h - .4)]) + d * q; b = np.array([-d[0] * .16, -d[1] * .16, 1.]); w, l = R(.09, .15), R(.26, .46); lit = float(d @ [-.6, -.5, 0]) * .5 + .5
        cc = mix(mix(c, C('#2f5a68'), .45), mix(c, C('#e8f0a0'), .30), smooth(.2, .95, lit + R(-.2, .2))); g.add([p - s * w, p - b * l * .35 + d * .03, p + s * w, p + b * l], [(0, 1, 2, 3)], cc, sway=.12 + .35 * t, var=.05)
def orange(g, x, y, z, h=2.5):
    g.tube([(x, y, z), (x + .04, y, z + h * .3), (x, y + .03, z + h * .55)], [.10, .08, .07], mix(WOOD, STONE, .3), 7); g.colbox((x, y, z + 1), (.4, .4, 2)); r = h * .33; c = (x, y, z + h * .72); leaves(g, c, (r, r, r * .92), C('#5c9a4a'), 80, .26)
    for i in range(11): a, e = R(0, TAU), R(-.7, .7); g.blob((c[0] + r * 1.02 * math.cos(a) * math.cos(e), c[1] + r * 1.02 * math.sin(a) * math.cos(e), c[2] + r * .92 * math.sin(e)), .085, C('#e8892f'), 1, 0, sway=.4)
def standard(g, x, y, z, h=2.7, sc=1.15):
    """A lamp on a post, for people who go home late."""
    g.lathe([(.24, 0), (.24, .16), (.15, .22), (.12, .34)], mix(LIME, SAND, .4), 8, (x, y, z)); g.tube([(x, y, z + .3), (x, y, z + h)], [.05, .035], mix(WOOD, DARKW, .4), 6); g.tube([(x, y, z + h - .02), (x, y - .16, z + h + .12), (x, y - .34, z + h + .06)], .022, DARKW, 5); lantern(g, x, y - .34, z + h - .42 * sc, sc, cord=.08); g.colbox((x, y, z + 1), (.24, .24, 2))
def kerb(g, x, y0, y1, z, h=.5, w=.5, col=None):
    """A low wall that is really a very long seat."""
    c = mix(LIME, SAND, .3) if col is None else col; g.box((x, (y0 + y1) / 2, z + h / 2 - .25), (w, y1 - y0, h + .4), c, .05, cell=1.4); g.box((x, (y0 + y1) / 2, z + h), (w + .14, y1 - y0 + .04, .10), mix(c, WHITE, .4), .03, cell=1.6); g.colbox((x, (y0 + y1) / 2, z + h / 2 - .2), (w + .1, y1 - y0, h + .5))
def rail(g, x0, y0, x1, y1, z, h=.92, gap=None):
    """A balustrade you can lean on and look at things."""
    ln = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0); c = mix(LIME, WHITE, .3)
    with g.at(x0, y0, z, rz=a):
        for u0, u1 in ([(0, ln)] if gap is None else [(0, gap[0]), (gap[1], ln)]):
            n = max(1, round((u1 - u0) / 2.3)); w = (u1 - u0) / n; g.colbox(((u0 + u1) / 2, 0, h / 2), (u1 - u0, .34, h)); g.box(((u0 + u1) / 2, 0, .09), (u1 - u0, .34, .20), c, .03, cell=2.4); g.box(((u0 + u1) / 2, 0, h - .05), (u1 - u0, .36, .11), mix(c, WHITE, .4), .03, cell=2.4)
            for i in range(n + 1): g.box((u0 + i * w, 0, h / 2 + .04), (.34, .40, h + .10), c, .04, cell=9); g.lathe([(.12, 0), (.17, .10), (.12, .22), (.02, .32)], mix(c, WHITE, .3), 8, (u0 + i * w, 0, h + .08))
            for i in range(n):
                m = max(3, round(w / .34))
                for k in range(m): q = u0 + i * w + .17 + (w - .34) * (k + .5) / m; g.lathe([(.055, .18), (.085, .34), (.05, .52), (.075, .70), (.055, h - .09)], c * .97, 6, (q, 0, 0))

def avenue(g, T, flags, archwall):
    """Nine short flights, with a stream down the middle that arrives before you do."""
    seed(88); x0, x1, r = AX - 3.0, AX + 3.0, .30; wet, deep = C('#4fb0b4'), C('#3f8f9c'); pl = mix(LIME, SAND, .3)
    for i in range(N):
        y, z = Y0 + i * L, Z0 + i * UP; m, e = y + L - FL, y + L; g.colbox((AX, (y + e) / 2, z - 1.5), (12.2, L, 3)); n = 5
        for a, b in ((x0, AX - r), (AX + r, x1)): flags(g, a, b, y, m, z, .92, MARB)
        for k in range(n):
            for a, b in ((x0, AX - r), (AX + r, x1)): g.box(((a + b) / 2, m + FL * (k + .5) / n, z + UP * (k + 1) / n - .3), (b - a, FL / n + .05, .6), mix(MARB[k % 5], WHITE, .15), .03, cell=1.5)
        g.solid([[x0, m - .3, z], [x1, m - .3, z], [x1, e, z + UP], [x0, e, z + UP]], [(0, 1, 2, 3)])
        for s in (-1, 1): g.box((AX + s * (r + .02), (y + m) / 2, z - .02), (.13, m - y, .14), mix(pl, WHITE, .4), .03, cell=1.5); g.box((AX + s * (r + .02), (m + e) / 2, z + UP / 2 - .12), (.13, FL, .10), mix(pl, WHITE, .4), .02, cell=9) if False else [g.box((AX + s * (r + .02), m + FL * (k + .5) / n, z + UP * (k + 1) / n - .1), (.13, FL / n + .03, .26), mix(pl, WHITE, .4), .02, cell=9) for k in range(n)]
        st = lambda u, v: mix(wet, WHITE, .30 * (float(noise3([u * 5, v * 2.2 + i * 3, 1.], 2., 3)) > .25)); g.grid(lambda u, v: [AX + (u - .5) * (2 * r - .06), y + (m - y) * v, z - .045], 3, 9, st, sway=.0, var=0)
        for k in range(n): a, b, h0, h1 = m + FL * k / n, m + FL * (k + 1) / n, z + UP * k / n - .045, z + UP * (k + 1) / n - .045; g.add([(AX - r + .03, a, h0), (AX + r - .03, a, h0), (AX + r - .03, a + .03, h1), (AX - r + .03, a + .03, h1), (AX - r + .03, b, h1), (AX + r - .03, b, h1)], [(0, 1, 2, 3), (3, 2, 5, 4)], np.array([wet, wet, mix(wet, WHITE, .75), mix(wet, WHITE, .75), wet, wet]), var=0)
        if i in (3, 6): star(g, AX, (y + m) / 2, z, 1.05, .40, .28); basin(g, AX, (y + m) / 2, z, 1.05, .40, .28); g.mark(f'wet{i}', AX, (y + m) / 2, z + .28, 1.05 * .84); g.mark(f'rill{i}', AX, (y + m) / 2, z + .5)
        for s, xk in ((-1, x0 - .25), (1, x1 + .25)):
            kerb(g, xk, y, m + .1, z); kerb(g, xk, m + .1, e, z + UP * .55, .52)
            if s < 0 and y < 47: continue                                                       # there's a house there
            xt = xk + s * 1.15; (cypress if (i + (s > 0)) % 2 else orange)(g, xt, y + .8, z, R(5.2, 6.4) if (i + (s > 0)) % 2 else R(2.4, 2.8)); fl = [C('#e06a8a'), C('#f3e2d0'), C('#d8574a')][(i + (s > 0)) % 3]
            for k in range(2): leaves(g, (xk + s * R(.75, 1.05), y + 2.2 + k * 1.5, z + .34), (R(.45, .62), R(.55, .75), R(.42, .55)), C('#5f9a50'), 42, .22, flower=fl)
        if i % 2 == 0: standard(g, x0 + .16, y + 1.5, z); g.mark(f'av{i}', x0 + .16, y + 1.5, z)
        else: standard(g, x1 - .16, y + 1.5, z)
    # the earth in the beds, and the walls that keep the neighbours out
    for i in range(N):
        y, z = Y0 + i * L, Z0 + i * UP
        for a, b in ((17.3 if y > 46 else 19.3, x0 - .3), (x1 + .3, 29.3)): g.add([(a, y, z + .03), (b, y, z + .03), (b, y + L, z + .03), (a, y + L, z + .03)], [(0, 1, 2, 3)], mix(C('#b98f62'), LEAF, .22), var=.02); g.add([(a, y, z - 1), (b, y, z - 1), (b, y, z + .03), (a, y, z + .03)], [(0, 1, 2, 3)], pl * .92)
        w = mix(CHALK, SAND, .3); g.box((29.25, y + L / 2, z + .9), (.42, L + .02, 4.4), w, .05, cell=1.6, blotch=.06, solid=True); g.box((29.25, y + L / 2, z + 3.12), (.58, L + .04, .14), mix(w, WHITE, .4), .03, cell=2.); g.colbox((29.25, y + L / 2, z + 3), (.4, L, 6))
        if y > 45: g.colbox((17.25, y + L / 2, z + 1.4), (.3, L, 4.4))
    vine(g, [(29.0, 52.3, 7.8 + 1.7), (29.0, 63.0, 9.4 + 1.8), (29.0, 73.6, 11.2 + 1.7), (29.0, 80.4, 12.0 + 1.9)], .8)
    # the gateway on the square: white, thin and open, so that what you see is the hill
    w = mix(LIME, WHITE, .35); x_ = 23.62
    with g.at(x_, 40.0, T):
        archwall(g, -4.4, 4.6, -.2, 6.7, 5.0, 5.7, 0, 1.4, w); alfiz(g, 5.0, 5.7, 0, w, 0, 0, .75, .14, tile=LAPIS); g.colbox((0, .7, 8), (9, 1.4, 3)); g.box((.1, .7, 6.72), (9.1, 1.6, .18), mix(w, WHITE, .5), .03, cell=2.)
        for k in range(10): q = -3.95 + k * .9; g.prism([(q - .30, 6.8), (q + .30, 6.8), (q + .30, 7.12), (q + .16, 7.12), (q, 7.45), (q - .16, 7.12), (q - .30, 7.12)], .05, .40, w, mix(w, WHITE, .5))
        for k in range(8): q = -3.9 + k * 1.114; g.add([(q - .2, -.012, 6.35), (q, -.012, 6.18), (q + .2, -.012, 6.35), (q, -.012, 6.52)], [(0, 1, 2, 3)], LAPIS if k % 2 else GOLD, var=0, blotch=0)
        for s in (-1, 1): g.lathe([(.52, 0), (.46, .4), (.44, 6.6), (.60, 6.9), (.60, 7.3), (.40, 7.3), (.38, 8.3), (.50, 8.4)], np.array([w * .95, w, w, w, w, w, w, mix(w, WHITE, .4)]), 12, (s * 3.75, -.12, 0)); dome(g, s * 3.75, -.12, 8.4, .56, C('#dfa53e'), solid=False); g.colbox((s * 3.75, -.12, 3), (.9, .9, 7)); lantern(g, s * 2.72, -.42, 3.1, 1.25, cord=.1); g.tube([(s * 2.72, 0, 3.72), (s * 2.72, -.42, 3.66)], .025, DARKW, 5)
        for a, b in ((-4.35, -3.4), (3.9, 4.7)): pass
    g.mark('avenue', AX, 41.0, T, 0)

@own
def sidegate(g, archwall, x, y, z):
    """The way out to the sand. There's one on either side. Nobody had noticed that they aren't locked."""
    w = mix(LIME, WHITE, .35)
    with g.at(x, y, z, rz=math.pi / 2):
        archwall(g, -1.85, 1.85, -.1, 4.5, 2.4, 3.5, -.42, .42, w); g.box((0, 0, 4.54), (4.0, 1.04, .16), mix(w, WHITE, .5), .03, cell=2.); [alfiz(g, 2.4, 3.5, s * .42, w, 0, 0, .34, .10, tile=LAPIS) for s in (-1,)]
        for k in range(5): q = -1.44 + k * .72; g.prism([(q - .24, 4.6), (q + .24, 4.6), (q + .24, 4.86), (q + .12, 4.86), (q, 5.10), (q - .12, 4.86), (q - .24, 4.86)], -.17, .17, w, mix(w, WHITE, .5))
        lantern(g, 0, 0, 2.86, 1.25, cord=.45); g.solid([[-1.2, -1.0, 0], [1.2, -1.0, 0], [1.2, 1.0, 0], [-1.2, 1.0, 0]], [(0, 1, 2, 3)])

def terrace(g, flags, archwall, rugflat, steps, palms):
    """The best view in Port Marjan, and nobody on it."""
    seed(406); z = Z1; pl = mix(LIME, SAND, .25); sea_ = lambda a, b, c, d: flags(g, a, b, c, d, z, 1.35, MARB)
    g.colbox(((TX0 + TX1) / 2, (Y1 + TY + 3) / 2, z - 2), (TX1 - TX0, TY + 3 - Y1, 4)); PX0, PX1, PY0, PY1 = GX - 1.5, GX + 1.5, 91.4, 100.6; B = [(-12.6, -1.6, 91.6, 100.4), (7.6, 17.4, 91.6, 100.4)]
    for a, b, c, d in ((TX0, TX1, Y1, 91.4), (TX0, TX1, 100.6, TY), (TX0, B[0][0], 91.4, 100.6), (B[0][1], PX0, 91.4, 100.6), (PX1, B[1][0], 91.4, 100.6), (B[1][1], TX1, 91.4, 100.6)): sea_(a, b, c, d)
    # the long pool, pointing at the front door
    for a, b, c, d in ((PX0 - .2, PX1 + .2, PY0 - .2, PY0 + .2), (PX0 - .2, PX1 + .2, PY1 - .2, PY1 + .2), (PX0 - .2, PX0 + .2, PY0 + .2, PY1 - .2), (PX1 - .2, PX1 + .2, PY0 + .2, PY1 - .2)): g.box(((a + b) / 2, (c + d) / 2, z + .14), (b - a, d - c, .56), mix(pl, WHITE, .4), .05, cell=1.4, solid=True)
    g.grid(lambda u, v: [PX0 + .2 + (PX1 - PX0 - .4) * u, PY0 + .2 + (PY1 - PY0 - .4) * v, z + .26], 5, 14, lambda u, v: mix(C('#4fb0b4'), mix(C('#3f8f9c'), INDIGO, .25), smooth(.0, .5, min(u, 1 - u) + .15)), var=0); g.mark('wetL', GX, (PY0 + PY1) / 2, z + .26); [g.colbox((GX, PY0 + 2.0 + k * 2.6, z + .3), (.4, .4, .6)) for k in range(3)]
    for i in range(13): a, b = PX0 + R(.5, 2.5), PY0 + R(.6, 8.6); q = R(.16, .30); g.lathe([(q, .27), (.02, .275)][::-1] if False else [(0.01, .275), (q, .27)][::-1], mix(LEAF, C('#9ac07a'), R(0, .5)), 9, (a, b, z), a0=R(0, 6), a1=None, var=.05); i % 3 == 0 and g.lathe([(.03, .28), (.12, .33), (.09, .42), (.02, .45)], C('#f0b8c8'), 7, (a + .05, b, z), var=.05)
    for k in range(3): g.lathe([(.16, .28), (.10, .36), (.05, .44), (.22, .58), (.24, .62), (.18, .60), (.02, .56)], mix(pl, WHITE, .5), 10, (GX, PY0 + 2.0 + k * 2.6, z)); g.mark(f'jet{k}', GX, PY0 + 2.0 + k * 2.6, z + .62)
    # two square gardens, cut in four the way gardens in stories are
    for bi, (a, b, c, d) in enumerate(B):
        mx, my = (a + b) / 2, (c + d) / 2; fl = [C('#e06a8a'), C('#d8574a')][bi]
        g.add([(a, c, z + .10), (b, c, z + .10), (b, d, z + .10), (a, d, z + .10)], [(0, 1, 2, 3)], mix(C('#a9885c'), LEAF, .45), var=.03, blotch=.12); g.colbox((mx, my, z), (b - a, d - c, .5))
        for u0, u1, v0, v1 in ((a, b, c - .12, c + .12), (a, b, d - .12, d + .12), (a - .12, a + .12, c, d), (b - .12, b + .12, c, d)): g.box(((u0 + u1) / 2, (v0 + v1) / 2, z + .12), (max(.24, u1 - u0), max(.24, v1 - v0), .42), mix(pl, WHITE, .3), .04, cell=1.5)
        for u0, u1, v0, v1 in ((mx - .62, mx + .62, c, d), (a, b, my - .62, my + .62)): g.add([(u0, v0, z + .17), (u1, v0, z + .17), (u1, v1, z + .17), (u0, v1, z + .17)], [(0, 1, 2, 3)], MARB[2], var=.02)
        star(g, mx, my, z + .12, .95, .38, .26); basin(g, mx, my, z + .12, .95, .38, .26); g.mark(f'wet{7 + bi}', mx, my, z + .38, .95 * .84)
        for sx in (-1, 1):
            for sy in (-1, 1):
                cx, cy = mx + sx * (b - a) * .29, my + sy * (d - c) * .29; orange(g, cx, cy, z + .1, R(2.6, 3.1)); cypress(g, mx + sx * (b - a) * .455, my + sy * (d - c) * .43, z + .1, R(5.4, 6.6))
                for k in range(5): leaves(g, (cx + R(-1.5, 1.5), cy + R(-1.1, 1.1), z + .32), (R(.4, .7), R(.4, .7), R(.32, .5)), mix(LEAF, OLIVE, R(0, .5)), 34, .22, flower=fl if k % 2 else C('#f6ead6'))
    # the edge, and the drop behind it, which is somebody else's garden
    w = mix(CHALK, SAND, .32); g.box(((TX0 + AX - 3.4) / 2, Y1 + .3, 8.3), (AX - 3.4 - TX0, .7, 8.7), w, .06, cell=1.5, blotch=.07, solid=True); g.box((TX0 + .3, (Y1 + TY) / 2, 8.3), (.7, TY - Y1 + 1, 8.7), w, .06, cell=1.5, blotch=.07, solid=True); g.box(((TX0 + AX - 3.4) / 2, Y1 + .26, z - .06), (AX - 3.3 - TX0, .86, .2), mix(w, WHITE, .4), .03, cell=2.)
    for i in range(9):
        q = TX0 + 2.0 + i * 3.7
        with g.at(q, Y1 - .05, 5.6): P = keel(2.3, 5.4, 10); g.add([(p, -.015, h_) for p, h_ in P], [tuple(range(len(P)))], w * .80, var=0); alfiz(g, 2.3, 5.4, 0, w, 0, 0, .26, .13)
    G0, G1 = 11.5 - .8 - TX0, 11.5 + .8 - TX0; rail(g, TX0 + .2, Y1 + .22, AX - 3.45, Y1 + .22, z, gap=(G0 - .2, G1 - .2)); sidegate(g, archwall, TX0 + .22, 96.4, z); rail(g, TX0 + .22, TY - .3, TX0 + .22, Y1 + .3, z, gap=(TY - .3 - 98.2, TY - .3 - 94.6))
    steps(g, 11.5, 83.9, Y1 + .12, 10.4, z, 1.35, MARB[1]); g.box((11.5, 86.1, 9.9), (1.5, 4.2, 1.2), w, .05, cell=1.4) ; [g.box((11.5 + s * .74, 86.0 + k * .7, 11.35 + k * .366), (.16, .78, .62), mix(w, WHITE, .2), .03, cell=9, solid=True) for s in (-1, 1) for k in (-2.4, -1.4, -.4, .6, 1.6, 2.6)]          # the way up for people who have come along the top of the wall
    vine(g, [(-9.5, Y1 - .2, 10.4), (1.6, Y1 - .2, 9.6), (4.8, Y1 - .2, 11.0), (16.2, Y1 - .2, 10.2)], 1.0)
    # garden walls either side of the gate, with the drums of the palace coming up behind them
    for a, b in ((TX0 - .1, GX - 6.6), (GX + 6.6, TX1 + .3)):
        c = mix(LIME, SAND, .25); g.box(((a + b) / 2, TY + .7, z + 2.0), (b - a, .6, 4.8), c, .05, cell=1.3, blotch=.05, solid=True); g.colbox(((a + b) / 2, TY + .7, z + 5), (b - a, .6, 6)); g.box(((a + b) / 2, TY + .66, z + 4.42), (b - a + .06, .82, .16), mix(c, WHITE, .4), .03, cell=2.); n = int((b - a) / 2.7)
        for i in range(n):
            q = a + (b - a) * (i + .5) / n
            with g.at(q, TY + .4, z): lit = i % 2 == 0; P = keel(1.35, 2.7, 10, 0, .45); g.add([(p, -.015, h_) for p, h_ in P], [tuple(range(len(P)))], mix(C('#4a6a86'), LAPIS, .3) if lit else c * .82, glow=.75 if lit else 0, var=0); lit and bars(g, [(-.67, .45), (.67, .45), (.67, 2.3), (-.67, 2.3)], -.03, mix(SEAG, WOOD, .5), .22); alfiz(g, 1.35, 2.7, 0, c, 0, .45, .24, .10, tile=GLAZE if lit else LAPIS)
        m = int((b - a) / 1.0)
        for i in range(m): q = a + (b - a) * (i + .5) / m; g.prism([(q - .32, z + 4.5), (q + .32, z + 4.5), (q + .22, z + 4.78), (q, z + 5.02), (q - .22, z + 4.78)], TY + .45, TY + .8, c, mix(c, WHITE, .5))
    for a, b in ((Y1 - .3, 94.6), (98.2, TY + .3)): g.box((TX1 + .05, (a + b) / 2, z + 1.2), (.44, b - a, 4.6), w, .05, cell=1.6, blotch=.06, solid=True); g.colbox((TX1 + .05, (a + b) / 2, z + 4), (.44, b - a, 5)); g.box((TX1 + .05, (a + b) / 2, z + 3.55), (.6, b - a, .14), mix(w, WHITE, .4), .03, cell=2.)
    g.box((TX1 + .05, 96.4, z - .8), (.44, 3.6, 1.55), w, .03, cell=1.6, solid=True); sidegate(g, archwall, TX1 + .05, 96.4, z); vine(g, [(TX1 - .2, 92.5, z + 2.4), (TX1 - .2, 97.4, z + 2.8), (TX1 - .2, 102.6, z + 2.3)], .9)
    # a round pavilion at the top of the avenue: four pillars, a gilt lid and a seat all the way round
    def bench(a): a0, a1 = a + .10, a + TAU / 8 - .10; P = [(r * math.cos(q), r * math.sin(q)) for q in (a0, (a0 + a1) / 2, a1) for r in (1.72, 2.2)]; g.add([(p, q, .62) for p, q in P] + [(p, q, .2) for p, q in P], [(0, 1, 3, 2), (2, 3, 5, 4), (0, 2, 8, 6), (2, 4, 10, 8), (3, 1, 7, 9), (5, 3, 9, 11)], mix(c, SAND, .2)); g.colbox((1.95 * math.cos((a0 + a1) / 2), 1.95 * math.sin((a0 + a1) / 2), .4), (.7, .7, .5))
    with g.at(AX, 98.6, z):
        g.lathe([(2.5, 0), (2.5, .16), (2.36, .20), (0.02, .21)], MARB[2], 20); g.colbox((0, 0, .05), (4.2, 4.2, .3)); c = mix(LIME, WHITE, .3)
        for i in range(8):
            a = i * TAU / 8 + TAU / 16; x, y = 2.05 * math.cos(a), 2.05 * math.sin(a); g.lathe([(.17, .2), (.17, .34), (.10, .40), (.09, 2.7), (.19, 2.95), (.19, 3.05)], c, 8, (x, y, 0)); g.colbox((x, y, 1.5), (.26, .26, 3))
            if i not in (1, 5): bench(a)
            A = [(-.72, 3.0), (-.62, 3.3), (-.36, 3.62), (0, 3.86), (.36, 3.62), (.62, 3.3), (.72, 3.0)]; b = a + TAU / 16
            with g.at(1.90 * math.cos(b), 1.90 * math.sin(b), 0, rz=b + math.pi / 2):
                for y_, sg in ((-.12, 1), (.12, -1)): [g.add([(p0[0], y_, p0[1]), (p1[0], y_, p1[1]), (p1[0], y_, 4.1), (p0[0], y_, 4.1)], [(0, 1, 2, 3)[::sg]], c) for p0, p1 in zip(A[:-1], A[1:])]
                [g.add([(p0[0], -.12, p0[1]), (p1[0], -.12, p1[1]), (p1[0], .12, p1[1]), (p0[0], .12, p0[1])], [(3, 2, 1, 0)], c * .8) for p0, p1 in zip(A[:-1], A[1:])]
        g.lathe([(2.06, 4.0), (2.34, 4.06), (2.34, 4.22), (1.9, 4.26)], mix(c, WHITE, .4), 24); g.lathe([(2.0, 4.05), (.02, 4.1)][::-1] if False else [(.02, 4.02), (2.1, 4.02)], c * .72, 24); dome(g, 0, 0, 4.2, 1.95, C('#dfa53e'), ribs=16, solid=False, tall=.9); lantern(g, 0, 0, 2.7, 1.8, cord=.9); star(g, 0, 0, .2, .8, .34, .24)
    g.mark('pavilion', AX, 97.2, z + .2, 0)
    for x, y in ((GX - 3.2, 90.1), (GX + 3.2, 90.1), (GX - 3.2, 101.9), (GX + 3.2, 101.9), (-13.6, 90.0), (-13.6, 102.4), (19.0, 90.0), (19.0, 102.4), (27.6, 91.0), (27.6, 103.4)): standard(g, x, y, z, 2.9, 1.25)
    for x, y in ((-6.4, 104.7), (12.4, 104.7), (17.6, 104.7), (-11.4, 104.7), (22.6, 104.7), (27.2, 104.6)): pot(g, x, y, z, .42, plant=True)
    for x, y, h in ((26.6, 89.9, 6.6), (27.9, 99.4, 7.4), (-13.9, 100.3, 7.0)): palm(palms, x, y, z, h, (R(-.6, .6), R(-.6, .2)))
    g.mark('terrace', 6.8, 90.0, z, 0); g.mark('front', GX, TY - 2.8, z, math.pi)
    c = mix(LIME, WHITE, .3)
    with g.at(AX, 98.6, z): bench(TAU / 8 + TAU / 16)      # and one across the back, where you can see over the fountain to the city and the sea. Last, so that the dice fall the same way for everything else

def gatehouse(g, archwall):
    """The front door. It is seven times as tall as the man who lives behind it."""
    seed(30); hi = mix(C('#ecd8ae'), WHITE, .35); c = mix(C('#ecd8ae'), WHITE, .12); gilt = C('#dfa53e'); W, H, zt = 5.2, 9.4, 14.6
    with g.at(GX, TY, Z1):
        for k in range(3): g.box((0, -1.35 + k * .45, .5 * (k + 1) / 3 - .25), (9.0 - k * 1.1, 2.7 - k * .9, .5), MARB[k], .04, cell=1.4)
        g.solid([[-4.3, -2.9, 0], [4.3, -2.9, 0], [4.3, -1.0, .5], [-4.3, -1.0, .5]], [(0, 1, 2, 3)]); g.colbox((0, 3.0, .25 - .5), (8.6, 8.2, 1.5))
        archwall(g, -5.4, 5.4, .5, zt, W, H, 0, 1.5, c, inner=mix(LAPIS, c, .55)); alfiz(g, W, H, 0, hi, 0, .5, .95, .22, tile=LAPIS); g.colbox((0, .75, 17), (10.8, 1.5, 5))
        # the band of writing nobody can read any more, and small windows over it
        g.box((0, -.03, 12.05), (10.4, .12, .86), LAPIS, .02, cell=9)
        for i in range(11): q = -4.75 + i * .95; g.add([(q - .28, -.10, 12.05), (q, -.10, 11.74), (q + .28, -.10, 12.05), (q, -.10, 12.36)], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0, blotch=0)
        for i in range(7): q = -4.2 + i * 1.4; P = keel(.62, 1.25, 8, q, 12.9); g.add([(a, -.02, b) for a, b in P], [tuple(range(len(P)))], C('#46597c'), glow=1, var=0, blotch=0); alfiz(g, .62, 1.25, 0, hi, q, 12.9, .14, .08)
        g.box((0, .7, zt), (11.0, 1.9, .3), hi, .04, cell=2.); n = 12
        for i in range(n): q = -5.0 + i * 10 / (n - 1); g.prism([(q - .33, zt + .1), (q + .33, zt + .1), (q + .33, zt + .5), (q + .18, zt + .5), (q, zt + .95), (q - .18, zt + .5), (q - .33, zt + .5)], -.2, .2, hi, mix(hi, WHITE, .4))
        for s in (-1, 1):
            g.lathe([(1.62, -2), (1.55, 1.2), (1.45, 1.4), (1.42, 11.2), (1.42, 11.25), (1.42, 11.95), (1.42, 12.0), (1.40, 14.2), (1.82, 14.9), (1.82, 15.7), (1.3, 15.7)], np.array([c * .95, c, hi, c, GLAZE, GLAZE, c, c, hi, hi, hi]), 18, (s * 6.0, .5, 0)); g.colbox((s * 6.0, .5, 5), (2.5, 2.5, 12)); dome(g, s * 6.0, .5, 15.7, 1.42, gilt, ribs=12, solid=False, tall=1.05)
            g.lathe([(1.10, 15.7), (1.10, 15.72)], hi, 12, (s * 6.0, .5, 0))
            for k, (zz, lit) in enumerate(((4.6, 1), (8.2, 1))):
                with g.at(s * 6.0, .5 - 1.44, 0): P = keel(.62, 1.5, 8, 0, zz); g.add([(a, -.03, b) for a, b in P], [tuple(range(len(P)))], C('#46597c'), glow=lit, var=0, blotch=0); alfiz(g, .62, 1.5, .0, hi, 0, zz, .14, .07, tile=GLAZE)
            q = s * 4.02; cc = mix(MADDER, C('#7a2434'), .35); cloth(g, lambda u, v: [q + (u - .5) * .92, -.34 - .05 * math.sin(u * 6 + v * 7) * v, 10.6 - v * 5.2], 6, [(0, .03, SAFF), (.03, .10, cc), (.10, .13, SAFF), (.13, .82, cc), (.82, .86, SAFF), (.86, .97, cc), (.97, 1, SAFF)], lambda u, v: .22 * v); g.tube([(q - .6, -.32, 10.62), (q + .6, -.32, 10.62)], .035, GOLD, 6)
            lantern(g, s * 3.05, -.55, 4.0, 2.1, cord=.25); g.tube([(s * 3.05, 0, 5.2), (s * 3.05, -.55, 5.02)], .04, DARKW, 5); pot(g, s * 3.7, -2.35, 0, .46, plant=True)
        # inside the arch: the doors go here (x_gateL, x_gateR), and over them a fan of coloured glass
        for a, b in ((-W / 2 - .1, -W / 2 + .06), (W / 2 - .06, W / 2 + .1)): g.box(((a + b) / 2, 1.5, 3.2), (b - a, .3, 5.6), mix(WOOD, DARKW, .4), .02, cell=9)
        g.box((0, 1.5, 6.12), (W + .1, .34, .34), mix(WOOD, DARKW, .4), .03, cell=2.); r = W / 2 - .02; sp = H - W / 2 + .5; F = [(r, 6.28), (r, sp)] + [(r * math.cos(a), sp + r * math.sin(a) * (1 + .3 * max(0, 1 - abs(math.cos(a)) * 1.4))) for a in np.linspace(0, math.pi, 15)] + [(-r, sp), (-r, 6.28)]; gl = [C('#d8a24a'), C('#3f8f9a'), C('#c8574a'), C('#d8a24a'), C('#4a7aa8')]; o = (0, 6.28)
        for k, (a, b) in enumerate(zip(F[:-1], F[1:])): g.add([(o[0], 1.5, o[1]), (a[0], 1.5, a[1]), (b[0], 1.5, b[1])], [(0, 1, 2)], gl[(k // 2) % 5], glow=1, var=0, blotch=0)
        for k in range(1, len(F) - 1, 2): d = np.array([F[k][0], F[k][1] - o[1]]); g.tube([(0, 1.44, o[1]), (F[k][0], 1.44, F[k][1])], .035, DARKW, 4, cap=False)
        for q in (.36, .68): g.tube([(F[k][0] * q, 1.43, o[1] + (F[k][1] - o[1]) * q) for k in range(len(F))], .03, DARKW, 4, cap=False)
        # the hall just inside, for when they stand open
        v = C('#c98f5c'); fl = C('#a8573a'); y1 = 8.0
        g.add([(-3.4, 1.6, .5), (3.4, 1.6, .5), (3.4, y1, .5), (-3.4, y1, .5)], [(0, 1, 2, 3)], fl, glow=.18); [g.add([(-1.3 + .0, 1.7 + k * 1.05, .515), (1.3, 1.7 + k * 1.05, .515), (1.3, 2.6 + k * 1.05, .515), (-1.3, 2.6 + k * 1.05, .515)], [(0, 1, 2, 3)], [MADDER, C('#8a2f3a')][k % 2], glow=.2) for k in range(6)]
        for s in (-1, 1): p = [(s * 3.4, 1.6, .5), (s * 3.4, y1, .5), (s * 3.4, y1, 8.2), (s * 3.4, 1.6, 8.2)]; g.add(p[::-s], [(0, 1, 2, 3)], v, glow=.34); g.colbox((s * 3.7, 4.8, 3), (.5, 6.6, 6)); [lantern(g, s * 2.9, 3.0 + k * 2.2, 3.4, 1.3, cord=2.0) for k in range(2)]
        g.add([(-3.4, y1, .5), (3.4, y1, .5), (3.4, y1, 8.2), (-3.4, y1, 8.2)], [(0, 1, 2, 3)], v * .9, glow=.40); g.add([(-3.4, 1.6, 8.2), (3.4, 1.6, 8.2), (3.4, y1, 8.2), (-3.4, y1, 8.2)], [(3, 2, 1, 0)], v * .6, glow=.2); g.colbox((0, y1 + .2, 3), (7, .4, 6)); alfiz(g, 3.0, 5.4, y1, hi, 0, .5, .5, .15, tile=LAPIS); P = keel(3.0, 5.4, 12, 0, .5); g.add([(a, y1 - .03, b) for a, b in P], [tuple(range(len(P)))], C('#7a2434'), glow=.35, var=0)
    g.mark('palace', GX, TY - 1.1, Z1 + .5, math.pi)

def gateleaves():
    """The two great leaves, and in one of them the little door that everybody would have used, if there had been an everybody."""
    out = []; wd = mix(C('#8a4a2c'), DARKW, .15); h, w = 5.6, 2.56; HX = [0.92, 1.86]                    # where the little door is, measured from the middle of the gate
    for n, s in (('x_gateL', -1), ('x_gateR', 1)):
        g = Geo(n); X = lambda a: s * (a - w - .02) + 0.                                              # local x: 0 at the hinge, reaching to the middle
        parts = [(.02, w, 0, h)] if s < 0 else [(.02, HX[0], 0, h), (HX[1], w, 0, h), (HX[0], HX[1], 1.84, h)]
        for a, b, c, d in parts:
            k = max(1, round((b - a) / .36))
            for i in range(k): u0, u1 = a + (b - a) * i / k, a + (b - a) * (i + 1) / k; g.box(((X(u0) + X(u1)) / 2, 0, (c + d) / 2), (u1 - u0 - .012, .14, d - c - .01), mix(wd, WOOD, R(0, .4)), .015, cell=1.4, var=.04)
        for z in (.35, 2.15, 3.7, 5.2):
            for a, b in ([(.04, w - .02)] if s < 0 or z > 1.9 else [(.04, HX[0] - .02), (HX[1] + .02, w - .02)]):
                g.box(((X(a) + X(b)) / 2, -.085, z), (b - a, .05, .20), mix(DARKW, GOLD, .12), .015, cell=9); m = max(2, round((b - a) / .24))
                for i in range(m): g.lathe([(.05, 0), (.045, .02), (.0, .045)], GOLD, 7, (0, 0, 0)) if False else g.blob((X(a + (b - a) * (i + .5) / m), -.115, z), (.05, .035, .05), GOLD, 1, 0)
        q = X(w * .32 if s < 0 else .46); g.blob((q, -.12, 3.02), (.15, .07, .15), GOLD, 2, 0); g.tube([(q + .27 * math.sin(a), -.17, 2.76 - .27 * math.cos(a) + .0) for a in np.linspace(0, TAU, 21)], .036, GOLD, 7, cap=False)               # knockers the size of a hat, where nobody can reach
        out.append(g)
    g = Geo('x_wicket'); w0 = HX[1] - HX[0]                                                                  # hinge at local 0, reaching to -x
    for i in range(3): g.box((-w0 * (i + .5) / 3, 0, .92), (w0 / 3 - .012, .10, 1.80), mix(wd, WOOD, .3 + .15 * i), .012, cell=9)
    for z in (.4, 1.45): g.box((-w0 / 2, -.06, z), (w0 - .08, .035, .11), mix(DARKW, GOLD, .12), .01, cell=9); [g.blob((-w0 * (i + .5) / 4, -.085, z), .024, GOLD, 1, 0) for i in range(4)]
    g.blob((-w0 * .74, -.085, 1.12), .05, GOLD, 1, 0); g.tube([(-w0 * .74 + .075 * math.sin(a), -.11, 1.04 - .075 * math.cos(a)) for a in np.linspace(0, TAU, 13)], .013, GOLD, 5, cap=False); out.append(g)
    return out
def mosque(g, T):
    """White, plain and cool, with a door that is never shut. The dome is the colour of the sea on a good day."""
    seed(5); w = mix(LIME, WHITE, .35); BL = C('#2f7f93')
    with house(g, 6.2, 45, 12, 9, 6.0, WHITE, z=T, par=1) as h:
        [window(g, i, 1.4, 1, 1.9, h.f, BL, shut=False) for i in (-4.7, -3.0, 3.0)]; dome(g, 0, .3, 6.0, 3.6, ribs=20, tall=.86); moon(g, 0, .3, 6.0 + 3.6 * (.34 + 1.58 * .86) + 1.40, .34); dome(g, -4.4, -2.4, 6, 1.15); dome(g, 4.0, 2.8, 6, 1.15)
        for i in range(-5, 5):
            if abs(i) > 1: c = [LAPIS, GLAZE][i % 2]; g.box((i * 1.02 + .2 * (i > 0), h.f - .02, 4.75), (1.0, .05, .5), c, .01); g.add([(i * 1.02 + .2 * (i > 0) + a, h.f - .06, 4.75 + b) for a, b in ((-.2, 0), (0, -.18), (.2, 0), (0, .18))], [(0, 1, 2, 3)], mix(GOLD, WHITE, .3), var=0)
        # the porch: a tall arch with a small door at the back of it
        y = h.f; d = 1.0; z1 = 7.7; W_, H_ = 2.7, 5.9
        import pocket as _p
        _p.archwall(g, -2.05, 2.05, 0, z1, W_, H_, y - d, y + .02, w, inner=mix(LAPIS, w, .45)); alfiz(g, W_, H_, y - d, w, 0, 0, .55, .12, tile=LAPIS); g.colbox((0, y - d / 2, z1 + .6), (4.1, d, 1.2)); g.box((0, y - d / 2, z1), (4.3, d + .2, .18), mix(w, WHITE, .5), .03, cell=2.)
        for k in range(5): q = -1.6 + k * .8; g.prism([(q - .28, z1 + .05), (q + .28, z1 + .05), (q + .20, z1 + .32), (q, z1 + .58), (q - .20, z1 + .32)], y - d, y - d + .28, w, mix(w, WHITE, .5))
        for s in (-1, 1): g.lathe([(.24, 0), (.20, .3), (.19, z1 + .2), (.27, z1 + .4), (.27, z1 + .55)], w, 10, (s * 2.02, y - d, 0)); dome(g, s * 2.02, y - d, z1 + .55, .26, GLAZE, solid=False)
        P = keel(1.5, 3.0, 10, 0, .16); g.add([(a, y - .03, b) for a, b in P], [tuple(range(len(P)))], np.array([mix(C('#c98a4a'), C('#6a4a4a'), min(1, b / 3.2)) for a, b in P]), glow=.75, var=0, blotch=0); alfiz(g, 1.5, 3.0, y, mix(LIME, SAND, .2), 0, .16, .24, .10, tile=GLAZE); g.lamp(0, y - .5, 3.6, 1.1); lantern(g, 0, y - .55, 3.55, 1.2, cord=1.5)
        c = C('#2f7a5f'); cloth(g, lambda u, v: [-.72 + u * .78 * (1 - .28 * math.sin(math.pi * min(1, v * 1.25)) * u), y - .10 - .05 * math.sin(u * 17), 2.92 - .30 * (u - .55) ** 2 * 2 - v * 2.62], 9, [(0, .07, SAFF), (.07, .86, c), (.86, .90, SAFF), (.90, 1, c)], lambda u, v: .12 * v)          # a heavy green curtain, pushed to one side by a thousand shoulders
        g.box((0, y - d / 2 - .25, .02), (4.6, d + 1.3, .24), MARB[2], .04, cell=1.4, solid=True); g.box((3.15, y - .32, .30), (1.7, .5, .05), PALEW, .01, cell=9); g.box((3.15, y - .32, .62), (1.7, .5, .05), PALEW, .01, cell=9); [g.box((3.15 + s * .82, y - .32, .33), (.05, .5, .66), WOOD, .01, cell=9) for s in (-1, 1)]; g.colbox((3.15, y - .32, .3), (1.7, .5, .7)); g.mark('mosque', 0, y - d - 1.1, 0, 0); g.mark('shoes', 0, y - d - .2, .14)
    # the minaret, on the corner
    x, y = 12.0, 40.95; t = mix(LIME, WHITE, .3)
    with g.at(x, y, T):
        g.box((0, 0, 3.0), (1.9, 1.9, 6.4), t, .07, cell=1.0); g.box((0, 0, .15), (2.1, 2.1, .6), mix(t, STONE, .4), .05); g.box((0, 0, 6.2), (2.12, 2.12, .22), mix(t, WHITE, .5), .04); P = keel(.9, 2.7, 9, 0, 1.6); g.add([(a, -.965, b) for a, b in P], [tuple(range(len(P)))], t * .84, var=0); alfiz(g, .9, 2.7, -.95, t, 0, 1.6, .22, .09, tile=GLAZE)
        g.lathe([(1.08, 6.3), (.86, 7.1), (.84, 9.2), (.84, 9.22), (.83, 9.75), (.83, 9.78), (.80, 12.0), (.80, 12.02), (.80, 12.5), (.80, 12.52), (.79, 12.8), (.92, 13.0), (1.00, 13.12), (1.10, 13.3), (1.30, 13.5), (1.30, 13.62)], np.array([t, t, t, GLAZE, GLAZE, t, t, LAPIS, LAPIS, t, t, mix(t, SAND, .3), t, mix(t, SAND, .3), t, t]), 16)
        g.lathe([(1.30, 13.62), (.4, 13.64)], mix(t, SAND, .2), 16); g.lathe([(1.30, 13.62), (1.30, 14.4), (1.20, 14.4), (1.20, 13.64)], np.array([t, mix(t, WHITE, .5), mix(t, WHITE, .5), t * .9]), 16)
        for i in range(16): a = i * TAU / 16; g.add([(1.312 * math.cos(a + u), 1.312 * math.sin(a + u), 14.0 + v) for u, v in ((-.1, 0), (0, -.24), (.1, 0), (0, .24))], [(0, 1, 2, 3)], GLAZE if i % 2 else LAPIS, var=0, blotch=0)
        g.lathe([(.52, 13.6), (.50, 16.3), (.68, 16.5), (.68, 16.66), (.5, 16.66)], np.array([t, t, t, mix(t, WHITE, .5), t]), 12); [g.add([(.525 * math.cos(a + u), .525 * math.sin(a + u), v) for u, v in ((-.32, 13.75), (.32, 13.75), (.32, 14.9), (0, 15.35), (-.32, 14.9))], [(0, 1, 2, 3, 4)], C('#4a5570'), glow=1, var=0, blotch=0) for a in np.arange(4) * TAU / 4 - math.pi / 2]
        dome(g, 0, 0, 16.6, .72, solid=False, tall=1.15); moon(g, 0, 0, 16.6 + .72 * (.34 + 1.58 * 1.15) + .66, .24); g.colbox((0, 0, 8), (1.9, 1.9, 18)); g.lamp(0, -1.0, 14.6, .9); g.mark('minaret', 0, 0, 14.4)

def takht(g, x, y, z, w, d, rz, a, b, c, rugflat):
    """A low wooden platform for doing nothing on, with company."""
    with g.at(x, y, z, rz=rz):
        for sx in (-1, 1):
            for sy in (-1, 1): g.lathe([(.05, 0), (.07, .08), (.045, .2), (.06, .34)], WOOD, 7, (sx * (w / 2 - .1), sy * (d / 2 - .1), 0))
        g.box((0, 0, .36), (w, d, .12), mix(WOOD, PALEW, .3), .02, cell=.8); g.colbox((0, 0, .21), (w, d, .42))
        for cx, cy, ww, dd in ((0, d / 2 - .03, w, .06), (-w / 2 + .03, .1, .06, d - .3), (w / 2 - .03, .1, .06, d - .3)):
            g.box((cx, cy, .80), (ww, dd, .07), WOOD, .015, cell=1.); n = max(3, int(max(ww, dd) / .16)); [g.box((cx + (ww - .1) * ((i + .5) / n - .5) * (ww > dd), cy + (dd - .1) * ((i + .5) / n - .5) * (dd > ww), .60), (.035, .035, .36), mix(WOOD, PALEW, .2), 0, cell=9) for i in range(n)]
        for sx in (-1, 1): g.lathe([(.06, .40), (.06, .82), (.085, .90), (.0, 1.0)], WOOD, 7, (sx * (w / 2 - .04), d / 2 - .04, 0))
        rugflat(g, 0, -.03, .43, w - .22, d - .18, a, b, c)
        for i in range(3): q = (i - 1) * (w - .5) * .36; k = [a, c, mix(b, a, .5)][i % 3]; g.box((q, d / 2 - .20, .62), (.52, .20, .34), k, .08, cell=.3, taper=.12)
def teaplace(g, T, rugflat, awn, lamps=None):
    """Under the fig tree. The tea is bad and nobody has ever moved the platforms."""
    seed(9); red, ind, cr, tl = C('#a63a3a'), C('#33508a'), C('#e9d3a0'), C('#2f7a78'); z = T
    takht(g, -17.4, 34.3, z, 2.7, 1.7, math.pi / 2, red, cr, ind, rugflat); takht(g, -17.4, 30.3, z, 2.7, 1.7, math.pi / 2, ind, cr, red, rugflat); g.mark('takht1', -17.0, 34.3, z + .42, math.pi / 2); g.mark('takht2', -17.0, 30.3, z + .42, math.pi / 2)
    copper = C('#c8733a'); brass = C('#dfae4a')
    with g.at(-11.2, 37.7, z):                                                                       # the kitchen: a tiled stove with two kettles that have never been cold
        g.box((0, 0, .42), (2.3, .8, .86), mix(LIME, SAND, .25), .05, cell=.6); g.box((0, -.01, .88), (2.42, .92, .09), mix(LIME, WHITE, .3), .03, cell=.7); g.colbox((0, 0, .6), (2.4, .9, 1.3))
        for i in range(6): q = -.96 + i * .384; g.box((q, -.405, .44), (.36, .03, .36), [GLAZE, LAPIS][i % 2], .01, cell=9); g.add([(q + a, -.425, .44 + b) for a, b in ((-.1, 0), (0, -.1), (.1, 0), (0, .1))], [(0, 1, 2, 3)], GOLD, var=0, blotch=0)
        for q, s in ((-.62, 1.), (.02, .8)): g.lathe([(.20, 0), (.20, .05), (.17, .07)], DARKW, 10, (q, 0, .92)); g.lathe([(.12 * s, .06), (.25 * s, .14 * s), (.28 * s, .30 * s), (.20 * s, .46 * s), (.10 * s, .52 * s), (.12 * s, .56 * s), (.02, .66 * s), (.03, .72 * s), (0, .76 * s)], np.array([copper * .8, copper, copper, mix(copper, WHITE, .2), copper, brass, brass, brass, brass]), 14, (q, 0, .92)); g.tube([(q + .24 * s, 0, .92 + .24 * s), (q + .40 * s, 0, .92 + .36 * s), (q + .46 * s, 0, .92 + .52 * s)], [.045 * s, .03 * s, .02 * s], copper, 6); g.tube([(q - .20 * s, 0, .92 + .44 * s), (q - .40 * s, 0, .92 + .40 * s), (q - .38 * s, 0, .92 + .20 * s), (q - .26 * s, 0, .92 + .16 * s)], .02 * s, DARKW, 5)
        g.box((-.3, -.36, .60), (.0001, .0001, .0001), DARKW, 0, cell=9); g.box((.80, .02, 1.0), (.56, .44, .03), brass, .01, cell=9); [g.lathe([(.028, 0), (.034, .05), (.028, .10), (.036, .13)], mix(C('#cfe4dc'), brass, .1), 7, (.62 + (k % 4) * .115, -.10 + (k // 4) * .13, 1.02)) for k in range(12)]
        for zz in (1.55, 1.95): g.box((0, .42, zz), (2.2, .2, .04), WOOD, .01, cell=9); [g.lathe([(.05, 0), (.09, .06), (.05, .16), (.06, .20)], pick([copper, brass, GLAZE, MADDER, LIME]), 8, (-1.0 + k * .222, .42, zz + .02)) for k in range(10) if R() < .8]
        for s in (-1, 1): g.box((s * 1.12, .46, 1.1), (.07, .07, 2.2), WOOD, .01, cell=9)
        g.lamp(0, -.5, 2.0, .9); awn(g, 0, .55, 3.0, 3.4, 1.9, .45, TEAL, WHITE, 8, .10); jars(g, 1.75, .15, 0, 3, .9); lantern(g, 0, -.35, 1.98, 1.1, cord=.6)
    g.mark('kettle', -11.2, 38.75, z, 0); g.mark('counter', -11.0, 36.7, z, math.pi); g.mark('steam', -11.8, 37.7, z + 1.62)
    g.lathe([(.34, 0), (.30, .04), (.05, .06), (.04, .34), (.10, .38), (.42, .40), (.44, .43), (.40, .43), (.02, .41)], brass, 14, (-14.7, 35.9, z)); g.colbox((-14.7, 35.9, z + .2), (.7, .7, .44)); [stool(g, -14.7 + .82 * math.cos(a), 35.9 + .82 * math.sin(a), z) for a in (.6, 2.5, 4.4)]
    for i in range(5): a = 1.1 + i * 1.2; lantern(lamps or g, -11.5 + 3.0 * math.cos(a), 32 + 3.0 * math.sin(a), T + 2.9 + .22 * (i % 2), 1.1, cord=.8)
def stool(g, x, y, z, h=.36, r=.20, col=None):
    c = PALEW if col is None else col; g.lathe([(r, h - .05), (r * 1.06, h - .02), (r * .98, h), (.01, h)], mix(c, WHITE, .1), 10, (x, y, z)); [g.tube([(x + r * .9 * math.cos(a), y + r * .9 * math.sin(a), z), (x + r * .55 * math.cos(a), y + r * .55 * math.sin(a), z + h - .04)], .022, WOOD, 5) for a in np.arange(3) * TAU / 3 + .3]; g.colbox((x, y, z + h / 2), (r * 1.5, r * 1.5, h))
def school(g, T, rugflat):
    """A mat, some shade and a view of the sea that nobody is allowed to look at."""
    seed(21); rugflat(g, 22.6, 30.8, T + .02, 4.4, 2.7, C('#a8894e'), C('#e6d3a0'), C('#6a7a4a')); g.mark('school', 22.6, 30.8, T, 0)
    g.box((22.6, 32.9, T + .30), (1.0, .42, .05), WOOD, .01, cell=9); [g.box((22.6 + s * .42, 32.9, T + .15), (.05, .36, .30), WOOD, .01, cell=9) for s in (-1, 1)]; g.colbox((22.6, 32.9, T + .2), (1.0, .42, .4)); g.box((22.45, 32.88, T + .345), (.34, .26, .04), C('#8a3a3a'), .01, cell=9); stool(g, 25.4, 30.0, T, .20, .15, C('#c98a5a'))
