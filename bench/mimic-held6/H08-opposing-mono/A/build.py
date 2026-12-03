# Build A: the deck's own frame (mono slide 62) behind, the stored opposing-arrows object mono-062 on top,
# both in their source colours and fonts, scaled together by one factor so they keep their relative places.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
from pptx import Presentation

STORE = os.path.join(ROOT, "Objects/store")
SRC = "/tmp/conv/Concept-graphics-mono.pptx"
CAND = os.path.join(HERE, "candidate.pptx")
EMU = 914400

p = Presentation(CAND); SW, SH = p.slide_width / EMU, p.slide_height / EMU
frame = O.frame_object(SRC, 62, "mono")
FW, FH = frame["bbox"][2] / EMU, frame["bbox"][3] / EMU
r = O.place(CAND, 1, frame, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back")
fx, fy, fw, fh = r["box"]; k = fw / FW                     # where the source page landed, and its scale
print("frame", r)

obj = O.get(STORE, "mono-062")
x, y, w, h = [v / EMU for v in obj["bbox"]]
box = (fx + x * k, fy + y * k, w * k, h * k)
r = O.place(CAND, 1, obj, box, STORE, texts=["<label>", "<label>"], colours="original", fonts="original", layer="top")
print("mono-062", r)
