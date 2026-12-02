"""H07 build B: run after build.js, with B/ as working directory.
Same design as A from the same stored object bcg-051, refilled with other content through objstore.set_texts:
8 project rows instead of 7 (one more), two practice groups, new headers and a new top-right label.
Rows line up across the three columns the way the source slide lines them up: with empty spacer paragraphs
(an empty string is one paragraph), one extra spacer after a row whose text runs to two lines in another column."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as O
STORE = os.path.join(HELD, "Objects/store")
CAND = "candidate.pptx"
EMU = 914400
# rows: (practice, client, focus, lines the row takes = its tallest cell)
col1 = ["Practice area", "",
        "Cost and operations", "", "", "", "", "", "", "", "",
        "Digital strategy development"]
col2 = ["Client", "",
        "Japanese carmaker", "",
        "Nordic steel producer", "",
        "Various", "", "",
        "Korean shipbuilder", "",
        "Major French bank", "", "",
        "Global insurer", "",
        "Dutch retailer", "",
        "U.K. telecom operator"]
col3 = ["Focus of the project", "",
        "Lean assembly redesign", "",
        "Procurement savings", "",
        "Warehouse consolidation in Poland", "",
        "Cost reduction", "",
        "Mobile banking roadmap", "", "",
        "Claims automation", "",
        "E-commerce platform", "",
        "Customer data strategy"]
fr = O.frame_object("/tmp/conv/BCG-writing-clear-slides.pptx", 51, "bcg")
O.place(CAND, 1, fr, (0, 0, 10.83, 7.5), STORE, out_path=CAND, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bcg-051")
o = O.set_texts(o, ["Annex", col1, col2, col3])
O.place(CAND, 1, o, [v / EMU for v in o["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
print("placed", fr["id"], o["id"])
