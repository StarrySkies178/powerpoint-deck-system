"""clone10 H04 build B: RB 'Schedule' (two empty 12-week Gantt grids) refilled as a clinic network rollout plan.
Only Generators/slideclone.py helpers change the slide. One item more: a fourth activity row (D.) in each grid."""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc
from pptx import Presentation

A = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H04-A.pptx")
B = os.path.join(ROOT, "bench", "clone10", "ppt", "clone10-H04-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
s = prs.slides[0]
by = {sh.name: sh for sh in sc._iter_shapes(s.shapes)}
EMU = sc.EMU

# --- title (box untouched; TitleOverflow guards the band)
sc.set_title(by["Rectangle 2"], "Clinic network rollout plan")

# --- the two grids: left = phase 1 (pilot, weeks 1-12), right = phase 2 (scale-up, weeks 13-24)
LEFT = dict(head="Text Box 35", rows=["Text Box 36", "Text Box 37", "Text Box 38"],
            months=["Text Box 31", "Text Box 33", "Text Box 34"],
            weeks=[f"Text Box {i}" for i in range(19, 31)], group="Group 5", x0=0.70, x1=5.40)
RIGHT = dict(head="Text Box 70", rows=["Text Box 71", "Text Box 72", "Text Box 73"],
             months=["Text Box 66", "Text Box 68", "Text Box 69"],
             weeks=[f"Text Box {i}" for i in range(54, 66)], group="Group 41", x0=5.60, x1=10.30)

CONTENT = {
    "LEFT": dict(head="Workstream", months=["Jan", "Feb", "Mar"], week0=1,
                 rows=["A. Site audit", "B. Staff hiring", "C. Pilot clinics", "D. Patient survey"]),
    "RIGHT": dict(head="Workstream", months=["Apr", "May", "Jun"], week0=13,
                  rows=["A. Lease signing", "B. Fit-out", "C. Regional launch", "D. KPI review"]),
}

for key, P in (("LEFT", LEFT), ("RIGHT", RIGHT)):
    C = CONTENT[key]
    sc.fill_para(by[P["head"]].text_frame.paragraphs[0], C["head"])
    for nm, t in zip(P["months"], C["months"]):
        sc.fill_para(by[nm].text_frame.paragraphs[0], t)
    for k, nm in enumerate(P["weeks"]):
        sc.fill_para(by[nm].text_frame.paragraphs[0], str(C["week0"] + k))

    # one item more: activity row D. = a copy of the last row line (group child, moved by one row pitch in the
    # group's own units) and a copy of the C. label, moved by the same pitch on the slide
    g = by[P["group"]]
    lines = sorted(g.shapes, key=lambda c: c.top)
    pitch_ch = lines[-1].top - lines[-2].top                                   # child units (573)
    ch_cy = int(g._element.grpSpPr.xfrm.find(f"{{{sc.A_NS}}}chExt").get("cy"))
    pitch_emu = round(pitch_ch * g.height / ch_cy)                             # the same pitch on the slide
    sc.repeat_shape(s, lines[-1], 0, pitch_ch / EMU)
    sc.repeat_shape(s, by[P["rows"][-1]], 0, pitch_emu / EMU)

    # the grid's verticals (and the axis freeform) reach one row further down
    for sh in s.shapes:
        if sh.shape_type == 6: continue
        cx = sh.left / EMU
        if not (P["x0"] <= cx <= P["x1"]): continue
        if sh.height / EMU > 1.5:
            sc.set_span(sh, height_in=(sh.height + pitch_emu) / EMU)

# row labels (the new D. copies are found by position after the copy)
prs.save(B)
prs = Presentation(B); s = prs.slides[0]
for key, P in (("LEFT", LEFT), ("RIGHT", RIGHT)):
    x = {sh.name: sh for sh in s.shapes}[P["rows"][0]].left
    labels = sorted([sh for sh in s.shapes if sh.has_text_frame and sh.left == x
                     and sh.text_frame.text.strip()[:1] in "ABC" and sh.text_frame.text.strip().endswith(".")],
                    key=lambda sh: sh.top)
    assert len(labels) == 4, [l.text_frame.text for l in labels]
    for sh, t in zip(labels, CONTENT[key]["rows"]):
        sc.fill_para(sh.text_frame.paragraphs[0], t)

prs.save(B)
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
