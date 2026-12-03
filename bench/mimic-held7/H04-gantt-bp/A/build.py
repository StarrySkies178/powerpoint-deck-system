# H04-gantt-bp, build A: the deck's frame and the slide's stored object bp-126, at its source position, original look
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = "candidate.pptx"
CONV = os.environ.get("CONV", "/tmp/conv") + "/BearingPoint-diagrams.pptx"
E = 914400
fr = o.frame_object(CONV, 126, "bp")
o.place(DECK, 1, fr, (0, 0, 9902825 / E, 6858000 / E), STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "bp-126")
X, Y, W, H = obj["bbox"]
o.place(DECK, 1, obj, (X / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original")
print("placed frame + bp-126")
