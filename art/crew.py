"""The crew of the Chickpea, who have been at sea for forty years, in a manner of speaking.

A captain, a mate, two who were taken on to tell north from south, a cook, and somebody who was born aboard and is called Wave.
They're the colours of where they live: sand, rust, straw. The only blue thing for miles is the captain's coat."""
from people import *
D_ = D
OLIVE, STRAW, RUST = '#93935a', '#e6d3a4', '#b8583a'
ONE = dict(
    dalil=dict(h=2.02, head=.158, leg=.485, sw=.104, hw=.078, skin=SK[2], hair='#e9e4dc', top='#3f78a4', bot='#efe2c4', trim='#efe2c4', shirt='#f6eedd', fit='coat', style='great', band='#f3ead6', band2='#3f78a4', tash=2.3, nose=.215, jaw=-.03, sash='#d9a43c', flare=.5, slv=1., cuff=1.7, roll='#efe2c4', armw=.92, shoe='#6a4636', hemz=.12, plain=1),
    marsa=dict(h=1.74, head=.156, leg=.43, sw=.152, hw=.128, belly=.35, armw=1.55, skin=SK[4], hair='#2b2229', top='#c8693c', bot='#8a4a34', trim='#f0dcb0', fit='robe', style='scarf', band='#f0dcb0', fringe='#2b2229', hoop=1, nose=.12, slv=.50, roll='#f0dcb0', cuff=1.1, flare=.42, sash='#6d7a4a', sashz=.24, wide=1.0),
    shimal=dict(h=1.98, head=.150, leg=.50, sw=.086, hw=.062, skin=SK[2], hair='#5a4038', top=OLIVE, bot=STRAW, trim=STRAW, fit='tunic', hemz=.27, style='wrap', band=STRAW, band2=RUST, tash=.7, nose=.20, slv=.84, armw=.8, sash=RUST, jaw=-.04),
    janub=dict(round=.225, h=1.28, head=.178, leg=.33, sw=.128, hw=.124, belly=.55, skin=SK[2], hair='#5a4038', top=OLIVE, bot=STRAW, trim=STRAW, fit='tunic', hemz=.20, style='wrap', band=STRAW, band2=RUST, tash=.7, nose=.17, slv=.84, armw=1.05, sash=RUST, wide=1.03),
    adas=dict(round=.232, h=1.54, head=.166, leg=.38, sw=.130, hw=.132, belly=.9, fat=1.06, skin=SK[1], hair='#3a2a2c', top='#f0e4cc', bot='#a4703c', trim='#dd8a3a', shirt='#f6eedd', fit='tunic', hemz=.24, style='cap', band='#dd8a3a', band2='#f0e4cc', tash=1.7, nose=.15, nosered=.6, slv=.60, armw=1.2, sash='#dd8a3a', wide=1.02),
    mawja=dict(h=1.10, head=.170, leg=.37, sw=.104, hw=.082, skin=SK[4], hair='#33241f', top='#f3e6c4', bot='#c88a4a', trim='#c88a4a', fit='tunic', style='short', line=.50, child=True, nose=.070, slv=.72, hemz=.18, sash='#c88a4a', shoe=None))
for q in ONE.values(): q.get('shoe', 1) is None and q.pop('shoe')

def wave(s):
    """Hair that is always just about to break."""
    hd, hc = s.hd, s.hc; c = C(s.p['hair']); H_ = lambda *q: hc + V3(*q) * hd
    for x, k in ((-.62, .86), (-.24, 1.04), (.20, 1.0), (.60, .84)): s.tress([H_(x, -.50, .72), H_(x * 1.05, -.10, 1.16 * k), H_(x * 1.15, .55, 1.20 * k), H_(x * 1.25, 1.18 * k, .62), H_(x * 1.25, 1.36 * k, -.10), H_(x * 1.2, 1.62 * k, -.52), H_(x * 1.1, 1.98 * k, -.36)], (.16, .34, .42, .40, .33, .22, .015), c, .55, 10, 16, .6, (.2, .86, .2))
    for sd in (-1, 1): s.tress([H_(sd * .70, -.42, .62), H_(sd * 1.02, .10, .58), H_(sd * 1.12, .66, .16), H_(sd * 1.14, .86, -.48), H_(sd * 1.26, 1.08, -.86), H_(sd * 1.44, 1.32, -.72)], (.12, .30, .36, .30, .19, .015), c, .55, 9, 14, .6, (.2, .86, sd * .2))

def make(n):
    seed(11); p = ONE[n]; g = person(n, p)
    if n == 'mawja': g.cur = {'head': 1.}; wave(g.fig)
    return g

if __name__ == '__main__':
    reset(); seed(11); names = [a for a in sys.argv[1:] if a[0] != '-'] or list(ONE); obs = []
    for i, n in enumerate(names):
        o = both(make, n); obs += o
        if '-look' in sys.argv: o[2].hide_render = True; [setattr(q, 'location', ((i - (len(names) - 1) / 2) * 1.05, 0, 0)) for q in o if q.parent is None]
    if '-look' in sys.argv:
        w = len(names) * 1.05
        for v, e in (('front', (.5, -20, 1.6)), ('side', (20, -6, 1.6)), ('back', (-3, 20, 2.2))): look(shots() + f'crew_{v}.jpg', e, (0, 0, 1.0), 36 * 20 / w, (1500, 560), samples=16)
    else: export('crew', obs, {})
