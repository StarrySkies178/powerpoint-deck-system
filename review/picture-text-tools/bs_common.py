"""bs_common.py: helpers for the native BSTORM (DAJIA) redraws. The original pages are screenshots (1439 px slide
area inside a 1754 px image), so slide px = native px / 0.9783."""
import sys, numpy as np, cv2
from PIL import Image
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
INK, RED, TR, PANEL = "1A1A1A", "AD1A1F", "B5202E", "F0F0F0"
class Page:
    def __init__(self, prs, slide, native, crops):
        from pptx.dml.color import RGBColor
        self.s = slide; self.crops = crops; self.NAT = Image.open(native).convert("RGB"); self.SC = self.NAT.size[0] / 1471
        for sh in list(slide.shapes):
            if not (sh.name.startswith("Rectangle") and sh.height < prs.slide_width / 1471 * 4 and sh.width > prs.slide_width * 0.9):
                sh._element.getparent().remove(sh._element)   # keeps only the full-width title rule
        slide.background.fill.solid(); slide.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
        self.C = T.Canvas(prs, slide)
    def ncrop(self, box): return self.NAT.crop(tuple(int(round(v * self.SC)) for v in box))
    def picture(self, img, box, nm):
        p = "%s/%s.png" % (self.crops, nm.split(" (")[0].replace(" ", "_")); img.save(p); C = self.C
        pic = self.s.shapes.add_picture(p, C.E(box[0]), C.E(box[1]), C.E(box[2] - box[0]), C.E(box[3] - box[1])); pic.name = nm; return pic
    def detext(self, box, thr=540, sat=80):
        im = np.array(self.ncrop(box)); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV)
        m = ((im.astype(int).sum(2) > thr) & (hsv[:, :, 1] < sat)).astype(np.uint8) * 255
        m = cv2.dilate(m, np.ones((5, 5), np.uint8), 2)
        return Image.fromarray(cv2.inpaint(im, m, 5, cv2.INPAINT_TELEA))
    def bullets(self, x, y, w, h, paras, size=14, color=INK, nm="bullets", marl=34, ind=34, spacing=1.0, bucol=None):
        tb = self.C.text(x, y, w, h, paras, size, color, align="l", anchor="t", name=nm, spacing=spacing)
        for i, p in enumerate(tb.text_frame.paragraphs):
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(self.C.E(marl)))); pPr.set("indent", str(-int(self.C.E(ind))))
            if bucol:
                c = bucol[i] if isinstance(bucol, (list, tuple)) else bucol
                bc = etree.SubElement(pPr, T.A + "buClr"); etree.SubElement(bc, T.A + "srgbClr").set("val", c)
            bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
        return tb
    def italic(self, tb):
        for p in tb.text_frame.paragraphs:
            for r in p.runs: r.font.italic = True
        return tb
    def footer(self, page, source, notes=None):
        C = self.C
        if notes: self.italic(C.text(41, 773, 1000, 17, notes, 9, INK, align="l", name="notes"))
        C.rect(0, 800, 1437, 1, fill="D0D0D0", name="footer rule")
        C.text(41, 806, 1000, 18, source, 9, "595959", align="l", name="source")
        lb = (1146, 803, 1404, 823); img = self.ncrop(lb)
        self.picture(img, lb, "Bain & Company | BSTORM logos (crop of the original)")
        C.text(1410, 803, 26, 20, page, 10, "595959", align="r", name="page number")
    def rot(self, cx, cy, w, h, runs, size, color=INK, bold=False, name=None, fill=None):
        """text turned 270 degrees, centred at cx, cy; w is the text length along the turn"""
        C = self.C
        tb = C.text(cx - w / 2, cy - h / 2, w, h, runs, size, color, bold=bold, name=name, wrap=False)
        tb.rotation = 270
        if fill:
            from pptx.dml.color import RGBColor
            tb.fill.solid(); tb.fill.fore_color.rgb = RGBColor.from_string(fill)
        return tb
