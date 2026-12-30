"""The people who live on him (hush.py), and have been keeping their voices down.

Three children, two of the watch, the old woman who lends you slippers, and four neighbours. Plain, like everybody at home. The watch don't look for
you, they listen: each of them has a long tin horn to do it with (hush.py)."""
from people import *
D_ = D
NIGHT, NIGHT2, FELT = '#4f5a86', '#39426a', '#b8504a'
ONE = dict(
    nagham=dict(h=1.24, head=.160, leg=.42, sw=.100, hw=.074, skin=SK[2], hair='#33262c', top='#dca72f', bot='#4f6f96', trim='#f1e7d3', fit='tunic', style='tails', band='#b8504a', child=True, nose=.075, slv=.8, sash='#b8504a', hemz=.17, shoe=FELT),
    nadim=dict(round=.218, h=1.06, head=.176, leg=.31, sw=.122, hw=.112, belly=.4, skin=SK[1], hair='#5a3527', top='#a9c6de', bot='#dfe6ea', trim='#f1e7d3', fit='tunic', style='short', line=.46, child=True, nose=.150, nosered=.95, slv=.9, hemz=.18, shoe='#d9a441', wide=1.03, armw=1.1),
    hams=dict(h=.80, head=.150, leg=.29, sw=.112, hw=.100, belly=.35, skin=SK[3], hair='#2b2229', top='#f3ead8', bot='#f3ead8', trim='#a9c6de', fit='robe', flare=.30, style='flat', child=True, nose=.058, slv=.95, cuff=1.3, wide=1.03, shoe='#5f7fa8'),
    watch=dict(h=1.98, head=.158, leg=.49, sw=.096, hw=.070, skin=SK[2], hair='#4a4250', top=NIGHT, bot=NIGHT2, trim='#c9cde0', fit='robe', flare=.30, style='cap', band='#c9cde0', band2=NIGHT2, nose=.19, tash=1.5, sash='#c9cde0', slv=.97, cuff=1.7, armw=.92, jaw=-.03, shoe='#d9cfe0'),
    count=dict(round=.235, h=1.40, head=.176, leg=.32, sw=.130, hw=.130, belly=.55, skin=SK[1], hair='#8d8a92', top=NIGHT, bot=NIGHT2, trim='#c9cde0', fit='robe', flare=.24, style='cap', band='#c9cde0', band2=NIGHT2, nose=.15, nosered=.3, tash=1.25, sash='#c9cde0', sashz=.2, slv=.95, cuff=1.5, wide=1.03, shoe='#d9cfe0'),
    sakina=dict(h=1.24, head=.166, leg=.36, lean=.10, sw=.106, hw=.108, belly=.35, skin=SK[2], hair='#eceaf0', top='#7c6a94', bot='#54466a', trim='#e6dcc8', fit='robe', style='scarf', band='#e9e2ee', fringe='#eceaf0', nose=.16, slv=.95, cuff=1.7, sash='#d9a441', shoe=FELT),
    rafiq=dict(h=1.78, head=.156, leg=.47, sw=.104, hw=.074, skin=SK[2], hair='#33262c', top='#8fb59a', bot='#efe6d2', trim='#f1e7d3', fit='tunic', style='wrap', band='#efe6d2', band2='#c98a9a', nose=.16, tash=.6, sash='#c98a9a', slv=.85, hemz=.24),
    layali=dict(h=1.58, head=.160, leg=.42, sw=.106, hw=.094, skin=SK[3], hair='#2b2229', top='#c98a9a', bot='#8f5a6e', trim='#f1e7d3', fit='robe', style='scarf', band='#f1e7d3', fringe='#2b2229', nose=.10, slv=.92, cuff=1.4, sash='#8f5a6e', flare=.36),
    umar=dict(h=1.50, head=.164, leg=.40, lean=.05, sw=.118, hw=.100, belly=.6, skin=SK[1], hair='#f0ece4', top='#e6dcc8', bot='#a58a6a', trim='#a58a6a', fit='robe', style='cap', band='#f3ede2', band2='#7f9a63', beard='full', beardc='#f0ece4', tash=.8, nose=.17, nosered=.25, slv=.95, cuff=1.4, sash='#7f9a63'),
    warda=dict(round=.232, h=1.52, head=.166, leg=.36, sw=.130, hw=.138, belly=.45, armw=1.2, skin=SK[4], hair='#2b2229', top='#e0a08a', bot='#b06a5a', trim='#f1e7d3', fit='robe', style='scarf', band='#5f7fa8', fringe='#2b2229', hoop=1, nose=.11, slv=.8, cuff=1.1, flare=.28, sash='#5f7fa8', sashz=.24, wide=1.02))

def nightcap(g, p, a='#5f9c93', b='#f3ead8'):
    """Longer than he is, nearly."""
    hd, B = p['head'], g.B; hc = B['head'][1] + V3(0, -.01, hd * .85); g.cur = {'head': 1.}; P = [hc + V3(*q) * hd for q in ((0, .02, .42), (0, .06, .86), (0, .30, 1.30), (0, .86, 1.36), (.05, 1.34, .92), (.08, 1.52, .20), (.06, 1.56, -.56))]
    for i, j in enumerate((2, 3, 4)): B[f'curl{i}'] = ('head' if i == 0 else f'curl{i - 1}', P[j])
    n = few(26, 11); q = np.linspace(0, 1, n); K = bend(P, q)
    for _ in range(2 if D_[1] else 1): K[1:-1] = (K[:-2] + 2 * K[1:-1] + K[2:]) / 4
    T = np.gradient(K, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); W = np.interp(q, [0, .10, .22, .36, .55, .8, 1], [1.10, .98, .74, .50, .33, .19, .10]) * hd; up = V3(0, 1, 0); R_ = []
    def ww(x): x = max(0, x - .30) / .70 * 3; i = min(2, int(x)); f = min(1, x - i); return {'head': 1.} if x <= 0 else {('head' if i == 0 else f'curl{i - 1}'): 1 - f, f'curl{i}': f}
    for i in range(n): u = np.cross(T[i], up); u /= np.linalg.norm(u) + 1e-9; v = np.cross(u, T[i]); up = v; R_.append((K[i], u * W[i], v * W[i], ww(q[i])))
    e = max(1, round((n - 1) * .10)); [g.loft(R_[i0:i1 + 1], C(c), few(16, 7), cap=(False, i1 == n - 1)) for i0, i1, c in ((0, e, b), (e, n - 1, a))]
    for s, i0, i1 in ((.9, .16, .46), (-.7, .20, .40), (.3, .58, .80)): j = range(int(i0 * n), int(i1 * n)); N = [unit(R_[i][1] * math.sin(s) + R_[i][2] * math.cos(s)) for i in j]; D_[1] and len(j) > 2 and g.stroke([R_[i][0] + (R_[i][1] * math.sin(s) + R_[i][2] * math.cos(s)) for i in j], N, ww(q[j[len(j) // 2]]), .75, 'both')
    g.cur = {'curl2': 1.}; g.orb(P[-1] + V3(0, 0, -.12 * hd), .25 * hd, C(b), 11, 8); g.cur = {'head': 1.}; g.tube([hc + V3(1.10 * math.cos(x), .02 + 1.10 * math.sin(x), .40) * hd for x in np.linspace(0, TAU, few(25, 13))], .10 * hd, C(b), few(8, 5), cap=False)

def drum(g, p):
    """She has had it since she was six. She has never found out what it sounds like."""
    h, B = p['h'], g.B; c = B['chest'][1] + V3(0, .150 * h, -.02 * h); g.cur = {'chest': 1.}; r, w = .098 * h, .115 * h; a, b = C('#f1e7d3'), C('#8a5a3c')
    with g.at(*c, rx=math.pi / 2 - .12, ry=0): g.lathe([(.001, -w / 2 - .02 * h), (r * .7, -w / 2 - .018 * h), (r * 1.03, -w / 2), (r * 1.10, -w * .1), (r * 1.10, w * .1), (r * 1.03, w / 2), (r * .7, w / 2 + .018 * h), (.001, w / 2 + .02 * h)], a, few(18, 9)); [g.lathe([(r * 1.09, q - .006 * h), (r * 1.15, q), (r * 1.09, q + .006 * h)], b, few(18, 9)) for q in (-w * .28, w * .28)]
    g.tube([c + V3(.075 * h, -.02 * h, .06 * h), B['chest'][1] + V3(.07 * h, -.02 * h, .115 * h), B['chest'][1] + V3(.045 * h, -.088 * h, .05 * h), B['chest'][1] + V3(-.02 * h, -.098 * h, -.04 * h), B['chest'][1] + V3(-.085 * h, -.05 * h, -.11 * h), c + V3(-.09 * h, -.03 * h, -.05 * h)], .010 * h, b, 5)

def make(n):
    seed(11); p = ONE[n]; g = person(n, p)
    if n == 'hams': nightcap(g, p)
    if n == 'nagham': drum(g, p)
    return g

if __name__ == '__main__':
    reset(); seed(11); names = [a for a in sys.argv[1:] if a[0] != '-'] or list(ONE); obs = []
    for i, n in enumerate(names):
        o = both(make, n); obs += o
        if '-look' in sys.argv: o[2].hide_render = True; [setattr(q, 'location', ((i - (len(names) - 1) / 2) * .95, 0, 0)) for q in o if q.parent is None]
    if '-look' in sys.argv:
        w = len(names) * .95
        for v, e in (('front', (.5, -20, 1.6)), ('side', (20, -6, 1.6)), ('back', (-3, 20, 2.2))): look(shots() + f'hushed_{v}.jpg', e, (0, 0, .95), 36 * 20 / w * (1 if v != 'side' else 1), (1500, 420) if v != 'side' else (1500, 420), samples=16)
    else: export('hushed', obs, {})
