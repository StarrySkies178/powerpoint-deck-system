import sys
from pptx import Presentation
p = Presentation(sys.argv[1]); n = 0
for s in p.slides:
    for sh in list(s.shapes):
        if sh.has_text_frame and sh.text_frame.text.strip() in ("25", "Arial Narrow", "字体", "字号", "Storyline") and sh.top < 914400 * 1.3:
            rs = [r for pp in sh.text_frame.paragraphs for r in pp.runs if r.text.strip()]
            try: white = all(str(r.font.color.rgb).upper() == "FFFFFF" for r in rs)
            except Exception: white = False
            if white: sh._element.getparent().remove(sh._element); n += 1
p.save(sys.argv[2]); print("template guide labels removed", n)
