"""fix_cvcj12.py in.pptx out.pptx n12_native.png crops/ : CVCJ slide 12 (hindsight and forecast) redrawn natively.
The rebuilt slide was a page snapshot under OCR text (wrong sizes, the waterfall's 2028T label off the axis, '3.39t'
half hidden). Now native: title, the monitor/evaluate/adjust table with its row labels, tag chips and the dashed
next-period loop, the joint-venture panel (logos are crops of the original), a native waterfall (2023 1.79t, then
+10.3/+14.1/+15.5/+14.8/+13.3 %, 2028T 3.39t; value axis from 1.6 as the original's break, bars to the original's
scale) and a native EBIT columns + YOY line combo (1.19/1.34/1.55/1.79/2 t; YOY measured from the original line)."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from lxml import etree
sys.path.insert(0, "/tmp/cv2/tools"); from cv_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[11]; P = Page(prs, s, native, crops); C = P.C
B = {"b": True}; RB = {"b": True, "color": "C0273F"}; BR = "A51E3A"
C.text(14, 8, 1440, 96, [[("Hindsight & Forecast – ", {"b": True, "color": "B22A2A"}), ("A regular strategic evaluation mechanism and joint", {})],
       "venture strategy will run in parallel, we have predicted the future running status"], 25, INK, align="l", name="title", spacing=0.98)
C.rect(0, 103, 1432, 3, fill="B22A2A", name="title rule")
def banner(x0, y0, x1, y1, t, nm):
    C.rect(x0, y0, x1 - x0, y1 - y0, fill=BR, name=nm + " banner"); C.text(x0, y0, x1 - x0, y1 - y0, t, 17.5, "FFFFFF", bold=True, name=nm + " banner text")
banner(118, 113, 662, 150, "Hindsight: Monitor & Evaluate & Adjust", "hindsight")
rows = ((157, 245, "A9A9A9", "Evaluation\nMechanism", [[("Establish a ", {}), ("regular strategic evaluation mechanism", RB)],
                                                       [("Mechanism needs to be ", {}), ("updated", RB), (" and ", {}), ("adjusted", RB), (" according to the data", {})]]),
        (245, 335, "C0273F", "Periodic\nEvaluation", [[("Periodic evaluations", RB), (" are conducted to ", {}), ("monitor", RB), (" the progress of implementation", {})]]),
        (335, 398, "A9A9A9", "Criteria &\nDevelopment", [[("Develop evaluation criteria based on ", {}), ("market feedback", RB), (" and ", {}), ("internal performance indicators", RB)]]),
        (398, 487, "C0273F", "Necessary\nAdjustment", [[("According to the evaluation result, make some ", {}), ("necessary adjustments", RB), (" and consistently ", {}), ("collect period dates", RB), (" for analysis", {})]]))
for y0, y1, col, lab, paras in rows:
    C.rect(67, y0 + 1, 138, y1 - y0 - 2, fill=col, name="mechanism label box " + lab.split("\n")[0])
    C.text(67, y0, 138, y1 - y0, lab, 14, "FFFFFF", bold=True, name="mechanism label " + lab.split("\n")[0], spacing=0.95)
    C.rect(207, y0 + 1, 545, y1 - y0 - 2, fill="F2F2F2", name="mechanism row " + lab.split("\n")[0])
    P.bullets(211, y0 + 5, 538, y1 - y0 - 8, paras, 13.5, nm="mechanism text " + lab.split("\n")[0], char="•", marl=22, ind=18, spacing=1.0)
for x0, x1, y0, col, t in ((344, 442, 301, "BFBFBF", "Innovate"), (445, 532, 301, "C0273F", "Service"), (535, 593, 301, "BFBFBF", "Staff"), (596, 706, 301, "C0273F", "Location"),
                           (623, 746, 270, "C0273F", "Marketing")):
    C.rect(x0, y0, x1 - x0, 26, fill=col, name="tag chip " + t); C.text(x0, y0, x1 - x0, 26, t, 14, "FFFFFF", name="tag " + t)
C.line(706, 314, 720, 314, "A6A6A6", 1.25, name="tag loop"); arrowhead(C.line(720, 314, 720, 297, "A6A6A6", 1.25, name="tag loop up"))
for (xa, ya, xb, yb) in ((40, 505, 40, 200), (40, 505, 140, 505)): dash(C.line(xa, ya, xb, yb, "C0273F", 1.75, name="next period loop"), "dash")
arrowhead(dash(C.line(40, 200, 64, 200, "C0273F", 1.75, name="next period loop head"), "dash"))
for sh in s.shapes:
    if sh.name == "next period loop head": pass
C.rect(22, 286, 40, 110, fill="FFFFFF", name="next period label backing")
C.text(2, 287, 70, 108, "Next\nPeriod\nDate", 14, "A0294A", bold=True, name="next period label", spacing=1.45)
# ---- joint venture
banner(415, 490, 752, 528, "Joint venture strategy", "joint venture")
fr = s.shapes.build_freeform(C.E(415), C.E(516)); fr.add_line_segments([(C.E(15), C.E(516)), (C.E(15), C.E(785)), (C.E(752), C.E(785)), (C.E(752), C.E(528))], close=False)
f = fr.convert_to_shape(); f.name = "joint venture frame"; f.fill.background(); f.line.color.rgb = RGBColor.from_string("C0273F"); f.line.width = Pt(1.75); f.line.dash_style = 4
arrowhead(C.line(40, 760, 40, 530, "1A1A1A", 1.5, name="depth axis")); arrowhead(C.line(40, 760, 737, 760, "1A1A1A", 1.5, name="breadth axis"))
C.text(50, 534, 90, 24, "Depth", 14, "C0273F", align="l", bold=True, name="depth label"); C.text(630, 761, 100, 24, "Breadth", 14, "C0273F", align="r", bold=True, name="breadth label")
C.text(230, 534, 340, 28, "Expand the industrial chain", 16, INK, align="l", bold=True, name="expand chain")
C.text(60, 659, 300, 32, "Resource Sharing", 18, INK, align="l", bold=True, name="resource sharing")
C.text(78, 712, 40, 46, "&", 24, "C0273F", bold=True, name="ampersand")
C.text(136, 709, 320, 32, "Service Collaboration", 18, INK, align="l", bold=True, name="service collaboration")
for box, nm in (((92, 552, 232, 618), "JORU Design logo"), ((278, 588, 484, 618), "JORU hospital logo"), ((538, 552, 704, 612), "CAS North-West Star logo"),
                ((366, 632, 508, 697), "JORU Education logo"), ((550, 690, 668, 742), "Qisheng Technology logo")):
    P.logo(box, nm)
# ---- revenue waterfall
banner(787, 113, 1422, 150, "Revenue & return rate forecast", "forecast")
cats = ["2023", "2024E", "2025E", "2026E", "2027E", "2028E", "2028T"]
cum = [1.79]; incs = (0.103, 0.141, 0.155, 0.148, 0.133)
for r in incs: cum.append(round(cum[-1] * (1 + r), 3))
cum[-1] = 3.39
base = [1.6] + cum[:-1] + [1.6]; vis = [cum[0] - 1.6] + [cum[i + 1] - cum[i] for i in range(5)] + [3.39 - 1.6]
cd = CategoryChartData(); cd.categories = cats; cd.add_series("base", base); cd.add_series("Revenue", [round(v, 3) for v in vis])
F = (800, 150, 1440, 480); g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "revenue forecast waterfall"
ch = g.chart; ch.has_legend = False; ch.font.name = "Arial"; ch.font.size = Pt(14); ch.font.color.rgb = RGBColor.from_string(INK)
va = ch.value_axis; va.minimum_scale = 1.6; va.maximum_scale = 3.6; va.visible = False; va.has_major_gridlines = False
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("404040"); ca.major_tick_mark = XL_TICK_MARK.NONE
pl = ch.plots[0]; pl.gap_width = 12; pl.overlap = 100
pl.series[0].format.fill.background(); pl.series[0].format.line.fill.background()
sr = pl.series[1]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(BR)
labels = ["1.79t", "+10.3%", "+14.1%", "+15.5%", "+14.8%", "+13.3%", "3.39t"]
for i, t in enumerate(labels):
    dl = sr.points[i].data_label; tf = dl.text_frame; tf.text = t
    r = tf.paragraphs[0].runs[0]; r.font.size = Pt(14 if i in (0, 6) else 12.5); r.font.bold = i in (0, 6)
    r.font.color.rgb = RGBColor.from_string("C0273F" if i in (0, 6) else "FFFFFF")
    dl.position = XL_LABEL_POSITION.INSIDE_BASE if i in (0, 6) else XL_LABEL_POSITION.CENTER
manual(ch, (830, 163, 1432, 439), F)
# end labels sit above their bars: written as text boxes (the chart's own label positions for stacked columns are inside only)
for i in (0, 6):
    d = sr.points[i].data_label; d.has_text_frame = False
    lbls = sr.data_labels._element if False else None
ser_x = sr._element; dls = ser_x.find(CN + "dLbls")
for d in list(dls.findall(CN + "dLbl")):
    if d.find(CN + "idx").get("val") in ("0", "6"): dls.remove(d)
for i in ("0", "6"):
    d = etree.Element(CN + "dLbl"); etree.SubElement(d, CN + "idx").set("val", i); etree.SubElement(d, CN + "delete").set("val", "1"); dls.insert(0, d)
PX = lambda v: 439 - (v - 1.6) * 138
cw = (1432 - 830) / 7
C.ctext(830 + cw * 0.5, PX(1.79) - 14, "1.79t", 14, "C0273F", w=80, h=22, bold=True, name="waterfall start label")
C.ctext(830 + cw * 6.5, PX(3.39) - 14, "3.39t", 14, "C0273F", w=80, h=22, bold=True, name="waterfall total label")
for i in (0, 6):
    cx = 830 + cw * (i + 0.5)
    for dy in (0, 6): C.line(cx - 34, 433 - dy + 6, cx + 34, 425 - dy + 6, "FFFFFF", 2.0, name="axis break")
C.text(845, 156, 300, 50, "Picture 8: Predicted revenue of\nJORU in the future 5 years", 13.5, "A6A6A6", align="l", anchor="t", name="waterfall title", spacing=1.0)
C.text(843, 218, 300, 140, [[("- Under our expansion", {})], [("strategy, the revenue will", {})], [("double", RB), (" in the next", {})], [("5 years.", {})]], 16, INK, align="l", anchor="t", name="waterfall takeaway", spacing=1.25)
C.text(1120, 377, 220, 46, "Note: t=trillion,\nE=Estimate, T=Total", 13.5, "A6A6A6", align="l", anchor="t", name="waterfall note", spacing=1.0)
# ---- EBIT combo
C.ctext(1097, 491, "Picture 9: Predicted EBIT of JORU in the future 5 years", 13.5, "A6A6A6", w=600, h=24, name="EBIT title")
yrs = ["2024E", "2025E", "2026E", "2027E", "2028E"]; ebit = (1.19, 1.34, 1.55, 1.79, 2.0); yoy = (0.081, 0.129, 0.159, 0.150, 0.141)
cd = CategoryChartData(); cd.categories = yrs; cd.add_series("EBIT", ebit)
F = (800, 505, 1470, 790); g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "EBIT and YOY chart"
ch = g.chart; ch.has_legend = False; ch.font.name = "Arial"; ch.font.size = Pt(14); ch.font.color.rgb = RGBColor.from_string(INK)
pl = ch.plots[0]; pl.gap_width = 82; sr = pl.series[0]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(BR)
pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = '0.##"t"'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.bold = True; dl.font.size = Pt(14)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = (757 - 522) / 95; va.major_unit = 0.5; va.has_major_gridlines = False
va.tick_label_position = XL_TICK_LABEL_POSITION.NONE; va.major_tick_mark = XL_TICK_MARK.OUTSIDE; va.format.line.color.rgb = RGBColor.from_string("404040")
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("404040"); ca.major_tick_mark = XL_TICK_MARK.NONE
cs = ch._chartSpace; pa = cs.find(".//" + CN + "plotArea"); bar = pa.find(CN + "barChart"); cax = cs.find(".//" + CN + "catAx"); vax = cs.find(".//" + CN + "valAx")
lc = etree.Element(CN + "lineChart"); bar.addnext(lc)
etree.SubElement(lc, CN + "grouping").set("val", "standard"); etree.SubElement(lc, CN + "varyColors").set("val", "0")
ser = etree.SubElement(lc, CN + "ser"); etree.SubElement(ser, CN + "idx").set("val", "1"); etree.SubElement(ser, CN + "order").set("val", "1")
tx = etree.SubElement(ser, CN + "tx"); etree.SubElement(tx, CN + "v").text = "YOY"
sp = etree.SubElement(ser, CN + "spPr"); ln = etree.SubElement(sp, T.A + "ln"); ln.set("w", "31750"); sf = etree.SubElement(ln, T.A + "solidFill"); etree.SubElement(sf, T.A + "srgbClr").set("val", "BFBFBF")
mk = etree.SubElement(ser, CN + "marker"); etree.SubElement(mk, CN + "symbol").set("val", "none")
cat = etree.SubElement(ser, CN + "cat"); sl = etree.SubElement(cat, CN + "strLit"); etree.SubElement(sl, CN + "ptCount").set("val", "5")
for i, y in enumerate(yrs): pt = etree.SubElement(sl, CN + "pt"); pt.set("idx", str(i)); etree.SubElement(pt, CN + "v").text = y
val = etree.SubElement(ser, CN + "val"); nl = etree.SubElement(val, CN + "numLit"); etree.SubElement(nl, CN + "formatCode").text = "0%"; etree.SubElement(nl, CN + "ptCount").set("val", "5")
for i, r in enumerate(yoy): pt = etree.SubElement(nl, CN + "pt"); pt.set("idx", str(i)); etree.SubElement(pt, CN + "v").text = str(r)
etree.SubElement(ser, CN + "smooth").set("val", "0"); etree.SubElement(lc, CN + "marker").set("val", "1")
etree.SubElement(lc, CN + "axId").set("val", "900011"); etree.SubElement(lc, CN + "axId").set("val", "900012")
cax2 = etree.fromstring(etree.tostring(cax)); cax2.find(CN + "axId").set("val", "900011"); cax2.find(CN + "crossAx").set("val", "900012"); cax2.find(CN + "delete").set("val", "1")
vax2 = etree.fromstring(etree.tostring(vax)); vax2.find(CN + "axId").set("val", "900012"); vax2.find(CN + "crossAx").set("val", "900011"); vax2.find(CN + "axPos").set("val", "r")
cr = vax2.find(CN + "crosses"); cr.set("val", "max")
sc = vax2.find(CN + "scaling"); sc.find(CN + "max").set("val", "%.4f" % ((757 - 522) / 13.87 / 100)); sc.find(CN + "min").set("val", "0")
vax2.find(CN + "majorUnit").set("val", "0.05")
nf = vax2.find(CN + "numFmt")
if nf is None: nf = etree.Element(CN + "numFmt"); vax2.find(CN + "axPos").addnext(nf)
nf.set("formatCode", '0%;;"0"'); nf.set("sourceLinked", "0")
tlp = vax2.find(CN + "tickLblPos"); tlp.set("val", "nextTo")
last = pa.findall(CN + "valAx")[-1]; last.addnext(cax2); cax2.addnext(vax2)
manual(ch, (816, 522, 1398, 757), F)
C.line(843, 537, 869, 537, "BFBFBF", 3.0, name="legend key YOY"); C.text(877, 525, 80, 24, "YOY", 14, INK, align="l", name="legend YOY")
C.rect(843, 556, 26, 22, fill=BR, name="legend key EBIT"); C.text(877, 555, 80, 24, "EBIT", 14, INK, align="l", name="legend EBIT")
P.footer("Source: CVCJ-A Analysis", "10")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_cvcj12.py). Waterfall and EBIT values from the original's labels; YOY measured from its line. The original's YOY line runs above its own 15% axis top; the axis now reaches 17% so it fits. Growth labels all carry a + sign (the original mixed them)."
prs.save(out)
