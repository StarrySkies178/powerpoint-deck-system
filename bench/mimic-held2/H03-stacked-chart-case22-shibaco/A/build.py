# Build A: the deck's own frame (back), then the slide's stored object at its own place and size,
# with the source slide's colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2022-Shibaco-GenkiForest-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
W, H = 13.333, 7.5
frame = O.frame_object(DECK, 14, "case22-shibaco")
O.place(OUT, 1, frame, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")
obj = O.get(STORE, "case22-shibaco-014")
box = [v / EMU for v in obj["bbox"]]
O.place(OUT, 1, obj, box, STORE, colours="original", fonts="original", layer="top")
print("placed", obj["id"], [round(v, 3) for v in box])
