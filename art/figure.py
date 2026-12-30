"""How a person is drawn. One skeleton for everybody (the game bends it), and round it the kind of drawing
they did in 1975: a few large soft shapes, flat paint, one hard step into shadow, and an ink line wherever a
pen would have put one: down a fold, across an elbow, along a lock of hair.

Every corner carries three things besides its colour: which bones it follows, a `shade` direction (what it
pretends to face when the light asks, so that shadows fall in clean shapes and not in every crease) and a
`pen` weight (how heavy the outline is there. Nought means: this is not a surface at all, it is a stroke).
"""
from kit import *
from scipy.interpolate import CubicSpline, PchipInterpolator
V3 = lambda *a: np.array(a, float)
D = [1., True]                                                                               # how finely (1 beside you, less across the square), and whether anybody has gone over it with a pen
def few(k, lo=5): return max(lo, int(round(k * D[0])))
def unit(v): return v / (np.linalg.norm(v, axis=-1, keepdims=True) + 1e-12)
def mixw(a, b, t): o = {k: v * (1 - t) for k, v in a.items()}; [o.__setitem__(k, o.get(k, 0) + v * t) for k, v in b.items()]; return o
def flow(xs, ys): return PchipInterpolator(np.asarray(xs, float), np.asarray(ys, float), extrapolate=True)      # a curve through these, with no bumps nobody asked for
def bend(P, q):
    """A smooth line through a few points; q runs 0..1 from the first to the last."""
    P = np.asarray(P, float); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1) ** .5)]; t /= t[-1]
    return CubicSpline(t, P, bc_type='natural')(q) if len(P) > 2 else P[0] + (P[1] - P[0]) * np.asarray(q)[..., None]
def ball(c, k=.75, sq=(1, 1, 1)): return lambda P, N: unit(N * (1 - k) + unit((P - c) / np.asarray(sq, float)) * k)         # shade it as if it were round
def dim(c): return np.asarray(c) * [.58, .50, .60]                                             # the inside of a sleeve

class Skin(Geo):
    """Geometry that also knows which bones carry it, and how it wants to be inked."""
    def __init__(s, name): super().__init__(name); s.W = []; s.UV = []; s.cur = {'hips': 1.}; s.N = []; s.Sh = []; s.Pen = []; s.Pid = []; s.pid = 0; s.one = 0; s.pen = .84; s.Over = []
    def add(s, v, f, col, w=None, uv=None, shade=None, pen=None, side=None, **k):
        k.pop('sway', None); k.pop('glow', None); k['var'] = 0; k['blotch'] = 0; super().add(v, f, col, **k); n = len(v); no = np.full((n, 3), np.nan)
        s.W += (list(w) if isinstance(w, (list, tuple)) else [w or s.cur] * n); s.UV += (np.asarray(uv).tolist() if uv is not None else [[0., 0.]] * n)
        s.N.append(no if side is None else np.asarray(side, float)); s.Sh.append(no if shade is None else shade); s.Pen.append(np.broadcast_to(s.pen if pen is None else pen, n).astype(float).copy()); s.Over.append(np.ones(n))
        if not s.one: s.pid += 1
        s.Pid.append(np.full(n, s.pid))
    @contextmanager
    def on(s, **w):
        o = s.cur; s.cur = w; yield s; s.cur = o
    @contextmanager
    def whole(s):
        """What is added in here is one thing, whatever colours it comes in."""
        s.pid += 1; s.one += 1; yield s; s.one -= 1
    @contextmanager
    def nib(s, k):
        o = s.pen; s.pen = k; yield s; s.pen = o
    @contextmanager
    def above(s, z0, z1, x0=None, x1=None):
        """Cloth that lies over other cloth, whatever the arms under it are doing. (It is only shorter: paint.js knows what that means.)"""
        i, n = len(s.Over), s.n; yield s; q = np.concatenate(s.V)[n:]; k = 1 - .5 * smooth(z0, z1, q[:, 2]) * (1 if x0 is None else smooth(x1, x0, np.abs(q[:, 0])) * (q[:, 1] < 0))
        for j in range(i, len(s.Over)): m = len(s.Over[j]); s.Over[j], k = k[:m], k[m:]          # (from there down: not over her chin. And x0: only down the front)
    def normals(s):
        """Which way every corner faces. Corners that touch, in the same thing, agree about it."""
        V = np.concatenate(s.V); given = np.concatenate(s.N); pid = np.concatenate(s.Pid); key = np.c_[pid, np.round(V / 2e-5).astype(np.int64)]; _, inv = np.unique(key, axis=0, return_inverse=True); inv = inv.ravel(); A = np.zeros((inv.max() + 1, 3))
        T = np.array([(f[0], f[i], f[i + 1]) for f in s.F for i in range(1, len(f) - 1)]); a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; n = np.cross(b - a, c - a); L = np.linalg.norm(n, axis=1, keepdims=True); n = n / (L + 1e-15) * np.minimum(L, 1e9) ** .5
        for k in range(3): np.add.at(A, inv[T[:, k]], n)
        N = unit(A[inv]); N = np.where(np.isnan(given), N, given); N[np.linalg.norm(N, axis=1) < .5] = (0, 0, 1); sh = np.concatenate(s.Sh); return N, unit(np.where(np.isnan(sh), N, sh)) * np.concatenate(s.Over)[:, None]
    # ---- surfaces
    def sheet(s, F, us, vs, col, w=None, loop=True, th=0., lining=None, up=None, shade=None, pen=None, rims=(0, 1, 1, 1), about=None, uv=None, caps=(0, 0), back=None):
        """A surface, said the way you would draw it: F(u, v) is where it goes. With a thickness it also has a back and edges, and so an outline.
        col: one colour, or a rule from the middle of each patch to a colour. up: how many rows of lining (None: all of them). rims: top, bottom, the two sides.
        back: where a head has no face on it."""
        th = th if D[1] else 0.                                                              # (nobody can see the inside of a sleeve from over there)
        us, vs = np.asarray(us, float), np.asarray(vs, float); U, V = np.meshgrid(us, vs); m, n = U.shape; P = np.asarray(F(U, V), float); N = s.face_of(P, loop, about); S_ = np.array(shade(P, N) if shade else N, float); w = w or s.cur; Wt = lambda p: [w] * len(p) if isinstance(w, dict) else [w(q) for q in p]
        for e, c in ((0, caps[0]), (m - 1, caps[1])):
            if c: S_[e] = unit(S_[e] * .4 + unit(P[e].mean(0) - P[1 if e == 0 else m - 2].mean(0)))      # the very end of a thing faces the way the thing was going
        k = n if loop else n - 1; I, J = np.meshgrid(np.arange(m - 1), np.arange(k), indexing='ij'); I, J = I.ravel(), J.ravel(); J1 = (J + 1) % n; Q = np.stack([I * n + J, (I + 1) * n + J, (I + 1) * n + J1, I * n + J1], 1)
        fn = np.cross(P.reshape(-1, 3)[Q[:, 1]] - P.reshape(-1, 3)[Q[:, 0]], P.reshape(-1, 3)[Q[:, 3]] - P.reshape(-1, 3)[Q[:, 0]]); flip = (fn * N.reshape(-1, 3)[Q[:, 0]]).sum() < 0; Q = Q[:, ::-1] if flip else Q; rule = col if callable(col) else None
        um = lambda j: (us[j] + us[j + 1]) / 2 if j + 1 < n else us[j] + (us[1] - us[0]) / 2
        cs = [tuple(np.round(np.asarray(rule(um(j), (vs[i] + vs[i + 1]) / 2), float), 4)) if rule else tuple(np.asarray(col, float)) for i, j in zip(I, J)]; groups = {}; PN = np.tile(np.broadcast_to(pen(U, V), U.shape).ravel(), 2) if callable(pen) else None
        bk = [bool(back and back(um(j), (vs[i] + vs[i + 1]) / 2)) for i, j in zip(I, J)]
        for q, c, b in zip(Q, cs, bk): groups.setdefault((c, b), []).append(q)
        def put(X, f, c, sh, uvs=None):
            f = np.asarray(f); ids, inv = np.unique(f, return_inverse=True); inv = inv.reshape(f.shape); s.add(X[ids], [tuple(int(i) for i in q) for q in inv], c, w=Wt(X[ids]), shade=sh[ids], pen=pen if PN is None else PN[ids], uv=None if uvs is None else uvs[ids])
        X, Y, SH = P.reshape(-1, 3), (P - N * (th if np.isscalar(th) else np.asarray(th)[..., None])).reshape(-1, 3) if np.any(th) else None, S_.reshape(-1, 3)
        with s.whole():
            for (c, b), f in groups.items(): put(X, f, np.array(c), SH, None if b else uv)
            if Y is not None:
                lc = dim(col if not rule else rule(um(0), vs[-1])) if lining is None else lining; keep = I >= (0 if up is None else m - 1 - up); put(Y, Q[keep][:, ::-1], lc, SH if lining is None else -SH * .0 + SH); XY, S2 = np.concatenate([X, Y]), np.concatenate([SH, SH]); o = m * n
                def rim(A, B, cc):                                                                 # A: corners along an edge, B: the next ones
                    f = [(a, b, b + o, a + o) for a, b in zip(A, B)]; a, b, _, d = f[0]; q = np.cross(XY[b] - XY[a], XY[d] - XY[a]); mid = (XY[a] + XY[b]) / 2; f = f if (q * (mid - away(a, b))).sum() > 0 else [r[::-1] for r in f]; put(XY, f, cc, S2)
                def away(a, b):                                                                    # a point further in, to know which way out is
                    i, j = divmod(a, n); i2, j2 = min(max(i, 1), m - 2) if m > 2 else i, min(max(j, 1), n - 2) if not loop else j; return P[i2, j2]
                jj = np.arange(k); ends = [(np.zeros(k, int) * n + jj, (jj + 1) % n, 0), ((m - 1) * n + jj, (m - 1) * n + (jj + 1) % n, 1)] + ([] if loop else [(np.arange(m - 1) * n, np.arange(1, m) * n, 2), (np.arange(m - 1) * n + n - 1, np.arange(1, m) * n + n - 1, 3)])
                for A, B, e in ends:
                    if rims[e]:
                        cc = np.array(cs[(0 if e == 0 else (m - 2) * k)] if e < 2 else cs[0 if e == 2 else k - 1]); rim([int(q) for q in A], [int(q) for q in B], cc)
            for e, c in ((0, caps[0]), (m - 1, caps[1])):
                if c: ids = [int(q) for q in np.arange(e * n, e * n + n)]; f = [ids]; q = X[ids]; nn = np.cross(q[1] - q[0], q[len(q) // 2] - q[0]); inw = P[min(m - 1, max(0, e + (1 if e == 0 else -1)))].mean(0); f = [ids[::-1]] if (nn * (q.mean(0) - inw)).sum() < 0 else f; put(X, f, np.array(cs[0 if e == 0 else -1]), SH)
        return N
    @staticmethod
    def face_of(P, loop, about=None):
        """Which way a grid of points faces: away from its own middle, or from the point (or line of points) given."""
        a = np.roll(P, -1, 1) - np.roll(P, 1, 1) if loop else np.gradient(P, axis=1); b = np.gradient(P, axis=0); N = np.cross(a, b); L = np.linalg.norm(N, axis=-1); bad = L < 1e-9
        if bad.any(): N[bad] = np.nan; M = np.nanmean(N, axis=1, keepdims=True); N = np.where(np.isnan(N), M, N); N = np.nan_to_num(N)
        N = unit(N); c = P.mean(1, keepdims=True) if about is None else np.asarray(about, float); return N if (N * (P - c)).sum() > 0 else -N
    def loft(s, rings, col, seg=14, cap=(True, True), a0=0., a1=TAU, shade=None, pen=None):
        """rings: (centre, u, v, weights[, colour]) with u x v along the way we travel."""
        full = abs(a1 - a0 - TAU) < 1e-6; ns = seg if full else seg + 1; A = a0 + (a1 - a0) * np.arange(ns) / seg; vs, ws, cs = [], [], []
        for r in rings:
            c, u, v, w = r[:4]; k = r[4] if len(r) > 4 else col
            for a in A: vs.append(np.asarray(c) + np.asarray(u) * math.cos(a) + np.asarray(v) * math.sin(a)); ws.append(w); cs.append(k)
        m = len(rings); f = [(i * ns + j, i * ns + (j + 1) % ns, (i + 1) * ns + (j + 1) % ns, (i + 1) * ns + j) for i in range(m - 1) for j in range(seg)]
        if full and cap[0]: f.append(tuple(range(ns))[::-1])
        if full and cap[1]: f.append(tuple(range((m - 1) * ns, m * ns)))
        if sum(float(np.dot(np.cross(np.asarray(a[1], float), np.asarray(a[2], float)), np.asarray(b[0], float) - np.asarray(a[0], float))) for a, b in zip(rings, rings[1:])) < 0: f = [q[::-1] for q in f]      # (or against it, and then it is turned the right way out here)
        sh = None
        if shade: P = np.array(vs).reshape(m, ns, 3); sh = shade(P, s.face_of(P, full)).reshape(-1, 3)
        s.add(vs, f, np.array(cs), w=ws, shade=sh, pen=pen)
    def limb(s, a, b, rads, col, wa, wb=None, seg=10, bend=None, flat=1., ts=None, cap=(True, True)):
        """A tapering limb from a to b. Weights slide from wa to wb around `bend`."""
        a, b = np.asarray(a, float), np.asarray(b, float); d = (b - a) / np.linalg.norm(b - a); up = V3(0, -1, 0) if abs(d[1]) < .9 else V3(0, 0, 1); u = np.cross(up, d); u /= np.linalg.norm(u); v = np.cross(d, u); R_ = []; n = len(rads)
        for i, r in enumerate(rads): t = i / (n - 1) if ts is None else ts[i]; w = wa if wb is None else mixw(wa, wb, float(smooth((bend or .5) - .14, (bend or .5) + .14, t))); R_.append((a + (b - a) * t, u * r, v * r * flat, w))
        s.loft(R_, col, few(seg), cap)
    def lock(s, path, wid, col, thick=.45, seg=6, ws=None, c=None, n=11, shade=None, sheen=None, pen=None, lean=.55):
        """A lock of hair or a rag: a curved strip with a round back, a flat front and a point at the end. c: what it lies on (else the middle of whoever it is)."""
        n = few(n, 6); q = np.linspace(0, 1, n); C_ = bend(path, q); T = unit(np.gradient(C_, axis=0)); W_ = np.maximum(1e-5, flow(np.linspace(0, 1, len(wid)), wid)(q)); seg = few(seg + 2, 5); R_ = []
        for i, t in enumerate(q):
            out = C_[i] - ([0, 0, C_[i][2]] if c is None else c); out = out / (np.linalg.norm(out) + 1e-6); u = np.cross(T[i], out); u /= np.linalg.norm(u) + 1e-6; v = np.cross(T[i], u); k = s.cur if ws is None else ws[min(len(ws) - 1, int(t * len(ws)))]
            for a in np.arange(seg) / seg * TAU: sn = math.sin(a); R_.append((C_[i] + u * W_[i] * math.cos(a) + v * W_[i] * thick * sn * (1. if sn < 0 else lean), k))          # (v points inward)
        P = np.array([r[0] for r in R_]); f = [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for i in range(n - 1) for j in range(seg)] + [tuple(range(seg))[::-1], tuple(range((n - 1) * seg, n * seg))]; G_ = P.reshape(n, seg, 3); sh = None if shade is None else shade(G_, s.face_of(G_, True)).reshape(-1, 3)
        fn = np.cross(P[f[seg][1]] - P[f[seg][0]], P[f[seg][3]] - P[f[seg][0]]); f = f if (fn * (P[f[seg][0]] - C_[1])).sum() > 0 else [r[::-1] for r in f]; cs = np.repeat(np.asarray(col, float)[None], len(P), 0)
        s.add(P, f, cs, w=[r[1] for r in R_], shade=sh, pen=pen); s.last = (C_, T, W_, thick); return C_
    # ---- the pen
    def stroke(s, P, N, w=None, wid=1., ends='both', col=None, out=.0022):
        """One line of ink lying on something: where it goes, and which way the something faces. It is as thick as a line is, however far off you stand."""
        if not D[1]: return
        P, N = np.asarray(P, float), unit(np.asarray(N, float)); n = len(P); q = np.linspace(0, 1, n); T = unit(np.gradient(P, axis=0)); S_ = unit(np.cross(N, T)); k = {'both': np.sin(np.pi * np.clip(q, .02, .98)) ** .55, 'in': np.clip(q, .02, 1) ** .6, 'out': np.clip(1 - q, .02, 1) ** .6, 'none': np.ones(n)}[ends] * wid
        w = w or s.cur; V = np.repeat(P + N * out, 2, 0); side = np.empty((2 * n, 3)); side[0::2] = S_; side[1::2] = -S_; uv = np.c_[np.repeat(np.minimum(k, 2) / 2, 2), np.full(2 * n, -1.)]; f = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)]
        a, b, d = V[0] + side[0] * .01, V[1] + side[1] * .01, V[2] + side[2] * .01; f = f if (np.cross(b - a, d - a) * N[0]).sum() > 0 else [r[::-1] for r in f]
        s.add(V, f, C('#4a3040') if col is None else col, w=[w] * (2 * n) if isinstance(w, dict) else [w(q_) for q_ in V], shade=np.repeat(N, 2, 0), pen=0., side=side, uv=uv)
    def trace(s, F, path, w=None, wid=1., ends='both', col=None, n=10, out=.0022, about=None):
        """The same, on a surface you have a rule for: a path in its own two numbers."""
        if not D[1]: return
        path = np.asarray(path, float); q = np.linspace(0, 1, n); uv = np.c_[flow(np.linspace(0, 1, len(path)), path[:, 0])(q), flow(np.linspace(0, 1, len(path)), path[:, 1])(q)] if len(path) > 2 else path[0] + (path[1] - path[0]) * q[:, None]; P, N = s.lie(F, uv[:, 0], uv[:, 1], about); s.stroke(P, N, w, wid, ends, col, out)
    @staticmethod
    def lie(F, u, v, about=None):
        e = 2e-3; P = np.asarray(F(u, v), float); N = np.cross(F(u + e, v) - F(u - e, v), F(u, v + e) - F(u, v - e)); c = (about if about is not None else F(u + np.pi, v)); return P, unit(np.where((N * (P - c)).sum(-1, keepdims=True) > 0, N, -N))
    def patch(s, P, N, wid, col, w=None, out=.0024, shade=None):
        """A tapering flat of another colour, lying on something: a shine on hair."""
        P, N = np.asarray(P, float), unit(np.asarray(N, float)); n = len(P); T = unit(np.gradient(P, axis=0)); S_ = unit(np.cross(N, T)); W_ = np.asarray(wid, float)[:, None]; V = np.empty((3 * n, 3)); V[0::3] = P + S_ * W_ + N * out; V[1::3] = P + N * out * 1.5; V[2::3] = P - S_ * W_ + N * out
        f = [(3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3) for i in range(n - 1) for j in (0, 1)]; fn = np.cross(V[f[2][1]] - V[f[2][0]], V[f[2][3]] - V[f[2][0]]); f = f if (fn * N[1]).sum() > 0 else [r[::-1] for r in f]; s.add(V, f, col, w=w or s.cur, shade=np.repeat(N if shade is None else shade(P, N), 3, 0), pen=.3)
    def orb(s, c, r, col, seg=12, rows=8, rx=0., ry=0., rz=0., shade=None, pen=None, w=None):
        """A round thing, turned."""
        r = np.broadcast_to(np.asarray(r, float), 3); m = np.array(Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X')); c = np.asarray(c, float); F = lambda a, b: c + (np.stack([np.cos(a) * np.sin(b) * r[0], np.sin(a) * np.sin(b) * r[1], np.cos(b) * r[2]], -1)) @ m.T
        n = few(seg, 6); s.sheet(F, np.arange(n) / n * TAU, np.linspace(.0001, np.pi - .0001, few(rows, 5)), col, w=w, shade=shade, pen=pen, about=c); return F

UP, FWD, AXIS = V3(0, 0, 1), V3(0, -1, 0), V3(1, 0, 0)
turn = lambda a: (np.asarray(a, float) + np.pi) % TAU - np.pi                                  # an angle, the short way round
G_ = lambda v, c, w: np.exp(-((v - c) / w) ** 2)
FRONT = -math.pi / 2

class Figure:
    """Somebody. The measurements are what they always were; what is hung on them is drawn afresh."""
    def __init__(s, name, p):
        import zlib
        s.name, s.p = name, p; g = s.g = Skin(name); h = s.h = p['h']; hd = s.hd = p.get('head', .15); leg = s.leg = p.get('leg', .46) * h; sw = s.sw = p.get('sw', .115) * h; hw = s.hw = p.get('hw', .085) * h; zn = s.zn = h - 2 * hd * .97; s.belly = p.get('belly', 0)
        s.skin, s.hair, s.top, s.bot, s.trim = C(p['skin']), C(p.get('hair') or '#2b2636'), C(p['top']), C(p['bot']), C(p['trim']); s.child = p.get('child', False); s.fat = p.get('fat', 1.); s.rd = p.get('round', 0); s.fit = p['fit']; s.lean = p.get('lean', 0.) * h; s.dice = np.random.default_rng(zlib.crc32(name.encode()))
        s.wide, s.jaw, s.long = p.get('wide', .92), p.get('jaw', .0), 1.02 + max(0, -p.get('jaw', 0)) * 1.2; s.bones(); s.build()
    def ran(s, a, b): return float(s.dice.uniform(a, b))
    def zs(s, t): return s.leg + (s.zn - s.leg) * t
    def bones(s):
        g, h, hd, leg, sw, hw, zn, lean, p = s.g, s.h, s.hd, s.leg, s.sw, s.hw, s.zn, s.lean, s.p; B = g.B = {}; zs = s.zs
        B['hips'] = (None, V3(0, 0, leg)); B['spine'] = ('hips', V3(0, -lean * .25, zs(.28))); B['chest'] = ('spine', V3(0, -lean * .6, zs(.60))); B['neck'] = ('chest', V3(0, -lean, zs(.97))); B['head'] = ('neck', V3(0, -lean * 1.1, zn + hd * .12)); s.hc = V3(0, -lean * 1.1 - .01, zn + hd * .97)
        ang = math.radians(42); s.ua, s.fa, s.ha = .158 * h * p.get('arm', 1), .142 * h * p.get('arm', 1), .075 * h; J = s.J = {}
        for sd, k in ((1, 'L'), (-1, 'R')):
            d = V3(sd * math.sin(ang), 0, -math.cos(ang)); a = V3(sd * sw, -lean * .85, zs(.86)); J[k] = (a, a + d * s.ua, a + d * (s.ua + s.fa), a + d * (s.ua + s.fa + s.ha), d); B['arm' + k] = ('chest', a); B['fore' + k] = ('arm' + k, J[k][1]); B['hand' + k] = ('fore' + k, J[k][2])
            t = V3(sd * hw * .62, 0, leg - .015 * h); kn = V3(sd * hw * .66, -.004 * h, leg * .53); an = V3(sd * hw * .68, .008 * h, .052 * h); J['l' + k] = (t, kn, an); B['thigh' + k] = ('hips', t); B['shin' + k] = ('thigh' + k, kn); B['foot' + k] = ('shin' + k, an)
        T_ = [-.12, 0, .22, .5, .70, .82, .90, .955, 1.0, 1.08]; b = s.belly
        s.W_ = flow(T_, [hw * 1.02, hw * 1.10, hw * (1 + b * .38), sw * .92 * (1 + b * .10), sw * 1.0, sw * .95, sw * .74, sw * .36 + .016 * h, .037 * h, .034 * h]); s.D_ = flow(T_, [hw * .82, hw * .86, hw * (.84 + b * .06), sw * .74, sw * .67, sw * .57, sw * .46, sw * .24 + .018 * h, .037 * h, .034 * h])
    def build(s):
        s.legs(); s.trunk(); s.arms(); s.head()
        with s.g.on(head=1.): s.hairdo(); s.whiskers()
        s.extras()
    # ---- how big they are, and what carries which part of them
    def sect(s, z):
        """How wide, how deep and how far forward they are at height z (or at many heights)."""
        z = np.asarray(z, float); t = (z - s.leg) / (s.zn - s.leg); w, d = s.W_(t), s.D_(t); x = s.belly * s.hw * .60 * np.where(t > .26, G_(t, .26, .30), G_(t, .26, .36)); y = -s.lean * np.interp(t, [0, .28, .6, .97], [0, .25, .6, 1.]) - x; d = d + x
        if s.rd: q = (t - .36) / np.where(t > .36, .66, .62); e = np.sqrt(np.maximum(0, 1 - q * q)); e = np.where((q < 0) & (s.fit in ('robe', 'tunic')), np.maximum(e, 1 - .10 * np.minimum(1, -q)), e); y = -s.lean * np.interp(t, [0, .28, .6, .97], [0, .25, .6, 1.]) - s.rd * s.h * .20 * e; return np.maximum(w * s.fat, s.rd * s.h * e), np.maximum(d * s.fat, s.rd * s.h * .98 * e), y
        f = 1 + (s.fat - 1) * smooth(.92, .40, t); return w * f, d * (1 + (s.fat - 1) * smooth(1., .5, t)), y
    def hang(s, z):
        z = np.asarray(z, float); w, d, y = s.sect(z); b = s.zs(.27); W, D_, Y = s.sect(b); k = smooth(b, b - .02 * s.h, z) * (.97 if s.belly > .2 and not s.rd else 0.); w2, d2 = np.maximum(w, W * k), np.maximum(d, D_ * k); return w2, d2, np.where(d2 > d, Y * k + y * (1 - k), y)
    def wz(s, z): t = (z - s.leg) / (s.zn - s.leg); w = mixw({'hips': 1.}, {'spine': 1.}, float(smooth(.05, .32, t))); return mixw(w, {'chest': 1.}, float(smooth(.4, .66, t)))
    def legw(s, x, z, lo):                                                                    # skirts follow the legs
        robe = s.fit == 'robe'; k = float(smooth(s.leg, lo if not robe else s.leg * .42, z)); q = float(smooth(-s.hw * .7, s.hw * .7, x)); w = mixw({'hips': 1.}, {'thighL': q, 'thighR': 1 - q}, k * (.94 if robe else .85)); kz = s.J['lL'][1][2]; h = s.h
        if robe: s_ = float(smooth(kz + .075 * h, kz - .075 * h, z)); w = {'hips': w['hips'] * (1 - s_), **{b_ + k_: v * u for k_, v in (('L', w['thighL']), ('R', w['thighR'])) for b_, u in (('thigh', 1 - s_), ('shin', s_ * (1 + w['hips'] / max(1e-6, 1 - w['hips']))))}}      # and below the knee they hang from it, or sitting down would be a different sort of picture
        return w
    def hung(s, lo): return lambda q: s.wz(q[2]) if q[2] > s.leg else s.legw(q[0], q[2], lo)
    # ---- feet and legs
    def legs(s):
        g, h, p, leg, hw = s.g, s.h, s.p, s.leg, s.hw; sc = C(p.get('shoe', '#7a4a35'))
        for sd, k in ((1, 'L'), (-1, 'R')):
            t, kn, an = s.J['l' + k]; foot, shin, thigh = {'foot' + k: 1.}, {'shin' + k: 1.}, {'thigh' + k: 1.}; peg = p.get('peg') == k; fw = .0345 * h * (1.12 if s.child else 1)
            if peg: g.loft([(V3(kn[0], kn[1], z), V3(r * h, 0, 0), V3(0, r * h, 0), shin) for z, r in ((0, .017), (.02 * h, .021), (leg * .30, .024), (leg * .46, .033), (leg * .56, .040))], C('#a9764a'), few(12))
            else:                                                                             # a slipper, with a flat sole and a little opinion at the toe
                q = [0, .06, .2, .4, .6, .8, .93, 1]; Y, X, T_, B_ = (flow(q, v) for v in ([.041, .037, .016, -.018, -.055, -.090, -.108, -.117], [.12, .66, .90, .90, 1.03, .84, .46, .10], [.022, .041, .049, .046, .035, .027, .030, .038], [.012, .002, 0, 0, 0, .001, .012, .030])); pw_ = lambda v, e: np.sign(v) * np.abs(v) ** e
                F = lambda a, v, o=an, f=fw: np.stack([o[0] + sd * .07 * h * np.maximum(0, -Y(v)) + pw_(np.cos(a), .82) * f * X(v), o[1] + Y(v) * h, ((T_(v) + B_(v)) / 2 + (T_(v) - B_(v)) / 2 * pw_(np.sin(a), .78)) * h], -1); n = few(14, 8)
                with g.nib(.85): g.sheet(F, np.arange(n) / n * TAU, flow([0, .5, 1], [0, .5, 1])(np.linspace(0, 1, few(13, 7))), sc, foot, caps=(1, 1)); p.get('boots') or g.trace(F, [(math.pi / 2 - 1.15, .16), (math.pi / 2 - .7, .36), (math.pi / 2, .47), (math.pi / 2 + .7, .36), (math.pi / 2 + 1.15, .16)], foot, .8, n=14)
                if not p.get('boots'): g.limb(an + [0, 0, -.012 * h], an + [0, 0, .082 * h], [.026 * h, .023 * h, .026 * h], s.skin, foot, shin, 9)
                else:
                    bz = flow([0, .2, .55, .9, 1], np.array([-.030, .010, .055, (leg * .42 - an[2]) / h - .012, (leg * .42 - an[2]) / h]) * h); br = flow([0, .2, .55, .9, 1], np.array([.030, .034, .037, .050, .053]) * h); B_ = lambda a, v: np.stack([an[0] + (kn[0] - an[0]) * np.clip(v, 0, 1) + br(v) * np.cos(a), an[1] + (kn[1] - an[1]) * np.clip(v, 0, 1) + br(v) * np.sin(a) * 1.06, an[2] + bz(v)], -1)
                    n = few(18, 9); g.sheet(B_, np.arange(n) / n * TAU, np.linspace(0, 1, few(9, 5)), sc, lambda q: mixw(foot, shin, float(smooth(an[2] + .01 * h, an[2] + .05 * h, q[2]))), th=.007 * h, up=1, rims=(0, 1, 0, 0), pen=lambda a, v: .04 + .80 * smooth(.05, .30, v)); [g.trace(B_, [(FRONT - .9, q0), (FRONT, q0 - .05), (FRONT + .8, q0 + .01)], foot, .7, 'both', n=9) for q0 in (.34,)]
            pw = p.get('pants', 1.) * min(1.12, max(.62, hw / (.088 * h))) * {'robe': .74, 'coat': .90, 'tunic': .86}.get(s.fit, 1.); zz = [leg + .012 * h, leg * .86, leg * .70, leg * .53, leg * .38, .150 * h, .110 * h, .086 * h, .072 * h, .062 * h]; rr = [.050, .071, .071, .066, .067, .070, .063, .044, .036, .034]
            if p.get('boots'): zz = [leg + .012 * h, leg * .86, leg * .70, leg * .56, leg * .48, leg * .42, leg * .38]; rr = [.050, .071, .074, .073, .068, .054, .046]
            if s.fit in ('tunic', 'robe'):                                                    # legs stay inside the cloth when they swing; below the hem they are as wide as they like
                tl, ff = (p.get('hemz', .30) * h, .32) if s.fit == 'tunic' else (0., p.get('flare', .55))
                if tl: zz, rr = zip(*sorted(list(zip(zz, rr)) + [(tl - .012 * h, float(np.interp(tl - .012 * h, zz[::-1], rr[::-1])))], reverse=True))
                else: zz, rr = zip(*[(z, r) for z, r in zip(zz, rr) if z < leg * .5])
                def slim(z, r): lim = hw * .93 * (1 + ff * max(0, (leg * 1.05 - z) / leg) ** .8); return r if z < tl - .02 * h else min(r, max(.028 * h, lim - .66 * hw) / (h * pw), lim * .80 / (h * pw))
                rr = [slim(z, r) for z, r in zip(zz, rr)]
            if peg: zz, rr = zip(*([(z, r) for z, r in zip(zz, rr) if z > leg * .52] + [(leg * .50, .052)]))       # trouser rolled up over it, as he likes it seen
            zr = sorted(zip(zz, rr)); zr = [q for i, q in enumerate(zr) if i == 0 or q[0] - zr[i - 1][0] > .006 * h]; zz, rr = np.array(zr).T; RAD = flow(zz, rr * h * pw); cx, cy = flow([an[2], kn[2], t[2] + .03 * h], [an[0], kn[0], t[0]]), flow([an[2], kn[2], t[2] + .03 * h], [an[1], kn[1], 0])
            def L(a, v, z0=zz[0], z1=zz[-1]): z = z0 + (z1 - z0) * np.asarray(v, float); r = RAD(z) * (1 + (0 if peg else .055) * np.cos(np.asarray(a) * 7 + sd) * smooth(.150 * h, .085 * h, z) * smooth(.060 * h, .078 * h, z)); return np.stack([cx(z) + r * np.cos(a), cy(z) + r * np.sin(a), z], -1)
            def W(q): z = q[2]; w = mixw(shin, thigh, float(smooth(kn[2] - .06 * h, kn[2] + .06 * h, z))); return mixw(w, {'hips': 1.}, .6 * float(smooth(leg * .84, leg, z)))
            V_ = lambda z: (z - zz[0]) / (zz[-1] - zz[0]); n = few(16, 8); vv = np.unique(np.r_[np.linspace(0, 1, few(9, 5)), np.clip(V_(np.linspace(.066, .16, few(6, 3)) * h), 0, 1) if not (peg or p.get('boots') or s.fit == 'robe') else 0]); g.sheet(L, np.arange(n) / n * TAU, vv, s.bot, W, th=.006 * h, up=1, rims=(1, 0, 0, 0)); s.L = L
            if s.fit != 'robe':
                if not peg and not p.get('boots'): [g.trace(L, [(FRONT + a, V_(.080 * h)), (FRONT + a * .92, V_(.080 * h) + b)], W, .7, 'out', n=5) for a, b in ((-.95, .10), (-.30, .15), (.42, .12), (1.1, .09))]
                a0 = FRONT + sd * .95; kz = V_(kn[2]); (s.fit != 'coat' and kz < .92 and leg * .53 < (p.get('hemz', .30) * h - .055 * h if s.fit == 'tunic' else 9)) and [g.trace(L, [(a0, kz + e), (a0 - sd * .55, kz + e - .03 - i * .015), (a0 - sd * (1.0 - .35 * i), kz + e - .02 - i * .03)], W, .65, 'out', n=7) for i, e in enumerate((s.ran(-.02, .03), .085)) if s.ran(0, 1) > .25 + .4 * i]
        if s.fit in ('vest', 'coat'):                                                         # the seat of them, up to the sash
            z1 = s.zs(p.get('sashz', .17)) + .012 * h; Z = np.array([leg * .80, leg * .83, leg * .90, leg, s.zs(.07), z1]); K = flow(Z, [.10, .62, .96, 1.05, 1.04, 1.02]); o_ = (hw * .62 + .068 * h * pw) / float(s.sect(leg)[0]); KW = flow(Z, [.10, .80 * o_, .985 * o_, max(1.05, .93 * o_), max(1.04, .55 + .5 * o_), 1.02]); n = few(24, 10)
            s.K, s.KW = K, KW; F = lambda a, v: (lambda z: (lambda q: np.stack([q[0] * KW(z) * np.cos(a), q[2] + q[1] * K(z) * 1.03 * np.sin(a), z], -1))(s.sect(np.maximum(z, leg - .02 * h))))(z1 + (Z[0] - z1) * np.asarray(v, float))
            g.sheet(F, np.arange(n) / n * TAU, np.linspace(0, 1, few(11, 5)), s.bot, lambda q: mixw({'hips': 1.}, s.wz(q[2]), .5) if q[2] > leg else {'hips': 1.}, caps=(0, 1), shade=lambda P, N: unit(N * [1, 1, .06]), pen=lambda u, v: .84 - .74 * smooth(.62, .85, v))
            if s.fit == 'vest': [g.trace(F, [(FRONT + x, .30), (FRONT + x * .55, .55), (FRONT + x * .16, .74)], {'hips': 1.}, .7, 'out', n=8) for x in (-.62, .55)]
    # ---- what they have on
    def cloth(s, lo, flare, pad, topz=.985, gap=None, folds=(), sway=0., plump=0., neck=None):
        """A garment hung on the trunk. This makes the rule for it: how far round (or, if it is open down the front, 0..1 from one edge to the other), and 0 at the neck to 1 at the hem."""
        h, leg = s.h, s.leg; zt = s.zs(topz); ph = s.ran(0, TAU)
        def F(u, v, plain=False):
            u, v = np.asarray(u, float), np.asarray(v, float); z = zt + (lo - zt) * v; a = u if gap is None else FRONT + gap(v) + (TAU - 2 * gap(v)) * u
            if neck: dp, hw_, pw = neck; z = z - dp * h * np.maximum(0, 1 - np.abs(turn(a - FRONT)) / hw_) ** pw * np.maximum(0, 1 - v / F.v(s.zs(.45))) ** 1.5
            w, d, y = (s.hang if s.fit in ('robe', 'tunic', 'coat') and lo < leg * .9 else s.sect)(np.maximum(z, leg - .02 * h)); f = 1 + flare * np.maximum(0, (leg * 1.05 - z) / leg) ** .8; r = np.ones_like(z + a)
            if not plain:
                for a0, dep, z0, sp, dr in folds: k = smooth(z0, lo, z) if z0 > lo else 0; e = turn(a - (a0 - dr * (1 - v))); r = r - dep * k * np.exp(-np.abs(e / sp) ** 1.35) + dep * .42 * k * np.exp(-(e / (sp * 2.3)) ** 2)
            pl = 1 + plump * G_(z, s.zs(.29), .035 * h); zz = z - sway * h * smooth(.6, 1, v) * np.sin(2 * a + ph)
            return np.stack([w * pad * f * pl * np.cos(a) * r, y + np.maximum(d * pad * f, d * pad) * pl * np.sin(a) * r, zz * np.ones_like(r)], -1)
        F.v = lambda z: (z - zt) / (lo - zt); F.folds = folds; F.lo = lo; return F
    def wear(s, F, col, us, vs, loop=True, lining=None, up=2, th=.0075, w=None, rims=(0, 1, 1, 1), calm=.7):
        U, V = np.meshgrid(us, vs); N0 = s.g.face_of(F(U, V, True), loop); w = w or s.hung(F.lo); s.g.sheet(F, us, vs, col, w, loop, th * s.h, lining, up, shade=lambda P, N: unit(N * (1 - calm) + N0 * calm), rims=rims); return w
    def pleats(s, lo, n=7, dep=.06, z0=None):
        """Where the cloth folds: seven or so, never evenly."""
        z0 = z0 or s.zs(.10); base = np.array([-.30, .34, -.98, 1.08, -1.75, 1.82, -2.5, 2.62, 3.1][:n]); return [(FRONT + b + s.ran(-.10, .10), dep * s.ran(.75, 1.2), z0 - (z0 - lo) * s.ran(.0, .35), s.ran(.13, .19), s.ran(-.05, .05)) for b in base]
    def creases(s, F, w, wid=.85, sash=None):
        for a0, dep, z0, sp, dr in F.folds:
            if s.ran(0, 1) < .38 or not s.p.get('sash') and s.ran(0, 1) < .2: s.ran(0, 1); continue                 # not every fold needs saying
            v0 = F.v(z0 - (z0 - F.lo) * s.ran(.10, .45)); s.g.trace(F, [(a0 - dr * (1 - v0), v0), (a0 - dr * (1 - (v0 + 1) / 2) + .012, (v0 + 1) / 2), (a0, .992)], w, wid, 'in', n=12)
        if sash: [s.g.trace(F, [(FRONT + a, F.v(sash) + q * .015), (FRONT + a * .96 + .03, F.v(sash) + q * (.015 + ln * s.ran(.7, 1.3)))], w, .7, 'out', n=6) for a, q, ln in ((-.62, 1, .10), (-.16, 1, .07), (.52, 1, .11), (.95, 1, .07), (-.42, -1, .06), (.34, -1, .07), (math.pi + .4, 1, .09), (math.pi - .3, 1, .12), (math.pi + .1, -1, .06)) if s.ran(0, 1) > (.55 if s.child else .35)]
    def trunk(s):
        g, h, p, leg, zs, fit = s.g, s.h, s.p, s.leg, s.zs, s.fit; n = few(30, 13); q_ = np.arange(n) / n; round_ = FRONT + TAU * q_ - (.45 if D[1] else .2) * np.sin(TAU * q_); shirt = C(p.get('shirt', p['top'])); sz = zs(p.get('sashz', .17))
        def N_(a, v): z = zs(.78) + (s.zn + s.hd * .45 - zs(.78)) * np.asarray(v, float); w, d, y = s.sect(np.minimum(z, zs(1.))); up = smooth(zs(.9), zs(1.), z); k = .84 + .09 * smooth(zs(.84), zs(.97), z); return np.stack([np.maximum(w * k, .031 * h) * np.cos(a), y * (1 - up) - s.lean * (.97 + .11 * smooth(s.zn, s.zn + .05 * h, z)) * up + np.maximum(d * k, .031 * h) * np.sin(a), z * np.ones_like(np.asarray(a) * 1.)], -1)
        g.sheet(N_, round_, np.linspace(0, 1, few(12, 6)), s.skin, lambda q: s.wz(q[2]) if q[2] < zs(.92) else mixw(mixw({'chest': 1.}, {'neck': 1.}, float(smooth(zs(.92), zs(1.), q[2]))), {'head': 1.}, float(smooth(s.zn - .01 * h, s.zn + s.hd * .3, q[2]))))
        vee = p.get('vee', (.060, .62, 1.) if fit in ('coat',) else (.022, 1.5, 1.4))
        if fit in ('coat', 'vest'):
            I = s.cloth(leg, 0, .965, .962, neck=vee); g.sheet(I, round_, np.r_[0, .035, np.linspace(.09, 1, few(14, 7))], shirt, lambda q: s.wz(q[2]), th=.006 * h, up=0, rims=(1, 0, 0, 0))
            g.trace(I, [(FRONT, .01), (FRONT + .02, .13), (FRONT + .01, .26)], {'chest': 1.}, .7, 'out', n=8)
        if fit == 'robe' or fit == 'tunic':
            lo = .062 * h if fit == 'robe' else p.get('hemz', .30) * h; fl = p.get('flare', .55) if fit == 'robe' else .32; F = s.cloth(lo, fl, 1.1, .985, folds=s.pleats(lo, 9 if fit == 'robe' else 5 if s.child else 7, .062 if fit == 'robe' else .050), sway=.005, plump=.035 if p.get('sash') else 0, neck=vee); hem = .030 * h / (zs(.985) - lo)
            e0 = 0 if p.get('style') == 'scarf' else .022; vs = np.unique(np.r_[0, e0, flow([0, .35, 1], [e0, .30, 1 - hem])(np.linspace(0, 1, few(21 if fit == 'robe' else 17, 9))), 1 - hem, 1]); us = np.sort(np.r_[np.arange(few(36, 14)) / few(36, 14) * TAU, [.09, .26] if D[1] else [], [TAU - .09, TAU - .26] if D[1] else []]) + FRONT; w = s.wear(F, lambda u, v: s.trim if v > 1 - hem or v < e0 else s.top, us, vs, up=2, rims=(1, 1, 0, 0)); s.creases(F, w, sash=sz if p.get('sash') else None)
            if p.get('style') != 'scarf': g.trace(F, [(FRONT, e0), (FRONT + .03, F.v(zs(.84))), (FRONT + .02, F.v(zs(.72)))], {'chest': 1.}, .75, 'out', n=8)      # the slit you get your head through
        if fit == 'coat': s.coat()
        if fit == 'vest':
            lo = sz + .026 * h; gap = flow([0, .20, .55, 1], [.80, .60, .52, .74]); F = s.cloth(lo, .10, 1.10, .945, gap=gap); m = few(26, 12); us = np.unique(np.r_[0, .035, np.linspace(.035, .965, m), .965, 1]); vw = lambda: s.wear(F, lambda u, v: s.trim if u < .035 or u > .965 else s.top, us, np.linspace(0, 1, few(12, 7)), False, s.trim * .8, None, w=lambda q: s.wz(q[2]))
            with g.above(zs(.97), zs(.90), .070 * h, .105 * h): vw()
            [g.trace(F, [(u, .30), (u + e, .42), (u + e * 1.6, .54)], lambda q: s.wz(q[2]), .7, 'out', n=7) for u, e in ((.17, .02), (.82, -.02))]
        if p.get('apron'): s.apron()
        if p.get('sash'): s.sash(sz)
    def coat(s):
        """Open down the front, turned back at the edges, and longer than it needs to be."""
        g, h, p, leg, zs = s.g, s.h, s.p, s.leg, s.zs; lo = p.get('hemz', .22) * h; gap = flow([0, .14, .42, .60, 1], [1.15, .72, .50, .52, .70]); fo = [(FRONT + a, d * s.ran(.8, 1.2), zs(.05), .15, s.ran(-.04, .04)) for a, d in ((-1.32, .055), (1.30, .055), (-2.05, .06), (2.12, .06), (-2.75, .07), (2.86, .05))]
        F = s.cloth(lo, .72, 1.24 if s.rd == 0 else 1.12, .955, gap=gap, folds=fo, sway=.004); e = .042; m = few(34, 14); us = np.unique(np.r_[0, e, np.linspace(e, 1 - e, m), 1 - e, 1]); vs = np.linspace(0, 1, few(18, 9))
        with g.above(zs(.99), zs(.93), .070 * h, .105 * h): w = s.wear(F, lambda u, v: s.trim if u < e or u > 1 - e else s.top, us, vs, False, s.trim * [.78, .72, .74], None)      # the shirt stays in
        s.F = F
        th = lambda a, v: (turn(a - FRONT) % TAU - gap(v)) / (TAU - 2 * gap(v))
        for a0, dep, z0, sp, dr in fo: v0 = F.v(z0 - (z0 - lo) * s.ran(.05, .4)); q = np.linspace(v0, .992, 12); P, N = g.lie(F, th(a0 - dr * (1 - q), q), q, V3(0, 0, 0) + np.c_[q * 0, q * 0, zs(.955) + (lo - zs(.955)) * q]); g.stroke(P, N, w, .85, 'in')
        for a0, v0, v1 in ((math.pi + FRONT, .10, .55),): q = np.linspace(v0, v1, 12); P, N = g.lie(F, th(a0, q), q, np.c_[q * 0, q * 0, zs(.955) + (lo - zs(.955)) * q]); g.stroke(P, N, w, .6, 'both')
    def apron(s):
        g, h, p, leg = s.g, s.h, s.p, s.leg; z1, z0 = s.zs(.60 if s.rd else .26), .20 * h; k = 1.17 if s.rd else 1.20
        def F(x, v): z = z1 + (z0 - z1) * np.asarray(v, float); w, d, y = (s.sect if s.rd else s.hang)(np.maximum(z, leg - .02 * h)); f = 1 + .32 * np.maximum(0, (leg * 1.05 - z) / leg) ** .8; a = FRONT + np.asarray(x) * (.86 - .30 * smooth(.45, 0, v)); return np.stack([w * k * f * np.cos(a), y + d * k * f * np.sin(a) - .006 * h * np.cos(np.asarray(x) * 7) * v, z * np.ones_like(a)], -1)
        W = s.hung(.2 * h); g.sheet(F, np.linspace(-1, 1, few(15, 7)), np.linspace(0, 1, few(11, 6)), C(p['apron']), W, False, .006 * h, about=V3(0, 0, .5 * h)); [g.trace(F, [(x, .55), (x * 1.05, .98)], W, .75, 'in', about=V3(0, 0, .5 * h)) for x in (-.42, .30)]
    def sash(s, z0):
        g, h, p = s.g, s.h, s.p; sc = C(p['sash']); k = 1.13 if s.rd else {'robe': 1.18, 'tunic': 1.18, 'vest': 1.05}.get(s.fit, 1.07); tk = .030 * h; n = few(26, 12); sect = s.hang if s.fit in ('robe', 'tunic') else s.sect
        def F(a, v): v = np.asarray(v, float); z = z0 + (v - .5) * tk * 1.9 + .006 * h * np.cos(a - FRONT); w, d, y = sect(z); b = 1 + .055 * np.sin(np.pi * v) ** .7 - .018 * G_(v, .5 + .16 * np.sin(np.asarray(a) * 1.0 + .6), .07); kw, kd = (np.maximum(k, s.KW(z) + .025) * b, np.maximum(k, s.K(z) * 1.03 + .025) * b) if s.fit == 'vest' else (k * b, k * b); return np.stack([w * kw * np.cos(a), y + d * kd * np.sin(a), z], -1)
        W = lambda q: s.wz(q[2]); g.sheet(F, np.arange(n) / n * TAU + FRONT, np.linspace(0, 1, few(8, 4)), sc, W, th=.007 * h, up=1, rims=(1, 1, 0, 0)); [g.trace(F, [(FRONT + a, .5 + .16 * math.sin(FRONT + a + .6)), (FRONT + (a + b) / 2, .5 + .16 * math.sin(FRONT + (a + b) / 2 + .6)), (FRONT + b, .5 + .16 * math.sin(FRONT + b + .6))], W, .7, 'both', n=12) for a, b in (((-1.5, -.12), (.5, 1.9), (2.4, 4.2)) if s.fit != 'coat' else ((-.62, -.12), (.2, .62)))]
        kx = s.ran(-.030, .036) * h; kx = kx if abs(kx) > .014 * h or s.fit == 'coat' else kx + math.copysign(.014 * h, kx); kx = max(kx, .012 * h) if s.name == 'tamra' else kx; o_ = math.copysign(1, kx); fy = float(F(np.array(FRONT + kx / (.17 * h)), np.array(.5))[1]) - .006 * h; tl = s.ran(.72, .92) if s.child else s.ran(.85, 1.15); hips = mixw({'hips': 1.}, s.wz(z0), .6); dn = z0 - tk
        for x1, ln, tw in ((kx / h + .022 * o_, .150 * tl, .10 * o_), (kx / h - .018 * o_, .118 * tl * s.ran(.8, 1.1), -.06 * o_)):                               # two ends, hanging how they fell
            P = bend([V3(kx, fy - .002 * h, z0), V3(kx + (x1 - kx / h) * .5 * h, fy - .016 * h, z0 - ln * .45 * h), V3(x1 * h, fy - .010 * h, z0 - ln * h)], np.linspace(0, 1, 9)); T_ = unit(np.gradient(P, axis=0)); Wd = flow([0, .25, 1], [.010 * h, .017 * h, .024 * h])
            def E(x, v, P=P, Wd=Wd, tw=tw): v = np.asarray(v, float); x = np.asarray(x, float); i = np.clip(v, 0, 1) * (len(P) - 1); c = np.stack([np.interp(i, range(len(P)), P[:, j]) for j in range(3)], -1); return c + np.stack([x * Wd(v), -.004 * h * np.cos(x * 2.2) - x * tw * .05 * h * v, -.010 * h * x * smooth(.8, 1, v)], -1)
            g.sheet(E, np.linspace(-1, 1, few(5, 3)), np.linspace(0, 1, few(8, 4)), sc, {'hips': 1.}, False, .005 * h, about=V3(0, 0, z0)); g.trace(E, [(-.15, .18), (.1, .6), (.05, .95)], {'hips': 1.}, .6, 'out', n=8, about=V3(0, 0, z0))
        g.orb((kx, fy - .006 * h, z0), (.020 * h, .015 * h, .021 * h), sc, 10, 7, w=hips); 
    # ---- arms and hands
    def arms(s):
        g, h, p = s.g, s.h, s.p; slv = C(p.get('sleeve', p['top'])); full = p.get('slv', 1.); aw = p.get('armw', 1.); ra = .037 * h * aw * (1.08 if s.fit == 'coat' else .98); fl = p.get('cuff', 1.25); ln = s.ua + s.fa; chest = {'chest': 1.}
        for sd, k in ((1, 'L'), (-1, 'R')):
            a, e, wr, tip, d = s.J[k]; wa, wf, wh = {'arm' + k: 1.}, {'fore' + k: 1.}, {'hand' + k: 1.}; end = ln * full; out = unit(np.cross(FWD, d)) * sd                      # out: away from the body
            st = min(ln - .05 * h, end - .045 * h); r0 = ra / (1.08 if s.fit == 'coat' else .98)                          # bare arm only where the sleeve ends: skin must not show through cloth
            if st < s.ua * .98: g.limb(a + d * .07 * h, wr + d * .012 * h, np.array([.78, .82, .76, .78, .72, .60, .50 / aw ** .6]) * r0, s.skin, wa, wf, 12, bend=(s.ua - .07 * h) / (ln - .058 * h))
            else: g.limb(a + d * st, wr + d * .012 * h, np.array([.70, .72, .66, .56, .50 / max(1, aw) ** .6]) * r0, s.skin, wf, None, 11)
            dz = V3(0, 0, -max(0., a[2] + ra - s.zs(.935))); pts = [a + V3(-sd * .046 * h, 0, .004 * h) + dz, a + V3(-sd * .012 * h, 0, .002 * h) + d * .006 * h + dz, a + d * min(.07 * h, end * .45) + dz * .7, a + d * min(s.ua, end * .74), a + d * end]; tq = np.r_[0, np.cumsum(np.linalg.norm(np.diff(np.array(pts), axis=0), axis=1))]; tq /= tq[-1]; CL = CubicSpline(tq, np.array(pts), bc_type='natural'); L_ = float(np.linalg.norm(np.diff(np.array(pts), axis=0), axis=1).sum())
            wide = 1 + (fl - 1) * .42; s1 = min(max(1., .35 * h / L_), 2.0); q_ = np.array([0, .03, .09, .17, .27, .38, .55, .78, 1.0]); q_ = np.where(q_ < .4, q_ * s1, 1 - (1 - q_) * (1 - .38 * s1) / .62); RAD = flow(q_, np.array([.08, .36, .60, .84, 1.02, 1.09, 1.06, 1.04 * wide, 1.02 * fl]) * ra); oval = .16 * (fl - 1)
            def S(f, q):                                                                         # f: 0 the outside of the arm, pi/2 the front of it
                f, q = np.broadcast_arrays(np.asarray(f, float), np.asarray(q, float)); c = CL(np.clip(q, 0, 1)); T = unit(CL(np.clip(q, 0, 1), 1)); u = unit(np.cross(FWD, T)) * sd; r = RAD(q)[..., None]; droop = ((.045 if not p.get('roll') else 0.) * h * (fl - 1) * smooth(.55, 1, q) * (.5 - .5 * np.sin(f)) - .004 * h * np.cos(2 * f) * smooth(.8, 1, q))[..., None]
                return c + u * r * np.cos(f)[..., None] + FWD * r * (1 + oval * smooth(.5, 1, q))[..., None] * np.sin(f)[..., None] + d * droop
            def W(q): t = float(np.dot(q - a, d)); w = mixw(mixw(wa, chest, .45 * float(smooth(.05 * h, -.02 * h, t))), wf, float(smooth(s.ua - .045 * h, s.ua + .045 * h, t))); return w
            n = few(18, 9); u_ = np.arange(n) / n * TAU; vs = np.r_[0, .012, .03, .06, .10, .16][:: 1 if D[1] else 2]; vs = np.r_[vs, np.linspace(.24, 1, few(11, 5))]; roll = p.get('roll'); g.sheet(S, u_, vs, slv, W, th=.006 * h, up=2, caps=(1, 0), pen=lambda f, v: .02 + .82 * smooth(.05, .22 * s1, v)); q_e = min(.9, (s.ua + .03 * h) / L_)
            if end > s.ua * 1.02:
                e0, e1 = s.ran(-.015, .02), s.ran(.4, .9); g.trace(S, [(e1, q_e + e0 + .035), (e1 + .6, q_e + e0), (e1 + 1.35, q_e + e0 + .012)], W, .8, 'both', n=9); s.ran(0, 1) > .45 and g.trace(S, [(e1 + .55, q_e + e0 + .075), (e1 + .95, q_e + e0 + .040), (e1 + 1.45, q_e + e0 + .032)], W, .6, 'both', n=8); g.trace(S, [(-2.7, q_e + .02), (-1.9, q_e + .035)], W, .6, 'out', n=6)
            g.trace(S, [(2.35, .15), (2.6, .24), (2.75, .36)], W, .7, 'out', n=8); g.trace(S, [(-2.35, .15), (-2.6, .24), (-2.75, .34)], W, .7, 'out', n=8)
            if roll:
                rc = C(roll); re = float(RAD(1.)); c1 = CL(1.); hh = .052 * h
                def K(f, v): f, v = np.broadcast_arrays(np.asarray(f, float), np.asarray(v, float)); r = re * (1.10 + .16 * np.sin(np.pi * np.clip(v * .9 + .05, 0, 1)) ** .6 + .05 * v)[..., None]; return c1 + out * r * np.cos(f)[..., None] + FWD * r * (1 + oval) * np.sin(f)[..., None] + d * ((v - .72) * hh - .006 * h * np.cos(f))[..., None]
                g.sheet(K, u_, np.linspace(0, 1, few(7, 4)), rc, W, th=.010 * h, up=1, rims=(1, 1, 0, 0)); g.trace(K, [(math.pi / 2 - .9, .3), (math.pi / 2 - .2, .55), (math.pi / 2 + .5, .62)], W, .6, 'both', n=9)
            s.hand(k, sd)
    def noodle(s, P, rad, col, w, seg=8, n=8, flat=None):
        """A finger, more or less."""
        g = s.g; n = few(n, 5); q = np.linspace(0, 1, n) ** .9; C_ = bend(P, q); T = unit(np.gradient(C_, axis=0)); r = flow(np.linspace(0, 1, len(rad)), rad)(q); u0 = unit(np.cross(T[0], AXIS if abs(T[0][0]) < .8 else FWD)); R_ = []
        for i in range(n): u0 = unit(u0 - T[i] * (u0 @ T[i])); R_.append((C_[i], u0 * r[i], np.cross(T[i], u0) * r[i], w if isinstance(w, dict) else w(q[i])))
        g.loft(R_, col, few(seg, 5))
    def hand(s, k, sd):
        """A palm, four fingers that keep each other company, and a thumb looking for something to do."""
        g, h = s.g, s.h; _, _, wr, _, d = s.J[k]; hs = .0355 * h * (1.10 if s.child else 1) * s.p.get('armw', 1.) ** .5; palm = unit(np.cross(d, FWD)) * sd; w = {'hand' + k: 1.}; q = [0, .2, .5, .8, 1]; X, A_, B_ = (flow(q, v) for v in (([-.16, .22, .74, 1.12, 1.36], [.46, .62, .90, .93, .70], [.42, .42, .44, .37, .22]) if D[1] else ([-.16, .22, .74, 1.4, 2.1], [.46, .62, .90, .88, .40], [.42, .42, .44, .34, .16])))
        F = lambda a, v: wr + d * (X(v) * hs)[..., None] + FWD * (A_(v) * hs * np.cos(a))[..., None] + palm * ((B_(v) * np.sin(a) + .05) * hs)[..., None]; n = few(12, 7)
        with g.nib(.46):
            g.sheet(F, np.arange(n) / n * TAU, np.linspace(0, 1, few(8, 4)), s.skin, w, caps=(1, 1))
            for o, b, l, r in ((.66, 1.16, .92, .245), (.225, 1.24, 1.04, .255), (-.215, 1.20, .97, .245), (-.63, 1.06, .78, .215)) if D[1] else ():
                b0 = wr + d * (b - .22) * hs + FWD * o * hs; s.noodle([b0, b0 + d * (.22 + l * .45) * hs + FWD * o * .03 * hs + palm * .05 * hs, b0 + d * (.22 + l) * hs + palm * .24 * hs - FWD * o * .06 * hs], np.array([.96, 1.02, 1.0, .90, .42]) * r * hs, s.skin, w)
            b0 = wr + d * .22 * hs + FWD * .46 * hs; s.noodle([b0, wr + d * .66 * hs + FWD * 1.04 * hs + palm * .14 * hs, wr + d * 1.22 * hs + FWD * 1.24 * hs + palm * .24 * hs], np.array([1.0, 1.06, .98, .84, .36]) * .275 * hs, s.skin, w)
    # ---- the head: a broad brow, soft cheeks, a small chin, and a profile you would know in the dark
    def face(s, d):
        """How far out the head goes, that way; d may be many ways at once."""
        d = np.asarray(d, float); x, y, z = d[..., 0], d[..., 1], d[..., 2]; f = smooth(.30, -.45, y); ns = s.p.get('nose', .1); S_ = lambda a, b, v: smooth(a, b, v)
        w = s.wide * (1 + .050 * G_(z, -.36, .24) - .025 * G_(z, .02, .20) - (.31 - s.jaw) * S_(-.44, -1.02, z)); yy = y * .97 * (1 + .03 * S_(0, .4, y)) * (1 - .05 * S_(-.2, -.9, z) * S_(.1, -.2, y)); zz = z * np.where(z > 0, 1., s.long) + .17 * S_(-.25, .55, y) * S_(-.50, -1., z)
        out = -.030 * G_(z, .02, .17) * G_(x, 0, .72) + .020 * G_(z, .46, .26) + .020 * G_(z, -.50, .14) * G_(x, 0, .34) - .012 * G_(z, -.715, .07) * G_(x, 0, .30) + .050 * G_(z, -.90, .15) * G_(x, 0, .30) + .020 * G_(z, -.38, .20) * G_(np.abs(x), .50, .22)
        if ns < .115: out = out + ns * 1.25 * G_(z, -.185, np.where(z > -.185, .125, .055)) * G_(x, 0, np.where(z > -.185, .075, .095))
        return np.stack([x * w, yy, zz], -1) * (1 + out * f)[..., None]
    def at(s, x, z, out=1.):
        """A point on the face."""
        x, z = np.asarray(x, float), np.asarray(z, float); return s.hc + s.face(np.stack(np.broadcast_arrays(x, -np.sqrt(np.maximum(0, 1 - x * x - z * z)), z), -1)) * s.hd * (out if np.isscalar(out) else np.asarray(out)[..., None])
    def on(s, a, z, out=1.):
        """A point on the head: how far round from the middle of the face (+ is their left), and how high."""
        a, z = np.broadcast_arrays(np.asarray(a, float), np.asarray(z, float)); r = np.sqrt(np.maximum(0, 1 - z * z)); return s.hc + s.face(np.stack([np.sin(a) * r, -np.cos(a) * r, z], -1)) * s.hd * (out if np.isscalar(out) else np.asarray(out)[..., None])
    def head(s):
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; hm = {'head': 1.}; ph = np.linspace(.0001, np.pi - .0001, few(24, 12)); ph = np.sort(np.r_[ph, np.linspace(math.acos(.04), math.acos(-.44), few(8, 2))]) if D[1] else ph; ph = ph[np.r_[True, np.diff(ph) > .022]]; n = few(38, 18); t = np.arange(n) / n; A = FRONT + TAU * t - (.55 if D[1] else .25) * np.sin(TAU * t)
        F = lambda a, b: hc + s.face(np.stack([np.cos(a) * np.sin(b), np.sin(a) * np.sin(b), np.cos(b)], -1)) * hd; U, V = np.meshgrid(A, ph); q = (F(U, V) - hc) / hd; m = np.hypot(q[..., 0], q[..., 2]); k = np.where((np.sin(U) >= 0) & (m > 1e-6), 1 / np.maximum(m, 1e-6), 1.); uv = np.clip(np.stack([.5 + .5 * q[..., 0] * k, .5 + .5 * q[..., 2] * k], -1), .003, .997).reshape(-1, 2)
        with g.nib(.9): g.sheet(F, A, ph, s.skin, hm, shade=ball(hc, .86), uv=uv, about=hc, back=lambda u, v: math.sin(u) > .5 and .3 < v < 2.8)
        with g.on(head=1.):
            ns = p.get('nose', .1); nc = mix(s.skin, C('#c0503c'), p.get('nosered', .08)); hook = p.get('hook', 1. if s.jaw < 0 else 0.)
            if ns >= .115:                                                                     # a nose worth having gets a line of its own
                o = lambda z, u: s.at(0, z) + V3(0, -u * hd, 0); k = ns / .16; P = [o(.10, -.05 * k), o(-.02, .16 * ns), o(-.13 - .02 * hook, .72 * ns), o(-.24 - .05 * hook, 1.02 * ns), o(-.315 - .06 * hook, .55 * ns), o(-.33 - .02 * hook, -.04)]; q = np.linspace(0, 1, few(12, 7)); C_ = bend(P, q); R_ = []; T = unit(np.gradient(C_, axis=0)); x = flow([0, .25, .5, .72, .88, 1], np.array([.030, .050 - .010 * hook, .078 - .012 * hook, .105 - .022 * hook, .085, .03]) * k * hd)(q); z = flow([0, .25, .5, .72, .88, 1], np.array([.03, .045, .062, .080 - .012 * hook, .07, .03]) * k * hd)(q)
                for i in range(len(q)): u = AXIS; v = np.cross(T[i], u); R_.append((C_[i], u * x[i], v * z[i], hm))
                with g.nib(.75): g.loft(R_, nc, few(12, 8), shade=ball(s.at(0, -.2, .94), .35))
            for sd in (-1, 1) if p.get('style') != 'scarf' else ():                           # ears that stick out enough to be told things
                c = hc + V3(sd * s.wide * .985, .09, -.15) * hd; r = np.array([.055, .125, .205]) * hd * p.get('ears', 1.); rz, rx = sd * .55, -.14; m = np.array(Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(rx, 3, 'X'))
                with g.nib(.75): g.orb(c, r, mix(s.skin, C('#c0503c'), .10), 11, 8, rx, 0, rz, shade=ball(hc, .5))
                t = np.linspace(2.5, -1.7, 12); ro = .60; dn = np.stack([sd * np.sqrt(1 - ro * ro) * np.ones_like(t), -ro * np.cos(t) * .9, ro * np.sin(t)], -1); g.stroke(c + (dn * r) @ m.T, (dn / r) @ m.T, None, .7, 'both')
                p.get('hoop') and p.get('style') != 'scarf' and g.tube([c + V3(sd * .03, .02 + .17 * math.sin(q), -.34 - .17 * math.cos(q)) * hd for q in np.linspace(0, TAU, few(17, 9))], .024 * hd, SAFF, 5, cap=False)
    # ---- hair
    def cap(s, line, col, vol=.07, back=.05, top=.05, thick=.05, n=(34, 11), edge=.035):
        """Hair as one mass over the skull. line: how low it comes, from the middle of the brow (0) round to the nape (pi)."""
        g, hd, hc = s.g, s.hd, s.hc; PH = flow([q[0] for q in line], [math.acos(max(-.98, min(.98, q[1]))) for q in line])
        def F(a, v): a, v = np.broadcast_arrays(np.asarray(a, float), np.asarray(v, float)); th = np.abs(turn(a - FRONT)); b = v * PH(th); d = np.stack([np.cos(a) * np.sin(b), np.sin(a) * np.sin(b), np.cos(b)], -1); K = 1 + edge + (vol - edge + top * (1 - v) ** 1.5 + back * smooth(1.2, 2.8, th) * np.sin(np.pi * np.clip(v, 0, 1)) ** .8) * (1 - v ** 7); return hc + s.face(np.stack([d[..., 0], d[..., 1], d[..., 2]], -1)) * hd * K[..., None]
        m = few(n[0], 14); g.sheet(F, np.arange(m) / m * TAU + FRONT, np.r_[.001, np.linspace(0, 1, few(n[1], 6))[1:]], col, {'head': 1.}, th=thick * hd, up=1, rims=(0, 1, 0, 0), shade=ball(hc, .75), about=hc); return F
    def strands(s, F, L, wid=.7, ends='in', n=11):
        for P in L: s.g.trace(F, P, {'head': 1.}, wid, ends, n=n, about=s.hc)
    def shine(s, F, L, col, k=1.):
        """Where the light catches it: a few short pointed dabs in a ring, the way they did it when they had one brush and an afternoon."""
        if not D[1]: return
        for a, v0, v1, w in L: q = np.linspace(0, 1, 7); P, N = s.g.lie(F, a + .05 * np.sin(q * 3), v0 + (v1 - v0) * q, s.hc); s.g.patch(P, N, np.sin(np.pi * np.clip(q, .01, .99)) ** .8 * w * .66 * s.hd * k + 1e-5, col, {'head': 1.}, shade=ball(s.hc, .8))
    def tress(s, P, wid, col, thick=.42, seg=7, n=10, k=.75, line=None, w=None):
        """A lock lying on the head, or trying to."""
        s.g.lock(P, np.array(wid) * s.hd, col, thick, seg, None if w is None else [w], s.hc, n, ball(s.hc, k), lean=.7)
        if line and D[1]: C_, T, W_, th = s.g.last; q = np.arange(len(C_)); i0, i1 = int(len(C_) * line[0]), int(len(C_) * line[1]) + 1; N = unit(C_ - s.hc); N = unit(N - T * (N * T).sum(1, keepdims=True)); U = np.cross(T, N); s.g.stroke((C_ + N * (W_ * th * .98)[:, None] + U * (W_ * line[2])[:, None])[i0:i1], N[i0:i1], w or {'head': 1.}, .55, 'both')
    def hairdo(s):
        p = s.p; st = p.get('style'); fn = getattr(s, 'do_' + st, None); fn and fn()
    def do_tamra(s):
        g, hd, hc, hair, p = s.g, s.hd, s.hc, s.hair, s.p; at, on = s.at, s.on; kc = C(p['band']); H_ = lambda *q: hc + V3(*q) * hd; lit_ = mix(hair, C('#6f7fb8'), .42)
        F = s.cap([(0, .44), (.5, .42), (.95, .20), (1.20, -.10), (1.5, -.26), (1.85, -.34), (2.4, -.50), (math.pi, -.62)], hair, .09, .13, .07, .07, (38, 13)); s.strands(F, [[(FRONT + math.pi + a, .30 + abs(a) * .06), (FRONT + math.pi + a * .72, .66), (FRONT + math.pi + a * .30, .97)] for a in (-1.35, -.85, -.36, .30, .92, 1.42)], .75, 'both', 13)
        s.shine(F, [(FRONT + a, .40 + d, .62 + d * .7, w) for a, d, w in ((.95, .0, .060), (1.25, .03, .085), (1.62, -.01, .070), (2.02, .02, .095), (2.40, -.01, .07), (-1.02, .01, .075), (-1.38, -.02, .085), (-1.78, .02, .07), (-2.2, .0, .09), (-2.62, .02, .06))], lit_)
        # the saffron band, with a knot in it
        zb = lambda a: .505 - .27 * smooth(.55, 2.7, np.abs(turn(a - FRONT))); B_ = lambda a, v: s.on(turn(np.asarray(a) - FRONT), zb(a) + (np.asarray(v) - .5) * .205, 1.128 + .030 * np.sin(np.pi * np.clip(v, 0, 1)) + .03 * smooth(1.4, 3., np.abs(turn(np.asarray(a) - FRONT)))); n = few(38, 16); hm = {'head': 1.}
        g.sheet(B_, np.arange(n) / n * TAU + FRONT, np.linspace(0, 1, few(6, 4)), kc, hm, th=.05 * hd, up=1, rims=(1, 1, 0, 0), about=hc, shade=ball(hc, .6)); s.strands(B_, [[(FRONT + math.pi - .75, .30), (FRONT + math.pi - .30, .48)], [(FRONT + math.pi + .75, .66), (FRONT + math.pi + .30, .52)], [(FRONT - .9, .5), (FRONT - .3, .62)], [(FRONT + 1.5, .36), (FRONT + 2.0, .5)]], .6, 'both', 7)
        kn = B_(np.array(FRONT + math.pi), np.array(.5)) + V3(0, .04, 0) * hd; g.orb(kn, V3(.115, .085, .125) * hd, kc, 10, 7, w=hm)
        for P, wd in (([(0, 0, 0), (.16, .16, -.03), (.30, .20, -.24), (.36, .16, -.50)], (.05, .115, .150, .125)), ([(0, 0, 0), (-.10, .18, -.06), (-.17, .24, -.34), (-.16, .20, -.68)], (.05, .110, .145, .115))): g.lock([kn + V3(*q) * hd for q in P], np.array(wd) * hd, kc, .16, 7, c=hc, n=9, shade=ball(hc, .3))
        # a fringe that was cut once, with what there was to hand
        for P, w, ln in (([(-.02, .72), (-.15, .47), (-.26, .245), (-.215, .02)], (.13, .185, .150, .012), (.3, .85, -.35)), ([(-.40, .62), (-.52, .42), (-.605, .20), (-.545, -.04)], (.13, .165, .125, .012), (.3, .8, .3)), ([(.30, .70), (.235, .45), (.11, .225), (-.005, .055)], (.14, .190, .140, .012), (.3, .85, .35)), ([(.36, .66), (.41, .45), (.395, .225), (.29, .02)], (.12, .170, .135, .012), (.3, .85, -.3)), ([(.55, .52), (.66, .33), (.715, .13), (.655, -.08)], (.12, .150, .110, .012), (.35, .8, .3))):
            s.tress([at(x, z, o) for (x, z), o in zip(P, (1.09, 1.150, 1.135, 1.055))], w, hair, .36, 8, 11, .82, ln)
        for sd in (-1, 1):
            s.tress([H_(sd * .84, -.36, .46), H_(sd * 1.045, -.33, .10), H_(sd * 1.055, -.36, -.28), H_(sd * .90, -.47, -.60)], (.10, .165, .140, .012), hair, .42, 8, 11, .8, (.25, .85, sd * -.25)); s.tress([H_(sd * .92, -.02, .20), H_(sd * 1.12, .06, -.12), H_(sd * 1.08, .06, -.42), H_(sd * .92, -.02, -.66)], (.12, .18, .15, .012), hair, .45, 8, 10, .8)
        for P, w in (([(.06, .05, 1.08), (.20, .10, 1.28), (.44, .16, 1.34), (.62, .20, 1.24)], (.13, .115, .075, .008)), ([(-.05, .04, 1.08), (-.14, .06, 1.30), (-.34, .08, 1.42), (-.54, .10, 1.36)], (.13, .11, .07, .008)), ([(.0, .10, 1.08), (.04, .20, 1.30), (.10, .36, 1.40), (.18, .52, 1.36)], (.12, .10, .065, .008))): g.lock([H_(*q) for q in P], np.array(w) * hd, hair, .55, 7, c=H_(0, 0, .6), n=9, shade=ball(H_(0, .1, .8), .5))
        for x, z1 in ((-.42, -.80), (.40, -.83), (-.72, -.62), (.74, -.60)): s.tress([H_(x * .9, .86, -.26), H_(x * 1.02, .86, -.50), H_(x * .86, .70, z1)], (.16, .17, .012), hair, .5, 7, 8, .75)
        s.plait(kc)
    def plait(s, kc):
        """The braid: four bones long, and the bell on the end of it."""
        g, hd, hc, hair = s.g, s.hd, s.hc, s.hair; B = g.B; H_ = lambda *q: hc + V3(*q) * hd; P_ = [H_(0, .92, -.28), H_(0, 1.10, -.9), H_(0, 1.10, -1.6), H_(0, 1.06, -2.25), H_(0, 1.04, -2.9)]; prev = 'head'; m = 13
        for i in range(4): B[f'braid{i}'] = (prev, P_[i]); prev = f'braid{i}'
        for i in range(m):
            t = i / (m - 1) * 3.90; k = min(3, int(t)); c = P_[k] + (P_[k + 1] - P_[k]) * (t - k); r = hd * (.262 - .0125 * i); sd = 1 if i % 2 else -1; w = {f'braid{k}': 1.} if t - k > .25 or not k else {f'braid{k}': .6, f'braid{k - 1}': .4}
            F = g.orb(c + V3(sd * r * .36, .015 * hd, 0), V3(r * .78, r * .86, r * 1.18), hair, 11, 8, 0, sd * .62, 0, shade=ball(c + V3(0, -.1, 0) * hd, .35), w=w); a = math.pi / 2
            if i < m - 1: g.trace(F, [(a - sd * .25, .62), (a + sd * .05, 1.25), (a + sd * .10, 2.05)], w, .5, 'both', n=7, about=c)
        g.cur = {'braid3': 1.}; e = P_[4]; g.tube([e + V3(.115 * math.cos(q), .115 * math.sin(q), .10) * hd for q in np.linspace(0, TAU, few(13, 7))], .055 * hd, kc, 7, cap=False)
        g.lathe([(.05 * hd, -.03 * hd), (.13 * hd, -.09 * hd), (.185 * hd, -.20 * hd), (.20 * hd, -.30 * hd), (.17 * hd, -.42 * hd), (.05 * hd, -.48 * hd)][::-1], C('#f0b83c'), few(16, 9), e); g.stroke([e + V3(.202 * math.cos(q), .202 * math.sin(q), -.315) * hd for q in np.linspace(.2, math.pi - .2, 10)], [V3(math.cos(q), math.sin(q), 0) for q in np.linspace(.2, math.pi - .2, 10)], None, .7); g.orb(e + V3(0, 0, -.46) * hd, .055 * hd, C('#7a4a35'), 8, 6)
    def crop(s, L=.42):
        """Hair that somebody's mother has given up on: brushed to one side, once, this morning."""
        g, hd, hc, hair = s.g, s.hd, s.hc, s.hair; at = s.at; H_ = lambda *q: hc + V3(*q) * hd; lit_ = mix(hair, C('#c0a08c'), .20); old = not s.child and s.h > 1.6
        F = s.cap([(0, L + .06), (.5, L + .02), (.95, L - .12), (1.22, .02), (1.40, -.12), (1.60, .12), (1.95, -.12), (2.4, -.44), (math.pi, -.56)], hair, .075, .07, .05, .06, (36, 12)); s.strands(F, [[(FRONT + a, .22), (FRONT + a * 1.03, .60), (FRONT + a * 1.02, .95)] for a in (1.75, 2.25, 2.8, -1.85, -2.4, -2.95)], .6, 'both')
        s.shine(F, [(FRONT + a, .38 + d, .60 + d, w) for a, d, w in ((.75, .02, .06), (1.10, .0, .085), (1.55, .02, .07), (2.05, -.01, .085), (-.95, .01, .08), (-1.4, -.01, .07), (-1.9, .02, .085), (-2.4, .0, .06))], lit_)
        q = L - .42; F1 = [([(.42, .74), (.20, .60), (-.06, .43 + q), (-.30, .24 + q)], (.14, .205, .160, .012), (.3, .85, .3)), ([(.52, .66), (.40, .50 + q * .5), (.21, .33 + q), (.04, .19 + q)], (.12, .180, .140, .012), (.3, .85, .3)), ([(.10, .80), (-.22, .64), (-.50, .43 + q), (-.66, .17 + q)], (.14, .200, .160, .012), (.3, .85, -.3)), ([(.62, .56), (.68, .40), (.62, .22 + q * .6), (.44, .10 + q * .8)], (.12, .160, .120, .012), (.35, .8, -.2))]
        for P, w, ln in (F1 if not old else F1[:1] + F1[2:3] + F1[3:]): s.tress([at(x, z, o) for (x, z), o in zip(P, (1.08, 1.135, 1.125, 1.05))], w, hair, .40, 8, 10, .8, ln)
        for sd in (-1, 1): s.tress([H_(sd * .86, -.34, .34), H_(sd * .99, -.30, .08), H_(sd * .92, -.33, -.24 if s.child else -.16)], (.12, .115, .012), hair, .45, 7, 8, .8)
        if not old: [g.lock([H_(*c) for c in P], np.array(w) * hd, hair, .55, 7, c=H_(0, 0, .5), n=8, shade=ball(H_(0, .1, .7), .5)) for P, w in (([(.0, .10, 1.06), (.12, .16, 1.24), (.32, .26, 1.24)], (.14, .10, .008)), ([(-.06, .16, 1.05), (-.10, .32, 1.20), (-.24, .50, 1.16)], (.13, .09, .008)))]
        for x, z1 in ((-.36, -.78), (.05, -.84), (.42, -.76)): s.tress([H_(x * .9, .80, -.26), H_(x, .80, -.50), H_(x * .85, .62, z1)], (.17, .16, .012), hair, .5, 7, 7, .75)
        return F
    def do_short(s): s.crop(s.p.get('line', .42))
    def do_flat(s):
        """Short hair with something pulled down over it: only what sticks out."""
        s.under(); [s.tress([s.at(x, z, o) for (x, z), o in zip(P, (.95, 1.02, 1.06, 1.03))], w, s.hair, .34, 8, 9, .8, ln) for P, w, ln in (([(.36, .48), (.20, .38), (.02, .27), (-.16, .16)], (.13, .17, .13, .012), (.3, .85, .3)), ([(.0, .48), (-.22, .40), (-.42, .28), (-.56, .12)], (.13, .16, .12, .012), (.3, .85, -.3)), ([(.62, .44), (.58, .34), (.48, .22), (.32, .12)], (.11, .14, .10, .012), None))]
    def do_puffs(s):
        g, hd, hc, hair, p = s.g, s.hd, s.hc, s.hair, s.p; H_ = lambda *q: hc + V3(*q) * hd; bc = C(p['band'])
        F = s.cap([(0, .50), (.45, .46), (.95, .26), (1.25, .0), (1.5, .06), (1.9, -.16), (2.4, -.42), (math.pi, -.52)], hair, .055, .04, .03, .05, (34, 11)); s.strands(F, [[(FRONT + a * .10, .10), (FRONT + a * .6, .45), (FRONT + a, .97)] for a in (-.02, .55, -.55)], .6, 'both'); s.strands(F, [[(FRONT + math.pi, .05), (FRONT + math.pi + .02, .5), (FRONT + math.pi, .95)]], .7, 'both')
        for sd in (-1, 1):
            c = H_(sd * .86, .16, .76); g.orb(H_(sd * .70, .12, .56), V3(.20, .20, .13) * hd, bc, 11, 7, 0, sd * .62, 0); sh = ball(c, .8); g.orb(c, .40 * hd, hair, 14, 10, shade=sh)
            for i in range(9): a, b = i * 2.4 + sd, (.45 + .30 * (i % 4)); q = V3(math.cos(a) * math.sin(b) * sd, math.sin(a) * math.sin(b), math.cos(b)); g.orb(c + q * .27 * hd, .205 * hd, hair, 9, 7, shade=sh)
            for a0, b0 in ((-1.9, 1.1), (-1.2, 1.7), (-2.5, 1.75), (1.4, 1.2), (2.0, 1.8)): q = np.linspace(0, 4.4, 10); r = .06 + .018 * q; dn = [V3(math.cos(a0) * math.sin(b0), math.sin(a0) * math.sin(b0), math.cos(b0))] * 10; e1 = unit(np.cross(dn[0], UP)); e2 = np.cross(dn[0], e1); g.stroke([c + (dn[0] * .485 + e1 * math.cos(t) * k + e2 * math.sin(t) * k) * hd for t, k in zip(q, r)], dn, None, .55)
    def do_tails(s):
        g, hd, hc, hair, p = s.g, s.hd, s.hc, s.hair, s.p; H_ = lambda *q: hc + V3(*q) * hd; bc = C(p['band']); at = s.at; lit_ = mix(hair, C('#e0b090'), .22)
        F = s.cap([(0, .46), (.5, .42), (.95, .24), (1.22, -.04), (1.5, -.10), (1.9, -.28), (2.4, -.48), (math.pi, -.56)], hair, .07, .06, .05, .06, (36, 12)); s.strands(F, [[(FRONT + math.pi, .06), (FRONT + math.pi - .02, .5), (FRONT + math.pi, .96)]] + [[(FRONT + a, .25), (FRONT + a * .93, .60), (FRONT + b, .90)] for a, b in ((2.7, 1.9), (2.2, 1.6), (-2.7, -1.9), (-2.2, -1.6))], .6, 'both')
        s.shine(F, [(FRONT + a, .38 + d, .58 + d, w) for a, d, w in ((.8, .02, .07), (1.2, .0, .085), (1.7, .02, .07), (-.9, .01, .08), (-1.35, -.01, .07), (-1.85, .02, .085))], lit_)
        for P, w, ln in (([(.05, .76), (-.05, .52), (-.12, .30), (-.10, .10)], (.13, .165, .135, .012), (.3, .85, .3)), ([(-.30, .70), (-.40, .47), (-.46, .24), (-.40, .04)], (.13, .160, .125, .012), (.3, .85, -.3)), ([(.38, .70), (.28, .48), (.18, .27), (.12, .09)], (.13, .165, .130, .012), (.3, .85, -.3)), ([(.52, .60), (.52, .40), (.46, .20), (.36, .03)], (.12, .150, .115, .012), (.3, .85, .3)), ([(-.56, .56), (-.66, .36), (-.69, .15), (-.62, -.03)], (.11, .135, .10, .012), None), ([(.66, .48), (.72, .30), (.71, .12), (.63, -.05)], (.10, .125, .095, .012), None)): s.tress([at(x, z, o) for (x, z), o in zip(P, (1.07, 1.13, 1.12, 1.05))], w, hair, .38, 8, 10, .82, ln)
        for sd in (-1, 1):                                                                    # two short plaits that go wherever she has just been
            q = H_(sd * .92, .22, -.02); g.orb(q + V3(sd * .06, 0, .02) * hd, V3(.13, .15, .15) * hd, bc, 10, 7, 0, sd * .4, 0); P = [q, q + V3(sd * .26, .04, .13) * hd, q + V3(sd * .50, .08, -.10) * hd, q + V3(sd * .55, .08, -.42) * hd, q + V3(sd * .44, .04, -.74) * hd]; g.lock(P, np.array([.10, .19, .215, .17, .012]) * hd, hair, .85, 8, c=hc, n=12, shade=ball(q + V3(sd * .3, 0, -.2) * hd, .5)); C_, T, W_, th = g.last
            for e in (-.45, .15, .6): N = unit(np.tile(V3(sd * .35, -1, 0), (len(C_), 1))); N = unit(N - T * (N * T).sum(1, keepdims=True)); U = np.cross(T, N); g.stroke((C_ + N * (W_ * math.sqrt(1 - e * e) * 1.0)[:, None] + U * (W_ * e)[:, None])[2:-2], N[2:-2], None, .5)
    # ---- what goes on top
    def ring(s, F, n=30, rows=9, **k): m = few(n, 12); s.g.sheet(F, np.arange(m) / m * TAU + FRONT, k.pop('vs', np.linspace(0, 1, few(rows, 5))), k.pop('col'), {'head': 1.}, about=s.hc + V3(0, 0, .55 * s.hd), **k)
    def under(s, L=.30): s.p.get('hair') and s.cap([(0, L), (.9, L - .04), (1.22, .02), (1.40, -.16), (1.62, .08), (1.95, -.12), (2.4, -.40), (math.pi, -.50)], s.hair, .055, .03, .0, .05, (32, 9))
    def wound(s, col, z0, prof, m, tilt, wid=.8, n=(38, 20), seedling=0., seams=None):
        """Cloth wound round a head: one soft lump, with a line wherever one turn goes over the last."""
        hd, hc = s.hd, s.hc; q = np.array(prof, float); t = np.linspace(0, 1, len(q)); R_, Z_ = flow(t, q[:, 0]), flow(t, q[:, 1]) if (np.diff(q[:, 1]) > 0).all() else CubicSpline(t, q[:, 1])
        ph = lambda a: tilt * np.cos(np.asarray(a) - FRONT - .55) + .10 * np.sin(2 * np.asarray(a) + seedling)
        def F(a, v): a, v = np.broadcast_arrays(np.asarray(a, float), np.asarray(v, float)); u = m * v + ph(a); e = np.abs(np.sin(np.pi * u)) ** .55; r = R_(v) * (1 + .050 * (e - .72) * smooth(1., .82, v) * smooth(0, .06, v)); return hc + np.stack([s.wide * r * np.cos(a), .02 + .99 * r * np.sin(a), Z_(v) * np.ones_like(r)], -1) * hd
        s.ring(F, n[0], n[1], col=col, th=.05 * hd, up=1, rims=(1, 0, 0, 0), shade=ball(hc + V3(0, 0, .75) * hd, .55, (1.2, 1.2, .8)))
        if D[1]:
            for k in range(-1, int(m) + 2):
                a = np.linspace(0, TAU, 73) + FRONT + .9; v = (k - ph(a)) / m; ok = (v > .025) & (v < .93); i = 0
                while i < len(a):
                    if not ok[i]: i += 1; continue
                    j = i
                    while j < len(a) and ok[j]: j += 1
                    if j - i > 7:
                        for i0, i1 in ([(i, j)] if j - i < 40 else [(i, i + (j - i) // 2 + 1), (i + (j - i) // 2 - 1, j)]): P, N = s.g.lie(F, a[i0:i1], v[i0:i1], hc + V3(0, 0, .6) * hd); s.g.stroke(P, N, {'head': 1.}, wid, 'both')
                    i = j
        return F
    def do_wrap(s):
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; s.under(); b1, b2 = C(p.get('band', '#f3ede2')), C(p.get('band2', '#c2483c')); H_ = lambda *q: hc + V3(*q) * hd; m = 3.1; tl = .62 if zlibbit(s.name) else -.62
        dome = lambda a, v: hc + np.stack([s.wide * np.cos(a) * np.sin(v * 1.5) * .80, .02 + np.sin(a) * np.sin(v * 1.5) * .80, .72 + .62 * np.cos(v * 1.5)], -1) * hd; s.ring(dome, 20, 6, col=b2, shade=ball(hc, .5), vs=np.linspace(.001, 1, few(6, 4)))
        s.wound(b1, .33, [(1.045, .30), (1.215, .40), (1.285, .60), (1.235, .82), (1.06, 1.02), (.78, 1.12), (.60, 1.10)], m, tl, .8, (38, 18), s.ran(0, 6))
        k = H_(.42 * (1 if tl > 0 else -1), 1.06, .55); sd = 1 if tl > 0 else -1; g.lock([k, k + V3(sd * .10, .16, -.30) * hd, k + V3(sd * .06, .10, -.85) * hd, k + V3(sd * .02, .02, -1.30) * hd], np.array([.12, .20, .21, .17]) * hd, b1, .22, 7, c=hc, n=10, shade=ball(hc, .3)); C_, T, W_, th = g.last; N = unit(np.tile(V3(0, 1, 0), (len(C_), 1))); N = unit(N - T * (N * T).sum(1, keepdims=True)); D[1] and g.stroke((C_ + N * (W_ * .24)[:, None])[2:-1], N[2:-1], None, .6, 'out')
    def do_great(s):
        """A turban with its own weather."""
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; s.under(); b1, b2 = C(p['band']), C(p['band2']); H_ = lambda *q: hc + V3(*q) * hd
        dome = lambda a, v: hc + np.stack([s.wide * np.cos(a) * np.sin(v * 1.5) * .86, .06 + np.sin(a) * np.sin(v * 1.5) * .86, 1.24 + .62 * np.cos(v * 1.5)], -1) * hd; s.ring(dome, 22, 7, col=b2, shade=ball(hc + V3(0, 0, 1.) * hd, .5), vs=np.linspace(.001, 1, few(7, 4)))
        s.wound(b1, .33, [(1.06, .28), (1.30, .40), (1.455, .68), (1.49, .98), (1.38, 1.28), (1.12, 1.52), (.80, 1.60), (.64, 1.56)], 3.7, .75, .95, (44, 24), .4)
        kn = H_(-.35, 1.34, .62); g.orb(kn, V3(.21, .14, .19) * hd, b1, 10, 7); g.lock([kn, kn + V3(-.10, .26, -.5) * hd, kn + V3(-.02, .24, -1.5) * hd, kn + V3(.05, .30, -2.4) * hd], np.array([.12, .25, .29, .22]) * hd, b1, .20, 8, c=hc, n=12, shade=ball(hc, .3)); C_, T, W_, th = g.last; N = unit(np.tile(V3(0, 1, 0), (len(C_), 1))); D[1] and [g.stroke((C_ + N * (W_ * .20)[:, None] + V3(1, 0, 0) * (W_ * e)[:, None])[2:-1], N[2:-1], None, .6, 'out') for e in (-.35, .3)]
        if p.get('plain'): return
        br = H_(.04, -1.50, .98); g.orb(br, V3(.17, .09, .20) * hd, SAFF, 12, 8); g.orb(br + V3(0, -.07, 0) * hd, V3(.09, .06, .11) * hd, C('#3f9c98'), 10, 7)
        F1 = [br + V3(0, .04, .1) * hd, br + V3(.06, .04, .62) * hd, br + V3(.26, .26, 1.24) * hd, br + V3(.66, .62, 1.56) * hd, br + V3(1.02, .98, 1.36) * hd]; g.lock(F1, np.array([.05, .20, .315, .27, .03]) * hd, C('#3f9c98'), .20, 8, c=hc, n=13); C_, T, W_, th = g.last; N = unit(np.tile(V3(-.25, -1, .2), (len(C_), 1))); N = unit(N - T * (N * T).sum(1, keepdims=True))
        if D[1]: g.stroke((C_ + N * (W_ * .22)[:, None])[1:-1], N[1:-1], None, .8, 'out'); U = np.cross(T, N); [g.stroke([C_[i] + N[i] * W_[i] * .2, C_[i] + U[i] * W_[i] * e * .5 + T[i] * W_[i] * .45 + N[i] * W_[i] * .18, C_[i] + U[i] * W_[i] * e * .82 + T[i] * W_[i] * .75 + N[i] * W_[i] * .10], [N[i]] * 3, None, .5, 'out') for i in range(3, len(C_) - 5, 2) for e in (-1, 1)]
        g.lock([br + V3(-.03, .02, .1) * hd, br + V3(-.10, .10, .55) * hd, br + V3(-.02, .42, .92) * hd], np.array([.04, .13, .02]) * hd, C('#f3e2b0'), .25, 7, c=hc, n=8)
    def do_cap(s):
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; s.under(); b1, b2 = C(p.get('band', '#f3ede2')), C(p.get('band2', '#c2483c')); q = np.array([(1.045, .28), (1.10, .36), (1.09, .56), (1.05, .80), (.98, .98), (.84, 1.12), (.55, 1.20), (.001, 1.225)]); t = np.linspace(0, 1, len(q)); R_, Z_ = flow(t, q[:, 0]), flow(t, q[:, 1])
        F = lambda a, v: hc + np.stack([s.wide * R_(v) * np.cos(a), .02 + .99 * R_(v) * np.sin(a), Z_(v) * np.ones_like(np.asarray(a) * 1.)], -1) * hd; e = (.12, .26, .40, .47); s.ring(F, 32, 0, col=lambda u, v: b2 if e[0] < v < e[1] or e[2] < v < e[3] else b1, vs=np.unique(np.r_[0, e, .06, .33, np.linspace(.47, 1, few(8, 4))]), th=.05 * hd, up=1, rims=(1, 0, 0, 0), shade=ball(hc + V3(0, 0, .3) * hd, .5)); s.strands(F, [[(FRONT + 2.1, .56), (FRONT + 1.2, .74), (FRONT + .2, .80)], [(FRONT - 1.5, .55), (FRONT - 1.9, .66), (FRONT - 2.6, .74)]], .55, 'both')
    def do_tallcap(s):
        """A tall red cap with a long cloth wound round the bottom of it."""
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; s.under(); b1, b2 = C(p.get('band', '#f3ede2')), C(p.get('band2', '#c2483c')); q = np.array([(1.03, .36), (1.00, .80), (.90, 1.14), (.72, 1.44), (.50, 1.64), (.24, 1.74), (.001, 1.76)]); t = np.linspace(0, 1, len(q)); R_, Z_ = flow(t, q[:, 0]), flow(t, q[:, 1])
        F = lambda a, v: hc + np.stack([s.wide * R_(v) * np.cos(a), .02 + .16 * np.asarray(v) ** 1.5 + .99 * R_(v) * np.sin(a), Z_(v) * np.ones_like(np.asarray(a) * 1.)], -1) * hd; s.ring(F, 28, 11, col=b1, shade=ball(hc + V3(0, 0, .6) * hd, .4)); s.strands(F, [[(FRONT + 1.2, .52), (FRONT + .7, .66), (FRONT + .4, .82)], [(FRONT - 2.2, .5), (FRONT - 2.0, .7)]], .6, 'out')
        s.wound(b2, .33, [(1.05, .28), (1.20, .36), (1.27, .54), (1.235, .74), (1.10, .88), (.98, .92)], 2.3, .55, .8, (36, 15), 1.)
    def do_scarf(s):
        """A headscarf: round the face, under the chin, and wherever it likes after that."""
        g, hd, hc, p, h, zs = s.g, s.hd, s.hc, s.p, s.h, s.zs; sc = C(p['band']); hm, chest = {'head': 1.}, {'chest': 1.}; fringe = p.get('fringe')
        if fringe:
            hr = C(fringe); F = s.cap([(0, .66), (.35, .56), (.75, .33), (1.05, .05), (1.3, -.05), (1.7, .4), (math.pi, .5)], hr, .055, .0, .0, .04, (32, 7)); s.strands(F, [[(FRONT + a * .12, .62), (FRONT + a * .55, .80), (FRONT + a, .97)] for a in (.55, -.60, .95, -.95)], .55, 'in', 8)
        t = np.array([0, .08, .17, .28, .45, .66, .84, 1]); yy = flow(t, [-.55, -.70, -.76, -.66, -.10, .52, .98, 1.20]); rx, rz, zc = flow(t, [.790, .815, .895, .995, 1.165, 1.085, .74, .001]), flow(t, [.885, .915, 1.010, 1.100, 1.225, 1.130, .80, .001]), flow(t, [-.01, -.01, -.01, .0, .02, .0, -.04, -.10])
        def F(a, v): a, v = np.broadcast_arrays(np.asarray(a, float), np.asarray(v, float)); lo = np.maximum(0, -np.sin(a)); nip = 1 - .13 * lo ** 2 * smooth(.0, .5, v); return hc + np.stack([rx(v) * np.cos(a) * nip * (1 - .05 * np.maximum(0, np.sin(a)) ** 3 * smooth(.5, .1, v)), yy(v) - .13 * lo ** 2 * smooth(.35, 0, v) + .07 * np.maximum(0, np.sin(a)) * smooth(.4, 0, v) + .15 * np.cos(a) ** 2 * smooth(.42, .05, v), zc(v) + rz(v) * np.sin(a)], -1) * hd
        n = few(44, 16); g.sheet(F, np.arange(n) / n * TAU, np.r_[np.linspace(0, .28, few(6, 4)), np.linspace(.34, 1, few(15, 6))], sc, hm, about=hc, shade=ball(hc, .6)); up_ = math.pi / 2
        s.strands(F, [[(up_ - 1.9, .20), (up_ - 1.5, .34), (up_ - 1.05, .55)], [(up_ + 1.9, .21), (up_ + 1.45, .38), (up_ + 1.1, .60)], [(up_ + .75, .24), (up_ + .62, .42), (up_ + .5, .62)], [(up_ - .55, .24), (up_ - .50, .36)], [(up_ + 2.45, .24), (up_ + 2.2, .5), (up_ + 1.9, .78)], [(up_ - 2.45, .24), (up_ - 2.2, .5), (up_ - 1.9, .78)]], .75, 'out')
        # and below that it goes over the shoulders, and wherever the shoulders go
        ra = .037 * h * p.get('armw', 1.) * 1.08 + .013 * h; ay, az = s.J['L'][0][1], s.J['L'][0][2]; dx, dz = math.sin(math.radians(42)), -math.cos(math.radians(42)); zt, zn, sw = hc[2] - .66 * hd, s.zn, s.sw; m = few(44, 18); va = FRONT + round((.56 if s.ran(0, 1) > .35 else -.56) / TAU * m) * TAU / m; vs_ = math.copysign(1, va - FRONT); nk = hc[1] + .06 * hd
        w1, d1, y1 = s.sect(zs(.86)); w0, d0, y0 = s.sect(zs(.70)); w2, d2, y2 = s.sect(zs(.60)); lean_ = max(0., s.rd * .6)
        dip = lambda a: .112 * h * np.exp(-np.abs(turn(a - va) / .70) ** 1.35) + .075 * h * np.exp(-np.abs(turn(a - FRONT - math.pi) / .85) ** 1.6) - .010 * h
        tq = [0, .16, .36, .62, 1.]
        def K(a, v):
            a, v = np.broadcast_arrays(np.asarray(a, float), np.asarray(v, float)); c, sn = np.cos(a), np.sin(a); sd = np.where(c < 0, -1., 1.); ac = np.abs(c); si = smooth(.50, .90, ac); wv = 1 + .012 * np.sin(3 * a + 1.1)
            R0 = np.stack([.70 * hd * c, nk + .62 * hd * sn, np.full_like(a, zt)], -1); R1 = np.stack([.655 * hd * c, nk + .60 * hd * sn, np.full_like(a, zt - .11 * hd)], -1)
            R2 = np.stack([(.86 * hd + .10 * sw) * c, (nk + y1) / 2 + np.maximum(.76 * hd, d1 * 1.08) * sn, zn + .06 * hd - .03 * hd * ac + .02 * hd * np.maximum(0, sn)], -1)
            A3 = np.stack([w1 * 1.10 * c, y1 + d1 * 1.42 * sn, np.full_like(a, zs(.86))], -1); B3 = np.stack([sd * (sw * .98 + .016 * h * ac), ay + ra * .95 * sn / np.maximum(.4, np.sqrt(1 - ac * ac + .16)) * .8, az + ra * (.62 - .40 * sn * sn)], -1); R3 = A3 + (B3 - A3) * si[..., None]
            q = np.arctan2(sn, .9 * ac); A4 = np.stack([w0 * 1.13 * wv * c, y0 + d0 * 1.40 * wv * sn, zs(.76) - dip(a)], -1); t = .066 * h * (1 - .28 * smooth(.35, .95, np.abs(sn))); n_ = ra * 1.05; B4 = np.stack([sd * (sw + dx * t - dz * n_ * np.cos(q)), ay + n_ * 1.12 * np.sin(q), az + dz * t + dx * n_ * np.cos(q)], -1); R4 = A4 + (B4 - A4) * si[..., None]
            C5 = [R0, R1, R2, R3, R4]; out = np.zeros(a.shape + (3,)); X_ = np.stack(C5, 0); m_ = np.gradient(X_, np.array(tq), axis=0); k = np.clip(np.searchsorted(tq, v, side='right') - 1, 0, 3); t0 = np.take(tq, k); dt = np.take(tq, k + 1) - t0; u = ((v - t0) / dt)[..., None]; dt = dt[..., None]; idx = np.indices(a.shape); G0, G1, M0, M1 = X_[(k, *idx)], X_[(k + 1, *idx)], m_[(k, *idx)], m_[(k + 1, *idx)]
            X = G0 * (2 * u ** 3 - 3 * u ** 2 + 1) + M0 * dt * (u ** 3 - 2 * u ** 2 + u) + G1 * (3 * u ** 2 - 2 * u ** 3) + M1 * dt * (u ** 3 - u ** 2); w, d, y = s.sect(X[..., 2]); rho = np.sqrt((X[..., 0] / w) ** 2 + ((X[..., 1] - y) / d) ** 2); k = 1 + (np.maximum(1, 1.17 / np.maximum(rho, .3)) - 1) * smooth(zs(.99), zs(.90), X[..., 2]); return np.stack([X[..., 0] * k, y + (X[..., 1] - y) * k, X[..., 2]], -1)          # (and never inside anybody)
        def W(q): w = mixw(chest, hm, .62 * float(smooth(zn - .30 * hd, zn + .50 * hd, q[2]))); return mixw(w, {'armL' if q[0] > 0 else 'armR': 1.}, .92 * float(smooth(sw * .72, sw + .040 * h, abs(q[0]))) * float(smooth(zn + .1 * hd, zs(.93), q[2])))
        ab = V3(0, y1, zs(.72))
        with g.above(zs(.96), zs(.84)):
            g.sheet(K, np.arange(m) / m * TAU + FRONT, np.linspace(0, 1, few(16, 8)), sc, W, th=.008 * h, up=1, rims=(0, 1, 0, 0), about=ab, shade=lambda P, N: unit(N * .55 + unit((P - ab) * [1, 1, .5]) * .45))
            [g.trace(K, P, W, k, e, n=11, about=ab) for P, k, e in (([(FRONT - 1.05, .24), (FRONT - .50, .44), (FRONT + .20, .70)], .85, 'both'), ([(FRONT - .75, .20), (FRONT - .18, .30), (FRONT + .48, .56)], .7, 'both'), ([(va - .26, .66), (va - .10, .97)], .75, 'in'), ([(va + .38 * vs_, .60), (va + .28 * vs_, .96)], .7, 'in'), ([(FRONT + 1.05, .28), (FRONT + 1.28, .60), (FRONT + 1.20, .96)], .7, 'both'), ([(FRONT - 1.12, .50), (FRONT - 1.02, .95)], .7, 'in'), ([(FRONT + math.pi - .5, .25), (FRONT + math.pi - .28, .95)], .75, 'in'), ([(FRONT + math.pi + .45, .30), (FRONT + math.pi + .30, .95)], .75, 'in'))]
    # ---- beards, and other opinions
    def bib(s, top, end, col, zig, teeth, bulge=1.16, thick=.10, n=33, lines=()):
        """A beard: from a line on the face down to a row of points."""
        g, hd, hc = s.g, s.hd, s.hc; x_ = np.array([q[0] for q in top]); A_, Z_, O_ = flow(x_, [q[1] for q in top]), flow(x_, [q[2] for q in top]), flow(x_, [q[3] if len(q) > 3 else 1.0 for q in top]); e_ = np.array([q[0] for q in end]); E_ = [flow(e_, [q[i] for q in end]) for i in (1, 2, 3)]
        def F(u, v):
            u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); a = np.abs(u); sg = np.where(u < 0, -1., 1.); P0 = s.on(sg * A_(a), Z_(a), O_(a)); E = hc + np.stack([sg * E_[0](a), E_[1](a), E_[2](a)], -1) * hd; tooth = np.abs((u * teeth) % 1 - .5) * 2; E = E + (P0 - E) * (zig * tooth)[..., None]
            M = (P0 + E) / 2; o = unit((M - hc) * [1, 1, .35]); M = M + o * (bulge - 1) * hd * 1.6; v_ = v[..., None]; return P0 * (1 - v_) ** 2 + M * 2 * v_ * (1 - v_) + E * v_ ** 2
        th = lambda v: thick * hd * np.sin(np.pi * np.clip(v, .06, 1) ** .7) ** .6; us, vs = np.linspace(-1, 1, few(n, 13)), np.linspace(0, 1, few(8, 5)); T_ = th(vs)[:, None] * (1 - .8 * smooth(.72, 1, np.abs(us)))[None, :] + .012 * hd; g.sheet(F, us, vs, col, {'head': 1.}, False, T_, None, None, about=hc, shade=ball(hc + V3(0, .1, -.3) * hd, .6), rims=(1, 1, 1, 1))
        for u, v0, v1, k in lines: g.trace(F, [(u, v0), (u * .97, (v0 + v1) / 2), (u * .93, v1)], {'head': 1.}, k, 'both', n=8, about=hc)
        return F
    def whiskers(s):
        g, hd, hc, p = s.g, s.hd, s.hc, s.p; H_ = lambda *q: hc + V3(*q) * hd; bd = p.get('beard'); bc = C(p.get('beardc', p.get('hair') or '#2b2636')); at = s.at
        top = [(0, 0, -.735), (.12, .16, -.72), (.28, .42, -.60), (.45, .72, -.42), (.66, 1.12, -.20), (.84, 1.36, .06), (1, 1.50, .40, .97)]
        if bd == 'full': s.bib(top, [(0, 0, -.74, -1.46), (.2, .34, -.72, -1.40), (.42, .66, -.58, -1.12), (.65, .90, -.32, -.74), (.83, 1.00, -.08, -.30), (1, .955, -.055, .34)], bc, .26, 4.5, 1.17, .10, 37, [(u, .30, .86, .6) for u in (-.55, -.22, .0, .24, .58)])
        if bd == 'long': s.bib(top, [(0, 0, -.86, -2.62), (.16, .16, -.86, -2.36), (.34, .44, -.74, -1.66), (.55, .76, -.48, -.98), (.78, .99, -.16, -.42), (1, .955, -.055, .34)], bc, .16, 3.5, 1.15, .10, 37, [(-.30, .25, .85, .6), (-.10, .32, .94, .65), (.12, .22, .90, .65), (.34, .30, .82, .6)])
        if bd == 'great':                                                                     # wide enough to be seen from behind
            s.bib(top, [(0, 0, -1.20, -1.95), (.25, .42, -1.12, -1.80), (.5, .86, -.92, -1.38), (.75, 1.10, -.55, -.80), (1, .98, -.10, .30)], bc, .10, 3.5, 1.26, .16, 33)
            for sd in (-1, 1):
                for P, w in (([(.93, -.16, .16), (1.24, -.30, .02), (1.52, -.40, -.22), (1.70, -.40, -.56)], (.12, .25, .25, .015)), ([(.88, -.40, -.08), (1.18, -.62, -.42), (1.38, -.74, -.80), (1.46, -.76, -1.22)], (.16, .31, .30, .015)), ([(.62, -.76, -.40), (.84, -1.00, -.86), (.98, -1.12, -1.30), (.96, -1.10, -1.80)], (.18, .35, .34, .015)), ([(.24, -.94, -.62), (.38, -1.20, -1.10), (.42, -1.34, -1.62), (.34, -1.32, -2.22)], (.18, .36, .36, .015))): s.tress([H_(sd * q[0], q[1], q[2]) for q in P], w, bc, .50, 9, 12, .6, (.2, .88, sd * .25))
            s.tress([H_(0, -.98, -.72), H_(.02, -1.32, -1.20), H_(-.02, -1.46, -1.78), H_(.03, -1.42, -2.42)], (.20, .36, .33, .015), bc, .55, 9, 12, .6, (.2, .88, .2))
        if p.get('tash'):
            L_ = p['tash']; ns = p.get('nose', .1)
            for sd in (-1, 1): s.tress([at(sd * .005, -.395, 1.085), at(sd * .17, -.375, 1.165), at(sd * .37, -.440, 1.155), H_(sd * (.40 + .22 * L_), -.935, -.50 + .07 * L_), H_(sd * (.42 + .36 * L_), -.90, -.44 + .24 * L_)], (.060, .125 + .02 * L_, .112 + .02 * L_, .066, .010), bc, .62, 8, 12, .55, (.12, .72, sd * -.1))
    def extras(s):
        g, hd, hc, p, h, zs, lean = s.g, s.hd, s.hc, s.p, s.h, s.zs, s.lean; at = s.at; chest, hm = {'chest': 1.}, {'head': 1.}; H_ = lambda *q: hc + V3(*q) * hd
        if p.get('specs'):
            with g.on(head=1.), g.nib(.4):
                for sd in (-1, 1): c = at(sd * .37, .03, 1.14); g.tube([c + V3(.27 * math.cos(q), sd * .03 * math.cos(q), .27 * math.sin(q)) * hd for q in np.linspace(0, TAU, few(23, 11))], .026 * hd, SAFF, 5, cap=False); g.tube([c + V3(sd * .27, 0, 0) * hd, H_(sd * .98, -.05, .02)], .02 * hd, SAFF, 4)
                g.tube([at(-.11, .05, 1.15), at(0, .10, 1.17), at(.11, .05, 1.15)], .024 * hd, SAFF, 4)
        if p.get('style') == 'tamra':                                                         # a big collar, and brass buttons
            tz = zs(.99); w0, d0, y0 = s.sect(zs(.985)); w1, d1, y1 = s.sect(zs(.86)); a = np.array([0, .30, .62, .86, 1.]); IA, IZ, IR = flow(a, [math.pi, 2.2, 1.25, .66, .44]), flow(a, [zs(.995), zs(.985), zs(.935), zs(.80), zs(.66)]), flow(a, [1.16, 1.20, 1.36, 1.3, 1.29]); OA, OZ, OR = flow(a, [math.pi, 2.15, 1.42, .98, .52]), flow(a, [zs(.80), zs(.82), zs(.80), zs(.665), zs(.555)]), flow(a, [1.32, 1.30, 1.30, 1.335, 1.33])
            def F(u, v):
                u, v = np.broadcast_arrays(np.asarray(u, float), np.asarray(v, float)); q = np.abs(u); sg = np.where(u < 0, -1., 1.)
                def pt(A_, Z_, R_, up): z = Z_(q); w, d, y = s.sect(z); an = FRONT + sg * A_(q); return np.stack([w * R_(q) * np.cos(an), y + d * R_(q) * 1.02 * np.sin(an), z + up], -1)
                a_, b_ = pt(IA, IZ, IR, .008 * h), pt(OA, OZ, OR, 0); m_ = (a_ + b_) / 2 + unit(np.stack([a_[..., 0], a_[..., 1] - y1, .06 * h * np.ones_like(u)], -1)) * (.012 + .012 * q)[..., None] * h; v_ = v[..., None]; return a_ * (1 - v_) ** 2 + m_ * 2 * v_ * (1 - v_) + b_ * v_ ** 2
            g.sheet(F, np.linspace(-1, 1, few(33, 13)), np.linspace(0, 1, few(7, 4)), s.trim, chest, False, .009 * h, about=V3(0, y1, zs(.7)), rims=(1, 1, 1, 1)); [g.trace(F, [(u, .25), (u * 1.02, .8)], chest, .55, 'both', n=6, about=V3(0, y1, zs(.7))) for u in (-.34, .40)]
            for t in (.40, .25): w, d, y = s.sect(zs(t)); a = FRONT + .70; g.orb((w * 1.25 * math.cos(a), y + d * 1.26 * math.sin(a), zs(t)), V3(.016, .010, .016) * h, SAFF, 9, 6, w=s.wz(zs(t)), pen=.7)
        if p.get('collar'):                                                                   # a collar for facing weather in
            w, d, y = s.sect(zs(.86)); wm = mixw(chest, {'neck': 1.}, .35); t = np.array([0, .34, .60, .84, 1]); X, Y, CY, Z = flow(t, [w * 1.17, hd * 1.03, hd * 1.10, hd * 1.36, hd * 1.62]), flow(t, [d * 1.37, hd * .98, hd * 1.04, hd * 1.26, hd * 1.48]), flow(t, [y, y + .02, hc[1] + .05, hc[1] + .07, hc[1] + .08]), flow(t, [zs(.84), zs(.985), hc[2] - .66 * hd, hc[2] - .36 * hd, hc[2] - .20 * hd])
            F = lambda a, v: np.stack([X(v) * np.cos(a), CY(v) + Y(v) * np.sin(a), Z(v) + .20 * hd * np.maximum(0, np.sin(a)) ** 2 * v * v + .012 * hd * np.sin(a * 5) * v], -1); W = lambda q: chest if q[2] < zs(1.) else wm; g.sheet(F, np.linspace(-.24, math.pi + .24, few(30, 13)), np.linspace(0, 1, few(12, 6)), s.top, W, False, .012 * h, s.trim * [.86, .80, .80], None, about=V3(0, y, zs(.95)), rims=(1, 1, 1, 1)); g.cur = wm
            g.tube(list(F(np.linspace(-.24, math.pi + .24, few(29, 13)), np.ones(few(29, 13)))), .050 * hd, s.trim, 7)
        if p.get('scope'):                                                                    # a telescope, stuck through the sash
            w, d, y = s.sect(zs(.17)); a, b = V3(w * .62, y - d * 1.16, zs(.40)), V3(w * 1.02, y - d * 1.02, zs(-.10)); T = unit(b - a); u = unit(np.cross(T, UP)); v = np.cross(T, u); L = np.linalg.norm(b - a); br, lt = SAFF, C('#7a4a35')
            for q0, q1, r, c in ((0, .05, .0205, br), (.04, .34, .0165, br), (.33, .38, .0215, br), (.37, .66, .0195, lt), (.65, .70, .0245, br), (.69, .95, .0225, lt), (.94, 1., .0275, br)): g.loft([(a + T * L * q, u * r * h, v * r * h, {'hips': 1.}) for q in (q0, q1)], c, few(14, 7))

def zlibbit(n): import zlib; return zlib.crc32(n.encode()) & 4
def person(name, p, detail=None, pen=None): o = D[:]; D[:] = detail or o[0], o[1] if pen is None else pen; f = Figure(name, p); f.g.fig = f; D[:] = o; return f.g

SK = ['#dda277', '#c08556', '#e9b98c', '#a56d47', '#cb9162']
