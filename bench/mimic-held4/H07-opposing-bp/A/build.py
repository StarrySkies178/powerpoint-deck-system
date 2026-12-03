# H07 build A: deck frame (logo, gold rule, footer, page number) + the slide's own stored object bp-009, as stored.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects", "store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 9902825 / EMU, 7.5
fr = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 9, "bp")
print("frame", o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back"))
obj = o.get(STORE, "bp-009")
x, y, w, h = [v / EMU for v in obj["bbox"]]          # its own place and size on the source slide (scale 1)
print("bp-009", o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original"))
