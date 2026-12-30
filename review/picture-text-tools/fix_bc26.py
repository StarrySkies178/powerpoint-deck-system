"""fix_bc26.py in.pptx out.pptx native26.jpg crops/ : Baincraft slide 26 (Store site selection & Xi'an case study) redrawn natively.
The rebuilt slide was a page snapshot under OCR text ('Xian', 'ZhonaTai', doubled labels). Photos and the map with its pins are crops of the original page."""
import sys
import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/bc/tools"); from bc_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[25]; clear(s); C = T.Canvas(prs, s); SC = 1915 / 1471
frame(C, s, "Appendix: Store site selection & Xi’an case study", "26", native, SC, crops, None)
C.text(46, 778, 900, 19, "Note: Middle to high-end neighborhood", 11, "9A9A9A", align="l", name="note")
C.text(46, 798, 900, 19, "Source: Lit. research, Expert calls, ZhongTai Securities, Baincraft analysis", 11, "9A9A9A", align="l", name="source")
def photo(box, nm):
    x0, y0, x1, y1 = box; p = crop(native, (x0 + 1, y0 + 1, x1 - 1, y1 - 1), "%s/%s.png" % (crops, nm), SC)
    pic = s.shapes.add_picture(p, C.E(x0), C.E(y0), C.E(x1 - x0), C.E(y1 - y0)); pic.name = nm + " photo (crop of the original page)"
def bullets(x, y, w, h, items, size=13.5, nm="bullets"):
    tb = C.text(x, y, w, h, items, size, "1A1A1A", align="l", anchor="t", name=nm, spacing=1.08)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(24)))); pPr.set("indent", str(-int(C.E(20))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
def badge(x, n):
    C.rect(x, 157, 30, 28, fill=RED, name="section number %s" % n); C.text(x, 157, 30, 28, n, 15, "FFFFFF", name="section number text %s" % n)
def shadow(sh):
    ef = etree.SubElement(sh._element.spPr, T.A + "effectLst"); o = etree.SubElement(ef, T.A + "outerShdw")
    for k, v in (("blurRad", "50800"), ("dist", "38100"), ("dir", "2700000"), ("algn", "tl"), ("rotWithShape", "0")): o.set(k, v)
    c = etree.SubElement(o, T.A + "srgbClr"); c.set("val", "000000"); etree.SubElement(c, T.A + "alpha").set("val", "35000")
# ---- 1: store site selection
badge(46, "1"); C.text(91, 156, 600, 30, "Store site selection", 15.5, "1A1A1A", align="l", bold=True, name="section 1 heading")
C.rect(106, 185, 566, 291, fill="FCEFEF", line="E58A8A", lw=1, dash="dash", name="dashed frame (high-traffic sites)")
def card(x0, x1, y0, ybar, ybot, label, items, nm, lab_lines=1):
    photo((x0, y0, x1, ybar), nm)
    C.rect(x0, ybar, x1 - x0, 44, fill=RED, name=nm + " bar")
    C.text(x0 + 4, ybar, x1 - x0 - 8, 44, label, 14, "FFFFFF", bold=True, name=nm + " label", spacing=0.85)
    C.rect(x0, ybar + 44, x1 - x0, ybot - ybar - 44, fill="F4F3F5", name=nm + " text panel")
    bullets(x0 + 8, ybar + 50, x1 - x0 - 12, ybot - ybar - 52, items, nm=nm + " bullets")
card(118, 355, 192, 307, 466, "Shopping mall", ["Large customer traffic", "High-willingness-to-pay customers"], "shopping mall")
card(420, 658, 192, 307, 466, "Office building", ["CBD with high-income white collars", "Covered by trans. network"], "office building")
card(46, 242, 490, 607, 756, [[("Neighborhood", {}), ("1", {"sup": True})]], "neighborhood") if False else None
card(46, 242, 490, 607, 756, "Neighborhood¹", ["Meet the needs of high-end customers nearby"], "neighborhood")
card(283, 480, 490, 607, 756, "Industrial\ncluster park", ["Large number of stressed white collars", "Cheaper rent"], "industrial park", 2)
card(516, 712, 490, 607, 756, "University town", ["Many young students", "Relatively cheap rent"], "university town")
# ---- 2: Xi'an case study
badge(765, "2"); C.text(810, 156, 620, 30, "Site selection example: Xi’an case study", 15.5, "1A1A1A", align="l", bold=True, name="section 2 heading")
for nm, b in (("site No.3 card", (1213, 375, 220, 388)), ("site No.1 card", (768, 195, 487, 146)), ("site No.2 card", (768, 605, 437, 158))):
    shadow(C.rect(*b, fill="FFFFFF", name=nm))
# map with pins and leader lines: crop with white made transparent
x0, y0, x1, y1 = 878, 342, 1264, 604
a = Image.open(native).convert("RGBA"); c = a.crop(tuple(int(round(v * SC)) for v in (x0, y0, x1, y1)))
A = np.array(c); wmask = (A[:, :, 0] > 228) & (A[:, :, 1] > 228) & (A[:, :, 2] > 228); A[wmask, 3] = 0
A[int((548 - y0) * SC):, int((1207 - x0) * SC):, 3] = 0  # keep the No.3 card's own text out of the crop
Image.fromarray(A).save(crops + "/xian_map.png")
pic = s.shapes.add_picture(crops + "/xian_map.png", C.E(x0), C.E(y0), C.E(x1 - x0), C.E(y1 - y0)); pic.name = "Xi'an map with pins and leader lines (crop of the original page)"
def site(no, nx, ny, pbox, name, nmy, name_h, typ, tx, ty, tw, th, items):
    C.text(nx - 40, ny, 80, 24, no, 13, "1A1A1A", bold=True, name=no + " label")
    photo(pbox, no + " site")
    C.text((pbox[0] + pbox[2]) / 2 - 75, nmy, 150, name_h, name, 13.5, "1A1A1A", bold=True, name=no + " site name", spacing=0.95)
    C.text(tx, ty, tw, 24, typ, 13.5, "1A1A1A", align="l", name=no + " type")
    bullets(tx, ty + 24, tw, th, items, 13.5, nm=no + " bullets")
site("No.1", 833, 203, (768, 237, 903, 304), "Joy City", 306, 26, "Type: Omni-store", 937, 202, 310, 110,
     ["Average daily traffic: ~70,000", "Target customers: lifestyle follower, 18-35 yrs", "Annual sales: ~1.7 billion"])
site("No.2", 827, 620, (770, 653, 900, 733), "Xi’an Center", 730, 26, "Type: Omni-store", 906, 609, 296, 135,
     ["Main customers based: Middle & high income white collar, 25-45 yrs", "Surrounded by financial center & international school"])
site("No.3", 1336, 381, (1273, 413, 1399, 496), "University\nTown", 498, 52, "Type: Hello SPM", 1232, 561, 200, 180,
     ["Target customers: ~300,000 Uni. Students who have more free time and social needs"])
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bc26.py). Photos and the map with pins are crops of the original page (a photo of a screen)."
prs.save(out)
