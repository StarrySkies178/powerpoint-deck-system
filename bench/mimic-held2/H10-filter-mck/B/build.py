# Build B, step 2 (run in B/): the deck's frame with new texts, and mck-040 refilled with one more outgoing arrow (6 -> 7).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = o.EMU
W, H = 8959850 / E, 6721475 / E
fr = o.frame_object("/tmp/conv/McKinsey-frequently-used.pptx", 40, "mck")
fr = o.set_texts(fr, [], fixed={"Unit of measure": "Number of fund proposals, 2026",
                                "* Footnote\nSource: Source": ["\t*\tExcludes re-ups of existing fund managers",
                                                               "Source:\t\tFund pipeline database"]})
# set_texts re-measures the object's box from its shapes, so the frame's box is no longer (0, 0, slide W, H)
# (tool gap, report.md); placed at the box set_texts gives it, at scale 1, so every element stays where the deck has it
o.place(OUT, 1, fr, [v / E for v in fr["bbox"]], STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "mck-040")
x, y, w, h = [v / E for v in obj["bbox"]]
obj = o.explode(obj)                                       # the arrows sit in two groups; explode lifts them out
bottom = [e["i"] for e in o.elements(obj) if e["geom"] == "line" and e["bbox"][1] > obj["bbox"][1] + obj["bbox"][3] / 2]
obj = o.extend(obj, 7, indices=bottom)                     # 6 outgoing arrows -> 7, re-spaced over the same span
o.place(OUT, 1, obj, (x, y, w, h), STORE, texts=["Investment committee screen"], colours="original", fonts="original")
print("placed mck-040 (exploded, bottom arrows 6 -> 7) at", (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
