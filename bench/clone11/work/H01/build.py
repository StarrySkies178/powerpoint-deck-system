"""clone11 H01 build B: Deloitte driver tree (p.91) refilled in place with a new topic.
New content: FreshCrate (fictional meal-kit firm) revenue driver tree, change on prior year in %.
One item fewer: the line chart (Active subscribers) has 4 categories, FY21-FY24, instead of 5."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H01-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H01-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
by_id = {x.shape_id: x for x in sc._iter_shapes(s.shapes)}

# title: two runs (green line, grey line after a break) kept, text swapped run by run
sc.replace_text(s, "Driver tree chart", "Revenue driver tree")
# A's empty grey run between the two lines is dropped by a cross-run replacement (" " + "" + "D")
sc.replace_text(s, " D", " ")
sc.replace_text(s, "uPont chart with bars", "Spend per subscriber drove the FY24 fall")

# note box (two paragraphs, three lines as in A)
tip = by_id[45].text_frame.paragraphs
sc.fill_para(tip[0], "Revenue = subscriber base x spend per subscriber.")
sc.fill_para(tip[1], "Base = sign-ups - churn.")   # bold, as A's marks line

sc.replace_text(s, "Chart title goes here", "Change on prior year, %")
sc.replace_text(s, "Quote source descriptor: This is dummy text", "Source: FreshCrate annual reports, FY20-FY24")
sc.replace_text(s, "Member Firms and DTTL: Insert appropriate copyright (Go Header & Footer to edit this text)",
                "\u00a9 2026 FreshCrate Ltd. Illustrative figures for discussion only.")

# box headers (group child text boxes) and their charts
FY = ["FY20", "FY21", "FY22", "FY23", "FY24"]
boxes = {   # header shape id: (header, chart shape id, categories, values)
    668708: ("Revenue", 58, FY, [44.2, 28.6, 23.9, 8.1, -22.7]),
    668706: ("Active subscribers", 56, FY[1:], [0.9, 2.7, 1.1, -1.8]),      # one category fewer
    668704: ("Spend per subscriber", 57, FY, [41.8, 27.5, 20.6, 6.9, -21.3]),
    668702: ("Sign-ups", 50, FY, [43.1, 29.1, 22.4, 9.2, -24.1]),
    668700: ("Churned subscribers", 49, FY, [46.5, 30.2, 24.8, 9.6, -21.9]),
}
for hid, (head, cid, cats, vals) in boxes.items():
    sc.fill_para(by_id[hid].text_frame.paragraphs[0], head)
    sc.set_chart(by_id[cid].chart, cats, {head: vals})

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
