"""fix_tnt5.py in.pptx out.pptx n5.jpg crops/ : TNT slide 5 (target customers and KPC) redrawn natively.
The rebuilt slide had OCR text over half-traced shapes: 'Gc'-preferred and Pc?-preferred', 'Shape pe bdy', 'Seek joy'
crossed, percentages at 6 pt, the KPC boxes' bullets and borders gone, '& home' split. Now native: title with its
superscripts, both section heads, the segment x purpose heat grid (15 cells: group-class red, private-class grey,
split cells as two triangles, self-service white), row bars, column heads with their bracket lines, legend, the two
KPC panels with red frames and KPC tags, note, source and logo crop."""
import sys, numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[4]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RED, PRV, RL = "1A1A1A", "DC5448", "ECECEE", "C8102E"
B = {"b": True}
def italic(tb, only=None):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def dash(ln, k="dash"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", k); return ln
def bl(x, y, w, h, paras, size, nm, spacing=1.0):
    tb = C.text(x, y, w, h, paras, size, INK, align="l", anchor="m", name=nm, spacing=spacing)
    for p in tb.text_frame.paragraphs:
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(22)))); pPr.set("indent", str(-int(C.E(22))))
        bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
    return tb
C.text(40, 6, 1400, 92, [[("In specialty fitness market, young white collars are target customers, which can be", {})],
       [("divided into Gc¹-preferred and Pc²-preferred groups with different KPC", {})]], 24.5, INK, align="l", name="title", spacing=0.98)
C.rect(8, 105, 1430, 2.5, fill=RL, name="title rule")
C.text(46, 130, 860, 32, "Young white collars are target customers according to customer survey", 16, INK, align="l", bold=True, name="survey heading")
C.line(46, 167, 885, 167, "B04040", 1.5, name="survey heading rule")
C.ctext(1196, 146, "KPC of Gc and Pc customers", 16, INK, w=480, h=32, bold=True, name="KPC heading"); C.line(960, 167, 1432, 167, "B04040", 1.5, name="KPC heading rule")
dash(C.line(924, 172, 924, 736, "BFBFBF", 1.0, name="section divider"))
# ---- column heads
italic(C.text(36, 222, 94, 66, "Main\nCustomer\nGroup", 12, INK, name="head main group", spacing=0.98))
italic(C.text(160, 186, 142, 54, [[("CC³ in", B)], [("fitness mkt.", B)]], 14.5, INK, name="head CC", spacing=0.98))
italic(C.text(140, 246, 90, 46, "Purchasing\nPower", 11.5, INK, name="head purchasing power", spacing=0.98))
italic(C.text(228, 246, 98, 46, "Exercise\nWillingness", 11.5, INK, name="head willingness", spacing=0.98))
italic(C.text(430, 186, 140, 54, [[("Functional", B)], [("purpose", B)]], 14.5, INK, name="head functional", spacing=0.98))
italic(C.text(705, 186, 140, 54, [[("Emotional", B)], [("purpose", B)]], 14.5, INK, name="head emotional", spacing=0.98))
for (xa, xb) in ((140, 165), (300, 325), (337, 432), (567, 660), (675, 712), (838, 873)):
    C.line(xa, 208, xb, 208, "595959", 1.0, name="head bracket")
for x in (140, 325, 337, 660, 675, 873): C.rect(x - 3.5, 204.5, 7, 7, fill="404040", shape=MSO_SHAPE.OVAL, name="head bracket dot")
for cx, t in ((396, "Stay healthy⁴"), (505, "Burn fat"), (614, "Shape body"), (722, "Seek joy"), (828, "Follow trend")):
    italic(C.ctext(cx, 263, t, 12, INK, w=110, h=22, name="purpose " + t))
# ---- heat grid
X = (341, 453, 560, 668, 776, 885); Y = (293, 421, 428, 555, 560, 686)
rows = (((293, 420), (("Walking", "W", "11%"), ("Jogging", "W", "21%"), ("Yoga", "S", "34%"), ("Ball sports", "W", "19%"), ("Cross fit", "R", "4%"))),
        ((428, 553), (("Stretch", "S", "21%"), ("Indoor\ncycling", "R", "13%"), ("Pilates", "S", "17%"), ("Dancing", "R", "14%"), ("Cross fit", "R", "9%"))),
        ((560, 686), (("Running\nBall sports", "W", "46%"), ("Jogging\nSwimming", "W", "27%"), ("Dancing", "R", "14%"), ("Ball sports", "W", "23%"), ("Hiking", "W", "3%"))))
for (y0, y1), cells in rows:
    for i, (t, kind, pct) in enumerate(cells):
        x0, x1 = X[i] + 1, X[i + 1] - 1
        if kind == "R": C.rect(x0, y0, x1 - x0, y1 - y0, fill=RED, name="grid cell " + t.replace("\n", " "))
        elif kind == "S":
            C.poly([(x0, y0), (x1, y0), (x0, y1)], PRV, name="grid cell private " + t); C.poly([(x1, y0), (x1, y1), (x0, y1)], RED, name="grid cell group " + t)
        tc = INK if kind != "R" else "4A1C1C"
        C.text(x0 + 10, y0 + 4, x1 - x0 - 12, 48, t, 12.5, INK, align="l", anchor="t", name="grid activity " + t.replace("\n", " "), spacing=0.98)
        pt = italic(C.text(x0 + 4, y1 - 26, x1 - x0 - 10, 22, [[(pct, B)]], 12, "FFFFFF" if kind in ("R", "S") else "8C8C8C", align="r", name="grid share " + t.replace("\n", " ") + " " + pct))
for x in X[1:-1]: dash(C.line(x, 293, x, 686, "7F7F7F", 0.75, name="grid column divider"), "sysDash")
C.line(338, 293, 338, 686, "7F7F7F", 0.75, name="grid left edge")
C.rect(62, 425, 823, 130, line=RL, lw=1.5, dash="dash", name="target row frame")
for (y0, y1, col, t) in ((293, 420, "BEBEC0", "The Middle-\naged"), (428, 553, "A6A6A8", "Young White\nCollars"), (560, 686, "595959", "Student")):
    C.rect(67, y0, 60, y1 - y0, fill=col, name="segment bar " + t.replace("\n", " "))
    tb = C.text(97 - (y1 - y0) / 2 + 2, (y0 + y1) / 2 - 30, y1 - y0 - 4, 60, t, 13, "FFFFFF", name="segment " + t.replace("\n", " "), spacing=0.95, wrap=False); tb.rotation = 270
for y, a, b in ((356, "High", "Low"), (490, "High", "High"), (621, "Low", "High")):
    italic(C.ctext(188, y, a, 13, INK, w=70, h=22, name="power " + a)); italic(C.ctext(274, y, b, 13, INK, w=70, h=22, name="willingness " + b))
italic(C.ctext(235, 453, "Target Customer", 14.5, "D0312D", w=200, h=26, bold=True, name="target customer"))
C.rect(325, 474, 22, 34, fill="A6A6A6", shape=MSO_SHAPE.CHEVRON, name="target chevron")
for x0, kind, t in ((177, "R", "Group Class"), (414, "P", "Private Class"), (652, "S", "Self Service")):
    if kind == "R": C.rect(x0, 707, 36, 30, fill=RED, name="legend key " + t)
    elif kind == "P": C.rect(x0, 707, 36, 30, fill=PRV, name="legend key " + t)
    else: C.rect(x0, 707, 36, 30, line="A6A6A6", lw=0.75, dash="dash", name="legend key " + t)
    C.text(x0 + 46, 707, 180, 30, t, 13.5, INK, align="l", bold=True, name="legend " + t)
# ---- KPC panels
def subhead(y, t, xa0, xa1, xb0, xb1):
    italic(C.ctext(1200, y, [[(t, B)]], 14.5, INK, w=360, h=26, name="customer type " + t))
    for (a, b) in ((xa0, xa1), (xb0, xb1)):
        C.line(a, y, b, y, "595959", 1.0, name="type bracket")
    for x in (xa0, xb1): C.rect(x - 3.5, y - 3.5, 7, 7, fill="404040", shape=MSO_SHAPE.OVAL, name="type bracket dot")
def kpc(y0, y1, lines):
    t = C.rect(965, y0, 34, y1 - y0, fill="D0312D", shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="KPC tag"); t.adjustments[0] = 0.15
    tb = C.text(982 - (y1 - y0) / 2, (y0 + y1) / 2 - 14, y1 - y0, 28, "KPC", 15, "FFFFFF", bold=True, name="KPC tag text", wrap=False); tb.rotation = 270
    C.text(1015, y0, 420, y1 - y0, [[(a, B), (b, {})] for a, b in lines], 14, INK, align="l", name="KPC lines", spacing=1.0)
subhead(209, "Group class customers", 985, 1062, 1340, 1415)
C.rect(962, 247, 470, 115, line="D0312D", lw=1.5, name="group class box")
bl(978, 252, 448, 105, [[("~80% are ", {}), ("young females", B), (" from ", {}), ("Tier-1&1.5", B), (" cities", {})], [("Most are middle class busy at work", {})]], 14, "group class profile", spacing=1.05)
kpc(373, 455, (("Location: ", "Near office & home"), ("Social Attribute: ", "Need sense of belonging"), ("Course Design: ", "Variety of original courses")))
subhead(492, "Private training class customers", 985, 1022, 1388, 1423)
C.rect(962, 529, 470, 107, line="D0312D", lw=1.5, name="private class box")
bl(978, 533, 448, 99, [[("Mainly are ", {}), ("females", B), (" from ", {}), ("Tier-1", B), (" cities aged from ", {}), ("35~45", B)],
                       [("High income", B), (" and need high quality service", {})]], 14, "private class profile", spacing=1.05)
kpc(650, 733, (("Location: ", "Near office & home"), ("Coach: ", "Demand for coach’s expertise"), ("Facility: ", "Bathroom after exercising")))
C.text(52, 768, 1200, 20, "Note: 1. Gc=Group class 2. Pc=Private training class 3. CC= Consumption Characteristics 4. Stay healthy means the need to release stress in sedentary life", 10.5, "595959", align="l", name="note")
C.line(8, 795, 1438, 795, "E3E3E3", 1.0, name="footer rule")
C.text(52, 800, 600, 20, "Source: Customer Survey; TNT Analysis", 10.5, "7F7F7F", align="l", name="source")
a = np.array(NAT.crop(tuple(int(v * SC) for v in (1318, 798, 1412, 828)))).astype(int); m = a.sum(2) < 650; ys, xs = np.where(m)
lb = (1318 + (xs.min() - 1) / SC, 798 + (ys.min() - 1) / SC, 1318 + (xs.max() + 2) / SC, 798 + (ys.max() + 2) / SC)
NAT.crop(tuple(int(round(v * SC)) for v in lb)).save(crops + "/tnt_logo.png")
lg = s.shapes.add_picture(crops + "/tnt_logo.png", C.E(lb[0]), C.E(lb[1]), C.E(lb[2] - lb[0]), C.E(lb[3] - lb[1])); lg.name = "TNT logo (crop of the original)"
C.text(1420, 803, 22, 18, "5", 9, "8C8C8C", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + "Native redraw (fix_tnt5.py)."
prs.save(out)
