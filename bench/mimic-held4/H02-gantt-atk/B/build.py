"""H02-gantt-atk, build B: the same design, new content, one row more (a second milestone row, "Board approval").
Parts of the stored object atk-012 are placed one by one (objstore.element) so the table can grow (table_size) and
each Gantt bar and milestone triangle can be placed at its new dates. Run after build.js with B/ as working directory."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CAND = os.path.join(HERE, "candidate.pptx"); EMU = 914400
KW = dict(colours="original", fonts="original")

# 1. the deck's frame, with this slide's note and source
frame = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 12, "atk")
frame = O.set_texts(frame, [], fixed={0: ["Dates are planned; roll-out needs board approval in March", "Source: Project team"]})
O.place(CAND, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")

obj = O.get(STORE, "atk-012")
# 2. section tag and sub-heading, at their own place and size
tag = O.set_texts(O.element(obj, 11), ["Launch planning"])
O.place(CAND, 1, tag, [v / EMU for v in tag["bbox"]], STORE, **KW)
sub = O.set_texts(O.element(obj, 7), ["Launch plan by workstream (January to June 2027)"])
O.place(CAND, 1, sub, [v / EMU for v in sub["bbox"]], STORE, **KW)

# 3. the table: one milestone row more (8 -> 9 rows), refilled cell by cell
ITEMS = [("Market study", "Size the top 3 regions"), ("Pricing", "List and channel prices"),
         ("Pilot", "Two stores in Shanghai"), ("Supply chain", "Second supplier"),
         ("Marketing", "Launch campaign"), ("Roll-out", "National launch")]
MILESTONES = ["Steering committee", "Board approval"]
HEAD = ["Workstream", "Jan", "Feb", "Mar", "Apr", "May", "Jun"]
tbl = O.table_size(O.element(obj, 0), rows=1 + len(ITEMS) + len(MILESTONES))
cells = list(HEAD)
for a, b in ITEMS: cells += [[a, b]] + [None] * 6
for m in MILESTONES: cells += [[{"lvl": 0, "runs": m}]] + [None] * 6   # level 1: no inherited indent (as build A)
tbl = O.set_texts(tbl, cells)
rows_m = [1 + len(ITEMS) + i for i in range(len(MILESTONES))]
tbl = O.set_cell_style(tbl, [(r, 0) for r in rows_m], like=(1, 0))      # the level-1 template was the header's (white)
X, Y, W, H = tbl["bbox"]
BOTTOM = 6.88 * EMU                                                     # stay clear of the note and source
ky = min(1.0, (BOTTOM - Y) / H)
r = O.place(CAND, 1, tbl, (X / EMU, Y / EMU, W / EMU, H * ky / EMU), STORE, keep_aspect=False, **KW)
print("table", [round(v, 3) for v in r["box"]], "ky", round(ky, 4), r["warnings"])

# geometry of the placed table (EMU): column edges and row tops, from the stored grid scaled like the table
cols = [2093760, 1090800, 1090440, 1090800, 1091880, 1090800, 1090440]
cx = [X]
for w in cols: cx.append(cx[-1] + w)
rh = [336600] + [554400] * len(ITEMS) + [424800] * len(MILESTONES)
ry = [Y]
for h in rh: ry.append(ry[-1] + h * ky)
month = lambda m: cx[m]                                                 # left edge of month m (1..6)

# 4. Gantt bars: the stored bar (a thick line), placed at each workstream's dates
BARS = [(1, 1, 2), (2, 2, 2), (3, 3, 4), (4, 3, 5), (5, 5, 5), (6, 6, 6)]   # (row, first month, last month)
bar = O.element(obj, 1)
BAR_DY = (2762280 - (2060640 + 336600)) / 554400                         # bar height in its row, as stored
for row, m0, m1 in BARS:
    y = ry[row] + BAR_DY * rh[row] * ky
    O.place(CAND, 1, bar, (month(m0) / EMU, y / EMU, (month(m1 + 1) - month(m0)) / EMU, 0), STORE, **KW)

# 5. milestone triangles, at their own size, centred in their month
tri = O.element(obj, 8); TW, TH = tri["bbox"][2], tri["bbox"][3]
MARKS = [(7, 2), (7, 4), (7, 6), (8, 3)]                                  # (row, month)
for row, m in MARKS:
    xc = (month(m) + month(m + 1)) / 2; yc = ry[row] + rh[row] * ky / 2
    O.place(CAND, 1, tri, ((xc - TW / 2) / EMU, (yc - TH / 2) / EMU, TW / EMU, TH / EMU), STORE, **KW)
print("bars", len(BARS), "milestones", len(MARKS))
