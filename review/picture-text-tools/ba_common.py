"""ba_common.py: helpers for the native BASIL (Taikang) redraws. The original pages are screenshots (1439 px slide
area inside a 1754 px image, slide px = native px / 0.9783), with a screen-recorder tag and a scroll bar over the
footer that are not copied. Style as fix_basil7.py: Arial, breadcrumb, red rule, grey source line, BASIL logo crop."""
import sys, os
from PIL import Image
from pptx.util import Pt
from pptx.dml.color import RGBColor
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
RED, CRIM, GREY, TXT, LG = "C21E14", "8E1F2E", "BDBDBD", "1B1A1C", "E5E5E5"
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
HERE = os.path.dirname(os.path.abspath(__file__))
class Page:
    def __init__(self, prs, slide, native, crops):
        self.s = slide; self.crops = crops; self.NAT = Image.open(native).convert("RGB"); self.SC = self.NAT.size[0] / 1471
        for sh in list(slide.shapes): sh._element.getparent().remove(sh._element)
        slide.background.fill.solid(); slide.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
        self.C = T.Canvas(prs, slide)
    def ncrop(self, box): return self.NAT.crop(tuple(int(round(v * self.SC)) for v in box))
    def picture(self, img, box, nm):
        p = "%s/%s.png" % (self.crops, nm.split(" (")[0].replace(" ", "_")); img.save(p); C = self.C
        pic = self.s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); pic.name = nm; return pic
    def frame(self, crumb, title, source, page):
        C = self.C; on = {"Market Analysis": 0, "Strategy Recommendation": 1, "Implementation": 2}[crumb]
        runs = []
        for i, t in enumerate(("Market Analysis", "Strategy Recommendation", "Implementation")):
            if i: runs.append((" >> ", {"color": LG}))
            runs.append((t, {"b": i == on, "color": "000000" if i == on else LG}))
        C.text(32, 7, 700, 20, [runs], 12, align="l", name="breadcrumb")
        C.text(30, 28, 1420, 86, title, 21, TXT, align="l", name="title", spacing=1.0)
        C.rect(30, 115, 1411, 4, fill=RED, name="title rule")
        C.line(33, 784, 1320, 784, "D4D4D4", 0.75, name="source rule")
        C.text(32, 792, 1200, 22, source, 13.5, "BCBCBC", align="l", name="source")
        C.text(1438, 793, 22, 20, page, 12, "B9B9B9", name="page number")
        lg = self.s.shapes.add_picture(os.path.join(HERE, "basil7_logo.png"), C.E(1322), C.E(771), C.E(102), C.E(31)); lg.name = "BASIL logo"
    def bullets(self, x, y, w, h, paras, size=13.5, color=TXT, nm="bullets", marl=17, ind=17, spacing=1.0, char="•"):
        tb = self.C.text(x, y, w, h, paras, size, color, align="l", anchor="t", name=nm, spacing=spacing)
        for p in tb.text_frame.paragraphs:
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(self.C.E(marl)))); pPr.set("indent", str(-int(self.C.E(ind))))
            bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", char)
        return tb
def layout(chart, box, frame, target="inner"):
    """manual plot-area layout: box and frame in slide px (x0, y0, x1, y1)"""
    pa = chart._chartSpace.find(".//" + CN + "plotArea"); lay = pa.find(CN + "layout")
    if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", target)
    for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
    fw, fh = frame[2] - frame[0], frame[3] - frame[1]
    for t, v in zip("xywh", ((box[0] - frame[0]) / fw, (box[1] - frame[1]) / fh, (box[2] - box[0]) / fw, (box[3] - box[1]) / fh)):
        etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
def legend_at(chart, box, frame):
    from pptx.enum.chart import XL_LEGEND_POSITION
    chart.legend.position = XL_LEGEND_POSITION.RIGHT; chart.legend.include_in_layout = False
    lg = chart._chartSpace.find(".//" + CN + "legend"); lay = lg.find(CN + "layout")
    if lay is None: lay = etree.Element(CN + "layout"); lg.find(CN + "legendPos").addnext(lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, CN + "manualLayout")
    for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
    fw, fh = frame[2] - frame[0], frame[3] - frame[1]
    for t, v in zip("xywh", ((box[0] - frame[0]) / fw, (box[1] - frame[1]) / fh, (box[2] - box[0]) / fw, (box[3] - box[1]) / fh)):
        etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
def no_grid(chart):
    for ax in list(chart._chartSpace.iter(CN + "valAx")) + list(chart._chartSpace.iter(CN + "catAx")):
        for e in ax.findall(CN + "majorGridlines"): ax.remove(e)
def fill(fmt, col):
    fmt.fill.solid(); fmt.fill.fore_color.rgb = RGBColor.from_string(col)
