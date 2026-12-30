"""cv_common.py: helpers for the native CVCJ (JORU) redraws. The original pages are screenshots (1439-px slide area
in a 1754-px image; slide px = native px / 0.9783). Arial, red rule, 'Team: CVCJ-A' footer as in the original."""
import sys, numpy as np, cv2
from PIL import Image
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
RED, DRED, INK, GREY = "C00000", "9C2007", "1A1A1A", "8C8C8C"
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
class Page:
    def __init__(self, prs, slide, native, crops):
        self.s = slide; self.crops = crops; self.NAT = Image.open(native).convert("RGB"); self.SC = self.NAT.size[0] / 1471
        for sh in list(slide.shapes): sh._element.getparent().remove(sh._element)
        slide.background.fill.solid(); slide.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
        self.C = T.Canvas(prs, slide)
    def ncrop(self, box): return self.NAT.crop(tuple(int(round(v * self.SC)) for v in box))
    def picture(self, img, box, nm):
        p = "%s/%s.png" % (self.crops, nm.split(" (")[0].replace(" ", "_").replace("/", "_")); img.save(p); C = self.C
        pic = self.s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); pic.name = nm; return pic
    def logo(self, box, nm, thr=700):
        a = np.array(self.ncrop(box)).astype(int); m = a.sum(2) < thr; ys, xs = np.where(m); S = self.SC
        b = (box[0] + (xs.min() - 1) / S, box[1] + (ys.min() - 1) / S, box[0] + (xs.max() + 2) / S, box[1] + (ys.max() + 2) / S)
        return self.picture(self.ncrop(b), b, nm + " (crop of the original)")
    def title(self, lines, size=25.5):
        self.C.text(22, 8, 1420, 100, lines, size, INK, align="l", name="title", spacing=0.98)
        self.C.rect(0, 117, 1403, 2.5, fill="B22A2A", name="title rule")
    def badge(self, x, y, n, text, x1, size=18.5, w=37, h=40):
        C = self.C
        C.rect(x, y, w, h, fill="BA2742", name="section %s badge" % n); C.text(x, y, w, h, n, 18, "FFFFFF", name="section %s number" % n)
        C.text(x + w + 15, y, x1 - x - w - 15, h, text, size, INK, align="l", bold=True, name="section %s heading" % n)
        C.line(x, y + h + 5, x1, y + h + 5, "D9D9D9", 1.0, name="section %s rule" % n)
    def footer(self, source, page):
        C = self.C
        C.line(0, 792, 1471, 792, "D9D9D9", 1.0, name="footer rule")
        C.text(22, 797, 700, 24, source, 13.5, "A6A6A6", align="l", name="source")
        C.text(1170, 797, 200, 24, "Team: CVCJ-A", 13.5, "B22A2A", align="r", bold=True, name="team tag")
        C.text(1418, 797, 40, 24, page, 13.5, "B22A2A", align="r", bold=True, name="page number")
    def bullets(self, x, y, w, h, paras, size, color=INK, nm="bullets", char="✓", marl=34, ind=34, spacing=1.0, font="Arial"):
        tb = self.C.text(x, y, w, h, paras, size, color, align="l", anchor="t", name=nm, spacing=spacing)
        for p in tb.text_frame.paragraphs:
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(self.C.E(marl)))); pPr.set("indent", str(-int(self.C.E(ind))))
            bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", font); etree.SubElement(pPr, T.A + "buChar").set("char", char)
        return tb
def dash(ln, kind="dash"):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", kind); return ln
def arrowhead(ln, end="tailEnd"):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + end, type="triangle", w="med", len="med"); return ln
def manual(chart, box, frame, legend=False):
    node = chart._chartSpace.find(".//" + CN + ("legend" if legend else "plotArea"))
    lay = node.find(CN + "layout")
    if lay is None:
        lay = etree.Element(CN + "layout")
        (node.find(CN + "legendPos").addnext(lay) if legend else node.insert(0, lay))
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, CN + "manualLayout")
    if not legend: etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
    fw, fh = frame[2] - frame[0], frame[3] - frame[1]
    for t, v in zip("xywh", ((box[0] - frame[0]) / fw, (box[1] - frame[1]) / fh, (box[2] - box[0]) / fw, (box[3] - box[1]) / fh)):
        etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
