"""H01 build B (clone route): clone slide 4 of Case-2024-CVCJ-JORU-rebuilt afresh, then change the content in place.

Native content on this slide: the OCR text boxes (laid over an inpainted full-slide picture), chart 1 (clustered
column + line) and chart 2 (100% stacked column). Everything else is baked into the picture and stays as it is.
One item fewer: chart 1 drops from 10 to 9 years (one bar and one line point fewer).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
from slideclone import clone_slide, check_clean, set_chart
from pptx import Presentation

SRC = os.path.join(ROOT, "Templates", "Case-2024-CVCJ-JORU-rebuilt.pptx")
OUT = os.path.join(HERE, "candidate.pptx")

clone_slide(SRC, 4, OUT)
prs = Presentation(OUT)
slide = prs.slides[0]
by_name = {sh.name: sh for sh in slide.shapes}


def set_runs(name, paras):
    """Text by run: paras is a list (one per paragraph) of lists (one string per run); every run keeps its format."""
    tf = by_name[name].text_frame
    ps = tf.paragraphs
    assert len(ps) == len(paras), (name, len(ps), len(paras))
    for p, texts in zip(ps, paras):
        assert len(p.runs) == len(texts), (name, [r.text for r in p.runs], texts)
        for r, t in zip(p.runs, texts):
            r.text = t


# ---- text, run by run (same run count, so every colour/bold/italic stays where it was) ----
set_runs("ocr b0", [["Market Scan: Senior care demand keeps climbing fast; home-based"],
                    ["nursing and budget plans may be the open gap of the market"]])
set_runs("ocr b1", [["Total demand"]])
set_runs("ocr b2", [["Split 2: ", "Price Band"]])
set_runs("ocr b3", [["Budget"]])
set_runs("ocr b4", [["Standard"]])
set_runs("ocr b5", [["Premium"]])
set_runs("ocr b6", [["(trillion,", " ", "RMB)"]])
set_runs("ocr b7", [["Above ", "9500 ", "yuan"]])
set_runs("ocr b8", [["Under ", "3500 ", "yuan"]])
set_runs("ocr b9", [["3500"]])
set_runs("ocr b10", [["9500 ", "yuan"]])
set_runs("ocr b11", [["demand"]])
set_runs("ocr b12", [["Good rooms and"]])
set_runs("ocr b13", [["Facilities"]])
set_runs("ocr b14", [["Fast ", "growth", ""]])
set_runs("ocr b15", [["often resorts."]])
set_runs("ocr b16", [["Bed use"]])
set_runs("ocr b17", [["High, mostly over ", "85%"]])
set_runs("ocr b18", [["Low, near ", "35%"]])
set_runs("ocr b19", [["Wide upside"]])
set_runs("ocr b20", [["Split 1: ", "Care modes"]])
set_runs("ocr b21", [["Strong brand pull:"]])
set_runs("ocr b22", [["Traits"]])
set_runs("ocr b23", [["long ", "waiting lists"]])
set_runs("ocr b24", [["Community ", "hubs"]])
set_runs("ocr b25", [["Residential care"]])
set_runs("ocr b26", [["Leading"]])
set_runs("ocr b27", [["NOVA"]])
set_runs("ocr b28", [["5200"]])
set_runs("ocr b29", [["Target firm"]])
set_runs("ocr b30", [["Wide ", "reach"]])
set_runs("ocr b31", [["and others"]])
set_runs("ocr b32", [["Team: CVCJ-C"]])
set_runs("ocr b33", [["3"]])
set_runs("ocr b34", [["Chart 1: total demand"]])
set_runs("ocr b35", [["estimate"]])
set_runs("ocr b37", [["21trillion"]])
set_runs("ocr b38", [["CAGR > 20%"]])
set_runs("ocr b39", [["Chart 2: Mode"]])
set_runs("ocr b40", [["mix"]])
set_runs("ocr b41", [["NBS, CICC"]])

# ---- chart 1: 9 years instead of 10; series names kept (the legend is baked into the picture), values kept
# inside the fixed 0-25 axis so the baked 0-25 / 0%-25% labels still read right ----
charts = {sh.name: sh.chart for sh in slide.shapes if sh.has_chart}
c1 = charts["chart: market size and forecast"]
names1 = [s.name for p in c1.plots for s in p.series]
set_chart(c1, ["2017", "2018", "2019", "2020", "2021", "2022", "2023E", "2024E", "2025E"], {
    names1[0]: [5.1, 5.9, 6.4, 7.6, 8.8, 10.1, 11.9, 13.6, 15.8],
    names1[1]: [None, 15.7, 8.5, 18.8, 15.8, 14.8, 17.8, 14.3, 16.2],
})

# ---- chart 2: same two columns (the Now / Aim labels are baked), new mix; every segment >= 16% so its
# 12 pt data label fits inside it ----
c2 = charts["chart: pattern comparison"]
names2 = [s.name for p in c2.plots for s in p.series]
set_chart(c2, [c for c in c2.plots[0].categories], {
    names2[0]: [66, 46],
    names2[1]: [16, 34],
    names2[2]: [18, 20],
})

prs.save(OUT)
print("check_clean:", check_clean(OUT))
