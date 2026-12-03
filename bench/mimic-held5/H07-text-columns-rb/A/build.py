# Build A (H07): deck frame + stored object rb-008 at its own place, original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400; W, H = 9907588 / E, 6858000 / E
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 8, "rb")
o.place(OUT, 1, fr, (0, 0, W, H), STORE, layer="back")
obj = o.get(STORE, "rb-008")
obj = o.set_texts(obj, ["Heading"] * 12)
X, Y, BW, BH = obj["bbox"]
o.place(OUT, 1, obj, (X / E, Y / E, BW / E, BH / E), STORE, colours="original", fonts="original")
print("placed", fr["id"], obj["id"])
