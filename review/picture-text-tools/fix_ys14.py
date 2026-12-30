"""fix_ys14.py in.pptx out.pptx n14_native.png crops/ : YESS slide 14 (financial forecast) redrawn natively.
The rebuilt slide was a page snapshot under OCR text: a doubled '500' and '463' on the revenue chart, the EBIT lines
traced with gaps and a broken axis, the 'Risk & Mitigation' header and the gantt bars smeared. Now native: title, four
red-headed panels, a native revenue column chart (Yiyuan 248/278/309/371/463, Suiyuan 163/162/170/240/241, Heyu
0/0/64/245/352 Mn RMB, the original's labels), a native smoothed EBIT-margin line chart (values read from the
original curves at FY2-FY6), the execution gantt with gradient bars and the risk matrix with its mitigation list."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_TICK_MARK
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[13]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
INK, RD, C1, C2, C3 = "262626", "C8102E", "D23D50", "E8939E", "F4C2CB"
B = {"b": True}; R = {"color": "D0304A"}
def grad(sh, stops, ang=0):
    spPr = sh._element.spPr; [spPr.remove(e) for e in spPr.findall(T.A + "noFill") + spPr.findall(T.A + "solidFill")]
    gf = etree.Element(T.A + "gradFill"); gl = etree.SubElement(gf, T.A + "gsLst")
    for pos, col in stops:
        gs = etree.SubElement(gl, T.A + "gs"); gs.set("pos", str(pos)); etree.SubElement(gs, T.A + "srgbClr").set("val", col)
    etree.SubElement(gf, T.A + "lin").set("ang", str(ang * 60000)); spPr.find(T.A + "prstGeom").addnext(gf); return sh
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def manual(ch, box, F):
    pa = ch._chartSpace.find(".//" + CN + "plotArea"); lay = pa.find(CN + "layout")
    if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
    fw, fh = F[2] - F[0], F[3] - F[1]
    for t, v in zip("xywh", ((box[0] - F[0]) / fw, (box[1] - F[1]) / fh, (box[2] - box[0]) / fw, (box[3] - box[1]) / fh)): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
C.text(46, 6, 1400, 94, [[("Financial Forecast: ", {"color": "C0273F"}), ("Under “3+1” strategy, Vanke is expected to achieve 2.5x revenue", {})],
       "growth after overcoming the unavoidable initial heavy asset investments"], 24, INK, align="l", name="title", spacing=0.98)
C.rect(0, 104, 1437, 3, fill="C8102E", name="title rule")
for x0, y0, x1, y1, t in ((37, 120, 733, 480, "Vanke Revenue Forecast"), (752, 120, 1437, 480, "Single Shop EBIT Margin Forecast"),
                          (37, 500, 733, 783, "Execution Schedule"), (752, 500, 1437, 783, "Risk & Mitigation")):
    C.rect(x0, y0, x1 - x0, y1 - y0, line="F2C6CD", lw=1.5, name=t + " panel")
    grad(C.rect(x0, y0, x1 - x0, 42, name=t + " header"), ((0, "D04558"), (100000, "B61C1C")))
    C.text(x0, y0, x1 - x0, 42, t, 17, "FFFFFF", bold=True, name=t + " header text")
# ---- revenue chart
italic(C.text(60, 172, 650, 30, [[("Revenue Forecast for 3 Brand Lines Overall (Mn RMB)", B)]], 15, INK, name="revenue subtitle"))
cd = CategoryChartData(); cd.categories = ["2024", "2025", "2026", "2027", "2028"]
for n, v in (("Yiyuan", (248, 278, 309, 371, 463)), ("Suiyuan", (163, 162, 170, 240, 241)), ("Heyu", (0, 0, 64, 245, 352))): cd.add_series(n, v)
F = (45, 205, 725, 475); g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "revenue forecast chart"
ch = g.chart; ch.font.name = "Arial"; ch.font.size = Pt(13); ch.font.color.rgb = RGBColor.from_string("404040")
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 500; va.major_unit = 100; va.has_major_gridlines = False; va.format.line.fill.background(); va.major_tick_mark = XL_TICK_MARK.NONE
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("A6A6A6"); ca.major_tick_mark = XL_TICK_MARK.NONE
pl = ch.plots[0]; pl.gap_width = 60; pl.overlap = 0; pl.has_data_labels = True; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.size = Pt(12.5)
for sr, col in zip(pl.series, (C1, C2, C3)): sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(col)
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(14.5)
manual(ch, (95, 222, 690, 441), F)
lg = ch._chartSpace.find(".//" + CN + "legend"); lay = etree.SubElement(lg, CN + "layout"); lg.find(CN + "legendPos").addnext(lay)
ml = etree.SubElement(lay, CN + "manualLayout")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", ((112 - F[0]) / 680, (212 - F[1]) / 270, 360 / 680, 34 / 270)): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
# ---- EBIT margin chart
italic(C.text(780, 172, 640, 30, [[("EBIT Margin Forecast per shop for 3 Brand Lines (%)", B)]], 15, INK, name="EBIT subtitle"))
cd = CategoryChartData(); cd.categories = ["FY2", "FY3", "FY4", "FY5", "FY6"]
for n, v in (("Yiyuan", (0, -10, 44, 54.5, 54.5)), ("Suiyuan", (0, 21, 40, 34.5, 37)), ("Heyu", (0, -4.5, 21.5, 34, 36))): cd.add_series(n, v)
F = (760, 205, 1432, 475); g = s.shapes.add_chart(XL_CHART_TYPE.LINE, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "EBIT margin forecast chart"
ch = g.chart; ch.font.name = "Arial"; ch.font.size = Pt(13); ch.font.color.rgb = RGBColor.from_string("404040")
va = ch.value_axis; va.minimum_scale = -20; va.maximum_scale = 60; va.major_unit = 10; va.has_major_gridlines = False; va.format.line.color.rgb = RGBColor.from_string("404040")
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("404040"); ca.major_tick_mark = XL_TICK_MARK.NONE
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
for sr, col in zip(ch.plots[0].series, (RD, "E07A8A", "F2B8C3")):
    sr.smooth = True; sr.format.line.color.rgb = RGBColor.from_string(col); sr.format.line.width = Pt(2.25)
    from pptx.enum.chart import XL_MARKER_STYLE; sr.marker.style = XL_MARKER_STYLE.NONE
vx = ch._chartSpace.find(".//" + CN + "valAx"); cb = vx.find(CN + "crossBetween")
if cb is None:
    cb = etree.Element(CN + "crossBetween"); (vx.find(CN + "crosses") if vx.find(CN + "crosses") is not None else vx.find(CN + "crossAx")).addnext(cb)
cb.set("val", "midCat")
ch.has_legend = False
manual(ch, (818, 226, 1400, 441), F)
for x, col, nm in ((830, RD, "Yiyuan"), (943, "E07A8A", "Suiyuan"), (1068, "F2B8C3", "Heyu")):
    C.line(x, 228, x + 28, 228, col, 3.0, name="EBIT legend key " + nm); C.text(x + 34, 216, 100, 24, nm, 14.5, "404040", align="l", name="EBIT legend " + nm)
# ---- execution schedule
for i, t in enumerate(("2024", "2026", "2028", "......", "2034")):
    italic(C.ctext(305 + i * 97.5, 570, t, 15, "BFBFBF", w=90, h=24, name="schedule year " + t))
C.line(37, 587, 733, 587, "F2C6CD", 1.0, name="schedule header rule")
for y0, x0, x1, stops in ((600, 310, 733, ((0, "FBE4E8"), (100000, "D72A38"))), (640, 355, 733, ((0, "FBE4E8"), (100000, "D72437"))),
                          (676, 473, 605, ((0, "FBE4E8"), (100000, "CB262C"))), (712, 355, 655, ((0, "D96C7C"), (100000, "D31E2F"))), (748, 310, 733, ((0, "FBE4E8"), (100000, "D12639")))):
    grad(C.rect(x0, y0, x1 - x0, 27 if y0 in (600, 748) else 23, name="schedule bar"), stops)
C.text(49, 599, 260, 28, "Brand Lines Expansion", 14.5, "C0273F", align="l", bold=True, name="schedule brand lines")
for cy, it in ((651, "Yiyuan Expansion"), (687, "Suiyuan Expansion"), (723, "Heyu Renovation")):
    tb = C.text(49, cy - 13, 260, 26, it, 14.5, INK, align="l", name="schedule item " + it)
    pPr = tb.text_frame.paragraphs[0]._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(20)))); pPr.set("indent", str(-int(C.E(20))))
    bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
C.text(49, 747, 260, 28, "Insurance Cooperation", 14.5, "C0273F", align="l", bold=True, name="schedule insurance")
# ---- risk matrix
italic(C.text(866, 554, 110, 24, "Likelihood", 13.5, "F0A3B0", name="likelihood label"))
etree.SubElement(C.line(865, 566, 795, 566, "F0A3B0", 1.0, name="likelihood arrow")._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="sm", len="sm")
C.line(975, 566, 1045, 566, "F0A3B0", 1.0, name="likelihood line")
tb = italic(C.text(775 - 45, 658, 90, 24, "Severity", 13.5, "F0A3B0", name="severity label", wrap=False)); tb.rotation = 270
etree.SubElement(C.line(777, 625, 777, 582, "F0A3B0", 1.0, name="severity arrow")._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="sm", len="sm")
C.line(777, 712, 777, 762, "F0A3B0", 1.0, name="severity line")
C.rect(793, 582, 255, 183, line="D9304A", lw=1.25, name="risk matrix frame")
C.line(793, 673, 1048, 673, "F6BED1", 1.0, name="risk matrix row rule"); C.line(920, 582, 920, 673, "F6BED1", 1.0, name="risk matrix column rule")
C.line(1048, 582, 1048, 765, "D9304A", 1.25, name="risk matrix edge")
def num(cx, cy, n): C.rect(cx - 10, cy - 10, 20, 20, fill="D9304A", shape=MSO_SHAPE.OVAL, name="risk number " + n); C.text(cx - 10, cy - 10, 20, 20, n, 11, "FFFFFF", bold=True, name="risk number text " + n)
num(807, 595, "1"); C.text(805, 608, 115, 56, "Intensifying\nmarket\ncompetition", 11.5, INK, align="l", anchor="t", name="risk 1", spacing=0.95)
num(955, 593, "2"); C.text(920, 603, 118, 56, "Land use\nrestriction\npolicy change", 11.5, INK, align="r", anchor="t", name="risk 2", spacing=0.95)
num(828, 683, "3"); C.text(843, 681, 200, 40, "Weaker than expected\noccupancy rates", 11.5, INK, align="l", anchor="t", name="risk 3", spacing=0.95)
num(813, 728, "4"); C.text(823, 736, 220, 20, "Low consumer confidence", 11.5, INK, align="l", anchor="t", name="risk 4")
italic(C.ctext(1215, 563, "Mitigation", 14, "C0273F", w=200, h=24, bold=True, name="mitigation header"))
C.rect(1056, 580, 361, 186, line="D9304A", lw=1.25, name="mitigation frame")
for cy, n, runs in ((602, "1", [("Adjusting expansion and marketing strategies to increase Vanke’s visibility", {})]),
                    (650, "2", [("Leverage SOE to negotiate", R), (" with the Gov., ", {}), ("Optimize", R), (" land use way", {})]),
                    (696, "3", [("Establish mechanisms to ", {}), ("monitor execution & evaluate performance", R)]),
                    (742, "4", [("Offering ", {}), ("more flexible payment options", R), (" to lower the ", {}), ("initial financial barrier", R)])):
    num(1075, cy, n); C.text(1093, cy - 21, 322, 42, [runs], 11.5, INK, align="l", name="mitigation " + n, spacing=0.92)
C.line(0, 797, 1437, 797, "E6E6E6", 1.0, name="footer rule")
italic(C.text(46, 803, 800, 20, "Source: Deloitte Consulting, CR Land, Lit Research, yess Analysis", 11, "8C8C8C", align="l", name="source"))
C.text(1400, 803, 36, 20, "12", 9, "A6A6A6", align="r", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_ys14.py). EBIT-margin values read from the original's curves at FY2-FY6 (it prints none)."
prs.save(out)
