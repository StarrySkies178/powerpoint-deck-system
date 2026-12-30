"""H03 build B (clone route): Deloitte-timesaver slide 43, driver tree with moons, content changed in place.

One item fewer: 4 drivers instead of 5 (bottom box, its connector and its moon row removed; the four rows keep the
original 0.886 in pitch and are centred on the root box, which stays put). Every moon is set to its own rating by
repeating the native moon of that level from the same column (repeat_shape) and removing the original.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, replace_text, set_paragraphs, remove_shape, repeat_shape
from pptx import Presentation

EMU = 914400
SRC = os.path.join(ROOT, "Templates", "Deloitte-timesaver.pptx")
OUT = os.path.join(HERE, "candidate.pptx")
clone_slide(SRC, 43, OUT)
prs = Presentation(OUT)
s = prs.slides[0]
by = {sh.name: sh for sh in s.shapes}

# ---- content ----
TITLE = ("Driver trees", "Revenue drivers")
SUB = ("Moons showing base trends", "Price carries growth in every market")
ROOT_TXT = "Revenue"
DRIVERS = ["Net price", "Volume", "Product mix", "New stores"]          # rows top to bottom
MARKETS = ["UK", "DE", "FR", "US", "CN"]                                # columns left to right
RATING = [[4, 4, 3, 4, 3],     # 4 = full moon ... 0 = empty
          [1, 0, 1, 2, 3],
          [2, 3, 2, 2, 1],
          [0, 1, 0, 1, 4]]
LEGEND = {"strong": "high", "weak": "low"}

replace_text(s, *TITLE); replace_text(s, *SUB)
for k, v in LEGEND.items(): replace_text(s, k, v)

# wrap-none autofit boxes keep their stored width in PowerPoint until edited: fit it to the new text
# (Liberation Sans has Arial's metrics); left-aligned legend labels keep their left edge, centred headers their centre
from PIL import ImageFont
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
def text_w(txt, pt):
    return round(ImageFont.truetype(FONT, 1000).getlength(txt) * pt / 1000 / 72 * EMU)
def fit(sh, txt, pt, centred):
    w = text_w(txt, pt)
    if centred: sh.left = sh.left + (sh.width - w) // 2
    sh.width = w
fit(by["Text Box 32"], LEGEND["strong"], 10, False); fit(by["Text Box 34"], LEGEND["weak"], 10, False)

# ---- grid: columns (header, 5 moons top to bottom by original row) ----
cols = [  # header, row1 full, row2 3/4, row3 1/2, row4 1/4, row5 empty
    ["Rectangle 13", "Oval 69", "Group 98", "Group 99", "Group 100", "Oval 70"],
    ["Rectangle 15", "Oval 58", "Group 97", "Group 96", "Group 95", "Oval 59"],
    ["Rectangle 16", "Oval 47", "Group 92", "Group 93", "Group 94", "Oval 48"],
    ["Rectangle 17", "Oval 36", "Group 91", "Group 90", "Group 89", "Oval 37"],
    ["Rectangle 18", "Oval 19", "Group 86", "Group 87", "Group 88", "Oval 20"],
]
boxes = ["Rectangle 6", "Rectangle 7", "Rectangle 8", "Rectangle 5"]   # kept rows 1-4; Rectangle 4 (row 5) goes
conns = ["AutoShape 10", "AutoShape 11", "AutoShape 12", "AutoShape 9"]  # their connectors; AutoShape 14 goes
root = by["Rectangle 3"]
cy = lambda sh: sh.top + sh.height // 2
root_c = cy(root)
old_c = [cy(by[b]) for b in boxes] + [cy(by["Rectangle 4"])]
pitch = round((old_c[4] - old_c[0]) / 4)
new_c = [root_c + round((k - 1.5) * pitch) for k in range(4)]
dy_row = [new_c[k] - old_c[k] for k in range(4)]

# driver boxes: move, set text
for k, b in enumerate(boxes):
    sh = by[b]; sh.top = sh.top + dy_row[k]; set_paragraphs(sh, [DRIVERS[k]])
set_paragraphs(root, [ROOT_TXT])

# connectors: bentConnector3 from the root's right middle to each box's left middle
for k, c in enumerate(conns):
    sh = by[c]; xf = sh._element.spPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}xfrm")
    for a in ("flipV", "flipH", "rot"):
        if a in xf.attrib: del xf.attrib[a]
    if new_c[k] < root_c:
        xf.set("flipV", "1"); sh.top = new_c[k]; sh.height = root_c - new_c[k]
    else:
        sh.top = root_c; sh.height = new_c[k] - root_c

# headers: keep their gap to the first moon row
for col, mk in zip(cols, MARKETS):
    h = by[col[0]]; h.top = h.top + dy_row[0]; set_paragraphs(h, [mk]); fit(h, mk, 14, True)

# moons: each cell gets a copy of the same column's moon of its level, then the originals go
for ci, col in enumerate(cols):
    level_src = {4: by[col[1]], 3: by[col[2]], 2: by[col[3]], 1: by[col[4]], 0: by[col[5]]}
    for r in range(4):
        src = level_src[RATING[r][ci]]
        repeat_shape(s, src, 0, (new_c[r] - cy(src)) / EMU)
    for name in col[1:]: remove_shape(by[name])

remove_shape(by["Rectangle 4"]); remove_shape(by["AutoShape 14"])
prs.save(OUT)
probs = check_clean(OUT)
print("check_clean:", probs)
