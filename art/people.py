"""Everybody. One skeleton for all the people, one for the four-legged. Flat cel colours; faces are
left blank here because the game draws them live, so they can blink, talk and be appalled.

People face south (-y). Bones are plain; the game bends them by hand-written acting.
"""
from kit import *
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
def person(name, p):
    g = Skin(name); h = p['h']; hd = p.get('head', .15); leg = p.get('leg', .46) * h; sw = p.get('sw', .115) * h; hw = p.get('hw', .085) * h; zn = h - 2 * hd * .97; belly = p.get('belly', 0); skin = C(p['skin']); hair = C(p.get('hair') or '#2b2636'); top, bot, trim = C(p['top']), C(p['bot']), C(p['trim']); child = p.get('child', False); fat = p.get('fat', 1.); rd = p.get('round', 0)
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
        peg = p.get('peg') == k
        if peg: g.loft([(V3(kn[0], kn[1], z), V3(r * h, 0, 0), V3(0, r * h, 0), {'shin' + k: 1.}) for z, r in ((0, .017), (.02 * h, .021), (leg * .30, .024), (leg * .46, .033), (leg * .56, .040))], C('#a9764a'), 10)
        else: g.loft([(c0 + [0, .026 * h, .026 * h], V3(fw * .5, 0, 0), V3(0, .008 * h, .016 * h), foot), (c0 + [0, .012 * h, .026 * h], V3(fw * .92, 0, 0), V3(0, 0, .026 * h), foot), (c0 + [0, -.03 * h, .023 * h], V3(fw, 0, 0), V3(0, 0, .024 * h), foot), (c0 + [0, -.065 * h, .019 * h], V3(fw * 1.06, 0, 0), V3(0, 0, .02 * h), foot), (c0 + [0, -fl * .93, .017 * h], V3(fw * .72, 0, 0), V3(0, 0, .014 * h), foot), (c0 + [0, -fl, .017 * h], V3(fw * .3, 0, 0), V3(0, 0, .007 * h), foot)], sc, 10)
        if not peg: g.limb(an + [0, 0, -.012 * h], an + [0, 0, .075 * h], [.027 * h, .024 * h, .026 * h], skin if not p.get('boots') else sc, foot, {'shin' + k: 1.}, 9)
        wt, ws_ = {'thigh' + k: 1.}, {'shin' + k: 1.}; pw = p.get('pants', 1.) * min(1.12, max(.62, hw / (.088 * h))) * {'robe': .74, 'coat': .86, 'tunic': .84}.get(p['fit'], 1.)
        zz = [leg + .012 * h, leg * .86, leg * .70, leg * .53, leg * .38, leg * .25, .088 * h, .070 * h]; rr = [.066, .074, .070, .062, .062, .064, .046, .034]; R_ = []
        if p['fit'] in ('tunic', 'robe'):                                                     # legs stay inside the cloth when they swing; below the hem they are as wide as they like
            tl, ff = (p.get('hemz', .30) * h, .32) if p['fit'] == 'tunic' else (0., p.get('flare', .55))
            if tl: zz, rr = zip(*sorted(list(zip(zz, rr)) + [(tl - .012 * h, float(np.interp(tl - .012 * h, zz[::-1], rr[::-1])))], reverse=True))
            else: zz, rr = zip(*[(z, r) for z, r in zip(zz, rr) if z < leg * .5])                # nobody sees a knee under a robe, so there isn’t one
            def slim(z, r): lim = hw * .93 * (1 + ff * max(0, (leg * 1.05 - z) / leg) ** .8); return r if z < tl - .02 * h else min(r, max(.028 * h, lim - .66 * hw) / (h * pw), lim * .80 / (h * pw))
            rr = [slim(z, r) for z, r in zip(zz, rr)]
        if peg: zz, rr = zip(*([(z, r) for z, r in zip(zz, rr) if z > leg * .52] + [(leg * .50, .052)]))        # trouser rolled up over it, as he likes it seen
        for z, r in zip(zz[::-1], rr[::-1]): f = (z - an[2]) / (t[2] - an[2]); c = np.array([np.interp(z, [an[2], kn[2], t[2]], [an[0], kn[0], t[0]]), np.interp(z, [an[2], kn[2], t[2]], [an[1], kn[1], 0]), z]); wv = mixw(ws_, wt, float(smooth(kn[2] - .06 * h, kn[2] + .06 * h, z))); wv = mixw(wv, hips, .6 * float(smooth(leg * .84, leg, z))); R_.append((c, V3(r * h * pw, 0, 0), V3(0, r * h * pw, 0), wv))
        g.loft(R_, bot, 12)
    # ---- the trunk
    def sect(z):                                                                              # half width, half depth, centre-y of the bare body at height z
        t = (z - leg) / (zn - leg); w = np.interp(t, [-.12, 0, .22, .5, .78, .93, 1.0], [hw * 1.02, hw * 1.1, hw * (1.0 + belly * .5), sw * .92 * (1 + belly * .25), sw * 1.0, sw * .62, .034 * h]); d = np.interp(t, [-.12, 0, .22, .5, .78, .93, 1.0], [hw * .82, hw * .86, hw * (.84 + belly * .9), sw * .74 * (1 + belly * .7), sw * .62, sw * .46, .034 * h]); y = -lean * float(np.interp(t, [0, .28, .6, .97], [0, .25, .6, 1.])) - belly * hw * .32 * math.exp(-((t - .28) / .26) ** 2)
        if rd: q = (t - .36) / (.66 if t > .36 else .62); e = math.sqrt(max(0, 1 - q * q)); e = max(e, 1 - .10 * min(1, -q)) if q < 0 and p['fit'] in ('robe', 'tunic') else e; w, d, y = max(w * fat, rd * h * e), max(d * fat, rd * h * .98 * e), -lean * float(np.interp(t, [0, .28, .6, .97], [0, .25, .6, 1.])) - rd * h * .20 * e; return w, d, y
        return w * fat, d * fat, y
    def wz(z): t = (z - leg) / (zn - leg); w = mixw(hips, spine, float(smooth(.05, .32, t))); return mixw(w, chest, float(smooth(.4, .66, t)))
    Zs = [leg - .02 * h] + [zs(t) for t in (.08, .22, .36, .5, .64, .78, .87, .94, 1.0)]
    shirt = C(p.get('shirt', p['top'])); g.loft([((0, sect(z)[2], z), V3(sect(z)[0] * .95, 0, 0), V3(0, sect(z)[1] * .95, 0), wz(z)) for z in Zs], shirt, 18)
    g.limb(V3(0, -lean * .97, zn - .035 * h), V3(0, -lean * 1.08, zn + hd * .45), [.036 * h, .031 * h, .031 * h], skin, {'neck': 1.}, {'head': 1.}, 10)
    def legw(x, z, lo):                                                                       # skirts follow the legs
        k = float(smooth(leg, lo if p['fit'] != 'robe' else leg * .42, z)); q = float(smooth(-hw * .7, hw * .7, x)); w = mixw(hips, {'thighL': q, 'thighR': 1 - q}, k * (.85 if p['fit'] != 'robe' else .94)); kz = J['lL'][1][2]
        if p['fit'] == 'robe': s_ = float(smooth(kz + .075 * h, kz - .075 * h, z)); w = {'hips': w['hips'] * (1 - s_), **{b_ + k_: v * u for k_, v in (('L', w['thighL']), ('R', w['thighR'])) for b_, u in (('thigh', 1 - s_), ('shin', s_ * (1 + w['hips'] / max(1e-6, 1 - w['hips']))))}}      # and below the knee they hang from it, or sitting down would be a different sort of picture
        return w
    def drape(lo, flare, col, gap=0., topz=.90, inner=None, pad=1.08, hem=None, seg=30, wav=.03, n=7):
        """Coat, robe or skirt: a double-walled cloth hung on the trunk, open at the front if gap > 0."""
        zz = [zs(t) for t in np.linspace(topz, .08, 6)] + [leg - (leg - lo) * t for t in np.linspace(.06, 1 if hem is None else 1 - .028 * h / (leg - lo), n)] + ([lo] if hem is not None else []); Z_ = zz; fit = p['fit']; a0, a1 = -math.pi / 2 + gap, 1.5 * math.pi - gap; full = gap == 0; ns = seg if full else seg + 1; A = a0 + (a1 - a0) * np.arange(ns) / seg
        for wall, k, cc in ((1, pad, col), (0, pad - .11, col if inner is None else inner)):
            vs, ws, cs = [], [], []
            zz = [z for z in Z_ if wall or fit != 'robe' or z < leg * .40]                         # a lining only where you could ever see one: higher up it comes through at the knee
            for i, z in enumerate(zz):
                w, d, y = sect(max(z, leg - .02 * h)); f = 1 + flare * max(0, (leg * 1.05 - z) / leg) ** .8; ww, dd = w * k * f, max(d * k * f, d * k)
                for a in A: r = 1 + wav * math.sin(a * 7 + .8) * float(smooth(leg * 1.1, lo, z)); x_ = ww * math.cos(a) * r; vs.append((x_, y + dd * math.sin(a) * r, z)); ws.append(wz(z) if z > leg else legw(x_, z, lo)); cs.append(hem if hem is not None and i >= len(zz) - 2 and wall and z < lo + .03 * h else cc)
            m = len(zz); cut = m - 2 if hem is not None and wall else m - 1
            for r0, r1, kc in ((0, cut, cc), (cut, m - 1, hem)):
                if r1 <= r0: continue
                f = [(i * ns + j, (i + 1) * ns + j, (i + 1) * ns + (j + 1) % ns, i * ns + (j + 1) % ns) for i in range(r1 - r0) for j in range(seg)]; g.add(vs[r0 * ns:(r1 + 1) * ns], f if wall else [q[::-1] for q in f], kc, w=ws[r0 * ns:(r1 + 1) * ns])
        if not full:                                                                          # the front edges, turned over
            for a in (a0, a1): e = []; [e.append(((sect(max(z, leg - .02 * h))[0] * (pad - .05) * (1 + flare * max(0, (leg * 1.05 - z) / leg) ** .8) * math.cos(a), sect(max(z, leg - .02 * h))[2] + sect(max(z, leg - .02 * h))[1] * (pad - .05) * (1 + flare * max(0, (leg * 1.05 - z) / leg) ** .8) * math.sin(a), z), V3(.012 * h, 0, 0), V3(0, .010 * h, 0), wz(z) if z > leg else legw(math.cos(a) * w, z, lo))) for z in zz[::-1]]; g.loft(e, trim, 6)
    fit = p['fit']
    if fit == 'coat': drape(p.get('hemz', .22) * h, .72, top, gap=.50, inner=trim, pad=1.24)
    elif fit == 'robe': drape(.062 * h, p.get('flare', .55), top, pad=1.1, hem=trim)
    elif fit == 'tunic': drape(p.get('hemz', .30) * h, .32, top, pad=1.1, hem=trim)
    elif fit == 'vest': drape(leg * .97, .1, top, gap=.55, topz=.88, inner=trim, pad=1.1, n=3)
    if p.get('apron') and rd:                                                                  # tied over the top of it, hanging down the front like a flag on a hill
        ac = C(p['apron']); V_, W_ = [], []
        for q in np.linspace(0, 1, 11):
            z = .20 * h + (zs(.60) - .20 * h) * q; w_, d_, y_ = sect(max(z, leg - .02 * h)); f_ = 1 + .32 * max(0, (leg * 1.05 - z) / leg) ** .8
            for x in np.linspace(-1, 1, 11): a = -math.pi / 2 + x * (.86 - .30 * float(smooth(.55, 1, q))); V_.append((w_ * 1.17 * f_ * math.cos(a), y_ + d_ * 1.17 * f_ * math.sin(a), z)); W_.append(wz(z) if z > leg else legw(w_ * math.cos(a), z, .2 * h))
        g.add(V_, [(i * 11 + j, i * 11 + j + 1, (i + 1) * 11 + j + 1, (i + 1) * 11 + j) for i in range(10) for j in range(10)], ac, w=W_)
    elif p.get('apron'): ac = C(p['apron']); w_, d_, y_ = sect(leg); g.add([(x * w_ * 1.05 * (1 + .25 * (1 - q)), y_ - d_ * (1.22 + belly * .55) * (1 - .18 * x * x) - .02 - .03 * (1 - q), .2 * h + (zs(.24) - .2 * h) * q) for q in np.linspace(0, 1, 7) for x in np.linspace(-.8, .8, 7)], [(i * 7 + j, i * 7 + j + 1, (i + 1) * 7 + j + 1, (i + 1) * 7 + j) for i in range(6) for j in range(6)], ac, w=[legw(x * w_, .2 * h + (zs(.24) - .2 * h) * q, .2 * h) if q < .6 else wz(.2 * h + (zs(.24) - .2 * h) * q) for q in np.linspace(0, 1, 7) for x in np.linspace(-.8, .8, 7)])
    if p.get('sash'):
        sc = C(p['sash']); z0 = zs(p.get('sashz', .17)); k = 1.115 if rd else 1.17 if fit in ('robe', 'tunic') else .94 if fit == 'vest' else 1.04; w, d, y = sect(z0); tk = .021 * h; g.loft([((0, y, z0 - tk), V3(w * k, 0, 0), V3(0, d * k, 0), wz(z0)), ((0, y, z0 - tk * .5), V3(w * k * 1.05, 0, 0), V3(0, d * k * 1.06, 0), wz(z0)), ((0, y, z0 + tk * .5), V3(w * k * 1.05, 0, 0), V3(0, d * k * 1.06, 0), wz(z0)), ((0, y, z0 + tk), V3(w * k, 0, 0), V3(0, d * k, 0), wz(z0))], sc, 18)
        fy = y - d * k * 1.08
        with g.on(hips=1.): g.blob((.026 * h, fy, z0), (.021 * h, .016 * h, .018 * h), sc, 1, 0); g.lock([(.026 * h, fy - .004, z0), (.036 * h, fy - .016, z0 - .06 * h), (.040 * h, fy - .008, z0 - .13 * h)], [.012 * h, .019 * h, .022 * h], sc, .35)
    # ---- arms and hands
    slv = C(p.get('sleeve', p['top'])); full = p.get('slv', 1.)
    for s, k in ((1, 'L'), (-1, 'R')):
        a, e, wr, tip, d = J[k]; wa, wf, wh = {'arm' + k: 1.}, {'fore' + k: 1.}, {'hand' + k: 1.}; sh = a - d * .022 * h + [-s * .026 * h, 0, .004 * h]; ln = ua + fa; end = wr if full == 1 else a + d * ln * full; ra = .037 * h * p.get('armw', 1.)
        st = min(ln - .05 * h, ln * full - .045 * h)                                                          # bare arm only where the sleeve ends: skin must not show through cloth
        if st > ua * .98: g.limb(a + d * st, wr + d * .012 * h, [ra * .66, ra * .66, ra * .62, ra * .56], skin, wf, None, 9)
        else: g.limb(a + d * .07 * h, wr + d * .012 * h, [ra * .78, ra * .8, ra * .72, ra * .74, ra * .66, ra * .56], skin, wa, wf, 9, bend=(ua - .07 * h) / (ln - .058 * h))
        fl = p.get('cuff', 1.25); ts = np.array([0, .09, .24, .45, .6, .8, 1.]); g.limb(sh, end, np.array([.42, .92, 1.08, 1.06, 1.08, 1.08 * (1 + (fl - 1) * .5), 1.02 * fl]) * ra * (1.10 if fit == 'coat' else .98), slv, mixw(wa, chest, .25), wf, 12, bend=min(.98, (ua + .03 * h) / (np.linalg.norm(end - sh))), ts=ts, cap=(True, False))      # open at the end: you can see a little way up it
        if p.get('roll'): rc = C(p['roll']); q = [end - d * .034 * h, end - d * .026 * h, end + d * .008 * h, end + d * .016 * h]; g.limb(q[0], q[3], [ra * 1.3 * fl, ra * 1.55 * fl, ra * 1.55 * fl, ra * 1.25 * fl], rc, wf if full > .75 else wa, None, 12, cap=(True, False))
        side = np.cross(d, V3(0, -1, 0)); fwd = V3(0, -1, 0); hs = .034 * h * (1.12 if child else 1)                                                   # palm faces the thigh
        g.loft([(wr - d * .008 * h, side * hs * .36 * 1, fwd * hs * .55 * 1, wh)[:4] if False else (wr - d * .008 * h, fwd * hs * .55, side * hs * .36, wh), (wr + d * hs * .5, fwd * hs * .86, side * hs * .46, wh), (wr + d * hs * 1.15, fwd * hs * .88, side * hs * .42, wh), (wr + d * hs * 1.45, fwd * hs * .74, side * hs * .3, wh)], skin, 9)
        for i, (o, l_) in enumerate(((-.60, .72), (-.2, .9), (.2, .92), (.6, .8))): b0 = wr + d * hs * 1.25 + fwd * hs * -o * .9; g.limb(b0, b0 + d * hs * l_ * 1.05 - side * s * 0 + V3(-s * .12 * hs, 0, 0), [hs * .235, hs * .225, hs * .2, hs * .1], skin, wh, None, 6)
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
            A_ = np.linspace(0, TAU, 27)[:-1]; R_ = []; ry = .80; rz = 1.0
            for t, (yy, rx, rz_, zc) in enumerate(((-.62, .80, .92, .06), (-.70, .93, 1.06, .05), (-.40, 1.08, 1.17, .04), (0, 1.15, 1.20, .02), (.5, 1.04, 1.10, -.02), (.95, .66, .78, -.05), (1.16, .16, .22, -.06))): R_.append((hc + V3(0, yy, zc) * hd, V3(rx * hd, 0, 0), V3(0, .12 * hd * (yy < 0), rz_ * hd), hm))
            g.loft([(c, u, -v, w) for c, u, v, w in R_], sc, 26, cap=(False, True)) if False else g.loft([(c, -u, v, w) for c, u, v, w in R_], sc, 26, cap=(False, True))
            w, d, y = sect(zs(.80)); g.loft([((0, y, zs(.74)), V3(w * 1.24, 0, 0), V3(0, d * 1.4, 0), chest), ((0, y, zs(.90)), V3(w * 1.05, 0, 0), V3(0, d * 1.3, 0), chest), ((0, y - .01, zn + hd * .1), V3(hd * .86, 0, 0), V3(0, hd * .84, 0), mixw(chest, hm, .6)), ((0, hc[1] + .02, zn + hd * .55), V3(hd * .8, 0, 0), V3(0, hd * .74, 0), hm)], mix(sc, C('#3a3050'), .10), 22, cap=(False, False))
            g.lock([V3(.4 * hd, y - d * 1.2, zs(.92)), V3(.1 * hd, y - d * 1.5, zs(.78)), V3(-.3 * hd, y - d * 1.45, zs(.58))], [.2 * hd, .34 * hd, .2 * hd], sc, .3, ws=[chest])
        elif st == 'great':                                                                   # a turban with its own weather: three fat coils, a brooch, a plume, a tail down the back
            cap_(.30, 1.05, hair, -.5); b1, b2 = C(p['band']), C(p['band2']); ring = lambda z, k: (hc + V3(0, .06, z) * hd, V3(wide * k * hd, 0, 0), V3(0, k * hd, 0), hm); g.loft([ring(.40, 1.02), ring(.9, 1.12), ring(1.4, .92), ring(1.74, .52), ring(1.82, .12)], b2, 20)
            for i, (z, k, tilt, r) in enumerate(((.52, 1.06, .13, .27), (.86, 1.24, -.16, .31), (1.24, 1.10, .14, .29))): g.tube([hc + V3(wide * k * math.cos(q), .06 + k * math.sin(q), z + tilt * math.cos(q) + .05 * math.sin(q * 2 + i)) * hd for q in np.linspace(math.pi / 2 - .12, math.pi / 2 + TAU + .12, 31)], r * hd, mix(b1, C('#5a1f33'), .13 * i), 8, cap=False)
            br = hc + V3(.04, -1.46, .98) * hd; g.blob(br, (.17 * hd, .10 * hd, .20 * hd), SAFF, 2, 0); g.blob(br + V3(0, -.08, 0) * hd, (.09 * hd, .06 * hd, .11 * hd), C('#3f9c98'), 2, 0)
            g.lock([br + V3(0, .02, .1) * hd, br + V3(.10, .02, .95) * hd, br + V3(.42, .42, 1.55) * hd, br + V3(1.0, 1.0, 1.42) * hd], [.05 * hd, .24 * hd, .32 * hd, .03 * hd], C('#3f9c98'), .22, 8); g.lock([br + V3(-.03, .0, .1) * hd, br + V3(-.10, .10, .55) * hd, br + V3(-.02, .42, .92) * hd], [.04 * hd, .13 * hd, .02 * hd], C('#f3e2b0'), .25, 8)
            kn = hc + V3(-.35, 1.12, .55) * hd; g.blob(kn, .20 * hd, b1, 1, 0); g.lock([kn, kn + V3(-.10, .46, -.5) * hd, kn + V3(-.02, .44, -1.5) * hd, kn + V3(.05, .52, -2.4) * hd], [.12 * hd, .25 * hd, .29 * hd, .20 * hd], b1, .22)
        elif st in ('cap', 'tallcap', 'wrap', 'bald'):
            if p.get('hair'): cap_(.30, 1.05, hair, -.5)
            b1, b2 = C(p.get('band', '#f3ede2')), C(p.get('band2', '#c2483c'))
            ring = lambda z, k, y=0.: (hc + V3(0, .02 + y, z) * hd, V3(wide * k * hd, 0, 0), V3(0, .99 * k * hd, 0), hm)
            if st == 'cap': g.loft([ring(.34, 1.04), ring(.44, 1.06), ring(.62, .98), ring(.98, .86), ring(1.13, .68), ring(1.17, .3)], b1, 20); g.loft([ring(.36, 1.075), ring(.50, 1.07)], b2, 20, cap=(False, False)); g.loft([ring(.70, .985), ring(.78, .955)], b2, 20, cap=(False, False))
            if st == 'tallcap':                                                                # a tall red cap with a long cloth wound round the bottom of it
                g.loft([ring(.36, 1.03), ring(.80, .98, .02), ring(1.15, .84, .07), ring(1.45, .60, .12), ring(1.62, .32, .16), ring(1.68, .08, .17)], b1, 20)
                for z_, r_, k_ in ((.42, 1.16, .92), (.60, 1.20, 1.), (.78, 1.12, .96)): g.loft([ring(z_ - .12, r_ * .92, .02), ring(z_ - .07, r_, .02), ring(z_ + .05, r_, .03), ring(z_ + .11, r_ * .92, .03)], b2 * k_, 20)
            if st == 'wrap':
                g.loft([ring(.4, .98), ring(.8, .86), ring(1.05, .6), ring(1.12, .2)], b2, 18)
                for i, (z, k, tilt) in enumerate(((.46, 1.03, .10), (.64, 1.06, -.12), (.83, .96, .10))): P_ = [hc + V3(wide * k * math.cos(q), .02 + .99 * k * math.sin(q), z + tilt * math.cos(q) + .05 * math.sin(q * 2)) * hd for q in np.linspace(0, TAU, 27)]; g.tube(P_, .185 * hd, mix(b1, C('#b9a78d'), .10 * i), 8, cap=False)
                g.lock([hc + V3(.5, .85, .5) * hd, hc + V3(.6, 1.15, 0) * hd, hc + V3(.5, 1.0, -.8) * hd], [.12 * hd, .2 * hd, .18 * hd], b1, .3)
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

def camel(name, p):
    """Sitting down, because standing up would mean having agreed to something. Faces -y, like everybody."""
    g = Skin(name); c1, c2, c3 = C(p['c1']), C(p['c2']), C(p['c3']); red = C(p['cloth']); b, n1, n2, hd, jw = ({k: 1.} for k in ('body', 'neck', 'neck2', 'head', 'jaw')); X = V3(1, 0, 0); g.cur = b
    B = g.B = {'body': (None, V3(0, 0, .55)), 'neck': ('body', V3(0, -.88, .72)), 'neck2': ('neck', V3(0, -1.27, 1.02)), 'head': ('neck2', V3(0, -1.33, 1.66)), 'jaw': ('head', V3(0, -1.38, 1.65)), 'tail': ('body', V3(0, 1.02, .78))}
    def along(P, r, ws, col, seg=14, flat=1.):                                                # a tube through points in the y-z plane, fatter and thinner as told
        P = np.array([[0, *q] if len(q) == 2 else q for q in P], float); T_ = np.gradient(P, axis=0); R_ = []
        for i, t in enumerate(T_): t = t / np.linalg.norm(t); v = np.cross(t, X); v /= np.linalg.norm(v); R_.append((P[i], X * r[i] * flat, v * r[i], ws[i] if isinstance(ws, list) else ws, *( [col[i]] if isinstance(col, list) else [])))
        g.loft(R_, c1, seg)
    # the barrel, and what he keeps on top of it
    g.loft([(V3(0, y, z), X * w, V3(0, 0, h), b, c1) for y, z, w, h in ((1.08, .60, .06, .09), (1.02, .58, .24, .27), (.86, .55, .37, .40), (.60, .53, .44, .47), (.25, .52, .47, .50), (-.12, .52, .47, .50), (-.48, .55, .43, .49), (-.78, .60, .33, .41), (-.98, .64, .20, .27), (-1.06, .66, .06, .10))], c1, 22)
    g.loft([(V3(0, y, z), V3(rx, 0, 0), V3(0, ry, 0), b, mix(c1, c2, k)) for y, z, rx, ry, k in ((.04, .66, .30, .56, 0), (.04, .84, .345, .62, 0), (.05, .97, .335, .56, 0), (.06, 1.12, .305, .49, 0), (.07, 1.27, .265, .42, .12), (.08, 1.40, .215, .34, .5), (.09, 1.50, .145, .23, .9), (.10, 1.555, .05, .08, 1.))], c1, 22)
    for a, k in ((0, 1), (1.3, .8), (2.6, .9), (3.7, .8), (5.1, 1)): g.lock([V3(.03 * math.cos(a), .10 + .05 * math.sin(a), 1.50), V3(.07 * math.cos(a), .12 + .10 * math.sin(a), 1.58), V3(.13 * math.cos(a), .16 + .20 * math.sin(a), 1.60 + .03 * k)], [.05, .055, .006], c2, .5)
    # a plain red cloth over the shoulders, with a yellow edge
    W_ = lambda y: (np.interp(y, [-.78, -.48, -.12, .25], [.33, .43, .47, .47]), np.interp(y, [-.78, -.48, -.12, .25], [.41, .49, .50, .50]), np.interp(y, [-.78, -.48, -.12, .25], [.60, .55, .52, .52]))
    for y0, y1, col in ((-.66, -.61, C('#e6b04a')), (-.61, -.24, red), (-.24, -.19, C('#e6b04a'))): g.loft([(V3(0, y, W_(y)[2]), X * (W_(y)[0] + .018), V3(0, 0, W_(y)[1] + .018), b) for y in np.linspace(y1, y0, 2 if y1 - y0 < .1 else 5)], col, 26, a0=-.10, a1=math.pi + .10)
    # legs, folded away where he can keep an eye on them
    for s in (-1, 1):
        g.loft([(V3(s * .27, y, z), V3(r1, 0, 0), V3(0, 0, r2), b) for y, z, r1, r2 in ((-.34, .50, .10, .16), (-.52, .40, .13, .20), (-.74, .25, .10, .13), (-.94, .15, .085, .10), (-1.05, .13, .08, .085), (-1.11, .12, .03, .04))], c1, 11)
        g.loft([(V3(s * (.30 + .05 * k), y, .075), V3(.055, 0, 0), V3(0, 0, -.06), b, cc) for k, (y, cc) in enumerate(((-1.02, c1), (-.70, c1), (-.42, c1), (-.34, c3)))], c1, 9); g.blob(V3(s * .46, -.27, .065), (.095, .14, .06), c3, 2, 0); g.blob(V3(s * .27, -1.07, .13), (.085, .06, .08), c2, 1, 0)
        g.loft([(V3(s * x, y, z), V3(r1, 0, 0), V3(0, 0, r2), b) for x, y, z, r1, r2 in ((.24, 1.00, .46, .06, .08), (.33, .86, .46, .15, .27), (.40, .56, .40, .16, .31), (.43, .24, .28, .12, .20), (.44, .02, .19, .07, .10))], c1, 12)
        g.loft([(V3(s * .47, y, z), V3(r_, 0, 0), V3(0, 0, r_ * .9), b) for y, z, r_ in ((.98, .16, .05), (.88, .14, .085), (.55, .10, .065), (.22, .085, .065), (.08, .08, .06))], c1, 9); g.blob(V3(s * .47, -.02, .07), (.10, .15, .062), c3, 2, 0)
    # up, by way of down
    wN = [b, mixw(b, n1, .5), n1, mixw(n1, n2, .35), mixw(n1, n2, .8), n2, n2, mixw(n2, hd, .5), hd]
    NP, NR = [(-.60, .74), (-.88, .60), (-1.10, .55), (-1.29, .66), (-1.38, .87), (-1.385, 1.10), (-1.345, 1.33), (-1.30, 1.54), (-1.28, 1.70)], [.31, .25, .205, .178, .152, .130, .116, .112, .09]; along(NP, NR, wN, None, 16, .90)
    M_ = []                                                                                   # a shaggy throat: one long roll of wool, with ends hanging out of it
    for u in np.linspace(.75, 6.6, 20):
        i = int(u); f = u - i; (y0, z0), (y1, z1) = NP[i], NP[i + 1]; r = NR[i] + (NR[i + 1] - NR[i]) * f; d = np.array([y1 - y0, z1 - z0]); d /= np.linalg.norm(d); o = np.array([-d[1], d[0]]); p = np.array([y0 + (y1 - y0) * f, z0 + (z1 - z0) * f]) + o * r * .80; k = math.sin(math.pi * (u - .75) / 5.85) ** .5; M_.append((V3(0, *p), -X * (.018 + .075 * k), V3(0, *(o * (.012 + .055 * k))), wN[i] if f < .5 else wN[i + 1]))
        if .2 < k and len(M_) % 2: g.cur = wN[i] if f < .5 else wN[i + 1]; s = (-1, 1, 0)[len(M_) // 2 % 3]; e = p + o * .035 * k; g.lock([V3(s * .035, *e), V3(s * .045, *(e + o * .035 + [0, -.05])), V3(s * .035, *(e + o * .030 + [0, -.13]))], [.035, .040, .005], c2, .55)
    g.loft(M_, c2, 12)
    # the face he makes
    hc = V3(0, -1.30, 1.74); K = 1.34; E_ = lambda p: hc + (p - hc) * K; vs, uv, ws = [], [], []; nu, nv = 22, 20; g.cur = hd; at_ = g.at(*(hc * (1 - K)), sc=K); at_.__enter__()
    for i in range(nv + 1):
        t = i / nv; y = .13 - .56 * t; r = np.interp(t, [0, .07, .22, .38, .56, .74, .88, .96, 1], [.001, .085, .124, .112, .080, .084, .086, .062, .001]); zc = np.interp(t, [0, .25, .5, .75, .9, 1], [.02, .035, .012, -.016, -.034, -.052])
        for j in range(nu): a = TAU * j / nu; x_, z_ = r * (.86 if t < .55 else .92) * math.cos(a), zc + r * (1. if math.sin(a) > 0 else .80) * math.sin(a); vs.append(hc + V3(x_, y, z_)); uv.append([.52 + .46 * t, .02 + .46 * float(np.clip((z_ + .15) / .32, 0, 1))])
    g.add(vs, [(i * nu + j, (i + 1) * nu + j, (i + 1) * nu + (j + 1) % nu, i * nu + (j + 1) % nu)[::-1] for i in range(nv) for j in range(nu)], np.array([mix(c1, c3, .8 * float(smooth(.60, .95, i / nv))) for i in range(nv + 1) for j in range(nu)]), w=[hd] * len(vs), uv=np.array(uv))
    g.loft([(hc + c, V3(u, 0, 0), V3(0, 0, v), jw, k) for c, u, v, k in ((V3(0, -.08, -.056), .052, .035, c1), (V3(0, -.21, -.074), .054, .032, c1), (V3(0, -.32, -.098), .056, .034, mix(c1, c3, .5)), (V3(0, -.385, -.114), .056, .038, c3), (V3(0, -.425, -.118), .042, .030, c3), (V3(0, -.442, -.114), .012, .010, c3))], c1, 12)
    for s, k in ((1, 'L'), (-1, 'R')): e = hc + V3(s * .085, .07, .10); B['ear' + k] = ('head', E_(e)); g.cur = {'ear' + k: 1.}; g.loft([(e + V3(0, .0, -.01), V3(.030, 0, 0), V3(0, .022, 0), g.cur, c1), (e + V3(s * .030, .015, .025), V3(.032, 0, 0), V3(0, .020, 0), g.cur, c1), (e + V3(s * .052, .025, .050), V3(.026, 0, 0), V3(0, .014, 0), g.cur, c2), (e + V3(s * .064, .03, .068), V3(.006, 0, 0), V3(0, .004, 0), g.cur, c2)], c1, 9)
    g.cur = hd
    for a, y, z in ((0, .0, .175), (.55, .03, .165), (-.55, .03, .165), (.25, .08, .155), (-.25, .08, .155)): g.lock([hc + V3(a * .10, y + .02, .11), hc + V3(a * .15, y - .02, z + .02), hc + V3(a * .17, y - .09, z - .01)], [.035, .045, .006], c2, .5)
    # a halter in the same red, and one brass bell
    band = lambda t: (.0815, -.001)
    for t in (.62,): r, zc = band(t); g.tube([hc + V3((r + .010) * .90 * math.cos(q), .13 - .56 * t, zc + (r + .012) * (1. if math.sin(q) > 0 else .84) * math.sin(q)) for q in np.linspace(0, TAU, 23)], .014, red, 6, cap=False)
    for s in (-1, 1): g.tube([hc + V3(s * .074, .13 - .56 * .62, .0), hc + V3(s * .098, -.06, .015), hc + V3(s * .094, .05, .05), hc + V3(s * .060, .095, .10)], .011, red, 5)
    at_.__exit__(None, None, None); g.cur = mixw(n1, n2, .8); g.tube([V3(.142 * math.cos(q), -1.385 - .150 * math.sin(q), 1.06 - .05 * math.sin(q)) for q in np.linspace(0, TAU, 23)], .020, red, 6, cap=False); e = V3(0, -1.60, .95); g.lathe([(.045, .05), (.075, 0), (.085, -.075), (.07, -.085), (.02, -.08)][::-1], C('#d9a441'), 12, e); g.blob(e + V3(0, 0, -.10), .022, C('#7a4a35'), 1, 0)
    t0 = V3(0, 1.02, .78); g.limb(t0, t0 + V3(0, .16, -.30), [.035, .028, .022], c1, {'tail': 1.}, None, 8); g.cur = {'tail': 1.}; g.lock([t0 + V3(0, .15, -.27), t0 + V3(0, .19, -.38), t0 + V3(0, .18, -.52)], [.03, .055, .006], c2, .7)
    return g

def rig(g, far=0):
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
    me.materials.append(mat); out = [ao, ob]
    if far: lo = ob.copy(); lo.data = me.copy(); lo.name = lo.data.name = g.name + '_lo'; bpy.context.collection.objects.link(lo); m = lo.modifiers.new('few', 'DECIMATE'); m.ratio = far; bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = lo; lo.select_set(True); bpy.ops.object.modifier_apply(modifier='few'); out.append(lo)
    for o in out[1:]: md = o.modifiers.new('rig', 'ARMATURE'); md.object = ao; o.parent = ao
    return out

SK = ['#dda277', '#c08556', '#e9b98c', '#a56d47', '#cb9162']
CAST = dict(
    tamra=dict(h=1.36, head=.178, leg=.385, sw=.112, hw=.088, skin=SK[0], hair='#2d2838', top='#2b4f7e', bot='#f0e4cc', trim='#eab03a', shirt='#f6eedd', sash='#c8433a', fit='coat', roll='#eab03a', slv=.72, cuff=1.35, style='tamra', band='#eab03a', child=True, pants=1.05, shoe='#8a4a35', wide=.95, nose=.075),
    sitti=dict(h=1.36, head=.150, leg=.40, sw=.118, hw=.10, skin=SK[0], hair='#ece8e4', top='#7a3f66', bot='#4a3a5a', trim='#e0a24a', fit='robe', style='scarf', band='#4f9c8c', fringe='#ece8e4', hoop=1, nose=.17, nosered=.18, lean=.075, belly=.35, sash='#e0a24a', scope=1, flare=.5, slv=.9, cuff=1.5),
    nuri=dict(h=1.94, head=.148, leg=.50, sw=.088, hw=.062, skin=SK[2], hair='#3a2a2c', top='#2f8a8a', bot='#f0e4cc', trim='#efe2c4', fit='robe', style='tallcap', band='#c2483c', band2='#f0e4cc', nose=.19, tash=1.0, sash='#c2483c', flare=.35, slv=.95, cuff=1.9, armw=.8, jaw=-.04),
    halima=dict(h=1.62, head=.160, leg=.42, sw=.135, hw=.125, skin=SK[1], top='#d9825a', bot='#8a4a3c', trim='#f0d9a8', fit='robe', style='scarf', band='#f0c8c0', belly=.75, fat=1.12, sash='#f0d9a8', nose=.11, slv=.55, roll='#f0d9a8', cuff=1.1, armw=1.25, wide=1.0),
    idris=dict(h=1.74, head=.155, leg=.45, sw=.135, hw=.10, skin=SK[3], hair='#e6e0d8', top='#5b86a0', bot='#8f8468', trim='#e6d3a8', shirt='#e9dfc8', fit='vest', sleeve='#e9dfc8', style='wrap', band='#9db8ad', band2='#2f7f86', beard='full', nose=.16, belly=.5, fat=1.06, slv=.8, sash='#c2483c', shoe='#8a5638'),
    badr=dict(h=1.70, head=.152, leg=.45, sw=.092, hw=.072, skin=SK[0], hair='#d9d4d6', top='#34407a', bot='#34407a', trim='#eab03a', fit='robe', style='wrap', band='#f3ede2', band2='#34407a', beard='long', specs=1, nose=.17, lean=.05, flare=.7, slv=1., cuff=2.1, armw=.85),
    yunus=dict(h=1.60, head=.160, leg=.42, sw=.130, hw=.115, skin=SK[1], hair='#3a2a2c', top='#7a9a58', bot='#efe2c4', trim='#efe2c4', shirt='#f6eedd', sleeve='#f6eedd', fit='vest', style='cap', band='#f3ede2', band2='#c2483c', tash=.35, belly=.95, fat=1.1, nose=.14, sash='#c2483c', slv=.85, wide=1.0),
    salim=dict(h=1.62, head=.155, leg=.43, sw=.118, hw=.10, skin=SK[3], top='#e0a24a', bot='#7a4a35', trim='#c2483c', hair='#2b2636', fit='robe', style='wrap', band='#c2483c', band2='#f0e4cc', tash=.55, nose=.13, belly=.3, slv=.9),
    faraj=dict(h=1.66, head=.158, leg=.45, sw=.105, hw=.08, skin=SK[2], hair='#7a3f2a', top='#c8893a', bot='#5b6a8a', trim='#8a4a2e', fit='tunic', style='wrap', band='#e6d3a8', band2='#b23b2a', nose=.22, nosered=.4, tash=.5, sash='#5b6a8a'),
    layla=dict(h=1.58, head=.158, leg=.46, sw=.098, hw=.08, skin=SK[4], top='#7a5a9a', bot='#efe2c4', trim='#eab03a', fit='tunic', style='scarf', band='#efe2c4', fringe='#2b2636', nose=.085, sash='#eab03a', hoop=1, slv=.7, roll='#eab03a'),
    zuzu=dict(h=1.08, head=.165, leg=.36, sw=.11, hw=.09, skin=SK[3], hair='#241f2c', top='#e2736a', bot='#f3e2b0', trim='#f3e2b0', fit='tunic', style='puffs', band='#eab03a', child=True, nose=.07, slv=.8, sash='#eab03a', hemz=.17, wide=.97),
    karim=dict(h=1.16, head=.165, leg=.37, sw=.11, hw=.085, skin=SK[2], hair='#4a2f2a', top='#4f9c8c', bot='#8a5a3c', trim='#f3e2b0', shirt='#f3ede2', sleeve='#f3ede2', fit='vest', style='short', child=True, nose=.075, slv=.6, sash='#d98a3a', wide=.95),
    captain=dict(h=2.06, head=.190, leg=.36, sw=.122, hw=.104, skin=SK[1], hair='#f2ede4', top='#3b3565', bot='#e6d3a8', trim='#eab03a', shirt='#f6eedd', fit='coat', style='great', band='#b8353f', band2='#eab03a', beard='great', tash=1.5, nose=.20, nosered=.35, belly=.62, fat=1.08, sash='#b8353f', flare=.5, slv=.95, cuff=1.45, roll='#eab03a', armw=1.2, boots=1, shoe='#4a2f35', wide=.98, collar=1),
    porter=dict(h=1.80, head=.150, leg=.47, sw=.135, hw=.095, skin=SK[3], hair='#2b2636', top='#efe2c4', bot='#3f6f8a', trim='#c2483c', fit='vest', style='cap', band='#eab03a', band2='#3f6f8a', nose=.14, slv=.3, armw=1.25, sash='#c2483c', beard='full'),
    # ---- the Pocket
    daoud=dict(h=1.78, head=.158, leg=.44, sw=.135, hw=.112, skin=SK[2], hair='#d8d2cc', top='#2f5f56', bot='#e6d3a8', trim='#d9a83c', shirt='#f3ead6', fit='coat', style='great', band='#ecdcb8', band2='#c2483c', tash=1.35, nose=.17, belly=.7, fat=1.06, sash='#c2483c', slv=.95, cuff=1.5, roll='#d9a83c', armw=1.1, shoe='#4a2f35', hemz=.14),
    zaman=dict(h=1.84, head=.150, leg=.48, sw=.088, hw=.066, skin=SK[1], hair='#8d8a92', top='#6a4a72', bot='#4a3a5a', trim='#c9a24a', fit='robe', style='cap', band='#3f3a5a', band2='#c9a24a', specs=1, nose=.21, lean=.085, flare=.4, slv=.92, cuff=1.6, armw=.82, beard='long', beardc='#8d8a92', jaw=-.05),
    rima=dict(h=1.60, head=.160, leg=.46, sw=.100, hw=.084, skin=SK[3], top='#5fa3b5', bot='#f0e4cc', trim='#f0e4cc', fit='tunic', style='scarf', band='#cfe4e6', fringe='#3a2a30', nose=.085, sash='#e6b04a', slv=.8, cuff=1.7, hemz=.24),
    hadi=dict(h=1.46, head=.172, leg=.40, sw=.128, hw=.112, skin=SK[2], hair='#2b2636', top='#d9a83c', bot='#4f7f6a', trim='#4f7f6a', shirt='#f3ead6', sleeve='#f3ead6', fit='vest', style='wrap', band='#d5d3a0', band2='#4f7f6a', belly=.8, tash=.8, nose=.15, sash='#b5522e', slv=.7, wide=1.0),
    samira=dict(h=1.56, head=.158, leg=.42, sw=.122, hw=.112, skin=SK[2], hair='#b9b2b4', top='#33508a', bot='#2f3f6a', trim='#e6c05a', fit='robe', style='scarf', band='#c2483c', fringe='#b9b2b4', nose=.15, hoop=1, belly=.5, fat=1.05, slv=.85, roll='#e6c05a', sash='#e6c05a'),
    amina=dict(h=1.56, head=.158, leg=.42, sw=.122, hw=.112, skin=SK[2], hair='#b9b2b4', top='#c8653a', bot='#8a4a3c', trim='#f0e0b8', fit='robe', style='scarf', band='#2d7f8a', fringe='#b9b2b4', nose=.15, hoop=1, belly=.5, fat=1.05, slv=.85, roll='#f0e0b8', sash='#2d7f8a'),
    zayd=dict(h=1.64, head=.158, leg=.44, sw=.100, hw=.080, skin=SK[1], hair=None, top='#8a9a5a', bot='#e9dfc8', trim='#5b6a3a', fit='tunic', style='bald', beard='long', beardc='#f2ede4', nose=.20, nosered=.2, lean=.04, slv=.9, cuff=1.5, sash='#5b6a3a', hemz=.27),
    zaki=dict(h=1.52, head=.168, leg=.42, sw=.130, hw=.115, skin=SK[4], hair='#e6e0d8', top='#b85a4a', bot='#efe2c4', trim='#f0d9a8', shirt='#f3ead6', sleeve='#f3ead6', fit='vest', style='wrap', band='#f0d9a8', band2='#b85a4a', beard='full', beardc='#e6e0d8', belly=.85, fat=1.08, nose=.14, slv=.85, sash='#5b6a8a', wide=1.02),
    mimi=dict(h=1.10, head=.165, leg=.38, sw=.105, hw=.082, skin=SK[1], hair='#6a3a24', top='#7fae6a', bot='#c96a83', trim='#f3e2b0', fit='tunic', style='tails', band='#eab03a', child=True, nose=.07, slv=.8, sash='#c96a83', hemz=.18),
    sami=dict(h=1.00, head=.172, leg=.35, sw=.11, hw=.092, skin=SK[4], hair='#241f2c', top='#e6b04a', bot='#33508a', trim='#c2483c', fit='tunic', style='wrap', band='#5f7fae', band2='#e6b04a', child=True, nose=.075, slv=.85, sash='#c2483c', wide=1.0, hemz=.17),
    noor=dict(h=1.40, head=.156, leg=.40, sw=.110, hw=.092, skin=SK[4], hair='#ece8e4', top='#4f8a62', bot='#3f6a4e', trim='#f0c8c0', fit='robe', style='scarf', band='#f3efe0', fringe='#ece8e4', hoop=1, nose=.13, lean=.06, belly=.25, sash='#c9a56a', slv=.7, roll='#f0c8c0', flare=.5),
    tariq=dict(h=1.74, head=.152, leg=.46, sw=.118, hw=.088, skin=SK[2], hair='#33262c', top='#b9a7c9', bot='#6a5a7a', trim='#efe2c4', fit='tunic', style='short', line=.50, beard='full', nose=.13, slv=.95, cuff=1.4, sash='#6a5a7a', hemz=.26),
)
# everybody else who lives here
MORE = dict(
    # ---- at the top of the hill
    bahir=dict(round=.232, h=1.47, head=.172, leg=.36, sw=.132, hw=.130, skin=SK[2], hair='#8d8a92', top='#a8323f', bot='#7a2434', trim='#dba63a', fit='robe', flare=.26, style='great', band='#f5efe2', band2='#2f6f8a', beard='full', beardc='#a09aa0', tash=.8, nose=.15, nosered=.2, belly=.5, sash='#dba63a', sashz=.20, slv=.95, cuff=1.12, roll='#dba63a', armw=1.0, wide=1.0),
    latif=dict(h=1.92, head=.146, leg=.50, sw=.088, hw=.066, lean=.075, skin=SK[1], hair='#d9d4d6', top='#33446f', bot='#2b3658', trim='#d9c9a0', fit='robe', flare=.35, style='tallcap', band='#2b2f4a', band2='#e6d9b8', beard='long', beardc='#d9d4d6', nose=.21, slv=1., cuff=2.3, armw=.8, jaw=-.05),
    jabir=dict(h=2.04, head=.164, leg=.46, sw=.158, hw=.122, belly=.35, fat=1.10, armw=1.5, skin=SK[3], hair='#241f2c', top='#d2a24c', bot='#7a2f3a', trim='#7a2f3a', fit='tunic', hemz=.21, style='wrap', band='#7a2f3a', band2='#d2a24c', beard='full', tash=.9, nose=.15, slv=.62, sash='#7a2f3a', shoe='#4a2f35', wide=1.0),
    # ---- up when everybody else is in bed
    siraj=dict(h=2.12, head=.144, leg=.53, sw=.080, hw=.058, skin=SK[4], hair='#2b2636', top='#56689c', bot='#d9cba6', trim='#d9cba6', fit='tunic', hemz=.29, style='short', line=.46, nose=.16, slv=.86, armw=.74, sash='#d99a3a', pants=1.4, jaw=-.04),
    masud=dict(h=1.66, head=.166, leg=.41, sw=.134, hw=.116, belly=.8, fat=1.08, skin=SK[1], hair='#5a5560', top='#55506e', bot='#8f8468', trim='#c9a24a', shirt='#e9dfc8', fit='coat', hemz=.12, style='wrap', band='#a9b0c4', band2='#55506e', tash=1.2, nose=.17, nosered=.35, sash='#c9a24a', slv=.95, cuff=1.4, wide=1.0, shoe='#4a2f35'),
    huda=dict(h=1.64, head=.156, leg=.45, sw=.108, hw=.098, skin=SK[0], hair='#3a2a30', top='#d9a84e', bot='#8a6a3a', trim='#f3ead6', fit='robe', style='scarf', band='#f3ead6', fringe='#3a2a30', nose=.10, belly=.25, slv=.72, roll='#f3ead6', sash='#5f8f8a', flare=.45),
    # ---- old
    dunya=dict(h=1.25, head=.166, leg=.36, lean=.10, sw=.105, hw=.104, belly=.3, skin=SK[3], hair='#f2ede4', top='#8f3350', bot='#5a2338', trim='#e6b04a', fit='robe', style='scarf', band='#2f5f7a', fringe='#f2ede4', hoop=1, nose=.17, slv=.95, cuff=1.9, sash='#e6b04a'),
    yasin=dict(h=1.70, head=.155, leg=.45, sw=.105, hw=.090, lean=.03, skin=SK[0], hair='#f2ede4', top='#efe9d8', bot='#d9d2bd', trim='#86a58c', fit='robe', style='wrap', band='#f7f2e6', band2='#7fa088', beard='long', beardc='#f7f2ea', nose=.14, belly=.3, slv=1., cuff=1.8, flare=.45),
    jiddo=dict(h=1.46, head=.152, leg=.42, lean=.13, sw=.090, hw=.076, skin=SK[1], hair='#f7f2ea', top='#b3a27e', bot='#8f7f62', trim='#e9dfc8', fit='robe', style='wrap', band='#e9e4d4', band2='#8f7f62', beard='long', beardc='#f7f2ea', nose=.24, armw=.75, slv=.95, cuff=1.7, flare=.4),
    safiya=dict(h=1.66, head=.152, leg=.47, sw=.090, hw=.078, skin=SK[2], hair='#c9c4c8', top='#6a5a84', bot='#4f4468', trim='#d6c6dc', fit='robe', style='scarf', band='#dcd3e4', fringe='#c9c4c8', nose=.13, slv=1., cuff=1.35, flare=.38),
    ghali=dict(h=1.70, head=.155, leg=.47, sw=.122, hw=.086, skin=SK[3], hair='#8d8a92', top='#2f5f7e', bot='#e6d9b8', trim='#e6d9b8', shirt='#d3e0de', sleeve='#d3e0de', fit='vest', style='wrap', band='#c2583c', band2='#2f5f7e', beard='full', beardc='#8d8a92', nose=.17, armw=1.2, slv=.7, sash='#c2583c', peg='R', shoe='#5a3a2a'),
    # ---- in the thick of it
    hanan=dict(h=1.64, head=.155, leg=.46, sw=.096, hw=.080, skin=SK[3], hair='#2b2636', top='#4a8a7c', bot='#2f5f56', trim='#f0e0b8', fit='robe', flare=.42, style='scarf', band='#e9cfa6', fringe='#2b2636', nose=.09, slv=.95, cuff=1.4, sash='#f0e0b8'),
    shukri=dict(round=.238, h=1.74, head=.166, leg=.40, sw=.150, hw=.148, belly=.5, armw=1.45, skin=SK[4], hair='#2b2636', top='#eef0e2', bot='#b5522e', trim='#b5522e', fit='tunic', hemz=.21, style='cap', band='#f3ede2', band2='#b5522e', tash=.8, nose=.14, slv=.6, apron='#e2b45a', wide=1.02),
    nasrin=dict(round=.212, h=1.44, head=.166, leg=.38, sw=.132, hw=.142, belly=.4, armw=1.2, skin=SK[4], top='#b54a78', bot='#7a2f52', trim='#f0c866', fit='robe', style='scarf', band='#f0e0b8', fringe='#2b2636', hoop=1, nose=.11, slv=.8, cuff=1.05, roll='#f0c866', flare=.30, sash='#f0c866', sashz=.24, wide=1.0),
    sabir=dict(h=1.62, head=.158, leg=.42, sw=.150, hw=.112, belly=.35, fat=1.08, armw=1.45, skin=SK[3], hair='#2b2636', top='#7f9a72', bot='#e6d3a8', trim='#e6d3a8', fit='vest', style='wrap', band='#e6d3a8', band2='#7f9a72', beard='full', nose=.15, slv=.3, sash='#5f7fae', wide=.98),
    # ---- not finished growing
    anis=dict(h=1.72, head=.158, leg=.52, sw=.082, hw=.062, armw=.78, skin=SK[4], hair='#3a2a2c', top='#e9dcb8', bot='#7f93a8', trim='#c9b684', fit='tunic', hemz=.37, style='short', line=.38, nose=.15, slv=.70, sash='#c2783c', pants=1.32, shoe='#8a5a3c'),
    nawal=dict(h=1.50, head=.162, leg=.46, sw=.092, hw=.074, skin=SK[3], hair='#241f2c', top='#2f88a4', bot='#f0e4cc', trim='#f0e4cc', fit='tunic', hemz=.30, style='scarf', band='#ec9a3c', fringe='#241f2c', nose=.08, slv=.6, roll='#f0e4cc', sash='#ec9a3c', pants=1.15),
    bulbul=dict(h=.80, head=.148, leg=.29, sw=.118, hw=.108, belly=.55, skin=SK[1], hair='#3a2a2c', top='#efcf5e', bot='#c96a83', trim='#f7efd8', fit='tunic', hemz=.17, style='short', line=.50, child=True, nose=.06, slv=.85, wide=1.03, pants=1.1),
)
BEASTS = dict(fulful=dict(kind='goat', s=1., c1='#f1ebdf', c2='#3d3a44', c3='#4a4048', earL=1., earR=-.4), cat=dict(kind='cat', s=.42, c1='#e09a4a', c2='#b9662f', c3='#f6ead6'), cat2=dict(kind='cat', s=.42, c1='#8f97a6', c2='#5b6476', c3='#f1ebdf'))

CAMEL = dict(c1='#d2a267', c2='#8a5a38', c3='#e8cb9f', cloth='#b8403a')

def small():
    """Gull, flying fish, basket pile, tea tray and the star's cage: single objects."""
    out = []
    def ob(n): o = Geo(n); out.append(o); return o
    o = ob('gull'); o.lathe([(.01, -.34), (.07, -.24), (.11, 0), (.08, .2), (.075, .28), (.01, .36)], WHITE, 9); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], -V[:, 2], V[:, 1]]; o.lathe([(.022, 0), (.004, .1)], C('#eab03a'), 6); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], -.33 - V[:, 2], V[:, 1]]; o.add([(-.03, .25, 0), (.03, .25, 0), (.1, .5, 0), (-.1, .5, 0)], [(0, 1, 2, 3)], C('#5b6476'))
    for s, n in ((1, 'gullL'), (-1, 'gullR')): o = ob(n); o.add([(0, -.13, 0), (s * .38, -.17, .03), (s * .78, -.02, 0), (s * .40, .10, .02), (0, .15, 0)], [(0, 1, 3, 4), (1, 2, 3)] if s > 0 else [(4, 3, 1, 0), (3, 2, 1)], np.array([WHITE, WHITE, C('#5b6476'), C('#c9d3da'), C('#e4e9ec')]), var=0, blotch=0)
    o = ob('fish'); o.lathe([(.005, -.22), (.05, -.1), (.055, .02), (.035, .14), (.012, .2)], np.array([C('#e8f0f0'), C('#7fb6c4'), C('#4f93ad'), C('#4f93ad'), C('#3f7f9c')]), 8); V = o.V[-1]; o.V[-1] = np.c_[V[:, 0], V[:, 2], -V[:, 1] * 1.3]; o.add([(0, .18, 0), (0, .32, .09), (0, .27, 0), (0, .32, -.09)], [(0, 1, 2), (0, 2, 3)], C('#3f7f9c')); [o.add([(s * .03, -.06, .02), (s * .30, .02, .09), (s * .22, .10, .06), (s * .03, .03, .02)], [(0, 1, 2, 3)], C('#cfe8ee')) for s in (-1, 1)]
    o = ob('baskets'); seed(3)
    for i in range(6): basket(o, .03 * math.sin(i * 2.2), .03 * math.cos(i * 1.7), i * .27, .34 - .012 * i, .28, pick([C('#e8892f'), C('#c23a44'), None]) if i == 5 else None, mix(PALEW, WOOD, .12 * (i % 3)))
    o = ob('tray'); o.lathe([(.01, 0), (.26, 0), (.29, .03), (.27, .03), (.25, .012), (.01, .012)], C('#e6c05a'), 16); o.lathe([(.05, 0), (.085, .05), (.07, .12), (.03, .16), (.015, .2)], C('#d9a83c'), 9, (.02, .03, .015)); [o.lathe([(.022, 0), (.032, .07)], C('#b5522e'), 7, (.15 * math.cos(a), .15 * math.sin(a), .015)) for a in (0, 1.3, 2.7, 4.1, 5.2)]
    o = ob('bread'); o.lathe([(.01, .05), (.15, .045), (.185, .02), (.17, 0), (.01, 0)][::-1], np.array([C('#b9713c'), C('#c98548'), C('#e0a860'), C('#edc07c'), C('#f0ca8c')]), 14)
    o = ob('map'); o.grid(lambda u, v: [(u - .5) * .62, .02 * math.sin(u * 7), (v - .5) * .42 + .012 * math.sin(u * 19)], 14, 8, lambda u, v: mix(C('#ecd9a8'), C('#c9a56a'), float(smooth(.36, .5, max(abs(u - .5), abs(v - .5))))), var=0)
    o = ob('drum'); o.lathe([(.075, 0), (.085, .02), (.055, .13), (.06, .17), (.105, .24), (.125, .32), (.125, .36)], np.array([C('#a8573a'), C('#c67a55'), C('#c67a55'), C('#d9a26a'), C('#c67a55'), C('#c67a55'), C('#8a4a35')]), 16); o.lathe([(.127, .345), (.127, .372), (.10, .378), (0, .380)], np.array([C('#8a4a35'), C('#f1e4c8'), C('#f1e4c8'), C('#e4cfa6')]), 16)
    o = ob('dish'); seed(8); o.lathe([(.01, 0), (.24, 0), (.32, .05), (.30, .06), (.22, .03), (.01, .03)], C('#c9933f'), 18); [o.blob((.17 * math.cos(i * 2.4) * (i % 3) / 2, .17 * math.sin(i * 2.4) * (i % 3) / 2, .06 + .04 * (i % 2)), (.05, .05, .045), pick([C('#e8892f'), C('#7a3f2a'), C('#d9a765'), C('#c23a44')]), 1, .06) for i in range(11)]
    # what goes by along the top of the dunes. You will never be nearer to it than this
    o = ob('farcamel'); k1, k2 = C('#a9764a'), C('#7a4f36')
    o.blob((0, 0, 1.75), (.42, 1.05, .52), k1, 2, .04); o.blob((0, .05, 2.25), (.26, .42, .42), k2, 1, .04); o.tube([(0, -.85, 1.85), (0, -1.25, 1.75), (0, -1.5, 2.15), (0, -1.55, 2.65)], [.26, .20, .14, .12], k1, 7); o.blob((0, -1.75, 2.72), (.13, .30, .14), k1, 1, .03); o.tube([(0, 1.0, 1.9), (0, 1.15, 1.4)], .05, k2, 4)
    for s in (-1, 1): o.blob((s * .50, .05, 1.85), (.26, .55, .42), [C('#b8403a'), C('#2d7f9a')][s > 0], 1, .08)
    o.box((0, .05, 2.05), (.95, .75, .10), C('#e6c05a'), .02, cell=9)
    for n, sy in (('farlegs', 1), ('farlegs2', -1)): o = ob(n); [o.tube([(s * .22, y, 1.5), (s * .22, y - .05, .8), (s * .22, y, .05)], [.14, .085, .09], k1, 6) for s, y in ((sy, -.62), (-sy, .66))]
    o = ob('farwalker'); o.lathe([(.40, 0), (.30, .7), (.24, 1.35), (.10, 1.5)], C('#3f5f8a'), 9); o.blob((0, 0, 1.66), (.17, .17, .19), C('#c08556'), 1, .02); o.blob((0, .02, 1.80), (.22, .22, .13), C('#f3ede2'), 1, .03); o.tube([(.30, -.25, 0), (.30, -.15, 1.9)], .03, C('#8a5a3c'), 4)
    o = ob('handlamp'); lantern(o, 0, 0, -.52, 1.5, cord=0); o.tube([(.0, -.0, .0), (.07, 0, -.05), (.05, 0, -.10), (0, 0, -.0)][:1] + [(.07 * math.sin(q), 0, -.045 + .05 * math.cos(q)) for q in np.linspace(0, TAU, 12)], .009, SAFF, 5)
    return out

if __name__ == '__main__' and len(sys.argv) > 2 and sys.argv[1] == 'look':
    for n in [q for q in sys.argv[2:] if q == 'camel']:
        reset(); seed(5); rig(camel(n, CAMEL)); [look(shots() + f'{n}_{v}.png', e, (0, -1.4, 1.7) if v == 'face' else (0, -.25, .95), 60, (760, 620)) for v, e in (('front', (1.6, -5, 2.0)), ('side', (5.2, -.6, 1.6)), ('back', (-3, 4.4, 2.2)), ('face', (1.5, -3.6, 2.0)))]
    for n in [q for q in sys.argv[2:] if q != 'camel']:
        reset(); seed(5); D = {**CAST, **MORE}; rig(person(n, D[n])); h = D[n]['h']
        for v, e in (('front', (.6, -5, h * .7)), ('side', (5, -.3, h * .7)), ('back', (-.6, 5, h * .75))): look(shots() + f'{n}_{v}.png', e, (0, 0, h * .56), 60, (520, 760))
elif __name__ == '__main__':
    reset(); t = time.time(); obs = []
    for n, p in CAST.items(): seed(5); obs += rig(person(n, p), 0 if n in ('tamra', 'captain') else .2)
    for n, p in BEASTS.items(): seed(5); obs += rig(beast(n, p))
    seed(5); obs += rig(camel('camel', CAMEL))
    export('people', obs); reset(); obs = []                                                  # the rest of the town only come in for those who stay long enough to meet them
    for n, p in MORE.items(): seed(5); obs += rig(person(n, p), .2)
    export('neighbours', obs); reset(); seed(5); obs = [to_object(o) for o in small()]; export('small', obs, {}); print('  done', round(time.time() - t, 1), 's')
