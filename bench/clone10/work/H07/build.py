"""clone10 H07 build B: case22-wxyz page 10 (value chain: journey, objectives, solutions) with new content.

New topic: a fresh-dairy maker ("MX") building a connected cold-chain freshness platform.
Changed in place on a copy of clone10-H07-A.pptx with slideclone helpers only.
One item fewer: the third step line of the left Solutions column ("Phase 3 ...") is removed with
remove_item(close_gap="up"), the lines under it moving up into its place.
"""
import os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import slideclone as sc  # noqa: E402
from pptx import Presentation  # noqa: E402

A = os.path.join(ROOT, "bench/clone10/ppt/clone10-H07-A.pptx")
B = os.path.join(ROOT, "bench/clone10/ppt/clone10-H07-B.pptx")
shutil.copyfile(A, B)
prs = Presentation(B)
slide = prs.slides[0]
S = {s.name: s for s in sc._iter_shapes(slide.shapes)}


def paras(name, texts):
    sc.set_paragraphs(S[name], texts)


# ---- title (three OCR line boxes; the red lead-in run keeps its colour, so it is changed run by run) ----
t0 = S["ocr b0"]
for old, new in (("Digital: ", "Cold chain: "),
                 ("Build an integrated data center to ", "Build a freshness platform to "),
                 ("guide ", "track "),
                 ("product launch, improve", "each batch, cut spoilage,")):
    sc.replace_text(slide, old, new)
sc.set_title(S["ocr b1"], "improve safety and gain shopper insights, helping")   # band check, one line
paras("ocr b6", ["MX grow over time"])

# ---- journey row (stage labels; Transport, Storage and the traced D...n of Distribution are drawn glyphs: kept) ----
paras("ocr b10", ["Farm"])
paras("ocr b11", ["Processing"])
paras("ocr b9", ["Retail"])
paras("ocr b15", ["Connect every stage to one freshness platform that tracks each batch from farm to shelf"])

# ---- objectives ----
paras("ocr b17", ["Quality Management"])
sc.fill_para(S["ocr b16"].text_frame.paragraphs[0], [("Shopper ", False), ("Management", True)])
paras("ocr b19", ["Trace each batch from the farm", "Shorten lab checks and", "catch faults before shipping"])
paras("ocr b18", ["Logistics Management", "Cut spoilage in transit", "through live temperature"])
paras("ocr b22", ["alerts"])
paras("ocr b20", ["Learn shopper habits from", "loyalty app and checkout data"])

# ---- solutions: process boxes over the picture (baked "&" and "Iteration" stay) ----
paras("ocr b28", ["Farm"])
paras("ocr b32", ["Sample"])
paras("ocr b29", ["Testing"])
paras("ocr b33", ["Review"])
paras("ocr b30", ["Pack"])
paras("ocr b31", ["Ship"])
paras("ocr b24", ["Release"])
paras("ocr b25", ["FRESHNESS"])
paras("ocr b27", ["ENGINE"])

# ---- solutions: headings and text ----
paras("ocr b34", ["Digitize batch quality checks"])
paras("ocr b35", ["Fit sensors in trucks and stores"])
paras("ocr b36", ["Link loyalty app and checkout data", "to freshness platform"])
paras("ocr b38", ["Step 1 Farm milk sampling"])
paras("ocr b41", ["Step 2 Plant lab testing"])
paras("ocr b43", ["QR code on every pack", "for trace-back"])
paras("ocr b45", ["2-hour recall"])
paras("ocr b39", ["Fit trucks with temperature", "loggers reporting every 5 min", "Link store fridges to the", "platform"])
paras("ocr b44", ["Replace paper delivery logs"])
paras("ocr b40", ["Merge app, till and survey data,", "build a full shopper profile and",
                  "spot demand store by store", "Feed demand into farm planning"])

# ---- one item fewer: the third step line of the left column ----
sc.remove_item(slide, [S["ocr b42"]], close_gap="up",
               siblings=[S["ocr b38"], S["ocr b41"], S["ocr b43"], S["ocr b45"]])

prs.save(B)


# ---- own fit check (wrap="none" boxes): every line must stay inside its box ----
def fit_report(path):
    out = []
    for s in sc._iter_shapes(Presentation(path).slides[0].shapes):
        if not s.has_text_frame or not s.text_frame.text.strip(): continue
        for p in s.text_frame.paragraphs:
            rs = [r for r in p.runs if r.text]
            if not rs: continue
            marl = int(p._p.pPr.get("marL", 0)) / sc.EMU if p._p.pPr is not None else 0
            w = marl + sum(sc.text_width_in(r.text, r.font.size.pt, bool(r.font.bold), "Arial") for r in rs)
            if w > s.width / sc.EMU + 0.02:
                out.append(f"{s.name}: {p.text!r} {w:.2f} > {s.width / sc.EMU:.2f} in")
    return out


if os.environ.get("FIT"):
    print("fit A:", fit_report(A))
    print("fit B:", fit_report(B))
print("check_clean:", sc.check_clean(B))
print("check_b:", sc.check_b(A, B))
