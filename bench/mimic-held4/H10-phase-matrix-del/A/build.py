# Build A: slide 161 of the Deloitte timesaver deck, from its stored object del-161 and the deck's own frame.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); EMU = 914400
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 161, "del")
# part 0 is the copyright line, which the harness layout (L.start, profile footer) already draws: keep only "161"
# v2.168: the frame is placed whole (L.start deckFrame leaves the profile footer out)
print(o.place(out, 1, fr, tuple(v / EMU for v in fr["bbox"]), S, colours="original", fonts="original", layer="back"))
ob = o.get(S, "del-161")
print(o.place(out, 1, ob, tuple(v / EMU for v in ob["bbox"]), S, colours="original", fonts="original"))
