# H07 build A: the deck's own frame (back) + the slide's stored object case21-truenorth-012, original colours and fonts.
# The title is the object's own stored title box (see build.js).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"; SW, SH = 13.333, 7.5
fr = o.frame_object(DECK, 12, "case21-truenorth")
o.place(OUT, 1, fr, (0, 0, SW, SH), S, colours="original", fonts="original", layer="back")
ob = o.get(S, "case21-truenorth-012")
# the title box is kept as stored (title, "1 Front Distribution Center (FDC)", large "Business")
X, Y, W, H = [v / 914400 for v in ob["bbox"]]
print(o.place(OUT, 1, ob, (X, Y, W, H), S, colours="original", fonts="original", layer="top"))
