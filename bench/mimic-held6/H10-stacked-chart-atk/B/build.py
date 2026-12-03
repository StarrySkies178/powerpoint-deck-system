# H10 build B (run after build.js, cwd B/): the deck's frame with new notes and source (set_texts fixed=), then
# atk-074 without its chart picture, its five column heads extended to six (objstore.extend) and refilled.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

frame = o.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 74, "atk")
frame = o.set_texts(frame, [], fixed={0: ["Revenue in each region = 100%; customer groups by invoicing entity, figures rounded",
                                          "Source: Company sales ledger FY2025; team analysis"]})
o.place(OUT, 1, frame, (0, 0, 10.0, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.drop(o.get(STORE, "atk-074"), [6])        # part 6: the chart picture (redrawn natively in build.js)
obj = o.extend(obj, 6, indices=[1, 2, 3, 4, 5])   # the five "100%" heads -> six, re-spaced over the same span
obj = o.set_texts(obj, [], fixed={0: "Revenue mix – Columns", 1: "Share of revenue by customer group",
                                  2: "€84m", 3: "€61m", 4: "€72m", 5: "€55m", 6: "€47m", 7: "€93m"})
o.place(OUT, 1, obj, [v / EMU for v in obj["bbox"]], STORE, colours="original", fonts="original")
