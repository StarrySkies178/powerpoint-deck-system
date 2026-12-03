# Build B: slide 21's stored objects refilled with new content, one forecast year fewer (2025E-2026E).
#  - price block: full object 021 reduced to part 021p1's shapes, its middle (2022E) year column dropped with respace=True
#  - volume block + chevron + corner: full object 021 without the price block, the growth list and its 3rd year column
#  - growth list: full object 021 reduced to the list, its 3rd row dropped with respace=True
#  - frame (note, source, logo): frame_object, note refilled; the note's picture fragment "1+1%)" dropped
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400; W, H = 13.333, 7.5
def at(obj): return tuple(v / E for v in obj["bbox"])
def put(obj, layer="auto"):
    o.place(OUT, 1, obj, at(obj), STORE, colours="original", fonts="original", layer=layer)
def check(obj, want):
    got = [t for _, t in o.fixed_texts(obj)]
    assert got == want, (obj["id"], got)

# frame: drop the picture fragment of the note's first factor, refill the note and the source
frame = o.frame_object(DECK, 21, "case21-truenorth")
frame = o.drop(frame, [1])
check(frame, ["Note: (\nSource: Desk Research, TrueNorth Analysis",
              "×(1+1%)×(1+1%)≈1+(1%+1%+1%), according to Bernoulli inequality.", "TrueNorth"])
frame = o.set_texts(frame, [], fixed={
    0: [["Note: ", "(1+2%)"], "Source: Industry interviews, TrueNorth Analysis"],
    1: [["×(1+1%)×(1+0.5%)≈1+(2%+1%+0.5%), ", "according ", "to ", "Bernoulli inequality."]]})
put(frame, layer="back")   # drop re-measures the box: placed at its own box (scale 1)

full = o.get(STORE, "case21-truenorth-021")
p1 = o.get(STORE, "case21-truenorth-021p1")

# 1. price block: the full object reduced to the price block (part 021p1 is stored bold and without its source fonts,
#    so the full object's own shapes are used), then its 2022E column dropped (its header is traced artwork, not text), closed up
p1k = {(e["bbox"][0], e["bbox"][1], e["kind"]) for e in o.elements(p1)}
p1idx = [e["i"] for e in o.elements(full) if (e["bbox"][0], e["bbox"][1], e["kind"]) in p1k]
price = o.drop(full, [i for i in range(len(o.elements(full))) if i not in p1idx])
mid = [e["i"] for e in o.elements(price) if 2860000 <= e["bbox"][0] <= 3240000]   # header, glyph bits, numbers, rules of 2022E
price = o.drop(price, mid, respace=True)
check(price, ["Rising Fruit Price", "2021E", "2023E", "1%", "1%", "Upgraded", "1%", "1%", "Rising costs", "1%", "2%", "3%", "4%"])
price = o.set_texts(price, [], fixed={0: "Higher Fruit Price", 1: "2025E", 2: "2026E",
    3: "2%", 4: "2.5%", 5: "Premium", 6: "1%", 7: "1.5%", 8: "Input costs", 9: "0.5%", 10: "1%", 11: "3.5%", 12: "5%"})
put(price)

# 2. volume block, chevron, "=" signs, corner: full object without the price block, the list and the 2023E column
LIST = [54, 61, 62, 67, 68, 72, 73, 83, 84]
COL3 = [8, 51, 57, 66, 77, 87, 20]
rest = o.drop(full, p1idx + LIST + COL3)
check(rest, ["2 Increasing Consumption Volume", "Market growth", "2021E", "2022E", "3%", "3%", "1.5%", "1.5%",
             "Increasing", "1%", "1%", "preference", "5.5%", "5.5%"])
rest = o.set_texts(rest, [], fixed={0: [["2 ", "Growing ", "Purchase Volume"]], 1: [["Total ", "growth"]],
    2: "2025E", 3: "2026E", 4: "2.5%", 5: "3%", 6: "2%", 7: "2.5%", 8: "Healthier", 9: "1.5%", 10: "1.5%",
    11: "eating", 12: "6%", 13: "7%"})
put(rest)

# 3. growth list: one row fewer, closed up
keep = [i for i in range(len(o.elements(full))) if i not in LIST]
lst = o.drop(full, keep)
check(lst, ["Growth rate", "2021E", "8.5%", "2022E", "9%", "2023E", "10.5%", "CAGR", "9.33%"])
lst = o.drop(lst, [5, 6], respace=True)
check(lst, ["Growth rate", "2021E", "8.5%", "2022E", "9%", "CAGR", "9.33%"])
lst = o.set_texts(lst, [], fixed={0: "Growth rate", 1: "2025E", 2: "9.5%", 3: "2026E", 4: "12%", 5: "CAGR", 6: "10.74%"})
put(lst)
print("ok")
