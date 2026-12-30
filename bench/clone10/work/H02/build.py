"""clone10 H02 build B: EY-graphics p.226 (text columns), new content changed in place on a copy of the A clone.

Topic: IT advisory (was: performance advisory). Five columns become four: the last column ("Process controls") is
taken off with remove_item (close_gap="left"), and the four left keep their widths and their pitch (same gutters) and
are centred on the band the five filled (under the section badge) with set_span, so no empty place is left at one side.
"""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H02-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H02-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
slide = prs.slides[0]
by_name = {s.name: s for s in slide.shapes}

# title: keep its first run ("We ") and put the rest into the second run, which carries the title's letter spacing
title = by_name["object 2"]
sc.replace_text(slide, "optimize processes that drive  business outcomes", "modernize systems that drive  digital growth")
assert title.text_frame.text == "We modernize systems that drive  digital growth", title.text_frame.text

# columns, left to right: (table shape, header, bullets in the order of the old ones)
COLS = [
    ("object 4", "Strategy", [
        "IT strategy and roadmap, including architecture and sourcing",
        "IT operating model design and benchmarking",
        "IT cost and value analysis",
        "Portfolio and project governance",
        "Enterprise architecture management",
        "IT shared services"]),
    ("object 7", "Security", [
        "Cyber threat and risk assessment, including identity, network, cloud, third-party and data protection gaps",
        "Security operations design, including monitoring, response and threat intelligence",
        "Identity and access management",
        "Privacy and data protection"]),
    ("object 3", "Data and AI", [
        "Data strategy and governance",
        "Data platform design",
        "Analytics and AI use cases, leveraging a value-driven roadmap",
        "Master data quality",
        "Self-service reporting",
        "Forecasting and scenario modelling"]),
    ("object 6", "Cloud services", [
        "Cloud readiness and strategy",
        "Application migration and modernization",
        "Cloud cost optimization",
        "Managed and hybrid services"]),
]
for name, head, bullets in COLS:
    tbl = by_name[name].table
    sc.set_cell(tbl, 0, 0, head)                                   # header: one paragraph, its first run's format
    paras = tbl.cell(1, 0).text_frame.paragraphs
    assert len(paras) == len(bullets), (name, len(paras))
    for p, new in zip(paras, bullets):
        old = "".join(r.text for r in p.runs[2:])                  # runs 0-1: the Wingdings 3 bullet and its space
        sc.replace_text(slide, old, new)                           # into the first text run, its format kept
    got = [p.text[2:] for p in tbl.cell(1, 0).text_frame.paragraphs]
    assert got == bullets, (name, got)

# one item fewer: the fifth column goes; the four left keep width and pitch, centred on the old band
tabs = [by_name[n] for n, _, _ in COLS]
last = by_name["object 5"]
band_l, band_r = tabs[0].left, last.left + last.width
pitch = tabs[1].left - tabs[0].left
sc.remove_item(slide, [last], close_gap="left")     # nothing after it moves; the spread below closes its place
w = tabs[0].width
start = (band_l + band_r - (3 * pitch + w)) / 2                # same pitch as A, centred on the old band
lefts = [start + i * pitch for i in range(4)]
for t, x in zip(tabs, lefts):
    sc.set_span(t, left_in=x / sc.EMU)

# section number badge and footer label
sc.replace_text(slide, "2", "3")
assert by_name["object 10"].text_frame.text == "3"
sc.replace_text(slide, "performance", "technology")

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
