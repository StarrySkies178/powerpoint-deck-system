"""Fusion slide 3, second pass: CAGR column, legend of the market-share chart, Key Drivers / Increase Volume, driver text sizes."""
import sys, re
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[2]; px = prs.slide_width / 1619; E = lambda v: Emu(int(round(v * px)))
BLACK, RED = RGBColor(0, 0, 0), RGBColor(0xC0, 0x28, 0x1E)
def gone(pred):
    n = 0
    for sh in list(s.shapes):
        x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
        if pred(sh, x, y, w, h): sh._element.getparent().remove(sh._element); n += 1
    return n
def box(t, cx, cy, w, size, bold=False, under=False, color=BLACK, align=PP_ALIGN.CENTER, x0=None, name=None):
    x = cx - w / 2 if x0 is None else x0
    tb = s.shapes.add_textbox(E(x), E(cy - 18), E(w), E(36)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.auto_size = None
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = t
    r.font.size = Pt(size); r.font.bold = bold; r.font.underline = under; r.font.color.rgb = color; r.font.name = "Arial"
    tb.name = name or ("text " + t); return tb
# CAGR column: old OCR boxes (mixed 7.5-15 pt, 'CAGRR') and any traced glyphs there
names = {"ocr b8", "ocr b11", "ocr b12", "ocr b15", "ocr b21", "ocr b22", "ocr b36", "ocr b37"}
gone(lambda sh, x, y, w, h: sh.name in names or (sh.shape_type in (5, 13) and 555 < x and x + w < 800 and 255 < y and y + h < 570))
for cx, a, b, c, d, e in ((606, "CAGR", "(18-21)", "~8%", "~70%", "~2%"), (737, "CAGR", "(21-26E)", "~13%", "~40%", "~1%")):
    box(a, cx, 289, 120, 15, under=True); box(b, cx, 319, 120, 15); box(c, cx, 347, 120, 15)
    box(d, cx, 431, 120, 15, bold=True); box(e, cx, 544, 120, 15)
# legend of the market-share chart
gone(lambda sh, x, y, w, h: sh.name in ("ocr b18", "ocr b28") or (sh.shape_type in (1, 5, 13) and 1380 < x and y > 300 and y + h < 512 and x + w < 1600 and sh.name != "ocr b14"))
for t, cy in (("PepsiCo", 372), ("Mingren", 418), ("Genki Forest", 454), ("Others", 490)):
    box(t, 0, cy, 140, 13, align=PP_ALIGN.LEFT, x0=1393)
box("Sugar-free", 0, 394, 130, 13, color=RED, align=PP_ALIGN.LEFT, x0=1480); box("players", 0, 418, 130, 13, color=RED, align=PP_ALIGN.LEFT, x0=1480)
r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(1387), E(402), E(129), E(68)); r.fill.background(); r.line.color.rgb = RED; r.line.width = Pt(1)
st = r._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
if st is not None: r._element.remove(st)
r.name = "sugar-free players bracket"
# grey heading band behind 'Increase Volume' (lost in the rebuild), as behind 'Rising Price'
g = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, E(68), E(665), E(237), E(32)); g.fill.solid(); g.fill.fore_color.rgb = RGBColor(0xED, 0xED, 0xED); g.line.fill.background()
st = g._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
if st is not None: g._element.remove(st)
g.name = "heading band"; el = g._element; tree = el.getparent(); tree.remove(el); tree.insert(3, el)
# Key Drivers heading (was 'Key' traced + 'Dri' + 've's') and Increase Volume
gone(lambda sh, x, y, w, h: sh.name == "ocr b44" or (sh.shape_type in (5, 13) and 370 < x and x + w < 525 and 640 < y and y + h < 680))
kd = box("Key Drivers", 440, 664, 140, 15, name="Key Drivers")
for sh in s.shapes:
    if sh.name == "ocr b45":
        rs = sh.text_frame.paragraphs[0].runs; rs[0].text = "Increase Volume"
        for r_ in rs[1:]: r_.text = ""
        rs[0].font.bold = True; rs[0].font.size = Pt(15); rs[0].font.color.rgb = BLACK
        sh.left, sh.top, sh.width, sh.height = E(106), E(668), E(200), E(28)
    if sh.name in ("ocr b49", "ocr b51"):             # left driver text ran into the right column
        for p in sh.text_frame.paragraphs:
            for r_ in p.runs: r_.font.size = Pt(13.5)
    if sh.name in ("ocr b50", "ocr b52"):
        for p in sh.text_frame.paragraphs:
            for r_ in p.runs: r_.font.size = Pt(13.5)
    if sh.name == "ocr b49":
        sh.text_frame.paragraphs[0].runs[0].text = "Growing health awareness: Baidu"
prs.save(out)
prs = Presentation(out); s = prs.slides[2]
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text.strip().startswith("Non-cola"):
        for p in sh.text_frame.paragraphs:
            for r_ in p.runs: r_.font.bold = False
prs.save(out)
