# Build A, step 2 (run in A/): deck frame + stored object del-153 as on the source slide.
import os, sys, zipfile
from lxml import etree
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
pres = etree.fromstring(zipfile.ZipFile(OUT).read("ppt/presentation.xml"))
sz = pres.find("{http://schemas.openxmlformats.org/presentationml/2006/main}sldSz")
SW, SH = int(sz.get("cx")) / EMU, int(sz.get("cy")) / EMU
print("slide", SW, SH)

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 153, "del")
o.place(OUT, 1, frame, (0, 0, SW, SH), STORE, keep_aspect=False, layer="back")

obj = o.get(STORE, "del-153")
# the bullet box is the object's one slot (its six paragraphs: three level one, three level two); the
# diagram labels are fixed texts and are already the original's, so they stay as stored
L1 = "This is a level one bullet this is dummy text"
L2 = "This is a level two bullet"
obj = o.set_texts(obj, [[L1, L1, L1, L2, L2, L2]])
x, y, w, h = [v / EMU for v in obj["bbox"]]
sx, sy = SW / (obj["src_slide"][0] / EMU), SH / (obj["src_slide"][1] / EMU)
o.place(OUT, 1, obj, (x * sx, y * sy, w * sx, h * sy), STORE, colours="original", fonts="original")
