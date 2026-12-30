"""H05 build B (clone route, tuning run 2026-12-29): Roland Berger 216, two-phase project with numbered columns.

Clone afresh from the converted deck, then change the content in place. One item fewer: the cross-phase
workstream row (4) is removed and the three column bodies are lengthened to the row's old bottom edge, so the gap
closes and the weeks bar stays where it was.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
from pptx.util import Emu
import slideclone as sc

SRC = "/tmp/conv/Roland-Berger-modules.pptx"
OUT = os.path.join(HERE, "candidate.pptx")
sc.clone_slide(SRC, 216, OUT)

prs = Presentation(OUT)
s = prs.slides[0]
by_id = {sh.shape_id: sh for sh in s.shapes}

# title, phase labels, column headers, weeks
sc.set_paragraphs(by_id[6011], ["Supply-chain redesign"])
sc.set_paragraphs(by_id[6017], ["Diagnose"])
sc.set_paragraphs(by_id[6019], ["Redesign and pilot"])
sc.set_paragraphs(by_id[6026], ["Cost baseline"])
sc.set_paragraphs(by_id[6014], ["Network scan"])
sc.set_paragraphs(by_id[6015], ["Target network and pilot"])
sc.set_paragraphs(by_id[6012], ["6 weeks"])
sc.set_paragraphs(by_id[6013], ["10 weeks"])

# bullets per column (each new paragraph a copy of the source bullet paragraph)
sc.set_paragraphs(by_id[6020], ["Spend by site and lane", "Pallet cost vs. peers", "Savings range sized"])
sc.set_paragraphs(by_id[6021], ["Three options built", "Service levels tested", "Two sites shortlisted"])
sc.set_paragraphs(by_id[6022], ["Target network and phasing in detail", "Pilot run in two regions",
                                "Savings tracked weekly against baseline", "Roll-out plan for the board"])

# one item fewer: row 4 (frame, header strip, header text, badge, bullet box) removed
row4_bottom = by_id[6025].top + by_id[6025].height
for i in (6023, 6024, 6025, 6027, 6039):
    sc.remove_shape(by_id[i])
# close the gap: the three column bodies reach row 4's old bottom edge
for i in (6028, 6029, 6033):
    sh = by_id[i]
    sh.height = Emu(row4_bottom - sh.top)

prs.save(OUT)
print("check_clean:", sc.check_clean(OUT))
