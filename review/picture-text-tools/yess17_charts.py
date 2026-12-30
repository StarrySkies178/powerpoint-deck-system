"""yess17_charts.py in.pptx out.pptx : YESS reference slide 17, the two Vanke charts (annual sales amount and sales
area, bars with a YoY line on a secondary axis). The rebuild had them as traced bars, OCR value boxes in mixed sizes,
merged year labels ('2020 2021') and a picture holding 6,855 and 3,860. Each is now one native combo chart: columns
with the original's labels (2014-2023) and the YoY line on the secondary axis with the original's axis ranges.
The YoY line carries no labels in the original, so its points are read from where the drawn line crosses each year
(to about 0.01). Plot areas, axis ranges and legend placed as in the original page (rebuild units)."""
import sys, copy
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION, XL_LEGEND_POSITION
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from lxml import etree
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
prs = Presentation(sys.argv[1]); s = prs.slides[16]; W = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * W)))
for sh in list(s.shapes):
    cy = (sh.top + sh.height / 2) / W
    if 165 <= cy <= 447: sh._element.getparent().remove(sh._element)
YEARS = [str(y) for y in range(2014, 2024)]
def SE(tag, parent=None, **attrs):
    e = etree.SubElement(parent, C + tag) if parent is not None else etree.Element(C + tag)
    for k, v in attrs.items(): e.set(k, v)
    return e
def combo(frame, bars, bar_name, yoy, prim, sec, sec_fmt, inner, legend):
    x0, y0, x1, y1 = frame
    cd = CategoryChartData(); cd.categories = YEARS; cd.add_series(bar_name, bars); cd.add_series("YoY (%)", yoy)
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, E(x0), E(y0), E(x1 - x0), E(y1 - y0), cd); gf.name = "chart: " + bar_name
    ch = gf.chart; ch.font.size = Pt(12); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor(0x40, 0x40, 0x40); ch.has_title = False
    pl = ch.plots[0]; pl.gap_width = 90
    b = pl.series[0]; b.format.fill.solid(); b.format.fill.fore_color.rgb = RGBColor(0xC6, 0x40, 0x56); b.format.line.fill.background()
    dl = b.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(12)
    dl.number_format = "#,##0"; dl.number_format_is_linked = False
    va = ch.value_axis; va.minimum_scale, va.maximum_scale, va.major_unit = prim; va.has_major_gridlines = False
    va.tick_labels.number_format = "#,##0"; va.tick_labels.number_format_is_linked = False; va.tick_labels.font.size = Pt(12)
    va.major_tick_mark = XL_TICK_MARK.NONE; va.format.line.color.rgb = RGBColor(0x40, 0x40, 0x40)
    ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = RGBColor(0x40, 0x40, 0x40)
    ca.tick_labels.font.size = Pt(12); ca.tick_label_position = XL_TICK_LABEL_POSITION.LOW
    # move the YoY series into a line chart on secondary axes
    cs = ch._chartSpace; pa = cs.find(".//" + C + "plotArea"); bc = pa.find(C + "barChart")
    ser2 = bc.findall(C + "ser")[1]; bc.remove(ser2)
    ax_ids = [e.get("val") for e in bc.findall(C + "axId")]
    lc = etree.Element(C + "lineChart"); SE("grouping", lc, val="standard"); SE("varyColors", lc, val="0")
    for tag in ("invertIfNegative",):
        e = ser2.find(C + tag)
        if e is not None: ser2.remove(e)
    sp = ser2.find(C + "spPr")
    if sp is not None: ser2.remove(sp)
    sp = etree.Element(C + "spPr"); ln = etree.SubElement(sp, A + "ln", w="28575", cap="rnd")
    sf = etree.SubElement(ln, A + "solidFill"); etree.SubElement(sf, A + "srgbClr", val="F2BFCB"); etree.SubElement(ln, A + "round")
    ser2.find(C + "tx").addnext(sp)
    mk = etree.Element(C + "marker"); SE("symbol", mk, val="none"); sp.addnext(mk)
    SE("smooth", ser2, val="1")
    lc.append(ser2); SE("marker", lc, val="1"); SE("axId", lc, val="2094734554"); SE("axId", lc, val="2094734555")
    bc.addnext(lc)
    # secondary axes: hidden category axis + value axis on the right
    last_ax = pa.findall(C + "valAx")[-1]
    cat2 = etree.Element(C + "catAx"); SE("axId", cat2, val="2094734554"); sc = SE("scaling", cat2); SE("orientation", sc, val="minMax")
    SE("delete", cat2, val="1"); SE("axPos", cat2, val="b"); SE("majorTickMark", cat2, val="none"); SE("minorTickMark", cat2, val="none")
    SE("tickLblPos", cat2, val="nextTo"); SE("crossAx", cat2, val="2094734555"); SE("crosses", cat2, val="autoZero")
    SE("auto", cat2, val="1"); SE("lblAlgn", cat2, val="ctr"); SE("lblOffset", cat2, val="100"); SE("noMultiLvlLbl", cat2, val="0")
    val2 = etree.Element(C + "valAx"); SE("axId", val2, val="2094734555"); sc = SE("scaling", val2); SE("orientation", sc, val="minMax")
    SE("max", sc, val=str(sec[1])); SE("min", sc, val=str(sec[0]))
    SE("delete", val2, val="0"); SE("axPos", val2, val="r"); SE("numFmt", val2, formatCode=sec_fmt, sourceLinked="0")
    SE("majorTickMark", val2, val="out"); SE("minorTickMark", val2, val="none"); SE("tickLblPos", val2, val="nextTo")
    sp = etree.SubElement(val2, C + "spPr"); ln = etree.SubElement(sp, A + "ln", w="9525"); sf = etree.SubElement(ln, A + "solidFill"); etree.SubElement(sf, A + "srgbClr", val="404040")
    tx = etree.SubElement(val2, C + "txPr"); etree.SubElement(tx, A + "bodyPr"); etree.SubElement(tx, A + "lstStyle"); p = etree.SubElement(tx, A + "p")
    pp = etree.SubElement(p, A + "pPr"); dr = etree.SubElement(pp, A + "defRPr", sz="1200"); f = etree.SubElement(dr, A + "solidFill"); etree.SubElement(f, A + "srgbClr", val="404040")
    etree.SubElement(dr, A + "latin", typeface="Arial"); etree.SubElement(p, A + "endParaRPr", lang="en-US")
    SE("crossAx", val2, val="2094734554"); SE("crosses", val2, val="max"); SE("crossBetween", val2, val="between"); SE("majorUnit", val2, val=str(sec[2]))
    last_ax.addnext(cat2); cat2.addnext(val2)
    # primary category axis crosses at 0 (bars from 0, labels at the bottom via tickLblPos low)
    # layout
    def manual(parent, vals, inner_, after=None):
        lay = etree.Element(C + "layout"); ml = SE("manualLayout", lay)
        if inner_: SE("layoutTarget", ml, val="inner")
        SE("xMode", ml, val="edge"); SE("yMode", ml, val="edge")
        for t, v in zip(("x", "y", "w", "h"), vals): SE(t, ml, val="%.4f" % v)
        old = parent.find(C + "layout")
        if old is not None: parent.remove(old)
        if after is not None: parent.find(after).addnext(lay)
        else: parent.insert(0, lay)
    ix0, iy0, ix1, iy1 = inner
    manual(pa, ((ix0 - x0) / (x1 - x0), (iy0 - y0) / (y1 - y0), (ix1 - ix0) / (x1 - x0), (iy1 - iy0) / (y1 - y0)), True)
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(11.5)
    lx0, ly0, lx1, ly1 = legend
    manual(cs.find(".//" + C + "legend"), ((lx0 - x0) / (x1 - x0), (ly0 - y0) / (y1 - y0), (lx1 - lx0) / (x1 - x0), (ly1 - ly0) / (y1 - y0)), False, C + "legendPos")
    return gf
combo((40, 163, 735, 447), (2050, 2500, 3400, 5410, 6020, 6110, 6855, 6080, 3860, 3120), "Sales Amount (100 Mn RMB)",
      (-0.13, -0.13, -0.10, -0.06, -0.11, -0.13, -0.12, -0.16, -0.18, -0.15), (-2000, 8000, 2000), (-0.2, 0.1, 0.05), "0.00",
      (115.2, 211, 666.5, 416), (190, 168, 620, 194))
combo((748, 163, 1432, 447), (1900, 2100, 2650, 3560, 4000, 4100, 4500, 3680, 2450, 2300), "Sales Area (10,000 Square Meters)",
      (0.24, 0.22, 0.32, 0.36, 0.29, 0.21, 0.28, 0.07, 0.03, 0.15), (-1000, 5000, 1000), (0, 1, 0.2), "0.0",
      (823.6, 211, 1371.3, 416), (870, 168, 1330, 194))
prs.save(sys.argv[2])
