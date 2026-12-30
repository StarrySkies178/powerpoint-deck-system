"""clone11 H09 build B: EY 224 three-column 'structured to help you' slide, new content (freight logistics firm)."""
import os, sys, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
import slideclone as sc

A = os.path.join(ROOT, "bench/clone11/ppt/clone11-H09-A.pptx")
B = os.path.join(ROOT, "bench/clone11/ppt/clone11-H09-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B); slide = prs.slides[0]
sh = {s.name: s for s in slide.shapes}

# title (two lines in its band)
sc.set_title(sh["object 11"], "We’re organized to help you plan, move and track your freight")

# column headers: bold words copy the bold yellow runs, the rest the plain runs
heads = {
    ("object 10", 1): [("We ", True), ("plan ", False), ("networks ", True), ("that cut freight costs", False)],
    ("object 20", 1): [("We ", True), ("run ", False), ("operations ", True), ("that keep stock moving", False)],
    ("object 27", 0): [("We ", True), ("build ", False), ("systems ", True), ("that track every load", False)],
}
for (name, i), segs in heads.items():
    sc.fill_para(sh[name].text_frame.paragraphs[i], segs)

# bullet lists: the text after the bullet glyph and its space run is replaced, the glyph runs are kept
bullets = {
    "object 7": ["Network design", "Route planning", "Depot siting", "Demand forecasting"],
    "object 17": ["Carrier booking", "Customs clearance", "Cross-docking", "Returns handling", "Fleet upkeep"],
    "object 28": ["Shipment tracking", "Fleet telematics", "Warehouse software", "Data security"],
}
for name, new in bullets.items():
    for p, t in zip(sh[name].text_frame.paragraphs, new):
        old = "".join(r.text for r in p.runs[2:])
        sc.replace_text(slide, old, t)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
