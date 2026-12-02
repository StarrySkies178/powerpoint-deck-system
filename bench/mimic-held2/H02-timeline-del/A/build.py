# Build A: the deck's own frame and the slide's stored object del-203, placed at its own position with original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
EMU = 914400
fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 203, "del")
print("frame:", fr["text"])
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back")
ob = o.set_texts(o.get(STORE, "del-203"), ["Text", "Text"])
box = tuple(v / EMU for v in ob["bbox"])
r = o.place(OUT, 1, ob, box, STORE, colours="original", fonts="original")
print("calendars:", r)
