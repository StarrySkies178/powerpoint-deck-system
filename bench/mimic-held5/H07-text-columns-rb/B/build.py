# Build B (H07): rb-008 without its variation 4 (drop), plus the part rb-008p3 (variation 4) extended from 3 to 4
# columns, both refilled; deck frame behind.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400; W, H = 9907588 / E, 6858000 / E
box = lambda ob: tuple(v / E for v in ob["bbox"])
fr = o.frame_object("/tmp/conv/Roland-Berger-modules.pptx", 8, "rb")
o.place(OUT, 1, fr, (0, 0, W, H), STORE, layer="back")
# variations 1-3: the whole slide object without variation 4 (its bars, slots, details, brackets and number)
main = o.drop(o.get(STORE, "rb-008"), [29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 44])
main = o.set_texts(main, ["Pricing", "Channels", "Products", "Europe", "Asia", "Americas", "Pilot", "Roll-out", "Scale-up"],
                   fixed={0: "A", 1: "B", 8: "C",
                          2: "List price +4%", 3: "2 online retailers", 4: "3 new SKUs",
                          5: "Sales +12%", 6: "Sales +18%", 7: "Sales +7%",
                          9: "5 stores", 10: "40 stores", 11: "120 stores"})
o.place(OUT, 1, main, box(main), STORE, colours="original", fonts="original")
# variation 4: one column more (3 -> 4)
v4 = o.extend(o.get(STORE, "rb-008p3"), 4)
v4 = o.set_texts(v4, ["Q1", "Q2", "Q3", "Q4"],
                 fixed={0: "D", 1: "€1.2m", 2: "€2.5m", 3: "€3.1m", 4: "€0.9m"})
o.place(OUT, 1, v4, box(v4), STORE, colours="original", fonts="original")
print("placed", fr["id"], main["id"], v4["id"])
