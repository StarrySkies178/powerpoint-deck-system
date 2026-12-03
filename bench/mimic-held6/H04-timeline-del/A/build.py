# H04-timeline-del, build A: the deck's own frame (back) and stored object del-199 at its own place and size,
# with its original colours and fonts. Run with A/ as working directory, after build.js.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 199, "del")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "del-199")
box = tuple(v / EMU for v in obj["bbox"])
o.place(OUT, 1, obj, box, STORE, colours="original", fonts="original")
print("placed del-199 at", [round(v, 3) for v in box])
