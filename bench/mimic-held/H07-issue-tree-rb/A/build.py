# H07 Build A: place the stored object rb-352 (the slide's own diagram) at its original position,
# with its original colours, slots refilled with the slide's text.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as S
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
obj = S.get(STORE, "rb-352")
texts = ["Text"] * 7          # reading order: top box, middle box, then the five boxes left to right
box = [v / EMU for v in obj["bbox"]]
r = S.place(OUT, 1, obj, box, STORE, texts=texts, colours="original")
print("placed", obj["id"], r)
