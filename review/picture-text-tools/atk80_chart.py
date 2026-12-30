"""atk80_chart.py in.pptx out.pptx : AT Kearney slide 80 ('Pie chart and column'): both charts were pictures in the .ppt
and their traced copies (atk-080v1, atk-080v2) were unusable (jagged pie, doubled '46', legend left out). Now a native pie
(1st-4th Qtr 29/22/23/26%, one grey, white borders, first slice at 12 o'clock, labels 'name / %' outside) and a native
stacked column (Area 1-6 = 20/31/46/31/40/34 from the bottom, the value labels read from the original picture), colours
sampled from the picture, white labels on the four dark segments, value axis hidden with max = total so the column fills
the plot as in the picture, 'Spend segments' bold, legend at the bottom (the original's legend was cut off after
'Area 2'; here it holds all six). Plots placed as in the pictures."""
import sys
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from pptx.util import Pt
from pptx.dml.color import RGBColor
from lxml import etree
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
def manual(parent, vals, inner):
    lay = parent.find(C + "layout")
    if lay is None: lay = etree.Element(C + "layout"); parent.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, C + "manualLayout")
    if inner: etree.SubElement(ml, C + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, C + t).set("val", "edge")
    for t, v in zip(("x", "y", "w", "h"), vals): etree.SubElement(ml, C + t).set("val", "%.4f" % v)
def swap(s, pic, gf, name):
    gf.name = name; pic._element.addprevious(gf._element); pic._element.getparent().remove(pic._element)
prs = Presentation(sys.argv[1]); s = prs.slides[79]
# pie
pic = [sh for sh in s.shapes if sh.name == "Chart 41"][0]
cd = CategoryChartData(); cd.categories = ["1st Qtr", "2nd Qtr", "3rd Qtr", "4th Qtr"]; cd.add_series("Sales", (29, 22, 23, 26))
gf = s.shapes.add_chart(XL_CHART_TYPE.PIE, pic.left, pic.top, pic.width, pic.height, cd); ch = gf.chart
ch.font.size = Pt(12); ch.font.name = "Arial"; ch.has_legend = False; ch.has_title = False
pl = ch.plots[0]; pl.vary_by_categories = False
ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor(0xAD, 0xAB, 0xA1)
ser.format.line.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); ser.format.line.width = Pt(0.75)
for k in range(4):
    pt = ser.points[k]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor(0xAD, 0xAB, 0xA1)
    pt.format.line.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); pt.format.line.width = Pt(0.75)
dl = ser.data_labels; dl.show_category_name = True; dl.show_percentage = True; dl.show_value = False
dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(12); dl.font.color.rgb = RGBColor(0, 0, 0)
dls = ser._element.find(C + "dLbls"); sep = etree.Element(C + "separator"); sep.text = "\n"
dls.find(C + "showLeaderLines").addprevious(sep) if dls.find(C + "showLeaderLines") is not None else dls.append(sep)
pc = ch._chartSpace.find(".//" + C + "pieChart"); fs = pc.find(C + "firstSliceAng")
if fs is None: fs = etree.SubElement(pc, C + "firstSliceAng")
fs.set("val", "0")
manual(ch._chartSpace.find(".//" + C + "plotArea"), (123 / 666, 66 / 553, 421 / 666, 422 / 553), True)
swap(s, pic, gf, "Chart 41")
# stacked column
pic = [sh for sh in s.shapes if sh.name == "Chart 33"][0]
VAL = (20, 31, 46, 31, 40, 34); COL = ["9B1717", "778242", "364086", "858274", "FCA248", "EFEEEC"]
cd = CategoryChartData(); cd.categories = ["Spend segments"]
for i, v in enumerate(VAL): cd.add_series("Area %d" % (i + 1), (v,))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, pic.left, pic.top, pic.width, pic.height, cd); ch = gf.chart
ch.font.size = Pt(12); ch.font.name = "Arial"; ch.has_title = False
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(10)
pl = ch.plots[0]; pl.gap_width = 82; pl.overlap = 100
for i, ser in enumerate(pl.series):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(COL[i])
    ser.format.line.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); ser.format.line.width = Pt(0.75)
    d = ser.data_labels; d.show_value = True; d.position = XL_LABEL_POSITION.CENTER; d.font.size = Pt(12)
    d.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF) if i < 4 else RGBColor(0, 0, 0)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = sum(VAL); va.has_major_gridlines = False
va.tick_label_position = XL_TICK_LABEL_POSITION.NONE; va.major_tick_mark = XL_TICK_MARK.NONE; va.format.line.fill.background()
ca = ch.category_axis; ca.tick_labels.font.size = Pt(12); ca.tick_labels.font.bold = True
ca.format.line.color.rgb = RGBColor(0, 0, 0); ca.major_tick_mark = XL_TICK_MARK.OUTSIDE
manual(ch._chartSpace.find(".//" + C + "plotArea"), (29 / 418, 71 / 719, 347 / 418, 527 / 719), True)
lg = ch._chartSpace.find(".//" + C + "legend"); lg.find(C + "legendPos").addnext(etree.Element(C + "layout"))
manual(lg, (30 / 418, 664 / 719, 270 / 418, 54 / 719), False)
swap(s, pic, gf, "Chart 33")
prs.save(sys.argv[2])
