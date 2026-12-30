"""fix_ba5.py in.pptx out.pptx n5_native.png crops/ : BASIL slide 5 (supply-demand by segment) redrawn natively.
The rebuilt slide was a page snapshot under OCR text (axis labels at mixed sizes, 'Household' smeared, the right
panels only in pixels). Now four native charts: vacancy/occupancy columns (values measured from the original bars:
China Life 750 + 3,850, Taikang 10,600 + 32,200; the original prints no values), the 2030E income bar (58/212/39),
the mid-end occupancy columns (Dajia 68,000 + 10,000, Guangda 40,700 + 19,300, measured), the Hong Kong line chart
(1,380/1,680/1,990/2,230 vs 76/77/77/78). The China heat map and its legend keys are a crop of the original."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE
from lxml import etree
sys.path.insert(0, "/tmp/ba/tools"); from ba_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[4]; P = Page(prs, s, native, crops); C = P.C
P.frame("Market Analysis", ["The supply-demand dynamics vary across different segments of the senior living & care market,", "indicating differing development potentials for Taikang."],
        "Source: iResearch, Jones Lang LaSalle IP, Inc., iiMedia Group, Basil Analysis", "4")
B = {"b": True}
def shadow(sh):
    ef = etree.SubElement(sh._element.spPr, T.A + "effectLst"); o = etree.SubElement(ef, T.A + "outerShdw")
    for k, v in (("blurRad", "25400"), ("dist", "19050"), ("dir", "2700000"), ("algn", "tl"), ("rotWithShape", "0")): o.set(k, v)
    c = etree.SubElement(o, T.A + "srgbClr"); c.set("val", "000000"); etree.SubElement(c, T.A + "alpha").set("val", "25000")
    return sh
for x0, x1, t in ((30, 723, "Income Level"), (748, 1441, "City")):
    shadow(C.rect(x0, 143, x1 - x0, 52, fill="EFEFEF", name=t + " header")); C.text(x0, 143, x1 - x0, 52, t, 16, "000000", bold=True, name=t + " header text")
for x in (202, 553, 917, 1282): C.rect(x - 1.5, 195, 3, 40, fill="E3E3E3", name="header link")
for x0, x1, t in ((30, 375, "High-end Market"), (382, 723, "Mid-end Market"), (745, 1088, "Hong Kong"), (1097, 1441, "Tier 2-3")):
    shadow(C.rect(x0, 235, x1 - x0, 48, fill="EFEFEF", name=t + " header")); C.text(x0, 235, x1 - x0, 48, t, 17, "000000", bold=True, name=t + " header text")
for cx, t in ((202, "Vacancy Situation in 2 Leading High-end\nInstitutions"), (553, "2030E Monthly Household Income in\nUrban Area"),
              (917, "65+ Population versus Capacity of\nEldercare Home in Hong Kong"), (1269, "Distribution of 60+ Population and\nEldercare Enterprises"),
              (553, "Occupancy Situation in 2 Mid-end\ninstitutions")):
    y = 293 if "Mid-end\ninst" not in t else 455
    C.text(cx - 175, y, 350, 40, t, 11.5, "404040", name="chart title " + t.split("\n")[0], spacing=0.9)
def base(ch, size=9.5):
    ch.font.size = Pt(size); ch.font.name = "Calibri"; ch.font.color.rgb = RGBColor.from_string("404040"); no_grid(ch)
    for a in (ch.value_axis, ch.category_axis): a.format.line.color.rgb = RGBColor.from_string("7F7F7F")
# A: high-end vacancy/occupancy
F = (40, 345, 378, 625); cd = CategoryChartData(); cd.categories = ["China Life Caregarden", "Taikang Community"]
cd.add_series("Occupancy", (750, 10600)); cd.add_series("Vacancy", (3850, 32200))
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "high-end vacancy chart"; ch = g.chart; base(ch)
va = ch.value_axis; va.maximum_scale = 45000; va.major_unit = 5000; va.minimum_scale = 0; va.tick_labels.number_format = "#,##0"; va.tick_labels.number_format_is_linked = False
ch.plots[0].gap_width = 72; fill(ch.plots[0].series[0].format, "C00000"); fill(ch.plots[0].series[1].format, "E8E8E8")
ch.has_legend = True; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(9.5)
layout(ch, (93, 360, 375, 603), F); legend_at(ch, (108, 347, 205, 393), F)
lg = ch._chartSpace.find(".//" + CN + "legend")
# legend order Vacancy above Occupancy as in the original: reverse via series order in legend isn't settable; keep
# B1: 2030E income bar
F = (380, 330, 725, 380); cd = CategoryChartData(); cd.categories = ["2030E"]
for n, v in (("High-Income (Monthly >20K)", 58), ("Mid-Income (Monthly 8K-20K)", 212), ("Low-Income (Monthly <8K)", 39)): cd.add_series(n, (v,))
g = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "2030E household income bar"; ch = g.chart; base(ch, 9.5)
ch.value_axis.visible = False; ch.value_axis.maximum_scale = 309; ch.value_axis.minimum_scale = 0
pl = ch.plots[0]; pl.gap_width = 20; pl.has_data_labels = True; pl.data_labels.position = XL_LABEL_POSITION.CENTER; pl.data_labels.font.size = Pt(9.5)
for sr, col, tc in zip(pl.series, ("BFBFBF", "C00000", "EDEDED"), ("262626", "FFFFFF", "404040")):
    fill(sr.format, col); sr.data_labels.font.color.rgb = RGBColor.from_string(tc); sr.data_labels.font.size = Pt(9.5); sr.data_labels.show_value = True
    sr.data_labels._element.find(".//" + T.A + "bodyPr").set("wrap", "none")
ch.has_legend = False; layout(ch, (428, 335, 722, 376), F)
for i, (col, t) in enumerate((("BFBFBF", "High-Income (Monthly >20K)"), ("C00000", "Mid-Income (Monthly 8K-20K)"), ("EDEDED", "Low-Income (Monthly <8K)"))):
    C.rect(474, 383 + i * 21, 17, 13, fill=col, name="income legend key")
    tb = C.text(498, 380 + i * 21, 220, 19, t, 9.5, "404040", align="l", name="income legend " + t); tb.text_frame.paragraphs[0].runs[0].font.name = "Calibri"
# B2: mid-end occupancy
F = (392, 482, 726, 625); cd = CategoryChartData(); cd.categories = ["Dajia", "Guangda"]
cd.add_series("Occupancy", (68000, 40700)); cd.add_series("Vacancy", (10000, 19300))
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "mid-end occupancy chart"; ch = g.chart; base(ch)
va = ch.value_axis; va.maximum_scale = 80000; va.major_unit = 20000; va.minimum_scale = 0; va.tick_labels.number_format = "#,##0"; va.tick_labels.number_format_is_linked = False
ch.plots[0].gap_width = 72; fill(ch.plots[0].series[0].format, "C00000"); fill(ch.plots[0].series[1].format, "E8E8E8")
ch.has_legend = True; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(9.5)
layout(ch, (446, 492, 630, 604), F); legend_at(ch, (633, 538, 726, 585), F)
# C: Hong Kong line chart
F = (735, 352, 1092, 626); cd = CategoryChartData(); cd.categories = ["2020", "2024", "2028", "2032"]
cd.add_series("65+ population ('000)", (1380, 1680, 1990, 2230)); cd.add_series("Eldercare home capacity ('000 beds)", (76, 77, 77, 78))
g = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "Hong Kong population vs capacity chart"; ch = g.chart; base(ch)
va = ch.value_axis; va.maximum_scale = 2500; va.major_unit = 500; va.minimum_scale = 0; va.tick_labels.number_format = "#,##0"; va.tick_labels.number_format_is_linked = False
ch.has_legend = False
for sr, col, mk in zip(ch.plots[0].series, ("BFBFBF", "C00000"), (XL_MARKER_STYLE.NONE, XL_MARKER_STYLE.CIRCLE)):
    sr.smooth = False; sr.format.line.color.rgb = RGBColor.from_string(col); sr.format.line.width = Pt(1.5)
    sr.marker.style = mk
    if mk != XL_MARKER_STYLE.NONE:
        sr.marker.size = 5; fill(sr.marker.format, col); sr.marker.format.line.color.rgb = RGBColor.from_string(col)
    sr.data_labels.show_value = True; sr.data_labels.position = XL_LABEL_POSITION.ABOVE; sr.data_labels.font.size = Pt(9.5 if col == "BFBFBF" else 7)
    sr.data_labels.number_format = "#,##0"; sr.data_labels.number_format_is_linked = False
vx = ch._chartSpace.find(".//" + CN + "valAx"); cb = vx.find(CN + "crossBetween")
if cb is None:
    cb = etree.Element(CN + "crossBetween"); anchor = vx.find(CN + "crosses") if vx.find(CN + "crosses") is not None else vx.find(CN + "crossesAt"); anchor.addnext(cb)
cb.set("val", "midCat")
layout(ch, (791, 364, 1071, 598), F)
ch.plots[0].series[0].points[0].data_label.position = XL_LABEL_POSITION.RIGHT
# D: Tier 2-3 map crop and legend
P.picture(P.ncrop((1098, 336, 1443, 590)), (1098, 336, 1443, 590), "China 60+ population and eldercare enterprises map (crop of the original)")
P.picture(P.ncrop((1328, 592, 1420, 630)), (1328, 592, 1420, 630), "map legend keys (crop of the original)")
C.text(1124, 591, 210, 19, "Population aged 60 and above", 10, "404040", align="l", name="map legend population")
C.text(1124, 611, 210, 19, "No. of elderly care enterprises", 10, "404040", align="l", name="map legend enterprises")
# bottom panels
panels = ((30, 372, [[("The occupancy rate of high-end elderly care communities with monthly fees over ¥ 10,000 is around 30%", {})], [("Excess supply", B), (" at this stage", {})]]),
          (383, 723, [[("In 2030, over 68% of family is estimated to have over 8k monthly income, indicating ", {}), ("great demand potential", B), (" for mid-end market", {})], [("Higher occupancy rate at this stage", {})]]),
          (752, 1092, [[("The 65+ population is projected to increase by 46.3%, while the number of eldercare home beds is expected to increase by only 0.24%", {})], [("Significant ", {}), ("shortage", B), (" of supply", {})]]),
          (1101, 1441, [[("Eldercare enterprises mainly concentrated in tier 1 cities", {})], [("Severe aging in tier 2-3 cities", {})], [("Mismatch", B), (" in Eldercare Demand and Supply in Tier 2-3 Cities", {})]]))
for x0, x1, paras in panels:
    C.rect(x0, 632, x1 - x0, 138, fill="F0F0F0", name="takeaway panel")
    P.bullets(x0 + 15, 642, x1 - x0 - 20, 128, paras, 12, nm="takeaway bullets", marl=19, ind=19, spacing=1.12)
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_ba5.py). Bar heights on the two column charts were measured from the original (it prints no values). Original flaws kept out: the screen-recorder tag and scroll bar over the source line. The original's map title misspells 'Eldercare' as 'Eldecare'; corrected."
prs.save(out)
