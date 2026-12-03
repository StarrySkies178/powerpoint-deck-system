# H10 B: changed content from the same stored objects as A: deck frame, atk-080 (pictures dropped, texts refilled,
# its area labels re-placed one by one), atk-080v2 (pie, labels refilled), atk-080v1 (column, one segment fewer).
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects", "store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
PX = 192.0                                                       # original-1920.png: 192 px to the inch

def union(obj, idx):
    bbs = [o._xfrm(el) for i, el in enumerate(o._frag(o.ungroup(obj))) if i in idx]
    x0 = min(b[0] for b in bbs); y0 = min(b[1] for b in bbs)
    return x0, y0, max(b[0] + b[2] for b in bbs) - x0, max(b[1] + b[3] for b in bbs) - y0

def fit(obj, idx, target, same=True):
    """place() box (in) so that parts idx land on target (in); same=True keeps the aspect. Returns box, sx, sy."""
    X, Y, W, H = obj["bbox"]; ux, uy, uw, uh = union(obj, idx)
    sx, sy = target[2] * EMU / uw, target[3] * EMU / uh
    if same: sx = sy = min(sx, sy)
    return ((target[0] * EMU - (ux - X) * sx) / EMU, (target[1] * EMU - (uy - Y) * sy) / EMU, W * sx / EMU, H * sy / EMU), sx, sy

# 1. deck frame, its notes and source refilled
frame = o.frame_object(os.path.join(CONV, "AT-Kearney-charts.pptx"), 80, "atk")
frame = o.set_texts(frame, [], fixed={0: ["Excludes intercompany sales and returns",
                                          "Source: Company sales ledger 2025; team analysis"]})
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

# 2. slide object: pictures (3, 10) and the six area labels (3-8 after the drop) out; texts refilled
base = o.drop(o.get(STORE, "atk-080"), [3, 10])
label = o.element(base, 3)                                        # the "Area 1" label, reused for each segment
main = o.drop(base, [3, 4, 5, 6, 7, 8])
main = o.set_texts(main, [], fixed={"Excel charts – Combined & pies": "Sales review – Regions & segments",
                                    "One colored Pie chart breakout to stacked column chart": "Northern region sales broken out by customer segment",
                                    "2004 Total = US$XX mn": "2025 Total = US$168 mn"})
X, Y, W, H = main["bbox"]
print("atk-080", o.place(OUT, 1, main, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original"))

# 3. pie (atk-080v2): "22%" picture crop out, labels refilled (the wedges are traced shapes: their angles stay)
pie = o.drop(o.get(STORE, "atk-080v2"), [4])
pie = o.set_texts(pie, [], fixed={"4th Qtr\n26%": ["West", "26%"], "1st Qtr\n29%": ["North", "29%"],
                                  "2nd Qtr": ["East", "22%"], "3rd Qtr\n23%": ["South", "23%"]})
pie = o.recolour(pie, {"accent6": "#ADAAA1"})
b, _, _ = fit(pie, [0, 1, 2, 3], (201 / PX, 588 / PX, 538 / PX, 536 / PX))
print("pie", o.place(OUT, 1, pie, b, STORE, colours="original", fonts="original", scale_text=False))

# 4. column (atk-080v1): colours as in A; legend trace out; ONE SEGMENT FEWER: the top segment (part 3) and its
#    value "34" (part 18) dropped, the five left stretched over the column's full height so the leader lines still meet it
col = o.get(STORE, "atk-080v1")
col = o.recolour_elements(col, [1], "accent5")
col = o.recolour_elements(col, [14, 15], "tx1")
col = o.recolour(col, {"bg2": "#EFEEEC", "accent2": "#FCA349", "accent4": "#858273", "accent5": "#364087",
                       "accent3": "#778142", "accent1": "#9B1617"})
col = o.drop(col, [3, 18, 8, 9, 10, 11, 12, 13, 16, 21, 22, 23])
col = o.set_texts(col, [], fixed={"Spend segments": "Customer segments"})
segs = [i for i, e in enumerate(o.elements(col)) if e["bbox"][2] > 1000000 and e["bbox"][3] > 300000]
# the trace keeps a backing shape behind two segments (it shows through their cut-out numbers): not a segment itself
inside = lambda a, c: a is not c and c[1] >= a[1] and c[1] + c[3] <= a[1] + a[3] + 10000
bbs = {i: o.elements(col)[i]["bbox"] for i in segs}
segs = [i for i in segs if not any(inside(bbs[i], bbs[j]) for j in segs if j != i)]
b, sx, sy = fit(col, segs, (1320 / PX, 511 / PX, 246 / PX, 677 / PX), same=False)
print("column", o.place(OUT, 1, col, b, STORE, keep_aspect=False, colours="original", fonts="original", scale_text=False))

# 5. one label per segment, beside its middle (the old labels sat at the old segments' middles)
X0, Y0 = col["bbox"][0], col["bbox"][1]
mids = sorted(((e["bbox"][1] + e["bbox"][3] / 2 - Y0) * sy) / EMU + b[1] for e in o.elements(col) if e["i"] in segs)
LX, LW, LH = 7596360 / EMU, 1155600 / EMU, 183240 / EMU
for name, m in zip(["Retail", "Wholesale", "Online", "Export", "Services"], mids):
    lb = o.set_texts(label, [], fixed={"Area 1": name})
    print(name, o.place(OUT, 1, lb, (LX, m - LH / 2, LW, LH), STORE, colours="original", fonts="original"))
