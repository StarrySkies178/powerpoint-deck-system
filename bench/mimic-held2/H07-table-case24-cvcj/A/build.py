# Build A: place the slide's frame (behind) and its stored object at its own position, original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
EMU = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5
fr = o.frame_object(DECK, 20, "case24-cvcj")
print(o.place(out, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back"))
ob = o.get(STORE, "case24-cvcj-020")
x, y, w, h = [v / EMU for v in ob["bbox"]]
print(o.place(out, 1, ob, (x, y, w, h), STORE, colours="original", fonts="original"))
