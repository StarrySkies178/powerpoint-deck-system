"""atk51_radar.py in.pptx out.pptx : AT Kearney slide 51, the two radar charts (pictures in the .ppt) made native.
Values read from the original pictures: vertex markers (right chart) and edge-line fits (left chart), scale from the
axis tick marks (7 ticks, read as 0-35 step 5, which puts every vertex on a whole number)."""
import sys, copy
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_MARKER_STYLE, XL_TICK_MARK
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from lxml import etree
CATS = ["A", "B", "C", "D", "E"]
DATA = [("Area 1", (32, 32, 28, 12, 15)), ("Area 2", (12, 12, 12, 21, 28)), ("Area 3", (23, 20, 5, 7, 9)),
        ("Area 4", (15, 13, 6, 9, 2)), ("Area 5", (2, 3, 4, 5, 6)), ("Area 6", (9, 8, 9, 8, 9)),
        ("Area 7", (3, 2, 14, 16, 10)), ("Area 8", (11, 12, 30, 23, 27))]
COL = ["9B1717", "778242", "364086", "737063", "FCA248", "ADABA1", "EFEEEC", "CDD773"]
MK = [XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.SQUARE, XL_MARKER_STYLE.DIAMOND, XL_MARKER_STYLE.TRIANGLE] * 2
C_NS = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
prs = Presentation(sys.argv[1]); s = prs.slides[50]
for name, markers in (("Chart 4", False), ("Chart 13", True)):
    pic = [sh for sh in s.shapes if sh.name == name][0]
    cd = CategoryChartData(); cd.categories = CATS
    for n, v in DATA: cd.add_series(n, v)
    gf = s.shapes.add_chart(XL_CHART_TYPE.RADAR_MARKERS if markers else XL_CHART_TYPE.RADAR, pic.left, pic.top, pic.width, pic.height, cd)
    gf.name = name
    ch = gf.chart; ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.BOTTOM; ch.legend.include_in_layout = False
    ch.legend.font.size = Pt(9); ch.legend.font.name = "Arial"; ch.font.size = Pt(9); ch.font.name = "Arial"
    va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 35; va.major_unit = 5
    va.has_major_gridlines = markers
    if markers: va.major_gridlines.format.line.color.rgb = RGBColor(0xBF, 0xBF, 0xBF); va.major_gridlines.format.line.width = Pt(0.5)
    va.tick_labels.font.size = Pt(8)
    va.major_tick_mark = XL_TICK_MARK.NONE if markers else XL_TICK_MARK.CROSS
    va.format.line.color.rgb = RGBColor(0, 0, 0); va.format.line.width = Pt(0.5)
    # no number labels on the value axis (the original shows none)
    tlp = va._element.find(C_NS + "tickLblPos"); tlp.set("val", "none")
    ca = ch.category_axis; ca.format.line.color.rgb = RGBColor(0, 0, 0); ca.format.line.width = Pt(0.5)
    ca.tick_labels.font.size = Pt(9)
    for i, ser in enumerate(ch.plots[0].series):
        ln = ser.format.line; ln.color.rgb = RGBColor.from_string(COL[i]); ln.width = Pt(2)
        ser.smooth = False
        if markers:
            ser.marker.style = MK[i]; ser.marker.size = 7
            ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = RGBColor.from_string(COL[i])
            ser.marker.format.line.color.rgb = RGBColor.from_string(COL[i])
        else:
            ser.marker.style = XL_MARKER_STYLE.NONE
    # plot and legend placed as in the original picture (centre 331,305 and radius 251 px of 666x660; legend rows 600-645)
    def manual(parent, x, y, w, h, inner):
        lay = parent.find(C_NS + "layout")
        if lay is None:
            lay = etree.SubElement(parent, C_NS + "layout"); parent.remove(lay); parent.insert(0, lay)
        for c in list(lay): lay.remove(c)
        ml = etree.SubElement(lay, C_NS + "manualLayout")
        if inner: etree.SubElement(ml, C_NS + "layoutTarget").set("val", "inner")
        for t in ("xMode", "yMode"): etree.SubElement(ml, C_NS + t).set("val", "edge")
        for t, v in (("x", x), ("y", y), ("w", w), ("h", h)): etree.SubElement(ml, C_NS + t).set("val", "%.4f" % v)
    manual(ch._chartSpace.find(".//" + C_NS + "plotArea"), 80 / 666, 54 / 660, 502 / 666, 502 / 660, True)
    lg = ch._chartSpace.find(".//" + C_NS + "legend"); lay = lg.find(C_NS + "layout")
    if lay is None:
        lay = etree.Element(C_NS + "layout"); lg.find(C_NS + "legendPos").addnext(lay)
    ml = etree.SubElement(lay, C_NS + "manualLayout")
    for t, v in (("xMode", "edge"), ("yMode", "edge"), ("x", "0.035"), ("y", "0.900"), ("w", "0.94"), ("h", "0.085")):
        etree.SubElement(ml, C_NS + t).set("val", v)
    # the chart takes the picture's place in the drawing order
    pic._element.addprevious(gf._element); pic._element.getparent().remove(pic._element)
prs.save(sys.argv[2])
