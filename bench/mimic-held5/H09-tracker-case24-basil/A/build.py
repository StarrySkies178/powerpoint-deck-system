# H09 build A: the slide's stored object case24-basil-003 (photo, AGENDA, four bullets, BAIN / COMPANY, round mark)
# at its own size and place, in its original colours and fonts; then the deck's own frame (Taikang caption, "&" mark,
# page number). The frame goes on TOP here: on the source slide the "Taikang Community" caption (shape id 13) is
# drawn over the photo (id 5); with layer="back" the photo hides it.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
DECK = os.path.join(ROOT, "Templates/Case-2024-BASIL-Taikang-rebuilt.pptx")
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
SW, SH = 13.333, 7.5

obj = objstore.get(STORE, "case24-basil-003")
x, y, w, h = [v / EMU for v in obj["bbox"]]
print(objstore.place(OUT, 1, obj, (x, y, w, h), STORE, colours="original", fonts="original", layer="top"))

fr = objstore.frame_object(DECK, 3, "case24-basil")
print(objstore.place(OUT, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="top"))
