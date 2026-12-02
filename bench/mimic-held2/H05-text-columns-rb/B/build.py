"""H05 build B, step 2 (run after build.js, with B/ as working directory).
Same design as slide 241 from the same stored object rb-241, with new content.
The planned fifth column is left out: extend(rb-241, 5) (and extend(rb-241, 3)) returns a broken object
(the four bullet text boxes stay where they were and no fifth one is made; header bars and text boxes get
different widths; the gaps between the boxes close). No work-around in this run, so B keeps the 4 columns
and only refills the 8 slots with set_texts (via place(texts=...))."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as o

STORE = os.path.join(HELD, "Objects/store")
DECK = "/tmp/conv/Roland-Berger-modules.pptx"
OUT = "candidate.pptx"
EMU = 914400

frame = o.frame_object(DECK, 241, "rb")
SW, SH = 9907588 / EMU, 6858000 / EMU
# Same tool gap as build A (report.md): the frame's footer text and page number come with no position or format,
# so only the logo (element 0) is placed; rule, separator, footer text and page number are left out.
# v2.115 (fix F2): frame_object positions the footer and page number from the master, so the whole frame goes in
o.place(OUT, 1, frame, (0, 0, SW, SH), STORE, layer="back", colours="original", fonts="original")

obj = o.get(STORE, "rb-241")   # o.extend(obj, 5): tool gap, see report.md
heads = ["Procurement", "Production", "Logistics", "Pricing"]
bodies = [
    ["Pool 60% of steel spend", "Renegotiate 12 key contracts", "Saving: EUR 4.1 m"],
    ["Raise OEE from 71% to 80%", "Cut scrap rate to 1.8%", "Saving: EUR 3.6 m"],
    ["Close 2 of 7 warehouses", "Shift 30% of volume to rail", "Saving: EUR 2.2 m"],
    ["Value-based prices for 40 SKUs", "Cap discounts at 8%", "Gain: EUR 5.0 m"],
]
X, Y, W, H = [v / EMU for v in obj["bbox"]]
o.place(OUT, 1, obj, (X, Y, W, H), STORE, texts=heads + bodies, colours="original", fonts="original")
print("placed logo + rb-241 (refilled) at", (round(X, 3), round(Y, 3), round(W, 3), round(H, 3)))
