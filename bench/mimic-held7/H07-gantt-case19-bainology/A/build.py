# H07 build A (run after build.js, with A/ as working directory): deck frame + stored Gantt object, as is.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2019-Bainology.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
from pptx import Presentation
prs = Presentation(OUT); SW, SH = prs.slide_width / O.EMU, prs.slide_height / O.EMU

fr = O.frame_object(DECK, 27, "case19-bainology")
r = O.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, layer="back", colours="original", fonts="original")
print("frame", r)
g = O.get(STORE, "case19-bainology-027")
X, Y, W, H = [v / O.EMU for v in g["bbox"]]
r = O.place(OUT, 1, g, (X, Y, W, H), STORE, colours="original", fonts="original")
print("gantt", r)
