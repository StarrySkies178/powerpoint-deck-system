# H10 build A: place the deck frame and the slide's stored object (ey-094) with original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"; E = o.EMU
inch = lambda b: tuple(v / E for v in b)

frame = o.frame_object(os.path.join(ROOT, "Templates/EY-graphics.pptx"), 94, "ey")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

ob = o.get(STORE, "ey-094")
# Gap: row 1's grey bullet box is a body placeholder on the source slide, so it is in neither ey-094 nor the frame.
# It is the same box as row 2's (part 1 of ey-094): lift that part with element() and place it at row 1's box.
box1 = o.element(ob, 1)
o.place(OUT, 1, box1, (2735263 / E, 1665288 / E, 5935662 / E, 1260475 / E), STORE, texts=["Text"],
        colours="original", fonts="original")
o.place(OUT, 1, ob, inch(ob["bbox"]), STORE, texts=["Text"] * 5, colours="original", fonts="original")
