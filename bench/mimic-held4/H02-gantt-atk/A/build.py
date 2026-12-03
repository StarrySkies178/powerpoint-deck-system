"""H02-gantt-atk, build A: the deck's own frame (logo rule, notes/source, footer, page) and the slide's stored
object atk-012 (table, Gantt bars, milestone triangles, sub-heading, section tag), both at scale 1 in their
original colours and fonts. Run after build.js with A/ as working directory."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CAND = os.path.join(HERE, "candidate.pptx"); EMU = 914400
frame = O.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 12, "atk")
O.place(CAND, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")
obj = O.get(STORE, "atk-012")
# the "Steering committee" cell is a level-2 paragraph with no indent of its own: in this deck level 2 inherits an
# indent and the label wrapped; set_texts puts it on level 1 (same text, same run format)
obj = O.set_texts(obj, [], fixed={"Steering committee": [{"lvl": 0, "runs": "Steering committee"}]})
# the level-1 paragraph set_texts takes is the header's (white): give the cell the text look of "First Item"
obj = O.set_cell_style(obj, [(7, 0)], like=(1, 0))
r = O.place(CAND, 1, obj, [v / EMU for v in obj["bbox"]], STORE, colours="original", fonts="original")
print("placed atk-012 at", [round(v, 3) for v in r["box"]], r["warnings"])
