"""clone10 H06 build B: BearingPoint-diagrams p.128 (3D layer matrix), new content changed in place on the A clone.
New topic: a retail platform stack. One item more: a fifth layer on top (one cube per depth slice, repeated up by
the stack's row pitch); the column lines and top-face diagonals follow it via set_span."""
import os, shutil, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from pptx import Presentation
import slideclone as sc

PPT = os.path.join(ROOT, "bench", "clone10", "ppt")
A = os.path.join(PPT, "clone10-H06-A.pptx")
B = os.path.join(PPT, "clone10-H06-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
slide = prs.slides[0]
by = {s.name: s for s in slide.shapes}
EMU = sc.EMU
PITCH = 360363 / EMU          # the front stack's row pitch (EMU 360363), used for every depth slice

# title (same box; set_title refuses a title that would need more lines)
sc.set_title(by["Rectangle 41"], "Platform Layers")

# one item more: a new top layer, one cube per depth slice (back 9, middle 13, front 18), each a copy of the
# current top cube placed just above it in z-order (upper cubes are drawn later, as in A)
new = {}
for name in ("AutoShape 9", "AutoShape 13", "AutoShape 18"):
    el = sc.repeat_shape(slide, by[name], 0, -PITCH)
    nid = int(el.find(".//{%s}cNvPr" % sc.P_NS).get("id"))
    new[name] = next(s for s in slide.shapes if s.shape_id == nid)

# layer labels, top to bottom (the labelled cubes are the back and middle slices, as in A; bottom row stays the
# highlighted one)
labels = ["客户体验", "渠道运营", "商品供应", "数据中台", "云端设施"]
for col in (("AutoShape 9", "AutoShape 8", "AutoShape 7", "AutoShape 6"),
            ("AutoShape 13", "AutoShape 12", "AutoShape 11", "AutoShape 10")):
    shapes = [new[col[0]]] + [by[n] for n in col]
    for sh, t in zip(shapes, labels):
        sc.fill_para(sh.text_frame.paragraphs[0], t)

# the column lines on the front face and the diagonals on the top faces follow the taller stack
for n in ("Line 29", "Line 30"):
    s = by[n]; sc.set_span(s, top_in=s.top / EMU - PITCH, height_in=s.height / EMU + PITCH)
for n in ("Line 31", "Line 32"):
    s = by[n]; sc.set_span(s, top_in=s.top / EMU - PITCH)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
