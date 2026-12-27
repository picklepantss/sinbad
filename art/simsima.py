"""Simsima: a hoopoe, about as big as a teapot and a good deal louder. Built in pieces round their joints, like the Rukh. She faces south (-y)."""
from kit import *

APR, PEACH, CREAM, PLUM, WHT, BEAK, LEG = C('#e2925a'), C('#f1b684'), C('#f8e8cc'), C('#2f2540'), C('#f8f1e0'), C('#43364a'), C('#8d6f78')

def sheet(o, fn, bands, nu=14, th=.006, along=False):
    """A thin feathered surface fn(u, v) -> point, normal. bands = [(v0, v1, colour)], or across u if along. Two sides and a little body between them, so that the pen can go round it."""
    for a, b, c in bands:
        for s in (1, -1):
            def f(p, q):
                u, v = (a + (b - a) * p, q) if along else (p, a + (b - a) * q); P, N = fn(u, v); e = math.sin(math.pi * min(1, max(0, v))) ** .6 * min(1, math.sin(math.pi * min(1, max(0, u * .96 + .04))) * 2.2); return np.array(P, float) + np.array(N, float) * s * th * (.12 + e)
            g = lambda p, q: f(p, q) if s > 0 else f(p, 1 - q)
            o.grid(g, 3 if along else nu, 10 if along else 3, c, var=.0, blotch=.02)

def simsima():
    out = {}; seed(77)
    def ob(n, x=0, y=0, z=0): o = Geo(n); out[n] = (o, (x, y, z)); return o
    # ---- body: an egg with opinions
    o = ob('body', 0, 0, .15); V, F = ico(4); t = -.42; r = np.array([.080, .128, .090]); p = V * r * (1 + .16 * smooth(.1, -.9, V[:, 1:2]) - .10 * smooth(.2, 1, V[:, 1:2])); ca, sa = math.cos(t), math.sin(t); p = np.c_[p[:, 0], p[:, 1] * ca - p[:, 2] * sa, p[:, 1] * sa + p[:, 2] * ca]
    k = smooth(-.30, .10, V[:, 2] + .35 * V[:, 1] + .02 * np.sin(np.arctan2(V[:, 0], V[:, 1]) * 9))[:, None]; o.add(p, F, mix(np.repeat(CREAM[None], len(V), 0), mix(APR, PEACH, .25), k), var=0, blotch=.03)
    # ---- neck and head in one, so that nothing gapes when she looks down her nose at you
    o = ob('head', 0, -.066, .222); o.tube([(0, .040, -.045), (0, .010, .000), (0, -.022, .040)], [.056, .054, .056], np.array([PEACH, APR, APR]), 18, cap=False, var=0)
    V, F = ico(3); w = V * np.array([.071, .076, .068]) + [0, -.034, .058]; k = smooth(.30, .62, -V[:, 1] - .55 * np.abs(V[:, 0]) - .75 * V[:, 2])[:, None]; o.add(w, F, mix(np.repeat(APR[None], len(V), 0), PEACH, k), var=0, blotch=.02)
    o.tube([(0, -.098, .052), (0, -.142, .053), (0, -.196, .040), (0, -.240, .014)], [.0175, .0125, .0075, .0018], BEAK, 10, squash=.92, var=0)
    o = ob('jaw', 0, -.150, .264); o.tube([(0, .000, .000), (0, -.040, -.002), (0, -.088, -.017), (0, -.124, -.036)], [.0115, .0085, .0050, .0015], mix(BEAK, LEG, .45), 8, squash=.7, var=0)
    # ---- eyes: rings, so that the edges stay where they were put
    for s, n in ((1, 'L'), (-1, 'R')):
        o = ob('eye' + n, s * .046, -.132, .294)
        with o.at(rx=math.pi / 2):
            for a, b, c in ((0, .50, C('#1d1626')), (.50, .90, C('#e8a23a')), (.90, 1.02, C('#3a2a3c')), (1.02, 2.3, C('#fff8e6'))): t = np.linspace(a, b, 5); o.lathe([(max(1e-4, .0262 * math.sin(q)), .0262 * math.cos(q)) for q in t][::-1], c, 18, var=0, blotch=0)
        o.blob((.0070, -.0255, .0105), (.0050, .0024, .0050), C('#ffffff'), 1, 0, var=0, blotch=0)
    # ---- eyelids: half a shell each. Most of what she thinks is said with these
    for s, n in ((1, 'L'), (-1, 'R')):
        o = ob('lid' + n, s * .046, -.132, .294); V, F = ico(3); q = V * .0288; keep = [f for f in F if min(V[i][2] for i in f) > -.02]; o.add(q, keep, mix(APR, PLUM, .10), var=0, blotch=0)
    # ---- the crest. It goes up when she's surprised, and when she isn't telling the truth
    for i in range(6):
        y = -.112 + i * .014; L = (.090, .122, .142, .146, .130, .100)[i]; o = ob(f'crest{i}', 0, y, .338 - .0014 * i * i); u = np.linspace(0, 1, 9); w = [.0150 * (.34 + 1.05 * math.sin(math.pi * min(1, .06 + t * .74))) * (1 if t < .85 else math.sqrt(max(0, 1 - ((t - .85) / .15) ** 2)) + .03) for t in u]
        for a, b, c in ((0, .74, mix(APR, PEACH, .15 * (i % 2))), (.74, .80, WHT), (.80, 1.0, PLUM)):
            tt = np.linspace(a, b, 5); o.tube([(0, 0, L * t) for t in tt], np.interp(tt, u, w), c, 8, cap=b == 1.0, squash=.42, var=0, blotch=0)
    # ---- wings, open: broad and round, more butterfly than bird. Inner half and outer half
    bars = [(0, .26, APR), (.26, .40, PLUM), (.40, .50, WHT), (.50, .64, PLUM), (.64, .73, WHT), (.73, 1, PLUM)]; bars2 = [(0, .16, APR), (.16, .52, PLUM), (.52, .70, WHT), (.70, 1, PLUM)]
    for s, n in ((1, 'L'), (-1, 'R')):
        o = ob('arm' + n, s * .056, -.040, .200); inner = lambda u, v: ([s * .165 * u, -.030 - .034 * math.sin(u * 1.4) + v * (.165 + .025 * u) - .0 * u, .012 * math.sin(math.pi * v) - .010 * u * v], [0, 0, 1]); sheet(o, inner, bars, 7)
        o = ob('hand' + n, s * .221, -.040, .200)
        def outer(u, v): h = .205 * math.sin(min(1, u * 1.02) * math.pi / 2) if u < 1 else .205; r_ = math.sqrt(max(0, 1 - u ** 2.6)); m = .040 + .030 * u; b0 = .1265 + .030 * math.sin(min(1, u * 1.5) * math.pi * .5); top, bot = -.0635 + (m + .0635) * (1 - r_), b0 + (m - b0) * (1 - r_); return ([s * .200 * u, top + (bot - top) * v, .012 * math.sin(math.pi * v) * r_ - .010 * v], [0, 0, 1])
        sheet(o, outer, bars2, 14)
        # ---- and folded, which is another shape altogether: a striped shawl over the side of the egg
        o = ob('fold' + n, s * .040, -.050, .205)
        def shawl(u, v):
            y = -.022 + u * .255; w = .150 * (1 - .62 * u) * math.sin(math.pi * min(1, .10 + .90 * (u if u < .5 else .5 + (u - .5) * .92))) ** .55 + .004; z0 = .012 - .155 * u; z = z0 - v * w * .62; X = float(np.interp(u, [0, .12, .30, .50, .70, .86, 1], [.050, .074, .089, .082, .056, .034, .016])) * (.80 + .20 * math.sin(math.pi * min(1, .22 + v * .62))) - .040; return ([s * X, y, z], [s, 0, .25])
        sheet(o, shawl, [(0, .22, APR), (.22, .34, PLUM), (.34, .42, WHT), (.42, .54, PLUM), (.54, .62, WHT), (.62, .74, PLUM), (.74, .81, WHT), (.81, 1, PLUM)], 6, .007, True)
    # ---- tail: black, and one white bar as if somebody had underlined her
    o = ob('tail', 0, .098, .112); fan = lambda u, v: ([(v - .5) * 2 * (.022 + .040 * u ** .8) * (1 if u < .9 else math.sqrt(max(0, 1 - ((u - .9) / .1) ** 2 * .35))), .165 * u, -.010 * u - .012 * abs(v - .5)], [0, 0, 1]); sheet(o, fan, [(0, .50, PLUM), (.50, .66, WHT), (.66, 1, PLUM)], 6, .006, True)
    for s, n in ((1, 'L'), (-1, 'R')):
        o = ob('leg' + n, s * .032, .006, .078); o.tube([(0, 0, .02), (0, .004, -.030), (0, 0, -.074)], [.010, .0062, .0056], LEG, 6, var=0); [o.tube([(0, 0, -.072), (math.sin(a) * .020, -math.cos(a) * .020, -.074), (math.sin(a) * .036, -math.cos(a) * .036, -.077)], [.0058, .0050, .0022], LEG, 5, var=0) for a in (-.5, 0, .5, math.pi)]
    return out

if __name__ == '__main__':
    t0 = time.time(); reset(); seed(5); parts = simsima(); obs = []; M_ = {}
    for k, (o, at) in parts.items(): b = to_object(o); b.location = at; obs.append(b); M_[k] = [round(at[0], 4), round(at[2], 4), round(-at[1], 4)]
    bpy.context.view_layer.update(); export('simsima', obs, M_)
    if '-look' in sys.argv:
        S = shots()
        for k in range(6): bpy.data.objects[f'crest{k}'].rotation_euler = ((-.55 + k * .36) * -1, 0, (-1) ** k * .06)
        for n, e in (('front', (.35, -1.25, .5)), ('side', (1.3, -.15, .42)), ('back', (-.5, 1.2, .62))): look(S + f'simsima_{n}.jpg', e, (0, 0, .22), 72, (640, 600), sun=(50, 0, -40))
    print('  done', round(time.time() - t0, 1), 's')
