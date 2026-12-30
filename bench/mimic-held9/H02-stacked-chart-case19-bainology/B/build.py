# Build B, step 2 (run in B/ after build.js): the deck's frame and the slide's own stored object, refilled with
# invented content (Pandora in Southeast Asia). Count change: the Top-5 brand list becomes a Top-4 list (one row
# dropped, the rest closed up). The three column charts are left out: their bars are drawn as one freeform per
# series (all columns in one shape), so set_bar_values cannot give them new heights (see the report's Tool gaps).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2019-Bainology.pptx")
CAND = os.path.abspath("candidate.pptx")
EMU = 914400

def parts(obj):
    return O.elements(obj)

def find(obj, text=None, at=None, kind=None):
    """Index of the part with this text start (spaces ignored) and/or near this (x, y) in inches."""
    hits = []
    for d in parts(obj):
        if kind and d["kind"] != kind: continue
        if text is not None and "".join(d["text"].split()) [:len("".join(text.split()))] != "".join(text.split()): continue
        if at is not None:
            x, y = d["bbox"][0] / EMU, d["bbox"][1] / EMU
            if abs(x - at[0]) > 0.03 or abs(y - at[1]) > 0.03: continue
        hits.append(d["i"])
    if len(hits) != 1: raise LookupError(f"{text!r} {at}: {hits}")
    return hits[0]

# ---- frame: breadcrumb kept, footnotes and source refilled
fr = O.frame_object(DECK, 5, "case19-bainology")
fr = O.set_texts(fr, [], fixed={
    1: ["Pandora entered Southeast Asia through distributors in 2012 and took direct control of the business in 2016",
        "Store counts at year end; 2019 market shares are estimates"],
    2: "Source: Company Annual Reports, Euromonitor, Mall operator reports, Bainology Analysis"})
O.place(CAND, 1, fr, [0, 0, fr["bbox"][2] / EMU, fr["bbox"][3] / EMU], STORE, out_path=CAND, layer="back")

# ---- the slide's object, groups dissolved so each bar is a part
obj = O.explode(O.get(STORE, "case19-bainology-005"))

# share bars (horizontal, one rectangle each, common left edge): new lengths on the old scale
b18 = [find(obj, "2.8", (5.50, 2.59)), find(obj, "2.1", (5.50, 2.94)), find(obj, "1.4", (5.50, 3.29)),
       find(obj, "1.4", (5.50, 3.59)), find(obj, "0.7", (5.50, 3.99))]
b15 = [find(obj, "2.3", (5.50, 2.71)), find(obj, "2.3", (5.50, 3.06)), find(obj, "1.5", (5.50, 3.41)),
       find(obj, "0.8", (5.50, 4.11))]
old = [2.8, 2.1, 1.4, 1.4, 0.7, 2.3, 2.3, 1.5, 0.8]
new = [2.6, 1.8, 1.2, 1.1, 0.7, 2.4, 2.2, 1.3, 0.8]      # 2019 (Swarovski, Folli Follie, Ne'Glory, Pandora, [dropped]) | 2016
obj = O.set_bar_values(obj, b18 + b15, new, old_values=old)

# the three column charts: left out (bars, axes, value labels, legend, growth bubbles, line) -- Tool gaps
drop_txt = ["150", "100", "50", "0", "12.3", "13.2", "14.1", "15.1", "16.1", "17.4", "18.4", "19.8", "21.0", "97.5",
            "104.8", "122.2", "100.4", "110.9", "81.1", "139.1", "2019E", "93.4", "2015-2023E", "FashionJewelry\tFine",
            "2.52.0", "1.6", "2.0", "0.9", "+198%", "+75%", "+24%", "20151-2018",
            "5.9", "9.2", "9.8", "8.7", "500-50", "- 11.0%", "54.8%", "6.4%", "SSS\tSSSG", "5"]
drop = set()
for d in parts(obj):
    t = "".join(d["text"].split())
    if not t: continue
    for s in drop_txt:
        s_ = "".join(s.split())
        if t == s_ or (len(s_) > 3 and t.startswith(s_)):
            drop.add(d["i"])
# keep the Top-5 panel's and the store row's own numbers that share a text with a dropped label
keep_boxes = [(4.2, 1.9, 6.9, 4.8), (7.3, 6.8, 13.8, 7.5)]   # share panel, store row (inches: x0, y0, x1, y1)
def inside(d, b):
    x, y = d["bbox"][0] / EMU, d["bbox"][1] / EMU
    return b[0] <= x <= b[2] and b[1] <= y <= b[3]
P = parts(obj)
drop = {i for i in drop if not any(inside(P[i], b) for b in keep_boxes)}
# drawn parts of the charts (no text): by their place
for d in P:
    if d["text"]: continue
    x, y, w, h = [v / EMU for v in d["bbox"]]
    chart1 = 0.1 <= x <= 4.5 and 2.3 <= y <= 4.3 and x + w <= 4.6           # market size columns, axes, legend keys
    chart2 = 7.1 <= x and 2.3 < y <= 4.0                                     # revenue columns, axes, bubbles, links
    chart3 = 7.0 <= x and 5.3 < y <= 6.6                                     # SSS columns, SSSG line, axes, legend keys
    if chart1 or chart2 or chart3: drop.add(d["i"])
# the market-size chart's year labels (a table and a box) and the bracket from it to the share panel
drop.add(find(obj, "81.181.2", kind="graphicFrame"))
drop.add(find(obj, at=(4.37, 2.47)))
obj = O.drop(obj, sorted(drop))

# Top 5 -> Top 4: the last row (Italian logo, two bars, change chip) dropped. Without respace: drop(respace=True)
# moved parts that are not rows (see the report's Tool gaps), so the panel keeps one empty row above its
# concentration line.
row = [find(obj, at=(4.80, 3.98), kind="pic"), find(obj, "0.7", (5.50, 3.99)), find(obj, "0.8", (5.50, 4.11)),
       find(obj, "-0.1", (6.47, 3.98))] + [d["i"] for d in parts(obj) if not d["text"] and abs(d["bbox"][0] / EMU - 6.41) < 0.02 and abs(d["bbox"][1] / EMU - 3.99) < 0.02]
obj = O.drop(obj, row)

# ---- texts (fixed boxes in reading order, matched by their current text)
want = {
    "Fashion jewelry is a fragmented": "Fashion jewelry is a crowded market led by four international brands",
    "Pandora confronted": "Pandora's revenue growth in Southeast Asia has slowed each year since 2017",
    "Top 5": ["Top 4\tMarket Share %", "Brands"],
    "2018 2015": "2019\t2016",
    "Concentra": "Concentra- tion in 2019",
    "CR5": "CR4=6.7%",
    "CAGR": ["CAGR", "16-24E"],
    "Fashion Jewelry 7.0": [["Fashion Jewelry ", "8.2"]],
    "Fine Jewelry 5.8": [["Fine Jewelry ", "4.9"]],
    "0.3": ["", "", "", "", "Pandora keeps adding stores in Southeast Asia"],
    "2015-2018 Pandora SSS": "2016-2019 Pandora stores in Southeast Asia #",
    "Repatriation": ["Social commerce", "Live-stream sales drive first purchases"],
    "Personalization": ["Self-gifting", "Young women buy for themselves, not as gifts"],
    "Omni-channel": ["Mall recovery", "Footfall returns to prime malls after 2020"],
    "Affordability": ["Value seeking", "Shoppers trade down to mid-priced brands"],
    "Key Market Trends": "Key Market Trends in Southeast Asia",
}
seq = {   # repeated short texts, in reading order
    "2.8": ["2.6"], "2.3": ["2.4", "2.2"], "2.1": ["1.8"], "1.4": ["1.2", "1.1"], "1.5": ["1.3"],
    "+0.5": ["+0.2"], "-0.2": ["-0.4"], "+1.4": ["+1.1"], "-0.1": ["-0.1"],
    "2015": ["2016"], "2016": ["2017"], "2017": ["2018"], "2018": ["2019"],
    "53": ["41"], "97": ["68"], "155": ["102"], "210": ["131"], "+296%": ["+220%"],
}
def refill(obj):
    fixed = {}
    used = {k: 0 for k in seq}
    for k, t in O.fixed_texts(obj):
        flat = " ".join(t.split())
        hit = next((v for p, v in want.items() if flat.startswith(p)), None)
        if hit is not None: fixed[k] = hit; continue
        if flat in seq and used[flat] < len(seq[flat]):
            fixed[k] = seq[flat][used[flat]]; used[flat] += 1
    return O.set_texts(obj, [], fixed=fixed)
obj = refill(obj)
O.place(CAND, 1, obj, [v / EMU for v in obj["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
