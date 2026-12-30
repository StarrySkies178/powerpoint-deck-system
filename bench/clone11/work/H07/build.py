"""clone11 H07 build B: Deloitte-timesaver p.240 (process circle), new content in place on a copy of A."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H07-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H07-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
by = {sh.shape_id: sh for sh in sc._iter_shapes(s.shapes)}

sc.set_title(by[371719], "The fund cycle, from scouting to reinvestment")
# centre box: heading and body, each keeping its paragraph's format
sc.set_paragraphs(by[266], ["One loop per fund",
                            "Proceeds from each exit pay for the next round of scouting and coaching."])
# eight stage labels, clockwise from the top-left segment (icons kept: link, camera, gavel, cap, can, gears, trophy, plane)
labels = {277: "NETWORK", 278: "SCOUT", 279: "SIGN TERMS", 280: "COACH",
          281: "FUND", 282: "SCALE UP", 283: "EXIT", 284: "REINVEST"}
for i, t in labels.items():
    sc.fill_para(by[i].text_frame.paragraphs[0], t)
sc.replace_text(s, "Member Firms and DTTL: Insert appropriate copyright (Go Header & Footer to edit this text)",
                "Source: fund operating model, illustrative stages")
prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
