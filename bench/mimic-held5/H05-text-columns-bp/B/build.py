# H05 build B: the deck frame, and bp-114 with its bottom-right box dropped (5 boxes) and every slot refilled.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
out = os.path.join(HERE, "candidate.pptx")
fr = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 114, "bp")
print(o.place(out, 1, fr, (0, 0, 9902825 / EMU, 6858000 / EMU), STORE, layer="back", colours="original", fonts="original"))
ob = o.get(STORE, "bp-114")
ob = o.drop(ob, [20, 21, 22, 23])     # bottom-right box: header, header text, panel, bullet box (respace=True moved
                                       # the top-right box down to the middle of its column, so the grid keeps its place)
heads = ["1  Situation", "2  Complication", "3  Key question", "4  Options", "5  Recommendation"]
bullets = [
    ["Parcel volumes up 18% a year since 2023", "Home-delivery failure rate at 9%", "Lockers in 2 of 7 regions"],
    ["Re-delivery costs EUR 41m a year", "Two rivals add 3,000 lockers in 2027", "Retail partners ask for click-and-collect"],
    ["Which regions get lockers first?", "How fast can failed deliveries be halved?"],
    ["A: Own network, 2,400 lockers", "B: Partner sites, 1,600 lockers", "C: Hybrid, phased over 3 years"],
    ["Option C: payback in 2.8 years", "Pilot in North and East in Q2 2027", "Board decision on phase 2 in Q4 2027"],
]
texts = heads[:3] + bullets[:3] + heads[3:] + bullets[3:]     # reading order: row 1 headers, row 1 bullets, row 2 ...
print(o.slots(ob))
ob = o.set_texts(ob, texts)
x, y, w, h = [v / EMU for v in ob["bbox"]]
print(o.place(out, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
