# Build A (same content): run after build.js, with A/ as working directory.
# 1. the deck's own frame (TrueNorth logo, source line) at full slide size, behind everything;
# 2. the stored slide case21-truenorth-004 as is, at its own box (scale 1), original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = "candidate.pptx"
DROP = [int(x) for x in os.environ.get("DROP", "").split(",") if x]

frame = O.frame_object(DECK, 4, "case21-truenorth")
O.place(OUT, 1, frame, (0, 0, 13.333, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = O.get(STORE, "case21-truenorth-004")
if DROP: obj = O.drop(obj, DROP)
box = [v / EMU for v in obj["bbox"]]
r = O.place(OUT, 1, obj, box, STORE, colours="original", fonts="original")
print("placed", obj["id"], [round(v, 3) for v in r["box"]], r["warnings"])
