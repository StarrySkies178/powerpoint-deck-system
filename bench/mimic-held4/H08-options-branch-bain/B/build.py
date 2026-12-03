# H08 build B: same design, new content and one branch more: the deck's own three-branch version of the same
# drawing (bain-034 "Short split arrow - three") placed at its own box with original colours/fonts, refilled.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); TPL = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
CAND = os.path.join(os.getcwd(), "candidate.pptx"); EMU = 914400
fr = O.frame_object(TPL, 32, "bain")
O.place(CAND, 1, fr, [0, 0] + [v / EMU for v in fr["src_slide"]], STORE, out_path=CAND, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bain-034")
# slots in reading order (slot_boxes): 0 top bullets, 1 top arrow label, 2 middle bullets, 3 stem label (bold),
# 4 middle arrow label, 5 bottom bullets, 6 bottom arrow label
texts = [["Greenfield plant in Vietnam", "$120M capex over 3 years", "Break-even in year 5"], "Build",
         ["Acquire a local distributor", "$85M at 9x EBITDA", "Revenue from day one"], "Enter Asia", "Buy",
         ["Joint venture in Thailand", "51% stake for $40M", "Control shared with partner"], "Ally"]
O.place(CAND, 1, o, [v / EMU for v in o["bbox"]], STORE, out_path=CAND, texts=texts, colours="original", fonts="original")
print("placed")
