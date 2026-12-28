"""Qandil, whose name means a lantern. He came in a bottle and would sooner stay in it. Made like everybody else in town, only
rounder, lit from the inside, and with one curl that goes up the way smoke does when nobody opens a door. The slippers are his."""
from people import *
HE = dict(round=.240, h=1.50, head=.196, leg=.335, sw=.136, hw=.136, belly=.5, armw=1.16, skin='#f2b060', top='#6351a0', bot='#f2b060', trim='#eab03a', fit='tunic', hemz=.165, pants=.66, style='bald', nose=.165, nosered=.30, slv=.93, cuff=1.5, wide=1.02, shoe='#c8343c')

def qandil():
    g = person('qandil', HE); h, hd, B = HE['h'], HE['head'], g.B; red, gold, smoke = C('#c8343c'), C('#eab03a'), C('#fbf5ea'); hc = B['head'][1] + V3(0, -.01, hd * .85)
    for s, k in ((1, 'L'), (-1, 'R')):                                                         # curled at the toe, and turned down at the heel, because he has only ever put them on in a hurry
        x, y, _ = B['foot' + k][1]; g.cur = {'foot' + k: 1.}; fl = .105 * h
        X = lambda q: x + s * q * fl                                                             # (and he stands like a duck)
        g.loft([(V3(X(a), y - fl * b, z * h), V3(w * h, 0, 0), V3(0, 0, t * h), g.cur) for a, b, z, w, t in ((-.02, -.40, .030, .012, .016), (-.01, -.30, .034, .034, .030), (.02, .05, .036, .043, .034), (.08, .50, .033, .047, .031), (.16, .92, .030, .040, .028), (.20, 1.16, .032, .026, .024))], red, 12)
        g.tube([(X(.18), y - fl * 1.04, .032 * h), (X(.22), y - fl * 1.36, .042 * h), (X(.26), y - fl * 1.58, .074 * h), (X(.26), y - fl * 1.54, .112 * h), (X(.23), y - fl * 1.30, .126 * h), (X(.21), y - fl * 1.16, .106 * h)], [.026 * h, .024 * h, .020 * h, .016 * h, .011 * h, .004 * h], red, 8)
        g.tube([(X(.02) + .036 * h * math.cos(a), y + .002 * h + .040 * h * math.sin(a), .066 * h) for a in np.linspace(0, TAU, 15)], .0095 * h, gold, 6, cap=False)
    g.cur = {'head': 1.}; on = lambda a, z, out: hc + V3(1.02 * a, -math.sqrt(max(0, 1 - a * a - z * z)) * .97, z) * hd * out
    for s in (-1, 1): g.lock([on(s * .01, -.33, 1.08), on(s * .20, -.38, 1.17), on(s * .48, -.50, 1.17), hc + V3(s * .86, -.88, -.46) * hd, hc + V3(s * 1.10, -.80, -.18) * hd, hc + V3(s * 1.04, -.80, .06) * hd, hc + V3(s * .88, -.86, .04) * hd], [.10 * hd, .175 * hd, .185 * hd, .15 * hd, .10 * hd, .065 * hd, .012 * hd], smoke, .62, 8)      # a moustache out of the same chimney
    # the curl: three bones, so that it can have opinions of its own
    P = [hc + V3(*q) * hd for q in ((0, .10, .90), (.02, .22, 1.34), (.16, .30, 1.74), (.10, .22, 2.06), (-.14, .04, 2.14), (-.24, -.12, 1.98), (-.14, -.20, 1.82))]
    for i, j in enumerate((0, 1, 2)): B[f'curl{i}'] = ('head' if i == 0 else f'curl{i - 1}', P[j])
    n = 26; q = np.linspace(0, 1, n); D = np.array(P); t = q * (len(P) - 1); K = np.array([[np.interp(a, range(len(P)), D[:, k]) for k in range(3)] for a in t])
    for _ in range(3): K[1:-1] = (K[:-2] + 2 * K[1:-1] + K[2:]) / 4
    T = np.gradient(K, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); R_ = []; W_ = np.interp(q, [0, .12, .35, .6, .85, 1], [.30, .27, .22, .165, .10, .015]) * hd; up = V3(0, 1, 0)
    def ww(a): a *= 2.4; i = min(2, int(a)); f = a - i; return {f'curl{i}': 1 - f, f'curl{min(2, i + 1)}': f} if i < 2 else {'curl2': 1.}
    for i in range(n): u = np.cross(T[i], up); u /= np.linalg.norm(u) + 1e-9; v = np.cross(u, T[i]); up = v; R_.append((K[i], u * W_[i], v * W_[i], {'head': 1.} if i == 0 else ww(q[i])))
    g.loft(R_, smoke, 10); g.cur = {'head': 1.}; g.tube([hc + V3(.30 * math.cos(a), .10 + .30 * math.sin(a), .955 - .03 * math.sin(a)) * hd for a in np.linspace(0, TAU, 17)], .055 * hd, gold, 6, cap=False)      # held in a ring, like a lamp's chimney
    return g

if __name__ == '__main__':
    reset(); seed(5); g = qandil(); obs = rig(g, .2)
    if '-look' in sys.argv:
        obs[2].hide_render = True; h = HE['h']
        for v, e in (('front', (.6, -5, h * .75)), ('side', (5, -.3, h * .7)), ('back', (-.6, 5, h * .8))): look(shots() + f'qandil_{v}.png', e, (0, 0, h * .60), 58, (520, 760))
    else: export('qandil', obs, {})
