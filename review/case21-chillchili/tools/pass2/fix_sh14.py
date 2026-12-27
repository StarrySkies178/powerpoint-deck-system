"""Shibaco slide 14 after boxrun: stray bullet on the first legend line; axis line under the whole chart."""
import sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from lxml import etree
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
prs = Presentation(sys.argv[1]); s = prs.slides[13]; px = prs.slide_width / 2264
for sh in s.shapes:
    if sh.name == "ocr b28":
        for p in sh.text_frame.paragraphs:
            pPr = p._p.pPr
            if pPr is None: continue
            for c in list(pPr):
                if c.tag.split("}")[1] in ("buClr", "buFont", "buChar"): pPr.remove(c)
            etree.SubElement(pPr, A + "buNone"); pPr.set("marL", "0"); pPr.set("indent", "0")
        sh.left = Emu(int(694 * px))
ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Emu(int(57 * px)), Emu(int(765 * px)), Emu(int(686 * px)), Emu(int(765 * px)))
ln.line.color.rgb = RGBColor(0, 0, 0); ln.line.width = Pt(1.5); ln.name = "chart axis"
prs.save(sys.argv[2])
# legend and CAGR column: one text box per line, aligned with the 2026E segments (the OCR boxes had mixed sizes)
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
prs = Presentation(sys.argv[2]); s = prs.slides[13]
for sh in list(s.shapes):
    if sh.name in ("ocr b28", "ocr b21", "ocr b29", "ocr b33", "ocr b20"): sh._element.getparent().remove(sh._element)
def box(t, x, cy, w, align):
    tb = s.shapes.add_textbox(Emu(int(x * px)), Emu(int((cy - 17) * px)), Emu(int(w * px)), Emu(int(34 * px)))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE; tf.auto_size = None
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    p = tf.paragraphs[0]; p.alignment = align; r = p.add_run(); r.text = t; r.font.size = Pt(14); r.font.name = "Arial"
    r.font.color.rgb = RGBColor(0, 0, 0); tb.name = "legend " + t
for name, pct, cy in (("Sparkling Water", "31%", 490), ("R Tea", "30%", 610), ("Milk Tea", "26%", 650), ("Electrolyte water", "30%", 690), ("Other", "94%", 732)):
    box(name, 694, cy, 300, PP_ALIGN.LEFT); box(pct, 990, cy, 70, PP_ALIGN.CENTER)
prs.save(sys.argv[2])
prs = Presentation(sys.argv[2]); s = prs.slides[13]
for sh in s.shapes:
    if sh.has_text_frame and sh.text_frame.text.strip() == "33%":
        for p in sh.text_frame.paragraphs:
            for r in p.runs: r.font.bold = True
prs.save(sys.argv[2])
