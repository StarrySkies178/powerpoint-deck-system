# Build B, step 2 (run in B/): deck frame + stored object del-153 with new content.
# Changes: new title, bullets and force labels; force strengths re-rated (arrows recoloured);
# legend one item fewer (Moderate dropped, the rest closes up); one level-two bullet fewer.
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

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 153, "del")
o.place(OUT, 1, frame, (0, 0, SW, SH), STORE, keep_aspect=False, layer="back")

obj = o.get(STORE, "del-153")
# parts (o.elements): 5 substitutes arrow, 6 new-entrants arrow, 7 customers arrow, 8 suppliers arrow,
# 10/11/12 legend texts Strong/Moderate/Weak, 13/14/15 legend arrows strong/weak/moderate
obj = o.set_texts(obj, [[
    "Online grocery is a low-margin, scale-driven market",
    "Big four grocers hold most of the delivery slots",
    "Customer switching costs are close to zero",
    "Rapid-delivery apps cut prices to win share",
    "Farm suppliers have little bargaining power",
]], fixed={0: "Rapid-delivery apps", 1: "Farms and wholesalers", 2: "Big four grocers",
           3: "Urban households", 4: "Click and collect", 5: "High", 7: "Low"})
# re-rate the forces with two levels only: suppliers low (grey), customers high (dark)
obj = o.recolour_elements(obj, [8], "accent6")
obj = o.recolour_elements(obj, [7], "accent5")
# legend: drop the Moderate item; the other two close up. Arrow first, then its text: dropping both in one
# call (or the text first) moves the "Weak" text but leaves its arrow behind (see report, tool gaps)
obj = o.drop(obj, [15], respace=True)
obj = o.drop(obj, [e["i"] for e in o.elements(obj) if e["text"] == "Moderate"], respace=True)
# placed at its own (re-measured) box at the source slide's scale, so nothing else moves
x, y, w, h = [v / EMU for v in obj["bbox"]]
sx, sy = SW / (obj["src_slide"][0] / EMU), SH / (obj["src_slide"][1] / EMU)
o.place(OUT, 1, obj, (x * sx, y * sy, w * sx, h * sy), STORE, colours="original", fonts="original")
