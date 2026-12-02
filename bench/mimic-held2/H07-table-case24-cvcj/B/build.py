# Build B: the same stored object refilled with new labels and numbers through set_texts(fixed=...), original colours
# and fonts, and the deck's frame behind it. The count of columns stays 14: extend() cannot re-count this object
# (NeedsGenerator, see report.md, Tool gaps).
import sys, os, random
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
EMU = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5

LABELS = {
    "year 5": "year 7",
    "Inner": "Hui",            # small line above the split header, as "Inner" sat over "Mongolia"
    "Chongqi": "Liaoni", "ng": "ng",
    "Tianjin": "Jiangsu", "Beijing": "Fujian", "Hebei": "Hainan",
    "Shanxi Mongoli": "Gansu Ningxi", "a": "a",
    "Anhui Jiangxi Zhejiang": "Hunan   Hubei   Guangxi",
    "Shandon": "Henan", "Sichuan": "Shaanxi", "Guizhou Yunnan": "Jilin   Xinjiang", "Othere": "Others",
    "Per capita": "GDP per", "income": "capita",
    "Average\npricing": ["Monthly", "fee"],
    "New -year5": "New -year7",
    "New beds\nyear5": ["New beds", "year7"],
    "Occupancy\nRate -year5": ["Occupancy", "Rate -year7"],
    "Actual beds-\nyear5": ["Actual beds-", "year7"],
    "Total revenue": "Net revenue", "(month)": "(quarter)",
}
rng = random.Random(7)
def new_number(tok):
    """A different number in the same written form (digit count, decimal point, leading point)."""
    if not any(c.isdigit() for c in tok): return tok
    out_ = []
    for i, c in enumerate(tok):
        if c.isdigit():
            lead = i == 0 or not tok[i - 1].isdigit()
            out_.append(str(rng.randint(1 if lead and tok[0] != "." and tok != "0" else 0, 9)))
        else: out_.append(c)
    s = "".join(out_)
    return s if s != tok else new_number(tok)

ob = o.get(STORE, "case24-cvcj-020")
fixed = {}
for k, t in o.fixed_texts(ob):
    if t in LABELS: fixed[k] = LABELS[t]
    else: fixed[k] = " ".join(new_number(tok) for tok in t.split(" "))
ob = o.set_texts(ob, [], fixed=fixed)

fr = o.frame_object(DECK, 20, "case24-cvcj")
print(o.place(out, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back"))
x, y, w, h = [v / EMU for v in ob["bbox"]]
print(o.place(out, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
