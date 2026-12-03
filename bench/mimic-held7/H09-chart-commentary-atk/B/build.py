# Build B, step 2 (run after build.js, B/ as working directory): same objects as A, new texts, one graphic fewer.
import sys, os
ROOT = os.path.abspath("../../../..")
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = "candidate.pptx"
CONV = os.path.join(os.environ.get("CONV", "/tmp/conv"), "AT-Kearney-charts.pptx")

frame = o.frame_object(CONV, 231, "atk")
frame = o.set_texts(frame, [], fixed={0: ["Shapes reused from the stored library set, three per row",
                                          "Source: Project team analysis"],
                                     2: "14"})
o.place(DECK, 1, frame, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original")

obj = o.get(STORE, "atk-231")
X, Y, W, H = [v / 914400 for v in obj["bbox"]]            # box of the full set, kept so the scale stays 1
obj = o.set_texts(obj, [None], fixed={0: "Concept visuals"})
obj = o.drop(obj, [3], respace=True)                      # row 1 loses its fourth graphic (tilted squares)
X1, Y1, W1, H1 = [v / 914400 for v in obj["bbox"]]
o.place(DECK, 1, obj, (X1, Y1, W1, H1), STORE, colours="original", fonts="original")
print("placed", obj["id"], (X1, Y1, W1, H1), "full set was", (X, Y, W, H))
