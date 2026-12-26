"""Run after rebuilding any model or picture: tells the loading bar in game/src/world.js the new file sizes."""
import os, re
G = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'game'); W = os.path.join(G, 'src', 'world.js'); w = open(W).read()
new = re.sub(r"\['([\w\-]+\.[\w.\-]+)', \d+\]", lambda m: "['%s', %d]" % (m[1], os.path.getsize(os.path.join(G, 'assets', m[1]))), w)
open(W, 'w').write(new); print('sizes updated' if new != w else 'sizes already right')
