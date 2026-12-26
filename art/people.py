"""Everybody. One skeleton for all the people, one for the four-legged. Flat cel colours; faces are
left blank here because the game draws them live, so they can blink, talk and be appalled.

People face south (-y). Bones are plain; the game bends them by hand-written acting.
"""
from kit import *
from types import SimpleNamespace
from mathutils import Euler
V3 = lambda *a: np.array(a, float)
def mixw(a, b, t): o = {k: v * (1 - t) for k, v in a.items()}; [o.__setitem__(k, o.get(k, 0) + v * t) for k, v in b.items()]; return o

class Skin(Geo):
    """Geometry that also knows which bones carry it."""
    def __init__(s, name): super().__init__(name); s.W = []; s.UV = []; s.cur = {'hips': 1.}
    def add(s, v, f, col, w=None, uv=None, **k):
        k.pop('sway', None); k.pop('glow', None); k['var'] = 0; k['blotch'] = 0; super().add(v, f, col, **k); n = len(v)
        s.W += (list(w) if isinstance(w, (list, tuple)) else [w or s.cur] * n); s.UV += (uv.tolist() if uv is not None else [[0., 0.]] * n)
    @contextmanager
    def on(s, **w):
        o = s.cur; s.cur = w; yield s; s.cur = o
    def loft(s, rings, col, seg=14, cap=(True, True), a0=0., a1=TAU):
        """rings: (centre, u, v, weights[, colour]) with u x v along the way we travel."""
        full = abs(a1 - a0 - TAU) < 1e-6; ns = seg if full else seg + 1; A = a0 + (a1 - a0) * np.arange(ns) / seg; vs, ws, cs = [], [], []
        for r in rings:
            c, u, v, w = r[:4]; k = r[4] if len(r) > 4 else col
            for a in A: vs.append(np.asarray(c) + np.asarray(u) * math.cos(a) + np.asarray(v) * math.sin(a)); ws.append(w); cs.append(k)
        m = len(rings); f = [(i * ns + j, i * ns + (j + 1) % ns, (i + 1) * ns + (j + 1) % ns, (i + 1) * ns + j) for i in range(m - 1) for j in range(seg)]
        if full and cap[0]: f.append(tuple(range(ns))[::-1])
        if full and cap[1]: f.append(tuple(range((m - 1) * ns, m * ns)))
        s.add(vs, f, np.array(cs), w=ws)
    def limb(s, a, b, rads, col, wa, wb=None, seg=10, bend=None, flat=1., ts=None, cap=(True, True)):
        """A tapering limb from a to b. Weights slide from wa to wb around `bend`."""
        a, b = np.asarray(a, float), np.asarray(b, float); d = (b - a) / np.linalg.norm(b - a); up = V3(0, -1, 0) if abs(d[1]) < .9 else V3(0, 0, 1); u = np.cross(up, d); u /= np.linalg.norm(u); v = np.cross(d, u); R_ = []; n = len(rads)
        for i, r in enumerate(rads): t = i / (n - 1) if ts is None else ts[i]; w = wa if wb is None else mixw(wa, wb, float(smooth((bend or .5) - .14, (bend or .5) + .14, t))); R_.append((a + (b - a) * t, u * r, v * r * flat, w))
        s.loft(R_, col, seg, cap)
    def lock(s, path, wid, col, thick=.45, seg=6, ws=None):
        """A lock of hair or a rag: a flattened, tapering, curved strip with body."""
        P = np.array(path, float); q = np.linspace(0, 1, 8); C_ = np.array([[np.interp(t * (len(P) - 1), range(len(P)), P[:, k]) for k in range(3)] for t in q]); C_[1:-1] = (C_[:-2] + 2 * C_[1:-1] + C_[2:]) / 4; T = np.gradient(C_, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); W_ = np.interp(q, np.linspace(0, 1, len(wid)), wid); R_ = []; ref = C_.mean(0) * [1, 1, 0]
        for i, t in enumerate(q):
            out = C_[i] - [0, 0, C_[i][2]]; out = out / (np.linalg.norm(out) + 1e-6); u = np.cross(T[i], out); u /= np.linalg.norm(u) + 1e-6; v = np.cross(T[i], u); R_.append((C_[i], u * W_[i], v * W_[i] * thick, s.cur if ws is None else ws[min(len(ws) - 1, int(t * len(ws)))]))
        s.loft(R_, col, seg)

H = V3(1, 0, 0), V3(0, 1, 0)
OWN = {}
def own(f): OWN[f.__name__] = f; return f
@own
def flour(o):                                                                                 # Halima: two handprints where she wipes them, and a rolling pin
    W_ = C('#f6f0e2')
    for s, z in ((1, .36), (-1, .41)): x = s * .50 * o.fall(o.zs(z), o.pad_, o.fl_)[0]; k = .82 * o.h; o.spot(x, o.zs(z), .027 * k, W_, .001, sq=.18); [o.strip(lambda t, i=i: x + (i - 1.5) * (.0145 + .006 * t) * k, o.zs(z) + .010 * k, o.zs(z) + (.060, .072, .070, .055)[i] * k, .0122 * k, W_, 4, .005) for i in range(4)]; o.strip(lambda t: x - s * (.018 + .024 * t) * k, o.zs(z) - .006 * k, o.zs(z) + .024 * k, .0122 * k, W_, 3, .005)
@own
def pocket(o):                                                                                # an apron with a pocket, and something sticking out of it
    k = o.p['pocket']; z1 = o.leg * o.p.get('pz', 1.0); pw, ph = .062 * o.h, .085 * o.h; col = mix(C(o.p['apron']), C('#8a6a5a'), .22); V, W = [], []
    for sz in (-1, 0, 1):
        for x in np.linspace(-1, 1, 5): c, w = o.cloth(x * pw * (1 - .06 * (sz < 0)), z1 + sz * ph * .5, .020 + .012 * o.belly); V.append(c); W.append(w)
    o.g.add(V, [(i * 5 + j, i * 5 + j + 1, i * 5 + j + 6, i * 5 + j + 5) for i in range(2) for j in range(4)], col, w=W); o.g.cur = W[12]; o.g.tube([V[10 + j] + V3(0, -.003, 0) for j in range(5)], .0055 * o.h, C(o.p['trim']), 5)
    yy = V[12][1]; P = lambda x, z: (x * o.h, yy + .004, z1 + ph * .5 + z * o.h)
    if k == 'pin': o.g.tube([P(-.030, -.02), P(-.018, .035)], .010 * o.h, C('#c99a62'), 7); o.g.tube([P(-.018, .035), P(-.012, .060)], .0055 * o.h, C('#8a5638'), 6)
    if k == 'flowers': [(o.g.tube([P(x, -.02), P(x * 1.4, z)], .0035 * o.h, C('#4a8a52'), 4), o.g.blob(P(x * 1.45, z + .006), .013 * o.h, C(c), 1, 0)) for x, z, c in ((-.024, .030, '#e2607a'), (.0, .046, '#f0d060'), (.024, .026, '#f3efe0'))]
    if k == 'pegs': [o.g.box(P(x, .016), (.012 * o.h, .010 * o.h, .048 * o.h), C('#d9b071'), 0) for x in (-.034, -.012, .012, .034)]
@own
def pegs(o):                                                                                  # clothes pegs clipped to the edge of a scarf: one sister on the left, the other on the right
    s = o.p['pegs']; w, d, y = o.sect(o.zs(.80)); g = o.g; g.cur = {'chest': 1.}
    for a in (.55, .95): x, yy = s * w * 1.24 * math.sin(a), y - d * 1.50 * math.cos(a); g.box((x, yy - .006, o.zs(o.p.get('capez', .70)) + .004 * o.h), (.013 * o.h, .013 * o.h, .050 * o.h), C('#e0b878'), 0)
@own
def orange(o):                                                                                # Salim: one orange kept back, tucked in the sash. It may be the surprise
    c, w = o.cloth(.052 * o.h, o.zs(.215), .012); o.g.cur = w; o.g.blob(c, .031 * o.h, C('#e2661f'), 2, 0); o.g.blob(c + V3(0, 0, .029) * o.h, .005 * o.h, C('#6a4a2e'), 1, 0); o.g.lock([c + V3(0, -.002, .028) * o.h, c + V3(.016, -.010, .042) * o.h, c + V3(.036, -.008, .036) * o.h], [.004 * o.h, .011 * o.h, .002 * o.h], C('#4a8a52'), .3)
@own
def lamplet(o):                                                                               # Layla: a lamp too small to sell
    c, w = o.cloth(-.055 * o.h, o.zs(.03), .022); g = o.g; g.cur = w; h = o.h; g.tube([o.cloth(-.055 * h, o.zs(.17), .014)[0], c + V3(0, 0, .026) * h], .0035 * h, C('#8a6a2e'), 4)
    r = [(.004, .030), (.013, .022), (.010, .016), (.021, .004), (.021, -.018), (.013, -.028), (.004, -.032)]; g.loft([(c + V3(0, 0, z) * h, V3(q * h, 0, 0), V3(0, q * h, 0), w, C('#ffe09a') if -.02 < z < .006 else SAFF) for q, z in r[::-1]], SAFF, 8)
@own
def bottle(o):                                                                                # Rima: a small bottle of something mild, on a cord
    h, g = o.h, o.g; b, w = o.cloth(0, o.zs(.50), .020); g.cur = w; [g.tube([V3(s * .030 * h, b[1] + .004, o.zs(.70)), b + V3(s * .004, 0, .040) * h], .003 * h, C('#8a5a3c'), 4) for s in (-1, 1)]
    g.loft([(b + V3(0, 0, z) * h, V3(q * h, 0, 0), V3(0, q * h * .8, 0), w, C(c)) for q, z, c in ((.006, -.034, '#3f7fb8'), (.020, -.026, '#3f7fb8'), (.023, -.008, '#4f9ccf'), (.014, .010, '#8fd0e6'), (.007, .018, '#8fd0e6'), (.007, .030, '#8fd0e6'), (.010, .031, '#b9713c'), (.009, .042, '#b9713c'))], C('#4f9ccf'), 9)
@own
def rug(o):                                                                                   # Nuri: a strip of his best runner, worn where a customer can see it
    h, a, b = o.h, C('#c2483c'), C('#eab03a'); z0, z1 = o.zs(.26), o.zs(.885); o.strip(0, z0, z1, .078 * h, C('#f0e2c0'), 9, .010); o.strip(0, z0, z1, .062 * h, a, 9, .014)
    for i in range(6): c, w = o.cloth(0, z0 + (z1 - z0) * (i + .5) / 6, .018); r = .021 * h; col = b if i % 2 else C('#2f3f6a'); o.g.add([c + V3(-r, .002, 0), c + V3(0, 0, -r * 1.1), c + V3(r, .002, 0), c + V3(0, 0, r * 1.1)], [(0, 1, 2, 3)], col, w=[w] * 4); o.g.add([c + V3(-r * .4, -.003, 0), c + V3(0, -.004, -r * .45), c + V3(r * .4, -.003, 0), c + V3(0, -.004, r * .45)], [(0, 1, 2, 3)], C('#f0e2c0'), w=[w] * 4)
@own
def stars(o):                                                                                 # Dr Badr: the sky, embroidered round the hem, with one star in the wrong place
    h = o.h
    def star(x, z, r, back):
        c, w = o.cloth(x, z, .007, back); s = 1 if back else -1; P = [c] + [c + V3(math.sin(q) * (r if i % 2 == 0 else r * .42), s * .001, math.cos(q) * (r if i % 2 == 0 else r * .42)) for i, q in enumerate(np.linspace(0, TAU, 11)[:-1])]; f = [(0, 1 + i, 1 + (i + 1) % 10) for i in range(10)]; o.g.add(P, f if back else [q[::-1] for q in f], C('#f0c850'), w=[w] * 11)
    W = o.sect(o.leg)[0]
    for back in (False, True):
        for i in range(7): x = (i - 3) * .42 * W; star(x, (.135 + .035 * ((i * 2 + back) % 3)) * h, (.017 if i % 2 else .012) * h, back)
        for x, z, r in ((-.55, .42, .012), (.30, .34, .010), (.62, .50, .013), (-.10, .27, .015)): star(x * W, o.leg * z * 1.5, r * h, back)
    star(.62 * o.sect(o.zs(.72))[0], o.zs(.72), .016 * h, False)
@own
def watch(o):                                                                                 # Zaman: a chain, and a watch that is right somewhere
    h, g = o.h, o.g; a = C('#d9a83c'); P = [(-.050, .66), (-.030, .52), (.004, .47), (.036, .50), (.052, .60)]; o.cord([(x * h, o.zs(z)) for x, z in P], .0036 * h, a, .012); c, w = o.cloth(-.052 * h, o.zs(.63), .016); g.cur = w
    n = V3(0, -1, 0); g.loft([(c - n * .004 * h, V3(.026 * h, 0, 0), V3(0, 0, .026 * h), w), (c + n * .005 * h, V3(.028 * h, 0, 0), V3(0, 0, .028 * h), w), (c + n * .009 * h, V3(.022 * h, 0, 0), V3(0, 0, .022 * h), w)], a, 14); g.loft([(c + n * .0092 * h, V3(.021 * h, 0, 0), V3(0, 0, .021 * h), w), (c + n * .0104 * h, V3(.020 * h, 0, 0), V3(0, 0, .020 * h), w)], C('#f6eedd'), 14); [g.tube([c + n * .012 * h, c + n * .012 * h + V3(x, 0, z) * h], .0022 * h, C('#2a1c26'), 4) for x, z in ((.013, .004), (-.004, .009))]
@own
def towel(o): over(o, 1, .58, .66, .048, C('#f6eedd'), C('#c2483c'))                          # Yunus: a tea towel over the shoulder, always the left
def over(o, s, za, zb, hw, col, band):
    """A cloth thrown over one shoulder: za is how far down it hangs in front, zb behind."""
    h = o.h; w, d, y = o.sect(o.zs(.80)); x = s * .60 * w; hw *= h; pd = o.pad_ + .16; f = lambda z, sg: o.sect(o.zs(z))[2] + sg * o.sect(o.zs(z))[1] * pd * .86; path = [V3(x, f(za, -1), o.zs(za)), V3(x, f(.72, -1), o.zs(.72)), V3(x, f(.86, -1) * 1.02, o.zs(.87)), V3(x, y - d * .55, o.zs(1.02)), V3(x, y + .1 * d, o.zs(1.07)), V3(x, y + d * .75, o.zs(1.02)), V3(x, f(.84, 1), o.zs(.86)), V3(x, f(zb, 1), o.zs(zb))]
    q = np.linspace(0, 7, 21); P = [np.array([np.interp(t, range(8), [v[k] for v in path]) for k in range(3)]) for t in q]; P = [P[0]] + [(P[i - 1] + 2 * P[i] + P[i + 1]) / 4 for i in range(1, 20)] + [P[20]]
    W = mixw({'chest': 1.}, {'arm' + ('L' if s > 0 else 'R'): 1.}, .15); T = np.gradient(np.array(P), axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); R_ = []
    for i, c in enumerate(P):
        n = np.cross(T[i], V3(1, 0, 0)); r = lambda c, col, n=n: (c, V3(hw, 0, 0), n * .0055 * h, W, col)
        if i in (1, 18): R_ += [r(c, col), r(c + T[i] * .0005, band)]
        elif i in (2, 19): R_ += [r(c, band), r(c + T[i] * .0005, col)]
        else: R_.append(r(c, col))
    o.g.loft(R_, col, 10)
@own
def kerchief(o):                                                                              # Faraj: for the sneezes
    h, g = o.h, o.g; c = C('#c2483c'); g.cur = {'chest': .8, 'neck': .2}; g.tube([(.052 * h * math.cos(q), -.004 * h + .047 * h * math.sin(q), o.zn - .022 * h + .006 * h * math.sin(q)) for q in np.linspace(0, TAU, 19)], .017 * h, c, 7, cap=False); w, d, y = o.sect(o.zs(.78)); f = y - d * 1.16; g.add([(-.058 * h, y - d * .62, o.zs(.955)), (0, f - .010, o.zs(.94)), (.058 * h, y - d * .62, o.zs(.955)), (-.022 * h, f - .012, o.zs(.80)), (.022 * h, f - .012, o.zs(.80)), (0, f - .010, o.zs(.665))], [(0, 3, 1), (1, 3, 4), (1, 4, 2), (3, 5, 4)], c, w=[{'chest': 1.}] * 6); [g.blob((x * h, f - .013, o.zs(z)), .005 * h, C('#f6eedd'), 1, 0) for x, z in ((-.020, .875), (.018, .885), (0, .80), (-.008, .72))]
@own
def feather(o):                                                                               # a feather in the hat (Hadi’s is a gift), or behind an ear (Karim is the parrot)
    c = o.p['feather']; g = o.g; hd, hc = o.hd, o.hc; g.cur = {'head': 1.}
    q = [V3(1.02, .30, .52), V3(1.16, .52, 1.02), V3(1.02, .86, 1.52)] if o.st == 'hat' else [V3(-.92, .02, .34), V3(-1.02, .22, .86), V3(-.90, .52, 1.32)]
    g.lock([hc + v * hd for v in q], [.05 * hd, .19 * hd, .02 * hd], C(c), .22, 8); g.lock([hc + (v + V3(.02 if o.st == 'hat' else -.02, .10, -.06)) * hd for v in q[:2]], [.04 * hd, .11 * hd, .02 * hd], C('#e6b04a'), .22, 6)
@own
def float_(o):                                                                                # Idris: hooks and a float in the hatband, in case
    g, hd, hc = o.g, o.hd, o.hc; g.cur = {'head': 1.}; c = hc + V3(.62, -.98, .66) * hd; g.blob(c, (.115 * hd, .115 * hd, .16 * hd), C('#c2483c'), 2, 0); g.blob(c + V3(0, 0, -.085) * hd, (.10 * hd, .10 * hd, .09 * hd), C('#f6eedd'), 2, 0); g.tube([c + V3(0, 0, .12) * hd, c + V3(0, 0, .28) * hd], .022 * hd, WOOD, 5)
    for x in (-.05, -.36): b = hc + V3(x, -1.13, .66) * hd; g.tube([b + V3(0, 0, .10) * hd, b, b + V3(.03, -.03, -.07) * hd, b + V3(.09, -.03, -.06) * hd, b + V3(.10, -.03, .0) * hd], .018 * hd, C('#8f97a6'), 5)
@own
def rope(o):                                                                                  # the porter: a coil worn like a bandolier
    h, g = o.h, o.g; w, d, y = o.sect(o.zs(.72)); g.cur = {'chest': .72, 'spine': .28}
    for k in range(3): P = []; [P.append((w * 1.13 * math.cos(q) * 1.02, y + d * (1.34 + .05 * k) * math.sin(q), o.zs(.62) + (o.zs(1.0) - o.zs(.62)) * .92 * math.cos(q) + .020 * h * (k - 1) + (.010 * h if math.cos(q) > .5 else 0))) for q in np.linspace(0, TAU, 25)]; g.tube(P, .0115 * h, mix(C('#d9b98a'), C('#a9855a'), .3 * k), 6, cap=False)
@own
def key(o):                                                                                   # Daoud: the key to a gate that has no keyhole
    h, g = o.h, o.g; w, d, y = o.sect(o.zs(.17)); a = 1.02; x, yy = -w * 1.34 * math.sin(a), y - d * 1.34 * math.cos(a); c = V3(x, yy - .012, o.zs(.05)); g.cur = {'hips': .8, 'thighR': .2}; i_ = C('#4a4858'); g.tube([V3(x, yy + .01, o.zs(.17)), c + V3(0, 0, .030) * h], .004 * h, C('#8a5a3c'), 5); g.tube([c + V3(.022 * math.sin(q), 0, .012 + .022 * math.cos(q)) * h for q in np.linspace(0, TAU, 13)], .0068 * h, i_, 6, cap=False); g.tube([c + V3(0, 0, -.010) * h, c + V3(0, 0, -.115) * h], .0075 * h, i_, 6); [g.box(c + V3(.016, 0, z) * h, (.030 * h, .011 * h, .013 * h), i_, 0) for z in (-.088, -.108)]
def card(g, c, u, v, n, pip):                                                                 # a playing card: corner to corner it is u by v
    c, u, v, n = map(lambda q: np.array(q, float), (c, u, v, n)); I = C('#f6eedd'); [g.add([c - u - v + n * k, c + u - v + n * k, c + u + v + n * k, c - u + v + n * k], [(0, 1, 2, 3) if k > 0 else (3, 2, 1, 0)], I) for k in (.002, -.002)]
    for k in (.004, -.004): g.add([c - u * .5 + n * k, c - v * .5 + n * k, c + u * .5 + n * k, c + v * .5 + n * k], [(0, 1, 2, 3) if k > 0 else (3, 2, 1, 0)], C(pip))
@own
def upturban(o): g, hd, hc = o.g, o.hd, o.hc; g.cur = {'head': 1.}; card(g, hc + V3(-.30, 1.06, 1.02) * hd, V3(.20, .02, .03) * hd, V3(-.05, .05, .34) * hd, V3(.0, 1, -.1), '#c2483c'); card(g, hc + V3(-.02, 1.07, 1.05) * hd, V3(.20, -.02, -.02) * hd, V3(.05, .05, .32) * hd, V3(.0, 1, -.1), '#2a2c3a')      # Zaki: only if you walk round behind him
@own
def upback(o):                                                                                # Zayd: likewise
    c, w = o.cloth(.02 * o.h, o.zs(.27), .010, True); o.g.cur = w; h = o.h; card(o.g, c, V3(.026, 0, .006) * h, V3(-.008, 0, .042) * h, V3(0, 1, 0), '#c2483c'); card(o.g, c + V3(.030, .004, -.006) * h, V3(.026, 0, -.007) * h, V3(.010, 0, .042) * h, V3(0, 1, 0), '#2a2c3a')
@own
def posy(o): g, hd, hc = o.g, o.hd, o.hc; g.cur = {'head': 1.}; c = hc + V3(-.80, -.72, .62) * hd; [g.blob(c + V3(.13 * math.cos(q), -.02, .13 * math.sin(q)) * hd, (.095 * hd, .05 * hd, .095 * hd), C('#e2607a'), 1, 0) for q in np.linspace(0, TAU, 6)[:-1]]; g.blob(c + V3(0, -.05, 0) * hd, .07 * hd, C('#f0d060'), 1, 0); g.lock([c, c + V3(-.18, .05, -.16) * hd, c + V3(-.26, .14, -.34) * hd], [.04 * hd, .10 * hd, .01 * hd], C('#4a8a52'), .3)      # Noor
@own
def bib(o): over(o, -1, .60, .56, .044, C('#f6f0e6'), C('#9fc4dc'))                           # Tariq: every father’s other shoulder
@own
def paperhat(o):                                                                              # Zuzu: captain, by order of Zuzu
    g, hd, hc = o.g, o.hd, o.hc; g.cur = {'head': 1.}; W_ = C('#f3ead6'); z, L_, D_ = .80, .84, .40; P = lambda x, y, q: hc + V3(x, y - .06, z + q) * hd
    for s in (-1, 1): g.add([P(-L_, 0, .02), P(L_, 0, .02), P(.62, s * D_, .30), P(0, s * .20, .98), P(-.62, s * D_, .30), P(0, s * D_ * 1.1, .0)], [q if s < 0 else q[::-1] for q in ((0, 5, 4), (5, 1, 2), (5, 2, 4), (4, 2, 3))], W_)
    g.add([P(-.62, .40, .30), P(.62, .40, .30), P(0, .20, .98), P(-.62, -.40, .30), P(.62, -.40, .30), P(0, -.20, .98)], [(3, 5, 2, 0), (1, 2, 5, 4)], mix(W_, C('#8a7a9a'), .2)); c = P(0, -.335, .52); g.add([c + V3(math.sin(q), -.02, math.cos(q)) * .13 * hd for q in np.linspace(0, TAU, 9)[:-1]], [tuple(range(8))[::-1]], C('#c2483c'))
@own
def patches(o):                                                                               # Mimi: both knees, both elbows
    for s, k in ((1, 'L'), (-1, 'R')): kn = o.J['l' + k][1]; o.g.cur = {'shin' + k: .5, 'thigh' + k: .5}; o.g.blob(kn + V3(0, -.058 * o.h, -.006 * o.h), (.026 * o.h, .012 * o.h, .030 * o.h), C('#e6b04a') if s > 0 else C('#7fae6a'), 1, 0)

def person(name, p):
    g = Skin(name); h = p['h']; hd = p.get('head', .15); leg = p.get('leg', .46) * h; sw = p.get('sw', .115) * h; hw = p.get('hw', .085) * h; zn = h - 2 * hd * .97; belly = p.get('belly', 0); skin = C(p['skin']); hair = C(p.get('hair') or '#2b2636'); top, bot, trim = C(p['top']), C(p['bot']), C(p['trim']); child = p.get('child', False); fat = p.get('fat', 1.)
    zs = lambda t: leg + (zn - leg) * t; B = {}                                              # joints
    lean = p.get('lean', 0.) * h
    B['hips'] = (None, V3(0, 0, leg)); B['spine'] = ('hips', V3(0, -lean * .25, zs(.28))); B['chest'] = ('spine', V3(0, -lean * .6, zs(.60))); B['neck'] = ('chest', V3(0, -lean, zs(.97))); B['head'] = ('neck', V3(0, -lean * 1.1, zn + hd * .12)); hc = V3(0, -lean * 1.1 - .01, zn + hd * .97)
    ang = math.radians(42); ua, fa, ha = .158 * h * p.get('arm', 1), .142 * h * p.get('arm', 1), .075 * h; J = {}
    for s, k in ((1, 'L'), (-1, 'R')):
        d = V3(s * math.sin(ang), 0, -math.cos(ang)); a = V3(s * sw, -lean * .85, zs(.86)); J[k] = (a, a + d * ua, a + d * (ua + fa), a + d * (ua + fa + ha), d); B['arm' + k] = ('chest', a); B['fore' + k] = ('arm' + k, J[k][1]); B['hand' + k] = ('fore' + k, J[k][2])
        t = V3(s * hw * .62, 0, leg - .015 * h); kn = V3(s * hw * .66, -.004 * h, leg * .53); an = V3(s * hw * .68, .008 * h, .052 * h); J['l' + k] = (t, kn, an); B['thigh' + k] = ('hips', t); B['shin' + k] = ('thigh' + k, kn); B['foot' + k] = ('shin' + k, an)
    hips, spine, chest = {'hips': 1.}, {'spine': 1.}, {'chest': 1.}
    # ---- feet and legs
    for s, k in ((1, 'L'), (-1, 'R')):
        t, kn, an = J['l' + k]; foot = {'foot' + k: 1.}; fw = .032 * h * (1.15 if child else 1); fl = .105 * h; sc = C(p.get('shoe', '#7a4a35')); c0 = V3(an[0], an[1], 0)
        g.loft([(c0 + [0, .026 * h, .026 * h], V3(fw * .5, 0, 0), V3(0, .008 * h, .016 * h), foot), (c0 + [0, .012 * h, .026 * h], V3(fw * .92, 0, 0), V3(0, 0, .026 * h), foot), (c0 + [0, -.03 * h, .023 * h], V3(fw, 0, 0), V3(0, 0, .024 * h), foot), (c0 + [0, -.065 * h, .019 * h], V3(fw * 1.06, 0, 0), V3(0, 0, .02 * h), foot), (c0 + [0, -fl * .93, .017 * h], V3(fw * .72, 0, 0), V3(0, 0, .014 * h), foot), (c0 + [0, -fl, .017 * h], V3(fw * .3, 0, 0), V3(0, 0, .007 * h), foot)], sc, 10)
        g.limb(an + [0, 0, -.012 * h], an + [0, 0, .075 * h], [.027 * h, .024 * h, .026 * h], skin if not p.get('boots') else sc, foot, {'shin' + k: 1.}, 9)
        wt, ws_ = {'thigh' + k: 1.}, {'shin' + k: 1.}; pw = p.get('pants', 1.) * min(1.12, max(.62, hw / (.088 * h))) * {'robe': .74, 'coat': .86, 'tunic': .84}.get(p['fit'], 1.)
        zz = [leg + .012 * h, leg * .86, leg * .70, leg * .53, leg * .38, leg * .25, .088 * h, .070 * h]; rr = [.066, .074, .070, .062, .062, .064, .046, .034]; R_ = []
        tl = p.get('hemz', .30) * h if p['fit'] == 'tunic' else 0. if p['fit'] == 'robe' else 9.; ff = .32 if p['fit'] == 'tunic' else p.get('flare', .55)
        if 0 < tl < 9: zz, rr = zip(*sorted(list(zip(zz, rr)) + [(tl - .012 * h, float(np.interp(tl - .012 * h, zz[::-1], rr[::-1])))], reverse=True))
        if p['fit'] == 'robe': zz, rr = zip(*[(z, r) for z, r in zip(zz, rr) if z < leg * .5])                      # nobody sees a knee under a robe, so there isn’t one
        def slim(z, r): lim = hw * .93 * (1 + ff * max(0, (leg * 1.05 - z) / leg) ** .8); return r if z < tl - .02 * h else min(r, max(.028 * h, lim - .66 * hw) / (h * pw), lim * .80 / (h * pw))
        rr = [slim(z, r) if p['fit'] != 'vest' else r if z < leg * .8 else min(r, (hw * 1.16 - .64 * hw) / (h * pw)) for z, r in zip(zz, rr)]
        for z, r in zip(zz[::-1], rr[::-1]): f = (z - an[2]) / (t[2] - an[2]); c = np.array([np.interp(z, [an[2], kn[2], t[2]], [an[0], kn[0], t[0]]), np.interp(z, [an[2], kn[2], t[2]], [an[1], kn[1], 0]), z]); wv = mixw(ws_, wt, float(smooth(kn[2] - .06 * h, kn[2] + .06 * h, z))); wv = mixw(wv, hips, .6 * float(smooth(leg * .84, leg, z))); R_.append((c, V3(r * h * pw, 0, 0), V3(0, r * h * pw, 0), wv))
        g.loft(R_, bot, 12)
    # ---- the trunk
    def sect(z):                                                                              # half width, half depth, centre-y of the bare body at height z
        t = (z - leg) / (zn - leg); w = np.interp(t, [-.12, 0, .22, .5, .78, .88, .94, .98, 1.0], [hw * 1.02, hw * 1.1, hw * (1.0 + belly * .5), sw * .92 * (1 + belly * .25), sw * 1.02, sw * .97, sw * .80, sw * .52, .040 * h]); d = np.interp(t, [-.12, 0, .22, .5, .78, .88, .94, .98, 1.0], [hw * .82, hw * .86, hw * (.84 + belly * .9), sw * .74 * (1 + belly * .7), sw * .64, sw * .56, sw * .46, sw * .38, .036 * h]); y = -lean * float(np.interp(t, [0, .28, .6, .97], [0, .25, .6, 1.])) - belly * hw * .32 * math.exp(-((t - .28) / .26) ** 2); return w * fat, d * fat, y
    def wz(z): t = (z - leg) / (zn - leg); w = mixw(hips, spine, float(smooth(.05, .32, t))); return mixw(w, chest, float(smooth(.4, .66, t)))
    Zs = [leg - .02 * h] + [zs(t) for t in (.08, .22, .36, .5, .64, .78, .87, .935, .975, 1.0)]
    shirt = C(p.get('shirt', p['top'])); tuck = zs(p.get('sashz', .17)) if p['fit'] == 'vest' else -1; rows = [(z, bot if z < tuck else shirt) for z in Zs]                 # a shirt goes into its trousers, and the sash hides the join
    if tuck > 0: rows += [(tuck - .002, bot), (tuck + .002, shirt)]; rows.sort(key=lambda q: q[0])
    g.loft([((0, sect(z)[2], z), V3(sect(z)[0] * .95, 0, 0), V3(0, sect(z)[1] * .95, 0), wz(z), c) for z, c in rows], shirt, 18)
    g.limb(V3(0, -lean * .97, zn - .035 * h), V3(0, -lean * 1.08, zn + hd * .45), [.036 * h, .031 * h, .031 * h], skin, {'neck': 1.}, {'head': 1.}, 10)
    def legw(x, z, lo):                                                                       # skirts follow the legs
        k = float(smooth(leg, lo if p['fit'] != 'robe' else leg * .42, z)); q = float(smooth(-hw * .7, hw * .7, x)); return mixw(hips, {'thighL': q, 'thighR': 1 - q}, k * .85)
    zb = zs(.30)
    def fall(z, k, flare):                                                                    # cloth hangs from the widest place above it; it doesn't tuck itself in under a stomach
        w, d, y = sect(max(z, leg - .02 * h)); f = 1 + flare * max(0, (leg * 1.05 - z) / leg) ** .8; w, d = w * k * f, max(d * k * f, d * k)
        if p['fit'] in ('robe', 'vest') and belly and z < zb:
            F, B, W = y - d, y + d, w; in_ = p.get('tuck', .10)
            for q in np.linspace(z, zb, 9): e = 1 - in_ * float(smooth(0, .22 * h, q - z)); w1, d1, y1 = sect(max(q, leg - .02 * h)); F = min(F, (y1 - d1 * k) * e); B = max(B, (y1 + d1 * k) * e); W = max(W, w1 * k * e)
            w, d, y = W, (B - F) / 2, (F + B) / 2
        return w, d, y
    def drape(lo, flare, col, gap=0., topz=.90, inner=None, pad=1.08, hem=None, seg=30, wav=.03, n=7):
        """Coat, robe or skirt: a double-walled cloth hung on the trunk, open at the front if gap > 0."""
        zz = [zs(t) for t in np.linspace(topz, .08, 6)] + [leg - (leg - lo) * t for t in np.linspace(.06, 1 if hem is None else 1 - .028 * h / (leg - lo), n)] + ([lo] if hem is not None else []); a0, a1 = -math.pi / 2 + gap, 1.5 * math.pi - gap; full = gap == 0; ns = seg if full else seg + 1; A = a0 + (a1 - a0) * np.arange(ns) / seg
        for wall, k, cc in ((1, pad, col), (0, pad - .11, col if inner is None else inner)):
            vs, ws, cs = [], [], []
            for i, z in enumerate(zz):
                ww, dd, y = fall(z, k, flare)
                for a in A: r = 1 + wav * math.sin(a * 7 + .8) * float(smooth(leg * 1.1, lo, z)); x_ = ww * math.cos(a) * r; vs.append((x_, y + dd * math.sin(a) * r, z)); ws.append(wz(z) if z > leg else legw(x_, z, lo)); cs.append(hem if hem is not None and i >= len(zz) - 2 and wall and z < lo + .03 * h else cc)
            m = len(zz); cut = m - 2 if hem is not None and wall else m - 1
            for r0, r1, kc in ((0, cut, cc), (cut, m - 1, hem)):
                if r1 <= r0: continue
                f = [(i * ns + j, (i + 1) * ns + j, (i + 1) * ns + (j + 1) % ns, i * ns + (j + 1) % ns) for i in range(r1 - r0) for j in range(seg)]; g.add(vs[r0 * ns:(r1 + 1) * ns], f if wall else [q[::-1] for q in f], kc, w=ws[r0 * ns:(r1 + 1) * ns])
        if not full:                                                                          # the front edges, turned over
            for a in (a0, a1):
                e = []
                for z in zz[::-1]: ww, dd, y = fall(z, pad - .05, flare); e.append((V3(ww * math.cos(a), y + dd * math.sin(a), z), V3(.012 * h, 0, 0), V3(0, .010 * h, 0), wz(z) if z > leg else legw(math.cos(a) * ww, z, lo)))
                g.loft(e, trim, 6)
    fit = p['fit']
    if fit == 'coat': drape(p.get('hemz', .22) * h, .72, top, gap=.50, inner=trim, pad=1.24)
    elif fit == 'robe': drape(.062 * h, p.get('flare', .55), top, pad=1.1, hem=trim)
    elif fit == 'tunic': drape(p.get('hemz', .30) * h, .32, top, pad=1.1, hem=trim)
    elif fit == 'vest': drape(leg * .97, .1, top, gap=.55, topz=.88, inner=trim, pad=1.1, n=3)
    if p.get('sash'):
        sc = C(p['sash']); z0 = zs(p.get('sashz', .17)); k = 1.04 if fit == 'coat' else 1.045; w, d, y = sect(z0) if fit == 'coat' else fall(z0, 1.1, 0); tk = .021 * h; g.loft([((0, y, z0 - tk), V3(w * k, 0, 0), V3(0, d * k, 0), wz(z0)), ((0, y, z0 - tk * .5), V3(w * k * 1.05, 0, 0), V3(0, d * k * 1.06, 0), wz(z0)), ((0, y, z0 + tk * .5), V3(w * k * 1.05, 0, 0), V3(0, d * k * 1.06, 0), wz(z0)), ((0, y, z0 + tk), V3(w * k, 0, 0), V3(0, d * k, 0), wz(z0))], sc, 18)
        fy = y - d * k * 1.08
        with g.on(hips=1.): g.blob((.026 * h, fy, z0), (.021 * h, .016 * h, .018 * h), sc, 1, 0); g.lock([(.026 * h, fy - .004, z0), (.036 * h, fy - .016, z0 - .06 * h), (.040 * h, fy - .008, z0 - .13 * h)], [.012 * h, .019 * h, .022 * h], sc, .35)
    # ---- arms and hands
    slv = C(p.get('sleeve', p['top'])); full = p.get('slv', 1.)
    for s, k in ((1, 'L'), (-1, 'R')):
        a, e, wr, tip, d = J[k]; wa, wf, wh = {'arm' + k: 1.}, {'fore' + k: 1.}, {'hand' + k: 1.}; sh = a - d * .022 * h + [-s * .026 * h, 0, .004 * h]; ln = ua + fa; end = wr if full == 1 else a + d * ln * full; ra = .037 * h * p.get('armw', 1.)
        st = min(ln - .05 * h, ln * full - .045 * h)                                                          # bare arm only where the sleeve ends: skin must not show through cloth
        if st > ua * .98: g.limb(a + d * st, wr + d * .012 * h, [ra * .66, ra * .66, ra * .62, ra * .56], skin, wf, None, 9)
        else: g.limb(a + d * .07 * h, wr + d * .012 * h, [ra * .78, ra * .8, ra * .72, ra * .74, ra * .66, ra * .56], skin, wa, wf, 9, bend=(ua - .07 * h) / (ln - .058 * h))
        fl = p.get('cuff', 1.25); ts = np.array([0, .09, .24, .45, .6, .8, 1.]); g.limb(sh, end, np.array([.42, .92, 1.08, 1.06, 1.08, 1.08 * (1 + (fl - 1) * .5), 1.02 * fl]) * ra * (1.10 if fit == 'coat' else .98), slv, mixw(wa, chest, .25), wf, 12, bend=min(.98, (ua + .03 * h) / (np.linalg.norm(end - sh))), ts=ts, cap=(True, True))
        if p.get('roll'): rc = C(p['roll']); g.limb(end - d * .036 * h, end + d * .018 * h, [ra * 1.16 * fl, ra * 1.42 * fl, ra * 1.56 * fl, ra * 1.57 * fl, ra * 1.44 * fl, ra * 1.14 * fl], rc, wf if full > .75 else wa, None, 18, ts=[0, .12, .36, .64, .88, 1.])
        side = np.cross(d, V3(0, -1, 0)); fwd = V3(0, -1, 0); hs = .034 * h * (1.12 if child else 1)                                                   # palm faces the thigh
        g.loft([(wr - d * .008 * h, side * hs * .36 * 1, fwd * hs * .55 * 1, wh)[:4] if False else (wr - d * .008 * h, fwd * hs * .55, side * hs * .36, wh), (wr + d * hs * .5, fwd * hs * .86, side * hs * .46, wh), (wr + d * hs * 1.15, fwd * hs * .88, side * hs * .42, wh), (wr + d * hs * 1.45, fwd * hs * .74, side * hs * .3, wh)], skin, 9)
        for i, (o, l_) in enumerate(((-.60, .72), (-.2, .9), (.2, .92), (.6, .8))): b0 = wr + d * hs * 1.18 + fwd * hs * -o * .88; cu = .30 + .16 * i; pm = side * s; g.cur = wh; g.tube([b0, b0 + (d * .46 + pm * .05) * hs * l_ * 1.12, b0 + (d * (.86 - .10 * cu) + pm * .28 * cu * 1.5) * hs * l_ * 1.12, b0 + (d * (1.08 - .34 * cu) + pm * .62 * cu * 1.5) * hs * l_ * 1.12], [hs * .245, hs * .24, hs * .215, hs * .13], skin, 7)
        b0 = wr + d * hs * .45 + fwd * hs * .72; g.limb(b0, b0 + d * hs * .75 + fwd * hs * .48 + V3(-s * .1 * hs, 0, 0), [hs * .27, hs * .26, hs * .22, hs * .1], skin, wh, None, 6)
    # ---- the head: broad brow, soft cheeks, a small chin
    hm = {'head': 1.}; jaw = p.get('jaw', .0); nu, nv = 30, 22; vs, uv = [], []; wide = p.get('wide', .92)
    def face(d):
        """Radius of the head in direction d (unit), as a multiple of hd."""
        x, y, z = d; w = wide * (1 + .035 * math.exp(-((z + .28) / .28) ** 2) - (.27 - jaw) * float(smooth(-.42, -1.0, z))); dd = 1.0 - .06 * float(smooth(-.2, -.9, z)) * (y < 0) + .03 * (y > 0); return V3(x * w, y * dd * .97, z * (1.0 if z > 0 else 1.02))
    for i in range(nv + 1):
        ph = math.pi * i / nv
        for j in range(nu): a = TAU * j / nu; d = V3(math.sin(ph) * math.cos(a), math.sin(ph) * math.sin(a), -math.cos(ph)); q = face(d); vs.append(hc + q * hd); m = math.hypot(q[0], q[2]); k = (1 / m if d[1] >= 0 and m > 1e-6 else 1.); uv.append([.5 + .5 * q[0] * k, .5 + .5 * q[2] * k])
    f = [(i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j) for i in range(nv) for j in range(nu)]; g.add(vs, f, skin, w=[hm] * len(vs), uv=np.array(uv))
    at = lambda x, z, out=1.: hc + face(V3(x, -math.sqrt(max(0, 1 - x * x - z * z)), z)) * hd * out                                    # a point on the face
    with g.on(head=1.):
        ns = p.get('nose', .1); c = at(0, -.16); g.loft([(c + [0, .03 * hd, .16 * hd], V3(.05 * hd, 0, 0), V3(0, .02 * hd, .05 * hd), hm)] + [(c + [0, -ns * hd * t, -.02 * hd * t], V3(ns * hd * w * .9, 0, 0), V3(0, 0, ns * hd * w * .9), hm) for t, w in ((0, 1.), (.5, .95), (.85, .7), (1.05, .25))], mix(skin, C('#c0503c'), p.get('nosered', .08)), 9)
        for s in (-1, 1): e = hc + V3(s * wide * hd * .98, .06 * hd, -.12 * hd); g.blob(e, (.075 * hd, .13 * hd, .20 * hd), mix(skin, C('#c0503c'), .12), 2, 0); p.get('hoop') and g.tube([e + V3(s * .05 * hd, .0 + .20 * hd * math.sin(q), -.36 * hd - .20 * hd * math.cos(q) + .0) for q in np.linspace(0, TAU, 15)], .026 * hd, SAFF, 5, cap=False)
        cap_ = lambda lim, k, col, back=-1.2, sd=0: _cap(g, hc, hd, face, lim, k, col, back)
        st = p.get('style')
        if st == 'tamra':
            cap_(.40, 1.07, hair, -.62); kc = C(p['band'])                                    # hair, then a saffron kerchief worn like a band
            P_ = []
            for q in np.linspace(0, TAU, 33): y, x = -math.cos(q), math.sin(q); z = .60 + .13 * y * -1 * -1 if False else .52 - .30 * (y > 0) * y - .02; r = math.sqrt(max(.05, 1 - z * z)); P_.append(hc + face(V3(x * r, y * r, z)) * hd * 1.095)
            g.tube(P_, .125 * hd, kc, 7, cap=False, squash=.5)
            for x0, x1, z1, w in ((-.10, -.44, .16, .17), (.12, -.10, .10, .19), (.26, .30, .13, .18), (.42, .62, .10, .15), (-.34, -.72, .06, .14)): g.lock([at(x0, .74, 1.10), at((x0 + x1) / 2, .50, 1.18), at(x1, z1 + .12, 1.13), at(x1 * 1.04, z1 - .05, 1.07)], [w * hd * .7, w * hd, w * hd * .8, .02 * hd], hair, .42)
            for s in (-1, 1): g.lock([hc + V3(s * .86, -.30, .30) * hd, hc + V3(s * 1.0, -.30, -.1) * hd, hc + V3(s * .93, -.34, -.52) * hd], [.12 * hd, .14 * hd, .02 * hd], hair, .5)
            for x, a in ((.35, .5), (-.2, -.3), (.05, .1)): g.lock([hc + V3(x * .5, .1, 1.03) * hd, hc + V3(x, .2, 1.22) * hd, hc + V3(x * 1.7, .34, 1.26) * hd], [.09 * hd, .07 * hd, .01 * hd], hair, .5)
            kn = hc + V3(.30, .93, .30) * hd; g.blob(kn, .13 * hd, kc, 1, 0); g.lock([kn, kn + V3(.2, .2, -.1) * hd, kn + V3(.34, .22, -.46) * hd], [.06 * hd, .13 * hd, .05 * hd], kc, .3); g.lock([kn, kn + V3(-.02, .24, -.14) * hd, kn + V3(.03, .28, -.56) * hd], [.06 * hd, .12 * hd, .04 * hd], kc, .3)
        elif st == 'short': cap_(p.get('line', .42), 1.07, hair, -.55); [g.lock([at(x0, .8, 1.09), at(x0 * 1.3, .56, 1.16), at(x0 * 1.5 + .1, .34, 1.10)], [.12 * hd, .17 * hd, .02 * hd], hair, .45) for x0 in (-.4, -.14, .12, .36)]
        elif st == 'puffs': cap_(.42, 1.06, hair, -.5); [(g.blob(hc + V3(s * .86, .16, .72) * hd, .46 * hd, hair, 2, .10, 3.), g.blob(hc + V3(s * .72, .12, .54) * hd, .17 * hd, C(p['band']), 1, 0)) for s in (-1, 1)]
        elif st == 'tails':                                                                   # two short plaits that go wherever she has just been
            cap_(.40, 1.06, hair, -.62); bc = C(p['band']); [g.lock([at(x0, .78, 1.09), at(x0 * 1.2, .56, 1.15), at(x0 * 1.35 + .06, .36, 1.09)], [.13 * hd, .17 * hd, .02 * hd], hair, .45) for x0 in (-.42, -.12, .18, .46)]
            for s in (-1, 1): q = hc + V3(s * .90, .22, -.02) * hd; g.blob(q, .15 * hd, bc, 1, 0); g.lock([q, q + V3(s * .34, .06, .10) * hd, q + V3(s * .52, .10, -.28) * hd, q + V3(s * .50, .06, -.66) * hd], [.12 * hd, .20 * hd, .19 * hd, .03 * hd], hair, .8, 7)
        elif st == 'scarf':                                                                   # a headscarf framing the face, falling on the shoulders
            sc = C(p['band']); fringe = p.get('fringe')
            if fringe: _cap(g, hc, hd, face, .50, 1.05, C(fringe), .2)
            K_ = np.array(((-.62, .80, .92, .06), (-.70, .93, 1.06, .05), (-.40, 1.08, 1.17, .04), (0, 1.15, 1.20, .02), (.5, 1.04, 1.10, -.02), (.95, .66, .78, -.05), (1.16, .16, .22, -.06))); q = np.concatenate([np.linspace(0, 1, 3)[:-1], np.linspace(1, 6, 12)]); q_ = np.arange(7.); K2 = []
            for t in q: k_ = min(5, int(t)); f_ = t - k_; a_, b_, c_, d_ = (K_[max(0, min(6, k_ + o))] for o in (-1, 0, 1, 2)); K2.append(.5 * (2 * b_ + (c_ - a_) * f_ + (2 * a_ - 5 * b_ + 4 * c_ - d_) * f_ ** 2 + (3 * b_ - a_ - 3 * c_ + d_) * f_ ** 3) if k_ >= 1 else b_ + (c_ - b_) * f_)
            g.loft([(hc + V3(0, yy, zc) * hd, V3(-rx * hd, 0, 0), V3(0, .12 * hd * (yy < 0), rz_ * hd), hm) for yy, rx, rz_, zc in K2], sc, 30, cap=(False, True))
            edge = C(p.get('band2', p['trim'])); w, d, y = sect(zs(.80)); lo_, cut = zs(p.get('capez', .70)), .030 * h; cape = [(lo_, 1.20, 1.42, edge), (lo_ + cut, 1.225, 1.46, edge), (lo_ + cut + .001, 1.225, 1.46, None), (zs(.84), 1.20, 1.44, None), (zs(.93), 1.09, 1.42, None)]
            g.loft([((0, y, z), V3(w * a, 0, 0), V3(0, d * b, 0), chest, mix(sc, C('#3a3050'), .08) if c is None else c) for z, a, b, c in cape] + [((0, y - .01, zn + hd * .1), V3(hd * .86, 0, 0), V3(0, hd * .84, 0), mixw(chest, hm, .6), mix(sc, C('#3a3050'), .08)), ((0, hc[1] + .02, zn + hd * .55), V3(hd * .8, 0, 0), V3(0, hd * .74, 0), hm, mix(sc, C('#3a3050'), .08))], sc, 26, cap=(False, False))
            fr, bk = y - d * 1.46, y + d * 1.46; g.lock([V3(-.62 * hd, y - d * .9, zs(1.02)), V3(-.1 * hd, fr - .020, zs(.92)), V3(.60 * w, fr - .012, zs(.885)), V3(1.12 * w, y - d * .4, zs(.93)), V3(.92 * w, bk - d * .25, zs(.84)), V3(.74 * w, bk + .012, zs(.62)), V3(.70 * w, bk + .006, zs(.44))], [.20 * hd, .30 * hd, .30 * hd, .27 * hd, .30 * hd, .34 * hd, .36 * hd], sc, .20, 8, ws=[chest])
        elif st == 'great':                                                                   # a turban with its own weather: three fat coils, a brooch, a plume, a tail down the back
            cap_(.30, 1.05, hair, -.5); b1, b2 = C(p['band']), C(p['band2']); ring = lambda z, k: (hc + V3(0, .06, z) * hd, V3(wide * k * hd, 0, 0), V3(0, k * hd, 0), hm); g.loft([ring(.40, 1.02), ring(.9, 1.12), ring(1.4, .92), ring(1.74, .52), ring(1.82, .12)], b2, 20)
            for i, (z, k, tilt, r) in enumerate(((.52, 1.06, .13, .27), (.86, 1.24, -.16, .31), (1.24, 1.10, .14, .29))): g.tube([hc + V3(wide * k * math.cos(q), .06 + k * math.sin(q), z + tilt * math.cos(q) + .05 * math.sin(q * 2 + i)) * hd for q in np.linspace(math.pi / 2 - .12, math.pi / 2 + TAU + .12, 31)], r * hd, mix(b1, C('#5a1f33'), .13 * i), 8, cap=False)
            br = hc + V3(.04, -1.46, .98) * hd; g.blob(br, (.17 * hd, .10 * hd, .20 * hd), SAFF, 2, 0); g.blob(br + V3(0, -.08, 0) * hd, (.09 * hd, .06 * hd, .11 * hd), C('#3f9c98'), 2, 0)
            g.lock([br + V3(0, .02, .1) * hd, br + V3(.10, .02, .95) * hd, br + V3(.42, .42, 1.55) * hd, br + V3(1.0, 1.0, 1.42) * hd], [.05 * hd, .24 * hd, .32 * hd, .03 * hd], C('#3f9c98'), .22, 8); g.lock([br + V3(-.03, .0, .1) * hd, br + V3(-.10, .10, .55) * hd, br + V3(-.02, .42, .92) * hd], [.04 * hd, .13 * hd, .02 * hd], C('#f3e2b0'), .25, 8)
            kn = hc + V3(-.35, 1.12, .55) * hd; g.blob(kn, .20 * hd, b1, 1, 0); g.lock([kn, kn + V3(-.10, .46, -.5) * hd, kn + V3(-.02, .44, -1.5) * hd, kn + V3(.05, .52, -2.4) * hd], [.12 * hd, .25 * hd, .29 * hd, .20 * hd], b1, .22)
        elif st in ('cap', 'tallcap', 'wrap', 'hat', 'bald'):
            if p.get('hair'): cap_(.30, 1.05, hair, -.5)
            b1, b2 = C(p.get('band', '#f3ede2')), C(p.get('band2', '#c2483c'))
            ring = lambda z, k, y=0.: (hc + V3(0, .02 + y, z) * hd, V3(wide * k * hd, 0, 0), V3(0, .99 * k * hd, 0), hm)
            if st == 'cap': g.loft([ring(.34, 1.04), ring(.44, 1.06), ring(.62, .98), ring(.98, .86), ring(1.13, .68), ring(1.17, .3)], b1, 20); g.loft([ring(.36, 1.075), ring(.50, 1.07)], b2, 20, cap=(False, False)); g.loft([ring(.70, .985), ring(.78, .955)], b2, 20, cap=(False, False))
            if st == 'tallcap': g.loft([ring(.36, 1.03), ring(.6, 1.01), ring(1.1, .88, .06), ring(1.55, .72, .14), ring(1.72, .5, .18), ring(1.76, .2, .2)], b1, 20); g.loft([ring(.36, 1.08), ring(.56, 1.07)], b2, 20, cap=(False, False)); g.lock([hc + V3(0, .2, 1.72) * hd, hc + V3(.5, .3, 1.76) * hd, hc + V3(.72, .3, 1.2) * hd], [.03 * hd, .04 * hd, .12 * hd], b2, .8)
            if st == 'wrap':
                g.loft([ring(.4, .98), ring(.8, .86), ring(1.05, .6), ring(1.12, .2)], b2, 18)
                for i, (z, k, tilt) in enumerate(((.46, 1.03, .10), (.64, 1.06, -.12), (.83, .96, .10))): P_ = [hc + V3(wide * k * math.cos(q), .02 + .99 * k * math.sin(q), z + tilt * math.cos(q) + .05 * math.sin(q * 2)) * hd for q in np.linspace(0, TAU, 27)]; g.tube(P_, .185 * hd, mix(b1, C('#b9a78d'), .10 * i), 8, cap=False)
                g.lock([hc + V3(.5, .85, .5) * hd, hc + V3(.6, 1.15, 0) * hd, hc + V3(.5, 1.0, -.8) * hd], [.12 * hd, .2 * hd, .18 * hd], b1, .3)
            if st == 'hat':
                o = lambda z, k: (hc + V3(0, .02, z) * hd, V3(k * hd, 0, 0), V3(0, k * hd, 0), hm); g.loft([o(.36, 1.85), o(.40, 1.9), o(.52, 1.3), o(.62, 1.0), o(1.0, .78), o(1.28, .4), o(1.34, .1)], b1, 24, cap=(True, True)); g.loft([o(.56, 1.16), o(.72, .98)], b2, 24, cap=(False, False))
        bd = p.get('beard')
        if bd:
            bc = C(p.get('beardc', p.get('hair', '#2b2636')))
            if bd == 'long':
                g.lock([at(-.02, -.62, 1.02), at(0, -.92, 1.12), hc + V3(0, -.92, -1.6) * hd, hc + V3(.02, -.80, -2.6) * hd], [.5 * hd, .52 * hd, .36 * hd, .03 * hd], bc, .42, 10); [g.lock([at(s * .78, .0, 1.02), at(s * .78, -.36, 1.07), at(s * .42, -.76, 1.10)], [.10 * hd, .20 * hd, .22 * hd], bc, .4) for s in (-1, 1)]
            if bd == 'great':                                                                 # wide enough to be seen from behind
                for sd in (-1, 1):
                    for x0, z0, dx, dz, w_ in ((.86, .04, 1.66, -.50, .30), (.80, -.26, 1.46, -1.12, .38), (.58, -.56, 1.00, -1.62, .44), (.26, -.74, .38, -1.92, .46)): g.lock([at(sd * x0, z0, 1.01), hc + V3(sd * (x0 * .45 + dx * .5), -1.0, (z0 + dz) * .5 + .04) * hd, hc + V3(sd * dx * .92, -1.18, dz * .88) * hd, hc + V3(sd * dx, -1.05, dz) * hd], [.20 * hd, w_ * hd, w_ * .74 * hd, .03 * hd], bc, .46, 8)
                g.lock([at(0, -.70, 1.06), hc + V3(0, -1.34, -1.3) * hd, hc + V3(0, -1.42, -2.2) * hd], [.40 * hd, .50 * hd, .04 * hd], bc, .5, 10)
            if bd == 'full': [g.lock([at(s * .86, .06, 1.02), at(s * .80, -.36, 1.09), at(s * .44, -.80, 1.14), hc + V3(s * .06, -.76, -1.26) * hd], [.12 * hd, .26 * hd, .36 * hd, .2 * hd], bc, .5, 8) for s in (-1, 1)]; g.blob(hc + V3(0, -.68, -1.04) * hd, (.46 * hd, .34 * hd, .36 * hd), bc, 2, .06)
        if p.get('tash'):
            tc = C(p.get('beardc', p.get('hair', '#2b2636'))); L_ = p['tash']; [g.lock([at(s * .02, -.345, 1.10), at(s * .20, -.33, 1.16), at(s * .42, -.40, 1.13), hc + V3(s * (.42 + .34 * L_), -.92, -.42 + .22 * L_) * hd], [.06 * hd, .105 * hd, .085 * hd, .012 * hd], tc, .6, 8) for s in (-1, 1)]
        if p.get('specs'):
            for s in (-1, 1): c = at(s * .37, .03, 1.13); g.tube([c + V3(.27 * math.cos(q), s * .03 * math.cos(q), .27 * math.sin(q)) * hd for q in np.linspace(0, TAU, 19)], .028 * hd, SAFF, 5, cap=False); g.tube([c + V3(s * .27, 0, 0) * hd, hc + V3(s * .98, -.05, .02) * hd], .02 * hd, SAFF, 4)
            g.tube([at(-.11, .05, 1.14), at(0, .10, 1.16), at(.11, .05, 1.14)], .024 * hd, SAFF, 4)
    if st == 'tamra':                                                                         # the braid, four bones long, and the bell
        P_ = [hc + V3(0, .92, -.28) * hd, hc + V3(0, 1.10, -.9) * hd, hc + V3(0, 1.10, -1.6) * hd, hc + V3(0, 1.06, -2.25) * hd, hc + V3(0, 1.04, -2.9) * hd]; prev = 'head'
        for i in range(4): B[f'braid{i}'] = (prev, P_[i]); prev = f'braid{i}'
        for i in range(12): t = i / 11 * 3.92; k = min(3, int(t)); c = P_[k] + (P_[k + 1] - P_[k]) * (t - k); r = hd * (.25 - .012 * i); s = 1 if i % 2 else -1; g.cur = {f'braid{k}': 1.}; g.blob(c + V3(s * r * .34, 0, 0), (r * .82, r * .86, r * .98), hair, 2, 0)
        g.cur = {'braid3': 1.}; e = P_[4]; g.blob(e + [0, 0, .06 * hd], (.13 * hd, .13 * hd, .09 * hd), C(p['band']), 1, 0); g.lathe([(.05 * hd, -.05 * hd), (.17 * hd, -.12 * hd), (.21 * hd, -.27 * hd), (.17 * hd, -.42 * hd), (.05 * hd, -.48 * hd)][::-1], C('#f0b83c'), 12, e); g.blob(e + V3(0, 0, -.45) * hd, .055 * hd, C('#7a4a35'), 1, 0)
        with g.on(chest=1.):                                                                  # big collar and brass buttons
            w, d, y = sect(zs(.86)); 
            for s in (-1, 1): g.lock([V3(s * .2 * w, y + d * 1.5, zs(.99)), V3(s * w * .86, y + d * .4, zs(.985)), V3(s * w * .72, y - d * 1.05, zs(.86)), V3(s * w * .42, y - d * 1.42, zs(.62))], [.05 * h, .052 * h, .058 * h, .012 * h], C('#f0dfb8') if False else trim, .28, 8)
        for t in (.44, .28): w, d, y = sect(zs(t)); a = -math.pi / 2 + .66; g.cur = wz(zs(t)); g.blob((w * 1.23 * math.cos(a), y + d * 1.24 * math.sin(a), zs(t)), .014 * h, SAFF, 1, 0)
    if p.get('collar'):                                                                       # a collar for facing weather in
        w, d, y = sect(zs(.86)); wm = mixw(chest, {'neck': 1.}, .35)
        for k, cc in ((1., top), (.95, trim)): R_ = [((0, y, zs(.84)), V3(w * 1.12 * k, 0, 0), V3(0, d * 1.3 * k, 0), chest), ((0, y + .02, zs(.98)), V3(hd * 1.12 * k, 0, 0), V3(0, hd * 1.08 * k, 0), chest), ((0, hc[1] + .06, hc[2] - .55 * hd), V3(hd * 1.22 * k, 0, 0), V3(0, hd * 1.16 * k, 0), wm), ((0, hc[1] + .10, hc[2] + .02 * hd), V3(hd * 1.34 * k, 0, 0), V3(0, hd * 1.26 * k, 0), wm)]; g.loft(R_, cc, 18, a0=-.18, a1=math.pi + .18)
        P_ = [V3(hd * 1.31 * math.cos(q), hc[1] + .10 + hd * 1.23 * math.sin(q), hc[2] + .02 * hd) for q in np.linspace(-.18, math.pi + .18, 17)]; g.cur = wm; g.tube(P_, .035 * hd * 1.6, trim, 6)
    pad_, fl_ = {'coat': (1.24, p.get('flare', .72) if False else .72), 'robe': (1.1, p.get('flare', .55)), 'tunic': (1.1, .32), 'vest': (1.1, .1)}[fit]
    def cloth(x, z, out=.004, back=False, k=None):
        """A point on the outside of whatever they are wearing, x across and z up, and the bones that carry it."""
        ww, dd, y = fall(z, k or pad_, fl_); q = math.sqrt(max(0., 1 - min(1, (x / ww) ** 2))); return V3(x, y + (1 if back else -1) * (dd * q + out), z), (wz(z) if z > leg else legw(x, z, .06 * h if fit == 'robe' else .3 * h))
    def strip(xs, z0, z1, wd, col, n=7, out=.006, back=False, k=None):
        """A band of ribbon laid on the cloth from z0 up to z1; xs says how far across."""
        V, W = [], []
        for t in np.linspace(0, 1, n): z = z0 + (z1 - z0) * t; x = xs(t) if callable(xs) else xs; [(V.append(q[0]), W.append(q[1])) for q in (cloth(x - wd / 2, z, out, back, k), cloth(x + wd / 2, z, out, back, k))]
        f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]; g.add(V, [q[::-1] for q in f] if back else f, col, w=W)
    def spot(x, z, r, col, out=.008, back=False, sq=.35, sub=1): c, w = cloth(x, z, out, back); g.cur = w; g.blob(c, (r, r * sq, r), col, sub, 0)
    def cord(pts, r, col, out=.010, back=False): q = [cloth(x, z, out, back) for x, z in pts]; g.cur = q[len(q) // 2][1]; g.tube([c for c, _ in q], r, col, 5)
    def bibb(x, z):                                                                           # the apron's own surface: over the stomach, then straight down
        return cloth(x, z, .012 + .010 * belly)
    if p.get('apron'):
        ac = C(p['apron']); z0, z1 = .2 * h, zs(p.get('apz', .44)); N_ = 9; V, W = [], []
        for q in np.linspace(0, 1, 8):
            z = z0 + (z1 - z0) * q; w_ = fall(z, pad_, fl_)[0]
            for x in np.linspace(-.64, .64, N_): c, w = bibb(x * w_, z); V.append(c); W.append(w)
        g.add(V, [(i * N_ + j, i * N_ + j + 1, (i + 1) * N_ + j + 1, (i + 1) * N_ + j) for i in range(7) for j in range(N_ - 1)], ac, w=W)
        w_ = fall(z1, pad_, fl_)[0]; g.cur = wz(z1); g.tube([cloth(math.sin(q) * w_ * .999, z1 + .002 * h, .000, math.cos(q) < 0)[0] for q in np.linspace(-math.pi, math.pi, 25)], .0075 * h, mix(ac, C('#8a6a5a'), .25), 5, cap=False)
    if p.get('neck'):                                                                         # a turned neckline, and the slit below it
        nc = C(p['neck']); g.cur = mixw(chest, {'neck': 1.}, .3); k_ = p.get('neckr', 1.); g.tube([(.047 * h * k_ * math.cos(q), -lean + .042 * h * k_ * math.sin(q), zn - .001 * h - .011 * h * (1 - math.sin(q)) * .5) for q in np.linspace(0, TAU, 21)], .0095 * h, nc, 7, cap=False)
        if fit in ('robe', 'tunic') and p.get('slit', .58) < .88: strip(0, zs(p.get('slit', .58)), zs(.90), .034 * h, nc, 6, .010)
    for thing in p.get('own', ()): OWN[thing](SimpleNamespace(**{**locals(), 'C': C}))
    if p.get('scope'): w, d, y = sect(zs(.17)); g.cur = hips; g.tube([(w * .7, y - d * .9, zs(.3)), (w * 1.05, y - d * .75, zs(-.12))], [.018 * h, .024 * h], SAFF, 9)
    g.B = B; return g

def _cap(g, hc, hd, face, lim, k, col, back):
    """Hair as a shell over the skull: everything above the hairline, which drops from brow to nape."""
    nu, nv = 30, 16; vs = []; f = []
    for i in range(nv + 1):
        for j in range(nu):
            a = TAU * j / nu; d2 = -math.sin(a); lz = lim + (back - lim) * float(smooth(-.45, .75, math.sin(a))); z0 = max(lz, -.98); z = 1 - (1 - z0) * (i / nv) ** .8; r = math.sqrt(max(0, 1 - z * z)); q = face(V3(math.cos(a) * r, math.sin(a) * r, z)); vs.append(hc + q * hd * (k + .03 * (i < nv) - (.05 if i == nv else 0)))
    g.add(vs, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu) for i in range(nv) for j in range(nu)], col)

def beast(name, p):
    """Goat or cat."""
    g = Skin(name); B = {}; s = p['s']; c1, c2, c3 = C(p['c1']), C(p['c2']), C(p['c3']); goat = p['kind'] == 'goat'
    if goat: zb, L, rb, legz = .66, .40, .215, .52
    else: zb, L, rb, legz = .235, .185, .085, .20
    B['body'] = (None, V3(0, 0, zb)); B['neck'] = ('body', V3(0, -L * .9, zb + rb * .45)); nk = V3(0, -L * 1.42, zb + rb * (2.0 if goat else 1.1)); B['head'] = ('neck', nk); b = {'body': 1.}
    R_ = []; T = [(1.13, .30, .12), (1.06, .62, .06), (.78, .93, .02), (.35, 1.05, -.03), (0, 1.10, -.09), (-.38, 1.04, -.05), (-.75, .92, .02), (-1.02, .66, .10), (-1.12, .3, .14)] if goat else [(1.12, .3, .1), (1.02, .7, .04), (.6, .98, 0), (0, .92, .02), (-.6, .95, 0), (-1.0, .72, .06), (-1.12, .3, .1)]
    for t, r, dz in T: R_.append((V3(0, L * t, zb + dz * rb * 2), V3(rb * r * .92, 0, 0), V3(0, 0, rb * r), b))
    n0 = g.n; g.loft([(c, u, v, w) for c, u, v, w in R_], c1, 20)
    V_ = np.array(g.V[-1]); uv = np.c_[.02 + .46 * np.clip((L * 1.12 - V_[:, 1]) / (2.24 * L), 0, 1), .52 + .46 * np.clip((V_[:, 2] - (zb - rb * 1.25)) / (rb * 2.45), 0, 1)]; g.UV[-len(V_):] = uv.tolist()           # flank -> the map drawing
    wn, wh = {'neck': 1.}, {'head': 1.}; g.limb(V3(0, -L * .72, zb + rb * .2), nk + V3(0, .0, .035) * s, [rb * .74, rb * .58, rb * .47, rb * .40, rb * .16], c1, mixw(b, wn, .5), wn, 14, bend=.2)
    with g.on(head=1.):
        if goat:
            hd = .118; hc = nk + V3(0, -.05, .05); vs, uv, ws = [], [], []; nu, nv = 20, 16
            for i in range(nv + 1):                                                          # a long, sceptical face
                t = i / nv; y = .10 - .37 * t; r = np.interp(t, [0, .08, .3, .5, .72, .9, 1], [.02, .075, .112, .100, .078, .070, .02]); zc = np.interp(t, [0, .3, .6, 1], [.03, .02, -.025, -.055])
                for j in range(nu): a = TAU * j / nu; x_, z_ = r * .86 * math.cos(a), zc + r * math.sin(a); vs.append(hc + V3(x_, y, z_)); uv.append([.52 + .46 * t, .02 + .46 * float(np.clip((z_ + .14) / .28, 0, 1))]); ws.append(wh)
            g.add(vs, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu)[::-1] for i in range(nv) for j in range(nu)], c1, w=ws, uv=np.array(uv))
            B['jaw'] = ('head', hc + V3(0, -.06, -.055)); jw = {'jaw': 1.}; g.cur = jw; g.loft([(hc + V3(0, -.05, -.075), V3(.052, 0, 0), V3(0, 0, .03), jw), (hc + V3(0, -.14, -.092), V3(.052, 0, 0), V3(0, 0, .030), jw), (hc + V3(0, -.235, -.098), V3(.044, 0, 0), V3(0, 0, .024), jw), (hc + V3(0, -.262, -.094), V3(.02, 0, 0), V3(0, 0, .01), jw)][::1], mix(c1, c3, .12), 12) if False else g.loft([(c, -u, v, w) for c, u, v, w in [(hc + V3(0, -.05, -.075), V3(.052, 0, 0), V3(0, 0, .03), jw), (hc + V3(0, -.14, -.092), V3(.052, 0, 0), V3(0, 0, .030), jw), (hc + V3(0, -.235, -.098), V3(.044, 0, 0), V3(0, 0, .024), jw), (hc + V3(0, -.262, -.094), V3(.02, 0, 0), V3(0, 0, .01), jw)]], mix(c1, c3, .12), 12)
            g.lock([hc + V3(0, -.17, -.11), hc + V3(0, -.19, -.20), hc + V3(0, -.165, -.31)], [.045, .05, .006], c2, .55); g.cur = wh
            for sd, k in ((1, 'L'), (-1, 'R')):
                g.tube([hc + V3(sd * .035, .0, .10), hc + V3(sd * .055, .03, .20), hc + V3(sd * .085, .10, .265), hc + V3(sd * .11, .175, .27)], [.034, .029, .02, .006], C('#cdb48e'), 9); [g.lathe([(.036 - .004 * q, -.006), (.040 - .004 * q, 0), (.036 - .004 * q, .006)], C('#a88a66'), 9, hc + V3(sd * (.037 + .006 * q), .005 * q, .125 + .025 * q)) for q in range(3)]
                e = hc + V3(sd * .085, .045, .055); B['ear' + k] = ('head', e); up = p.get('ear' + k, 0); g.cur = {'ear' + k: 1.}; g.lock([e, e + V3(sd * .085, .01, .02 + .05 * up), e + V3(sd * .165, -.01, -.05 + .15 * up)], [.028, .048, .006], c2 if k == 'R' else c1, .4); g.cur = wh
            for a, z, r, k in ((0, .13, .06, c1), (.4, .15, .045, c1), (-.5, .14, .05, c2), (.1, .17, .04, c1)): g.lock([hc + V3(a * .08, .03, .09), hc + V3(a * .12, -.03, z), hc + V3(a * .16, -.085, z - .03)], [.02, .032, .004], k, .5)
        else:
            hc = nk + V3(0, -.035, .03); vs, uv = [], []; nu, nv = 20, 14; r = .078
            for i in range(nv + 1):
                ph = math.pi * i / nv
                for j in range(nu): a = TAU * j / nu; d = V3(math.sin(ph) * math.cos(a), math.sin(ph) * math.sin(a), -math.cos(ph)); q = d * [1.12, .92, .92]; vs.append(hc + q * r); m = math.hypot(q[0], q[2]); k = 1 / m if d[1] >= 0 and m > 1e-6 else 1.; uv.append([.75 + .23 * q[0] * min(1, k) / 1.12, .25 + .23 * q[2] * min(1, k)])
            g.add(vs, [(i * nu + j, i * nu + (j + 1) % nu, (i + 1) * nu + (j + 1) % nu, (i + 1) * nu + j) for i in range(nv) for j in range(nu)], c1, uv=np.array(uv)); g.blob(hc + V3(0, -.066, -.022), (.034, .022, .022), c3, 2, 0)
            for sd, k in ((1, 'L'), (-1, 'R')): e = hc + V3(sd * .052, .005, .05); B['ear' + k] = ('head', e); g.cur = {'ear' + k: 1.}; g.loft([(e + V3(0, 0, -.012), V3(.030, 0, 0), V3(0, .016, 0), g.cur), (e + V3(sd * .008, 0, .03), V3(.018, 0, 0), V3(0, .010, 0), g.cur), (e + V3(sd * .012, 0, .058), V3(.003, 0, 0), V3(0, .002, 0), g.cur)], c2, 8); g.cur = wh
    # legs
    for fb, y in (('F', -L * .72), ('B', L * .74)):
        for sd, k in ((1, 'L'), (-1, 'R')):
            x = sd * rb * .52; t, kn, an = V3(x, y, legz * .98), V3(x, y + (.0 if fb == 'F' else .045 * s), legz * .50), V3(x, y + (0 if fb == 'F' else .012 * s), .05 * s); B[f'leg{fb}{k}'] = ('body', t); B[f'low{fb}{k}'] = (f'leg{fb}{k}', kn); wa, wb = {f'leg{fb}{k}': 1.}, {f'low{fb}{k}': 1.}; q = rb * (.44 if goat else .40)
            g.loft([(c, u, v, w) for c, u, v, w in [(an + V3(0, 0, -.048 * s), V3(q * .46, 0, 0), V3(0, q * .5, 0), wb, c3), (an + V3(0, 0, .02 * s), V3(q * .40, 0, 0), V3(0, q * .42, 0), wb, c3)] for c, u, v, w in [(c, u, v, w)]] if False else [(an + V3(0, 0, -.048 * s), V3(q * .48, 0, 0), V3(0, q * .56, 0), wb, c3), (an + V3(0, 0, .018 * s), V3(q * .42, 0, 0), V3(0, q * .44, 0), wb, c3)], c3, 9)
            g.loft([(an + V3(0, 0, .012 * s), V3(q * .40, 0, 0), V3(0, q * .42, 0), wb), ((an + kn) / 2, V3(q * .38, 0, 0), V3(0, q * .42, 0), wb), (kn, V3(q * .48, 0, 0), V3(0, q * .56, 0), mixw(wa, wb, .5)), ((kn + t) / 2, V3(q * .72, 0, 0), V3(0, q * .95, 0), wa), (t + V3(0, 0, .03 * s), V3(q * .9, 0, 0), V3(0, q * 1.25, 0), mixw(wa, b, .4)), (t + V3(-sd * .02 * s, 0, .13 * s), V3(q * .4, 0, 0), V3(0, q * .7, 0), b)], c1 if not (goat and fb == 'B' and k == 'L') else c2, 11)
    e = V3(0, L * 1.06, zb + rb * .55); B['tail'] = ('body', e); g.cur = {'tail': 1.}
    if goat: g.lock([e, e + V3(0, .07, .08), e + V3(0, .06, .17)], [.035, .045, .006], c2, .6)
    else: B['tail2'] = ('tail', e + V3(0, .12, .05)); g.limb(e, e + V3(0, .12, .05), [.016, .017, .017], c1, {'tail': 1.}, None, 8); g.limb(e + V3(0, .12, .05), e + V3(0, .20, .15), [.017, .017, .017, .008], c2, {'tail2': 1.}, None, 8)
    if goat:                                                                                  # pepper: spots, and a red neckerchief
        for y, z, r, sd in ((.22, .72, .085, 1), (.02, .78, .06, -1), (-.2, .74, .07, 1), (.30, .60, .05, -1), (.12, .84, .07, 0)): 
            pass
        g.cur = wn; c = mix(V3(0, -L * .72, zb + rb * .2), nk, .42); g.loft([(c + V3(0, .018, -.05), V3(rb * .64, 0, 0), V3(0, rb * .56, rb * .30), wn), (c + V3(0, 0, -.01), V3(rb * .70, 0, 0), V3(0, rb * .60, rb * .32), wn), (c + V3(0, -.015, .035), V3(rb * .60, 0, 0), V3(0, rb * .52, rb * .28), wn)], MADDER, 16); k = c + V3(0, -rb * .62, -.10); g.lock([k + V3(-.07, .02, .05), k + V3(0, -.03, -.01), k + V3(.01, -.015, -.11)], [.05, .075, .006], MADDER, .3)
    g.B = B; return g

def rig(g, x=0):
    """Blender armature, vertex groups and mesh for one figure."""
    ar = bpy.data.armatures.new(g.name + '_rig'); ao = bpy.data.objects.new(g.name, ar); bpy.context.collection.objects.link(ao); bpy.context.view_layer.objects.active = ao; ao.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); kids = {}
    for n, (par, pos) in g.B.items(): kids.setdefault(par, []).append(n)
    for n, (par, pos) in g.B.items():
        b = ar.edit_bones.new(n); b.head = pos; ch = [g.B[k][1] for k in kids.get(n, [])]; tail = ch[0] if len(ch) == 1 else pos + V3(0, 0, .08); b.tail = tail if np.linalg.norm(np.array(tail) - pos) > .01 else pos + V3(0, 0, .05)
        if par: b.parent = ar.edit_bones[par]
    bpy.ops.object.mode_set(mode='OBJECT'); V, Col = np.concatenate(g.V), np.concatenate(g.Col); me = bpy.data.meshes.new(g.name + '_mesh'); me.from_pydata(V.tolist(), [], g.F); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool)); ob = bpy.data.objects.new(g.name + '_mesh', me); bpy.context.collection.objects.link(ob)
    a = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); a.data.foreach_set('color_srgb', np.c_[Col, np.ones(len(Col))].ravel().astype(np.float32)); uv = me.uv_layers.new(name='Face'); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li); uv.data.foreach_set('uv', np.array(g.UV)[li].ravel().astype(np.float32))
    for n in g.B: ob.vertex_groups.new(name=n)
    for i, w in enumerate(g.W): [ob.vertex_groups[k].add([i], float(q), 'REPLACE') for k, q in w.items() if q > .01]
    mat = bpy.data.materials.get('paint') or bpy.data.materials.new('paint'); mat.use_nodes = True; nt = mat.node_tree
    if 'Vcol' not in nt.nodes: n = nt.nodes.new('ShaderNodeVertexColor'); n.name = 'Vcol'; n.layer_name = 'Col'; b = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); nt.links.new(n.outputs[0], b.inputs[0])
    me.materials.append(mat); md = ob.modifiers.new('rig', 'ARMATURE'); md.object = ao; ob.parent = ao; return [ao, ob]

SK = ['#dda277', '#c08556', '#e9b98c', '#a56d47', '#cb9162']
CAST = dict(
    tamra=dict(h=1.36, head=.178, leg=.385, sw=.112, hw=.088, skin=SK[0], hair='#2d2838', top='#2b4f7e', bot='#f0e4cc', trim='#eab03a', shirt='#f6eedd', sash='#c8433a', fit='coat', roll='#eab03a', slv=.72, cuff=1.35, style='tamra', band='#eab03a', child=True, pants=1.05, shoe='#8a4a35', wide=.95, nose=.075),
    sitti=dict(h=1.36, head=.150, leg=.40, sw=.118, hw=.10, skin=SK[0], hair='#ece8e4', top='#7a3f66', bot='#4a3a5a', trim='#e0a24a', fit='robe', style='scarf', band='#4f9c8c', fringe='#ece8e4', hoop=1, nose=.17, nosered=.18, lean=.075, belly=.35, sash='#e0a24a', scope=1, flare=.5, slv=.9, cuff=1.5, band2='#e0a24a'),
    nuri=dict(h=1.94, head=.148, leg=.50, sw=.088, hw=.062, skin=SK[2], hair='#3a2a2c', top='#2f8a8a', bot='#f0e4cc', trim='#efe2c4', fit='robe', style='tallcap', band='#c2483c', band2='#eab03a', nose=.19, tash=1.0, sash='#c2483c', flare=.35, slv=.95, cuff=1.9, armw=.8, jaw=-.04, neck='#eab03a', slit=.885, own=['rug']),
    halima=dict(h=1.62, head=.160, leg=.42, sw=.135, hw=.125, skin=SK[1], top='#d9825a', bot='#8a4a3c', trim='#f0d9a8', fit='robe', style='scarf', band='#f0c8c0', belly=.75, fat=1.12, apron='#f6f0e2', nose=.11, slv=.55, roll='#f0d9a8', cuff=1.1, armw=1.25, wide=1.0, band2='#e8998a', tuck=.24, apz=.13, pz=.84, pocket='pin', own=['pocket', 'flour']),
    idris=dict(h=1.74, head=.155, leg=.45, sw=.135, hw=.10, skin=SK[3], hair='#e6e0d8', top='#5b86a0', bot='#8f8468', trim='#e6d3a8', shirt='#e9dfc8', fit='vest', sleeve='#e9dfc8', style='hat', band='#e3c27a', band2='#2f7f86', beard='full', nose=.16, belly=.5, fat=1.06, slv=.8, sash='#c2483c', shoe='#8a5638', neck='#d9c9a0', own=['float_']),
    badr=dict(h=1.70, head=.152, leg=.45, sw=.092, hw=.072, skin=SK[0], hair='#d9d4d6', top='#34407a', bot='#34407a', trim='#eab03a', fit='robe', style='wrap', band='#f3ede2', band2='#34407a', beard='long', specs=1, nose=.17, lean=.05, flare=.7, slv=1., cuff=2.1, armw=.85, own=['stars']),
    yunus=dict(h=1.60, head=.160, leg=.42, sw=.130, hw=.115, skin=SK[1], hair='#3a2a2c', top='#7a9a58', bot='#efe2c4', trim='#efe2c4', shirt='#f6eedd', sleeve='#f6eedd', fit='vest', style='cap', band='#f3ede2', band2='#c2483c', tash=.35, belly=.95, fat=1.1, nose=.14, sash='#c2483c', slv=.85, wide=1.0, neck='#c2483c', own=['towel']),
    salim=dict(h=1.62, head=.155, leg=.43, sw=.118, hw=.10, skin=SK[3], top='#e0a24a', bot='#7a4a35', trim='#c2483c', fit='robe', style='scarf', band='#c2483c', nose=.10, belly=.3, slv=.9, sash='#c2483c', band2='#eab03a', own=['orange']),
    faraj=dict(h=1.66, head=.158, leg=.45, sw=.105, hw=.08, skin=SK[2], hair='#7a3f2a', top='#c8893a', bot='#5b6a8a', trim='#8a4a2e', fit='tunic', style='wrap', band='#e6d3a8', band2='#b23b2a', nose=.22, nosered=.4, tash=.5, sash='#5b6a8a', neck='#8a4a2e', own=['kerchief']),
    layla=dict(h=1.58, head=.158, leg=.46, sw=.098, hw=.08, skin=SK[4], top='#7a5a9a', bot='#efe2c4', trim='#eab03a', fit='tunic', style='scarf', band='#efe2c4', fringe='#2b2636', nose=.085, sash='#eab03a', hoop=1, slv=.7, roll='#eab03a', band2='#eab03a', own=['lamplet']),
    zuzu=dict(h=1.08, head=.165, leg=.36, sw=.11, hw=.09, skin=SK[3], hair='#241f2c', top='#e2736a', bot='#f3e2b0', trim='#f3e2b0', fit='tunic', style='puffs', band='#eab03a', child=True, nose=.07, slv=.5, wide=.97, neck='#f3e2b0', slit=.70, hemz=.31, own=['paperhat']),
    karim=dict(h=1.16, head=.165, leg=.37, sw=.11, hw=.085, skin=SK[2], hair='#4a2f2a', top='#4f9c8c', bot='#8a5a3c', trim='#f3e2b0', shirt='#f3ede2', sleeve='#f3ede2', fit='vest', style='short', child=True, nose=.075, slv=.6, sash='#d98a3a', wide=.95, neck='#4f9c8c', feather='#5fae5a', own=['feather']),
    captain=dict(h=2.06, head=.190, leg=.36, sw=.122, hw=.104, skin=SK[1], hair='#f2ede4', top='#3b3565', bot='#e6d3a8', trim='#eab03a', shirt='#f6eedd', fit='coat', style='great', band='#b8353f', band2='#eab03a', beard='great', tash=1.5, nose=.20, nosered=.35, belly=.62, fat=1.08, sash='#b8353f', flare=.5, slv=.95, cuff=1.45, roll='#eab03a', armw=1.2, boots=1, shoe='#4a2f35', wide=.98, collar=1),
    porter=dict(h=1.80, head=.150, leg=.47, sw=.135, hw=.095, skin=SK[3], hair='#2b2636', top='#efe2c4', bot='#3f6f8a', trim='#c2483c', fit='vest', style='cap', band='#eab03a', band2='#3f6f8a', nose=.14, slv=.3, armw=1.25, sash='#c2483c', beard='full', neck='#c2483c', own=['rope']),
    # ---- the Pocket
    daoud=dict(h=1.78, head=.158, leg=.44, sw=.135, hw=.112, skin=SK[2], hair='#d8d2cc', top='#2f5f56', bot='#e6d3a8', trim='#d9a83c', shirt='#f3ead6', fit='coat', style='great', band='#ecdcb8', band2='#c2483c', tash=1.35, nose=.17, belly=.7, fat=1.06, sash='#c2483c', slv=.95, cuff=1.5, roll='#d9a83c', armw=1.1, shoe='#4a2f35', hemz=.14, own=['key']),
    zaman=dict(h=1.84, head=.150, leg=.48, sw=.088, hw=.066, skin=SK[1], hair='#8d8a92', top='#6a4a72', bot='#4a3a5a', trim='#c9a24a', fit='robe', style='cap', band='#3f3a5a', band2='#c9a24a', specs=1, nose=.21, lean=.085, flare=.4, slv=.92, cuff=1.6, armw=.82, beard='long', beardc='#8d8a92', jaw=-.05, neck='#c9a24a', slit=.70, own=['watch']),
    rima=dict(h=1.60, head=.160, leg=.46, sw=.100, hw=.084, skin=SK[3], top='#5fa3b5', bot='#f0e4cc', trim='#f0e4cc', fit='tunic', style='scarf', band='#cfe4e6', fringe='#3a2a30', nose=.085, sash='#e6b04a', slv=.8, cuff=1.7, hemz=.24, band2='#e6b04a', own=['bottle']),
    hadi=dict(h=1.46, head=.172, leg=.40, sw=.128, hw=.112, skin=SK[2], hair='#2b2636', top='#d9a83c', bot='#4f7f6a', trim='#4f7f6a', shirt='#f3ead6', sleeve='#f3ead6', fit='vest', style='hat', band='#c9c07a', band2='#b5522e', belly=.8, tash=.8, nose=.15, sash='#b5522e', slv=.7, wide=1.0, neck='#4f7f6a', feather='#3f9c5a', own=['feather']),
    samira=dict(h=1.56, head=.158, leg=.42, sw=.122, hw=.112, skin=SK[2], hair='#b9b2b4', top='#33508a', bot='#2f3f6a', trim='#e6c05a', fit='robe', style='scarf', band='#c2483c', fringe='#b9b2b4', nose=.15, hoop=1, belly=.5, fat=1.05, slv=.85, roll='#e6c05a', apron='#f3ead6', band2='#e6c05a', pocket='pegs', pegs=1, own=['pocket', 'pegs']),
    amina=dict(h=1.56, head=.158, leg=.42, sw=.122, hw=.112, skin=SK[2], hair='#b9b2b4', top='#c8653a', bot='#8a4a3c', trim='#f0e0b8', fit='robe', style='scarf', band='#2d7f8a', fringe='#b9b2b4', nose=.15, hoop=1, belly=.5, fat=1.05, slv=.85, roll='#f0e0b8', apron='#f3ead6', band2='#f0e0b8', pocket='pegs', pegs=-1, own=['pocket', 'pegs']),
    zayd=dict(h=1.64, head=.158, leg=.44, sw=.100, hw=.080, skin=SK[1], hair=None, top='#8a9a5a', bot='#e9dfc8', trim='#5b6a3a', fit='robe', style='bald', beard='long', beardc='#f2ede4', nose=.20, nosered=.2, lean=.04, slv=.9, sash='#5b6a3a', cuff=1.5, neck='#5b6a3a', slit=.5, own=['upback']),
    zaki=dict(h=1.52, head=.168, leg=.42, sw=.130, hw=.115, skin=SK[4], hair='#e6e0d8', top='#b85a4a', bot='#efe2c4', trim='#f0d9a8', shirt='#f3ead6', sleeve='#f3ead6', fit='vest', style='wrap', band='#f0d9a8', band2='#b85a4a', beard='full', beardc='#e6e0d8', belly=.85, fat=1.08, nose=.14, slv=.85, sash='#5b6a8a', wide=1.02, neck='#b85a4a', own=['upturban']),
    mimi=dict(h=1.10, head=.165, leg=.38, sw=.105, hw=.082, skin=SK[1], hair='#6a3a24', top='#7fae6a', bot='#c96a83', trim='#f3e2b0', fit='tunic', style='tails', band='#eab03a', child=True, nose=.07, slv=.55, sash='#c96a83', hemz=.34, neck='#f3e2b0', slit=.72, own=['patches']),
    sami=dict(h=1.00, head=.172, leg=.35, sw=.11, hw=.092, skin=SK[4], hair='#241f2c', top='#e6b04a', bot='#33508a', trim='#c2483c', fit='tunic', style='tallcap', band='#33508a', band2='#f3e2b0', child=True, nose=.075, slv=.7, wide=1.0, hemz=.29, neck='#c2483c', slit=.70),
    noor=dict(h=1.40, head=.156, leg=.40, sw=.110, hw=.092, skin=SK[4], hair='#ece8e4', top='#4f8a62', bot='#3f6a4e', trim='#f0c8c0', fit='robe', style='scarf', band='#f3efe0', fringe='#ece8e4', hoop=1, nose=.13, lean=.06, belly=.25, apron='#c9a56a', slv=.7, roll='#f0c8c0', flare=.5, band2='#e2a0a8', pocket='flowers', own=['pocket', 'posy']),
    tariq=dict(h=1.74, head=.152, leg=.46, sw=.118, hw=.088, skin=SK[2], hair='#33262c', top='#b9a7c9', bot='#6a5a7a', trim='#efe2c4', fit='tunic', style='short', line=.50, beard='full', nose=.13, slv=.95, cuff=1.4, sash='#6a5a7a', hemz=.26, neck='#8a7a9a', slit=.89, own=['bib']),
)
BEASTS = dict(fulful=dict(kind='goat', s=1., c1='#f1ebdf', c2='#3d3a44', c3='#4a4048', earL=1., earR=-.4), cat=dict(kind='cat', s=.42, c1='#e09a4a', c2='#b9662f', c3='#f6ead6'), cat2=dict(kind='cat', s=.42, c1='#8f97a6', c2='#5b6476', c3='#f1ebdf'))

def small():
    """Gull, flying fish, basket pile, tea tray and the star's cage: single objects."""
    out = []
    def ob(n): o = Geo(n); out.append(o); return o
    o = ob('gull'); o.lathe([(.01, -.34), (.07, -.24), (.11, 0), (.08, .2), (.075, .28), (.01, .36)], WHITE, 9); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], -V[:, 2], V[:, 1]]; o.lathe([(.022, 0), (.004, .1)], C('#eab03a'), 6); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], -.33 - V[:, 2], V[:, 1]]; o.add([(-.03, .25, 0), (.03, .25, 0), (.1, .5, 0), (-.1, .5, 0)], [(0, 1, 2, 3)], C('#5b6476'))
    for s, n in ((1, 'gullL'), (-1, 'gullR')): o = ob(n); o.add([(0, -.13, 0), (s * .38, -.17, .03), (s * .78, -.02, 0), (s * .40, .10, .02), (0, .15, 0)], [(0, 1, 3, 4), (1, 2, 3)] if s > 0 else [(4, 3, 1, 0), (3, 2, 1)], np.array([WHITE, WHITE, C('#5b6476'), C('#c9d3da'), C('#e4e9ec')]), var=0, blotch=0)
    o = ob('fish'); o.lathe([(.005, -.22), (.05, -.1), (.055, .02), (.035, .14), (.012, .2)], np.array([C('#e8f0f0'), C('#7fb6c4'), C('#4f93ad'), C('#4f93ad'), C('#3f7f9c')]), 8); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], V[:, 2], V[:, 1] * 1.3]; o.add([(0, .18, 0), (0, .32, .09), (0, .27, 0), (0, .32, -.09)], [(0, 1, 2), (0, 2, 3)], C('#3f7f9c')); [o.add([(s * .03, -.06, .02), (s * .30, .02, .09), (s * .22, .10, .06), (s * .03, .03, .02)], [(0, 1, 2, 3)], C('#cfe8ee')) for s in (-1, 1)]
    o = ob('baskets'); seed(3)
    for i in range(6): basket(o, .03 * math.sin(i * 2.2), .03 * math.cos(i * 1.7), i * .27, .34 - .012 * i, .28, pick([C('#e8892f'), C('#c23a44'), None]) if i == 5 else None, mix(PALEW, WOOD, .12 * (i % 3)))
    o = ob('tray'); o.lathe([(.01, 0), (.26, 0), (.29, .03), (.27, .03), (.25, .012), (.01, .012)], C('#e6c05a'), 16); o.lathe([(.05, 0), (.085, .05), (.07, .12), (.03, .16), (.015, .2)], C('#d9a83c'), 9, (.02, .03, .015)); [o.lathe([(.022, 0), (.032, .07)], C('#b5522e'), 7, (.15 * math.cos(a), .15 * math.sin(a), .015)) for a in (0, 1.3, 2.7, 4.1, 5.2)]
    o = ob('bread'); o.lathe([(.01, .05), (.15, .045), (.185, .02), (.17, 0), (.01, 0)][::-1], np.array([C('#b9713c'), C('#c98548'), C('#e0a860'), C('#edc07c'), C('#f0ca8c')]), 14)
    o = ob('map'); o.grid(lambda u, v: [(u - .5) * .62, .02 * math.sin(u * 7), (v - .5) * .42 + .012 * math.sin(u * 19)], 14, 8, lambda u, v: mix(C('#ecd9a8'), C('#c9a56a'), float(smooth(.36, .5, max(abs(u - .5), abs(v - .5))))), var=0)
    o = ob('handlamp'); lantern(o, 0, 0, -.52, 1.5, cord=0); o.tube([(.0, -.0, .0), (.07, 0, -.05), (.05, 0, -.10), (0, 0, -.0)][:1] + [(.07 * math.sin(q), 0, -.045 + .05 * math.cos(q)) for q in np.linspace(0, TAU, 12)], .009, SAFF, 5)
    return out

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'look':
    for n in sys.argv[2:]:
        reset(); seed(5); rig(person(n, CAST[n])); h = CAST[n]['h']
        for v, e in (('front', (.6, -5, h * .7)), ('side', (5, -.3, h * .7)), ('back', (-.6, 5, h * .75))): look(shots() + f'{n}_{v}.png', e, (0, 0, h * .56), 60, (520, 760))
elif __name__ == '__main__':
    reset(); t = time.time(); obs = []
    for n, p in CAST.items(): seed(5); obs += rig(person(n, p))
    for n, p in BEASTS.items(): seed(5); obs += rig(beast(n, p))
    export('people', obs); reset(); seed(5); obs = [to_object(o) for o in small()]; export('small', obs, {}); print('  done', round(time.time() - t, 1), 's')
