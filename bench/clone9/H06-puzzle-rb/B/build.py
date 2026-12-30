"""H06 puzzle (Roland Berger modules, slide 399), clone route build B.

Clone the slide afresh from the converted deck, then change the content in place:
  - new labels on the four corner pieces and the centre piece (replace_text, set_paragraphs: run formats kept)
  - one item fewer: the bottom-right piece (freeform 9382 inside the puzzle group) and its label (9388) are
    removed with remove_shape, leaving the "missing piece" the remaining knobs point into
  - footer text changed by run; the slide-number field is left as a field
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, replace_text, set_paragraphs, remove_shape
from pptx import Presentation

SRC = "/tmp/conv/Roland-Berger-modules.pptx"   # Templates/Roland-Berger-modules.ppt, converted
OUT = os.path.join(HERE, "candidate.pptx")

clone_slide(SRC, 399, OUT)
prs = Presentation(OUT)
s = prs.slides[0]


def by_id(shapes, sid):
    for sh in shapes:
        if sh.shape_id == sid: return sh
        if sh.shape_type == 6:
            r = by_id(sh.shapes, sid)
            if r is not None: return r
    return None


# new content: a digital-transformation puzzle with one capability still missing
replace_text(s, "定位目标", "数据平台")
replace_text(s, "结构目标", "客户体验")
replace_text(s, "经营目标", "组织能力")
set_paragraphs(by_id(s.shapes, 9390), ["数字化", "转型路径"])
replace_text(s, "Module und Variations_E", "Digital Transformation_C")

# one item fewer: bottom-right piece and its label
remove_shape(by_id(s.shapes, 9382))   # purple freeform, bottom right of the puzzle group
remove_shape(by_id(s.shapes, 9388))   # its label "管理目标"

prs.save(OUT)
probs = check_clean(OUT)
print("check_clean:", probs)
sys.exit(1 if probs else 0)
