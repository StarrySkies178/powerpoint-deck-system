# H03 A: place the deck frame and the slide's own object del-043 at scale 1, original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
S = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
fr = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 43, "del")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), S, colours="original", fonts="original", layer="back")
ob = o.get(S, "del-043")
X, Y, W, H = [v / 914400 for v in ob["bbox"]]
ob = o.set_texts(ob, ["Text"] * 11)
o.place(OUT, 1, ob, (X, Y, W, H), S, colours="original", fonts="original")
print("placed", ob["id"])
