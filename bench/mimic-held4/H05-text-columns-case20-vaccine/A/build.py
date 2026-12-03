# Build A: the slide's frame and its stored object, placed with original colours and fonts at their own size.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2020-Vaccine-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5
fr = o.frame_object(DECK, 8, "case20-vaccine")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")
ob = o.get(STORE, "case20-vaccine-008")
X, Y, W, H = [v / 914400 for v in ob["bbox"]]
o.place(OUT, 1, ob, (X, Y, W, H), STORE, colours="original", fonts="original", layer="back")
print("placed", ob["id"])
