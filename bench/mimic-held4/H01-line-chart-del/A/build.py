# Build A: place the slide's own stored object (del-078, two native line charts + chart title + source line)
# and the deck's frame (footer, page number), all in their original colours and fonts.
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); EMU = 914400
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "candidate.pptx")
inch = lambda bb: tuple(v / EMU for v in bb)

frame = o.frame_object(os.path.join(ROOT, "Templates/Deloitte-timesaver.pptx"), 78, "del")
o.place(OUT, 1, frame, (0, 0, 10, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.get(STORE, "del-078")
o.place(OUT, 1, obj, inch(obj["bbox"]), STORE, colours="original", fonts="original")

# The store kept only the right chart's "Chart title goes here" (part 2); the left one was cleaned out as an
# instruction box. Place part 2 a second time at the left chart's title position (source slide: x=396875 EMU).
t = o.drop(obj, [0, 1, 3])   # part 2 alone (drop also leaves the charts out)
x, y, w, h = t["bbox"]
o.place(OUT, 1, t, inch((396875, y, w, h)), STORE, colours="original", fonts="original")
