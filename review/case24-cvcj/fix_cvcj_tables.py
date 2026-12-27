"""fix_cvcj_tables.py in.pptx out.pptx : CVCJ reference slides 18 and 20 (held-out H07/H08 faults).
The OCR text boxes of the two appendix tables (labels split over lines: 'Inner / Mongoli / a', 'Chongqi / ng';
numbers wrapped: '2417.47 / 4126') are replaced by one native table each, laid on the original's grid (columns
right-aligned at the original's number edges, rows on the original's rule lines). Values are the original's; long
decimals the original wrapped are rounded (prices to 2 decimals, revenue and beds to whole numbers). Typos in the
header fixed (Shandon -> Shandong, Othere -> Others); title keeps its '-'; team label bold as in the original."""
import sys
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
CITIES = ["Tianjin", "Beijing", "Hebei", "Shanxi", "Inner Mongolia", "Anhui", "Jiangxi", "Zhejiang", "Shandong",
          "Sichuan", "Chongqing", "Guizhou", "Yunnan", "Others"]
r1 = lambda *v: [str(x) for x in v]
S18 = dict(title="Appendix 7: New expansion - year 1", rows=[
    ("New expansion", [""] * 14),
    ("Per capita income", r1(51271, 81752, 32903, 30924, 38130, 34893, 34242, 63830, 39890, 32514, 37595, 27098, 28421, 39218)),
    ("Average pricing", r1("2417.47", "3854.68", 2000, 2000, 2000, 2000, 2000, "3009.64", 2000, 2000, 2000, 2000, 2000, 2000)),
    ("New - year1", r1(10, 5, 5, 4, 1, 7, 4, 3, 7, 6, 4, 0, 0, "")),
    ("New beds - year1", r1(2000, 1000, 1000, 800, 200, 1400, 800, 600, 1400, 1200, 800, 0, 0, "")),
    ("Occupancy Rate - year1", ["0.6"] * 14),
    ("Actual beds - year1", r1(1200, 600, 600, 480, 120, 840, 480, 360, 840, 720, 480, 0, 0, 0)),
    ("Total revenue (month)", r1(2900969, 2312809, 1200000, 960000, 240000, 1680000, 960000, 1083471, 1680000, 1440000, 960000, 0, 0, 0))],
    lines=[217, 288, 359, 430, 501, 572, 643, 714, 785], rule="8A7377")
a = r1(2, 4, 9, 2, 2, 9, 6, 8, 7, 6, 3, 2, 2, 23); b = r1(400, 800, 1800, 400, 400, 1800, 1200, 1600, 1400, 1200, 600, 400, 400, 4600)
c = r1(4860, 5940, 8520, 2360, 2180, 5020, 3680, 3300, 4100, 7600, 4280, 1440, 940, 4200)
S20 = dict(title="Appendix 11: New expansion - year 5", rows=[
    ("Per capita income", a), ("Average pricing", b), ("New - year5", c),
    ("New beds - year5", r1(11748924, 22896805, 17040000, 4720000, 4360000, 10040000, 7360000, 9931820, 8200000, 15200000, 8560000, 2880000, 1880000, 8400000)),
    ("Occupancy Rate - year5", a), ("Actual beds - year5", b), ("Total revenue (month)", c)],
    lines=[217, 285, 352, 419, 486, 553, 620, 687], rule="9B8689")
prs = Presentation(sys.argv[1]); px = prs.slide_width / 1471
E = lambda v: Emu(int(round(v * px)))
def border(cell, side, col, w):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(A + side): tcPr.remove(old)
    ln = etree.SubElement(tcPr, A + side, w=str(int(w * 12700)), cap="flat", cmpd="sng", algn="ctr")
    if col is None: etree.SubElement(ln, A + "noFill")
    else: etree.SubElement(etree.SubElement(ln, A + "solidFill"), A + "srgbClr", val=col)
    # schema order: lnL lnR lnT lnB ... fill
    order = [A + t for t in ("lnL", "lnR", "lnT", "lnB", "lnTlToBr", "lnBlToTr", "cell3D", "noFill", "solidFill")]
    kids = sorted(list(tcPr), key=lambda e: order.index(e.tag) if e.tag in order else 99)
    for k in kids: tcPr.remove(k); tcPr.append(k)
for n, spec in ((18, S18), (20, S20)):
    s = prs.slides[n - 1]
    shapes = list(s.shapes)
    title = [sh for sh in shapes if sh.name == "ocr b0"][0]; yb = [sh for sh in shapes if sh.name == "ocr b1"][0]
    team = [sh for sh in shapes if sh.has_text_frame and sh.text_frame.text.strip().startswith("Team:")][0]
    for sh in shapes:   # OCR cells and the row rules inside the table area
        top = sh.top / px
        if sh is team or sh is title or sh is yb: continue
        if 125 <= top <= 790 and (sh.has_text_frame or sh.shape_type in (1, 9) or sh.name.startswith("dashed")):
            sh._element.getparent().remove(sh._element)
    yb._element.getparent().remove(yb._element)
    r0 = title.text_frame.paragraphs[0].runs[0]; r0.text = spec["title"]
    for rr in title.text_frame.paragraphs[0].runs[1:]: rr._r.getparent().remove(rr._r)
    title.width = E(900); title.text_frame.word_wrap = False
    for rr in [r for p in team.text_frame.paragraphs for r in p.runs]: rr.font.bold = True; rr.font.size = Pt(12)
    lines = spec["lines"]; nrow = len(spec["rows"]) + 1
    colx = [40, 189] + [189 + 90.5 * (i + 1) for i in range(14)]
    top = 140; gf = s.shapes.add_table(nrow, 15, E(40), E(top), E(colx[-1] - 40), E(lines[-1] - top))
    gf.name = "table: new expansion"
    tbl = gf.table; tblPr = tbl._tbl.tblPr
    for k in ("firstRow", "bandRow"): tblPr.set(k, "0")
    sid = tblPr.find(A + "tableStyleId")
    if sid is not None: tblPr.remove(sid)
    for j in range(15): tbl.columns[j].width = E(colx[j + 1] - colx[j])
    tbl.rows[0].height = E(lines[0] - top)
    for i in range(1, nrow): tbl.rows[i].height = E(lines[i] - lines[i - 1])
    data = [[""] + CITIES] + [[lab] + vals for lab, vals in spec["rows"]]
    for i in range(nrow):
        for j in range(15):
            cell = tbl.cell(i, j); cell.fill.background()
            cell.margin_left = cell.margin_right = E(3 if j == 0 else 1); cell.margin_top = cell.margin_bottom = E(1)
            cell.vertical_anchor = MSO_ANCHOR.BOTTOM if i == 0 else MSO_ANCHOR.MIDDLE
            tf = cell.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT if j == 0 else (PP_ALIGN.CENTER if i == 0 else PP_ALIGN.RIGHT)
            r = p.add_run(); r.text = data[i][j]; f = r.font; f.size = Pt(11.5 if i == 0 else (11.5 if max(len(v) for v in data[i][1:]) >= 8 else 12.5)); f.name = "Arial"
            f.bold = (j == 0 and i > 0); f.color.rgb = RGBColor(0x1A, 0x1A, 0x1A)
            for side in ("lnL", "lnR", "lnT"): border(cell, side, None, 0)
            border(cell, "lnB", spec["rule"], 1.5)
            if i > 0: border(cell, "lnT", spec["rule"], 1.5) if i == 1 else None
prs.save(sys.argv[2])
