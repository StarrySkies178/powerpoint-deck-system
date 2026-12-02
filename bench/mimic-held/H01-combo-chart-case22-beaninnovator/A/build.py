# H01 build A: place the slide's own stored object, at its own size and place, in its original colours.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

obj = o.get(STORE, "case22-beaninnovator-017")
box = [v / EMU for v in obj["bbox"]]          # its own position on the 13.333 x 7.5 in slide
r = o.place(OUT, 1, obj, box, STORE, colours="original")
print("placed", obj["id"], r)
