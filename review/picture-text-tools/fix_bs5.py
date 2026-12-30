"""fix_bs5.py in.pptx out.pptx n5_native.png crops/ : BSTORM slide 5 (DAJIA consumer analysis) redrawn natively.
The rebuilt slide was a page snapshot under OCR text ('Wealthy?', 'Live alone' half erased, wrong sizes). Now native
title, three column headers, the target pyramid with its axis, three consumer rows (photos are crops of the original
with the baked white text inpainted, the text native on top), the need panels with a native 2x2 matrix and a native
bar chart, the three KPC boxes and the footer. The black scroll bar over the original screenshot's source line is
not copied."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from lxml import etree
sys.path.insert(0, "/tmp/bs/tools"); from bs_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[4]; P = Page(prs, s, native, crops); C = P.C
def R(t): return (t, {"color": TR, "b": True})
B = {"b": True}
C.text(53, 8, 1380, 96, [[("Consumer Analysis: ", B), ("DAJIA is recommended to prioritize active senior and", {})],
       "middle-aged groups while capturing 3 KPCs addressing main concerns"], 25.5, "000000", align="l", name="title", spacing=0.95)
for cx, x0, x1, t in ((348, 35, 662, "DAJIA’s Typical Consumer Portfolio"), (961, 705, 1206, "Consumer Need Analysis"), (1326, 1223, 1428, "KPCs")):
    C.ctext(cx, 140, t, 16, "000000", w=x1 - x0 + 40, h=30, bold=True, name="column header " + t)
    C.line(x0, 158, x1, 158, "404040", 1.25, name="column header rule")
# ---- pyramid and target axis
C.line(159, 165, 68, 661, "404040", 1.0, name="pyramid left"); C.line(159, 165, 252, 661, "404040", 1.0, name="pyramid right")
C.line(68, 661, 252, 661, "404040", 1.0, name="pyramid base")
for y in (324, 492):
    xl = 159 - (y - 165) * 91 / 496; C.line(xl, y, 663, y, "D9D9D9", 1.0, name="row divider")
C.rect(140, 497, 39, 120, fill="E9A4AE", name="pyramid arrow stem")
C.poly([(123, 615), (196, 615), (159.5, 655)], "D9707F", name="pyramid arrow head")
C.text(80, 532, 170, 104, [[("Increasing", {})], [("WTP¹", {})], [("& Population", {})], [("Size", {})]], 14.5, INK, name="pyramid text", spacing=0.98)
C.line(44, 165, 44, 661, "404040", 1.0, name="target axis")
for y in (165, 482, 661): C.rect(41, y - 3, 6, 6, fill="404040", shape=MSO_SHAPE.OVAL, name="target axis dot")
P.rot(44, 323, 150, 24, "Current Target", 14.5, INK, name="current target label", fill="FFFFFF")
P.rot(44, 576, 130, 24, "Future Target", 14.5, "595959", name="future target label", fill="FFFFFF")
# ---- consumer rows
C.rect(253, 324, 410, 337, line="C0392B", lw=1.25, name="target rows frame")
C.poly([(648, 322), (670, 322), (659, 308)], "D9363E", name="frame arrow up"); C.poly([(648, 326), (670, 326), (659, 340)], "D9363E", name="frame arrow down")
rows = ((168, 314, ["Partially/", "Fully", "Dependent", "Senior"], ["Aged 70+", "Live alone", "City tier 1-2", [R("End-user of care service")]]),
        (336, 482, ["Active", "Senior"], ["Aged 60-69", "Live with spouses", "City tier 1-1.5", [R("Buyer and user of care service")]]),
        (505, 651, ["Wealthy²", "Middle-", "aged", "People"], ["Aged 40-59", "City tier 1-2", [R("Children of the target customer")], [R("Future buyer")]]))
for i, (y0, y1, ptxt, items) in enumerate(rows):
    P.picture(P.detext((268, y0, 415, y1)), (268, y0, 415, y1), "consumer photo %d (crop of the original, text removed)" % (i + 1))
    C.text(272, y0, 139, y1 - y0, ptxt, 15, "FFFFFF", name="consumer photo label %d" % (i + 1), spacing=0.95)
    P.bullets(449, y0 + 13, 214, y1 - y0, items, 14.5, nm="consumer row %d bullets" % (i + 1), spacing=0.92,
              bucol=[TR if isinstance(it, list) else INK for it in items])
C.rect(41, 676, 621, 86, line="D9D9D9", lw=1.0, name="takeaway frame")
P.bullets(60, 684, 615, 80, [[R("Active seniors"), (" (83% of the aging population) with higher WTP, should be ", {}), R("prioritized"), (" by DAJIA", {})],
          [R("Cultivating the future target group"), (" is also needed", {})]], 14, nm="takeaway bullets", bucol=TR, marl=36, ind=36, spacing=0.95)
# ---- needs
for y0, y1 in ((169, 311), (327, 598), (611, 766)): C.rect(712, y0, 494, y1 - y0, fill=PANEL, name="need panel")
C.text(748, 186, 450, 120, [[("The two strategic focus groups want:", {})], [("        45%", B), (" Travel", B), (" whenever they wish", {})],
       [("        44%", B), (" Their ", {}), ("children’s visit", B)], [("        32%", B), (" Easy access to ", {}), ("hospitals", B)]], 14.5, INK, align="l", anchor="t", name="focus group wants", spacing=1.05)
C.text(748, 337, 450, 54, [[("The top 4 most important service needs are", {})], [("not well satisfied", B)]], 14.5, INK, align="l", anchor="t", name="service needs heading", spacing=0.98)
for (x0, y0, fill, lab, lx, al, col) in ((760, 404, "B7212D", "• Daily Care", 805, "l", "FFFFFF"), (956, 404, "E59AA2", "• Medical Care", 963, "l", "FCECEE"),
                                         (760, 485, "E59AA2", "Entertainment •", 760, "r", "FCECEE"), (956, 485, "B0B0B0", "• Social Events", 1006, "l", "F7F7F7")):
    C.rect(x0, y0, 187, 72, fill=fill, name="need cell " + lab.strip("• "))
    tb = C.text(lx, y0 + (14 if lab in ("• Daily Care", "• Medical Care") else (4 if lab.startswith("Ent") else 36)), 180, 22, lab, 10.5, col, align=al, name="need label " + lab.strip("• "))
for x1, y1, x2, y2, nm in ((753, 561, 753, 394, "importance axis"), (753, 561, 1152, 561, "satisfaction axis")):
    ln = C.line(x1, y1, x2, y2, "000000", 1.25, name=nm); etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "tailEnd", type="triangle", w="sm", len="sm")
P.rot(740, 478, 170, 18, [[("Low  ", {"size": 10}), ("Importance", {"b": True}), ("  High", {"size": 10})]], 11.5, INK, name="importance label")
C.text(764, 566, 60, 20, "Low", 11, INK, align="l", name="satisfaction low"); C.ctext(954, 576, "Satisfaction", 11.5, INK, w=150, h=20, bold=True, name="satisfaction label")
C.text(1100, 566, 52, 20, "High", 11, INK, align="r", name="satisfaction high")
C.rect(1168, 418, 21, 140, fill="C9A3A8", name="strategic value stem")
C.poly([(1159, 420), (1198, 420), (1178.5, 392)], "C0202E", name="strategic value head")
P.rot(1178.5, 488, 130, 20, "Strategic Value", 10.5, INK, name="strategic value label")
C.text(748, 621, 450, 54, [[("Nearly 30% of seniors choose care center", {})], [("based on ", {}), ("brand and word of mouth", B)]], 14.5, INK, align="l", anchor="t", name="brand heading", spacing=0.98)
cd = CategoryChartData(); cd.categories = ["Brand Reputation", "Word of Mouth"]; cd.add_series("Share of seniors", (0.29, 0.27))
X0, Y0, X1, Y1 = 735, 688, 1203, 758
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, C.E(X0), C.E(Y0), C.E(X1 - X0), C.E(Y1 - Y0), cd); gf.name = "brand and word of mouth bar chart"
ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(11.5); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor.from_string(INK)
ca = ch.category_axis; ca.reverse_order = True; ca.format.line.color.rgb = RGBColor.from_string("A6A6A6"); ca.has_major_gridlines = False
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = 0.29 / 244 * 255
pl = ch.plots[0]; pl.gap_width = 75; pl.has_data_labels = True; dl = pl.data_labels; dl.number_format = "0%"; dl.number_format_is_linked = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(11.5)
bp = dl._element.find(".//" + T.A + "bodyPr"); bp.set("wrap", "none"); bp.set("rot", "0")
sr = pl.series[0]
for i, col in enumerate(("E9A4AE", "B4B4B4")):
    pt = sr.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(col)
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
pa = ch._chartSpace.find(".//" + CN + "plotArea"); lay = pa.find(CN + "layout")
if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
for c_ in list(lay): lay.remove(c_)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", ((896 - X0) / (X1 - X0), 2 / (Y1 - Y0), 255 / (X1 - X0), 66 / (Y1 - Y0))): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
# ---- KPCs
for y0, head, body in ((168, "Location", "Close to children\nand hospitals\nor along popular\ntourist routes"), (373, "Service", "Provides high-\nquality, needs-\noriented services"),
                       (578, "Brand", "Has high\nrecognition and is\nrecommended by\nword of mouth")):
    C.rect(1223, y0, 205, 190, fill=RED, name="KPC box " + head)
    C.ctext(1325.5, y0 + 37, head, 17, "FFFFFF", w=200, h=30, bold=True, name="KPC title " + head)
    C.text(1226, y0 + 57, 199, 110, body, 14.5, "FCE4E6", anchor="t", name="KPC text " + head, spacing=0.98)
P.footer("5", "Source: Expert Interview, Customer Interview, National Bureau of Statistics of China, DAJIA Insurance Group, NielsenIQ, BSTORM Analysis",
         "Notes: 1. WTP means willingness to pay; 2. Wealthy people are defined as those having household investable assets of more than 6 Mn RMB")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bs5.py). Photos are crops of the original with their baked text removed. The original is a screenshot with a black scroll bar over the source line; that bar is not copied."
prs.save(out)
