"""atk74_chart.py in.pptx out.pptx : AT Kearney slide 74 ('100% scale with series lines'): the chart was a picture in the
.ppt and its traced copy (atk-074v1) was unusable. Now a native 100% stacked column chart with series lines, values
read from the original picture (each column's labels; heights check against them: Tier 3 value 1 = 90/280 = 32%),
colours sampled from it, white labels on the four dark series as in the original, axis 0-100% in 10% steps,
legend at the bottom; plot and legend placed as in the picture."""
import sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_MARK
from pptx.util import Pt
from pptx.dml.color import RGBColor
from lxml import etree
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
CATS = ["Tier 1", "Tier 2", "Tier 3", "Tier 4", "Tier 5"]
DATA = [("Value 1", (20, 27, 90, 20, 15)), ("Value 2", (31, 39, 35, 32, 12)), ("Value 3", (46, 47, 45, 44, 13)), ("Value 4", (23, 23, 23, 23, 15)),
        ("Value 5", (40, 30, 35, 40, 16)), ("Value 6", (34, 18, 22, 25, 19)), ("Value 7", (20, 20, 20, 20, 20)), ("Value 8", (10, 10, 10, 10, 10))]
COL = ["9B1717", "778242", "364086", "858274", "FCA248", "ADABA1", "EFEEEC", "CDD773"]
prs = Presentation(sys.argv[1]); s = prs.slides[73]
pic = [sh for sh in s.shapes if sh.name == "Chart 1"][0]
cd = CategoryChartData(); cd.categories = CATS
for n, v in DATA: cd.add_series(n, v)
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED_100, pic.left, pic.top, pic.width, pic.height, cd); gf.name = "Chart 1"
ch = gf.chart; ch.font.size = Pt(12); ch.font.name = "Arial"
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(11)
pl = ch.plots[0]; pl.gap_width = 80; pl.overlap = 100
for i, ser in enumerate(pl.series):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(COL[i])
    ser.format.line.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); ser.format.line.width = Pt(0.75)
    dl = ser.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.CENTER; dl.font.size = Pt(14)
    dl.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF) if i in (0, 1, 2, 3) else RGBColor(0, 0, 0)
bc = ch._chartSpace.find(".//" + C + "barChart")
sl = etree.Element(C + "serLines"); sp = etree.SubElement(sl, C + "spPr")
ln = etree.SubElement(sp, "{http://schemas.openxmlformats.org/drawingml/2006/main}ln", w="9525")
etree.SubElement(etree.SubElement(ln, "{http://schemas.openxmlformats.org/drawingml/2006/main}solidFill"), "{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr", val="000000")
etree.SubElement(ln, "{http://schemas.openxmlformats.org/drawingml/2006/main}prstDash", val="sysDash")
bc.find(C + "axId").addprevious(sl)
va = ch.value_axis; va.maximum_scale = 1.0; va.minimum_scale = 0; va.major_unit = 0.1; va.has_major_gridlines = False
va.tick_labels.number_format = "0%"; va.tick_labels.number_format_is_linked = False; va.tick_labels.font.size = Pt(12)
va.major_tick_mark = XL_TICK_MARK.OUTSIDE; va.format.line.color.rgb = RGBColor(0, 0, 0)
ca = ch.category_axis; ca.tick_labels.font.size = Pt(14); ca.tick_labels.font.bold = True; ca.format.line.color.rgb = RGBColor(0, 0, 0)
ca.major_tick_mark = XL_TICK_MARK.OUTSIDE
def manual(parent, vals, inner):
    lay = parent.find(C + "layout")
    if lay is None: lay = etree.Element(C + "layout"); parent.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, C + "manualLayout")
    if inner: etree.SubElement(ml, C + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, C + t).set("val", "edge")
    for t, v in zip(("x", "y", "w", "h"), vals): etree.SubElement(ml, C + t).set("val", "%.4f" % v)
manual(ch._chartSpace.find(".//" + C + "plotArea"), (85 / 1434, 65 / 721, 1337 / 1434, 535 / 721), True)
lg = ch._chartSpace.find(".//" + C + "legend"); lay = etree.Element(C + "layout"); lg.find(C + "legendPos").addnext(lay)
manual(lg, (20 / 1434, 680 / 721, 870 / 1434, 30 / 721), False); lg.find(C + "layout")
pic._element.addprevious(gf._element); pic._element.getparent().remove(pic._element)
prs.save(sys.argv[2])
