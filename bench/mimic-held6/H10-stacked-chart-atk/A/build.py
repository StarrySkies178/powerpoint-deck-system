# H10 build A (run after build.js, cwd A/): the deck's own frame (logo, rules, notes/source, footer, page), then slide
# 74's stored object atk-074 without its chart picture (part 6; the chart is the native chart from build.js), with
# its original colours and fonts at its own size.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators"))
import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx")
EMU = 914400

frame = o.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 74, "atk")
o.place(OUT, 1, frame, (0, 0, 10.0, 7.5), STORE, colours="original", fonts="original", layer="back")

obj = o.drop(o.get(STORE, "atk-074"), [6])        # part 6: the chart picture (a picture chart is never reused)
o.place(OUT, 1, obj, [v / EMU for v in obj["bbox"]], STORE, colours="original", fonts="original")
