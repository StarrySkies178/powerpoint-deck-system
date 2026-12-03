# H05 build A: place the deck frame and the slide's own stored object (bp-114) at their original places.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
out = os.path.join(HERE, "candidate.pptx")
fr = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 114, "bp")
print(o.place(out, 1, fr, (0, 0, 9902825 / EMU, 6858000 / EMU), STORE, layer="back", colours="original", fonts="original"))
ob = o.set_texts(o.get(STORE, "bp-114"), ["\u2026"] * 12)   # the slots: 6 headers and 6 bullets, as on the slide
x, y, w, h = [v / EMU for v in ob["bbox"]]
print(o.place(out, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
