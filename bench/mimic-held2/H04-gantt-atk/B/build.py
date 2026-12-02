# H04 build B: the deck's frame (source refilled) and atk-011 with one more table row (table_size) and new text (set_texts).
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
fr = o.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 11, "atk")
fr = o.set_texts(fr, [["Includes co-investment workstreams", "Source: team analysis"], None, None])
# set_texts re-measures the frame's bbox from its shapes (no longer the whole slide), so it goes back at its own box
FX, FY, FW, FH = fr["bbox"]
print(o.place(OUT, 1, fr, (FX / E, FY / E, FW / E, FH / E), STORE, layer="back", colours="original", fonts="original"))

ob = o.get(STORE, "atk-011"); X, Y, W, H = ob["bbox"]          # the source place, kept for the resized object
ob = o.table_size(ob, rows=8)                                    # one activity row more (7 -> 8 rows)
blank = [None] * 10
texts = (["Fund pipeline", "Commitment plan for two new fund investments"]
         + [[["Workstream", "1"]], "Stage", "Phase 1: screen", "Phase 2: commit"]       # header row 0
         + [str(w) for w in range(11, 21)]                                               # header row 1
         + ["Fund screening", "Done"] + blank
         + [["Data room review", {"lvl": 1, "runs": "Track record check"}], "Done"] + blank
         + [["Due diligence", {"lvl": 1, "runs": "Team interviews"}, {"lvl": 1, "runs": "Reference calls"},
             {"lvl": 1, "runs": "Terms review with the general partner"}], "WIP"] + blank
         + ["IC memo", "WIP"] + blank
         + ["Legal close", None] + blank   # status left empty: this cell was empty in the source and new text takes its 18 pt end mark (Tool gaps)
         + ["Investment committee meetings", ""] + blank)
ob = o.set_texts(ob, texts)
# taller table into the same box: keep the width, squeeze the height, never shrink the type
print(o.place(OUT, 1, ob, (X / E, Y / E, W / E, H / E), STORE, keep_aspect=False, scale_text=False, colours="original", fonts="original"))
