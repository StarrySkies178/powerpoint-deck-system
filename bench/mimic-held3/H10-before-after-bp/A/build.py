# H10 build A, step 2 (run in A/ after build.js): place the deck's frame and the stored diagram bp-038.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 9902825 / EMU, 6858000 / EMU

frame = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 38, "bp")
print(o.place(OUT, 1, frame, (0, 0, SW, SH), STORE, layer="back"))

obj = o.get(STORE, "bp-038")
X, Y, W, H = [v / EMU for v in obj["bbox"]]          # placed at its own place and size on the source slide
print(o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original"))
