"""fix_bs15.py in.pptx out.pptx n15_native.png crops/ : BSTORM slide 15 (implementation timeline and risks) redrawn natively.
The rebuilt slide had OCR text over picture remnants: the = and - of 'Profit = Volume x Price - Cost' missing,
'Deliverto', 'Operate  Iterate', the risk table text drifted off its rows, grey smears, the screenshot's black scroll
bar in the footer. Now: native title, gantt (grid, bars, labels), the future-engine banner, a native 100% stacked
column chart (TRCs 10/66/6/18, USCCs 15/73/3/9) with dashed joins, the profit formula and bullets, the risk field
(the grey bands are a crop of the original with every mark inpainted; dashed boxes, labels, letter circles and
leaders native), the mitigation table and the footer."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from lxml import etree
sys.path.insert(0, "/tmp/bs/tools"); from bs_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[14]; P = Page(prs, s, native, crops); C = P.C
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
RD, B = "C11B31", {"b": True}
def dash(ln, kind="dash"):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", kind); return ln
def arrow(ln):
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="med", len="med"); return ln
C.text(46, 6, 1400, 92, [[("Implementation: ", B), ("The “POP” strategy should be properly implemented, with", {})], "actions taken to mitigate potential risks"],
       25.5, "000000", align="l", name="title", spacing=0.95)
C.rect(0, 104, 1427, 2, fill="D24B5A", name="title rule")
# ---- timeline
C.ctext(404, 138, "Implementation Timeline", 16, "000000", w=400, h=30, bold=True, name="timeline header"); C.line(43, 158, 818, 158, "404040", 1.25, name="timeline header rule")
for i, y in enumerate(("2024", "2025", "2026", "2027", "2028", "2029")): C.ctext(329 + i * 88.6, 181, y, 13, "000000", w=80, h=24, bold=True, name="year " + y)
C.line(43, 201, 818, 201, "BFBFBF", 0.75, name="gantt top"); C.line(43, 470, 818, 470, "BFBFBF", 0.75, name="gantt bottom")
C.line(283, 201, 283, 470, "BFBFBF", 0.75, name="gantt label edge"); C.line(818, 201, 818, 470, "BFBFBF", 0.75, name="gantt right edge")
for x in (373, 462, 550, 639, 728): dash(C.line(x, 201, x, 470, "BFBFBF", 0.75, name="year divider"), "sysDot")
for y, t in ((219, "Place"), (307, "Operation"), (397, "Promotion")): C.text(64, y - 12, 210, 24, t, 13, RD, align="l", bold=True, name="workstream " + t)
for y, t, x0, x1 in ((243, "Expand USCCs", 373, 818), (276, "Lay Out TRCs", 373, 818), (331, "Upgrade System", 283, 494), (364, "Operate & Iterate", 494, 818),
                     (421, "Develop Brand Identity", 283, 494), (455, "Deliver to Consumers", 283, 818)):
    P.bullets(64, y - 12, 215, 24, [t], 12.5, nm="activity " + t, marl=20, ind=16)
    C.rect(x0, y - 8.5, x1 - x0, 17, fill=RD, name="bar " + t)
# ---- future engine
C.poly([(43, 528), (60, 492), (800, 492), (818, 528)], "EDEDED", name="future engine banner")
C.ctext(430, 505, "Future Engine: Expand service to create a closed loop of user lifecycle", 13.5, RD, w=770, h=26, bold=True, name="future engine heading")
C.rect(43, 532, 775, 248, line="D0D0D0", lw=1.0, name="future engine panel")
cd = CategoryChartData(); cd.categories = ["TRCs", "USCCs"]
for n, v in (("Net Income", (0.18, 0.09)), ("Income Tax", (0.06, 0.03)), ("Operating Expenses", (0.66, 0.73)), ("Cost of Sales", (0.10, 0.15))): cd.add_series(n, v)
F = (150, 535, 380, 785)
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED_100, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "TRC vs USCC cost structure chart"
ch = g.chart; ch.has_legend = False; ch.font.size = Pt(12); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor.from_string("1A1A1A")
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = 1
from pptx.enum.chart import XL_TICK_MARK
ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = RGBColor.from_string("7F7F7F"); ca.tick_labels.font.size = Pt(13)
pl = ch.plots[0]; pl.gap_width = 83; pl.overlap = 100
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
for sr, col, tc in zip(pl.series, ("C8102E", "8C8C8C", "E897A8", "D9D9D9"), ("FFFFFF", "FFFFFF", "1A1A1A", "1A1A1A")):
    sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(col); sr.format.line.color.rgb = RGBColor.from_string("FFFFFF"); sr.format.line.width = Pt(0.75)
    dl = sr.data_labels; dl.show_value = True; dl.number_format = "0%"; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.CENTER
    dl.font.size = Pt(12); dl.font.color.rgb = RGBColor.from_string(tc)
# the USCC income-tax label (3%) is written outside the bar, as in the original
d = pl.series[1].points[1].data_label; d.has_text_frame = False
lbl = pl.series[1].data_labels._element
dl1 = etree.SubElement(lbl, CN + "dLbl"); lbl.insert(0, dl1); etree.SubElement(dl1, CN + "idx").set("val", "1"); etree.SubElement(dl1, CN + "delete").set("val", "1")
for e in list(lbl):
    if e.tag == CN + "dLbl" and e is not dl1 and e.find(CN + "idx") is not None and e.find(CN + "idx").get("val") == "1": lbl.remove(e)
pa = ch._chartSpace.find(".//" + CN + "plotArea"); lay = pa.find(CN + "layout")
if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
for c_ in list(lay): lay.remove(c_)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", ((118 - 0) / 230, 6 / 250, 240 / 230 * 0 + 0.0, 0)): pass
PX0, PY0, PX1, PY1 = 153, 541, 363, 752   # plot: bars at 173-233 and 283-343
for t, v in zip("xywh", ((PX0 - F[0]) / (F[2] - F[0]), (PY0 - F[1]) / (F[3] - F[1]), (PX1 - PX0) / (F[2] - F[0]), (PY1 - PY0) / (F[3] - F[1]))):
    etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
C.text(346, 720, 40, 22, "3%", 12, "1A1A1A", align="l", name="USCC income tax label")
# TRC income tax (6%): the segment is thinner than its label, so the label sits on its own grey tag, as in the original
lbl0 = pl.series[1].data_labels._element
d0 = etree.Element(CN + "dLbl"); etree.SubElement(d0, CN + "idx").set("val", "0"); etree.SubElement(d0, CN + "delete").set("val", "1"); lbl0.insert(0, d0)
C.rect(188, 699, 30, 19, fill="8C8C8C", name="TRC income tax tag"); C.text(186, 699, 34, 19, "6%", 12, "1A1A1A", name="TRC income tax label")
C.line(343, 731, 349, 731, "8C8C8C", 0.75, name="3% leader")
H = PY1 - PY0
def ytop(cum): return PY1 - cum * H
for c0, c1 in ((0.18, 0.09), (0.24, 0.12), (0.90, 0.85)):
    dash(C.line(233, ytop(c0), 283, ytop(c1), "8C8C8C", 0.75, name="series join"), "sysDash")
dash(C.line(233, PY0, 283, PY0, "8C8C8C", 0.75, name="series join top"), "sysDash")
for y, t in ((566, "Cost of\nSales"), (632, "Operating\nExpenses"), (708, "Income Tax"), (734, "Net Income")):
    C.text(62, y - 22 if "\n" in t else y - 11, 110, 44 if "\n" in t else 22, t, 12.5, "1A1A1A", align="l", name="cost label " + t.replace("\n", " "), spacing=0.95)
up = C.rect(411, 537, 24, 40, fill=RD, shape=MSO_SHAPE.UP_ARROW, name="profit arrow")
C.text(452, 545, 360, 28, [[("Profit = Volume × Price – Cost", B)]], 14.5, "000000", align="l", name="profit formula")
P.bullets(408, 586, 405, 190, [[("Volume: ", B), ("Provide more medical service to rise dependent seniors base", {})],
          [("Price: ", B), ("Leverage brand preference and user stickiness to increase charges", {})],
          [("Cost: ", B), ("Adopt outsourcing medical staff to reduce cost", {})]], 14, nm="profit levers", marl=36, ind=36, spacing=0.98)
for sh in list(s.shapes)[-1:]:
    for p in sh.text_frame.paragraphs: p.space_after = Pt(6)
# ---- risk field
C.ctext(1145, 136, "Risk & Mitigation", 16, "000000", w=400, h=30, bold=True, name="risk header"); C.line(872, 158, 1426, 158, "404040", 1.25, name="risk header rule")
FB = (958, 174, 1420, 451)
im = np.array(P.ncrop(FB)); hsv = cv2.cvtColor(im, cv2.COLOR_RGB2HSV); g_ = im.astype(int)
sm = cv2.medianBlur(im, 21).astype(int)
mask = ((np.abs(g_ - sm).sum(2) > 40) | (hsv[:, :, 1] > 60)).astype(np.uint8) * 255
mask = cv2.dilate(mask, np.ones((5, 5), np.uint8), 2)
P.picture(Image.fromarray(cv2.inpaint(im, mask, 7, cv2.INPAINT_TELEA)), FB, "risk severity x probability field (crop of the original, marks removed)")
arrow(C.line(911, 455, 911, 175, "000000", 1.25, name="severity axis")); arrow(C.line(911, 455, 1424, 455, "000000", 1.25, name="probability axis"))
tb = C.text(830, 296, 120, 24, "Severity", 12, "000000", name="severity label", wrap=False); tb.rotation = 270
C.ctext(1193, 473, "Probability", 12, "000000", w=150, h=22, name="probability label")
for (x0, y0, x1, y1, t, lx, ly, L, cx, cy) in ((1052, 201, 1276, 245, "Public Relation Crisis", 1276, 223, "a", 1340, 250),
                                                (1050, 278, 1250, 321, "Chaos in Operation", 1250, 299, "b", 1303, 329),
                                                (941, 382, 1166, 426, "Dynamic Competition", 1166, 382, "c", 1213, 358)):
    C.rect(x0, y0, x1 - x0, y1 - y0, fill="FFFFFF", line="404040", lw=1.0, dash="dash", name="risk box " + t)
    C.text(x0, y0, x1 - x0, y1 - y0, t, 13.5, "1A1A1A", name="risk " + t)
    ln = C.line(cx - (cx - lx) * 0.0 - (13 if L != "c" else -9) * (1 if L != "c" else 0), cy, lx + 3, ly, "1A1A1A", 1.0, name="risk leader " + L)
    etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="sm", len="sm")
    C.rect(cx - 13, cy - 13, 26, 26, fill="C8102E", line="FFFFFF", lw=1.0, shape=MSO_SHAPE.OVAL, name="risk letter circle " + L)
    C.text(cx - 13, cy - 14, 26, 26, L, 13, "FFFFFF", bold=True, name="risk letter " + L)
# ---- mitigation table
C.text(890, 495, 120, 26, "Risk ID", 15, "000000", align="l", bold=True, name="risk id header")
C.ctext(1203, 507, "Mitigation", 15, "000000", w=200, h=26, bold=True, name="mitigation header"); C.line(872, 525, 1426, 525, "404040", 1.25, name="table header rule")
for (y0, y1, fill_, L, paras) in ((528, 626, "F2F1F6", "a", [[("Prompt Communication: ", B), ("Act quickly, provide transparent updates", {})], [("Show Empathy: ", B), ("Acknowledge the issue and show understanding", {})]]),
                                  (626, 710, None, "b", [[("Management Systems: ", B), ("Implement robust management systems with a feedback mechanism", {})]]),
                                  (710, 778, "F2F1F6", "c", [[("Agile Strategic Respond: ", B), ("Monitor the market and adjust strategy timely", {})]])):
    if fill_: C.rect(872, y0, 554, y1 - y0, fill=fill_, name="mitigation row " + L)
    C.ctext(926, (y0 + y1) / 2, L, 14, "1A1A1A", w=40, h=24, name="risk id " + L)
    P.bullets(988, y0 + 4, 432, y1 - y0 - 4, paras, 14, nm="mitigation " + L, marl=36, ind=36, spacing=0.95)
    tb = list(s.shapes)[-1]; tb.text_frame.vertical_anchor = 3
P.footer("16", "Source: Official Websites, BSTORM Analysis", None)
for sh in list(s.shapes):
    if sh.name == "footer rule": sh._element.getparent().remove(sh._element)
C.line(0, 797, 1427, 797, "D9D9D9", 0.75, name="footer rule")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bs15.py). The original is a screenshot; its black scroll bar over the footer is not copied. 'Agile Strategic Respond' is the original's wording."
prs.save(out)
