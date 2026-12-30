"""H08 build A: the deck's frame (back), the 'Harvester / Strategy Consultants' word mark (a part of slide 13's stored
object: the frame of slide 16 does not hold it, it is a title placeholder there), and the slide's own stored object,
all with their original colours and fonts at their own boxes (scale 1)."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2016-Harvester-LG-HH-expansion.pptx")
cand = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
box = lambda o: [v / EMU for v in o["bbox"]]
fr = O.frame_object(DECK, 16, "case-harvester-lg")
O.place(cand, 1, fr, (0, 0, 10, 7.5), STORE, out_path=cand, colours="original", fonts="original", layer="back")
mark = O.element(O.get(STORE, "case-harvester-lg-013"), 0)          # Harvester / Strategy Consultants
O.place(cand, 1, mark, box(mark), STORE, out_path=cand, colours="original", fonts="original")
o = O.get(STORE, "case-harvester-lg-016")
O.place(cand, 1, o, box(o), STORE, out_path=cand, colours="original", fonts="original")
