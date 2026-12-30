"""vac3_charts.py in.pptx out.pptx : Vaccine reference slide 3, the two small charts under 'Income of health-conscious
millennials is expected to rise'. The rebuild had both charts, their frames and the legend as one picture with OCR
boxes on top (8-9 pt, '49%' lost in the bar, 'Others'/'Post-90s' merged with values). Now native: two frames,
titles, a 100% stacked column chart (Post-90s / Others in gym lovers vs population: 49/51, 40/60) and a 100% stacked
bar chart (Post-90s 31/59/10, Others 18/62/20) with dashed series lines as in the original, labels and legend.
Geometry measured from the picture itself (picture px x 0.7725 / y 0.7715 onto its own box); Times New Roman as
used on the rest of the rebuilt slide."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from pptx.util import Pt
from pptx.dml.color import RGBColor
from lxml import etree
import tn_native as T
T.FONT = "Times New Roman"
from tn_native import Canvas, A
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
prs = Presentation(sys.argv[1]); s = prs.slides[2]; c = Canvas(prs, s); W = prs.slide_width / 1471
for sh in list(s.shapes):
    cx, cy = (sh.left + sh.width / 2) / W, (sh.top + sh.height / 2) / W
    if 762 <= cx <= 1446 and 476 <= cy <= 768: sh._element.getparent().remove(sh._element)
X0, Y0, SX, SY = 764, 478, 679 / 879, 287 / 372
X = lambda v: X0 + v * SX; Y = lambda v: Y0 + v * SY
RED, GREY, DARK, TXT, TTL, FR = "E0140C", "A6A6A6", "524C4C", "404040", "8C8C8C", "4E4F61"
for x0, x1 in ((8, 447), (456, 868)): c.rect(X(x0), Y(10), (x1 - x0) * SX, 348 * SY, line=FR, lw=1.25, name="chart frame")
def t(x0, y0, x1, y1, txt, size=12, col=TXT, align="c", name=None, **k):
    return c.text(X(x0), Y(y0), (x1 - x0) * SX, (y1 - y0) * SY, txt, size, col, align=align, name=name or "label " + txt.replace("\n", " "), **k)
t(20, 20, 436, 80, "% of Post-90s\nin gym lovers V.S. in total population", 12, TTL, name="title: post-90s share")
t(468, 25, 856, 58, "Expected salary in next 5 years", 12, TTL, name="title: expected salary")
def chart(kind, cats, series, frame, inner, gap, name):
    fx0, fy0, fx1, fy1 = frame
    cd = CategoryChartData(); cd.categories = cats
    for n, v, _ in series: cd.add_series(n, v)
    gf = s.shapes.add_chart(kind, c.E(X(fx0)), c.E(Y(fy0)), c.E((fx1 - fx0) * SX), c.E((fy1 - fy0) * SY), cd); gf.name = name
    ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(12); ch.font.name = "Times New Roman"
    pl = ch.plots[0]; pl.gap_width = gap; pl.overlap = 100
    for ser, (n, v, (fill, lc)) in zip(pl.series, series):
        ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(fill); ser.format.line.fill.background()
        dl = ser.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.CENTER; dl.font.size = Pt(12)
        dl.font.color.rgb = RGBColor.from_string(lc); dl.number_format = '0"%"'; dl.number_format_is_linked = False
    va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = 1
    ca = ch.category_axis; ca.tick_label_position = XL_TICK_LABEL_POSITION.NONE; ca.major_tick_mark = XL_TICK_MARK.NONE
    ca.format.line.color.rgb = RGBColor(0x83, 0x83, 0x83); ca.format.line.width = Pt(1.25)
    bc = ch._chartSpace.find(".//" + C + "barChart")
    sl = etree.Element(C + "serLines"); sp = etree.SubElement(sl, C + "spPr"); ln = etree.SubElement(sp, A + "ln", w="6350")
    etree.SubElement(etree.SubElement(ln, A + "solidFill"), A + "srgbClr", val="7F7F7F"); etree.SubElement(ln, A + "prstDash", val="dash")
    bc.find(C + "axId").addprevious(sl)
    ix0, iy0, ix1, iy1 = inner
    lay = etree.Element(C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge")): etree.SubElement(ml, C + tag).set("val", val)
    for tag, val in zip(("x", "y", "w", "h"), ((ix0 - fx0) / (fx1 - fx0), (iy0 - fy0) / (fy1 - fy0), (ix1 - ix0) / (fx1 - fx0), (iy1 - iy0) / (fy1 - fy0))):
        etree.SubElement(ml, C + tag).set("val", "%.4f" % val)
    pa = ch._chartSpace.find(".//" + C + "plotArea"); old = pa.find(C + "layout")
    if old is not None: pa.remove(old)
    pa.insert(0, lay)
    return gf
# A: 100% stacked columns, Post-90s at the bottom
chart(XL_CHART_TYPE.COLUMN_STACKED_100, ["Gym lovers", "Population"], [("Post-90s", (49, 40), (RED, "FFFFFF")), ("Others", (51, 60), (GREY, TXT))],
      (90, 95, 390, 300), (106.5, 107, 366.5, 292.5), 202, "chart: post-90s share")
t(40, 300, 305, 360, "Gym\nlovers\u00b2", 13, TXT, name="category: gym lovers").text_frame.paragraphs[0]
# put the superscript right: rewrite paragraph 2 runs
tb = [sh for sh in s.shapes if sh.name == "category: gym lovers"][0]; tb.left = c.E(X(110)); tb.width = c.E(124 * SX)
p2 = tb.text_frame.paragraphs[1]; r = p2.runs[0]; r.text = "lovers"; r2 = p2.add_run(); r2.text = "2"
r2.font.size = Pt(13); r2.font.name = "Times New Roman"; r2.font.color.rgb = RGBColor.from_string(TXT); r2.font._rPr.set("baseline", "30000")
t(240, 302, 365, 334, "Population", 13, TXT)
t(14, 140, 142, 168, "Others", 12, TXT, align="r"); t(14, 233, 142, 261, "Post-90s", 12, TXT, align="r")
# B: 100% stacked bars, Others bottom, Post-90s top
chart(XL_CHART_TYPE.BAR_STACKED_100, ["Others", "Post-90s"], [("Significant increase", (18, 31), (DARK, "FFFFFF")), ("Increase", (62, 59), (RED, "FFFFFF")),
      ("Same or decrease", (20, 10), (GREY, TXT))], (480, 80, 840, 240), (500, 98.25, 805, 233.25), 93, "chart: expected salary")
# its axis line stands at the 100% end, as in the original
cb = [sh for sh in s.shapes if sh.name == "chart: expected salary"][0].chart._chartSpace.find(".//" + C + "catAx")
cb.find(C + "crosses").set("val", "max")
t(600, 76, 720, 104, "Post-90s", 13, TXT); t(600, 220, 720, 248, "Others", 13, TXT)
for y0, fill, lab in ((245, GREY, "Same or decrease"), (283, RED, "Increase"), (318, DARK, "Significant increase")):
    c.rect(X(511), Y(y0), 32 * SX, 24 * SY, fill=fill, name="legend key")
    t(551, y0 - 3, 860, y0 + 27, lab, 13, TXT, align="l", name="legend: " + lab)
prs.save(sys.argv[2])
