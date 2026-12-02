# H06 Build A, step 2: place the slide's own stored map (map-008) at its source position, in its original colours.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
obj = O.get(STORE, "map-008")
X, Y, W, H = obj["bbox"]
box = (X / EMU, Y / EMU, W / EMU, H / EMU)          # same place and size as on the source slide (10 x 7.5 in)
r = O.place(os.path.join(HERE, "candidate.pptx"), 1, obj, box, STORE, colours="original")
print("placed map-008", r)
