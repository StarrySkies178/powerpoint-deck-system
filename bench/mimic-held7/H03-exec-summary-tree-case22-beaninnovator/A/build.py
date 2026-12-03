"""Build A: the deck's frame (source line, page number) and the slide's own stored object, original colours and fonts."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CAND = os.path.join(HERE, "candidate.pptx")
REF = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
E = O.EMU
fr = O.frame_object(REF, 3, "case22-beaninnovator")
O.place(CAND, 1, fr, (0, 0, fr["bbox"][2] / E, fr["bbox"][3] / E), STORE, out_path=CAND, layer="back")
o = O.get(STORE, "case22-beaninnovator-003")
O.place(CAND, 1, o, [v / E for v in o["bbox"]], STORE, out_path=CAND, colours="original", fonts="original")
