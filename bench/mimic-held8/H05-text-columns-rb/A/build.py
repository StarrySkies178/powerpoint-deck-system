# H05 build A: the deck's own frame (rb 242) at the back, then the stored object rb-242 at its source position,
# original colours and fonts, slots kept as on the slide ("..." headers, "…" bullets).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
EMU = 914400
W, H = 10.835, 7.5

frame = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 242, "rb")
o.place(OUT, 1, frame, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "rb-242")
x, y, w, h = [v / EMU for v in obj["bbox"]]
obj = o.set_texts(obj, ["..."] * 5 + ["…"] * 5)   # the slide shows its filler: headers "...", bullets "…"
o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original")
