"""H09 build A (run after build.js, A/ as working directory): place the deck's frame and slide 18's stored objects."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.normpath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2016-Harvester-LG-HH-expansion.pptx")
OUT = os.path.join(HERE, "candidate.pptx"); EMU = 914400
inch = lambda b: tuple(v / EMU for v in b)

# 1. the deck's own frame (LG logo, title band with the C1 box, footer rule, page number), at the back
fr = o.frame_object(DECK, 18, "case-harvester-lg")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back")

# 2. "Harvester / Strategy Consultants": the slide's title placeholder, so not frame; the same box is a part of slide 13's object
s13 = o.get(STORE, "case-harvester-lg-013")
brand = next(e["i"] for e in o.elements(s13) if e["text"].startswith("Harvester"))
b = o.element(s13, brand)
o.place(OUT, 1, b, inch(b["bbox"]), STORE, colours="original", fonts="original", layer="top")

# 3. slide 18's content, at its own place and size; its title box (part 18) gives way to the build's title
obj = o.get(STORE, "case-harvester-lg-018")
obj = o.drop(obj, [18])
r = o.place(OUT, 1, obj, inch(obj["bbox"]), STORE, colours="original", fonts="original", layer="top")
print("placed", r)
