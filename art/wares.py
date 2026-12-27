"""Things out of the market that get picked up, eaten, fought over or ridden on; and who lives down there the rest of the time.
Each is its own piece, standing on the origin."""
from kit import *
RED, RED2, BLUE, GOLDEN, CREAMY = C('#b8443a'), C('#8f2f34'), C('#2f5f88'), C('#e6ab45'), C('#f1e2c2')

def rug():
    """The carpet nobody could say no to. Lies flat, a grown-up and a goat long; the game does the waving"""
    g = Geo('rug'); w, l, nu, nv = 1.36, 2.10, 27, 42; pal = kilim(nu, nv, RED, CREAMY, BLUE, 2)
    def col(i, j):
        d = min(i, nu - 1 - i, j, nv - 1 - j)
        return GOLDEN if d == 1 else RED2 if d == 0 else pal(i, j)
    for s in (1, -1): weave(g, lambda u, v: ((u - .5) * w, (v - .5) * l * s, .008 * s), nu, nv, (lambda i, j: col(i, j)) if s > 0 else (lambda i, j: mix(col(i, j), RED2, .35)))
    for e in (-1, 1):                                                          # a fringe at each end, and a tassel on every corner
        for i in range(30): x = (i + .5) / 30 * w - w / 2; y = e * l / 2; g.add([(x - .012, y, 0), (x + .012, y, 0), (x + R(-.01, .01), y + e * R(.085, .115), 0)], [(0, 1, 2), (2, 1, 0)], CREAMY, var=.03)
        for k in (-1, 1): x, y = k * w / 2, e * (l / 2 + .02); g.lathe([(.004, -.0), (.028, -.035), (.024, -.06), (.040, -.17), (.0, -.175)][::-1], np.array([GOLDEN, GOLDEN, RED2, GOLDEN, GOLDEN]), 7, (x, y, .02))
    return g
def shell():
    """a cup with a lid nobody has the other half of: ribs, and a knob on top"""
    g = Geo('shell'); n = 11; P = [(.175, 0), (.170, .045), (.140, .115), (.085, .175), (.035, .205), (.028, .228), (.0, .236)]; cols = [C('#e9cdb0'), C('#f0d9bd'), C('#d99a78'), C('#efd8bd'), C('#c87f63'), C('#f3e6d2'), C('#f3e6d2')]
    seg = 44; V = []; K = []
    for (r, z), c in zip(P, cols):
        for i in range(seg): a = i / seg * TAU; q = 1 + .075 * math.cos(a * n) * (r / .175); V.append((r * q * math.cos(a), r * q * math.sin(a), z)); K.append(c * (1 - .10 * (.5 - .5 * math.cos(a * n)) * (r / .175)))
    F = [(j * seg + i, j * seg + (i + 1) % seg, (j + 1) * seg + (i + 1) % seg, (j + 1) * seg + i) for j in range(len(P) - 1) for i in range(seg)]; g.add(V, F, np.array(K), var=0, blotch=.03); return g
def pearl(): g = Geo('pearl'); g.blob((0, 0, 0), .062, C('#fbf1e6'), 3, 0, top=C('#ffe3e3')); return g
def bottle():
    """It came in by itself. It snores"""
    g = Geo('bottle'); A, B_ = C('#4a3f86'), C('#6b5aa8'); g.lathe([(.0, 0), (.070, 0), (.078, .012), (.066, .026), (.105, .075), (.118, .125), (.098, .175), (.050, .215), (.030, .250), (.027, .315), (.040, .325), (.040, .340), (.026, .345), (.0, .345)], np.array([GOLDEN, GOLDEN, GOLDEN, A, A, B_, B_, A, A, A, GOLDEN, GOLDEN, GOLDEN, GOLDEN]), 20)
    g.lathe([(.024, .345), (.027, .385), (.020, .392), (.0, .392)], C('#b98855'), 10); g.lathe([(.1195, .117), (.1215, .125), (.1195, .133)], GOLDEN, 20); return g
def globe():
    """a net-float with nothing in it yet. The light goes in by the door, like everybody"""
    g = Geo('globe'); r = .20; g.blob((0, 0, 0), r, C('#ffcf7a'), 3, 0, glow=1., var=0, blotch=0)
    for a in (0, math.pi / 2): g.tube([(r * 1.03 * math.sin(t) * math.cos(a), r * 1.03 * math.sin(t) * math.sin(a), r * 1.03 * math.cos(t)) for t in np.linspace(0, TAU, 25)], .010, DARKW, 5, cap=False)
    g.tube([(r * 1.03 * math.cos(t), r * 1.03 * math.sin(t), 0) for t in np.linspace(0, TAU, 25)], .010, DARKW, 5, cap=False); g.tube([(0, 0, r), (0, 0, r + .16)], .012, DARKW, 5); return g
def cup():
    """tea, which is the same tea whoever you buy it from"""
    g = Geo('cup'); g.lathe([(.0, .0), (.030, .0), (.026, .035), (.036, .085), (.033, .085), (.0, .074)], np.array([C('#e8c98a'), C('#e8c98a'), C('#c9803a'), C('#d99a55'), C('#a8562a'), C('#a8562a')]), 12); g.lathe([(.0, -.008), (.055, -.004), (.058, .004), (.0, .002)], C('#e9e2d0'), 14); return g
def mussel():
    """one half. Two of them can clap"""
    g = Geo('mussel'); A, B_ = C('#34405f'), C('#56688c')
    def f(u, v): a = u * TAU; r = v; x = .055 * r * math.cos(a) * (1.1 - .35 * math.sin(a)); y = .115 * r * math.sin(a) + .105; return (x, y, .038 * (1 - r * r) ** .8 if r < 1 else 0)
    g.grid(f, 14, 4, lambda u, v: mix(B_, A, .5 + .5 * math.cos(v * 13))); g.grid(lambda u, v: (lambda p: (p[0] * .94, p[1], p[2] * .55 + .001))(f(1 - u, v)), 14, 4, C('#d9e0ea')); return g
def bundle():
    """a whole stall, in the time it takes to pull a tablecloth off. White, so that the game can say whose it was"""
    g = Geo('bundle'); W1, W2, K_ = C('#ffffff'), C('#d8d2cc'), C('#8f857c'); n = 36
    def f(u, v): a = u * TAU; r = .02 + .62 * math.sin(math.pi * min(1, v * .93 + .05) ** .80) ** .78; k = .045 * math.sin(a * 5 + v * 4) + .03 * math.sin(a * 9 - v * 7); r *= 1 + k * (1.6 if v > .6 else .8); return (r * math.sin(a), -r * math.cos(a), .92 * v ** 1.05)
    g.grid(f, n, 13, lambda u, v: mix(W2, W1, .5 + .5 * math.sin(u * TAU * 5 + v * 4)), var=.01)
    g.lathe([(.105, .84), (.135, .88), (.105, .93)], K_, 14)
    for i in range(4):
        a = i / 4 * TAU + .5; c, s = math.cos(a), math.sin(a); V = [(.05 * c - .07 * s, .05 * s + .07 * c, .88), (.05 * c + .07 * s, .05 * s - .07 * c, .88), (.26 * c + .10 * s, .26 * s - .10 * c, 1.10 + .05 * i % .1), (.40 * c, .40 * s, 1.02), (.26 * c - .10 * s, .26 * s + .10 * c, 1.14)]; g.add(V, [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], W1 if i % 2 else W2, var=.01)
    return g
def hook():
    """Idris's. It has never met anybody"""
    g = Geo('hook'); g.tube([(0, 0, .16), (0, 0, .02), (0, .012, -.05), (0, .055, -.095), (0, .105, -.075), (0, .125, -.02), (0, .120, .015)], [.010, .010, .011, .011, .010, .008, .002], C('#c9c4bc'), 6); g.tube([(0, .028 * math.cos(a), .185 + .028 * math.sin(a)) for a in np.linspace(0, TAU, 11)], .007, C('#c9c4bc'), 5, cap=False); g.blob((0, 0, .29), (.035, .035, .05), C('#6d7280'), 1, 0); return g
def spool():
    """what's left of a rope when somebody lets go of the other end"""
    g = Geo('spool'); [g.tube([((.30 + R(-.02, .02)) * math.cos(t), (.30 + R(-.02, .02)) * math.sin(t), .05 + k * .075) for t in np.linspace(0, TAU, 19)], .042, mix(C('#c9a870'), C('#a98a5c'), k / 3), 6, cap=False) for k in range(3)]; return g

# ---- and the neighbours. uv.x says how far back along the fish each bit is, for the wriggling
def fish(n, L_, H_, W_, c1, c2, c3, tail=.30, fin=.5):
    g = Geo(n); m, k = 12, 8; prof = lambda t: math.sin(math.pi * t ** .72) ** .85
    def f(u, v): a = v * TAU; t = u * .80; h = prof(min(1, u * .985 + .008)); return (W_ * h * math.sin(a), -L_ / 2 + L_ * t, H_ * h * math.cos(a) * (1 if math.cos(a) > 0 else .86))
    g.grid(f, m, k, lambda u, v: mix(mix(c1, c2, float(smooth(-.2, .6, math.cos(v * TAU)))), c3, 1. if .30 < u < .40 or .60 < u < .68 else 0) , sway=lambda u, v: u * .8, var=0, blotch=.02)
    y = -L_ / 2 + L_ * .78; T = [(0, y, .02 * H_), (0, y + L_ * tail, H_ * .72), (0, y + L_ * tail * .62, 0), (0, y + L_ * tail, -H_ * .72), (0, y, -.02 * H_)]; F = [(0, 1, 2), (0, 2, 4), (4, 2, 3)]; g.add(T, F + [q[::-1] for q in F], c3, sway=[.8, 1.05, .95, 1.05, .8], var=0)
    D = [(0, -L_ * .16, H_ * .88), (0, L_ * .02, H_ * (1.0 + fin)), (0, L_ * .20, H_ * .60)]; g.add(D, [(0, 1, 2), (2, 1, 0)], c3, sway=[.34, .52, .70], var=0)
    for s in (-1, 1): g.add([(s * W_ * .92, -L_ * .10, -.1 * H_), (s * W_ * 1.9, L_ * .06, -.45 * H_), (s * W_ * .85, L_ * .05, -.35 * H_)], [(0, 1, 2), (2, 1, 0)], c2, sway=[.4, .5, .5], var=0); g.blob((s * W_ * .62, -L_ * .345, H_ * .16), (H_ * .07, H_ * .10, H_ * .10), C('#1d2036'), 1, 0, sway=.12)
    return g
def jelly():
    """uv.x: how far down it is. The game does the breathing"""
    g = Geo('jelly'); A, B_ = C('#f3b6c4'), C('#ffe3d6')
    def bell(u, v):                                                            # over the top, round the hem, and up inside
        a = u * TAU; t = v / .62 * math.pi / 2 if v < .62 else (1 - v) / .38 * math.pi / 2; r, z = (.345 * math.sin(t) ** .86, .34 * math.cos(t)) if v < .62 else (.315 * math.sin(t) ** .86, .02 + .18 * math.cos(t)); e = float(smooth(.27, .345, r)) * math.cos(a * 9)
        return (r * (1 + .030 * e) * math.cos(a), r * (1 + .030 * e) * math.sin(a), z - .016 * e)
    g.grid(bell, 54, 18, lambda u, v: mix(B_, A, float(smooth(.20, .55, v)) * (.55 + .45 * math.cos(u * TAU * 9)) if v < .62 else .8), sway=lambda u, v: 0, var=0)
    for i in range(9):
        a = i / 9 * TAU; r = .24; n = 9; w = .020; c, s = math.cos(a), math.sin(a); V = []; S = []
        for j in range(n + 1): t = j / n; q = r * (1 - .25 * t) + .03 * math.sin(j * 1.3 + i); V += [(c * q - s * w * (1 - t * .7), s * q + c * w * (1 - t * .7), .02 - .95 * t), (c * q + s * w * (1 - t * .7), s * q - c * w * (1 - t * .7), .02 - .95 * t)]; S += [t] * 2
        F = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)]; g.add(V, F + [q[::-1] for q in F], mix(A, B_, .3), sway=S, glow=.35, var=0)
    return g
def turtle():
    """older than the harbour. Flippers are their own pieces, hung from the shoulder"""
    out = []; SK, SH, SH2 = C('#7f9a6e'), C('#8a6a44'), C('#c79a5c'); g = Geo('turtle'); out.append(g)
    def top(u, v): a = u * TAU; r = v ** .9; return (.62 * r * math.cos(a), .80 * r * math.sin(a), .34 * (1 - r ** 2.4))
    g.grid(top, 30, 9, lambda u, v: mix(SH2, SH, float(smooth(.35, .75, abs(math.cos(u * TAU * 3)) * .5 + .5 * abs(math.sin(v * 9))))), var=.02); g.grid(lambda u, v: (lambda p: (p[0], p[1], -p[2] * .32))(top(1 - u, v)), 30, 5, C('#efe0b8'))
    g.tube([(0, -.70, .06), (0, -.92, .10), (0, -1.02, .12)], [.13, .12, .125], SK, 9); g.blob((0, -1.10, .14), (.150, .20, .135), SK, 2, .03); [g.blob((s * .118, -1.16, .18), (.03, .035, .035), C('#1d2036'), 1, 0) for s in (-1, 1)]; g.add([(-.04, .78, .03), (.04, .78, .03), (0, .98, .0)], [(0, 1, 2), (2, 1, 0)], SK)
    for n, sx, L_, w in (('flipF', 1, .95, .20), ('flipB', 1, .46, .14)):
        o = Geo(n); out.append(o); f = lambda u, v, k=1: (L_ * u, (v - .5) * 2 * w * math.sin(math.pi * min(1, u * .86 + .16)) ** .7 + .30 * L_ * u * u, .030 * (1 - (2 * v - 1) ** 2) * (1 - .6 * u) * k); o.grid(f, 9, 5, lambda u, v: mix(SK, C('#5f7a56'), .5 + .5 * math.sin(u * 17 + v * 9))); o.grid(lambda u, v: f(u, 1 - v, -1), 9, 5, mix(SK, WHITE, .25))
    return out

if __name__ == '__main__':
    reset(); seed(5); L_ = [rug(), shell(), pearl(), bottle(), globe(), cup(), mussel(), spool(), bundle(), hook(), fish('sardine', .30, .062, .034, C('#dfe9ee'), C('#5f8fae'), C('#38607f')), fish('zebra', .26, .115, .040, C('#ffe9a8'), C('#f6b53c'), C('#2f4a76'), .26, .7), fish('coral', .36, .115, .055, C('#ffd9c4'), C('#ee7a58'), C('#fff2dc'), .28, .5), jelly(), *turtle()]; obs = [to_object(g) for g in L_]; export('wares', obs, {})
    if '-look' in sys.argv:
        W_ = dict(rug=(0, 0, .3, 1), shell=(1.3, 0, .1, 1.6), pearl=(1.9, 0, .2, 2), bottle=(2.5, 0, 0, 2.2), globe=(3.4, 0, .4, 1.4), cup=(4.1, 0, .1, 3), mussel=(4.7, 0, .1, 2.6), spool=(5.5, 0, 0, 1), bundle=(-1.4, .4, 0, 1), hook=(6.1, 0, .3, 2), sardine=(-1.6, -1.6, .4, 2.4), zebra=(-.6, -1.9, .4, 2.4), coral=(.6, -1.9, .4, 2.4), jelly=(1.9, -1.4, 1.0, 1), turtle=(4.0, -1.8, .6, .9), flipF=(5.0, -2.2, .5, .9), flipB=(5.2, -1.2, .5, .9))
        for o in obs: x, y, z, k = W_[o.name]; o.location = (x, y, z); o.scale = (k, k, k); o.rotation_euler = (0, 0, .9 if o.name in ('sardine', 'zebra', 'coral') else 0)
        look(shots() + 'wares.jpg', (2.0, -8.6, 4.6), (2.0, -.6, .3), 36, (1500, 760), sun=(48, 0, -40))
