# Build A (run after build.js, with A/ as working directory): the deck's frame, then slide 7's stored object
# case22-beaninnovator-007 element by element at its own place (original colours and fonts), with the mekko
# picture (element 18) swapped for its vectorised object case22-beaninnovator-007v3.
# v2.140: the 15 straight connectors (56-70) are now placed too (they were left out: place() divided by zero).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); E = o.EMU
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
REF = os.path.join(ROOT, "Templates/Case-2022-BeAnInnovator-GenkiForest-rebuilt.pptx")
d = o.load_deck(S, "case22-beaninnovator")
SLIDE = d["case22-beaninnovator-007"]
MEKKO_PIC, CONNECTORS = 18, ()   # v2.140 (G1): place() now takes straight lines; was range(56, 71)

o.place(OUT, 1, o.frame_object(REF, 7, "case22-beaninnovator"), (0, 0, 13.333, 7.5), S, layer="back")
for i in range(len(o.elements(SLIDE))):
    if i in CONNECTORS: continue
    if i == MEKKO_PIC:
        obj = d["case22-beaninnovator-007v3"]; box = tuple(v / E for v in o.element(SLIDE, i)["bbox"])
    else:
        obj = o.element(SLIDE, i); box = tuple(v / E for v in obj["bbox"])
    r = o.place(OUT, 1, obj, box, S, colours="original", fonts="original", layer="top")
    if r["warnings"]: print(i, r["warnings"])
print("placed", OUT)
