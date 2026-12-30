"""clone10 H09 build B: the Gree scoring table (Case-2017-SSSR-GREE-online p.5) with new content.

New topic: after-sales service (delivery, stores, app) instead of digital strength (product, channel, CRM).
Changed in place on a copy of clone10-H09-A.pptx with slideclone helpers only.
One item more: the middle issue box holds three bullets instead of two (set_paragraphs).
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H09-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H09-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
slide = prs.slides[0]
by_id = {s.shape_id: s for s in sc._iter_shapes(slide.shapes)}
F, T = False, True

# title (stays in its band; set_title raises TitleOverflow otherwise)
sc.set_title(by_id[15], "Gree leads peers in store reach but lags in delivery speed and app service")

# small labels
sc.fill_para(by_id[30].text_frame.paragraphs[0], "Service Analysis")
sc.fill_para(by_id[29].text_frame.paragraphs[0], "Evaluation on service level")
sc.fill_para(by_id[11].text_frame.paragraphs[0], "Service gaps Gree must close")
sc.replace_text(slide, "sssr", "team")
sc.replace_text(slide, "analysis", "survey")          # the source line's run (lower case)

# row labels: the last paragraph of each label cell (the empty paragraphs above keep the label under its icon)
tbl = by_id[49].table
for r, label in ((1, "Delivery"), (2, "Stores"), (3, "App")):
    sc.fill_para(tbl.cell(r, 0).text_frame.paragraphs[-1], label)

# Harvey balls: new scores by moving the existing ball groups between cells (set_span; no shape redrawn)
pos = {}   # (row, company) -> (left, top) of the ball in A
for gid, key in ((42, ("D", "G")), (20, ("D", "M")), (51, ("D", "H")),
                 (45, ("S", "G")), (24, ("S", "M")), (54, ("S", "H")),
                 (38, ("A", "G")), (16, ("A", "M")), (58, ("A", "H"))):
    pos[key] = (by_id[gid].left, by_id[gid].top)
new = {45: ("D", "G"), 51: ("D", "M"), 20: ("D", "H"),     # delivery: half, full, 3/4
       24: ("S", "G"), 54: ("S", "M"), 38: ("S", "H"),     # stores:   3/4, half, half
       42: ("A", "G"), 16: ("A", "M"), 58: ("A", "H")}     # app:      quarter, 3/4, 3/4
for gid, key in new.items():
    l, t = pos[key]
    sc.set_span(by_id[gid], left_in=l / sc.EMU, top_in=t / sc.EMU)

# issue box 1 (delivery): three bullets, mixed weight kept by fill_para
p = by_id[31].text_frame.paragraphs
sc.fill_para(p[1], [("Average ", F), ("delivery time", T), (" of 4.2 days vs. 2.1 days at Midea", F)])
sc.fill_para(p[2], [("Relies on ", F), ("third-party couriers", T), (" for 70% of orders, with little control over installation slots", F)])
sc.fill_para(p[3], [("No ", F), ("same-day installation", T), (" offer in any tier-1 city", F)])

# issue box 2 (stores): one bullet more (2 -> 3), one line each, so the box keeps its height
sc.set_paragraphs(by_id[32], ["", "",
                              "Covers 92% of counties, the widest of the three",
                              "Yet 30% of stores run below break-even sales",
                              "Store staff are paid on sales, not on service scores"])

# issue box 3 (app)
p = by_id[33].text_frame.paragraphs
sc.fill_para(p[1], [("App has ", F), ("0.6 million", T), (" monthly users vs. 3.1 million at Midea; booking a repair takes seven steps", F)])
sc.fill_para(p[2], [("Rated 2.9 of 5 in app stores; user reviews cite ", F), ("lost repair requests", T)])

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
