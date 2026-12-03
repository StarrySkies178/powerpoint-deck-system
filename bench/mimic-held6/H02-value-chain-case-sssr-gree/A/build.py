# H02 build A: the deck's own frame (back), then the slide's stored object at its own place, original colours and fonts
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2017-SSSR-GREE-online.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU
fr = o.frame_object(DECK, 10, "case-sssr-gree")
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "case-sssr-gree-010")
x, y, w, h = obj["bbox"]
o.place(OUT, 1, obj, (x / E, y / E, w / E, h / E), STORE, colours="original", fonts="original")
print("placed", obj["id"])
