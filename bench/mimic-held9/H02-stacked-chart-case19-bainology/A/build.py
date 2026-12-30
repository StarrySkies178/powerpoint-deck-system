# Build A, step 2 (run in A/ after build.js): the deck's own frame and the slide's own stored object, original look.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2019-Bainology.pptx")
CAND = os.path.abspath("candidate.pptx")
EMU = 914400
fr = O.frame_object(DECK, 5, "case19-bainology")
O.place(CAND, 1, fr, [0, 0, fr["bbox"][2] / EMU, fr["bbox"][3] / EMU], STORE, out_path=CAND, layer="back")
obj = O.get(STORE, "case19-bainology-005")
O.place(CAND, 1, obj, [v / EMU for v in obj["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
