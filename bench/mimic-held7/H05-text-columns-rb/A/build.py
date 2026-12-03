# Build A, step 2 (run in A/ after build.js): the deck's own frame and the stored columns rb-215, as on slide 215.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
EMU = 914400
SW, SH = 9907524 / EMU, 6858000 / EMU

fr = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 215, "rb")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")

obj = o.set_texts(o.get(STORE, "rb-215"), ["\u2026", "\u2026", "\u2026"])   # three phase chevrons over three bullet boxes; slots refilled with the original "…"
X, Y, W, H = [v / EMU for v in obj["bbox"]]     # placed at its own position and size (scale 1)
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed", fr.get("id"), obj["id"])
