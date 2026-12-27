"""Carbonated case brief slide 1: the third paragraph was split (its second line was a separate box written over the
next line); words lost by OCR restored ('cola carbonates,'). One box, the original's line breaks."""
import sys, copy
from pptx import Presentation
from pptx.util import Pt
p = Presentation(sys.argv[1]); s = p.slides[0]; by = {sh.name: sh for sh in s.shapes}
b1, b2 = by["ocr b1"], by["ocr b2"]
lines = [["Mainland China carbonated beverage market can be divided into cola carbonates, non-cola carbonates with sugar and non-",
          "cola carbonates without sugar. Carbonated beverage Co. is a top brand in non-cola carbonates segment"],
         ["In recent years, the market is growing fast, and the players are expanding rapidly. Carbonated beverage Co. is facing with",
          "intense competition and uncertainty is hovering around the company’s future"],
         ["In a pre-discussion with the Chief Strategy Officer, she mentioned several growth opportunities, incl. penetrating more",
          "channels / point-of sales, entering adjacency segments, etc. The Chief Strategy Officer asked for your team’s help in thinking",
          "through the following key questions and implications to Carbonated beverage Co. (assume no major disruption, e.g., COVID",
          "financial downturn):"]]
tf = b1.text_frame; tmpl = copy.deepcopy(tf.paragraphs[0]._p)
r0 = tf.paragraphs[0].runs[0]; size, col, name = r0.font.size, r0.font.color.rgb if r0.font.color and r0.font.color.type else None, r0.font.name
for para in list(tf.paragraphs)[1:]: para._p.getparent().remove(para._p)
for i, ls in enumerate(lines):
    para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    for r in list(para.runs): r._r.getparent().remove(r._r)
    if i: para.space_before = Pt(6)
    for j, t in enumerate(ls):
        if j: para.add_line_break()
        r = para.add_run(); r.text = t; r.font.size = size; r.font.name = name
        if col is not None: r.font.color.rgb = col
b2._element.getparent().remove(b2._element)
p.save(sys.argv[2])
