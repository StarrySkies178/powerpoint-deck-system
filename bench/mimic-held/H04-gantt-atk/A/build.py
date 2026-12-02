"""H04-gantt-atk, Build A (run in A/ after build.js): place the slide's own stored object and the deck's banner."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
CAND = os.path.join(HERE, "candidate.pptx")
EMU = 914400
inch = lambda bb: [v / EMU for v in bb]

# 1. the Gantt: atk-015 as is, at its own box, original colours; its 15 slots refilled with the slide's text
g = O.get(STORE, "atk-015")
print("slots", len(O.slots(g)))
texts = ["Text"] * 15 + [["Check language settings before creation!", "Calendar depends on language setting!"]]   # + banner slot (v2.110); reading order: Activity 1 row ... ; every slot on the original reads "Text"
r = O.place(CAND, 1, g, inch(g["bbox"]), STORE, texts=texts, colours="original")
print("gantt", r)

# 2. the red banner is a slot of atk-015 now (fix A3, v2.110), filled above
