"""Fusion: the section breadcrumb on every slide written as one line (was scattered OCR words and traced glyphs that
sat on the title), current section in red as on the page; titles that started inside the breadcrumb strip moved under it."""
import sys, glob
import numpy as np
from PIL import Image
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
src, out = sys.argv[1:3]
prs = Presentation(src); pages = sorted(glob.glob("/tmp/nr/img/case22-fusion/pg-*.png"))
ITEMS = [("Executive Summary", 55, 245), ("Market Overview", 282, 440), ("Strategy Design", 478, 628), ("Implementation", 666, 813), ("Appendix", 850, 939)]
WORDS = {"executive", "summary", "executive summary", "market", "overview", "market overview", "strategy", "design", "strategy design", "implementation", "appendix"}
GREY, RED = RGBColor(0xA6, 0xA6, 0xA6), RGBColor(0xC0, 0x28, 0x1E)
done = []
for si, s in enumerate(prs.slides, 1):
    if si in (1, 3): continue
    a = np.array(Image.open(pages[si - 1]).convert("RGB")).astype(int); W = a.shape[1]; px = prs.slide_width / W
    strip = a[4:34]; red = ((strip[:, :, 0] - strip[:, :, 1]) > 70); grey = (np.abs(strip - 166).sum(2) < 60)
    if grey.sum() < 300: continue                                  # no breadcrumb on this page
    cur = max(range(5), key=lambda i: red[:, ITEMS[i][1]:ITEMS[i][2]].sum())
    if red[:, ITEMS[cur][1]:ITEMS[cur][2]].sum() < 40: continue
    E = lambda v: Emu(int(round(v * px)))
    for sh in list(s.shapes):
        y, h, w = sh.top / px, sh.height / px, sh.width / px
        if sh.has_text_frame and sh.text_frame.text.strip().lower() in WORDS and y < 26: sh._element.getparent().remove(sh._element); continue
        if sh.shape_type in (5, 13) and y < 34 and y + h < 40 and h < 30 and w < 400: sh._element.getparent().remove(sh._element)
    tb = s.shapes.add_textbox(E(54), E(5), E(1000), E(24)); tf = tb.text_frame; tf.word_wrap = False
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    p = tf.paragraphs[0]
    for i, (t, _, _) in enumerate(ITEMS):
        r = p.add_run(); r.text = t + (" >> " if i < 4 else ""); r.font.size = Pt(11); r.font.bold = True; r.font.name = "Arial"
        r.font.color.rgb = RED if i == cur else GREY
        if i == cur and i < 4:
            r.text = t; r2 = p.add_run(); r2.text = " >> "; r2.font.size = Pt(11); r2.font.bold = True; r2.font.name = "Arial"; r2.font.color.rgb = GREY
    tb.name = "breadcrumb"
    for sh in s.shapes:
        if sh.has_text_frame and sh.name.startswith("title") and sh.top / px < 30:
            d = 34 - sh.top / px; sh.top = E(34)
    done.append(f"{si}:{ITEMS[cur][0]}")
prs.save(out); print("breadcrumb rewritten on", done)
# slide 14: 'through' of the title was read into the breadcrumb box ('Implementation through'): put it back in the title line
prs = Presentation(out); s = prs.slides[13]; W = Image.open(pages[13]).size[0]; px = prs.slide_width / W
by = {sh.name: sh for sh in s.shapes}
b0, b2 = by.get("ocr b0"), by.get("ocr b2")
if b0 is not None and b2 is not None and b0.text_frame.text.strip() == "Implementation through":
    b0._element.getparent().remove(b0._element)
    p = b2.text_frame.paragraphs[0]; r0 = p.runs[0]
    import copy
    nr = copy.deepcopy(r0._r); nr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}t").text = "through "
    rp = nr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}rPr")
    if rp is not None: rp.set("b", "0")
    r0._r.addprevious(nr)
    b2.left = Emu(int(877 * px)); b2.width = Emu(int((W - 10 - 877) * px)); b2.text_frame.word_wrap = False
prs.save(out)
