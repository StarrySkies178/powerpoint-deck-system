import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
from pptx import Presentation
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
out = "candidate.pptx"
pr = Presentation(out); SW, SH = pr.slide_width / 914400, pr.slide_height / 914400
EMU = 914400
fr = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 399, "rb")
o.place(out, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, colours="original", fonts="original", layer="back")
obj = o.get(STORE, "rb-399")
x, y, w, h = [v / EMU for v in obj["bbox"]]
k = SW / (obj["src_slide"][0] / EMU)
o.place(out, 1, obj, (x * k, y * k, w * k, h * k), STORE, colours="original", fonts="original")
print("slide", SW, SH, "k", k)
