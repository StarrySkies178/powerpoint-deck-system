# H03 B: del-043 with one more column (6 markets), each cell's moon set to its own rating, new labels.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 43, "del")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), S, colours="original", fonts="original", layer="back")

base = o.get(S, "del-043")
# the five moon fills of the source, by level 0 (empty) .. 4 (full): rows 5, 4, 3, 2, 1 of column 1
MOON = {4: o.element(base, 34), 3: o.element(base, 37), 2: o.element(base, 36), 1: o.element(base, 38), 0: o.element(base, 35)}
# legend (parts 5-8) is lifted out before the column count changes: extend(columns=True) takes it with the
# columns it stands under (see report, tool gaps); it is placed back from the store at its own position
legend = [o.element(base, i) for i in (5, 6, 7, 8)]
tree = o.drop(base, [5, 6, 7, 8])
parts = list(o._frag(o.ungroup(tree)))
hdr = sorted((i for i, e in enumerate(parts) if o._xfrm(e) and o._xfrm(e)[1] < 1.9 * EMU), key=lambda i: o._xfrm(parts[i])[0])   # column headers
tree = o.extend(tree, 6, indices=hdr, columns=True)

# ratings: rows = drivers (top to bottom), columns = markets (left to right), 0 weak .. 4 strong
R = [[4, 3, 4, 2, 3, 1],
     [2, 3, 1, 4, 2, 3],
     [3, 2, 2, 1, 4, 2],
     [1, 0, 2, 3, 1, 4],
     [0, 1, 0, 2, 0, 1]]
kids = list(o._frag(o.ungroup(tree)))
moons = [(i, o._xfrm(e)) for i, e in enumerate(kids) if o._xfrm(e) and o._geom(e) == "ellipse" and o._xfrm(e)[1] > 2.2 * EMU]
def bands(vals, tol=0.2 * EMU):          # cluster centres into rows / columns
    out = []
    for v in sorted(vals):
        if not out or v - out[-1][-1] > tol: out.append([v])
        else: out[-1].append(v)
    return [sum(b) / len(b) for b in out]
cy = lambda b: b[1] + b[3] / 2; cx = lambda b: b[0] + b[2] / 2
rows = bands([cy(b) for _, b in moons]); cols = bands([cx(b) for _, b in moons])
assert len(rows) == 5 and len(cols) == 6, (len(rows), len(cols))
near = lambda L, v: min(range(len(L)), key=lambda k: abs(L[k] - v))
for i, b in moons:
    r = near(rows, cy(b)); c = near(cols, cx(b))
    tree = o.swap(tree, i, MOON[R[r][c]])

texts = ["UK", "DE", "FR", "US", "CN", "JP",            # market headers, left to right
         "Price", "Volume", "EBITDA", "Mix", "COGS", "Opex"]   # leaf boxes and root, reading order
print("slots", o.slot_boxes(tree))
tree = o.set_texts(tree, texts)
X, Y, W, H = [v / EMU for v in tree["bbox"]]
o.place(OUT, 1, tree, (X, Y, W, H), S, colours="original", fonts="original")
legend[1] = o.set_texts(legend[1], [], fixed={0: "high"})     # "strong" is fixed text, not a slot
legend[3] = o.set_texts(legend[3], [], fixed={0: "low"})      # "weak"
for e in legend:
    X, Y, W, H = [v / EMU for v in e["bbox"]]
    o.place(OUT, 1, e, (X, Y, W, H), S, colours="original", fonts="original")
print("placed", tree["id"])
