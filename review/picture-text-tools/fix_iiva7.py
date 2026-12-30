"""fix_iiva7.py in.pptx out.pptx n7.png crops/ : IIVA slide 7 (fragmented non-cola carbonates market) redrawn natively.
The original slide is one picture (2188 x 1232); the rebuild kept it under OCR text: the share bars' values at 6 pt
over stray 'J 8 3' glyphs, 'Price F per bottle', the price-axis ticks recoloured, 'Mingren' over its own dot. Now
native: title, both grey headers, the price x sales scatter (axes 0-25 bn yuan and 0-12 yuan; every dot placed from
the original, with-sugar dots white, leader lines and labels), the 4-6 yuan band, the implication box, the entry
timeline (brand logos and bottle shots are one crop of the original, years and arrow native), a native 100% bar
chart of Genki's share (85/15 in 2018, 41/59 in 2021) with the -44% bracket, the call-out banner and notes."""
import sys, numpy as np, cv2
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[6]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RD, DRD, HD = "1A1A1A", "D12A1F", "A12415", "BF2A1A"
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(img, b, nm):
    p = "%s/%s.png" % (crops, nm.split(" (")[0].replace(" ", "_")); img.save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm; return sh
def dash(ln, k="dash"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", k); return ln
def arrowhead(ln, end="tailEnd", w="med"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + end, type="triangle", w=w, len=w); return ln
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
C.text(18, 8, 1440, 96, ["Genki’s leading position is threatened as the market is becoming increasingly", "fragmented with more products entering"], 26, INK, align="l", name="title", spacing=0.98)
C.rect(18, 107, 1453, 2.5, fill="C00000", name="title rule")
dash(C.line(666, 128, 666, 778, "A6A6A6", 1.25, name="column divider"))
for x0, x1, t in ((28, 631, "Non-cola carbonates competitive landscape"), (696, 1426, "The fragmented market trend in the short term")):
    C.rect(x0, 128, x1 - x0, 44, fill="EFEDEF", name=t + " header"); C.text(x0, 128, x1 - x0, 44, t, 16.5, HD, bold=True, name=t + " header text")
# ---- scatter
X = lambda v: 80 + v * 21.8; Y = lambda v: 699 - v * 41.67
C.rect(X(0), Y(6), X(25) - X(0), Y(4) - Y(6), fill="EFEDEF", name="4-6 yuan band")
for v in (6, 4): dash(C.line(X(0), Y(v), X(25), Y(v), "404040", 1.25, name="band edge %d" % v), "dash")
C.line(X(0), Y(12) - 2, X(0), Y(0), "404040", 1.0, name="price axis"); C.line(X(0), Y(0), X(25), Y(0), "404040", 1.0, name="sales axis")
for v in range(13):
    C.line(X(0) - 5, Y(v), X(0), Y(v), "404040", 1.0, name="price tick"); C.text(36, Y(v) - 11, 30, 22, str(v), 13, INK, align="r", name="price tick label %d" % v)
for v in range(0, 26, 5):
    C.line(X(v), Y(0), X(v), Y(0) + 5, "404040", 1.0, name="sales tick"); C.ctext(X(v), 721, str(v), 13, INK, w=40, h=22, name="sales tick label %d" % v)
C.text(89, 205, 260, 26, "Price per bottle (yuan)", 14, INK, align="l", name="price axis title")
C.text(330, 666, 300, 26, "China 2021 Sales (bn yuan)", 14, INK, align="r", name="sales axis title")
for y, fill, line, t in ((203, "F2F2F2", "F2F2F2", "With sugar"), (230, RD, RD, "Without sugar")):
    C.rect(481, y - 9, 18, 18, fill=fill, line=line, lw=0.75, shape=MSO_SHAPE.OVAL, name="legend dot " + t); C.text(509, y - 11, 130, 22, t, 12.5, INK, align="l", name="legend " + t)
# leader lines first, dots on top
for (xa, ya, xb, yb) in ((106, 383, 102, 462), (143, 432, 119, 463), (197, 402, 192, 408), (170, 430, 130, 465), (222, 452, 135, 468), (233, 487, 153, 472),
                         (178, 553, 187, 553), (95, 545, 245, 628), (562, 553, 616, 543)):
    C.line(xa, ya, xb, yb, INK, 0.75, name="label leader")
for (x, y, col, nm) in ((89, 240, RD, "Perrier"), (102.3, 470, RD, "Bubly"), (113.3, 470, RD, "Soda bubble water"), (124.3, 470, RD, "AHHA"), (146, 470, RD, "Heytea bottle"),
                        (215, 470, RD, "Genki"), (89, 491, RD, "Watson Soda"), (211, 532, RD, "Mingren"), (89, 541, RD, "Sprite (without sugar)"),
                        (167, 553, "EDEDED", "Seven Up"), (178, 573, "EDEDED", "Meranda"), (623, 541, "EDEDED", "Sprite (with sugar)")):
    C.rect(x - 8, y - 8, 16, 16, fill=col, line="FFFFFF" if col == RD else "E0E0E0", lw=0.5, shape=MSO_SHAPE.OVAL, name="brand dot " + nm)
for t, x, y, col in (("Perrier", 104, 229, INK), ("Bubly", 84, 361, INK), ("AHHA", 187, 379, INK), ("Soda bubble water", 75, 407, INK), ("Heytea bottle", 222, 425, INK),
                     ("Genki", 229, 458, RD), ("Schweppes", 234, 485, INK), ("Watson Soda", 88, 495, INK), ("Seven Up", 191, 541, INK), ("Meranda", 192, 563, INK),
                     ("Sprite (with sugar)", 438, 552, INK), ("Sprite (without sugar)", 188, 628, INK)):
    sz = 12 if t == "Perrier" else 12.5
    if t == "Heytea bottle": C.rect(x - 1, y + 3, 110, 17, fill="FFFFFF", name="Heytea label ground")
    if t == "Soda bubble water": C.rect(x + 1, y + 3, 150, 17, fill="FFFFFF", name="Soda bubble water label ground")
    C.text(x, y, 200, 22, t, sz, col, align="l", name="brand label " + t)
C.rect(127, 520, 74, 22, fill="EFEDEF", name="Mingren label ground"); C.text(129, 520, 74, 22, "Mingren", 12.5, INK, align="l", name="brand label Mingren")
C.rect(343, 269, 281, 138, fill="FFFFFF", line=DRD, lw=1.0, dash="sysDot", name="implication box")
C.rect(343, 269, 281, 42, fill="95150A", name="implication header"); C.text(343, 269, 281, 42, "Implication", 18, "FFFFFF", name="implication header text")
C.text(343, 315, 281, 88, "Fierce Competition\nwithin 4-6 price range", 16.5, INK, bold=True, name="implication text", spacing=1.1)
C.poly([(468, 437), (484, 421), (500, 437), (494, 437), (484, 427), (474, 437)], "B4B4B4", name="implication pointer")
italic(C.text(40, 737, 610, 46, "Note: Because Bubly was released 2021.8, we doubled its sales in H2 to\nindicate pro-forma 2021 sales in total.", 11.5, INK, align="l", anchor="t", name="scatter note", spacing=1.0))
# ---- right: section 1
def badge(y, n, t):
    C.rect(697, y - 14, 32, 30, fill="B31F10", name="section %s badge" % n); C.text(697, y - 14, 32, 30, n, 16, "FFFFFF", bold=True, name="section %s number" % n)
    C.text(742, y - 15, 682, 30, t, 13.5, INK, align="l", bold=True, name="section %s heading" % n); C.line(697, y + 16, 1426, y + 16, "C00000", 1.5, name="section %s rule" % n)
badge(201, "1", "More sugar-free carbonates are entering after Genki’s launch…")
arrowhead(C.line(840, 253, 1380, 253, "BFBFBF", 4.0, name="timeline arrow"))
for cx, yv in ((888, "2018"), (1029, "2019"), (1174, "2020"), (1313, "2021")):
    C.ctext(cx, 236, yv, 13.5, INK, w=70, h=22, name="timeline year " + yv); C.poly([(cx - 5, 250), (cx + 5, 250), (cx, 260)], "595959", name="timeline marker")
TB = (700, 266, 1385, 472); im = np.array(ncrop(TB)); pic(Image.fromarray(im), TB, "brand logos and bottle shots by year (crop of the original)")
# ---- section 2
badge(505, "2", "…and Genki’s market share has been nibbled away since then")
C.text(752, 540, 580, 28, "Genki’s share in the non-cola sugar-free carbonates market", 13.5, INK, align="l", name="share chart title")
cd = CategoryChartData(); cd.categories = ["2018", "2021"]; cd.add_series("Genki", (0.85, 0.41)); cd.add_series("Other", (0.15, 0.59))
F = (690, 570, 1330, 662); g = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED_100, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "Genki share chart"
ch = g.chart; ch.has_legend = False; ch.font.name = "Arial"; ch.font.size = Pt(14); ch.font.color.rgb = RGBColor.from_string(INK)
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.maximum_scale = 1
ca = ch.category_axis; ca.reverse_order = True; ca.format.line.fill.background(); ca.major_tick_mark = XL_TICK_MARK.NONE
pl = ch.plots[0]; pl.gap_width = 75; pl.overlap = 100
for sr, col, tc in zip(pl.series, (DRD, "C9C7C9"), ("FFFFFF", INK)):
    sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(col)
    dl = sr.data_labels; dl.show_value = True; dl.number_format = "0%"; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.CENTER
    dl.font.size = Pt(13); dl.font.color.rgb = RGBColor.from_string(tc); dl._element.find(".//" + T.A + "bodyPr").set("wrap", "none")
pa = ch._chartSpace.find(".//" + CN + "plotArea"); lay = etree.Element(CN + "layout"); pa.insert(0, lay)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t, v in zip(("xMode", "yMode"), ("edge", "edge")): etree.SubElement(ml, CN + t).set("val", v)
for t, v in zip("xywh", ((750 - 690) / 640, 4 / 92, 574 / 640, 84 / 92)): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
C.text(1330, 627, 60, 24, "100%", 14, INK, align="l", name="share total")
for y, col, t in ((558, DRD, "Genki"), (583, "C9C7C9", "Other")):
    C.rect(1347, y - 8, 22, 16, fill=col, name="share legend key " + t); C.text(1376, y - 11, 60, 22, t, 13.5, INK, align="l", name="share legend " + t)
for x in (985, 1238): dash(C.line(x, 652, x, 678, INK, 0.75, name="change bracket"), "sysDash")
ln = C.line(988, 675, 1235, 675, INK, 1.5, name="change arrow"); arrowhead(ln, "headEnd"); 
C.rect(1087, 664, 58, 22, fill="FFFFFF", line=INK, lw=1.0, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="change tag").adjustments[0] = 0.5
C.text(1087, 664, 58, 22, "-44%", 13.5, INK, bold=True, name="change value")
dash(C.line(697, 703, 1426, 703, "7F7F7F", 1.25, name="call-out rule"), "dash")
C.poly([(1052, 698), (1068, 711), (1084, 698), (1077, 698), (1068, 705), (1059, 698)], "BFBFBF", name="call-out chevron")
C.rect(696, 714, 731, 62, fill="D13120", name="call-out banner")
b = (707, 720, 744, 770); pic(ncrop(b), b, "bulb icon (crop of the original)")
C.text(752, 714, 670, 62, "Genki has to take action to defend its leading position", 16, "FFFFFF", align="l", bold=True, name="call-out")
italic(C.text(702, 781, 720, 18, "Note: Case study for distribution competition as long-term industry trend please refer to Appendix2", 10, INK, align="l", name="right note"))
C.line(0, 800, 1471, 800, "E3E3E3", 1.0, name="footer rule")
C.text(8, 805, 700, 22, "Source: Lit research, Customer survey, Expert call, IIVA analysis", 12, "A6A6A6", align="l", name="source")
a_ = np.array(ncrop((1330, 803, 1414, 829))).astype(int); m = a_.sum(2) < 500; ys, xs = np.where(m)
lb = (1330 + (xs.min() - 1) / SC, 803 + (ys.min() - 1) / SC, 1330 + (xs.max() + 2) / SC, 803 + (ys.max() + 2) / SC); pic(ncrop(lb), lb, "IIVA logo (crop of the original)")
C.text(1430, 805, 20, 22, "7", 13, "595959", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_iiva7.py). Scatter dots placed from the original (no data table was given); share chart values are the original's labels."
prs.save(out)
