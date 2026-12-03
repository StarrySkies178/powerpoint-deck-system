# Build A: deck frame (back) + stored object mono-027 at its source position, original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
deck = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object("/tmp/conv/Concept-graphics-mono.pptx", 27, "mono")
W, H = fr["bbox"][2] / EMU, fr["bbox"][3] / EMU
o.place(deck, 1, fr, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")
ob = o.get(STORE, "mono-027")
x, y, w, h = [v / EMU for v in ob["bbox"]]
# v2.141: the two column headers are slots now (were dropped as instruction text)
o.place(deck, 1, ob, (x, y, w, h), STORE, texts=["<Title>"] * 2 + ["<label>"] * 10, colours="original", fonts="original", layer="top")
print("ok")
