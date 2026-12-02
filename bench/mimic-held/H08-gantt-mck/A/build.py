# H08-gantt-mck, build A: place the slide's own stored object mck-266 at its source size and position,
# in its original colours, with the slots refilled with the slide's own text.
# Slot order (set_texts reading order): week 1 header, week 2 header, task-column header, bullet 1-3.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as S

STORE = os.path.join(ROOT, "Objects/store")
EMU = 914400
obj = S.get(STORE, "mck-266")
X, Y, W, H = obj["bbox"]
box = (X / EMU, Y / EMU, W / EMU, H / EMU)          # the source slide has the same size: place at scale 1
r = S.place("candidate.pptx", 1, obj, box, STORE, colours="original",
            texts=["Text", "Text", "Text", "Text", "Text", "Text"])
print("placed mck-266", r)
