# H05 build A, step 2 (run in A/): the deck's own frame and the slide's stored object, original colours and fonts.
import sys, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = "candidate.pptx"; SW, SH = 9.799, 7.351
fr = o.frame_object("/tmp/conv/McKinsey-frequently-used.pptx", 173, "mck")
o.place(OUT, 1, fr, (0, 0, SW, SH), STORE, colours="original", fonts="original", layer="back")
obj = o.get(STORE, "mck-173")
x, y, w, h = [v / 914400 for v in obj["bbox"]]
o.place(OUT, 1, obj, (x, y, w, h), STORE, texts=["Title", "Title", "Text", "Text"], colours="original", fonts="original")
