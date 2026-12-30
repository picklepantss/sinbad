"""Shared Blender helpers: a small modelling kit whose output is painted, not textured.

Every surface carries a vertex colour (albedo), and two extra numbers: `sway` (how much the wind
moves it) and `glow` (how much it lights up after dark). Shade is baked with Cycles and mixed in as
violet, the way a background painter mixes shadow, never as black.

Blender axes: x east, y north, z up. The sea is to the south (-y).
"""
import bpy, math, os, sys, time
import numpy as np
from contextlib import contextmanager
from mathutils import Matrix, Vector

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', 'game', 'assets'); BLENDS = os.path.join(HERE, 'blend')
rng = np.random.default_rng(7)
def seed(n):
    global rng; rng = np.random.default_rng(n)
def R(a=0., b=1.): return float(rng.uniform(a, b))
def pick(seq): return seq[int(rng.integers(len(seq)))]
def C(h):
    h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], float) / 255
def mix(a, b, t): return np.asarray(a) + (np.asarray(b) - np.asarray(a)) * t
def smooth(a, b, x):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
TAU = math.tau

def noise3(p, f=1., s=0):
    """Smooth value noise, -1..1."""
    with np.errstate(over='ignore'): return _noise3(p, f, s)
def _noise3(p, f, s):
    p = np.asarray(p, float) * f + s * 17.31; i = np.floor(p).astype(np.int64); q = p - i; q = q * q * (3 - 2 * q); out = 0
    for dx in (0, 1):
        for dy in (0, 1):
            for dz in (0, 1):
                n = (i[..., 0] + dx) * 374761393 + (i[..., 1] + dy) * 668265263 + (i[..., 2] + dz) * 1274126177
                n = (n ^ (n >> 13)) * 1274126177; h = ((n ^ (n >> 16)) & 0xffff) / 65535.
                w = np.abs(1 - dx - q[..., 0]) * np.abs(1 - dy - q[..., 1]) * np.abs(1 - dz - q[..., 2]); out = out + h * w
    return out * 2 - 1

BOXF = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
class Geo:
    """A pile of painted geometry, with a transform stack."""
    def __init__(s, name):
        s.name = name; s.V = []; s.F = []; s.Col = []; s.Sw = []; s.Gl = []; s.n = 0; s.M = [Matrix.Identity(4)]; s.cV = []; s.cF = []; s.cn = 0; s.pts = {}; s.lamps = []; s.awn = []; s.doors = []; s.eV = []; s.eF = []
    @contextmanager
    def at(s, x=0, y=0, z=0, rz=0, sc=1, rx=0, ry=0):
        m = Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, 'Z') @ Matrix.Rotation(ry, 4, 'Y') @ Matrix.Rotation(rx, 4, 'X')
        m = m @ (Matrix.Diagonal((*sc, 1)) if hasattr(sc, '__len__') else Matrix.Scale(sc, 4)); s.M.append(s.M[-1] @ m)
        try: yield s
        finally: s.M.pop()
    def xf(s, v): m = np.array(s.M[-1]); return np.asarray(v, float) @ m[:3, :3].T + m[:3, 3]
    def mark(s, name, x=0, y=0, z=0, rz=0):
        """Remember a named spot (a person's place, a lamp) for the game."""
        p = s.xf([[x, y, z]])[0]; d = np.array(s.M[-1])[:3, :3] @ [math.sin(rz), -math.cos(rz), 0]
        s.pts[name] = [round(float(p[0]), 3), round(float(p[2]), 3), round(float(-p[1]), 3), round(math.atan2(d[0], -d[1]), 3)]
    def lamp(s, x, y, z, k=1.): s.lamps.append([*s.xf([[x, y, z]])[0], k])
    def add(s, v, f, col, sway=0, glow=0, solid=False, var=.03, blotch=.05, leaf=False):
        v = np.asarray(v, float); w = s.xf(v); n = len(v); col = np.asarray(col, float)
        if col.ndim == 1: col = np.repeat(col[None], n, 0)
        col = col * (1 + noise3(w, .55, 3)[:, None] * blotch + R(-var, var))
        flip = np.linalg.det(np.array(s.M[-1])[:3, :3]) < 0
        # (a sway of exactly 1 means: this is part of a door)
        sides = [[], []]; seen = set()                                                                  # (cloth you can see from both sides: the back gets corners of its own)
        for q in f: k = frozenset(int(i) for i in q); sides[k in seen].append(q); seen.add(k)
        for f_ in sides:
            if not f_ and s.n: continue
            s.V.append(w); s.F += [tuple(int(i) + s.n for i in (q[::-1] if flip else q)) for q in f_]; s.Col.append(np.clip(col, 0, 1))
            s.Sw.append(np.ones(n) if leaf else np.minimum(np.broadcast_to(np.asarray(sway, float), n), .97).copy()); s.Gl.append(np.broadcast_to(np.asarray(glow, float), n).copy()); s.n += n
        if solid: s.solid(v, f)
    def solid(s, v, f):
        v = s.xf(v); s.cV.append(v); s.cF += [tuple(int(i) + s.cn for i in q) for q in f]; s.cn += len(v)
    # ---- shapes
    def box(s, c, size, col, bevel=.04, cell=1.1, taper=0., edge=.16, solid=False, **k):
        """Chamfered block, centre c. Its chamfers are painted lighter: the dry highlight along an edge."""
        cx, cy, cz = c; hx, hy, hz = (q / 2 for q in size); b = min(bevel, hx * .45, hy * .45, hz * .45); fn = col if callable(col) else None; col = np.asarray((.5, .5, .5) if fn else col, float)         # (a colour may be a rule: corners in, colours out)
        cl = cell if hasattr(cell, '__len__') else (cell,) * 3         # (how far apart the knots are: one number, or one for each way)
        def lines(h, k): n = max(1, int(math.ceil((2 * h - 2 * b) / cl[k]))); return np.linspace(-h + b, h - b, n + 1)
        ax = [lines(hx, 0), lines(hy, 1), lines(hz, 2)]; H = [hx, hy, hz]
        def tp(p):
            p = np.asarray(p, float); q = p.copy()
            if taper: t = (p[:, 2] + hz) / (2 * hz) * taper; q[:, 0] *= 1 - t; q[:, 1] *= 1 - t * hx / max(hy, 1e-6) if hy > hx else 1 - t
            return q + [cx, cy, cz]
        def grid(U, W, a, bb, n, sg):
            uu, ww = np.meshgrid(U, W, indexing='ij'); p = np.zeros((uu.size, 3)); p[:, a] = uu.ravel(); p[:, bb] = ww.ravel(); p[:, n] = sg * H[n]; m = len(W); f = []
            for i in range(len(U) - 1):
                for j in range(m - 1): q = (i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1); f.append(q if sg > 0 else q[::-1])
            return p, f
        for n in range(3):
            a, bb = (n + 1) % 3, (n + 2) % 3
            for sg in (1, -1): p, f = grid(ax[a], ax[bb], a, bb, n, sg); s.add(tp(p), f, fn(tp(p)) if fn else col, **k)
        if b > 0:
            hi = np.clip(mix(col, [1, 1, .97], edge), 0, 1)
            for n in range(3):                                                     # the twelve edges, lying along axis n
                a, bb = (n + 1) % 3, (n + 2) % 3; L = ax[n]
                for sa in (1, -1):
                    for sb in (1, -1):
                        p = np.zeros((2 * len(L), 3)); p[:, n] = np.repeat(L, 2)
                        p[0::2, a] = sa * H[a]; p[0::2, bb] = sb * (H[bb] - b); p[1::2, a] = sa * (H[a] - b); p[1::2, bb] = sb * H[bb]
                        f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(L) - 1)]; f = outward(p, f)
                        s.add(tp(p), f, np.clip(mix(fn(tp(p)), np.array([1, 1, .97]), edge), 0, 1) if fn else hi, **k)
            for sx in (1, -1):
                for sy in (1, -1):
                    for sz in (1, -1):
                        p = [[sx * hx, sy * (hy - b), sz * (hz - b)], [sx * (hx - b), sy * hy, sz * (hz - b)], [sx * (hx - b), sy * (hy - b), sz * hz]]
                        s.add(tp(np.array(p)), outward(np.array(p), [(0, 1, 2)]), np.clip(mix(fn(tp(np.array(p))), np.array([1, 1, .97]), edge), 0, 1) if fn else hi, **k)
        if solid: s.colbox(c, size)
    def colbox(s, c, size):
        cx, cy, cz = c; hx, hy, hz = (q / 2 for q in size)
        v = [[cx + sx * hx, cy + sy * hy, cz + sz * hz] for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        s.solid(v, BOXF)
    def eyebox(s, c, size):
        """A box only the camera feels."""
        n = len(s.eV); s.eV += s.xf([[c[k] + q[k] * size[k] / 2 for k in range(3)] for q in ((a, b, e) for a in (-1, 1) for b in (-1, 1) for e in (-1, 1))]).tolist(); s.eF += [tuple(i + n for i in f) for f in BOXF]
    def prism(s, prof, y0, y1, col, edge=None, solid=False, cap=True, **k):
        """Extrude an x-z outline (counter-clockwise seen from the front, -y) between two depths."""
        P = np.asarray(prof, float); n = len(P); a = np.c_[P[:, 0], np.full(n, y0), P[:, 1]]; b = np.c_[P[:, 0], np.full(n, y1), P[:, 1]]
        if cap: s.add(a, [tuple(range(n))], col, **k); s.add(b, [tuple(range(n))[::-1]], col, **k)
        e = col if edge is None else edge
        for i in range(n): j = (i + 1) % n; s.add([a[j], a[i], b[i], b[j]], [(0, 1, 2, 3)], e, **k)
        if solid: s.solid(np.r_[a, b], [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [((i + 1) % n, i, n + i, n + (i + 1) % n) for i in range(n)])
    def lathe(s, prof, col, seg=16, c=(0, 0, 0), wob=0., a0=0, a1=None, solid=False, **k):
        """Turn an (r, z) outline, listed bottom to top. col may be one colour or one per ring."""
        a1 = a0 + TAU if a1 is None else a1; P = np.asarray(prof, float); m = len(P); full = abs(a1 - a0 - TAU) < 1e-6; ns = seg if full else seg + 1
        A = a0 + (a1 - a0) * np.arange(ns) / seg; v = np.array([[c[0] + r * math.cos(t), c[1] + r * math.sin(t), c[2] + z] for r, z in P for t in A])
        if wob: v = v + np.c_[noise3(v, 2.1, 1), noise3(v, 2.1, 2), noise3(v, 2.1, 5)] * wob
        f = [(i * ns + j, i * ns + (j + 1) % ns, (i + 1) * ns + (j + 1) % ns, (i + 1) * ns + j) for i in range(m - 1) for j in range(seg)]
        cc = np.asarray(col, float); cc = np.repeat(cc, ns, 0) if cc.ndim == 2 else cc; s.add(v, f, cc, **k)
        if solid: s.solid(v, f)
    def tube(s, path, rad, col, seg=8, cap=True, squash=1., **k):
        P = np.asarray(path, float); n = len(P); rad = np.broadcast_to(np.asarray(rad, float), n); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
        up = np.array([0, 0, 1.]) if abs(T[0, 2]) < .9 else np.array([1., 0, 0]); v = []
        for i in range(n):
            a = np.cross(T[i], up); a /= np.linalg.norm(a) + 1e-9; b = np.cross(a, T[i]); up = b
            v += [P[i] + rad[i] * (a * math.cos(t) + b * squash * math.sin(t)) for t in np.arange(seg) * TAU / seg]
        f = [(i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg) for i in range(n - 1) for j in range(seg)]
        if cap: f += [tuple(range(seg)), tuple(range((n - 1) * seg, n * seg))[::-1]]
        for key in ('sway', 'glow'):
            if key in k and hasattr(k[key], '__len__'): k[key] = np.repeat(np.asarray(k[key], float), seg)
        cc = np.asarray(col, float); s.add(v, f, np.repeat(cc, seg, 0) if cc.ndim == 2 else cc, **k)
    def blob(s, c, r, col, sub=2, lump=.12, freq=1.2, sd=0, top=None, solid=False, flat=None, **k):
        """Noisy pebble / bush / boulder. `top` tints what faces the sky."""
        V, F = ico(sub); r = np.broadcast_to(np.asarray(r, float), 3); p = V * (1 + lump * noise3(V * freq + sd, 1.3, sd)[:, None]) * r
        if flat is not None: p[:, 2] = np.maximum(p[:, 2], flat)
        cc = np.repeat(np.asarray(col, float)[None], len(V), 0)
        if top is not None: cc = mix(cc, np.asarray(top, float), smooth(.0, .75, V[:, 2])[:, None])
        s.add(p + np.asarray(c, float), F, cc, **k)
        if solid: s.solid(p + np.asarray(c, float), F)
    def grid(s, fn, nu, nv, col, both=False, solid=False, **k):
        """Surface from fn(u, v) -> xyz, u and v in 0..1. col may be fn(u, v) -> rgb, sway likewise."""
        U, W = np.meshgrid(np.linspace(0, 1, nu + 1), np.linspace(0, 1, nv + 1), indexing='ij'); U, W = U.ravel(), W.ravel()
        v = np.array([fn(u, w) for u, w in zip(U, W)]); m = nv + 1; f = [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(nu) for j in range(nv)]
        cc = np.array([col(u, w) for u, w in zip(U, W)]) if callable(col) else col
        k = {a: (np.array([b(u, w) for u, w in zip(U, W)]) if callable(b) else b) for a, b in k.items()}
        s.add(v, f, cc, **k)
        if solid: s.solid(v, f)

def outward(p, f):
    """Turn faces of a convex block (centred on the origin) so they look away from its middle."""
    a, b, c = p[f[0][0]], p[f[0][1]], p[f[0][2]]
    return f if np.dot(np.cross(b - a, c - a), a + b + c) > 0 else [q[::-1] for q in f]

_ico = {}
def ico(sub):
    if sub not in _ico:
        import bmesh; bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); bm.verts.ensure_lookup_table()
        _ico[sub] = (np.array([v.co[:] for v in bm.verts]), [tuple(v.index for v in f.verts) for f in bm.faces]); bm.free()
    return _ico[sub]

def arch(w, h, n=8, pointed=.18, x=0, z=0):
    """Outline of an arched opening, counter-clockwise, foot at z."""
    r = w / 2; pts = [(-r, 0), (r, 0)]
    for i in range(n + 1): t = math.pi * i / n; pts.append((r * math.cos(t), h - r + r * math.sin(t) * (1 + pointed * max(0, 1 - abs(math.cos(t)) * 1.4))))
    return [(x + a, z + b) for a, b in pts]

# ---------------------------------------------------------------- to Blender and out
def reset(): bpy.ops.wm.read_factory_settings(use_empty=True)

TOP = 1.                                                              # how bright a wall may get when many lamps hang close to it
def warmth(me, lamps):
    """How much lamplight each point catches after dark. Kept in the colour's alpha."""
    n = len(me.vertices); V = np.empty(n * 3, np.float32); me.vertices.foreach_get('co', V); V = V.reshape(n, 3); N = np.empty(n * 3, np.float32); me.vertex_normals.foreach_get('vector', N); N = N.reshape(n, 3); E = np.zeros(n)
    for x, y, z, k in lamps:
        D = np.array([x, y, z]) - V; d2 = (D * D).sum(1); i = np.nonzero(d2 < 81)[0]
        if len(i): d = np.sqrt(d2[i]) + 1e-4; c = np.clip((N[i] * D[i]).sum(1) / d, 0, 1) * .85 + .15; E[i] += k * c * (1 - d / 9) ** 2 / (1 + (d / 1.7) ** 2)
    return TOP * (1 - np.exp(-1.5 * E / TOP))

def to_object(g, lamps=None):
    V, Col = np.concatenate(g.V), np.concatenate(g.Col); me = bpy.data.meshes.new(g.name); me.from_pydata(V.tolist(), [], g.F); me.polygons.foreach_set('use_smooth', np.ones(len(me.polygons), bool))
    ob = bpy.data.objects.new(g.name, me); bpy.context.collection.objects.link(ob)
    a = me.color_attributes.new('Col', 'BYTE_COLOR', 'POINT'); a.data.foreach_set('color_srgb', np.c_[Col, np.full(len(V), lamps) if isinstance(lamps, float) else warmth(me, g.lamps if lamps is None else lamps)].ravel().astype(np.float32))
    uv = me.uv_layers.new(name='SwayGlow'); li = np.empty(len(me.loops), np.int32); me.loops.foreach_get('vertex_index', li)
    uv.data.foreach_set('uv', np.c_[np.concatenate(g.Sw), 1 - np.concatenate(g.Gl)][li].ravel().astype(np.float32))      # the exporter turns v upside down: 1 - v
    mat = bpy.data.materials.get('paint') or bpy.data.materials.new('paint'); mat.use_nodes = True; nt = mat.node_tree
    if 'Vcol' not in nt.nodes:
        n = nt.nodes.new('ShaderNodeVertexColor'); n.name = 'Vcol'; n.layer_name = 'Col'; b = next(q for q in nt.nodes if q.type == 'BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value = 1; nt.links.new(n.outputs[0], b.inputs[0])
    me.materials.append(mat); return ob

def shade_at(ob):
    """How much light reaches each corner of a mesh, 0 to 1."""
    me = ob.data; a = me.color_attributes.new('AO', 'FLOAT_COLOR', 'POINT'); me.color_attributes.active_color = a
    for o in bpy.context.scene.objects: o.select_set(o == ob)
    bpy.context.view_layer.objects.active = ob; bpy.ops.object.bake(type='AO')
    n = len(me.vertices); ao = np.empty(n * 4, np.float32); me.color_attributes['AO'].data.foreach_get('color', ao); me.color_attributes.remove(me.color_attributes['AO']); return np.clip(ao.reshape(n, 4)[:, 0], 0, 1)

def dig(ob, ao, under=None, reach=.45, low=.12, touch=.58):
    """A corner that ended up inside something else sees no light at all, and drags the whole wall down with it. So ask again,
    from a little way in, and keep a little of the dark, because two things are touching there. What is under the ground takes after
    what is above it."""
    me = ob.data; n, nl, nf = len(me.vertices), len(me.loops), len(me.polygons); P = np.empty(n * 3); me.vertices.foreach_get('co', P); P = P.reshape(n, 3); L = np.empty(nl, np.int64); me.loops.foreach_get('vertex_index', L); T = np.empty(nf, np.int64); me.polygons.foreach_get('loop_total', T); N = np.empty(nf * 3); me.polygons.foreach_get('normal', N); N = N.reshape(nf, 3)
    f = np.repeat(np.arange(nf), T); S = np.r_[0, np.cumsum(T)[:-1]]; buried = ao < low; hit = np.zeros(nf, bool); np.logical_or.at(hit, f, buried[L]); k = hit[f]
    c = np.add.reduceat(P[L], S) / T[:, None]; d = c[f] - P[L]; Q = (P[L] + d * np.minimum(.45, reach / np.maximum(np.linalg.norm(d, axis=1), 1e-6))[:, None] + N[f] * .03)[k]; t = T[hit]; s = np.r_[0, np.cumsum(t)[:-1]]
    if len(t):
        got = np.zeros(n)
        for side in (1, -1):                                                                             # (and from behind, in case somebody hung it up the wrong way round)
            m2 = bpy.data.meshes.new('dig'); m2.from_pydata((Q if side > 0 else Q - N[f][k] * .06).tolist(), [], [tuple(range(a, a + b))[::side] for a, b in zip(s, t)]); o2 = bpy.data.objects.new('dig', m2); bpy.context.collection.objects.link(o2); m2.materials.append(ob.data.materials[0]); bpy.context.view_layer.update()
            q = shade_at(o2); bpy.data.objects.remove(o2); np.maximum.at(got, L[k], q)
        ao = np.where(buried, np.maximum(ao, np.minimum(got, touch)), ao)
    far = buried & (ao < low); far = far | under(P) if under else far
    for _ in range(4):
        w = (~far)[L].astype(float); a = np.add.reduceat(ao[L] * w, S); b = np.add.reduceat(w, S); ok = (b > 0)[f] & far[L]
        if not ok.any(): break
        u = np.zeros(n); v = np.zeros(n); np.add.at(u, L[ok], (a / np.maximum(b, 1))[f][ok]); np.add.at(v, L[ok], 1.); g = v > 0; ao = np.where(g, u / np.maximum(v, 1), ao); far &= ~g
    return ao

def bake_ao(objs, dist=2.6, samples=48, tint='#5a5f9c', strength=.85, extra=(), soft=False, under={}):
    """Bake shade into the colours: where light cannot reach, the paint goes violet-blue."""
    t = time.time(); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = samples; sc.cycles.use_denoising = False
    if sc.world is None: sc.world = bpy.data.worlds.new('w')
    sc.world.light_settings.distance = dist; sc.render.bake.target = 'VERTEX_COLORS'; tint = C(tint)
    for ob in objs:
        me = ob.data; n = len(me.vertices); ao = shade_at(ob)
        if soft: ao = dig(ob, ao, under.get(ob.name), touch=1. if ob.name in under else .58)              # (big plain walls out in the sand stay plain)
        c = np.empty(n * 4, np.float32); me.color_attributes['Col'].data.foreach_get('color_srgb', c); c = c.reshape(n, 4)
        k = (1 - smooth(.05, .92, ao)) * strength; c[:, :3] = c[:, :3] * (1 - k[:, None]) + c[:, :3] * tint * 1.02 * k[:, None]
        me.color_attributes['Col'].data.foreach_set('color_srgb', c.ravel()); me.color_attributes.active_color = me.color_attributes['Col']
    print(f'  shade baked in {time.time() - t:.1f}s')

def veil(gs, name):
    """What only the camera bumps into: carved windows and palm trunks. People pass, the view does not."""
    V = []; F = []
    for g in gs: F += [tuple(k + len(V) for k in f) for f in g.eF]; V += g.eV
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); ob.hide_render = True; return ob
def collider(g):
    V = np.concatenate(g.cV); me = bpy.data.meshes.new(g.name + '_solid'); me.from_pydata(V.tolist(), [], g.cF); ob = bpy.data.objects.new(g.name + '_solid', me); bpy.context.collection.objects.link(ob); return ob

def export(name, objs, extras=None, anim=False):
    import json
    for o in bpy.context.scene.objects: o.select_set(o in objs)
    if extras is not None: bpy.context.scene['spots'] = json.dumps(extras)
    os.makedirs(BLENDS, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(BLENDS, name + '.blend'), compress=True)
    os.makedirs(os.path.join(HERE, 'glb'), exist_ok=True); p = os.path.join(HERE, 'glb', name + '.glb')
    bpy.ops.export_scene.gltf(filepath=p, export_format='GLB', use_selection=True, export_yup=True, export_apply=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, export_materials='EXPORT', export_animations=anim, export_extras=True, export_skins=True, export_attributes=True)
    if extras is not None: json.dump(extras, open(os.path.join(ASSETS, name + '.json'), 'w'))
    squeeze(p)
    tris = sum(sum(len(f.vertices) - 2 for f in o.data.polygons) for o in objs if o.type == 'MESH'); print(f'  {name}: {tris} triangles, {os.path.getsize(p) // 1024} KB')

def pack(p):
    """The game's copy: the same model, squashed, as text inside a .json, which every web host serves as an ordinary file."""
    import base64, gzip, json; n = os.path.basename(p)[:-4]
    json.dump({'gz': base64.b64encode(gzip.compress(tight(p), 9, mtime=0)).decode()}, open(os.path.join(ASSETS, n + '.model.json'), 'w'))

BITS = ['--quantize-position', '14', '--quantize-normal', '8', '--quantize-color', '8', '--quantize-generic', '8']
def tight(p):
    """The model with its numbers written down as differences (EXT_meshopt_compression): half the size, and game/lib/meshopt.js puts it back."""
    import subprocess, tempfile; cli = os.path.join(HERE, 'node_modules', '.bin', 'gltf-transform')
    if not os.path.exists(cli): return open(p, 'rb').read()
    with tempfile.TemporaryDirectory() as d: q = os.path.join(d, 'q.glb'); subprocess.run([cli, 'meshopt', p, q, '--level', 'medium', *BITS, '--quantize-texcoord', '12'], check=True, stdout=subprocess.DEVNULL); return open(q, 'rb').read()

def squeeze(p):
    """Store positions as 16-bit and colours and normals as 8-bit numbers (KHR_mesh_quantization)."""
    import subprocess; cli = os.path.join(HERE, 'node_modules', '.bin', 'gltf-transform')
    if os.path.exists(cli): subprocess.run([cli, 'quantize', p, p, *BITS, '--quantize-texcoord', '10'], check=True, stdout=subprocess.DEVNULL)
    pack(p)

def shots():
    """Where check renders go (not saved in git)."""
    p = os.path.join(HERE, '..', 'shots', ''); os.makedirs(p, exist_ok=True); return p


def look(path, eye, target, lens=35, res=(1200, 700), sun=(50, 0, -120), strength=3.2, bg='#9cc4d4', samples=12):
    """Quick check render."""
    sc = bpy.context.scene; cam = bpy.data.objects.get('lookcam') or bpy.data.objects.new('lookcam', bpy.data.cameras.new('lookcam'))
    if cam.name not in sc.objects: sc.collection.objects.link(cam)
    cam.data.lens = lens; cam.data.clip_end = 3000; cam.location = eye; cam.rotation_euler = (Vector(target) - Vector(eye)).to_track_quat('-Z', 'Y').to_euler(); sc.camera = cam
    su = bpy.data.objects.get('looksun') or bpy.data.objects.new('looksun', bpy.data.lights.new('looksun', 'SUN'))
    if su.name not in sc.objects: sc.collection.objects.link(su)
    su.data.energy = strength; su.data.color = (1, .9, .74); su.rotation_euler = [math.radians(a) for a in sun]
    if sc.world is None: sc.world = bpy.data.worlds.new('w')
    sc.world.use_nodes = True; w = next((n for n in sc.world.node_tree.nodes if n.type == 'BACKGROUND'), None)
    if w: w.inputs[0].default_value = (*(C(bg) ** 2.2), 1); w.inputs[1].default_value = .9
    sc.render.engine = 'CYCLES'; sc.cycles.samples = samples; sc.cycles.use_denoising = False; sc.view_settings.view_transform = 'Standard'
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.filepath = path; sc.render.image_settings.file_format = 'JPEG'; bpy.ops.render.render(write_still=True)
