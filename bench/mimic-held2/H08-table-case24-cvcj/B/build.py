# H08 build B: the same stored object (case24-cvcj-018), refilled with new content through set_texts
# (every text box, in reading order), placed in its original colours and fonts with the deck's frame behind it.
# The one-item count change could not be made: extend() raises NeedsGenerator for this object (see report.md).
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
SW, SH = 12191695 / E, 6857828 / E

# Every new text has the same number of characters as the one it replaces: the source boxes are PDF-import boxes,
# left-anchored and sized to their old text, so a longer or shorter number would lose the column's right edge
# (seen on the first render; see report.md).
texts = [
    "year 2",
    # province headers (the source's split / merged header boxes kept as boxes)
    "", "Hainan", "Jiangsu", "Shaanxi", "Henan", "Fujian Xinjiang", "Hunan", "Liaoning Jilin", "Ningxia",
    "Qinghai", "Xizang", "Gansu", "Others", "", "",
    ["New", "sites"],
    ["Disposable", "income"],
    "60178", "84834", "45426", "28953", "35146", "34036", "31121", "25011", "30957", "36089", "29540", "30471", "31604", "37500",
    ["Average", "price"],
    "2650.20 4210.35", "2890.15", "8812", "4473",
    "2200", "2200", "2200", "2200", "2200", "781", "2200", "2200", "2200", "2200", "2200", "2200",
    "New -year2",
    "12", "6", "5", "3", "2", "6", "2", "3", "6", "5", "3", "0", "0",
    ["New beds", "year2"],
    "2400", "1200", "1000", "600", "400", "1200", "400", "600", "1200", "1000", "600", "0", "0",
    "Occupancy", "-year2",
    "0.7", "0.8", "0.7", "0.6", "0.5", "0.7", "0.6", "0.6", "0.7", "0.8", "0.6", "0.7", "0.7", "0.7",
    ["Actual beds", "year2"],
    "840", "1680", "960", "700", "360", "200", "840", "240", "360", "800", "360", "0", "0", "0",
    [["Total ", "revenue ", "4452350 4041940"], "(month)"],
    "1040456", ".804", ".294", "1540000", "792000", "440000 1848000", "528000", ".81",
    "1848000 1760000", "792000", "0", "0", "0",
]
obj = o.get(STORE, "case24-cvcj-018")
assert len(texts) == 122, len(texts)
obj = o.set_texts(obj, texts)
fr = o.frame_object(DECK, 18, "case24-cvcj")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")
X, Y, W, H = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed refilled", obj["id"], "at", (round(X, 3), round(Y, 3), round(W, 3), round(H, 3)))
