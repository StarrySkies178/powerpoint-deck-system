"""H07 build A: run after build.js, with A/ as working directory.
Places the BCG deck's own frame for slide 51 (objstore.frame_object, behind everything) and the slide's stored
object bcg-051 as is, at its own position, with its original colours and fonts."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as O
STORE = os.path.join(HELD, "Objects/store")
CAND = "candidate.pptx"
EMU = 914400
fr = O.frame_object("/tmp/conv/BCG-writing-clear-slides.pptx", 51, "bcg")
O.place(CAND, 1, fr, (0, 0, 10.83, 7.5), STORE, out_path=CAND, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bcg-051")
O.place(CAND, 1, o, [v / EMU for v in o["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
print("placed", fr["id"], o["id"])
