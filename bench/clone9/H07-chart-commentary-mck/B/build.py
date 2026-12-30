"""H07 build B (clone route, tuning run 2026-12-29): McKinsey-frequently-used slide 282, chart commentary.

Fresh clone of the slide from the converted deck, then content changed in place:
  - title, unit of measure, footnote and source text by run (replace_text / runs);
  - panel headers and the bar labels under each chart by run;
  - one item fewer: the fourth panel (a native group: OLE chart, label group, header, rule) is removed with
    remove_shape, its OLE relationship dropped so no orphan part is left, and the three panels left are
    moved (not resized) so the block is centred on the width the four panels used.
The bar charts themselves are OLE objects: their bars and value labels cannot be changed (see report, Tool gaps).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, replace_text, remove_shape
from pptx import Presentation
from pptx.util import Emu

SRC = "/tmp/conv/McKinsey-frequently-used.pptx"   # the deck is .ppt: clone from the converted .pptx, as A did
OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

clone_slide(SRC, 282, OUT)
prs = Presentation(OUT)
s = prs.slides[0]

# --- title, unit, footnote, source (text by run) ---
replace_text(s, "EXHIBIT TITLE", "ONLINE GROCERY BASKETS GREW FASTEST IN SMALLER CITIES")
replace_text(s, "Unit of measure", "Average weekly orders per store, thousands")
foot = next(sh for sh in s.shapes if sh.name == "McK Footnote")
p1, p2 = foot.text_frame.paragraphs
next(r for r in p1.runs if r.text == "Footnote").text = "Stores open for the full period, 2022 to 2025"
src_runs = [r for r in p2.runs if r.text.strip()]
assert [r.text for r in src_runs] == ["Source:", "Source"], [r.text for r in src_runs]
src_runs[1].text = "Retailer order data; team analysis"

# --- panels: the four top-level groups that hold an OLE chart ---
panels = [sh for sh in s.shapes if sh.shape_type == 6]
panels.sort(key=lambda g: g.left)
assert len(panels) == 4

# one item fewer: drop the fourth panel and its OLE part
last = panels.pop()
rids = [e.get("{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id")
        for e in last._element.iter("{http://schemas.openxmlformats.org/presentationml/2006/main}oleObj")]
remove_shape(last)
for rid in rids: s.part.drop_rel(rid)

heads = ["Tier-1 cities", "Tier-2 cities", "Tier-3 cities"]
years = ["2022", "2023", "2024", "2025"]
for g, head in zip(panels, heads):
    kids = list(g.shapes)
    hdr = next(k for k in kids if k.has_text_frame and k.text_frame.text == "Text")
    hdr.text_frame.paragraphs[0].runs[0].text = head
    lab_grp = next(k for k in kids if k.shape_type == 6)
    for lab, y in zip(sorted(lab_grp.shapes, key=lambda k: k.left), years):
        runs = lab.text_frame.paragraphs[0].runs
        runs[0].text = y
        for r in runs[1:]: r.text = ""

# --- centre the three panels on the width the four used (moved, same pitch, same size) ---
left0 = panels[0].left
right0 = last.left + last.width            # the removed panel's right edge
pitch = panels[1].left - panels[0].left
span = pitch * 2 + panels[2].width
shift = (left0 + (right0 - left0 - span) // 2) - left0


def move(el_shape, dx):
    """Move a group by dx EMU: its own offset and its child offsets (chOff) together, so nothing inside shifts."""
    from pptx.oxml.ns import qn
    xf = el_shape._element.grpSpPr.find(qn("a:xfrm"))
    off, choff = xf.find(qn("a:off")), xf.find(qn("a:chOff"))
    off.set("x", str(int(off.get("x")) + dx))
    choff.set("x", str(int(choff.get("x")) + dx))
    # child coordinates are in the chOff frame; shift them too so the group stays 1:1
    for c in el_shape._element.iter():
        if c is xf: continue
        if c.tag in (qn("a:off"), qn("a:chOff")) and c.getparent() is not xf:
            c.set("x", str(int(c.get("x")) + dx))


for g in panels: move(g, shift)

prs.save(OUT)
probs = check_clean(OUT)
print("check_clean:", probs)
print("shift_in:", round(shift / EMU, 3))
