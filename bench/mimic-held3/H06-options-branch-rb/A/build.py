# H06 build A: the deck's own frame (slide 116) at the back, then the slide's stored object rb-116 as drawn,
# at its own position and size, in its original colours and fonts.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
SW, SH = 9907588 / E, 6858000 / E
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 116, "rb")
print(o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back"))
ob = o.get(STORE, "rb-116")
x, y, w, h = [v / E for v in ob["bbox"]]
print(o.place(OUT, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
