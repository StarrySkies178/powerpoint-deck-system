# H06-map-map, build A: the deck's frame and the stored map map-037, both as in the source slide.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Maps-world-US-China.pptx")
OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

try:                                             # slide 37 has no logo, rules or footer: frame_object says so
    fr = o.frame_object(DECK, 37, "map")
    print("frame", o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original"))
except ValueError as e:
    print("no frame placed:", e)

m = o.get(STORE, "map-037")
box = tuple(v / EMU for v in m["bbox"])          # its own place and size on the 10 x 7.5 in slide (scale 1)
r = o.place(OUT, 1, m, box, STORE, colours="original", fonts="original")
print("map", r)
