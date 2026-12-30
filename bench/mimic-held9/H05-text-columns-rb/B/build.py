# H05 build B: rb-216 with workstream 4 (the full-width band) dropped (one item fewer), new texts throughout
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
# workstream 4: band frame (11), its head slot (12), band body (13), number chip "4" (15), its bullet slot (27)
obj = O.drop(obj, [11, 12, 13, 15, 27], respace=True)
heads = ["Spend analysis", "Savings levers", "Supplier negotiations and contracting"]
bullets = [["Spend cube by category", "Baseline prices", "Top 20 suppliers"],
           ["Bundling and specs", "Make or buy", "Target prices"],
           ["Two tender waves", "Fact-based negotiation rounds", "New framework contracts", "Savings tracking"]]
obj = O.set_texts(obj, heads + bullets,
                  fixed={"Phase I": "Diagnosis", "Phase II": "Implementation", 5: "4 weeks", 6: "10 weeks"})
k = SW / (obj["src_slide"][0] / 914400)
X, Y, W, H = [v / 914400 for v in obj["bbox"]]
Y = O.get(STORE, "rb-216")["bbox"][1] / 914400   # respace centred the shorter drawing; keep the phase arrows where the slide has them
O.place(out, 1, obj, (X * k, Y * k, W * k, H * k), STORE, colours="original", fonts="original")
