# H01 build A, step 2: the deck frame at the back, then the slide's stored object (temple + chart) at its own place,
# in its original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"
DECK = os.path.join(ROOT, "Templates/Case-2022-Fusion-GenkiForest-rebuilt.pptx")
EMU = 914400
fr = o.frame_object(DECK, 7, "case22-fusion")
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), S, layer="back")
ob = o.get(S, "case22-fusion-007")
x, y, w, h = [v / EMU for v in ob["bbox"]]
o.place(OUT, 1, ob, (x, y, w, h), S, colours="original", fonts="original")
print("placed", ob["id"], fr["id"])
