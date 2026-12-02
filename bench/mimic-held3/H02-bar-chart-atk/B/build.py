# H02 build B (run after build.js, with B/ as working directory): the design of build A from the same stored
# objects, with new text and numbers wherever the store tools reach. Count stays 8: extend() cannot re-count
# atk-102's labels or the vectorised charts (see report.md, Tool gaps).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
ST = os.path.join(ROOT, "Objects", "store"); E = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
ORIG = dict(colours="original", fonts="original")

def frame_box(oid):
    xf = O._frag(O.get(ST, oid))[0].find("p:grpSpPr/a:xfrm", O.NS)
    co, ce = xf.find("a:chOff", O.NS), xf.find("a:chExt", O.NS)
    return (int(co.get("x")) / E, int(co.get("y")) / E, int(ce.get("cx")) / E, int(ce.get("cy")) / E)

# 1. frame, with the notes/source refilled
fr = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 102, "atk")
fr = O.set_texts(fr, [], fixed={0: ["Margin after regional overheads", "Source: Company regional reports 2025; team analysis"]})
fx, fy, fw, fh = fr["bbox"]   # set_texts re-measures the object to its shapes: place it at that box, at its own size
print("frame", O.place(OUT, 1, fr, (fx / E, fy / E, fw / E, fh / E), ST, layer="back", **ORIG))

# 2. the two chart drawings, as in A (vectorised drawings: their shapes cannot take new data, see Tool gaps)
pie = O.get(ST, "atk-151c2")
pie = O.set_texts(pie, [""] * len(O.fixed_texts(pie)))
print("pie", O.place(OUT, 1, pie, frame_box("atk-102c2"), ST, keep_aspect=False, **ORIG))
wf = O.get(ST, "atk-156c1")
ft = dict(O.fixed_texts(wf)); inner = [1, 5, 6, 8, 9, 14, 20]
assert [ft[i] for i in inner] == ["30", "20", "25", "55", "10", "25", "65"], ft
wf = O.set_texts(wf, [], fixed={i: "" for i in inner})
wf = O.recolour(wf, {"accent1": "accent2", "accent2": "accent1"})
print("waterfall", O.place(OUT, 1, wf, frame_box("atk-102c1"), ST, keep_aspect=False, **ORIG))

# 3. the slide's own object refilled: running head, headline, chart titles, 16 value labels (row by row: left, right),
#    8 category cells
s = O.get(ST, "atk-102")
old = [t for _, t in O.fixed_texts(s)]
assert old[:4] == ["think-cell charts – Bars", "Butterfly style; axel labels set with PPT table tool", "Chart 1 title", "Chart 2 title"], old
rows = [("52.3", "12.4"), ("48.9", "10.8"), ("41.2", "14.1"), ("36.5", "9.7"), ("29.8", "11.2"), ("24.1", "8.3"), ("18.6", "13.5"), ("12.7", "7.9")]
boxes = ["Regional performance – Bars", "Sales leads in the North; margin peaks in the East", "Sales, US$ mn", "Margin, %"]
boxes += [v for r in rows for v in r]
cats = ["North", "South", "East", "West", "Central", "Coastal", "Inland", "Islands"]
s = O.set_texts(s, boxes + cats)
X, Y, W, H = s["bbox"]
print("atk-102", O.place(OUT, 1, s, (X / E, Y / E, W / E, H / E), ST, layer="top", **ORIG))
