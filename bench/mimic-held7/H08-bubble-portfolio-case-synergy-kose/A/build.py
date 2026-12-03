# Build A: the slide's stored object at its own place (original colours and fonts), its one slot refilled with the
# slide's text, then the deck's own frame (footer texts, page number). The frame goes on top: the object carries the
# grey footer band (group 50), which would hide the frame's footer texts if the frame sat at the back.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Case-2016-Synergy-KOSE-expansion.pptx")
OUT = "candidate.pptx"; EMU = 914400
obj = o.get(STORE, "case-synergy-kose-008")
obj = o.set_texts(obj, ["Insert in TV shows or films"])          # the one slot (filler emptied at extraction)
X, Y, W, H = obj["bbox"]
o.place(OUT, 1, obj, (X / EMU, Y / EMU, W / EMU, H / EMU), STORE, colours="original", fonts="original", layer="back")
fr = o.frame_object(DECK, 8, "case-synergy-kose")
o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="top", colours="original", fonts="original")
print("placed", obj["id"], fr["id"])
