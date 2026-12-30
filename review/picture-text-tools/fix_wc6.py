"""fix_wc6.py in.pptx out.pptx n6.jpg crops/ : WhyConsulting slide 6 (Pagoda market position) redrawn natively.
The rebuilt slide had OCR text over picture pieces: 'Caiy' for the 4.1 circle, '# store' half gone, '(unit)' lost,
'City tier distriouuan', 'xianfeng', the 88%/96% shares at 5 pt, '29 29', '36 36', the footer smeared. Now native:
title, both section heads with the red arrow and red frame, the share mekko (column and segment edges measured), its
legend and labels, the rev/store and store columns with the two red circles, the tier/function bar rows, the
disposable-income columns (29/41, 36/52 thousand RMB) as a native chart with dashed guide and axis break, the
white-space panels with icon crops, the takeaway, source and the footer logos (crops)."""
import sys, numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_TICK_MARK, XL_TICK_LABEL_POSITION
from lxml import etree
sys.path.insert(0, "/tmp/h3/tools"); import tn_native as T
T.FONT = "Arial"
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[5]
for sh in list(s.shapes): sh._element.getparent().remove(sh._element)
s.background.fill.solid(); s.background.fill.fore_color.rgb = RGBColor.from_string("FFFFFF")
C = T.Canvas(prs, s); NAT = Image.open(native).convert("RGB"); SC = NAT.size[0] / 1471
INK, RED, DG, MG, LG = "1A1A1A", "CD0102", "605B5F", "999498", "D6D6D6"
B = {"b": True}; RB = {"b": True, "color": RED}; RR = {"color": RED}
CN = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
def ncrop(b): return NAT.crop(tuple(int(round(v * SC)) for v in b))
def pic(b, nm, tight=True, thr=700):
    if tight:
        a = np.array(ncrop(b)).astype(int); m = a.sum(2) < thr; ys, xs = np.where(m)
        b = (b[0] + (xs.min() - 1) / SC, b[1] + (ys.min() - 1) / SC, b[0] + (xs.max() + 2) / SC, b[1] + (ys.max() + 2) / SC)
    p = "%s/%s.png" % (crops, nm.replace(" ", "_")); ncrop(b).save(p)
    sh = s.shapes.add_picture(p, C.E(b[0]), C.E(b[1]), C.E(b[2] - b[0]), C.E(b[3] - b[1])); sh.name = nm + " (crop of the original)"
def italic(tb):
    for p in tb.text_frame.paragraphs:
        for r in p.runs: r.font.italic = True
    return tb
def dash(ln, k="dash"): etree.SubElement(ln._element.spPr.find(T.A + "ln"), T.A + "prstDash").set("val", k); return ln
C.text(44, 8, 1400, 90, ["Pagoda is the leading player in fruit specialty market, and T3-5 cities and shopping", "center of T1-2 cities are white spaces to be filled"], 24, INK, align="l", name="title", spacing=0.98)
C.rect(0, 103, 1432, 2.5, fill="C00000", name="title rule")
# ---- left
C.text(44, 155, 640, 32, "Pagoda is leading in the fragmented market", 16, INK, align="l", bold=True, name="left heading"); C.line(44, 193, 686, 193, "404040", 1.75, name="left heading rule")
C.poly([(697, 181), (709, 193), (697, 205)], "C50408", name="section arrow")
C.text(54, 213, 620, 28, "Competition landscape of fruit specialty chain segment", 14, INK, align="l", bold=True, name="mekko title")
for x, col, t in ((55, RED, "Pagoda"), (148, DG, "Xianfeng"), (248, "808080", "Greenery")):
    C.rect(x, 261, 20, 14, fill=col, name="mekko legend key " + t); C.text(x + 27, 257, 80, 22, t, 11.5, INK, align="l", name="mekko legend " + t)
C.rect(49, 295, 381, 255, fill=LG, name="mekko others"); C.text(49, 295, 381, 255, "87.6%", 13, "404040", name="mekko others share")
for y0, y1, col, lab, tc in ((295, 438, RED, "7%", "FFFFFF"), (438, 506, MG, "3.3%", "FFFFFF"), (506, 537, "ACACAC", "1.5%", "FFFFFF"), (537, 543, "C1BFC2", None, None), (543, 550, LG, None, None)):
    C.rect(431, y0, 51, y1 - y0, fill=col, line="FFFFFF", lw=0.5, name="mekko CR5 segment " + (lab or "0.3%"))
    if lab: C.text(431, y0, 51, y1 - y0, lab, 11, tc, name="mekko CR5 label " + lab)
C.line(46, 550, 486, 550, "404040", 1.25, name="mekko baseline")
C.text(487, 509, 44, 18, "0.3%", 11, INK, align="l", name="share 0.3% a"); C.text(487, 528, 44, 18, "0.3%", 11, INK, align="l", name="share 0.3% b")
C.line(482, 540, 489, 534, "404040", 0.75, name="share leader a"); C.line(482, 546, 489, 540, "404040", 0.75, name="share leader b")
C.ctext(239, 567, "Others", 13, INK, w=120, h=22, name="mekko others label"); C.ctext(456, 567, "CR5", 13, INK, w=80, h=22, name="mekko CR5 label")
C.ctext(545, 272, "Rev./store", 13, INK, w=110, h=22, name="rev per store head"); italic(C.ctext(545, 291, "(million RMB)", 11, "8C8C8C", w=110, h=20, name="rev per store unit"))
C.ctext(647, 272, "# store", 13, INK, w=90, h=22, name="store count head"); italic(C.ctext(647, 291, "(unit)", 11, "8C8C8C", w=90, h=20, name="store count unit"))
for cx, t in ((545, "4.1"), (647, "4800")):
    C.rect(cx - 30, 364, 60, 36, line=RED, lw=1.5, shape=MSO_SHAPE.OVAL, name="highlight circle " + t); C.ctext(cx, 382, t, 14, INK, w=60, h=24, name="value " + t)
for y, a_, b_ in ((474, "3.5", "2100"), (522, "3.0", "820")):
    C.ctext(545, y, a_, 14, INK, w=60, h=24, name="value " + a_); C.ctext(647, y, b_, 14, INK, w=70, h=24, name="value " + b_)
tb = C.text(55, 583, 620, 190, [[("The fruit specialty chain market is ", {}), ("highly fragmented", RB), (",  within which Pagoda is ", {}), ("the leading player", RB), (" in this market in terms of revenue/store and store numbers", {})],
        [("Pagoda kept outperforming its competitors mainly due to the ", {}), ("first mover advantage", RB), (" (Pagoda was established in 2001 V.S. Xianfeng 2006) and ", {}), ("strong supply chain", RB), (" (full-value-chain coverage and consistent standard)", {})]],
        14, INK, align="l", anchor="t", name="left takeaways", spacing=1.0)
for p in tb.text_frame.paragraphs:
    pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(C.E(24)))); pPr.set("indent", str(-int(C.E(24))))
    sa = etree.SubElement(pPr, T.A + "spcBef"); etree.SubElement(sa, T.A + "spcPts").set("val", "600")
    bc = etree.SubElement(pPr, T.A + "buClr"); etree.SubElement(bc, T.A + "srgbClr").set("val", RED)
    bu = etree.SubElement(pPr, T.A + "buFont"); bu.set("typeface", "Arial"); etree.SubElement(pPr, T.A + "buChar").set("char", "►")
# ---- right
C.rect(703, 142, 729, 648, line="C50408", lw=1.5, name="right frame")
C.text(727, 155, 690, 32, "There are still untapped white spaces to be seized", 16, INK, align="l", bold=True, name="right heading"); C.line(723, 193, 1422, 193, "C50408", 1.25, name="right heading rule")
for x0, x1, t in ((826, 1115, "City tier distribution"), (1131, 1422, "Function area distribution")):
    C.rect(x0, 208, x1 - x0, 24, fill=MG, name=t + " header"); C.text(x0, 208, x1 - x0, 24, t, 13, "FFFFFF", bold=True, name=t + " header text")
    C.line(x0, 236, x1, 236, MG, 1.0, name=t + " header rule")
for y, nm, (tv, tx), (fv, fx), col in ((282, "Pagoda", ("88%", 1064), ("83%", 1359), RED), (331, "Xianfeng", ("96%", 1113), ("91%", 1399), "837E82"), (380, "Greenery", ("65%", 1020), ("95%", 1413), "7F7D80")):
    C.text(712, y - 16, 106, 30, nm, 13.5, INK, align="r", bold=True, name="player " + nm)
    for x0, x1, val, vx, lab in ((826, 1115, tv, tx, "T 1-2 cities"), (1131, 1422, fv, fx, "Residential area")):
        C.rect(x0, y - 2, x1 - x0, 7, fill="E3E1E3", name="bar track " + nm)
        C.rect(x0, y - 2, vx - x0, 7, fill=col, name="bar " + nm + " " + lab)
        C.text(x0, y - 27, 150, 22, lab, 11.5, INK, align="l", bold=True, name="bar label " + nm + " " + lab)
        C.text(vx - 70, y - 27, 66, 22, val, 12, INK, align="r", bold=True, name="bar value " + nm + " " + lab)
C.text(712, 413, 100, 48, "White\nspaces", 13.5, INK, align="r", bold=True, name="white spaces label", spacing=0.98)
for x0, x1 in ((826, 1115), (1131, 1422)):
    C.poly([(x0, 413), (x0 + 15, 399), (x1 - 15, 399), (x1, 413)], "EFEFEF", name="white space tab") if False else None
    dash(C.line(x0, 410, x1, 397, "BFBFBF", 1.0, name="white space taper"), "sysDash")
    C.rect(x0, 413, x1 - x0, 240, fill="FBF9FB", name="white space panel")
    C.rect(x0 - 2, 413, 2.5, 240, fill="CD0102", name="white space panel edge")
C.text(836, 419, 272, 48, [[("Consumption power of ", {}), ("T3-5", B), (" is", {})], [("achieving that of T1-2 in 2016", {})]], 12.5, INK, name="consumption power text", spacing=1.0)
C.ctext(970, 483, "Disposable income", 11.5, INK, w=180, h=20, name="income chart title"); italic(C.ctext(970, 501, "(Thousand RMB)", 10.5, "8C8C8C", w=180, h=18, name="income chart unit"))
cd = CategoryChartData(); cd.categories = ["2016", "2019"]; cd.add_series("T3-5", (29, 36)); cd.add_series("T1-2", (41, 52))
F = (840, 515, 1100, 650); g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "disposable income chart"
ch = g.chart; ch.has_legend = False; ch.font.name = "Arial"; ch.font.size = Pt(11); ch.font.color.rgb = RGBColor.from_string(INK)
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.minimum_scale = 0; va.maximum_scale = 60
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("404040"); ca.major_tick_mark = XL_TICK_MARK.NONE; ca.tick_labels.font.size = Pt(11.5)
pl = ch.plots[0]; pl.gap_width = 300; pl.overlap = 0; pl.has_data_labels = True; pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.size = Pt(11)
for sr, col in zip(pl.series, (RED, LG)): sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string(col)
d0 = pl.series[0].data_labels; d0.show_value = True; d0.position = XL_LABEL_POSITION.INSIDE_END; d0.font.size = Pt(11); d0.font.color.rgb = RGBColor.from_string("FFFFFF")
pa = ch._chartSpace.find(".//" + CN + "plotArea"); lay = etree.Element(CN + "layout"); pa.insert(0, lay)
ml = etree.SubElement(lay, CN + "manualLayout"); etree.SubElement(ml, CN + "layoutTarget").set("val", "inner")
for t in ("xMode", "yMode"): etree.SubElement(ml, CN + t).set("val", "edge")
for t, v in zip("xywh", ((849 - 840) / 260, 14 / 135, 236 / 260, 89 / 135)): etree.SubElement(ml, CN + t).set("val", "%.4f" % v)
dash(C.line(848, 557, 1088, 557, "404040", 1.25, name="income guide (T1-2 2016 level)"), "dash")
C.rect(955, 613, 12, 12, fill="FFFFFF", name="axis break gap"); C.line(956, 624, 961, 612, "404040", 1.0, name="axis break"); C.line(962, 624, 967, 612, "404040", 1.0, name="axis break")
for y, col, t in ((501, RED, "T3-5"), (521, LG, "T1-2")):
    C.rect(1060, y - 5, 14, 11, fill=col, name="income legend key " + t); C.text(1080, y - 9, 40, 18, t, 9.5, INK, align="l", name="income legend " + t)
C.text(1136, 419, 284, 48, [[("Opening stores in ", {}), ("Non-", B)], [("residential", B), (" areas are beneficial", {})]], 12.5, INK, name="non-residential text", spacing=1.0)
for y, ib, t in ((496, (1147, 475, 1170, 498), "Grasp the revenue currently\nleft on the table"), (549, (1147, 528, 1170, 551), "Formulate the brand image\nof premium"),
                 (602, (1147, 581, 1170, 604), "Increase Pagoda’s presence\nin work scenarios")):
    pic(ib, "white space icon " + t.split()[0], thr=650)
    C.text(1178, y - 20, 242, 44, t, 12, INK, align="l", name="white space point " + t.split()[0], spacing=1.0)
C.poly([(1112, 666), (1134, 666), (1123, 677)], "8C8C8C", name="takeaway arrow")
C.text(712, 700, 104, 46, "Key\ntakeaways", 13.5, INK, align="r", bold=True, name="key takeaways label", spacing=0.98)
C.rect(823, 688, 597, 85, fill="FBF9FB", name="takeaway panel")
C.text(843, 692, 570, 77, [[("Residential areas of T3-5 cities", RB), (" and ", B), ("Non-residential areas in T1-2 cities", RB), (" such as CBDs are attractive white spaces to be covered", B)]],
       12, INK, align="l", name="key takeaway", spacing=1.05)
C.line(0, 795, 1432, 795, "E3E3E3", 1.0, name="footer rule")
C.text(44, 801, 700, 18, "Source: WhyConsulting analysis, GeoHey database, Official websites, Lit research.", 8, "7F7F7F", align="l", name="source")
pic((1218, 799, 1306, 821), "Pagoda and partner marks"); pic((1318, 799, 1400, 821), "WhyConsulting logo")
C.line(1408, 802, 1408, 818, "BFBFBF", 0.75, name="footer divider"); C.text(1414, 801, 22, 18, "7", 9, "7F7F7F", name="page number")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_wc6.py). Mekko edges and bar lengths measured from the original page."
prs.save(out)
