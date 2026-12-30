"""H10 build B (clone route): BCG 22 cloned from the converted .pptx, content changed in place.

New content: a ready-to-feed infant milk market sized for Vietnam. One item fewer: the first column's parameters go
from three boxes to two (box '# of babies' and its 'X' removed, the rest moved to centre in the column, brace with them).
Run from anywhere: python3 B/build.py
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, replace_text, set_paragraphs, remove_shape
from pptx import Presentation

SRC = "/tmp/conv/BCG-writing-clear-slides.pptx"   # .ppt deck: clone from the converted .pptx, as A
if not os.path.exists(SRC): SRC = os.path.join(ROOT, "conv9", "BCG-writing-clear-slides.pptx")
OUT = os.path.join(HERE, "candidate.pptx")

clone_slide(SRC, 22, OUT)
prs = Presentation(OUT); s = prs.slides[0]
sh = {x.shape_id: x for x in s.shapes}

# title: two runs (22 pt line, 18 pt subtitle) in one paragraph, changed run by run
replace_text(s, "MARKET PROJECTION PRIMARILY BASED ON COUNTRY STATISTICS AND CONSUMER RESEARCH",
             "INFANT MILK DEMAND SIZED MAINLY FROM HOSPITAL RECORDS AND PARENT PANELS")
replace_text(s, "Projection Methodology", "Sizing Approach")
replace_text(s, "Example", "Sample")

# row labels and column headers
set_paragraphs(sh[328], ["Vietnam market size"])
set_paragraphs(sh[329], ["Inputs"])
set_paragraphs(sh[330], ["Levers"])
set_paragraphs(sh[331], ["Data"])
set_paragraphs(sh[332], ["Units"])
set_paragraphs(sh[339], ["Value"])
set_paragraphs(sh[335], ["Outlook"])

# parameter boxes
set_paragraphs(sh[341], ["RTF users"])
set_paragraphs(sh[342], ["Bottles per user a day"])
set_paragraphs(sh[343], ["Price per bottle by size"])
set_paragraphs(sh[344], ["Mix-weighted units"])
set_paragraphs(sh[348], ["Five-year path of inputs"])

# one item fewer: remove the first parameter box and the 'X' after it, centre the rest in the column
col_l, col_r = sh[340].left, sh[342].left + sh[342].width
remove_shape(sh[340]); remove_shape(sh[346])
span_l = sh[341].left
dx = (col_l + (col_r - col_l - (col_r - span_l)) // 2) - span_l    # centre span [341.left, col_r] in the column
for i in (341, 345, 342, 359):   # box, X, box, brace under them
    sh[i].left = sh[i].left + dx

# drivers (bullets, one paragraph per bullet)
set_paragraphs(sh[349], ["Births", "Urban share", "Region"])
set_paragraphs(sh[350], ["Income band", "Infant age", "Night feeds"])
set_paragraphs(sh[351], ["Bottle size", "Brand origin", "Sales channel"])
set_paragraphs(sh[352], ["Offers"])
set_paragraphs(sh[353], ["Birth outlook", "RTF adoption", "Price outlook"])

# sources
set_paragraphs(sh[356], ["Statistics Office", "Hospital records", "Parent panel", "Retail audit", "Distributor calls"])
set_paragraphs(sh[355], ["Pharmacy checks", "Price lists"])
set_paragraphs(sh[354], ["Parent panel", "Thailand benchmark", "Statistics Office", "Brand interviews"])

prs.save(OUT)
print("check_clean:", check_clean(OUT))
