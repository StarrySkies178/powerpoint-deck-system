# H04 build A: the deck's own frame and the slide's stored object atk-011, original colours and fonts, at their source places.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "../../../.."))
sys.path.insert(0, os.path.join(ROOT, "Generators")); import objstore as o
STORE = os.path.join(ROOT, "Objects/store"); OUT = os.path.join(HERE, "candidate.pptx"); E = 914400
fr = o.frame_object("/tmp/conv/AT-Kearney-charts.pptx", 11, "atk")
print(o.place(OUT, 1, fr, (0, 0, 10, 7.5), STORE, layer="back", colours="original", fonts="original"))
ob = o.get(STORE, "atk-011"); X, Y, W, H = ob["bbox"]
print(o.place(OUT, 1, ob, (X / E, Y / E, W / E, H / E), STORE, colours="original", fonts="original"))
