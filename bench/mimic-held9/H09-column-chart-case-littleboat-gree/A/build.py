# H09 build A: the deck frame and the slide's stored object, original colours and fonts, at their own place and size
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2017-LittleBoat-GREE-digital.pptx")
EMU = 914400
cand = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = O.frame_object(DECK, 5, "case-littleboat-gree")
SW, SH = fr["bbox"][2] / EMU, fr["bbox"][3] / EMU
O.place(cand, 1, fr, (0, 0, SW, SH), STORE, layer="back", colours="original", fonts="original")
obj = O.get(STORE, "case-littleboat-gree-005")
x, y, w, h = [v / EMU for v in obj["bbox"]]
O.place(cand, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed frame + case-littleboat-gree-005")
