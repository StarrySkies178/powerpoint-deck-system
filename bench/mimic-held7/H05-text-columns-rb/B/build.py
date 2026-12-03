# Build B, step 2 (run in B/ after build.js): the deck's frame, and rb-215 extended from three to four phases and refilled.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
EMU = 914400
SW, SH = 9907524 / EMU, 6858000 / EMU

fr = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 215, "rb")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")

obj = o.extend(o.get(STORE, "rb-215"), 4, columns=True)   # 4 chevrons, each bullet box moves with its column
heads = ["Diagnose", "Source", "Negotiate", "Embed"]
bullets = [
    ["Spend cube for 2025: EUR 410 m", "Top 12 categories cover 78%", "Baseline agreed with Finance"],
    ["Tender 7 categories", "Shortlist of 3 to 5 bidders each", "Two low-cost-country options"],
    ["Two negotiation rounds", "Savings target: 10%", "Contracts for 24 months"],
    ["Savings tracked monthly", "90% compliance", "Category owners named"],
]
obj = o.set_texts(obj, bullets, fixed={i: h for i, h in enumerate(heads)})
X, Y, W, H = [v / EMU for v in obj["bbox"]]
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", fr.get("id"), obj["id"])
