"""dc13_chart.py in.pptx out.pptx : DoubleClick reference slide 13, left chart ('5 years revenue forecast'). The rebuild
had the bars as traced freeforms, the lower half as a picture (values 290, 164, 172, 180, 342, 376, 451 only in its
pixels) and the other values as OCR boxes in mixed sizes and colours. Now one native clustered column chart: Bear /
Base / Bull 2019-2024E with the values read from the original page (2019 base only, 290), colours sampled from it,
labels above the bars, legend top left, axis and plot placed as in the original (group centres 82 px apart, axis at
y 570, 0.3128 px per Mn RMB)."""
import sys, copy
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from lxml import etree
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
prs = Presentation(sys.argv[1]); s = prs.slides[12]; W = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * W)))
for sh in list(s.shapes):
    x, y, w, h = sh.left / W, sh.top / W, sh.width / W, sh.height / W
    if x >= 30 and x + w <= 540 and y >= 215 and y + h <= 600: sh._element.getparent().remove(sh._element)
CATS = ["2019", "2020E", "2021E", "2022E", "2023E", "2024E"]
DATA = [("Bear Case", (None, 164, 342, 461, 576, 659), "C1BFC1"), ("Base Case", (290, 172, 376, 533, 687, 793), "DC1C1C"),
        ("Bull Case", (None, 180, 451, 668, 864, 1039), "969596")]
cd = CategoryChartData(); cd.categories = CATS
for n, v, _ in DATA: cd.add_series(n, v)
X0, Y0, X1, Y1 = 34, 214, 532, 600
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(X0), E(Y0), E(X1 - X0), E(Y1 - Y0), cd); gf.name = "chart: 5 years revenue forecast"
ch = gf.chart; ch.font.size = Pt(12); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor(0x26, 0x26, 0x26); ch.has_title = False
pl = ch.plots[0]; pl.gap_width = 78; pl.overlap = 0
for ser, (n, v, col) in zip(pl.series, DATA):
    ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(col); ser.format.line.fill.background()
    dl = ser.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(12); dl.font.bold = True
    dl.number_format = "#,##0"; dl.number_format_is_linked = False
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 1100; va.has_major_gridlines = False
va.tick_label_position = XL_TICK_LABEL_POSITION.NONE; va.major_tick_mark = XL_TICK_MARK.NONE; va.format.line.fill.background()
ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = RGBColor(0x6A, 0x6A, 0x6A); ca.format.line.width = Pt(1)
ca.tick_labels.font.size = Pt(12.5)
ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.LEFT; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(12)
def manual(parent, vals, inner, after=None):
    lay = etree.Element(C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
    if inner: etree.SubElement(ml, C + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, C + t).set("val", "edge")
    for t, v in zip(("x", "y", "w", "h"), vals): etree.SubElement(ml, C + t).set("val", "%.4f" % v)
    old = parent.find(C + "layout")
    if old is not None: parent.remove(old)
    if after is not None: parent.find(after).addnext(lay)
    else: parent.insert(0, lay)
top = 570 - 1100 * 0.3128
manual(ch._chartSpace.find(".//" + C + "plotArea"), ((34.5 - X0) / (X1 - X0), (top - Y0) / (Y1 - Y0), 492 / (X1 - X0), (570 - top) / (Y1 - Y0)), True)
manual(ch._chartSpace.find(".//" + C + "legend"), ((40 - X0) / (X1 - X0), (226 - Y0) / (Y1 - Y0), 130 / (X1 - X0), 78 / (Y1 - Y0)), False, C + "legendPos")
# label positions as in the original (it staggers crowded labels): per-point manual offsets from the default
# 'outside end' spot (centred on the bar, its centre ~13 px above the bar top)
ORIG = {("Base Case", 0): (75.3, 466.2), ("Bear Case", 1): (129.8, 506.0), ("Base Case", 1): (152.3, 484.7), ("Bull Case", 1): (186.6, 500.8),
        ("Bear Case", 2): (211.4, 450.1), ("Base Case", 2): (233.1, 429.3), ("Bull Case", 2): (265.4, 416.0),
        ("Bear Case", 3): (291.9, 395.3), ("Base Case", 3): (330.3, 391.2), ("Bull Case", 3): (342.9, 348.5),
        ("Bear Case", 4): (375.5, 377.4), ("Base Case", 4): (396.9, 342.2), ("Bull Case", 4): (424.9, 287.4),
        ("Bear Case", 5): (457.5, 351.4), ("Base Case", 5): (479.4, 309.3), ("Bull Case", 5): (508.2, 233.2)}
OFF = {"Bear Case": -21.7, "Base Case": 0, "Bull Case": 21.7}
for ser, (n, v, col) in zip(pl.series, DATA):
    dls = ser._element.find(C + "dLbls")
    for i, val in enumerate(v):
        if val is None or (n, i) not in ORIG: continue
        ox, oy = ORIG[(n, i)]; bx = 75.5 + 82 * i + OFF[n]; by = 570 - val * 0.3128 - 13
        d = etree.Element(C + "dLbl"); etree.SubElement(d, C + "idx").set("val", str(i))
        lay = etree.SubElement(d, C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
        etree.SubElement(ml, C + "x").set("val", "%.4f" % ((ox - bx) / (X1 - X0))); etree.SubElement(ml, C + "y").set("val", "%.4f" % ((oy - by) / (Y1 - Y0)))
        for tag in ("numFmt", "spPr", "txPr", "dLblPos"):
            src = dls.find(C + tag)
            if src is not None: d.append(copy.deepcopy(src))
        for tag, val_ in (("showLegendKey", "0"), ("showVal", "1"), ("showCatName", "0"), ("showSerName", "0"), ("showPercent", "0"), ("showBubbleSize", "0")):
            etree.SubElement(d, C + tag).set("val", val_)
        first = [ch_ for ch_ in dls if ch_.tag != C + "dLbl"][0]; first.addprevious(d)
    sl = dls.find(C + "showLeaderLines")
    if sl is None: sl = etree.SubElement(dls, C + "showLeaderLines")
    sl.set("val", "0")
prs.save(sys.argv[2])
