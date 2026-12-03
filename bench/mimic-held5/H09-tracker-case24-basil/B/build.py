# H09 build B: the same design from the same stored objects, with new content and one agenda item MORE (5).
# - case24-basil-003: objstore.extend(obj, 5, indices=[4, 5, 6, 7], strict=False) adds a fifth bullet box at the
#   list's own pitch under the fourth; the four stored boxes keep their places, so their bullets still sit on the
#   bullet dots the stored photo carries. (Default strict=True refuses: the boxes differ in width. One item fewer
#   was tried first with drop(): it leaves the photo's fourth baked-in dot on its own; see report, Tool gaps.)
#   Title and bullets refilled with set_texts(fixed=...); placed at its own size and place, original colours/fonts.
# - the deck's frame (frame_object, slide 3) on top, as in A, its page number refilled.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2024-BASIL-Taikang-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5

obj = objstore.get(STORE, "case24-basil-003")
bbox0 = list(obj["bbox"])
obj = objstore.extend(obj, 5, indices=[4, 5, 6, 7], strict=False)   # parts 4-7 = the four bullet boxes
print(objstore.fixed_texts(obj))
obj = objstore.set_texts(obj, [], fixed={
    0: "CONTENTS",
    1: "Situation Overview",
    2: "Customer Insights",
    3: "Competitive Landscape",
    4: "Growth Strategy",
    5: "Roadmap and Financials",
})
x, y, w, h = [v / EMU for v in obj["bbox"]]
assert obj["bbox"] == bbox0, (obj["bbox"], bbox0)
print(objstore.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original", layer="top"))

fr = objstore.frame_object(DECK, 3, "case24-basil")
fr = objstore.set_texts(fr, [], fixed={1: "4"})
print(objstore.place(OUT, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="top"))
