# Build B, step 2 (run after build.js, with B/ as working directory): the same stored object with one row fewer
# (the "Brand option" row and its logo pictures taken out: drop + table_size) and new text throughout (set_texts),
# on the deck's own frame. (Route tried first, one persona column fewer, is blocked: see report, Tool gaps.)
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2016-Jaguar-Amorepacific-China.pptx")
OUT = "candidate.pptx"
EMU = 914400

frame = o.frame_object(DECK, 6, "case-jaguar-amorepacific")
frame = o.set_texts(frame, [], fixed={
    0: "Notes: Income in “Description” refers to monthly household income per head in RMB.",
    2: "Source: Lumea Consumer Survey 2025, Team Analysis",
})
o.place(OUT, 1, frame, (0, 0, 10.0, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "case-jaguar-amorepacific-006")
obj = o.drop(obj, [19, 20, 21, 22])          # the brand logos and the "?" of the last row
obj = o.table_size(obj, rows=6)              # 7 rows -> 6: the "Brand option" row goes
obj = o.set_texts(obj, [], fixed={
    1: "Basic color", 2: "Mid-end whitening", 3: "Luxury herbal care", 4: "Premium firming",
    6: ["Campus", "Starter"], 7: ["Urban", "Achiever"], 8: ["Silver", "Elegance"], 9: ["Modern", "Gentleman"],
    11: "Age 18 ~ 24", 12: "Age 26 ~ 38", 13: "Age > 45", 14: "Age > 35",
    15: "< 6k", 16: "10k ~ 25k", 17: "> 30k", 18: "> 25k",
    20: ["Fresh", "Playful"], 21: ["Polished", "Efficient"], 22: ["Graceful", "Restoring"], 23: ["Refined", "Confident"],
    25: ["Influencer reviews", "Trial-size bundles"],
    26: ["Daily routine", "Visible results"],
    27: ["Friends’ advice", "Pure herbs"],
    28: [["\t", "Gift value"], "Lasting effect"],
})
X, Y, W, H = obj["bbox"]
o.place(OUT, 1, obj, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original")
print("placed", frame.get("id"), obj["id"], "bbox", [round(v / EMU, 2) for v in (X, Y, W, H)])
