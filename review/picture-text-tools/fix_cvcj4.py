"""fix_cvcj4.py in.pptx out.pptx n4_native.png crops/ : CVCJ slide 4 (competitive analysis) redrawn natively.
The rebuilt slide was a page snapshot under OCR text; real PowerPoint showed a doubled left axis, grey smears behind
text and labels on top of each other. Now native: title, section heads, a native combo chart (market size columns
6.6/6.9/7.2/8.8/10.4/12.0/13.9/16.3/18.6/21.2 trillion and rate-of-increase line 5.2/3.9/22.3/16.7/16.8/16.1/16.4/
15.0/13.9 %, both measured from the original's bars and line), its legend and the dashed takeaway box, the mode-type
text, the pattern comparison as broken-axis bars (shapes, as in the original: not to scale), the consumption-level
table, the representatives row with logo crops, the conclusion and the footer."""
import sys
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_TICK_LABEL_POSITION, XL_TICK_MARK
from lxml import etree
sys.path.insert(0, "/tmp/cv2/tools"); from cv_common import *
src, out, native, crops = sys.argv[1:5]
prs = Presentation(src); s = prs.slides[3]; P = Page(prs, s, native, crops); C = P.C
B = {"b": True}; RB = {"b": True, "color": RED}; RR = {"color": RED}
P.title(["Competitive Analysis: The whole market is very prospective; the community", "care and mid-end service may become the blue ocean of the market"])
dash(C.line(556, 128, 556, 778, "BFBFBF", 1.25, name="column divider"))
P.badge(15, 130, "1", "The whole market", 520)
# ---- chart 1: native combo
years = ["2018", "2019", "2020", "2021", "2022", "2023", "2024E", "2025E", "2026E", "2027E"]
size = (6.6, 6.9, 7.2, 8.8, 10.4, 12.0, 13.9, 16.3, 18.6, 21.2); rate = (None, 0.052, 0.039, 0.223, 0.167, 0.168, 0.161, 0.164, 0.150, 0.139)
F = (0, 186, 345, 445)
cd = CategoryChartData(); cd.categories = years; cd.add_series("Market size (trillion, yuan)", size)
g = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, C.E(F[0]), C.E(F[1]), C.E(F[2] - F[0]), C.E(F[3] - F[1]), cd); g.name = "market size and rate of increase chart"
ch = g.chart; ch.has_legend = False; ch.has_title = False; ch.font.name = "Arial"; ch.font.size = Pt(13.5); ch.font.color.rgb = RGBColor.from_string("404040")
pl = ch.plots[0]; pl.gap_width = 60; sr = pl.series[0]; sr.format.fill.solid(); sr.format.fill.fore_color.rgb = RGBColor.from_string("A51E3A")
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 25; va.major_unit = 5; va.has_major_gridlines = False; va.format.line.color.rgb = RGBColor.from_string("595959")
va.major_tick_mark = XL_TICK_MARK.OUTSIDE
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor.from_string("595959"); ca.major_tick_mark = XL_TICK_MARK.NONE
cs = ch._chartSpace; pa = cs.find(".//" + CN + "plotArea"); bar = pa.find(CN + "barChart")
cax = cs.find(".//" + CN + "catAx")
ca.tick_label_position = XL_TICK_LABEL_POSITION.NONE   # year labels are native text boxes turned 30 degrees, as in the original
for i, yv in enumerate(("2018", "2020", "2022", "2024E", "2026E")):
    cxp = 56.5 + i * 2 * 24.15
    tb = C.text(cxp - 44, 397, 70, 22, yv, 13.5, "404040", align="r", name="year label " + yv); tb.rotation = 330
# line on a secondary axis
lc = etree.SubElement(pa, CN + "lineChart"); bar.addnext(lc)
etree.SubElement(lc, CN + "grouping").set("val", "standard"); etree.SubElement(lc, CN + "varyColors").set("val", "0")
ser = etree.SubElement(lc, CN + "ser"); etree.SubElement(ser, CN + "idx").set("val", "1"); etree.SubElement(ser, CN + "order").set("val", "1")
tx = etree.SubElement(ser, CN + "tx"); v = etree.SubElement(tx, CN + "v"); v.text = "Rate of increase"
sp = etree.SubElement(ser, CN + "spPr"); ln = etree.SubElement(sp, T.A + "ln"); ln.set("w", "38100"); sf = etree.SubElement(ln, T.A + "solidFill"); etree.SubElement(sf, T.A + "srgbClr").set("val", "A6A6A6")
mk = etree.SubElement(ser, CN + "marker"); etree.SubElement(mk, CN + "symbol").set("val", "none")
cat = etree.SubElement(ser, CN + "cat"); sl = etree.SubElement(cat, CN + "strLit"); etree.SubElement(sl, CN + "ptCount").set("val", "10")
for i, y in enumerate(years): pt = etree.SubElement(sl, CN + "pt"); pt.set("idx", str(i)); etree.SubElement(pt, CN + "v").text = y
val = etree.SubElement(ser, CN + "val"); nl = etree.SubElement(val, CN + "numLit"); etree.SubElement(nl, CN + "formatCode").text = "0%"; etree.SubElement(nl, CN + "ptCount").set("val", "10")
for i, r in enumerate(rate):
    if r is None: continue
    pt = etree.SubElement(nl, CN + "pt"); pt.set("idx", str(i)); etree.SubElement(pt, CN + "v").text = str(r)
etree.SubElement(ser, CN + "smooth").set("val", "0")
etree.SubElement(lc, CN + "marker").set("val", "1")
etree.SubElement(lc, CN + "axId").set("val", "900001"); etree.SubElement(lc, CN + "axId").set("val", "900002")
vax = cs.find(".//" + CN + "valAx")
cax2 = etree.fromstring(etree.tostring(cax)); cax2.find(CN + "axId").set("val", "900001"); cax2.find(CN + "crossAx").set("val", "900002"); cax2.find(CN + "delete").set("val", "1")
vax2 = etree.fromstring(etree.tostring(vax)); vax2.find(CN + "axId").set("val", "900002"); vax2.find(CN + "crossAx").set("val", "900001")
vax2.find(CN + "axPos").set("val", "r")
cr = vax2.find(CN + "crosses")
if cr is not None: cr.set("val", "max")
else: etree.SubElement(vax2, CN + "crosses").set("val", "max")
sc = vax2.find(CN + "scaling"); sc.find(CN + "max").set("val", "0.25"); sc.find(CN + "min").set("val", "0")
mu = vax2.find(CN + "majorUnit"); mu.set("val", "0.05")
nf = vax2.find(CN + "numFmt")
if nf is None: nf = etree.Element(CN + "numFmt"); vax2.find(CN + "axPos").addnext(nf)
nf.set("formatCode", "0%"); nf.set("sourceLinked", "0")
last = pa.findall(CN + "valAx")[-1]; last.addnext(cax2); cax2.addnext(vax2)
manual(ch, (40, 199, 286, 385), F)
C.text(46, 186, 245, 20, "Chart 1: market size and forecast", 10, "A6A6A6", align="l", name="chart 1 title")
C.line(360, 199, 386, 199, "A6A6A6", 3.0, name="legend key rate"); C.text(394, 188, 160, 22, "rate of increase", 13.5, "404040", align="l", name="legend rate")
C.rect(360, 217, 26, 22, fill="A51E3A", name="legend key size"); C.text(394, 216, 160, 44, "Market size\n(trillion, yuan)", 13.5, "404040", align="l", anchor="t", name="legend size", spacing=0.95)
bx = C.rect(347, 270, 195, 176, line="C0273F", lw=1.5, dash="dash", shape=MSO_SHAPE.ROUNDED_RECTANGLE, name="market takeaway box"); bx.adjustments[0] = 0.08
C.text(360, 282, 180, 160, [[("- Large market", B)], [("  > 15trillion", {"color": "A6A6A6"})], [("- High growth rate", B)], [("  CAGR > 25%", {"color": "A6A6A6"})], [("- Good prospects", B)]],
       13, INK, align="l", anchor="t", name="market takeaways", spacing=1.22)
# ---- mode types
P.badge(15, 445, "2", "Classification1: Mode types", 525)
C.text(18, 497, 530, 88, [[("Mainly three mode types:", {})], [("Home care / Community care / Institutional care", {})], [("Multi-site preparation pattern: 9631→9073", RB)]],
       15.5, INK, align="l", anchor="t", name="mode types", spacing=1.06)
P.bullets(18, 593, 345, 90, [[("Community care will have the highest growth rate", B), (" (more than doubled)", {})]], 15.5, nm="mode takeaway", marl=36, ind=36, spacing=1.05)
C.text(15, 690, 160, 50, "Chart 2: Pattern\ncomparison", 13.5, "A6A6A6", align="l", name="chart 2 title", spacing=0.98)
for y, col, t in ((690, "9C6066", "Institutional"), (720, "AC323C", "Community"), (751, "A4A3A8", "Home care")):
    C.rect(186, y, 30, 22, fill=col, name="pattern key " + t); C.text(222, y - 2, 120, 26, t, 14, INK, align="l", name="pattern legend " + t)
INS, COM, HOM = "9C6066", "AC323C", "A4A3A8"
for x0, x1, segs, nm in ((368, 420, ((605, 617, INS, None, None), (617, 655, COM, "3%", "FFFFFF"), (655, 763, HOM, "96%", INK)), "Now"),
                         (463, 514, ((605, 643, INS, "3%", "FFFFFF"), (643, 732, COM, "7%", "FFFFFF"), (732, 763, HOM, "90%", INK)), "Aim")):
    for y0, y1, col, lab, tc in segs:
        C.rect(x0, y0, x1 - x0, y1 - y0, fill=col, name="pattern %s segment" % nm)
        if lab: C.text(x0, y0, x1 - x0, y1 - y0, lab, 13.5, tc, name="pattern %s label %s" % (nm, lab))
    C.ctext((x0 + x1) / 2, 780, nm, 14, INK, w=60, h=24, name="pattern bar label " + nm)
C.ctext(394, 595, "1%", 11.5, INS, w=50, h=18, bold=True, name="pattern Now label 1%")
for (xa, ya, xb, yb) in ((360, 759, 428, 735), (360, 765, 428, 741)): C.line(xa, ya, xb, yb, "FFFFFF", 2.5, name="axis break")
for (xa, ya, xb, yb) in ((455, 757, 470, 751), (455, 762, 470, 756), (509, 741, 522, 735), (509, 746, 522, 740)): C.line(xa, ya, xb, yb, "FFFFFF", 2.0, name="axis break")
C.line(345, 763, 537, 763, "404040", 1.0, name="pattern baseline")
dash(C.line(420, 617, 463, 643, "A6A6A6", 1.25, name="pattern join"), "dash")
dash(C.line(420, 655, 442, 655, "1A1A1A", 0.75, name="pattern guide"), "sysDot"); dash(C.line(440, 732, 463, 732, "1A1A1A", 0.75, name="pattern guide"), "sysDot")
arrowhead(C.line(440, 656, 440, 728, "1A1A1A", 1.75, name="pattern shift arrow"))
# ---- consumption level table
P.badge(584, 132, "2", "Classification2: Consumption Level", 1426)
X = (577, 711, 943, 1181, 1437)
C.rect(X[0], 188, X[4] - X[0], 44, fill=DRED, name="table header")
for i, t in enumerate(("Low-end", "Mid-end", "High-end")): C.text(X[i + 1], 188, X[i + 2] - X[i + 1], 44, t, 17, "FFFFFF", bold=True, name="table header " + t)
for x in X[1:4]: C.line(x, 188, x, 532, "FFFFFF", 1.5, name="table column rule")
rows = ((234, 294, "F1CDCF", "Charge\n(monthly)", ([("Less than ", {}), ("4000", RR), (" yuan", {})], [("4000 ~ 8000", RR), (" yuan", {})], [("More than ", {}), ("8000", RR), (" yuan", {})])),
        (294, 382, "DADADA", "Hardware", ([("Incomplete", RR), (" facilities;\nfew service personnel.", {})], [("Hardware and\nsoftware facilities\n", {}), ("focus on comfort.", RR)],
                                              [("Magnificent", RR), (" hardware\nand software supporting,\n", {}), ("mostly villas.", RR)])),
        (382, 444, "F1CDCF", "Occupancy", ([("Extremely high,\nnearly ", {}), ("100%", RR)], [("High, most above ", {}), ("90%", RR)], [("Low, about ", {}), ("30%", RR)])),
        (444, 532, "DADADA", "Features", ([("Mostly office nursing\nhomes; large number;\n", {}), ("small and scattered.", RR)], [("Obvious brand effect;", RR), ("\nhard to get a bed.", {})],
                                              [("Convenient for children\nto visit; enriched and\ncolorful life, ", {}), ("high cost.", RR)])))
for y0, y1, fill_, lab, cells in rows:
    C.rect(X[0], y0, X[4] - X[0], y1 - y0 - 2, fill=fill_, name="table row " + lab.split("\n")[0])
    C.text(X[0], y0, X[1] - X[0], y1 - y0 - 2, lab, 14.5, INK, name="row label " + lab.split("\n")[0], spacing=0.95)
    for i, runs in enumerate(cells):
        paras = [[]]
        for t, o in runs:
            parts = t.split("\n")
            for k, part in enumerate(parts):
                if k: paras.append([])
                if part: paras[-1].append((part, o))
        C.text(X[i + 1] + 3, y0, X[i + 2] - X[i + 1] - 6, y1 - y0 - 2, paras, 13.5, INK, name="table cell %s %d" % (lab.split("\n")[0], i + 1), spacing=0.95)
for x in X[1:4]: C.line(x, 188, x, 532, "FFFFFF", 1.5, name="table column rule")
# ---- representatives
C.text(572, 560, 165, 118, [[("Typical", {})], [("representative", {})], [("with their scale", {})], [("(number of bed)", RR)]], 15, INK, name="representatives label", spacing=1.02)
for x in (943, 1186): dash(C.line(x, 540, x, 705, "A6A6A6", 1.25, name="representatives divider"))
for box, nm in (((733, 545, 862, 572), "Shicao Chunhui logo"), ((735, 590, 866, 624), "Everbright Huichen logo"), ((758, 628, 836, 672), "Fushen logo"),
                ((968, 543, 1052, 570), "Qinheyuan logo"), ((962, 590, 1168, 631), "JORU logo"), ((1198, 548, 1338, 597), "Golden Heights logo"),
                ((1198, 600, 1338, 643), "Taikang Community logo"), ((1196, 653, 1366, 697), "Poly Hexi logo")):
    P.logo(box, nm)
for x, y, t in ((918, 557, "100"), (918, 605, "248"), (912, 650, "300+"), (1137, 557, "300+"), (1390, 570, "398"), (1392, 622, "4400"), (1398, 679, "230+")):
    C.ctext(x, y, t, 17, RED if False else "B22A2A", w=80, h=28, name="representative scale " + t)
C.ctext(830, 687, "…and so on", 16, INK, w=200, h=28, name="representatives more")
C.rect(955, 583, 220, 52, line="B22A2A", lw=2.0, name="our client frame")
C.ctext(1013, 652, "Our Client", 16, "B22A2A", w=140, h=26, bold=True, name="our client"); C.ctext(1137, 652, "60000", 16, "B22A2A", w=100, h=26, bold=True, name="our client scale")
C.ctext(1065, 690, "Huge scale", 16, INK, w=200, h=28, name="huge scale")
P.bullets(588, 709, 845, 70, [[("The high-end market is relatively saturated, and the mid-end market has great potential.", B)]], 16, nm="consumption takeaway", marl=30, ind=30, spacing=1.35)
P.footer("Source: QIBCC, CIB Research", "2")
s.notes_slide.notes_text_frame.text = (s.notes_slide.notes_text_frame.text + "\n" if s.has_notes_slide else "") + \
  "Native redraw (fix_cvcj4.py). Chart values measured from the original's bars and line. Original flaws not copied: the chart title over the line, the '1%' label on a segment thinner than its text (now above the bar)."
prs.save(out)
