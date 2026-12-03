# H10 A: copy of AT Kearney charts slide 80.
# Deck frame (frame_object) + stored slide object atk-080 (its two chart pictures dropped) + the pictures'
# vectorised versions atk-080v2 (pie) and atk-080v1 (stacked column), placed where the pictures drew them.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects", "store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

def union(obj, idx):
    bbs = [o._xfrm(el) for i, el in enumerate(o._frag(o.ungroup(obj))) if i in idx]
    x0 = min(b[0] for b in bbs); y0 = min(b[1] for b in bbs)
    return x0, y0, max(b[0] + b[2] for b in bbs) - x0, max(b[1] + b[3] for b in bbs) - y0

def box_for(obj, idx, target):
    """Box (in) for place() so that parts idx of obj land on target (x, y, w, h in inches), same scale both ways."""
    X, Y, W, H = obj["bbox"]; ux, uy, uw, uh = union(obj, idx)
    s = min(target[2] * EMU / uw, target[3] * EMU / uh)
    return ((target[0] * EMU - (ux - X) * s) / EMU, (target[1] * EMU - (uy - Y) * s) / EMU, W * s / EMU, H * s / EMU)

# 1. the deck's own frame: logo, red rule, running header line, footer, notes/source, page number
frame = o.frame_object(os.path.join(CONV, "AT-Kearney-charts.pptx"), 80, "atk")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

# 2. the slide object without its two picture charts (parts 3 = column picture, 10 = pie picture)
obj = o.drop(o.get(STORE, "atk-080"), [3, 10])
X, Y, W, H = obj["bbox"]
print("atk-080", o.place(OUT, 1, obj, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original"))

# 3. pie: vectorised picture atk-080v2; part 4 is a picture crop of "22%" (a picture of text): dropped, the
#    "2nd Qtr" label carries the share as its second line; wedges in the pie's grey
pie = o.get(STORE, "atk-080v2")
pie = o.drop(pie, [4])
pie = o.set_texts(pie, [], fixed={"2nd Qtr": ["2nd Qtr", "22%"]})
pie = o.recolour(pie, {"accent6": "#ADAAA1"})
PIE_AT = (201 / 192, 588 / 192, 538 / 192, 536 / 192)          # wedges' box on the original (1920 px = 10 in)
b = box_for(pie, [0, 1, 2, 3], PIE_AT)
print("pie", o.place(OUT, 1, pie, b, STORE, colours="original", fonts="original", scale_text=False))

# 4. stacked column: vectorised picture atk-080v1. Its legend is a broken trace (letters as loose glyph shapes,
#    markers read as '上' / '日'): parts 8-13, 16, 21-23 dropped. Colours: the trace uses one slot for several
#    colours (accent2 = orange segment, navy segment and black ticks), so the navy segment and the ticks get their own
#    slot first, then each slot its colour from the original.
col = o.get(STORE, "atk-080v1")
col = o.recolour_elements(col, [1], "accent5")
col = o.recolour_elements(col, [14, 15], "tx1")
col = o.recolour(col, {"bg2": "#EFEEEC", "accent2": "#FCA349", "accent4": "#858273", "accent5": "#364087",
                       "accent3": "#778142", "accent1": "#9B1617"})
col = o.drop(col, [8, 9, 10, 11, 12, 13, 16, 21, 22, 23])
segs = [i for i, e in enumerate(o.elements(col)) if e["bbox"][2] > 1000000 and e["bbox"][3] > 300000]
COL_AT = (1320 / 192, 511 / 192, 246 / 192, 677 / 192)          # segments' box on the original
b = box_for(col, segs, COL_AT)
print("column", o.place(OUT, 1, col, b, STORE, colours="original", fonts="original", scale_text=False))
