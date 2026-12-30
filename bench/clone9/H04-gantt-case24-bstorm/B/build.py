"""Build B for H04 (Case-2024-BSTORM-DAJIA-rebuilt, slide 15): clone afresh, change content in place.

New content: a coffee-chain store roll-out. One item fewer: the Gantt drops a row (the 'Operate' row of the
middle section, with its bar and the stray 'Iterate' label); the rows below move up, the section gaps even out.
"""
import copy, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
from pptx.util import Emu
from slideclone import clone_slide, check_clean, replace_text, remove_shape, A_NS

SRC = os.path.join(ROOT, "Templates", "Case-2024-BSTORM-DAJIA-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx")
IN = 914400

clone_slide(SRC, 15, OUT)
prs = Presentation(OUT)
s = prs.slides[0]
by_name = {sh.name: sh for sh in s.shapes}
by_id = {sh.shape_id: sh for sh in s.shapes}


def set_runs(shape, para_runs):
    """Per paragraph, the run texts in order (keeping each run's own format); extra runs are removed.
    para_runs: list over the paragraphs kept, each a list of strings; paragraphs beyond it are removed."""
    body = shape.text_frame._txBody
    ps = body.findall(f"{{{A_NS}}}p")
    for p, texts in zip(ps, para_runs):
        rs = p.findall(f"{{{A_NS}}}r")
        assert len(rs) >= len(texts), (shape.name, texts)
        for r, t in zip(rs, texts): r.find(f"{{{A_NS}}}t").text = t
        for r in rs[len(texts):]: p.remove(r)
    for p in ps[len(para_runs):]: body.remove(p)


def move(sh, dy_in=0.0, dx_in=0.0):
    sh.top = sh.top + int(dy_in * IN); sh.left = sh.left + int(dx_in * IN)


# ---- title and panel headers -------------------------------------------------------------------
set_runs(by_name["ocr b0"], [["Roll-out: ", "The store plan should be phased in over six years, with"],
                             ["safeguards set against the main risks"]])
replace_text(s, "Implementation Timeline", "Store Roll-out Timeline")

# ---- Gantt: years, rows, bars ------------------------------------------------------------------
yr = {"ocr b9": "2027", "ocr b4": "2028", "ocr b5": "2029", "ocr b6": "2030", "ocr b7": "2031", "ocr b8": "2032"}
for n, t in yr.items(): set_runs(by_name[n], [[t]])

set_runs(by_name["ocr b10"], [["Stores"]])
set_runs(by_name["ocr b11"], [["Open City Stores"]])
set_runs(by_name["ocr b12"], [["Launch ", "Online Shop"]])
set_runs(by_name["ocr b14"], [["Supply"]])
set_runs(by_name["ocr b15"], [["Build Roastery"]])
set_runs(by_name["ocr b18"], [["Marketing"]])
set_runs(by_name["ocr b20"], [["Run Loyalty Club"]])
set_runs(by_name["ocr b21"], [["Partner Delivery Apps"]])

# one row fewer: 'Operate' row, its bar (Freeform 11) and the stray 'Iterate' label
for n in ["ocr b16", "ocr b17", "Freeform 11"]: remove_shape(by_name[n])
# 'Consumers' was a picture beside 'Deliverto' (baked-in text): taken off, the label is now all native text
remove_shape(by_name["Picture 30"])

# rows: the last section moves up 0.25 in (of the 0.30 row pitch freed; the middle section stays, so its bar keeps
# clear of the panel-edge fragment Freeform 28 at 3.10 in, which crossed it when it moved down)
for n in ["ocr b18", "ocr b20", "ocr b21", "Freeform 14", "Freeform 4", "Rectangle 6"]: move(by_name[n], -0.25)
# Freeform 23 is the panel-edge fragment that framed the removed row (its lower edge was hidden by that row's bar):
# with the row gone it showed as a stray hairline, so it goes with the row
remove_shape(by_name["Freeform 23"])

# bar timing: year k (0 = first column) starts at x0 + k * pitch; bars set to their new start and length
x0, pitch = 2.56, 0.808
def span(names, k_from, k_to):
    for n in names:
        sh = by_name[n]
        sh.left = int((x0 + k_from * pitch) * IN); sh.width = int((k_to - k_from) * pitch * IN)
span(["Freeform 8"], 0, 6)                        # Open City Stores      2027-2032
span(["Rectangle 9"], 1.5, 6)                     # Launch Online Shop    mid 2028-2032
span(["Freeform 13"], 0, 2.5)                     # Build Roastery        2027-mid 2029
span(["Freeform 14"], 2.5, 6)                     # Run Loyalty Club      mid 2029-2032
span(["Freeform 4", "Rectangle 6"], 1, 6)         # Partner Delivery Apps 2028-2032

# ---- Risk & Mitigation (right) -------------------------------------------------------------------
set_runs(by_name["ocr b13"], [["Gaps in"]])                       # + baked-in 'Operation' in the picture
set_runs(by_name["ocr b19"], [["Rising ", "Store Rents"]])
# keep the three bulleted paragraphs (0, 2, 4) of the upper panel; their continuation lines go (one line each now)
body = by_name["ocr b25"].text_frame._txBody
for i, p in enumerate(body.findall(f"{{{A_NS}}}p")):
    if i not in (0, 2, 4): body.remove(p)
set_runs(by_name["ocr b25"], [["Respond ", "Fast: ", "Reply within a day"],
                              ["Share ", "Facts: ", "Post one clear update"],
                              ["Train ", "Staff: ", "Rehearse a crisis script"]])

set_runs(by_name["ocr b39"], [["Lock ", "in ", "Leases: ", "Sign ten-year"],
                              ["terms ", "with ", "capped yearly increases"]])

# ---- Growth engine (bottom left) -----------------------------------------------------------------
set_runs(by_name["ocr b23"], [["Growth Engine: Add delivery and catering to lift spend per visit"]])
set_runs(by_name["ocr b26"], [["Bean"]])
set_runs(by_name["ocr b32"], [["Costs"]])
set_runs(by_name["ocr b34"], [["Staff and"], ["Rent"]])
set_runs(by_name["ocr b37"], [["Income ", "Tax"], ["Net ", "Profit"]])
set_runs(by_name["ocr b27"], [["12%"]])
set_runs(by_name["ocr b35"], [["64%"]])
set_runs(by_name["ocr b31"], [["14%"]])
set_runs(by_name["ocr b36"], [["74%"]])
set_runs(by_name["ocr b40"], [["Stores"]])
set_runs(by_name["ocr b41"], [["Online"]])
set_runs(by_name["ocr b29"], [["Traffic ", "X ", "Ticket"]])
set_runs(by_name["ocr b33"], [["Traffic: ", "Open ", "near offices to draw"],
                              ["more weekday commuters"],
                              ["Ticket: ", "Add premium drinks and"],
                              ["bundles ", "to ", "lift ticket size"],
                              ["Cost: ", "Centralise roasting"],
                              ["to cut bean waste"]])
# the source's first paragraph had lost its bullet (OCR rebuild): give it the bullet of its siblings
b33 = by_name["ocr b33"].text_frame._txBody.findall(f"{{{A_NS}}}p")
b33[0].replace(b33[0].find(f"{{{A_NS}}}pPr"), copy.deepcopy(b33[2].find(f"{{{A_NS}}}pPr")))
remove_shape(by_name["ocr b38"])                  # stray 'medical staff' fragment of the source

# ---- footer --------------------------------------------------------------------------------------
set_runs(by_name["ocr b44"], [["Source: Company Data, BSTORM Analysis"]])

prs.save(OUT)
print("check_clean:", check_clean(OUT))
