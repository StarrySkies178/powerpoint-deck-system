# H10 build B: same design as EY-graphics slide 94, new content and one row more (4 rows), from ey-094 only.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"; E = o.EMU

frame = o.frame_object(os.path.join(ROOT, "Templates/EY-graphics.pptx"), 94, "ey")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

ob = o.get(STORE, "ey-094")
X, Y, W, H = ob["bbox"]
# extend(ob, 4) shrinks the label tags and the text boxes by different amounts (boxes 0.17 in taller and offset)
# and gives row 1 no text box (ey-094 has none there), so the rows are built from ey-094's one complete row:
# row 2 = parts 1 (text box) and 2 (label tag); the others are dropped, and four copies are stacked with combine().
row = o.drop(ob, [0, 3, 4])
gap = 3122613 - (1665288 + 1260475)                       # the original's gap between rows
rows = o.combine([row] * 4, layout="column", gap=gap)
texts = [
    "Sourcing", ["Screen 120 GP pitches a year", "Shortlist by strategy fit"],
    "Diligence", ["Team, track record and terms", "Reference calls with LPs"],
    "Approval", ["Memo to investment committee", "Side letter and fee review"],
    "Monitoring", ["Quarterly NAV and cash flows", "Annual meeting with each GP"],
]
# the four rows fill the original's span (scale 1 across, 0.74 down); text stays at the copy's size
o.place(OUT, 1, rows, (X / E, Y / E, W / E, H / E), STORE, keep_aspect=False, scale_text=False,
        texts=texts, colours="original", fonts="original")
