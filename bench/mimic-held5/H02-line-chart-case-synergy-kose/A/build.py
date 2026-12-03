# H02 build A: run after build.js, with A/ as working directory.
# The deck's own frame (rule under the title, footer bar, nav, source, page number) and the slide's stored
# object case-synergy-kose-016 (both panels), each placed at its own position and size, original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2016-Synergy-KOSE-expansion.pptx")
OUT = "candidate.pptx"
E = 914400.0

frame = o.frame_object(DECK, 16, "case-synergy-kose")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")

obj = o.get(STORE, "case-synergy-kose-016")
X, Y, W, H = (v / E for v in obj["bbox"])
o.place(OUT, 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")
print("placed frame +", obj["id"])
