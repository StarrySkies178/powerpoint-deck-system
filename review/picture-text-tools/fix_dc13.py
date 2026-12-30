"""fix_dc13.py in.pptx out.pptx : DoubleClick reference slide 13, everything but the scenario chart (made native in
v2.218) redrawn natively from the original page (native image 1830 px wide, x 0.8038 to slide units). The rebuild
had the waterfall traced (bars as freeforms, 26 / 127 / 350 as glyph pieces), the subtitle split with 'RMB' over
'year', the COVID box and the right column with lost bullets, wrong bold and 9-10 pt pieces. Now: title, red band,
section heads with red rules, both subtitles, the Capex row, the two boxes with their red bold phrases, the dashed
divider, the right column (Key assumptions / Value creation levers) as bulleted paragraphs, notes and source, and the
waterfall as a native stacked column chart (an invisible base series and the steps 290, +350, +127, +26 = 793).
The original draws the steps not to scale (the +350 step is shorter than the 290 bar); here they are to scale.
Arial as in the original (title 25 pt, heads 13.5 pt bold, body 13.5 pt, chart text 12 pt)."""
import sys, os, copy
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
prs = Presentation(sys.argv[1]); s = prs.slides[12]; W = prs.slide_width / 1471
KEEP = {"chart: 5 years revenue forecast", "Picture 151", "Picture 154", "ocr b1"}
for sh in list(s.shapes):
    if sh.name not in KEEP: sh._element.getparent().remove(sh._element)
c = Canvas(prs, s)
RED, TXT, GREY = "D7191F", "262626", "7F7F7F"
RB = {"b": True, "color": RED}
def para_box(x, y, w, h, paras, size=13.5, bullets=True, anchor="t", name=None, gap=6, marl=31, spacing=1.0):
    tb = c.text(x, y, w, h, [[(t, {k: v for k, v in o.items() if k != "i"}) for t, o in p] for p in paras], size, TXT, align="l", anchor=anchor, name=name, spacing=spacing)
    for pi, (p, para) in enumerate(zip(paras, tb.text_frame.paragraphs)):
        if pi: para.space_before = Pt(gap)
        for (t, o), r in zip(p, para.runs):
            if o.get("i"): r.font.italic = True
        if bullets and not (p and p[0][1].get("head")):
            pPr = para._p.get_or_add_pPr(); pPr.set("marL", str(c.E(marl))); pPr.set("indent", str(-c.E(marl)))
            bc_ = etree.SubElement(pPr, A + "buClr"); etree.SubElement(bc_, A + "srgbClr", val=TXT); etree.SubElement(pPr, A + "buFont").set("typeface", "Arial"); etree.SubElement(pPr, A + "buChar").set("char", "\u2022")
    return tb
def shadow(sh):
    sp = sh._element.spPr; ef = etree.SubElement(sp, A + "effectLst")
    os_ = etree.SubElement(ef, A + "outerShdw", blurRad="38100", dist="38100", dir="2700000", algn="tl", rotWithShape="0")
    clr = etree.SubElement(os_, A + "srgbClr", val="000000"); etree.SubElement(clr, A + "alpha", val="35000")
# title, band, heads
c.text(25, 8, 1290, 100, ["We foresee Supermonkey\u2019s rapid growth in 5 years, with store expansion",
       "being the key revenue driver followed by improved service and CRM"], 25, "000000", align="l", anchor="t", name="title", spacing=0.95)
c.poly([(0, 109), (1428, 109), (1422, 122.5), (0, 122.5)], RED, "title band")
c.text(43, 150, 990, 25, "SM\u2019s revenue is expected to achieve 793M in 2024 with store expansion being the key revenue driver", 13.5, "000000", align="l", bold=True, name="head: revenue")
c.text(1114, 150, 300, 25, "Assumptions and levers", 13.5, "000000", align="l", bold=True, name="head: assumptions")
for x0, x1 in ((35, 1023), (1092, 1422)): c.rect(x0, 175.5, x1 - x0, 2, fill=RED, name="head rule")
c.text(39, 190, 500, 24, "5 years revenue forecast (Mn RMB / year), \u201919-\u201924E:", 12, TXT, align="l", name="subtitle: forecast")
c.text(588, 188, 460, 50, ["Contribution of different strategies to the revenue", "growth in base case (Mn RMB / year), \u201919-\u201924E:"], 12, TXT, align="l", anchor="t", name="subtitle: contribution", spacing=0.98)
# capex row
r = c.text(41, 607, 90, 26, "Capex:", 14, "000000", align="l", bold=True, name="capex label"); r.text_frame.paragraphs[0].runs[0].font.italic = True
for cx, v in ((152.7, "8.8"), (228.5, "41.7"), (321.5, "49.8"), (401, "30.0"), (482, "29.5")): c.ctext(cx, 620, v, 14, TXT, w=70, name="capex " + v)
# boxes
b1 = c.rect(35.5, 646, 492.5, 117, fill="FFFFFF", line="6E6E6E", lw=1.0, name="box: covid"); shadow(b1)
para_box(43, 652, 480, 110, [[("The spread of COVID-19 slows down store expansion and operation growth ", {}), ("in 2020", RB), (", while revenue is expected to ", {}), ("boost in next 4-5 years", RB)],
                             [("Over ", {}), ("160 Mn Capex", RB), (" is required for expansion", {})]], name="box text: covid", marl=29)
b2 = c.rect(579.6, 644.3, 461, 118, fill="FFFFFF", line="000000", lw=1.5, name="box: store expansion"); shadow(b2)
para_box(589, 652, 448, 108, [[("Store expansion", RB), (" is the fundamental strategy to drive revenue growth, for the value of ", {}), ("service improvement", RB), (" and ", {}), ("CRM", RB), (" hinges on it", {})]],
         anchor="m", name="box text: store expansion", marl=33)
ln = c.line(1068.5, 186, 1068.5, 765, "C8C8C8", 1.0, name="dashed divider"); etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash")
# right column
H = {"b": True, "i": True, "head": True}
para_box(1100, 198, 322, 570, [[("Key assumptions:", H)],
    [("Total Revenue = New store revenue + Existed store revenue", {})],
    [("New store revenue= # of new stores \u00d7 capacity as % of fully operated store\u00d7 revenue/store/year", {})],
    [("Existed store revenue= # of existed stores\u00d7 revenue/store/year", {})],
    [("Value creation levers:", H)],
    [("Close connection with real estate managements", {})], [("Effective partner and talents management", {})],
    [("Innovative course R&D", {})], [("Improving store efficiency", {})], [("Advanced technology infrastructure", {})]], name="assumptions and levers", marl=33, gap=4.5)
# footer
c.rect(0, 792.5, 1471, 1.2, fill="BDBDBD", name="footer rule")
r = c.text(25, 776, 400, 18, "Notes: See Appendix 5 for details", 9.5, TXT, align="l", name="notes"); r.text_frame.paragraphs[0].runs[0].font.italic = True
c.text(28, 800, 400, 18, "Source: Double-click analysis", 9.5, TXT, align="l", name="source")
# waterfall
X0, Y0, X1, Y1 = 585, 220, 1045, 625
CX = [632.2, 719.8, 806.6, 890.2, 981.1]; SP = 87.2; AX, SC, TOP = 569, 0.4, 850
cd = CategoryChartData(); cd.categories = ["2019", "Store\nExpansion", "Service\nImprove", "CRM", "2024E"]
cd.add_series("base", (0, 290, 640, 767, 0)); cd.add_series("Mn RMB", (290, 350, 127, 26, 793))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, c.E(X0), c.E(Y0), c.E(X1 - X0), c.E(Y1 - Y0), cd); gf.name = "chart: contribution waterfall"
ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(12); ch.font.name = "Arial"; ch.font.color.rgb = RGBColor.from_string(TXT)
pl = ch.plots[0]; pl.gap_width = 156; pl.overlap = 100
base, val = pl.series; base.format.fill.background(); base.format.line.fill.background()
COLS = ["DEDDDB", "DD1D14", "A5A5A5", "A5A5A5", "808080"]
for i, col in enumerate(COLS):
    pt = val.points[i]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor.from_string(col); pt.format.line.fill.background()
dl = val.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.CENTER; dl.font.size = Pt(12); dl.font.bold = True; dl.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
dls = val._element.find(C + "dLbls")
def dlbl(i, dy=None, fill=None, color=None):
    d = etree.Element(C + "dLbl"); etree.SubElement(d, C + "idx").set("val", str(i))
    if dy is not None:
        lay = etree.SubElement(d, C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
        etree.SubElement(ml, C + "x").set("val", "0"); etree.SubElement(ml, C + "y").set("val", "%.4f" % dy)
    for tag in ("numFmt",):
        src = dls.find(C + tag)
        if src is not None: d.append(copy.deepcopy(src))
    if fill:
        sp = etree.SubElement(d, C + "spPr"); etree.SubElement(etree.SubElement(sp, A + "solidFill"), A + "srgbClr", val=fill)
    tx = etree.SubElement(d, C + "txPr"); etree.SubElement(tx, A + "bodyPr"); etree.SubElement(tx, A + "lstStyle"); p = etree.SubElement(tx, A + "p")
    pp = etree.SubElement(p, A + "pPr"); dr = etree.SubElement(pp, A + "defRPr", sz="1200", b="1")
    etree.SubElement(etree.SubElement(dr, A + "solidFill"), A + "srgbClr", val=color or "FFFFFF"); etree.SubElement(dr, A + "latin", typeface="Arial")
    etree.SubElement(p, A + "endParaRPr", lang="en-US")
    etree.SubElement(d, C + "dLblPos").set("val", "ctr")
    for tag, v in (("showLegendKey", "0"), ("showVal", "1"), ("showCatName", "0"), ("showSerName", "0"), ("showPercent", "0"), ("showBubbleSize", "0")):
        etree.SubElement(d, C + tag).set("val", v)
    first = [e for e in dls if e.tag != C + "dLbl"][0]; first.addprevious(d)
H_ = Y1 - Y0
etree.SubElement(dls, C + "showLeaderLines").set("val", "0")
dlbl(0, -(290 * SC / 2 + 13) / H_, color=TXT); dlbl(4, -(793 * SC / 2 + 13) / H_, color=TXT); dlbl(3, None, fill="A5A5A5")
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = TOP
ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = RGBColor(0x76, 0x76, 0x76); ca.format.line.width = Pt(1.25)
ca.tick_labels.font.size = Pt(12)
lay = etree.Element(C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
for tag, v in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge")): etree.SubElement(ml, C + tag).set("val", v)
ix0, ix1, iy0 = CX[0] - SP / 2, CX[-1] + SP / 2, AX - TOP * SC
for tag, v in zip(("x", "y", "w", "h"), ((ix0 - X0) / (X1 - X0), (iy0 - Y0) / H_, (ix1 - ix0) / (X1 - X0), (AX - iy0) / H_)): etree.SubElement(ml, C + tag).set("val", "%.4f" % v)
pa = ch._chartSpace.find(".//" + C + "plotArea"); old = pa.find(C + "layout")
if old is not None: pa.remove(old)
pa.insert(0, lay)
# dashed connectors between the steps
BW = 34
for i, lvl in ((0, 290), (1, 640), (2, 767), (3, 793)):
    y = AX - lvl * SC; ln = c.line(CX[i] + BW / 2, y, CX[i + 1] - BW / 2, y, "595959", 1.0, name="waterfall connector")
    etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash").set("val", "dash")
prs.save(sys.argv[2])
