"""Him, from the town (assets/farhim). Once he's awake he stays in the bay for good, and nobody can draw half a million triangles every morning.

Takes giant.py's two models as they were packed, melts everything that never comes off into one piece, and leaves about a thirtieth of it.
    python3 farhim.py            python3 farhim.py look"""
import json, subprocess, tempfile
from lib import *

def bring(n):
    p = os.path.join(tempfile.mkdtemp(), n + '.glb'); subprocess.run(['node', os.path.join(HERE, 'plain.mjs'), os.path.join(HERE, 'glb', n + '.glb'), p], check=True); was = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=p); return [o for o in bpy.data.objects if o not in was]
def one(name, obs, k, ang):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]; bpy.ops.object.parent_clear(type='CLEAR_KEEP_TRANSFORM'); bpy.ops.object.join() if len(obs) > 1 else None; bpy.ops.object.transform_apply(); o = bpy.context.view_layer.objects.active; me = o.data; o.name = me.name = name
    a = me.color_attributes[0]; me.color_attributes.active_color = a; bpy.ops.geometry.color_attribute_convert(domain='CORNER', data_type='BYTE_COLOR') if a.domain != 'CORNER' else None; me.color_attributes[0].name = 'Col'
    if 'custom_normal' in me.attributes: bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.02); bpy.ops.object.mode_set(mode='OBJECT')
    d = o.modifiers.new('few', 'DECIMATE'); d.ratio = k; d.use_collapse_triangulate = True; bpy.ops.object.modifier_apply(modifier='few'); bpy.ops.object.shade_smooth_by_angle(angle=math.radians(ang)); return o

if __name__ == '__main__':
    reset(); A, B = bring('giant'), bring('hush'); keep = lambda o: o.type == 'MESH' and not o.name.endswith('_solid') and o.name.split('.')[0] not in ('stream', 'mouth') and not o.name.startswith(('s_', 'i', 'w', 'r2', 'cover', 'horn', 'sock', 'slip'))
    skin, town = [o for o in A if keep(o)], [o for o in B if keep(o)]; print(sorted(o.name for o in skin), sorted(o.name for o in town)); [bpy.data.objects.remove(o) for o in [*A, *B] if o not in skin and o not in town]
    him, city = one('farhim', skin, .06, 60), one('farcity', town, .075, 30)
    if 'look' in sys.argv: look(shots() + 'farhim.png', (150, 190, 60), (0, 20, 12), 45, (1200, 560), sun=(60, 0, 60)); look(shots() + 'farhim2.png', (-190, 160, 30), (0, 20, 12), 45, (1200, 560), sun=(60, 0, 60))
    else:
        # the sea goes round him the same way, and there's a lamp on every roof: down from above, wherever something's in the way
        bulk = json.load(open(os.path.join(ASSETS, 'giant.json')))['bulk']; L = []; drop = lambda x, z: (lambda h: h[1].z if h[0] else -9)(city.ray_cast((x, -z, 60), (0, 0, -1)))
        for a in np.arange(0, 360, 7.5):
            for r in np.arange(31, 15, -.35):
                x, z = math.sin(math.radians(a)) * r, math.cos(math.radians(a)) * r; y = drop(x, z)
                if y > 19.5: k = 1 + .55 / r; L.append([x * k, y - .5 - .5 * (len(L) % 2), z * k]); break
        for i in range(40):
            r = 14 * math.sqrt((i + .5) / 40); x, z = math.sin(math.radians(i * 137.5)) * r, math.cos(math.radians(i * 137.5)) * r; y = drop(x, z)
            if y > 21: L.append([x, y + .9, z])
        export('farhim', [him, city], {'bulk': bulk, 'lamps': [[round(float(q), 2) for q in p] for p in L]}); print(len(L), 'lamps')
