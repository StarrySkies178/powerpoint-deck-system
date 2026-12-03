"""H07 A: copy of TrueNorth (Xianfeng) slide 10, from the slide's stored objects.
Run after build.js, with A/ as working directory."""
import os, sys
HELD = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(HELD, "Generators"))
import objstore as o

S = os.path.join(HELD, "Objects/store")
DECK = os.path.join(HELD, "Templates/Case-2021-TrueNorth-Xianfeng-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
E = o.EMU
inch = lambda b: tuple(v / E for v in b)

# 1. the deck's own frame (logo, rule, source line) behind everything
fr = o.frame_object(DECK, 10, "case21-truenorth")
o.place(OUT, 1, fr, (0, 0, 13.333, 7.5), S, colours="original", fonts="original", layer="back")

# 2. the slide's whole stored object at its own place and size (scale 1), original colours and fonts.
#    Its five picture parts (52 map crop, 53 Chongqing patch, 54 Harvey-table crop, 55/56 Harvey-ball columns) are
#    pictures in the reference deck itself. The stored vectorised versions (010v1 for 52, 010v3 for 54) were tried with
#    swap() and not used: v1 loses the navy dashed rings and leader lines and still holds two picture crops; v3 keeps
#    its Harvey balls and the red ellipse as pictures and turns one ball into the text "《)" (see the report).
ob = o.get(S, "case21-truenorth-010")
o.place(OUT, 1, ob, inch(ob["bbox"]), S, colours="original", fonts="original")
print("placed", ob["id"])
