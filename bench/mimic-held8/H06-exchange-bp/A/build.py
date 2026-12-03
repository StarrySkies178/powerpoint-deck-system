# H06 build A: the deck's frame and the slide's own stored object, at their source places, original colours and fonts.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); CONV = os.environ.get("CONV", "/tmp/conv")
cand = os.path.join(HERE, "candidate.pptx"); E = 914400
from pptx import Presentation
p = Presentation(cand); SW, SH = p.slide_width / E, p.slide_height / E
fr = O.frame_object(os.path.join(CONV, "BearingPoint-diagrams.pptx"), 170, "bp")
O.place(cand, 1, fr, (0, 0, SW, SH), STORE, out_path=cand, colours="original", fonts="original", layer="back")
o = O.get(STORE, "bp-170")
O.place(cand, 1, o, [v / E for v in o["bbox"]], STORE, out_path=cand, colours="original", fonts="original")
print("slide", SW, SH)
