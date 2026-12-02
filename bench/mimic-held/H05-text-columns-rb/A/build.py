# H05 Build A, step 2: place the slide's own stored object rb-217 at its original position and size,
# in its original colours, text as stored (the "..." placeholders are the slide's content).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
here = os.path.dirname(os.path.abspath(__file__))
deck = os.path.join(here, "candidate.pptx")
obj = O.get(STORE, "rb-217")
box = tuple(v / O.EMU for v in obj["bbox"])          # the object's own place on the 10.835 x 7.5 in slide
# slots in reading order (O.slots): box 1 head, box 2 head, Phase I, bullet 1, bullet 2, weeks I, box 3 head,
# Phase II, bullet 3, weeks II, box 4 head, Phase III, weeks III, bullet 4
TEXTS = ["...", "...", ["Phase I", "", "..."], "\u2026", "\u2026", ["\u2026", "weeks"], "...",
         ["Phase II", "", "..."], "\u2026", ["\u2026", "weeks"], "...", ["Phase III", "", "..."], ["\u2026", "weeks"], "\u2026"]
r = O.place(deck, 1, obj, box, STORE, colours="original", texts=TEXTS)
print("placed rb-217", r)
