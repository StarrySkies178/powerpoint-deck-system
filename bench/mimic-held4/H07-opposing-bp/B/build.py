# H07 build B: same design, new content. Deck frame + bp-009 with new header texts (set_texts) and one arrow fewer
# (objstore.drop: the left panel's lower outline arrow, so one player fights the market instead of two).
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects", "store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 9902825 / EMU, 7.5
DROP = [int(a) for a in sys.argv[1:]] or [3]
fr = o.frame_object("/tmp/conv/BearingPoint-diagrams.pptx", 9, "bp")
fr = o.set_texts(fr, [[["RETAIL BANKING       ", "9"]]])         # footer: new industry name, same page number
print("frame", o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, layer="back"))
obj = o.get(STORE, "bp-009")
obj = o.set_texts(obj, ["Fighting the market", "Following the market"])
obj = o.drop(obj, DROP, respace=True)   # v2.165: the remaining arrow is re-centred
x, y, w, h = [v / EMU for v in obj["bbox"]]          # re-measured box: placed at its own size (scale 1)
print(obj["id"], o.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original"))
