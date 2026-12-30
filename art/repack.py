"""Packs every model in game/assets again the way lib.py packs them now, without making any of them again. Whatever else is in the file stays."""
import base64, glob, gzip, json, os, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from lib import ASSETS, tight
def one(p):
    d = json.load(open(p)); b = gzip.decompress(base64.b64decode(d['gz'])); a = os.path.getsize(p)
    if b'EXT_meshopt_compression' in b[:200000]: return 0, 0, p
    with tempfile.NamedTemporaryFile(suffix='.glb') as f: f.write(b); f.flush(); d['gz'] = base64.b64encode(gzip.compress(tight(f.name), 9, mtime=0)).decode()
    json.dump(d, open(p, 'w')); return a, os.path.getsize(p), p
if __name__ == '__main__':
    with ThreadPoolExecutor(3) as x: r = list(x.map(one, sys.argv[1:] or sorted(glob.glob(os.path.join(ASSETS, '*.model.json')))))
    print(len(r), 'models', sum(q[0] for q in r) // 1024, 'KB ->', sum(q[1] for q in r) // 1024, 'KB')
