"""clone10 H10 build B: ChillChili p13 ("3S" strategy, cycle) re-told for a seafood retailer, OceanFresh (OF).

Changed in place on a copy of clone10-H10-A.pptx with slideclone helpers only. One item fewer: the fourth
technology tile (Blockchain) is removed with remove_item (end of its row, no hole); the three tiles left are
re-centred under the arrow with set_span.
"""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
import slideclone as sc

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H10-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H10-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
slide = prs.slides[0]
SH = {s.name: s for s in slide.shapes if s.name.startswith("ocr ")}
ALL = list(sc._iter_shapes(slide.shapes))
EMU = sc.EMU


def para(name, i):
    return SH[name].text_frame.paragraphs[i]


def rep(old, new, where):
    """replace_text, after making sure its first hit (in slide order) is in the shape `where`."""
    first = next(s.name for s in ALL if s.has_text_frame and any(old in p.text for p in s.text_frame.paragraphs))
    assert first == where, (old, first, where)
    sc.replace_text(slide, old, new)


# ---- title (two OCR lines; the second box also holds "3S:") ----
sc.set_title(SH["ocr b0"], "To cut 3 spoilage risks, OceanFresh (OF) should adopt a “3S” plan, which")
sc.set_title(SH["ocr b1"], "also extends shelf life, lowers waste and lifts margins in every store")

# ---- pillar headers ----
rep("tandardization", "ourcing control", "ocr b2")          # the "S " drop-cap run stays
rep("mart digitalization", "ensor tracking", "ocr b4")      # follows the drawn "S"
rep("Scale ", "Share ", "ocr b3")                            # "economy" stays

# ---- pillar 1: Sourcing control ----
sc.fill_para(para("ocr b5", 0), "Set one freshness grade for all catch landed in")
sc.fill_para(para("ocr b5", 1), "SC¹ ports")
sc.fill_para(para("ocr b14", 0), "Reject")
sc.fill_para(para("ocr b15", 0), "Normal")
sc.fill_para(para("ocr b16", 0), "Sashimi")
sc.fill_para(para("ocr b23", 0), "Eye clarity")
rep("Tasting", "Smell", "ocr b21")
sc.fill_para(para("ocr b22", 0), "Texture")
sc.fill_para(para("ocr b22", 1), "&Temp")
rep("“Standardization” ", "“Sourcing” ", "ocr b25")
rep("throughout the process", "checks from dock to shelf", "ocr b25")
sc.fill_para(para("ocr b30", 0), "Use catch logs to track all boats and")
sc.fill_para(para("ocr b30", 1), "crews at sea")
sc.fill_para(para("ocr b35", 0), "Run freshness test (smell, colour,")
sc.fill_para(para("ocr b35", 1), "texture) with handheld sensors")
sc.fill_para(para("ocr b38", 0), "Ice-pack and tag each crate with")
sc.fill_para(para("ocr b38", 1), "catch date and boat ID")
sc.fill_para(para("ocr b43", 0), "Keep crates at 0-2°C in transport")
sc.fill_para(para("ocr b47", 0), "with live temperature alerts")
sc.fill_para(para("ocr b40", 0), "Ice")
sc.fill_para(para("ocr b40", 1), "Ship")
sc.fill_para(para("ocr b48", 0), "Consistent")
sc.fill_para(para("ocr b49", 0), "catch grading to")
sc.fill_para(para("ocr b54", 0), "lock in")
sc.fill_para(para("ocr b52", 0), "freshness")

# ---- pillar 2: Sensor tracking ----
sc.fill_para(para("ocr b6", 0), "Build a sensor network to track each crate")
sc.fill_para(para("ocr b6", 1), "and share live data with all SC partners")
sc.fill_para(para("ocr b13", 0), "Shopper")
sc.fill_para(para("ocr b18", 0), "demand")
sc.fill_para(para("ocr b19", 0), "segmentation")
sc.fill_para(para("ocr b12", 0), "Dynamic")
sc.fill_para(para("ocr b17", 0), "catch")
sc.fill_para(para("ocr b20", 0), "allocation")
rep("Full ", "Joint ", "ocr b26")
rep("utilization", "use", "ocr b26")
sc.fill_para(para("ocr b26", 1), "of cold")
sc.fill_para(para("ocr b31", 0), "storage")
sc.fill_para(para("ocr b31", 1), "hubs")
sc.fill_para(para("ocr b27", 0), "Live")
sc.fill_para(para("ocr b27", 1), "sensors to")
sc.fill_para(para("ocr b27", 2), "flag spoilage")
sc.fill_para(para("ocr b33", 0), "early")
sc.fill_para(para("ocr b37", 0), "Live markdown and")
sc.fill_para(para("ocr b37", 1), "demand forecast")
sc.fill_para(para("ocr b45", 0), [("IoT ", False), ("tags", True)])
sc.fill_para(para("ocr b46", 0), [("Cloud ", False), ("app", True)])
sc.fill_para(para("ocr b50", 0), "Sensor tracking can cut spoilage across the whole")
sc.fill_para(para("ocr b53", 0), [("cold chain to ", False), ("reach “sell before it spoils”", True)])

# one item fewer: the fourth tile (Blockchain) at the end of the row, then the three left re-centred
def box(s): return (s.left / EMU, s.top / EMU, (s.left + s.width) / EMU, (s.top + s.height) / EMU)
row = [s for s in slide.shapes if 5.45 < box(s)[1] and box(s)[3] < 6.2 and 5.5 < box(s)[0] and box(s)[2] < 9.8]
t4 = [s for s in row if box(s)[0] >= 8.8]
t13 = [s for s in row if box(s)[2] <= 8.7]
assert len(t4) == 6 and len(t4) + len(t13) == len(row), (len(t4), len(t13), len(row))
x0_old, x1_old = min(box(s)[0] for s in row), max(box(s)[2] for s in row)
sc.remove_item(slide, t4, siblings=[s for s in t13 if s.name in ("Freeform 64", "Freeform 65", "Freeform 66")])
x1_new = max(box(s)[2] for s in t13)
dx = ((x0_old + x1_old) - (x0_old + x1_new)) / 2
for s in t13:
    sc.set_span(s, left_in=s.left / EMU + dx)

# ---- pillar 3: Share economy ----
sc.fill_para(para("ocr b8", 0), "Lon")                 # + the drawn "g" + ...
sc.fill_para(para("ocr b7", 0), "haul")
sc.fill_para(para("ocr b11", 0), "Pool trucks with")
sc.fill_para(para("ocr b11", 1), "partner retailers")
sc.fill_para(para("ocr b11", 2), "on shared routes")
sc.fill_para(para("ocr b11", 3), "Lower unit costs")
rep("Utilization", "Load factor", "ocr b24")
sc.fill_para(para("ocr b29", 0), "45%")
sc.fill_para(para("ocr b32", 0), "80%")
sc.fill_para(para("ocr b36", 0), "95%")
sc.fill_para(para("ocr b28", 0), "Store reach:")
sc.fill_para(para("ocr b28", 1), "300 to 650")
sc.fill_para(para("ocr b34", 0), "Lease spare")
sc.fill_para(para("ocr b34", 1), "cold rooms to")
sc.fill_para(para("ocr b34", 2), "restaurants")
sc.fill_para(para("ocr b39", 0), "Van-sharin")            # + the drawn "g"
sc.fill_para(para("ocr b44", 0), "Pooled vans cut the")
sc.fill_para(para("ocr b44", 1), "cold-chain cost share")
rep("cost to less than", "down to under", "ocr b44")
rep("10%", "8%", "ocr b44")
sc.fill_para(para("ocr b51", 0), "——CFO of OF")

# ---- notes and source ----
sc.fill_para(para("ocr b56", 0), "1. SC refers to supply chain; 2. Load factor: van space used")
sc.fill_para(para("ocr b59", 0), "Store interviews, OF data, team analysis")

prs.save(B)

# own check: no line wider than its box or than the same line in A (all boxes are wrap="none": a longer line
# runs past its box)
def widths(path):
    out = {}
    for s in sc._iter_shapes(Presentation(path).slides[0].shapes):
        if not s.has_text_frame: continue
        for i, p in enumerate(s.text_frame.paragraphs):
            rs = [r for r in p.runs if r.text]
            if rs: out[(s.name, i)] = (p.text, sum(sc.text_width_in(r.text, r.font.size.pt, bool(r.font.bold),
                                                                     r.font.name or "Arial") for r in rs))
    return out
bw = {s.name: s.width / EMU for s in sc._iter_shapes(Presentation(A).slides[0].shapes)}
wa, wb = widths(A), widths(B)
over = [f"{k[0]}[{k[1]}] {t!r} {w:.2f} > {wa[k][1]:.2f}" for k, (t, w) in wb.items() if k in wa and w > max(wa[k][1], bw[k[0]]) + 0.05]
print("wider than A:", over)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
