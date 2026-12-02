# Build B: same frame and stored object del-203 (original colours and fonts), refilled with other content.
# One item fewer: the top-left month is February 2027, which starts on a Monday and has only four working weeks,
# so its table loses its last week row (objstore.table_size). Other changes: title (build.js), month labels (slots),
# legend labels (set_texts fixed=). The day numbers follow from the start weekday of each table and stay as they are;
# the highlighted meeting days could not be moved (no store tool sets one table cell's fill: see report.md, Tool gaps).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 203, "del")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back")
ob = o.get(STORE, "del-203")
box = tuple(v / EMU for v in ob["bbox"])            # the object's own place on the slide, taken before the table shrinks
ob = o.table_size(ob, rows=5, which=0)              # header + 4 week rows: February 2027 (Mon 1 to Fri 26)
ob = o.set_texts(ob, ["February 2027", "December 2026"], fixed={
    "Working group meeting": "Audit committee",
    "Steering committee meeting": "Risk committee",
    "Board meeting": "Board offsite"})
r = o.place(OUT, 1, ob, (box[0], box[1], ob["bbox"][2] / EMU, ob["bbox"][3] / EMU), STORE, colours="original", fonts="original")
print("calendars:", r)
