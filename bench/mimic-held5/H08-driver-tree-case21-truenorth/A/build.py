# Build A: the deck's frame (logo, note, source) at the back, then the slide's stored object at its own place, original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = 914400
W, H = 13.333, 7.5
frame = o.frame_object(DECK, 21, "case21-truenorth")
o.place(OUT, 1, frame, (0, 0, W, H), STORE, layer="back", colours="original", fonts="original")
obj = o.get(STORE, "case21-truenorth-021")
x, y, w, h = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("ok")
