# H10 build B, step 2 (run in B/ after build.js): the deck's frame with new footer text and page number, and the
# stored diagram bp-038 in its original design. The diagram has no text; its item count could not be changed
# (extend raises NeedsGenerator, see report.md, Tool gaps), so it is placed as is.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 9902825 / EMU, 6858000 / EMU

frame = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 38, "bp")
print(o.fixed_texts(frame))
frame = o.set_texts(frame, [], fixed={0: [["RETAIL BANKING       ", "12"]]})
# set_texts re-measures the object box to its shapes (logo to footer), so the frame is placed at that box, not
# at the full slide, to keep it at scale 1
print(o.place(OUT, 1, frame, tuple(v / EMU for v in frame["bbox"]), STORE, layer="back"))

obj = o.get(STORE, "bp-038")
try:
    o.extend(obj, 7)                                   # one stage more: refused for this drawing (tool gap)
except o.NeedsGenerator as e:
    print("extend(bp-038, 7):", e)
X, Y, W, H = [v / EMU for v in obj["bbox"]]
print(o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original"))
