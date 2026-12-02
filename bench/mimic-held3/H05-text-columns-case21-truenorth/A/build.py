# Build A: place the deck's frame and the slide's stored object, original colours and fonts, at their own size and place.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
SW, SH = 13.333, 7.5

frame = O.frame_object(DECK, 33, "case21-truenorth")
O.place(OUT, 1, frame, (0, 0, SW, SH), STORE, layer="back")

obj = O.get(STORE, "case21-truenorth-033")
x, y, w, h = [v / EMU for v in obj["bbox"]]
O.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed", obj["id"], (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
