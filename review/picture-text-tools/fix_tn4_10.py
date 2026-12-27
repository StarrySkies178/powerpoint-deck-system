"""fix_tn4_10.py in.pptx out.pptx : TrueNorth reference slides 4 and 10 (held6 H01, H07). The faults are the
rebuild's: the original page shows none of them.
Slide 4: title line 2 was split (a traced '&' glyph between 'higher-tier' and a second OCR box): one title box now,
'& lower-tier cities' as text; the market chart printed its years under the OCR year row: chart labels hidden;
'Convenience & Quality' / 'Convenience & Price' were split boxes (9 pt / 13 pt, '&' lost): one box each, 13 pt
italic; 'Market growth' 11.5 pt next to 13 pt text: one line, 13 pt, with the original's bold italic.
Slide 10: stray 'A' (part of the table picture) erased from the picture's pixels, 'Accessibility' at the column
heads' size; the four zone blocks (headings at mixed sizes, lost dashes, hollow traced stars) rewritten as the
original lays them out (Calibri 16, '- ' lines, red italic status, filled stars); OCR junk 'adopt t su' removed;
chart zone labels (8.5 to 12.5 pt) one size, right-aligned; 'Master franchise', priority-box labels and the
legend at the original's sizes; title line 2 bold as line 1."""
import sys, io
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from PIL import Image
from lxml import etree
prs = Presentation(sys.argv[1]); px = prs.slide_width / 1471; E = lambda v: Emu(int(round(v * px)))
C_ = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
def by(s): return {sh.name: sh for sh in s.shapes}
def rm(sh): sh._element.getparent().remove(sh._element)
def setruns(sh, paras, size, font="Arial", col="2F2E30"):
    tf = sh.text_frame
    for p in list(tf.paragraphs)[1:]: p._p.getparent().remove(p._p)
    p0 = tf.paragraphs[0]
    for r in list(p0.runs): r._r.getparent().remove(r._r)
    for i, pr in enumerate(paras):
        p = p0 if i == 0 else tf.add_paragraph()
        for t, b, it, c in pr:
            r = p.add_run(); r.text = t; f = r.font; f.size = Pt(size); f.name = font; f.bold = b; f.italic = it; f.color.rgb = RGBColor.from_string(c or col)
def tb(s, x, y, w, h, paras, size, font="Arial", col="0B090C", align=PP_ALIGN.LEFT, sp=None):
    t = s.shapes.add_textbox(E(x), E(y), E(w), E(h)); tf = t.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    for i, pr in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align
        if sp: p.line_spacing = Pt(sp * 72 / 110.3)
        for t_, b, it, c in pr:
            r = p.add_run(); r.text = t_; f = r.font; f.size = Pt(size); f.name = font; f.bold = b; f.italic = it; f.color.rgb = RGBColor.from_string(c or col)
    return t
# ---- slide 4
s = prs.slides[3]; b = by(s)
ttl = b["ocr b0"]; l1 = ttl.text_frame.paragraphs[0].runs[0].text
setruns(ttl, [[(l1, True, False, "030304")], [("growing potential in both higher-tier & lower-tier cities", True, False, "030304")]], 26)
ttl.width = E(1200); ttl.text_frame.word_wrap = False
rm(b["ocr b1"]); rm(b["Freeform 32"])
for e in b["chart: fresh fruit retail market"].chart._chartSpace.iter(C_ + "catAx") if "chart: fresh fruit retail market" in b else []:
    e.find(C_ + "tickLblPos").set("val", "none")
for sh in s.shapes:
    if sh.has_chart and sh.left / px < 100:
        for e in sh.chart._chartSpace.iter(C_ + "catAx"): e.find(C_ + "tickLblPos").set("val", "none")
for keep, drop, words in (("ocr b65", "ocr b63", "Convenience & Quality"), ("ocr b70", "ocr b71", "Convenience & Price")):
    k = b[keep]; setruns(k, [[(words, False, True, "2F2E30")]], 13); k.width = E(215); k.text_frame.word_wrap = False; k.top = E(k.top / px - (2 if keep == "ocr b65" else 0)); rm(b[drop])
for sh in s.shapes:   # traced '&' glyphs between the two words
    if sh.shape_type == 5 and 655 < sh.left / px < 690 and 690 < sh.top / px < 770 and sh.width / px < 25: rm(sh)
mg = b["ocr b58"]; rm(b["ocr b57"])
setruns(mg, [[("Market growth will ", False, False, None), ("be back to normal", True, True, None), (" after COVID-19", False, False, None)]], 13)
mg.width = E(480); mg.text_frame.word_wrap = False
# ---- slide 10
s = prs.slides[9]; b = by(s)
pic = b["Picture 66"]; im = Image.open(io.BytesIO(pic.image.blob)).convert("RGB"); sx = im.size[0] / (pic.width / px)
x0, y0, x1, y1 = [int(v) for v in ((1286 - pic.left / px) * sx, (651 - pic.top / px) * sx, (1301 - pic.left / px) * sx, (675 - pic.top / px) * sx)]
pxl = im.load()
def wipe(a, b_, c, d, only_red=False):
    X0, Y0, X1, Y1 = [int(v) for v in ((a - pic.left / px) * sx, (b_ - pic.top / px) * sx, (c - pic.left / px) * sx, (d - pic.top / px) * sx)]
    bg = pxl[X0 - 2, Y0 - 2]
    for x in range(X0, X1):
        for y in range(Y0, Y1):
            q = pxl[x, y]
            if not only_red or (q[0] - max(q[1], q[2]) > 25): pxl[x, y] = bg if not only_red else (255, 255, 255)
wipe(1283, 648, 1302, 677)
wipe(840, 720, 1005, 745, only_red=True)   # red smear of the ellipse over 'Master franchise' (not in the original)
buf = io.BytesIO(); im.save(buf, "PNG"); buf.seek(0)
np_ = s.shapes.add_picture(buf, pic.left, pic.top, pic.width, pic.height); np_.name = "Picture 66 (stray A removed)"; pic._element.addprevious(np_._element); rm(pic)
setruns(b["ocr b39"], [[("Accessibility", True, False, "09090A")]], 13); b["ocr b39"].left = E(1289); b["ocr b39"].width = E(115)
for n in ("Freeform 37", "Freeform 58"): rm(b[n])   # OCR junk fragments ('adopt t su b')
mp = b["Picture 64"]; mi = Image.open(io.BytesIO(mp.image.blob)).convert("RGB"); ms = mi.size[0] / (mp.width / px); mpx = mi.load()
for a, b_, c, d in ((778, 260, 799, 278), (710, 495, 733, 513), (883, 258, 906, 281)):   # + a filled star of the original under the new stars   # the original's '- ' of two zone blocks, baked into the map picture
    X0, Y0, X1, Y1 = [int(v) for v in ((a - mp.left / px) * ms, (b_ - mp.top / px) * ms, (c - mp.left / px) * ms, (d - mp.top / px) * ms)]
    for x in range(max(0, X0), X1):
        for y in range(max(0, Y0), Y1):
            q = mpx[x, y]
            if sum(q) < 700: mpx[x, y] = (255, 255, 255)
buf2 = io.BytesIO(); mi.save(buf2, "PNG"); buf2.seek(0)
nm = s.shapes.add_picture(buf2, mp.left, mp.top, mp.width, mp.height); nm.name = "Picture 64 (stray dashes removed)"; mp._element.addprevious(nm._element); rm(mp)
for n in ("ocr b3", "ocr b4", "ocr b8", "ocr b10", "ocr b25", "ocr b26", "ocr b30", "ocr b31", "ocr b48"): rm(b[n])
for n in ("Freeform %d" % i for i in range(49, 58)):
    if n in b: rm(b[n])
RED, INK = "BE122A", "0B090C"
for hx, hy, title, lx, ly, center, status, stars in ((100, 152, "Midwest Zone", 78, 187, "Chongqing", "Partly entered", 2), (817, 158, "Northern Zone", 783, 196, "Tianjin", "Already entered", 3),
                                                     (102, 454, "Southern Zone", 78, 493, "Guangzhou", "Not entered yet", 1), (747, 459, "Core Zone", 716, 491, "Hangzhou", "Already entered", 4)):
    tb(s, hx, hy, 260, 28, [[(title, False, False, INK)]], 16.5, "Calibri")
    tb(s, lx, ly, 260, 90, [[("- Center: " + center, False, False, INK)], [("- " + status, False, True, RED)], [("- Priority: " + " ".join("★" * stars), False, False, INK)]], 16, "Calibri", sp=29.7)
A_ = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
for n in ("ocr b18", "ocr b20", "ocr b23", "ocr b28"):
    sh = b[n]; r = sh.left + sh.width; t = sh.text_frame.text
    setruns(sh, [[(t, False, False, "272729")]], 13, "Calibri"); sh.text_frame.paragraphs[0].alignment = PP_ALIGN.RIGHT
    pPr = sh.text_frame.paragraphs[0]._p.get_or_add_pPr()
    for e in list(pPr):
        if e.tag in (A_ + "buChar", A_ + "buAutoNum", A_ + "buFont"): pPr.remove(e)
    pPr.set("marL", "0"); pPr.set("indent", "0"); etree.SubElement(pPr, A_ + "buNone")
    sh.width = E(150); sh.left = r - sh.width; sh.text_frame.word_wrap = False
setruns(b["ocr b47"], [[("Master franchise", True, False, "09090A")]], 12.5); b["ocr b47"].width = E(160)
for n, t in (("ocr b36", "High priority"), ("ocr b38", "zones"), ("ocr b44", "Low priority"), ("ocr b49", "zones")):
    sh = b[n]; setruns(sh, [[(t, True, False, "201F21")]], 15); sh.left = E(90); sh.width = E(155); sh.text_frame.paragraphs[0].alignment = PP_ALIGN.CENTER; sh.text_frame.word_wrap = False
b["ocr b38"].top = E(637); b["ocr b49"].top = E(731)
setruns(b["ocr b2"], [[("Provinces entered", False, False, "272729")]], 13)
for p in b["ocr b1"].text_frame.paragraphs:
    for r in p.runs: r.font.bold = True
prs.save(sys.argv[2])
# slide 4: the two 'Convenience & ...' background boxes carried the traced '&' as holes in their path (subpaths):
# keep only the outer box subpath
prs = Presentation(sys.argv[2]); s = prs.slides[3]; A_ = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
for sh in s.shapes:
    if sh.name in ("Freeform 9", "Freeform 10"):
        path = sh._element.find(".//" + A_ + "path"); subs = []; cur = None
        for e in list(path):
            if e.tag == A_ + "moveTo": cur = [e]; subs.append(cur)
            elif cur is not None: cur.append(e)
        def span(sub):
            pts = [(int(q.get("x")), int(q.get("y"))) for e in sub for q in e.iter(A_ + "pt")]
            return (max(p[0] for p in pts) - min(p[0] for p in pts)) * (max(p[1] for p in pts) - min(p[1] for p in pts))
        big = max(subs, key=span)
        for sub in subs:
            if sub is not big:
                for e in sub: path.remove(e)
prs.save(sys.argv[2])
