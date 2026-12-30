"""tn26_table.py in.pptx out.pptx : TrueNorth reference slide 26 ('Revenue and cost forecast (b): Southern Zone').
The rebuild had the table as rectangles, OCR boxes and two pictures (one holding 6.57 / 7.36 / 8.24 and a header
strip), with header labels at 10-11 pt and the title misread '(bj:'. Now one native 10 x 13 table: two header
rows (Unit / Pop, Flagship, Community Store over Year 0-3), eight body rows with the original's values, highlight
cells (Total Revenue and Profit, Year 1-3) in the original's slate with white text, white row rules, Calibri 16 pt
as in the original, column and row edges measured from the original page. Title and source in Calibri; the white page plate loses the holes cut for the old pieces."""
import sys, copy
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
prs = Presentation(sys.argv[1]); s = prs.slides[25]; W = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * W)))
for sh in list(s.shapes):
    cx, cy = (sh.left + sh.width / 2) / W, (sh.top + sh.height / 2) / W
    if 105 <= cx <= 1425 and 118 <= cy <= 752 and sh.width / W < 1350: sh._element.getparent().remove(sh._element)
XS = [115, 289, 378, 470, 560, 646, 738, 836, 936, 1033, 1128, 1224, 1316, 1416]
YS = [126, 188, 249, 311, 373, 436, 499, 560, 622, 683, 745]
NAVY, SLATE, BODY, TXT, HTXT = "03205F", "758698", "E6E4EB", "2B292F", "E6EBF5"
ROWS = [("Total Revenue", 0, "11.20 12.54 14.05 15.74 23.76 26.61 29.80 33.38 6.57 7.36 8.24 9.23"),
        ("Gross Margin", 22, "25% 25% 25% 25% 20% 20% 20% 20% 15% 15% 15% 15%"),
        ("Variable Cost", 11, "8.40 9.41 10.54 11.80 19.01 21.29 23.84 26.70 5.58 6.25 7.01 7.85"),
        ("Fixed Cost", 11, "0.74 0.74 0.74 0.74 1.70 1.70 1.70 1.70 0.63 0.63 0.63 0.63"),
        ("Total Cost", 0, "9.14 10.15 11.28 12.54 20.71 22.99 25.54 28.40 6.21 6.88 7.64 8.48"),
        ("EBIT", 0, "2.06 2.40 2.77 3.19 3.05 3.62 4.26 4.98 0.36 0.47 0.61 0.75"),
        ("Tax (25%)", 0, "0.52 0.60 0.69 0.80 0.76 0.91 1.07 1.24 0.09 0.12 0.15 0.19"),
        ("Profit", 0, "1.55 1.80 2.08 2.40 2.29 2.72 3.20 3.73 0.27 0.36 0.45 0.57")]
HL = {(0, j) for j in (2, 3, 4, 6, 7, 8, 10, 11, 12)} | {(7, j) for j in (2, 3, 4, 6, 7, 8, 10, 11, 12)}
gf = s.shapes.add_table(len(YS) - 1, len(XS) - 1, E(XS[0]), E(YS[0]), E(XS[-1] - XS[0]), E(YS[-1] - YS[0])); gf.name = "table: revenue and cost forecast"
tbl = gf.table
tp = tbl._tbl.tblPr
for k in list(tp.attrib): del tp.attrib[k]
for ch_ in list(tp): tp.remove(ch_)
for j in range(len(XS) - 1): tbl.columns[j].width = E(XS[j + 1] - XS[j])
for i in range(len(YS) - 1): tbl.rows[i].height = E(YS[i + 1] - YS[i])
def border(cell, color, w):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        old = tcPr.find(A + tag)
        if old is not None: tcPr.remove(old)
    for tag in ("lnL", "lnR", "lnT", "lnB"):
        ln = etree.SubElement(tcPr, A + tag, w=str(int(Pt(w))), cap="flat", cmpd="sng", algn="ctr")
        sf = etree.SubElement(ln, A + "solidFill"); etree.SubElement(sf, A + "srgbClr", val=color)
        etree.SubElement(ln, A + "prstDash", val="solid")
    # line elements must come before the fill in tcPr
    fill = [e for e in tcPr if e.tag in (A + "solidFill", A + "noFill")]
    for f in fill: tcPr.remove(f); tcPr.append(f)
def put(cell, text, fill, color, align, indent=0, bold=False):
    cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor.from_string(fill)
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = E(2 + indent); cell.margin_right = E(2); cell.margin_top = 0; cell.margin_bottom = 0
    tf = cell.text_frame; p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text; f = r.font; f.name = "Calibri"; f.size = Pt(16); f.bold = bold; f.color.rgb = RGBColor.from_string(color)
c00 = tbl.cell(0, 0); c00.merge(tbl.cell(1, 0)); put(c00, "Unit: Million\nRMB", NAVY, HTXT, PP_ALIGN.CENTER)
for j0, name in ((1, "Pop Store"), (5, "Flagship Store"), (9, "Community Store")):
    c = tbl.cell(0, j0); c.merge(tbl.cell(0, j0 + 3)); put(c, name, NAVY, HTXT, PP_ALIGN.CENTER)
    for k in range(4): put(tbl.cell(1, j0 + k), "Year %d" % k, NAVY, HTXT, PP_ALIGN.CENTER)
for i, (lab, ind, vals) in enumerate(ROWS):
    put(tbl.cell(i + 2, 0), lab, BODY, TXT, PP_ALIGN.LEFT, ind)
    for j, v in enumerate(vals.split(), start=1):
        hl = (i, j) in HL; put(tbl.cell(i + 2, j), v, SLATE if hl else BODY, "FFFFFF" if hl else TXT, PP_ALIGN.RIGHT)
for i in range(len(YS) - 1):
    for j in range(len(XS) - 1):
        border(tbl.cell(i, j), "5D6BA5" if i < 2 else "FFFFFF", 1.0 if i < 2 else 1.5)
# 'Unit' text in two paragraphs, not a line break run
c00.text_frame.paragraphs[0].runs[0].text = "Unit: Million"
p2 = c00.text_frame.add_paragraph(); p2.alignment = PP_ALIGN.CENTER; r = p2.add_run(); r.text = "RMB"
r.font.name = "Calibri"; r.font.size = Pt(16); r.font.color.rgb = RGBColor.from_string(HTXT)
for sh in s.shapes:
    if sh.name == "ocr b0":
        p = sh.text_frame.paragraphs[0]
        for r_ in p.runs[1:]: r_._r.getparent().remove(r_._r)
        r0 = p.runs[0]; r0.text = "Revenue and cost forecast (b): Southern Zone"; r0.font.name = "Calibri"; r0.font.size = Pt(28); r0.font.bold = True
        sh.text_frame.word_wrap = True; sh.width = E(1250)
    if sh.name == "ocr b113":
        for r_ in sh.text_frame.paragraphs[0].runs: r_.font.name = "Calibri"; r_.font.size = Pt(12)
# the white page plate (Freeform 1) had holes cut where the old table pieces were; one showed as a dark tick left
# of 'EBIT'. Keep only its outer outline.
for sh in s.shapes:
    if sh.name == "Freeform 1":
        path = sh._element.find(".//" + A + "path"); seen = 0
        for el in list(path):
            if el.tag == A + "moveTo": seen += 1
            if seen > 1: path.remove(el)
prs.save(sys.argv[2])
