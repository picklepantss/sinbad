"""Qubqub: a hermit crab so old that her shell is an island. A mossy spiral hill you can walk up.

The island is modelled standing at rest, sea level at z = 0. Legs, claws and eyes are separate
objects so the game can move them. The beach and her face look south (-y).
"""
from kit import *
S = __import__('tempfile').gettempdir() + '/'
MOSS, MOSS2, GRASS, SHELL, SHELL2, PEARL = C('#6f9a56'), C('#8fb05a'), C('#a9bd62'), C('#e3bfa0'), C('#c98f7c'), C('#f3e2d2')
CRAB, CRAB2, CRABL = C('#c9604a'), C('#8f3b45'), C('#eba57c')

# The path is a spiral ramp. t runs 0 (beach) .. 1 (top); past 1 it is the flat crown, before 0 it dips under the sea.
A0, TURNS, H0, H1 = -math.pi / 2 + .55, 2.05, 1.5, 15.2
RO, RI, SQ = 21.0, 4.6, .88
GAP = (.432, .492)                                                                # here the path has fallen in: a pit with the blowhole at the bottom
def pit(t): return 2.9 * float(min(smooth(GAP[0], GAP[0] + .006, t), smooth(GAP[1], GAP[1] - .006, t)))
def rad(t): return RI + (RO - RI) * (1 - t) ** .92 if t <= 1 else max(0., RI * (1 - (t - 1) * TURNS))
def hgt(t): return H1 if t >= 1 else H0 + (H1 - H0) * t ** 1.05 - pit(t) if t >= 0 else H0 + t * 46
def spine(t):
    """Middle of the path: x, y, z and its width."""
    a = A0 + t * TURNS * TAU; r = rad(t); return r * math.cos(a), r * math.sin(a) * SQ, hgt(t), 3.9 - 1.1 * min(max(t, 0), 1)

def shell(g):
    """One surface: from the middle of each turn of the path, up over a rounded whorl, to the middle of the next turn."""
    per = 150; T0 = -.16; n = math.ceil((1 + 1 / TURNS - T0) * TURNS * per); st = [0, .5, .82, 1.0, 1.12]; ws = [.03, .10, .22, .38, .56, .74, .90, 1.0]; rows, cols = [], []
    def stations(t):
        t2 = t + 1 / TURNS; a = A0 + t * TURNS * TAU; r0, r1 = rad(t), rad(t2) if t2 <= 1 + 1 / TURNS else 0.; h0, h1 = hgt(t), hgt(t2); w0 = (3.9 - 1.1 * min(max(t, 0), 1)) / 2; w1 = (3.9 - 1.1 * min(max(t2, 0), 1)) / 2; G = r0 - r1; crown = t >= 1; out = []
        k0 = min(w0, G * .45); k1 = min(w1, G * .4); W = max(.01, G - k0 * 1.12 - k1 * 1.12)
        for q in st: out.append((r0 - k0 * q, h0 + (.10 * float(smooth(.8, 1.1, q)) if not crown else 0), 'p' if q < .8 else 'g'))
        for q in ws: b = math.sqrt(max(0, 1 - (1 - q) ** 2)); out.append((r0 - k0 * 1.12 - W * q + (.55 * math.sin(math.pi * q) ** 1.0 if h1 - h0 > 1 else 0), h0 + .1 + (h1 + .16 - h0 - .1) * b if not crown else h0, 's' if q < .72 else 'l' if q < .95 else 'm'))
        for q in st[::-1][1:]: out.append((r1 + k1 * q, h1 + (.10 * float(smooth(.8, 1.1, q)) if t2 < 1 else 0), 'p' if q < .8 else 'g'))
        return a, out
    def paintit(p, k, t, frac):
        tt = t * TURNS * per; band = .5 + .5 * math.sin(tt / per * TAU * 17 + 1.4 * float(noise3([t * 30, frac * 4, 0], 1, 4)) + frac * 1.1); nn = float(noise3(p, .30, 5)); fine = float(noise3(p, .9, 6)); green = mix(MOSS, MOSS2, .5 + .5 * fine)
        if k == 's': c = mix(SHELL, SHELL2, float(smooth(.52, .72, band)) * .62); c = mix(c, PEARL, float(smooth(.30, .10, band)) * .55); c = mix(c, green, float(smooth(.10, .40, .62 * nn + .22 * fine + .50 * (frac - .42))) * .95)
        elif k == 'l': c = mix(PEARL, SHELL, .25 + .3 * band); c = mix(c, green, float(smooth(-.12, .2, nn + .15 * fine)))
        elif k == 'm': c = mix(green, GRASS, .3)
        elif k == 'g': c = mix(MOSS2, GRASS, .5 + .5 * fine)
        else: c = mix(mix(C('#e2cb98'), C('#d2b27c'), .5 + .5 * fine), mix(MOSS2, GRASS, .5), float(smooth(.15, .45, nn + .2 * fine)))
        return mix(mix(c, C('#c9a588'), .7 * float(smooth(1.5, .3, p[2]))), C('#4f7f7a'), .75 * float(smooth(.5, -.9, p[2])))
    M = None
    for i in range(n + 1):
        t = min(1 + 1 / TURNS, T0 + i / per / TURNS); a, sts = stations(t); M = len(sts)
        for j, (r, h, k) in enumerate(sts):
            p = np.array([r * math.cos(a), r * math.sin(a) * SQ, h]); wob = float(noise3(p, .42, 3)); p[:2] *= 1 + (.018 * wob if k in 'sl' else 0); p[2] += .05 * wob; rows.append(p); cols.append(paintit(p, k, t, (j - 4) / 9 if k in 'sl' else 0) if t < 1 else mix(mix(MOSS2, GRASS, .5 + .5 * float(noise3(p, .7, 2))), GRASS, .3))
    fs = [(i * M + j, (i + 1) * M + j, (i + 1) * M + j + 1, i * M + j + 1) for i in range(n) for j in range(M - 1)]; g.add(rows, fs, np.array(cols), blotch=.05, var=0); g.solid(rows, fs)
    sk, sc = [], []; mm = 9; ns = per                                               # the outer skirt, down to the sea bed
    for i in range(ns + 1):
        t = T0 + i / per / TURNS; a = A0 + t * TURNS * TAU; r = rad(t); h = hgt(t); w = 1.95
        for j in range(mm):
            q = [0, .5, .85, 1.1][j] if j < 4 else 1.1; s_ = 0 if j < 4 else (j - 3) / 5; rr = r + w * q + 5.4 * s_; hh = h + (.12 if j == 3 else 0) - (h + 4.5) * (1 - math.sqrt(max(0, 1 - s_ ** 2))); p = np.array([rr * math.cos(a), rr * math.sin(a) * SQ, hh]); p[:2] *= 1 + .02 * float(noise3(p, .4, 3)) * (j > 2); sk.append(p); sc.append(paintit(p, 'p' if j < 2 else 'g' if j < 4 else 'l' if j < 5 else 's', t, 1 - s_))
    fs = [(i * mm + j, i * mm + j + 1, (i + 1) * mm + j + 1, (i + 1) * mm + j) for i in range(ns) for j in range(mm - 1)]; g.add(sk, fs, np.array(sc), blotch=.05, var=0); g.solid(sk, fs)

def build():
    seed(23); g = Geo('shell'); d = Geo('dress'); shell(g)
    d.lathe([(.95, 0), (1.0, .2), (.85, .34), (.01, .36)], mix(STONE, WHITE, .4), 9, (0, 0, H1 - .02), wob=.05); d.colbox((0, 0, H1 + .1), (1.3, 1.3, .48)); d.mark('stone', 0, 0, H1 + .34); d.mark('goatseat', 1.7, .7, H1, -1.2); d.mark('sitspot', -.2, -1.9, H1, math.pi)

    # ------------------------------------------------------------------ the beach at the shell's mouth
    BX, BY = 0, -23.5; nr, na = 12, 44; vv, cc = [], []
    def beach(u, a): r = u; x = 17.5 * r * math.cos(a); y = 11.5 * r * math.sin(a); return [BX + x, BY + y, 1.62 - 3.3 * r ** 2.2 + .12 * float(noise3([x, y, 0], .35, 9)) + .8 * smooth(-2, 10, y) * (1 - r)]
    for i in range(nr + 1):
        for k in range(na): p = beach(i / nr, k * TAU / na); vv.append(p); cc.append(mix(mix(C('#ecd9ac'), C('#dfc08e'), .5 + .5 * float(noise3(p, .5, 1))), C('#b58f6c'), smooth(.6, -.1, p[2])) if p[2] > -.1 else mix(C('#a88a6c'), C('#5f9a96'), smooth(-.1, -1.4, p[2])))
    fs = [(i * na + k, (i + 1) * na + k, (i + 1) * na + (k + 1) % na, i * na + (k + 1) % na) for i in range(nr) for k in range(na)]; g.add(vv, fs, np.array(cc)); g.solid(vv, fs)
    x, y, z, w = spine(0); g.add([[x - 3, y - 2.6, .9], [x + 1.6, y - 1.6, .9], [x + 2.6, y + 1.2, z + .02], [x - 1.8, y + 1.6, z + .02]], [(0, 1, 2, 3)], SAND); g.solid([[x - 4, y - 3.6, .7], [x + 2.6, y - 2.6, .7], [x + 2.6, y + 1.2, z + .02], [x - 1.8, y + 1.6, z + .02]], [(0, 1, 2, 3)])
    d.mark('land', -5.5, -31.6, .5, 0); d.mark('berth', -7.5, -36.2, 0, 0); d.mark('star0', 3.4, -24.4, 2.4)
    palm(d, 7.4, -22.4, 1.2, 6.4, (1.5, -1.2)); palm(d, 9.6, -20.4, 1.4, 5.2, (1.2, .2)); palm(d, -9.6, -21.4, 1.3, 7.2, (-1.4, -.9))
    # things sailors left behind over the centuries
    with d.at(-3.4, -20.6, 1.7, rz=.35, ry=.3): d.tube([(0, 0, -.6), (0, 0, 4.6)], [.16, .09], mix(WOOD, STONE, .4), 8); d.tube([(-1.1, 0, 3.6), (1.1, 0, 3.7)], .06, mix(WOOD, STONE, .4), 6); d.grid(lambda u, v: [(u - .5) * 1.9 * (1 - .3 * v), .12 * math.sin(u * 7 + v * 3), 3.6 - v * 1.7 - .35 * math.sin(u * 17) * v], 7, 5, mix(CHALK, SAND, .4), sway=lambda u, v: v)
    with d.at(5.4, -29.2, .75, rz=-.5, rx=.5): d.tube([(0, 0, -.5), (0, 0, 1.8)], .1, C('#5c6a70'), 7); d.tube([(-.8, 0, .55), (-.55, 0, .05), (0, 0, -.2), (.55, 0, .05), (.8, 0, .55)], [.05, .1, .12, .1, .05], C('#5c6a70'), 7); d.tube([(-.45, 0, 1.5), (.45, 0, 1.5)], .05, C('#6d5a44'), 6); d.lathe([(.16, -.03), (.2, 0), (.16, .03)], C('#5c6a70'), 10, (0, 0, 1.95))
    with d.at(-7.6, -27.6, .95, rz=.25): d.tube([(0, 0, -.4), (.05, 0, 1.7)], .07, WOOD, 7); d.box((.02, -.08, 1.35), (1.7, .07, .62), PALEW, .02, cell=.6); d.colbox((0, 0, .8), (.4, .4, 1.6))
    d.mark('sign', -7.6, -28.1, 1.0, .25); d.mark('signface', -7.58, -27.72, 2.3, .25)
    for i in range(16):                                                                                       # shells and pebbles
        a = R(3.4, 6.0); p = beach(R(.3, .72), a); d.blob((p[0], p[1], p[2]), R(.07, .2), pick([PEARL, SHELL, STONE, CORAL]), 1, .2)
    for i in range(9): a = R(0, TAU); p = beach(R(.75, .95), a); d.blob((p[0], p[1], p[2] - .1), (R(.5, 1.2), R(.5, 1.0), R(.4, .8)), mix(STONE, C('#7d8f8c'), R(.1, .7)), 2, .3, sd=i, top=mix(STONE, WHITE, .3))

    # ------------------------------------------------------------------ stepping stones to the light's second hiding place (they surface as she breathes in)
    P0, P1 = np.array([13.6, -27.4]), np.array([26.4, -21.8])
    for i in range(6):
        t = (i + .5) / 6; p = P0 + (P1 - P0) * t + [0, -1.7 * math.sin(math.pi * t)]; d.lathe([(1.05, -2.4), (1.1, -.2), (.95, -.02), (.01, 0)], np.array([C('#4a7f80'), mix(STONE, C('#6f9a88'), .5), mix(STONE, WHITE, .35), mix(STONE, WHITE, .45)]), 9, (p[0], p[1], -.28), wob=.07); d.solid([[p[0] + 1.05 * math.cos(a), p[1] + 1.05 * math.sin(a), -.28] for a in np.arange(9) * TAU / 9], [tuple(range(9))]); d.mark(f'step{i}', p[0], p[1], -.28)
    d.blob((29.2, -20.4, -.2), (3.1, 2.7, 1.5), mix(STONE, SHELL, .4), 3, .10, sd=5, top=mix(MOSS2, GRASS, .5), solid=True); d.mark('star1', 29.6, -20.2, 2.3); leaves(d, (30.8, -19.0, 1.3), (.8, .8, .6), LEAF, 50, .3, C('#f3efe0')); d.mark('rock', 28.2, -20.8, 1.4)

    # ------------------------------------------------------------------ up the path
    def on(t, off=0): x, y, z, w = spine(t); x2, y2, _, _ = spine(min(1, t + .002)); dx, dy = x2 - x, y2 - y; L = math.hypot(dx, dy) or 1; return x + dy / L * off, y - dx / L * off, z, math.atan2(dy, dx)
    x, y, z, a = on(GAP[0] - .012); d.mark('spout', x, y, z, a); x, y, z, a = on(sum(GAP) / 2); d.mark('spouthole', x, y, z, a); d.lathe([(.95, -.2), (.75, .25), (.45, .42), (.36, .2)], np.array([SHELL2, PEARL, PEARL, C('#4a5f70')]), 12, (x, y, z), wob=.05); x, y, z, a = on(GAP[1] + .02); d.mark('star2', x, y, z + 1.6, a); d.mark('overgap', x, y, z, a)
    for i in range(26):
        t = .02 + .95 * i / 26 + R(-.01, .01)
        if GAP[0] - .03 < t < GAP[1] + .03: continue
        s = pick((-1, 1)); x, y, z, a = on(t, s * R(1.5, 1.75) * (3.9 - 1.1 * t) / 3.9); k = i % 5
        if k in (0, 3): tuft(d, x, y, z, R(.45, .8), pick([MOSS2, GRASS, LEAF]), 13, pick([C('#f3efe0'), C('#f0b04a'), C('#e2607a'), None]))
        elif k == 1: leaves(d, (x, y, z + .35), (R(.6, .9), R(.6, .9), R(.45, .7)), pick([LEAF, MOSS2]), 60, .3, pick([None, C('#f3efe0'), C('#e88fa0')]))
        elif k == 2: d.blob((x, y, z + .1), (R(.35, .6), R(.35, .6), R(.3, .5)), mix(PEARL, STONE, .4), 2, .25, sd=i, top=MOSS2)
        else: tuft(d, x, y, z, R(.4, .6), GRASS, 12)
    x, y, z, a = on(.17); palm(d, x + .4, y + 1.6, z - .1, 4.6, (.6, .8), 12)
    # moon-flowers: bells that open when she breathes out
    for i in range(12):
        t = .06 + .9 * i / 12; 
        if GAP[0] - .02 < t < GAP[1] + .02: continue
        x, y, z, a = on(t, -1.5 * (3.9 - 1.1 * t) / 3.9)
        for j in range(3): u, v = R(-.3, .3), R(-.3, .3); h = R(.45, .8); d.tube([(x + u, y + v, z), (x + u * 1.2, y + v * 1.2, z + h * .7), (x + u * 1.5, y + v * 1.5, z + h)], .018, LEAF, 4, sway=[0, .2, .4]); d.lathe([(.02, 0), (.09, .08), (.13, .2), (.17, .24)], np.array([C('#a9c8e8'), C('#cfe2f6'), C('#f2f6ff'), WHITE]), 7, (x + u * 1.5, y + v * 1.5, z + h), glow=.85, sway=.4)
    # a tiny teahouse somebody built, long ago
    x, y, z, a = on(.665, -.2); tz = z
    with d.at(x - math.cos(a + math.pi / 2) * 0, y, z, rz=a): 
        for s in (-1, 1): d.tube([(s * .95, 1.05, 0), (s * .95, 1.05, 2.0)], .06, WOOD, 7); d.tube([(s * .95, -.2 + 1.9, 0), (s * .95, 1.7, 2.3)], .06, WOOD, 7)
        awning(d, 0, 2.0, 2.5, 2.3, 1.4, .4, C('#5f8f9a'), CHALK, 6, poles=False); d.box((0, 1.5, .25), (1.5, .45, .1), PALEW, .02); d.lathe([(.1, 0), (.14, .08), (.09, .17), (.04, .2)], C('#e6c05a'), 9, (.2, 1.5, .3)); d.mark('teahouse', 0, .6, 0, 0); lantern(d, 0, 1.15, 1.7, 1, cord=.2)
    for i in range(40):                                                                                       # barnacles low on the shell
        t = R(0, .5); x, y, z, a = on(t, 3.35); d.lathe([(.18, 0), (.12, .14), (.07, .15), (.06, .08)], mix(PEARL, STONE, R(0, .6)), 6, (x, y, R(-.2, 1.6)), var=.06)

    # ------------------------------------------------------------------ what the sea hides while she sleeps: the lip of the shell, the reef under the stones, two centuries of weed
    def lip(a, r=27.6): return np.array([r * math.cos(a), r * SQ * math.sin(a), -4.7])
    na = 96; ring = [lip(k * TAU / na) + [0, 0, .5 * float(noise3(lip(k * TAU / na), .16, 7))] for k in range(na + 1)]; ring[-1] = ring[0]; seg_ = 10; lv, lc = [], []
    for k in range(na):
        a = k * TAU / na; o_ = np.array([math.cos(a), math.sin(a) * SQ, 0]); o_ /= np.linalg.norm(o_)
        for j in range(seg_): t = j * TAU / seg_; rr = 1.5 * (1 + .16 * float(noise3([a * 9, j * .3, 0], 1, 8))); q = ring[k] + rr * (o_ * math.cos(t) + np.array([0, 0, 1.]) * math.sin(t) * .8); lv.append(q); lc.append(mix(mix(PEARL, C('#e8a894'), .5 + .5 * math.sin(a * 40 + 2 * float(noise3(q, .3, 2)))), C('#5f8f86'), .5 * float(smooth(-.2, .5, float(noise3(q, .35, 4)) + .4 * math.sin(t)))))
    g.add(lv, [(k * seg_ + j, ((k + 1) % na) * seg_ + j, ((k + 1) % na) * seg_ + (j + 1) % seg_, k * seg_ + (j + 1) % seg_) for k in range(na) for j in range(seg_)], np.array(lc), var=0)
    uv, uc = [], []; prof = [(1.0, -1.7), (1.035, -2.5), (1.0, -3.7), (.88, -5.0), (.7, -5.8)]                  # the beach is thick: rock under the sand
    for i, (u, z) in enumerate(prof):
        for k in range(na): a = k * TAU / na; q = np.array([BX + 17.5 * u * math.cos(a), BY + 11.5 * u * math.sin(a), z]); n_ = float(noise3(q, .32, 3)); q[:2] += (q[:2] - [BX, BY]) * .05 * n_ * (i > 0); q[2] += .5 * n_ * (i > 0) if i else .12 * float(noise3([q[0], q[1], 0], .35, 9)); uv.append(q); uc.append(mix(mix(C('#5f9a96'), STONE, .35 + .3 * n_), C('#8f6f6a'), i / 5))
    g.add(uv, [(i * na + k, (i + 1) * na + k, (i + 1) * na + (k + 1) % na, i * na + (k + 1) % na) for i in range(len(prof) - 1) for k in range(na)], np.array(uc), var=0)
    reef = [(11.5, -27.6, -3.4), (14.6, -28.0, -2.9), (18.6, -28.6, -2.9), (22.6, -27.0, -3.0), (26.4, -23.6, -3.1), (29.2, -20.4, -3.0), (30.2, -15.0, -4.6), (27.0, -9.0, -5.6), (22.5, -5.0, -6.0)]
    for i in range(len(reef) - 1):
        for t in (0, .34, .67): q = mix(np.array(reef[i]), np.array(reef[i + 1]), t); big = 2.0 + (1.6 if i in (4, 5) else 0) * (1 - abs(i + t - 5) / 1.6 if abs(i + t - 5) < 1.6 else 0); d.blob(q, (big * R(.9, 1.15), big * R(.9, 1.15), big * R(.72, .9)), mix(STONE, C('#9c7f86'), R(.2, .7)), 2, .26, sd=i * 3 + t * 5, top=mix(STONE, C('#6f9a88'), .5))
    def weed(c, L, w, col, a): d.grid(lambda u, v: [c[0] + math.cos(a) * (u - .5) * w * (1 - .75 * v ** 2) + .16 * L * math.sin(v * 2.6 + c[0]) * math.sin(a), c[1] + math.sin(a) * (u - .5) * w * (1 - .75 * v ** 2) + .16 * L * math.sin(v * 2.6 + c[1]) * math.cos(a), c[2] - v * L], 1, 6, lambda u, v: mix(col, C('#c9b55f'), .5 * v), both=True, sway=lambda u, v: .5 * v)
    GREENS = [C('#3f7a63'), C('#5b8f52'), C('#7f8f43'), C('#2f6a6a')]
    for i in range(120): a = R(0, TAU); q = lip(a, R(26.4, 28.6)); weed(q - [0, 0, .6], R(1.4, 5.2), R(.5, 1.3), pick(GREENS), a + math.pi / 2 + R(-.5, .5))
    for i in range(46): k = R(0, len(reef) - 1.01); q = mix(np.array(reef[int(k)]), np.array(reef[int(k) + 1]), k % 1); weed(q + [R(-1.4, 1.4), R(-1.4, 1.4), -1.0], R(1.2, 3.8), R(.4, 1.0), pick(GREENS), R(0, TAU))
    for i in range(44): a = R(math.pi * 1.02, math.pi * 1.98); weed([BX + 17.2 * math.cos(a), BY + 11.2 * math.sin(a), -2.7], R(1.0, 3.4), R(.4, 1.0), pick(GREENS), a + math.pi / 2)
    for i in range(70): a = R(0, TAU); q = lip(a, R(27.9, 28.9)); d.lathe([(.42, 0), (.30, .34), (.17, .38), (.14, .2)], mix(PEARL, STONE, R(0, .6)), 7, (q[0], q[1], q[2] + R(-.3, 1.2)), wob=.1)

    # ------------------------------------------------------------------ the crab herself: parts that move, each modelled round its own joint
    parts = []; P = dict(d.pts)
    def limb(name, at): o = Geo(name); parts.append(o); P[name] = [round(at[0], 3), round(at[2], 3), round(-at[1], 3), 0]; return o
    cl = lambda t: mix(CRAB, CRAB2, t)
    def seg(o, path, rad, sun=(0, 0, 1), n=16, spines=0, cuffs=(), sd=0):
        """An armoured limb: peach where the light falls, red at the sides, plum beneath; speckles, spines along the ridge, collars at the joints."""
        Q = np.array(path, float); rad = np.array(rad, float)
        for _ in range(3): Q = np.r_[Q[:1], np.stack([.75 * Q[:-1] + .25 * Q[1:], .25 * Q[:-1] + .75 * Q[1:]], 1).reshape(-1, 3), Q[-1:]]; rad = np.r_[rad[:1], np.stack([.75 * rad[:-1] + .25 * rad[1:], .25 * rad[:-1] + .75 * rad[1:]], 1).ravel(), rad[-1:]]
        L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; L /= L[-1]; T = np.gradient(Q, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); sun = np.array(sun, float); v, c = [], []; m = len(Q)
        def frame(i): u = sun - T[i] * np.dot(sun, T[i]); u /= np.linalg.norm(u) + 1e-9; return u, np.cross(T[i], u)
        for i in range(m):
            u, w = frame(i)
            for j in range(n):
                t = j * TAU / n; k = math.cos(t); rr = rad[i] * (1 + .10 * max(0, k) ** 3 - .05 * max(0, -k)); q = Q[i] + rr * (u * k * .94 + w * math.sin(t)); nn = float(noise3(q, .55, sd)); v.append(q); base = mix(CRAB, CRABL, float(smooth(.35, .95, k + .25 * nn)) * .85); base = mix(base, CRAB2, float(smooth(-.1, -.85, k + .2 * nn)) * .85); base = mix(base, PEARL, .55 * float(smooth(.52, .62, float(noise3(q, 1.5, sd + 4)))) * (k > -.2)); c.append(mix(base, CRAB2, .6 * float(smooth(.06, .0, min(L[i], 1 - L[i])))))
        o.add(v, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple(range((m - 1) * n, m * n))], np.array(c), var=0, blotch=.03)
        at = lambda t: (np.array([np.interp(t, L, Q[:, k]) for k in range(3)]), float(np.interp(t, L, rad)), min(m - 1, int(np.searchsorted(L, t))))
        for t in cuffs: q, r, i = at(t); o.tube([q - T[i] * .55, q - T[i] * .2, q + T[i] * .25, q + T[i] * .5], [r * 1.02, r * 1.17, r * 1.13, r * 1.0], np.array([CRAB2, CRABL, mix(CRABL, PEARL, .5), CRAB]), n)
        for k in range(spines): t = .14 + .74 * k / max(1, spines - 1); q, r, i = at(t); u, w = frame(i); a = .28 * (-1) ** k; h = u * math.cos(a) + w * math.sin(a); o.tube([q + h * r * .92, q + h * (r + .5), q + h * (r + 1.15) + T[i] * .25], [.44, .26, .03], np.array([CRABL, PEARL, WHITE]), 6)
        for k in range(8): t = R(.12, .88); q, r, i = at(t); u, w = frame(i); a = R(-1.7, 1.7); h = u * math.cos(a) + w * math.sin(a); s_ = R(.12, .3); o.blob(q + h * r, s_, mix(PEARL, STONE, R(0, .5)), 1, .1)
    for s, side in ((-1, 'L'), (1, 'R')):
        for i, (xx, yy) in enumerate(((17.5, -13.5), (20.5, .5), (18.5, 13.5))):                                 # three walking legs a side: out from under the lip, up to the knee, down to the sea bed
            o = limb(f'thigh{side}{i}', (s * xx, yy, -8.6)); seg(o, [(-s * 3, 0, .6), (s * 5, 0, -.5), (s * 10.5, 0, 2.2), (s * 13.4, 0, 6.4), (s * 15.5, 0, 10)], [1.9, 2.3, 2.45, 2.3, 1.9], (s * .3, 0, 1), spines=5, cuffs=(.9,), sd=i + s)
            o.blob((s * 15.6, 0, 10.2), (2.5, 2.35, 2.35), CRABL, 3, .05, sd=i, top=mix(CRABL, PEARL, .55)); o.blob((s * 16.0, 0, 11.4), (1.7, 1.75, 1.25), MOSS, 3, .22, sd=i + 4, top=MOSS2)          # a kneecap, and two hundred years of moss on it
            for k in range(9): a = R(0, TAU); o.lathe([(.36, 0), (.25, .3), (.14, .33), (.12, .16)], mix(PEARL, STONE, R(0, .5)), 7, (s * 15.8 + 2.15 * math.cos(a), 2.05 * math.sin(a), 10.7 + R(-.2, .5)))
            for k in range(7): a = R(0, TAU); L = R(.9, 2.6); x0, y0 = s * 15.8 + 2.3 * math.cos(a), 2.2 * math.sin(a); o.grid(lambda u, v: [x0 + (u - .5) * .55 * math.sin(a) * (1 - .7 * v), y0 - (u - .5) * .55 * math.cos(a) * (1 - .7 * v), 10.3 - v * L], 1, 3, mix(GREENS[k % 4], MOSS2, .3), both=True)
            o = limb(f'shin{side}{i}', (0, 0, 0)); seg(o, [(0, 0, .6), (s * 1.6, 0, -3.5), (s * 3.0, 0, -10), (s * 2.8, 0, -18), (s * .6, 0, -27)], [1.7, 2.15, 1.9, 1.3, .3], (s, 0, .25), spines=6, cuffs=(.09, .97), sd=i * 2 + s)
        # eyes on stalks: when they are shut they look like two odd old posts on the beach
        at = (s * 4.6 - 1, -28.4 if s < 0 else -28.0, .7); o = limb(f'stalk{side}', at); o.tube([(0, 0, -1.2), (0, 0, 0), (.05, 0, 1.1), (0, 0, 2.2)], [.5, .4, .3, .36], np.array([mix(STONE, MOSS, .5), mix(STONE, SHELL2, .5), mix(STONE, SHELL2, .3), mix(STONE, CRABL, .4)]), 12)
        for q in (.3, .9, 1.5): o.lathe([(.36, -.05), (.43, 0), (.36, .06)], mix(STONE, SHELL2, .55), 12, (.02, 0, q))
        o = limb(f'ball{side}', (at[0], at[1], at[2] + 2.75)); o.blob((0, 0, 0), .78, C('#fbf3da'), 3, 0, var=0, blotch=0)
        o = limb(f'lidT{side}', (at[0], at[1], at[2] + 2.75)); V0, F0 = ico(3); keep = [f for f in F0 if np.mean([V0[k][1] for k in f]) < .22]; o.add(V0 * [.86, .86, .86], [f for f in F0 if np.mean([V0[k][2] for k in f]) > -.02], np.array([mix(mix(STONE, SHELL2, .3 + .2 * float(noise3(v, 2.5, 1))), MOSS, .95 * smooth(.25, .7, v[2] + .2 * float(noise3(v, 3, 2)))) for v in V0])); tuft(o, 0, .1, .8, .42, MOSS2, 8, C('#f3efe0'))
        o = limb(f'lidB{side}', (at[0], at[1], at[2] + 2.75)); o.add(V0 * .85, [f for f in F0 if np.mean([V0[k][2] for k in f]) < .02], mix(STONE, SHELL2, .35) * .92)
        # arms: shoulder and elbow; the game bends them so the claw always has something to be attached to
        big = 1.35 if s > 0 else 1.0; P[f'shoulder{side}'] = [s * 10.5, -6.4, 25.0, 0]
        o = limb(f'upper{side}', (0, 0, 0)); seg(o, [(0, 0, -1), (0, 0, 3), (0, 0, 6.5), (0, 0, 9.4)], [1.5 * big, 1.85 * big, 1.8 * big, 1.35 * big], (s, 0, 0), spines=3, cuffs=(.95,), sd=9 + s); o.blob((0, 0, 9.4), 1.6 * big, CRABL, 3, .06, top=mix(CRABL, PEARL, .4))
        o = limb(f'fore{side}', (0, 0, 0)); seg(o, [(0, 0, -.3), (0, 0, 2.6), (0, 0, 6.0), (0, 0, 8.6)], [1.3 * big, 1.6 * big, 1.65 * big, 1.15 * big], (s, 0, 0), spines=3, cuffs=(.94,), sd=12 + s)
        # claws, resting like boulders in the shallows
        at = (s * 15.5, -30, -1.6); o = limb(f'claw{side}', at)
        with o.at(0, 0, .6, sc=big):
            seg(o, [(0, .9, 0), (0, -1.6, .1), (0, -4.0, .1), (-s * .8, -5.4, .2), (-s * 1.25, -7.0, .4), (-s * .7, -8.5, .5), (s * .25, -9.3, .5)], [1.0, 1.95, 1.85, 1.2, .9, .55, .08], (0, 0, 1), n=18, spines=0, cuffs=(.05,), sd=15 + s)
            for k in range(5): o.blob((-s * (.62 + .14 * k - .05 * k * k), -5.5 - k * .72, .45), (.24, .3, .26), PEARL, 2, .05)
            for k in range(9): o.lathe([(.2, 0), (.14, .16), (.07, .18), (.06, .1)], mix(PEARL, STONE, R(0, .5)), 6, (R(-1.0, 1.0), R(-3.8, -.4), 1.72))
        o = limb(f'pinch{side}', at)
        with o.at(0, 0, .6, sc=big):
            seg(o, [(s * .7, -2.9, .15), (s * 1.75, -4.6, .3), (s * 1.95, -6.4, .45), (s * 1.3, -8.0, .5), (s * .4, -8.9, .5)], [1.0, .98, .78, .5, .08], (0, 0, 1), n=14, cuffs=(.06,), sd=18 + s)
            for k in range(4): o.blob((s * (1.15 + .1 * k - .06 * k * k), -5.2 - k * .75, .45), (.2, .26, .22), PEARL, 2, .05)
    o = limb('body', (0, 0, 0)); bl, bc = [], []; prof = [(27.0, -5.0), (25.6, -6.6), (22.5, -8.0), (17.0, -9.3), (10.0, -10.2), (4.0, -10.6), (.02, -10.7)]; nb = 72                  # her underside, in plates
    for i, (r, z) in enumerate(prof):
        for k in range(nb): a = k * TAU / nb; q = np.array([r * math.cos(a), r * SQ * math.sin(a) + 1.0, z + .35 * abs(math.sin(a * 5)) ** .5 * (0 < i < 5)]); bl.append(q); bc.append(mix(mix(CRAB2, CRAB, .35 + .3 * (i % 2)), CRABL, .35 * float(smooth(.15, .0, abs(math.sin(a * 5)))) + .25 * (i > 3)))
    o.add(bl, [(i * nb + k, (i + 1) * nb + k, (i + 1) * nb + (k + 1) % nb, i * nb + (k + 1) % nb) for i in range(len(prof) - 1) for k in range(nb)], np.array(bc), var=0)
    o.blob((0, -24.6, -6.0), (14.2, 10.2, 3.7), CRAB, 4, .035, freq=.8, top=mix(CRAB, CRABL, .5)); 
    # her face: cheeks, a lip, and two little folded hands in front of it
    for s in (-1, 1):
        o.blob((s * 8.6, -31.6, -5.4), (3.3, 2.6, 2.3), mix(CRAB, CRABL, .75), 3, .05, top=mix(CRABL, PEARL, .3)); o.blob((s * 3.4, -34.0, -4.3), (3.1, 1.5, 1.0), mix(CRABL, PEARL, .35), 3, .06, sd=4)
        seg(o, [(s * 6.2, -32.6, -7.6), (s * 5.6, -35.0, -8.2), (s * 3.8, -36.3, -7.4), (s * 1.9, -36.4, -6.0), (s * 1.0, -36.0, -6.6)], [1.1, 1.05, .9, .7, .2], (0, -.4, 1), n=12, cuffs=(.45,), sd=22 + s)
        for k in range(7): o.tube([(s * (3.6 - k * .42), -36.4, -7.1 + k * .16), (s * (3.4 - k * .42), -36.9, -8.4 + k * .16)], [.16, .03], PEARL, 5)
        A_ = np.array([(s * 7.5, -32.5, -3.4), (s * 10.5, -36.0, .6), (s * 15.0, -40.0, 3.2), (s * 21, -43.4, 3.2), (s * 27, -45.6, .8), (s * 31, -46.6, -.6)], float)
        for _ in range(3): A_ = np.r_[A_[:1], np.stack([.75 * A_[:-1] + .25 * A_[1:], .25 * A_[:-1] + .75 * A_[1:]], 1).reshape(-1, 3), A_[-1:]]
        o.tube(A_, np.linspace(.42, .05, len(A_)), np.array([mix(CRAB, PEARL, .75 * (k // 3 % 2)) for k in range(len(A_))]), 8)
    return [g, d], parts, P

if __name__ == '__main__':
    reset(); t = time.time(); gs, parts, P = build(); lamps = sum((g.lamps for g in gs), []); obs = [to_object(g, lamps) for g in gs]; print('  built', round(time.time() - t, 1))
    import bmesh
    bm = bmesh.new(); bm.from_mesh(obs[0].data); n0 = len(bm.verts); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.004); print('  welded', n0 - len(bm.verts)); bm.to_mesh(obs[0].data); bm.free()                # the path's two halves become one surface
    bake_ao(obs, dist=3.2)
    ps = [to_object(o) for o in parts]; [setattr(o, 'location', (P[o.name][0], -P[o.name][2], P[o.name][1])) for o in ps]
    cg = Geo('island'); 
    for g in gs:
        if g.cV: cg.cF += [tuple(i + cg.cn for i in f) for f in g.cF]; cg.cV += g.cV; cg.cn += sum(len(v) for v in g.cV)
    col = collider(cg); col.hide_render = True; P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in lamps if l[3] != .8 and l[3] < 2]; export('island', obs + ps + [col], P); print('  done', round(time.time() - t, 1), 's')
    if '-look' in sys.argv:
        look(S + 'isl1.jpg', (34, -74, 24), (0, -6, 4), 34, sun=(48, 0, -60)); look(S + 'isl2.jpg', (-4, -42, 5.5), (2, -20, 4), 26, sun=(48, 0, -60))
