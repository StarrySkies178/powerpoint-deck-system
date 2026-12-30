"""fix_bc20.py in.pptx out.pptx native20.jpg crops/ : Baincraft slide 20 (Overall fitness market size) redrawn natively.
The rebuilt slide was a page snapshot under OCR text (rows mixed up, '81' for 591, the formula boxes and bullets only in pixels)."""
import sys, copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_MARKER_STYLE
from lxml import etree
sys.path.insert(0, "/tmp/bc/tools"); from bc_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[19]; clear(s); C = T.Canvas(prs, s); SC = 1909 / 1471
frame(C, s, "Appendix: Overall fitness market size", "20", native, SC, crops, "Source: National Bureau of Statistics of China, Baincraft analysis")
# ---- table
rows = [("Total population (million)", "1,395 1,400 1,406 1,411 1,415 1,425"),
        ("Growth rate of total population", "0.38% 0.37% 0.36% 0.35% 0.34% 0.32%"),
        ("Aged 20-50 / total population", "45.6% 44% 42% 40% 40% 40%"),
        ("Addressable population (million)", "636 616 591 564 566 570"),
        ("Gym membership penetration", "2.1% 2.7% 1.8% 3.5% 4.5% 6.0%"),
        ("Total paid gym members (million)", "13 17 11 20 25 34"),
        ("GDP (billion)", "91,589 97,176 100,091 106,096 112,462 126,362"),
        ("Growth rate of GDP", "6.6% 6.1% 3.0% 6.0% 6.0% 6.0%"),
        ("GDP per person (thousand)", "65.7 69.4 71.2 75.2 79.5 88.7"),
        ("Fitness spending per member / GDP per person", "5.3% 5.3% 5.3% 5.3% 5.3% 5.3%"),
        ("Average spending per member", "3,500 3,678 3,775 3,986 4,214 4,701"),
        ("Potential fitness market size (billion)", "46 63 42 80 105 160")]
hdr = ["Items", "2018E", "2019E", "2020E", "2021E", "2022E", "2024E"]
bounds = [45, 475, 556, 649, 746, 839, 935, 1048]
gt = s.shapes.add_table(13, 7, C.E(45), C.E(156), C.E(1003), C.E(23 + 12 * 27)); gt.name = "market size table"
tbl = gt.table; x = tbl._tbl
x.tblPr.set("firstRow", "0"); x.tblPr.set("bandRow", "0")
sid = x.tblPr.find(T.A + "tableStyleId")
if sid is None: sid = etree.SubElement(x.tblPr, T.A + "tableStyleId")
sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
for j in range(7): tbl.columns[j].width = C.E(bounds[j + 1] - bounds[j])
tbl.rows[0].height = C.E(23)
for i in range(1, 13): tbl.rows[i].height = C.E(27)
def border(cell, side, color, w=0.75):
    tcPr = cell._tc.get_or_add_tcPr()
    ln = etree.SubElement(tcPr, T.A + side); ln.set("w", str(int(w * 12700)))
    sf = etree.SubElement(ln, T.A + "solidFill"); etree.SubElement(sf, T.A + "srgbClr").set("val", color)
    # tcPr children must precede fills: move line before any fill
    for f in tcPr.findall(T.A + "solidFill") + tcPr.findall(T.A + "noFill"): tcPr.remove(f); tcPr.append(f)
def put(cell, text, color, bold=False, align="r", fill=None):
    cell.margin_left = C.E(10); cell.margin_right = C.E(8); cell.margin_top = 0; cell.margin_bottom = 0
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    if fill: cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(fill)
    else: cell.fill.background()
    p = cell.text_frame.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT if align == "r" else PP_ALIGN.LEFT
    r = p.add_run(); r.text = text; f = r.font; f.name = "Arial"; f.size = Pt(12); f.bold = bold; f.color.rgb = RGBColor.from_string(color)
for j, h in enumerate(hdr): put(tbl.cell(0, j), h, "FFFFFF", align="l" if j == 0 else "r", fill=RED)
for i, (lab, vals) in enumerate(rows, 1):
    fill = "F9D5D3" if i in (6, 11) else ("E8574C" if i == 12 else None)
    col = "FFFFFF" if i == 12 else GREY
    put(tbl.cell(i, 0), lab, col, bold=(i == 12), align="l", fill=fill)
    for j, v in enumerate(vals.split(), 1): put(tbl.cell(i, j), v, col, bold=(i == 12), fill=fill)
for j in range(7): border(tbl.cell(6, j), "lnB", "A6A6A6")
C.rect(686, 286, 61, 30, line=RED, lw=1.25, shape=MSO_SHAPE.OVAL, name="circle on 2020 penetration")
# ---- right: line chart
C.rect(1081, 155, 354, 22, fill=RED, name="chart header bar")
C.text(1091, 155, 340, 22, "Penetration yearly distribution", 13, "FFFFFF", align="l", name="chart header")
cd = XyChartData(); se = cd.add_series("Penetration")
for xv, yv in zip(range(1, 13), [10, 10, 20, 15, 10, 5, 5, 5, 5, 5, 5, 5]): se.add_data_point(xv, yv)
X0, Y0, X1, Y1 = 1081, 180, 1440, 438
gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, C.E(X0), C.E(Y0), C.E(X1 - X0), C.E(Y1 - Y0), cd); gf.name = "penetration line chart"
ch = gf.chart; ch.has_legend = False; ch.font.size = Pt(14); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor.from_string(GREY)
ax = ch.category_axis; ax.minimum_scale = 0; ax.maximum_scale = 12; ax.major_unit = 2; ax.has_major_gridlines = False
ay = ch.value_axis; ay.minimum_scale = 0; ay.maximum_scale = 20; ay.major_unit = 5; ay.has_major_gridlines = False
for a in (ax, ay): a.format.line.color.rgb = RGBColor.from_string("404040"); a.format.line.width = Pt(1)
pl = ch.plots[0]; sr = pl.series[0]; sr.smooth = False
sr.format.line.color.rgb = RGBColor.from_string(RED); sr.format.line.width = Pt(1.75)
sr.marker.style = XL_MARKER_STYLE.CIRCLE; sr.marker.size = 8
sr.marker.format.fill.solid(); sr.marker.format.fill.fore_color.rgb = RGBColor.from_string(RED); sr.marker.format.line.color.rgb = RGBColor.from_string(RED)
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
pa = ch._chartSpace.find(".//" + CN + "plotArea")
lay = pa.find(CN + "layout")
if lay is None: lay = etree.Element(CN + "layout"); pa.insert(0, lay)
for c in list(lay): lay.remove(c)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", ((1120 - X0) / (X1 - X0), (195 - Y0) / (Y1 - Y0), 300 / (X1 - X0), 200 / (Y1 - Y0))): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
C.rect(1093, 442, 342, 62, fill="F1EFF0", name="assumption box")
C.text(1098, 442, 332, 62, "We assume the penetration 2020\nfrom Feb. to April is 30% as 2019", 14, GREY, name="assumption text")
# ---- formula tree
BOX = "9B1C1F"
def fbox(x, y, w, h, runs, nm):
    C.rect(x, y, w, h, fill="FFFFFF", line=BOX, lw=1, name=nm + " box")
    sz = min(14, fit("".join(r for r, _ in runs), w - 16))
    C.text(x + 4, y, w - 6, h, [runs], sz, "1A1A1A", align="l", name=nm, wrap=True)
fbox(45, 509, 455, 26, [("Total population × Aged 20-50 / total population", {})], "formula population")
fbox(1206, 509, 228, 26, [("GDP ÷ Total population", {})], "formula GDP per person")
fbox(45, 553, 541, 26, [("Addressable population × ", {}), ("Gym membership penetration", {"color": "C8261C"})], "formula members")
fbox(794, 553, 641, 26, [("Fitness spending per member / GDP per person × ", {}), ("GDP per person", {"color": "C8261C"})], "formula spending")
fbox(452, 597, 575, 26, [("Total paid gym members × Average spending per member", {})], "formula market")
fbox(593, 638, 294, 27, [("Potential fitness market size", {})], "formula result")
for i, (ax_, y) in enumerate([(404, 537), (1355, 537), (518, 581), (952, 581), (740, 625)]):
    C.rect(ax_ - 5, y, 10, 13, fill=RED, shape=MSO_SHAPE.DOWN_ARROW, name="formula arrow %d" % (i + 1))
# ---- bullets
C.rect(46, 671, 1390, 105, fill="F4F2F3", name="takeaway box")
tb = C.text(58, 671, 1370, 105, ["We assume that the people aged 20-50 are the main addressable population, and the number is shrinking because of aging",
    "Affected by COVID-19, Gym membership penetration will decrease to 1.8% in 2020, and grow by 28% a year after 2020, as fast as it did in 2015-2018, and will stand at 6.0% from 2024",
    "Fitness spending per person will remain 5.3% of GDP per person, which is already comparable to other countries"], 14, "1A1A1A", align="l", name="takeaways")
for p in tb.text_frame.paragraphs:
    pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(26)))); pPr.set("indent", str(-int(C.E(20))))
    bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "•")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_bc20.py). Original flaws not copied: the last row's white text on pale salmon was barely legible (now on a stronger red); the page is a photo of a screen."
prs.save(out)
