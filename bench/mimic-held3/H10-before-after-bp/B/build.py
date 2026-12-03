# H10 build B, step 2 (run in B/ after build.js): the deck's frame with new footer text and page number, and the
# stored diagram bp-038 in its original design. The diagram has no text; v2.148: one stage more on each arc (extend on
# an arc; it could not be changed before, see report.md, Tool gaps).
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
# v2.148 (G5): extend takes one arc of a cycle at a time: one stage more on each arc (upper: parts 4, 6, 5;
# lower: parts 1, 3, 2, numbered as objstore.elements lists them). Placed at the original's box.
X, Y, W, H = [v / EMU for v in obj["bbox"]]
obj = o.extend(o.extend(obj, 4, indices=[4, 6, 5]), 4, indices=[1, 3, 2])
print(o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original"))
