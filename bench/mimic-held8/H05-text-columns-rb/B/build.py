# H05 build B: frame of rb 242, then rb-242 extended from 5 to 6 columns (columns=True: each header bar moves with
# its text box), refilled with new headers and bullets, original colours and fonts, at the source object's box.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
EMU = 914400
W, H = 10.835, 7.5

frame = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 242, "rb")
o.place(OUT, 1, frame, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "rb-242")
x, y, w, h = [v / EMU for v in obj["bbox"]]
obj = o.extend(obj, 6, columns=True)
heads = ["Procurement", "Production", "Sales", "IT", "People", "Finance"]
bullets = [
    ["Pool spend across 4 plants", "Renegotiate top 50 suppliers", "Target: -8% material cost"],
    ["Close line 3 in Q2", "Shift work to 2 shifts", "Target: OEE from 61% to 72%"],
    ["Cut SKUs by 30%", "Price review in 3 regions", "Target: +2 pts margin"],
    ["One ERP by 2026", "Retire 14 legacy tools", "Target: -15% IT run cost"],
    ["Flatter structure, 5 levels", "Shared service centre", "Target: -120 FTE"],
    ["Weekly cash review", "Inventory down EUR 40 m", "Target: DSO from 68 to 55 days"],
]
obj = o.set_texts(obj, heads + bullets)
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
