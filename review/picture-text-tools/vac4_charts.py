"""vac4_charts.py in.pptx out.pptx : Vaccine reference slide 4, the panel '...and are expected to win market share':
the US segment share (2005, 2015) and China segmentation (2019) columns were pictures holding 100% / 0%, 65% / 35%
and 98% / 2%, with titles split into bold and regular OCR pieces. Now two native 100% stacked column charts
(Specialty gym red at the bottom, Other gym grey) with dashed series lines, the values from the original page, and
the two titles and legend rewritten natively; columns and axis placed as on the original page (rebuild units)."""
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
prs = Presentation(sys.argv[1]); s = prs.slides[3]; c = Canvas(prs, s); W = prs.slide_width / 1471
for sh in list(s.shapes):
    cx, cy = (sh.left + sh.width / 2) / W, (sh.top + sh.height / 2) / W
    if 945 <= cx <= 1430 and 180 <= cy <= 492 and sh.name != "Freeform 2": sh._element.getparent().remove(sh._element)
RED, GREY, TXT = "E0140C", "A6A6A6", "404040"
def chart(cats, sp, ot, frame, inner, name):
    fx0, fy0, fx1, fy1 = frame
    cd = CategoryChartData(); cd.categories = cats; cd.add_series("Specialty gym", sp); cd.add_series("Other gym", ot)
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED_100, c.E(fx0), c.E(fy0), c.E(fx1 - fx0), c.E(fy1 - fy0), cd); gf.name = name
    ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(13); ch.font.name = "Times New Roman"; ch.font.color.rgb = RGBColor.from_string(TXT)
    pl = ch.plots[0]; pl.gap_width = 86; pl.overlap = 100
    for ser, fill, lc in zip(pl.series, (RED, GREY), ("FFFFFF", TXT)):
        ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(fill); ser.format.line.fill.background()
        dl = ser.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.CENTER; dl.font.size = Pt(12.5)
        dl.font.color.rgb = RGBColor.from_string(lc); dl.number_format = '0"%"'; dl.number_format_is_linked = False
        if fill == RED:   # red label boxes, so 0% / 2% stay readable on their hairline segments as in the original
            dls = ser._element.find(C + "dLbls"); sp_ = etree.Element(C + "spPr")
            etree.SubElement(etree.SubElement(sp_, A + "solidFill"), A + "srgbClr", val=RED)
            dls.find(C + "numFmt").addnext(sp_)
    va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = 1
    ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.tick_labels.font.size = Pt(13)
    ca.format.line.color.rgb = RGBColor(0x40, 0x40, 0x40); ca.format.line.width = Pt(1.25)
    ca.tick_label_position = XL_TICK_LABEL_POSITION.NONE   # year labels as text below, where the original has them
    bc = ch._chartSpace.find(".//" + C + "barChart")
    sl = etree.Element(C + "serLines"); spp = etree.SubElement(sl, C + "spPr"); ln = etree.SubElement(spp, A + "ln", w="6350")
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
chart(["2005", "2015"], (0, 35), (100, 65), (960, 235, 1200, 458), (992.75, 243, 1167.75, 418), "chart: US segment share of gyms")
chart(["2019"], (2,), (98,), (1240, 235, 1420, 458), (1290.25, 243, 1377.75, 418), "chart: China gyms segmentation")
for cx, yr in ((1036.5, "2005"), (1124, "2015"), (1334, "2019")): c.ctext(cx, 444, yr, 13, TXT, w=70, name="year " + yr)
c.text(950, 184, 265, 50, "US segment share of gyms,\n2005-2015", 14, TXT, name="title: US segment share")
c.text(1225, 184, 200, 50, "China gyms\nsegmentation, 2019", 14, TXT, name="title: China segmentation")
for x, fill, lab in ((1060, RED, "Specialty gym"), (1220, GREY, "Other gym")):
    c.rect(x, 462, 23, 15, fill=fill, name="legend key")
    c.text(x + 30, 458, 130, 24, lab, 13.5, TXT, align="l", name="legend: " + lab)
prs.save(sys.argv[2])
