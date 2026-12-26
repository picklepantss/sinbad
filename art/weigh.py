"""How many triangles does each kind of thing cost?  python3 weigh.py town"""
import sys, collections, importlib; from lib import *
W = collections.Counter(); _add = Geo.add
SKIP = {'add', 'box', 'prism', 'lathe', 'tube', 'blob', 'grid', '<lambda>', 'colbox'}
def add(s, v, f, *a, **k):
    fr = sys._getframe(1)
    while fr.f_code.co_name in SKIP or fr.f_code.co_name.startswith('<'): fr = fr.f_back
    W[(s.name, fr.f_code.co_name, fr.f_lineno if fr.f_code.co_name == 'build' else 0)] += sum(len(q) - 2 for q in f); return _add(s, v, f, *a, **k)
Geo.add = add; reset(); importlib.import_module(sys.argv[1]).build(); print('total', sum(W.values()))
for k, n in W.most_common(34): print(n, k)
