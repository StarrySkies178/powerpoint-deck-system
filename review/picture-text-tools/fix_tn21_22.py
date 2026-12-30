"""fix_tn21_22.py in.pptx out.pptx : TrueNorth reference slides 21 and 22 redrawn natively.
The PDF rebuild split both slides between OCR text boxes, traced glyph freeforms and pictures of the label columns
(text in pictures, half-erased 'Increasing preference', missing '2' box, plus and underline of section 2 on slide 21,
'~2 ~2' and two dividers lost on slide 22, '4b'/'4c' page tags traced, bold lost). Every shape is now native and
measured from the original page: section headers with number boxes and underlines, year and zone boxes, dashed
label boxes, plus / times / equals signs, divider lines, the tree and bracket on slide 22, chevron and underlined
'Market growth' column on slide 21, notes with 'Bernoulli inequality' in bold, page-tag corner. Calibri as in the
original. The TrueNorth logo shapes are kept."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from tn_native import Canvas
NAVY = "031F63"; CYAN = "12AAF7"; SLATE = "718AB9"; DASH = "76829A"; UL = "5C7A95"; VL = "BBBBBB"; LAB = "1A2948"
VAL = "1A1A1A"; TOT = "1B2560"
prs = Presentation(sys.argv[1])
KEEP = {21: {"Freeform 12", "ocr b48"}, 22: {"Freeform 17", "ocr b54"}}
def clear(n):
    s = prs.slides[n - 1]
    for sh in list(s.shapes):
        if sh.name not in KEEP[n]: sh._element.getparent().remove(sh._element)
    return Canvas(prs, s)
def corner(c, tag, cx, cy):
    c.poly([(1340, 0), (1468, 0), (1468, 118)], NAVY, "page tag corner")
    c.rect(1467.5, 0, 3.5, 822, fill="0E1A3C", name="right edge")
    c.rect(cx - 29, cy - 29, 58, 58, fill="FFFFFF", name="page tag circle", shape=9)
    c.ctext(cx, cy, tag, 18, "262626", w=56, name="page tag")
def section(c, x, num, text, x2, tx):
    c.rect(x, 133, 33, 38, fill=NAVY, name="section %s number box" % num)
    c.ctext(x + 16.5, 152, num, 16, "FFFFFF", w=33, name="section %s number" % num)
    c.line(x, 171, x2, 171, UL, 1.5, name="section %s underline" % num)
    c.text(tx, 135, x2 - tx, 34, text, 18, "000000", align="l", bold=True, name="section %s heading" % num)
def dashed(c, x, y, w, h, label, name, size=15):
    c.rect(x, y, w, h, line=DASH, lw=2.25, dash="dash", name=name + " box")
    c.text(x + 4, y + 4, w - 8, h - 8, label, size, LAB, name=name)
def note(c, formula, source):
    c.text(65, 763, 900, 26, [[("Note: " + formula + ", according to ", {}), ("Bernoulli inequality", {"b": True}), (".", {})]],
           13.5, "1A1A1A", align="l", name="note")
    c.text(65, 789, 700, 22, source, 11.5, "1A1A1A", align="l", name="source")
# ---------------- slide 21
c = clear(21)
c.text(63, 55, 1100, 50, "Growth rate of whole fruit retail market breakdown", 28, "000000", align="l", bold=True, name="title")
section(c, 68, "1", "Rising Fruit Price", 528, 114)
section(c, 602, "2", "Increasing Consumption Volume", 1062, 646)
c.plus(548, 138, 26, 25, 9, NAVY)
c.rect(1103, 141, 28, 8, fill=NAVY, name="equals sign"); c.rect(1103, 153, 28, 8, fill=NAVY, name="equals sign")
c.text(1150, 135, 270, 34, "Market growth", 18, "000000", bold=True, name="market growth heading")
for xs, yb in (((250, 348, 445), 200), ((768, 865, 963), 201)):
    for x, yr in zip(xs, ("2021E", "2022E", "2023E")):
        c.rect(x, yb, 83, 52, fill=CYAN, name="year box " + yr); c.ctext(x + 41.5, yb + 26, yr, 15, "FFFFFF", w=83, name="year " + yr)
BOX = ((274, 370), (412, 508), (551, 647))
for x0, labels, side in ((70, ("Increasing\nfruit quality", "Upgraded\nproduct mix", "Rising costs"), "price"),
                         (589, ("Income\ngrowth", "More fruit\nsupply", "Increasing\npreference"), "volume")):
    for (y0, y1), lab in zip(BOX, labels): dashed(c, x0, y0, 157, y1 - y0, lab, "label: " + lab.replace("\n", " "), 16)
    pcx = x0 + 78.5
    for py in (378, 517): c.plus(pcx - 12.5, py, 25, 25, 9, NAVY)
    c.rect(pcx - 14, 680, 28, 8, fill=NAVY, name="equals sign"); c.rect(pcx - 14, 692, 28, 8, fill=NAVY, name="equals sign")
LV = (("1%", "1%", "1%"), ("1%", "1%", "1%"), ("1%", "1.5%", "2%"), ("3%", "3.5%", "4%"))
RV = (("3%", "3%", "4%"), ("1.5%", "1.5%", "1.5%"), ("1%", "1%", "1%"), ("5.5%", "5.5%", "6.5%"))
for xs, vals, ys, lines in (((297, 390, 485), LV, (321, 457, 597, 685), ((359, 421), (498, 562))),
                            ((805, 905, 1002), RV, (314, 450, 590, 678), ((351, 414), (492, 555)))):
    for j, x in enumerate(xs):
        for i, y in enumerate(ys):
            tot = i == 3
            c.ctext(x, y, vals[i][j], 15, TOT if tot else VAL, w=90, bold=tot, name="value")
        for y0, y1 in lines: c.line(x, y0, x, y1, VL, 1.0, name="divider")
c.poly([(1077, 289), (1111, 450), (1077, 612)], "75869A", "chevron")
c.ctext(1285, 305, "Growth rate", 16, "1A1A1A", w=180, name="growth rate head").text_frame.paragraphs[0].runs[0].font.underline = True
for yr, v, y in (("2021E", "8.5%", 362), ("2022E", "9%", 452), ("2023E", "10.5%", 538)):
    t = c.ctext(1173, y, yr, 15, "1A1A1A", w=90, name="growth year"); t.text_frame.paragraphs[0].runs[0].font.underline = True
    c.ctext(1285, y, v, 15, "1A1A1A", w=90, name="growth value")
c.ctext(1285, 619, "CAGR", 16, "1A1A1A", w=90, name="cagr head").text_frame.paragraphs[0].runs[0].font.underline = True
c.ctext(1285, 663, "9.33%", 15, "1A1A1A", w=90, bold=True, name="cagr value")
note(c, "(1+1%)×(1+1%)×(1+1%)≈1+(1%+1%+1%)", "Source: Desk Research, TrueNorth Analysis")
corner(c, "4b", 1430, 37)
# ---------------- slide 22
c = clear(22)
c.text(66, 24, 1270, 100, ["Growth rate of different zones breakdown and upper number of stores", "in fruit specialty chain segment"],
       28, "000000", align="l", anchor="t", bold=True, name="title", spacing=0.92)
section(c, 68, "1", "Growth rate breakdown (different zones)", 612, 113)
section(c, 777, "2", "Upper number of stores in the segment", 1284, 821)
c.rect(336, 178, 242, 58, fill=NAVY, name="growth rate box"); c.ctext(457, 207, "Growth rate", 17, "FFFFFF", w=240, name="growth rate")
GR = "9D9D9D"
c.line(457, 236, 457, 255, GR, 1.5, name="tree"); c.line(276, 255, 634, 255, GR, 1.5, name="tree")
LX = (276, 395, 514, 633)
for x in LX: c.line(x, 255, x, 273, GR, 1.5, name="tree")
ZONES = ("Midwest\nZone", "Southern\nZone", "Northern\nZone", "Core\nZone")
for x, z in zip((225, 345, 463, 582), ZONES):
    c.rect(x, 273, 102, 59, fill=SLATE, name="zone box"); c.ctext(x + 51, 302.5, z, 14, "FFFFFF", w=100, h=56, name="zone " + z.split()[0])
for x, w, z in zip((927, 1045, 1161, 1281), (102, 102, 103, 74), ZONES):
    c.rect(x, 185, w, 76, fill=SLATE, name="zone box"); c.ctext(x + w / 2, 223, z, 14, "FFFFFF", w=w, h=70, name="zone " + z.split()[0])
for (y0, y1), lab in zip(((333, 425), (463, 555), (593, 686)), ("Disposable\nincome YoY", "Tendency of\nfruit purchase\nYoY", "Share of fruit\nspecialty chain\nsegment YoY")):
    dashed(c, 67, y0, 161, y1 - y0, lab, "label: " + lab.replace("\n", " "))
for py in (433, 563): c.plus(132, py, 26, 25, 9, NAVY)
c.rect(131, 712, 28, 8, fill=NAVY, name="equals sign"); c.rect(131, 724, 28, 8, fill=NAVY, name="equals sign")
GV = (("6%", "8%", "7%", "9%"), ("2%", "3%", "3%", "4%"), ("2%", "1%", "4%", "3%"), ("10%", "12%", "14%", "16%"))
for j, x in enumerate((278, 390, 513, 636)):
    for i, y in enumerate((379, 507, 638, 717)):
        c.ctext(x, y, GV[i][j], 15, TOT if i == 3 else VAL, w=90, bold=i == 3, name="value")
    for y0, y1 in ((414, 477), (544, 607)): c.line(x, y0, x, y1, VL, 1.0, name="divider")
for (y0, y1), lab in zip(((273, 365), (412, 505), (548, 640)), ("Number of\ncommunities", "Number of\ntarget cities", "Number of\nstores per\ncommunity")):
    dashed(c, 767, y0, 161, y1 - y0, lab, "label: " + lab.replace("\n", " "))
for ty in (376, 513): c.times(835, ty, 28, 29, 8, NAVY)
c.rect(837, 653, 8, 28, fill=NAVY, name="parallel sign"); c.rect(849, 653, 8, 28, fill=NAVY, name="parallel sign")
c.rect(769, 689, 158, 50, fill=NAVY, name="upper level box"); c.ctext(848, 714, "Upper level", 17, "FFFFFF", w=156, name="upper level")
SV = (("~3000", "~4500", "~4000", "~5000"), ("~25", "~15", "~20", "~15"), ("~1.5", "~2", "~2", "~3"))
for j, x in enumerate((995, 1089, 1217, 1332)):
    for i, y in enumerate((319, 458, 595)): c.ctext(x - 7, y, SV[i][j], 15, VAL, w=100, name="value")
    for y0, y1 in ((355, 418), (497, 560)): c.line(x, y0, x, y1, VL, 1.0, name="divider")
BK = "C5C5D2"
c.line(986, 632, 986, 656, BK, 1.5, name="bracket"); c.line(986, 656, 1338, 656, BK, 1.5, name="bracket"); c.line(1338, 632, 1338, 656, BK, 1.5, name="bracket")
c.ctext(1175, 712, "632K (Number of stores)", 16, "0A1A5A", w=360, bold=True, name="upper level value")
note(c, "(1+6%)×(1+2%)×(1+2%)≈1+(6%+2%+2%)", "Source: Desk Research, Amap, TrueNorth Analysis")
corner(c, "4c", 1428, 33)
prs.save(sys.argv[2])
