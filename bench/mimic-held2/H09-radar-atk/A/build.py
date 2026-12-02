# H09 build A, step 2 (run in A/): the deck's own frame, and the running head and headers of atk-051 (its two chart
# pictures are left out: no picture of a chart may be embedded; the charts are native, from build.js).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(HERE, "candidate.pptx"); EMU = 914400
fr = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 51, "atk")
O.place(DECK, 1, fr, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original")
obj = O.get(STORE, "atk-051")
for i in range(4):                                   # 0 running head, 1 "Designed in Excel…", 2-3 chart headers
    e = O.element(obj, i); x, y, w, h = e["bbox"]
    O.place(DECK, 1, e, (x / EMU, y / EMU, w / EMU, h / EMU), STORE, colours="original", fonts="original")
print("placed frame + atk-051 elements 0-3")
