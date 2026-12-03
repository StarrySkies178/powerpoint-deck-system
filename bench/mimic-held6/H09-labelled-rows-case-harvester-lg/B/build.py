"""H09 build B (run after build.js, B/ as working directory): slide 18's frame and objects refilled with new content.
One item more: the offline text box carries three dash points instead of two (set_texts repeats the last paragraph's
format). The lettered online points stay at three: extend() and drop(respace=True) do not change that list cleanly
(see report)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2016-Harvester-LG-HH-expansion.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); EMU = 914400
inch = lambda b: tuple(v / EMU for v in b)

# 1. the deck's frame, page number changed
fr = o.frame_object(DECK, 18, "case-harvester-lg")
fr = o.set_texts(fr, [], fixed={"18": "21"})
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back")

# 2. "Harvester / Strategy Consultants" (a part of slide 13's object)
s13 = o.get(STORE, "case-harvester-lg-013")
brand = next(e["i"] for e in o.elements(s13) if e["text"].startswith("Harvester"))
b = o.element(s13, brand)
o.place(OUT, 1, b, inch(b["bbox"]), STORE, colours="original", fonts="original", layer="top")

# 3. slide 18's content refilled (keys index fixed_texts(obj)); its title box gives way to the build's title
obj = o.drop(o.get(STORE, "case-harvester-lg-018"), [18])
new = {
    0: [["\tDrugstores are the ", "main channel ", "for make-up"],
        ["-Build a ", "trusted brand"],
        ["-Offer ", "shade matching"],
        ["-Reward ", "repeat buyers"]],
    1: [["\tVisibility ", "through end-cap displays and trained staff in the top stores of each city and district"],
        ["-", "Raise basket size per"]],
    2: "Stores",
    3: "visit",
    4: "Drugstore chain",
    5: [["Make-up Corner ", "-", "Try-before-you-buy"]],
    6: "Action Plan",
    7: [["Add drugstore counters ", "in tier-2 and tier-3 cities"],
        ["Install make-up corners ", "in the top 200 drugstores to let shoppers try shades"]],
    8: "Action Plan",
    9: [["Use social commerce as a ", "traffic driver for drugstores ",
         "by sending live-stream viewers to nearby stores with coupons redeemable only at the counter"]],
    10: "Digital",
    11: "b",
    12: [["Store-only coupons ", "double ", "the visit rate of ", "live-stream viewers"]],
    13: "a",
    14: [["Live-stream sessions can ", "show shades on real skin ", "to viewers who cannot visit a store"]],
    15: "c",
    16: [["KOL reviews can ", "lift trial of new shades"]],
}
obj = o.set_texts(obj, [], fixed=new)
r = o.place(OUT, 1, obj, inch(obj["bbox"]), STORE, colours="original", fonts="original", layer="top")
print("placed", r)
