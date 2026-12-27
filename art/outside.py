"""What there is when you walk out of town: a well, palm gardens, a camp with the kettle still warm, a ship a very long
way from the sea, and a door.

    python3 outside.py            build, shade, export
    python3 outside.py -nobake    the same, quickly
    python3 outside.py -look      and some pictures
"""
import sys, time
from kit import *
from kit import _olddoor
from pocket import rugflat
from rooms import cushion, bolster
from town import drying
import land

MUD, PALEM, OLDW, OLDP = C('#c9a273'), C('#ddbd8c'), C('#a28a70'), C('#c0aa8c')                  # walls made of what was lying there; wood that has been in the sun for longer than anybody
H = lambda x, y: land.at(x, -y)
def at2(P, t):
    """A point part of the way along a line."""
    P = np.array(P, float); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T[:2]))]; return np.array([np.interp(t * L[-1], L, P[:, k]) for k in range(P.shape[1])]), L[-1]
def near(P, x, y): return float(land.way([(a, -b) for a, b in P], np.array([float(x)]), np.array([-float(y)]))[0][0])
def paths(x, y, only=None): return min(near([(a, -b) for a, b in p], x, y) - w for k, (p, w) in land.WAYS.items() if only is None or k in only)

# ---------------------------------------------------------------- trees, made once and planted many times
def crown(g, x, y, z, a, d, h, r, col, n): leaves(g, (x + math.cos(a) * d, y + math.sin(a) * d, z + h), (r, r * .94, r * .30), col, n, .40, sway=.35)
def thorn(g, x, y, z, s=1., rz=0., n=80):
    """The kind of tree that grows sideways, so as to have somewhere to put its shade."""
    with g.at(x, y, z, rz=rz, sc=s):
        tr = mix(WOOD, STONE, .38); g.tube([(0, 0, -.4), (.16, 0, .7), (-.10, .10, 1.6), (.10, .05, 2.3)], [.36, .25, .21, .17], tr, 9)
        P = ((.3, 2.3, 3.55, 1.75), (1.6, 1.9, 3.95, 1.55), (2.9, 2.5, 3.40, 1.85), (4.3, 2.0, 3.80, 1.60), (5.4, 1.6, 4.15, 1.40), (0, .1, 4.45, 1.90))
        for a, d, h, r in P: g.tube([(0, .05, 1.7), (math.cos(a) * d * .45, math.sin(a) * d * .45, 1.9 + (h - 1.9) * .55), (math.cos(a) * d * .9, math.sin(a) * d * .9, h - .15)], [.15, .10, .045], tr, 6)
        for a, d, h, r in P: crown(g, 0, 0, 0, a, d, h, r, C('#7f9a4c'), n)
def reeds(g, n=16):
    for i in range(n): a, r, h = R(0, TAU), R(0, .42), R(.9, 1.7); b = np.array([r * math.cos(a), r * math.sin(a), -.2]); l = np.array([math.cos(a), math.sin(a), 0]) * R(.1, .45); s = np.array([-math.sin(a), math.cos(a), 0]) * .035; c = mix(LEAF, OLIVE, R(0, .8)); g.add([b - s, b + s, b + l * .4 + s * .8 + [0, 0, h * .6], b + l * .4 - s * .8 + [0, 0, h * .6], b + l + [0, 0, h]], [(0, 1, 2, 3), (3, 2, 4)], np.array([c * .6, c * .6, c, c, mix(c, C('#f2e2a0'), .4)]), sway=[0, 0, .4, .4, .8])
def crop(g):
    for i in range(7): x = (i - 3) * .27 + R(-.05, .05); tuft(g, x, R(-.08, .08), -.02, .34, mix(C('#7fae4a'), LEAF, R(0, .6)), 7, sway=.25)
def scrub(g):
    for i in range(3): tuft(g, R(-.3, .3), R(-.3, .3), -.05, R(.3, .55), mix(OLIVE, C('#b9a35c'), R(.2, .7)), 9, sway=.25)
def cairn(g):
    z = -.06
    for i, r in enumerate((.36, .29, .22, .15)): g.blob((R(-.04, .04), R(-.04, .04), z + r * .42), (r, r * R(.8, .95), r * .46), mix(STONE, WHITE, R(0, .35)), 1, .16, sd=i * 5); z += r * .74
def rock(g): g.blob((0, 0, .18), (.95, .70, .48), mix(STONE, C('#7f7568'), .45), 2, .28, sd=3); g.blob((.72, .30, .06), (.42, .36, .26), mix(STONE, C('#7f7568'), .3), 2, .28, sd=9)
def granate(g):
    g.tube([(0, 0, -.2), (.05, 0, .7), (-.03, .04, 1.3)], [.10, .08, .06], mix(WOOD, STONE, .3), 6); leaves(g, (0, 0, 1.75), (.92, .92, .80), C('#5f9648'), 80, .27)
    for i in range(12): a, e = R(0, TAU), R(-.6, .7); g.blob((.94 * math.cos(a) * math.cos(e), .94 * math.sin(a) * math.cos(e), 1.75 + .82 * math.sin(e)), .085, pick([C('#c8432f'), C('#d9652f')]), 1, 0, sway=.35)
PIECES = dict(palmA=lambda g: palm(g, 0, 0, -.15, 7.4, (.7, .1), 13, 1.05, True, 9), palmB=lambda g: palm(g, 0, 0, -.15, 5.6, (-.9, .3), 12, 1.0, True, 9), palmC=lambda g: palm(g, 0, 0, -.1, 2.1, (.1, 0), 11, .82, False, 9), granate=granate, reeds=reeds, crop=crop, scrub=scrub, cairn=cairn, rock=rock,
              cushion=lambda g: cushion(g, 0, 0, 0, .40, C('#2f7f86'), C('#e7ded0'), .0, .11), date=lambda g: (g.blob((0, 0, 0), (.034, .034, .052), C('#7a3a1c'), 1, 0), g.blob((0, 0, .05), .016, C('#c9a25a'), 1, 0)))

# ---------------------------------------------------------------- the well at the end of the street
def well(g, P):
    x, y = land.WELL[0], -land.WELL[1]; z = H(x, y); st = mix(STONE, SAND, .45)
    with g.at(x, y, z):
        for row in range(3):
            for i in range(11):
                a = (i + .5 * (row % 2)) * TAU / 11
                with g.at(1.14 * math.cos(a), 1.14 * math.sin(a), .10 + row * .24, rz=a + R(-.04, .04)): g.box((R(-.02, .02), 0, 0), (.34, .635, .235), mix(st, WHITE, R(0, .22)) * R(.93, 1.03), .05, cell=.7)
        P_, K = crisp([(1.02, .66), (1.36, .70), (1.42, .75), (1.41, .83), (1.33, .88), (1.05, .88), (.96, .83), (.94, .60)], [st, LIME, LIME, mix(LIME, WHITE, .5), mix(LIME, WHITE, .3), LIME, C('#6d5a4c')]); g.lathe(P_, K, 24)
        for a in (.4, 1.1, 2.0, 2.45, 3.6, 5.2): g.box((.99 * math.cos(a), .99 * math.sin(a), .875), (.07, .07, .03), C('#a88f70'), 0)                     # where the rope has been going over the edge since before there was a town
        g.lathe([(.96, .64), (.93, .30), (.90, .16), (.02, .16)], np.array([C('#5b4a44'), C('#3d3a40'), C('#27394a'), C('#2f5566')]), 20)
        for s in (-1, 1): g.tube([(s * 1.52, 0, -.3), (s * 1.50, .03, 1.2), (s * 1.44, 0, 2.5)], [.12, .10, .085], mix(WOOD, STONE, .3), 7); g.colbox((s * 1.5, 0, 1.2), (.24, .24, 2.4))
        g.tube([(-1.72, 0, 2.42), (0, .02, 2.50), (1.72, 0, 2.42)], [.075, .085, .075], WOOD, 7)
        with g.at(0, 0, 2.18, ry=math.pi / 2): g.lathe([(.04, -.07), (.25, -.07), (.25, -.04), (.19, 0), (.25, .04), (.25, .07), (.04, .07)], mix(WOOD, DARKW, .3), 14)
        for s in (-1, 1): g.box((s * .12, 0, 2.30), (.05, .10, .36), DARKW, .01)
        g.tube([(0, -.20, 2.18), (0, -.22, 1.55)], .018, PALEW, 5); g.tube([(0, .20, 2.18), (.02, .60, 1.5), (.7, 1.0, .92), (1.15, .86, .90)], .018, PALEW, 5)
        with g.at(0, -.22, 1.10): g.lathe([(.02, 0), (.15, .02), (.19, .18), (.20, .34), (.17, .34), (.15, .20)], np.array([C('#7a4a30')] * 4 + [C('#5a3524')] * 2), 11); g.tube([(-.18, 0, .33), (0, 0, .50), (.18, 0, .33)], .014, DARKW, 5)
        n = 12; A = np.arange(n) * TAU / n; g.solid(np.r_[[(1.40 * math.cos(a), 1.40 * math.sin(a), -.4) for a in A], [(1.40 * math.cos(a), 1.40 * math.sin(a), .88) for a in A]], [tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])
        g.mark('well', 0, -1.95, 0)
        with g.at(3.7, .7, 0, rz=.22):                                      # and a long drink for anything with four legs
            for s in (-1, 1): g.box((0, s * .36, .20), (2.9, .15, .56), st, .04, cell=.8); g.box((s * 1.39, 0, .20), (.15, .6, .56), st, .04, cell=.8)
            g.box((0, 0, .10), (2.7, .6, .1), C('#3f8f9c'), 0); g.colbox((0, 0, .22), (2.95, .9, .56)); g.mark('trough', 0, -1.0, 0)
        jars(g, -1.9, -1.0, 0, 3, 1.1); g.box((-2.9, 1.0, .16), (.55, 1.9, .40), mix(LIME, SAND, .4), .08, cell=.7, solid=True)
    thorn(g, x - 3.9, y + 2.3, H(x - 3.9, y + 2.3), 1.18, .4, 90); g.colbox((x - 3.9, y + 2.3, z + 1.2), (.7, .7, 3)); g.mark('shade', x - 2.3, y + 1.0, z)

# ---------------------------------------------------------------- a door
def lonedoor(g, P):
    """It was here before the desert. The slippers are newer."""
    x, y = land.PAN[0], -land.PAN[1]; z = H(x, y); w, h = 1.22, 2.4; col = C('#2d6f86'); wall_ = mix(LIME, C('#d9b88c'), .5)
    with g.at(x, y, z, rz=.10):
        prof = [(-1.55, -.3), (1.42, -.3), (1.46, 1.3), (1.40, 2.15), (1.52, 2.75), (1.36, 3.15), (1.02, 3.22), (.86, 3.48), (.40, 3.56), (.15, 3.42), (-.34, 3.58), (-.62, 3.40), (-.98, 3.44), (-1.24, 3.02), (-1.50, 2.92), (-1.44, 1.9), (-1.58, 1.0)]
        g.prism(prof, -.27, .27, wall_, mix(wall_, C('#b98f66'), .4), solid=True)
        for px, pz, s, k in ((-1.15, 2.55, .34, 0), (1.12, .62, .40, 1), (-1.22, .55, .3, 2), (1.18, 2.05, .26, 3)):                       # where the plaster has given up
            for fy in (-1, 1): [g.box((px * (1 if fy < 0 else -1) + (i - .5) * .27 + .07 * (j % 2), fy * .272, pz + j * .12), (.24, .03, .095), mix(C('#c58a5e'), C('#a86f4c'), R()), .012, cell=9) for i in range(2) for j in range(2 + k % 2)]
        _olddoor(g, 0, w, h, -.285, col, 0)
        with g.at(0, 0, 0, rz=math.pi): _olddoor(g, 0, w, h, -.285, mix(col, C('#8c6a4c'), .75), 0); g.box((0, -.40, 1.24), (1.5, .09, .17), DARKW, .02); [g.box((s * .56, -.36, 1.24), (.10, .12, .30), C('#6d5040'), .01) for s in (-1, 1)]          # from behind, it is bolted
        for px, py, a in ((1.9, -.5, .3), (2.2, .4, 1.2), (-1.95, .25, 2.2), (-2.3, -.7, .7), (1.75, .75, .1)):
            with g.at(px, py, .03, rz=a): g.box((0, 0, 0), (.26, .13, .10), mix(C('#c58a5e'), C('#a86f4c'), R()), .02)
        g.mark('front', 0, -1.15, 0); g.mark('back', 0, 1.15, 0, math.pi); g.mark('slip0', .78, -.62, .03, .2); g.mark('slip1', .97, -.58, .03, .32); g.mark('crack', 0, -.42, .012); g.mark('keyhole', .10, -.40, 1.02)
    P['pan'] = [round(float(q), 2) for q in (x, z, -y)]

# ---------------------------------------------------------------- the Chickpea
def wreck(g, P):
    """How she got here is a question of who you ask. She faces the way she was going."""
    x, y = land.SHIP[0], -land.SHIP[1]; z = 5.0; L, B, D = 12.8, 4.1, 1.8; n, m = 28, 9
    def f(u, v, k=1.):
        q = abs(2 * u - 1); w = B / 2 * max(1e-3, 1 - q ** (2.5 if u > .5 else 3.4)) ** .56; a = v * math.pi / 2; sheer = 1.75 * max(0, 2 * u - 1) ** 2.1 + .95 * max(0, 1 - 2 * u) ** 2.2
        return np.array([w * math.sin(a) ** .72 * k, (.5 - u) * L - .08 * L * max(0, 2 * u - 1) ** 2 * math.sin(a), .95 - D * (1 - .55 * q ** 3) * max(0., math.cos(a)) ** .85 * k + sheer * math.sin(a)])
    gap = {8: (8, 15), 7: (9, 14), 6: (10, 14), 5: (11, 12)}; holes_ = {(18, 5), (19, 5), (19, 4), (6, 6), (22, 7)}
    with g.at(x, y, z, rz=3.927, rx=-.06, ry=-.165):
        for s in (-1, 1):
            for i in range(n):
                for j in range(m):
                    if s < 0 and j in gap and gap[j][0] <= i < gap[j][1] or s > 0 and (i, j) in holes_: continue
                    Q = [f((i + a) / n, (j + b) / m) * [s, 1, 1] for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; I_ = [f((i + a) / n, (j + b) / m, .93) * [s, 1, 1] for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; F = [(0, 1, 2, 3)] if s < 0 else [(3, 2, 1, 0)]; B_ = [(3, 2, 1, 0)] if s < 0 else [(0, 1, 2, 3)]
                    c = mix(OLDW, WHITE if j % 2 else DARKW, .13 + .05 * ((i * 7 + j * 3) % 3)) if j < 8 else mix(C('#5d8f96'), OLDP, .30 + .3 * ((i * 5) % 4 > 2)); g.add(Q, F, c, var=.03); g.add(I_, B_, mix(OLDW, DARKW, .25), var=.03)
            for i in range(n):
                if s < 0 and 8 <= i < 15: continue
                a, b = f(i / n, 1) * [s, 1, 1], f((i + 1) / n, 1) * [s, 1, 1]; g.tube([a + [0, 0, .03], b + [0, 0, .03]], .075, mix(OLDW, DARKW, .35), 6)
                lo = lambda p: p * [1, 1, 0] + [0, 0, -.6]; hi = lambda p: p + [0, 0, .10]; g.solid([lo(a), lo(b), hi(b), hi(a)], [(0, 1, 2, 3)])
            for k in range(13): u = .10 + k * .065; g.tube([f(u, v, .95) * [s, 1, 1] for v in np.linspace(.12, 1.0 if k % 4 else 1.03, 7)], .055, mix(OLDW, DARKW, .45), 5)
        for u, e in ((0., 1), (1., -1)): g.tube([f(u, v) * [0, 1, 1] + [0, e * .03, .30 * (v > .97)] for v in np.linspace(0, 1, 9)], .13, mix(OLDW, DARKW, .3), 7)
        for q in range(-4, 5):                                             # the deck, what's left of it
            px = q * .37; U = [u for u in np.linspace(.03, .97, 80) if f(u, 1)[0] * .90 > abs(px) + .17]
            if not U: continue
            y0, y1 = (.5 - U[-1]) * L, (.5 - U[0]) * L; cuts = {-4: [], -3: [(-2.6, -1.9)], -1: [(-4.3, -3.3)], 2: [(1.0, 1.5)], 3: [(-1.4, .2)]}.get(q, [])
            for a, b in zip([y0] + [c[1] for c in cuts], [c[0] for c in cuts] + [y1]): g.box((px, (a + b) / 2, .32 + R(-.012, .012)), (.345, b - a, .06), mix(OLDP, [WHITE, OLDW, DARKW][q % 3], .16), .012, cell=1.3)
        g.colbox((0, .1, .10), (3.7, 11.0, .50)); g.box((0, 3.9, .62), (2.7, .42, .08), OLDP, .02); g.box((0, 3.9, .46), (2.3, .1, .3), OLDW, .01); g.colbox((0, 3.9, .5), (2.7, .4, .36))
        g.tube([(0, -.9, -.4), (.03, -.9, 1.2), (-.02, -.88, 2.75)], [.17, .155, .14], mix(OLDW, DARKW, .15), 9); [g.tube([(-.02 + .09 * math.cos(a), -.88 + .09 * math.sin(a), 2.70), (-.02 + .10 * math.cos(a), -.88 + .10 * math.sin(a), 2.70 + h)], [.05, .008], OLDP, 4) for a, h in ((.2, .42), (1.7, .22), (3.1, .55), (4.6, .30))]; g.colbox((0, -.9, 1.4), (.4, .4, 2.8))
        g.tube([(-.35, -.55, .42), (.9, -2.6, .95), (2.35, -4.9, 1.75), (3.3, -6.5, 1.9)], [.14, .125, .10, .06], mix(OLDW, DARKW, .15), 8)                               # and the rest of the mast, where it came down
        rag = lambda u, v: [(-1.55 + 3.2 * u) * (1 - .15 * v), -.70 + 5.0 * v, 2.62 - .95 * v - .55 * math.sin(math.pi * v) * (.7 + .3 * math.sin(u * 5)) - 1.05 * abs(2 * u - 1) ** 1.6 * (1 - .55 * v) + (.0 if v < .93 else -.12 * math.sin(u * 23))]
        for i in range(12):
            for j in range(10):
                if (i, j) in {(3, 5), (4, 5), (4, 6), (8, 3), (9, 8), (10, 9), (1, 9), (2, 9), (6, 9)}: continue
                Q = [rag((i + a) / 12, (j + b) / 10) for a, b in ((0, 0), (1, 0), (1, 1), (0, 1))]; c = mix(C('#d9c6a0'), C('#b98a6a'), .55 if j % 4 == 1 else .06); sw = [.25 * math.sin(math.pi * (j + b) / 10) + .06 for b in (0, 0, 1, 1)]; g.add(Q, [(0, 1, 2, 3)], c, sway=sw, var=.02); g.add(Q, [(3, 2, 1, 0)], c * .82, sway=sw, var=.02)
        for s in (-1, 1): g.tube([(s * 1.36, 4.35, .35), (s * 1.38, 4.32, 1.78)], .05, OLDW, 6)
        for i in range(7): yy = 4.42 + i * .235; w_ = f(.5 - yy / L, .8)[0] * .93; g.box((0, yy, .93 + R(-.008, .008)), (2 * w_, .215, .06), mix(OLDP, [WHITE, OLDW, DARKW][i % 3], .18), .012, cell=1.2)                 # somewhere to stand and be in charge
        g.box((0, 4.33, .64), (2.9, .06, .54), mix(OLDW, DARKW, .2), .01); g.colbox((0, 5.15, .66), (2.7, 1.7, .60)); g.box((-.75, 4.05, .50), (.62, .40, .32), mix(OLDP, OLDW, .3), .02); g.colbox((-.75, 4.05, .50), (.62, .40, .32))
        for i in range(5): g.box((0, -4.35 - i * .235, 1.30), (1.75 - i * .22, .215, .06), mix(OLDP, [OLDW, WHITE, DARKW][i % 3], .18), .012, cell=1.2)                                                             # and somewhere for whoever is on lookout
        for s in (-1, 1): g.tube([(s * .66, -4.42, .30), (s * .66, -4.42, 1.28)], .05, OLDW, 6)
        g.mark('bow', 0, -4.82, 1.34)
        g.tube([(0, 6.62, 2.22), (.02, 5.8, 1.98), (0, 4.86, 1.80)], [.075, .06, .045], mix(WOOD, OLDW, .4), 7); g.blob((0, 4.83, 1.80), .07, mix(WOOD, OLDW, .3), 1, 0)                                  # the tiller: polished, by somebody
        g.prism([(-.05, -.9), (.05, -.9), (.05, 2.25), (-.05, 2.25)], 6.45, 7.05, mix(OLDW, DARKW, .25)); g.mark('tiller', .30, 5.02, .97)
        for s in (-1, 1):
            p = f(.86, .84) * [s, 1, 1]; a = .80; c = p + [s * .05, 0, 0]; nn = np.array([s * math.cos(a), -math.sin(a), -.1]); nn /= np.linalg.norm(nn); t = np.cross([0, 0, 1], nn); t /= np.linalg.norm(t); b = np.cross(nn, t)
            for rr, dd, k in ((.36, .02, mix(WHITE, OLDP, .35)), (.23, .034, mix(C('#2f7f86'), OLDP, .3)), (.12, .046, C('#3a3038'))): v = [c + nn * dd + t * rr * 1.25 * math.cos(q) + b * rr * math.sin(q) * .9 for q in np.arange(16) * TAU / 16]; g.add(v, [tuple(range(16))], k, var=.02, blotch=.08)
        coil(g, 1.0, 1.9, .35, .34, 4, OLDP); pot(g, -.95, 2.9, .35, .22, C('#a8674a')); crate(g, 1.15, -2.7, .35, .55, OLDP, .3)
    g.mark('aboard', x + 2.2, y + 1.6, H(x + 2.2, y + 1.6)); P['ship'] = [x, z, -y, 3.927 - TAU]

# ---------------------------------------------------------------- somebody's camp
def camp(g, P):
    """Three cushions. The kettle is on. They can't have gone far."""
    x, y = land.CAMP[0], -land.CAMP[1]; z = H(x, y); hair, pale = C('#8a614c'), C('#ecdcb6'); W, D = 7.4, 3.7
    with g.at(x, y, z, rz=.72):
        def prof(v): return np.interp(v, [0, .40, .72, 1.], [1.72, 2.30, 1.35, .10])
        def f(u, v): sag = .26 * abs(math.sin(u * math.pi * 3)) * (1 - .4 * v); return [(u - .5) * W * (1 + .05 * v), -D / 2 + D * v, prof(v) - sag * (.45 + .55 * (v < .75)) - .10 * abs(2 * u - 1) ** 3]
        cloth(g, f, 24, [(0, .05, pale), (.05, .17, hair), (.17, .25, MADDER), (.25, .30, pale), (.30, .58, hair), (.58, .62, pale), (.62, .70, MADDER), (.70, .74, pale), (.74, 1, hair)], lambda u, v: .16 * math.sin(math.pi * v))
        for s in (-1, 1):                                                   # the ends are pinned down against the wind
            E = [f(.5 + s * .5, v) for v in np.linspace(.18, 1, 8)]; G_ = [[p[0] + s * .10, p[1], .02] for p in E]
            for i in range(7): q = [E[i], E[i + 1], G_[i + 1], G_[i]]; c = [hair, mix(pale, hair, .15), MADDER][[0, 1, 2, 1, 0, 1, 0][i]]; g.add(q, [(0, 1, 2, 3)], c, sway=[.02, .02, .0, .0]); g.add(q, [(3, 2, 1, 0)], c * .85, sway=[.02, .02, 0, 0])
            g.colbox((s * W * .51, .55, .7), (.16, 2.7, 1.5))
        g.solid([[s * W / 2, *q] for s in (-1, 1) for q in ((.92, -.3), (.92, 1.24), (1.9, -.3), (1.9, .06))], BOXF)                                   # as far back as she can stand up straight, and the slope behind
        hem = np.linspace(-D / 2, D / 2, 9); [g.eyebox((0, (a + b) / 2, (prof(a / D + .5) + prof(b / D + .5)) / 2 - .10), (W, b - a, abs(prof(a / D + .5) - prof(b / D + .5)) + .12)) for a, b in zip(hem, hem[1:])]      # you can't see through a tent
        for s in (-1, 1): g.eyebox((s * W * .51, -.25, 1.72), (.14, 1.8, .7))
        for i, u in enumerate((0, 1 / 3, 2 / 3, 1)):
            px = (u - .5) * W; g.tube([(px, -D / 2 + D * .40, 0), (px, -D / 2 + D * .40, 2.36)], .045, WOOD, 6); g.tube([(px, -D / 2 + .02, 0), (px, -D / 2, 1.78)], .038, WOOD, 6); g.tube([(px, -D / 2, 1.74), (px * 1.08, -D / 2 - 1.7, .02)], .012, PALEW, 4); g.tube([(px * 1.08, -D / 2 - 1.68, .14), (px * 1.08, -D / 2 - 1.72, -.05)], .025, WOOD, 5)
        rugflat(g, -1.45, .20, -.015, 2.6, 1.7, C('#cf6248'), C('#f3e2b8'), C('#2f7488')); rugflat(g, 1.35, .28, -.010, 2.4, 1.6, C('#4c9a98'), C('#f3e2b8'), C('#c4583f'), .06)
        for i, (px, py, a, b, r) in enumerate(((-2.1, .75, MADDER, SAFF, .1), (-.75, .85, INDIGO, C('#e7ded0'), -.1), (1.0, .80, SAFF, MADDER, .15))): cushion(g, px, py, .02, .60, a, b, r); g.mark(f'seat{i}', px, py, .10, -.0)
        g.mark('fourth', .14, .95, .02, .22)
        bolster(g, 2.35, .75, .02, .9, .15, C('#2d7f9a'), SAFF, 1.4)
        for px, c in ((2.75, C('#a8573a')), (3.2, C('#8d5b3a'))): g.blob((px, 1.15, .28), (.30, .20, .30), c, 2, .10); g.box((px, .95, .40), (.40, .04, .24), mix(c, SAFF, .35), .01); g.tube([(px - .1, .92, .40), (px, .90, .30), (px + .1, .92, .40)], .015, GOLD, 4)          # saddle bags
        pot(g, -3.1, .95, 0, .26, C('#b9664a'), tall=1.25); lantern(g, -W / 6, -D / 2 - .02, 1.74, 1.1, cord=.22)
    fx, fy = x + .72, y - 3.35; fz = H(fx, fy)
    for i in range(10): a = i * TAU / 10 + R(-.1, .1); g.blob((fx + .56 * math.cos(a), fy + .56 * math.sin(a), fz + .05), (.17, .14, .12), mix(STONE, DARKW, R(.05, .4)), 1, .18, sd=i)
    g.lathe([(.46, .015), (.30, .05), (.01, .07)], np.array([C('#8a7a6e'), C('#6d625c'), C('#4a4444')]), 12, (fx, fy, fz)); [g.tube([(fx + .34 * math.cos(a), fy + .34 * math.sin(a), fz + .06), (fx - .10 * math.cos(a + .3), fy - .10 * math.sin(a + .3), fz + .20)], [.05, .035], mix(DARKW, C('#2a2226'), .5), 5) for a in (.3, 1.7, 3.0, 4.4, 5.5)]
    for a in (.0, 2.1, 4.2): g.tube([(fx + .42 * math.cos(a), fy + .42 * math.sin(a), fz), (fx + .10 * math.cos(a), fy + .10 * math.sin(a), fz + .66)], .016, C('#4a4a50'), 5)
    with g.at(fx, fy, fz + .60): g.lathe([(.02, 0), (.13, .02), (.17, .10), (.13, .20), (.06, .25), (.07, .28), (.02, .31), (.025, .34), (0, .36)], C('#8f6a45'), 12); g.tube([(.14, 0, .10), (.24, 0, .15), (.29, 0, .24)], [.03, .02, .014], C('#8f6a45'), 6); g.tube([(-.14, 0, .18), (-.22, 0, .22), (-.20, 0, .08), (-.15, 0, .06)], .012, DARKW, 5)
    tx, ty = fx - 1.02, fy + .55; g.lathe([(.02, .06), (.30, .06), (.34, .10), (.30, .085), (.01, .08)], GOLD, 16, (tx, ty, H(tx, ty))); [g.lathe([(.025, 0), (.032, .05), (.030, .09), (.022, .085)], np.array([C('#e8e2d0'), C('#c8702f'), C('#f2ead8'), C('#a8502a')]), 8, (tx + a, ty + b, H(tx, ty) + .09)) for a, b in ((-.12, .05), (.10, .10), (.02, -.12))]
    for i in range(9): px, py = fx + 1.5 + (i % 3) * .10 + R(-.02, .02), fy + .4 + R(-.05, .05); g.tube([(px, py - .32, H(px, py) + .05 + .09 * (i // 3)), (px + R(-.05, .05), py + .32, H(px, py) + .05 + .09 * (i // 3))], .038, mix(WOOD, OLDW, R()), 5)
    g.mark('fire', fx, fy, fz + .10); g.mark('kettle', fx, fy, fz + .8); g.mark('cups', tx, ty, H(tx, ty) + .1); g.mark('camp', x, y - 1.2, z); g.lamp(fx, fy, fz + .5, 1.35)

# ---------------------------------------------------------------- the gardens
W_ = lambda q, a=None: [(x, -z) for x, z in q]
RUNS = [W_([(75.4, -50.6), (64, -52.4), (50, -53.6), (43.4, -52.4)]), W_([(78.2, -43.4), (75.6, -37.6), (60, -36.8), (47, -35.4), (43.4, -35.0)]), W_([(86, -53.2), (92, -60), (91.4, -70)])]
WALLS = [W_([(43, -73.6), (54, -75.6), (67.4, -74.8)]), W_([(72.8, -74.6), (88, -75.4), (105.4, -72.6), (107.6, -56), (106.6, -40)]), W_([(106, -31.4), (103.6, -22.4), (84, -20.4), (70, -21.8), (58, -21.0)]), W_([(48.4, -21.6), (43, -22.8), (42.2, -26.6)]), W_([(41.8, -35.6), (41.4, -43.4)]), W_([(41.8, -51), (42.8, -62), (43, -73.6)]), W_([(58, -39.6), (57.6, -45.4)]), W_([(74, -56.5), (75, -66), (74.6, -73)])]
def mudwall(g, P, h=.92, w=.36):
    (_, L), n = at2(P, 0), None; n = max(2, int(L / 1.6)); sec = [(-w * .62, -.4), (-w * .5, h * .72), (-w * .30, h * .97), (w * .28, h), (w * .5, h * .70), (w * .62, -.4)]; R_ = []
    for i in range(n + 1):
        p, _ = at2(P, i / n); a, _ = at2(P, max(0, i / n - .01)); b, _ = at2(P, min(1, i / n + .01)); d = (b - a) / (np.linalg.norm(b - a) + 1e-9); s = np.array([d[1], -d[0]]); k = (1 - .5 * (i in (0, n))) * (1 + .10 * float(noise3([p[0], p[1], 0], .4, 3))); R_.append([(p[0] + s[0] * u, p[1] + s[1] * u, H(*p) + (v * k if v > 0 else v)) for u, v in sec])
    m = len(sec)
    for A, B in zip(R_, R_[1:]):
        c = [MUD, mix(MUD, PALEM, .6), mix(PALEM, WHITE, .15), mix(MUD, PALEM, .6), MUD]
        for j in range(m - 1): g.add([A[j], B[j], B[j + 1], A[j + 1]], [(3, 2, 1, 0)], c[j], var=.04)
        g.solid([A[0], B[0], B[2], A[2], A[5], B[5], B[3], A[3]], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7)])
    for E, o in ((R_[0], 1), (R_[-1], 0)): g.add(E, [tuple(range(m))[::-1] if o else tuple(range(m))], MUD)
def runnel(g, wet, P):
    """Water, going where it is told, between two hand-wide banks of plaster."""
    _, L = at2(P, 0); n = max(2, int(L / 1.3)); Q = []
    for i in range(n + 1): p, _ = at2(P, i / n); a, _ = at2(P, max(0, i / n - .012)); b, _ = at2(P, min(1, i / n + .012)); d = (b - a) / (np.linalg.norm(b - a) + 1e-9); Q.append((p, np.array([d[1], -d[0]]), H(*p), math.atan2(-d[1], d[0]) % TAU))
    for (p, s, z, a), (q, t, y, b) in zip(Q, Q[1:]):
        E = lambda p, s, z, u, v: (p[0] + s[0] * u, p[1] + s[1] * u, z + v)
        for k in (-1, 1): S_ = [(k * .20, -.12), (k * .20, .13), (k * .24, .155), (k * .36, .145), (k * .42, .10), (k * .52, -.2)]; [g.add([E(p, s, z, *S_[j]), E(q, t, y, *S_[j]), E(q, t, y, *S_[j + 1]), E(p, s, z, *S_[j + 1])], [(0, 1, 2, 3) if k > 0 else (3, 2, 1, 0)], [C('#8a9a78'), mix(MUD, OLIVE, .30), mix(PALEM, MUD, .4), mix(MUD, OLIVE, .12), MUD][j], var=.05) for j in range(5)]
        wet.add([E(p, s, z, -.21, .075), E(q, t, y, -.21, .075), E(q, t, y, .21, .075), E(p, s, z, .21, .075)], [(3, 2, 1, 0)], C('#4fb0b4'), sway=.5, glow=min(.97, a / TAU), var=0, blotch=0)
def gardens(g, wet, P, T):
    x, y = land.SPRING[0], -land.SPRING[1]; lv = 2.92; A = np.arange(28) * TAU / 28
    for r0, r1 in ((0, 3), (3, 6), (6, 9.4)): wet.add([(x + r * math.cos(a), y + r * math.sin(a) * .8, lv) for r in (r0, r1) for a in A], [(i, (i + 1) % 28, 28 + (i + 1) % 28, 28 + i)[::-1] for i in range(28)], C('#4fb0b4'), sway=.0, glow=0., var=0, blotch=0)
    P['pool'] = [x, lv, -y]
    for r in RUNS: runnel(g, wet, r)
    for w in WALLS: mudwall(g, w)
    clear = lambda px, py, a, b, c: paths(px, py, ('garden 1', 'garden 2', 'garden 3', 'garden 4', 'lane e', 'east end')) > a and min(near(r, px, py) for r in RUNS) > b and min(near(w, px, py) for w in WALLS) > c and min(near(w, px, py) for w in WALLS) * 0 + math.hypot(px - x, (py - y) * 1.25) > 8.6
    spots = []
    for i in range(4000):                                                   # palms, not in rows: whoever planted them was talking at the time
        px, py = R(45, 104), R(23.5, 72.5)
        if 44 < px < 57 and 37 < py < 47 or 46 < px < 65.5 and 56 < py < 71: continue
        if not clear(px, py, 1.1, 1.3, 1.5) or any(math.hypot(px - a, py - b) < 5.6 for a, b in spots): continue
        spots.append((px, py))
        if len(spots) >= 40: break
    for i, (px, py) in enumerate(spots):
        k = ('palmA', 'palmB', 'granate', 'palmA', 'palmC', 'palmB', 'granate')[i % 7]; s = R(.86, 1.12); T.append((k, px, py, R(0, TAU), s)); g.colbox((px, py, H(px, py) + 1), (.5, .5, 2.2) if k != 'granate' else (.4, .4, 2)); k in ('palmA', 'palmB') and g.mark(f'date{i}', px, py, H(px, py))
    for x0, x1, y0, y1 in ((45.2, 56.2, 38.4, 46), (47.4, 64.6, 57.4, 70.2)):                                                   # two green beds, and the furrows between
        for r in np.arange(y0, y1, 1.15): [T.append(('crop', c, r + .06 * math.sin(c), R(-.06, .06) + math.pi * (R() < .5), R(.9, 1.15))) for c in np.arange(x0, x1, 1.9) if clear(c, r, .3, .7, .6)]
    for i in range(16):
        a = i * TAU / 16 + R(-.12, .12); px, py = x + 7.3 * math.cos(a), y + 6.0 * math.sin(a)
        if min(near(r, px, py) for r in RUNS) > .9 and i not in (9, 10): T.append(('reeds', px, py, R(0, TAU), R(.8, 1.15)))
    for a, l in ((.6, .9), (2.3, 1.1), (5.2, 1.0)): px, py = x + 9.3 * math.cos(a), y + 7.7 * math.sin(a); T.append(('palmB', px, py, a + math.pi * .0, l)); g.colbox((px, py, H(px, py) + 1), (.5, .5, 2.2)); g.mark(f'date{60 + int(a)}', px, py, H(px, py))
    # an arm for lifting water, and a roof of palm leaves to lie under while thinking about it
    sx, sy = x - 7.9, y - 1.6; sz = H(sx, sy); [g.tube([(sx, sy + s * .35, sz - .2), (sx, sy + s * .12, sz + 1.9)], [.08, .06], WOOD, 6) for s in (-1, 1)]; g.tube([(sx, sy - .25, sz + 1.86), (sx, sy + .25, sz + 1.86)], .045, WOOD, 6); g.colbox((sx, sy, sz + 1), (.3, .9, 2)); g.tube([(sx - 1.7, sy, sz + 1.05), (sx, sy, sz + 1.95), (sx + 3.0, sy + .3, sz + 3.55)], [.075, .06, .03], mix(WOOD, PALEW, .3), 6); g.blob((sx - 1.75, sy, sz + .92), (.30, .28, .26), MUD, 2, .12); g.tube([(sx + 2.95, sy + .3, sz + 3.52), (sx + 2.95, sy + .3, lv + .55)], .012, PALEW, 4); g.lathe([(.02, 0), (.14, .02), (.18, .28), (.15, .28)], C('#7a4a30'), 9, (sx + 2.95, sy + .3, lv + .18))
    hx, hy = 91.5, 41.5; hz = H(hx, hy)
    with g.at(hx, hy, hz, rz=-.25):
        for a in (-1.6, 1.6):
            for b in (-1.1, 1.1): g.tube([(a, b, -.2), (a, b, 2.25 + .12 * (b > 0))], .065, mix(WOOD, STONE, .3), 6); g.colbox((a, b, 1), (.2, .2, 2))
        for i in range(26): px = -2.0 + i * .16; c = mix(C('#b99a5a'), OLIVE, R(0, .45)); g.tube([(px, -1.6 + R(-.12, .1), 2.16), (px + R(-.05, .05), 0, 2.36), (px, 1.6 + R(-.1, .15), 2.42)], [.05, .06, .03], c, 4)
        for b in (-1.1, 1.1): g.tube([(-1.95, b, 2.24 + .10 * (b > 0)), (1.95, b, 2.24 + .10 * (b > 0))], .05, WOOD, 5)
        g.box((.1, .55, .38), (2.5, .95, .10), PALEW, .02, cell=.6); [g.box((a, b, .16), (.09, .09, .36), WOOD, .01) for a in (-1.05, 1.25) for b in (.15, .95)]; rugflat(g, .1, .55, .415, 2.2, .8, C('#2f6f7a'), MADDER, C('#e7ded0')); g.colbox((.1, .55, .22), (2.5, .95, .44)); pot(g, -1.75, -.2, 0, .22, C('#b9664a')); bolster(g, -.92, .55, .43, .66, .10, MADDER, SAFF, math.pi / 2); g.mark('hut', -.16, .55, .43, math.pi / 2)
    basket(g, 66.2, 38.8, H(66.2, 38.8), .28, .26, C('#8c3a24')); jars(g, 72.6, 45.4, H(72.6, 45.4), 2, 1.); g.mark('garden', 66, 33, H(66, 33))

# ---------------------------------------------------------------- somebody is building a ship. Ask who for and they all start talking about the weather
YARD = (-51.5, 15.5, -.52)
def yard(g, P):
    cx, cy, a = YARD; z0 = H(cx, cy); ca, sa = math.cos(a), math.sin(a); W = lambda x, y: (cx + x * ca - y * sa, cy + x * sa + y * ca); h = lambda x, y: H(*W(x, y)); TW = C('#c79a66'); TW2 = C('#b28352')
    zb, zs = h(0, -5.2), h(0, 5.2); keel_ = lambda y: .5 * (zb + zs) + .62 + (zs - zb) / 10.4 * y; P['pitch'] = round((zs - zb) / 10.4, 4)
    with g.at(cx, cy, 0, rz=a):
        for y in (-3.4, -1.7, 0, 1.7, 3.4):                                       # blocks for the keel to lie on
            t = keel_(y) + .02; b = h(0, y) - .15; g.box((0, y, (t + b) / 2), (.95, .34, t - b), mix(TW2, OLDW, .5), .03, cell=.6); g.box((.02, y + .04, t - .10), (.62, .40, .16), TW, .03)
        for s in (-1, 1): g.tube([(s * 1.15, y, h(s * 1.15, y) + .07) for y in np.linspace(-9.6, 5.4, 12)], .13, mix(OLDW, TW2, .3), 7)      # two greased logs, all the way down to the water
        for y in np.linspace(-9.0, 5.0, 9): g.tube([(-1.7, y, h(-1.7, y) - .01), (1.7, y + .1, h(1.7, y) - .01)], .09, OLDW, 6)
        # two long legs and a pulley, leaning over her
        T_ = np.array([2.75, .2, keel_(0) + 5.7])
        for y in (-1.6, 2.0): b = np.array([4.7, y, h(4.7, y) - .3]); g.tube([b, T_ + (T_ - b) * .07], [.12, .08], OLDW, 7); g.colbox(tuple(b + [0, 0, 1.0]), (.3, .3, 2.2))
        g.tube([(4.36, -1.29, h(4.4, 0) + 1.15), (4.36, 1.69, h(4.4, 0) + 1.15)], .05, OLDW, 5); g.tube([T_ + [.05, -.16, -.05], T_ + [.05, .16, -.05]], .13, DARKW, 9); g.mark('sheer', T_[0] - .02, T_[1], T_[2] - .15)
        x, y = 4.55, -2.45; z = h(x, y); g.tube([(x - .10, y, z - .4), (x + .06, y, z + .62)], [.09, .075], OLDW, 7); g.tube([(x - .02, y + .03, z + .36), (x - .02, y + .17, z + .36)], .10, DARKW, 9); g.mark('block', x - .02, y + .10, z + .46); g.colbox((x, y, z + .3), (.26, .26, .7))
        # timber, squared and stacked
        for i in range(11):
            r, c = divmod(i, 4); x = 6.9 + c * .34 + r * .15; g.box((x, 3.0 + R(-.2, .2), h(7.4, 3) + .16 + r * .25), (.30, 5.0 + R(-.5, .4), .22), mix(TW, TW2, R(0, .8)), .025, cell=1.0)
        g.colbox((7.4, 3.0, h(7.4, 3) + .35), (1.6, 5.2, .9))
        # a plank on two horses, and what comes off it
        for y in (-4.6, -6.3):
            for s in (-1, 1): g.tube([(5.0 + s * .30, y, h(5, y) - .05), (5.0, y, h(5, y) + .84)], .045, OLDW, 5)
        g.box((5.0, -5.45, h(5, -5.4) + .88), (.34, 3.3, .09), TW, .02, cell=.8); g.colbox((5.0, -5.45, h(5, -5.4) + .45), (.5, 2.4, .95))
        for i in range(34): x, y = 5.0 + R(-1.1, 1.1), -5.4 + R(-1.5, 1.5); r = R(.03, .06); q = R(0, TAU); g.tube([(x + r * math.cos(t) + .02 * t * math.cos(q), y + .02 * t * math.sin(q), h(x, y) + r + .01 + r * math.sin(t)) for t in np.linspace(0, 6.5, 8)], .008, mix(TW, WHITE, R(0, .5)), 3, cap=False)
        # the pitch pot
        x, y = -4.3, -1.6; z = h(x, y); [g.blob((x + .42 * math.cos(q), y + .42 * math.sin(q), z + .10), (.16, .14, .14), C('#a08a80'), 1, .15) for q in np.arange(6) * TAU / 6]; g.lathe([(.05, .22), (.30, .26), (.40, .46), (.38, .66), (.43, .70), (.36, .69), (.34, .60), (.02, .58)], np.array([C('#3a3038')] * 5 + [C('#4a3c40')] + [C('#1e1a20')] * 2), 14, (x, y, z)); g.colbox((x, y, z + .4), (.9, .9, .9)); g.tube([(x - .28, y - .1, z + .5), (x + .22, y + .2, z + 1.35)], .025, PALEW, 5); g.mark('pot', x, y, z + .62); g.mark('potfire', x, y, z + .12)
        # shade, made out of an old sail; a mat, some logs, and the jar everybody drinks out of
        x, y = -6.0, 4.0; z = h(x, y); Q = [(-1.9, -1.5, 2.35), (1.8, -1.6, 2.55), (1.9, 1.6, 2.3), (-1.8, 1.5, 2.1)]
        for px, py, pz in Q: g.tube([(x + px, y + py, h(x + px, y + py) - .2), (x + px * 1.02, y + py * 1.02, z + pz + .12)], .05, OLDW, 6); g.colbox((x + px, y + py, z + 1.0), (.18, .18, 2.2))
        def roof_(u, v): p = np.array(Q); q = (p[0] * (1 - u) + p[1] * u) * (1 - v) + (p[3] * (1 - u) + p[2] * u) * v; return (x + q[0] * 1.06, y + q[1] * 1.08, z + q[2] - .34 * math.sin(math.pi * u) * math.sin(math.pi * v))
        g.grid(roof_, 12, 10, lambda u, v: mix(C('#c9694a') if int(u * 5.999) % 2 else C('#ead7b0'), OLDW, .08), both=True, sway=lambda u, v: .22 * math.sin(math.pi * u) * math.sin(math.pi * v), var=0)
        for lx, ly, rz_ in ((-1.05, .15, 1.45), (.15, 1.15, .1)): g.tube([(x + lx - .8 * math.cos(rz_), y + ly - .8 * math.sin(rz_), z + .24), (x + lx + .8 * math.cos(rz_), y + ly + .8 * math.sin(rz_), z + .24)], .22, mix(OLDW, TW2, .4), 9); g.colbox((x + lx, y + ly, z + .22), (.45 if rz_ > 1 else 1.6, 1.6 if rz_ > 1 else .45, .46))
        pot(g, x + 1.35, y - 1.0, z, .26, C('#c98a63')); g.colbox((x + 1.35, y - 1.0, z + .4), (.5, .5, .9)); coil(g, 3.2, 3.6, h(3.2, 3.6), .42, 4); q_ = lambda u, v: (x - 1.15 + 2.1 * u + .10 * math.sin(v * 9), y - .55 + 1.75 * v + .10 * math.sin(u * 8 + 1), h(x - 1.15 + 2.1 * u, y - .55 + 1.75 * v) + .035 + .07 * abs(math.sin(u * 7 + v * 4) * math.sin(v * 8 - u * 3)) * math.sin(math.pi * u) * math.sin(math.pi * v)); g.grid(q_, 16, 14, lambda u, v: mix(C('#f0e2c4'), C('#d9c49c'), .5 * abs(math.sin(u * 7 + v * 4))), both=True, var=.01); coil(g, 9.6, -2.0, h(9.6, -2.0), .34, 3); basket(g, -3.6, .9, h(-3.6, .9), .28, .26, C('#d8c5a8'))
    g.mark('rose', cx, cy, keel_(0), a)

# ---------------------------------------------------------------- the beaches, and the way there
def beaches(g, P, T):
    for x, y, r in ((-62.4, 14.2, .15), (-68.6, 16.6, -.45)):
        with g.at(x, y, H(x, y), rz=r): drying(g)
    x, y = -39.4, 20.4; z = H(x, y)                                         # fish on a line, all facing the same way
    for s in (-1, 1): g.tube([(x + s * 1.5, y, z - .3), (x + s * 1.46, y, z + 1.55)], .05, OLDW, 6); g.colbox((x + s * 1.5, y, z + .8), (.14, .14, 1.6))
    for q in (0, 1): g.tube([(x - 1.5, y, z + 1.5 - q * .55), (x, y, z + 1.42 - q * .55), (x + 1.5, y, z + 1.5 - q * .55)], .010, PALEW, 4)
    for i in range(16):
        u = (i % 8 - 3.5) * .36; q = i // 8; c = mix(C('#9fb0b8'), C('#d8c5a8'), R(0, .6)); t = z + 1.44 - q * .55; g.add([(x + u, y - .02, t), (x + u + .05, y - .02, t - .12), (x + u + .02, y - .02, t - .27), (x + u + .06, y - .02, t - .36), (x + u - .06, y - .02, t - .36), (x + u - .02, y - .02, t - .27), (x + u - .05, y - .02, t - .12)], [tuple(range(7)), tuple(range(7))[::-1]], c, sway=[0, .1, .2, .25, .25, .2, .1], var=.03)
    basket(g, x + .9, y - .8, z, .30, .26, C('#9fb0b8')); coil(g, x - .9, y - .9, z, .34, 4)
    for q in ((-42.6, 26.0, 'palmA', .95), (-57.8, 19.4, 'palmB', 1.05), (-61.4, 22.6, 'palmA', 1.1), (-59.6, 21.0, 'palmC', 1.), (-72.5, 20.6, 'palmB', .9), (-48.6, 56.5, 'palmA', 1.), (-60.6, 58, 'palmB', 1.05), (-62.6, 71, 'palmA', .96), (-59.0, 92.4, 'palmB', 1.1), (-61.4, 94.8, 'palmA', 1.05),
              (47.5, 15.6, 'palmB', 1.0), (58.6, 17.6, 'palmA', 1.08), (48.4, 19.8, 'palmC', 1.), (39.4, 94.9, 'palmB', 1.), (44, 95.5, 'palmA', 1.1), (118, 17, 'palmA', 1.), (121, 20.5, 'palmB', 1.05), (-22.5, 121, 'palmA', 1.1), (-25.8, 126, 'palmB', 1.05), (31, 118.5, 'palmA', 1.05), (33.6, 126.5, 'palmB', .95), (30.5, 137.5, 'palmA', 1.), (-24, 137, 'palmC', 1.1), (-17, 150, 'palmA', 1.08), (14, 156, 'palmB', 1.)):
        px, py, k, s = q
        if paths(px, py) < .9: print('   a palm in the way at', px, py)
        T.append((k, px, py, R(0, TAU), s)); g.colbox((px, py, H(px, py) + 1), (.5, .5, 2.2))
    for (px, py, s) in ((-38.6, 7.2, 1.15), (-40.4, 8.6, .8), (-66, 15.6, .9), (44.6, 8.0, 1.1), (47.2, 10.2, .8), (86, 15.6, 1.3), (110, 7, 1.2), (-84, 13.4, 1.4), (-126, 8, 1.2), (-150, 0, 1.6)): T.append(('rock', px, py, R(0, TAU), s)); g.colbox((px, py, H(px, py) + .2), (1.6 * s, 1.3 * s, .8 * s))
    for k in ('to the camp', 'to the pan', 'behind'):
        p, _ = land.WAYS[k]; _, L = at2(p, 0)
        for t in np.arange(26, L - 12, 27): (u, _), (v, _) = at2(p, t / L), at2(p, t / L + .01); d = v - u; d /= np.linalg.norm(d); c = u + np.array([-d[1], d[0]]) * 2.4; T.append(('cairn', c[0], -c[1], R(0, TAU), R(.95, 1.25)))
    n = 0
    for i in range(3000):
        px, py = R(-150, 130), R(12, 190); q = float(noise3([px, py, 0], .05, 40))
        if q < .22 or n >= 90 or land.rbox and math.hypot(px - land.PAN[0], py + land.PAN[1]) < 44 or paths(px, py) < 1.2 or -57 < px < 38 and 0 < py < 150 or 40 < px < 109 and 20 < py < 77: continue
        if H(px, py) > 9 or H(px, py) < 1.2: continue
        n += 1; b = ('scrub', px, py, R(0, TAU), R(.8, 1.5)); 38 < px < 64 and 77 < py < 93.5 or T.append(b)                     # (not in anybody's front room)

def build():
    seed(27); P = {}; T = []; G_ = [Geo(k) for k in ('well', 'door', 'ship', 'camp', 'garden', 'beach')]; wet = Geo('wet'); w, d, s, c, g, b = G_
    well(w, P); lonedoor(d, P); wreck(s, P); camp(c, P); gardens(g, wet, P, T); beaches(b, P, T); yard(b, P); X = []
    for i, (k, f) in enumerate(PIECES.items()): seed(100 + i); q = Geo('x_' + k); f(q); X.append(q)
    P['trees'] = {k: [[round(float(v), 2) for v in (x, H(x, y), -y, r, s)] for q, x, y, r, s in T if q == k] for k in PIECES}
    for q in G_:
        for n, m in q.pts.items(): P[n] = m
    return G_, wet, X, P

if __name__ == '__main__':
    import lib; lib.TOP = .66; reset(); t = time.time(); gs, wet, X, P = build(); print('  built', round(time.time() - t, 1), 's', {g.name: g.n for g in gs + [wet] + X}, {k: len(v) for k, v in P['trees'].items()}); lamps = sum((g.lamps for g in gs), []); obs = [to_object(g, lamps) for g in gs]; ex = [to_object(g, .42 if g.name == 'x_cushion' else 0.) for g in X]; ow = to_object(wet, 0.)
    if '-nobake' not in sys.argv:
        for i, e in enumerate(ex): e.location = (2000 + 40 * i, 0, 0)
        ow.hide_render = True; bake_ao(obs + ex); ow.hide_render = False
        for e in ex: e.location = (0, 0, 0)
    cg = Geo('outside')
    for g in gs: cg.cF += [tuple(k + cg.cn for k in f) for f in g.cF]; cg.cV += g.cV; cg.cn += sum(len(v) for v in g.cV)
    col = collider(cg); col.hide_render = True; eye = veil(gs, 'outside_eye'); P['_lamps'] = [[round(float(q), 2) for q in (l[0], l[2], -l[1], l[3])] for l in lamps]; export('outside', obs + [ow, col, eye] + ex, P); print('  done', round(time.time() - t, 1), 's')
