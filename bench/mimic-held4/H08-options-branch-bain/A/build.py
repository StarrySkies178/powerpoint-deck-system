# H08 build A: the deck's frame (back) and the slide's stored object bain-032 at its own box, original colours/fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); TPL = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
CAND = os.path.join(os.getcwd(), "candidate.pptx"); EMU = 914400
fr = O.frame_object(TPL, 32, "bain")
O.place(CAND, 1, fr, [0, 0] + [v / EMU for v in fr["src_slide"]], STORE, out_path=CAND, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bain-032")
# slots in reading order: 0 top bullets (3 levels), 1 top arrow label, 2 stem label (bold), 3 bottom bullets, 4 bottom arrow label
B3 = ["Type text here", "Or here", "Or here"]
texts = [B3, "Text", "Text", B3, "Text"]
O.place(CAND, 1, o, [v / EMU for v in o["bbox"]], STORE, out_path=CAND, texts=texts, colours="original", fonts="original")
print("placed")
