# H07 build A: the deck frame, then mck-282 without its four empty OLE chart frames, and the four vectorised charts in their boxes.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400.0
box = lambda bb: tuple(v / E for v in bb)

fr = o.frame_object(os.path.join(CONV, "McKinsey-frequently-used.pptx"), 282, "mck")
o.place(OUT, 1, fr, box(fr["bbox"]), STORE, layer="back", colours="original", fonts="original")

obj = o.explode(o.get(STORE, "mck-282"))
# the four OLE chart frames are empty in the store: take them out and put each vectorised chart in its box.
# (swap(obj, i, chart) fits the chart but scales its 12 pt value labels to 7 pt, see report: Tool gaps)
parts = o.elements(obj)
frames = [e for e in parts if e["kind"] == "graphicFrame"]
obj = o.drop(obj, [e["i"] for e in frames])
texts = ["Text"] * 4 + [f"Label {k}" for k in range(1, 5)] * 4
obj = o.set_texts(obj, texts)
o.place(OUT, 1, obj, box(obj["bbox"]), STORE, colours="original", fonts="original")
# each vectorised chart goes into its OLE frame's box (the stored box has the frame's proportions); scale_text=False
# keeps its 12 pt value labels (place() would scale them by 0.58)
for e, cid in zip(frames, ["mck-282c1", "mck-282c2", "mck-282c3", "mck-282c4"]):
    o.place(OUT, 1, o.get(STORE, cid), box(e["bbox"]), STORE, colours="original", fonts="original", scale_text=False)
print("placed mck-282 (frames dropped) + mck-282c1..c4")
