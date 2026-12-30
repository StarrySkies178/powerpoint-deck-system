"""fix_tn12.py in.pptx icondir out.pptx : TrueNorth reference slide 12 (held8 H07), redrawn natively.
The rebuild had the right panel's first two rows as one blurred picture, its implication diagram as a picture,
'Business' spilling out of its blue box, the title running under the '2e' badge and off the slide, 'Regional
Storage' clipped, labels at 8-10 pt beside 15 pt ones, and traced glyphs. Now every box, label, bullet, dashed
frame, thermometer, flow box and arrow is native, measured from the original page image (1623 px wide,
x 0.9063 to slide units), Calibri as in the original (title 28 pt bold, row labels 16 pt bold, body 14-16 pt,
emphasis bold italic navy). Logos and the two person icons are crops of the original page at its own resolution.
The page plate loses the holes cut for the old pieces; the TrueNorth logo is kept."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
import tn_native as T
from tn_native import Canvas, A
prs = Presentation(sys.argv[1]); IC = sys.argv[2]; s = prs.slides[11]; W = prs.slide_width / 1471
KEEP = {"Freeform 11", "Freeform 16", "ocr b52"}
for sh in list(s.shapes):
    if sh.name not in KEEP: sh._element.getparent().remove(sh._element)
for sh in s.shapes:
    if sh.name == "Freeform 11":
        path = sh._element.find(".//" + A + "path"); seen = 0
        for el in list(path):
            if el.tag == A + "moveTo": seen += 1
            if seen > 1: path.remove(el)
    if sh.name == "ocr b52":
        for r in sh.text_frame.paragraphs[0].runs: r.font.name = "Calibri"; r.font.bold = True; r.font.size = Pt(20)
c = Canvas(prs, s)
NAVY, BLUE, SLATE, PANEL, TXT, EM, DASH, UL, LB, GR = "03205F", "11A7F4", "758698", "F3F3F3", "262626", "1B2A6B", "1A1A2E", "92B5C8", "4FB3E8", "A0A0A0"
B = {"b": True, "color": EM}; BI = {"b": True, "i": True, "color": EM}
def runs_text(x, y, w, h, paras, size, color=TXT, align="l", anchor="m", spacing=1.0, name=None, space_before=0):
    tb = c.text(x, y, w, h, [[(t, {k: v for k, v in o.items() if k != "i"}) for t, o in p] for p in paras], size, color, align=align, anchor=anchor, spacing=spacing, name=name)
    for pi, p in enumerate(paras):
        para = tb.text_frame.paragraphs[pi]
        if pi and space_before: para.space_before = Pt(space_before)
        for (t, o), r in zip(p, para.runs):
            if o.get("i"): r.font.italic = True
    return tb
# title and page tag
c.text(66, 33, 1330, 112, ["Channel expansion: Xianfeng should improve O2O business in community", "stores  for different purchasing scenarios with focused on quality"],
       28, "000000", align="l", anchor="t", bold=True, name="title", spacing=0.98)
c.poly([(1338, 0), (1467, 0), (1467, 119)], NAVY, "page tag corner")
c.rect(1467.5, 0, 3.5, 822, fill="0E1A3C", name="right edge")
c.rect(1401, 8, 58, 58, fill="FFFFFF", name="page tag circle", shape=9)
c.ctext(1430, 37, "2e", 18, "262626", w=56, name="page tag")
# section headers
for x0, num, text, x1 in ((66, "1", "Front Distribution Center (FDC)", 572), (751, "2", "Community Group Purchase (CGP)", 1257)):
    c.rect(x0, 147, 30.5, 37, fill=NAVY, name="section %s number box" % num); c.ctext(x0 + 15, 165.5, num, 18, "FFFFFF", w=30, name="section %s number" % num)
    c.line(x0, 184.5, x1, 184.5, UL, 1.5, name="section %s underline" % num)
    c.text(x0 + 40, 146, x1 - x0 - 40, 38, text, 20, "000000", align="l", bold=True, name="section %s heading" % num)
# row label boxes
for xl in (65.5, 752):
    for (y0, y1, fill, lab) in ((192, 269, BLUE, "Business\nModel"), (277.5, 348, SLATE, "Current\nSituation"), (357, 497, SLATE, "Benchmark\nAnalysis"), (506.6, 716, NAVY, "Implication")):
        c.rect(xl, y0, 137, y1 - y0, fill=fill, name="row box " + lab.replace("\n", " "))
        c.text(xl, y0, 137, y1 - y0, lab, 16, "FFFFFF", bold=True, name="row label " + lab.replace("\n", " "), spacing=0.95)
# grey panels
for (x0, y0, x1, y1) in ((218.4, 192, 711.5, 269), (218.4, 357, 718.7, 497.5), (901, 194, 1418.4, 268.3), (901, 357, 1417.5, 495.8)):
    c.rect(x0, y0, x1 - x0, y1 - y0, fill=PANEL, name="panel")
# business model
runs_text(224, 194, 300, 72, [[("- Production based on sales", {})], [("- Instant delivery with fewer SKUs", {})], [("- KPC: ", {}), ("Speed & Freshness", BI)]], 14, spacing=0.86, name="business model FDC")
runs_text(907, 194, 320, 72, [[("- Sales based on production", {})], [("- Next-day delivery with more SKUs", {})], [("- KPC: ", {}), ("Price & Variety", BI)]], 14, spacing=0.86, name="business model CGP")
for (x0, x1, y0, y1, q) in ((527, 711, 194.5, 265, ["\u201cStores for", "instant delivery\u201d"]), (1228.5, 1418, 195, 266, ["\u201cStores as pick-", "up points\u201d"])):
    c.rect(x0, y0, x1 - x0, y1 - y0, line=DASH, lw=1.5, dash="dash", name="quote box")
    runs_text(x0 + 4, y0, x1 - x0 - 8, y1 - y0, [[(q[0], BI)], [(q[1], BI)]], 16, align="c", spacing=0.9, name="quote")
# current situation
def therm(cx, fill_top, name):
    c.rect(cx - 3.65, 289, 7.3, 44, fill="FFFFFF", line=NAVY, lw=1.0, name=name + " tube", shape=MSO_SHAPE.ROUNDED_RECTANGLE)
    c.rect(cx - 3.65, fill_top, 7.3, 333 - fill_top, fill=NAVY, name=name + " level")
    c.rect(cx - 6.4, 326.2, 12.8, 12.8, fill=NAVY, name=name + " bulb", shape=9)
for cx, lab in ((264, "SKU"), (393, "Delivering\nSpeed"), (627, "Middle-to-\nhigh-income"), (976, "Coverage\nrate"), (1116, "SKU"), (1327, "Housewives")):
    c.ctext(cx, 316, lab, 16, TXT, w=150, h=58, name="situation " + lab.replace("\n", " "), spacing=0.95)
for cx, top, n in ((297.3, 301, "SKU thermometer"), (460, 314.5, "speed thermometer"), (1036.8, 308, "coverage thermometer"), (1156.5, 314.5, "SKU thermometer")): therm(cx, top, n)
def pic(name, x0, y0, x1, y1):
    p = s.shapes.add_picture(os.path.join(IC, name + ".png"), c.E(x0), c.E(y0), c.E(x1 - x0), c.E(y1 - y0)); p.name = "icon " + name
ICONS = {"person_l": (503, 285, 555, 338), "person_r": (1205, 285, 1261, 340), "meituan": (225, 358, 283, 417), "kid_l": (237, 432, 275, 480),
         "xingsheng": (919, 364, 964, 404), "kid_r": (923, 428, 964, 480)}
for k, b in ICONS.items(): pic(k, *b)
# benchmark analysis
runs_text(296, 376, 420, 24, [[("- More efficient ", {}), ("Order Estimation System", BI)]], 14, name="benchmark Meituan")
runs_text(296, 434, 420, 46, [[("- Only deliver fruits through FDC. Model", {})], [("- Decrease SKUs to increase delivering speed", {})]], 14, spacing=0.9, name="benchmark Pagoda FDC")
runs_text(982, 373, 430, 46, [[("- ", {}), ("High coverage rate", BI), (" of ~300K stores", {})], [("- ", {}), ("More SKUs", BI), (" with more categories", {})]], 14, spacing=0.9, name="benchmark Xingsheng")
runs_text(982, 441, 430, 24, [[("Haven\u2019t proposed CGP. officially", {})]], 14, name="benchmark Pagoda CGP")
# implication flow diagrams
def flow(boxes, dash_box, y0, y1):
    x0, x1, dy0, dy1 = dash_box
    c.rect(x0, dy0, x1 - x0, dy1 - dy0, line=DASH, lw=1.5, dash="dash", name="flow frame")
    prev = None
    for (bx0, bx1, txt) in boxes:
        c.rect(bx0, y0, bx1 - bx0, y1 - y0, fill="FFFFFF", line=LB, lw=1.25, name="flow box")
        if txt[0] == "*": runs_text(bx0, y0, bx1 - bx0, y1 - y0, [[(t, BI)] for t in txt[1:].split("\n")], 16, align="c", spacing=0.9, name="flow " + txt[1:].replace("\n", " "))
        else: c.text(bx0, y0, bx1 - bx0, y1 - y0, txt, 16, TXT, spacing=0.9, name="flow " + txt.replace("\n", " "))
        if prev is not None:
            ln = c.line(prev + 1, (y0 + y1) / 2, bx0 - 1, (y0 + y1) / 2, LB, 1.25, name="flow arrow")
            etree.SubElement(ln._element.spPr.find(A + "ln"), A + "tailEnd", type="triangle", w="sm", len="sm")
        prev = bx1
flow([(225, 349, "Regional\nStorage"), (385, 528, "*Store as\nfront DC."), (556, 693, "End\ncustomers")], (213, 541, 509.5, 573.5), 515, 568)
flow([(909, 1042, "Regional\nStorage"), (1073, 1247, "*Store as group\nleader"), (1275, 1418, "End\ncustomers")], (903, 1261, 508.5, 582), 519, 574)
for (x1, y1, x2, y2) in ((1346, 574, 1346, 601), (1346, 601, 979, 601)): c.line(x1, y1, x2, y2, GR, 1.0, name="information flow")
ln = c.line(979, 601, 979, 575, GR, 1.0, name="information flow")
etree.SubElement(ln._element.spPr.find(A + "ln"), A + "tailEnd", type="triangle", w="sm", len="sm")
runs_text(219, 592, 496, 124, [[("- ", {}), ("Only deliver fruit instantly", BI), (" to secure quality and speed with ", {}), ("fewer SKUs", BI)],
                               [("- ", {}), ("Use Better Order Estimation System", BI), (" by data analysis", {})]], 16, anchor="t", space_before=6, name="implication FDC")
runs_text(905, 617, 512, 100, [[("- ", {}), ("Increase coverage rate", BI), (" by opening more stores supporting CGP by signing contract with stores", {})],
                               [("- ", {}), ("Increase SKUs", BI), (" of more categories", {})]], 16, anchor="t", space_before=6, name="implication CGP")
# conclusions
for (x0, x1, txt) in ((65, 720, "Create a faster and fresher delivering model for fruit only"), (752, 1419, "Store will only serve as a marketing channel and group leader")):
    c.rect(x0, 724.5, x1 - x0, 41.5, line=DASH, lw=2.0, dash="dash", name="conclusion box")
    runs_text(x0, 724.5, x1 - x0, 41.5, [[(txt, BI)]], 16, align="c", name="conclusion")
# legend and source
for (x0, x1, col, lab, tx) in ((532, 605, LB, "Flow of goods", 620), (752, 825, GR, "Flow of information", 836)):
    ln = c.line(x0, 782, x1, 782, col, 1.0, name="legend arrow")
    etree.SubElement(ln._element.spPr.find(A + "ln"), A + "tailEnd", type="triangle", w="sm", len="sm")
    c.text(tx, 771, 200, 22, lab, 12, TXT, align="l", name="legend " + lab)
c.text(65, 791, 600, 22, "Source: Shenwan Hongyuan Securities, TrueNorth Analysis", 12, TXT, align="l", name="source")
prs.save(sys.argv[3])
