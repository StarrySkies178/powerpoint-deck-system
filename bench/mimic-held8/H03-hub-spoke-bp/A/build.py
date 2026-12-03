# H03 build A: place the deck frame of slide 48 and the stored hub-spoke bp-048, original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
from pptx import Presentation
STORE = os.path.join(ROOT, "Objects/store")
CAND = "candidate.pptx"
prs = Presentation(CAND); W, H = prs.slide_width / 914400, prs.slide_height / 914400
fr = o.frame_object(os.path.join(os.environ.get("CONV", "/tmp/conv"), "BearingPoint-diagrams.pptx"), 48, "bp")
o.place(CAND, 1, fr, (0, 0, W, H), STORE, layer="back")
obj = o.get(STORE, "bp-048")
X, Y, w, h = [v / 914400 for v in obj["bbox"]]
o.place(CAND, 1, obj, (X, Y, w, h), STORE, colours="original", fonts="original")
print("slide", W, H, "object at", X, Y, w, h)
