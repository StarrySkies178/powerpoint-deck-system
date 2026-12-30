"""clone10 H01 build B: Deloitte-timesaver p.79 (line chart with text), new content changed in place on the A clone.

New topic: container throughput at three (fictional) terminals. One item more: the chart gets an eighth category
(2018-2025 instead of seven points). Only Generators/slideclone.py helpers change the content.
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

PPT = os.path.join(ROOT, "bench", "clone10", "ppt")
A = os.path.join(PPT, "clone10-H01-A.pptx")
B = os.path.join(PPT, "clone10-H01-B.pptx")

shutil.copyfile(A, B)
prs = Presentation(B)
s = prs.slides[0]
shapes = {sh.name: sh for sh in s.shapes}

# --- title: two lines in two colours (green line, grey line after a line break), kept run by run.
title = shapes["Title 1"]
L1, L2 = "Terminal throughput", "Three quays, 2018-2025"
sc.replace_text(s, "Line charts", L1)          # green run
sc.replace_text(s, "  T", "  ")                # removes the empty grey run before the break (cross-run match)
sc.replace_text(s, "wo with text", L2)         # grey run after the break
# the title box is never touched; each line must still fit one line of the band
bp = title.text_frame._txBody.find(f"{{{sc.A_NS}}}bodyPr")
avail = (title.width - int(bp.get("lIns", 91440)) - int(bp.get("rIns", 91440))) / sc.EMU
for line in (L1, L2):
    w = sc.text_width_in(line, 30, False, "Arial")
    assert w < avail, (line, w, avail)

# --- chart title (10 pt bold, auto-fit box 2.13 in wide above the plot): one line
ct = shapes["Text Placeholder 12"]
CT = "Containers handled ('000 TEU)"
assert sc.text_width_in(CT, 10, True, "Arial") < ct.width / sc.EMU
sc.fill_para(ct.text_frame.paragraphs[0], CT)

# --- chart: eight years instead of seven points (one category more), three series keep their formats in order
chart = shapes["Chart 9"].chart
years = [str(y) for y in range(2018, 2026)]
sc.set_chart(chart, years, {
    "North Quay": [42.0, 45.5, 38.2, 47.9, 52.6, 55.1, 61.3, 66.8],
    "East Pier":  [30.4, 33.0, 27.5, 35.8, 41.2, 39.6, 44.0, 48.7],
    "River Dock": [18.9, 20.2, 16.4, 22.7, 24.1, 27.9, 29.5, 33.2],
})

# --- bullets: same seven paragraph slots (three level one, three level two, closing empty paragraph)
sc.set_paragraphs(shapes["Text Placeholder 3"], [
    "North Quay handled 66.8k TEU in 2025, up 59% on 2018",
    "All three quays dipped in 2020, then recovered by 2021",
    "River Dock grew fastest after its 2022 crane upgrade",
    "Rail link adds 4k TEU a year",
    "Night shifts cut berth waits",
    "Two new cranes due in 2026",
    "",
])

# --- source line
sc.replace_text(s, "Quote source descriptor: This is dummy text",
                "Source: terminal operator monthly returns; figures illustrative")

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
