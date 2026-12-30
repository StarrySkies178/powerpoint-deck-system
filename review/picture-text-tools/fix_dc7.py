"""fix_dc7.py in.pptx photodir out.pptx : DoubleClick reference slide 7 ('Engage Everyone' strategy), redrawn
natively. The rebuild laid OCR text over a page snapshot and traced the boxes and arrows into some ninety glyph
freeforms: the title ran into the red band, the band's text sat half on the snapshot, 'B Seryice Improvement' and
'C Customer Management' lost their letters' circles and size, outcome bullets were lost or mixed bold. Now: title,
red band, the three stage chevrons, row labels, value-proposition bullets with their red bold phrases, the red
'Engage Everyone' bar, the three photo panels (cropped from the original page, text removed, see dc7_photos.py)
with native lettered headings and italic lines, the outcome boxes, arrows and the two red result boxes. Measured
from the original page image (1845 px wide, x 0.7973). Arial as in the original. The logo icon and page mark, lost in the rebuild, are crops of the original page."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
prs = Presentation(sys.argv[1]); PH = sys.argv[2]; s = prs.slides[6]; W = prs.slide_width / 1471
for sh in list(s.shapes):
    x, y, w = sh.left / W, sh.top / W, sh.width / W
    keep = (sh.name.startswith("Freeform") and x > 1330 and (y < 85 or y > 780)) or (sh.has_text_frame and sh.text_frame.text.strip() in ("DOUBLE-CLICK", "5"))
    if not keep: sh._element.getparent().remove(sh._element)
c = Canvas(prs, s)
RED, TXT = "D7191F", "1A1A1A"
RB = {"b": True, "color": RED}
def shadow(sh, alpha="30000"):
    ef = etree.SubElement(sh._element.spPr, A + "effectLst")
    o = etree.SubElement(ef, A + "outerShdw", blurRad="25400", dist="25400", dir="2700000", algn="tl", rotWithShape="0")
    etree.SubElement(etree.SubElement(o, A + "srgbClr", val="000000"), A + "alpha", val=alpha)
def bullets(x, y, w, h, paras, size=14, name=None, marl=30, gap=0, anchor="t", spacing=1.0):
    tb = c.text(x, y, w, h, paras, size, TXT, align="l", anchor=anchor, name=name, spacing=spacing)
    for i, p in enumerate(tb.text_frame.paragraphs):
        if i and gap: p.space_before = Pt(gap)
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(c.E(marl))); pPr.set("indent", str(-c.E(marl)))
        etree.SubElement(etree.SubElement(pPr, A + "buClr"), A + "srgbClr", val=TXT)
        etree.SubElement(pPr, A + "buFont").set("typeface", "Arial"); etree.SubElement(pPr, A + "buChar").set("char", "\u2022")
    return tb
def dashed(x1, y1, x2, y2, col="C8C8C8"):
    ln = c.line(x1, y1, x2, y2, col, 0.75, name="dashed rule"); etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash")
def arrow_line(pts, col="000000", lw=1.25):
    for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
        ln = c.line(x1, y1, x2, y2, col, lw, name="arrow")
    etree.SubElement(ln._element.spPr.find(A + "ln"), A + "tailEnd", type="triangle", w="med", len="med")
c.text(30, 14, 1290, 90, ["Supermonkey should pursue a \u201cEngage Everyone\u201d mission through store", "expansion, service improvement, and customer management"],
       24.5, "000000", align="l", anchor="t", name="title", spacing=0.95)
c.poly([(4, 110.8), (1421, 110.8), (1416, 122.8), (4, 122.8)], RED, "title band")
for (x0, x1, fill, lab, shp) in ((185, 588, "EFEFEF", "Awareness", MSO_SHAPE.PENTAGON), (595, 1005, "E0E0E0", "Purchase and Experience", MSO_SHAPE.CHEVRON),
                                 (1010, 1418, "C9C9C9", "After-purchase Management", MSO_SHAPE.CHEVRON)):
    sh = c.rect(x0, 143, x1 - x0, 41, fill=fill, name="stage: " + lab, shape=shp); sh.adjustments[0] = 0.25 if shp == MSO_SHAPE.PENTAGON else 0.25
    shadow(sh, "20000")
    t = c.text(x0, 143, x1 - x0, 41, lab, 14, "000000", bold=True, name="stage label " + lab); t.text_frame.paragraphs[0].runs[0].font.italic = True
for (y0, y1, fill, lab) in ((200, 270, "EDEDED", "Value\nProposition"), (343, 562, "E3E3E3", "Growth\nStrategy"), (587, 745, "C4C4C4", "Outcomes")):
    sh = c.rect(30, y0, 136, y1 - y0, fill=fill, name="row box " + lab.replace("\n", " ")); shadow(sh)
    c.text(30, y0, 136, y1 - y0, lab, 14, "000000", bold=True, name="row label " + lab.replace("\n", " "), spacing=0.95)
bullets(200, 206, 392, 60, [[("Well established brand reputation while ", {}), ("limited store coverage", RB)]], name="value proposition awareness", size=13.5)
bullets(615, 206, 400, 60, [[("Excellent ", {}), ("coach quality", RB), (" while ", {}), ("less innovative content offering", RB)]], name="value proposition purchase", size=13.5)
bullets(1038, 206, 380, 60, [[("Limited efforts in ", {}), ("customer management", RB)]], name="value proposition after-purchase", size=13.5)
for y in (273, 576, 762): dashed(185, y, 1430, y)
c.rect(186, 292.6, 1228, 32.7, fill=RED, name="engage everyone bar")
c.text(186, 292.6, 1228, 32.7, "\u201cEngage Everyone\u201d for Supermonkey\u2019s future growth", 14, "FFFFFF", bold=True, name="engage everyone")
for (name, x0, x1, cx, head, lines) in (("photo_a", 185, 575, 275, "Store Expansion", ["Less regional constraints,", "more people engaged"]),
                                        ("photo_b", 605, 992, 679, "Service Improvement", ["Better trainer engagement, more", "customer-oriented courses"]),
                                        ("photo_c", 1023, 1414, 1090, "Customer Management", ["Closer customer relationship,", "more data-driven engagement"])):
    p = s.shapes.add_picture(os.path.join(PH, name + ".png"), c.E(x0), c.E(341), c.E(x1 - x0), c.E(221)); p.name = "photo panel " + head
    letter = name[-1].upper()
    c.rect(cx - 13, 376, 26, 26, fill=RED, name="letter circle", shape=9); c.ctext(cx, 389, letter, 13, "FFFFFF", w=26, h=26, bold=True, name="letter " + letter)
    t = c.text(cx + 20, 374, x1 - cx - 20, 30, head, 15, "FFFFFF", align="l", bold=True, name="panel head " + head)
    t.text_frame.paragraphs[0].runs[0].font.underline = True
    t = c.text(x0, 434, x1 - x0, 64, lines, 15, "FFFFFF", bold=True, name="panel line " + head, spacing=0.98)
    for pp in t.text_frame.paragraphs:
        for r in pp.runs: r.font.italic = True
for (x0, x1, items) in ((220, 549, ["Increase brand awareness", "Acquire more traffic"]), (640, 969, ["Improve customer experience", "Raise willingness-to-pay"]),
                        (1073, 1402, ["Enhance customer loyalty", "Promote repurchase"])):
    b = c.rect(x0, 592, x1 - x0, 66, fill="FFFFFF", line="7F7F7F", lw=1.0, name="outcome box"); shadow(b)
    bullets(x0 + 4, 596, x1 - x0 - 8, 60, items, name="outcomes", spacing=1.18)
arrow_line([(377, 658), (377, 692)])
arrow_line([(805, 658), (805, 717), (866, 717)]); arrow_line([(1238, 658), (1238, 717), (1187, 717)])
for (ax, bx0, bx1, lab) in ((249, 290, 496, "Customer Base"), (866, 908, 1185, "Average Revenue Per User")):
    up = c.rect(ax, 686, 34, 54, fill="F7C3C3", name="up arrow", shape=MSO_SHAPE.UP_ARROW)
    b = c.rect(bx0, 698.4, bx1 - bx0, 38.3, fill=RED, name="result box " + lab); shadow(b)
    t = c.text(bx0, 698.4, bx1 - bx0, 38.3, lab, 14, "FFFFFF", bold=True, name="result " + lab); t.text_frame.paragraphs[0].runs[0].font.italic = True
for nm, b in (("logo", (1336, 10, 1402, 76)), ("pagemark", (1421, 791, 1447, 817))):
    p = s.shapes.add_picture(os.path.join(PH, nm + ".png"), c.E(b[0]), c.E(b[1]), c.E(b[2] - b[0]), c.E(b[3] - b[1])); p.name = nm + " (crop of the original page)"
c.text(32, 795, 400, 20, "Source: Double-click analysis", 9.5, TXT, align="l", name="source")
prs.save(sys.argv[3])
