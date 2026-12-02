# H02 build A (run after build.js, with A/ as working directory): everything on the slide except the title is placed
# from the store with the store tools.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
ST = os.path.join(ROOT, "Objects", "store"); E = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
ORIG = dict(colours="original", fonts="original")

def frame_box(oid):
    """The box of slide 102's OLE chart frame, from the stored chart's own child extents (source-slide EMU)."""
    xf = O._frag(O.get(ST, oid))[0].find("p:grpSpPr/a:xfrm", O.NS)
    co, ce = xf.find("a:chOff", O.NS), xf.find("a:chExt", O.NS)
    return (int(co.get("x")) / E, int(co.get("y")) / E, int(ce.get("cx")) / E, int(ce.get("cy")) / E)

# 1. the deck's own frame: logo, red rule, notes/source, footer text, page number
fr = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 102, "atk")
print("frame", O.place(OUT, 1, fr, (0, 0, 10, 7.5), ST, layer="back", **ORIG))

# 2. the two chart pictures as original.png shows them. The picture's OLE previews are not slide 102's own charts
#    (atk-102c1/c2 are butterfly bars): the converted deck's slide 102 points at embeddings oleObject1/2.bin, which
#    every slide shares, so it shows the pie of slide 151 and the waterfall of slide 156, stretched into slide 102's
#    two chart frames. Those two drawings are in the store: placed into the same frames, unlabelled as in the picture.
pie = O.get(ST, "atk-151c2")
assert [t for _, t in O.fixed_texts(pie)][0] == "Item H"
pie = O.set_texts(pie, [""] * len(O.fixed_texts(pie)))                      # the picture's pie carries no labels
print("pie", O.place(OUT, 1, pie, frame_box("atk-102c2"), ST, keep_aspect=False, **ORIG))

wf = O.get(ST, "atk-156c1")
ft = dict(O.fixed_texts(wf)); inner = [1, 5, 6, 8, 9, 14, 20]                 # value labels inside/over the bars
assert [ft[i] for i in inner] == ["30", "20", "25", "55", "10", "25", "65"], ft
wf = O.set_texts(wf, [], fixed={i: "" for i in inner})                      # the picture keeps only the axis and "140"
wf = O.recolour(wf, {"accent1": "accent2", "accent2": "accent1"})           # picture: green steps, red total
print("waterfall", O.place(OUT, 1, wf, frame_box("atk-102c1"), ST, keep_aspect=False, **ORIG))

# 3. the slide's own object (headline, chart titles, running head, the 16 value labels, the category table),
#    at its own size and place; the table's 8 category cells refilled (stored empty as filler)
s = O.get(ST, "atk-102")
n_box = len(O.fixed_texts(s))
assert n_box == 20, n_box
cats = ["Category 1", "Category 2", "Category 3", "Category 4", "Category 2", "Category 6", "Category 7", "Category 8"]
s = O.set_texts(s, [None] * n_box + cats)
X, Y, W, H = s["bbox"]
print("atk-102", O.place(OUT, 1, s, (X / E, Y / E, W / E, H / E), ST, layer="top", **ORIG))
