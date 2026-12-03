"""H02 build A: deck frame (back) + the slide's stored object 007, original colours and fonts, at its own place."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
DECK = os.path.join(ROOT, "Templates/Case-2017-OnTheNeptune-appliance-digital.pptx")
fr = o.frame_object(DECK, 7, "case-neptune-appliance")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), S, layer="back", colours="original", fonts="original")
ob = o.get(S, "case-neptune-appliance-007")
X, Y, W, H = [v / E for v in ob["bbox"]]
o.place(OUT, 1, ob, (X, Y, W, H), S, colours="original", fonts="original")
