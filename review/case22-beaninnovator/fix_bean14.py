"""fix_bean14.py in.pptx out.pptx : BeAnInnovator reference slide 14 (held-out H01 faults).
- the year row was written twice (chart category labels and the OCR text row): chart labels hidden, the text row kept,
  2026E red bold as in the original;
- breadcrumb rewritten as one line with its separators (>> and -), current items red bold;
- title line 1 ran off the slide in Arial: 22.5 pt so each line fits as in the original;
- OCR colour slips: 'market' in heading 1 and 'Sizing' in the legend back to the text colour; legend reads
  'Growth Rate (%)' (not bold) with a dark line, 'Sizing of Genki Forest' swatch dark grey as in the original;
- lower preference chart category labels at the same size as the upper chart (were 8.5 pt)."""
import sys, re
from pptx import Presentation
from pptx.util import Pt, Emu
from pptx.dml.color import RGBColor
from lxml import etree
prs = Presentation(sys.argv[1]); s = prs.slides[13]; px = prs.slide_width / 1471
by = {sh.shape_id: sh for sh in s.shapes}
C = "{http://schemas.openxmlformats.org/drawingml/2006/chart}"
# 1 year row
ch = by[588].chart
ch._chartSpace.find(".//" + C + "catAx").find(C + "tickLblPos").set("val", "none")
r = by[562].text_frame.paragraphs[0].runs[0]; r.font.bold = True; r.font.color.rgb = RGBColor(0xC0, 0x28, 0x1E)
for i in (558, 559, 560, 561): by[i].text_frame.paragraphs[0].runs[0].font.color.rgb = RGBColor(0x26, 0x26, 0x26)
# 2 breadcrumb
GREY, RED = RGBColor(0x7F, 0x7F, 0x7F), RGBColor(0xC0, 0x28, 0x1E)
items = [("Market Analysis", 0), (" >> ", 0), ("Strategy Design", 1), (" – Strategy Summary – Channel Expansion – Pricing – ", 0),
         ("New Product Launch", 1), (" >> Implementation", 0)]
keep = by[514]
for i in (515, 516, 517, 518, 519, 520):
    e = by[i]._element; e.getparent().remove(e)
tf = keep.text_frame; p = tf.paragraphs[0]
for rr in list(p.runs): rr._r.getparent().remove(rr._r)
for t, red in items:
    rr = p.add_run(); rr.text = t; rr.font.size = Pt(11); rr.font.name = "Arial"; rr.font.bold = bool(red)
    rr.font.color.rgb = RED if red else GREY
keep.width = Emu(int(1000 * px)); tf.word_wrap = False
# 3 title
for pp in by[521].text_frame.paragraphs:
    for rr in pp.runs: rr.font.size = Pt(22.5)
# 4 colour slips and legend
for pp in by[523].text_frame.paragraphs:
    for rr in pp.runs: rr.font.color.rgb = RGBColor(0, 0, 0); rr.font.bold = True
for rr in [r for pp in by[543].text_frame.paragraphs for r in pp.runs]:
    rr.font.color.rgb = RGBColor(0, 0, 0); rr.font.bold = False
for i in (537, 546):
    for pp in by[i].text_frame.paragraphs:
        for rr in pp.runs: rr.font.color.rgb = RGBColor(0, 0, 0); rr.font.bold = False
rr = by[534].text_frame.paragraphs[0].runs[0]; rr.text = "Growth Rate (%)"; rr.font.bold = False; rr.font.color.rgb = RGBColor(0, 0, 0)
by[534].text_frame.word_wrap = False
for i, col in ((30, "404040"), (25, "595959")):
    x = by[i]._element
    for c in x.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}srgbClr"): c.set("val", col)
# 5 lower chart labels
x = by[594].chart._chartSpace
for d in x.find(".//" + C + "catAx").iter("{http://schemas.openxmlformats.org/drawingml/2006/main}defRPr"): d.set("sz", "1050")
prs.save(sys.argv[2])
