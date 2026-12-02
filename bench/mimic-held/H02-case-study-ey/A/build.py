# H02 Build A: place the stored object ey-235 (photo, header band, question box, case table) at its own size,
# in its source colours. Run after build.js, with A/ as working directory.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store")
obj = O.get(STORE, "ey-235")
r = O.place("candidate.pptx", 1, obj, (0, 0, 10, 6.843), STORE, colours="original", fonts="original")   # v2.111 fix A4: the deck's own fonts for a copy
print(r)
# v2.112 (frame run): the deck's own frame for slide 235 (the ERNST & YOUNG logo, rules, footer and page texts),
# read from the source deck, placed behind everything
fr = O.frame_object(os.path.join(ROOT, "Templates", "EY-graphics.pptx"), 235, "ey")
print(O.place("candidate.pptx", 1, fr, (0, 0, 10, 7.5), STORE, colours="original", layer="back"))
