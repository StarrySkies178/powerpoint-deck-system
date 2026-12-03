# Build A, step 2 (run after build.js, A/ as working directory): the deck's own frame and the slide's stored object.
import sys, os
ROOT = os.path.abspath("../../../..")
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = "candidate.pptx"
CONV = os.path.join(os.environ.get("CONV", "/tmp/conv"), "AT-Kearney-charts.pptx")

frame = o.frame_object(CONV, 231, "atk")
o.place(DECK, 1, frame, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original")

obj = o.get(STORE, "atk-231")           # ten graphics + the "Custom graphics" header, at their own place and size
X, Y, W, H = [v / 914400 for v in obj["bbox"]]
o.place(DECK, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", obj["id"], (X, Y, W, H))
