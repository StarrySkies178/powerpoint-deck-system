# Build A: place the deck's frame (back) and the stored slide object case22-beaninnovator-014 at its own size,
# with the source deck's colours and fonts. Run with A/ as working directory, after build.js.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object(DECK, 14, "case22-beaninnovator")
o.place(out, 1, fr, (0, 0, 13.333, 7.5), S, layer="back")
ob = o.get(S, "case22-beaninnovator-014")
box = tuple(v / EMU for v in ob["bbox"])
o.place(out, 1, ob, box, S, colours="original", fonts="original")
print("placed", ob["id"], box)
