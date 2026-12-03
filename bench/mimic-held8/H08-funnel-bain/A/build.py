# H08 build A: place the deck frame and the stored object bain-077 at its own place, original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Bain-concept-diagrams.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = O.EMU
fr = O.frame_object(DECK, 77, "bain")
from pptx import Presentation
p = Presentation(OUT); SW, SH = p.slide_width / E, p.slide_height / E
O.place(OUT, 1, fr, (0, 0, SW, SH), STORE, keep_aspect=False, layer="back", colours="original", fonts="original")
ob = O.get(STORE, "bain-077")
ob = O.set_texts(ob, [["Type text here", "Or here", "Or here"]] * 4)
SRCW, SRCH = [v / E for v in ob["src_slide"]]
X, Y, W, H = [v / E for v in ob["bbox"]]
kx, ky = SW / SRCW, SH / SRCH
O.place(OUT, 1, ob, (X * kx, Y * ky, W * kx, H * ky), STORE, keep_aspect=False, colours="original", fonts="original")
print("slide", SW, SH, "src", SRCW, SRCH)
