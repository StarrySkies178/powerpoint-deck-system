# Build A, step 2 (run in A/): place the deck's frame and the slide's own stored object mck-040.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = o.EMU
W, H = 8959850 / E, 6721475 / E
fr = o.frame_object("/tmp/conv/McKinsey-frequently-used.pptx", 40, "mck")
o.place(OUT, 1, fr, (0, 0, W, H), STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "mck-040")
x, y, w, h = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, texts=["Text"], colours="original", fonts="original")
print("placed mck-040 at", (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
