# H05 build A: the deck's frame and the slide's own stored object rb-216, placed as is with original colours/fonts
import os, sys, zipfile
from lxml import etree
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CONV = os.environ.get("CONV", "/tmp/conv")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
z = zipfile.ZipFile(out); sz = etree.fromstring(z.read("ppt/presentation.xml")).find(
    "{http://schemas.openxmlformats.org/presentationml/2006/main}sldSz")
SW, SH = int(sz.get("cx")) / 914400, int(sz.get("cy")) / 914400
fr = O.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 216, "rb")
O.place(out, 1, fr, (0, 0, SW, SH), STORE, layer="back")
obj = O.get(STORE, "rb-216")
# slots in reading order: three column heads, three first bullets, band 4 head, band 4 bullet (all "…" on the slide)
obj = O.set_texts(obj, ["…"] * 8)
X, Y, W, H = [v / 914400 for v in obj["bbox"]]
k = SW / (obj["src_slide"][0] / 914400)            # source slide -> this slide (1.0 when the sizes match)
O.place(out, 1, obj, (X * k, Y * k, W * k, H * k), STORE, colours="original", fonts="original")
print("slide", SW, SH, "k", k)
