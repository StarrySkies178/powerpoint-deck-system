"""clone11 H04 build B: OldDriver LG 20 gantt, new content (a coffee chain's roll-out plan), one task fewer."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H04-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H04-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
sh = {x.shape_id: x for x in s.shapes}

# title (two boxes, each one line)
sc.set_title(sh[2996], "Appendix: Verda Coffee should roll out its growth plan in the following order")
sc.set_title(sh[2997], "to grow beyond its home city")

# column heads
for i, sid in enumerate(range(2998, 3003)):
    sc.fill_para(sh[sid].text_frame.paragraphs[0], f"FY {27 + i}")

# workstream heads and tasks
sc.fill_para(sh[2979].text_frame.paragraphs[0], "Grow the café network")
sc.fill_para(sh[2980].text_frame.paragraphs[0], "Build a subscription business")
sc.fill_para(sh[2994].text_frame.paragraphs[0], "Win loyal regular customers")
sc.set_paragraphs(sh[2962], ["Open roastery cafés in three capital cities", "Refit existing cafés with self-order kiosks",
                             "Expand into regional train stations"])
sc.set_paragraphs(sh[2968], ["Launch bean subscriptions on the app", "Sign bulk plans with office caterers",
                             "Open a second roasting plant in the north"])
sc.set_paragraphs(sh[2974], ["Introduce a points-based loyalty card", "Run barista workshops in every city"])

# one task fewer: the last task of the last workstream (its bullet and bar); the grid's bottom line closes up
moved = sh[2960].top
sib = [x for x in s.shapes if x.shape_id not in (2977, 2992, 2950)]   # 2950: off-slide picture, not part of the grid
sc.remove_item(s, [sh[2977], sh[2992]], close_gap="up", siblings=sib)
step = (moved - sh[2960].top) / sc.EMU
for vid in (2951, 2952, 2953, 2954, 2957, 2958):          # the column lines end on the bottom line again
    sc.set_span(sh[vid], height_in=sh[vid].height / sc.EMU - step)

# bars: spans in years from the grid's left edge
X0, U = 10.12, (23.93 - 10.12) / 5
bars = {2981: (0, 4), 2982: (0, 1.5), 2983: (1, 3), 2984: (2.5, 4),
        2985: (0.5, 5), 2986: (0.5, 2), 2987: (1.5, 3.5), 2988: (3, 5),
        2989: (0, 5), 2990: (0, 2.5), 2991: (2, 5)}
for sid, (a, b) in bars.items():
    sc.set_span(sh[sid], left_in=X0 + a * U, width_in=(b - a) * U)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
