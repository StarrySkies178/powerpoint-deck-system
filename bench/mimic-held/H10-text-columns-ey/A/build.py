"""H10 build A, step 2 (run in A/ after build.js): place the stored object ey-242 at its own size and
position, with its original colours. Its text is the slide's text already, so it is placed as is."""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O

STORE = os.path.join(ROOT, "Objects", "store")
obj = O.get(STORE, "ey-242")
X, Y, W, H = [v / O.EMU for v in obj["bbox"]]
r = O.place("candidate.pptx", 1, obj, (X, Y, W, H), STORE, colours="original", fonts="original")   # v2.111 fix A4: the deck's own fonts for a copy
print("placed ey-242 at", [round(v, 3) for v in r["box"]], "warnings:", r["warnings"])
