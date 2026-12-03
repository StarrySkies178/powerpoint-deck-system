# H04-gantt-rb, build A (run after build.js, with A/ as working directory):
# the deck's own frame (rule, logo, footer, page number) at the back, then the slide's stored timetable rb-252
# at its own place and size, original colours and fonts, its filler "..." put back in the slots.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store")
CONV = os.environ.get("CONV", "/tmp/conv")
OUT = "candidate.pptx"
W, H = 10.835, 7.5
EMU = 914400

frame = o.frame_object(os.path.join(CONV, "Roland-Berger-modules.pptx"), 252, "rb")
o.place(OUT, 1, frame, (0, 0, W, H), STORE, colours="original", fonts="original", layer="back")

tt = o.get(STORE, "rb-252")
texts = ["..."] * 16 + ["…"]          # month, 15 weeks, the issues bullet
tt = o.set_texts(tt, texts)
x, y, w, h = (v / EMU for v in tt["bbox"])
o.place(OUT, 1, tt, (x, y, w, h), STORE, colours="original", fonts="original")
print("placed frame and rb-252 at", round(x, 3), round(y, 3), round(w, 3), round(h, 3))
