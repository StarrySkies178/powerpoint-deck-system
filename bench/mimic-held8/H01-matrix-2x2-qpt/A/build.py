# H01 build A: run after build.js with A/ as working directory.
# Places the deck's own frame (QPT slide 118) at the back and the slide's stored object qpt-118 as is,
# at its own position and size, with its original colours and fonts; its one slot (the hints box) refilled.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as O
STORE = os.path.join(ROOT, "Objects/store"); DECK = os.path.join(ROOT, "Templates/Quick-Presentation-Toolkit.pptx")
OUT = "candidate.pptx"; E = O.EMU
frame = O.frame_object(DECK, 118, "qpt")
O.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, layer="back")
obj = O.get(STORE, "qpt-118")
# the hints box is the object's one slot (its second line was filler text, emptied on extraction): refill it as on the slide
obj = O.set_texts(obj, [["Hints:", "Insert the values for the coordinates x and y",
                         "The x- and y-axis are hidden. To get the right scaling, make them visible",
                         "The axis and legend is drawn in PowerPoint. Resize and rescale them if necessary"]])
X, Y, W, H = obj["bbox"]
O.place(OUT, 1, obj, (X / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original")
print("placed frame + qpt-118")
