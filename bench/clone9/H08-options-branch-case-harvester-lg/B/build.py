"""Build B for H08 (Harvester-LG slide 16), clone route: fresh clone, content changed in place.

Run from the repository root:  python3 bench/clone9/H08-options-branch-case-harvester-lg/B/build.py
"""
import copy, os, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, set_paragraphs, set_cell  # noqa: E402
from pptx import Presentation  # noqa: E402
from pptx.util import Emu  # noqa: E402

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
SRC = os.path.join(ROOT, "Templates", "Case-2016-Harvester-LG-HH-expansion.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")

clone_slide(SRC, 16, OUT)
prs = Presentation(OUT)
slide = prs.slides[0]
shp = {sh.name: sh for sh in slide.shapes}


def fill_para(p, segs):
    """Text by run: the paragraph's runs are replaced by `segs` [(text, bold)], each new run a copy of an existing
    run of the same weight (one without per-run letter spacing when there is one), so fonts, sizes and colours stay
    the paragraph's own. Segments may also give a template run index instead of a weight: (text, ('idx', i))."""
    runs = p.runs
    def tmpl(key):
        if isinstance(key, tuple): return runs[key[1]]._r
        same = [r for r in runs if bool(r.font.bold) == key]
        plain = [r for r in same if r._r.rPr is None or r._r.rPr.get("spc") is None]
        return (plain or same or runs)[0]._r
    new = [(t, copy.deepcopy(tmpl(k))) for t, k in segs]
    for r in runs: p._p.remove(r._r)
    end = p._p.find(f"{{{A_NS}}}endParaRPr")
    for t, r in new:
        r.find(f"{{{A_NS}}}t").text = t
        if end is not None: end.addprevious(r)
        else: p._p.append(r)


def drop_paras_after(tf, n):
    for p in tf.paragraphs[n:]: p._p.getparent().remove(p._p)


# breadcrumb: two grey steps, the current step in black
bc = shp["object 53"].text_frame.paragraphs[0]
fill_para(bc, [("Market Scan → Portfolio Review → ", ("idx", 0)), ("Growth Plan", ("idx", 9))])

# title: the section letter 'A' (36 pt, sits in the square) stays, the rest at the 26 pt of run 2
ti = shp["object 8"].text_frame.paragraphs[0]
fill_para(ti, [("A", ("idx", 0)), (" ", ("idx", 1)),
               ("Premium hair care and mid-tier body care lines should lead LG's growth push over the next three years",
                ("idx", 2))])

# section heads
fill_para(shp["object 29"].text_frame.paragraphs[0], [("LG H&H categories", False)])
fill_para(shp["object 51"].text_frame.paragraphs[0], [("Growth strategy", False)])

# the six boxes (native tables: header cell, bullets in the merged body cell); box f gets one bullet more
boxes = {
    "object 21": ("Premium hair care", ["Sales up 21% a year", "Brand: ReEn Elastine"]),
    "object 22": ("Mid-tier body care", ["Steady 9% value growth", "Brand: On: The Body"]),
    "object 52": ("Mass oral care", ["Mature, price-led", "Brand: Perioe Bamboo Salt"]),
    "object 24": ("Mid-tier hair dye", ["Rising 14% a year", "Younger buyers", "Brand: Elastine Color"]),
    "object 23": ("Premium body care", ["Trails Japanese and", "French imports", "Brand: N/A"]),
    "object 55": ("Mass body wash", ["Flat 2% growth", "Heavy discounting", "Brand: Happy Bath"]),
}
for name, (head, bullets) in boxes.items():
    t = shp[name].table
    fill_para(t.cell(0, 1).text_frame.paragraphs[0], [(head, ("idx", 0))])
    set_cell(t, 1, 0, bullets)
# box f's third bullet sat on the dashed bottom border: its body row is made as tall as box d's three-bullet row
# allows (0.84 in on d; 0.92 here because f's first bullet has 5 pt more space before it); it still ends above
# the note line at 6.43 in
shp["object 55"].table.rows[1].height = Emu(int(0.92 * 914400))

# note line under the boxes
fill_para(shp["object 25"].text_frame.paragraphs[0],
          [("LG has no ", False), ("men's grooming", True), (" line yet", False)])

# right panel: current strategy
cs = shp["object 19"].text_frame
fill_para(cs.paragraphs[0], [("Current strategy:", True)])
fill_para(cs.paragraphs[1], [("Spread spend evenly across all six categories", False)])
fill_para(cs.paragraphs[2], [("(Notice: Over 40% of profit comes from oral care brand ", False), ("Perioe", True),
                             (")", False)])

# right panel: recommended strategy, one paragraph (the source's second, unindented paragraph is dropped)
rs = shp["object 20"].text_frame
fill_para(rs.paragraphs[0], [("Recommended strategy: ", True), ("Put new launches behind ", False),
                             ("premium hair care", True), (" and ", False), ("mid-tier body care", True),
                             (" for three years to ", False), ("lift margins", True),
                             (", then revisit mass body wash", False)])
drop_paras_after(rs, 1)

# the title's second line ran past the bottom of the red bar and the section letter 'A' sat below its square
# (both already so in the source render): the title box is moved up 0.10 in, nothing else about it changes
ttl = shp["object 8"]; ttl.top = ttl.top - Emu(int(0.10 * 914400))

# source line
fill_para(shp["object 18"].text_frame.paragraphs[0], [("Source: Company reports, Harvester estimates", False)])

prs.save(OUT)
probs = check_clean(OUT)
print("check_clean:", probs)
