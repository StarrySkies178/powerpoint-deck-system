# H03 build B: deck frame of slide 48, then the stored hub-spoke bp-048 with one satellite (and its dashed spoke)
# taken out by objstore.drop. extend(obj, 3) / extend(obj, 5) raise NeedsGenerator for this object, and
# drop(..., respace=True) treats the ring as a row (moves the hub, stretches the spokes), so the rest keeps its place.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
from pptx import Presentation
STORE = os.path.join(ROOT, "Objects/store")
CAND = "candidate.pptx"
DROP = [int(v) for v in os.environ.get("H03_DROP", "2,7").split(",")]
prs = Presentation(CAND); W, H = prs.slide_width / 914400, prs.slide_height / 914400
fr = o.frame_object(os.path.join(os.environ.get("CONV", "/tmp/conv"), "BearingPoint-diagrams.pptx"), 48, "bp")
fr = o.set_texts(fr, ["RETAIL BANKING       12"])   # footer: other sector name and page
o.place(CAND, 1, fr, (0, 0, W, H), STORE, layer="back")
full = o.get(STORE, "bp-048")
obj = o.drop(full, DROP)                       # elements: 2 = right-hand circle, 7 = its spoke from the hub
X, Y, w, h = [v / 914400 for v in obj["bbox"]]
FX, FY, FW, FH = [v / 914400 for v in full["bbox"]]
X = FX + (FW - w) / 2                          # centred in the span the full diagram had, at scale 1
o.place(CAND, 1, obj, (X, Y, w, h), STORE, colours="original", fonts="original")
print("dropped", DROP, "object at", round(X, 3), round(Y, 3), round(w, 3), round(h, 3))
