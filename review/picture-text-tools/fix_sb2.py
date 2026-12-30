"""fix_sb2.py in.pptx photodir out.pptx : Shibaco reference slide 2 (executive summary) rebuilt natively.
The original slide is one picture; the PDF-style rebuild left text on the photo panels baked into pictures, the
year labels doubled (OCR text over the chart axis), the dashed boxes and axis lines traced as hundreds of glyph
freeforms, underlines and bold lost, '(A)'/'(C)' as plain text, the Chinese note as a picture. Now every element is
native and measured from the original picture (image px x 0.6497 / y 0.6455 to slide units): Arial 14 pt body,
16 pt column heads, 26 pt title, bold + underline as in the original, native column charts with the original
values, the four photo panels as pictures with their text removed (sb2_photos.py) and native white text on top.
The logo strip picture (with its footer bar) and the page number are kept."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from lxml import etree
import tn_native as T
T.FONT = "Arial"
from tn_native import Canvas, A
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
prs = Presentation(sys.argv[1]); PH = sys.argv[2]; s = prs.slides[1]
KEEP = {"Picture 429", "ocr b54"}
for sh in list(s.shapes):
    if sh.name not in KEEP: sh._element.getparent().remove(sh._element)
c = Canvas(prs, s)
SX, SY = 1471 / 2264, 827.4 / 1282
X = lambda v: v * SX; Y = lambda v: v * SY
def R(x0, y0, x1, y1, **k): return c.rect(X(x0), Y(y0), X(x1 - x0), Y(y1 - y0), **k)
RED = "C0301D"; REDT = "B02A1A"; NAVY = "1F2A7A"; GREY = "989898"; BLK = "000000"
def T_(x0, y0, x1, y1, paras, size=14, color=BLK, **k): return c.text(X(x0), Y(y0), X(x1 - x0), Y(y1 - y0), paras, size, color, **k)
def bullets(x0, y0, x1, y1, items, color=BLK, size=14, pitch=45.5, marl=33, bullet_x=None):
    """items: list of run lists; each item one bulleted paragraph; runs (text, opts)."""
    tb = T_(x0, y0, x1, y1, [[("", {})]], size, color, align="l", anchor="t")
    tf = tb.text_frame; p0 = tf.paragraphs[0]
    for r_ in list(p0.runs): r_._r.getparent().remove(r_._r)
    for k, runs in enumerate(items):
        p = p0 if k == 0 else tf.add_paragraph()
        p.line_spacing = Pt(Y(pitch) * 0.6527)
        pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(c.E(X(marl)))); pPr.set("indent", str(-c.E(X(marl))))
        bf = etree.SubElement(pPr, A + "buFont"); bf.set("typeface", "Arial")
        bc = etree.SubElement(pPr, A + "buChar"); bc.set("char", "•")
        for t, o in runs:
            r = p.add_run(); r.text = t; f = r.font; f.name = "Arial"; f.size = Pt(size); f.bold = o.get("b", False); f.underline = o.get("u", False)
            f.color.rgb = RGBColor.from_string(o.get("color", color))
    return tb
BU = {"b": True, "u": True}
# frame lines
R(0, 0, 2264, 1.6, fill="424242", name="top line")
R(0, 164, 2264, 168, fill="801C12", name="title rule")
R(0, 1232, 2264, 1234.5, fill="BDBDBD", name="footer rule")
c.text(X(57), Y(18), X(2180), Y(130), [[("Executive Summary: ", {"b": True}), ("By implementing our strategies of \u201cdeeper, closer and stronger\u201d, Genki will achieve 29.9 billion revenue in 2026", {})]],
       26, BLK, align="l", anchor="t", name="title", spacing=0.85)
# column heads
for cx, num, txt, tx in ((137, "1", "External Trends", 172), (605, "2", "Internal Performance", 640), (1267, "3", "Growth Strategy", 1302), (1778, "4", "Financial Projection", 1814)):
    c.rect(X(cx) - 9.5, Y(231) - 9.5, 19, 19, fill=RED, name="head number circle", shape=9)
    c.ctext(X(cx), Y(231), num, 10, "FFFFFF", w=19, h=19, bold=True, name="head number")
    T_(tx, 205, tx + 420, 258, txt, 16, REDT, align="l", bold=True, name="column head: " + txt)
# 1 external trends
T_(59, 284, 521, 324, [[("(previously much covered)", {})]], 14, BLK, name="previously much covered").text_frame.paragraphs[0].runs[0].font.italic = True
def head(x0, y0, x1, y1, txt, fill="FFFFFF"):
    R(x0, y0, x1, y1, fill=fill, line=GREY, lw=1.0, name="box: " + txt); T_(x0, y0, x1, y1, txt, 14, BLK, bold=True, name="head: " + txt)
head(57, 339, 521, 397, "Market & Competition")
R(59, 411, 521, 739, fill="FFFFFF", line=GREY, lw=1.0, name="box body")
bullets(75, 432, 500, 720, [[("Sugar-free has been growing fast and Genki has seized the opportunity", {})],
                            [("Genki faces ", {}), ("fierce competition with the F&B* giants", BU)]])
head(59, 753, 521, 810, "Consumer Insights")
R(59, 827, 521, 1153, fill="FFFFFF", line=GREY, lw=1.0, name="box body")
bullets(75, 868, 515, 1110, [[("Genki\u2019s TA are basically young consumers", {})],
                             [("KPCs: ", {}), ("convenience, health, flavor diversity and taste", BU)]])
# 2 internal performance
R(547, 284, 1085, 1151, fill="F4F4F4", name="panel: internal performance")
head(566, 300, 1058, 357, "Channels")
R(566, 370, 1058, 765, fill="F4F4F4", line=GREY, lw=1.0, name="box body")
bullets(580, 427, 1052, 712, [[("Genki is ", {}), ("particularly weak in M&Ps** of Tier3+ cities", BU)],
                              [("Genki\u2019s ", {}), ("distribution network is not reliable", BU), (" and leads to competitive risks from F&B giants", {})]], marl=31)
head(566, 777, 1058, 836, "Product Offerings")
R(566, 848, 1058, 949, fill="F4F4F4", line=GREY, lw=1.0, name="box body")
bullets(580, 857, 1052, 948, [[("Genki has not yet found a second best-seller", {})]], marl=31)
head(566, 963, 1058, 1021, "Branding")
R(566, 1034, 1058, 1136, fill="F4F4F4", line=GREY, lw=1.0, name="box body")
bullets(580, 1041, 1052, 1134, [[("Genki has little brand love despite high awareness", {})]], marl=31)
# divider and arrow
ln = c.line(X(1115), Y(283), X(1115), Y(1151), "C6C6C6", 1.0, name="dashed divider")
d = etree.SubElement(ln._element.spPr.find(A + "ln"), A + "prstDash"); d.set("val", "dash")
c.poly([(X(1108), Y(685)), (X(1131), Y(698.5)), (X(1108), Y(712))], RED, "arrow")
# 3 growth strategy
for y0, y1, fill in ((287, 518, "FDF2F2"), (532, 765, "FDF2F2"), (778, 1149, "F4F2FB")): R(1152, y0, 1717, y1, fill=fill, name="panel: strategy")
for cy, letter, txt, col in ((318, "A", "Go Deeper", REDT), (566, "B", "Stay Closer", REDT), (805, "C", "Be stronger", NAVY)):
    c.rect(X(1191) - 10, Y(cy) - 10, 20, 20, line=col, lw=1.0, name="letter circle", shape=9)
    c.ctext(X(1191), Y(cy), letter, 10, col, w=20, h=20, name="letter " + letter)
    T_(1222, cy - 22, 1600, cy + 22, txt, 14, col, align="l", bold=True, name="strategy: " + txt)
W = "FFFFFF"
for name, (x0, y0, x1, y1), title, ty, items, by in (
        ("photo_a", (1176, 340, 1694, 501), "M&P Penetration", 375, [[("Grasp 1.5 MN more M&P POS especially in Tier 3+ cities", {})]], 398),
        ("photo_b", (1176, 583, 1694, 750), "Vending Machines", 623, [[("Lay out 195k VMs*** in CBDs and schools in Tier1-1.5 cities", {})]], 646),
        ("photo_c1", (1176, 825, 1694, 978), "Product Diversification", 860, [[("Innovate & enrich soft drinks", {})], [("Explore healthy food market", {})]], 881),
        ("photo_c2", (1176, 985, 1694, 1134), "Brand Upgrade", 1017, [[("Establish spiritual bonds with target consumers", {})]], 1037)):
    pic = s.shapes.add_picture(os.path.join(PH, name + ".png"), c.E(X(x0)), c.E(Y(y0)), c.E(X(x1 - x0)), c.E(Y(y1 - y0))); pic.name = "photo panel " + title
    T_(x0, ty - 22, x1, ty + 22, title, 14, W, bold=True, name="photo head: " + title)
    bullets(x0 + 14, by, x1 - 6, y1, items, color=W, marl=27)
# 4 financial projection
head(1739, 289, 2210, 345, "# of POS Forecast")
head(1739, 661, 2210, 717, "Revenue Forecast")
for y0, y1 in ((372, 634), (743, 1145)):
    b = R(1739, y0, 2208, y1, line="A8281B", lw=1.25, dash="dash", name="dashed box")
for y, t in ((402, "(mn POS)"), (773, "(bn RMB)")):
    T_(1753, y - 20, 2000, y + 20, t, 14, BLK, align="l", name=t).text_frame.paragraphs[0].runs[0].font.italic = True
T_(1790, 812, 1910, 856, "CAGR", 14, BLK, bold=True, name="cagr")
for cx, t in ((1977, "38%"), (2097, "26%")):
    c.rect(X(cx - 45), Y(833 - 23), X(90), Y(46), line=BLK, lw=1.0, name="cagr ellipse", shape=9)
    T_(cx - 45, 811, cx + 45, 856, t, 14, BLK, name="cagr " + t)
def chart(vals, x0, y0, x1, y1, axis_y, top, unit, name):
    cd = CategoryChartData(); cd.categories = ["2021A", "2024E", "2026E"]; cd.add_series(name, vals)
    gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, c.E(X(x0)), c.E(Y(y0)), c.E(X(x1 - x0)), c.E(Y(y1 - y0)), cd); gf.name = name
    ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(14); ch.font.name = "Arial"
    pl = ch.plots[0]; pl.gap_width = 89; pl.vary_by_categories = False
    ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RGBColor.from_string(RED)
    dl = ser.data_labels; dl.show_value = True; dl.position = XL_LABEL_POSITION.OUTSIDE_END; dl.font.size = Pt(14); dl.number_format = "0.0#" if unit else "0.0"; dl.number_format_is_linked = False
    va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = top; va.has_major_gridlines = False
    va.tick_label_position = XL_TICK_LABEL_POSITION.NONE; va.major_tick_mark = XL_TICK_MARK.NONE; va.format.line.fill.background()
    ca = ch.category_axis; ca.major_tick_mark = XL_TICK_MARK.NONE; ca.format.line.color.rgb = RGBColor(0, 0, 0); ca.format.line.width = Pt(1.0)
    ca.tick_labels.font.size = Pt(14)
    inner_top = axis_y - top * (axis_y - unit[1]) / unit[0]
    lay = etree.Element(C + "layout"); ml = etree.SubElement(lay, C + "manualLayout")
    etree.SubElement(ml, C + "layoutTarget").set("val", "inner")
    for t in ("xMode", "yMode"): etree.SubElement(ml, C + t).set("val", "edge")
    for t, v in zip(("x", "y", "w", "h"), ((1795 - x0) / (x1 - x0), (inner_top - y0) / (y1 - y0), (2157 - 1795) / (x1 - x0), (axis_y - inner_top) / (y1 - y0))):
        etree.SubElement(ml, C + t).set("val", "%.4f" % v)
    pa = ch._chartSpace.find(".//" + C + "plotArea"); old = pa.find(C + "layout")
    if old is not None: pa.remove(old)
    pa.insert(0, lay)
    return gf
chart((1.16, 2.08, 2.86), 1760, 395, 2190, 615, 560, 3.3, (2.86, 439), "chart: # of POS")
chart((7.1, 18.7, 29.9), 1760, 860, 2190, 1125, 1068, 34.5, (29.9, 918), "chart: revenue")
for ch_ in [sh for sh in s.shapes if sh.name == "chart: # of POS"]:
    ch_.chart.plots[0].series[0].data_labels.number_format = "0.00"
for ch_ in [sh for sh in s.shapes if sh.name == "chart: revenue"]:
    ch_.chart.plots[0].series[0].data_labels.number_format = "0.0"
# note, source, footer mark
T_(61, 1190, 1500, 1228, [[("Note: *F&B: Food & Beverage; **M&P:", {}), ("\u592b\u59bb\u8001\u5a46\u5e97", {}), ("; ***VM: vending machines", {})]], 11, BLK, align="l", name="note")
T_(60, 1244, 900, 1276, "Source: SHIBA analysis", 11, BLK, align="l", name="source")
prs.save(sys.argv[3])
