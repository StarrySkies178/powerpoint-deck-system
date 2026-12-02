# H09 build B, step 2 (run in B/): the deck's frame with a new note and source, and atk-051's running head and headers refilled.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(HERE, "candidate.pptx"); EMU = 914400
fr = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 51, "atk")
fr = O.set_texts(fr, [], fixed={0: ["Ratings on a 0 to 10 scale; 10 = best in class", "Source: Purchasing team supplier review, 2025 and 2026"]})
print("frame bbox after set_texts:", fr["bbox"])   # set_texts recomputes the bbox from the shapes (no longer 0,0,slide)
X, Y, W, H = fr["bbox"]                                # so the frame goes at its own box, scale 1 (see report: tool gaps)
O.place(DECK, 1, fr, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, layer="back", colours="original", fonts="original")
obj = O.get(STORE, "atk-051")
new = ["Supplier assessment – Radar (spider web)", "Rated by the purchasing team, without fill area",
       "2025 ratings; axis with tick marks", "2026 ratings with markers and gridlines"]
for i in range(4):
    e = O.set_texts(O.element(obj, i), [new[i]]); x, y, w, h = e["bbox"]
    O.place(DECK, 1, e, (x / EMU, y / EMU, w / EMU, h / EMU), STORE, colours="original", fonts="original")
print("placed frame + atk-051 elements 0-3 (refilled)")
