# Build A: place the slide's own stored map (map-009) at its source position, original colours and fonts.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
m = o.get(STORE, "map-009")
x, y, w, h = [v / EMU for v in m["bbox"]]
out = os.path.join(HERE, "candidate.pptx")
print(o.place(out, 1, m, (x, y, w, h), STORE, colours="original", fonts="original", layer="back"))
