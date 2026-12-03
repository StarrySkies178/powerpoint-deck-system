# Build B (run after build.js, with B/ as working directory): same objects as A with new content, and one item fewer:
# 2 persona cards instead of 3 (the third card's elements are not placed; the two left are re-spaced down the panel).
# The mekko is the vectorised case22-beaninnovator-007v3 refilled with new shares (set_texts).
# Left out (tool gap, see report.md): 007's 15 straight connectors (elements 56-70), which place() cannot place alone.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = o.EMU
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
REF = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
d = o.load_deck(S, "case22-beaninnovator")
SLIDE = d["case22-beaninnovator-007"]
MEKKO_PIC, CONNECTORS = 18, ()   # v2.140 (G1): place() now takes straight lines; was range(56, 71)
CARD3 = {1, 15, 46, 47, 48, 49, 50, 51}                 # Carol's card: icon, "&", name, age, text, "taste", channels, income
SHIFT = {**{i: 0.20 for i in (5, 9, 10, 30, 31, 32, 38)},           # card 1: icon (3 parts), name, text, "brand", income
         **{i: 0.80 for i in (4, 6, 14, 39, 40, 41, 43, 44)}}      # card 2: icon (2 parts), "&", name, text, "taste", city, "stores"
TEXTS = {   # element -> one item for set_texts (a list = one entry per paragraph; a list inside = runs)
    25: "2 core consumer profiles are described as below",
    26: "Our survey finds 7 shopper segments in the market",
    29: "The darker red, the higher the priority for Genki Forest",
    30: "Dana, 29",
    31: [["KPC: ", "flavour"], "Monthly Freq: 6-8", ["Consumption scenario: ", "At the office/gyms"],
         ["Channels: ", "Online stores/CVS"], "stores/Supermarkets/Coffee shops"],
    32: "design",
    33: "Purchase driver",
    34: "Energy", 35: "Design", 36: "Price", 37: "Flavour",
    38: "15k CNY, Suzhou",
    39: "Bob, 20",
    40: [["KPC: ", "energy"], "Monthly Freq: 8-10", ["Consumption scenario: ", "After class/Sports"],
         ["Channels: ", "Campus vending/CVS stores/Online"]],
    41: "price",
    42: "Erin",
    43: [["Student, ", "Nanjing"]],
    44: "shops",
    52: ["Danas and Bobs are our core buyers, and Genki Forest should keep deepening their loyalty",
         "Genki Forest should next trial value packs with Erins, who have medium"],
    53: "low brand loyalty, with KPC energy boost",
    54: "price",
    55: "Dana",
}
SHARES = ["8.5%", "3.1%", "41.7%", "12.6%", "8.4%", "13.2%", "12.5%"]   # mekko cells, reading order (sum 100.0)

frame = o.set_texts(o.frame_object(REF, 7, "case22-beaninnovator"),
                    [["Note: See Appendix B for details", "Source: Shopper survey 2026,"], None])
inch = lambda b: tuple(v / E for v in b)
o.place(OUT, 1, frame, inch(frame["bbox"]), S, layer="back")   # set_texts re-measures the frame's box: place it at that box (scale 1)
V3 = d["case22-beaninnovator-007v3"]; PIC = o.element(SLIDE, MEKKO_PIC)["bbox"]
k = min(PIC[2] / V3["bbox"][2], PIC[3] / V3["bbox"][3])      # v3 drawn at the picture's place and scale, as in build A
def mekko_box(obj):   # the refilled v3's own box at that same scale (a refilled label can widen the object's box)
    X, Y = PIC[0] + (PIC[2] - V3["bbox"][2] * k) / 2, PIC[1] + (PIC[3] - V3["bbox"][3] * k) / 2
    b = obj["bbox"]; return inch((X + (b[0] - V3["bbox"][0]) * k, Y + (b[1] - V3["bbox"][1]) * k, b[2] * k, b[3] * k))
for i in range(len(o.elements(SLIDE))):
    if i in CONNECTORS or i in CARD3: continue
    if i == MEKKO_PIC:
        obj = o.set_texts(V3, SHARES); box = mekko_box(obj)
    else:
        obj = o.element(SLIDE, i)
        if i in TEXTS: obj = o.set_texts(obj, [TEXTS[i]])
        box = inch(obj["bbox"])                              # after set_texts: a longer label widens its box, at the same size
        if i in SHIFT: box = (box[0], box[1] + SHIFT[i], box[2], box[3])
    r = o.place(OUT, 1, obj, box, S, colours="original", fonts="original", layer="top")
    if r["warnings"]: print(i, r["warnings"])
print("placed", OUT)
