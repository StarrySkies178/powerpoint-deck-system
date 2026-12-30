"""clone10 H03 build B: case24-yess p.21 (DCF table) with new content, changed in place on a copy of the A clone.

New topic: an unlevered DCF of a (fictional) Hangzhou rental housing project, years 2026-2043.
One item fewer: the summary block keeps two metrics (NPV, IRR) instead of three (Property Value dropped); its row
is emptied with set_cell (a table row is not a helper) and the bottom rule is moved up by that row's height with
set_span, so no empty band is left above it.
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench/clone10/ppt/clone10-H03-A.pptx")
B = os.path.join(ROOT, "bench/clone10/ppt/clone10-H03-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
s = prs.slides[0]
shapes = {sh.shape_id: sh for sh in s.shapes}
frame, title, source = shapes[3], shapes[4], shapes[5]
tbl = frame.table

# ---- title (two one-line paragraphs, wrap="none"): each line kept within the band's width ----
L1 = "Appendix 7: Simulation and construction of an unlevered DCF model for a"
L2 = "Hangzhou rental housing project"
for t in (L1, L2):
    assert sc.text_width_in(t, 25) < title.width / sc.EMU, t
sc.set_title(title, L1)
sc.fill_para(title.text_frame.paragraphs[1], L2)

# ---- source line ----
sc.fill_para(source.text_frame.paragraphs[0], "Source: Project data, team analysis")

# ---- the model: 18 years, 2026-2043 ----
Y1 = [str(y) for y in range(2026, 2035)]
Y2 = [str(y) for y in range(2035, 2044)]
noi = [-58_000_000, -31_500_000, 960_000, 14_860_000, 29_410_500, 30_386_200, 30_271_400, 30_152_800, 30_030_600]
v = noi[-1]
for i in range(9):
    v = int(round(v - 108_600 - i * 1_900, -2)); noi.append(v)
cf = noi[:4] + [x - 560_000 for x in noi[4:]]           # cash flow after maintenance capex once operating
INV = 89_500_000                                           # total investment 2026-2027
roi = [x / INV for x in noi]
coc = [x / INV for x in cf]

def npv(r): return sum(c / (1 + r) ** i for i, c in enumerate(cf))
lo, hi = 0.0, 1.0
for _ in range(200):
    m = (lo + hi) / 2
    lo, hi = (m, hi) if npv(m) > 0 else (lo, m)
IRR, NPV8 = m, npv(0.08)

def yen(x): return f"(¥{-x:,.0f})" if x < 0 else f"¥{x:,.0f}"
def pct(x): return f"{x * 100:.2f}%"

def row(r, vals):
    for j, t in enumerate(vals): sc.set_cell(tbl, r, 2 + j, t)

sc.set_cell(tbl, 0, 6, "Rental DCF Model")
row(1, Y1)
sc.set_cell(tbl, 2, 1, "Net Rental"); sc.set_cell(tbl, 3, 1, "income")
row(2, [yen(x) for x in noi[:9]]); row(3, Y2); row(4, [yen(x) for x in noi[9:]])
row(5, Y1); row(6, [yen(x) for x in cf[:9]])
sc.set_cell(tbl, 7, 1, "Free Cash Flow")
row(8, Y2); row(9, [yen(x) for x in cf[9:]])
row(10, Y1); row(11, [pct(x) for x in roi[:9]])
sc.set_cell(tbl, 12, 1, "ROI")
row(13, Y2); row(14, [pct(x) for x in roi[9:]])
row(15, Y1); row(16, [pct(x) for x in coc[:9]])
sc.set_cell(tbl, 17, 1, "Cash Yield")
row(18, Y2); row(19, [pct(x) for x in coc[9:]])
sc.set_cell(tbl, 20, 1, "NPV @ 8%"); sc.set_cell(tbl, 20, 6, f"¥{round(NPV8, -2):,.2f}")
sc.set_cell(tbl, 21, 1, "IRR"); sc.set_cell(tbl, 21, 6, pct(IRR))

# ---- one item fewer: the third summary metric (Property Value) goes; its row is emptied and the bottom rule
# moves up by that row's height (no empty band left between the last metric and the rule) ----
sc.set_cell(tbl, 22, 1, " "); sc.set_cell(tbl, 22, 6, " ")
rule = next(sh for sh in s.shapes if sh.name == "rule" and sh.top > frame.top)
sc.set_span(rule, top_in=(rule.top - tbl.rows[22].height) / sc.EMU)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
