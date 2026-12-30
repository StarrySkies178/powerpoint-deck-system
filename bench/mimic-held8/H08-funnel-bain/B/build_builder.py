# H08 build B: the stored object bain-077 with its first filter dropped (disc, cylinder, label, text slot),
# relabelled and refilled, placed at its own size centred in the span the 4-filter object had. Deck frame as in A.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
from pptx import Presentation
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = O.EMU
p = Presentation(OUT); SW, SH = p.slide_width / E, p.slide_height / E
O.place(OUT, 1, O.frame_object(DECK, 77, "bain"), (0, 0, SW, SH), STORE, keep_aspect=False, layer="back",
        colours="original", fonts="original")
ob = O.get(STORE, "bain-077")
X0, Y0, W0, H0 = [v / E for v in ob["bbox"]]            # the 4-filter object's span on the slide
# parts (elements(ob)): 7 = filter 1's disc, 8 = the cylinder entering it (with the end cap), 9 = its label, 13 = its text
ob = O.drop(ob, [7, 8, 9, 13], respace=True)
ob = O.set_texts(ob, [["Fits the mandate", "140 pass", "Stage"],
                      ["Beats peer returns", "38 pass", "DPI"],
                      ["Fair fees and terms", "12 pass", "LPA"]],
                 fixed={"Filter 2": "Strategy", "Filter 3": "Returns", "Filter 4": "Terms"})
X, Y, W, H = [v / E for v in ob["bbox"]]
O.place(OUT, 1, ob, (X0 + (W0 - W) / 2, Y, W, H), STORE, colours="original", fonts="original")
print("placed", ob["id"], round(X0 + (W0 - W) / 2, 2), round(Y, 2), round(W, 2), round(H, 2))
