# Build A, step 2 (run after build.js, with A/ as working directory): the deck's own frame and the slide's stored
# object, placed at its own size with its original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o

STORE = os.path.join(ROOT, "Objects/store")
DECK = os.path.join(ROOT, "Templates/Case-2016-Jaguar-Amorepacific-China.pptx")
OUT = "candidate.pptx"
EMU = 914400

frame = o.frame_object(DECK, 6, "case-jaguar-amorepacific")
o.place(OUT, 1, frame, (0, 0, 10.0, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "case-jaguar-amorepacific-006")
X, Y, W, H = obj["bbox"]
o.place(OUT, 1, obj, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original")
print("placed", frame.get("id"), obj["id"])
