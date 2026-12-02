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
assert O.slots(obj) == []
O.place("candidate.pptx", 1, obj, (x, y, w, h), ST, colours="original")
print("placed del-220 at", (round(x, 3), round(y, 3), round(w, 3), round(h, 3)))
