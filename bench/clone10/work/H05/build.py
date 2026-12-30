"""clone10 H05 build B: EY-graphics p.244 (text columns under report covers), new topic: cloud insights.

One item fewer: the fifth column (cover picture + caption) is taken off with remove_item; the four columns left are
spread over the same band (first cover's left to the last cover's left) with set_span, so no empty fifth is left.
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H05-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H05-B.pptx")
shutil.copyfile(A, B)

prs = Presentation(B)
s = prs.slides[0]
sh = {x.name: x for x in s.shapes}

# title: set_title keeps the box (two lines at 30 pt as in A: "Cloud" / "Insights")
sc.set_title(sh["object 2"], "Cloud Insights")

# intro paragraph, from its own runs
sc.fill_para(sh["object 3"].text_frame.paragraphs[0],
             "Cloud Insights help clients see how cloud platforms are reshaping cost, resilience and control "
             "across the business, and why a clear cloud strategy is now a core part of operating performance.")

# items: (cover picture, caption box), left to right
items = [("object 13", "object 4"), ("object 11", "object 5"), ("object 9", "object 6"),
         ("object 10", "object 7"), ("object 12", "object 8")]
captions = [
    ("Moving the core", "Lessons from 40 bank migrations to the public cloud"),
    ("Cost under control", "FinOps habits that cut cloud spend without slowing delivery"),
    ("Resilience by design", "How the outages of 2025 are changing recovery targets, testing and provider contracts"),
    ("Building cloud skills", "Key findings from the Global Cloud Workforce Survey 2026"),
]
for (pic, cap), (head, body) in zip(items, captions):
    ps = sh[cap].text_frame.paragraphs
    sc.fill_para(ps[0], head)
    sc.fill_para(ps[1], body)

# one item fewer: the fifth column
first_left = sh[items[0][0]].left / sc.EMU
last_left = sh[items[4][0]].left / sc.EMU
sc.remove_item(s, [sh[items[4][0]], sh[items[4][1]]])
pitch = (last_left - first_left) / 3
for k, (pic, cap) in enumerate(items[:4]):
    d = first_left + k * pitch - sh[pic].left / sc.EMU
    for name in (pic, cap):
        sc.set_span(sh[name], left_in=sh[name].left / sc.EMU + d)

# page footer text of the source page (placeholders on the slide)
sc.replace_text(s, "24", "31")
sc.fill_para(sh["object 15"].text_frame.paragraphs[0], "Technology: cloud in practice")

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
