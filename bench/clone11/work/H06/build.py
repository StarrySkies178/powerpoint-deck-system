"""clone11 H06 B: RB 181 measures plan, new content (ERP invoicing rollout), one row more (row 2 filled)."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
import slideclone as sc

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H06-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H06-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); s = prs.slides[0]
by = lambda name: next(x for x in s.shapes if x.name == name)

sc.set_title(by("Rectangle 2"), "Invoicing on the new ERP – planned individual steps")
sc.replace_text(s, "...", "Move all invoicing onto the new ERP system")   # first '...' is the Measure line
sc.replace_text(s, "…", "Mar 2027")
for name, txt in [("Text Box 12", ["Planned steps"]), ("Text Box 13", ["Owner"]), ("Text Box 14", ["Helped by"]),
                  ("Text Box 15", ["Output"]), ("Text Box 26", ["Bud-", "get"]), ("Text Box 28", ["Done"])]:
    sc.set_paragraphs(by(name), txt)

# row 1 cells: the '...' filler boxes are 0.22 in wide; widen each to its column (never narrowed)
cols = [("Text Box 10", None), ("Text Box 11", None), ("Text Box 29", 1.05), ("Text Box 30", 1.05),
        ("Text Box 31", 0.72), ("Text Box 32", 0.34), ("Text Box 33", 0.30), ("Text Box 34", 0.34),
        ("Text Box 35", 0.36), ("Text Box 36", 0.34)]
row1 = [by(n) for n, _ in cols]
for sh, (_, w) in zip(row1, cols):
    if w: sc.set_span(sh, width_in=w)

# one item more: row 2 (the form's empty second band, below Line 37) gets its own cells
dy = (by("Line 37").top - (by("Rectangle 4").top + by("Rectangle 4").height)) / sc.EMU
els = [sc.repeat_shape(s, sh, 0, dy) for sh in row1]
row2 = [next(x for x in s.shapes if x._element is e) for e in els]

data = [["1.", "Map today's invoice flows and data owners", "Finance lead", "IT team", "Flow chart",
         "Feb", "3w", "Mar", "€20k", "Yes"],
        ["2.", "Run a pilot invoice cycle in two units", "IT lead", "Pilot units", "Test report",
         "Apr", "6w", "May", "€45k", "No"]]
for row, vals in zip([row1, row2], data):
    for sh, v in zip(row, vals): sc.set_paragraphs(sh, [v])

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
