# H08 build A: place the slide's own stored object (case24-cvcj-018) as is, at its source position and size,
# in its original colours and fonts, and the deck's frame for slide 18 (team footer) behind it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2024-CVCJ-JORU-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
SW, SH = 12191695 / E, 6857828 / E
fr = o.frame_object(DECK, 18, "case24-cvcj")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")
obj = o.get(STORE, "case24-cvcj-018")
X, Y, W, H = [v / E for v in obj["bbox"]]
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", obj["id"], "at", (round(X, 3), round(Y, 3), round(W, 3), round(H, 3)))
