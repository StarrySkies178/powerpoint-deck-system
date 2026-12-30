"""fix_iiva18.py in.pptx out.pptx : IIVA reference slide 18, right panel ('Channel profit distribution by scenario &
Genki's EBIT margin'). The rebuild kept three of the four columns as pictures (values 0.84, 2.56, 0.38, 1.60, 2.54,
0.60, 2.09, 0.40 ... only in pixels), the first column with a garbled '0.34' and a cut '0.3', and the percentages as
OCR boxes at 6.5-7.5 pt without their bold. The panel is a drawn (not to scale) stacked column chart with axis
breaks, so it is redrawn natively as shapes: segments, break marks, values, row labels with their leader lines,
EBIT and margin percentages (bold, red where the original is red), category labels, axis and the note.\nThe two panel headings are rewritten as one text box each (the OCR had split them and traced the '&'); on the left\npanel the 2021 'Sales Expense' segment gets back its red fill, 'Revenue' its 12 pt, and the source line its text. Geometry is
measured from the original slide picture (x 0.6754 / y 0.6683 to slide units); Arial 12 pt, percentages 14 pt bold."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas
prs = Presentation(sys.argv[1]); s = prs.slides[17]; c = Canvas(prs, s); W = prs.slide_width / 1471
SX, SY = 1471 / 2178, 827.4 / 1238
X = lambda v: v * SX; Y = lambda v: v * SY
for sh in list(s.shapes):
    cx, cy = (sh.left + sh.width / 2) / W, (sh.top + sh.height / 2) / W
    if 660 <= cx <= 1471 and 200 <= cy <= 768: sh._element.getparent().remove(sh._element)
RED, DRED, HR, DG, LT, GR, WH, BK = "CC311E", "892815", "888583", "6E6C6D", "EEEEEE", "CFCDCE", "FFFFFF", "000000"
COLS = {  # x0, segments (y0, y1, fill, label, label colour)
    1236: [(384, 466, RED, "0.34", WH), (466, 737, GR, None, BK), (737, 764, DRED, "0.12", WH), (764, 781, HR, None, BK),
           (781, 814, DG, "0.13", WH), (814, 908, LT, "0.38", BK), (908, 1102, GR, "1.60", BK)],
    1458: [(335, 540, RED, "0.84", WH), (540, 784, GR, None, BK), (784, 814, DG, None, BK), (814, 908, LT, "0.38", BK), (908, 1102, GR, "1.60", BK)],
    1681: [(335, 442, RED, "0.44", WH), (442, 683, GR, None, BK), (683, 699, DRED, None, BK), (699, 732, HR, None, BK), (732, 761, DG, None, BK),
           (761, 908, LT, "0.60", BK), (908, 1102, GR, "1.60", BK)],
    1903: [(589, 634, RED, "0.19", WH), (634, 880, GR, None, BK), (880, 895, DRED, None, BK), (895, 928, HR, None, BK), (928, 955, DG, None, BK),
           (955, 1055, LT, "0.40", BK), (1055, 1102, GR, None, BK)]}
BREAKS = {1236: (573, 668, 1087.5), 1458: (573.5, 668.5, 1088), 1681: (573, 668, 1087.5), 1903: (668.5, 1088)}
CW = 89
def t(cx, cy, txt, size=12, col=BK, w=120, bold=False, align="c"):
    if align == "c": return c.text(X(cx) - w / 2, Y(cy) - 12, w, 24, txt, size, col, bold=bold, name="label " + txt)
    if align == "r": return c.text(X(cx) - w, Y(cy) - 12, w, 24, txt, size, col, bold=bold, align="r", name="label " + txt)
    return c.text(X(cx), Y(cy) - 12, w, 24, txt, size, col, bold=bold, align="l", name="label " + txt)
for x0, segs in COLS.items():
    for y0, y1, fill, lab, lc in segs:
        c.rect(X(x0), Y(y0), X(CW), Y(y1 - y0), fill=fill, name="column segment")
    for yb in BREAKS[x0]:
        xl, xr, sl, cx0 = x0 - 7, x0 + CW + 7, 0.27, x0 + 10
        yy = lambda x, d: Y(yb - sl * (x - cx0) + d)
        c.poly([(X(xl), yy(xl, -5)), (X(xr), yy(xr, -5)), (X(xr), yy(xr, 5)), (X(xl), yy(xl, 5))], WH, "axis break")
        for d in (-5, 5): c.line(X(xl), yy(xl, d), X(xr), yy(xr, d), "404040", 1.0, name="axis break line")
    for y0, y1, fill, lab, lc in segs:
        if lab: t(x0 + CW / 2, (y0 + y1) / 2 if lab != "1.60" else 1005, lab, 12, lc)
# values above columns, inside the cost segments, and around
for cx, cy, v in ((1280.5, 364, "5.30"), (1502.5, 313, "5.50"), (1725.5, 313, "5.50"), (1947.5, 568, "4.00"),
                  (1280.5, 602, "2.66"), (1502.5, 696, "2.56"), (1725.5, 525, "2.54"), (1947.5, 756, "2.09"), (1947.5, 1078, "1.00")):
    t(cx, cy, v)
t(1332, 735, "0.00", align="l", w=60); t(1332, 773, "0.07", align="l", w=60)
c.line(X(1325), Y(737), X(1332), Y(737), "404040", 0.75, name="leader"); c.line(X(1325), Y(773), X(1332), Y(773), "404040", 0.75, name="leader")
# row labels and their leader lines
for cy, lab in ((425, "Genki\u2019s revenue"), (602, "Genki\u2019s cost"), (708, "Rebate"), (747, "Marketing"), (786, "Human Resources"),
                (825, "Logistic&Storage"), (864, "DT Revnue"), (1005, "Terminal Gross")):
    t(1213, cy, lab, align="r", w=170)
for (x1, y1, x2, y2) in ((1216, 712, 1232, 739), (1216, 797, 1232, 772), (1216, 836, 1232, 806)):
    c.line(X(x1), Y(y1), X(x2), Y(y2), "404040", 0.75, name="leader")
# EBIT and margin percentages
for cx, cy, v, col in ((1730, 287, "14.7%", BK), (1388, 405, "11.3%", BK), (1611, 431, "24.7%", BK), (2048, 619, "8.3%", BK),
                       (1378, 891, "7.2%", RED), (1609, 878, "6.9%", RED), (1846, 868, "10.9%", RED), (2068, 1015, "9%", RED),
                       (1388, 1010, "30.2%", BK), (1622, 1010, "30.6%", BK), (1836, 1015, "28.8%", BK), (2072, 1072, "25.8%", BK)):
    t(cx, cy, v, 14, col, w=70, bold=True)
# axis, categories, note
c.line(X(1168), Y(1102), X(2058), Y(1102), "404040", 1.0, name="axis")
for cx, lab in ((1280.5, "2021"), (1502.5, "2026 MT"), (1725.5, "2026 TT 5.5"), (1947.5, "2026 TT 4")): t(cx, 1125, lab)
c.text(X(1851), Y(313), X(290), Y(200), ["Note: In OT, Ex-", "factory price remain", "the same, while", "terminal price has", "premium since",
       "channel characteristic"], 12, BK, align="l", anchor="t", name="note: OT price", spacing=1.0)
# panel headings: the OCR split them (a traced '&', 'UE im provem ent', bold lost)
for sh in list(s.shapes):
    if sh.name in ("ocr b1", "ocr b2", "ocr b3", "Freeform 29"): sh._element.getparent().remove(sh._element)
c.text(X(1075), Y(203), X(1090), Y(44), [[("Channel profit distribution by scenario & Genki\u2019s EBIT margin", {})]], 16, BK, align="l", bold=True, name="heading 2")
c.text(X(98), Y(196), X(880), Y(50), [[("UE improvement ", {"b": True}), ("(Suppose that Ex-factory price do not change)", {"size": 12})]], 16, BK, align="l", name="heading 1")
# left panel, three rebuild faults on the same slide: 2021 'Sales Expense' segment lost its red fill (white '0.34'
# on white), 'Revenue' label at 8.5 pt, source line traced into glyph freeforms
lab = [sh for sh in s.shapes if sh.name == "ocr b20"][0]
r = c.rect(189, Y(472), 60, Y(81), fill=RED, name="column segment sales expense 2021"); lab._element.addprevious(r._element)
lab.left, lab.top, lab.width, lab.height = r.left, r.top, r.width, r.height
from pptx.enum.text import MSO_ANCHOR
lab.text_frame.vertical_anchor = MSO_ANCHOR.MIDDLE
for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(lab.text_frame, m, 0)
lab.text_frame.paragraphs[0].alignment = 2
for p_ in lab.text_frame.paragraphs:
    for r_ in p_.runs: r_.font.bold = False; r_.font.size = Pt(12)
for sh in s.shapes:
    if sh.name == "ocr b9":
        for p_ in sh.text_frame.paragraphs:
            for r_ in p_.runs: r_.font.size = Pt(12)
        sh.left = int(sh.left - 40 * W); sh.width = int(sh.width + 40 * W); sh.text_frame.paragraphs[0].alignment = 3
for sh in list(s.shapes):
    if (sh.name.startswith("Freeform") and sh.top / W >= 790 and sh.left / W < 270) or sh.name in ("ocr b70", "ocr b71", "ocr b72", "ocr b74"):
        sh._element.getparent().remove(sh._element)
c.text(15, 800, 500, 22, "Source: Expert Call, Press, IIVA Analysis", 11, "9C9C9C", align="l", name="source")
prs.save(sys.argv[2])
