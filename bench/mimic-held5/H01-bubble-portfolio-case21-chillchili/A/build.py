# Build A: the deck's own frame at the back, then the slide's stored object at its own place and size.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
TPL = os.path.join(ROOT, "Templates/Case-2021-ChillChili-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"
fr = o.frame_object(TPL, 4, "case21-chillchili")
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), STORE, layer="back", colours="original", fonts="original")
ob = o.get(STORE, "case21-chillchili-004")
ob = o.set_texts(ob, ["Category"])          # the one slot: the store emptied the legend title as filler
box = tuple(v / EMU for v in ob["bbox"])
o.place(OUT, 1, ob, box, STORE, colours="original", fonts="original")
print("placed", ob["id"], box)
