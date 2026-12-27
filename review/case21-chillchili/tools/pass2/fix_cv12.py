"""CVCJ slide 12: after boxrun, the '3.39t' label sits above the native 2028T bar."""
import sys
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
prs = Presentation(sys.argv[1]); s = prs.slides[11]; px = prs.slide_width / 1440
for sh in s.shapes:
    if sh.name == "ocr b8":
        sh.top = Emu(int(146 * px)); sh.height = Emu(int(22 * px)); sh.text_frame.margin_top = 0; sh.text_frame.margin_bottom = 0; sh.text_frame.vertical_anchor = 1; sh.left = Emu(int(1326 * px)); sh.width = Emu(int(66 * px))
        for p in sh.text_frame.paragraphs:
            for r in p.runs: r.font.bold = True; r.font.size = Pt(14); r.font.color.rgb = RGBColor(0x9B, 0x1B, 0x30)
prs.save(sys.argv[2])
