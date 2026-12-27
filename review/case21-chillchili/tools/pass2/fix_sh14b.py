"""Shibaco slide 14, second pass: timeline headings and items, letter badges, Risk & Mitigation heading, risk table text."""
import sys
sys.path.insert(0, "/tmp/nr/nat")
import boxrun
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[13]; px = prs.slide_width / 2264; E = lambda v: Emu(int(round(v * px)))
RED, NAVY, BLACK, WHITE = RGBColor(0xC0, 0x28, 0x1E), RGBColor(0x2E, 0x3A, 0x8C), RGBColor(0, 0, 0), RGBColor(0xFF, 0xFF, 0xFF)
by = {sh.name: sh for sh in s.shapes}
def drop(*names):
    for n in names:
        if n in by: by[n]._element.getparent().remove(by[n]._element)
def one(name, t, size, bold, col, w=None, left=None):
    sh = by[name]; p = sh.text_frame.paragraphs[0]
    for r in list(p.runs): r._r.getparent().remove(r._r)
    r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = "Arial"
    sh.text_frame.word_wrap = False
    if w: sh.width = E(w)
    if left is not None: sh.left = E(left)
def runs(name, parts):
    sh = by[name]
    for p, ps in zip(sh.text_frame.paragraphs, parts):
        for r in list(p.runs): r._r.getparent().remove(r._r)
        for t, size, bold, col in ps:
            r = p.add_run(); r.text = t; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = col; r.font.name = "Arial"
one("ocr b10", "Penetrate more M&Ps", 14, True, RED, 420)
one("ocr b12", "Increase # of M&P", 14, False, BLACK, 330); drop("ocr b13")
one("ocr b17", "Lay out vending machines", 14, True, RED, 420)
one("ocr b26", "Product & Brand", 14, True, NAVY, 330); drop("ocr b27")
one("ocr b34", "Risk & Mitigation", 18, True, BLACK, 420); by["ocr b34"].top = E(718); by["ocr b34"].height = E(40); drop("ocr b35")
for sh in list(s.shapes):                              # traced '&' between 'Risk' and 'Mitigation'
    x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
    if sh.shape_type == 5 and 1215 < x < 1270 and 715 < y < 760 and w < 40: sh._element.getparent().remove(sh._element)
runs("ocr b41", [[("Giants ban distr. from", 14, False, BLACK)], [("cooperating with Genki", 14, False, BLACK)]])
runs("ocr b45", [[("Consumers’ preferences", 14, False, BLACK)], [("change for novelty", 14, False, BLACK)]]); by["ocr b45"].left = E(1451)
from lxml import etree
A_ = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
for p in by["ocr b45"].text_frame.paragraphs:
    p.alignment = PP_ALIGN.LEFT; pPr = p._p.get_or_add_pPr()
    for c in list(pPr):
        if c.tag.split("}")[1] in ("buClr", "buFont", "buChar", "buAutoNum"): pPr.remove(c)
    etree.SubElement(pPr, A_ + "buNone"); pPr.set("marL", "0"); pPr.set("indent", "0")
runs("ocr b49", [[("New brands plagiarize", 14, False, BLACK)], [("Genki", 14, False, BLACK)]])
one("ocr b52", "Probability", 13.5, False, BLACK, 140)
# letter badges A, B, C: traced outlines replaced by filled circles with the letter
for sh in list(s.shapes):
    x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
    if sh.shape_type == 5 and 1135 < x < 1175 and (250 < y < 290 or 400 < y < 440 or 555 < y < 595) and w < 32: sh._element.getparent().remove(sh._element)
boxrun.punch(s, (1136, 252, 1170, 286), px, "FFFFFF"); boxrun.punch(s, (1136, 401, 1170, 433), px, "FFFFFF"); boxrun.punch(s, (1136, 558, 1170, 590), px, "FFFFFF")
for L, cy, col in (("A", 271, RED), ("B", 420, RED), ("C", 577, NAVY)):
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, E(1140), E(cy - 13), E(26), E(26)); c.fill.solid(); c.fill.fore_color.rgb = col; c.line.fill.background()
    st = c._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}style")
    if st is not None: c._element.remove(st)
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = L; r.font.size = Pt(10); r.font.bold = True; r.font.color.rgb = WHITE
    c.name = "badge " + L
# Product & Brand gantt bars are lavender in the original (grey in the rebuild)
for sh in s.shapes:
    x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
    if 1840 < x < 1960 and 610 < y < 700 and w > 150 and h < 30 and sh.shape_type in (1, 5):
        try: sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(0xD6, 0xD6, 0xF2)
        except Exception: pass
prs.save(out)
