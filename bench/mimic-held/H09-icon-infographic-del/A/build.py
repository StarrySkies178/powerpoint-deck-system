# Build A: place the slide's own stored object del-220 (puzzle, icons, elbow connectors) at its source position,
# in its original colours. Run with A/ as working directory, after build.js.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
ST = os.path.join(ROOT, "Objects/store")
EMU = 914400
obj = O.get(ST, "del-220")
x, y, w, h = [v / EMU for v in obj["bbox"]]            # source position on the 10 x 7.5 in slide
# The four "LOREM IPSUM" text blocks are not in the stored object (dropped at extraction): slots() == [],
# set_texts() changes nothing. Not redrawn by hand (held-out no-work-around rule); see report.md, Tool gaps.
# (v2.110: the old check that the object had no slots is gone; it has four now)
# v2.110/2.111 (fixes A3, A3b): the four text blocks are slots now; refilled with the slide's own text
B_ = "This is dummy text it is not here to be read this is dummy text it is not here to be read."
obj = O.set_texts(obj, [[["LOREM IPSUM ", "\v", B_]]] * 4)
O.place("candidate.pptx", 1, obj, (x, y, w, h), ST, colours="original")
print("placed del-220 at", (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
