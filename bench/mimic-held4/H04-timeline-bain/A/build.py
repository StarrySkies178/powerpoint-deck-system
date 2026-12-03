# H04-timeline-bain, build A (run after build.js, in A/): the deck's frame and the slide's stored timeline, as stored.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

# 1. the deck's own frame (red rule, footer line and texts, page number, logo) behind everything
fr = o.frame_object(DECK, 40, "bain")
SW, SH = fr["bbox"][2] / EMU, fr["bbox"][3] / EMU
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back")

# 2. the timeline (photos, text panels, month bar, markers, dotted leaders), at its own place and size
tl = o.get(STORE, "bain-040")
item = ["Type text here", "Or here", "Or here"]
tl = o.set_texts(tl, [item] * 6)
X, Y, W, H = [v / EMU for v in tl["bbox"]]
r = o.place(OUT, 1, tl, (X, Y, W, H), STORE, colours="original", fonts="original", layer="top")
print("placed", tl["id"], r)
