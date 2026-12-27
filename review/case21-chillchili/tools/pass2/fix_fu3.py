"""Fusion slide 3: traced glyph remnants in the title area removed, breadcrumb written as one text line,
title box below the breadcrumb (it overlapped it)."""
import sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
src, out = sys.argv[1:3]
prs = Presentation(src); s = prs.slides[2]; PW = 1619; px = prs.slide_width / PW
E = lambda v: Emu(int(round(v * px)))
gone = 0
for sh in list(s.shapes):
    x, y, w, h = sh.left / px, sh.top / px, sh.width / px, sh.height / px
    if sh.shape_type in (5, 13) and y < 138 and y + h < 145 and h < 60 and w < 400:
        sh._element.getparent().remove(sh._element); gone += 1
byname = {sh.name: sh for sh in s.shapes}
crumb = byname["ocr b60"]; byname["ocr b58"]._element.getparent().remove(byname["ocr b58"]._element)
tf = crumb.text_frame; p = tf.paragraphs[0]
for r in p.runs: r._r.getparent().remove(r._r)
GREY, RED = RGBColor(0xA6, 0xA6, 0xA6), RGBColor(0xC0, 0x28, 0x1E)
for t, c in (("Executive Summary >> ", GREY), ("Market Overview", RED), (" >> Strategy Design >> Implementation >> Appendix", GREY)):
    r = p.add_run(); r.text = t; r.font.size = Pt(11); r.font.bold = True; r.font.color.rgb = c; r.font.name = "Arial"
crumb.left, crumb.top, crumb.width, crumb.height = E(55), E(7), E(900), E(24)
title = byname["title (fixed from slide map)"]
title.top, title.height = E(36), E(104)
prs.save(out); print("removed", gone)
