# H09 build A: the source slide's frame (title band, breadcrumb, footer band, source) behind everything, then the
# slide's stored object case-littleboat-gree-013 at its own place and size, original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2017-LittleBoat-GREE-digital.pptx")
OUT = "candidate.pptx"
SW, SH = 17284700 / EMU, 12966700 / EMU
fr = o.frame_object(DECK, 13, "case-littleboat-gree")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")
ob = o.get(STORE, "case-littleboat-gree-013")
X, Y, W, H = (v / EMU for v in ob["bbox"])
o.place(OUT, 1, ob, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed frame + case-littleboat-gree-013")
